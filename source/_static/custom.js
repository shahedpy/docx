(function () {
  "use strict";

  function setMainLandmark() {
    var main = document.querySelector('[role="main"]');
    if (main && !main.id) {
      main.id = "main-content";
    }
  }

  function enhanceNavigation() {
    document.querySelectorAll(".wy-menu-vertical a").forEach(function (link) {
      if (link.querySelector(".toctree-text")) {
        return;
      }
      var childNodes = Array.from(link.childNodes);
      var textNodes = childNodes.filter(function (node) {
        return node.nodeType === Node.TEXT_NODE && node.textContent.trim().length > 0;
      });
      if (textNodes.length > 0) {
        var span = document.createElement("span");
        span.className = "toctree-text";
        textNodes.forEach(function (node) {
          span.appendChild(node);
        });
        link.appendChild(span);
      }
    });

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

    var current = document.querySelector(".wy-menu-vertical a.current") ||
      Array.from(document.querySelectorAll(".wy-menu-vertical a[href]")).find(function (link) {
        var url = new URL(link.href, window.location.href);
        return url.pathname === window.location.pathname && !url.hash;
      });
    if (current) {
      current.setAttribute("aria-current", "page");
    }

    var mobileToggle = document.querySelector(".mobile-nav-toggle");
    var side = document.querySelector(".wy-nav-side");
    if (mobileToggle && side) {
      side.id = side.id || "site-navigation";
      mobileToggle.setAttribute("aria-controls", side.id);
      function syncMobileNavigation() {
        var open = side.classList.contains("shift");
        mobileToggle.setAttribute("aria-expanded", open ? "true" : "false");
        mobileToggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
      }
      new MutationObserver(syncMobileNavigation).observe(side, { attributes: true, attributeFilter: ["class"] });
      syncMobileNavigation();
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
      button.setAttribute("aria-live", "polite");
      wrapper.classList.add("has-copy-button");
      button.addEventListener("click", async function () {
        var text = pre.textContent.replace(/\n$/, "");
        try {
          if (!navigator.clipboard) {
            throw new Error("Clipboard unavailable");
          }
          await navigator.clipboard.writeText(text);
          button.textContent = "Copied";
          window.setTimeout(function () { button.textContent = "Copy"; }, 1400);
        } catch (error) {
          button.textContent = "Copy failed";
          window.setTimeout(function () { button.textContent = "Copy"; }, 1800);
        }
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
    if (!results) {
      return;
    }

    var query = new URLSearchParams(window.location.search).get("q") || "";
    var list = results.querySelector("ul");
    var items = list && list.querySelectorAll(":scope > li");
    if (!list || !items.length) {
      var main = document.querySelector('[role="main"]');
      var empty = main && Array.from(main.querySelectorAll("p")).find(function (paragraph) {
        return /search did not match/i.test(paragraph.textContent);
      });
      if (empty && !main.querySelector(".search-suggestions")) {
        empty.textContent = "No results for \"" + query +
          "\". Try a shorter phrase, a tool name, or a command or error message.";
        var suggestions = document.createElement("p");
        suggestions.className = "search-suggestions";
        suggestions.innerHTML = "Try: <a href=\"search.html?q=FastAPI\">FastAPI</a> · " +
          "<a href=\"search.html?q=authentication\">authentication</a> · " +
          "<a href=\"search.html?q=PostgreSQL\">PostgreSQL</a> · " +
          "<a href=\"search.html?q=HTTP\">HTTP</a>";
        empty.insertAdjacentElement("afterend", suggestions);
      }
      return;
    }

    var seen = new Set();
    items.forEach(function (item) {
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
      if (item.dataset.searchEnhanced) {
        return;
      }
      item.dataset.searchEnhanced = "true";
      var path = document.createElement("small");
      path.className = "search-path";
      path.textContent = humanizePath(href);
      link.insertAdjacentElement("afterend", path);
    });
  }

  function markExternalLinks() {
    document.querySelectorAll("a[href]").forEach(function (link) {
      var url;
      try {
        url = new URL(link.href, window.location.href);
      } catch (error) {
        return;
      }
      if (/^https?:$/.test(url.protocol) && url.hostname !== window.location.hostname) {
        link.classList.add("external-link");
        if (!link.getAttribute("aria-label")) {
          link.setAttribute("aria-label", link.textContent.trim() + " (opens external site)");
        }
      } else {
        link.classList.remove("external-link", "external");
        link.removeAttribute("target");
      }
    });
  }

  function addPageOutline() {
    var outline = document.querySelector(".page-outline");
    var list = outline && outline.querySelector("ol");
    var article = document.querySelector("#main-content [itemprop='articleBody']");
    if (!outline || !list || !article || article.querySelector(".contents")) {
      return;
    }

    var headings = Array.from(article.querySelectorAll("h2")).map(function (heading) {
      var section = heading.closest("section[id], .section[id]");
      return { heading: heading, id: heading.id || (section && section.id) };
    }).filter(function (entry) {
      return entry.id && entry.heading.textContent.trim().toLowerCase() !== "contents";
    });
    if (headings.length < 3) {
      return;
    }

    headings.forEach(function (entry) {
      var item = document.createElement("li");
      var link = document.createElement("a");
      var label = entry.heading.cloneNode(true);
      label.querySelectorAll(".headerlink").forEach(function (anchor) { anchor.remove(); });
      link.href = "#" + entry.id;
      link.textContent = label.textContent.trim();
      item.appendChild(link);
      list.appendChild(item);
    });
    outline.hidden = false;
  }

  function inlineInfographics() {
    var images = document.querySelectorAll(
      "a.topic-infographic > img, .document figure > a.topic-infographic > img, .document img.topic-infographic, .document figure img[src*='.svg']"
    );
    images.forEach(function (img, index) {
      var src = img.getAttribute("src");
      if (!src || src.indexOf(".svg") === -1) {
        return;
      }
      fetch(src)
        .then(function (response) {
          if (!response.ok) {
            throw new Error("Failed to load SVG: " + response.status);
          }
          return response.text();
        })
        .then(function (svgText) {
          var parser = new DOMParser();
          var doc = parser.parseFromString(svgText, "image/svg+xml");
          var svg = doc.querySelector("svg");
          if (!svg) {
            return;
          }

          var prefix = "diag-" + index + "-";
          var idMap = {};
          svg.querySelectorAll("[id]").forEach(function (el) {
            var oldId = el.id;
            var newId = prefix + oldId;
            idMap[oldId] = newId;
            el.id = newId;
          });

          var scopeId = prefix + "root";
          svg.id = scopeId;
          svg.setAttribute("data-diagram-id", prefix);

          var labelledBy = svg.getAttribute("aria-labelledby");
          if (labelledBy) {
            var newLabelledBy = labelledBy.split(/\s+/).map(function (id) {
              return idMap[id] || id;
            }).join(" ");
            svg.setAttribute("aria-labelledby", newLabelledBy);
          }

          var attrs = ["fill", "stroke", "filter", "marker-end", "marker-start", "marker-mid", "clip-path"];
          svg.querySelectorAll("*").forEach(function (el) {
            attrs.forEach(function (attr) {
              var val = el.getAttribute(attr);
              if (val && val.indexOf("url(#") !== -1) {
                var updated = val.replace(/url\(#([^)]+)\)/g, function (_, id) {
                  return "url(#" + (idMap[id] || id) + ")";
                });
                el.setAttribute(attr, updated);
              }
            });
          });

          // Scope internal <style> blocks so animations, theme tokens, and keyframes do not leak globally
          svg.querySelectorAll("style").forEach(function (styleEl) {
            if (!styleEl.textContent) {
              return;
            }
            var css = styleEl.textContent;
            var keyframeMap = {};
            css = css.replace(/@keyframes\s+([a-zA-Z0-9_-]+)/g, function (_, name) {
              var newName = prefix + name;
              keyframeMap[name] = newName;
              return "@keyframes " + newName;
            });
            Object.keys(keyframeMap).forEach(function (name) {
              var re = new RegExp("\\b" + name + "\\b", "g");
              css = css.replace(re, keyframeMap[name]);
            });
            var scopeSelector = "svg#" + scopeId;

            // 1. Normalize existing selectors targeting [data-theme="..."]
            css = css.replace(/([^{};]*\[data-theme=["']([^"']+)["']\][^{};]*)\{/g, function (_, fullSelector, theme) {
              return '[data-theme="' + theme + '"] ' + scopeSelector + ', ' + scopeSelector + '[data-theme="' + theme + '"] {';
            });

            // 2. Ensure data-theme="dark" rule exists
            if (!/\[data-theme=["']dark["']\]/.test(css)) {
              var pcsMatch = css.match(/@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)[^{]*\{[^{}]*:root\s*\{([^}]+)\}/);
              if (pcsMatch) {
                var darkTokens = pcsMatch[1].trim();
                css += '\n[data-theme="dark"] ' + scopeSelector + ', ' + scopeSelector + '[data-theme="dark"] {\n' + darkTokens + '\n}\n';
              }
            }

            // 3. Ensure data-theme="light" rule exists
            if (!/\[data-theme=["']light["']\]/.test(css)) {
              var rootMatch = css.match(/(?:^|})\s*:root\s*\{([^}]+)\}/);
              if (rootMatch) {
                var lightTokens = rootMatch[1].trim();
                css += '\n[data-theme="light"] ' + scopeSelector + ', ' + scopeSelector + '[data-theme="light"] {\n' + lightTokens + '\n}\n';
              }
            }

            // 4. Scope base :root
            css = css.replace(/:root\s*\{/g, scopeSelector + " {");
            styleEl.textContent = css;
          });

          var existingClass = img.getAttribute("class") || "topic-infographic";
          if (!svg.getAttribute("class")) {
            svg.setAttribute("class", existingClass + " inlined-svg");
          } else {
            svg.setAttribute("class", svg.getAttribute("class") + " " + existingClass + " inlined-svg");
          }

          if (img.getAttribute("style")) {
            svg.setAttribute("style", img.getAttribute("style"));
          }
          if (img.getAttribute("alt") && !svg.getAttribute("aria-label") && !svg.querySelector("title")) {
            svg.setAttribute("aria-label", img.getAttribute("alt"));
          }

          svg.dataset.theme = document.documentElement.dataset.theme || "light";
          img.replaceWith(svg);
        })
        .catch(function () {
          /* Keep original img as fallback */
        });
    });
  }

  function loadPageVisits() {
    var counter = document.querySelector("[data-page-visits]");
    var tracker = document.querySelector("script[data-goatcounter]");
    if (!counter || !tracker) {
      return;
    }

    var value = counter.querySelector("[data-page-visits-count]");
    counter.hidden = false;

    function validCount(count) {
      return typeof count === "string" && /^\d+(?:[,\s]\d{3})*$/.test(count);
    }

    function fetchJSON(url, allowNotFound) {
      var timeout;
      var deadline = new Promise(function (resolve, reject) {
        timeout = window.setTimeout(function () {
          reject(new Error("Page visit count timed out"));
        }, 5000);
      });
      var request = Promise.resolve().then(function () {
        return fetch(url, { credentials: "omit" });
      })
        .then(function (response) {
          // GoatCounter also returns a zero-count JSON body for unseen paths.
          if (!response.ok && !(allowNotFound && response.status === 404)) {
            throw new Error("Page visit count unavailable");
          }
          return response.json();
        });
      return Promise.race([request, deadline]).then(function (data) {
        window.clearTimeout(timeout);
        return data;
      }, function (error) {
        window.clearTimeout(timeout);
        throw error;
      });
    }

    // Use the canonical URL for both sources, including directory index pages.
    // This also works when the asynchronous tracker has been blocked.
    var canonical = document.querySelector('link[rel="canonical"]');
    var pageUrl = new URL(canonical ? canonical.href : window.location.href,
                          window.location.href);
    var path = pageUrl.pathname + pageUrl.search;
    var url = new URL("counter/" + encodeURIComponent(path) + ".json",
                      tracker.getAttribute("data-goatcounter"));

    fetchJSON(url.href, true)
      .then(function (data) {
        if (!data || !validCount(data.count)) {
          throw new Error("Invalid page visit count");
        }
        value.textContent = data.count;
      })
      .catch(function () {
        // Read-only counts are published with the site. This does not proxy
        // tracking requests or bypass the visitor's tracking preferences.
        return fetchJSON(counter.getAttribute("data-page-visits-snapshot"), false)
          .then(function (snapshot) {
            var entry = snapshot && snapshot.counts && snapshot.counts[path];
            if (!entry || !validCount(entry.count)) {
              throw new Error("No saved page visit count");
            }
            value.textContent = entry.count + " (saved)";
            counter.title = "Last available count, updated " + entry.updated_at;
          });
      })
      .catch(function () {
        value.textContent = "Unavailable";
      });
  }

  function initialize() {
    document.querySelectorAll("[data-theme-toggle]").forEach(function (button) {
      button.addEventListener("click", function (event) {
        event.preventDefault();
        window.docxTheme.toggle();
      });
    });
    document.querySelectorAll("[data-theme-choice]").forEach(function (control) {
      control.addEventListener("change", function () {
        window.docxTheme.setChoice(control.value);
      });
    });
    window.docxTheme.apply();
    setMainLandmark();
    enhanceNavigation();
    inlineInfographics();
    addCopyButtons();
    normalizeSearchQueries();
    markExternalLinks();
    enhanceSearchResults();
    addPageOutline();
    loadPageVisits();

    var results = document.getElementById("search-results");
    if (results) {
      new MutationObserver(enhanceSearchResults).observe(results, { childList: true, subtree: true });
    }
  }

  document.addEventListener("DOMContentLoaded", initialize);
}());
