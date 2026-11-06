/* Runs in the head so the effective palette is set before the body is painted. */
(function () {
  "use strict";

  var key = "docx-theme";
  var system = window.matchMedia("(prefers-color-scheme: dark)");
  var choice = "system";

  try {
    var saved = window.localStorage.getItem(key);
    if (saved === "light" || saved === "dark" || saved === "system") {
      choice = saved;
    }
  } catch (error) {
    /* Storage may be unavailable in private browsing or restricted contexts. */
  }

  function getEffective() {
    return choice === "system" ? (system.matches ? "dark" : "light") : choice;
  }

  function updateControls(effective) {
    var nextTheme = effective === "dark" ? "light" : "dark";
    var label = "Switch to " + nextTheme + " theme";
    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
      btn.setAttribute("aria-label", label);
      btn.setAttribute("title", label);
      btn.setAttribute("data-theme-current", effective);
    });
    document.querySelectorAll("[data-theme-choice]").forEach(function (control) {
      control.value = choice;
    });
  }

  function apply() {
    var effective = getEffective();
    document.documentElement.dataset.theme = effective;
    document.documentElement.style.colorScheme = effective;
    if (document.body) {
      updateControls(effective);
      document.querySelectorAll("svg.inlined-svg").forEach(function (svg) {
        svg.dataset.theme = effective;
      });
    }
  }

  function setChoice(value) {
    if (value !== "system" && value !== "light" && value !== "dark") {
      return;
    }
    choice = value;
    try {
      window.localStorage.setItem(key, value);
    } catch (error) {
      /* The selection still works for the current page. */
    }
    apply();
  }

  function toggle() {
    var effective = getEffective();
    var nextTheme = effective === "dark" ? "light" : "dark";
    setChoice(nextTheme);
  }

  if (system.addEventListener) {
    system.addEventListener("change", apply);
  } else if (system.addListener) {
    system.addListener(apply);
  }

  window.addEventListener("storage", function (event) {
    if (event.key === key) {
      choice = event.newValue === "light" || event.newValue === "dark"
        ? event.newValue : "system";
      apply();
    }
  });

  window.docxTheme = {
    apply: apply,
    setChoice: setChoice,
    toggle: toggle,
    getChoice: function () { return choice; },
    getEffective: getEffective
  };
  apply();
}());
