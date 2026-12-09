(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function hash(key, size) {
    var sum = 0;
    for (var i = 0; i < key.length; i += 1) {
      sum += key.charCodeAt(i);
    }
    return sum % size;
  }

  function init(shell) {
    var size = 7;
    var buckets = [];
    var pending = "";
    var lastAction = "";
    var words = ["Ali", "Sara", "Omar", "Nour", "Hana", "Yara", "Tamer", "Mona", "Ehab", "Dina", "Ramy", "Salma"];

    function clear() {
      buckets = [];
      for (var i = 0; i < size; i += 1) buckets.push([]);
    }

    function insert(value) {
      var index = hash(value, size);
      if (buckets[index].indexOf(value) !== -1) {
        lastAction = value + " already there";
        return;
      }
      buckets[index].push(value);
      if (buckets[index].length > 1) {
        lastAction = value + " → bucket " + index + " (collision)";
      } else {
        lastAction = value + " → bucket " + index;
      }
      pending = value;
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var actions = el("div", "game-shell__controls");
      actions.appendChild(
        kit.button(label(shell, "push", "Insert"), "btn btn--small", function () {
          insert(words[Math.floor(Math.random() * words.length)]);
          render();
        })
      );
      actions.appendChild(
        kit.button(label(shell, "pop", "Lookup"), "btn btn--small btn--ghost", function () {
          var value = words[Math.floor(Math.random() * words.length)];
          var index = hash(value, size);
          var hit = buckets[index].indexOf(value) !== -1;
          lastAction = "lookup " + value + " → bucket " + index + " (" + (hit ? "found" : "not found") + ")";
          pending = hit ? value : "";
          render();
        })
      );
      stage.appendChild(actions);

      var table = el("div", "game-board");
      table.style.gridTemplateColumns = "56px 1fr";
      table.style.marginTop = "16px";
      table.style.gap = "6px";

      for (var i = 0; i < size; i += 1) {
        var indexCell = el("div", "game-cell", String(i));
        indexCell.style.fontFamily = "var(--font-mono)";
        indexCell.style.fontSize = "0.78rem";
        table.appendChild(indexCell);

        var chain = el("div", "game-row");
        chain.style.justifyContent = "flex-start";
        chain.style.flexWrap = "wrap";
        if (!buckets[i].length) {
          chain.appendChild(el("span", null, "—"));
        }
        buckets[i].forEach(function (value, pos) {
          var cell = el("div", "game-cell" + (value === pending ? " is-active" : ""), value);
          cell.style.fontSize = "0.8rem";
          chain.appendChild(cell);
          if (buckets[i].length > 1 && pos < buckets[i].length - 1) {
            chain.appendChild(el("span", null, "→"));
          }
        });
        table.appendChild(chain);
      }
      stage.appendChild(table);

      stage.appendChild(
        kit.stats([
          ["Buckets", String(size)],
          ["Items", String(buckets.reduce(function (sum, bucket) { return sum + bucket.length; }, 0))],
          ["Max chain", String(buckets.reduce(function (best, bucket) { return Math.max(best, bucket.length); }, 0))]
        ])
      );

      kit.note(shell, lastAction || "hash(key) = sum(chars) % " + size);
    }

    clear();
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      clear();
      lastAction = "";
      pending = "";
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      insert(words[Math.floor(Math.random() * words.length)]);
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      clear();
      lastAction = "";
      pending = "";
      render();
    });
  }

  window.SifrGames.register("hash-table", init);
})();
