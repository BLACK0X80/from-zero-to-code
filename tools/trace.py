import ast
import io
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import tokenize
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
EXAMPLES = TOOLS / "examples"
TRACES = ROOT / "data" / "traces"
NOTES = TOOLS / "trace_notes.json"
WORKER = TOOLS / "trace_worker.py"
MAX_STEPS = 200
WORKER_TIMEOUT = 15
BANNED_CALLS = {
    "open",
    "input",
    "exec",
    "eval",
    "compile",
    "__import__",
    "globals",
    "locals",
    "vars",
    "getattr",
    "setattr",
    "delattr",
    "breakpoint",
    "exit",
    "quit",
    "help",
    "memoryview",
}
BANNED_ATTRS = {
    "open",
    "system",
    "popen",
    "remove",
    "unlink",
    "rmdir",
    "mkdir",
    "rename",
    "rmtree",
    "copyfile",
    "spawn",
    "fork",
    "format",
    "format_map",
}
BANNED_NAMES = {
    "__builtins__",
    "__import__",
    "__loader__",
    "__spec__",
    "__package__",
    "open",
    "input",
    "exec",
    "eval",
    "compile",
    "globals",
    "locals",
    "vars",
    "getattr",
    "setattr",
    "delattr",
    "breakpoint",
}
ALLOWED_DUNDER_ATTRS = {"__name__", "__init__"}
REQUIRED_EXAMPLES = [
    "aliasing",
    "binary-search",
    "bubble-sort",
    "dictionary",
    "functions",
    "linked-list",
    "lists",
    "loops",
    "mutability",
    "recursion-factorial",
    "recursion-fib",
    "stack",
    "variables",
]


def load_notes():
    if not NOTES.exists():
        return {}
    return json.loads(NOTES.read_text(encoding="utf-8"))


def example_names():
    return sorted(path.stem for path in EXAMPLES.glob("*.py"))


def validate_source(name, source):
    try:
        tree = ast.parse(source, filename=f"{name}.py")
    except SyntaxError as error:
        return f"syntax error on line {error.lineno}: {error.msg}"
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            return f"line {node.lineno}: imports are not allowed"
        if isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            return f"line {node.lineno}: {node.id} is not allowed"
        if isinstance(node, ast.Attribute):
            if node.attr.startswith("__") and node.attr.endswith("__") and node.attr not in ALLOWED_DUNDER_ATTRS:
                return f"line {node.lineno}: attribute {node.attr} is not allowed"
            if node.attr in BANNED_ATTRS:
                return f"line {node.lineno}: attribute {node.attr} is not allowed"
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id in BANNED_CALLS:
                return f"line {node.lineno}: {func.id}() is not allowed"
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type == tokenize.COMMENT:
                return f"line {token.start[0]}: comments are not allowed"
    except tokenize.TokenError as error:
        return f"tokenize error: {error}"
    return None


def run_worker(name, example_path):
    workdir = tempfile.mkdtemp(prefix="trace-")
    env = {"PYTHONIOENCODING": "utf-8"}
    for key in ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "COMSPEC"):
        if key in os.environ:
            env[key] = os.environ[key]
    try:
        process = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", str(WORKER), name, str(example_path)],
            cwd=workdir,
            env=env,
            capture_output=True,
            timeout=WORKER_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"{name}: timeout after {WORKER_TIMEOUT}s")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
    if process.returncode != 0:
        message = process.stderr.decode("utf-8", errors="replace").strip()
        lines = message.splitlines()
        detail = lines[-1] if lines else f"exit code {process.returncode}"
        raise RuntimeError(f"{name}: worker failed: {detail}")
    try:
        return json.loads(process.stdout.decode("utf-8"))
    except ValueError as error:
        raise RuntimeError(f"{name}: worker returned invalid json: {error}")


def shorten(text, limit):
    if len(text) > limit:
        return text[: limit - 1] + "\u2026"
    return text


def value_text(value, heap, seen=(), limit=44):
    if "r" in value:
        return shorten(value["r"], limit)
    oid = value.get("ref")
    obj = heap.get(oid)
    if obj is None:
        return f"#{oid}"
    if oid in seen:
        return f"#{oid}"
    if "r" in obj:
        text = obj["r"]
    elif "attrs" in obj:
        parts = [f"{key}={value_text(item, heap, seen + (oid,), limit)}" for key, item in obj["attrs"].items()]
        text = f"{obj['t']}({', '.join(parts)})"
    else:
        items = obj.get("items", [])
        kind = obj["t"]
        if kind == "dict":
            parts = []
            for pair in items:
                key_text = value_text(pair[0], heap, seen + (oid,), limit)
                val_text = value_text(pair[1], heap, seen + (oid,), limit)
                parts.append(f"{key_text}: {val_text}")
            text = "{" + ", ".join(parts) + "}"
        elif kind in ("set", "frozenset"):
            parts = [value_text(item, heap, seen + (oid,), limit) for item in items]
            if not parts:
                text = f"{kind}()"
            elif kind == "frozenset":
                text = "frozenset({" + ", ".join(parts) + "})"
            else:
                text = "{" + ", ".join(parts) + "}"
        elif kind == "tuple":
            parts = [value_text(item, heap, seen + (oid,), limit) for item in items]
            inner = ", ".join(parts)
            if len(parts) == 1:
                inner += ","
            text = "(" + inner + ")"
        else:
            parts = [value_text(item, heap, seen + (oid,), limit) for item in items]
            text = "[" + ", ".join(parts) + "]"
    return shorten(text, limit)


def heap_map(step):
    return {item["id"]: item for item in step.get("heap", [])}


def merge_referenced(heap, raw_heap, value):
    heap_ids = {item["id"] for item in heap}
    raw_map = {item["id"]: item for item in raw_heap}
    queue = []

    def scan_value(item):
        if not isinstance(item, dict):
            return
        if "ref" in item:
            if item["ref"] not in heap_ids:
                queue.append(item["ref"])
            return
        if "items" in item:
            for child in item["items"]:
                if isinstance(child, list):
                    for sub in child:
                        scan_value(sub)
                else:
                    scan_value(child)
        if "attrs" in item:
            for child in item["attrs"].values():
                scan_value(child)

    scan_value(value)
    while queue:
        oid = queue.pop(0)
        if oid in heap_ids:
            continue
        box = raw_map.get(oid)
        if box is None:
            continue
        heap_ids.add(oid)
        heap.append(box)
        scan_value(box)


def frame_text(frame, heap):
    parts = []
    for name in frame.get("vars", {}):
        parts.append(f"{name}={value_text(frame['vars'][name], heap, limit=30)}")
    return shorten(f"{frame['func']}({', '.join(parts)})", 110)


def object_texts(heap_list):
    heap = {item["id"]: item for item in heap_list}
    texts = []
    for box in heap_list:
        text = value_text({"ref": box["id"]}, heap, limit=46)
        texts.append(shorten(f"#{box['id']} {box['t']} = {text}", 120))
    return texts


def diff_frames(prev_step, prev_heap, step, heap):
    if step["event"] == "return":
        return []
    changes = []
    frames = step.get("frames", [])
    prev_frames = prev_step.get("frames", []) if prev_step is not None else []
    prev_by_fid = {frame.get("fid"): frame for frame in prev_frames if "fid" in frame}
    for index, frame in enumerate(frames):
        fid = frame.get("fid")
        old = prev_by_fid.get(fid)
        if old is None:
            if frame.get("func") == "<module>":
                old_vars = {}
            else:
                args = frame_text(frame, heap)
                changes.append("دخلنا الدالة " + args)
                continue
        else:
            old_vars = old.get("vars", {})
        current_vars = frame.get("vars", {})
        for name in sorted(current_vars):
            current_text = value_text(current_vars[name], heap, limit=30)
            if name not in old_vars:
                changes.append(f"{name} = {current_text}")
                continue
            old_text = value_text(old_vars[name], prev_heap, limit=30)
            if old_text != current_text:
                changes.append(f"{name} = {current_text}")
        for name in sorted(old_vars):
            if name not in current_vars:
                changes.append(f"اتمسح {name}")
    if len(changes) > 2:
        return changes[:2] + ["وغيرها"]
    return changes


def auto_note(step, prev_step, prev_heap, code_lines):
    heap = heap_map(step)
    parts = []
    if step["event"] == "return":
        func = step.get("func", "")
        returned = step.get("ret_text") or value_text(step.get("ret", {"r": "None"}), heap, limit=32)
        parts.append(f"الدالة {func} رجعت {returned}")
    else:
        line_text = ""
        if 1 <= step["line"] <= len(code_lines):
            line_text = code_lines[step["line"] - 1].strip()
        parts.append(f"السطر {step['line']}: {line_text}")
    if step.get("out"):
        out = shorten(step["out"].strip().replace("\n", " / "), 80)
        parts.append(f"الطباعة: {out}")
    changes = diff_frames(prev_step, prev_heap, step, heap)
    if changes:
        parts.append("، ".join(changes))
    return " — ".join(parts)


def build_trace(name, notes_all):
    example = EXAMPLES / f"{name}.py"
    if not example.exists():
        raise RuntimeError(f"{name}: example file is missing")
    source = example.read_text(encoding="utf-8")
    problem = validate_source(name, source)
    if problem:
        raise RuntimeError(f"{name}: {problem}")
    code_lines = source.splitlines()
    result = run_worker(name, example)
    raw_steps = result.get("steps", [])
    final = result.get("final", {"frames": [], "heap": []})
    notes = notes_all.get(name, {})
    manual = notes.get("notes", {}) if isinstance(notes, dict) else {}
    if not isinstance(manual, dict):
        manual = {}
    steps = []
    prev = None
    for index, raw in enumerate(raw_steps):
        if raw["event"] == "return":
            raw_frames = raw.get("frames", [])
            frames = raw_frames[:-1] if raw_frames else []
            heap = list(raw.get("heap", []))
            if "ret" in raw:
                merge_referenced(heap, raw.get("heap", []), raw["ret"])
        else:
            after = raw_steps[index + 1] if index + 1 < len(raw_steps) else final
            frames = after.get("frames", [])
            heap = list(after.get("heap", []))
        current_heap = {item["id"]: item for item in heap}
        step = {"line": raw["line"], "event": raw["event"], "frames": frames, "heap": heap}
        if raw["event"] == "return":
            step["func"] = raw.get("frames", [{}])[-1].get("func", "") if raw.get("frames") else ""
            if "ret" in raw:
                step["ret"] = raw["ret"]
                step["ret_text"] = value_text(raw["ret"], current_heap, limit=46)
        if raw.get("out"):
            step["out"] = raw["out"]
        prev_heap = heap_map(prev) if prev is not None else {}
        hand = manual.get(str(index))
        if isinstance(hand, str) and hand.strip():
            step["note"] = hand.strip()
        else:
            step["note"] = auto_note(step, prev, prev_heap, code_lines)
        step["stack"] = [frame_text(frame, current_heap) for frame in frames]
        step["objects"] = object_texts(heap)
        steps.append(step)
        prev = step
    return {
        "name": name,
        "title": notes.get("title", name) if isinstance(notes, dict) else name,
        "intro": notes.get("intro", "") if isinstance(notes, dict) else "",
        "python": platform.python_version(),
        "code": code_lines,
        "steps": steps,
        "truncated": bool(result.get("truncated")),
    }


def serialize(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"


def describe_difference(recorded, generated):
    keys = ["name", "title", "intro", "code", "steps", "truncated"]
    for key in keys:
        if recorded.get(key) != generated.get(key):
            return key
    return "unknown"


def notes_problem(name, notes_entry, steps):
    if not isinstance(notes_entry, dict):
        return "entry must be an object"
    if not isinstance(notes_entry.get("title"), str) or not notes_entry["title"].strip():
        return "title is missing"
    if not isinstance(notes_entry.get("intro"), str) or not notes_entry["intro"].strip():
        return "intro is missing"
    manual = notes_entry.get("notes")
    if not isinstance(manual, dict):
        return "notes must be an object"
    for key in manual:
        if not str(key).isdigit():
            return f"note key {key!r} is not a step index"
        index = int(key)
        if index < 0 or index >= len(steps):
            return f"note key {key} is out of range for {len(steps)} steps"
        if not isinstance(manual[key], str) or not manual[key].strip():
            return f"note {key} is empty"
    minimum = 2 if len(steps) >= 3 else 1
    if len(manual) < minimum:
        return f"only {len(manual)} manual notes, need at least {minimum}"
    missing = [str(index) for index, step in enumerate(steps) if step.get("out") and str(index) not in manual]
    if missing:
        return "printing steps need manual notes: " + ", ".join(missing)
    return None


def schema_problem(recorded):
    for key in ("name", "title", "intro", "python", "code", "steps", "truncated"):
        if key not in recorded:
            return f"missing field {key}"
    if not isinstance(recorded.get("python"), str) or not recorded["python"]:
        return "missing recorded python version"
    if not isinstance(recorded.get("code"), list) or not recorded["code"]:
        return "code must be a non-empty list"
    steps = recorded.get("steps")
    if not isinstance(steps, list) or not steps:
        return "steps must be a non-empty list"
    for index, step in enumerate(steps):
        if not isinstance(step, dict):
            return f"step {index} is not an object"
        if not isinstance(step.get("note"), str) or not step["note"].strip():
            return f"step {index} has no note"
        if not isinstance(step.get("stack"), list) or not isinstance(step.get("objects"), list):
            return f"step {index} is missing stack or objects text"
    return None


def trace_usage():
    usage = {}
    pattern = re.compile(r'\{\{<\s*trace\b[^>]*\bname="([^"]+)"')
    for path in sorted((ROOT / "content").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for name in pattern.findall(text):
            usage.setdefault(name, []).append(path.relative_to(ROOT).as_posix())
    return usage


def check_all():
    notes_all = load_notes()
    usage = trace_usage()
    errors = []
    names = example_names()
    trace_files = sorted(path.stem for path in TRACES.glob("*.json"))
    for required in REQUIRED_EXAMPLES:
        if required not in names:
            errors.append(f"{required}: required example tools/examples/{required}.py is missing")
        if required not in trace_files:
            errors.append(f"{required}: required trace data/traces/{required}.json is missing")
    for name in names:
        if name not in notes_all:
            errors.append(f"{name}: missing entry in tools/trace_notes.json")
        if name not in trace_files:
            errors.append(f"{name}: missing data/traces/{name}.json")
    for name in trace_files:
        if name not in names:
            errors.append(f"{name}: data/traces/{name}.json has no tools/examples/{name}.py")
    for name in notes_all:
        if name not in names:
            errors.append(f"{name}: tools/trace_notes.json has no example file")
    for name in names:
        if name not in usage:
            errors.append(f"{name}: no lesson uses {{< trace name=\"{name}\" >}}")
    for name in sorted(usage):
        if name not in names:
            errors.append(f"{name}: lessons use a trace that does not exist")
    max_steps = 0
    largest_name = ""
    largest = 0
    checked = 0
    manual_total = 0
    for name in names:
        if name not in trace_files:
            continue
        try:
            generated = build_trace(name, notes_all)
        except RuntimeError as error:
            errors.append(str(error))
            continue
        recorded_path = TRACES / f"{name}.json"
        recorded_text = recorded_path.read_text(encoding="utf-8")
        try:
            recorded = json.loads(recorded_text)
        except ValueError as error:
            errors.append(f"{name}: invalid recorded json: {error}")
            continue
        if generated["truncated"]:
            errors.append(f"{name}: trace hit the {MAX_STEPS} step limit")
        if len(generated["steps"]) > MAX_STEPS:
            errors.append(f"{name}: {len(generated['steps'])} steps over {MAX_STEPS}")
        problem = schema_problem(recorded)
        if problem:
            errors.append(f"{name}: recorded trace schema: {problem}")
            continue
        problem = notes_problem(name, notes_all.get(name), recorded.get("steps", []))
        if problem:
            errors.append(f"{name}: trace notes: {problem}")
        else:
            manual_total += len(notes_all[name]["notes"])
        if not any(step.get("out") for step in generated["steps"]):
            errors.append(f"{name}: no prediction point (no printed output)")
        if generated["python"] != recorded.get("python"):
            compare_generated = dict(generated)
            compare_generated["python"] = recorded.get("python")
            if compare_generated != recorded:
                errors.append(f"{name}: regenerated json differs in {describe_difference(recorded, compare_generated)}")
            else:
                print(f"ok {name}: same content (recorded on python {recorded.get('python')}, checked on {generated['python']})")
        else:
            if serialize(generated) != recorded_text:
                errors.append(f"{name}: regenerated bytes differ from data/traces/{name}.json")
        max_steps = max(max_steps, len(recorded.get("steps", [])))
        size = len(recorded_text.encode("utf-8"))
        if size > largest:
            largest = size
            largest_name = name
        checked += 1
    print(f"checked {checked} traces, manual notes {manual_total}, max steps {max_steps}, largest json {largest} bytes ({largest_name}), used in {sum(len(v) for v in usage.values())} places")
    return errors


def generate_all():
    notes_all = load_notes()
    TRACES.mkdir(parents=True, exist_ok=True)
    errors = []
    names = example_names()
    keep = {f"{name}.json" for name in names}
    for path in TRACES.glob("*.json"):
        if path.name not in keep:
            path.unlink()
            print(f"removed stale data/traces/{path.name}")
    max_steps = 0
    largest = 0
    for name in names:
        try:
            data = build_trace(name, notes_all)
        except RuntimeError as error:
            errors.append(str(error))
            continue
        record_problem = schema_problem(data)
        if record_problem:
            errors.append(f"{name}: generated trace schema: {record_problem}")
        problem = notes_problem(name, notes_all.get(name), data["steps"])
        if problem:
            errors.append(f"{name}: trace notes: {problem}")
        text = serialize(data)
        target = TRACES / f"{name}.json"
        target.write_text(text, encoding="utf-8", newline="\n")
        size = len(text.encode("utf-8"))
        max_steps = max(max_steps, len(data["steps"]))
        largest = max(largest, size)
        flag = " TRUNCATED" if data["truncated"] else ""
        if data["truncated"]:
            errors.append(f"{name}: trace hit the {MAX_STEPS} step limit")
        print(f"wrote {target.relative_to(ROOT).as_posix()}: {len(data['steps'])} steps, {size} bytes, python {data['python']}{flag}")
    for error in errors:
        print("FAIL " + error)
    print(f"total {len(names)} examples, max steps {max_steps}, largest json {largest} bytes")
    return 1 if errors else 0


def main():
    args = sys.argv[1:]
    if "--check" in args:
        errors = check_all()
        for error in errors:
            print("FAIL " + error)
        return 1 if errors else 0
    return generate_all()


if __name__ == "__main__":
    sys.exit(main())
