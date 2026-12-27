(function () {
  "use strict";

  var root = document.documentElement;
  var STORAGE_KEY = "theme";
  var COPY = window.__COPY_I18N__ || {
    copy: "نسخ",
    copyLabel: "نسخ الكود",
    copied: "اتنسخ"
  };

  function currentTheme() {
    return root.classList.contains("theme-dark") ? "dark" : "light";
  }

  function applyTheme(theme) {
    root.classList.remove("theme-light", "theme-dark");
    root.classList.add("theme-" + theme);
    root.style.colorScheme = theme;
    var meta = document.querySelector("meta[data-theme-color]");
    if (meta) {
      meta.setAttribute("content", theme === "dark" ? "#1a1c2c" : "#f4f4f8");
    }
    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    });
  }

  function setMenu(open) {
    var nav = document.getElementById("site-nav");
    var menu = document.querySelector("[data-menu-toggle]");
    if (!nav || !menu) return;
    nav.classList.toggle("is-open", open);
    menu.setAttribute("aria-expanded", open ? "true" : "false");
    var label = open ? menu.getAttribute("data-label-close") : menu.getAttribute("data-label-open");
    if (label) menu.setAttribute("aria-label", label);
  }

  function isMenuOpen() {
    var nav = document.getElementById("site-nav");
    return !!(nav && nav.classList.contains("is-open"));
  }

  document.addEventListener("click", function (event) {
    if (!(event.target instanceof Element)) return;
    var target = event.target;

    if (target.closest("[data-theme-toggle]")) {
      var next = currentTheme() === "dark" ? "light" : "dark";
      try {
        localStorage.setItem(STORAGE_KEY, next);
      } catch (err) {
        root.setAttribute("data-storage", "off");
      }
      applyTheme(next);
      return;
    }

    if (target.closest("[data-menu-toggle]")) {
      setMenu(!isMenuOpen());
      return;
    }

    if (isMenuOpen() && !target.closest("#site-nav")) {
      setMenu(false);
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setMenu(false);
  });

  function syncThemeToggle() {
    var dark = currentTheme() === "dark";
    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", dark ? "true" : "false");
    });
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement("textarea");
      area.value = text;
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      try {
        document.execCommand("copy");
        resolve();
      } catch (err) {
        reject(err);
      }
      document.body.removeChild(area);
    });
  }

  function addCopyButtons() {
    var blocks = document.querySelectorAll(".post-content pre");
    if (!blocks.length) return;
    blocks.forEach(function (pre) {
      var button = document.createElement("button");
      button.type = "button";
      button.className = "code-copy";
      button.textContent = COPY.copy;
      button.setAttribute("aria-label", COPY.copyLabel);
      button.addEventListener("click", function () {
        var code = pre.querySelector("code");
        var text = code ? code.textContent : pre.textContent;
        copyText(text).then(function () {
          button.textContent = COPY.copied;
          window.setTimeout(function () {
            button.textContent = COPY.copy;
          }, 1500);
        }, function () {
          button.textContent = COPY.copy;
        });
      });
      pre.appendChild(button);
    });
  }

  function idle(task) {
    if (typeof window.requestIdleCallback === "function") {
      window.requestIdleCallback(task, { timeout: 2500 });
      return;
    }
    window.setTimeout(task, 200);
  }

  function initBackToTop() {
    var button = document.querySelector("[data-back-to-top]");
    if (!button) return;
    var known = false;
    var onScroll = function () {
      var visible = window.scrollY > 420;
      if (visible === known) return;
      known = visible;
      button.classList.toggle("is-visible", visible);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    button.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  function boot() {
    syncThemeToggle();
    initBackToTop();
    idle(addCopyButtons);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
