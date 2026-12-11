(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;
  var SVG_NS = "http://www.w3.org/2000/svg";

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function svgEl(tag, attrs) {
    var node = document.createElementNS(SVG_NS, tag);
    Object.keys(attrs || {}).forEach(function (name) {
      node.setAttribute(name, attrs[name]);
    });
    return node;
  }

  var CURVES = [
    { id: "O(1)", color: "#73eff7", ink: "#1a1c2c", fn: function () { return 1; } },
    { id: "O(log n)", color: "#41a6f6", ink: "#1a1c2c", fn: function (n) { return Math.log2(n); } },
    { id: "O(n)", color: "#38b764", ink: "#1a1c2c", fn: function (n) { return n; } },
    { id: "O(n log n)", color: "#ffcd75", ink: "#1a1c2c", fn: function (n) { return n * Math.log2(n); } },
    { id: "O(n²)", color: "#b13e53", ink: "#f4f4f4", fn: function (n) { return n * n; } },
    { id: "O(2ⁿ)", color: "#f4f4f4", ink: "#1a1c2c", fn: function (n) { return Math.pow(2, n); } }
  ];

  function init(shell) {
    var n = 12;
    var maxN = 20;
    var hidden = {};

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";

      var controls = el("div", "game-shell__controls");
      controls.appendChild(
        kit.button("-", "btn btn--small btn--ghost", function () {
          n = Math.max(2, n - 1);
          render();
        })
      );
      var readout = el("span", "chip", "n = " + n);
      readout.style.alignSelf = "center";
      controls.appendChild(readout);
      controls.appendChild(
        kit.button("+", "btn btn--small btn--ghost", function () {
          n = Math.min(maxN, n + 1);
          render();
        })
      );
      stage.appendChild(controls);

      var legend = el("div", "game-shell__controls");
      legend.style.marginTop = "10px";
      CURVES.forEach(function (curve) {
        var active = !hidden[curve.id];
        var btn = kit.button(curve.id, "btn btn--small" + (active ? "" : " btn--ghost"), function () {
          hidden[curve.id] = !hidden[curve.id];
          render();
        });
        btn.style.borderColor = curve.color;
        if (active) btn.style.background = curve.color;
        btn.style.color = active ? curve.ink : curve.color;
        legend.appendChild(btn);
      });
      stage.appendChild(legend);

      var width = 520;
      var height = 260;
      var padding = 28;
      var maxY = Math.pow(2, n);
      var svg = svgEl("svg", {
        viewBox: "0 0 " + width + " " + height,
        width: "100%",
        height: String(height),
        preserveAspectRatio: "xMidYMid meet",
        role: "img",
        "aria-label": label(shell, "growth", "Growth")
      });
      svg.style.marginTop = "16px";
      svg.style.background = "var(--bg-soft)";
      svg.style.border = "var(--border-hair) solid var(--border)";
      svg.style.display = "block";
      svg.appendChild(svgEl("rect", { x: 0, y: 0, width: width, height: height, fill: "transparent" }));
      svg.appendChild(svgEl("line", { x1: padding, y1: height - padding, x2: width - padding, y2: height - padding, stroke: "#73eff7", "stroke-width": 2 }));
      svg.appendChild(svgEl("line", { x1: padding, y1: padding, x2: padding, y2: height - padding, stroke: "#73eff7", "stroke-width": 2 }));

      CURVES.forEach(function (curve) {
        if (hidden[curve.id]) return;
        var points = [];
        for (var i = 1; i <= n; i += 1) {
          var x = padding + ((i - 1) / Math.max(n - 1, 1)) * (width - padding * 2);
          var raw = curve.fn(i);
          var ratio = Math.min(1, raw / maxY);
          var y = height - padding - ratio * (height - padding * 2);
          points.push(x.toFixed(1) + "," + y.toFixed(1));
        }
        svg.appendChild(
          svgEl("polyline", {
            points: points.join(" "),
            fill: "none",
            stroke: curve.color,
            "stroke-width": 2.5,
            "stroke-linejoin": "miter"
          })
        );
      });
      stage.appendChild(svg);

      var rows = CURVES.map(function (curve) {
        return [curve.id, hidden[curve.id] ? "-" : String(Math.round(curve.fn(n)))];
      });
      stage.appendChild(kit.stats(rows));

      kit.note(shell, "n = " + n + " · " + label(shell, "growth", "Growth") + " · max " + maxY);
    }

    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      n = 2;
      hidden = {};
      render();
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      n = n >= maxN ? 2 : n + 1;
      render();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      n = 12;
      hidden = {};
      render();
    });
  }

  window.SifrGames.register("big-o", init);
})();
