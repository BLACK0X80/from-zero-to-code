(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function init(shell) {
    var mode = "stack";
    var items = [];
    var lastAction = "";

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      ["stack", "queue"].forEach(function (kind) {
        controls.appendChild(
          kit.button(kind === "stack" ? "Stack" : "Queue", "btn btn--small" + (mode === kind ? "" : " btn--ghost"), function () {
            mode = kind;
            items = [];
            lastAction = "";
            render();
          })
        );
      });
      stage.appendChild(controls);

      var actions = el("div", "game-shell__controls");
      actions.style.marginTop = "10px";
      actions.appendChild(
        kit.button(label(shell, "push", "Push"), "btn btn--small", function () {
          if (items.length >= 8) {
            lastAction = label(shell, "full", "Full");
            render();
            return;
          }
          var value = Math.floor(Math.random() * 90) + 10;
          items.push(value);
          lastAction = mode === "stack" ? "push " + value : "enqueue " + value;
          render();
        })
      );
      actions.appendChild(
        kit.button(label(shell, "pop", "Pop"), "btn btn--small btn--ghost", function () {
          if (!items.length) {
            lastAction = label(shell, "empty", "Empty");
            render();
            return;
          }
          var removed = mode === "stack" ? items.pop() : items.shift();
          lastAction = (mode === "stack" ? "pop " : "dequeue ") + removed;
          render();
        })
      );
      stage.appendChild(actions);

      var board = el("div", "game-board");
      if (mode === "stack") {
        board.style.gridTemplateColumns = "90px";
        board.style.margin = "16px auto 0";
        board.style.alignItems = "end";
        board.style.minHeight = "200px";
        board.style.flexDirection = "column-reverse";
        board.style.display = "flex";
        board.style.justifyContent = "flex-end";
        board.style.gap = "6px";
        items.forEach(function (value, index) {
          var cell = el("div", "game-cell" + (index === items.length - 1 ? " is-active" : ""), String(value));
          cell.style.width = "90px";
          board.appendChild(cell);
        });
        if (!items.length) board.appendChild(el("p", "empty-state", label(shell, "empty", "Empty")));
      } else {
        board.style.gridTemplateColumns = "repeat(" + Math.max(items.length, 1) + ", minmax(0, 1fr))";
        board.style.margin = "16px auto 0";
        board.style.maxWidth = "520px";
        items.forEach(function (value, index) {
          var cell = el("div", "game-cell" + (index === 0 ? " is-active" : ""), String(value));
          board.appendChild(cell);
        });
        if (!items.length) board.appendChild(el("p", "empty-state", label(shell, "empty", "Empty")));
      }
      stage.appendChild(board);

      stage.appendChild(
        kit.stats([
          ["Mode", mode],
          [label(shell, "size", "Size"), String(items.length)],
          [label(shell, "top", "Top"), items.length ? String(mode === "stack" ? items[items.length - 1] : items[0]) : "-"]
        ])
      );

      kit.note(
        shell,
        lastAction || (mode === "stack" ? "LIFO" : "FIFO")
      );
    }

    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      items = [];
      lastAction = "";
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (items.length >= 8) return;
      var value = Math.floor(Math.random() * 90) + 10;
      items.push(value);
      lastAction = "push " + value;
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      items = [];
      lastAction = "";
      render();
    });
  }

  window.SifrGames.register("stack-queue", init);
})();
