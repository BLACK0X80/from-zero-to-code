(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function initReadingProgress() {
    var bar = document.querySelector("[data-reading-progress]");
    var article = document.querySelector(".post-content");
    if (!bar || !article) return;
    var ticking = false;

    function update() {
      var rect = article.getBoundingClientRect();
      var start = window.scrollY + rect.top;
      var total = rect.height - window.innerHeight * 0.4;
      var passed = window.scrollY - start + window.innerHeight * 0.4;
      var pct = total > 0 ? Math.min(100, Math.max(0, (passed / total) * 100)) : 0;
      bar.style.width = pct.toFixed(1) + "%";
      ticking = false;
    }

    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(update);
    }

    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    update();
  }

  function initExplainToggles() {
    document.addEventListener("click", function (event) {
      if (!(event.target instanceof Element)) return;
      var trigger = event.target.closest("[data-explain-toggle]");
      if (!trigger) return;
      event.preventDefault();
      var targetId = trigger.getAttribute("data-explain-toggle");
      var panel = document.getElementById(targetId);
      if (!panel) return;
      var isOpen = panel.classList.toggle("is-open");
      panel.hidden = !isOpen;
      trigger.setAttribute("aria-expanded", isOpen ? "true" : "false");
      var label = trigger.querySelector(".solution-switch__label");
      if (label) {
        var show = trigger.getAttribute("data-explain-show");
        var hide = trigger.getAttribute("data-explain-hide");
        if (show && hide) label.textContent = isOpen ? hide : show;
      }
    });
  }

  function initQuiz() {
    document.addEventListener("click", function (event) {
      if (!(event.target instanceof Element)) return;
      var checkBtn = event.target.closest("[data-quiz-check]");
      if (checkBtn) {
        event.preventDefault();
        var quiz = checkBtn.closest(".quiz");
        if (!quiz) return;
        var score = 0;
        var total = 0;
        quiz.querySelectorAll(".quiz__item").forEach(function (item) {
          total += 1;
          var picked = item.querySelector("input:checked");
          var correct = item.getAttribute("data-answer");
          item.querySelectorAll(".quiz__option").forEach(function (opt) {
            opt.classList.remove("is-correct", "is-wrong");
          });
          var explain = item.querySelector(".quiz__explain");
          if (explain) explain.classList.add("is-visible");
          var correctOpt = item.querySelector('.quiz__option[data-value="' + correct + '"]');
          if (correctOpt) correctOpt.classList.add("is-correct");
          if (picked) {
            if (picked.value === correct) {
              score += 1;
            } else {
              var pickedOpt = picked.closest(".quiz__option");
              if (pickedOpt) pickedOpt.classList.add("is-wrong");
            }
          }
        });
        var result = quiz.querySelector(".quiz__result");
        if (result) {
          result.hidden = false;
          var all = score === total;
          result.textContent = (window.__QUIZ_I18N__ ? window.__QUIZ_I18N__.score.replace("%d", score).replace("%d", total) : score + " / " + total);
          result.setAttribute("data-perfect", all ? "true" : "false");
        }
        return;
      }

      var resetBtn = event.target.closest("[data-quiz-reset]");
      if (resetBtn) {
        event.preventDefault();
        var q = resetBtn.closest(".quiz");
        if (!q) return;
        q.querySelectorAll("input").forEach(function (input) {
          if (input.type === "radio") input.checked = false;
        });
        q.querySelectorAll(".quiz__option").forEach(function (opt) {
          opt.classList.remove("is-correct", "is-wrong");
        });
        q.querySelectorAll(".quiz__explain").forEach(function (ex) {
          ex.classList.remove("is-visible");
        });
        var res = q.querySelector(".quiz__result");
        if (res) res.hidden = true;
      }
    });
  }

  function initPlayground() {
    if (!document.querySelector(".playground")) return;

    function labels(shell) {
      if (!shell.__labels) {
        var raw = shell.getAttribute("data-labels");
        try {
          shell.__labels = raw ? JSON.parse(raw) : {};
        } catch (err) {
          shell.__labels = {};
        }
      }
      return shell.__labels;
    }

    function setStatus(shell, text) {
      var status = shell.querySelector("[data-playground-status]");
      if (status) status.textContent = text;
    }

    function paint(shell, result) {
      var box = shell.querySelector("[data-playground-result]");
      var stdout = shell.querySelector("[data-playground-stdout]");
      var stderr = shell.querySelector("[data-playground-stderr]");
      if (!box || !stdout || !stderr) return;

      var text = labels(shell);
      var outText = result.stdout || "";
      var errText = result.error || result.stderr || "";

      if (result.timedOut) {
        outText = "";
        errText = text.timeout || "";
      } else if (outText === "" && errText === "") {
        outText = text.empty || "";
      }

      box.hidden = false;
      stdout.textContent = outText;
      stdout.hidden = outText === "";
      stderr.textContent = errText;
      stderr.hidden = errText === "";
    }

    function setBusy(shell, busy) {
      var run = shell.querySelector("[data-playground-run]");
      if (!run) return;
      var text = labels(shell);
      run.setAttribute("aria-busy", busy ? "true" : "false");
      run.disabled = busy;
      run.textContent = busy ? (text.running || "") : (text.run || "");
    }

    document.addEventListener("click", function (event) {
      if (!(event.target instanceof Element)) return;

      var resetBtn = event.target.closest("[data-playground-reset]");
      if (resetBtn) {
        var shellR = resetBtn.closest(".playground");
        var areaR = shellR ? shellR.querySelector("[data-playground-code]") : null;
        if (shellR && areaR) {
          var original = shellR.getAttribute("data-original");
          if (original !== null) areaR.value = original;
          var boxR = shellR.querySelector("[data-playground-result]");
          if (boxR) boxR.hidden = true;
          setStatus(shellR, "");
          areaR.focus();
        }
        return;
      }

      var runBtn = event.target.closest("[data-playground-run]");
      if (!runBtn) return;
      event.preventDefault();

      var shell = runBtn.closest(".playground");
      if (!shell) return;
      var codeArea = shell.querySelector("[data-playground-code]");
      if (!codeArea) return;
      var inputArea = shell.querySelector("[data-playground-input]");
      var text = labels(shell);

      if (shell.getAttribute("data-original") === null) {
        shell.setAttribute("data-original", codeArea.value);
      }

      if (inputArea && codeArea.value.indexOf("input(") !== -1 && inputArea.value.trim() === "") {
        var panel = inputArea.closest("details");
        if (panel) panel.open = true;
        setStatus(shell, text.needInput || "");
        inputArea.focus();
        return;
      }

      if (!window.SifrPython) {
        setStatus(shell, text.failed || "");
        return;
      }
      if (runBtn.getAttribute("aria-busy") === "true") return;

      var startedAt = Date.now();
      setBusy(shell, true);
      setStatus(shell, text.loading || "");

      window.SifrPython.ensure().then(function () {
        setStatus(shell, text.working || "");
        return window.SifrPython.run(
          codeArea.value,
          inputArea ? inputArea.value : "",
          { timeout: 12000 }
        );
      }).then(function (result) {
        paint(shell, result);
        if (result.timedOut) {
          setStatus(shell, text.timeout || "");
        } else {
          var ms = Date.now() - startedAt;
          setStatus(shell, (text.done || "%ms").replace("%ms", String(ms)));
        }
      }).catch(function () {
        setStatus(shell, text.failed || "");
      }).then(function () {
        setBusy(shell, false);
      });
    });
  }

  function initFlashcards() {
    document.addEventListener("click", function (event) {
      if (!(event.target instanceof Element)) return;
      var shuffle = event.target.closest("[data-flashcard-shuffle]");
      if (shuffle) {
        var grid = shuffle.closest("section");
        var deck = grid ? grid.querySelector(".flashcards") : document.querySelector(".flashcards");
        if (!deck) return;
        var cards = Array.prototype.slice.call(deck.querySelectorAll("[data-flashcard]"));
        for (var i = cards.length - 1; i > 0; i -= 1) {
          var j = Math.floor(Math.random() * (i + 1));
          var tmp = cards[i];
          cards[i] = cards[j];
          cards[j] = tmp;
        }
        cards.forEach(function (card) {
          var front = card.querySelector("[data-flashcard-front]");
          var back = card.querySelector("[data-flashcard-back]");
          if (front) front.hidden = false;
          if (back) back.hidden = true;
          card.setAttribute("aria-pressed", "false");
          deck.appendChild(card);
        });
        return;
      }
      var card = event.target.closest("[data-flashcard]");
      if (!card) return;
      var front = card.querySelector("[data-flashcard-front]");
      var back = card.querySelector("[data-flashcard-back]");
      if (!front || !back) return;
      var showBack = front.hidden === false;
      front.hidden = showBack;
      back.hidden = !showBack;
      card.setAttribute("aria-pressed", showBack ? "true" : "false");
    });
  }

  function initGlossaryFilter() {
    var input = document.querySelector("[data-glossary-filter]");
    if (!input) return;
    var items = Array.prototype.slice.call(document.querySelectorAll("[data-glossary-item]"));
    if (!items.length) return;
    var empty = document.querySelector("[data-glossary-empty]");
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      var shown = 0;
      items.forEach(function (item) {
        var text = item.textContent.toLowerCase();
        var match = q.length === 0 || text.indexOf(q) !== -1;
        item.hidden = !match;
        if (match) shown += 1;
      });
      if (empty) empty.hidden = shown !== 0;
    });
  }

  function initAnchorScroll() {
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        document.querySelectorAll(".explain-panel.is-open").forEach(function (panel) {
          panel.classList.remove("is-open");
          panel.hidden = true;
        });
      }
    });
  }

  function initLevelTest() {
    document.addEventListener("click", function (event) {
      if (!(event.target instanceof Element)) return;
      var checkBtn = event.target.closest("[data-level-test-check]");
      var resetBtn = event.target.closest("[data-level-test-reset]");
      var form = checkBtn ? checkBtn.closest("[data-level-test]") : resetBtn ? resetBtn.closest("[data-level-test]") : null;
      if (!form) return;
      event.preventDefault();

      if (resetBtn) {
        form.querySelectorAll("input[type=radio]").forEach(function (input) {
          input.checked = false;
        });
        form.querySelectorAll(".quiz__option").forEach(function (opt) {
          opt.classList.remove("is-correct", "is-wrong");
        });
        var box = form.querySelector("[data-level-test-result]");
        if (box) box.hidden = true;
        return;
      }

      var questions = Array.prototype.slice.call(form.querySelectorAll("[data-question]"));
      var answered = 0;
      var correct = 0;
      var byLevel = {};
      questions.forEach(function (item) {
        var picked = item.querySelector("input:checked");
        var answer = item.getAttribute("data-answer");
        var level = parseInt(item.getAttribute("data-level") || "0", 10);
        if (!byLevel[level]) byLevel[level] = { asked: 0, right: 0 };
        byLevel[level].asked += 1;
        item.querySelectorAll(".quiz__option").forEach(function (opt) {
          opt.classList.remove("is-correct", "is-wrong");
        });
        var correctOpt = item.querySelector('.quiz__option[data-value="' + answer + '"]');
        if (correctOpt) correctOpt.classList.add("is-correct");
        if (!picked) return;
        answered += 1;
        if (picked.value === answer) {
          correct += 1;
          byLevel[level].right += 1;
        } else {
          var wrongOpt = picked.closest(".quiz__option");
          if (wrongOpt) wrongOpt.classList.add("is-wrong");
        }
      });

      var box = form.querySelector("[data-level-test-result]");
      if (!box) return;
      if (answered < questions.length) {
        box.hidden = false;
        var incompleteTitle = box.querySelector("[data-level-test-title]");
        var incompleteText = box.querySelector("[data-level-test-text]");
        var incompleteLink = box.querySelector("[data-level-test-link]");
        if (incompleteTitle) incompleteTitle.textContent = "";
        if (incompleteText) incompleteText.textContent = form.getAttribute("data-empty-text");
        if (incompleteLink) incompleteLink.parentElement.hidden = true;
        return;
      }
      box.hidden = false;
      var title = box.querySelector("[data-level-test-title]");
      var text = box.querySelector("[data-level-test-text]");
      var link = box.querySelector("[data-level-test-link]");
      var target = "L0";
      var highest = 0;
      Object.keys(byLevel).forEach(function (key) {
        var item = byLevel[key];
        if (item.right !== item.asked) return;
        var level = parseInt(key, 10);
        if (level > highest) highest = level;
      });
      if (highest >= 5) target = "L5";
      else if (highest >= 4) target = "L4";
      else if (highest >= 3) target = "L3";
      else if (highest >= 2) target = "L2";
      else if (highest >= 1) target = "L1";
      if (title) title.textContent = form.getAttribute("data-result-template") + " " + target;
      if (text) {
        text.textContent = (form.getAttribute("data-score-template") || "%d / %d")
          .replace("%d", correct)
          .replace("%d", questions.length);
      }
      if (link) {
        link.parentElement.hidden = false;
        var base = form.getAttribute("data-lessons-base") || "/lessons/";
        link.setAttribute("href", base + target.toLowerCase() + "/");
        link.textContent = form.getAttribute("data-go-text");
      }
    });
  }

  function boot() {
    initReadingProgress();
    initExplainToggles();
    initQuiz();
    initPlayground();
    initFlashcards();
    initGlossaryFilter();
    initAnchorScroll();
    initLevelTest();
    if (reduceMotion) {
      document.documentElement.classList.add("reduce-motion");
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
