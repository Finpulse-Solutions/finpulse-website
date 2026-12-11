/* Finpulse marketing site interactions. Everything here enhances content that is already in the HTML. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var desktop = window.matchMedia("(min-width: 1101px)");
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* ----- header: mega menu (hover, click, touch, keyboard) ----- */
  var hdr = $(".hdr"), items = $$(".nav > li");
  var closeT;
  function closeAll(except) {
    items.forEach(function (li) {
      if (li !== except) { li.classList.remove("open"); var b = $(".nav-btn", li); if (b) b.setAttribute("aria-expanded", "false"); }
    });
  }
  items.forEach(function (li) {
    var btn = $(".nav-btn", li), mega = $(".mega", li);
    if (!btn || !mega) return;
    function open() { clearTimeout(closeT); closeAll(li); li.classList.add("open"); btn.setAttribute("aria-expanded", "true"); }
    function close() { li.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    btn.addEventListener("click", function (e) { e.preventDefault(); li.classList.contains("open") ? close() : open(); });
    if (fine) {
      li.addEventListener("mouseenter", function () { if (desktop.matches) open(); });
      li.addEventListener("mouseleave", function () { if (desktop.matches) closeT = setTimeout(close, 140); });
    }
    li.addEventListener("focusout", function (e) { if (desktop.matches && !li.contains(e.relatedTarget)) close(); });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = $(".nav > li.open");
    if (open) { $(".nav-btn", open).focus(); closeAll(); }
    var ch = $(".chooser.open"); if (ch) { ch.classList.remove("open"); $("[data-signup]").focus(); }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav")) closeAll();
    if (!e.target.closest(".signup-wrap")) { var ch = $(".chooser.open"); if (ch) ch.classList.remove("open"); }
  });
  var burger = $(".burger");
  if (burger) burger.addEventListener("click", function () {
    var on = hdr.classList.toggle("menu-open"); burger.setAttribute("aria-expanded", on ? "true" : "false");
  });
  $$("[data-signup]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      var ch = $(".chooser"); if (!ch) return;
      e.preventDefault(); ch.classList.toggle("open");
      b.setAttribute("aria-expanded", ch.classList.contains("open") ? "true" : "false");
      if (ch.classList.contains("open")) { var a = $("a", ch); if (a) a.focus(); }
    });
  });

  /* ----- hero scene and glass windows follow the pointer ----- */
  if (fine && !reduced) {
    var scene = $(".scene");
    if (scene) {
      var hero = scene.closest(".hero") || scene;
      hero.addEventListener("pointermove", function (e) {
        var r = scene.getBoundingClientRect();
        scene.style.setProperty("--mx", Math.max(-1, Math.min(1, (e.clientX - r.left - r.width / 2) / r.width)).toFixed(3));
        scene.style.setProperty("--my", Math.max(-1, Math.min(1, (e.clientY - r.top - r.height / 2) / r.height)).toFixed(3));
      });
      hero.addEventListener("pointerleave", function () { scene.style.setProperty("--mx", 0); scene.style.setProperty("--my", 0); });
    }
    $$(".win[data-tilt]").forEach(function (w) {
      w.addEventListener("pointermove", function (e) {
        var r = w.getBoundingClientRect();
        w.style.setProperty("--tx", (((e.clientX - r.left) / r.width - .5) * 5).toFixed(2));
        w.style.setProperty("--ty", (((e.clientY - r.top) / r.height - .5) * -4).toFixed(2));
      });
      w.addEventListener("pointerleave", function () { w.style.setProperty("--tx", 0); w.style.setProperty("--ty", 0); });
    });
  }

  /* ----- the pulse thread: one line down the page, drawn as you scroll ----- */
  var main = $("main"), thread = $(".thread");
  var tLive, tLen = 0, tH = 0;
  function buildThread() {
    if (!thread || getComputedStyle(thread).display === "none") return;
    var beats = $$("[data-beat]", main); if (!beats.length) return;
    tH = main.scrollHeight;
    var wrap = main.querySelector(".wrap");
    var left = Math.max(8, (wrap ? wrap.getBoundingClientRect().left : 40) - 66);
    thread.style.left = left + "px"; thread.setAttribute("height", tH); thread.setAttribute("viewBox", "0 0 60 " + tH);
    var mTop = main.getBoundingClientRect().top + window.scrollY;
    var d = "M30,0", stops = "";
    beats.forEach(function (el) {
      var y = Math.round(el.getBoundingClientRect().top + window.scrollY - mTop + 46);
      d += " L30," + (y - 16) + " L30," + y + " L40," + (y + 9) + " L14," + (y + 24) + " L36," + (y + 36) + " L30," + (y + 44);
      var c = el.getAttribute("data-beat") === "founder" ? "#fe822d" : el.getAttribute("data-beat") === "investor" ? "#881bf5" : "#c24f9a";
      stops += '<stop offset="' + (y / tH).toFixed(4) + '" stop-color="' + c + '"/>';
    });
    d += " L30," + tH;
    thread.innerHTML = '<defs><linearGradient id="threadGrad" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="' + tH + '">' +
      '<stop offset="0" stop-color="#881bf5"/>' + stops + '</linearGradient></defs><path class="t-base" d="' + d + '"/><path class="t-live" d="' + d + '"/>';
    tLive = $(".t-live", thread); tLen = tLive.getTotalLength();
    tLive.style.strokeDasharray = tLen; drawThread();
  }
  function drawThread() {
    if (!tLive) return;
    var mTop = main.getBoundingClientRect().top;
    var p = reduced ? 1 : Math.max(0, Math.min(1, (-mTop + window.innerHeight * .62) / tH));
    tLive.style.strokeDashoffset = tLen * (1 - p);
  }

  /* ----- journey: founder / investor switch, pinned on wide screens ----- */
  var J = $("[data-journey]");
  var jState = { side: "founder", i: 0, pin: false };
  function jStages() { return $$('[data-stages="' + jState.side + '"] .stage', J); }
  function jRender() {
    J.setAttribute("data-side", jState.side);
    $$("[data-stages]", J).forEach(function (g) { g.hidden = g.getAttribute("data-stages") !== jState.side; });
    $$("[data-set-side]", J).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-set-side") === jState.side ? "true" : "false"); });
    var st = jStages(), steps = $(".steps", J);
    steps.innerHTML = "";
    st.forEach(function (s, k) {
      s.classList.toggle("on", k === jState.i);
      var b = document.createElement("button");
      b.type = "button"; b.setAttribute("role", "tab"); b.setAttribute("aria-selected", k === jState.i ? "true" : "false");
      b.innerHTML = "<i>" + (k + 1) + "</i>" + s.getAttribute("data-name");
      b.addEventListener("click", function () { jGo(k); });
      steps.appendChild(b);
    });
  }
  function jGo(k) {
    if (!jState.pin) return;
    var track = $(".journey-track", J), top = track.getBoundingClientRect().top + window.scrollY;
    var span = track.offsetHeight - window.innerHeight;
    window.scrollTo({ top: top - 84 + span * ((k + .5) / 5), behavior: reduced ? "auto" : "smooth" });
  }
  function jScroll() {
    if (!jState.pin) return;
    var track = $(".journey-track", J), r = track.getBoundingClientRect(), span = track.offsetHeight - window.innerHeight;
    var p = Math.max(0, Math.min(.999, (84 - r.top) / span));
    $(".progress i", J).style.width = (p * 100).toFixed(1) + "%";
    var k = Math.floor(p * 5);
    if (k !== jState.i) { jState.i = k; var st = jStages(), tabs = $$(".steps button", J);
      st.forEach(function (s, n) { s.classList.toggle("on", n === k); });
      tabs.forEach(function (t, n) { t.setAttribute("aria-selected", n === k ? "true" : "false"); }); }
  }
  function jMode() {
    var want = !reduced && window.innerWidth > 860 && window.innerHeight > 640;
    jState.pin = want; J.classList.toggle("js-pin", want); jRender(); jScroll();
  }
  if (J) {
    $$("[data-set-side]", J).forEach(function (b) {
      b.addEventListener("click", function () { jState.side = b.getAttribute("data-set-side"); jRender(); });
    });
    jMode();
  }

  /* ----- scattered documents settle into place when seen ----- */
  var scatter = $(".scatter");
  if (scatter && "IntersectionObserver" in window && !reduced) {
    new IntersectionObserver(function (es, o) { es.forEach(function (e) { if (e.isIntersecting) { scatter.classList.add("settled"); o.disconnect(); } }); }, { threshold: .55 }).observe(scatter);
  } else if (scatter) scatter.classList.add("settled");

  /* ----- data room permissions demo (local only: nothing is sent anywhere) ----- */
  var pd = $("#pd");
  if (pd) {
    var people = { daniel: { name: "Daniel Reyes", access: "view", nda: false, wm: false, code: false },
                   priya: { name: "Priya Nair", access: "download", nda: true, wm: true, code: false } };
    var cur = "daniel";
    function pRender() {
      var s = people[cur], v = $(".viewer", pd);
      $$("[data-rcp]", pd).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-rcp") === cur ? "true" : "false"); });
      $$("[data-access]", pd).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-access") === s.access ? "true" : "false"); });
      $$("[data-opt]", pd).forEach(function (b) { b.setAttribute("aria-checked", s[b.getAttribute("data-opt")] ? "true" : "false"); });
      $("[data-who]", pd).textContent = s.name;
      $('[data-act="comment"]', pd).classList.toggle("live", s.access !== "view");
      $('[data-act="download"]', pd).classList.toggle("live", s.access === "download");
      v.classList.toggle("wm", s.wm); $(".wm", v).textContent = s.name + " · 11 Dec 2026";
      v.classList.toggle("gated", s.nda || s.code);
      $(".gate", v).innerHTML = s.nda ? "Opens once the NDA is signed by both sides." + (s.code ? "<br>Then asks for " + s.name.split(" ")[0] + "’s 6-digit code." : "")
        : "Enter your 6-digit code to open<span class='code'><i></i><i></i><i></i><i></i><i></i><i></i></span>";
      $("[data-summary]", pd).textContent = s.name + " can " + (s.access === "view" ? "view only" : s.access === "comment" ? "view and comment" : "view, comment and download") +
        (s.nda ? ", after an NDA" : "") + (s.code ? ", with a code" : "") + (s.wm ? ", watermarked" : "") + ".";
    }
    pd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      if (b.hasAttribute("data-rcp")) cur = b.getAttribute("data-rcp");
      if (b.hasAttribute("data-access")) people[cur].access = b.getAttribute("data-access");
      if (b.hasAttribute("data-opt")) { var k = b.getAttribute("data-opt"); people[cur][k] = !people[cur][k]; }
      pRender();
    });
    pRender();
  }

  /* ----- pricing: monthly / annual ----- */
  $$("[data-bill]").forEach(function (b) {
    b.addEventListener("click", function () {
      var m = b.getAttribute("data-bill");
      $$("[data-bill]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      $$("[data-m]").forEach(function (el) { el.innerHTML = el.getAttribute(m === "y" ? "data-y" : "data-m"); });
    });
  });

  /* ----- product pages: section nav follows the scroll ----- */
  var subs = $$(".subnav a");
  function spy() {
    if (!subs.length) return;
    var best = subs[0];
    subs.forEach(function (a) { var t = $(a.getAttribute("href")); if (t && t.getBoundingClientRect().top < 220) best = a; });
    subs.forEach(function (a) { a.classList.toggle("on", a === best); });
  }

  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { drawThread(); jScroll(); spy(); ticking = false; });
  }, { passive: true });
  var rT; window.addEventListener("resize", function () { clearTimeout(rT); rT = setTimeout(function () { if (J) jMode(); buildThread(); }, 150); });
  window.addEventListener("load", function () { buildThread(); spy(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(buildThread);
})();
