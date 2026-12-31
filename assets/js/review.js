(function () {
  "use strict";

  var STORAGE_KEY = "sifr.v1.review";
  var PROGRESS_KEY = "sifr.v1.progress";
  var INTERVALS = [1, 2, 4, 8, 16];
  var DAILY_SIZE = 5;
  var REQUEUE_GAP = 2;
  var MAX_IMPORT_BYTES = 2 * 1024 * 1024;

  function fmt(template) {
    var args = Array.prototype.slice.call(arguments, 1);
    var index = 0;
    return String(template === undefined || template === null ? "" : template).replace(/%[ds]/g, function () {
      var value = args[index];
      index += 1;
      return value === undefined || value === null ? "" : String(value);
    });
  }

  function parseJSON(raw, fallback) {
    try {
      return JSON.parse(raw || "");
    } catch (error) {
      return fallback;
    }
  }

  function pad2(value) {
    return value < 10 ? "0" + value : String(value);
  }

  function todayString() {
    var date = new Date();
    return date.getFullYear() + "-" + pad2(date.getMonth() + 1) + "-" + pad2(date.getDate());
  }

  function addDays(dayString, days) {
    var parts = dayString.split("-");
    var date = new Date(parseInt(parts[0], 10), parseInt(parts[1], 10) - 1, parseInt(parts[2], 10), 12);
    date.setDate(date.getDate() + days);
    return date.getFullYear() + "-" + pad2(date.getMonth() + 1) + "-" + pad2(date.getDate());
  }

  function hashText(text) {
    var hash = 2166136261;
    for (var index = 0; index < text.length; index += 1) {
      hash ^= text.charCodeAt(index);
      hash = Math.imul(hash, 16777619);
    }
    return hash >>> 0;
  }

  function toCount(value) {
    var number = Number(value);
    if (!isFinite(number) || number < 0) return 0;
    return Math.floor(number);
  }

  function isDayString(value) {
    if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    var parts = value.split("-");
    var year = parseInt(parts[0], 10);
    var month = parseInt(parts[1], 10);
    var day = parseInt(parts[2], 10);
    var date = new Date(year, month - 1, day, 12);
    return date.getFullYear() === year && date.getMonth() === month - 1 && date.getDate() === day;
  }

  function normalizeRecord(record) {
    if (!record || typeof record !== "object" || Array.isArray(record)) return null;
    var box = Number(record.box);
    if (!isFinite(box) || Math.floor(box) !== box || box < 1 || box > 5) return null;
    if (!isDayString(record.due)) return null;
    return {
      box: box,
      due: record.due,
      seen: toCount(record.seen),
      right: toCount(record.right),
      wrong: toCount(record.wrong)
    };
  }

  function boot() {
    var app = document.querySelector("[data-review-app]");
    if (!app) return;
    var labels = parseJSON(app.getAttribute("data-labels"), {});
    var src = app.getAttribute("data-review-src");
    var nodes = {
      status: app.querySelector("[data-review-status]"),
      storage: app.querySelector("[data-review-storage]"),
      modes: app.querySelectorAll("[data-review-mode]"),
      modeNote: app.querySelector("[data-review-mode-note]"),
      card: app.querySelector("[data-review-card]"),
      kind: app.querySelector("[data-review-kind]"),
      level: app.querySelector("[data-review-level]"),
      topic: app.querySelector("[data-review-topic]"),
      question: app.querySelector("[data-review-question]"),
      counter: app.querySelector("[data-review-counter]"),
      questionActions: app.querySelector("[data-review-question-actions]"),
      think: app.querySelector("[data-review-think]"),
      thinkPanel: app.querySelector("[data-review-think-panel]"),
      reveal: app.querySelector("[data-review-reveal]"),
      answer: app.querySelector("[data-review-answer]"),
      answerText: app.querySelector("[data-review-answer-text]"),
      explain: app.querySelector("[data-review-explain]"),
      known: app.querySelector("[data-review-known]"),
      again: app.querySelector("[data-review-again]"),
      empty: app.querySelector("[data-review-empty]"),
      emptyText: app.querySelector("[data-review-empty-text]"),
      statTotal: app.querySelector('[data-review-stat="total"]'),
      statReviewed: app.querySelector('[data-review-stat="reviewed"]'),
      statDue: app.querySelector('[data-review-stat="due"]'),
      boxes: app.querySelectorAll("[data-review-box]"),
      exportBtn: app.querySelector("[data-review-export]"),
      importBtn: app.querySelector("[data-review-import-button]"),
      importInput: app.querySelector("[data-review-import]"),
      ioStatus: app.querySelector("[data-review-io-status]")
    };
    if (!nodes.card || !nodes.status || !nodes.think || !nodes.reveal || !nodes.known || !nodes.again) return;
    var modeNoteDeck = nodes.modeNote ? nodes.modeNote.textContent : "";
    var modeNoteDaily = labels.dailyNote || modeNoteDeck;
    var storageOk = true;
    var allCards = [];
    var cardMap = {};
    var state = { cards: {} };
    var queue = [];
    var current = null;
    var activeMode = "deck";
    var hadCards = false;
    var sessionDone = 0;
    var dataLoaded = false;

    try {
      var probe = "__sifr_review_probe__";
      window.localStorage.setItem(probe, "1");
      window.localStorage.removeItem(probe);
    } catch (error) {
      storageOk = false;
    }

    function showStorageWarning() {
      if (nodes.storage) nodes.storage.hidden = false;
    }

    function readDoneLessons() {
      try {
        var raw = window.localStorage.getItem(PROGRESS_KEY);
        if (!raw) return {};
        var parsed = JSON.parse(raw);
        if (!parsed || typeof parsed !== "object" || !parsed.done || typeof parsed.done !== "object") return {};
        return parsed.done;
      } catch (error) {
        return {};
      }
    }

    function loadState() {
      if (!storageOk) return { cards: {} };
      try {
        var raw = window.localStorage.getItem(STORAGE_KEY);
        if (!raw) return { cards: {} };
        var parsed = JSON.parse(raw);
        if (!parsed || typeof parsed !== "object" || !parsed.cards || typeof parsed.cards !== "object" || Array.isArray(parsed.cards)) {
          return { cards: {} };
        }
        var cards = {};
        Object.keys(parsed.cards).forEach(function (id) {
          var record = normalizeRecord(parsed.cards[id]);
          if (record) cards[id] = record;
        });
        return { cards: cards };
      } catch (error) {
        return { cards: {} };
      }
    }

    function persist() {
      if (!storageOk) {
        showStorageWarning();
        return;
      }
      try {
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify({ version: 1, cards: state.cards }));
      } catch (error) {
        storageOk = false;
        showStorageWarning();
      }
    }

    function isDue(card) {
      var record = state.cards[card.id];
      if (!record) return true;
      return record.due <= todayString();
    }

    function buildDeckQueue() {
      var ids = [];
      allCards.forEach(function (card) {
        if (isDue(card)) ids.push(card.id);
      });
      return ids;
    }

    function buildDailyQueue() {
      var done = readDoneLessons();
      var eligible = allCards.filter(function (card) {
        return card.kind === "quiz" && card.lesson && done[card.lesson];
      });
      if (!eligible.length) return [];
      var seed = todayString();
      var ranked = eligible.map(function (card, index) {
        return { card: card, index: index, key: hashText(seed + ":" + card.id) };
      });
      ranked.sort(function (left, right) {
        return left.key - right.key || left.index - right.index;
      });
      return ranked.slice(0, DAILY_SIZE).map(function (entry) {
        return entry.card.id;
      });
    }

    function updateStats() {
      var today = todayString();
      var total = allCards.length;
      var boxes = [0, 0, 0, 0, 0];
      var reviewed = 0;
      var due = 0;
      allCards.forEach(function (card) {
        var record = state.cards[card.id];
        if (record) {
          reviewed += 1;
          boxes[record.box - 1] += 1;
          if (record.due <= today) due += 1;
        } else {
          boxes[0] += 1;
          due += 1;
        }
      });
      if (nodes.statTotal) nodes.statTotal.textContent = String(total);
      if (nodes.statReviewed) nodes.statReviewed.textContent = String(reviewed);
      if (nodes.statDue) nodes.statDue.textContent = String(due);
      nodes.boxes.forEach(function (node, index) {
        if (boxes[index] !== undefined) node.textContent = String(boxes[index]);
      });
    }

    function showEmpty() {
      current = null;
      nodes.card.hidden = true;
      nodes.empty.hidden = false;
      nodes.card.setAttribute("data-review-phase", "done");
      var reason = "deck-empty";
      var text = labels.deckEmpty || "";
      if (activeMode === "deck") {
        if (hadCards) {
          reason = "deck-done";
          text = fmt(labels.deckDone, sessionDone);
        }
      } else if (hadCards) {
        reason = "daily-done";
        text = fmt(labels.dailyDone, sessionDone);
      } else {
        reason = "daily-empty";
        text = labels.dailyEmpty || "";
      }
      app.setAttribute("data-review-state", reason);
      nodes.emptyText.textContent = text;
      return text;
    }

    function renderNext() {
      if (!queue.length) return false;
      var id = queue[0];
      var card = cardMap[id];
      if (!card) {
        queue.shift();
        return renderNext();
      }
      current = card;
      hadCards = true;
      app.removeAttribute("data-review-state");
      nodes.card.hidden = false;
      nodes.empty.hidden = true;
      nodes.card.setAttribute("data-review-card-id", card.id);
      nodes.card.setAttribute("data-review-card-kind", card.kind);
      nodes.card.setAttribute("data-review-card-lesson", card.lesson || "");
      nodes.card.setAttribute("data-review-phase", "question");
      nodes.kind.textContent = card.kind === "glossary" ? (labels.kindGlossary || "") : (labels.kindQuiz || "");
      nodes.level.textContent = card.level || "";
      nodes.topic.textContent = card.kind === "quiz" ? (card.topic || "") : "";
      nodes.question.innerHTML = card.question || "";
      nodes.answerText.innerHTML = "";
      nodes.explain.innerHTML = "";
      nodes.explain.hidden = true;
      nodes.answer.hidden = true;
      nodes.thinkPanel.hidden = true;
      nodes.questionActions.hidden = false;
      nodes.counter.textContent = fmt(labels.counter, queue.length);
      return true;
    }

    function startMode(nextMode, moveFocus) {
      activeMode = nextMode;
      nodes.modes.forEach(function (button) {
        var active = button.getAttribute("data-review-mode") === nextMode;
        button.setAttribute("aria-pressed", active ? "true" : "false");
        button.classList.toggle("is-active", active);
        button.classList.toggle("btn--ghost", !active);
      });
      if (nodes.modeNote) {
        nodes.modeNote.textContent = nextMode === "daily" ? modeNoteDaily : modeNoteDeck;
      }
      queue = nextMode === "daily" ? buildDailyQueue() : buildDeckQueue();
      hadCards = false;
      sessionDone = 0;
      updateStats();
      var hasCard = renderNext();
      if (hasCard) {
        nodes.status.textContent = fmt(labels.counter, queue.length);
        if (moveFocus) nodes.think.focus();
      } else {
        nodes.status.textContent = showEmpty();
        if (moveFocus) nodes.empty.focus();
      }
    }

    function think() {
      if (!current) return;
      nodes.card.setAttribute("data-review-phase", "think");
      nodes.questionActions.hidden = true;
      nodes.thinkPanel.hidden = false;
      if (labels.thinkAnnounce) nodes.status.textContent = labels.thinkAnnounce;
      nodes.reveal.focus();
    }

    function reveal() {
      if (!current) return;
      nodes.card.setAttribute("data-review-phase", "answer");
      nodes.thinkPanel.hidden = true;
      nodes.answer.hidden = false;
      nodes.answerText.innerHTML = current.answer || "";
      nodes.explain.innerHTML = current.explain || "";
      nodes.explain.hidden = !current.explain;
      if (labels.answerAnnounce) nodes.status.textContent = labels.answerAnnounce;
      nodes.known.focus();
    }

    function grade(known) {
      if (!current) return;
      var id = current.id;
      var today = todayString();
      var previous = state.cards[id];
      var previousBox = previous ? previous.box : 1;
      var record;
      if (known) {
        var nextBox = Math.min(5, previousBox + 1);
        record = {
          box: nextBox,
          due: addDays(today, INTERVALS[nextBox - 1]),
          seen: (previous ? previous.seen : 0) + 1,
          right: (previous ? previous.right : 0) + 1,
          wrong: previous ? previous.wrong : 0
        };
      } else {
        record = {
          box: 1,
          due: today,
          seen: (previous ? previous.seen : 0) + 1,
          right: previous ? previous.right : 0,
          wrong: (previous ? previous.wrong : 0) + 1
        };
      }
      state.cards[id] = record;
      persist();
      queue.shift();
      if (known) {
        sessionDone += 1;
      } else {
        var position = Math.min(REQUEUE_GAP, queue.length);
        queue.splice(position, 0, id);
      }
      updateStats();
      current = null;
      var hasCard = renderNext();
      var message = known ? fmt(labels.knownSaved, record.box, queue.length) : fmt(labels.againSaved, queue.length);
      if (hasCard) {
        nodes.status.textContent = message;
        nodes.think.focus();
      } else {
        nodes.status.textContent = showEmpty();
        nodes.empty.focus();
      }
    }

    function exportProgress() {
      if (!dataLoaded) return;
      var today = todayString();
      var payload = { app: "sifr-review", version: 1, exported: today, cards: state.cards };
      var blob = new Blob([JSON.stringify(payload, null, 2) + "\n"], { type: "application/json" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url;
      link.download = "sifr-review-" + today + ".json";
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.setTimeout(function () {
        URL.revokeObjectURL(url);
      }, 1500);
      nodes.ioStatus.textContent = fmt(labels.exportDone, Object.keys(state.cards).length);
    }

    function applyImportText(text) {
      var parsed = parseJSON(text, null);
      if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
        nodes.ioStatus.textContent = labels.importBad || "";
        return;
      }
      if (parsed.version !== 1 || !parsed.cards || typeof parsed.cards !== "object" || Array.isArray(parsed.cards)) {
        nodes.ioStatus.textContent = labels.importBad || "";
        return;
      }
      var rawIds = Object.keys(parsed.cards);
      var next = {};
      var valid = true;
      rawIds.forEach(function (id) {
        var record = cardMap[id] ? normalizeRecord(parsed.cards[id]) : null;
        if (!record) {
          valid = false;
          return;
        }
        next[id] = record;
      });
      if (!valid) {
        nodes.ioStatus.textContent = labels.importBad || "";
        return;
      }
      state.cards = next;
      persist();
      updateStats();
      nodes.ioStatus.textContent = fmt(labels.importDone, Object.keys(next).length);
      if (dataLoaded) startMode(activeMode, false);
    }

    function importFile(file) {
      if (!dataLoaded || !file) return;
      if (file.size > MAX_IMPORT_BYTES) {
        nodes.ioStatus.textContent = labels.importBad || "";
        return;
      }
      var reader = new FileReader();
      reader.onload = function () {
        applyImportText(String(reader.result || ""));
      };
      reader.onerror = function () {
        nodes.ioStatus.textContent = labels.importReadError || "";
      };
      reader.readAsText(file);
    }

    nodes.modes.forEach(function (button) {
      button.addEventListener("click", function () {
        if (!dataLoaded) return;
        var next = button.getAttribute("data-review-mode");
        if (next && next !== activeMode) startMode(next, true);
      });
    });
    nodes.think.addEventListener("click", think);
    nodes.reveal.addEventListener("click", reveal);
    nodes.known.addEventListener("click", function () {
      grade(true);
    });
    nodes.again.addEventListener("click", function () {
      grade(false);
    });
    if (nodes.exportBtn) nodes.exportBtn.addEventListener("click", exportProgress);
    if (nodes.importBtn && nodes.importInput) {
      nodes.importBtn.addEventListener("click", function () {
        if (dataLoaded) nodes.importInput.click();
      });
      nodes.importInput.addEventListener("change", function () {
        var file = nodes.importInput.files && nodes.importInput.files[0];
        nodes.importInput.value = "";
        importFile(file);
      });
    }

    app.hidden = false;
    if (!storageOk) showStorageWarning();
    if (!src || typeof window.fetch !== "function") {
      nodes.status.textContent = labels.loadError || "";
      return;
    }
    window.fetch(src).then(function (response) {
      if (!response.ok) throw new Error("http " + response.status);
      return response.json();
    }).then(function (data) {
      if (!data || !Array.isArray(data.cards) || !data.cards.length) throw new Error("bad data");
      allCards = data.cards;
      cardMap = {};
      allCards.forEach(function (card) {
        if (card && card.id) cardMap[card.id] = card;
      });
      state = loadState();
      Object.keys(state.cards).forEach(function (id) {
        if (!cardMap[id]) delete state.cards[id];
      });
      dataLoaded = true;
      startMode("deck", false);
    }).catch(function () {
      nodes.status.textContent = labels.loadError || "";
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
