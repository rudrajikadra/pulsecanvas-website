/* The home page's day story: one locked pane while a sample day passes as you scroll.
   The sun crosses the page, each hour's dot is marked, the cup drains through the day,
   then night falls, Zzz, and sleep fills the cup again. All the words live in the page as
   ordinary headings and paragraphs (.step); this only moves the drawing. No library.
   prefers-reduced-motion (or no JavaScript): no locked pane, one still drawing, cards as a list. */
(function () {
  "use strict";
  var story = document.querySelector(".story");
  if (!story) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var stage = story.querySelector(".story-stage");
  var steps = [].slice.call(story.querySelectorAll(".step"));
  var dots = [].slice.call(story.querySelectorAll(".wall .d"));
  var sun = story.querySelector(".sun"), moon = story.querySelector(".moon");
  var panel = story.querySelector(".panel");
  var clock = story.querySelector(".clock"), pill = story.querySelector(".state-pill");
  var rv = story.querySelector(".rv"), liquid = story.querySelector(".liquid");
  var beats = story.querySelector(".beats");

  // A sample day. a asleep, c calm, s steady, m moving, x strained.
  var STATE = "aaaaaaacssmscsxxsmscscaa";
  // Reserve at the start of each hour, 7 am to midnight; then sleep fills it back to 74 by 7 am.
  var CUP = { 7: 74, 8: 75, 9: 74, 10: 73, 11: 69, 12: 68, 13: 69, 14: 68, 15: 60, 16: 53, 17: 52, 18: 47,
              19: 46, 20: 47, 21: 46, 22: 47, 23: 49, 24: 52 };
  var NAMES = { a: ["Asleep", "pill-lavender"], c: ["Calm", "pill-mint"], s: ["Steady", "pill-sky"],
                m: ["Moving", "pill-butter"], x: ["Strained while sitting still", "pill-peach"] };
  // Sky colour through the day (hour, colour). Night is a soft navy, not black.
  var SKY = [[6, "#FCE3C0"], [8, "#E4EEF6"], [11, "#C9E3F7"], [16, "#C4DFF5"], [17.6, "#FFE0C4"], [18.8, "#FFC29E"], [19.6, "#F2A7A0"],
             [20.3, "#9C8DBF"], [21, "#4B4F78"], [21.8, "#1E2233"], [29.2, "#1E2233"], [29.9, "#4B4F78"], [30.5, "#E9B7A8"], [31, "#FCE3C0"]];
  var GROUND = [[6, "#BFE8D4"], [19, "#BFE8D4"], [20, "#A9C9B4"], [21.5, "#3F5A52"], [29.5, "#3F5A52"], [31, "#BFE8D4"]];

  function hex(c) { return [1, 3, 5].map(function (i) { return parseInt(c.substr(i, 2), 16); }); }
  function mix(stops, t) {
    if (t <= stops[0][0]) return stops[0][1];
    for (var i = 1; i < stops.length; i++) {
      if (t <= stops[i][0]) {
        var a = stops[i - 1], b = stops[i], k = (t - a[0]) / (b[0] - a[0]);
        var x = hex(a[1]), y = hex(b[1]);
        return "rgb(" + x.map(function (v, j) { return Math.round(v + (y[j] - v) * k); }).join(",") + ")";
      }
    }
    return stops[stops.length - 1][1];
  }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ease(k) { return k * k * (3 - 2 * k); }

  function cupAt(t) {
    if (t <= 7) return 74;
    if (t < 24) { var h = Math.floor(t); return CUP[h] + (CUP[h + 1] - CUP[h]) * (t - h); }
    return 52 + (74 - 52) * ease(clamp((t - 24) / 7, 0, 1));
  }
  function label(t) {
    var h = Math.floor(t) % 24, ap = h < 12 ? "am" : "pm", h12 = h % 12 || 12;
    return h12 + " " + ap;
  }

  var lastBeat = "";
  function drawBeats(state) {
    if (state === lastBeat) return;
    lastBeat = state;
    // calm: wide and uneven; strained: tight and even (the same idea as the heartbeat strip in the app)
    var gaps = { a: [34, 26, 38, 30], c: [30, 22, 34, 26], s: [22, 18, 24, 20], m: [15, 14, 16, 15], x: [12, 12, 12, 12] }[state];
    var out = "", x = 8, i = 0;
    while (x < 296) {
      var top = state === "x" || state === "m" ? 14 : 6 + (i * 7) % 12;
      out += '<line x1="' + x + '" y1="40" x2="' + x + '" y2="' + top + '"/>';
      x += gaps[i % gaps.length]; i++;
    }
    beats.innerHTML = out;
  }

  var lastT = -1;
  function render(t) {
    if (Math.abs(t - lastT) < 0.004) return;
    lastT = t;
    var W = stage.clientWidth, H = stage.clientHeight;
    story.style.setProperty("--sky", mix(SKY, t));
    story.style.setProperty("--ground", mix(GROUND, t));
    var night = clamp(t < 25 ? (t - 19.8) / 1.5 : (30.4 - t) / 1.2, 0, 1);
    story.style.setProperty("--night", night.toFixed(3));

    // The sun rises on the left and sets on the far side of the page.
    var narrow = W < 860;
    var horizon = H * (narrow ? 0.9 : 0.86);
    var topY = narrow ? Math.min(panel.offsetTop + panel.offsetHeight + 24, H * 0.6) : H * 0.1;
    var su = clamp((t - 6.3) / (19.8 - 6.3), 0, 1);
    var sw = sun.getBoundingClientRect().width;
    var sx = -sw * 0.2 + su * (W - sw * 0.6), sy = horizon - Math.sin(Math.PI * su) * (horizon - topY) - sw / 2;
    if (t > 29.8) { var su2 = clamp((t - 29.8) / 2.4, 0, 1); sx = -sw * 0.2 + su2 * (W * 0.4); sy = horizon - Math.sin(Math.PI * su2) * (horizon - topY) - sw / 2; }
    sun.style.transform = "translate(" + sx.toFixed(1) + "px," + sy.toFixed(1) + "px)";
    sun.style.opacity = t > 19.9 && t < 29.8 ? 0 : 1;
    var mu = clamp((t - 20.2) / (29.6 - 20.2), 0, 1), mw = moon.getBoundingClientRect().width;
    moon.style.transform = "translate(" + (W * 0.04 + mu * (W * (narrow ? 0.8 : 0.5) - mw)).toFixed(1) + "px," + (horizon - Math.sin(Math.PI * mu) * (horizon - topY) * 0.9 - mw / 2).toFixed(1) + "px)";
    moon.style.opacity = night;

    // The wall: the day's dots are marked as each hour passes; after midnight a new wall fills with sleep.
    var newDay = t >= 24, hourNow = Math.floor(newDay ? t - 24 : t);
    dots.forEach(function (d, h) {
      var done = newDay ? h + 1 <= t - 24 : h < 7 || h + 1 <= t;
      var cls = "d" + (done ? " on " + STATE[h] : "") + (h === hourNow && !done ? " now" : "") + (!newDay && h === 15 && t >= 16 ? " br" : "");
      if (d.getAttribute("class") !== cls) d.setAttribute("class", cls);
    });

    var state = STATE[hourNow % 24];
    if (t >= 22 && t < 30.6) state = "a";
    clock.textContent = t >= 30.95 ? "7 am" : label(t);
    var n = NAMES[state];
    if (pill.textContent !== n[0]) { pill.textContent = n[0]; pill.className = "pill state-pill " + n[1]; }
    var v = Math.round(cupAt(t));
    rv.textContent = v;
    // The cup holds 0 to 100 between y 104 (empty) and 36 (full).
    liquid.style.transform = "translateY(" + ((1 - v / 100) * 68).toFixed(1) + "px)";
    story.classList.toggle("sleeping", t >= 22.6 && t < 30.6);
    drawBeats(state);
  }

  // Which time is on screen: interpolate between the steps whose middles straddle the viewport's middle.
  function timeFromScroll() {
    var mid = window.innerHeight * (window.innerWidth < 860 ? 0.72 : 0.5);
    var pts = steps.map(function (s) {
      var c = s.querySelector(".step-card").getBoundingClientRect();
      return [c.top + c.height / 2, parseFloat(s.dataset.t)];
    });
    if (mid <= pts[0][0]) return pts[0][1];
    for (var i = 1; i < pts.length; i++) {
      if (mid <= pts[i][0]) {
        var k = (mid - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0]);
        return pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k;
      }
    }
    return pts[pts.length - 1][1];
  }

  // Phones: the pane sits at the top, so a card fades as it scrolls up into the pane instead of covering it.
  var cards = steps.map(function (s) { return s.querySelector(".step-card"); });
  function fadeCards() {
    var narrow = window.innerWidth < 860, edge = narrow ? panel.getBoundingClientRect().bottom : -1e9;
    cards.forEach(function (c) {
      var o = narrow ? clamp((c.getBoundingClientRect().top - edge + 10) / 90, 0, 1) : 1;
      var v = o === 1 ? "" : o.toFixed(2);
      if (c.style.opacity !== v) c.style.opacity = v;
    });
  }

  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { ticking = false; var t = timeFromScroll(); render(t > 30.85 ? 31 : t); fadeCards(); });
  }

  function onResize() { lastT = -1; onScroll(); }

  function setup() {
    window.removeEventListener("scroll", onScroll);
    window.removeEventListener("resize", onResize);
    story.classList.add("js");
    if (reduce.matches) {
      // One still drawing (mid-afternoon), the steps read as a list of cards.
      story.classList.add("still");
      cards.forEach(function (c) { c.style.opacity = ""; });
      lastT = -1; render(15.2);
      return;
    }
    story.classList.remove("still");
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onResize, { passive: true });
    lastT = -1; render(timeFromScroll()); fadeCards();
  }
  if (reduce.addEventListener) reduce.addEventListener("change", setup);
  setup();
})();
