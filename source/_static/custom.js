(function () {
  "use strict";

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
    var mobileClose = document.querySelector(".mobile-nav-close");
    var content = document.querySelector(".wy-nav-content-wrap");
    if (mobileToggle && mobileClose && side && content) {
      side.id = side.id || "site-navigation";
      mobileToggle.setAttribute("aria-controls", side.id);
      function syncMobileNavigation() {
        var open = side.classList.contains("shift");
        var wasOpen = mobileToggle.getAttribute("aria-expanded") === "true";
        content.inert = open;
        mobileToggle.setAttribute("aria-expanded", open ? "true" : "false");
        mobileToggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
        if (open && !wasOpen) {
          mobileClose.focus();
        } else if (!open && wasOpen) {
          mobileToggle.focus();
        }
      }
      document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && side.classList.contains("shift")) {
          event.preventDefault();
          mobileClose.click();
        }
      });
      window.matchMedia("(max-width: 768px)").addEventListener("change", function (event) {
        if (!event.matches && side.classList.contains("shift")) {
          mobileClose.click();
        }
      });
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
    document.querySelectorAll("[data-doc-search]").forEach(function (form) {
      var input = form.elements.q;
      form.addEventListener("submit", function () {
        input.value = input.value.trim()
          .replace(/\bfast\s+api\b/gi, "FastAPI")
          .replace(/\bpostgres\b/gi, "PostgreSQL")
          .replace(/\bjs\b/gi, "JavaScript");
      });
    });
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
      var main = document.getElementById("main-content");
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

  // SVG families use different names for the same neutral parts of a diagram.
  var infographicPalette = {
    canvas: ["--diagram-bg", "--diagram-bg-start", "--bg", "--bg-color", "--background", "--canvas", "--paper", "--cache-bg"],
    panel: ["--diagram-surface", "--surface", "--panel", "--card-bg", "--cache-surface"],
    "panel-muted": ["--card-header"],
    heading: ["--diagram-title", "--text-primary"],
    ink: ["--diagram-text", "--ink", "--text", "--text-secondary", "--cache-text"],
    muted: ["--diagram-text-muted", "--diagram-muted", "--muted", "--text-muted", "--cache-muted"],
    border: ["--diagram-border", "--border", "--border-color", "--cache-border"],
    "border-subtle": ["--diagram-border-subtle"],
    arrow: ["--diagram-arrow-muted"]
  };

  function applyInfographicPalette(rule) {
    var style = rule.style;

    function useSiteColor(property, role) {
      var color = style.getPropertyValue(property).trim();
      // Retain aliases, gradient references and transparent fills.
      if (/^(?:#[\da-f]{3,8}|rgba?\([^()]+\))$/i.test(color)) {
        style.setProperty(property, "var(--infographic-" + role + ", " + color + ")", style.getPropertyPriority(property));
      }
    }

    Object.entries(infographicPalette).forEach(function (entry) {
      var role = entry[0];
      entry[1].forEach(function (property) {
        // The FastAPI request diagrams use --surface for the outer canvas.
        var resolvedRole = property === "--surface" && style.getPropertyValue("--panel")
          ? "canvas" : role;
        useSiteColor(property, resolvedRole);
      });
    });

    // Some SVGs also use these surface tokens for colored status panels.
    ["--diagram-surface-subtle", "--diagram-surface-strong"].forEach(function (property) {
      var color = style.getPropertyValue(property).trim();
      if (/^#(?:f8fafc|f1f5f9|0f172a|152238|152232|162235|172437|21262d|334155)$/i.test(color)) {
        useSiteColor(property, "panel-muted");
      }
    });

    // Older SVGs paint their outer rectangle directly with a CSS class.
    if (/^\.(?:bg|canvas|page)$/.test(rule.selectorText)) {
      useSiteColor("fill", "canvas");
      useSiteColor("stroke", "border");
    }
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
          var scopeId = prefix + "root";
          var idMap = Object.create(null);
          svg.querySelectorAll("[id]").forEach(function (el) {
            var oldId = el.id;
            var newId = prefix + "id-" + oldId;
            idMap[oldId] = newId;
            el.id = newId;
          });
          if (svg.id) {
            idMap[svg.id] = scopeId;
          }
          svg.id = scopeId;
          svg.setAttribute("data-diagram-id", prefix);

          function rewriteUrls(value) {
            return value.replace(/url\(\s*(['"]?)#([^)'"\s]+)\1\s*\)/g, function (_, quote, id) {
              return "url(" + quote + "#" + (idMap[id] || id) + quote + ")";
            });
          }

          [svg].concat(Array.from(svg.querySelectorAll("*"))).forEach(function (el) {
            Array.from(el.attributes).forEach(function (attr) {
              var name = attr.localName;
              var value = attr.value;
              if (name === "href" && value.startsWith("#") && idMap[value.slice(1)]) {
                value = "#" + idMap[value.slice(1)];
              } else if (name === "aria-labelledby" || name === "aria-describedby") {
                value = value.split(/\s+/).map(function (id) {
                  return idMap[id] || id;
                }).join(" ");
              } else if (name === "begin" || name === "end") {
                // SMIL timing can reference an element ID, e.g. packet.end+0.2s.
                value = value.replace(/(^|;)(\s*)([\w:-]+)(?=\.[a-z])/gi, function (_, sep, space, id) {
                  return sep + space + (idMap[id] || id);
                });
              }
              var updated = rewriteUrls(value);
              if (updated !== attr.value) {
                attr.value = updated;
              }
            });
          });

          function visitStyleRules(rules, visit) {
            Array.from(rules).forEach(function (rule) {
              visit(rule);
              if (rule.cssRules && rule.type !== CSSRule.KEYFRAMES_RULE) {
                visitStyleRules(rule.cssRules, visit);
              }
            });
          }

          // Scope SVG styles so two diagrams can reuse class and animation names.
          svg.querySelectorAll("style").forEach(function (styleEl) {
            if (!styleEl.textContent) {
              return;
            }
            var css = rewriteUrls(styleEl.textContent);
            var scopeSelector = "svg#" + scopeId;

            css = css.replace(/[^{};]*\[data-theme=["']([^"']+)["']\][^{};]*\{/g, function (_, theme) {
              return scopeSelector + '[data-theme="' + theme + '"] {';
            });
            css = css.replace(/:root\b/g, scopeSelector);

            var sheet = new CSSStyleSheet();
            sheet.replaceSync(css);
            var keyframes = new Map();
            visitStyleRules(sheet.cssRules, function (rule) {
              if (rule.type === CSSRule.KEYFRAMES_RULE) {
                var name = rule.name;
                rule.name = prefix + name;
                keyframes.set(name, rule.name);
              }
              if (rule.type === CSSRule.STYLE_RULE) {
                applyInfographicPalette(rule);
              }
            });

            function serializeScopedRules(rules, scope) {
              return Array.from(rules, function (rule) {
                if (rule.type === CSSRule.STYLE_RULE) {
                  var selector = rule.selectorText.replace(/#([\w-]+)/g, function (match, id) {
                    return idMap[id] ? "#" + CSS.escape(idMap[id]) : match;
                  });
                  rule.selectorText = ":is(" + selector + "):where(" + scope + ", " + scope + " *)";
                  var names = rule.style.getPropertyValue("animation-name");
                  if (names) {
                    var scopedNames = names.split(",").map(function (name) {
                      return keyframes.get(name.trim()) || name.trim();
                    }).join(", ");
                    rule.style.setProperty("animation-name", scopedNames, rule.style.getPropertyPriority("animation-name"));
                  }
                  return rule.cssText;
                }
                if (rule.type === CSSRule.MEDIA_RULE) {
                  // Embedded diagrams follow the site toggle. Their standalone
                  // SVGs still follow the operating system's color scheme.
                  var theme = rule.conditionText.match(/^\(prefers-color-scheme:\s*(dark|light)\)$/);
                  if (theme) {
                    return serializeScopedRules(rule.cssRules, scope + '[data-theme="' + theme[1] + '"]');
                  }
                  return "@media " + rule.conditionText + " {\n" + serializeScopedRules(rule.cssRules, scope) + "\n}";
                }
                return rule.cssText;
              }).join("\n");
            }

            styleEl.textContent = serializeScopedRules(sheet.cssRules, scopeSelector);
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

    function fetchJSON(url) {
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
          if (!response.ok && response.status !== 404) {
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

    // Match the tracker's canonical path, including directory index pages.
    // This also works when the asynchronous tracker has been blocked.
    var canonical = document.querySelector('link[rel="canonical"]');
    var pageUrl = new URL(canonical ? canonical.href : window.location.href,
                          window.location.href);
    var path = pageUrl.pathname + pageUrl.search;
    var url = new URL("counter/" + encodeURIComponent(path) + ".json",
                      tracker.getAttribute("data-goatcounter"));

    fetchJSON(url.href)
      .then(function (data) {
        if (!data || !validCount(data.count)) {
          throw new Error("Invalid page visit count");
        }
        value.textContent = data.count;
      })
      .catch(function () {
        value.textContent = "Unavailable.";
        // Request failures can also come from privacy settings or connectivity;
        // avoid claiming that an ad blocker has definitely been detected.
        counter.querySelector("[data-page-visits-help]").hidden = false;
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
