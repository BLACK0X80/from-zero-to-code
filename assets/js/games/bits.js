(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function render(shell, bits) {
    var stage = shell.querySelector("[data-game-stage]");
    var target = parseInt(shell.getAttribute("data-target") || "0", 10);
    stage.textContent = "";

    var value = 0;
    bits.forEach(function (bit, index) {
      if (bit) value += 1 << (7 - index);
    });

    var board = el("div", "game-board");
    board.style.gridTemplateColumns = "repeat(8, minmax(0, 1fr))";
    board.style.maxWidth = "460px";
    board.style.margin = "0 auto";

    bits.forEach(function (bit, index) {
      var cell = kit.button(String(bit), "game-cell" + (bit ? " is-active" : ""), function () {
        bits[index] = bit ? 0 : 1;
        render(shell, bits);
      });
      cell.setAttribute("aria-label", label(shell, "bit", "bit") + " " + (7 - index) + " = " + bit);
      cell.setAttribute("aria-pressed", bit ? "true" : "false");
      board.appendChild(cell);
    });

    var weights = el("div", "game-board");
    weights.style.gridTemplateColumns = "repeat(8, minmax(0, 1fr))";
    weights.style.maxWidth = "460px";
    weights.style.margin = "6px auto 0";
    weights.style.fontFamily = "var(--font-mono)";
    weights.style.fontSize = "0.72rem";
    weights.style.textAlign = "center";
    for (var weight = 7; weight >= 0; weight -= 1) {
      weights.appendChild(el("span", null, String(1 << weight)));
    }

    stage.appendChild(board);
    stage.appendChild(weights);
    stage.appendChild(
      kit.stats([
        [label(shell, "target", "Target"), String(target)],
        [label(shell, "decimal", "Decimal"), String(value)],
        [label(shell, "hex", "Hex"), "0x" + value.toString(16).toUpperCase().padStart(2, "0")],
        [label(shell, "binary", "Binary"), "0b" + bits.join("")]
      ])
    );

    if (value === target) {
      kit.note(shell, label(shell, "match", "Matched."));
    } else {
      kit.note(shell, label(shell, "hint", "Keep flipping.") + " " + value + " / " + target);
    }
  }

  function randomTarget() {
    return Math.floor(Math.random() * 200) + 20;
  }

  function init(shell) {
    var bits = [0, 0, 0, 0, 0, 0, 0, 0];
    shell.setAttribute("data-target", String(randomTarget()));
    render(shell, bits);

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      shell.setAttribute("data-target", String(randomTarget()));
      render(shell, bits);
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      var current = parseInt(shell.getAttribute("data-target"), 10);
      var value = 0;
      bits.forEach(function (bit, index) {
        if (bit) value += 1 << (7 - index);
      });
      if (value === current) return;
      var diff = current ^ value;
      var top = 7 - Math.floor(Math.log2(diff));
      bits[top] = bits[top] ? 0 : 1;
      render(shell, bits);
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      bits = [0, 0, 0, 0, 0, 0, 0, 0];
      render(shell, bits);
    });
  }

  window.SifrGames.register("bits", init);
})();
