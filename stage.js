/* Turns a step's `view` into what is on screen. Persistent state lives in Stage.st; each view only changes what it names.
   bg show at ex cam pan land dark flick card fog outside outEx outFog doorOpen bang bag phones blanket cups cc third sun frost button white smile glove */
const Stage = {
  st: null, box: null,
  reset() { this.st = { bg: 'black', show: [], at: {}, ex: {}, cam: 'wide', land: 'still', bag: [] }; this.key = ''; },
  mount(el) { this.box = el; this.reset(); el.innerHTML = `<div class="cam"><svg id="scene" preserveAspectRatio="xMidYMid slice"></svg></div><div class="flick"></div><div class="grain"></div><div class="vig"></div><div class="dark"></div><div class="white"></div><div class="card"></div>`; this.svg = el.querySelector('#scene'); this.camEl = el.querySelector('.cam'); },
  apply(v, who) {
    const s = this.st, q = x => this.box.querySelector(x);
    const was = { bg: s.bg };
    for (const k in v) { if (k === 'at') for (const n in v.at) v.at[n] ? s.at[n] = v.at[n] : delete s.at[n]; else if (k === 'ex') Object.assign(s.ex, v.ex); else if (k !== 'e') s[k] = v[k]; }
    if (who && v.e) { const tgt = v.out ? 0 : who; if (tgt) s.ex[who] = v.e; }
    if (who && !v.cam && !v.keep && !v.blind && !v.radio && SEAT[who] && s.show.includes(who)) s.cam = who;
    if (v.bg && v.bg !== was.bg && PLACE[was.bg] && !('at' in v) && v.bg !== 'black') {/* keep positions */}
    const key = [s.bg, s.land, s.cc, s.doorOpen, s.X, s.V, s.O, s.word, s.hurt, s.pair].join();
    if (key !== this.key) { this.key = key; this.draw(); }
    this.people(); this.extras(); this.camera(v, who);
    q('.dark').style.opacity = s.dark ? 1 : 0; q('.white').style.opacity = s.white ? 1 : 0; q('.flick').classList.toggle('on', !!s.flick);
    const c = q('.card'); c.textContent = s.card && s.bg === 'black' ? s.card : ''; c.classList.toggle('on', !!c.textContent);
  },
  draw() { const s = this.st; this.svg.innerHTML = DEFS + (s.bg === 'car' ? carriage(s) : PLACE[s.bg] || (PIC[s.bg] || PIC.black)(s)); this.drawn = ''; },
  people() {
    const s = this.st, g = this.svg.querySelector('#people'); if (!g) return;
    const fg = this.svg.querySelector('#fogs'); if (fg) fg.innerHTML = Object.keys(SEAT).filter(n => n !== s.X && s.show.includes(n)).map(n => fogp(SEAT[n] + 40, 400, 150, 110, .75) + fogp(SEAT[n] - 70, 430, 110, 70, .5)).join('');
    const list = s.show.filter(n => s.at[n] || (s.bg === 'car' && SEAT[n]));
    const key = JSON.stringify([list, s.X, s.at, s.ex, s.phones, s.blanket, s.cups]); if (key === this.drawn) return; this.drawn = key;
    const pos = n => s.at[n] ? [s.at[n][0], 390 + s.at[n][1]] : [SEAT[n], 420];
    list.sort((a, b) => (s.at[a] ? 1 : 0) - (s.at[b] ? 1 : 0));
    g.innerHTML = list.map(n => { const [x, y] = pos(n); return `<g class="ch" data-n="${n}" transform="translate(${x},${y}) scale(1.08)">${person(n, s.ex[n], { phones: n === 'THEO' && s.phones, blanket: n === 'JUNE' && s.blanket, cup: s.cups && s.cups.includes(n) })}</g>`; }).join('');
  },
  extras() {
    const s = this.st, q = x => this.svg.querySelector(x); if (s.bg === 'crowd') { q('#glove').innerHTML = s.glove ? `<g transform="translate(1130,470) rotate(-60) scale(.9)">${hand('#8a6a4a', '#4f3a26')}</g>` : ''; }
    if (s.bg !== 'car') return;
    const o = q('#outside'), ok = (s.outside || '') + s.outEx; if (o.dataset.k !== ok) { o.dataset.k = ok; o.innerHTML = s.outside ? `<g transform="translate(${DOOR},400) scale(1.12)"><g class="ch" data-n="${s.outside}" data-out="1">${person(s.outside, s.outEx || 'scared')}</g></g>` : ''; }
    const h = q('#outhands'); h.innerHTML = s.outside && s.bang ? [[-98, -14], [100, 14]].map(([x, r]) => `<g transform="translate(${DOOR + x},512) rotate(${r}) scale(.62)"><g class="bang">${hand(SKIN[s.outside][0], SKIN[s.outside][1])}</g></g>`).join('') : '';
    q('#doorwrap').classList.toggle('shk', !!(s.bang && s.outside)); o.classList.toggle('drift', !!s.outDrift);
    const f = q('#outfog'); f.style.opacity = s.outFog || 0; f.classList.toggle('pulse', s.outFog === 1);
    q('#outfrost').innerHTML = s.frost ? `<g class="grow">${crystals(DOOR, 380, 90, 22)}${fogp(DOOR, 380, 160, 160, .6)}</g>` : '';
    q('#opening').style.display = s.doorOpen ? '' : 'none'; q('#btn').classList.toggle('on', !!s.button);
    q('#bags').innerHTML = (s.bag || []).map(n => bagSvg[n]).join(''); q('#smile').innerHTML = s.smile ? smiley(SEAT.MARA + 20, 350, .9, '#26375a') : '';
    if (s.sun && s.land !== 'sun') { s.land = 'sun'; this.key = ''; this.apply({}); }
  },
  camera(v, who) {
    const s = this.st, svg = this.svg; cancelAnimationFrame(this.raf); let vb = [0, 0, 1600, 900];
    if (s.bg === 'car' || PLACE[s.bg]) {
      let c = s.cam; const world = s.bg === 'car' ? W : 1600;
      if (s.bg !== 'car' && (typeof c === 'string')) c = s.at[c] ? [s.at[c][0], 430, 1.7] : [800, 450, 1];
      if (c === 'wide') c = [1560, 450, 1]; else if (c === 'door') c = [2780, 440, 1.2]; else if (c === 'glass') c = [DOOR, 375, 2.1]; else if (c === 'glassclose') c = [DOOR, 390, 3.1];
      else if (c === 'eyes') c = [SEAT[s.X], 440, 3]; else if (typeof c === 'string') c = s.at[c] ? [s.at[c][0], 420, 1.8] : [SEAT[c], 420, 1.8];
      const w = 1600 / c[2], h = 900 / c[2]; vb = [Math.max(0, Math.min(world - w, c[0] - w / 2)), Math.max(0, Math.min(900 - h, c[1] - h / 2)), w, h];
    }
    const set = b => svg.setAttribute('viewBox', b.map(n => n.toFixed(1)).join(' '));
    if (v.pan) { const t0 = performance.now(), [a, b] = v.pan; const f = t => { const k = Math.min(1, (t - t0) / 6800), e = k * k * (3 - 2 * k); set([a + (b - a) * e, 0, 1600, 900]); if (k < 1 && this.st.bg === 'car') this.raf = requestAnimationFrame(f); }; f(t0); s.cam = 'wide'; return; }
    const k = vb.join() + s.bg; if (k !== this.camk) { this.camk = k; set(vb); this.camEl.classList.remove('push'); void this.camEl.offsetWidth; this.camEl.classList.add('push'); }
  },
  talk(who, on) { this.box.querySelectorAll('.ch').forEach(c => c.classList.toggle('talk', on && c.dataset.n === who)); },
};
