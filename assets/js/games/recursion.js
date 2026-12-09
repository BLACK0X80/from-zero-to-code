(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function factorialSteps(n) {
    var frames = [];
    var calls = 0;
    function fact(value) {
      calls += 1;
      frames.push({ label: "fact(" + value + ")", phase: "enter" });
      if (value <= 1) {
        frames.push({ label: "fact(" + value + ") = 1", phase: "return" });
        return 1;
      }
      var sub = fact(value - 1);
      var result = value * sub;
      frames.push({ label: "fact(" + value + ") = " + value + " * " + sub + " = " + result, phase: "return" });
      return result;
    }
    var total = fact(n);
    return { frames: frames, calls: calls, total: total };
  }

  function init(shell) {
    var n = 5;
    var data = factorialSteps(n);
    var cursor = 0;

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      [4, 5, 6].forEach(function (value) {
        controls.appendChild(
          kit.button("n = " + value, "btn btn--small" + (value === n ? "" : " btn--ghost"), function () {
            n = value;
            data = factorialSteps(n);
            cursor = 0;
            render();
          })
        );
      });
      stage.appendChild(controls);

      var stack = data.frames.slice(0, cursor + 1).filter(function (frame) {
        return frame.phase === "enter";
      });
      var returning = data.frames.slice(0, cursor + 1).filter(function (frame) {
        return frame.phase === "return";
      });
      var current = data.frames[cursor];

      var column = el("div");
      column.style.marginTop = "16px";
      column.style.display = "flex";
      column.style.flexDirection = "column";
      column.style.gap = "4px";
      column.style.alignItems = "center";

      stack.forEach(function (frame, index) {
        var isLast = index === stack.length - 1;
        var cell = el("div", "game-cell" + (isLast && current.phase === "enter" ? " is-active" : ""), frame.label);
        cell.style.minWidth = "220px";
        cell.style.fontFamily = "var(--font-mono)";
        cell.style.fontSize = "0.82rem";
        column.appendChild(cell);
      });

      if (returning.length) {
        var last = returning[returning.length - 1];
        var out = el("div", "game-cell is-done", last.label);
        out.style.minWidth = "220px";
        out.style.fontFamily = "var(--font-mono)";
        out.style.fontSize = "0.82rem";
        column.appendChild(out);
      }
      stage.appendChild(column);

      stage.appendChild(
        kit.stats([
          [label(shell, "depth", "Depth"), String(stack.length - returning.length)],
          [label(shell, "calls", "Calls"), String(data.calls)],
          [label(shell, "output", "Result"), cursor + 1 >= data.frames.length ? String(data.total) : "-"]
        ])
      );

      kit.note(shell, current ? current.label : "");
    }

    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      cursor = 0;
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (cursor < data.frames.length - 1) {
        cursor += 1;
        render();
      } else {
        kit.note(shell, "fact(" + n + ") = " + data.total);
      }
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      cursor = 0;
      render();
    });
  }

  window.SifrGames.register("recursion", init);
})();
