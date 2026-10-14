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

  function apply() {
    var effective = choice === "system" ? (system.matches ? "dark" : "light") : choice;
    document.documentElement.dataset.theme = effective;
    document.documentElement.style.colorScheme = effective;
    document.querySelectorAll("[data-theme-choice]").forEach(function (control) {
      control.value = choice;
    });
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

  window.docxTheme = { apply: apply, setChoice: setChoice };
  apply();
}());
