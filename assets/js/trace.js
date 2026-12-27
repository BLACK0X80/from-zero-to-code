(function () {
  "use strict";

  var NS = "http://www.w3.org/2000/svg";
  var VIEW_W = 830;
  var TOP = 32;
  var CODE_X = 8;
  var CODE_W = 288;
  var FRAMES_X = 308;
  var FRAMES_W = 198;
  var HEAP_X = 554;
  var HEAP_W = 212;
  var CODE_WRAP = 37;
  var traceCount = 0;

  function trunc(text, max) {
    text = String(text);
    if (text.length <= max) return text;
    return text.slice(0, max - 1) + "\u2026";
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

  function cleanOut(text) {
    return String(text === undefined || text === null ? "" : text).replace(/\r/g, "").replace(/\n+$/, "");
  }

  function prettyOut(text) {
    return cleanOut(text).replace(/\n/g, " / ");
  }

  function parseJSON(raw, fallback) {
    try {
      return JSON.parse(raw || "");
    } catch (error) {
      return fallback;
    }
  }

  function hashString(text) {
    var hash = 2166136261;
    for (var i = 0; i < text.length; i += 1) {
      hash ^= text.charCodeAt(i);
      hash = (hash * 16777619) | 0;
    }
    return hash >>> 0;
  }

  function shuffleByHash(items, seed) {
    return items.slice().sort(function (a, b) {
      return hashString(seed + "|" + a) - hashString(seed + "|" + b);
    });
  }

  function svg(tag, attrs, text) {
    var node = document.createElementNS(NS, tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (key) {
        var value = attrs[key];
        if (value !== undefined && value !== null) {
          if (key === "xml:space") node.setAttributeNS("http://www.w3.org/XML/1998/namespace", key, String(value));
          else node.setAttribute(key, String(value));
        }
      });
    }
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function refOf(value) {
    if (value && value.ref !== undefined && value.ref !== null) return value.ref;
    return null;
  }

  function valueShort(value, heapMap, max) {
    if (!value) return "";
    if (refOf(value) !== null) {
      var box = heapMap[value.ref];
      return trunc("#" + value.ref + (box ? " " + box.t : ""), max);
    }
    return trunc(value.r === undefined ? "" : value.r, max);
  }

  function scalarPrintable(raw) {
    var text = String(raw === undefined || raw === null ? "" : raw);
    if (!text || text.indexOf("\u2026") !== -1 || text.indexOf("\n") !== -1) return null;
    if (text.length >= 2) {
      var first = text.charAt(0);
      var last = text.charAt(text.length - 1);
      if ((first === "'" && last === "'") || (first === '"' && last === '"')) {
        text = text.slice(1, -1);
      }
    }
    if (!text || text.length > 42) return null;
    return text;
  }

  function buildChoices(data, stepIndex) {
    var correct = cleanOut(data.steps[stepIndex].out || "");
    var printed = [];
    var returned = [];
    var scalars = [];
    var seen = {};
    seen[correct] = true;

    function add(list, raw) {
      var text = cleanOut(raw);
      if (!text || text.length > 42 || seen[text]) return;
      seen[text] = true;
      list.push(text);
    }

    data.steps.forEach(function (item, index) {
      if (index !== stepIndex && item.out) add(printed, item.out);
    });
    data.steps.forEach(function (item) {
      if (!item.ret_text) return;
      var candidate = scalarPrintable(item.ret_text);
      if (candidate !== null) add(returned, candidate);
    });
    data.steps.forEach(function (item) {
      (item.frames || []).forEach(function (frame) {
        Object.keys(frame.vars || {}).forEach(function (name) {
          var value = frame.vars[name];
          if (value && value.r !== undefined) {
            var candidate = scalarPrintable(value.r);
            if (candidate !== null) add(scalars, candidate);
          }
        });
      });
      (item.heap || []).forEach(function (box) {
        if (box.r !== undefined) {
          var own = scalarPrintable(box.r);
          if (own !== null) add(scalars, own);
        }
        (box.items || []).forEach(function (entry) {
          var values = Array.isArray(entry) ? entry : [entry];
          values.forEach(function (value) {
            if (value && value.r !== undefined) {
              var candidate = scalarPrintable(value.r);
              if (candidate !== null) add(scalars, candidate);
            }
          });
        });
        if (box.attrs) {
          Object.keys(box.attrs).forEach(function (key) {
            var value = box.attrs[key];
            if (value && value.r !== undefined) {
              var candidate = scalarPrintable(value.r);
              if (candidate !== null) add(scalars, candidate);
            }
          });
        }
      });
    });

    var chosen = [];
    [shuffleByHash(printed, "p" + stepIndex), shuffleByHash(returned, "r" + stepIndex), shuffleByHash(scalars, "s" + stepIndex)].forEach(function (group) {
      group.forEach(function (option) {
        if (chosen.length < 3) chosen.push(option);
      });
    });
    if (!chosen.length) chosen.push(correct === "None" ? "0" : "None");
    var choices = [correct].concat(chosen);
    return shuffleByHash(choices, "c" + stepIndex);
  }

  function wrapLine(line, size) {
    var text = String(line === undefined || line === null ? "" : line);
    var chunks = [];
    if (!text.length) return [""];
    while (text.length > size) {
      chunks.push(text.slice(0, size));
      text = text.slice(size);
    }
    chunks.push(text);
    return chunks;
  }

  function heapRows(box, heapMap) {
    var rows = [];
    if (box.items) {
      if (box.t === "dict") {
        if (!box.items.length) rows.push({ text: "{}", ref: null });
        box.items.forEach(function (pair) {
          var key = pair[0];
          var value = pair[1];
          rows.push({
            text: trunc(valueShort(key, heapMap, 12) + ": " + valueShort(value, heapMap, 14), 30),
            ref: refOf(value)
          });
        });
      } else {
        var prefix = box.t === "tuple" ? "(" : "[";
        var suffix = box.t === "tuple" ? ")" : "]";
        if (!box.items.length) {
          rows.push({ text: box.t === "tuple" ? "()" : (box.t === "set" || box.t === "frozenset" ? "set()" : "[]"), ref: null });
        }
        box.items.forEach(function (value, index) {
          rows.push({
            text: trunc(prefix + index + suffix + " " + valueShort(value, heapMap, 19), 30),
            ref: refOf(value)
          });
        });
      }
    } else if (box.attrs) {
      var keys = Object.keys(box.attrs);
      if (!keys.length) rows.push({ text: "\u2014", ref: null });
      keys.forEach(function (key) {
        var value = box.attrs[key];
        rows.push({
          text: trunc(key + ": " + valueShort(value, heapMap, 17), 30),
          ref: refOf(value)
        });
      });
    } else if (box.r !== undefined) {
      rows.push({ text: trunc(box.r, 30), ref: null });
    } else {
      rows.push({ text: "\u2014", ref: null });
    }
    return rows;
  }

  function renderTraceSvg(canvas, data, step, index, labels, markerId) {
    var total = data.steps.length;
    var heapMap = {};
    (step.heap || []).forEach(function (box) {
      heapMap[box.id] = box;
    });

    var codeRows = [];
    var codeHeights = {};
    (data.code || []).forEach(function (line, lineIndex) {
      var lineNumber = lineIndex + 1;
      codeHeights[lineNumber] = 0;
      wrapLine(line, CODE_WRAP).forEach(function (chunk, chunkIndex) {
        codeRows.push({ line: lineNumber, number: chunkIndex === 0 ? lineNumber : null, text: chunk });
        codeHeights[lineNumber] += 1;
      });
    });
    var codeH = 26 + codeRows.length * 15 + 8;

    var framesLayout = [];
    var frameY = TOP;
    var frames = step.frames || [];
    frames.forEach(function (frame, frameIndex) {
      var names = Object.keys(frame.vars || {});
      var rowCount = Math.max(names.length, 1);
      var layout = {
        frame: frame,
        x: FRAMES_X,
        y: frameY,
        w: FRAMES_W,
        h: 26 + rowCount * 16 + 4,
        names: names,
        rows: {},
        active: frameIndex === frames.length - 1
      };
      framesLayout.push(layout);
      frameY += layout.h + 8;
    });

    var heapLayout = [];
    var heapLayoutById = {};
    var heapY = TOP;
    (step.heap || []).slice().sort(function (a, b) {
      return a.id - b.id;
    }).forEach(function (box) {
      var rows = heapRows(box, heapMap);
      var layout = {
        box: box,
        x: HEAP_X,
        y: heapY,
        w: HEAP_W,
        h: 26 + Math.max(rows.length, 1) * 16 + 4,
        rows: rows
      };
      heapLayout.push(layout);
      heapLayoutById[box.id] = layout;
      heapY += layout.h + 10;
    });

    var framesText = framesLayout.map(function (item) {
      var vars = item.names.map(function (name) {
        return name + "=" + valueShort(item.frame.vars[name], heapMap, 20);
      });
      return trunc(item.frame.func + "(" + vars.join(", ") + ")", 140);
    }).join(" / ");
    var heapText = heapLayout.map(function (item) {
      var rowsText = item.rows.map(function (row) {
        return row.text;
      }).join("; ");
      return "#" + item.box.id + " " + item.box.t + (rowsText ? " " + rowsText : "");
    }).join(" ; ");
    var ariaParts = [fmt(labels.stepStatus, index + 1, total), labels.ariaPrefix + ": " + step.note];
    if (step.out) ariaParts.push(labels.output + ": " + prettyOut(step.out));
    ariaParts.push(labels.ariaFrames + ": " + (framesText || labels.emptyFrames));
    ariaParts.push(labels.ariaObjects + ": " + (heapText || labels.emptyHeap));
    var ariaText = ariaParts.join(". ");

    var height = Math.max(TOP + codeH, frameY, heapY, TOP + 90) + 8;
    var root = svg("svg", {
      viewBox: "0 0 " + VIEW_W + " " + height,
      width: VIEW_W,
      height: height,
      role: "img",
      "aria-label": ariaText,
      class: "tr-svg",
      focusable: "false"
    });
    root.appendChild(svg("title", null, fmt(labels.stepStatus, index + 1, total)));
    root.appendChild(svg("desc", null, ariaText));

    var defs = svg("defs");
    ["var", "obj"].forEach(function (kind) {
      var marker = svg("marker", {
        id: markerId + "-" + kind,
        viewBox: "0 0 8 8",
        refX: 8,
        refY: 4,
        markerWidth: 8,
        markerHeight: 8,
        orient: "auto",
        markerUnits: "userSpaceOnUse"
      });
      marker.appendChild(svg("path", { d: "M0 0 L8 4 L0 8 z", class: "tr-arrow-head tr-arrow-head--" + kind }));
      defs.appendChild(marker);
    });
    root.appendChild(defs);

    [
      { text: labels.code, x: CODE_X + CODE_W / 2 },
      { text: labels.frames, x: FRAMES_X + FRAMES_W / 2 },
      { text: labels.heap, x: HEAP_X + HEAP_W / 2 }
    ].forEach(function (item) {
      root.appendChild(svg("text", { x: item.x, y: 20, class: "tr-col-title", "text-anchor": "middle", direction: "rtl" }, item.text));
    });

    var codeGroup = svg("g", { class: "tr-code" });
    codeGroup.appendChild(svg("rect", { x: CODE_X, y: TOP, width: CODE_W, height: codeH, class: "tr-code-panel" }));
    codeRows.forEach(function (row, rowIndex) {
      var rowTop = TOP + 26 + rowIndex * 15;
      var active = row.line === step.line;
      if (active) {
        codeGroup.appendChild(svg("rect", { x: CODE_X + 4, y: rowTop, width: CODE_W - 8, height: 15, class: "tr-code-active" }));
      }
      if (row.number !== null) {
        codeGroup.appendChild(svg("text", { x: CODE_X + 26, y: rowTop + 11, "text-anchor": "end", class: "tr-line-num", direction: "ltr" }, row.number));
      }
      codeGroup.appendChild(svg("text", {
        x: CODE_X + 34,
        y: rowTop + 11,
        class: "tr-code-text" + (active ? " is-active" : ""),
        direction: "ltr",
        "xml:space": "preserve"
      }, row.text));
    });
    root.appendChild(codeGroup);

    var framesGroup = svg("g", { class: "tr-frames" });
    if (!framesLayout.length) {
      framesGroup.appendChild(svg("text", { x: FRAMES_X + FRAMES_W / 2, y: TOP + 20, class: "tr-empty", "text-anchor": "middle" }, labels.emptyFrames));
    }
    framesLayout.forEach(function (item) {
      var group = svg("g", { class: "tr-frame" + (item.active ? " tr-frame--active" : "") });
      group.appendChild(svg("rect", { x: item.x, y: item.y, width: item.w, height: item.h, class: "tr-frame-box" }));
      group.appendChild(svg("text", { x: item.x + 10, y: item.y + 17, class: "tr-frame-name", direction: "ltr" }, trunc(item.frame.func, 20)));
      group.appendChild(svg("line", { x1: item.x + 8, y1: item.y + 22, x2: item.x + item.w - 8, y2: item.y + 22, class: "tr-sep" }));
      if (!item.names.length) {
        group.appendChild(svg("text", { x: item.x + 10, y: item.y + 38, class: "tr-muted", direction: "ltr" }, "\u2014"));
      }
      item.names.forEach(function (name, rowIndex) {
        var rowTop = item.y + 26 + rowIndex * 16;
        item.rows[name] = rowTop + 8;
        group.appendChild(svg("text", { x: item.x + 10, y: rowTop + 12, class: "tr-var-name", direction: "ltr" }, trunc(name, 12)));
        group.appendChild(svg("text", {
          x: item.x + item.w - 10,
          y: rowTop + 12,
          class: "tr-var-value",
          "text-anchor": "end",
          direction: "ltr"
        }, valueShort(item.frame.vars[name], heapMap, 17)));
      });
      framesGroup.appendChild(group);
    });
    root.appendChild(framesGroup);

    var heapGroup = svg("g", { class: "tr-heap" });
    if (!heapLayout.length) {
      heapGroup.appendChild(svg("text", { x: HEAP_X + HEAP_W / 2, y: TOP + 20, class: "tr-empty", "text-anchor": "middle" }, labels.emptyHeap));
    }
    var objectEdges = [];
    heapLayout.forEach(function (item) {
      var group = svg("g", { class: "tr-object" });
      group.appendChild(svg("rect", { x: item.x, y: item.y, width: item.w, height: item.h, class: "tr-object-box" }));
      group.appendChild(svg("text", { x: item.x + 10, y: item.y + 17, class: "tr-object-name", direction: "ltr" }, trunc("#" + item.box.id + " " + item.box.t, 26)));
      group.appendChild(svg("line", { x1: item.x + 8, y1: item.y + 22, x2: item.x + item.w - 8, y2: item.y + 22, class: "tr-sep" }));
      item.rows.forEach(function (row, rowIndex) {
        var rowTop = item.y + 26 + rowIndex * 16;
        group.appendChild(svg("text", { x: item.x + 10, y: rowTop + 12, class: "tr-object-row", direction: "ltr" }, row.text));
        if (row.ref !== null && heapLayoutById[row.ref]) {
          objectEdges.push({ from: item.box.id, y: rowTop + 8, to: row.ref });
        }
      });
      heapGroup.appendChild(group);
    });
    root.appendChild(heapGroup);

    var edgesGroup = svg("g", { class: "tr-edges" });
    var varLane = 0;
    framesLayout.forEach(function (item) {
      item.names.forEach(function (name) {
        var value = item.frame.vars[name];
        var targetId = refOf(value);
        var target = targetId === null ? null : heapLayoutById[targetId];
        if (!target) return;
        var laneX = 512 + (varLane % 6) * 6;
        var startX = item.x + item.w;
        var startY = item.rows[name];
        var targetY = target.y + 14;
        var path = "M" + startX + " " + startY + " H" + laneX + " V" + targetY + " H" + HEAP_X;
        edgesGroup.appendChild(svg("path", { d: path, class: "tr-edge tr-edge--var", "marker-end": "url(#" + markerId + "-var)" }));
        varLane += 1;
      });
    });
    var objectLane = 0;
    objectEdges.forEach(function (edge) {
      var source = heapLayoutById[edge.from];
      var target = heapLayoutById[edge.to];
      if (!source || !target) return;
      var laneX = 776 + (objectLane % 5) * 7;
      var startX = source.x + source.w;
      var targetY = target.y + 14;
      var path = "M" + startX + " " + edge.y + " H" + laneX + " V" + targetY + " H" + (target.x + target.w);
      edgesGroup.appendChild(svg("path", { d: path, class: "tr-edge tr-edge--obj", "marker-end": "url(#" + markerId + "-obj)" }));
      objectLane += 1;
    });
    root.appendChild(edgesGroup);

    canvas.textContent = "";
    canvas.appendChild(root);
  }

  function initTrace(shell, number) {
    traceCount += 1;
    var labels = parseJSON(shell.getAttribute("data-labels"), {});
    var fallback = shell.querySelector("[data-trace-fallback]");
    var loadError = shell.querySelector("[data-trace-load-error]");
    var app = shell.querySelector("[data-trace-app]");
    var canvas = shell.querySelector("[data-trace-canvas]");
    var resetBtn = shell.querySelector("[data-trace-reset]");
    var prevBtn = shell.querySelector("[data-trace-prev]");
    var nextBtn = shell.querySelector("[data-trace-next]");
    var playBtn = shell.querySelector("[data-trace-play]");
    var predictToggle = shell.querySelector("[data-trace-predict-toggle]");
    var counter = shell.querySelector("[data-trace-counter]");
    var note = shell.querySelector("[data-trace-note]");
    var status = shell.querySelector("[data-trace-status]");
    var outputBox = shell.querySelector("[data-trace-output]");
    var outPre = shell.querySelector("[data-trace-out]");
    var predictBox = shell.querySelector("[data-trace-predict]");
    var predictTitle = shell.querySelector("[data-trace-predict-title]");
    var predictCode = shell.querySelector("[data-trace-predict-code]");
    var choicesList = shell.querySelector("[data-trace-choices]");
    var checkBtn = shell.querySelector("[data-trace-predict-check]");
    var cancelBtn = shell.querySelector("[data-trace-predict-cancel]");
    var feedback = shell.querySelector("[data-trace-predict-feedback]");
    var markerId = "tr-arrow-" + number + "-" + traceCount;
    var state = { data: null, index: 0, predict: false, playing: false, timer: null, pending: null };

    if (!canvas || !app) return;

    function steps() {
      return state.data ? state.data.steps : [];
    }

    function announce(text) {
      if (!status) return;
      status.textContent = "";
      status.textContent = text || "";
    }

    function updateControls() {
      var list = steps();
      var pending = !!state.pending;
      var last = list.length ? state.index >= list.length - 1 : true;
      if (resetBtn) resetBtn.disabled = !state.data || pending || state.index <= 0;
      if (prevBtn) prevBtn.disabled = !state.data || pending || state.index <= 0;
      if (nextBtn) nextBtn.disabled = !state.data || pending || last;
      if (playBtn) {
        playBtn.disabled = !state.data || pending;
        playBtn.setAttribute("aria-pressed", state.playing ? "true" : "false");
        playBtn.textContent = state.playing ? labels.pause : labels.play;
      }
      if (predictToggle) {
        predictToggle.disabled = !state.data || pending;
        predictToggle.setAttribute("aria-pressed", state.predict ? "true" : "false");
      }
    }

    function renderStep(message) {
      if (!state.data) return;
      var list = state.data.steps;
      var step = list[state.index];
      var total = list.length;
      renderTraceSvg(canvas, state.data, step, state.index, labels, markerId);
      if (counter) counter.textContent = fmt(labels.stepStatus, state.index + 1, total);
      if (note) note.textContent = step.note || "";
      if (outputBox) {
        if (step.out) {
          outputBox.hidden = false;
          if (outPre) outPre.textContent = cleanOut(step.out);
        } else {
          outputBox.hidden = true;
          if (outPre) outPre.textContent = "";
        }
      }
      updateControls();
      var text = fmt(labels.stepStatus, state.index + 1, total) + ". " + labels.ariaPrefix + ": " + (step.note || "");
      if (step.out) text += ". " + labels.output + ": " + prettyOut(step.out);
      announce(message || text);
    }

    function stopAuto() {
      if (state.timer) {
        window.clearTimeout(state.timer);
        state.timer = null;
      }
      state.playing = false;
      updateControls();
    }

    function hidePredict() {
      if (predictBox) predictBox.hidden = true;
      if (choicesList) choicesList.textContent = "";
      if (feedback) feedback.textContent = "";
      if (predictTitle) predictTitle.textContent = "";
      if (predictCode) predictCode.textContent = "";
      state.pending = null;
      updateControls();
    }

    function openPredict(nextIndex) {
      var data = state.data;
      var step = data.steps[nextIndex];
      var choices = buildChoices(data, nextIndex);
      state.pending = { index: nextIndex, resolved: false, choices: choices, correct: cleanOut(step.out) };
      if (predictTitle) predictTitle.textContent = fmt(labels.predictPrompt, nextIndex + 1);
      if (predictCode) predictCode.textContent = String(data.code[step.line - 1] || "").replace(/^\s+/, "");
      if (choicesList) {
        choicesList.textContent = "";
        choices.forEach(function (choice) {
          var label = document.createElement("label");
          label.className = "trace__choice";
          var input = document.createElement("input");
          input.type = "radio";
          input.name = markerId + "-predict-" + nextIndex;
          input.value = choice;
          var code = document.createElement("code");
          code.dir = "ltr";
          code.textContent = prettyOut(choice);
          label.appendChild(input);
          label.appendChild(code);
          choicesList.appendChild(label);
        });
      }
      if (feedback) feedback.textContent = "";
      if (checkBtn) {
        checkBtn.textContent = labels.predictCheck;
        checkBtn.disabled = false;
      }
      if (cancelBtn) cancelBtn.disabled = false;
      if (predictBox) predictBox.hidden = false;
      updateControls();
      var first = choicesList ? choicesList.querySelector("input") : null;
      if (first) first.focus();
      announce(predictTitle ? predictTitle.textContent : "");
    }

    function commitPrediction() {
      if (!state.pending) return;
      var nextIndex = state.pending.index;
      hidePredict();
      state.index = nextIndex;
      renderStep();
      if (nextBtn && !nextBtn.disabled) nextBtn.focus();
      else if (prevBtn) prevBtn.focus();
    }

    function checkPrediction() {
      if (!state.pending) return;
      if (state.pending.resolved) {
        commitPrediction();
        return;
      }
      var selected = choicesList ? choicesList.querySelector("input:checked") : null;
      if (!selected) {
        if (feedback) feedback.textContent = labels.predictPick;
        var first = choicesList ? choicesList.querySelector("input") : null;
        if (first) first.focus();
        return;
      }
      state.pending.resolved = true;
      var correct = selected.value === state.pending.correct;
      if (choicesList) {
        Array.prototype.forEach.call(choicesList.querySelectorAll(".trace__choice"), function (item) {
          var input = item.querySelector("input");
          if (!input) return;
          input.disabled = true;
          if (input.value === state.pending.correct) item.classList.add("is-correct");
          if (input === selected && !correct) item.classList.add("is-wrong");
        });
      }
      if (feedback) feedback.textContent = fmt(correct ? labels.predictRight : labels.predictWrong, prettyOut(state.pending.correct));
      if (checkBtn) {
        checkBtn.textContent = labels.predictContinue;
        checkBtn.focus();
      }
    }

    function cancelPrediction() {
      if (!state.pending) return;
      hidePredict();
      if (nextBtn) nextBtn.focus();
    }

    function requestNext() {
      if (!state.data || state.pending) return;
      var next = state.index + 1;
      var list = steps();
      if (next >= list.length) {
        stopAuto();
        announce(labels.playEnd);
        return;
      }
      var nextStep = list[next];
      if (state.predict && nextStep.out) {
        stopAuto();
        openPredict(next);
        return;
      }
      state.index = next;
      renderStep();
    }

    function scheduleAuto() {
      if (!state.playing) return;
      state.timer = window.setTimeout(function () {
        state.timer = null;
        if (!state.playing || state.pending) return;
        if (state.index >= steps().length - 1) {
          stopAuto();
          announce(labels.playEnd);
          return;
        }
        requestNext();
        if (state.playing && !state.pending) scheduleAuto();
      }, 1000);
    }

    function startAuto() {
      if (!state.data || state.pending) return;
      if (state.playing) {
        stopAuto();
        return;
      }
      if (state.index >= steps().length - 1) {
        state.index = 0;
        renderStep();
      }
      state.playing = true;
      updateControls();
      scheduleAuto();
    }

    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        if (!state.data) return;
        stopAuto();
        if (state.pending) hidePredict();
        state.index = 0;
        renderStep();
      });
    }
    if (prevBtn) {
      prevBtn.addEventListener("click", function () {
        if (!state.data) return;
        stopAuto();
        if (state.pending) hidePredict();
        if (state.index > 0) state.index -= 1;
        renderStep();
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", function () {
        if (!state.data) return;
        stopAuto();
        requestNext();
      });
    }
    if (playBtn) {
      playBtn.addEventListener("click", function () {
        startAuto();
      });
    }
    if (predictToggle) {
      predictToggle.addEventListener("click", function () {
        if (!state.data || state.pending) return;
        state.predict = !state.predict;
        updateControls();
        announce(state.predict ? labels.predictOn : labels.predictOff);
      });
    }
    if (checkBtn) {
      checkBtn.addEventListener("click", function () {
        checkPrediction();
      });
    }
    if (cancelBtn) {
      cancelBtn.addEventListener("click", function () {
        cancelPrediction();
      });
    }

    var src = shell.getAttribute("data-trace-src");
    if (!src || !window.fetch) {
      if (loadError) {
        loadError.hidden = false;
        loadError.textContent = labels.loadFailed;
      }
      return;
    }
    window.fetch(src, { credentials: "same-origin" }).then(function (response) {
      if (!response.ok) throw new Error("trace fetch failed");
      return response.json();
    }).then(function (data) {
      if (!data || !data.steps || !data.steps.length) throw new Error("trace data empty");
      state.data = data;
      if (fallback) fallback.hidden = true;
      if (app) app.hidden = false;
      renderStep();
    }).catch(function () {
      state.data = null;
      if (fallback) fallback.hidden = false;
      if (app) app.hidden = true;
      if (loadError) {
        loadError.hidden = false;
        loadError.textContent = labels.loadFailed;
      }
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-trace]"), function (shell, index) {
    initTrace(shell, index + 1);
  });
})();
