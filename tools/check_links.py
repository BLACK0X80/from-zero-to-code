import sys
import re
from pathlib import Path
from urllib.parse import urlparse, unquote

sys.stdout.reconfigure(encoding="utf-8")

PUBLIC = Path("public")
BASE = "/from-zero-to-code"

pages = list(PUBLIC.rglob("*.html"))
print("html pages:", len(pages))

targets = set()
for p in PUBLIC.rglob("*"):
    if p.is_file():
        targets.add("/" + p.relative_to(PUBLIC).as_posix())
        if p.name == "index.html":
            targets.add("/" + p.parent.relative_to(PUBLIC).as_posix().rstrip(".") + "/")

HREF = re.compile(r'(?:href|src)="([^"]+)"')

missing_base = {}
broken = {}
for page in pages:
    html = page.read_text(encoding="utf-8", errors="replace")
    for raw in HREF.findall(html):
        if raw.startswith(("http://", "https://", "//", "mailto:", "data:", "javascript:")):
            continue
        if raw.startswith("#"):
            continue
        clean = unquote(raw.split("#")[0].split("?")[0])
        if not clean:
            continue
        if "livereload.js" in clean:
            continue
        if clean.startswith("/"):
            if BASE and not clean.startswith(BASE + "/") and clean != BASE:
                missing_base.setdefault(page.relative_to(PUBLIC).as_posix(), []).append(raw)
                continue
            path = clean[len(BASE):] if BASE else clean
            if not path:
                path = "/"
        else:
            path = "/" + (page.parent.relative_to(PUBLIC).as_posix() + "/" + clean)
            path = re.sub(r"/\./", "/", path)
        if path in targets:
            continue
        if path.endswith("/") and (path + "index.html") in targets:
            continue
        if not path.endswith("/") and (path + "/index.html") in targets:
            continue
        if path.endswith("/index.html") and path[:-10] in targets:
            continue
        broken.setdefault(page.relative_to(PUBLIC).as_posix(), []).append(raw)

print("pages with broken local links:", len(broken))
count = 0
for page, items in broken.items():
    uniq = sorted(set(items))
    count += len(uniq)
    print(f"  {page}")
    for item in uniq[:6]:
        print(f"     {item}")
print("total unique broken:", count)

print("pages with links missing the base path:", len(missing_base))
missing_count = 0
for page, items in sorted(missing_base.items()):
    uniq = sorted(set(items))
    missing_count += len(uniq)
    print(f"  {page}")
    for item in uniq[:6]:
        print(f"     {item}")
print("total unique missing base:", missing_count)

sys.exit(1 if (count or missing_count) else 0)
