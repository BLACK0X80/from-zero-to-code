(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function init(shell) {
    var size = 15;
    var data = [];
    var target = 0;
    var state = null;

    function makeData() {
      data = [];
      var cursor = 3;
      for (var i = 0; i < size; i += 1) {
        cursor += 1 + Math.floor(Math.random() * 4);
        data.push(cursor);
      }
      target = data[Math.floor(Math.random() * size)];
    }

    function resetState(mode) {
      state = {
        mode: mode || state.mode || "linear",
        linearIndex: 0,
        low: 0,
        high: size - 1,
        mid: -1,
        linearSteps: 0,
        binarySteps: 0,
        done: false,
        found: -1
      };
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      controls.appendChild(
        kit.button(label(shell, "linear", "Linear"), "btn btn--small" + (state.mode === "linear" ? "" : " btn--ghost"), function () {
          resetState("linear");
          render();
        })
      );
      controls.appendChild(
        kit.button(label(shell, "binary", "Binary"), "btn btn--small" + (state.mode === "binary" ? "" : " btn--ghost"), function () {
          resetState("binary");
          render();
        })
      );
      stage.appendChild(controls);

      var board = el("div", "game-board");
      board.style.gridTemplateColumns = "repeat(" + size + ", minmax(0, 1fr))";
      board.style.margin = "16px auto 0";

      data.forEach(function (value, index) {
        var active = state.mode === "linear" ? index === state.linearIndex - 1 : index === state.mid;
        var inRange = state.mode === "binary" ? index >= state.low && index <= state.high : true;
        var cls = "game-cell";
        if (active) cls += " is-active";
        else if (state.mode === "binary" && !inRange) cls += " is-muted";
        else if (state.done && index === state.found) cls += " is-done";
        board.appendChild(el("div", cls, String(value)));
      });
      stage.appendChild(board);

      stage.appendChild(
        kit.stats([
          [label(shell, "array", "Array"), "1 .. " + size],
          [label(shell, "target", "Target"), String(target)],
          [label(shell, "linear", "Linear"), String(state.linearSteps)],
          [label(shell, "binary", "Binary"), String(state.binarySteps)],
          [label(shell, "comparisons", "Comparisons"), String(state.linearSteps + state.binarySteps)]
        ])
      );

      if (state.mode === "binary") {
        stage.appendChild(
          kit.stats([
            ["low", String(state.low)],
            ["mid", String(state.mid)],
            ["high", String(state.high)]
          ])
        );
      }

      if (state.done) {
        kit.note(
          shell,
          state.found >= 0
            ? label(shell, "found", "Found") + " " + state.found + " (" + data[state.found] + ")"
            : label(shell, "missing", "Not found")
        );
      } else {
        var position = state.mode === "linear" ? state.linearIndex : state.mid;
        kit.note(shell, (label(shell, "comparisons", "Comparisons")) + ": " + position);
      }
    }

    function stepLinear() {
      if (state.linearIndex >= size) {
        state.done = true;
        state.found = -1;
        render();
        return;
      }
      state.linearSteps += 1;
      var index = state.linearIndex;
      state.linearIndex += 1;
      if (data[index] === target) {
        state.done = true;
        state.found = index;
      }
      render();
    }

    function stepBinary() {
      if (state.low > state.high) {
        state.done = true;
        state.found = -1;
        render();
        return;
      }
      state.binarySteps += 1;
      state.mid = Math.floor((state.low + state.high) / 2);
      if (data[state.mid] === target) {
        state.done = true;
        state.found = state.mid;
      } else if (data[state.mid] < target) {
        state.low = state.mid + 1;
      } else {
        state.high = state.mid - 1;
      }
      render();
    }

    makeData();
    resetState("linear");
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      makeData();
      resetState(state.mode);
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (state.done) return;
      if (state.mode === "linear") stepLinear();
      else stepBinary();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      resetState(state.mode);
      render();
    });
  }

  window.SifrGames.register("search-race", init);
})();
