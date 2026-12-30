(function () {
  "use strict";

  var STORAGE_KEY = "sifr.v1.parsons";
  var STEP = 4;
  var MAX_INDENT = 24;
  var storeOk = true;

  try {
    var probe = "__sifr_parsons_probe__";
    window.localStorage.setItem(probe, "1");
    window.localStorage.removeItem(probe);
  } catch (error) {
    storeOk = false;
  }

  function loadStore() {
    if (!storeOk) return {};
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return {};
      var parsed = JSON.parse(raw);
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch (error) {
      return {};
    }
  }

  function saveStore(map) {
    if (!storeOk) return;
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(map));
    } catch (error) {
      storeOk = false;
    }
  }

  function parseJSON(raw, fallback) {
    try {
      return JSON.parse(raw || "");
    } catch (error) {
      return fallback;
    }
  }

  function fmt(template) {
    var args = Array.prototype.slice.call(arguments, 1);
    var index = 0;
    return String(template === undefined || template === null ? "" : template).replace(/%[ds]/g, function () {
      var value = args[index];
      index += 1;
      return value === undefined || value === null ? "" : String(value);
    });
  }

  function leadingSpaces(text) {
    var count = 0;
    while (count < text.length && text.charAt(count) === " ") count += 1;
    return count;
  }

  function init(shell) {
    var labels = parseJSON(shell.getAttribute("data-labels"), {});
    var data = parseJSON(shell.getAttribute("data-puzzle"), null);
    if (!data || !data.solution || !data.solution.length || !data.scramble) return;
    var id = shell.getAttribute("data-parsons-id") || data.id;
    var blocks = [];
    var solutionCount = data.solution.length;
    data.solution.forEach(function (line, index) {
      var text = String(line);
      blocks[index] = { id: index, code: text.replace(/^ +/, ""), kind: "solution", target: leadingSpaces(text), why: "" };
    });
    (data.distractors || []).forEach(function (item, offset) {
      var index = solutionCount + offset;
      blocks[index] = { id: index, code: String(item.code || ""), kind: "distractor", target: 0, why: String(item.why || "") };
    });
    var scramble = data.scramble.slice();
    var fallback = shell.querySelector("[data-parsons-fallback]");
    var app = shell.querySelector("[data-parsons-app]");
    var poolEl = shell.querySelector("[data-parsons-pool]");
    var answerEl = shell.querySelector("[data-parsons-answer]");
    var poolEmpty = shell.querySelector("[data-parsons-pool-empty]");
    var answerEmpty = shell.querySelector("[data-parsons-empty]");
    var poolCount = shell.querySelector("[data-parsons-pool-count]");
    var answerCount = shell.querySelector("[data-parsons-answer-count]");
    var checkBtn = shell.querySelector("[data-parsons-check]");
    var hintBtn = shell.querySelector("[data-parsons-hint]");
    var resetBtn = shell.querySelector("[data-parsons-reset]");
    var hintsBox = shell.querySelector("[data-parsons-hints]");
    var hintList = shell.querySelector("[data-parsons-hint-list]");
    var feedback = shell.querySelector("[data-parsons-feedback]");
    var orderLive = shell.querySelector("[data-parsons-order]");
    var solvedBadge = shell.querySelector("[data-parsons-solved]");
    if (!poolEl || !answerEl || !checkBtn || !hintBtn || !resetBtn) return;

    var state = {
      pool: scramble.slice(),
      answer: [],
      hints: 0,
      attempts: 0,
      solved: false,
      success: false,
      marks: {},
      dragged: null
    };
    var saved = loadStore();
    if (saved[id] && saved[id].solved) {
      state.solved = true;
      if (solvedBadge) solvedBadge.hidden = false;
    }

    function orderText() {
      var parts = state.answer.map(function (entry, index) {
        var block = blocks[entry.id];
        return fmt(labels.orderItem, index + 1, block.code, entry.indent);
      }).join(" ");
      return parts ? fmt(labels.orderPrefix, parts) : labels.orderNone;
    }

    function announce(message) {
      if (!orderLive) return;
      orderLive.textContent = (message ? message + " " : "") + orderText();
    }

    function persist() {
      var map = loadStore();
      map[id] = { solved: Boolean(state.solved), attempts: state.attempts };
      saveStore(map);
    }

    function clearForChange() {
      state.marks = {};
      state.success = false;
      feedback.textContent = "";
    }

    function findAnswerIndex(blockId) {
      for (var i = 0; i < state.answer.length; i += 1) {
        if (state.answer[i].id === blockId) return i;
      }
      return -1;
    }

    function removeFromPool(blockId) {
      var index = state.pool.indexOf(blockId);
      if (index >= 0) state.pool.splice(index, 1);
      return index;
    }

    function removeFromAnswer(blockId) {
      var index = findAnswerIndex(blockId);
      if (index < 0) return null;
      return state.answer.splice(index, 1)[0];
    }

    function moveToAnswer(blockId, index, indent) {
      var existing = removeFromAnswer(blockId);
      removeFromPool(blockId);
      var entry = existing || { id: blockId, indent: 0 };
      if (typeof indent === "number") entry.indent = indent;
      if (index === undefined || index === null || index > state.answer.length) index = state.answer.length;
      if (index < 0) index = 0;
      state.answer.splice(index, 0, entry);
      return entry;
    }

    function moveToPool(blockId, index) {
      removeFromAnswer(blockId);
      removeFromPool(blockId);
      if (index === undefined || index === null || index > state.pool.length) index = state.pool.length;
      if (index < 0) index = 0;
      state.pool.splice(index, 0, blockId);
    }

    function makeBlock(block, entry, index, inAnswer) {
      var button = document.createElement("button");
      button.type = "button";
      button.className = "parsons__block";
      button.setAttribute("data-block", String(block.id));
      button.setAttribute("draggable", "true");
      var baseLabel;
      if (inAnswer) {
        button.style.setProperty("--indent", entry.indent * 6 + "px");
        baseLabel = fmt(labels.blockAnswer, index + 1, block.code, entry.indent);
      } else {
        baseLabel = fmt(labels.blockPool, block.code);
      }
      if (inAnswer && state.success) button.classList.add("is-ok");
      var mark = state.marks[block.id];
      if (mark) {
        button.classList.add("is-wrong");
        baseLabel += " " + mark.label;
        var flag = document.createElement("span");
        flag.className = "parsons__flag";
        flag.textContent = mark.label;
        button.appendChild(flag);
      }
      button.setAttribute("aria-label", baseLabel);
      var code = document.createElement("span");
      code.className = "parsons__code";
      code.setAttribute("dir", "ltr");
      code.textContent = block.code;
      button.insertBefore(code, button.firstChild);
      var li = document.createElement("li");
      li.className = "parsons__item";
      li.appendChild(button);
      return li;
    }

    function render(focusId) {
      var restore = focusId;
      var active = document.activeElement;
      if (restore === undefined && active && active.hasAttribute && active.hasAttribute("data-block") && shell.contains(active)) {
        restore = active.getAttribute("data-block");
      }
      poolEl.textContent = "";
      answerEl.textContent = "";
      state.pool.forEach(function (blockId) {
        var block = blocks[blockId];
        if (block) poolEl.appendChild(makeBlock(block, null, -1, false));
      });
      state.answer.forEach(function (entry, index) {
        var block = blocks[entry.id];
        if (block) answerEl.appendChild(makeBlock(block, entry, index, true));
      });
      if (poolEmpty) poolEmpty.hidden = state.pool.length > 0;
      if (answerEmpty) answerEmpty.hidden = state.answer.length > 0;
      if (poolCount) poolCount.textContent = String(state.pool.length);
      if (answerCount) answerCount.textContent = String(state.answer.length);
      var totalHints = (data.hints || []).length;
      hintBtn.disabled = state.hints >= totalHints;
      hintBtn.textContent = state.hints >= totalHints ? labels.hintsDone : labels.hint;
      if (restore !== undefined && restore !== null && restore !== "") {
        var target = shell.querySelector('[data-block="' + restore + '"]');
        if (target) target.focus();
      }
    }

    poolEl.addEventListener("click", function (event) {
      var button = event.target.closest ? event.target.closest("[data-block]") : null;
      if (!button) return;
      var blockId = Number(button.getAttribute("data-block"));
      if (!blocks[blockId]) return;
      clearForChange();
      moveToAnswer(blockId, null, 0);
      render(blockId);
      announce(fmt(labels.movedAnswer, blocks[blockId].code));
    });

    answerEl.addEventListener("click", function (event) {
      var button = event.target.closest ? event.target.closest("[data-block]") : null;
      if (!button) return;
      var blockId = Number(button.getAttribute("data-block"));
      if (!blocks[blockId]) return;
      clearForChange();
      moveToPool(blockId, null);
      render(blockId);
      announce(fmt(labels.movedPool, blocks[blockId].code));
    });

    function onKeydown(event, kind) {
      var button = event.target.closest ? event.target.closest("[data-block]") : null;
      if (!button) return;
      var blockId = Number(button.getAttribute("data-block"));
      var list = kind === "answer" ? state.answer : state.pool;
      if (event.key === "ArrowUp" || event.key === "ArrowDown") {
        event.preventDefault();
        var current = kind === "answer" ? findAnswerIndex(blockId) : state.pool.indexOf(blockId);
        var next = event.key === "ArrowUp" ? current - 1 : current + 1;
        if (current < 0 || next < 0 || next >= list.length) return;
        var item = list.splice(current, 1)[0];
        list.splice(next, 0, item);
        clearForChange();
        render(blockId);
        announce(fmt(labels.reordered, next + 1, blocks[blockId].code));
        return;
      }
      if (kind === "answer" && (event.key === "ArrowLeft" || event.key === "ArrowRight")) {
        event.preventDefault();
        var answerIndex = findAnswerIndex(blockId);
        if (answerIndex < 0) return;
        var entry = state.answer[answerIndex];
        var nextIndent = entry.indent + (event.key === "ArrowRight" ? STEP : -STEP);
        if (nextIndent < 0) nextIndent = 0;
        if (nextIndent > MAX_INDENT) nextIndent = MAX_INDENT;
        if (nextIndent === entry.indent) return;
        entry.indent = nextIndent;
        clearForChange();
        render(blockId);
        announce(fmt(labels.indentChanged, blocks[blockId].code, nextIndent));
      }
    }

    poolEl.addEventListener("keydown", function (event) {
      onKeydown(event, "pool");
    });

    answerEl.addEventListener("keydown", function (event) {
      onKeydown(event, "answer");
    });

    function bindDrag(list, kind) {
      list.addEventListener("dragstart", function (event) {
        var button = event.target.closest ? event.target.closest("[data-block]") : null;
        if (!button) return;
        state.dragged = Number(button.getAttribute("data-block"));
        if (event.dataTransfer) {
          event.dataTransfer.effectAllowed = "move";
          try {
            event.dataTransfer.setData("text/plain", String(state.dragged));
          } catch (error) {
            return;
          }
        }
        button.classList.add("is-dragging");
      });
      list.addEventListener("dragend", function (event) {
        var button = event.target.closest ? event.target.closest("[data-block]") : null;
        if (button) button.classList.remove("is-dragging");
        Array.prototype.forEach.call(shell.querySelectorAll(".is-over"), function (item) {
          item.classList.remove("is-over");
        });
        state.dragged = null;
      });
      list.addEventListener("dragover", function (event) {
        event.preventDefault();
        if (event.dataTransfer) event.dataTransfer.dropEffect = "move";
        list.classList.add("is-over");
      });
      list.addEventListener("dragleave", function (event) {
        if (!list.contains(event.relatedTarget)) list.classList.remove("is-over");
      });
      list.addEventListener("drop", function (event) {
        event.preventDefault();
        list.classList.remove("is-over");
        var raw = state.dragged;
        if (raw === null || raw === undefined) {
          try {
            raw = event.dataTransfer.getData("text/plain");
          } catch (error) {
            raw = null;
          }
        }
        var blockId = Number(raw);
        if (isNaN(blockId) || !blocks[blockId]) return;
        var children = list.querySelectorAll("[data-block]");
        var insertAt = children.length;
        for (var i = 0; i < children.length; i += 1) {
          var rect = children[i].getBoundingClientRect();
          if (event.clientY < rect.top + rect.height / 2) {
            insertAt = i;
            break;
          }
        }
        clearForChange();
        if (kind === "answer") {
          var oldIndex = findAnswerIndex(blockId);
          if (oldIndex >= 0 && oldIndex < insertAt) insertAt -= 1;
          var existing = oldIndex >= 0 ? state.answer[oldIndex] : null;
          moveToAnswer(blockId, insertAt, existing ? existing.indent : 0);
          render(blockId);
          announce(oldIndex >= 0 ? fmt(labels.reordered, insertAt + 1, blocks[blockId].code) : fmt(labels.movedAnswer, blocks[blockId].code));
        } else {
          var oldPool = state.pool.indexOf(blockId);
          if (oldPool >= 0 && oldPool < insertAt) insertAt -= 1;
          moveToPool(blockId, insertAt);
          render(blockId);
          announce(fmt(labels.movedPool, blocks[blockId].code));
        }
      });
    }

    bindDrag(poolEl, "pool");
    bindDrag(answerEl, "answer");

    checkBtn.addEventListener("click", function () {
      state.attempts += 1;
      state.success = false;
      state.marks = {};
      if (!state.answer.length) {
        feedback.textContent = labels.checkEmpty;
        persist();
        render();
        return;
      }
      var problems = 0;
      var messages = [];
      state.answer.forEach(function (entry, index) {
        var block = blocks[entry.id];
        if (!block) return;
        if (block.kind === "distractor") {
          problems += 1;
          state.marks[entry.id] = { kind: "distractor", label: labels.markDistractor };
          messages.push(fmt(labels.checkDistractor, index + 1, block.why));
          return;
        }
        if (block.id !== index) {
          problems += 1;
          state.marks[entry.id] = { kind: "pos", label: labels.markPos };
          messages.push(fmt(labels.checkPos, index + 1));
          return;
        }
        if (entry.indent !== block.target) {
          problems += 1;
          state.marks[entry.id] = { kind: "indent", label: labels.markIndent };
          messages.push(fmt(labels.checkIndent, index + 1));
        }
      });
      if (state.answer.length < solutionCount) {
        var missing = solutionCount - state.answer.length;
        problems += missing;
        messages.push(fmt(labels.checkMissing, missing));
      }
      if (problems === 0) {
        state.success = true;
        state.solved = true;
        if (solvedBadge) solvedBadge.hidden = false;
        var output = data.expect ? String(data.expect).replace(/\n+$/, "") : "";
        feedback.textContent = labels.checkSuccess + (output ? " " + fmt(labels.checkOutput, output) : "");
        persist();
        render();
        return;
      }
      feedback.textContent = fmt(labels.checkWrongSummary, problems) + " " + messages.join(" ");
      persist();
      render();
    });

    hintBtn.addEventListener("click", function () {
      var hints = data.hints || [];
      if (state.hints >= hints.length) return;
      var hintIndex = state.hints;
      state.hints += 1;
      if (hintsBox) hintsBox.hidden = false;
      if (hintList) {
        var item = document.createElement("li");
        item.textContent = fmt(labels.hintPrefix, state.hints, hints.length) + ": " + hints[hintIndex];
        hintList.appendChild(item);
      }
      render();
      hintBtn.focus();
    });

    resetBtn.addEventListener("click", function () {
      state.pool = scramble.slice();
      state.answer = [];
      state.hints = 0;
      state.success = false;
      state.marks = {};
      if (hintList) hintList.textContent = "";
      if (hintsBox) hintsBox.hidden = true;
      feedback.textContent = labels.resetDone;
      if (orderLive) orderLive.textContent = labels.orderNone;
      render();
      resetBtn.focus();
    });

    if (fallback) fallback.hidden = true;
    if (app) app.hidden = false;
    render();
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-parsons]"), init);
})();
