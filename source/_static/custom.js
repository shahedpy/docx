(function () {
  "use strict";

  function setMainLandmark() {
    var main = document.querySelector('[role="main"]');
    if (main && !main.id) {
      main.id = "main-content";
    }
  }

  function enhanceNavigation() {
    document.querySelectorAll(".toctree-expand").forEach(function (button, index) {
      var item = button.closest("li");
      var link = item && item.querySelector(":scope > a");
      if (!link) {
        return;
      }

      var label = link.textContent.replace(/^[^\p{L}\p{N}]*/u, "").trim();
      var expanded = item.classList.contains("current") ||
        Boolean(item.querySelector(":scope > ul.current"));
      var navId = "nav-" + index + "-" + label.toLowerCase().replace(/[^a-z0-9]+/g, "-");
      button.setAttribute("aria-label", (expanded ? "Collapse " : "Expand ") + label);
      button.setAttribute("aria-expanded", expanded ? "true" : "false");
      button.setAttribute("aria-controls", navId);

      var submenu = item.querySelector(":scope > ul");
      if (submenu && !submenu.id) {
        submenu.id = navId;
      }

      button.addEventListener("click", function () {
        window.setTimeout(function () {
          var nowExpanded = item.classList.contains("current") ||
            Boolean(item.querySelector(":scope > ul.current"));
          button.setAttribute("aria-expanded", nowExpanded ? "true" : "false");
          button.setAttribute("aria-label", (nowExpanded ? "Collapse " : "Expand ") + label);
        }, 0);
      });
    });

    var current = document.querySelector(".wy-menu-vertical li.current > a");
    if (current) {
      current.setAttribute("aria-current", "page");
    }

    var mobileToggle = document.querySelector(".mobile-nav-toggle");
    if (mobileToggle) {
      mobileToggle.addEventListener("click", function () {
        window.setTimeout(function () {
          var side = document.querySelector(".wy-nav-side");
          var open = side && side.classList.contains("shift");
          mobileToggle.setAttribute("aria-expanded", open ? "true" : "false");
          mobileToggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
        }, 0);
      });
    }
  }

  function addCopyButtons() {
    document.querySelectorAll("div.highlight pre").forEach(function (pre) {
      var wrapper = pre.closest(".highlight");
      if (!wrapper || wrapper.querySelector(".copy-button")) {
        return;
      }

      var button = document.createElement("button");
      button.type = "button";
      button.className = "copy-button";
      button.textContent = "Copy";
      button.setAttribute("aria-label", "Copy code example");
      button.addEventListener("click", function () {
        var text = pre.textContent.replace(/\n$/, "");
        navigator.clipboard.writeText(text).then(function () {
          button.textContent = "Copied";
          window.setTimeout(function () { button.textContent = "Copy"; }, 1400);
        }).catch(function () {
          button.textContent = "Copy failed";
          window.setTimeout(function () { button.textContent = "Copy"; }, 1800);
        });
      });
      wrapper.appendChild(button);
    });
  }

  function normalizeSearchQueries() {
    var form = document.getElementById("rtd-search-form");
    var input = form && form.querySelector('input[name="q"]');
    if (!form || !input || form.dataset.normalized) {
      return;
    }

    input.placeholder = "Search guides, tools, commands, and errors";
    input.setAttribute("aria-label", input.placeholder);
    form.addEventListener("submit", function (event) {
      var query = input.value.trim();
      var normalized = query
        .replace(/\bfast\s+api\b/gi, "FastAPI")
        .replace(/\bpostgres\b/gi, "PostgreSQL")
        .replace(/\bjs\b/gi, "JavaScript");
      if (normalized !== query) {
        event.preventDefault();
        input.value = normalized;
        HTMLFormElement.prototype.submit.call(form);
      }
    });
    form.dataset.normalized = "true";
  }

  function humanizePath(href) {
    var path = href.split("#")[0].replace(/^\.\.\//, "");
    path = path.replace(/\/index\.html$/, "").replace(/\.html$/, "");
    return path.split("/").filter(Boolean).map(function (part) {
      return part.replace(/[-_]/g, " ").replace(/\b\w/g, function (letter) {
        return letter.toUpperCase();
      });
    }).join(" / ") || "Documentation home";
  }

  function enhanceSearchResults() {
    var results = document.getElementById("search-results");
    if (!results || results.dataset.enhanced) {
      return;
    }

    var query = new URLSearchParams(window.location.search).get("q") || "";
    var list = results.querySelector("ul");
    if (!list) {
      var main = document.querySelector('[role="main"]');
      var empty = main && Array.from(main.querySelectorAll("p")).find(function (paragraph) {
        return /search did not match/i.test(paragraph.textContent);
      });
      if (empty) {
        empty.textContent = "No results for \"" + query +
          "\". Try a shorter phrase, a tool name, or a command or error message.";
        var suggestions = document.createElement("p");
        suggestions.className = "search-suggestions";
        suggestions.innerHTML = "Try: <a href=\"search.html?q=FastAPI\">FastAPI</a> · " +
          "<a href=\"search.html?q=authentication\">authentication</a> · " +
          "<a href=\"search.html?q=PostgreSQL\">PostgreSQL</a> · " +
          "<a href=\"search.html?q=HTTP\">HTTP</a>";
        empty.insertAdjacentElement("afterend", suggestions);
        results.dataset.enhanced = "true";
      }
      return;
    }

    var seen = new Set();
    list.querySelectorAll(":scope > li").forEach(function (item) {
      var link = item.querySelector("a");
      if (!link) {
        return;
      }
      var href = link.getAttribute("href") || "";
      var key = link.textContent.trim().toLowerCase() + "|" + href.split("#")[0];
      if (seen.has(key)) {
        item.remove();
        return;
      }
      seen.add(key);
      var path = document.createElement("small");
      path.className = "search-path";
      path.textContent = humanizePath(href);
      link.insertAdjacentElement("afterend", path);
    });
    results.dataset.enhanced = "true";
  }

  function markExternalLinks() {
    document.querySelectorAll('a[href^="http"]').forEach(function (link) {
      if (link.hostname !== window.location.hostname) {
        link.classList.add("external-link");
        if (!link.getAttribute("aria-label")) {
          link.setAttribute("aria-label", link.textContent.trim() + " (opens external site)");
        }
      }
    });
  }

  function initialize() {
    setMainLandmark();
    enhanceNavigation();
    addCopyButtons();
    normalizeSearchQueries();
    markExternalLinks();
    enhanceSearchResults();

    var results = document.getElementById("search-results");
    if (results) {
      new MutationObserver(enhanceSearchResults).observe(results, { childList: true, subtree: true });
    }
  }

  document.addEventListener("DOMContentLoaded", initialize);
}());
