const $ = id => document.getElementById(id), calm = matchMedia('(prefers-reduced-motion: reduce)').matches

// First screen: one position drives both magnifiers. They take one slow look round by themselves, then follow the pointer.
const pair = $('pair')
if (matchMedia('(min-width: 1041px)').matches) {
  const at = (x, y) => { pair.style.setProperty('--fx', x); pair.style.setProperty('--y', y) }
  let mine = false
  pair.addEventListener('pointermove', e => {
    const f = e.target.closest('figure'); if (!f) return
    mine = true; const r = f.getBoundingClientRect(); at((e.clientX - r.left) / r.width, (e.clientY - r.top) / (r.width * 1.25))
  })
  if (!calm) {
    const path = [[.365, .69], [.27, .66], [.52, .71], [.365, .69]], t0 = performance.now() + 900
    const go = now => {
      if (mine) return
      const t = Math.min(1, Math.max(0, (now - t0) / 5200)) * 3, i = Math.min(2, Math.floor(t)), k = (1 - Math.cos((t - i) * Math.PI)) / 2
      at(path[i][0] + (path[i + 1][0] - path[i][0]) * k, path[i][1] + (path[i + 1][1] - path[i][1]) * k)
      if (t < 3) requestAnimationFrame(go)
    }
    requestAnimationFrame(go)
  }
}

// The app window.
const G = [
  { kind: 'Burst', day: '17 January', p: [['snow-1', 'All there, in the sun'], ['snow-2', 'His nose has gone and his hat is slipping'], ['snow-3', 'His hat has blown off'], ['snow-4', 'Blurred'], ['snow-5', 'Tilted']] },
  { kind: 'Burst', day: '9 March', p: [['cake-1', 'Nine candles lit'], ['cake-2', 'Out of focus, two candles out'], ['cake-3', 'Somebody started blowing'], ['cake-4', 'The flash went off'], ['cake-5', 'Blurred']] },
  { kind: 'Saved twice', day: '28 May', p: [['keys', 'House keys on a bare floor'], ['keys', 'The same picture again']] },
  { kind: 'Retakes', day: '12 August', p: [['tent-1', 'The tent, with a shooting star'], ['tent-2', 'The tent, no shooting star'], ['tent-3', 'The lantern is off'], ['tent-4', 'Blurred']] },
]
G.forEach((g, i) => { g.s = g.p.map(() => ''); g.show = [0, 1]; g.on = 0; g.names = g.p.map((_, k) => `IMG_${[2214, 2391, 2677, 3046][i] + k}`) })
let cur = 0, up = 2, z = 1, cx = .5, cy = .5
const snap = () => JSON.stringify([cur, G.map(a => [a.s, a.show, a.on])]), past = [snap()]
G[0].s[3] = 'drop'   // you arrive with one already let go
const win = $('win'), stage = $('stage'), film = $('film')
const el = (tag, cls, html) => { const n = document.createElement(tag); if (cls) n.className = cls; if (html) n.innerHTML = html; return n }
const pic = (f, alt) => { const m = new Image(); m.src = f + '.webp'; m.alt = alt; m.draggable = false; return m }

function place() {
  const m = .5 / z; cx = Math.min(1 - m, Math.max(m, cx)); cy = Math.min(1 - m, Math.max(m, cy))
  stage.querySelectorAll('.view img').forEach(i => i.style.transform = `translate(${(.5 - cx * z) * 100}%, ${(.5 - cy * z) * 100}%) scale(${z})`)
  stage.classList.toggle('zoomed', z > 1); $('zoom').value = z; $('zoom').style.setProperty('--p', (z - 1) / 3 * 100 + '%')
}
function fill(g) {   // keep the wanted number of photos on screen, undecided ones first
  g.show = g.show.filter(i => g.s[i] !== 'drop').slice(0, up)
  for (const want of ['', 'keep']) g.s.forEach((s, i) => { if (s === want && g.show.length < up && !g.show.includes(i)) g.show.push(i) })
  if (!g.show.includes(g.on)) g.on = g.show.find(i => !g.s[i]) ?? g.show[0]
}
function draw() {
  const a0 = document.activeElement, inPane = a0.closest?.('.act') && [...a0.parentElement.children].indexOf(a0), inFilm = film.contains(a0) && [...film.children].indexOf(a0.parentElement)
  const g = G[cur]; fill(g)
  const done = g.s.every(Boolean), kept = g.s.filter(s => s === 'keep').length
  $('title').textContent = `${g.kind}${g.kind === 'Burst' ? ` of ${g.p.length}` : `, ${g.p.length} photos`}`
  $('sub').textContent = `${g.day}, ${g.s.filter(Boolean).length} of ${g.p.length} decided`
  $('bin').textContent = G.reduce((n, a) => n + a.s.filter(s => s === 'drop').length, 0)
  win.querySelector('.undo').disabled = !past.length
  $('groups').replaceChildren(...G.map((a, i) => {
    const li = el('li'), b = el('button'); b.type = 'button'; b.append(pic('t-' + a.p[0][0], ''), el('div', '', `${a.kind}<span>${a.p.length} photos, ${a.day}</span>`))
    if (i === cur) b.setAttribute('aria-current', 'true'); b.onclick = () => { cur = i; z = 1; draw(); $('groups').children[i].firstElementChild.focus({ preventScroll: true }) }; li.append(b); return li
  }))
  film.replaceChildren(...g.p.map(([f, alt], i) => {
    const li = el('li', [g.s[i], g.show.includes(i) && !done && 'shown', i === g.on && !done && 'focus'].filter(Boolean).join(' ')), b = el('button'); b.type = 'button'
    b.append(pic('t-' + f, alt + { keep: ', kept', drop: ', let go', '': '' }[g.s[i]])); b.onclick = () => { past.push(snap()); if (g.s[i]) g.s[i] = ''; if (!g.show.includes(i)) g.show[Math.max(0, g.show.indexOf(g.on))] = i; g.on = i; draw() }; li.append(b); return li
  }))
  if (done) {
    const d = el('div', 'doneb', `<strong>You kept ${kept || 'none'} of ${g.p.length}</strong><p>${g.p.length - kept ? 'The rest are in Recently Deleted in Apple Photos for 30 days.' : 'Nothing was let go.'}</p>`)
    const n = G.findIndex(a => !a.s.every(Boolean)); if (n >= 0) { const b = el('button', '', 'Next Group'); b.type = 'button'; b.onclick = () => { cur = n; z = 1; draw() }; d.append(b) }
    stage.style.minHeight = stage.offsetHeight + 'px'; stage.replaceChildren(d)
  } else {
    stage.style.minHeight = ''
    stage.replaceChildren(...g.show.map(i => {
      const p = el('div', 'pane' + (i === g.on ? ' on' : '')), v = el('div', 'view'), a = el('div', 'act', `<p>${g.names[i]}</p>`); v.append(pic(g.p[i][0], g.p[i][1])); p.dataset.i = i
      for (const [w, t, k] of [['keep', 'Keep', 'K'], ['drop', 'Let Go', 'X']]) { const b = el('button', g.s[i] === w ? 'is' : '', `${t} <kbd>${k}</kbd>`); b.type = 'button'; b.setAttribute('aria-label', `${t}: ${g.p[i][1]}`); b.onclick = () => { g.on = i; act(w) }; a.append(b) }
      p.append(v, a); return p
    }))
  }
  // drawing again replaces the buttons, so put the keyboard back where it was
  const back = inPane ? stage.querySelector(`.pane.on .act > :nth-child(${inPane + 1}), .doneb button`) : inFilm !== false && film.children[inFilm]?.firstElementChild
  if (back) back.focus({ preventScroll: true })
  place()
}
function act(what) {
  const g = G[cur]
  if (what === 'undo') {
    if (!past.length) return
    const [c, all] = JSON.parse(past.pop()); cur = c; all.forEach(([s, show, on], i) => Object.assign(G[i], { s, show, on })); $('says').textContent = 'Undone'; return draw()
  }
  if (g.s.every(Boolean)) return
  past.push(snap())
  const i = g.on, slot = g.show.indexOf(i); g.s[i] = what; $('says').textContent = `${g.p[i][1]}: ${what === 'keep' ? 'kept' : 'let go'}`
  const next = g.s.findIndex((s, k) => !s && !g.show.includes(k)), other = g.show.find(k => !g.s[k])
  if (what === 'drop') { if (next >= 0) { g.show[slot] = next; g.on = other ?? next } else g.on = other ?? g.show.find(k => k !== i) }
  else if (other !== undefined) g.on = other
  else if (next >= 0) { g.show[g.show.length > 1 ? (slot + 1) % g.show.length : g.show.length] = next; g.on = next }
  draw()
}
$('zoom').oninput = e => { z = +e.target.value; place() }
win.addEventListener('click', e => { const b = e.target.closest('[data-up]'); if (b) { up = +b.dataset.up; win.querySelectorAll('[data-up]').forEach(x => x.setAttribute('aria-pressed', x === b)); draw() } if (e.target.closest('[data-do=undo]')) act('undo') })
const choose = i => { G[cur].on = i; stage.querySelectorAll('.pane').forEach(p => p.classList.toggle('on', +p.dataset.i === i)); [...film.children].forEach((li, k) => li.classList.toggle('focus', k === i)) }
let grab = null
stage.addEventListener('pointerdown', e => {
  const v = e.target.closest('.view'); if (!v) return
  choose(+v.parentElement.dataset.i); if (z > 1) { grab = [e.clientX, e.clientY, cx, cy, v.offsetWidth, v.offsetHeight]; stage.classList.add('drag'); stage.setPointerCapture(e.pointerId) }
})
stage.addEventListener('pointermove', e => { if (!grab) return; cx = grab[2] - (e.clientX - grab[0]) / grab[4] / z; cy = grab[3] - (e.clientY - grab[1]) / grab[5] / z; place() })
for (const t of ['pointerup', 'pointercancel']) stage.addEventListener(t, () => { grab = null; stage.classList.remove('drag') })
stage.addEventListener('dblclick', e => {
  const v = document.elementsFromPoint(e.clientX, e.clientY).find(n => n.classList.contains('view')); if (!v) return
  const r = v.getBoundingClientRect(); if (z > 1) z = 1; else { cx = (e.clientX - r.left) / r.width; cy = (e.clientY - r.top) / r.height; z = 2.6 } place()
})
// The keys only listen while you are at the window.
let over = false
win.addEventListener('pointerenter', () => over = true); win.addEventListener('pointerleave', () => over = false)
addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey || !(over || win.contains(document.activeElement))) return
  const k = e.key.toLowerCase(), what = { k: 'keep', x: 'drop', z: 'undo' }[k]
  if (what) { e.preventDefault(); act(what) }
  else if ((k === 'arrowleft' || k === 'arrowright') && document.activeElement !== $('zoom')) { const s = G[cur].show, n = s[s.indexOf(G[cur].on) + (k === 'arrowleft' ? -1 : 1)]; if (n !== undefined) { e.preventDefault(); choose(n) } }
})
draw()
