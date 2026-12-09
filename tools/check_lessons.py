import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "content" / "lessons"

BLOCKS = [
    "learn",
    "prereq",
    "warning",
    "quiz",
    "project",
    "interview",
    "summary",
    "again",
    "grandma",
    "bit",
]

HEADINGS = [
    "المشكلة",
    "محاولتك الأولى",
    "التشبيه",
    "الرسمة",
    "التتبع بالإيد",
    "المعنى العلمي",
    "كود",
    "التعقيد",
    "تمارين",
    "بنستخدمه فين في الشغل",
]

EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def check_quiz_radios(text: str, path: Path, errors: list) -> None:
    quiz_body = text.split("{{< quiz", 1)
    if len(quiz_body) < 2:
        return
    body = quiz_body[1].split("{{< /quiz", 1)[0]
    starts = [m.start() for m in re.finditer(r'<div class="quiz__item"', body)]
    if not starts:
        errors.append(f"{path}: no quiz items found")
        return
    bounds = starts + [len(body)]
    used = set()
    for index in range(len(starts)):
        block = body[bounds[index]:bounds[index + 1]]
        names = re.findall(r'<input type="radio" name="([^"]+)"', block)
        if not names:
            errors.append(f"{path} quiz item {index + 1}: no radio inputs")
            continue
        unique = set(names)
        if len(unique) != 1:
            errors.append(f"{path} quiz item {index + 1}: mixed names {sorted(unique)}")
            continue
        name = names[0]
        if name in used:
            errors.append(f"{path} quiz item {index + 1}: duplicate name {name}")
        used.add(name)
        if len(names) != 3:
            errors.append(f"{path} quiz item {index + 1}: {len(names)} options, expected 3")
        answer = re.search(r'<div class="quiz__item" data-answer="(\d+)"', block)
        if not answer or answer.group(1) not in {"1", "2", "3"}:
            errors.append(f"{path} quiz item {index + 1}: bad data-answer")
        values = re.findall(r'data-value="(\d+)"', block)
        if sorted(values) != ["1", "2", "3"]:
            errors.append(f"{path} quiz item {index + 1}: bad data-value set {values}")


def check_lesson(path: Path, errors: list) -> None:
    text = path.read_text(encoding="utf-8")
    is_boss = path.name.startswith("boss-")

    if not text.startswith("---"):
        errors.append(f"{path}: missing front matter")
        return

    front = text.split("---", 2)[1]
    for key in ("title:", "level:", "weight:", "description:"):
        if key not in front:
            errors.append(f"{path}: front matter missing {key}")

    if is_boss:
        if "{{< boss" not in text:
            errors.append(f"{path}: missing boss block")
        if "{{< /boss >}}" not in text:
            errors.append(f"{path}: missing closing tag for boss")
        if text.count("```") % 2 != 0:
            errors.append(f"{path}: odd number of code fences")
        for match in EMOJI.finditer(text):
            errors.append(f"{path}: emoji {match.group(0)!r} at index {match.start()}")
        return

    for block in BLOCKS:
        if "{{< " + block not in text:
            errors.append(f"{path}: missing block {block}")
        if "{{< /" + block + " >}}" not in text:
            errors.append(f"{path}: missing closing tag for {block}")

    for heading in HEADINGS:
        if f"\n## {heading}" not in text:
            errors.append(f"{path}: missing heading '{heading}'")

    if text.count("```") % 2 != 0:
        errors.append(f"{path}: odd number of code fences")

    for match in EMOJI.finditer(text):
        errors.append(f"{path}: emoji {match.group(0)!r} at index {match.start()}")

    check_quiz_radios(text, path, errors)


def main() -> int:
    errors = []
    files = sorted(p for p in LESSONS.glob("l*/*.md") if p.name != "_index.md")
    for path in files:
        check_lesson(path, errors)

    if errors:
        for error in errors:
            print(error)
        print(f"\n{len(errors)} problems in {len(files)} files")
        return 1

    print(f"OK: {len(files)} lessons clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
