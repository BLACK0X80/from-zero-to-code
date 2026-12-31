import ast
import io
import json
import os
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
DATA = ROOT / "data" / "fade"
LESSONS = ROOT / "content" / "lessons"
REQUIRED_COUNT = 10
REQUIRED_LESSONS = {
    "l1/recursion",
    "l2/combinatorics",
    "l2/graph-theory",
    "l2/induction",
    "l2/matrices",
    "l2/number-theory-modular",
    "l2/probability",
    "l4/big-o",
    "l4/dp-1d",
    "l4/linear-and-binary-search",
}
KINDS = ["worked", "partial", "blank"]
USAGE = re.compile(r"\{\{<\s*fade\s+name=\"([^\"]+)\"\s*/>\}\}")
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RUN_TIMEOUT = 10
MAX_VERIFY_LENGTH = 4000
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
    "exit",
    "quit",
}
ALLOWED_DUNDER_ATTRS = {"__name__", "__init__"}
GUARD = (
    "import os, sys\n"
    "base = os.path.realpath(sys.argv[1])\n"
    "def inside(path):\n"
    "    target = os.path.realpath(os.fsdecode(path))\n"
    "    return target == base or target.startswith(base + os.sep)\n"
    "def hook(event, args):\n"
    "    if event.startswith('socket.') or event in ('urllib.Request', 'subprocess.Popen', 'os.system', 'os.exec', 'os.spawn'):\n"
    "        raise PermissionError(event)\n"
    "    if event == 'open':\n"
    "        path, mode, flags = args\n"
    "        if isinstance(path, (str, bytes)):\n"
    "            writing = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND))\n"
    "            if writing and not inside(path):\n"
    "                raise PermissionError('write outside temp')\n"
    "        elif isinstance(mode, str) and any(c in mode for c in 'wax+'):\n"
    "            raise PermissionError('fd write')\n"
    "    if event in ('os.remove', 'os.rename', 'os.mkdir', 'os.rmdir', 'shutil.rmtree', 'os.chmod'):\n"
    "        for arg in args:\n"
    "            if isinstance(arg, (str, bytes)) and not inside(arg):\n"
    "                raise PermissionError('fs outside temp')\n"
    "sys.addaudithook(hook)\n"
    "source = open(sys.argv[2], encoding='utf-8').read()\n"
    "code = compile(source, 'verify.py', 'exec')\n"
    "exec(code, {'__name__': '__main__'})\n"
)


def limited_env():
    env = {"PYTHONIOENCODING": "utf-8"}
    for key in ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "COMSPEC"):
        if key in os.environ:
            env[key] = os.environ[key]
    return env


def validate_source(label, source):
    try:
        tree = ast.parse(source, filename=label)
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
    if not any(isinstance(node, ast.Assert) for node in ast.walk(tree)):
        return "verify script needs at least one assert"
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type == tokenize.COMMENT:
                return f"line {token.start[0]}: comments are not allowed"
    except tokenize.TokenError as error:
        return f"tokenize error: {error}"
    return None


def run_verify(source):
    workdir = Path(tempfile.mkdtemp(prefix="fade-"))
    script = workdir / "verify.py"
    script.write_text(source + "\n", encoding="utf-8", newline="\n")
    try:
        process = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", GUARD, str(workdir), str(script)],
            cwd=str(workdir),
            env=limited_env(),
            capture_output=True,
            timeout=RUN_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return f"verify timed out after {RUN_TIMEOUT}s"
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
    if process.returncode != 0:
        stderr = process.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n")
        lines = [line for line in stderr.strip().splitlines() if line.strip()]
        detail = lines[-1] if lines else f"exit code {process.returncode}"
        return f"verify failed: {detail}"
    return None


def schema_problems(name, data, lesson_path):
    problems = []
    if not isinstance(data, dict):
        return ["file must contain a json object"]
    required = ("id", "lesson", "title", "intro", "stages", "verify")
    for key in required:
        if key not in data:
            problems.append(f"missing key {key}")
    if problems:
        return problems
    ident = data["id"]
    if not isinstance(ident, str) or not ID_PATTERN.match(ident):
        problems.append("id must be lowercase words with hyphens")
    elif ident != name:
        problems.append(f"id {ident} does not match file name {name}")
    lesson = data["lesson"]
    if not isinstance(lesson, str) or lesson not in REQUIRED_LESSONS:
        problems.append(f"lesson must be one of the 10 required lessons, got {lesson!r}")
    for key in ("title", "intro"):
        if not isinstance(data[key], str) or len(data[key].strip()) < 6:
            problems.append(f"{key} must be a non-empty string")
        elif data[key] != data[key].strip():
            problems.append(f"{key} has leading or trailing spaces")
    verify = data["verify"]
    if not isinstance(verify, str) or not verify.strip():
        problems.append("verify must be a non-empty python script")
    elif len(verify) > MAX_VERIFY_LENGTH:
        problems.append(f"verify script is longer than {MAX_VERIFY_LENGTH} characters")
    stages = data["stages"]
    if not isinstance(stages, list) or len(stages) != 3:
        problems.append("stages must be a list of exactly 3 stages")
        return problems
    kinds = []
    hidden_values = []
    problems_text = []
    for index, stage in enumerate(stages):
        label = f"stage {index + 1}"
        if not isinstance(stage, dict):
            problems.append(f"{label} must be an object")
            continue
        missing = [key for key in ("kind", "problem", "steps", "hidden", "key") if key not in stage]
        for key in missing:
            problems.append(f"{label}: missing key {key}")
        if missing:
            continue
        kind = stage["kind"]
        kinds.append(kind)
        if kind not in KINDS:
            problems.append(f"{label}: kind must be worked, partial or blank")
        if not isinstance(stage["problem"], str) or len(stage["problem"].strip()) < 10:
            problems.append(f"{label}: problem must be a non-empty string")
        else:
            problems_text.append(stage["problem"])
            if stage["problem"] != stage["problem"].strip():
                problems.append(f"{label}: problem has leading or trailing spaces")
        steps = stage["steps"]
        if not isinstance(steps, list) or len(steps) < 3:
            problems.append(f"{label}: steps must have at least 3 entries")
            steps = []
        for step_index, step in enumerate(steps):
            if not isinstance(step, str) or len(step.strip()) < 4:
                problems.append(f"{label}: step {step_index + 1} is too short")
            elif step != step.strip():
                problems.append(f"{label}: step {step_index + 1} has leading or trailing spaces")
        hidden = stage["hidden"]
        if isinstance(hidden, bool) or not isinstance(hidden, int):
            problems.append(f"{label}: hidden must be an integer")
            hidden = 0
        hidden_values.append(hidden)
        if kind == "worked" and hidden != 0:
            problems.append(f"{label}: worked stage must have hidden 0")
        if kind == "partial" and not (1 <= hidden < len(steps)):
            problems.append(f"{label}: partial stage must hide between 1 and all but one steps")
        if kind == "blank" and hidden != len(steps):
            problems.append(f"{label}: blank stage must hide every step")
        keys = stage["key"]
        if not isinstance(keys, list) or not keys:
            problems.append(f"{label}: key must be a non-empty list")
        else:
            text = stage["problem"] + " " + " ".join(steps)
            for key in keys:
                if not isinstance(key, str) or not key.strip():
                    problems.append(f"{label}: key entries must be strings")
                elif key not in text:
                    problems.append(f"{label}: key {key!r} is not in the problem or steps")
    if kinds and kinds != KINDS:
        problems.append("stages must be in order: worked, partial, blank")
    if len(hidden_values) == 3 and not (hidden_values[0] < hidden_values[1] < hidden_values[2]):
        problems.append("hidden step counts must grow from stage 1 to stage 3")
    if len(problems_text) == 3 and len(set(problems_text)) != 3:
        problems.append("each stage needs a different problem")
    if isinstance(verify, str) and verify.strip():
        error = validate_source(f"{name}-verify.py", verify)
        if error:
            problems.append(f"verify: {error}")
    marker = f'{{{{< fade name="{name}" />}}}}'
    if lesson_path is None:
        problems.append("lesson file is missing")
    else:
        text = lesson_path.read_text(encoding="utf-8")
        if text.count(marker) != 1:
            problems.append(f"lesson {data['lesson']} must embed {marker} exactly once")
    return problems


def lesson_usages():
    usage = {}
    for path in sorted(LESSONS.rglob("*.md")):
        if path.name == "_index.md":
            continue
        text = path.read_text(encoding="utf-8")
        for name in USAGE.findall(text):
            usage.setdefault(name, []).append(path.relative_to(ROOT).as_posix())
    return usage


def check_all():
    errors = []
    paths = sorted(DATA.glob("*.json"))
    usage = lesson_usages()
    names = [path.stem for path in paths]
    if len(paths) != REQUIRED_COUNT:
        errors.append(f"expected {REQUIRED_COUNT} fade examples in data/fade, found {len(paths)}")
    for name in sorted(set(usage) - set(names)):
        errors.append(f"lesson uses missing fade example {name}")
    checked = 0
    stages_total = 0
    steps_total = 0
    reveal_total = 0
    keys_total = 0
    lessons = set()
    for path in paths:
        name = path.stem
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            errors.append(f"{name}: invalid json: {error}")
            continue
        lesson = data.get("lesson") if isinstance(data, dict) else None
        lesson_path = None
        if isinstance(lesson, str):
            candidate = LESSONS / f"{lesson}.md"
            if candidate.exists():
                lesson_path = candidate
        problems = schema_problems(name, data, lesson_path)
        if problems:
            errors.extend(f"{name}: {problem}" for problem in problems)
            continue
        uses = usage.get(name, [])
        expected_lesson = f"content/lessons/{lesson}.md"
        if not uses:
            errors.append(f"{name}: not embedded in any lesson")
            continue
        if len(uses) != 1:
            errors.append(f"{name}: embedded {len(uses)} times ({', '.join(uses)})")
            continue
        if uses[0] != expected_lesson:
            errors.append(f"{name}: used in {uses[0]} but lesson field says {expected_lesson}")
            continue
        failure = run_verify(data["verify"])
        if failure:
            errors.append(f"{name}: {failure}")
            continue
        checked += 1
        lessons.add(lesson)
        for stage in data["stages"]:
            stages_total += 1
            steps_total += len(stage["steps"])
            keys_total += len(stage["key"])
            if stage["hidden"] > 0:
                reveal_total += 1
    missing_lessons = sorted(REQUIRED_LESSONS - lessons)
    if missing_lessons:
        errors.append(f"fade examples must cover all 10 lessons, missing: {', '.join(missing_lessons)}")
    if not errors:
        print(
            f"checked {checked} fade examples, {stages_total} stages, {steps_total} steps, "
            f"{reveal_total} reveal stages, {keys_total} checked values, verify scripts ran {checked}, "
            f"used in {len(lessons)} lessons"
        )
    return errors


def main():
    errors = check_all()
    for error in errors:
        print(error)
    print(f"fade problems: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
