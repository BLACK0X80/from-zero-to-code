# Pyodide — CPython in the browser

These files are a local, self-hosted copy of Pyodide 0.27.8, which runs real
CPython 3.12.7 compiled to WebAssembly. The site loads them only on lesson
pages that contain a `playground` shortcode. Nothing is fetched from a CDN.

| File | Purpose |
| --- | --- |
| `pyodide.js` | Loader that boots the runtime |
| `pyodide.asm.js` | Emscripten glue code |
| `pyodide.asm.wasm` | CPython interpreter as WebAssembly |
| `python_stdlib.zip` | Python standard library |
| `pyodide-lock.json` | Package index used by `loadPackage` |
| `sqlite3-1.0.0-cp312-cp312-pyodide_2024_0_wasm32.whl` | `sqlite3` module, unvendored from the stdlib |
| `py-worker.js` | Our Web Worker that runs student code off the main thread |
| `LICENSE` | Mozilla Public License 2.0 |

## Upgrading

1. Download the same five files from the matching Pyodide release.
2. Copy them here, keeping the file names.
3. Download the `sqlite3` wheel named in `pyodide-lock.json` and copy it here too.
4. Rebuild the site and confirm a lesson playground still runs.

## Why a Worker

`py-worker.js` runs the interpreter in a dedicated Web Worker. If a student
writes an infinite loop, the main thread keeps responding, the 12 second guard
terminates the worker, and the next run boots a fresh one.
