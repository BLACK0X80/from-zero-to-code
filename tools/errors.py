import json
import os
import platform
import re
import subprocess
import sys
import tempfile
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "error_examples"
OUTPUT = ROOT / "assets" / "errors" / "errors.json"
RUN_TIMEOUT = 10
MIN_COUNT = 31
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
EXCEPTION_LINE = re.compile(
    r"^([A-Za-z_][A-Za-z0-9_]*(?:Error|Exception|Exit|Iteration|Interrupt|Warning))(?::\s?(.*))?$"
)
FORBIDDEN = re.compile(
    r"\b(os|sys|subprocess|socket|urllib|requests|shutil|ctypes|importlib|__import__|eval|exec|compile)\b"
)


def limited_env():
    env = {"PYTHONIOENCODING": "utf-8"}
    for key in ("SYSTEMROOT", "WINDIR", "PATH", "TEMP", "TMP", "COMSPEC"):
        if key in os.environ:
            env[key] = os.environ[key]
    return env


def run_source(workdir, source):
    if len(source) > 2000:
        return None, "", "snippet is too long"
    if FORBIDDEN.search(source):
        return None, "", "snippet uses a forbidden name"
    try:
        process = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", source],
            cwd=str(workdir),
            env=limited_env(),
            capture_output=True,
            timeout=RUN_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return None, "", f"timeout after {RUN_TIMEOUT}s"
    stdout = process.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")
    stderr = process.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n")
    return process.returncode, stdout, stderr


def exception_line(stderr):
    for raw in reversed(stderr.strip().splitlines()):
        line = raw.strip()
        if not line:
            continue
        match = EXCEPTION_LINE.match(line)
        if match:
            name, detail = match.group(1), match.group(2)
            if detail:
                return f"{name}: {detail}"
            return name
    return ""


def source_paths():
    if not SOURCE.exists():
        return []
    return sorted(SOURCE.glob("*.json"))


def load_sources():
    items = []
    errors = []
    for path in source_paths():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            errors.append(f"{path.name}: invalid json: {error}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.name}: expected an object")
            continue
        data["_file"] = path.name
        items.append(data)
    return items, errors


def schema_problems(item):
    problems = []
    name = item.get("_file", "?")
    for field in ("order", "id", "error", "title", "bad", "good", "explain", "options", "answer"):
        if field not in item:
            problems.append(f"{name}: missing field {field}")
    if problems:
        return problems
    if not isinstance(item["order"], int) or item["order"] < 1:
        problems.append(f"{name}: order must be a positive integer")
    if not isinstance(item["id"], str) or not ID_PATTERN.match(item["id"]):
        problems.append(f"{name}: id must be lowercase words with hyphens")
    elif item["id"] + ".json" != item["_file"]:
        problems.append(f"{name}: file name does not match id {item['id']}")
    for field in ("error", "title", "bad", "good", "explain"):
        if not isinstance(item[field], str) or not item[field].strip():
            problems.append(f"{name}: {field} must be a non-empty string")
    if isinstance(item["error"], str) and not EXCEPTION_LINE.match(item["error"]):
        problems.append(f"{name}: error must be a Python exception name")
    if isinstance(item["bad"], str) and item["bad"] == item.get("good"):
        problems.append(f"{name}: bad and good snippets are identical")
    options = item["options"]
    if not isinstance(options, list) or len(options) != 3:
        problems.append(f"{name}: options must be a list of 3 strings")
    else:
        for index, option in enumerate(options):
            if not isinstance(option, str) or not option.strip():
                problems.append(f"{name}: option {index + 1} must be a non-empty string")
        if len(set(options)) != len(options):
            problems.append(f"{name}: options must be different")
    if not isinstance(item["answer"], int) or not 0 <= item["answer"] <= 2:
        problems.append(f"{name}: answer must be 0, 1 or 2")
    return problems


def capture_item(workdir, item):
    errors = []
    code, stdout, stderr = run_source(workdir, item["bad"])
    if code is None:
        errors.append(f"{item['id']}: bad snippet failed: {stderr}")
        message = ""
    elif code == 0:
        errors.append(f"{item['id']}: bad snippet ran without an error")
        message = ""
    else:
        message = exception_line(stderr)
        if not message:
            errors.append(f"{item['id']}: bad snippet did not print a recognizable exception")
        else:
            expected = item["error"]
            if not (message == expected or message.startswith(expected + ": ")):
                errors.append(f"{item['id']}: expected {expected}, real output gave {message!r}")
    good_code, good_out, good_err = run_source(workdir, item["good"])
    if good_code is None:
        errors.append(f"{item['id']}: good snippet failed: {good_err}")
    elif good_code != 0:
        tail = good_err.strip().splitlines()[-1] if good_err.strip() else f"exit code {good_code}"
        errors.append(f"{item['id']}: good snippet still fails: {tail}")
    return message, errors


def build_records():
    items, errors = load_sources()
    if len(items) < MIN_COUNT:
        errors.append(f"expected at least {MIN_COUNT} errors in data/error_examples, found {len(items)}")
    by_id = {}
    by_order = {}
    for item in items:
        problems = schema_problems(item)
        if problems:
            errors.extend(problems)
            continue
        if item["id"] in by_id:
            errors.append(f"{item['id']}: duplicate id")
            continue
        if item["order"] in by_order:
            errors.append(f"{item['id']}: duplicate order {item['order']}")
            continue
        by_id[item["id"]] = item
        by_order[item["order"]] = item
    expected_order = list(range(1, len(by_order) + 1))
    if sorted(by_order) != expected_order:
        errors.append("order values must run from 1 to the number of errors without gaps")
    records = []
    seen_messages = {}
    workdir = Path(tempfile.mkdtemp())
    try:
        for order in sorted(by_order):
            item = by_order[order]
            message, item_errors = capture_item(workdir, item)
            errors.extend(item_errors)
            if not message:
                continue
            key = message
            if key in seen_messages:
                errors.append(f"{item['id']}: same message as {seen_messages[key]}: {message!r}")
            seen_messages[key] = item["id"]
            records.append(
                {
                    "order": order,
                    "id": item["id"],
                    "error": item["error"],
                    "message": message,
                    "title": item["title"],
                    "explain": item["explain"],
                    "bad": item["bad"],
                    "good": item["good"],
                    "options": item["options"],
                    "answer": item["answer"],
                }
            )
    finally:
        for leftover in workdir.iterdir():
            if leftover.is_dir():
                for child in leftover.iterdir():
                    child.unlink()
                leftover.rmdir()
            else:
                leftover.unlink()
        workdir.rmdir()
    document = {"python": platform.python_version(), "count": len(records), "errors": records}
    return document, errors


def serialize(document):
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def generate_all():
    document, errors = build_records()
    if errors:
        for error in errors:
            print("FAIL " + error)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(serialize(document), encoding="utf-8", newline="\n")
    size = len(OUTPUT.read_bytes())
    print(
        f"wrote {document['count']} error examples to assets/errors/errors.json "
        f"(python {document['python']}, {size} bytes), messages copied from real output"
    )
    return 0


def check_all():
    errors = []
    if not OUTPUT.exists():
        errors.append("assets/errors/errors.json is missing")
        return errors
    text = OUTPUT.read_text(encoding="utf-8")
    try:
        recorded = json.loads(text)
    except ValueError as error:
        errors.append(f"assets/errors/errors.json: invalid json: {error}")
        return errors
    document, build_errors = build_records()
    errors.extend(build_errors)
    if errors:
        return errors
    if recorded.get("python") != document["python"]:
        left = dict(recorded)
        left["python"] = document["python"]
        if left != document:
            errors.append("regenerated errors differ from assets/errors/errors.json")
        else:
            print(
                f"ok errors: same content (recorded on python {recorded.get('python')}, "
                f"checked on {document['python']})"
            )
    elif recorded != document:
        errors.append("regenerated errors differ from assets/errors/errors.json")
    elif serialize(recorded) != text:
        errors.append("assets/errors/errors.json formatting is not canonical")
    options = sum(len(item["options"]) for item in document["errors"])
    print(
        f"checked {document['count']} errors, messages match real output on python {document['python']}, "
        f"fixes ran {document['count']}, quiz options {options}"
    )
    return errors


def main():
    if "--check" in sys.argv:
        errors = check_all()
        for error in errors:
            print("FAIL " + error)
        print(f"errors problems: {len(errors)}")
        return 1 if errors else 0
    return generate_all()


if __name__ == "__main__":
    sys.exit(main())
