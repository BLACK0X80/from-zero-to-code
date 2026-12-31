import functools
import gzip
import hashlib
import http.server
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import unquote

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
LESSONS = CONTENT / "lessons"
PUBLIC = ROOT / "public"
SOURCES = ROOT / "sources.md"
EXCEPTIONS = ROOT / "tools" / "audit_exceptions.json"

BASE = "/from-zero-to-code"
BLOCK_TIMEOUT = 20
BUDGET_CSS = 20
BUDGET_JS_PAGE = 12
BUDGET_JS_INTERACTIVE = 25
BUDGET_HTML = 25
TIMINGS = []
FAST = False
FULL = False
SKIP_DIRS = {".git", ".lighthouse", "public", "resources", "themes", "node_modules", "static", "__pycache__"}
TEXT_EXT = {".md", ".html", ".yaml", ".yml", ".toml", ".js", ".css", ".json"}
PY_LANGS = {"python", "py"}
C_LIKE = {"c", "cpp", "c++", "java", "js", "javascript", "ts", "typescript", "cs", "csharp", "go", "rust", "php", "swift", "kotlin"}
HASH_LIKE = {"python", "py", "bash", "sh", "shell", "yaml", "yml", "toml", "ruby", "r", "sql"}

ALLOWED_SYMBOLS = set(
    "\u2190\u2191\u2192\u2193\u2194\u2195\u21b5\u21d2\u21d0\u2264\u2265\u2260\u00d7\u00f7\u00b1"
    "\u2212\u221e\u221a\u2211\u222b\u2202\u2261\u2248\u00b0\u2032\u2033\u2026\u00ab\u00bb"
    "\u2013\u2014\u2018\u2019\u201c\u201d\u276f\u2713\u2717\u2022\u00b7\u2500\u2502\u250c\u2510"
    "\u2514\u2518\u251c\u2524\u252c\u2534\u253c\u25b2\u25b6\u25bc\u25c0\u25a0\u25a1\u25cf"
    "\u03a3\u03b1\u03b2\u03b3\u03b4\u03b8\u03bb\u03bc\u03c0\u03c3\u03c6\u03c9\u03a9\u0394"
    "\u222a\u2229\u2208\u2209\u2282\u2286\u2205\u00ac\u2227\u2228\u2192\u2080\u2081\u2082"
    "\u2083\u2099\u207f\u00b2\u00b3\u2074\u2075\u00bd\u00bc"
    "\u211d\u220e\u2218\u25b3\u21c4\u2572\u2571\u2573"
)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
FENCE = re.compile(r"^```(\S*)")

problems = []


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        return


class ThreadingHTTPServer(http.server.ThreadingHTTPServer):
    daemon_threads = True


class BaseHandler(QuietHandler):
    def translate_path(self, path):
        plain = unquote(path.split("?", 1)[0].split("#", 1)[0])
        if plain == BASE:
            plain = "/"
        elif plain.startswith(BASE + "/"):
            plain = plain[len(BASE):]
        return super().translate_path(plain)


def fail(check, message):
    problems.append((check, message))


class Stage:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *exc):
        TIMINGS.append((self.name, time.perf_counter() - self.start))
        return False


def lesson_files():
    for path in sorted(LESSONS.rglob("*.md")):
        if path.name == "_index.md":
            continue
        yield path


def python_blocks(text):
    blocks = []
    lines = text.splitlines()
    inside = False
    lang = ""
    start = 0
    body = []
    for index, line in enumerate(lines):
        match = FENCE.match(line.strip())
        if match and not inside:
            inside = True
            lang = match.group(1).strip().lower()
            start = index + 1
            body = []
            continue
        if line.strip().startswith("```") and inside:
            if lang in PY_LANGS and body:
                blocks.append((start, "\n".join(body)))
            inside = False
            lang = ""
            continue
        if inside:
            body.append(line)
    return blocks


def check_further_reading_and_solutions():
    for path in lesson_files():
        text = path.read_text(encoding="utf-8")
        if "## للاستزادة" not in text:
            fail("further-reading", f"{path.relative_to(ROOT).as_posix()}: no للاستزادة section")
        if "## تمارين" in text and "{{< solution >}}" not in text:
            fail("solution", f"{path.relative_to(ROOT).as_posix()}: exercises without a solution block")


def load_exceptions():
    if not EXCEPTIONS.exists():
        return {}
    data = json.loads(EXCEPTIONS.read_text(encoding="utf-8"))
    return {item["key"]: item for item in data.get("exceptions", [])}


def check_exception_reasons():
    data = json.loads(EXCEPTIONS.read_text(encoding="utf-8")) if EXCEPTIONS.exists() else {}
    items = data.get("exceptions", [])
    missing = [
        item.get("key", "(no key)")
        for item in items
        if not isinstance(item.get("reason"), str) or len(item["reason"].strip()) < 15
    ]
    print(f"exceptions: {len(items)} total, {len(missing)} without a written reason")
    for key in missing:
        print(f"   no reason: {key}")
    if "auto" in data.get("note", "").lower():
        fail("exceptions", "audit_exceptions.json note still mentions automatic classification")
    for item in items:
        reason = item.get("reason", "")
        if "auto" in reason.lower() or "تلقائي" in reason:
            fail("exceptions", f"exception uses automatic classification wording: {item.get('key', '?')}")


def block_key(relative, code):
    digest = hashlib.sha1(code.strip().encode("utf-8")).hexdigest()[:8]
    first = next((line.strip() for line in code.splitlines() if line.strip()), "")
    return f"{relative}::{first}::{digest}"


def check_python_blocks():
    exceptions = load_exceptions()
    matched = set()
    skipped = 0
    long_skipped = 0
    for path in lesson_files():
        relative = path.relative_to(ROOT).as_posix()
        blocks = python_blocks(path.read_text(encoding="utf-8"))
        if not blocks:
            continue
        workdir = Path(tempfile.mkdtemp(prefix="audit-"))
        accumulated = []
        for line, code in blocks:
            key = block_key(relative, code)
            entry = exceptions.get(key)
            if entry:
                matched.add(key)
            if entry and entry.get("skip"):
                accumulated = []
                skipped += 1
                continue
            if "input(" in code:
                continue
            if FAST:
                continue
            if entry and isinstance(entry.get("timeout"), int) and not FULL:
                accumulated = []
                long_skipped += 1
                continue
            accumulated.append(code)
            script = workdir / "snippet.py"
            script.write_text("\n".join(accumulated) + "\n", encoding="utf-8", newline="\n")
            timeout = BLOCK_TIMEOUT
            if entry and isinstance(entry.get("timeout"), int):
                timeout = entry["timeout"]
            started = time.perf_counter()
            try:
                run = subprocess.run(
                    [sys.executable, "-X", "utf8", str(script)],
                    capture_output=True, text=True, encoding="utf-8", errors="replace",
                    timeout=timeout, cwd=str(workdir),
                )
                ok = run.returncode == 0
                detail = ""
                if not ok:
                    lines = (run.stderr or "").strip().splitlines()
                    detail = lines[-1] if lines else f"exited with code {run.returncode}"
            except subprocess.TimeoutExpired:
                ok = False
                detail = f"timeout after {timeout}s"
            elapsed = time.perf_counter() - started
            if elapsed > 3:
                print(f"slow block {elapsed:.1f}s: {relative}:{line}")
            if ok:
                continue
            if entry:
                accumulated = []
                continue
            fail("python", f"{relative}:{line}: {detail}")
            accumulated = []
    if not FAST:
        print(f"python blocks run, {skipped} skipped by exception, {long_skipped} slow benchmarks left for --full")
    for key in exceptions:
        if key not in matched:
            fail("python-exception", f"exception no longer matches any block, update or delete it: {key}")


def check_comments_and_symbols():
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXT:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in {"audit_exceptions.json"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        relative = path.relative_to(ROOT).as_posix()
        for index, line in enumerate(text.splitlines(), 1):
            for char in line:
                if char in ALLOWED_SYMBOLS:
                    continue
                if EMOJI.match(char) or "\U0001F000" <= char <= "\U0001FAFF":
                    fail("emoji", f"{relative}:{index}: {char!r}")
        if path.suffix.lower() != ".md" or not relative.startswith("content/"):
            continue
        inside = False
        lang = ""
        for index, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            match = FENCE.match(stripped)
            if match and not inside:
                inside = True
                lang = match.group(1).strip().lower()
                continue
            if stripped.startswith("```") and inside:
                inside = False
                lang = ""
                continue
            if not inside or not lang or not stripped:
                continue
            if lang in C_LIKE and (stripped.startswith("//") or stripped.startswith("/*")):
                fail("comment", f"{relative}:{index}: {stripped[:70]}")
            elif lang in HASH_LIKE and stripped.startswith("#") and not stripped.startswith("#!") and not stripped.startswith("#include"):
                fail("comment", f"{relative}:{index}: {stripped[:70]}")
            elif lang == "html" and stripped.startswith("<!--"):
                fail("comment", f"{relative}:{index}: {stripped[:70]}")
            elif lang in ("text", "plain") and re.search(r"\s{2,}#\s", stripped):
                fail("comment", f"{relative}:{index}: {stripped[:70]}")


def git_dates():
    try:
        run = subprocess.run(
            ["git", "log", "--format=%ad", "--date=short"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT),
        )
    except OSError:
        return None, None
    if run.returncode != 0:
        return None, None
    dates = [line.strip() for line in run.stdout.splitlines() if line.strip()]
    if not dates:
        return None, None
    return min(dates), max(dates)


def check_dates():
    first, _ = git_dates()
    if not first:
        fail("dates", "could not read git history for the first commit date")
        return
    first_date = date.fromisoformat(first)
    today = date.today()
    for path in lesson_files():
        text = path.read_text(encoding="utf-8")
        match = re.search(r"^date:\s*(\S+)", text, re.M)
        if not match:
            fail("dates", f"{path.relative_to(ROOT).as_posix()}: no date field")
            continue
        try:
            value = date.fromisoformat(match.group(1))
        except ValueError:
            fail("dates", f"{path.relative_to(ROOT).as_posix()}: unreadable date {match.group(1)}")
            continue
        if value > today:
            fail("dates", f"{path.relative_to(ROOT).as_posix()}: {value} is in the future")
        if value < first_date:
            fail("dates", f"{path.relative_to(ROOT).as_posix()}: {value} is before the first commit {first_date}")


def check_sources():
    if not SOURCES.exists():
        fail("sources", "sources.md is missing")
        return
    text = SOURCES.read_text(encoding="utf-8")
    for phrase in ("تاريخ الفتح", "الجزء المقروء"):
        if phrase in text:
            fail("sources", f"sources.md still contains {phrase}")


def check_traces():
    path = ROOT / "tools" / "trace.py"
    if not path.exists():
        fail("traces", "tools/trace.py is missing")
        return
    spec = importlib.util.spec_from_file_location("trace_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for error in module.check_all():
        fail("traces", error)


def check_parsons():
    path = ROOT / "tools" / "parsons.py"
    if not path.exists():
        fail("parsons", "tools/parsons.py is missing")
        return
    spec = importlib.util.spec_from_file_location("parsons_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for error in module.check_all():
        fail("parsons", error)


def check_review():
    path = ROOT / "tools" / "review.py"
    if not path.exists():
        fail("review", "tools/review.py is missing")
        return
    spec = importlib.util.spec_from_file_location("review_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for error in module.check_all():
        fail("review", error)
    cards_path = ROOT / "assets" / "review" / "cards.json"
    if not cards_path.exists():
        return
    data = json.loads(cards_path.read_text(encoding="utf-8"))
    lessons = {p.stem for p in (ROOT / "content" / "lessons").glob("*/*.md") if p.name != "_index.md"}
    for card in data.get("cards", []):
        if card.get("kind") == "quiz" and card.get("lesson") not in lessons:
            fail("review", f"{card.get('id')}: lesson {card.get('lesson')!r} not found in content/lessons")
    layout_path = ROOT / "layouts" / "review" / "list.html"
    if not layout_path.exists() or "data-review-app" not in layout_path.read_text(encoding="utf-8"):
        fail("review", "layouts/review/list.html is missing data-review-app")
    config = (ROOT / "hugo.toml").read_text(encoding="utf-8")
    if 'url = "/review/"' not in config:
        fail("review", "hugo.toml nav does not link to /review/")


def check_fade():
    path = ROOT / "tools" / "fade.py"
    if not path.exists():
        fail("fade", "tools/fade.py is missing")
        return
    spec = importlib.util.spec_from_file_location("fade_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for error in module.check_all():
        fail("fade", error)
    shortcode_path = ROOT / "layouts" / "_shortcodes" / "fade.html"
    if not shortcode_path.exists():
        fail("fade", "layouts/_shortcodes/fade.html is missing")
        return
    shortcode = shortcode_path.read_text(encoding="utf-8")
    for marker in ("data-fade", "data-fade-stage", "data-fade-reveal", "data-fade-status", "<noscript>"):
        if marker not in shortcode:
            fail("fade", f"layouts/_shortcodes/fade.html is missing {marker}")
    scripts = (ROOT / "layouts" / "_partials" / "site-scripts.html").read_text(encoding="utf-8")
    if "js/fade.js" not in scripts:
        fail("fade", "layouts/_partials/site-scripts.html does not load js/fade.js")
    js_path = ROOT / "assets" / "js" / "fade.js"
    if not js_path.exists():
        fail("fade", "assets/js/fade.js is missing")
    else:
        js = js_path.read_text(encoding="utf-8")
        for marker in ("data-fade-reveal", "data-fade-hidden", "hidden = true", "focus()"):
            if marker not in js:
                fail("fade", f"assets/js/fade.js is missing {marker}")


def check_errors():
    path = ROOT / "tools" / "errors.py"
    if not path.exists():
        fail("errors", "tools/errors.py is missing")
        return
    spec = importlib.util.spec_from_file_location("errors_tools", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for error in module.check_all():
        fail("errors", error)
    output_path = ROOT / "assets" / "errors" / "errors.json"
    if not output_path.exists():
        return
    try:
        data = json.loads(output_path.read_text(encoding="utf-8"))
    except ValueError:
        return
    if int(data.get("count", 0)) <= 30:
        fail("errors", f"expected more than 30 errors, found {data.get('count', 0)}")
    if not data.get("python"):
        fail("errors", "assets/errors/errors.json has no python version")
    layout_path = ROOT / "layouts" / "errors" / "list.html"
    if not layout_path.exists():
        fail("errors", "layouts/errors/list.html is missing")
        return
    layout = layout_path.read_text(encoding="utf-8")
    if "data-errors-app" not in layout or "data-errors-input" not in layout:
        fail("errors", "layouts/errors/list.html is missing search markers")
    scripts = (ROOT / "layouts" / "_partials" / "site-scripts.html").read_text(encoding="utf-8")
    if "js/errors.js" not in scripts:
        fail("errors", "layouts/_partials/site-scripts.html does not load js/errors.js")
    footer = (ROOT / "layouts" / "_partials" / "footer.html").read_text(encoding="utf-8")
    if 'href="{{ "errors/" | relLangURL }}"' not in footer:
        fail("errors", "layouts/_partials/footer.html has no link to /errors/")


def check_links():
    if not PUBLIC.exists():
        fail("links", "public/ is missing, run hugo --minify first")
        return
    targets = set()
    for path in PUBLIC.rglob("*"):
        if path.is_file():
            targets.add("/" + path.relative_to(PUBLIC).as_posix())
            if path.name == "index.html":
                targets.add("/" + path.parent.relative_to(PUBLIC).as_posix() + "/")
    href = re.compile(r'(?:href|src)="([^"]+)"')
    broken = 0
    for page in PUBLIC.rglob("*.html"):
        html = page.read_text(encoding="utf-8", errors="replace")
        for raw in href.findall(html):
            if raw.startswith(("http://", "https://", "//", "mailto:", "data:", "javascript:", "#")):
                continue
            clean = unquote(raw.split("#")[0].split("?")[0])
            if not clean or "livereload.js" in clean:
                continue
            if clean.startswith("/"):
                if BASE and not clean.startswith(BASE + "/") and clean != BASE:
                    fail("links", f"{page.relative_to(PUBLIC).as_posix()}: missing base path {clean}")
                    broken += 1
                    continue
                clean = clean[len(BASE):] or "/"
                target = (PUBLIC / clean.lstrip("/")).resolve()
            else:
                target = (page.parent / clean).resolve()
            if clean.endswith("/"):
                if not (target / "index.html").exists():
                    fail("links", f"{page.relative_to(PUBLIC).as_posix()}: broken {raw}")
                    broken += 1
            elif not target.exists():
                fail("links", f"{page.relative_to(PUBLIC).as_posix()}: broken {raw}")
                broken += 1
        if broken > 40:
            return


def check_rendered():
    if not PUBLIC.exists():
        fail("rendered", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("rendered", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return

    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    pages = []
    for file in sorted(PUBLIC.rglob("*.html")):
        head = file.read_text(encoding="utf-8", errors="replace")[:600]
        if "http-equiv=refresh" in head or 'http-equiv="refresh"' in head:
            continue
        pages.append(file)
    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                if relative.endswith("index.html"):
                    url = f"http://127.0.0.1:{port}{BASE}/{relative[: -len('index.html')]}"
                else:
                    url = f"http://127.0.0.1:{port}{BASE}/{relative}"
                try:
                    page.goto(url, wait_until="load")
                    headings = page.eval_on_selector_all("h1", "nodes => nodes.length")
                except Exception as error:
                    fail("h1", f"{relative}: could not evaluate ({type(error).__name__})")
                    continue
                if headings != 1:
                    fail("h1", f"{relative}: {headings} h1 elements")
                overflow = page.evaluate(
                    "() => { const w = document.documentElement.clientWidth;"
                    " const bad = []; document.querySelectorAll('body *').forEach(el => {"
                    " const r = el.getBoundingClientRect();"
                    " if (r.width <= 0 || (r.right <= w + 1 && r.left >= -1)) return;"
                    " let node = el.parentElement, scrollable = false;"
                    " while (node) { const ox = getComputedStyle(node).overflowX;"
                    " if (ox === 'auto' || ox === 'scroll' || ox === 'hidden') { scrollable = true; break; }"
                    " node = node.parentElement; }"
                    " if (scrollable) return;"
                    " bad.push(el.tagName.toLowerCase() + '.' + (el.getAttribute('class') || '').slice(0, 40)); });"
                    " return { width: w, bad: bad.slice(0, 3), scroll: document.documentElement.scrollWidth }; }"
                )
                if overflow["scroll"] > overflow["width"] + 1:
                    fail("overflow", f"{relative}: scrollWidth {overflow['scroll']} > {overflow['width']} {overflow['bad']}")
                nameless = page.evaluate(
                    "() => Array.from(document.querySelectorAll('a, button')).filter(el => {"
                    " const text = (el.textContent || '').trim();"
                    " const aria = (el.getAttribute('aria-label') || '').trim();"
                    " const title = (el.getAttribute('title') || '').trim();"
                    " const img = el.querySelector('img[alt]');"
                    " return !text && !aria && !title && !(img && img.alt.trim());"
                    "}).map(el => el.tagName.toLowerCase() + ':' + (el.className || '').toString().slice(0, 30));"
                )
                if nameless:
                    fail("button-name", f"{relative}: {nameless[:3]}")
            browser.close()
    finally:
        server.shutdown()
        server.server_close()


TRACE_SHELL_JS = (
    "async (shell) => {"
    " const out = [];"
    " const q = (s) => shell.querySelector(s);"
    " const app = q('[data-trace-app]');"
    " const fallback = q('[data-trace-fallback]');"
    " if (!app) return ['app missing'];"
    " if (!fallback) return ['fallback missing'];"
    " if (app.hidden) out.push('app hidden after load');"
    " if (!fallback.hidden) out.push('fallback visible after load');"
    " if (!q('svg')) out.push('svg missing');"
    " const counter = q('[data-trace-counter]');"
    " const note = q('[data-trace-note]');"
    " if (!counter || !counter.textContent.trim()) return out.concat(['counter empty']);"
    " const first = counter.textContent;"
    " if (!note || !note.textContent.trim()) out.push('note empty at first step');"
    " const nextBtn = q('[data-trace-next]');"
    " const prevBtn = q('[data-trace-prev]');"
    " const resetBtn = q('[data-trace-reset]');"
    " const playBtn = q('[data-trace-play]');"
    " const predictBtn = q('[data-trace-predict-toggle]');"
    " if (!nextBtn || !prevBtn || !resetBtn || !playBtn || !predictBtn) return out.concat(['controls missing']);"
    " if (!prevBtn.disabled || !resetBtn.disabled) out.push('prev or reset enabled at first step');"
    " nextBtn.click();"
    " if (counter.textContent === first) out.push('step did not advance');"
    " if (prevBtn.disabled) out.push('prev disabled after a step');"
    " prevBtn.click();"
    " if (counter.textContent !== first) out.push('prev did not go back');"
    " nextBtn.click();"
    " resetBtn.click();"
    " if (counter.textContent !== first) out.push('reset did not restore the first step');"
    " const beforePlay = counter.textContent;"
    " playBtn.click();"
    " await new Promise((resolve) => setTimeout(resolve, 1300));"
    " playBtn.click();"
    " if (counter.textContent === beforePlay) out.push('autoplay did not advance');"
    " if (playBtn.getAttribute('aria-pressed') !== 'false') out.push('autoplay not paused');"
    " predictBtn.click();"
    " const src = shell.getAttribute('data-trace-src');"
    " const steps = (await (await fetch(src)).json()).steps;"
    " if (!steps.some((s) => s.out)) { out.push('no print step for predict'); return out; }"
    " const box = q('[data-trace-predict]');"
    " let guard = 0;"
    " while (box.hidden && guard < steps.length + 4) { nextBtn.click(); guard += 1; }"
    " if (box.hidden) { out.push('predict never opened'); predictBtn.click(); return out; }"
    " const radios = shell.querySelectorAll('[data-trace-choices] input');"
    " if (radios.length < 2) out.push('predict options fewer than 2: ' + radios.length);"
    " radios[0].click();"
    " q('[data-trace-predict-check]').click();"
    " const feedback = q('[data-trace-predict-feedback]');"
    " if (!feedback || !feedback.textContent.trim()) out.push('predict feedback empty');"
    " q('[data-trace-predict-check]').click();"
    " if (!box.hidden) out.push('predict did not close after continue');"
    " predictBtn.click();"
    " return out; }"
)


def check_trace_pages():
    if not PUBLIC.exists():
        fail("traces-ui", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("traces-ui", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return
    pages = []
    for file in sorted(PUBLIC.rglob("*.html")):
        if b"data-trace-src=" in file.read_bytes():
            pages.append(file)
    if not pages:
        fail("traces-ui", "no rendered page contains a trace")
        return
    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def page_url(file):
        relative = file.relative_to(PUBLIC).as_posix()
        if relative.endswith("index.html"):
            relative = relative[: -len("index.html")]
        return f"http://127.0.0.1:{port}{BASE}/{relative}"

    shells_checked = 0
    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                try:
                    page.goto(page_url(file), wait_until="load")
                    page.wait_for_selector("[data-trace-app]:not([hidden])", timeout=8000)
                except Exception as error:
                    fail("traces-ui", f"{relative}: trace app never appeared ({type(error).__name__})")
                    continue
                for shell in page.query_selector_all("[data-trace]"):
                    title = shell.eval_on_selector(".trace__title", "node => node.textContent.trim()")
                    for problem in shell.evaluate(TRACE_SHELL_JS):
                        fail("traces-ui", f"{relative} [{title}]: {problem}")
                    shells_checked += 1
                overflow = page.evaluate(
                    "() => ({ width: document.documentElement.clientWidth,"
                    " scroll: document.documentElement.scrollWidth });"
                )
                if overflow["scroll"] > overflow["width"] + 1:
                    fail("traces-ui", f"{relative}: scrollWidth {overflow['scroll']} > {overflow['width']}")
                if errors:
                    fail("traces-ui", f"{relative}: console errors: {'; '.join(errors[:3])}")
                    errors.clear()
            context.close()
            plain = browser.new_context(viewport={"width": 360, "height": 800}, java_script_enabled=False)
            page = plain.new_page()
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                page.goto(page_url(file), wait_until="load")
                shells = page.query_selector_all("[data-trace]")
                if not shells:
                    fail("traces-ui", f"{relative}: no trace shell without javascript")
                    continue
                for shell in shells:
                    title = shell.eval_on_selector(".trace__title", "node => node.textContent.trim()")
                    if not shell.query_selector("[data-trace-fallback]").is_visible():
                        fail("traces-ui", f"{relative} [{title}]: fallback hidden without javascript")
                    rows = shell.query_selector_all(".trace__table tbody tr")
                    if not rows:
                        fail("traces-ui", f"{relative} [{title}]: no fallback table rows without javascript")
            plain.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(f"trace pages checked: {len(pages)} pages, {shells_checked} traces, keyboard at 360px, fallback without javascript")


def check_parsons_pages():
    if not PUBLIC.exists():
        fail("parsons-ui", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("parsons-ui", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return
    pages = []
    for file in sorted(PUBLIC.rglob("*.html")):
        if b"data-parsons-id=" in file.read_bytes():
            pages.append(file)
    if not pages:
        fail("parsons-ui", "no rendered page contains a parsons exercise")
        return
    expected = len(list((ROOT / "data" / "parsons").glob("*.json")))
    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def page_url(file):
        relative = file.relative_to(PUBLIC).as_posix()
        if relative.endswith("index.html"):
            relative = relative[: -len("index.html")]
        return f"http://127.0.0.1:{port}{BASE}/{relative}"

    def overflow_of(page):
        return page.evaluate(
            "() => ({ width: document.documentElement.clientWidth,"
            " scroll: document.documentElement.scrollWidth })"
        )

    shells_checked = 0
    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                errors.clear()
                try:
                    page.goto(page_url(file), wait_until="load")
                    page.wait_for_selector("[data-parsons-app]:not([hidden])", timeout=8000)
                except Exception as error:
                    fail("parsons-ui", f"{relative}: parsons app never appeared ({type(error).__name__})")
                    continue
                for shell in page.query_selector_all("[data-parsons]"):
                    title = shell.eval_on_selector(".parsons__title", "node => node.textContent.trim()")
                    labels = json.loads(shell.get_attribute("data-labels") or "{}")
                    pool = shell.query_selector("[data-parsons-pool]")
                    answer = shell.query_selector("[data-parsons-answer]")
                    fallback = shell.query_selector("[data-parsons-fallback]")
                    if not pool or not answer:
                        fail("parsons-ui", f"{relative} [{title}]: pool or answer list missing")
                        continue
                    if fallback and not fallback.is_hidden():
                        fail("parsons-ui", f"{relative} [{title}]: fallback visible after load")
                    initial_pool = len(pool.query_selector_all("[data-block]"))
                    if initial_pool < 3:
                        fail("parsons-ui", f"{relative} [{title}]: pool has {initial_pool} blocks")
                        continue
                    if answer.query_selector("[data-block]"):
                        fail("parsons-ui", f"{relative} [{title}]: answer is not empty at start")
                    first = pool.query_selector("[data-block]")
                    first.focus()
                    page.keyboard.press("Space")
                    page.wait_for_timeout(30)
                    if len(answer.query_selector_all("[data-block]")) != 1:
                        fail("parsons-ui", f"{relative} [{title}]: Space did not move a block to the answer")
                    order_live = shell.query_selector("[data-parsons-order]")
                    if not order_live or not order_live.text_content().strip():
                        fail("parsons-ui", f"{relative} [{title}]: order live region is empty after move")
                    moved = answer.query_selector("[data-block]")
                    if moved:
                        moved.focus()
                        page.keyboard.press("ArrowRight")
                        page.wait_for_timeout(30)
                        moved = answer.query_selector("[data-block]")
                        indent = moved.evaluate("node => node.style.getPropertyValue('--indent')")
                        if indent != "24px":
                            fail("parsons-ui", f"{relative} [{title}]: ArrowRight did not indent block ({indent!r})")
                        page.keyboard.press("ArrowLeft")
                        page.wait_for_timeout(30)
                        moved = answer.query_selector("[data-block]")
                        indent = moved.evaluate("node => node.style.getPropertyValue('--indent')")
                        if indent != "0px":
                            fail("parsons-ui", f"{relative} [{title}]: ArrowLeft did not outdent block ({indent!r})")
                    hint_btn = shell.query_selector("[data-parsons-hint]")
                    if not hint_btn:
                        fail("parsons-ui", f"{relative} [{title}]: hint button missing")
                    else:
                        hint_btn.click()
                        page.wait_for_timeout(30)
                        hint_list = shell.query_selector_all("[data-parsons-hint-list] li")
                        if len(hint_list) != 1:
                            fail("parsons-ui", f"{relative} [{title}]: first hint did not show exactly one item")
                    check_btn = shell.query_selector("[data-parsons-check]")
                    if not check_btn:
                        fail("parsons-ui", f"{relative} [{title}]: check button missing")
                    else:
                        check_btn.click()
                        page.wait_for_timeout(30)
                        feedback = shell.query_selector("[data-parsons-feedback]")
                        if not feedback or not feedback.text_content().strip():
                            fail("parsons-ui", f"{relative} [{title}]: check gave no feedback")
                    reset_btn = shell.query_selector("[data-parsons-reset]")
                    if not reset_btn:
                        fail("parsons-ui", f"{relative} [{title}]: reset button missing")
                    else:
                        reset_btn.click()
                        page.wait_for_timeout(30)
                        if answer.query_selector("[data-block]"):
                            fail("parsons-ui", f"{relative} [{title}]: reset did not empty the answer")
                        if len(pool.query_selector_all("[data-block]")) != initial_pool:
                            fail("parsons-ui", f"{relative} [{title}]: reset did not restore the pool")
                        if shell.query_selector("[data-parsons-hints]").is_visible():
                            fail("parsons-ui", f"{relative} [{title}]: reset did not hide hints")
                    shells_checked += 1
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("parsons-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} at 360px")
                if errors:
                    fail("parsons-ui", f"{relative}: console errors at 360px: {'; '.join(errors[:3])}")
            if shells_checked != expected:
                fail("parsons-ui", f"expected {expected} exercise shells, checked {shells_checked}")

            solve_file = PUBLIC / "lessons" / "l1" / "loops" / "index.html"
            if solve_file not in pages:
                solve_file = pages[0]
            errors.clear()
            page.goto(page_url(solve_file), wait_until="load")
            page.wait_for_selector("[data-parsons-app]:not([hidden])")
            page.evaluate("() => localStorage.removeItem('sifr.v1.parsons')")
            page.reload(wait_until="load")
            page.wait_for_selector("[data-parsons-app]:not([hidden])")
            shell_loc = page.locator("[data-parsons]").first
            puzzle = json.loads(shell_loc.get_attribute("data-puzzle") or "{}")
            labels = json.loads(shell_loc.get_attribute("data-labels") or "{}")
            solution = puzzle.get("solution", [])
            distractors = puzzle.get("distractors", [])
            shell_loc.locator("[data-parsons-pool] [data-block]").first.drag_to(shell_loc.locator("[data-parsons-answer]"))
            if shell_loc.locator("[data-parsons-answer] [data-block]").count() != 1:
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: drag and drop did not move a block")
            shell_loc.locator("[data-parsons-reset]").click()
            if distractors:
                distractor_id = len(solution)
                btn = shell_loc.locator(f'[data-parsons-pool] [data-block="{distractor_id}"]')
                btn.focus()
                page.keyboard.press("Space")
                shell_loc.locator("[data-parsons-check]").click()
                feedback = shell_loc.locator("[data-parsons-feedback]").inner_text()
                why = distractors[0].get("why", "")
                if why and why not in feedback:
                    fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: distractor reason missing from feedback")
                if shell_loc.locator(".parsons__block.is-wrong").count() != 1:
                    fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: distractor was not marked wrong")
                shell_loc.locator("[data-parsons-reset]").click()
            for index, line in enumerate(solution):
                btn = shell_loc.locator(f'[data-parsons-pool] [data-block="{index}"]')
                btn.focus()
                page.keyboard.press("Space")
                indent = len(line) - len(line.lstrip(" "))
                if indent:
                    ans_btn = shell_loc.locator(f'[data-parsons-answer] [data-block="{index}"]')
                    ans_btn.focus()
                    for _ in range(indent // 4):
                        page.keyboard.press("ArrowRight")
            before_order = shell_loc.locator("[data-parsons-answer] [data-block]").evaluate_all(
                "nodes => nodes.map(node => node.getAttribute('data-block'))"
            )
            last_block = shell_loc.locator("[data-parsons-answer] [data-block]").last
            last_block.focus()
            page.keyboard.press("ArrowUp")
            moved_order = shell_loc.locator("[data-parsons-answer] [data-block]").evaluate_all(
                "nodes => nodes.map(node => node.getAttribute('data-block'))"
            )
            if moved_order == before_order:
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: ArrowUp did not reorder answer blocks")
            page.keyboard.press("ArrowDown")
            restored_order = shell_loc.locator("[data-parsons-answer] [data-block]").evaluate_all(
                "nodes => nodes.map(node => node.getAttribute('data-block'))"
            )
            if restored_order != before_order:
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: ArrowDown did not restore answer order")
            shell_loc.locator("[data-parsons-check]").click()
            feedback = shell_loc.locator("[data-parsons-feedback]").inner_text()
            if not feedback.startswith(labels.get("checkSuccess", "")):
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: solve feedback mismatch {feedback[:60]!r}")
            if shell_loc.locator(".parsons__block.is-ok").count() != len(solution):
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: solved blocks not marked")
            stored = page.evaluate("() => localStorage.getItem('sifr.v1.parsons')")
            try:
                saved = json.loads(stored or "{}")
            except ValueError:
                saved = {}
            entry = saved.get(puzzle.get("id", ""), {})
            if not entry.get("solved"):
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: solved result missing from localStorage")
            page.reload(wait_until="load")
            page.wait_for_selector("[data-parsons-app]:not([hidden])")
            if not page.locator("[data-parsons]").first.locator("[data-parsons-solved]").is_visible():
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: solved badge missing after reload")
            if errors:
                fail("parsons-ui", f"{solve_file.relative_to(PUBLIC).as_posix()}: console errors during solve: {'; '.join(errors[:3])}")
            context.close()

            wide = browser.new_context(viewport={"width": 1280, "height": 900})
            page = wide.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                errors.clear()
                try:
                    page.goto(page_url(file), wait_until="load")
                    page.wait_for_selector("[data-parsons-app]:not([hidden])", timeout=8000)
                except Exception as error:
                    fail("parsons-ui", f"{relative}: parsons app never appeared at 1280px ({type(error).__name__})")
                    continue
                shell = page.query_selector("[data-parsons]")
                if shell:
                    answer = shell.query_selector("[data-parsons-answer]")
                    btn = shell.query_selector("[data-parsons-pool] [data-block]")
                    if btn and answer:
                        btn.focus()
                        page.keyboard.press("Space")
                        page.wait_for_timeout(30)
                        if len(answer.query_selector_all("[data-block]")) != 1:
                            fail("parsons-ui", f"{relative}: Space did not move a block at 1280px")
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("parsons-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} at 1280px")
                if errors:
                    fail("parsons-ui", f"{relative}: console errors at 1280px: {'; '.join(errors[:3])}")
            wide.close()

            plain = browser.new_context(viewport={"width": 360, "height": 800}, java_script_enabled=False)
            page = plain.new_page()
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                page.goto(page_url(file), wait_until="load")
                shells = page.query_selector_all("[data-parsons]")
                if not shells:
                    fail("parsons-ui", f"{relative}: no parsons shell without javascript")
                    continue
                for shell in shells:
                    fallback = shell.query_selector("[data-parsons-fallback]")
                    app = shell.query_selector("[data-parsons-app]")
                    if not fallback or not fallback.is_visible():
                        fail("parsons-ui", f"{relative}: fallback hidden without javascript")
                    if not app or not app.is_hidden():
                        fail("parsons-ui", f"{relative}: app visible without javascript")
                    items = shell.query_selector_all(".parsons__fallback-list li")
                    if len(items) < 3:
                        fail("parsons-ui", f"{relative}: fallback has too few blocks without javascript")
                    if not shell.query_selector(".parsons__fallback-hints"):
                        fail("parsons-ui", f"{relative}: fallback hints missing without javascript")
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("parsons-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} without javascript")
            plain.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(
        f"parsons pages checked: {len(pages)} pages, {shells_checked} exercises, "
        "keyboard at 360px and 1280px, localStorage result, fallback without javascript"
    )


def check_fade_pages():
    if not PUBLIC.exists():
        fail("fade-ui", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("fade-ui", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return
    pages = []
    for file in sorted(PUBLIC.rglob("*.html")):
        if b"data-fade-id=" in file.read_bytes():
            pages.append(file)
    if not pages:
        fail("fade-ui", "no rendered page contains a fade example")
        return
    expected = len(list((ROOT / "data" / "fade").glob("*.json")))
    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    def page_url(file):
        relative = file.relative_to(PUBLIC).as_posix()
        if relative.endswith("index.html"):
            relative = relative[: -len("index.html")]
        return f"http://127.0.0.1:{port}{BASE}/{relative}"

    def overflow_of(page):
        return page.evaluate(
            "() => ({ width: document.documentElement.clientWidth,"
            " scroll: document.documentElement.scrollWidth })"
        )

    def hidden_steps(stage):
        return stage.eval_on_selector_all(
            "[data-fade-step]", "nodes => nodes.filter(node => node.hidden).length"
        )

    shells_checked = 0
    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                errors.clear()
                try:
                    page.goto(page_url(file), wait_until="load")
                    page.wait_for_selector("[data-fade-reveal]:not([hidden])", timeout=8000)
                except Exception as error:
                    fail("fade-ui", f"{relative}: fade controls never appeared ({type(error).__name__})")
                    continue
                for shell in page.query_selector_all("[data-fade]"):
                    title = shell.eval_on_selector(".fade__title", "node => node.textContent.trim()")
                    stages = shell.query_selector_all("[data-fade-stage]")
                    if len(stages) != 3:
                        fail("fade-ui", f"{relative} [{title}]: expected 3 stages, found {len(stages)}")
                        continue
                    expected_classes = ("fade__stage--worked", "fade__stage--partial", "fade__stage--blank")
                    classes = [stage.evaluate("node => node.className") for stage in stages]
                    if any(name not in classes[index] for index, name in enumerate(expected_classes)):
                        fail("fade-ui", f"{relative} [{title}]: stage order is wrong ({classes})")
                    worked = stages[0]
                    worked_steps = worked.query_selector_all("[data-fade-step]")
                    if len(worked_steps) < 3:
                        fail("fade-ui", f"{relative} [{title}]: worked stage has {len(worked_steps)} steps")
                    elif not all(step.is_visible() for step in worked_steps):
                        fail("fade-ui", f"{relative} [{title}]: worked stage hides a step")
                    if worked.query_selector("[data-fade-reveal]"):
                        fail("fade-ui", f"{relative} [{title}]: worked stage has a reveal button")
                    for stage_index in (1, 2):
                        stage = stages[stage_index]
                        hidden_count = int(stage.get_attribute("data-fade-hidden") or "0")
                        steps = stage.query_selector_all("[data-fade-step]")
                        if hidden_count < 1 or hidden_count > len(steps):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} has invalid hidden count {hidden_count}")
                            continue
                        initial_hidden = hidden_steps(stage)
                        if initial_hidden != hidden_count:
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} starts with {initial_hidden} hidden steps, expected {hidden_count}")
                            continue
                        button = stage.query_selector("[data-fade-reveal]")
                        status = stage.query_selector("[data-fade-status]")
                        heading = stage.query_selector(".fade__stage-title")
                        if not button or not button.is_visible():
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} reveal button hidden")
                            continue
                        if (button.text_content() or "").strip() != "اكشف خطوة":
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} button label is {(button.text_content() or '').strip()!r}")
                        if not heading or not heading.get_attribute("id"):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} has no heading id")
                        elif button.get_attribute("aria-describedby") != heading.get_attribute("id"):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} button is not described by its heading")
                        if not status or status.get_attribute("role") != "status" or status.get_attribute("aria-live") != "polite":
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} status live region missing")
                            continue
                        if (status.text_content() or "").strip():
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} status is not empty at start")
                        key = "Enter" if stage_index == 1 else "Space"
                        button.focus()
                        first_hidden = len(steps) - hidden_count
                        for revealed in range(hidden_count):
                            before = hidden_steps(stage)
                            page.keyboard.press(key)
                            page.wait_for_timeout(30)
                            after = hidden_steps(stage)
                            if after != before - 1:
                                fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} {key} did not reveal exactly one step")
                                break
                            step = steps[first_hidden + revealed]
                            if not step.is_visible():
                                fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} revealed step is not visible")
                            step_text = (step.text_content() or "").strip()
                            status_text = (status.text_content() or "").strip()
                            if step_text not in status_text:
                                fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} status did not announce the revealed step")
                        if hidden_steps(stage) != 0:
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} still hides steps after revealing all")
                        if button.is_visible():
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} button stayed visible after the last step")
                        if not button.evaluate("node => node.disabled"):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} button is not disabled after the last step")
                        last_step = steps[-1]
                        if not last_step.evaluate("node => document.activeElement === node"):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} focus did not move to the last step")
                        if (last_step.text_content() or "").strip() not in (status.text_content() or ""):
                            fail("fade-ui", f"{relative} [{title}]: stage {stage_index + 1} final status does not mention the last step")
                    shells_checked += 1
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("fade-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} at 360px")
                if errors:
                    fail("fade-ui", f"{relative}: console errors at 360px: {'; '.join(errors[:3])}")
            if shells_checked != expected:
                fail("fade-ui", f"expected {expected} fade examples, checked {shells_checked}")
            context.close()

            wide = browser.new_context(viewport={"width": 1280, "height": 900})
            page = wide.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            wide_shells = 0
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                errors.clear()
                try:
                    page.goto(page_url(file), wait_until="load")
                    page.wait_for_selector("[data-fade-reveal]:not([hidden])", timeout=8000)
                except Exception as error:
                    fail("fade-ui", f"{relative}: fade controls never appeared at 1280px ({type(error).__name__})")
                    continue
                for shell in page.query_selector_all("[data-fade]"):
                    wide_shells += 1
                    stages = shell.query_selector_all("[data-fade-stage]")
                    if len(stages) != 3:
                        fail("fade-ui", f"{relative}: expected 3 stages at 1280px, found {len(stages)}")
                        continue
                    stage = stages[1]
                    button = stage.query_selector("[data-fade-reveal]")
                    if not button or not button.is_visible():
                        fail("fade-ui", f"{relative}: partial reveal button hidden at 1280px")
                        continue
                    before = hidden_steps(stage)
                    button.click()
                    page.wait_for_timeout(30)
                    if hidden_steps(stage) != before - 1:
                        fail("fade-ui", f"{relative}: click did not reveal one step at 1280px")
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("fade-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} at 1280px")
                if errors:
                    fail("fade-ui", f"{relative}: console errors at 1280px: {'; '.join(errors[:3])}")
            if wide_shells != expected:
                fail("fade-ui", f"expected {expected} fade examples at 1280px, checked {wide_shells}")
            wide.close()

            plain = browser.new_context(viewport={"width": 360, "height": 800}, java_script_enabled=False)
            page = plain.new_page()
            plain_shells = 0
            for file in pages:
                relative = file.relative_to(PUBLIC).as_posix()
                page.goto(page_url(file), wait_until="load")
                shells = page.query_selector_all("[data-fade]")
                if not shells:
                    fail("fade-ui", f"{relative}: no fade example without javascript")
                    continue
                for shell in shells:
                    plain_shells += 1
                    stages = shell.query_selector_all("[data-fade-stage]")
                    if len(stages) != 3:
                        fail("fade-ui", f"{relative}: expected 3 stages without javascript, found {len(stages)}")
                        continue
                    for stage in stages:
                        steps = stage.query_selector_all("[data-fade-step]")
                        if len(steps) < 3:
                            fail("fade-ui", f"{relative}: fewer than 3 steps without javascript")
                        if hidden_steps(stage) != 0:
                            fail("fade-ui", f"{relative}: steps hidden without javascript")
                        if not all(step.is_visible() for step in steps):
                            fail("fade-ui", f"{relative}: step not visible without javascript")
                        button = stage.query_selector("[data-fade-reveal]")
                        if button and button.is_visible():
                            fail("fade-ui", f"{relative}: reveal button visible without javascript")
                    nojs = shell.query_selector(".fade__nojs")
                    if not nojs or not nojs.is_visible():
                        fail("fade-ui", f"{relative}: no-javascript note missing")
                    elif not (nojs.text_content() or "").strip():
                        fail("fade-ui", f"{relative}: no-javascript note is empty")
                info = overflow_of(page)
                if info["scroll"] > info["width"] + 1:
                    fail("fade-ui", f"{relative}: scrollWidth {info['scroll']} > {info['width']} without javascript")
            if plain_shells != expected:
                fail("fade-ui", f"expected {expected} fade examples without javascript, checked {plain_shells}")
            plain.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(
        f"fade pages checked: {len(pages)} pages, {shells_checked} examples, "
        "keyboard reveal at 360px and 1280px, fallback without javascript"
    )


def check_review_pages():
    if not PUBLIC.exists():
        fail("review-ui", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("review-ui", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return
    target = PUBLIC / "review" / "index.html"
    if not target.exists():
        fail("review-ui", "public/review/index.html is missing")
        return
    data = json.loads((ROOT / "assets" / "review" / "cards.json").read_text(encoding="utf-8"))
    total = data["counts"]["total"]
    cards = data["cards"]
    first_id = cards[0]["id"]
    second_id = cards[1]["id"]
    loops_ids = {card["id"] for card in cards if card["kind"] == "quiz" and card["lesson"] == "loops"}
    if len(loops_ids) != 5:
        fail("review-ui", f"expected 5 loops quiz cards, found {len(loops_ids)}")
    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}{BASE}/review/"
    today = date.today()
    due_box2 = (today + timedelta(days=2)).isoformat()
    temp_dir = Path(tempfile.mkdtemp())

    def overflow_of(page):
        return page.evaluate(
            "() => ({ width: document.documentElement.clientWidth,"
            " scroll: document.documentElement.scrollWidth })"
        )

    def digits(page, selector):
        text = page.locator(selector).text_content() or ""
        found = re.search(r"\d+", text)
        return int(found.group(0)) if found else -1

    def wait_review(page):
        page.wait_for_selector("[data-review-app]:not([hidden])", timeout=8000)
        page.wait_for_selector("[data-review-card]:not([hidden])", timeout=8000)

    def reveal_answer(page):
        page.focus("[data-review-think]")
        page.keyboard.press("Enter")
        page.wait_for_timeout(40)
        if page.get_attribute("[data-review-card]", "data-review-phase") != "think":
            return False
        focused = page.evaluate("() => !!(document.activeElement && document.activeElement.hasAttribute('data-review-reveal'))")
        if not focused:
            return False
        page.keyboard.press("Enter")
        page.wait_for_timeout(40)
        if page.get_attribute("[data-review-card]", "data-review-phase") != "answer":
            return False
        return page.evaluate("() => !!(document.activeElement && document.activeElement.hasAttribute('data-review-known'))")

    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(url, wait_until="load")
            page.evaluate("() => localStorage.clear()")
            page.reload(wait_until="load")
            wait_review(page)
            if page.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("review-ui", "review page at 360px does not have exactly one h1")
            if page.get_attribute("[data-review-card]", "data-review-card-id") != first_id:
                fail("review-ui", "first deck card is not the first glossary card")
            if digits(page, '[data-review-stat="total"]') != total:
                fail("review-ui", "total stat does not match cards.json")
            if digits(page, '[data-review-stat="reviewed"]') != 0:
                fail("review-ui", "reviewed stat is not 0 on a fresh profile")
            if digits(page, '[data-review-stat="due"]') != total:
                fail("review-ui", "due stat is not total on a fresh profile")
            if digits(page, '[data-review-box="1"]') != total:
                fail("review-ui", "box 1 is not total on a fresh profile")
            if not (page.locator("[data-review-question]").text_content() or "").strip():
                fail("review-ui", "question text is empty")
            if page.locator("[data-review-answer]").is_visible():
                fail("review-ui", "answer is visible before reveal")
            if page.locator("[data-review-think-panel]").is_visible():
                fail("review-ui", "think panel should be hidden at question phase")
            if not reveal_answer(page):
                fail("review-ui", "keyboard flow question -> think -> answer failed")
            if not (page.locator("[data-review-answer-text]").text_content() or "").strip():
                fail("review-ui", "answer text is empty after reveal")
            info = overflow_of(page)
            if info["scroll"] > info["width"] + 1:
                fail("review-ui", f"answer view overflows at 360px: {info}")
            page.keyboard.press("Enter")
            page.wait_for_timeout(60)
            if page.get_attribute("[data-review-card]", "data-review-phase") != "question":
                fail("review-ui", "known did not return card to question phase")
            if page.get_attribute("[data-review-card]", "data-review-card-id") != second_id:
                fail("review-ui", "known did not advance to the next card")
            focused = page.evaluate("() => !!(document.activeElement && document.activeElement.hasAttribute('data-review-think'))")
            if not focused:
                fail("review-ui", "focus did not return to think after grading")
            state = page.evaluate("() => JSON.parse(localStorage.getItem('sifr.v1.review') || 'null')")
            record = (state or {}).get("cards", {}).get(first_id)
            if not record or record.get("box") != 2 or record.get("right") != 1 or record.get("seen") != 1 or record.get("wrong") != 0:
                fail("review-ui", f"known did not save box 2/right 1 for {first_id}: {record!r}")
            elif record.get("due") != due_box2:
                fail("review-ui", f"box 2 due date {record.get('due')!r} != {due_box2!r}")
            if (state or {}).get("version") != 1:
                fail("review-ui", "saved review state has no version 1")
            if digits(page, '[data-review-stat="reviewed"]') != 1 or digits(page, '[data-review-box="2"]') != 1 or digits(page, '[data-review-box="1"]') != total - 1:
                fail("review-ui", "stats did not update after known")
            if page.get_attribute("[data-review-card]", "data-review-card-id") != second_id:
                fail("review-ui", "second card is not the expected one")
            if not reveal_answer(page):
                fail("review-ui", "keyboard reveal failed on second card")
            page.keyboard.press("Tab")
            page.wait_for_timeout(30)
            focused = page.evaluate("() => !!(document.activeElement && document.activeElement.hasAttribute('data-review-again'))")
            if not focused:
                fail("review-ui", "Tab from known did not focus again")
            page.keyboard.press("Enter")
            page.wait_for_timeout(60)
            state = page.evaluate("() => JSON.parse(localStorage.getItem('sifr.v1.review') || 'null')")
            record = (state or {}).get("cards", {}).get(second_id)
            if not record or record.get("box") != 1 or record.get("wrong") != 1 or record.get("right") != 0 or record.get("seen") != 1:
                fail("review-ui", f"again did not reset to box 1: {record!r}")
            elif record.get("due") != today.isoformat():
                fail("review-ui", f"again due date {record.get('due')!r} != today")
            if digits(page, "[data-review-counter]") != total - 1:
                fail("review-ui", "again card was not requeued in the session queue")
            after_again = page.get_attribute("[data-review-card]", "data-review-card-id")
            if after_again == second_id:
                fail("review-ui", "again card was repeated immediately instead of after a gap")
            for step in range(2):
                if not reveal_answer(page):
                    fail("review-ui", f"keyboard reveal failed on requeue step {step + 1}")
                    break
                page.keyboard.press("Enter")
                page.wait_for_timeout(60)
            if page.get_attribute("[data-review-card]", "data-review-card-id") != second_id:
                actual = page.get_attribute("[data-review-card]", "data-review-card-id")
                fail("review-ui", f"again card did not return after two cards (got {actual!r})")
            if digits(page, '[data-review-stat="reviewed"]') != 4:
                fail("review-ui", "reviewed stat is not 4 after four gradings")
            with page.expect_download(timeout=5000) as download_info:
                page.focus("[data-review-export]")
                page.keyboard.press("Enter")
            download = download_info.value
            if not re.match(r"^sifr-review-\d{4}-\d{2}-\d{2}\.json$", download.suggested_filename):
                fail("review-ui", f"export filename looks wrong: {download.suggested_filename}")
            exported = json.loads(Path(download.path()).read_text(encoding="utf-8"))
            if exported.get("app") != "sifr-review" or exported.get("version") != 1:
                fail("review-ui", "export payload is missing app or version")
            if len(exported.get("cards", {})) != 4:
                fail("review-ui", f"export payload has {len(exported.get('cards', {}))} cards, expected 4")
            if not (page.locator("[data-review-io-status]").text_content() or "").strip():
                fail("review-ui", "export did not report status")
            valid_path = temp_dir / "valid.json"
            imported_payload = {
                "app": "sifr-review",
                "version": 1,
                "exported": today.isoformat(),
                "cards": {first_id: {"box": 3, "due": "2026-01-01", "seen": 4, "right": 3, "wrong": 1}},
            }
            valid_path.write_text(json.dumps(imported_payload), encoding="utf-8")
            page.set_input_files("[data-review-import]", str(valid_path))
            page.wait_for_function(
                "() => { const s = JSON.parse(localStorage.getItem('sifr.v1.review') || '{}');"
                " const keys = Object.keys(s.cards || {});"
                " return keys.length === 1 && s.cards['" + first_id + "'] && s.cards['" + first_id + "'].box === 3; }",
                timeout=5000,
            )
            if digits(page, '[data-review-stat="reviewed"]') != 1 or digits(page, '[data-review-box="3"]') != 1 or digits(page, '[data-review-box="1"]') != total - 1:
                fail("review-ui", "stats did not update after valid import")
            if digits(page, '[data-review-stat="due"]') != total:
                fail("review-ui", "due stat wrong after importing a past-due card")
            labels = json.loads(page.get_attribute("[data-review-app]", "data-labels") or "{}")
            bad_label = labels.get("importBad", "")
            bad_path = temp_dir / "bad.json"
            bad_path.write_text(
                json.dumps({"version": 1, "cards": {"not-a-card": {"box": 2, "due": "2026-01-01", "seen": 1, "right": 1, "wrong": 0}}}),
                encoding="utf-8",
            )
            page.set_input_files("[data-review-import]", str(bad_path))
            page.wait_for_function(
                "(text) => document.querySelector('[data-review-io-status]').textContent === text",
                arg=bad_label,
                timeout=5000,
            )
            state_after_bad = page.evaluate("() => JSON.parse(localStorage.getItem('sifr.v1.review') || 'null')")
            if not state_after_bad or len(state_after_bad.get("cards", {})) != 1 or state_after_bad["cards"].get(first_id, {}).get("box") != 3:
                fail("review-ui", "invalid import changed saved progress")
            broken_path = temp_dir / "broken.json"
            broken_path.write_text("{not json", encoding="utf-8")
            page.evaluate("() => { document.querySelector('[data-review-io-status]').textContent = ''; }")
            page.set_input_files("[data-review-import]", str(broken_path))
            page.wait_for_function(
                "(text) => document.querySelector('[data-review-io-status]').textContent === text",
                arg=bad_label,
                timeout=5000,
            )
            state_after_broken = page.evaluate("() => JSON.parse(localStorage.getItem('sifr.v1.review') || 'null')")
            if not state_after_broken or len(state_after_broken.get("cards", {})) != 1:
                fail("review-ui", "broken import changed saved progress")
            page.evaluate("() => { localStorage.setItem('sifr.v1.progress', JSON.stringify({ done: { loops: true }, xp: 50, badges: {} })); }")
            page.focus('[data-review-mode="daily"]')
            page.keyboard.press("Enter")
            page.wait_for_timeout(80)
            if page.get_attribute('[data-review-mode="daily"]', "aria-pressed") != "true":
                fail("review-ui", "daily mode button did not become pressed")
            if page.get_attribute('[data-review-mode="deck"]', "aria-pressed") != "false":
                fail("review-ui", "deck mode button stayed pressed in daily mode")
            daily_first = page.get_attribute("[data-review-card]", "data-review-card-id")
            if daily_first not in loops_ids:
                fail("review-ui", f"daily challenge served {daily_first!r}, not a loops quiz card")
            if page.get_attribute("[data-review-card]", "data-review-card-lesson") != "loops":
                fail("review-ui", "daily card is not marked with the loops lesson")
            if digits(page, "[data-review-counter]") != 5:
                fail("review-ui", "daily challenge did not queue 5 cards")
            if not (page.locator("[data-review-mode-note]").text_content() or "").strip():
                fail("review-ui", "daily mode note is empty")
            page.reload(wait_until="load")
            wait_review(page)
            page.focus('[data-review-mode="daily"]')
            page.keyboard.press("Enter")
            page.wait_for_timeout(80)
            if page.get_attribute("[data-review-card]", "data-review-card-id") != daily_first:
                fail("review-ui", "daily challenge is not deterministic for the same day")
            for index in range(5):
                if not reveal_answer(page):
                    fail("review-ui", f"keyboard reveal failed in daily card {index + 1}")
                    break
                page.keyboard.press("Enter")
                page.wait_for_timeout(60)
            if page.get_attribute("[data-review-app]", "data-review-state") != "daily-done" or page.locator("[data-review-empty]").is_hidden():
                fail("review-ui", "daily challenge did not show the done state after 5 cards")
            if not (page.locator("[data-review-empty-text]").text_content() or "").strip():
                fail("review-ui", "daily done message is empty")
            page.evaluate("() => localStorage.removeItem('sifr.v1.progress')")
            page.reload(wait_until="load")
            wait_review(page)
            page.focus('[data-review-mode="daily"]')
            page.keyboard.press("Enter")
            page.wait_for_timeout(80)
            if page.get_attribute("[data-review-app]", "data-review-state") != "daily-empty" or page.locator("[data-review-empty]").is_hidden():
                fail("review-ui", "daily challenge without completed lessons did not show the empty state")
            if not (page.locator("[data-review-empty-text]").text_content() or "").strip():
                fail("review-ui", "daily empty message is empty")
            empty_links = page.eval_on_selector_all(
                "[data-review-empty] a",
                "nodes => nodes.map(node => node.getAttribute('href') || '')",
            )
            if not any(link.endswith("/lessons/") for link in empty_links) or not any(link.endswith("/dashboard/") for link in empty_links):
                fail("review-ui", f"daily empty state links incomplete: {empty_links}")
            info = overflow_of(page)
            if info["scroll"] > info["width"] + 1:
                fail("review-ui", f"empty view overflows at 360px: {info}")
            if errors:
                fail("review-ui", f"console errors at 360px: {'; '.join(errors[:3])}")
            context.close()

            wide = browser.new_context(viewport={"width": 1280, "height": 900})
            wide_page = wide.new_page()
            wide_errors = []
            wide_page.on("console", lambda msg: wide_errors.append(msg.text) if msg.type == "error" else None)
            wide_page.on("pageerror", lambda exc: wide_errors.append(str(exc)))
            wide_page.goto(url, wait_until="load")
            wide_page.evaluate("() => localStorage.clear()")
            wide_page.reload(wait_until="load")
            wait_review(wide_page)
            wide_info = overflow_of(wide_page)
            if wide_info["scroll"] > wide_info["width"] + 1:
                fail("review-ui", f"review page overflows at 1280px: {wide_info}")
            if wide_page.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("review-ui", "review page at 1280px does not have exactly one h1")
            if not reveal_answer(wide_page):
                fail("review-ui", "keyboard reveal failed at 1280px")
            if wide_errors:
                fail("review-ui", f"console errors at 1280px: {'; '.join(wide_errors[:3])}")
            wide.close()

            plain = browser.new_context(viewport={"width": 360, "height": 800}, java_script_enabled=False)
            nojs = plain.new_page()
            nojs.goto(url, wait_until="load")
            fallback = nojs.query_selector(".review-fallback")
            if not fallback or not fallback.is_visible():
                fail("review-ui", "no-javascript fallback is not visible")
            else:
                text = fallback.text_content() or ""
                for expected in (str(total), str(data["counts"]["glossary"]), str(data["counts"]["quiz"])):
                    if expected not in text:
                        fail("review-ui", f"no-javascript fallback text is missing {expected}")
                nojs_links = nojs.eval_on_selector_all(
                    ".review-fallback a",
                    "nodes => nodes.map(node => node.getAttribute('href') || '')",
                )
                for suffix in ("/glossary/", "/lessons/", "/dashboard/"):
                    if not any(link.endswith(suffix) for link in nojs_links):
                        fail("review-ui", f"no-javascript fallback missing link {suffix}")
            app = nojs.query_selector("[data-review-app]")
            if app and app.is_visible():
                fail("review-ui", "review app is visible without javascript")
            if nojs.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("review-ui", "review page without javascript does not have one h1")
            nojs_info = overflow_of(nojs)
            if nojs_info["scroll"] > nojs_info["width"] + 1:
                fail("review-ui", f"review page overflows at 360px without javascript: {nojs_info}")
            plain.close()

            blocked = browser.new_context(viewport={"width": 360, "height": 800})
            blocked.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
            blocked_page = blocked.new_page()
            blocked_errors = []
            blocked_page.on("console", lambda msg: blocked_errors.append(msg.text) if msg.type == "error" else None)
            blocked_page.on("pageerror", lambda exc: blocked_errors.append(str(exc)))
            blocked_page.goto(url, wait_until="load")
            wait_review(blocked_page)
            if blocked_page.locator("[data-review-storage]").is_hidden():
                fail("review-ui", "storage warning is hidden when localStorage is blocked")
            first_blocked = blocked_page.get_attribute("[data-review-card]", "data-review-card-id")
            if not reveal_answer(blocked_page):
                fail("review-ui", "keyboard reveal failed without localStorage")
            blocked_page.keyboard.press("Enter")
            blocked_page.wait_for_timeout(60)
            if blocked_page.get_attribute("[data-review-card]", "data-review-card-id") == first_blocked:
                fail("review-ui", "in-memory grading did not advance without localStorage")
            if digits(blocked_page, '[data-review-stat="reviewed"]') != 1:
                fail("review-ui", "in-memory stats did not update without localStorage")
            if blocked_errors:
                fail("review-ui", f"console errors with blocked localStorage: {'; '.join(blocked_errors[:3])}")
            blocked.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        try:
            for item in temp_dir.iterdir():
                item.unlink()
            temp_dir.rmdir()
        except OSError:
            pass
    print(
        f"review page checked: {total} cards, keyboard at 360px and 1280px, "
        "Leitner boxes, daily challenge, export/import, no-javascript fallback, blocked localStorage"
    )


def check_errors_pages():
    if not PUBLIC.exists():
        fail("errors-ui", "public/ is missing, run hugo --minify first")
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        fail("errors-ui", "playwright is not installed: python -m pip install playwright && python -m playwright install chromium")
        return
    target = PUBLIC / "errors" / "index.html"
    if not target.exists():
        fail("errors-ui", "public/errors/index.html is missing")
        return
    data = json.loads((ROOT / "assets" / "errors" / "errors.json").read_text(encoding="utf-8"))
    expected = data["count"]
    items = data["errors"]
    first = items[0]
    key_item = next((item for item in items if item["id"] == "keyerror-missing"), items[1])
    handler = functools.partial(BaseHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}{BASE}/errors/"

    def overflow_of(page):
        return page.evaluate(
            "() => ({ width: document.documentElement.clientWidth,"
            " scroll: document.documentElement.scrollWidth })"
        )

    def traceback_for(item):
        return (
            "Traceback (most recent call last):\n"
            f'  File "main.py", line 1, in <module>\n    example()\n'
            f"{item['message']}\n"
        )

    try:
        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            context = browser.new_context(viewport={"width": 360, "height": 800})
            page = context.new_page()
            errors = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.goto(url, wait_until="load")
            page.wait_for_selector("[data-errors-search]:not([hidden])", timeout=5000)
            if page.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("errors-ui", "errors page at 360px does not have exactly one h1")
            count = page.eval_on_selector_all("[data-error-item]", "nodes => nodes.length")
            if count != expected:
                fail("errors-ui", f"rendered {count} error cards, expected {expected}")
            labels = json.loads(page.get_attribute("[data-errors-app]", "data-labels") or "{}")
            status = page.locator("[data-errors-status]").text_content() or ""
            if status != labels.get("idle"):
                fail("errors-ui", "search status does not start with the idle label")
            if not page.locator("[data-error-reveal]").first.is_hidden():
                fail("errors-ui", "quiz answer reveal is not hidden when javascript is on")
            page.focus("[data-errors-input]")
            page.keyboard.insert_text(traceback_for(first))
            page.keyboard.press("Tab")
            focused = page.evaluate("() => !!(document.activeElement && document.activeElement.hasAttribute('data-errors-button'))")
            if not focused:
                fail("errors-ui", "Tab from the traceback box did not focus the search button")
            page.keyboard.press("Enter")
            page.wait_for_selector("[data-errors-results] a", timeout=5000)
            result_links = page.eval_on_selector_all(
                "[data-errors-results] a", "nodes => nodes.map(node => node.getAttribute('href') || '')"
            )
            if not result_links or result_links[0] != f"#err-{first['id']}":
                fail("errors-ui", f"pasting {first['id']} traceback ranked {result_links[:3]} first")
            expected_status = (labels.get("results") or "").replace("%d", str(len(result_links)))
            if (page.locator("[data-errors-status]").text_content() or "") != expected_status:
                fail("errors-ui", "search status does not match the number of results")
            page.keyboard.press("Tab")
            focused_link = page.evaluate(
                "() => !!(document.activeElement && document.activeElement.tagName === 'A'"
                " && document.activeElement.closest('[data-errors-results]'))"
            )
            if not focused_link:
                fail("errors-ui", "Tab from the search button did not focus the first result link")
            page.keyboard.press("Enter")
            target_ok = page.evaluate(
                "(id) => document.activeElement && document.activeElement.id === 'err-' + id",
                first["id"],
            )
            if not target_ok:
                fail("errors-ui", "opening a search result did not move focus to the error card")
            if page.evaluate("() => location.hash") != f"#err-{first['id']}":
                fail("errors-ui", "opening a search result did not update the hash")
            info = overflow_of(page)
            if info["scroll"] > info["width"] + 1:
                fail("errors-ui", f"errors page overflows at 360px: {info}")
            page.focus("[data-errors-input]")
            page.fill("[data-errors-input]", f"Traceback (most recent call last):\nKeyError: 'foo'")
            page.focus("[data-errors-button]")
            page.keyboard.press("Enter")
            page.wait_for_function(
                "() => { const a = document.querySelector('[data-errors-results] a');"
                " return a && a.getAttribute('href') === '#err-" + key_item["id"] + "'; }",
                timeout=5000,
            )
            page.focus("[data-errors-input]")
            page.fill("[data-errors-input]", "   ")
            page.focus("[data-errors-button]")
            page.keyboard.press("Enter")
            page.wait_for_timeout(240)
            if page.locator("[data-errors-results] a").count() != 0:
                fail("errors-ui", "empty query did not clear search results")
            if (page.locator("[data-errors-status]").text_content() or "") != labels.get("idle"):
                fail("errors-ui", "empty query did not restore the idle status")
            page.focus("[data-errors-input]")
            page.fill("[data-errors-input]", "Traceback (most recent call last):\nTotallyUnknownError: xyzzy")
            page.focus("[data-errors-button]")
            page.keyboard.press("Enter")
            page.wait_for_timeout(240)
            if page.locator("[data-errors-results] a").count() != 0:
                fail("errors-ui", "unknown traceback still returned results")
            if (page.locator("[data-errors-status]").text_content() or "") != labels.get("empty"):
                fail("errors-ui", "unknown traceback did not show the empty label")
            answer = first["answer"]
            wrong = (answer + 1) % 3
            quiz = f"#err-{first['id']} [data-error-quiz]"
            page.focus(f"#err-{first['id']} input[value='{wrong}']")
            page.keyboard.press("Space")
            page.wait_for_timeout(40)
            if page.get_attribute(quiz, "data-quiz-state") != "wrong":
                fail("errors-ui", "wrong quiz option was not marked wrong")
            if (page.locator(f"{quiz} [data-error-feedback]").text_content() or "") != labels.get("wrong"):
                fail("errors-ui", "wrong quiz feedback text does not match labels")
            page.focus(f"#err-{first['id']} input[value='{answer}']")
            page.keyboard.press("Space")
            page.wait_for_timeout(40)
            if page.get_attribute(quiz, "data-quiz-state") != "correct":
                fail("errors-ui", "correct quiz option was not marked correct")
            if (page.locator(f"{quiz} [data-error-feedback]").text_content() or "") != labels.get("correct"):
                fail("errors-ui", "correct quiz feedback text does not match labels")
            if errors:
                fail("errors-ui", f"console errors at 360px: {'; '.join(errors[:3])}")
            context.close()

            wide = browser.new_context(viewport={"width": 1280, "height": 900})
            wide_page = wide.new_page()
            wide_errors = []
            wide_page.on("console", lambda msg: wide_errors.append(msg.text) if msg.type == "error" else None)
            wide_page.on("pageerror", lambda exc: wide_errors.append(str(exc)))
            wide_page.goto(url, wait_until="load")
            wide_page.wait_for_selector("[data-errors-search]:not([hidden])", timeout=5000)
            if wide_page.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("errors-ui", "errors page at 1280px does not have exactly one h1")
            if wide_page.eval_on_selector_all("[data-error-item]", "nodes => nodes.length") != expected:
                fail("errors-ui", "errors page at 1280px does not render all cards")
            wide_page.fill("[data-errors-input]", traceback_for(first))
            wide_page.focus("[data-errors-button]")
            wide_page.keyboard.press("Enter")
            wide_page.wait_for_selector("[data-errors-results] a", timeout=5000)
            wide_info = overflow_of(wide_page)
            if wide_info["scroll"] > wide_info["width"] + 1:
                fail("errors-ui", f"errors page overflows at 1280px: {wide_info}")
            if wide_errors:
                fail("errors-ui", f"console errors at 1280px: {'; '.join(wide_errors[:3])}")
            wide.close()

            plain = browser.new_context(viewport={"width": 360, "height": 800}, java_script_enabled=False)
            nojs = plain.new_page()
            nojs.goto(url, wait_until="load")
            if nojs.eval_on_selector_all("h1", "nodes => nodes.length") != 1:
                fail("errors-ui", "errors page without javascript does not have one h1")
            if nojs.locator("[data-errors-search]").is_visible():
                fail("errors-ui", "search box is visible without javascript")
            if nojs.eval_on_selector_all("[data-error-item]", "nodes => nodes.length") != expected:
                fail("errors-ui", "error cards are not rendered without javascript")
            first_message = nojs.locator(f"#err-{first['id']} .errors__msg").text_content() or ""
            if first_message.strip() != first["message"]:
                fail("errors-ui", "no-javascript message does not match the recorded output")
            first_bad = nojs.locator(f"#err-{first['id']} .errors__code").first.text_content() or ""
            if first_bad.strip() != first["bad"].strip():
                fail("errors-ui", "no-javascript bad code block does not match the source")
            if not nojs.locator(f"#err-{first['id']} [data-error-reveal]").is_visible():
                fail("errors-ui", "answer reveal is not usable without javascript")
            nojs_text = nojs.locator(".errors noscript").text_content() or ""
            if not nojs_text.strip():
                fail("errors-ui", "noscript fallback note is empty")
            nojs_info = overflow_of(nojs)
            if nojs_info["scroll"] > nojs_info["width"] + 1:
                fail("errors-ui", f"errors page overflows at 360px without javascript: {nojs_info}")
            plain.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(
        f"errors page checked: {expected} errors, keyboard traceback search, quiz feedback, "
        "no-javascript fallback"
    )


def check_asset_budget():
    if not PUBLIC.exists():
        fail("budget", "public/ is missing, run hugo --minify first")
        return
    ref = re.compile(r'(?:href|src)=(?:"([^"]+)"|([^\s>]+))')
    cache = {}

    def gzip_kb(path):
        if path not in cache:
            cache[path] = len(gzip.compress(path.read_bytes(), 9)) / 1024
        return cache[path]

    def local(url):
        if not url.startswith(BASE + "/"):
            return None
        clean = url[len(BASE) + 1:].split("?")[0].split("#")[0]
        target = PUBLIC / clean
        return target if target.is_file() else None

    pages = 0
    for page in sorted(PUBLIC.rglob("index.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        css = set()
        js = set()
        for quoted, bare in ref.findall(html):
            target = local(quoted or bare)
            if not target:
                continue
            if target.suffix == ".css":
                css.add(target)
            elif target.suffix == ".js":
                js.add(target)
        relative = page.relative_to(PUBLIC).as_posix()
        heavy = 'data-game=' in html or "data-python-engine" in html or "data-parsons" in html or "data-fade" in html or "data-review-app" in html or "data-errors-app" in html
        js_limit = BUDGET_JS_INTERACTIVE if heavy else BUDGET_JS_PAGE
        js_size = sum(gzip_kb(path) for path in js)
        css_size = sum(gzip_kb(path) for path in css)
        html_size = gzip_kb(page)
        pages += 1
        if js_size > js_limit:
            fail("budget", f"{relative}: js {js_size:.1f} KB gzip over {js_limit} KB in {len(js)} files")
        if css_size > BUDGET_CSS:
            fail("budget", f"{relative}: css {css_size:.1f} KB gzip over {BUDGET_CSS} KB")
        if html_size > BUDGET_HTML:
            fail("budget", f"{relative}: html {html_size:.1f} KB gzip over {BUDGET_HTML} KB")
    print(f"asset budget checked on {pages} pages, limits: css {BUDGET_CSS} KB, js {BUDGET_JS_PAGE}/{BUDGET_JS_INTERACTIVE} KB, html {BUDGET_HTML} KB")


def main():
    global FAST, FULL
    stage = "all"
    args = sys.argv[1:]
    if "--stage" in args:
        stage = args[args.index("--stage") + 1]
    FAST = "--fast" in args
    FULL = "--full" in args
    if FAST and FULL:
        print("choose one of --fast or --full")
        return 2
    if FAST:
        stage = "static"
    if FULL:
        stage = "all"

    if stage in ("all", "static"):
        with Stage("readability"):
            check_further_reading_and_solutions()
        with Stage("exceptions"):
            check_exception_reasons()
        with Stage("python"):
            if FAST:
                print("fast mode: python blocks are not executed")
            else:
                check_python_blocks()
        with Stage("comments"):
            check_comments_and_symbols()
        with Stage("dates"):
            check_dates()
        with Stage("sources"):
            check_sources()
        with Stage("traces"):
            check_traces()
        with Stage("parsons"):
            check_parsons()
        with Stage("fade"):
            check_fade()
        with Stage("review"):
            check_review()
        with Stage("errors"):
            check_errors()
    if stage in ("all", "built"):
        with Stage("budget"):
            check_asset_budget()
        with Stage("links"):
            check_links()
        with Stage("rendered"):
            if FAST:
                print("fast mode: rendered pages are not opened")
            else:
                check_rendered()
        with Stage("traces-ui"):
            check_trace_pages()
        with Stage("parsons-ui"):
            check_parsons_pages()
        with Stage("fade-ui"):
            check_fade_pages()
        with Stage("review-ui"):
            check_review_pages()
        with Stage("errors-ui"):
            check_errors_pages()

    grouped = {}
    for check, message in problems:
        grouped.setdefault(check, []).append(message)
    for check in sorted(grouped):
        print(f"[{check}] {len(grouped[check])} problem(s)")
        for message in grouped[check][:40]:
            print("   ", message)
        if len(grouped[check]) > 40:
            print(f"    ... and {len(grouped[check]) - 40} more")
    print(f"total problems: {len(problems)}")
    for name, elapsed in TIMINGS:
        print(f"  stage {name}: {elapsed:.1f}s")
    print(f"total time: {sum(elapsed for _, elapsed in TIMINGS):.1f}s")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
