import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "content" / "lessons" / "l2"

failed = []
ran = 0
for path in sorted(LESSONS.glob("*.md")):
    if path.name.startswith(("boss", "_")):
        continue
    text = path.read_text(encoding="utf-8")
    m = re.search(r"\{\{< solution >\}\}(.*?)\{\{< /solution >\}\}", text, re.S)
    if not m:
        failed.append(f"{path.name}: no solution block")
        continue
    body = m.group(1)
    for fence in re.findall(r"```python\n(.*?)```", body, re.S):
        code = fence
        tmp = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8")
        tmp.write(code)
        tmp.close()
        try:
            result = subprocess.run([sys.executable, tmp.name], capture_output=True, text=True, encoding="utf-8", timeout=15)
            ran += 1
            if result.returncode != 0:
                failed.append(f"{path.name}: exit {result.returncode}\n{result.stderr.strip()[:300]}")
        except subprocess.TimeoutExpired:
            failed.append(f"{path.name}: timeout")
        finally:
            Path(tmp.name).unlink(missing_ok=True)

print(f"ran {ran} python blocks")
if failed:
    print("\n".join(failed))
    sys.exit(1)
print("all ok")
