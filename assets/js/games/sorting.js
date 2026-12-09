(function () {
  "use strict";

  var kit = window.SifrGameKit;
  var el = kit.el;

  function label(shell, key, fallback) {
    return shell.getAttribute("data-label-" + key) || fallback;
  }

  function snapshot(array, extra) {
    return Object.assign({ array: array.slice(), compare: [], swap: [], done: [] }, extra || {});
  }

  function bubbleSteps(input) {
    var array = input.slice();
    var steps = [];
    var sorted = {};
    var comparisons = 0;
    var swaps = 0;
    steps.push(snapshot(array, { text: "start", comparisons: 0, swaps: 0 }));
    for (var i = 0; i < array.length - 1; i += 1) {
      for (var j = 0; j < array.length - 1 - i; j += 1) {
        comparisons += 1;
        steps.push(snapshot(array, { compare: [j, j + 1], comparisons: comparisons, swaps: swaps, done: Object.keys(sorted) }));
        if (array[j] > array[j + 1]) {
          var temp = array[j];
          array[j] = array[j + 1];
          array[j + 1] = temp;
          swaps += 1;
          steps.push(snapshot(array, { swap: [j, j + 1], comparisons: comparisons, swaps: swaps, done: Object.keys(sorted) }));
        }
      }
      sorted[array.length - 1 - i] = true;
    }
    steps.push(snapshot(array, { comparisons: comparisons, swaps: swaps, done: array.map(function (v, idx) { return idx; }) }));
    return steps;
  }

  function selectionSteps(input) {
    var array = input.slice();
    var steps = [];
    var done = [];
    var comparisons = 0;
    var swaps = 0;
    steps.push(snapshot(array, { comparisons: 0, swaps: 0 }));
    for (var i = 0; i < array.length; i += 1) {
      var min = i;
      for (var j = i + 1; j < array.length; j += 1) {
        comparisons += 1;
        steps.push(snapshot(array, { compare: [min, j], comparisons: comparisons, swaps: swaps, done: done.slice() }));
        if (array[j] < array[min]) min = j;
      }
      if (min !== i) {
        var temp = array[i];
        array[i] = array[min];
        array[min] = temp;
        swaps += 1;
        steps.push(snapshot(array, { swap: [i, min], comparisons: comparisons, swaps: swaps, done: done.slice() }));
      }
      done.push(i);
    }
    steps.push(snapshot(array, { comparisons: comparisons, swaps: swaps, done: array.map(function (v, idx) { return idx; }) }));
    return steps;
  }

  function insertionSteps(input) {
    var array = input.slice();
    var steps = [];
    var comparisons = 0;
    var swaps = 0;
    steps.push(snapshot(array, { comparisons: 0, swaps: 0, done: [0] }));
    for (var i = 1; i < array.length; i += 1) {
      var j = i;
      while (j > 0) {
        comparisons += 1;
        steps.push(snapshot(array, { compare: [j - 1, j], comparisons: comparisons, swaps: swaps, done: [] }));
        if (array[j - 1] > array[j]) {
          var temp = array[j - 1];
          array[j - 1] = array[j];
          array[j] = temp;
          swaps += 1;
          steps.push(snapshot(array, { swap: [j - 1, j], comparisons: comparisons, swaps: swaps, done: [] }));
          j -= 1;
        } else {
          break;
        }
      }
    }
    steps.push(snapshot(array, { comparisons: comparisons, swaps: swaps, done: array.map(function (v, idx) { return idx; }) }));
    return steps;
  }

  function mergeSteps(input) {
    var array = input.slice();
    var steps = [];
    var comparisons = 0;
    var writes = 0;
    steps.push(snapshot(array, { comparisons: 0, swaps: 0 }));

    function merge(left, mid, right) {
      var leftPart = array.slice(left, mid + 1);
      var rightPart = array.slice(mid + 1, right + 1);
      var i = 0;
      var j = 0;
      var k = left;
      while (i < leftPart.length && j < rightPart.length) {
        comparisons += 1;
        steps.push(snapshot(array, { compare: [left + i, mid + 1 + j], comparisons: comparisons, swaps: writes }));
        if (leftPart[i] <= rightPart[j]) {
          array[k] = leftPart[i];
          i += 1;
        } else {
          array[k] = rightPart[j];
          j += 1;
        }
        writes += 1;
        k += 1;
        steps.push(snapshot(array, { swap: [k - 1], comparisons: comparisons, swaps: writes }));
      }
      while (i < leftPart.length) {
        array[k] = leftPart[i];
        i += 1;
        k += 1;
        writes += 1;
        steps.push(snapshot(array, { swap: [k - 1], comparisons: comparisons, swaps: writes }));
      }
      while (j < rightPart.length) {
        array[k] = rightPart[j];
        j += 1;
        k += 1;
        writes += 1;
        steps.push(snapshot(array, { swap: [k - 1], comparisons: comparisons, swaps: writes }));
      }
    }

    function sort(left, right) {
      if (left >= right) return;
      var mid = Math.floor((left + right) / 2);
      sort(left, mid);
      sort(mid + 1, right);
      merge(left, mid, right);
    }

    sort(0, array.length - 1);
    steps.push(snapshot(array, { comparisons: comparisons, swaps: writes, done: array.map(function (v, idx) { return idx; }) }));
    return steps;
  }

  function quickSteps(input) {
    var array = input.slice();
    var steps = [];
    var comparisons = 0;
    var swaps = 0;
    steps.push(snapshot(array, { comparisons: 0, swaps: 0 }));

    function partition(low, high) {
      var pivot = array[high];
      var i = low - 1;
      for (var j = low; j < high; j += 1) {
        comparisons += 1;
        steps.push(snapshot(array, { compare: [j, high], comparisons: comparisons, swaps: swaps }));
        if (array[j] < pivot) {
          i += 1;
          if (i !== j) {
            var temp = array[i];
            array[i] = array[j];
            array[j] = temp;
            swaps += 1;
            steps.push(snapshot(array, { swap: [i, j], comparisons: comparisons, swaps: swaps }));
          }
        }
      }
      var temp2 = array[i + 1];
      array[i + 1] = array[high];
      array[high] = temp2;
      swaps += 1;
      steps.push(snapshot(array, { swap: [i + 1, high], comparisons: comparisons, swaps: swaps }));
      return i + 1;
    }

    function sort(low, high) {
      if (low >= high) return;
      var pivot = partition(low, high);
      sort(low, pivot - 1);
      sort(pivot + 1, high);
    }

    sort(0, array.length - 1);
    steps.push(snapshot(array, { comparisons: comparisons, swaps: swaps, done: array.map(function (v, idx) { return idx; }) }));
    return steps;
  }

  var ALGORITHMS = [
    { id: "bubble", label: "Bubble", build: bubbleSteps },
    { id: "selection", label: "Selection", build: selectionSteps },
    { id: "insertion", label: "Insertion", build: insertionSteps },
    { id: "merge", label: "Merge", build: mergeSteps },
    { id: "quick", label: "Quick", build: quickSteps }
  ];

  function init(shell) {
    var algorithmIndex = 0;
    var steps = [];
    var cursor = 0;
    var playing = null;

    function randomArray() {
      var values = [];
      while (values.length < 10) {
        var candidate = 5 + Math.floor(Math.random() * 90);
        if (values.indexOf(candidate) === -1) values.push(candidate);
      }
      return values;
    }

    function build() {
      var algorithm = ALGORITHMS[algorithmIndex];
      steps = algorithm.build(randomArray());
      cursor = 0;
    }

    function render() {
      var stage = shell.querySelector("[data-game-stage]");
      stage.textContent = "";
      var current = steps[cursor] || steps[steps.length - 1];
      var algorithm = ALGORITHMS[algorithmIndex];

      var controls = el("div", "game-shell__controls");
      ALGORITHMS.forEach(function (algo, index) {
        controls.appendChild(
          kit.button(algo.label, "btn btn--small" + (index === algorithmIndex ? "" : " btn--ghost"), function () {
            algorithmIndex = index;
            build();
            render();
          })
        );
      });
      stage.appendChild(controls);

      var board = el("div", "game-board");
      board.style.gridTemplateColumns = "repeat(" + current.array.length + ", minmax(0, 1fr))";
      board.style.alignItems = "end";
      board.style.height = "180px";
      board.style.margin = "16px auto 0";

      current.array.forEach(function (value, index) {
        var cell = el("div", "game-cell", String(value));
        cell.style.height = Math.round((value / 100) * 160) + "px";
        cell.style.minWidth = "0";
        if (current.compare.indexOf(index) !== -1) cell.classList.add("is-compare");
        else if (current.swap.indexOf(index) !== -1) cell.classList.add("is-active");
        else if ((current.done || []).map(Number).indexOf(index) !== -1) cell.classList.add("is-done");
        board.appendChild(cell);
      });
      stage.appendChild(board);

      stage.appendChild(
        kit.stats([
          [label(shell, "sort", "Sort"), algorithm.label],
          [label(shell, "steps", "Steps"), (cursor + 1) + " / " + steps.length],
          [label(shell, "comparisons", "Comparisons"), String(current.comparisons || 0)],
          ["Writes", String(current.swaps || 0)]
        ])
      );

      kit.note(shell, algorithm.label + " · " + (cursor + 1) + " / " + steps.length);
    }

    function stop() {
      if (playing) {
        window.clearInterval(playing);
        playing = null;
      }
    }

    function advance() {
      if (cursor < steps.length - 1) {
        cursor += 1;
        render();
      } else {
        stop();
      }
    }

    build();
    render();

    shell.querySelector("[data-game-start]").addEventListener("click", function () {
      stop();
      if (cursor >= steps.length - 1) {
        build();
        render();
      }
      playing = window.setInterval(advance, kit.reduceMotion ? 400 : 220);
    });

    shell.querySelector("[data-game-step]").addEventListener("click", function () {
      stop();
      advance();
    });

    shell.querySelector("[data-game-reset]").addEventListener("click", function () {
      stop();
      build();
      render();
    });
  }

  window.SifrGames.register("sorting", init);
})();
