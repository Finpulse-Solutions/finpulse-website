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
    if (open) { $(".nav-btn", open).focus(); closeAll(); return; }
    if ($(".chooser.open")) { chooser(false); $("[data-signup]").focus(); return; }
    if (hdr && hdr.classList.contains("menu-open")) { menu(false); burger.focus(); }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav")) closeAll();
    if (!e.target.closest(".signup-wrap")) chooser(false);
    if (hdr && hdr.classList.contains("menu-open") && !e.target.closest(".hdr")) menu(false);
  });
  var burger = $(".burger");
  function menu(on) { hdr.classList.toggle("menu-open", on); burger.setAttribute("aria-expanded", on ? "true" : "false"); if (!on) closeAll(); }
  if (burger) burger.addEventListener("click", function () { menu(!hdr.classList.contains("menu-open")); });
  /* the sign-up chooser: its open state and its button always say the same thing */
  function chooser(on) {
    var ch = $(".chooser"); if (!ch) return;
    ch.classList.toggle("open", on);
    $$("[data-signup]").forEach(function (b) { b.setAttribute("aria-expanded", on ? "true" : "false"); });
  }
  $$("[data-signup]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      var ch = $(".chooser"); if (!ch) return;
      e.preventDefault(); chooser(!ch.classList.contains("open"));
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

  /* ----- journey: a role switch and five stage tabs. Any stage, any order; nothing is tied to scrolling. ----- */
  var J = $("[data-journey]");
  var jState = { side: "founder", i: 0 };
  function jStages() { return $$('[data-stages="' + jState.side + '"] .stage', J); }
  function jRender(focus) {
    J.setAttribute("data-side", jState.side);
    $$("[data-stages]", J).forEach(function (g) { g.hidden = g.getAttribute("data-stages") !== jState.side; });
    $$("[data-set-side]", J).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-set-side") === jState.side ? "true" : "false"); });
    var st = jStages(), steps = $(".steps", J);
    steps.innerHTML = "";
    $$(".stage.on", J).forEach(function (x) { x.classList.remove("on"); });
    st.forEach(function (s, k) {
      var on = k === jState.i;
      s.classList.toggle("on", on); s.setAttribute("role", "tabpanel"); s.setAttribute("aria-labelledby", s.id + "-tab"); s.tabIndex = on ? 0 : -1;
      var b = document.createElement("button");
      b.type = "button"; b.id = s.id + "-tab"; b.setAttribute("role", "tab"); b.setAttribute("aria-controls", s.id);
      b.setAttribute("aria-selected", on ? "true" : "false"); b.tabIndex = on ? 0 : -1;
      b.innerHTML = "<i>" + (k + 1) + "</i><span>" + s.getAttribute("data-name") + "</span>";
      b.addEventListener("click", function () { jState.i = k; jRender(true); });
      steps.appendChild(b);
      if (on && focus) { b.focus({ preventScroll: true }); if (b.scrollIntoView) b.scrollIntoView({ block: "nearest", inline: "center" }); }
    });
    var prev = $("[data-jprev]", J), next = $("[data-jnext]", J);
    prev.disabled = jState.i === 0; next.disabled = jState.i === st.length - 1;
    next.textContent = next.disabled ? "Last stage" : "Next: " + st[jState.i + 1].getAttribute("data-name");
    prev.textContent = prev.disabled ? "First stage" : "Back: " + st[jState.i - 1].getAttribute("data-name");
  }
  function jStep(d, focus) {
    var n = jStages().length; jState.i = Math.max(0, Math.min(n - 1, jState.i + d)); jRender(focus);
    var bar = $(".jbar", J), top = bar.getBoundingClientRect().top;
    if (top < 0 || top > window.innerHeight * .5) window.scrollTo({ top: window.scrollY + J.getBoundingClientRect().top - 70, behavior: reduced ? "auto" : "smooth" });
  }
  if (J) {
    J.classList.add("js-tabs");
    $$("[data-set-side]", J).forEach(function (b) {
      b.addEventListener("click", function () { jState.side = b.getAttribute("data-set-side"); jRender(); });
    });
    $(".steps", J).addEventListener("keydown", function (e) {
      var n = jStages().length, i = jState.i;
      if (e.key === "ArrowRight" || e.key === "ArrowDown") i = (i + 1) % n;
      else if (e.key === "ArrowLeft" || e.key === "ArrowUp") i = (i + n - 1) % n;
      else if (e.key === "Home") i = 0; else if (e.key === "End") i = n - 1; else return;
      e.preventDefault(); jState.i = i; jRender(true);
    });
    $("[data-jprev]", J).addEventListener("click", function () { jStep(-1); });
    $("[data-jnext]", J).addEventListener("click", function () { jStep(1); });
    jRender();
  }

  /* ----- scattered documents settle into place when seen ----- */
  var scatter = $(".scatter");
  if (scatter && "IntersectionObserver" in window && !reduced && window.innerWidth > 700) {
    new IntersectionObserver(function (es, o) { es.forEach(function (e) { if (e.isIntersecting) { scatter.classList.add("settled"); o.disconnect(); } }); }, { threshold: .55 }).observe(scatter);
  } else if (scatter) scatter.classList.add("settled");

  /* ----- data room permissions demo (local only: nothing is sent anywhere) ----- */
  function pdInit(pd) {
    var people = { daniel: { name: "Daniel Reyes", access: "none", nda: false, wm: false, code: false },
                   priya: { name: "Priya Nair", access: "download", nda: true, wm: true, code: false } };
    var cur = "daniel";
    function pRender() {
      var s = people[cur], v = $(".viewer", pd), first = s.name.split(" ")[0], none = s.access === "none";
      $$("[data-rcp]", pd).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-rcp") === cur ? "true" : "false"); });
      $$("[data-access]", pd).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-access") === s.access ? "true" : "false"); });
      $$("[data-opt]", pd).forEach(function (b) { b.setAttribute("aria-checked", s[b.getAttribute("data-opt")] ? "true" : "false"); b.disabled = none; });
      $("[data-who]", pd).textContent = s.name; $("[data-first]", pd).textContent = first;
      v.classList.toggle("private", none);
      $('[data-act="view"]', pd).classList.toggle("live", !none);
      $('[data-act="comment"]', pd).classList.toggle("live", s.access === "comment" || s.access === "download");
      $('[data-act="download"]', pd).classList.toggle("live", s.access === "download");
      v.classList.toggle("wm", s.wm && !none); $(".wm", v).textContent = s.name + " · 11 Dec 2026";
      v.classList.toggle("gated", !none && (s.nda || s.code));
      $(".gate", v).innerHTML = s.nda ? "Opens once the NDA is signed by both sides." + (s.code ? "<br>Then asks for " + first + "’s 6-digit code." : "")
        : "Enter your 6-digit code to open<span class='code'><i></i><i></i><i></i><i></i><i></i><i></i></span>";
      $("[data-summary]", pd).textContent = none ? s.name + " has no access. The file is private to you." :
        s.name + " can " + (s.access === "view" ? "view only" : s.access === "comment" ? "view and comment" : "view, comment and download") +
        (s.nda ? ", after an NDA" : "") + (s.code ? ", with a code" : "") + (s.wm ? ", watermarked" : "") + ".";
    }
    pd.addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b || b.hasAttribute("data-reset")) return;
      if (b.hasAttribute("data-rcp")) cur = b.getAttribute("data-rcp");
      if (b.hasAttribute("data-access")) people[cur].access = b.getAttribute("data-access");
      if (b.hasAttribute("data-opt")) { var k = b.getAttribute("data-opt"); people[cur][k] = !people[cur][k]; }
      pRender();
    });
    pRender();
  }
  /* live.js (loaded after this file) owns the Reset behaviour shared by every demo */
  window.addEventListener("DOMContentLoaded", function () { if (window.fpDemo) window.fpDemo("#pd", pdInit); else if ($("#pd")) pdInit($("#pd")); });

  /* ----- pricing: monthly / annual. The plan buttons carry the period chosen into sign-up. ----- */
  $$("[data-bill]").forEach(function (b) {
    b.addEventListener("click", function () {
      var m = b.getAttribute("data-bill");
      $$("[data-bill]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      $$("[data-m]").forEach(function (el) { el.innerHTML = el.getAttribute(m === "y" ? "data-y" : "data-m"); });
      $$("[data-plan-link]").forEach(function (a) { a.href = a.href.replace(/interval%3D\w+/, "interval%3D" + (m === "y" ? "year" : "month")); });
    });
  });
  /* on a phone the comparison shows one plan at a time */
  $$("[data-cmp]").forEach(function (b) {
    b.addEventListener("click", function () {
      $$("[data-cmp]").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      $("table.cmp").setAttribute("data-show", b.getAttribute("data-cmp"));
    });
  });

  /* ----- phone: long lists fold shut and side-by-side sets become a row to swipe; desktop keeps everything open ----- */
  if (window.innerWidth <= 700) {
    $$("details.fold-m").forEach(function (d) { d.open = false; });
    $$(".swipe").forEach(function (r) {
      r.tabIndex = 0;
      var kids = [].slice.call(r.children); if (kids.length < 2) return;
      var dots = document.createElement("div"); dots.className = "swipe-dots"; dots.setAttribute("aria-hidden", "true");
      dots.innerHTML = kids.map(function () { return "<i></i>"; }).join("") + "<span></span>";
      r.parentNode.insertBefore(dots, r.nextSibling);
      var mark = function () {
        var at = 0, end = r.scrollLeft + r.clientWidth >= r.scrollWidth - 4;
        kids.forEach(function (k, i) { if (k.offsetLeft - r.offsetLeft <= r.scrollLeft + r.clientWidth * .3) at = i; });
        if (end) at = kids.length - 1;
        [].forEach.call(dots.children, function (d, i) { d.classList.toggle("on", i === at); });
        dots.lastChild.textContent = (at + 1) + " of " + kids.length;
      };
      var tick = 0; r.addEventListener("scroll", function () { if (!tick) tick = requestAnimationFrame(function () { tick = 0; mark(); }); }, { passive: true });
      mark();
    });
  }

  /* ----- features directory: search by word, filter by side ----- */
  var dir = $("[data-dir]");
  if (dir) {
    var q = $("input", dir), whoSel = "all";
    var dFilter = function () {
      var words = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean), any = false;
      $$(".dir-group").forEach(function (g) {
        var shown = 0;
        $$("li", g).forEach(function (li) {
          var k = li.getAttribute("data-k"), w = li.getAttribute("data-who");
          var ok = (whoSel === "all" || w === whoSel || w === "both") && words.every(function (x) { return k.indexOf(x) > -1; });
          li.hidden = !ok; if (ok) shown++;
        });
        g.hidden = !shown; if (shown) any = true;
      });
      $(".dir-none").hidden = any;
    };
    q.addEventListener("input", dFilter);
    $$("[data-dir-who]", dir).forEach(function (b) {
      b.addEventListener("click", function () {
        whoSel = b.getAttribute("data-dir-who");
        $$("[data-dir-who]", dir).forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        dFilter();
      });
    });
  }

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
    requestAnimationFrame(function () { drawThread(); spy(); ticking = false; });
  }, { passive: true });
  var rT; window.addEventListener("resize", function () { clearTimeout(rT); rT = setTimeout(buildThread, 150); });
  window.addEventListener("load", function () { buildThread(); spy(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(buildThread);
})();
