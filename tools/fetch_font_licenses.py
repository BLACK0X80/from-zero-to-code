import sys
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

target = Path(__file__).resolve().parent.parent / "static" / "fonts" / "licenses"
target.mkdir(parents=True, exist_ok=True)

fonts = {
    "cairo-OFL.txt": "https://raw.githubusercontent.com/google/fonts/main/ofl/cairo/OFL.txt",
    "handjet-OFL.txt": "https://raw.githubusercontent.com/google/fonts/main/ofl/handjet/OFL.txt",
    "jetbrains-mono-OFL.txt": "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/master/OFL.txt",
}

for name, url in fonts.items():
    with urllib.request.urlopen(url, timeout=30) as response:
        data = response.read().decode("utf-8")
    (target / name).write_text(data, encoding="utf-8", newline="\n")
    print(name, len(data), "chars")
