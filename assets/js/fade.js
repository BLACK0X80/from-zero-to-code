(function () {
  "use strict";

  function fmt(template, value) {
    return String(template === undefined || template === null ? "" : template).replace("%s", String(value));
  }

  function parseLabels(raw) {
    try {
      var parsed = JSON.parse(raw || "{}");
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch (error) {
      return {};
    }
  }

  function setupStage(stage, labels) {
    var hiddenCount = parseInt(stage.getAttribute("data-fade-hidden"), 10) || 0;
    if (hiddenCount < 1) return;
    var steps = Array.prototype.slice.call(stage.querySelectorAll("[data-fade-step]"));
    var button = stage.querySelector("[data-fade-reveal]");
    var status = stage.querySelector("[data-fade-status]");
    if (!button || !steps.length || hiddenCount > steps.length) return;
    var firstHidden = steps.length - hiddenCount;
    var index = firstHidden;
    for (var position = firstHidden; position < steps.length; position += 1) {
      steps[position].hidden = true;
    }
    button.hidden = false;
    button.addEventListener("click", function () {
      if (index >= steps.length) return;
      var step = steps[index];
      step.hidden = false;
      step.classList.add("is-revealed");
      if (status) status.textContent = fmt(labels.status, step.textContent || "");
      index += 1;
      if (index >= steps.length) {
        step.setAttribute("tabindex", "-1");
        step.focus();
        button.hidden = true;
        button.disabled = true;
      }
    });
  }

  function boot() {
    var blocks = document.querySelectorAll("[data-fade]");
    Array.prototype.forEach.call(blocks, function (block) {
      var labels = parseLabels(block.getAttribute("data-labels"));
      Array.prototype.forEach.call(block.querySelectorAll("[data-fade-stage]"), function (stage) {
        setupStage(stage, labels);
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
