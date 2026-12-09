(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function buildTree(values) {
    var root = null;
    values.forEach(function (value) {
      var node = { value: value, left: null, right: null };
      if (!root) {
        root = node;
        return;
      }
      var cursor = root;
      while (cursor) {
        if (value < cursor.value) {
          if (!cursor.left) {
            cursor.left = node;
            return;
          }
          cursor = cursor.left;
        } else {
          if (!cursor.right) {
            cursor.right = node;
            return;
          }
          cursor = cursor.right;
        }
      }
    });
    return root;
  }

  function preorder(node, out) {
    if (!node) return out;
    out.push(node.value);
    preorder(node.left, out);
    preorder(node.right, out);
    return out;
  }

  function inorder(node, out) {
    if (!node) return out;
    inorder(node.left, out);
    out.push(node.value);
    inorder(node.right, out);
    return out;
  }

  function postorder(node, out) {
    if (!node) return out;
    postorder(node.left, out);
    postorder(node.right, out);
    out.push(node.value);
    return out;
  }

  function breadthFirst(node) {
    var out = [];
    var queue = node ? [node] : [];
    while (queue.length) {
      var current = queue.shift();
      out.push(current.value);
      if (current.left) queue.push(current.left);
      if (current.right) queue.push(current.right);
    }
    return out;
  }

  function init(shell) {
    var orders = [
      { id: "pre", label: "Preorder", fn: preorder },
      { id: "in", label: "Inorder", fn: inorder },
      { id: "post", label: "Postorder", fn: postorder },
      { id: "bfs", label: "BFS", fn: function (node) { return breadthFirst(node); } }
    ];
    var values = [50, 30, 70, 20, 40, 60, 80];
    var root = buildTree(values);
    var orderIndex = 0;
    var sequence = [];
    var cursor = 0;

    function rebuild() {
      values = [];
      while (values.length < 7) {
        var candidate = Math.floor(Math.random() * 90) + 10;
        if (values.indexOf(candidate) === -1) values.push(candidate);
      }
      root = buildTree(values);
      sequence = orders[orderIndex].fn(root, []);
      cursor = 0;
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";
      var active = sequence[cursor];

      var controls = el("div", "game-shell__controls");
      orders.forEach(function (order, index) {
        controls.appendChild(
          kit.button(order.label, "btn btn--small" + (index === orderIndex ? "" : " btn--ghost"), function () {
            orderIndex = index;
            sequence = orders[orderIndex].fn(root, []);
            cursor = 0;
            render();
          })
        );
      });
      stage.appendChild(controls);

      var canvas = el("div", "game-board");
      canvas.style.display = "grid";
      canvas.style.gridTemplateColumns = "repeat(7, minmax(0, 1fr))";
      canvas.style.margin = "16px auto 0";
      canvas.style.maxWidth = "520px";

      var levels = [];
      (function walk(node, depth) {
        if (!node) return;
        levels[depth] = levels[depth] || [];
        levels[depth].push(node.value);
        walk(node.left, depth + 1);
        walk(node.right, depth + 1);
      })(root, 0);

      levels.forEach(function (level) {
        var span = Math.max(1, Math.floor(7 / level.length));
        var row = el("div", "game-row");
        row.style.gridColumn = "1 / -1";
        row.style.justifyContent = "space-around";
        level.forEach(function (value) {
          var cell = el("div", "game-cell" + (value === active ? " is-active" : ""), String(value));
          cell.style.minWidth = "42px";
          row.appendChild(cell);
        });
        canvas.appendChild(row);
      });
      stage.appendChild(canvas);

      stage.appendChild(
        kit.stats([
          [label(shell, "visit", "Visit"), String(active)],
          [label(shell, "steps", "Steps"), (cursor + 1) + " / " + sequence.length],
          [label(shell, "path", "Order"), sequence.slice(0, cursor + 1).join(" → ")]
        ])
      );

      kit.note(shell, orders[orderIndex].label + ": " + sequence.slice(0, cursor + 1).join(", "));
    }

    rebuild();
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      orderIndex = 0;
      rebuild();
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (cursor < sequence.length - 1) {
        cursor += 1;
        render();
      } else {
        kit.note(shell, label(shell, "steps", "Done") + ": " + sequence.join(", "));
      }
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      rebuild();
      render();
    });
  }

  window.SifrGames.register("bst", init);
})();
