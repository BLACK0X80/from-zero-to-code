import html
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "content" / "lessons"
GLOSSARY = ROOT / "data" / "glossary.yaml"
CARDS = ROOT / "assets" / "review" / "cards.json"
VERSION = 1
LEVELS = {"L0": 0, "L1": 1, "L2": 2, "L3": 3, "L4": 4, "L5": 5, "L6": 6}
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
TERM_LINE = re.compile(r'^- term:\s*"(.*)"\s*$')
FIELD_LINE = re.compile(r'^\s+(en|def|level):\s*"(.*)"\s*$')
QUIZ_BLOCK = re.compile(r"\{\{<\s*quiz(?:\s+[^>]*)?>\}\}(.*?)\{\{<\s*/quiz\s*>\}\}", re.S)
ITEM_START = re.compile(r'<div class="quiz__item"')
ANSWER_ATTR = re.compile(r'data-answer="([^"]+)"')
QUESTION = re.compile(r'<p class="quiz__question">(.*?)</p>', re.S)
OPTION = re.compile(
    r'<label class="quiz__option" data-value="([^"]+)">.*?<span>(.*?)</span></label>', re.S
)
EXPLAIN = re.compile(r'<p class="quiz__explain">(.*?)</p>', re.S)
ALLOWED_TAG = re.compile(r"</?code>")


def inline(text):
    value = " ".join(str(text).split())
    if not value:
        raise ValueError("empty inline text")
    if value.count("`") % 2:
        raise ValueError(f"unbalanced backticks: {value[:80]}")
    parts = html.escape(value, quote=False).split("`")
    out = []
    for index, part in enumerate(parts):
        if index % 2:
            out.append(f"<code>{part}</code>")
        else:
            out.append(part)
    rendered = "".join(out)
    stripped = ALLOWED_TAG.sub("", rendered)
    if "<" in stripped or ">" in stripped or "`" in rendered or "</script" in rendered.lower():
        raise ValueError(f"unexpected markup in text: {rendered[:80]}")
    return rendered


def front_value(front, key, quoted=False):
    if quoted:
        match = re.search(rf'^{key}:\s*"(.*)"\s*$', front, re.M)
    else:
        match = re.search(rf"^{key}:\s*(\S+)\s*$", front, re.M)
    if not match:
        raise ValueError(f"missing front matter field {key}")
    return match.group(1)


def glossary_cards():
    cards = []
    current = None
    for line in GLOSSARY.read_text(encoding="utf-8").splitlines():
        term = TERM_LINE.match(line)
        if term:
            if current:
                cards.append(current)
            current = {"term": term.group(1)}
            continue
        if current is None:
            continue
        field = FIELD_LINE.match(line)
        if field:
            current[field.group(1)] = field.group(2)
    if current:
        cards.append(current)
    result = []
    seen = set()
    for item in cards:
        for key in ("term", "en", "def", "level"):
            if not item.get(key):
                raise ValueError(f"glossary entry missing {key}: {item}")
        if item["level"] not in LEVELS:
            raise ValueError(f"glossary entry has bad level: {item}")
        slug = re.sub(r"[^a-z0-9]+", "-", item["en"].lower()).strip("-")
        card_id = f"glossary-{slug}"
        if card_id in seen:
            raise ValueError(f"duplicate glossary id: {card_id}")
        seen.add(card_id)
        result.append(
            {
                "id": card_id,
                "kind": "glossary",
                "level": item["level"],
                "lesson": "",
                "topic": "",
                "question": inline(f"إيه معنى «{item['term']}»؟"),
                "answer": inline(item["def"]),
                "explain": inline(f"بالإنجليزي: {item['en']}"),
            }
        )
    return result


def lesson_info(path):
    text = path.read_text(encoding="utf-8")
    match = FRONT.match(text)
    if not match:
        raise ValueError(f"{path}: missing front matter")
    front = match.group(1)
    level = front_value(front, "level").strip('"')
    title = front_value(front, "title", quoted=True)
    weight = int(front_value(front, "weight"))
    return {
        "path": path,
        "stem": path.stem,
        "text": text,
        "level": level,
        "title": title,
        "weight": weight,
    }


def quiz_cards():
    lessons = [lesson_info(path) for path in LESSONS.glob("*/*.md") if path.name != "_index.md"]
    lessons.sort(key=lambda item: (LEVELS.get(item["level"], 99), item["weight"], item["stem"]))
    result = []
    used_lessons = 0
    for lesson in lessons:
        blocks = QUIZ_BLOCK.findall(lesson["text"])
        lesson_cards = []
        for block in blocks:
            starts = [match.start() for match in ITEM_START.finditer(block)]
            bounds = starts + [len(block)]
            for index in range(len(starts)):
                chunk = block[bounds[index]:bounds[index + 1]]
                answer = ANSWER_ATTR.search(chunk)
                question = QUESTION.search(chunk)
                explain = EXPLAIN.search(chunk)
                if not answer or not question or not explain:
                    raise ValueError(f"{lesson['stem']}: malformed quiz item")
                options = OPTION.findall(chunk)
                if len(options) != 3:
                    raise ValueError(f"{lesson['stem']}: quiz item has {len(options)} options")
                correct = [text for value, text in options if value == answer.group(1)]
                if len(correct) != 1:
                    raise ValueError(f"{lesson['stem']}: answer {answer.group(1)} not found")
                number = len(lesson_cards) + 1
                lesson_cards.append(
                    {
                        "id": f"quiz-{lesson['stem']}-{number}",
                        "kind": "quiz",
                        "level": lesson["level"],
                        "lesson": lesson["stem"],
                        "topic": lesson["title"],
                        "question": inline(question.group(1)),
                        "answer": inline(correct[0]),
                        "explain": inline(explain.group(1)),
                    }
                )
        if lesson_cards:
            used_lessons += 1
            result.extend(lesson_cards)
    return result, used_lessons


def build():
    glossary = glossary_cards()
    quiz, lesson_count = quiz_cards()
    cards = glossary + quiz
    counts = {
        "total": len(cards),
        "glossary": len(glossary),
        "quiz": len(quiz),
        "lessons": lesson_count,
    }
    payload = {"version": VERSION, "counts": counts, "cards": cards}
    return payload


def serialize(payload):
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def schema_problems(payload):
    errors = []
    if not isinstance(payload, dict) or payload.get("version") != VERSION:
        return ["bad version"]
    cards = payload.get("cards")
    counts = payload.get("counts")
    if not isinstance(cards, list) or not isinstance(counts, dict):
        return ["missing cards or counts"]
    if len(cards) != counts.get("total"):
        errors.append("counts.total does not match cards length")
    seen = set()
    kinds = {"glossary": 0, "quiz": 0}
    lessons = {}
    for card in cards:
        if not isinstance(card, dict):
            errors.append("card is not an object")
            continue
        card_id = card.get("id", "")
        if not card_id or card_id in seen:
            errors.append(f"bad or duplicate id: {card_id!r}")
        seen.add(card_id)
        kind = card.get("kind")
        if kind not in kinds:
            errors.append(f"{card_id}: bad kind {kind!r}")
            continue
        kinds[kind] += 1
        for field in ("level", "question", "answer", "explain"):
            if not isinstance(card.get(field), str) or not card[field].strip():
                errors.append(f"{card_id}: empty {field}")
        if card.get("level") not in LEVELS:
            errors.append(f"{card_id}: bad level {card.get('level')!r}")
        if kind == "quiz":
            lesson = card.get("lesson", "")
            if not lesson or not card.get("topic"):
                errors.append(f"{card_id}: quiz card missing lesson or topic")
            lessons[lesson] = lessons.get(lesson, 0) + 1
        for field in ("question", "answer", "explain"):
            value = card.get(field, "")
            if isinstance(value, str):
                stripped = ALLOWED_TAG.sub("", value)
                if "<" in stripped or ">" in stripped or "`" in value:
                    errors.append(f"{card_id}: unsafe inline markup in {field}")
    if kinds["glossary"] != counts.get("glossary"):
        errors.append("counts.glossary mismatch")
    if kinds["quiz"] != counts.get("quiz"):
        errors.append("counts.quiz mismatch")
    if len(lessons) != counts.get("lessons"):
        errors.append("counts.lessons mismatch")
    return errors


def check_all():
    errors = []
    try:
        payload = build()
    except ValueError as error:
        return [f"cannot build review cards: {error}"]
    errors.extend(schema_problems(payload))
    expected = serialize(payload)
    if not CARDS.exists():
        errors.append("assets/review/cards.json is missing, run python tools/review.py")
    else:
        actual = CARDS.read_text(encoding="utf-8")
        if actual != expected:
            errors.append("assets/review/cards.json is out of date, run python tools/review.py")
    if not errors:
        counts = payload["counts"]
        print(
            f"checked {counts['total']} review cards (glossary {counts['glossary']}, "
            f"quiz {counts['quiz']} from {counts['lessons']} lessons), ids unique, data matches source"
        )
    return errors


def main():
    args = sys.argv[1:]
    if "--check" in args:
        errors = check_all()
        if errors:
            for error in errors:
                print(error)
            print(f"review problems: {len(errors)}")
            return 1
        print("review problems: 0")
        return 0
    try:
        payload = build()
    except ValueError as error:
        print(f"cannot build review cards: {error}")
        return 1
    errors = schema_problems(payload)
    if errors:
        for error in errors:
            print(error)
        print(f"review problems: {len(errors)}")
        return 1
    CARDS.parent.mkdir(parents=True, exist_ok=True)
    CARDS.write_text(serialize(payload), encoding="utf-8", newline="\n")
    counts = payload["counts"]
    print(
        f"wrote {counts['total']} review cards to assets/review/cards.json "
        f"(glossary {counts['glossary']}, quiz {counts['quiz']} from {counts['lessons']} lessons)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
