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

// The picture of one drawer pulled out lies over the closed cabinet. It loads when you reach for the drawer.
const pulled = store.querySelector('.open'), pictures = new Map(), small = matchMedia('(max-width:1000px)');
function picture(b) {
  let p = pictures.get(b);
  if (!p) {
    const wideOne = drawers.includes(b), n = String((wideOne ? drawers : sets).indexOf(b) + 1).padStart(2, '0'), name = `img/${wideOne ? 'open' : 'open-phone'}-${n}`;
    p = new Image(); p.alt = ''; p.className = (wideOne ? 'wide o' : 'narrow g') + n;
    // Cut from the cabinet's own widths, so the browser chooses as it does for the cabinet.
    p.sizes = wideOne ? '100vw' : '(max-width:760px) 100vw, 50vw';
    p.srcset = (wideOne ? [1280, 1920] : [780, 1080]).map(w => `${name}-${w}.webp ${w}w`).join(', ');
    pictures.set(b, p); pulled.append(p);
  }
  return p;
}
async function pull(b) {
  const all = drawers.includes(b) ? drawers : sets, p = picture(b);
  p.dataset.want = '1'; for (const [k, q] of pictures) if (k !== b && all.includes(k)) delete q.dataset.want;
  try { await p.decode(); } catch { return; }
  if (!p.dataset.want) return;
  all.forEach(k => { k.parentNode.classList.toggle('out', k === b); pictures.get(k)?.classList.toggle('on', k === b); });
}
function openDrawer(id) {
  const item = document.getElementById(id), name = item.querySelector('.cname').textContent;
  card.innerHTML = '<p class="set"><span></span><button type="button" class="copy on">Copy</button></p><h3 id="c-card"></h3><p class="does"></p>';
  card.querySelector('span').textContent = item.closest('.group').querySelector('h3').textContent;
  card.querySelector('h3').textContent = name;
  card.querySelector('.does').textContent = item.querySelector('p').textContent;
  const c = card.querySelector('button'); c.dataset.copy = 'c-card'; c.setAttribute('aria-label', 'Copy ' + name);
  press(drawers, id);
}
function openSet(id) {
  store.querySelectorAll('.group').forEach(g => g.classList.toggle('open', g.id === id));
  press(sets, id);
}
for (const b of [...drawers, ...sets]) for (const e of ['pointerenter', 'pointerdown', 'focus']) b.addEventListener(e, () => picture(b));
for (const b of drawers) b.addEventListener('click', () => {
  openDrawer(b.dataset.id); pull(b);
  // On a low, wide window the card can be above the screen: bring it back.
  const up = card.getBoundingClientRect().top - document.querySelector('.rooms').offsetHeight - 10;
  if (up < 0) scrollBy({ top: up, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
});
for (const b of sets) b.addEventListener('click', () => { openSet(b.dataset.id); pull(b); });
// The first drawer opens when the cabinet comes near.
const pullChosen = () => pull((small.matches ? sets : drawers).find(b => b.getAttribute('aria-pressed') === 'true'));
new IntersectionObserver((e, me) => { if (e[0].isIntersecting) { me.disconnect(); pullChosen(); small.addEventListener('change', pullChosen); } }, { rootMargin: '600px' }).observe(store);
for (const d of store.querySelectorAll('.cname')) {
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
