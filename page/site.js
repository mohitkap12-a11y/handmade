const said = document.querySelector('.said');

// Commands. Without JavaScript the drawers are links to the list under them. With it, a drawer puts its card on the cabinet.
const store = document.querySelector('.store'), card = store.querySelector('.card');
const wide = [...store.querySelectorAll('.drawer a')], groups = [...store.querySelectorAll('.gdrawers a')];
function asButton(a) {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = a.textContent; b.dataset.id = a.hash.slice(1); b.setAttribute('aria-pressed', 'false');
  a.replaceWith(b); return b;
}
const drawers = wide.map(asButton), sets = groups.map(asButton);
const press = (all, id) => all.forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id));
function openDrawer(id) {
  const item = document.getElementById(id), name = item.querySelector('dt').textContent;
  card.innerHTML = '<p class="set"></p><h3></h3><p class="does"></p><button type="button" class="copy on">Copy</button>';
  card.querySelector('.set').textContent = item.closest('.group').querySelector('h3').textContent;
  card.querySelector('h3').textContent = name;
  card.querySelector('h3').id = 'c-card';
  card.querySelector('.does').textContent = item.querySelector('dd').textContent;
  const c = card.querySelector('button'); c.dataset.copy = 'c-card'; c.setAttribute('aria-label', 'Copy ' + name);
  press(drawers, id);
}
function openSet(id) {
  store.querySelectorAll('.group').forEach(g => g.classList.toggle('open', g.id === id));
  press(sets, id);
}
for (const b of drawers) b.addEventListener('click', () => {
  openDrawer(b.dataset.id);
  // On a low, wide window the card can be above the screen: bring it back.
  const up = card.getBoundingClientRect().top - document.querySelector('.rooms').offsetHeight - 10;
  if (up < 0) scrollBy({ top: up, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
});
for (const b of sets) b.addEventListener('click', () => openSet(b.dataset.id));
for (const d of store.querySelectorAll('dt')) {
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'copy'; b.textContent = 'Copy'; b.dataset.copy = d.id; b.setAttribute('aria-label', 'Copy ' + d.textContent);
  d.parentNode.append(b);
}
const start = drawers.some(b => '#' + b.dataset.id === location.hash) && document.querySelector(location.hash);
openDrawer(start ? start.id : 'ux-init'); openSet(start ? start.closest('.group').id : 'g-decide');
card.hidden = false; store.classList.add('live');

// Copy buttons. Without JavaScript they stay hidden and the commands can be selected.
document.querySelectorAll('[data-copy]').forEach(b => b.classList.add('on'));
let back;
addEventListener('click', async e => {
  const b = e.target.closest('[data-copy]'); if (!b) return;
  const from = document.getElementById(b.dataset.copy);
  const text = from.textContent.trim().split('\n').map(l => l.trim()).join('\n');
  try {
    await navigator.clipboard.writeText(text);
    b.textContent = 'Copied'; said.textContent = 'Copied to the clipboard';
  } catch {
    getSelection().selectAllChildren(from);
    b.textContent = 'Selected'; said.textContent = 'Couldn’t copy. The command is selected, press Command C or Control C.';
  }
  clearTimeout(back); back = setTimeout(() => { document.querySelectorAll('[data-copy]').forEach(x => { x.textContent = 'Copy'; }); said.textContent = ''; }, 2500);
});

// The room you are in is lit in the little house, and its name is marked.
const links = [...document.querySelectorAll('.rooms a')];
const rooms = links.map(a => document.querySelector(a.hash));
let tick = false;
function where() {
  tick = false;
  const y = innerHeight * .4;
  let at = -1;
  rooms.forEach((r, i) => { if (r.getBoundingClientRect().top <= y) at = i; });
  const id = at < 0 ? '' : rooms[at].id;
  links.forEach((a, i) => i === at ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
  document.querySelectorAll('.rooms .r').forEach(p => p.classList.toggle('lit', p.dataset.room === id));
}
addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(where); } }, { passive: true });
where();
