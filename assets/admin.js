// Owner-only reader statistics. The reader service decides who may read them; this page only
// shows what the service returns for the signed-in GitHub account and a 403 for everyone else.
(function () {
  "use strict";
  var out = document.getElementById("admin-output");
  var status = document.getElementById("admin-status");
  if (!out || !status || !window.fetch) return;
  var timer = null;
  var scriptSrc = document.currentScript ? document.currentScript.src : new URL("/assets/admin.js", location.href).href;

  function el(tag, text, className) {
    var node = document.createElement(tag);
    if (text !== undefined && text !== null) node.textContent = String(text);
    if (className) node.className = className;
    return node;
  }
  function when(iso) {
    if (!iso) return "—";
    return new Date(iso).toLocaleString("en-GB", {timeZone: "Europe/Paris", dateStyle: "medium", timeStyle: "short"});
  }
  function table(headers, rows) {
    var wrap = el("div", null, "table-wrap");
    var t = el("table", null, "chapter-list");
    var head = el("tr");
    headers.forEach(function (h) { head.appendChild(el("th", h)).scope = "col"; });
    t.appendChild(el("thead")).appendChild(head);
    var body = t.appendChild(el("tbody"));
    rows.forEach(function (cells) {
      var tr = body.appendChild(el("tr"));
      cells.forEach(function (c) {
        var td = tr.appendChild(el("td"));
        if (c instanceof Node) td.appendChild(c); else td.textContent = c;
      });
    });
    wrap.appendChild(t);
    return wrap;
  }
  function lessonLabel(l) {
    return l.title + (l.kind && l.kind !== "video" ? " (" + l.kind + ")" : "") + (l.current ? "" : " — older version");
  }
  function render(data) {
    out.textContent = "";
    var t = data.totals;
    status.textContent = "Signed in as the site owner. " + data.environment + " reader service, generated " + when(data.generated_at) + " (Paris time).";
    var summary = el("ul");
    [["Signed-in users", t.users], ["With saved lesson progress", t.users_with_progress],
     ["Lessons started (user × lesson)", t.lessons_started], ["Lessons completed (user × lesson)", t.lessons_completed],
     ["Active sign-in sessions", t.active_sessions]].forEach(function (row) {
      var li = el("li");
      li.appendChild(el("strong", row[1])); li.appendChild(document.createTextNode(" " + row[0].toLowerCase()));
      summary.appendChild(li);
    });
    out.appendChild(el("h2", "Totals"));
    out.appendChild(summary);
    out.appendChild(el("p", data.notes, "muted"));

    out.appendChild(el("h2", "Readers"));
    if (!data.users.length) out.appendChild(el("p", "No one has signed in yet."));
    else {
      out.appendChild(table(["GitHub", "First seen", "Last active", "Started", "Completed", "GA4 user_id"], data.users.map(function (u) {
        var handle = u.login ? el("a", "@" + u.login) : el("span", "unknown handle (signs in again to record it)");
        if (u.login) handle.href = "https://github.com/" + encodeURIComponent(u.login);
        return [handle, when(u.first_login_at), when(u.last_active_at), u.lessons_started, u.lessons_completed,
                el("code", u.ga_user_id.slice(0, 12) + "…")];
      })));
      data.users.forEach(function (u) {
        if (!u.lessons.length) return;
        var details = el("details");
        details.appendChild(el("summary", (u.login ? "@" + u.login : "ID " + u.id) + " — " + u.lessons.length + " lesson" + (u.lessons.length === 1 ? "" : "s")));
        details.appendChild(table(["Lesson", "Progress", "Done", "Saved"], u.lessons.map(function (l) {
          return [lessonLabel(l), l.percent === null ? "—" : l.percent + "% (" + l.position + " s of " + l.duration + " s)",
                  l.completed ? "yes" : "no", when(l.updated_at)];
        })));
        out.appendChild(details);
      });
    }

    out.appendChild(el("h2", "Lessons"));
    var seen = data.lessons.filter(function (l) { return l.started || l.completed; });
    if (!seen.length) out.appendChild(el("p", "No signed-in reader has saved progress on a lesson yet."));
    else out.appendChild(table(["Lesson", "Series", "Readers started", "Readers completed"], seen.map(function (l) {
      return [lessonLabel(l), l.series || "—", l.started, l.completed];
    })));
    var unseen = data.lessons.length - seen.length;
    if (unseen > 0) out.appendChild(el("p", unseen + " other published lessons or chapters have no signed-in viewers yet.", "muted"));
  }

  function retry(ms) {
    clearTimeout(timer);
    timer = setTimeout(load, ms);
  }
  function load() {
    fetch(new URL("reader-endpoints.json", scriptSrc), {credentials: "omit"})
      .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
      .then(function (config) {
        var staging = location.pathname.indexOf("/staging/") === 0;
        var service = new URL(config[staging ? "staging" : "production"]);
        var key = "reader.identity." + service.origin;
        var pending = null, saved = null;
        try { pending = sessionStorage.getItem(key + ".pending"); } catch (e) {}
        try { saved = localStorage.getItem(key) || sessionStorage.getItem(key); } catch (e) {}
        var receipt = pending || saved;
        if (!receipt) { status.textContent = "Sign in with GitHub (link in the header) as the site owner to see reader statistics."; return; }
        status.textContent = "Loading…";
        return fetch(new URL("/api/pages/admin/stats", service), {
          headers: {Authorization: "Bearer " + receipt}, credentials: "omit", cache: "no-store", referrerPolicy: "no-referrer"
        }).then(function (res) {
          if (res.status === 403) { out.textContent = ""; status.textContent = "This page is for the site owner only. You are signed in with a different GitHub account."; return; }
          if (res.status === 401) {
            status.textContent = "Sign in with GitHub (link in the header) as the site owner to see reader statistics.";
            if (pending) retry(1500);
            return;
          }
          if (!res.ok) throw new Error();
          return res.json().then(render);
        });
      }).catch(function () {
        status.textContent = "The reader service did not answer. It may be waking up; this page will try again shortly.";
        retry(8000);
      });
  }
  window.addEventListener("storage", function () { retry(300); });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") retry(300); });
  load();
})();
