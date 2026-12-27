import functools
import http.server
import json
import sys
import threading
from pathlib import Path
from urllib.parse import unquote

sys.stdout.reconfigure(encoding="utf-8")

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
BASE = "/from-zero-to-code"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def translate_path(self, path):
        plain = unquote(path.split("?", 1)[0].split("#", 1)[0])
        if plain == BASE:
            plain = "/"
        elif plain.startswith(BASE + "/"):
            plain = plain[len(BASE):]
        return super().translate_path(plain)


handler = functools.partial(Quiet, directory=str(PUBLIC))
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

SCRIPT = """
() => new Promise(resolve => {
  requestAnimationFrame(() => requestAnimationFrame(() => {
    const frames = performance.getEntriesByType('long-animation-frame') || [];
    let style = 0, dur = 0, scripts = 0, forced = 0;
    const who = [];
    frames.forEach(f => {
      dur += f.duration;
      if (f.styleAndLayoutStart) style += f.startTime + f.duration - f.styleAndLayoutStart;
      (f.scripts || []).forEach(s => {
        scripts += s.duration;
        forced += s.forcedStyleAndLayoutDuration || 0;
        who.push((s.sourceURL || '').split('/').pop().split('.')[0] + ':' + Math.round(s.duration));
      });
    });
    resolve({style: Math.round(style), dur: Math.round(dur), scripts: Math.round(scripts), forced: Math.round(forced), who});
  }));
})
"""

PAGES = (
    ("home", ""),
    ("lesson", "lessons/l4/big-o/"),
    ("map", "map/"),
    ("games", "games/"),
)

with sync_playwright() as driver:
    browser = driver.chromium.launch(args=["--no-sandbox"])
    for label, path in PAGES:
        for attempt in range(1, 4):
            context = browser.new_context(viewport={"width": 412, "height": 823})
            page = context.new_page()
            cdp = context.new_cdp_session(page)
            cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
            page.goto(f"http://127.0.0.1:{port}{BASE}/{path}", wait_until="load")
            page.wait_for_timeout(2000)
            data = page.evaluate(SCRIPT)
            print(f"{label:7} run{attempt} loaf={data['dur']:5} scriptJSTime={data['scripts']:5} forcedLayout={data['forced']:5} styleAndLayoutOfPage={data['style']:5} {data['who']}")
            context.close()
    browser.close()
server.shutdown()
