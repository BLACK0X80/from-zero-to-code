(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function init(shell) {
    var nodes = [];
    var highlight = -1;
    var lastAction = "";

    function seed() {
      nodes = [];
      var count = 6;
      var cursor = Math.floor(Math.random() * 10) + 5;
      for (var i = 0; i < count; i += 1) {
        cursor += Math.floor(Math.random() * 12) + 3;
        nodes.push({ value: cursor, removed: false });
      }
      highlight = 0;
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";
      var active = nodes.filter(function (node) { return !node.removed; });

      var actions = el("div", "game-shell__controls");
      actions.appendChild(
        kit.button(label(shell, "push", "Add"), "btn btn--small", function () {
          if (active.length >= 8) {
            lastAction = label(shell, "full", "Full");
            render();
            return;
          }
          var last = active.length ? active[active.length - 1].value : 0;
          nodes.push({ value: last + Math.floor(Math.random() * 9) + 1, removed: false });
          lastAction = "insert at head";
          render();
        })
      );
      actions.appendChild(
        kit.button(label(shell, "pop", "Remove"), "btn btn--small btn--ghost", function () {
          if (!active.length) {
            lastAction = label(shell, "empty", "Empty");
            render();
            return;
          }
          var victim = active[Math.min(highlight, active.length - 1)];
          victim.removed = true;
          lastAction = "unlink " + victim.value;
          render();
        })
      );
      actions.appendChild(
        kit.button(label(shell, "visit", "Next"), "btn btn--small btn--ghost", function () {
          if (!active.length) return;
          highlight = (highlight + 1) % active.length;
          lastAction = "visit " + active[highlight].value;
          render();
        })
      );
      stage.appendChild(actions);

      var chain = el("div", "game-row");
      chain.style.flexWrap = "wrap";
      chain.style.marginTop = "16px";
      chain.style.gap = "0";
      active.forEach(function (node, index) {
        var cell = el("div", "game-cell" + (index === highlight ? " is-active" : ""), String(node.value));
        cell.style.minWidth = "56px";
        chain.appendChild(cell);
        if (index < active.length - 1) {
          var arrow = el("span", null, "→");
          arrow.style.padding = "0 4px";
          arrow.style.fontFamily = "var(--font-mono)";
          chain.appendChild(arrow);
        }
      });
      if (!active.length) chain.appendChild(el("p", "empty-state", label(shell, "empty", "Empty")));
      stage.appendChild(chain);

      stage.appendChild(
        kit.stats([
          [label(shell, "nodes", "Nodes"), String(active.length)],
          [label(shell, "current", "Current"), active.length && highlight < active.length ? String(active[highlight].value) : "-"]
        ])
      );

      kit.note(shell, lastAction || label(shell, "current", "Current"));
    }

    seed();
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      seed();
      lastAction = "";
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      var active = nodes.filter(function (node) { return !node.removed; });
      if (!active.length) return;
      highlight = (highlight + 1) % active.length;
      lastAction = "visit " + active[highlight].value;
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      seed();
      lastAction = "";
      render();
    });
  }

  window.SifrGames.register("linked-list", init);
})();
