/* Finpulse marketing site: the small interactive demos on product pages. All local to the page. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  /* Each demo keeps a clean copy of itself, so Reset puts it back exactly as it started. */
  function demo(sel, init) {
    var el = $(sel); if (!el) return;
    var clean = el.cloneNode(true);
    function boot(node) {
      init(node);
      var top = $(".pane-top", node.closest(".win") || node) || node;
      if (!$("[data-reset]", top.parentNode)) {
        var b = document.createElement("button"); b.type = "button"; b.className = "reset"; b.setAttribute("data-reset", sel); b.textContent = "Reset";
        b.setAttribute("aria-label", "Reset this example"); (node.classList.contains("flow") ? node : top).appendChild(b);
      }
    }
    boot(el);
    document.addEventListener("click", function (e) {
      var b = e.target.closest('[data-reset="' + sel + '"]'); if (!b) return;
      var cur = $(sel), fresh = clean.cloneNode(true), win = cur.closest(".win");
      if (b.parentNode !== cur && !cur.contains(b)) b.remove();
      cur.replaceWith(fresh); boot(fresh);
      var r = $('[data-reset="' + sel + '"]', (win || fresh)); if (r) r.focus();
    });
  }
  window.fpDemo = demo;
  var gbp = function (n) { return "£" + Math.round(n).toLocaleString("en-GB"); };

  /* dilution calculator */
  demo("#dil", function (dil) {
    var r = $("#dil-raise"), p = $("#dil-pre");
    var upd = function () {
      var raise = +r.value, pre = +p.value, post = pre + raise, n = raise / post, f = 85 * (1 - n), e = 15 * (1 - n);
      $('[data-o="raise"]', dil).textContent = gbp(raise); $('[data-o="pre"]', dil).textContent = gbp(pre);
      $('[data-d="f"]', dil).textContent = f.toFixed(2) + "%"; $('[data-d="e"]', dil).textContent = e.toFixed(2) + "%";
      $('[data-d="n"]', dil).textContent = (n * 100).toFixed(2) + "%"; $('[data-d="post"]', dil).textContent = gbp(post);
      $('[data-b="f"]', dil).style.width = f + "%"; $('[data-b="e"]', dil).style.width = e + "%"; $('[data-b="n"]', dil).style.width = n * 100 + "%";
    };
    r.addEventListener("input", upd); p.addEventListener("input", upd); upd();
  });

  /* discover investors: match level and verified-only */
  demo("#disc", function (disc) {
    var min = 75, ver = true;
    var dUpd = function () {
      var shown = 0;
      $$("[data-match]", disc).forEach(function (c) { var ok = +c.getAttribute("data-match") >= min && (!ver || c.getAttribute("data-ver") === "1"); c.hidden = !ok; if (ok) shown++; });
      $$("[data-min]", disc).forEach(function (b) { b.setAttribute("aria-pressed", +b.getAttribute("data-min") === min ? "true" : "false"); });
      $("[data-ver]", disc).setAttribute("aria-checked", ver ? "true" : "false");
      $("[data-count]", disc).textContent = shown + (shown === 1 ? " investor shown." : " investors shown.") + (ver ? "" : " Not yet verified investors can be viewed, but you can only connect once both of you are verified.");
    };
    disc.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-min")) min = +b.getAttribute("data-min");
      if (b.hasAttribute("data-ver")) ver = !ver;
      dUpd();
    });
    dUpd();
  });

  /* pipeline board: select a card to move it on */
  demo("#brd", function (brd) {
    var why = ["", "Introduction accepted: now Connected.", "A folder was shared: now Data room shared.", "A round opened with this investor: now Closing.", "The investment was recorded: now Invested."];
    brd.addEventListener("click", function (e) {
      var t = e.target.closest(".tile"); if (!t) return;
      var cols = $$(".col", brd), i = cols.indexOf(t.parentNode), note = $("[data-brd-note]");
      if (i >= cols.length - 1) { note.textContent = t.firstChild.textContent + " is already recorded as Invested."; return; }
      cols[i + 1].appendChild(t); t.classList.remove("landed"); void t.offsetWidth; t.classList.add("landed"); t.focus();
      note.textContent = t.firstChild.textContent + ". " + why[i + 1];
    });
  });

  /* closing room: accept commitments; they can never total more than the raise */
  demo("#rd", function (rd) {
    var target = +rd.getAttribute("data-raise"), now = new Date(), two = function (n) { return (n < 10 ? "0" : "") + n; };
    var today = now.getFullYear() + "-" + two(now.getMonth() + 1) + "-" + two(now.getDate());
    $("[data-day]", rd).max = today; var offered = false;
    rd.addEventListener("input", function (e) { if (e.target.hasAttribute("data-day")) rUpd(); });
    var rUpd = function (msg, more) {
      var acc = 0, waiting = 0;
      $$("tr[data-amt]", rd).forEach(function (tr) {
        var s = tr.getAttribute("data-state"), cell = $("[data-cell]", tr);
        if (s === "paid") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag ok">Funds confirmed by you</span>'; }
        else if (s === "ok") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag acc">Accepted</span> <button type="button" class="tag" data-paid>Confirm funds received</button>'; }
        else if (s === "no") cell.innerHTML = '<span class="tag">Declined</span>';
        else { waiting++; cell.innerHTML = '<button type="button" class="tag" data-no>Decline</button> <button type="button" class="tag acc" data-yes>Accept</button>'; }
      });
      var names = function (st) { return $$('tr[data-state="' + st + '"]', rd).map(function (x) { return x.cells[0].textContent; }).join(", "); };
      var noFunds = names("ok"), day = $("[data-day]", rd), docs = $$(".doc-chip.on", rd).length;
      var closeBtn = $("[data-close]", rd), ready = !waiting && acc > 0 && !noFunds, closed = rd.hasAttribute("data-closed");
      if (ready && !offered) { offered = true; day.value = today; }
      day.disabled = !ready || closed; closeBtn.disabled = !ready || closed || !day.value || day.value > today; closeBtn.textContent = closed ? "Recorded as closed" : "Record round as closed";
      if (closed) $$("[data-cell] button", rd).forEach(function (x) { x.disabled = true; });
      $("[data-acc]", rd).textContent = gbp(acc); $("[data-target]", rd).textContent = gbp(target);
      $("[data-meter]", rd).style.width = Math.min(100, acc / target * 100) + "%";
      $("[data-msg]", rd).innerHTML = (msg && !more ? msg : (msg ? msg + " " : "") + (waiting ? waiting + (waiting === 1 ? " commitment is" : " commitments are") + " waiting for your decision." : noFunds ? "Needs the money confirmed in every deal: " + noFunds + "." : "Funds are confirmed in every accepted deal. Check the date the shares were allotted, then record the round as closed."));
      var dc = $("[data-doc-count]", rd); if (dc) dc.textContent = docs + (docs === 1 ? " document added" : " documents added");
    };
    rd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var tr = b.closest("tr"), msg = "";
      if (b.hasAttribute("data-close")) { rd.setAttribute("data-closed", ""); var d = $("[data-day]", rd).value.split("-"); msg = "You have recorded the round as closed, with the shares allotted on " + (+d[2]) + " " + ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][d[1] - 1] + " " + d[0] + ". Finpulse keeps the record and updates your shareholder list. It did not allot the shares or move any money."; }
      else if (b.hasAttribute("data-raise-to")) { target = +b.getAttribute("data-raise-to"); msg = "Raise increased to " + gbp(target) + ". Connected investors are told. You can now accept the commitment."; }
      else if (b.hasAttribute("data-no")) tr.setAttribute("data-state", "no");
      else if (b.classList.contains("doc-chip")) { var on = b.classList.toggle("on"); b.setAttribute("aria-pressed", on ? "true" : "false"); msg = on ? b.getAttribute("data-doc") + " added and sent to investors whose commitment you accepted. Signing happens outside Finpulse." : b.getAttribute("data-doc") + " taken off. Nothing is ever marked as missing."; }
      else if (b.hasAttribute("data-paid")) { tr.setAttribute("data-state", "paid"); msg = "You have recorded that the money for this deal arrived. Finpulse does not hold, move or check it."; }
      else if (b.hasAttribute("data-yes")) {
        var acc = $$('tr[data-state="ok"],tr[data-state="paid"]', rd).reduce(function (s, x) { return s + +x.getAttribute("data-amt"); }, 0), amt = +tr.getAttribute("data-amt");
        if (acc + amt > target) msg = "Accepting " + gbp(amt) + " would take the round to " + gbp(acc + amt) + ", above your " + gbp(target) + " raise. Decline it, or <button type='button' class='tag acc' data-raise-to='" + (acc + amt) + "'>increase the raise to " + gbp(acc + amt) + "</button>";
        else tr.setAttribute("data-state", "ok");
      }
      rUpd(msg, b.hasAttribute("data-paid") || b.classList.contains("doc-chip"));
    });
    rUpd();
  });

  /* reporting: an update reaches the chart only once accepted */
  demo("#rv", function (rv) {
    $("[data-accept]", rv).addEventListener("click", function () {
      var s = $("[data-state]", rv); s.textContent = "Accepted"; s.className = "tag ok";
      $("[data-figs]", rv).classList.remove("locked"); $("[data-newbar]", rv).classList.remove("f");
      $("[data-rvmsg]", rv).textContent = "Accepted. November is now part of your portfolio charts.";
      this.disabled = true; this.textContent = "Accepted";
    });
    $("[data-ask]", rv).addEventListener("click", function () {
      $("[data-rvmsg]", rv).textContent = "Your question goes to the founder with this update. The figures stay marked not yet reviewed until you accept them.";
    });
  });

  /* the relationship: five moments, and the investor's one page for the company growing with them */
  demo("#rel", function (rel) {
    var step = 1, tabFor = ["", "overview", "relationship", "deal", "holding", "holding"];
    var status = ["", "Introduction requested", "Connected", "In closing · Seed round", "Shareholder since the seed round", "Shareholder · new round open"];
    var next = ["", "Next: get to know each other", "Next: agree the deal", "Next: stay close", "Next: raise again", "Start the story again"];
    var show = function (tab) {
      $$("[data-panel]", rel).forEach(function (p) { p.hidden = p.getAttribute("data-panel") !== tab; });
      $$("[data-tab]", rel).forEach(function (t) { t.setAttribute("aria-pressed", t.getAttribute("data-tab") === tab ? "true" : "false"); });
    };
    var go = function (n) {
      var was = step; step = n; rel.setAttribute("data-step", n); rel.style.setProperty("--at", (n - 1) / 4);
      $$("[data-go]", rel).forEach(function (b) { var k = +b.getAttribute("data-go"); b.setAttribute("aria-pressed", k === n ? "true" : "false"); b.classList.toggle("done", k < n); });
      $$("[data-m]", rel).forEach(function (li) { li.hidden = +li.getAttribute("data-m") !== n; });
      $$("[data-tab]", rel).forEach(function (t) { var f = +t.getAttribute("data-from"); t.hidden = f > n; t.classList.toggle("new", f === n && n > was); });
      $$(".rel-time li", rel).forEach(function (li) { var f = +li.getAttribute("data-from"); li.hidden = f > n; li.classList.toggle("new", f === n && n > was); });
      $("[data-status]", rel).textContent = status[n]; $("[data-next]", rel).textContent = next[n]; $("[data-rel-count]", rel).textContent = "Moment " + n + " of 5";
      var f = $("[data-follow]", rel); if (f) f.hidden = n < 5;
      show(tabFor[n]);
      var tr = $(".rel-track", rel), on = $('[data-go="' + n + '"]', rel);
      if (tr.scrollWidth > tr.clientWidth) tr.scrollTo({ left: on.offsetLeft - (tr.clientWidth - on.offsetWidth) / 2, behavior: "smooth" });
      var w = $(".rel-win", rel); w.classList.remove("turn"); void w.offsetWidth; if (n !== was) w.classList.add("turn");
    };
    rel.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-go")) go(+b.getAttribute("data-go"));
      else if (b.hasAttribute("data-next")) go(step === 5 ? 1 : step + 1);
      else if (b.hasAttribute("data-tab")) show(b.getAttribute("data-tab"));
      else if (b.hasAttribute("data-interest")) {
        b.disabled = true; b.textContent = "Interest recorded";
        $("[data-follow-msg]", rel).textContent = "Interest of £20,971 recorded and waiting for Maya. Recording your interest is not binding on you or the company. Nothing is binding until the closing documents are signed outside Finpulse.";
      }
    });
    rel.classList.add("live"); go(1);
  });

  /* invitations: the founder invites existing shareholders; one of them joins and confirms the holding */
  demo("#inv", function (inv) {
    var view = function (v) { $$("[data-inv-view]", inv).forEach(function (x) { x.hidden = x.getAttribute("data-inv-view") !== v; }); };
    var st = function (k, text, cls) { var t = $('[data-inv="' + k + '"] [data-st]', inv); t.textContent = text; t.className = "tag " + (cls || ""); };
    inv.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-send")) {
        ["sam", "oh", "ls"].forEach(function (k) { st(k, "Sent", "acc"); }); b.disabled = true; b.textContent = "3 invitations sent"; view("land");
        $("[data-inv-msg]", inv).textContent = "Each link is personal and works once. Finpulse reminds each person on day 7.";
      } else if (b.hasAttribute("data-join")) {
        st("sam", "Joined", "ok"); view("joined"); $("[data-inv-msg]", inv).textContent = "Sam has joined and is connected to you. No introduction request was needed.";
      } else if (b.hasAttribute("data-right") || b.hasAttribute("data-query")) {
        var ok = b.hasAttribute("data-right");
        $("[data-hold]", inv).innerHTML = ok ? '<span class="tag ok">Looks right</span>' : '<span class="tag warn">Query sent</span>';
        $("[data-hold-msg]", inv).textContent = ok ? "Maya is told, and the holding goes onto her cap table." : "Maya is told and sees the query until it is settled. Nothing changes on her cap table yet.";
      }
    });
  });

  /* what investors see: each item is Public, After introduction or Private, with the investor's view beside it */
  demo("#vis", function (vis) {
    var upd = function () {
      var cols = { "public": [], intro: [], "private": ["Data room"] };
      $$("[data-item]", vis).forEach(function (r) { cols[$('[aria-pressed="true"]', r).getAttribute("data-set")].push(r.getAttribute("data-name")); });
      Object.keys(cols).forEach(function (k) {
        var c = $('[data-col="' + k + '"]', vis); $("ul", c).innerHTML = cols[k].map(function (n) { return "<li>" + n + "</li>"; }).join(""); $(".vis-none", c).hidden = cols[k].length > 0;
      });
      $("[data-vis-msg]", vis).textContent = cols["public"].length ? cols["public"].length + (cols["public"].length === 1 ? " item is" : " items are") + " open to investors with a valid investor statement, before any introduction." : "Investors see your card and nothing more until you accept an introduction.";
    };
    vis.addEventListener("click", function (e) {
      var b = e.target.closest("[data-set]"); if (!b) return;
      $$("[data-set]", b.parentNode).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); upd();
    });
    upd();
  });

  /* due diligence: the investor's standing list becomes the founder's checklist once they connect */
  demo("#dd", function (dd) {
    var upd = function (msg) {
      var shared = 0, na = 0, rows = $$("[data-dd]", dd);
      rows.forEach(function (r) {
        var s = r.getAttribute("data-state"), c = $("[data-dd-cell]", r);
        if (s === "shared") { shared++; c.innerHTML = '<span class="tag ok">Shared</span> <button type="button" class="tag" data-undo>Undo</button>'; }
        else if (s === "na") { na++; c.innerHTML = '<span class="tag">Not applicable</span> <button type="button" class="tag" data-undo>Undo</button>'; }
        else c.innerHTML = '<button type="button" class="tag acc" data-share>Share a file</button> <button type="button" class="tag" data-na>Not applicable</button>';
      });
      $("[data-dd-count]", dd).textContent = shared + " of " + rows.length + " shared" + (na ? " · " + na + " not applicable" : "");
      if (msg) $("[data-dd-msg]", dd).textContent = msg;
    };
    dd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return; var r = b.closest("[data-dd]"); if (!r) return; var n = r.firstElementChild.textContent;
      if (b.hasAttribute("data-share")) { r.setAttribute("data-state", "shared"); upd(n + " shared from My files, on the access you choose. Daniel can now open it."); }
      else if (b.hasAttribute("data-na")) { r.setAttribute("data-state", "na"); upd(n + " marked not applicable. Daniel reads your reason."); }
      else if (b.hasAttribute("data-undo")) { r.setAttribute("data-state", "asked"); upd(n + " is back to requested."); }
      var f = $('[data-dd="' + r.getAttribute("data-dd") + '"] button', dd); if (f) f.focus();
    });
    upd();
  });

  /* a guided first round: one question at a time, in any order; the draft holds only what was answered */
  demo("#gr", function (gr) {
    var cur = $(".gr-q", gr);
    var pick = function (q) {
      cur = q; $$(".gr-q", gr).forEach(function (x) { x.setAttribute("aria-pressed", x === q ? "true" : "false"); });
      $("[data-q-title]", gr).textContent = q.firstElementChild.textContent; $("[data-q-help]", gr).textContent = q.getAttribute("data-help");
    };
    var count = function () { var n = $$('.gr-q[data-done="yes"]', gr).length; $("[data-q-count]", gr).textContent = n + " of 5 answered"; return n; };
    var move = function () { var left = $$(".gr-q", gr).filter(function (x) { return !x.hasAttribute("data-done"); }); if (left.length) pick(left[0]); };
    gr.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.classList.contains("gr-q")) return pick(b);
      var st = $("[data-q-st]", cur), k = cur.getAttribute("data-q");
      if (b.hasAttribute("data-q-answer")) {
        cur.setAttribute("data-done", "yes"); st.textContent = "Answered"; st.className = "tag ok"; $('[data-draft-v="' + k + '"]', gr).textContent = cur.getAttribute("data-a");
        $("[data-q-msg]", gr).textContent = "Saved to your draft. You can change it at any time."; count(); move();
      } else if (b.hasAttribute("data-q-skip")) {
        cur.setAttribute("data-done", "skip"); st.textContent = "Skipped"; st.className = "tag"; $('[data-draft-v="' + k + '"]', gr).textContent = "Not set yet";
        $("[data-q-msg]", gr).textContent = "Skipped for now. It stays on your list."; count(); move();
      } else if (b.hasAttribute("data-q-open")) {
        var n = count(); $("[data-q-msg]", gr).textContent = "Your draft round opens holding the " + n + (n === 1 ? " answer" : " answers") + " you gave and nothing else. Investors cannot see a draft.";
      }
    });
  });

  /* the complete portfolio: holdings through Finpulse and added by the investor, early warnings and the relief estimate */
  demo("#pf", function (pf) {
    var filter = "all";
    var upd = function () {
      var n = 0, sum = 0;
      $$("tr[data-src]", pf).forEach(function (tr) { var ok = filter === "all" || tr.getAttribute("data-src") === filter; tr.hidden = !ok; if (ok) { n++; sum += +tr.getAttribute("data-amt"); } });
      $("[data-pf-n]", pf).textContent = n; $("[data-pf-sum]", pf).textContent = gbp(sum);
      $$("[data-pf]", pf).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-pf") === filter ? "true" : "false"); });
    };
    pf.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-pf")) { filter = b.getAttribute("data-pf"); upd(); }
      else if (b.hasAttribute("data-pf-add")) {
        var tr = document.createElement("tr"); tr.setAttribute("data-src", "own"); tr.setAttribute("data-amt", "15000"); tr.className = "landed";
        tr.innerHTML = '<td><strong>Larkfield Robotics</strong></td><td><span class="tag">Added by you</span></td><td>None</td><td class="n">£15,000</td>';
        $("[data-pf-rows]", pf).appendChild(tr); b.disabled = true; b.textContent = "Holding added"; if (filter === "fp") filter = "all"; upd();
        $("[data-pf-msg]", pf).textContent = "Larkfield Robotics added. Only you can see it. Invite its founder and their record replaces yours, so nothing counts twice.";
      } else if (b.hasAttribute("data-dismiss")) {
        b.closest(".rowx").remove(); var left = $$("[data-pf-warn] .rowx", pf).length; $("[data-pf-clear]", pf).hidden = left > 0; if (!left) $("[data-pf-warn]", pf).hidden = true;
        var nx = $("[data-dismiss]", pf) || $("[data-pf-add]", pf); if (nx) nx.focus();
      }
    });
    upd();
  });

  /* communities: one programme, a founder space and an investor space */
  demo("#com", function (com) {
    com.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-space")) {
        var s = b.getAttribute("data-space");
        $$("[data-space]", com).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        $$("[data-space-panel]", com).forEach(function (p) { p.hidden = p.getAttribute("data-space-panel") !== s; });
      } else if (b.hasAttribute("data-book")) {
        b.disabled = true; b.textContent = "Booked"; b.className = "tag ok"; $("[data-com-msg]", com).textContent = "Booked. Booking a session does not open messages with someone you are not connected to.";
      } else if (b.hasAttribute("data-keen")) {
        var on = b.getAttribute("aria-pressed") !== "true", t = b.parentNode.querySelector("[data-interest-n]"), n = +t.getAttribute("data-interest-n") + (on ? 1 : 0);
        b.setAttribute("aria-pressed", on ? "true" : "false"); b.textContent = on ? "Interest noted" : "I'm interested"; t.textContent = n + " interested";
        $("[data-com-msg]", com).textContent = on ? "Other members see how many are interested, not who. No amount is ever signalled, and Finpulse never pools money or takes commitments in a community." : "Interest withdrawn.";
      }
    });
  });

  /* a soft light follows the pointer across glass windows */
  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) $$(".win").forEach(function (w) {
    w.addEventListener("pointermove", function (e) { var b = w.getBoundingClientRect(); w.style.setProperty("--px", (e.clientX - b.left) + "px"); w.style.setProperty("--py", (e.clientY - b.top) + "px"); });
  });
})();
