import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

root = Path(__file__).resolve().parent.parent
text = (root / "data" / "levels.yaml").read_text(encoding="utf-8")
blocks = re.split(r"(?m)^- id: ", text)
if blocks and not blocks[0].strip().startswith("id"):
    blocks = blocks[1:]

total = 0
for block in blocks:
    level_id = block.split("\n", 1)[0].strip()
    lessons_part = block.split("lessons:", 1)[1] if "lessons:" in block else ""
    slugs = re.findall(r'- slug: "([^"]+)"', lessons_part)
    total += len(slugs)
    folder = root / "content" / "lessons" / level_id.lower()
    files = {p.stem for p in folder.glob("*.md") if p.name != "_index.md"}
    missing = [slug for slug in slugs if slug not in files]
    extra = sorted(files - set(slugs))
    print(level_id, "yaml", len(slugs), "files", len(files), "missing", missing, "extra", extra)

print("total yaml", total)
