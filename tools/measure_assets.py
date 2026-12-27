import gzip
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
BASE = "/from-zero-to-code"
REF = re.compile(r'(?:href|src)=(?:"([^"]+)"|([^\s>]+))')


def gz(path):
    return len(gzip.compress(path.read_bytes(), 9))


def local_target(url):
    if not url.startswith(BASE + "/"):
        return None
    clean = url[len(BASE) + 1:].split("?")[0].split("#")[0]
    target = PUBLIC / clean
    return target if target.is_file() else None


def page_rows():
    rows = []
    for page in sorted(PUBLIC.rglob("index.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        css = set()
        js = set()
        for quoted, bare in REF.findall(html):
            target = local_target(quoted or bare)
            if not target:
                continue
            if target.suffix == ".css":
                css.add(target)
            elif target.suffix == ".js":
                js.add(target)
        rows.append(
            {
                "page": page.relative_to(PUBLIC).as_posix(),
                "html_gzip_kb": round(gz(page) / 1024, 1),
                "css_gzip_kb": round(sum(gz(p) for p in css) / 1024, 1),
                "js_gzip_kb": round(sum(gz(p) for p in js) / 1024, 1),
                "css_files": len(css),
                "js_files": len(js),
            }
        )
    return rows


def main():
    rows = page_rows()
    if not rows:
        print("public/ is empty, run hugo --minify first")
        return 1
    print(f"pages: {len(rows)}")
    print(f"css gzip max: {max(r['css_gzip_kb'] for r in rows):.1f} KB")
    print(f"js gzip max: {max(r['js_gzip_kb'] for r in rows):.1f} KB")
    print(f"html gzip max: {max(r['html_gzip_kb'] for r in rows):.1f} KB")
    print("heaviest js pages:")
    for row in sorted(rows, key=lambda r: r["js_gzip_kb"], reverse=True)[:6]:
        print(f"  {row['page']}: js {row['js_gzip_kb']} KB / {row['js_files']} files, css {row['css_gzip_kb']} KB, html {row['html_gzip_kb']} KB")
    print("heaviest css pages:")
    for row in sorted(rows, key=lambda r: r["css_gzip_kb"], reverse=True)[:3]:
        print(f"  {row['page']}: css {row['css_gzip_kb']} KB / {row['css_files']} files")
    out = ROOT / ".lighthouse" / "assets.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"wrote {out.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
