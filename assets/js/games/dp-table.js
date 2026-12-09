(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function fibTable(n) {
    var table = [];
    for (var i = 0; i <= n; i += 1) {
      if (i === 0) table.push(0);
      else if (i === 1) table.push(1);
      else table.push(table[i - 1] + table[i - 2]);
    }
    return table;
  }

  function init(shell) {
    var n = 12;
    var table = fibTable(n);
    var cursor = 2;
    var filled = 2;

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      [8, 12, 16].forEach(function (value) {
        controls.appendChild(
          kit.button("n = " + value, "btn btn--small" + (value === n ? "" : " btn--ghost"), function () {
            n = value;
            table = fibTable(n);
            cursor = 2;
            filled = 2;
            render();
          })
        );
      });
      stage.appendChild(controls);

      var board = el("div", "game-board");
      board.style.gridTemplateColumns = "repeat(" + Math.min(n + 1, 9) + ", minmax(0, 1fr))";
      board.style.margin = "16px auto 0";
      board.style.maxWidth = "520px";

      table.forEach(function (value, index) {
        var shown = index <= filled;
        var node = el("div", "game-cell" + (index === filled ? " is-active" : shown ? " is-done" : ""), shown ? String(value) : "?");
        node.style.fontFamily = "var(--font-mono)";
        board.appendChild(node);
      });
      stage.appendChild(board);

      var current = table[filled];
      stage.appendChild(
        kit.stats([
          ["n", String(n)],
          [label(shell, "steps", "Filled"), String(filled + 1) + " / " + (n + 1)],
          [label(shell, "output", "Value"), String(current)]
        ])
      );

      if (filled >= 2) {
        kit.note(
          shell,
          "f(" + filled + ") = f(" + (filled - 1) + ") + f(" + (filled - 2) + ") = " +
            table[filled - 1] + " + " + table[filled - 2] + " = " + current
        );
      } else {
        kit.note(shell, "f(0) = 0, f(1) = 1");
      }
    }

    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      filled = 2;
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (filled < n) {
        filled += 1;
        render();
      } else {
        kit.note(shell, "f(" + n + ") = " + table[n]);
      }
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      filled = 2;
      render();
    });
  }

  window.SifrGames.register("dp-table", init);
})();
