(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  var ROWS = 7;
  var COLS = 7;

  function key(r, c) {
    return r + "," + c;
  }

  function parseKey(value) {
    var parts = value.split(",");
    return { r: parseInt(parts[0], 10), c: parseInt(parts[1], 10) };
  }

  function buildGrid() {
    var grid = [];
    for (var r = 0; r < ROWS; r += 1) {
      var row = [];
      for (var c = 0; c < COLS; c += 1) {
        var wall = (r * 3 + c * 5) % 11 === 0 && !(r === 0 && c === 0) && !(r === ROWS - 1 && c === COLS - 1);
        row.push({ wall: wall, cost: 1 + ((r * 7 + c * 3) % 8) });
      }
      grid.push(row);
    }
    grid[0][0].wall = false;
    grid[ROWS - 1][COLS - 1].wall = false;
    return grid;
  }

  function neighbours(r, c) {
    var out = [];
    if (r > 0) out.push([r - 1, c]);
    if (r < ROWS - 1) out.push([r + 1, c]);
    if (c > 0) out.push([r, c - 1]);
    if (c < COLS - 1) out.push([r, c + 1]);
    return out;
  }

  function init(shell) {
    var grid = buildGrid();
    var mode = "bfs";
    var visited = {};
    var frontier = [];
    var order = [];
    var cursor = 0;
    var distances = {};
    var parents = {};
    var path = [];

    function reset() {
      visited = {};
      frontier = [];
      order = [];
      cursor = 0;
      distances = {};
      parents = {};
      path = [];

      if (mode === "dijkstra") {
        distances[key(0, 0)] = 0;
        frontier = [[0, 0]];
      } else {
        frontier = [[0, 0]];
      }
    }

    function stepBfs() {
      if (!frontier.length) return;
      var current = frontier.shift();
      var id = key(current[0], current[1]);
      if (visited[id]) return;
      visited[id] = true;
      order.push(id);
      if (current[0] === ROWS - 1 && current[1] === COLS - 1) {
        frontier = [];
        return;
      }
      neighbours(current[0], current[1]).forEach(function (pair) {
        var nid = key(pair[0], pair[1]);
        if (!grid[pair[0]][pair[1]].wall && !visited[nid] && frontier.every(function (f) { return key(f[0], f[1]) !== nid; })) {
          parents[nid] = id;
          frontier.push(pair);
        }
      });
    }

    function stepDfs() {
      if (!frontier.length) return;
      var current = frontier.pop();
      var id = key(current[0], current[1]);
      if (visited[id]) return;
      visited[id] = true;
      order.push(id);
      if (current[0] === ROWS - 1 && current[1] === COLS - 1) {
        frontier = [];
        return;
      }
      var list = neighbours(current[0], current[1]).slice().reverse();
      list.forEach(function (pair) {
        var nid = key(pair[0], pair[1]);
        if (!grid[pair[0]][pair[1]].wall && !visited[nid]) {
          parents[nid] = id;
          frontier.push(pair);
        }
      });
    }

    function stepDijkstra() {
      if (!frontier.length) return;
      frontier.sort(function (a, b) {
        return (distances[key(a[0], a[1])] || Infinity) - (distances[key(b[0], b[1])] || Infinity);
      });
      var current = frontier.shift();
      var id = key(current[0], current[1]);
      if (visited[id]) return;
      visited[id] = true;
      order.push(id);
      neighbours(current[0], current[1]).forEach(function (pair) {
        var cell = grid[pair[0]][pair[1]];
        if (cell.wall) return;
        var nid = key(pair[0], pair[1]);
        var candidate = (distances[id] || 0) + cell.cost;
        if (distances[nid] === undefined || candidate < distances[nid]) {
          distances[nid] = candidate;
          parents[nid] = id;
          if (!visited[nid]) frontier.push(pair);
        }
      });
    }

    function tracePath() {
      path = [];
      var goal = key(ROWS - 1, COLS - 1);
      if (!visited[goal]) return;
      var cursorId = goal;
      while (cursorId) {
        path.unshift(cursorId);
        cursorId = parents[cursorId];
      }
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      [["bfs", "BFS"], ["dfs", "DFS"], ["dijkstra", "Dijkstra"]].forEach(function (item) {
        controls.appendChild(
          kit.button(item[1], "btn btn--small" + (mode === item[0] ? "" : " btn--ghost"), function () {
            mode = item[0];
            reset();
            render();
          })
        );
      });
      stage.appendChild(controls);

      var board = el("div", "game-board");
      board.style.gridTemplateColumns = "repeat(" + COLS + ", minmax(0, 1fr))";
      board.style.maxWidth = "380px";
      board.style.margin = "16px auto 0";
      board.style.gap = "4px";

      for (var r = 0; r < ROWS; r += 1) {
        for (var c = 0; c < COLS; c += 1) {
          var id = key(r, c);
          var cell = grid[r][c];
          var text = cell.wall ? "#" : mode === "dijkstra" ? String(cell.cost) : "";
          var node = el("div", "game-cell", text);
          node.style.minWidth = "0";
          node.style.minHeight = "38px";
          node.style.fontSize = "0.72rem";
          if (cell.wall) node.style.background = "var(--border)";
          if (visited[id]) node.classList.add("is-done");
          if (path.indexOf(id) !== -1) node.classList.add("is-active");
          if (frontier.some(function (f) { return key(f[0], f[1]) === id; })) node.classList.add("is-compare");
          if (r === 0 && c === 0) node.textContent = "S";
          if (r === ROWS - 1 && c === COLS - 1) node.textContent = "G";
          board.appendChild(node);
        }
      }
      stage.appendChild(board);

      stage.appendChild(
        kit.stats([
          ["Mode", mode.toUpperCase()],
          [label(shell, "visit", "Visited"), String(order.length)],
          [label(shell, "steps", "Frontier"), String(frontier.length)],
          mode === "dijkstra"
            ? [label(shell, "distance", "Cost"), String(distances[key(ROWS - 1, COLS - 1)] === undefined ? "-" : distances[key(ROWS - 1, COLS - 1)])]
            : [label(shell, "path", "Path"), path.length ? path.length + "" : "-"]
        ])
      );

      if (visited[key(ROWS - 1, COLS - 1)]) {
        tracePath();
        kit.note(shell, label(shell, "path", "Path") + ": " + path.length + " · " + path.join(" → "));
      } else {
        kit.note(shell, mode.toUpperCase() + " · " + label(shell, "visit", "Visited") + " " + order.length);
      }
    }

    reset();
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      grid = buildGrid();
      reset();
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      if (mode === "bfs") stepBfs();
      else if (mode === "dfs") stepDfs();
      else stepDijkstra();
      tracePath();
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      reset();
      render();
    });
  }

  window.SifrGames.register("graph-search", init);
})();
