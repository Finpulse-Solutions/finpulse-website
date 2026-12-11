/* Finpulse marketing site: the small interactive demos on product pages. All local to the page. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var gbp = function (n) { return "£" + Math.round(n).toLocaleString("en-GB"); };

  /* dilution calculator */
  var dil = $("#dil");
  if (dil) {
    var r = $("#dil-raise"), p = $("#dil-pre");
    var upd = function () {
      var raise = +r.value, pre = +p.value, post = pre + raise, n = raise / post, f = 85 * (1 - n), e = 15 * (1 - n);
      $('[data-o="raise"]', dil).textContent = gbp(raise); $('[data-o="pre"]', dil).textContent = gbp(pre);
      $('[data-d="f"]', dil).textContent = f.toFixed(2) + "%"; $('[data-d="e"]', dil).textContent = e.toFixed(2) + "%";
      $('[data-d="n"]', dil).textContent = (n * 100).toFixed(2) + "%"; $('[data-d="post"]', dil).textContent = gbp(post);
      $('[data-b="f"]', dil).style.width = f + "%"; $('[data-b="e"]', dil).style.width = e + "%"; $('[data-b="n"]', dil).style.width = n * 100 + "%";
    };
    r.addEventListener("input", upd); p.addEventListener("input", upd); upd();
  }

  /* discover investors: match level and verified-only */
  var disc = $("#disc");
  if (disc) {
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
  }

  /* pipeline board: select a card to move it on */
  var brd = $("#brd");
  if (brd) {
    var why = ["", "Introduction accepted: now Connected.", "A folder was shared: now Data room shared.", "A round opened with this investor: now Closing.", "The investment was recorded: now Invested."];
    brd.addEventListener("click", function (e) {
      var t = e.target.closest(".tile"); if (!t) return;
      var cols = $$(".col", brd), i = cols.indexOf(t.parentNode), note = $("[data-brd-note]");
      if (i >= cols.length - 1) { note.textContent = t.firstChild.textContent + " is already recorded as Invested."; return; }
      cols[i + 1].appendChild(t); t.classList.remove("landed"); void t.offsetWidth; t.classList.add("landed"); t.focus();
      note.textContent = t.firstChild.textContent + ". " + why[i + 1];
    });
  }

  /* closing room: accept commitments; they can never total more than the raise */
  var rd = $("#rd");
  if (rd) {
    var target = +rd.getAttribute("data-raise");
    var rUpd = function (msg) {
      var acc = 0, waiting = 0;
      $$("tr[data-amt]", rd).forEach(function (tr) {
        var s = tr.getAttribute("data-state"), cell = $("[data-cell]", tr);
        if (s === "ok") { acc += +tr.getAttribute("data-amt"); cell.innerHTML = '<span class="tag ok">Accepted</span>'; }
        else if (s === "no") cell.innerHTML = '<span class="tag">Declined</span>';
        else { waiting++; cell.innerHTML = '<button type="button" class="tag" data-no>Decline</button> <button type="button" class="tag acc" data-yes>Accept</button>'; }
      });
      $("[data-acc]", rd).textContent = gbp(acc); $("[data-target]", rd).textContent = gbp(target);
      $("[data-meter]", rd).style.width = Math.min(100, acc / target * 100) + "%";
      $("[data-msg]", rd).innerHTML = msg || (waiting ? waiting + (waiting === 1 ? " commitment is" : " commitments are") + " waiting for your decision." : acc >= target ? "The round is fully committed. You can record it as closed once money is confirmed." : "No commitments are waiting.");
    };
    rd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      var tr = b.closest("tr"), msg = "";
      if (b.hasAttribute("data-raise-to")) { target = +b.getAttribute("data-raise-to"); msg = "Raise increased to " + gbp(target) + ". Connected investors are told. You can now accept the commitment."; }
      else if (b.hasAttribute("data-no")) tr.setAttribute("data-state", "no");
      else if (b.hasAttribute("data-yes")) {
        var acc = $$('tr[data-state="ok"]', rd).reduce(function (s, x) { return s + +x.getAttribute("data-amt"); }, 0), amt = +tr.getAttribute("data-amt");
        if (acc + amt > target) msg = "Accepting " + gbp(amt) + " would take the round to " + gbp(acc + amt) + ", above your " + gbp(target) + " raise. Decline it, or <button type='button' class='tag acc' data-raise-to='" + (acc + amt) + "'>increase the raise to " + gbp(acc + amt) + "</button>";
        else tr.setAttribute("data-state", "ok");
      }
      rUpd(msg);
    });
    rUpd();
  }

  /* reporting: an update reaches the chart only once accepted */
  var rv = $("#rv");
  if (rv) {
    $("[data-accept]", rv).addEventListener("click", function () {
      var s = $("[data-state]", rv); s.textContent = "Accepted"; s.className = "tag ok";
      $("[data-figs]", rv).classList.remove("locked"); $("[data-newbar]", rv).classList.remove("f");
      $("[data-rvmsg]", rv).textContent = "Accepted. November is now part of your portfolio charts.";
      this.disabled = true; this.textContent = "Accepted";
    });
    $("[data-ask]", rv).addEventListener("click", function () {
      $("[data-rvmsg]", rv).textContent = "Your question goes to the founder with this update. The figures stay marked not yet reviewed until you accept them.";
    });
  }

  /* a soft light follows the pointer across glass windows */
  if (window.matchMedia("(hover: hover) and (pointer: fine)").matches) $$(".win").forEach(function (w) {
    w.addEventListener("pointermove", function (e) { var b = w.getBoundingClientRect(); w.style.setProperty("--px", (e.clientX - b.left) + "px"); w.style.setProperty("--py", (e.clientY - b.top) + "px"); });
  });
})();
