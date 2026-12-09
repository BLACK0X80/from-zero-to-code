(function () {
  "use strict";

  var registry = {};
  var booted = false;

  function boot() {
    if (booted) return;
    booted = true;
    document.querySelectorAll("[data-game]").forEach(function (shell) {
      var init = registry[shell.getAttribute("data-game")];
      if (typeof init === "function") {
        init(shell);
      }
    });
  }

  window.SifrGames = {
    register: function (name, init) {
      registry[name] = init;
    },
    boot: boot
  };

  document.addEventListener("DOMContentLoaded", boot);
  if (document.readyState === "complete") {
    boot();
  }
})();
