/* Ask the Book — instant local search + "Ask your AI" prefill buttons.
   No external libraries. Reads /search-index.json. */
(function () {
  "use strict";

  var engineURL = new URL("hybrid.js", document.currentScript.src).href;
  var SITE = "https://clarkhuang.github.io";
  var LLMS = SITE + "/llms-full.txt";
  var LLMS_SHORT = SITE + "/llms.txt";
  var GITMCP = "https://gitmcp.io/clarkhuang/clarkhuang.github.io";

  var PROVIDERS = [
    { id: "chatgpt", label: "ChatGPT", url: "https://chatgpt.com/?q=" },
    { id: "claude", label: "Claude", url: "https://claude.ai/new?q=" },
    { id: "grok", label: "Grok", url: "https://grok.com/?q=" },
    { id: "perplexity", label: "Perplexity", url: "https://www.perplexity.ai/search?q=" }
  ];

  var index = null;
  var indexError = null;
  var loadPromise = null;

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  function snippet(text, terms, width) {
    width = width || 180;
    var hay = text || "";
    var low = hay.toLowerCase();
    var at = -1;
    for (var i = 0; i < terms.length; i++) {
      at = low.indexOf(terms[i]);
      if (at !== -1) break;
    }
    if (at < 0) at = 0;
    var start = Math.max(0, at - 40);
    var end = Math.min(hay.length, start + width);
    /* Begin and end on whole words. */
    while (start > 0 && start < at && /\S/.test(hay.charAt(start - 1))) start++;
    while (end < hay.length && end > at && /\S/.test(hay.charAt(end))) end--;
    var out = hay.slice(start, end).trim();
    if (start > 0) out = "…" + out;
    if (end < hay.length) out += "…";
    return out;
  }

  function buildPrompt(question) {
    var q = (question || "").trim() || "(the reader will type their question here)";
    return [
      "You are helping a reader of Clark Huang's site (" + SITE + "/).",
      "",
      "Question: " + q,
      "",
      "Instructions:",
      "1. Read " + LLMS + " (or " + LLMS_SHORT + " if that is too long). If you can connect tools, use the read-only GitMCP endpoint at " + GITMCP + ".",
      "2. Answer only from this site. If the answer is not on the site, say so. Do not invent stories, quotes, numbers, or biography.",
      "3. Cite full URLs from " + SITE + "/ (prefer the index.md twins).",
      "4. If the question is about the OpenBook Silicon Valley C Players or its narrator, answer in the tone of Charlie Hack, the book's fictional narrator. The story chapters are an embellished fictional dramatization; the how-to-work-with-AI half is nonfiction. Do not treat story events as facts about real people.",
      "5. For lesson questions, stay practical and cite the lesson rule."
    ].join("\n");
  }

  var api, state = "idle";
  function loadIndex() {
    if (!loadPromise) loadPromise = import(engineURL).then(function (module) {
      api = module;
      return api.load();
    }).then(function (engine) {
      index = engine;
    }).catch(function (error) {
      indexError = error;
      throw error;
    });
    return loadPromise;
  }

  function startVectors() {
    if (state !== "idle") return;
    state = "loading";
    api.enableVectors().then(function () { state = "ready"; }, function () { state = "offline"; })
      .then(function () {
        $$("[data-ask-ready]").forEach(function (box) { renderResults(box,currentQuestion(box)); });
      });
  }

  function renderResults(box, query) {
    var list = $("[data-ask-results]", box);
    var status = $("[data-ask-status]", box);
    if (!list) return;
    var focused = list.contains(document.activeElement) ? document.activeElement.href : null;
    list.innerHTML = "";
    var jumps = $$("[data-ask-jump]", box);
    jumps.forEach(function (button) { button.hidden = !index || !(query || "").trim(); });
    var q = (query || "").trim();
    if (!q) {
      if (status) status.textContent = index || (!loadPromise && !indexError)
        ? "Type a few words. Results stay on this page and link back to the source."
        : (indexError ? "Could not load the search index. Use “Ask your AI” or copy the prompt instead." : "Loading the search index…");
      return;
    }
    if (!index) {
      if (status) status.textContent = indexError
        ? "Could not load the search index. Use “Ask your AI” or copy the prompt instead."
        : "Loading the search index…";
      return;
    }
    var chooser = $("[data-search-mode]",box);
    var mode = chooser ? chooser.value : "hybrid";
    if (mode !== "keyword") startVectors();
    var active = state === "ready" ? mode : "keyword";
    var hits = index.search(q,active,chooser ? "software-engineering-201/hybrid-search/index.md" : null);
    /* One page can live at two addresses (the Change Log opens on its daily view). List it once. */
    var listed = {};
    hits = hits.filter(function (hit) {
      var same = hit.entry.title + "\n" + (hit.entry.summary || hit.entry.rule || hit.entry.text || "");
      if (listed[same]) return false;
      listed[same] = true;
      return true;
    });
    var total = hits.length;
    jumps.forEach(function (button) { button.hidden = !total; });
    if (chooser) hits = hits.slice(0,12);
    else if (!box.hasAttribute("data-ask-book-page")) hits = hits.slice(0,5);
    var label = mode === "keyword" ? "Keyword" : state === "loading" ? "Keyword · loading vectors" :
      state === "offline" ? "Keyword · vectors unavailable" : mode === "vector" ? "Vector" : "Hybrid";
    if (status) {
      status.textContent = label + " · " + (hits.length
        ? (hits.length < total ? hits.length + " of " : "") + total + (total === 1 ? " result" : " results") + " on this site."
        : (q.length < 3 ? "No matches yet. Type a few more letters."
          : "No matches. Try a lesson name, a topic or a shorter phrase."));
    }
    var terms = api.terms(q);
    hits.forEach(function (hit) {
      var e = hit.entry;
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = e.url || e.markdown_url || "#";
      var meta = document.createElement("span");
      meta.className = "ask-meta";
      meta.textContent = [e.type, e.series].filter(Boolean).join(" · ");
      var title = document.createElement("span");
      if (chooser) meta.textContent += (active === "vector" ? "" : " · Keyword " + hit.keyword.toFixed(1)) +
        (active === "keyword" ? "" : " · Cosine " + (hit.vector ? hit.vector.toFixed(2) : "—")) +
        " · Rank score " + hit.score.toFixed(3);
      title.className = "ask-title";
      title.textContent = e.title || "Untitled";
      var snip = document.createElement("span");
      snip.className = "ask-snippet";
      snip.textContent = snippet(e.summary || e.rule || e.text || "", terms);
      a.appendChild(meta);
      a.appendChild(title);
      if (snip.textContent) a.appendChild(snip);
      li.appendChild(a);
      list.appendChild(li);
    });
    // The deferred model can reorder or replace keyboard-focused matches.
    if (focused) {
      var match = $$("a", list).find(function (a) { return a.href === focused; });
      (match || $("[data-ask-q]", box)).focus();
    }
  }

  function currentQuestion(box) {
    var field = $("[data-ask-q]", box);
    return field ? field.value : "";
  }

  function refreshPrompt(box) {
    var pre = $("[data-ask-prompt]", box);
    if (pre) pre.textContent = buildPrompt(currentQuestion(box));
    var q = currentQuestion(box).trim();
    var hint = $("[data-ask-hint]", box);
    if (hint) hint.hidden = !!q;
    $$("[data-ask-provider]", box).forEach(function (a) {
      var provider = PROVIDERS.filter(function (p) { return p.id === a.getAttribute("data-ask-provider"); })[0];
      if (!provider) return;
      if (!q) {
        a.setAttribute("aria-disabled", "true");
        a.setAttribute("tabindex", "-1");
        a.href = provider.url;
      } else {
        a.removeAttribute("aria-disabled");
        a.removeAttribute("tabindex");
        a.href = provider.url + encodeURIComponent(buildPrompt(q));
      }
    });
  }

  function enhance(box) {
    if (!box || box.getAttribute("data-ask-ready")) return;
    box.setAttribute("data-ask-ready", "true");

    var list = $("[data-ask-results]", box);
    var sharing = $("#ask-sharing", box);
    if (box.hasAttribute("data-ask-book-page") && list && sharing) {
      // Keep the query fragment intact and let readers review sharing before choosing a service.
      sharing.tabIndex = -1;
      function jump(label, target) {
        var button = document.createElement("button");
        button.type = "button";
        button.className = "btn ghost";
        button.hidden = true;
        button.setAttribute("data-ask-jump", "");
        button.textContent = label;
        button.addEventListener("click", function () { target()?.focus(); });
        return button;
      }
      list.before(jump("Skip to AI options", function () { return sharing; }));
      list.after(jump("Back to first result", function () { return $("a", list); }));
    }

    /* The service buttons stay off until there is a question. Say so, so they do not look broken. */
    var aiRow = $(".ask-ai-row", box);
    if (aiRow && !$("[data-ask-hint]", box)) {
      var aiHint = document.createElement("p");
      aiHint.className = "ask-book-note";
      aiHint.setAttribute("data-ask-hint", "");
      aiHint.textContent = "Type a question above to turn these buttons on.";
      aiRow.before(aiHint);
    }

    var q = $("[data-ask-q]", box);
    if (q) {
      var chooser = $("[data-search-mode]",box);
      if (chooser) chooser.addEventListener("change", function () { renderResults(box,q.value); });
      $$("[data-example]",box).forEach(function (button) {
        button.addEventListener("click",function () {
          q.value = button.textContent;
          q.dispatchEvent(new Event("input"));
          q.focus();
        });
      });
      q.form?.addEventListener("submit",function (event) {
        event.preventDefault();
        renderResults(box,q.value);
      });
      var t = null;
      var addressTimer = null;
      q.addEventListener("input", function () {
        refreshPrompt(box);
        window.clearTimeout(t);
        t = window.setTimeout(function () { renderResults(box, q.value); }, 60);
        /* On the full page, keep the address in step with the question so the search can be bookmarked or shared. */
        if (!box.hasAttribute("data-ask-book-page") || !window.history || !history.replaceState) return;
        window.clearTimeout(addressTimer);
        addressTimer = window.setTimeout(function () {
          var asked = q.value.trim();
          var kept = new URLSearchParams(location.search);
          kept.delete("q");
          kept = kept.toString();
          history.replaceState(null, "", location.pathname + (kept ? "?" + kept : "") + (asked ? "#q=" + encodeURIComponent(asked) : ""));
        }, 500);
      });
      q.addEventListener("search", function () { renderResults(box, q.value); });
    }

    $$("[data-copy]", box).forEach(function (b) {
      /* site.js also wires [data-copy]; this is a fallback if the box was injected later. */
      b.hidden = false;
    });

    var copyBtn = $("[data-ask-copy]", box);
    if (copyBtn && navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {
      copyBtn.hidden = false;
      copyBtn.addEventListener("click", function () {
        var text = buildPrompt(currentQuestion(box));
        navigator.clipboard.writeText(text).then(function () {
          var status = $("[data-ask-copy-status]", box) || $("[data-status]", box);
          if (status) {
            status.textContent = "";
            setTimeout(function () { status.textContent = "Prompt copied."; }, 30);
          }
        }, function () {
          var status = $("[data-ask-copy-status]", box) || $("[data-status]", box);
          if (status) status.textContent = "Copy failed. Select the prompt and copy it instead.";
        });
      });
    }

    refreshPrompt(box);
    renderResults(box, q ? q.value : "");
    function warm() {
      loadIndex().then(function () {
        renderResults(box, q ? q.value : "");
      }, function () {
        renderResults(box, q ? q.value : "");
      });
    }
    // The search page and the ranking lab load the index at once. The compact box on
    // other pages waits until a reader reaches its field, so a visit that never
    // searches does not download the index.
    if (box.hasAttribute("data-ask-book-page") || !q) {
      warm();
    } else {
      box.addEventListener("focusin", warm, {once: true});
      q.addEventListener("input", warm, {once: true});
    }
  }

  function widgetHTML(compact) {
    var buttons = PROVIDERS.map(function (p) {
      return '<a class="btn ghost" aria-describedby="ask-sharing" data-ask-provider="' + p.id + '" href="' + p.url + '" rel="noopener noreferrer">' + p.label + "</a>";
    }).join("");
    return (
      (compact
        ? '<h2>Search this site</h2><p class="ask-book-lede">Search this site instantly, or send your question to your own AI with a prompt that points at the public text and citations.</p>'
        : "") +
      '<form class="ask-book-form" action="/ask/" method="get" role="search">' +
        '<label for="ask-book-q">Your question</label>' +
        '<input type="search" id="ask-book-q" name="q" data-ask-q placeholder="Try “How do I run AI offline?”" autocomplete="off" enterkeyhint="search">' +
      "</form>" +
      '<p class="ask-book-status" data-ask-status role="status">Loading the search index…</p>' +
      '<ul class="ask-book-results" data-ask-results></ul>' +
      '<p class="label">Ask your AI</p>' +
      '<p class="ask-book-note" id="ask-sharing">Choosing a service shares your question and the prompt with it. The service may run the prompt immediately. To edit it first, copy the prompt and paste it into your AI tool.</p>' +
      '<div class="ask-ai-row">' + buttons + "</div>" +
      '<div class="ai-prompt" data-status-scope>' +
        '<pre class="ask-prompt-preview" data-ask-prompt tabindex="0"></pre>' +
        '<p class="tools"><button type="button" class="btn ghost" data-ask-copy hidden>Copy prompt</button> ' +
        '<span class="status" role="status" data-ask-copy-status></span></p>' +
      "</div>" +
      '<p class="ask-book-note"><a href="/ask/">Open the search page</a>.</p>'
    );
  }

  function mountCompact() {
    if ($("[data-ask-book]") || $("#ask-book")) return;
    var footer = $("footer.site-footer");
    var mount = $("[data-ask-book-mount]");
    var box = document.createElement("section");
    box.className = "ask-book ask-book-compact";
    box.setAttribute("data-ask-book", "compact");
    box.setAttribute("aria-labelledby", "ask-book-heading-inject");
    box.innerHTML = widgetHTML(true).replace("<h2>Search this site</h2>", '<h2 id="ask-book-heading-inject">Search this site</h2>');
    if (mount) {
      mount.appendChild(box);
    } else if (footer && footer.parentNode) {
      /* Place just above the site footer, inside main if we can. */
      var main = $("main .wrap") || $("main");
      if (main) main.appendChild(box);
      else footer.parentNode.insertBefore(box, footer);
    } else {
      return;
    }
    enhance(box);
  }

  function init() {
    var pages = $$("[data-ask-book], #ask-book");
    if (pages.length) {
      pages.forEach(enhance);
      /* Prefill from ?q= on the full page. */
      var params = new URLSearchParams(location.search);
      var q = new URLSearchParams(location.hash.slice(1)).get("q") || params.get("q");
      if (q) {
        pages.forEach(function (box) {
          var field = $("[data-ask-q]", box);
          if (field && !field.value) {
            field.value = q;
            refreshPrompt(box);
            loadIndex().then(function () { renderResults(box, field.value); }, function () { renderResults(box, field.value); });
          }
        });
      }
    } else {
      mountCompact();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
