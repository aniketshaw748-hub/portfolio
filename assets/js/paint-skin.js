/* paint-skin.js: paints the page's surfaces stroke by stroke, the way the code paintings are made.
   Every stroke is a curved, tapered dab built from separate bristles that carry slightly different paint.
   Nothing here changes the layout: each painting is a canvas behind or inside an existing element.
   Art direction (Fable): dusk over a poppy field. Cool night above, one veiled warm light, flowers catching it low.

   PaintSkin.dusk(el, {seed, light})      the films page opening: clouds, a moon-glow, grass and poppies at the corners
   PaintSkin.meadow(el, {seed, horizon})  a quiet section ground: faint sky top right, a few poppies (or an amber horizon)
   PaintSkin.frame1(el, {thick, colour})  one loaded brush stroke per edge of a panel (used twice: rest and hover)
   Used by films.html and the résumé pages; canvases carry the class .paint-cv.                                    */
(function () {
  "use strict";
  var DPR = Math.min(window.devicePixelRatio || 1, 1.5);

  function rng(seed) { var s = seed >>> 0 || 1; return function () { s = (s + 0x6D2B79F5) | 0; var t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function ss(a, b, x) { var t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  function rgb(c, f) { return "rgb(" + Math.round(Math.min(255, c[0] * f)) + "," + Math.round(Math.min(255, c[1] * f)) + "," + Math.round(Math.min(255, c[2] * f)) + ")"; }

  /* One stroke: a quadratic centreline, `n` bristles across its width, each with its own paint, alpha,
     start and end (so the ends taper and run dry), over a soft underpaint. */
  function stroke(ctx, R, x, y, ang, len, wid, curv, col, opt) {
    opt = opt || {};
    var c = Math.cos(ang), s = Math.sin(ang), nx = -s, ny = c;
    var x0 = x - c * len / 2, y0 = y - s * len / 2, x2 = x + c * len / 2, y2 = y + s * len / 2;
    var x1 = x + nx * curv * len, y1 = y + ny * curv * len;
    function pt(t, off) {
      var u = 1 - t, px = u * u * x0 + 2 * u * t * x1 + t * t * x2, py = u * u * y0 + 2 * u * t * y1 + t * t * y2;
      var tx = 2 * u * (x1 - x0) + 2 * t * (x2 - x1), ty = 2 * u * (y1 - y0) + 2 * t * (y2 - y1), d = Math.hypot(tx, ty) || 1;
      var taper = Math.sin(Math.PI * (0.12 + 0.76 * t));          // the dab is fattest in the middle
      return [px - ty / d * off * taper, py + tx / d * off * taper];
    }
    var n = opt.n || Math.max(4, Math.min(12, Math.round(wid / 2.4))), base = opt.alpha || 1;
    ctx.lineCap = "round";
    ctx.globalAlpha = 0.42 * base; ctx.strokeStyle = rgb(col, 0.86); ctx.lineWidth = wid * 0.8;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo(x1, y1, x2, y2); ctx.stroke();
    for (var b = 0; b < n; b++) {
      var off = (b / (n - 1) - 0.5) * wid + (R() - 0.5) * wid / n, t0 = R() * 0.16, t1 = 1 - R() * 0.22;
      ctx.globalAlpha = (0.4 + R() * 0.55) * base;
      ctx.strokeStyle = rgb(col, 0.78 + R() * 0.5);
      ctx.lineWidth = Math.max(0.7, wid / n * (0.9 + R() * 1.1));
      // dry brush: bristles break up as the paint runs out
      ctx.setLineDash(opt.dry && R() < opt.dry ? [4 + R() * len * 0.3, 2 + R() * len * 0.12] : []);
      ctx.beginPath();
      for (var k = 0; k <= 8; k++) { var p = pt(t0 + (t1 - t0) * k / 8, off); if (k) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); }
      ctx.stroke();
    }
    ctx.setLineDash([]);
  }

  function canvasFor(el, bleed, z) {
    var cv = document.createElement("canvas");          // offset sizes, not the bounding box: panels are rotated
    cv.className = "paint-cv"; cv.setAttribute("aria-hidden", "true");
    var w = Math.ceil(el.offsetWidth + bleed * 2), h = Math.ceil(el.offsetHeight + bleed * 2);
    cv.width = Math.round(w * DPR); cv.height = Math.round(h * DPR);
    cv.style.cssText = "position:absolute;left:" + (-bleed) + "px;top:" + (-bleed) + "px;width:" + w + "px;height:" + h + "px;pointer-events:none;z-index:" + z + ";";
    var ctx = cv.getContext("2d"); ctx.scale(DPR, DPR);
    return { cv: cv, ctx: ctx, w: w, h: h };
  }

  /* ---------- v4 (Fable's art direction): dusk over a poppy field ----------
     Cool night above, one veiled warm light, flowers catching it low. Red stays under 6% of the screen. */
  var V4 = { ground: [14, 16, 22], slate: [43, 58, 82], mauve: [90, 63, 92], plum: [42, 31, 51], cream: [243, 217, 168],
    amber: [233, 184, 114], vermilion: [232, 85, 58], poppyShade: [142, 42, 34], grass: [30, 42, 38], ink: [241, 230, 210] };

  function clouds(ctx, R, W, H, o) {          // broad, near-horizontal, gently arcing cloud strokes, low density
    var n = Math.round(W * H * o.density / 10000);
    for (var i = 0; i < n; i++) {
      var u = o.u0 + R() * (o.u1 - o.u0), v = o.v0 + Math.pow(R(), o.bias || 1) * (o.v1 - o.v0);
      var lit = o.light ? Math.max(0, 1 - Math.hypot((u - o.light[0]) * (W / H), v - o.light[1]) / 0.45) : 0;
      var col = mix(mix(V4.slate, V4.mauve, R()), V4.amber, lit * lit * 0.7);
      stroke(ctx, R, u * W, v * H, (R() - 0.5) * 0.12, 140 + R() * 120, 20 + R() * 20, (R() - 0.5) * 0.16, col,
        { alpha: (0.35 + R() * 0.15) * o.alpha * (1 - ss(o.fadeAt || 0.6, 1, v)) });
    }
  }
  function glow(ctx, W, H, x, y, r) {          // a veiled moon-glow bleeding amber into the cloud
    var g = ctx.createRadialGradient(x, y, 0, x, y, r * 3.2);
    g.addColorStop(0, "rgba(243,217,168,.55)"); g.addColorStop(0.22, "rgba(243,217,168,.32)");
    g.addColorStop(0.5, "rgba(233,184,114,.12)"); g.addColorStop(1, "rgba(233,184,114,0)");
    ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }
  /* One poppy: a stem, then three petal dabs fanned round a cup, then a dark heart. Far flowers are smaller and darker. */
  // One poppy as the reference paints it: two to four loose, overlapping dabs, wider than tall, no outline or stem.
  function poppy(ctx, R, x, y, s, lit) {
    var k = 2 + Math.floor(R() * 3);
    for (var i = 0; i < k; i++) {
      var col = mix(V4.poppyShade, mix(V4.vermilion, V4.amber, R() * 0.2), lit * (0.45 + R() * 0.55));
      stroke(ctx, R, x + (R() - 0.5) * s * 0.9, y + (R() - 0.5) * s * 0.4, (R() - 0.5) * 0.7, s * (0.9 + R() * 0.7), s * (0.45 + R() * 0.35),
        (R() - 0.5) * 0.5, col, { n: 6, alpha: 0.7 + R() * 0.25, dry: 0.25 });
    }
  }
  function poppies(ctx, R, W, H, o) {          // a few poppies along the bottom, dense at the corners, gone in the middle
    var top = H * (1 - o.band), pts = [];
    for (var i = 0; i < o.count; i++) {
      var u = R(), v = top + Math.pow(R(), 0.8) * (H - top), edge = Math.abs(u - 0.5) * 2;
      if (o.only === "right" && u < 0.55) continue;
      if (R() > Math.pow(edge, o.spread || 2.2)) continue;
      pts.push([u, v]);
    }
    pts.sort(function (a, b) { return a[1] - b[1]; });   // back to front
    pts.forEach(function (p) {
      var depth = (p[1] - top) / (H - top);               // 0 = far, 1 = near
      poppy(ctx, R, p[0] * W, p[1], 7 + depth * 15 + R() * 4, 0.35 + depth * 0.65);
    });
    var g = ctx.createLinearGradient(0, H - 70, 0, H);    // footer text reads over a darker strip
    g.addColorStop(0, "rgba(14,16,22,0)"); g.addColorStop(1, "rgba(14,16,22,.72)");
    ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.fillRect(0, H - 70, W, 70);
  }
  function grass(ctx, R, W, H, band) {
    var top = H * (1 - band);
    for (var x = -20; x < W + 20; x += 9) stroke(ctx, R, x + R() * 8, top + R() * (H - top), -1.45 + (R() - 0.5) * 0.5, 18 + R() * 30, 3 + R() * 3, (R() - 0.5) * 0.3,
      mix(V4.grass, V4.plum, R() * 0.5), { alpha: 0.6, n: 3 });
  }
  function vignette(ctx, W, H, k) {
    var g = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.35, W / 2, H / 2, Math.hypot(W, H) * 0.6);
    g.addColorStop(0, "rgba(14,16,22,0)"); g.addColorStop(1, "rgba(14,16,22," + k + ")");
    ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }
  function mount(el, P) {
    if (getComputedStyle(el).position === "static") el.style.position = "relative";
    el.insertBefore(P.cv, el.firstChild); return P.cv;
  }

  function dusk(el, opt) {
    opt = opt || {};
    var P = canvasFor(el, 0, -1), ctx = P.ctx, W = P.w, H = P.h, R = rng(opt.seed || 3), light = opt.light || [0.86, 0.22];
    var g = ctx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, "rgb(14,16,22)"); g.addColorStop(0.35, "rgb(24,26,38)"); g.addColorStop(0.7, "rgb(20,19,29)"); g.addColorStop(1, "rgb(14,16,22)");
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    clouds(ctx, R, W, H, { density: 0.55, u0: -0.1, u1: 1.1, v0: 0.06, v1: 0.62, alpha: 1, light: light, bias: 1.2 });
    glow(ctx, W, H, light[0] * W, light[1] * H, Math.min(75, W * 0.06));
    clouds(ctx, R, W, H, { density: 0.12, u0: light[0] - 0.2, u1: light[0] + 0.2, v0: light[1] - 0.12, v1: light[1] + 0.12, alpha: 0.8, light: light });
    grass(ctx, R, W, H, 0.16);
    poppies(ctx, R, W, H, { band: 0.15, count: Math.round(W * 0.5) });
    var top = ctx.createLinearGradient(0, 0, 0, 90);            // keep the nav clean
    top.addColorStop(0, "rgba(14,16,22,1)"); top.addColorStop(1, "rgba(14,16,22,0)");
    ctx.fillStyle = top; ctx.fillRect(0, 0, W, 90);
    vignette(ctx, W, H, 0.2);
    return mount(el, P);
  }

  /* About / Contact: flat ground, faint sky top right, a few poppies; Contact also ends on an amber horizon. */
  function meadow(el, opt) {
    opt = opt || {};
    var P = canvasFor(el, 0, -1), ctx = P.ctx, W = P.w, H = P.h, R = rng(opt.seed || 9);
    ctx.fillStyle = "rgb(14,16,22)"; ctx.fillRect(0, 0, W, H);
    clouds(ctx, R, W, H, { density: 0.18, u0: 0.55, u1: 1.1, v0: 0.02, v1: 0.3, alpha: 0.4, fadeAt: 0.2 });
    if (opt.horizon) {
      // the field keeps a fixed height (at most 170px) so a tall page (a résumé) gets the same strip, not a wall of flowers
      var band = Math.min(0.15, 170 / H), y = H * (1 - band) - 10, g = ctx.createLinearGradient(0, y - 70, 0, y + 30);
      g.addColorStop(0, "rgba(233,184,114,0)"); g.addColorStop(0.75, "rgba(233,184,114,.22)"); g.addColorStop(1, "rgba(243,217,168,.05)");
      ctx.fillStyle = g; ctx.fillRect(0, y - 70, W, 100);
      clouds(ctx, R, W, H, { density: 0.1 * Math.min(1, 900 / H), u0: -0.1, u1: 1.1, v0: (y - 90) / H, v1: y / H, alpha: 0.9, light: [0.7, y / H], fadeAt: 2 });
      grass(ctx, R, W, H, band);
      poppies(ctx, R, W, H, { band: band, count: Math.round(W * 0.55), spread: 1.4 });
    } else {
      poppies(ctx, R, W, H, { band: 0.12, count: Math.round(W * 0.2), only: "right", spread: 2.6 });
    }
    vignette(ctx, W, H, 0.2);
    return mount(el, P);
  }

  /* A document page (the résumés): a sky band at the top and a meadow band at the very bottom, both in pixels,
     with clean ground between them, so paint never sits behind text. The page keeps its bottom padding clear for
     the meadow (see resume.css). */
  function page(el, opt) {
    opt = opt || {};
    var P = canvasFor(el, 0, -1), ctx = P.ctx, W = P.w, H = P.h, R = rng(opt.seed || 21);
    var sky = opt.sky || 420, mead = opt.meadow || 300, glowX = W * 0.82, glowY = Math.min(120, sky * 0.3);
    ctx.fillStyle = "rgb(14,16,22)"; ctx.fillRect(0, 0, W, H);
    // sky: clouds fade out before the band ends, then a veiled moon-glow
    clouds(ctx, R, W, sky, { density: 0.5, u0: -0.1, u1: 1.1, v0: 0.05, v1: 0.75, alpha: 0.9, light: [0.82, glowY / sky], fadeAt: 0.45 });
    var g = ctx.createRadialGradient(glowX, glowY, 0, glowX, glowY, Math.min(240, W * 0.3));
    g.addColorStop(0, "rgba(241,230,210,.14)"); g.addColorStop(1, "rgba(241,230,210,0)");
    ctx.globalAlpha = 1; ctx.fillStyle = g; ctx.fillRect(0, 0, W, sky);
    // meadow: amber horizon strokes on its top edge, then grass and poppies, all inside the band
    ctx.save(); ctx.translate(0, H - mead);
    var top = 0, hz = ctx.createLinearGradient(0, top, 0, top + 60);
    hz.addColorStop(0, "rgba(233,184,114,0)"); hz.addColorStop(0.6, "rgba(233,184,114,.18)"); hz.addColorStop(1, "rgba(233,184,114,0)");
    ctx.fillStyle = hz; ctx.fillRect(0, top, W, 60);
    clouds(ctx, R, W, mead, { density: 0.12, u0: -0.1, u1: 1.1, v0: 0.06, v1: 0.2, alpha: 0.8, light: [0.7, 0.12], fadeAt: 2 });
    grass(ctx, R, W, mead, 0.6);
    poppies(ctx, R, W, mead, { band: 0.6, count: Math.round(W * 0.6), spread: 1.3 });
    ctx.restore();
    vignette(ctx, W, H, 0.12);
    return mount(el, P);
  }

  /* One loaded stroke per edge, slightly wobbly, corners overlapping. */
  function frame1(el, opt) {
    opt = opt || {};
    var P = canvasFor(el, 0, 3), ctx = P.ctx, W = P.w, H = P.h, R = rng(opt.seed || 5), th = opt.thick || 3, col = opt.colour || V4.ink;
    var i = th / 2 + 1, ov = 10;
    [[-ov, i, W + ov, i], [W - i, -ov, W - i, H + ov], [W + ov, H - i, -ov, H - i], [i, H + ov, i, -ov]].forEach(function (e) {
      var L = Math.hypot(e[2] - e[0], e[3] - e[1]);
      stroke(ctx, R, (e[0] + e[2]) / 2, (e[1] + e[3]) / 2, Math.atan2(e[3] - e[1], e[2] - e[0]) + (R() - 0.5) * 0.004, L,
        th * (0.9 + R() * 0.3), (R() - 0.5) * 0.006, col, { n: 3, alpha: opt.alpha || 0.85 });
    });
    if (opt.under) {                              // hover: one dry vermilion stroke offset beneath
      ctx.translate(3, 4);
      [[-ov, i, W + ov, i], [i, H + ov, i, -ov]].forEach(function (e) {
        var L = Math.hypot(e[2] - e[0], e[3] - e[1]);
        stroke(ctx, R, (e[0] + e[2]) / 2, (e[1] + e[3]) / 2, Math.atan2(e[3] - e[1], e[2] - e[0]), L, th * 0.8, 0, V4.vermilion, { n: 4, alpha: 0.7, dry: 0.7 });
      });
    }
    P.cv.classList.add("paint-frame");
    if (opt.cls) P.cv.classList.add(opt.cls);
    el.appendChild(P.cv);
    return P.cv;
  }

  /* The door frame as vector strokes, for doors that change size (the home page's rows).
     Drawn in a 0-100 box that stretches with the door; non-scaling-stroke keeps every
     line the same width in pixels, so the frame is sharp mid-resize and after.
     Three layers, as frame1 draws them: a cream "rest" frame, and for hover an amber
     frame with a dry vermilion stroke offset beneath it (both class "hot"). */
  function vframe(el, opt) {
    opt = opt || {};
    var seed = opt.seed || 5;
    function edges(R, width, alpha) {
      var o = 0.6, out = "";
      [[-1.5, o, 101.5, o], [100 - o, -1.5, 100 - o, 101.5], [101.5, 100 - o, -1.5, 100 - o], [o, 101.5, o, -1.5]].forEach(function (e) {
        for (var pass = 0; pass < 2; pass++) {            // a loaded stroke, then a thinner dry one over it
          var d = "M" + e[0].toFixed(2) + " " + e[1].toFixed(2);
          for (var k = 1; k <= 6; k++) {
            var t = k / 6, wob = (R() - 0.5) * 0.35;
            d += " L" + (e[0] + (e[2] - e[0]) * t + (e[1] === e[3] ? 0 : wob)).toFixed(2) + " " +
                        (e[1] + (e[3] - e[1]) * t + (e[0] === e[2] ? 0 : wob)).toFixed(2);
          }
          out += '<path vector-effect="non-scaling-stroke" d="' + d + '" stroke-width="' + (pass ? width * 0.55 : width).toFixed(2) +
                 '" opacity="' + (pass ? alpha * 0.55 : alpha).toFixed(2) + '"/>';
        }
      });
      return out;
    }
    function layer(s, colour, width, alpha, cls) {
      return '<svg class="paint-frame vframe ' + cls + '" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false">' +
        '<g fill="none" stroke="' + rgb(colour, 1) + '" stroke-linecap="round" stroke-linejoin="round">' + edges(rng(s), width, alpha) + '</g></svg>';
    }
    // Touch screens never hover, so they skip the two hover layers: a third of the
    // vector work to repaint while a row changes size, which keeps phone scrolling smooth.
    var touch = window.matchMedia("(hover:none), (pointer:coarse)").matches;
    el.insertAdjacentHTML("beforeend",
      layer(seed, V4.ink, 2.6, 0.85, "rest") +
      (touch ? "" : layer(seed + 4, V4.amber, 3.6, 0.95, "hot") +
                    layer(seed + 8, V4.vermilion, 2.4, 0.7, "hot under")));
  }

  window.PaintSkin = { stroke: stroke, dusk: dusk, meadow: meadow, page: page, frame1: frame1, vframe: vframe };
})();
