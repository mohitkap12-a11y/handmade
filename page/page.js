// Which lock holds up which: Postgres manual, "Conflicting Lock Modes".
const says = {
  5: "Reads carry on. Writes, which need lever 3, wait for as long as the index takes to build.",
  4: "Reads and writes carry on while the index builds. Another index build on the same table waits its turn.",
  8: "Everything waits, reads included. It’s only for a moment here, but the lever can’t move until every query before it is done."
};
const locks = document.getElementById("locks"), verdict = document.querySelector(".verdict");
function pull(n) { locks.dataset.out = n; verdict.textContent = says[n]; }
document.querySelector("fieldset").addEventListener("change", e => pull(e.target.value));
document.querySelectorAll(".hot").forEach(h => h.addEventListener("click", () => {
  document.querySelector(`input[value="${h.dataset.n}"]`).checked = true; pull(h.dataset.n);
}));
const said = document.getElementById("said");
document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", async () => {
  const l = b.querySelector("b");
  try { await navigator.clipboard.writeText(b.dataset.copy); l.textContent = "Copied"; said.textContent = "Copied " + b.dataset.copy; }
  catch { getSelection().selectAllChildren(b.querySelector("span")); l.textContent = "Selected"; said.textContent = "Selected. Press Command or Control C to copy."; }
  setTimeout(() => { l.textContent = "Copy"; said.textContent = ""; }, 2000);
}));
