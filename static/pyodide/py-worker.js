(function () {
  "use strict";

  var pyodide = null;
  var busy = false;
  var stdinLines = [];
  var out = [];
  var errs = [];

  function send(message) {
    self.postMessage(message);
  }

  function tidyTraceback(text) {
    var raw = String(text || "").replace(/\s+$/, "");
    if (raw.indexOf("Traceback") === -1) return raw;
    var lines = raw.split("\n");
    var cleaned = [];
    for (var i = 0; i < lines.length; i += 1) {
      var line = lines[i];
      if (line.indexOf("/lib/python3") !== -1 && line.indexOf("_pyodide") !== -1) continue;
      if (line.indexOf("File \"/lib/python3") === 0 && line.indexOf("_pyodide") !== -1) continue;
      if (/^\s*\^+\s*$/.test(line)) continue;
      if (/^\s*(coroutine = |\.run\(|CodeRunner\(|self\.ast =|mod = compile\()/.test(line)) continue;
      if (line.indexOf("File \"<exec>\"") === 0) {
        cleaned.push(line);
        continue;
      }
      cleaned.push(line);
    }
    var joined = cleaned.join("\n").replace(/Traceback \(most recent call last\):\n(\s*File "<exec>")/g, "Traceback (most recent call last):\n$1");
    return joined.replace(/\n{3,}/g, "\n\n").replace(/\s+$/, "");
  }

  async function boot(payload) {
    if (pyodide) return;
    importScripts(payload.indexURL + "pyodide.js");
    pyodide = await loadPyodide({ indexURL: payload.indexURL });
    var notes = [];
    try {
      await pyodide.loadPackage("sqlite3");
    } catch (err) {
      notes.push(String(err && err.message ? err.message : err));
    }
    if (notes.length) send({ type: "notice", text: notes.join(" ") });
  }

  self.onmessage = async function (event) {
    var message = event.data || {};

    if (message.type === "boot") {
      try {
        await boot(message);
        send({ type: "booted" });
      } catch (err) {
        send({ type: "bootfail", error: String(err && err.message ? err.message : err) });
      }
      return;
    }

    if (message.type !== "run") return;

    if (!pyodide) {
      send({ type: "done", stdout: "", stderr: "", error: "المحرك لسه بيجهز.", notReady: true });
      return;
    }
    if (busy) {
      send({ type: "busy" });
      return;
    }

    busy = true;
    out = [];
    errs = [];

    stdinLines = [];
    var inputText = String(message.input === undefined ? "" : message.input);
    if (inputText !== "") {
      stdinLines = inputText.split(/\r?\n/);
      if (stdinLines.length && stdinLines[stdinLines.length - 1] === "") stdinLines.pop();
    }

    try {
      pyodide.setStdout({ batched: function (text) { out.push(text); } });
      pyodide.setStderr({ batched: function (text) { errs.push(text); } });
      pyodide.setStdin({
        stdin: function () {
          if (!stdinLines.length) return null;
          return stdinLines.shift() + "\n";
        },
        isatty: false
      });
      var namespace = pyodide.toPy({ __name__: "__main__" });
      try {
        pyodide.runPython(message.code, { globals: namespace });
      } finally {
        if (namespace && namespace.destroy) namespace.destroy();
      }
      send({ type: "done", stdout: out.join("\n"), stderr: errs.join("\n") });
    } catch (err) {
      var name = err && err.type ? String(err.type) : "";
      var body = err && err.message ? String(err.message) : String(err);
      send({
        type: "done",
        stdout: out.join("\n"),
        stderr: errs.join("\n"),
        error: tidyTraceback(body),
        errorType: name
      });
    } finally {
      busy = false;
    }
  };
})();
