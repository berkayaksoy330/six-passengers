/* The phone in Lights Out: a stick to walk with, one button, and a microphone that only ever sends a loudness number. */
const Walk = {
  x: 0, y: 0, b: 0, db: -90, i: {}, mic: 0,
  html(P, v) {
    if (!this.ready) return `<h2>It hunts by sound.</h2><p>So this phone needs to hear you. Only how loud you are leaves the phone. Nothing is recorded.</p><button class="btn" id="wm">${this.asking ? 'Say yes to the question' : 'Turn on my microphone'}</button><button class="link" id="wn">Play without it</button>`;
    if (v.stage === 'mic') return `<h2>${esc(v.h)}</h2><p>${esc(v.p || '')}</p><div class="lvl"><i id="lv"></i></div>${this.mic ? '' : '<p>This phone has no microphone. You can still play.</p>'}`;
    return `<div class="wtop"><b id="wr"></b><span id="wc"></span></div><div class="wmsg" id="wg"></div><div class="stick" id="sk"><i id="kn"></i><small>Push a little to sneak. Push far to run. Running is loud.</small></div><button class="wact" id="wa"><span id="wt"></span><i></i></button>`;
  },
  bind(P, v) {
    const q = s => document.querySelector(s); if (q('#wm')) { q('#wm').onclick = () => this.ask(P); q('#wn').onclick = () => { this.ready = 1; this.go(P); }; return; } this.start(P); if (!q('#sk')) return; this.paint();
    const sk = q('#sk'), kn = q('#kn'); let id = null, ox = 0, oy = 0; const end = () => { id = null; this.x = this.y = 0; kn.style.transform = ''; kn.classList.remove('run'); };
    sk.onpointerdown = e => { e.preventDefault(); id = e.pointerId; sk.setPointerCapture?.(id); const r = sk.getBoundingClientRect(); ox = r.left + r.width / 2; oy = r.top + r.height / 2; sk.onpointermove(e); };
    sk.onpointermove = e => { if (e.pointerId !== id) return; const R = Math.min(sk.clientWidth, sk.clientHeight) * .36; let dx = (e.clientX - ox) / R, dy = (e.clientY - oy) / R; const l = Math.hypot(dx, dy); if (l > 1) { dx /= l; dy /= l; } this.x = l < .16 ? 0 : dx; this.y = l < .16 ? 0 : dy; kn.style.transform = `translate(${dx * R}px,${dy * R}px)`; kn.classList.toggle('run', Math.min(1, l) > .78); };
    sk.onpointerup = sk.onpointercancel = sk.onlostpointercapture = end; const a = q('#wa'); a.onpointerdown = e => { e.preventDefault(); if (!this.i.act) return; a.setPointerCapture?.(e.pointerId); this.b = 1; a.classList.add('on'); buzz(15); }; a.onpointerup = a.onpointercancel = a.onlostpointercapture = () => { this.b = 0; a.classList.remove('on'); }; sk.oncontextmenu = a.oncontextmenu = e => e.preventDefault();
  },
  async ask(P) {
    this.asking = 1; P.kk = ''; P.draw(); Tone.on();
    try { const s = this.s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } }), c = this.c = Tone.c || new (window.AudioContext || window.webkitAudioContext)(); await c.resume(); const f = c.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = 220; const a = this.a = c.createAnalyser(); a.fftSize = 2048; c.createMediaStreamSource(s).connect(f).connect(a); this.buf = new Float32Array(2048); this.mic = 1; setInterval(() => this.listen(), 45); } catch { this.mic = 0; }
    this.asking = 0; this.ready = 1; this.go(P);
  },
  listen() { if (this.c.state !== 'running') this.c.resume().catch(() => {}); this.a.getFloatTimeDomainData(this.buf); let t = 0; for (const x of this.buf) t += x * x; const d = 10 * Math.log10(t / 2048 + 1e-10); this.db = Math.max(this.db, d); this.sm = (this.sm ?? d) * .6 + d * .4; const e = document.querySelector('#lv'); if (e) e.style.transform = `scaleX(${Math.max(0, Math.min(1, (this.sm + 65) / 55))})`; },
  go(P) { P.kk = ''; P.draw(); P.call(); P.ans('ready'); setTimeout(() => P.ans('ready'), 1500); },
  start(P) { if (this.tm) return; this.tm = setInterval(() => this.tx(P), 50); },
  tx(P) { if (P.v?.kind !== 'walk' || !this.ready) return; this.q = (this.q || Date.now() % 1e9) + 1; const ch = P.d?.ch, m = { s: this.q, x: +this.x.toFixed(2), y: +this.y.toFixed(2), b: this.b }; if (this.mic) m.d = +this.db.toFixed(1); if (ch && ch.readyState === 'open') { ch.send(JSON.stringify(m)); this.db = -90; } else if (this.q % 3 === 0) { P.link.send('h', { t: 'wk', id: P.id, ...m }); this.db = -90; } },
  info(m) { const o = this.i; this.i = m; if (m.st !== o.st && m.st) buzz([90, 40, 90]); if (m.near !== o.near) { if (this.hb) clearInterval(this.hb); this.hb = m.near ? setInterval(() => buzz(m.near > 1 ? [60, 90, 60] : 35), m.near > 1 ? 620 : 1100) : 0; } this.paint(); },
  paint() { const q = s => document.querySelector(s), i = this.i; if (!q('#wr') || !i.room) return; q('#wr').textContent = i.room; q('#wc').textContent = i.carry ? 'You have a fuse' : ''; q('#wg').textContent = i.msg || ''; q('#wt').textContent = i.act || ''; q('#wa').classList.toggle('none', !i.act); if (!i.act) this.b = 0; const el = document.querySelector('#phone'); el.classList.toggle('near1', i.near === 1); el.classList.toggle('near2', i.near > 1); el.classList.toggle('lock', !!i.lock); },
};
