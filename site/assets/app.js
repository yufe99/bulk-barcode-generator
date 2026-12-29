// Bulk Barcode Generator shared account/pricing UI.
// Entitlements (site-wide canonical): Free preview unlimited, export
// 20/batch, single PNG/SVG, no sign-up needed. Pro Monthly $4.99/mo =
// 5,000 exports/month, ZIP bulk export, thermal label presets, saved
// templates. Pro Yearly $39/yr best value = unlimited exports,
// ZIP+thermal+templates, priority support. One Batch $4.99 one-time =
// one export job up to 20,000 rows (ZIP + print PDF), no auto-renewal.
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  function initAccountSlot() {
    var slot = $("accountSlot");
    if (!slot) return;
    fetch("/api/auth/me", { credentials: "same-origin", cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (me) {
        if (me && me.signedIn) {
          var tier = me.tier || "free";
          var label = tier === "yearly" ? "Pro Yearly" : tier === "monthly" ? "Pro Monthly" : "Free";
          slot.innerHTML = '<a class="acct" href="/account/">' +
            (me.user && me.user.picture ? '<img class="avatar" src="' + esc(me.user.picture) + '" alt="">' : "") +
            '<span class="acct-name">' + esc((me.user && (me.user.name || me.user.email)) || "Account") + "</span>" +
            '<span class="planpill' + (tier === "free" ? " free" : "") + '">' + label + "</span></a>";
        } else {
          fetch("/api/auth/config", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (cfg) {
            if (cfg && cfg.sign_in_ready) {
              slot.innerHTML = '<a class="acct" href="/api/auth/google/start?returnTo=' + encodeURIComponent(location.pathname) + '">Sign in</a>';
            } else {
              slot.innerHTML = '<span class="acct muted" title="Sign-in is being set up">Sign in soon</span>';
            }
          }).catch(function () { slot.innerHTML = ""; });
        }
      })
      .catch(function () { slot.innerHTML = ""; });
  }

  function initPricing() {
    var buttons = document.querySelectorAll("[data-plan]");
    if (!buttons.length) return;
    var note = $("payNote");
    fetch("/api/pay/status", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (st) {
      buttons.forEach(function (btn) {
        var plan = btn.getAttribute("data-plan");
        if (plan === "free") return;
        if (st && st.ready) {
          btn.disabled = false;
          btn.textContent = plan === "one-batch" ? "Buy One Batch — $4.99" : plan === "yearly" ? "Upgrade — $39/yr" : "Upgrade — $4.99/mo";
          btn.addEventListener("click", function () { checkout(plan, btn); });
        } else {
          btn.disabled = true;
          btn.textContent = "Checkout unavailable";
        }
      });
      if (note) note.textContent = st && st.ready
        ? (st.test_mode ? "Checkout is in test mode for the site owner while payment review completes." : "Secure checkout by Waffo. 14-day refund, no questions asked.")
        : "Checkout is temporarily unavailable — please try again shortly. The free tool works now, no sign-up needed.";
    }).catch(function () {
      buttons.forEach(function (btn) { if (btn.getAttribute("data-plan") !== "free") { btn.disabled = true; btn.textContent = "Checkout unavailable"; } });
    });
  }

  function checkout(plan, btn) {
    btn.disabled = true; var old = btn.textContent; btn.textContent = "Opening checkout…";
    fetch("/api/waffo/checkout", {
      method: "POST", credentials: "same-origin",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ plan: plan }),
    }).then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (res) {
        if (res.ok && res.d.checkout_url) { location.href = res.d.checkout_url; return; }
        btn.disabled = false; btn.textContent = old;
        if (res.d && res.d.error === "auth_required") {
          location.href = "/api/auth/google/start?returnTo=/pricing/";
        } else if (res.d && res.d.error === "test_mode_owner_only") {
          alert("Checkout is in test mode for the site owner while payment review completes.");
        } else {
          alert("Checkout is not ready yet. Please try again later.");
        }
      }).catch(function () { btn.disabled = false; btn.textContent = old; alert("Checkout failed to open. Please try again."); });
  }

  function initAccountPage() {
    var panel = $("accountPanel");
    if (!panel) return;
    fetch("/api/auth/me", { credentials: "same-origin", cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (me) {
        if (!me || !me.signedIn) {
          panel.innerHTML = "<p>You are not signed in.</p><p><a class=\"btn\" href=\"/api/auth/google/start?returnTo=/account/\">Sign in with Google</a></p>" +
            "<p class=\"fineprint\">If sign-in is still being set up, this link will say so — the free tool on the home page works without an account.</p>";
          return;
        }
        var tier = me.tier || "free";
        var planLabel = tier === "yearly" ? "Pro Yearly ($39/yr)" : tier === "monthly" ? "Pro Monthly ($4.99/mo)" : "Free";
        var usage = me.usage || { exported: 0 };
        var rows = [
          ["Account", esc(me.user.email)],
          ["Plan", planLabel],
          ["Pro until", me.pro_until_iso ? esc(me.pro_until_iso.slice(0, 10)) : "—"],
          ["Exports this month", tier === "yearly" ? usage.exported + " (unlimited)" : tier === "monthly" ? usage.exported + " / 5,000" : "Free: 20 per batch"],
          ["One Batch credits", String(me.batch_credits || 0)],
          ["ZIP bulk export", me.zip_export ? "Included" : "Pro / One Batch"],
          ["Thermal label presets", me.thermal_presets ? "Included" : "Pro"],
          ["Saved templates", me.saved_templates ? "Included" : "Pro"],
        ];
        panel.innerHTML = "<table class=\"acct-table\">" + rows.map(function (r) {
          return "<tr><th>" + r[0] + "</th><td>" + r[1] + "</td></tr>";
        }).join("") + "</table>" +
          '<p><a class="btn" href="/pricing/">See plans</a> <a class="btn btn-quiet" href="/api/auth/logout">Sign out</a></p>' +
          '<p class="fineprint">To cancel Pro, email hello@bulkbarcodegenerator.work with the subject "Cancel Pro" at least 24 hours before renewal.</p>';
      })
      .catch(function () { panel.innerHTML = "<p>Could not load your account. Please refresh.</p>"; });
  }

  // Export gate: batch ZIP/PDF exports are authorized and counted
  // server-side (/api/export/authorize). First click asks the server;
  // on ok it re-clicks the button once with a one-time pass. Denials
  // show the server hint and link to pricing — never silent truncation.
  var gatePass = null;
  window.__bbgGate = function (count, kind, thermal, btn) {
    var key = kind + ":" + count + ":" + (thermal ? 1 : 0);
    if (gatePass === key) { gatePass = null; return true; }
    fetch("/api/export/authorize", {
      method: "POST", credentials: "same-origin",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ count: count, kind: kind, thermal: thermal }),
    }).then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (res) {
        if (res.ok && res.d.ok) { gatePass = key; btn.click(); return; }
        var hint = (res.d && res.d.hint) || "This export needs Pro or a One Batch pass.";
        if (confirm(hint + "\n\nSee pricing?")) location.href = "/pricing/";
      })
      .catch(function () {
        // API unreachable: free-size exports still work offline-honest.
        if (!thermal && count <= 20) { gatePass = key; btn.click(); }
        else alert("Could not verify your plan. Please check your connection and try again.");
      });
    return false;
  };

  // Email updates: POST /api/subscribe, stored server-side in KV.
  function initSubscribe() {
    document.querySelectorAll(".subscribe-form").forEach(function (form) {
      form.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var box = form.parentElement.querySelector(".msg");
        var email = form.querySelector('input[name="email"]').value.trim();
        var btn = form.querySelector('button[type="submit"]');
        btn.disabled = true;
        fetch("/api/subscribe", {
          method: "POST", headers: { "content-type": "application/json" },
          body: JSON.stringify({ email: email, source: form.getAttribute("data-source") || "site",
                                 website: form.querySelector('input[name="website"]').value }),
        }).then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
          .then(function (res) {
            if (res.ok && res.d.ok) {
              form.reset();
              if (box) box.textContent = res.d.already
                ? "You're already on the list — thanks!"
                : "Thanks — you're on the list. Unsubscribe anytime by replying to an update.";
            } else {
              btn.disabled = false;
              if (box) box.textContent = (res.d && res.d.hint) || "Sign-up failed. Please check the email and try again.";
            }
          }).catch(function () {
            btn.disabled = false;
            if (box) box.textContent = "Sign-up failed to reach the server. Please try again.";
          });
      });
    });
  }

  // Share result: summary only (count + type), never the codes themselves.
  function initShare() {
    var btn = $("shareBtn");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var big = ($("statsBig") || {}).textContent || "Barcodes ready";
      var sub = ($("statsSub") || {}).textContent || "";
      var text = big + (sub ? " (" + sub + ")" : "") +
        " — made free with the Bulk Barcode Generator (no sign-up, files stay on your device).";
      var url = location.origin + location.pathname;
      if (navigator.share) {
        navigator.share({ title: document.title, text: text, url: url }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(text + " " + url).then(function () {
          var old = btn.textContent; btn.textContent = "Copied!";
          setTimeout(function () { btn.textContent = old; }, 1800);
        }).catch(function () { prompt("Copy your share text:", text + " " + url); });
      } else {
        prompt("Copy your share text:", text + " " + url);
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initAccountSlot(); initPricing(); initAccountPage(); initSubscribe(); initShare();
  });
})();
