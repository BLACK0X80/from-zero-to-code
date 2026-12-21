import functools
import importlib.util
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

spec = importlib.util.spec_from_file_location("audit", Path(__file__).resolve().parent / "audit.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

port = 8799
if len(sys.argv) > 1:
    port = int(sys.argv[1])

public = audit.ROOT / "public"
if not public.is_dir():
    print("public/ is missing, run hugo --minify first")
    raise SystemExit(1)

handler = functools.partial(audit.BaseHandler, directory=str(public))
server = audit.ThreadingHTTPServer(("127.0.0.1", port), handler)
print(f"serving {public} at http://127.0.0.1:{port}{audit.BASE}/")
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
