/* PulseCanvas breathing timer. The patterns match the app's BreathePattern (PulseCore):
   each step is [word, seconds, fill 0..1]. Runs whole cycles until the chosen length is reached.
   Reduce Motion: the shape stays still and only the words and the count change. */
(function () {
  "use strict";
  var P = {
    settle:   [["Breathe in", 4, 1], ["Breathe out", 6, 0]],
    sigh:     [["Breathe in", 2, 0.75], ["In again", 1, 1], ["Breathe out", 6, 0]],
    even:     [["Breathe in", 5, 1], ["Breathe out", 5, 0]],
    box:      [["Breathe in", 4, 1], ["Hold", 4, 1], ["Breathe out", 4, 0], ["Hold", 4, 0]],
    coolDown: [["Breathe in", 3, 1], ["Breathe out", 6, 0]],
    windDown: [["Breathe in", 4, 1], ["Hold", 7, 1], ["Breathe out", 8, 0]]
  };
  var MIN = 0.4, $ = function (id) { return document.getElementById(id); };
  var fill = $("bt-fill"), hold = $("bt-hold"), word = $("bt-word"), count = $("bt-count"), left = $("bt-left");
  var start = $("bt-start"), stop = $("bt-stop"), form = $("bt-form");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var running = false, raf = 0, t0 = 0, steps = [], cycle = 0, total = 0, lastStep = -1, lock = null, pattern = "", minutes = 0;

  function val(name) { var el = form.querySelector('input[name="' + name + '"]:checked'); return el ? el.value : ""; }
  function scaleFor(f) { return MIN + (1 - MIN) * f; }
  function ease(x) { return x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; }
  function setScale(s) { fill.setAttribute("transform", "scale(" + s.toFixed(4) + ")"); }

  function frame(now) {
    if (!running) return;
    var el = (now - t0) / 1000;
    if (el >= total) { finish(true); return; }
    var inCycle = el % cycle, acc = 0, i = 0;
    while (i < steps.length && inCycle >= acc + steps[i][1]) { acc += steps[i][1]; i++; }
    var st = steps[i], prevFill = steps[(i - 1 + steps.length) % steps.length][2];
    var x = (inCycle - acc) / st[1];
    if (i !== lastStep) {
      lastStep = i;
      word.textContent = st[0];
      hold.setAttribute("opacity", st[0] === "Hold" ? "1" : "0");
    }
    count.textContent = String(Math.ceil(st[1] - (inCycle - acc)));
    if (!reduce.matches) setScale(scaleFor(prevFill + (st[2] - prevFill) * ease(x)));
    var rem = Math.max(0, Math.ceil(total - el));
    left.textContent = Math.floor(rem / 60) + ":" + String(rem % 60).padStart(2, "0") + " left";
    raf = requestAnimationFrame(frame);
  }

  function begin() {
    pattern = val("pattern"); minutes = Number(val("minutes"));
    steps = P[pattern];
    cycle = steps.reduce(function (a, s) { return a + s[1]; }, 0);
    total = Math.ceil((minutes * 60) / cycle) * cycle;      // whole cycles only
    running = true; lastStep = -1; t0 = performance.now();
    start.hidden = true; stop.hidden = false;
    form.querySelectorAll("input").forEach(function (i) { i.disabled = true; });
    setScale(scaleFor(steps[steps.length - 1][2]));
    if (navigator.wakeLock) navigator.wakeLock.request("screen").then(function (l) { lock = l; }).catch(function () {});
    if (window.umami) window.umami.track("Breathing timer started", { pattern: pattern, minutes: minutes });
    raf = requestAnimationFrame(frame);
  }

  function finish(done) {
    running = false; cancelAnimationFrame(raf);
    if (lock) { lock.release().catch(function () {}); lock = null; }
    start.hidden = false; stop.hidden = true; start.textContent = "Again";
    form.querySelectorAll("input").forEach(function (i) { i.disabled = false; });
    hold.setAttribute("opacity", "0"); setScale(MIN); count.textContent = "";
    word.textContent = done ? "Nicely done" : "Stopped";
    left.textContent = done ? "Notice how you feel for a moment before you carry on." : "";
    if (done && window.umami) window.umami.track("Breathing timer finished", { pattern: pattern, minutes: minutes });
  }

  start.addEventListener("click", begin);
  stop.addEventListener("click", function () { finish(false); });
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "visible" && running && navigator.wakeLock && !lock)
      navigator.wakeLock.request("screen").then(function (l) { lock = l; }).catch(function () {});
  });
})();
