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
        if (s === "signed") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag ok">Funds confirmed, documents signed</span>'; }
        else if (s === "paid") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag ok">Funds confirmed by you</span> <button type="button" class="tag" data-signed>Mark documents signed</button>'; }
        else if (s === "ok") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag acc">Accepted</span> <button type="button" class="tag" data-paid>Confirm funds received</button>'; }
        else if (s === "no") cell.innerHTML = '<span class="tag">Declined</span>';
        else { waiting++; cell.innerHTML = '<button type="button" class="tag" data-no>Decline</button> <button type="button" class="tag acc" data-yes>Accept</button>'; }
      });
      var names = function (st) { return $$('tr[data-state="' + st + '"]', rd).map(function (x) { return x.cells[0].textContent; }).join(", "); };
      var noFunds = names("ok"), noSign = names("paid"), day = $("[data-day]", rd);
      var closeBtn = $("[data-close]", rd), ready = !waiting && acc > 0 && !noFunds && !noSign, closed = rd.hasAttribute("data-closed");
      if (ready && !offered) { offered = true; day.value = today; }
      day.disabled = !ready || closed; closeBtn.disabled = !ready || closed || !day.value || day.value > today; closeBtn.textContent = closed ? "Recorded as closed" : "Record round as closed";
      if (closed) $$("[data-cell] button", rd).forEach(function (x) { x.disabled = true; });
      $("[data-acc]", rd).textContent = gbp(acc); $("[data-target]", rd).textContent = gbp(target);
      $("[data-meter]", rd).style.width = Math.min(100, acc / target * 100) + "%";
      $("[data-msg]", rd).innerHTML = (msg && !more ? msg : (msg ? msg + " " : "") + (waiting ? waiting + (waiting === 1 ? " commitment is" : " commitments are") + " waiting for your decision." : noFunds ? "Needs the money confirmed in every deal: " + noFunds + "." : noSign ? "Needs the documents signed in every deal: " + noSign + "." : "Funds are confirmed and documents signed in every accepted deal. Check the date the shares were allotted, then record the round as closed."));
    };
    rd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var tr = b.closest("tr"), msg = "";
      if (b.hasAttribute("data-close")) { rd.setAttribute("data-closed", ""); var d = $("[data-day]", rd).value.split("-"); msg = "You have recorded the round as closed, with the shares allotted on " + (+d[2]) + " " + ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][d[1] - 1] + " " + d[0] + ". Finpulse keeps the record and updates your shareholder list. It did not allot the shares or move any money."; }
      else if (b.hasAttribute("data-raise-to")) { target = +b.getAttribute("data-raise-to"); msg = "Raise increased to " + gbp(target) + ". Connected investors are told. You can now accept the commitment."; }
      else if (b.hasAttribute("data-no")) tr.setAttribute("data-state", "no");
      else if (b.hasAttribute("data-signed")) { tr.setAttribute("data-state", "signed"); msg = "You have marked the documents for this deal as signed. Finpulse does not prepare or check them."; }
      else if (b.hasAttribute("data-paid")) { tr.setAttribute("data-state", "paid"); msg = "You have recorded that the money for this deal arrived. Finpulse does not hold, move or check it."; }
      else if (b.hasAttribute("data-yes")) {
        var acc = $$('tr[data-state="ok"],tr[data-state="paid"],tr[data-state="signed"]', rd).reduce(function (s, x) { return s + +x.getAttribute("data-amt"); }, 0), amt = +tr.getAttribute("data-amt");
        if (acc + amt > target) msg = "Accepting " + gbp(amt) + " would take the round to " + gbp(acc + amt) + ", above your " + gbp(target) + " raise. Decline it, or <button type='button' class='tag acc' data-raise-to='" + (acc + amt) + "'>increase the raise to " + gbp(acc + amt) + "</button>";
        else tr.setAttribute("data-state", "ok");
      }
      rUpd(msg, b.hasAttribute("data-paid") || b.hasAttribute("data-signed"));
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

  /* a soft light follows the pointer across glass windows */
  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) $$(".win").forEach(function (w) {
    w.addEventListener("pointermove", function (e) { var b = w.getBoundingClientRect(); w.style.setProperty("--px", (e.clientX - b.left) + "px"); w.style.setProperty("--py", (e.clientY - b.top) + "px"); });
  });
})();
