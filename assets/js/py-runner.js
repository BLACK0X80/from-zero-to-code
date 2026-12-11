(function () {
  "use strict";

  var worker = null;
  var workerURL = "";
  var indexURL = "";
  var bootPromise = null;
  var ready = false;
  var active = null;
  var defaultTimeout = 12000;

  function getConfig() {
    var shell = document.querySelector("[data-python-engine]");
    if (!shell) return false;
    workerURL = shell.getAttribute("data-python-engine") || "";
    indexURL = shell.getAttribute("data-python-index") || "";
    return !!(workerURL && indexURL);
  }

  function teardown() {
    if (worker) {
      try {
        worker.terminate();
      } catch (err) {
        /* engine already gone */
      }
    }
    worker = null;
    ready = false;
    bootPromise = null;
    active = null;
  }

  function handleMessage(event) {
    var message = event.data || {};
    if (message.type === "booted") {
      ready = true;
      return;
    }
    if (message.type === "done" || message.type === "busy") {
      if (!active) return;
      var job = active;
      active = null;
      if (message.type === "busy") {
        job.settle({ error: "فيه كود لسه بيشتغل من غير ما يخلص." });
      } else {
        job.settle(message);
      }
    }
  }

  function start() {
    if (!getConfig()) {
      return Promise.reject(new Error("engine config missing"));
    }
    worker = new Worker(workerURL);
    worker.addEventListener("message", handleMessage);
    worker.addEventListener("error", function () {
      if (active) {
        var job = active;
        active = null;
        job.settle({ error: "المحرك وقع وهو بيشتغل." });
      }
      teardown();
    });
    worker.postMessage({ type: "boot", indexURL: indexURL });

    return new Promise(function (resolve, reject) {
      var started = Date.now();
      var poll = window.setInterval(function () {
        if (ready) {
          window.clearInterval(poll);
          resolve(true);
          return;
        }
        if (!worker) {
          window.clearInterval(poll);
          reject(new Error("engine gone"));
          return;
        }
        if (Date.now() - started > 60000) {
          window.clearInterval(poll);
          teardown();
          reject(new Error("engine timeout"));
        }
      }, 60);
    });
  }

  function ensure() {
    if (ready) return Promise.resolve(true);
    if (bootPromise) return bootPromise;
    bootPromise = start().catch(function (err) {
      teardown();
      throw err;
    }).then(function (value) {
      bootPromise = null;
      return value;
    }, function (err) {
      bootPromise = null;
      throw err;
    });
    return bootPromise;
  }

  function run(code, input, options) {
    var timeout = (options && options.timeout) || defaultTimeout;
    return ensure().then(function () {
      return new Promise(function (resolve) {
        var settled = false;
        var timer = window.setTimeout(function () {
          if (settled) return;
          settled = true;
          active = null;
          teardown();
          resolve({ timedOut: true, stdout: "", stderr: "", error: "" });
        }, timeout);

        active = {
          settle: function (message) {
            if (settled) return;
            settled = true;
            window.clearTimeout(timer);
            resolve({
              timedOut: false,
              stdout: message.stdout || "",
              stderr: message.stderr || "",
              error: message.error || "",
              errorType: message.errorType || ""
            });
          }
        };

        worker.postMessage({ type: "run", code: code, input: input || "" });
      });
    });
  }

  window.SifrPython = {
    ensure: ensure,
    run: run,
    teardown: teardown,
    isReady: function () {
      return ready;
    }
  };
})();
