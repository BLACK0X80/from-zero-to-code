import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SKIP_DIRS = {".git", "public", "themes", "resources", "node_modules"}
TEXT_EXT = {".md", ".html", ".yaml", ".yml", ".toml", ".js", ".css", ".json", ".txt"}

ALLOWED = set("\u2190\u2191\u2192\u2193\u2194\u2195\u21b5\u21d2\u21d0\u2264\u2265\u2260\u00d7\u00f7\u00b1"
              "\u2212\u221e\u221a\u2211\u222b\u2202\u2261\u2248\u00b0\u2032\u2033\u2026\u00ab\u00bb"
              "\u2013\u2014\u2018\u2019\u201c\u201d\u276f\u2713\u2717\u2022\u00b7\u2500\u2502\u250c\u2510"
              "\u2514\u2518\u251c\u2524\u252c\u2534\u253c\u25b2\u25b6\u25bc\u25c0\u25a0\u25a1\u25cf"
              "\u03a3\u03b1\u03b2\u03b3\u03b4\u03b8\u03bb\u03bc\u03c0\u03c3\u03c6\u03c9\u03a9\u0394"
              "\u222a\u2229\u2208\u2209\u2282\u2286\u2205\u00ac\u2227\u2228\u2192\u2080\u2081\u2082"
              "\u2083\u2099\u207f\u00b2\u00b3\u2074\u2075\u00bd\u00bc"
              "\u211d\u220e\u2218\u25b3\u21c4\u2572\u2571\u2573")

emoji = []
persian = []
PERSIAN = {"\u06a9", "\u06cc", "\u06c1", "\u06be"}

for path in Path(".").rglob("*"):
    if any(part in SKIP_DIRS for part in path.parts):
        continue
    if not path.is_file() or path.suffix.lower() not in TEXT_EXT:
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    for index, line in enumerate(text.splitlines(), 1):
        for char in line:
            code = ord(char)
            if code < 0x2000:
                continue
            if char in ALLOWED:
                continue
            if 0x2070 <= code <= 0x209F:
                continue
            if 0x20A0 <= code <= 0x20BF:
                continue
            cat = unicodedata.category(char)
            if 0x0600 <= code <= 0x06FF or 0x0750 <= code <= 0x077F or 0xFB50 <= code <= 0xFEFF:
                continue
            emoji.append((str(path), index, char, hex(code), cat))
        for bad in PERSIAN:
            if bad in line:
                persian.append((str(path), index, line.strip()[:60]))

print("unexpected symbol hits:", len(emoji))
for item in emoji[:30]:
    print("  ", item)
print("persian hits:", len(persian))
for item in persian[:10]:
    print("  ", item)
