(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  var GATES = [
    { id: "AND", fn: function (a, b) { return a && b ? 1 : 0; } },
    { id: "OR", fn: function (a, b) { return a || b ? 1 : 0; } },
    { id: "XOR", fn: function (a, b) { return a !== b ? 1 : 0; } },
    { id: "NAND", fn: function (a, b) { return a && b ? 0 : 1; } }
  ];

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function init(shell) {
    var state = { gate: 0, a: 0, b: 0, text: "" };

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";
      var gate = GATES[state.gate];
      var out = gate.fn(state.a, state.b);

      var head = el("div", "game-shell__controls");
      GATES.forEach(function (g, index) {
        var btn = kit.button(g.id, "btn btn--small" + (index === state.gate ? "" : " btn--ghost"), function () {
          state.gate = index;
          state.text = "";
          render();
        });
        head.appendChild(btn);
      });
      stage.appendChild(head);

      var board = el("div", "game-board");
      board.style.gridTemplateColumns = "auto auto auto auto auto";
      board.style.alignItems = "center";
      board.style.maxWidth = "520px";
      board.style.margin = "16px auto 0";
      board.style.fontFamily = "var(--font-mono)";

      var inputA = kit.button(String(state.a), "game-cell" + (state.a ? " is-active" : ""), function () {
        state.a = state.a ? 0 : 1;
        state.text = "";
        render();
      });
      inputA.setAttribute("aria-label", "A = " + state.a);

      var inputB = kit.button(String(state.b), "game-cell" + (state.b ? " is-active" : ""), function () {
        state.b = state.b ? 0 : 1;
        state.text = "";
        render();
      });
      inputB.setAttribute("aria-label", "B = " + state.b);

      var outCell = el("div", "game-cell" + (out ? " is-done" : ""), String(out));
      outCell.setAttribute("dir", "ltr");

      board.appendChild(inputA);
      board.appendChild(el("span", null, "+"));
      board.appendChild(inputB);
      board.appendChild(el("span", null, "="));
      board.appendChild(outCell);
      stage.appendChild(board);

      stage.appendChild(
        kit.stats([
          [label(shell, "gate", "Gate"), gate.id],
          ["A", String(state.a)],
          ["B", String(state.b)],
          [label(shell, "output", "Out"), String(out)]
        ])
      );

      var table = el("table", "trace-table");
      var caption = el("caption", "trace-table__caption", label(shell, "truth", "Truth table") + " " + gate.id);
      table.appendChild(caption);
      var headRow = el("tr");
      ["A", "B", gate.id].forEach(function (h) {
        headRow.appendChild(el("th", null, h));
      });
      table.appendChild(headRow);
      [[0, 0], [0, 1], [1, 0], [1, 1]].forEach(function (pair) {
        var row = el("tr");
        if (pair[0] === state.a && pair[1] === state.b) row.className = "is-highlight";
        row.appendChild(el("td", null, String(pair[0])));
        row.appendChild(el("td", null, String(pair[1])));
        row.appendChild(el("td", null, String(gate.fn(pair[0], pair[1]))));
        table.appendChild(row);
      });
      var wrap = el("div", "trace-table");
      wrap.appendChild(table);
      stage.appendChild(wrap);

      kit.note(shell, state.a + " " + gate.id + " " + state.b + " = " + out);
    }

    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      state.a = Math.random() < 0.5 ? 0 : 1;
      state.b = Math.random() < 0.5 ? 0 : 1;
      state.gate = Math.floor(Math.random() * GATES.length);
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      state.gate = (state.gate + 1) % GATES.length;
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      state.gate = 0;
      state.a = 0;
      state.b = 0;
      render();
    });
  }

  window.SifrGames.register("logic-gates", init);
})();
