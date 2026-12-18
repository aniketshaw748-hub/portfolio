/* ============================================================================
   rows.js: rows of doors that take turns being big.

   The section is tall and holds a pinned stage. Each row has a slim height and
   one row at a time is open to the big height. Scrolling through the section
   hands the big size down the rows: each row holds open for a stretch of scroll,
   then the hand-over eases in and out. The heights glide to where the scroll
   says (no bounce), so a swap starts soft and settles. Hovering a slim row
   (mouse only) opens it until the pointer leaves the doors.

   Rows.mount({ section, doors, rows, onOpen }) -> { scrollTo(i), open() }
     section : the tall element (its stage is position:sticky inside it)
     doors   : the element holding the rows (its height is shared out)
     rows    : the row elements; each holds a .tier and a .poisons grid
     onOpen  : called with the index of the row that has just become open
   Sets --h on each .poisons grid, and the classes .open and .slim on each row.
   ============================================================================ */
(function () {
  "use strict";

  // Hold, then ease in and out (quintic) across the hand-over.
  function ease(f) {
    f = Math.min(1, Math.max(0, (f - 0.22) / 0.56));
    return f < 0.5 ? 16 * f * f * f * f * f : 1 - Math.pow(-2 * f + 2, 5) / 2;
  }

  function mount(opt) {
    var section = opt.section, doors = opt.doors, rows = opt.rows;
    var last = rows.length - 1;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var SLIM = 72, BIG = 300, RANGE = 1, hoverRow = null, pos = null, running = false, openNow = -1;

    function grid(row) { return row.querySelector(".poisons"); }

    function measure() {
      rows.forEach(function (row) { grid(row).style.setProperty("--h", SLIM + "px"); });
      SLIM = window.innerWidth <= 760 ? 46 : 72;
      var labels = 0;
      rows.forEach(function (row) { labels += row.querySelector(".tier").offsetHeight + 8; });
      var gap = parseFloat(getComputedStyle(doors).rowGap) || 12;
      BIG = Math.max(SLIM * 2, doors.clientHeight - labels - gap * last - SLIM * last);
      RANGE = Math.max(1, section.offsetHeight - window.innerHeight);
    }

    function scrolled() {
      var t = Math.min(1, Math.max(0, -section.getBoundingClientRect().top / RANGE)) * last;
      var i = Math.min(last - 1, Math.floor(t));
      return i + ease(t - i);
    }
    function target() { return hoverRow == null ? scrolled() : hoverRow; }

    function draw(p) {
      var open = Math.round(Math.min(last, Math.max(0, p)));
      rows.forEach(function (row, i) {
        var w = Math.max(0, 1 - Math.abs(p - i));
        var h = SLIM + (BIG - SLIM) * w;
        grid(row).style.setProperty("--h", h.toFixed(1) + "px");
        row.classList.toggle("slim", h < Math.min(170, BIG * 0.55));
        row.classList.toggle("open", i === open);
      });
      if (open !== openNow) { openNow = open; if (opt.onOpen) opt.onOpen(open); }
    }

    function step() {
      var goal = target();
      if (pos == null || reduce) pos = goal;
      pos += (goal - pos) * 0.14;
      if (Math.abs(goal - pos) < 0.0008) { pos = goal; running = false; }
      draw(pos);
      if (running) requestAnimationFrame(step);
    }
    function update() { if (!running) { running = true; requestAnimationFrame(step); } }

    window.addEventListener("scroll", update, { passive: true });
    // Re-measure when the window or the space for the doors changes (the headline
    // is lettered after load and can change the height left for the rows).
    var resizeTimer = 0, lastSpace = 0;
    function remeasure() {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () { hoverRow = null; measure(); pos = null; update(); }, 120);
    }
    window.addEventListener("resize", remeasure);
    if (window.ResizeObserver) new ResizeObserver(function () {
      if (Math.abs(doors.clientHeight - lastSpace) > 2) { lastSpace = doors.clientHeight; remeasure(); }
    }).observe(doors);
    if (window.matchMedia("(hover:hover) and (pointer:fine)").matches) {
      rows.forEach(function (row, i) {
        row.addEventListener("mouseenter", function () { hoverRow = i; update(); });
      });
      doors.addEventListener("mouseleave", function () { hoverRow = null; update(); });
    }

    // The scroll point at which row i is open.
    function scrollTo(i, instant) {
      var top = section.getBoundingClientRect().top + window.scrollY;
      window.scrollTo({ top: top + RANGE * (i / last), behavior: reduce || instant ? "auto" : "smooth" });
    }
    rows.forEach(function (row, i) {
      var button = row.querySelector(".tier button");
      if (button) button.addEventListener("click", function () { scrollTo(i); });
    });

    measure();
    pos = target();
    draw(pos);
    return { scrollTo: scrollTo, open: function () { return openNow; }, measure: function () { measure(); update(); } };
  }

  window.Rows = { mount: mount };
})();
