import sys
import re
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

FENCE = "```"

C_LIKE = {"c", "cpp", "c++", "java", "js", "javascript", "ts", "typescript", "cs", "csharp", "go", "rust", "php", "swift", "kotlin"}
HASH_LIKE = {"python", "py", "bash", "sh", "shell", "yaml", "yml", "toml", "ruby", "r", "sql"}

findings = []

for path in Path("content").rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    inside = False
    lang = ""
    for index, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith(FENCE):
            if not inside:
                inside = True
                lang = stripped[3:].strip().lower().split()[0] if stripped[3:].strip() else ""
            else:
                inside = False
                lang = ""
            continue
        if not inside or not lang:
            continue
        target = stripped
        if not target:
            continue
        if lang in C_LIKE and (target.startswith("//") or target.startswith("/*")):
            findings.append((str(path), index, lang, target[:80]))
        elif lang in HASH_LIKE and target.startswith("#") and not target.startswith("#!") and not target.startswith("#include"):
            findings.append((str(path), index, lang, target[:80]))
        elif lang == "html" and target.startswith("<!--"):
            findings.append((str(path), index, lang, target[:80]))
        elif lang in ("text", "plain") and re.search(r"\s{2,}#\s", target):
            findings.append((str(path), index, lang, target[:80]))

print("comment findings:", len(findings))
for item in findings[:60]:
    print(item)
