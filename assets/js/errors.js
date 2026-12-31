(function () {
  "use strict";

  var MAX_RESULTS = 5;
  var TOKEN_PATTERN = /[a-z_][a-z0-9_]*/g;
  var STOP_WORDS = {
    traceback: 1, most: 1, recent: 1, call: 1, last: 1, file: 1, line: 1,
    in: 1, module: 1, from: 1, the: 1, and: 1, or: 1, a: 1, an: 1,
    to: 1, of: 1, is: 1, was: 1, were: 1, be: 1, been: 1, it: 1, that: 1,
    this: 1, on: 1, at: 1, for: 1, with: 1, as: 1, by: 1, py: 1,
    during: 1, handling: 1, above: 1, direct: 1, cause: 1, another: 1,
    previous: 1, repeat: 1, times: 1, more: 1, while: 1, into: 1
  };

  function tokenize(text) {
    var matches = String(text || "").toLowerCase().match(TOKEN_PATTERN);
    return matches || [];
  }

  function uniqueTokens(text) {
    var seen = {};
    var list = [];
    var tokens = tokenize(text);
    for (var index = 0; index < tokens.length; index += 1) {
      var token = tokens[index];
      if (seen[token] || STOP_WORDS[token]) continue;
      seen[token] = true;
      list.push(token);
    }
    return list;
  }

  function fmt(template, value) {
    return String(template === undefined || template === null ? "" : template).replace("%d", String(value));
  }

  function parseLabels(raw) {
    try {
      var parsed = JSON.parse(raw || "{}");
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch (error) {
      return {};
    }
  }

  function buildIndex(items) {
    var entries = [];
    var documentFrequency = {};
    var total = items.length;
    items.forEach(function (item, order) {
      var type = item.getAttribute("data-error-type") || "";
      var messageNode = item.querySelector(".errors__msg");
      var message = messageNode ? messageNode.textContent || "" : "";
      var typeTokens = {};
      tokenize(type).forEach(function (token) {
        typeTokens[token] = true;
      });
      var docTokens = {};
      tokenize(type + " " + message).forEach(function (token) {
        if (STOP_WORDS[token]) return;
        if (!docTokens[token]) {
          docTokens[token] = true;
          documentFrequency[token] = (documentFrequency[token] || 0) + 1;
        }
      });
      entries.push({
        item: item,
        order: order,
        id: item.getAttribute("data-error-id") || "",
        type: type,
        message: message,
        title: item.querySelector(".errors__title") ? item.querySelector(".errors__title").textContent || "" : "",
        tokens: docTokens,
        typeTokens: typeTokens,
        normalized: (type + " " + message).toLowerCase().replace(/\s+/g, " ").trim()
      });
    });
    var weights = {};
    Object.keys(documentFrequency).forEach(function (token) {
      var idf = Math.log((total + 1) / (documentFrequency[token] + 0.5));
      weights[token] = idf > 0 ? idf : 0.05;
    });
    entries.forEach(function (entry) {
      entry.weighted = {};
      Object.keys(entry.tokens).forEach(function (token) {
        var base = weights[token] || 0.05;
        entry.weighted[token] = entry.typeTokens[token] ? base * 2.5 : base;
      });
    });
    return entries;
  }

  function scoreEntry(entry, queryTokens, normalizedQuery) {
    var score = 0;
    for (var index = 0; index < queryTokens.length; index += 1) {
      var token = queryTokens[index];
      if (entry.weighted[token]) score += entry.weighted[token];
    }
    if (entry.normalized && normalizedQuery.indexOf(entry.normalized) !== -1) score += 8;
    return score;
  }

  function boot() {
    var app = document.querySelector("[data-errors-app]");
    if (!app) return;
    var search = app.querySelector("[data-errors-search]");
    var input = app.querySelector("[data-errors-input]");
    var button = app.querySelector("[data-errors-button]");
    var status = app.querySelector("[data-errors-status]");
    var results = app.querySelector("[data-errors-results]");
    var items = Array.prototype.slice.call(app.querySelectorAll("[data-error-item]"));
    if (!search || !input || !button || !status || !results || !items.length) return;

    var labels = parseLabels(app.getAttribute("data-labels"));
    var index = buildIndex(items);
    var timer = 0;

    Array.prototype.forEach.call(app.querySelectorAll("[data-error-reveal]"), function (node) {
      node.hidden = true;
    });

    function clearResults() {
      while (results.firstChild) results.removeChild(results.firstChild);
    }

    function renderResult(entry) {
      var li = document.createElement("li");
      li.className = "errors-search__result";
      var link = document.createElement("a");
      link.className = "errors-search__link";
      link.href = "#err-" + entry.id;
      var chip = document.createElement("span");
      chip.className = "chip errors-search__type";
      chip.setAttribute("dir", "ltr");
      chip.textContent = entry.type;
      var message = document.createElement("code");
      message.className = "errors-search__msg";
      message.setAttribute("dir", "ltr");
      message.textContent = entry.message;
      var title = document.createElement("span");
      title.className = "errors-search__name";
      title.textContent = entry.title;
      link.appendChild(chip);
      link.appendChild(message);
      link.appendChild(title);
      li.appendChild(link);
      return li;
    }

    function runSearch() {
      var query = input.value || "";
      var normalizedQuery = query.toLowerCase().replace(/\s+/g, " ").trim();
      clearResults();
      if (!normalizedQuery) {
        status.textContent = labels.idle || "";
        return;
      }
      var queryTokens = uniqueTokens(query);
      var matches = [];
      index.forEach(function (entry) {
        var score = scoreEntry(entry, queryTokens, normalizedQuery);
        if (score > 0.4) matches.push({ entry: entry, score: score });
      });
      matches.sort(function (left, right) {
        if (right.score !== left.score) return right.score - left.score;
        return left.entry.order - right.entry.order;
      });
      matches = matches.slice(0, MAX_RESULTS);
      if (!matches.length) {
        status.textContent = labels.empty || "";
        return;
      }
      status.textContent = fmt(labels.results, matches.length);
      matches.forEach(function (match) {
        results.appendChild(renderResult(match.entry));
      });
    }

    function scheduleSearch() {
      if (timer) window.clearTimeout(timer);
      timer = window.setTimeout(runSearch, 160);
    }

    input.addEventListener("input", scheduleSearch);
    button.addEventListener("click", runSearch);
    input.addEventListener("keydown", function (event) {
      if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
        event.preventDefault();
        runSearch();
      }
    });

    results.addEventListener("click", function (event) {
      var target = event.target;
      while (target && target !== results && target.tagName !== "A") target = target.parentElement;
      if (!target || target === results) return;
      var href = target.getAttribute("href") || "";
      if (href.charAt(0) !== "#") return;
      var card = document.getElementById(href.slice(1));
      if (!card) return;
      event.preventDefault();
      if (window.history && window.history.pushState) window.history.pushState(null, "", href);
      card.scrollIntoView({ block: "start" });
      card.focus({ preventScroll: true });
    });

    app.addEventListener("change", function (event) {
      var radio = event.target;
      if (!radio || !radio.hasAttribute || !radio.hasAttribute("data-error-radio")) return;
      var fieldset = radio.closest("[data-error-quiz]");
      var card = radio.closest("[data-error-item]");
      if (!fieldset || !card) return;
      var answer = parseInt(card.getAttribute("data-error-answer"), 10);
      var feedback = fieldset.querySelector("[data-error-feedback]");
      var correct = parseInt(radio.value, 10) === answer;
      fieldset.setAttribute("data-quiz-state", correct ? "correct" : "wrong");
      if (feedback) feedback.textContent = correct ? labels.correct || "" : labels.wrong || "";
    });

    search.hidden = false;
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
