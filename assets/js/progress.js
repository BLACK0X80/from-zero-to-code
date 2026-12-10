(function () {
  "use strict";

  var STORAGE_KEY = "sifr.v1.progress";
  var memory = { done: {}, xp: 0, badges: {} };
  var storageOk = true;

  try {
    var probe = "__sifr_probe__";
    window.localStorage.setItem(probe, "1");
    window.localStorage.removeItem(probe);
  } catch (err) {
    storageOk = false;
  }

  function read() {
    if (!storageOk) return memory;
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return { done: {}, xp: 0, badges: {} };
      var parsed = JSON.parse(raw);
      return {
        done: parsed.done || {},
        xp: typeof parsed.xp === "number" ? parsed.xp : 0,
        badges: parsed.badges || {}
      };
    } catch (err) {
      return { done: {}, xp: 0, badges: {} };
    }
  }

  function write(state) {
    memory = state;
    if (!storageOk) return;
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (err) {
      storageOk = false;
    }
  }

  function levelFor(xp) {
    return Math.floor(xp / 200) + 1;
  }

  function earnedBadges(state) {
    var map = window.__SIFR_LEVELS__ || {};
    var earned = {};
    Object.keys(map).forEach(function (levelId) {
      var slugs = map[levelId] || [];
      if (!slugs.length) return;
      var complete = slugs.every(function (slug) {
        return !!state.done[slug];
      });
      if (complete) earned[levelId] = true;
    });
    return earned;
  }

  function paint() {
    var state = read();
    var bars = document.querySelectorAll("[data-xp-bar]");
    var doneCount = Object.keys(state.done).length;
    var badges = earnedBadges(state);
    state.badges = badges;
    if (!bars.length && !document.querySelector("[data-badge-id]") && !document.querySelector("[data-lesson-id]") && !document.querySelector("[data-stat]")) return;
    var xp = state.xp;
    var level = levelFor(xp);
    var within = xp % 200;
    var pct = Math.round((within / 200) * 100);
    bars.forEach(function (bar) {
      bar.hidden = false;
      var levelEl = bar.querySelector("[data-xp-level]");
      var fillEl = bar.querySelector("[data-xp-fill]");
      var valueEl = bar.querySelector("[data-xp-value]");
      var trackEl = bar.querySelector("[data-xp-track]");
      if (levelEl) levelEl.textContent = "Level " + level;
      if (fillEl) fillEl.style.width = pct + "%";
      if (trackEl) trackEl.setAttribute("aria-valuenow", String(pct));
      if (valueEl) valueEl.textContent = xp + " XP · " + doneCount + " / " + (window.__SIFR_TOTAL_LESSONS__ || "?");
    });
    var tiles = document.querySelectorAll("[data-stat]");
    tiles.forEach(function (tile) {
      var key = tile.getAttribute("data-stat");
      if (key === "xp") tile.textContent = String(xp);
      if (key === "done") tile.textContent = String(doneCount);
      if (key === "level") tile.textContent = String(level);
      if (key === "badges") tile.textContent = String(Object.keys(badges).length);
    });
    document.querySelectorAll("[data-lesson-id]").forEach(function (el) {
      var id = el.getAttribute("data-lesson-id");
      el.classList.toggle("is-done", !!state.done[id]);
      var label = el.querySelector("[data-complete-label]");
      if (label) {
        label.textContent = state.done[id]
          ? (label.getAttribute("data-done-text") || "تم")
          : (label.getAttribute("data-todo-text") || "خلصت الدرس");
        label.setAttribute("aria-pressed", state.done[id] ? "true" : "false");
      }
    });
    document.querySelectorAll("[data-badge-id]").forEach(function (el) {
      var id = el.getAttribute("data-badge-id");
      el.classList.toggle("is-earned", !!badges[id]);
      var label = el.querySelector("[data-badge-state]");
      if (label) {
        label.textContent = badges[id]
          ? label.getAttribute("data-unlocked-text") || "مفتوحة"
          : label.getAttribute("data-locked-text") || "مقفولة";
      }
    });
  }

  function toggleLesson(id, xpValue) {
    var state = read();
    var done = Object.assign({}, state.done);
    if (done[id]) {
      delete done[id];
      state.xp = Math.max(0, state.xp - xpValue);
    } else {
      done[id] = true;
      state.xp = state.xp + xpValue;
    }
    state.done = done;
    state.badges = earnedBadges(state);
    write(state);
    paint();
  }

  function reset() {
    write({ done: {}, xp: 0, badges: {} });
    paint();
  }

  document.addEventListener("click", function (event) {
    if (!(event.target instanceof Element)) return;
    var toggle = event.target.closest("[data-lesson-id]");
    if (toggle) {
      event.preventDefault();
      toggleLesson(
        toggle.getAttribute("data-lesson-id"),
        parseInt(toggle.getAttribute("data-xp-value") || "50", 10)
      );
      return;
    }
    if (event.target.closest("[data-reset-progress]")) {
      if (window.confirm(document.body.getAttribute("data-reset-confirm") || "متأكد؟")) {
        reset();
      }
    }
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", paint);
  } else {
    paint();
  }

  window.SifrProgress = { read: read, paint: paint, reset: reset, storageOk: storageOk };
})();
