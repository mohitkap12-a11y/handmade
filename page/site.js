/* DROP does what it says: the lamp comes on, nobody asks, and the page falls one floor to the real case. */
(() => {
  const lift = document.querySelector(".lift"), drop = document.querySelector("#drop");
  let floor = document.querySelector("#real");
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  let falling = 0, timer = 0;
  const stop = () => { cancelAnimationFrame(falling); clearTimeout(timer); falling = 0; };

  const land = () => {
    const h = floor.querySelector("h2");
    h.focus({ preventScroll: true });
    setTimeout(() => lift.classList.remove("on"), 1200);
  };
  const fall = () => {
    const from = scrollY, to = from + floor.getBoundingClientRect().top;
    if (still.matches || Math.abs(to - from) < 4) { scrollTo(0, to); return land(); }
    const t0 = performance.now(), T = 620;
    const step = now => {
      const t = Math.min(1, (now - t0) / T);
      // free fall, then one short bounce on the buffer
      const y = t < .8 ? (t / .8) ** 2 : 1 - .035 * Math.sin((t - .8) / .2 * Math.PI);
      scrollTo(0, from + (to - from) * y);
      if (t < 1) falling = requestAnimationFrame(step); else { falling = 0; land(); }
    };
    falling = requestAnimationFrame(step);
  };
  drop.addEventListener("click", () => {
    stop(); floor = document.querySelector("#real");
    lift.classList.add("on");
    timer = setTimeout(fall, still.matches ? 250 : 520);
  });
  // the same button under its guard: the first press only lifts the guard
  const guard = document.querySelector("#guard"), lid = document.querySelector("#lid"), drop2 = document.querySelector("#drop2");
  lid.hidden = drop2.hidden = false;
  const fetchOpen = () => guard.querySelectorAll("[data-srcset],[data-src]").forEach(e => {
    if (e.dataset.srcset) e.srcset = e.dataset.srcset; else e.src = e.dataset.src;
    e.removeAttribute("data-srcset"); e.removeAttribute("data-src");
  });
  for (const e of ["pointerenter", "focusin"]) guard.addEventListener(e, fetchOpen, { once: true });
  const setLid = async up => {
    fetchOpen();
    try { await guard.querySelector(".up img").decode(); } catch {}
    guard.classList.toggle("open", up);
    lid.textContent = up ? "Close the guard" : "Lift the guard";
    drop2.setAttribute("aria-label", up ? "Drop" : "Drop, under a guard");
    document.querySelector("#say").textContent = up ? "The guard is up. Drop can be pressed." : "The guard is closed.";
  };
  lid.addEventListener("click", () => setLid(!guard.classList.contains("open")));
  drop2.addEventListener("click", () => {
    if (!guard.classList.contains("open")) return setLid(true);
    stop(); floor = document.querySelector("#more"); fall();
  });

  // the reader's own scrolling always wins
  for (const e of ["wheel", "touchstart", "keydown"]) addEventListener(e, ev => {
    if (falling && !(ev.type === "keydown" && ev.target === drop && ev.repeat)) { stop(); lift.classList.remove("on"); }
  }, { passive: true });

  const say = document.querySelector("#say");
  document.querySelectorAll(".copy, .call").forEach(b => {
    let back;
    const word = b.querySelector("span") || b;
    b.addEventListener("click", async () => {
      const code = b.dataset.copy ? document.querySelector(b.dataset.copy) : b.parentElement.querySelector("code");
      let ok = true;
      try { await navigator.clipboard.writeText(code.textContent.trim()); }
      catch { getSelection().selectAllChildren(code); ok = false; }
      word.textContent = ok ? "Copied" : "Selected";
      say.textContent = ok ? b.dataset.say : "Couldn't copy. The text is selected.";
      clearTimeout(back); back = setTimeout(() => { word.textContent = "Copy"; say.textContent = ""; }, 2200);
    });
  });
})();
