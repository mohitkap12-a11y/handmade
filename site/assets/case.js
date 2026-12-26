// Case study page: the moving-list demo and the copy button. The page reads fine without it.
(function () {
  "use strict";
  var btn = document.querySelector("button.copy[data-copy]");
  var say = document.querySelector("[data-copy-status]");
  btn.addEventListener("click", function () {
    var p = navigator.clipboard ? navigator.clipboard.writeText(btn.dataset.copy) : Promise.reject(new Error("no clipboard"));
    p.then(function () { btn.textContent = "Copied"; say.textContent = "Copied to clipboard."; },
      function () {
        getSelection().selectAllChildren(btn.parentElement.querySelector("code"));
        btn.textContent = "Press Ctrl or ⌘ C"; say.textContent = "Couldn’t copy. The text is selected: press Ctrl or Command C.";
      })
      .then(function () { setTimeout(function () { btn.textContent = "Copy"; }, 1500); });
  });

  var TARGET = "Front desk";
  var macs = [["Front desk", 41], ["Studio", 38], ["Build 1", 35], ["Render", 29], ["Build 2", 22]]
    .map(function (m) { return { name: m[0], cpu: m[1] }; });
  function sorted() { return macs.slice().sort(function (a, b) { return b.cpu - a.cpu; }); }

  function pane(root, holds) {
    var list = root.querySelector("[data-list]"), status = root.querySelector("[data-status]");
    var paused = root.querySelector("[data-paused]"), rows = {}, order = macs, inside = false, focused = false;
    list.innerHTML = "";
    macs.forEach(function (m) {
      var li = document.createElement("li"), t = document.createElement("span"), s = document.createElement("small"), b = document.createElement("button");
      li.className = "row"; t.className = "row-text"; t.textContent = m.name; t.appendChild(s);
      b.type = "button"; b.textContent = "Open"; b.setAttribute("aria-label", "Open " + m.name);
      b.addEventListener("click", function () {
        status.textContent = m.name === TARGET ? "You opened " + TARGET + "." : "You opened " + m.name + ", not " + TARGET + ".";
      });
      li.appendChild(t); li.appendChild(b); list.appendChild(li); rows[m.name] = { li: li, cpu: s };
    });
    function draw() {
      var live = sorted(), held = holds && (inside || focused);
      if (!held) order = live;
      var active = document.activeElement, had = list.contains(active);
      order.forEach(function (m, i) {
        rows[m.name].cpu.textContent = m.cpu + "% CPU";
        if (list.children[i] !== rows[m.name].li) list.insertBefore(rows[m.name].li, list.children[i] || null);
      });
      if (had && document.activeElement !== active) active.focus({ preventScroll: true });
      if (paused) paused.hidden = !(held && order.some(function (m, i) { return m !== live[i]; }));
    }
    if (holds) {
      list.addEventListener("pointerenter", function () { inside = true; });
      list.addEventListener("pointerleave", function () { inside = false; draw(); });
      list.addEventListener("focusin", function (e) { focused = e.target.matches(":focus-visible"); });
      list.addEventListener("focusout", function (e) { if (!list.contains(e.relatedTarget)) { focused = false; draw(); } });
    }
    draw();
    return { draw: draw, clear: function () { status.textContent = ""; } };
  }
  var before = pane(document.querySelector('.pane[data-variant="before"]'), false);
  var after = pane(document.querySelector('.pane[data-variant="after"]'), true);
  var run = document.querySelector("[data-run]"), timer = null, ticks = 0;
  function stop() { clearInterval(timer); timer = null; run.textContent = "Start"; }
  run.hidden = false;
  run.addEventListener("click", function () {
    if (timer) { stop(); return; }
    before.clear(); after.clear(); ticks = 0; run.textContent = "Stop";
    timer = setInterval(function () {
      macs.forEach(function (m) { m.cpu = 8 + Math.floor(Math.random() * 80); });
      before.draw(); after.draw();
      if (++ticks >= 60) stop();
    }, 1000);
  });
})();
