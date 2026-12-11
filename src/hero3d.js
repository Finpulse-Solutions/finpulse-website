/* Home hero: the Finpulse mark as two real glass spheres (three.js).
   Loads after the headline is on screen. If WebGL, a wide screen or motion is not available,
   the CSS spheres already in the page stay as they are. */
(function () {
  "use strict";
  var host = document.querySelector(".scene");
  if (!host) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || window.innerWidth < 861) return;
  if (navigator.connection && navigator.connection.saveData) return;
  try { if (!document.createElement("canvas").getContext("webgl2")) return; } catch (e) { return; }
  /* The 3D library is only fetched on screens that will use it, and only once the page itself has loaded. */
  var me = document.currentScript, lib = me && me.src ? me.src.replace(/hero3d\.js.*$/, "three.min.js") : "three.min.js";
  function fetchLib() { var s = document.createElement("script"); s.src = lib; s.async = true; s.onload = start; document.head.appendChild(s); }
  function later() { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(fetchLib); }
  if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  function start() {
  if (!window.THREE) return;
  var T = window.THREE, canvas = document.createElement("canvas"), renderer;
  canvas.className = "gl"; canvas.setAttribute("aria-hidden", "true");
  try { renderer = new T.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true, powerPreference: "high-performance" }); }
  catch (e) { return; }
  if (!renderer.capabilities.isWebGL2) return;
  host.insertBefore(canvas, host.firstChild);
  renderer.outputEncoding = T.sRGBEncoding;
  renderer.toneMapping = T.NoToneMapping;
  renderer.setClearColor(0x000000, 0);

  var W = 6.6, H = 4.7, PAD = 1.28;                      /* world units: the 660 x 470 art box, with room to move */
  var cam = new T.PerspectiveCamera(30, W / H, 0.1, 60);
  cam.position.set(0, 0, (H * PAD / 2) / Math.tan(T.MathUtils.degToRad(15)));
  var scene = new T.Scene(), rig = new T.Group(); scene.add(rig);

  /* --- a small studio to reflect: soft daylight, a warm side and a violet side --- */
  function gradientTexture(stops, w, h, radial) {
    var c = document.createElement("canvas"); c.width = w; c.height = h; var g = c.getContext("2d");
    var gr = radial ? g.createRadialGradient(w * radial[0], h * radial[1], 0, w * radial[0], h * radial[1], w * radial[2]) : g.createLinearGradient(0, 0, 0, h);
    stops.forEach(function (s) { gr.addColorStop(s[0], s[1]); }); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    var t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; return t;
  }
  var studio = new T.Scene();
  studio.add(new T.Mesh(new T.SphereGeometry(20, 32, 16), new T.MeshBasicMaterial({ side: T.BackSide,
    map: gradientTexture([[0, "#ffffff"], [0.42, "#efe6ff"], [0.62, "#d9c6fb"], [1, "#6f4bb0"]], 16, 256) })));
  [[0, 9, 4, 12, 5, 0xffffff, 3.2], [-10, 2, 6, 3, 9, 0xfff1e2, 2.2], [10, 3, 2, 3, 8, 0xe9dcff, 2.0], [6, -6, 8, 6, 2, 0xffb37a, 1.3], [-7, -5, 7, 5, 2, 0xb98cff, 1.2]]
    .forEach(function (p) {
      var m = new T.Mesh(new T.PlaneGeometry(p[3], p[4]), new T.MeshBasicMaterial({ color: new T.Color(p[5]).multiplyScalar(p[6]), side: T.DoubleSide }));
      m.position.set(p[0], p[1], p[2]); m.lookAt(0, 0, 0); studio.add(m);
    });
  var pmrem = new T.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(studio, 0.03).texture; pmrem.dispose();

  /* --- what the glass bends: the page's own light, and two product cards behind the spheres --- */
  var back = new T.Mesh(new T.PlaneGeometry(26, 18), new T.MeshBasicMaterial({ toneMapped: false,
    map: gradientTexture([[0, "#fff3e6"], [0.35, "#f9f6fe"], [1, "#f2edfa"]], 256, 256, [0.78, 0.2, 0.9]) }));
  back.position.z = -6; scene.add(back);
  function cardTexture(accent, draw) {
    var c = document.createElement("canvas"); c.width = 512; c.height = 320; var g = c.getContext("2d");
    g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(0, 0, 512, 320, 40); g.fill();
    g.fillStyle = "#e9e1f6"; [[40, 44, 220], [40, 84, 150]].forEach(function (b) { g.beginPath(); g.roundRect(b[0], b[1], b[2], 18, 9); g.fill(); });
    draw(g, accent);
    var t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; t.anisotropy = 4; return t;
  }
  function card(tex, x, y, z, rz, w) {
    var m = new T.Mesh(new T.PlaneGeometry(w, w * 0.625), new T.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false }));
    m.position.set(x, y, z); m.rotation.z = rz; rig.add(m); return m;
  }
  if (!CanvasRenderingContext2D.prototype.roundRect) CanvasRenderingContext2D.prototype.roundRect = function (x, y, w, h) { this.rect(x, y, w, h); };
  var cardA = card(cardTexture("#881bf5", function (g, a) {
    g.fillStyle = a; [150, 205, 260].forEach(function (y, i) { g.globalAlpha = 1 - i * 0.28; g.beginPath(); g.roundRect(40, y, 300 - i * 50, 30, 15); g.fill(); }); g.globalAlpha = 1;
    g.font = "600 64px Sora, sans-serif"; g.fillText("86%", 350, 110);
  }), -1.75, 0.95, -1.5, 0.1, 1.7);
  var cardB = card(cardTexture("#fe822d", function (g, a) {
    g.strokeStyle = "#f0ebf8"; g.lineWidth = 26; g.beginPath(); g.arc(400, 190, 74, 0, 6.3); g.stroke();
    g.strokeStyle = a; g.lineCap = "round"; g.beginPath(); g.arc(400, 190, 74, -1.57, 3.58); g.stroke();
    g.fillStyle = a; [150, 205].forEach(function (y, i) { g.beginPath(); g.roundRect(40, y, 230 - i * 60, 30, 15); g.fill(); });
  }), 2.35, -0.3, -0.9, -0.08, 0.95);

  /* --- the two spheres: clear glass shells around a core of brand colour --- */
  function orb(r, colour, deep, tint) {
    var g = new T.Group();
    var shell = new T.Mesh(new T.SphereGeometry(r, 96, 64), new T.MeshPhysicalMaterial({
      color: 0xffffff, transmission: 1, thickness: r * 1.3, ior: 1.42, roughness: 0.03, metalness: 0,
      attenuationColor: new T.Color(tint), attenuationDistance: r * 0.95, clearcoat: 1, clearcoatRoughness: 0.03,
      envMapIntensity: 0.9, specularIntensity: 1 }));
    var core = new T.Mesh(new T.SphereGeometry(r * 0.64, 64, 48), new T.MeshStandardMaterial({
      color: colour, roughness: 0.5, metalness: 0, emissive: new T.Color(deep), emissiveIntensity: 0.6, envMapIntensity: 0.3 }));
    g.add(core); g.add(shell); rig.add(g); return g;
  }
  var P = orb(2.2, 0x881bf5, 0x881bf5, 0x9a3dff), O = orb(1.2, 0xfe822d, 0xfe822d, 0xff9140);
  var HOME_P = new T.Vector3(-1.1, 0, 0), HOME_O = new T.Vector3(2.1, 0, 0.35);
  scene.add(new T.HemisphereLight(0xffffff, 0xcdb7ff, 0.35));
  var key = new T.DirectionalLight(0xffffff, 0.7); key.position.set(-4, 6, 8); scene.add(key);

  /* --- the pulse line, standing just in front of where the spheres meet --- */
  var pts = [[308, 235], [385, 235], [405, 183], [440, 285], [463, 235], [503, 235]].map(function (p) {
    return new T.Vector3((p[0] - 330) / 100, -(p[1] - 235) / 100, 2.32); });
  var path = new T.CurvePath();
  for (var i = 0; i < pts.length - 1; i++) path.add(new T.LineCurve3(pts[i], pts[i + 1]));
  var SEG = 260, tubeG = new T.TubeGeometry(path, SEG, 0.075, 14, false), IDX = tubeG.index.count;
  var white = new T.MeshBasicMaterial({ color: 0xffffff, toneMapped: false });
  var tube = new T.Mesh(tubeG, white); rig.add(tube);
  var joints = pts.map(function (p) { var s = new T.Mesh(new T.SphereGeometry(0.075, 16, 12), white); s.position.copy(p); rig.add(s); return s; });
  var lens = path.getCurveLengths(), total = lens[lens.length - 1];
  var jointAt = pts.map(function (p, k) { return k === 0 ? 0 : lens[k - 1] / total; });
  function glowTexture() {
    return gradientTexture([[0, "rgba(255,255,255,1)"], [0.25, "rgba(255,220,180,.75)"], [1, "rgba(255,180,120,0)"]], 128, 128, [0.5, 0.5, 0.5]);
  }
  var spark = new T.Sprite(new T.SpriteMaterial({ map: glowTexture(), transparent: true, depthTest: false, blending: T.AdditiveBlending, toneMapped: false }));
  spark.scale.set(0.9, 0.9, 1); spark.visible = false; rig.add(spark);

  /* --- timing: the same beats as the CSS version, so the hand-over is seamless --- */
  function clamp(x) { return Math.max(0, Math.min(1, x)); }
  function outExpo(x) { return x >= 1 ? 1 : 1 - Math.pow(2, -9 * x); }
  function outBack(x) { var c = 1.35, y = x - 1; return 1 + (c + 1) * y * y * y + c * y * y; }
  function beatAt(u) { return u < 0.06 ? u / 0.06 : u < 0.12 ? 1 - (u - 0.06) / 0.06 : u < 0.18 ? (u - 0.12) / 0.06 * 0.62 : u < 0.24 ? (1 - (u - 0.18) / 0.06) * 0.62 : 0; }
  var PERIOD = 4.6, START = 2.4, mx = 0, my = 0, shown = false, running = true;

  function frame(now) {
    if (!running) return;
    requestAnimationFrame(frame);
    var t = now / 1000;
    var a = outExpo(clamp(t / 1.0)), b = clamp((t - 0.45) / 0.9), bo = b <= 0 ? 0 : outBack(b), d = clamp((t - 1.15) / 0.7);
    d = d * d * (3 - 2 * d);
    var u = t > START ? ((t - START) % PERIOD) / PERIOD : 1, k = t > START ? beatAt(u) : 0;
    P.position.set(HOME_P.x - (1 - a) * 3.6, HOME_P.y - (1 - a) * 0.3 + Math.sin(t * 0.7) * 0.045 * a, HOME_P.z);
    P.scale.setScalar((0.5 + 0.5 * a) * (1 + k * 0.03)); P.rotation.z = (1 - a) * 1.2; P.rotation.y = t * 0.08;
    O.visible = b > 0;
    O.position.set(HOME_O.x + (1 - bo) * 3.4, HOME_O.y + (1 - bo) * 1.1 + Math.sin(t * 0.85 + 1.4) * 0.05 * b, HOME_O.z);
    O.scale.setScalar(Math.max(0.01, 0.35 + 0.65 * bo) * (1 + k * 0.045)); O.rotation.y = -t * 0.11;
    tubeG.setDrawRange(0, Math.floor(SEG * d) * (IDX / SEG)); tube.visible = d > 0;
    joints.forEach(function (j, n) { j.visible = d >= jointAt[n] && d > 0; });
    if (t > START && u < 0.3) { spark.visible = true; spark.position.copy(path.getPointAt(clamp(u / 0.26))); spark.position.z += 0.06;
      spark.material.opacity = u < 0.03 ? u / 0.03 : u > 0.24 ? clamp((0.3 - u) / 0.06) : 1; } else spark.visible = false;
    var cs = host.style; mx += ((parseFloat(cs.getPropertyValue("--mx")) || 0) - mx) * 0.06; my += ((parseFloat(cs.getPropertyValue("--my")) || 0) - my) * 0.06;
    rig.rotation.y = mx * 0.22; rig.rotation.x = my * 0.16;
    cardA.position.x = -1.75 - mx * 0.3; cardB.position.x = 2.35 - mx * 0.2;
    renderer.render(scene, cam);
    if (!shown) { shown = true; host.classList.add("gl-on"); }
  }
  function size() {
    var w = host.clientWidth, h = host.clientHeight;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w * PAD, h * PAD, false);
  }
  size(); window.addEventListener("resize", size);
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) {
    var on = es[0].isIntersecting; if (on && !running) { running = true; requestAnimationFrame(frame); } else if (!on) running = false;
  }).observe(host);
  document.addEventListener("visibilitychange", function () { if (document.hidden) running = false; else if (!running) { running = true; requestAnimationFrame(frame); } });
  canvas.addEventListener("webglcontextlost", function () { running = false; host.classList.remove("gl-on"); });
  requestAnimationFrame(frame);
  }
})();
