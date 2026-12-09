(function () {
  "use strict";

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function button(label, className, onClick) {
    var node = el("button", className || "btn btn--small", label);
    node.type = "button";
    node.addEventListener("click", onClick);
    return node;
  }

  function stats(items) {
    var wrap = el("p", "game-stats");
    items.forEach(function (item) {
      var part = el("span");
      part.appendChild(el("b", null, item[0] + ": "));
      part.appendChild(document.createTextNode(item[1]));
      wrap.appendChild(part);
    });
    return wrap;
  }

  function note(shell, text) {
    var target = shell.querySelector("[data-game-note]");
    if (target) target.textContent = text;
  }

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  window.SifrGameKit = {
    el: el,
    button: button,
    stats: stats,
    note: note,
    reduceMotion: reduceMotion
  };
})();
