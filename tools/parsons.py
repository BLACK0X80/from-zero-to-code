import ast
import hashlib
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
DATA = ROOT / "data" / "parsons"
LESSONS = ROOT / "content" / "lessons"
REQUIRED_COUNT = 30
REQUIRED_LEVELS = {"L1", "L4"}
RUN_TIMEOUT = 10
USAGE = re.compile(r"\{\{<\s*parsons\s+name=\"([^\"]+)\"\s*/>\}\}")
ID_PATTERN = re.compile(r"^l(1|4)-[a-z0-9]+(?:-[a-z0-9]+)*$")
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
    "code = compile(source, 'program.py', 'exec')\n"
    "exec(code, {'__name__': '__main__'})\n"
)


def exercise_paths():
    return sorted(DATA.glob("*.json"))


def load_exercise(path):
    return json.loads(path.read_text(encoding="utf-8"))


def blocks_of(data):
    return list(data.get("solution", [])) + [item.get("code", "") for item in data.get("distractors", [])]


def scramble_for(data):
    blocks = blocks_of(data)
    total = len(blocks)
    identity = list(range(total))
    seed = str(data.get("id", ""))
    for salt in ("", "!", "!!"):
        order = sorted(
            range(total),
            key=lambda index: hashlib.sha256(
                (seed + "|" + salt + "|" + str(index) + "|" + blocks[index]).encode("utf-8")
            ).hexdigest(),
        )
        if order != identity:
            return order
    return list(reversed(identity))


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
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for token in tokens:
            if token.type == tokenize.COMMENT:
                return f"line {token.start[0]}: comments are not allowed"
    except tokenize.TokenError as error:
        return f"tokenize error: {error}"
    return None


def limited_env():
    env = {"PYTHONIOENCODING": "utf-8"}
    for key in ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "COMSPEC"):
        if key in os.environ:
            env[key] = os.environ[key]
    return env


def run_source(workdir, source):
    script = workdir / "program.py"
    script.write_text(source, encoding="utf-8", newline="\n")
    try:
        process = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", GUARD, str(workdir), str(script)],
            cwd=str(workdir),
            env=limited_env(),
            capture_output=True,
            timeout=RUN_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return None, "", f"timeout after {RUN_TIMEOUT}s"
    stdout = process.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")
    stderr = process.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n")
    if process.returncode != 0:
        lines = [line for line in stderr.strip().splitlines() if line.strip()]
        detail = lines[-1] if lines else f"exit code {process.returncode}"
        return None, stdout, detail
    return 0, stdout, stderr


def schema_problems(name, data):
    problems = []
    if not isinstance(data, dict):
        return ["file must contain a json object"]
    required = ("id", "level", "lesson", "title", "prompt", "solution", "distractors", "hints", "scramble")
    for key in required:
        if key not in data:
            problems.append(f"missing key {key}")
    if problems:
        return problems
    ident = data["id"]
    if not isinstance(ident, str) or not ID_PATTERN.match(ident):
        problems.append("id must match l1-... or l4-...")
    elif ident != name:
        problems.append(f"id {ident} does not match file name {name}")
    level = data["level"]
    if level not in REQUIRED_LEVELS:
        problems.append(f"level must be L1 or L4, got {level!r}")
    elif isinstance(ident, str):
        expected = "l1-" if level == "L1" else "l4-"
        if not ident.startswith(expected):
            problems.append(f"id prefix does not match level {level}")
    lesson = data["lesson"]
    lesson_path = None
    if not isinstance(lesson, str) or not re.match(r"^[a-z0-9-]+$", lesson):
        problems.append("lesson must be a slug")
    elif level in REQUIRED_LEVELS:
        candidate = LESSONS / level.lower() / f"{lesson}.md"
        if not candidate.exists():
            problems.append(f"lesson file {candidate.relative_to(ROOT).as_posix()} is missing")
        else:
            lesson_path = candidate
            text = candidate.read_text(encoding="utf-8")
            front = text.split("---", 2)[1] if text.startswith("---") else ""
            if not re.search(rf'^level:\s*"?{level}"?\s*$', front, re.M):
                problems.append(f"lesson {lesson} front matter level is not {level}")
            marker = f'{{{{< parsons name="{ident}" />}}}}'
            if marker not in text:
                problems.append(f"lesson {lesson} does not embed {marker}")
    for key in ("title", "prompt"):
        if not isinstance(data[key], str) or len(data[key].strip()) < 6:
            problems.append(f"{key} must be a non-empty string")
    solution = data["solution"]
    if not isinstance(solution, list) or len(solution) < 3:
        problems.append("solution must have at least 3 lines")
        solution = []
    base_codes = []
    solution_lines = []
    for index, line in enumerate(solution):
        if not isinstance(line, str) or not line.strip():
            problems.append(f"solution line {index + 1} is empty")
            continue
        if "\t" in line or "\n" in line or line != line.rstrip():
            problems.append(f"solution line {index + 1} has tabs, newlines or trailing spaces")
            continue
        lead = len(line) - len(line.lstrip(" "))
        if lead % 4 != 0:
            problems.append(f"solution line {index + 1} indentation is not a multiple of 4 spaces")
            continue
        base = line.lstrip(" ")
        if base in base_codes:
            problems.append(f"solution line {index + 1} duplicates another line: {base}")
        base_codes.append(base)
        solution_lines.append(line)
    distractors = data["distractors"]
    if not isinstance(distractors, list):
        problems.append("distractors must be a list")
        distractors = []
    distractor_codes = []
    for index, item in enumerate(distractors):
        if not isinstance(item, dict):
            problems.append(f"distractor {index + 1} must be an object")
            continue
        for key in ("code", "for", "why"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                problems.append(f"distractor {index + 1} has empty {key}")
        code = item.get("code", "")
        if isinstance(code, str):
            if "\t" in code or "\n" in code or code != code.strip():
                problems.append(f"distractor {index + 1} code must be a single trimmed line")
            elif code in base_codes or code in distractor_codes:
                problems.append(f"distractor {index + 1} code duplicates another block: {code}")
            distractor_codes.append(code)
        target = item.get("for", "")
        if isinstance(target, str) and target not in solution_lines:
            problems.append(f"distractor {index + 1} is not linked to an exact solution line: {target!r}")
        why = item.get("why", "")
        if isinstance(why, str) and len(why.strip()) < 10:
            problems.append(f"distractor {index + 1} why is too short")
    hints = data["hints"]
    if not isinstance(hints, list) or len(hints) < 2:
        problems.append("hints must be a list of at least 2 strings")
    else:
        for index, hint in enumerate(hints):
            if not isinstance(hint, str) or len(hint.strip()) < 8:
                problems.append(f"hint {index + 1} is too short")
    scramble = data["scramble"]
    total = len(solution) + len(distractors)
    if not isinstance(scramble, list) or any(isinstance(value, bool) or not isinstance(value, int) for value in scramble):
        problems.append("scramble must be a list of integers")
    elif sorted(scramble) != list(range(total)):
        problems.append(f"scramble must be a permutation of 0..{total - 1}")
    elif scramble == list(range(total)):
        problems.append("scramble must not start in solved order")
    elif scramble != scramble_for(data):
        problems.append("scramble is not the deterministic scramble for this exercise")
    expect = data.get("expect")
    tests = data.get("tests")
    if expect is not None and (not isinstance(expect, str) or not expect.strip()):
        problems.append("expect must be a non-empty string when present")
    if tests is not None and (not isinstance(tests, str) or not tests.strip()):
        problems.append("tests must be a non-empty string when present")
    if not expect and not tests:
        problems.append("exercise needs expect or tests to verify the solution runs")
    if not problems and lesson_path is not None:
        text = lesson_path.read_text(encoding="utf-8")
        if text.count(f'{{{{< parsons name="{ident}" />}}}}') != 1:
            problems.append(f"lesson {lesson} must embed {ident} exactly once")
    return problems


def check_exercise(name, data):
    problems = []
    source = "\n".join(data.get("solution", []))
    error = validate_source(f"{name}.py", source)
    if error:
        return problems + [f"solution: {error}"]
    tests = data.get("tests") or ""
    if tests:
        error = validate_source(f"{name}-tests.py", source + "\n\n" + tests)
        if error:
            return problems + [f"tests: {error}"]
    workdir = Path(tempfile.mkdtemp(prefix="parsons-"))
    try:
        code, stdout, detail = run_source(workdir, source + "\n")
        if code is None:
            problems.append(f"solution failed: {detail}")
        elif data.get("expect") is not None:
            expected = data["expect"].replace("\r\n", "\n").rstrip("\n")
            actual = stdout.rstrip("\n")
            if actual != expected:
                problems.append(f"solution output mismatch: expected {expected!r}, got {actual!r}")
        if tests:
            code, stdout, detail = run_source(workdir, source + "\n\n" + tests + "\n")
            if code is None:
                problems.append(f"tests failed: {detail}")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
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
    paths = exercise_paths()
    usage = lesson_usages()
    names = [path.stem for path in paths]
    if len(paths) != REQUIRED_COUNT:
        errors.append(f"expected {REQUIRED_COUNT} exercises in data/parsons, found {len(paths)}")
    for name in sorted(set(usage) - set(names)):
        errors.append(f"lesson uses missing parser exercise {name}")
    counts = {"L1": 0, "L4": 0}
    exercises = 0
    ran = 0
    tested = 0
    with_distractors = 0
    distill_total = 0
    hint_total = 0
    lessons = set()
    for path in paths:
        name = path.stem
        try:
            data = load_exercise(path)
        except ValueError as error:
            errors.append(f"{name}: invalid json: {error}")
            continue
        problems = schema_problems(name, data)
        if problems:
            errors.extend(f"{name}: {problem}" for problem in problems)
            continue
        uses = usage.get(name, [])
        if not uses:
            errors.append(f"{name}: not embedded in any lesson")
            continue
        if len(uses) != 1:
            errors.append(f"{name}: embedded {len(uses)} times ({', '.join(uses)})")
            continue
        expected_lesson = f"content/lessons/{data['level'].lower()}/{data['lesson']}.md"
        if uses[0] != expected_lesson:
            errors.append(f"{name}: used in {uses[0]} but lesson field says {expected_lesson}")
            continue
        issues = check_exercise(name, data)
        if issues:
            errors.extend(f"{name}: {issue}" for issue in issues)
            continue
        exercises += 1
        counts[data["level"]] = counts.get(data["level"], 0) + 1
        ran += 1
        if data.get("tests"):
            tested += 1
        if data["distractors"]:
            with_distractors += 1
            distill_total += len(data["distractors"])
        hint_total += len(data["hints"])
        lessons.add(data["lesson"])
    if counts.get("L1", 0) == 0 or counts.get("L4", 0) == 0:
        errors.append("both L1 and L4 need exercises")
    if not errors:
        print(
            f"checked {exercises} parsons exercises (L1 {counts.get('L1', 0)}, L4 {counts.get('L4', 0)}), "
            f"solutions ran {ran}, with tests {tested}, with distractors {with_distractors} ({distill_total} distractors), "
            f"hints {hint_total}, used in {len(lessons)} lessons"
        )
    return errors


def write_scrambles():
    changed = 0
    for path in exercise_paths():
        data = load_exercise(path)
        order = scramble_for(data)
        if data.get("scramble") != order:
            data["scramble"] = order
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
            changed += 1
            print(f"updated scramble: {path.stem}")
    print(f"scrambles updated: {changed}")


def main():
    if "--scramble" in sys.argv:
        write_scrambles()
        return 0
    errors = check_all()
    for error in errors:
        print(error)
    print(f"parsons problems: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
