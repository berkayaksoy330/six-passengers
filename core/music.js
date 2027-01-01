/* Small looping scores, made live. H.music('name') fades between them. Notes are MIDI numbers, 0 is silence. */
const MUSIC = {
  sneak: { s: .215, bass: [45, 0, 52, 0, 57, 0, 52, 51, 50, 0, 57, 0, 52, 0, 40, 44], top: [0, 0, 69, 0, 0, 72, 0, 71, 0, 0, 69, 0, 68, 0, 0, 0, 0, 0, 74, 0, 0, 72, 0, 69, 0, 71, 0, 68, 0, 0, 64, 0], rest: 1, hat: 1, v: .5 },
  chase: { s: .135, bass: [45, 45, 52, 45, 57, 45, 52, 51, 50, 50, 57, 50, 52, 52, 40, 44], top: [69, 0, 72, 0, 76, 0, 72, 71, 69, 0, 68, 0, 64, 0, 0, 0], hat: 1, v: .5 },
  home: { s: .34, bass: [41, 0, 0, 48, 0, 0, 53, 0, 43, 0, 0, 50, 0, 0, 55, 0], top: [0, 69, 0, 72, 0, 0, 77, 0, 0, 74, 0, 71, 0, 0, 67, 0, 0, 69, 0, 72, 0, 0, 76, 0, 0, 79, 0, 0, 74, 0, 0, 0], v: .3, soft: 1 },
  warm: { s: .42, bass: [48, 0, 0, 0, 45, 0, 0, 0, 41, 0, 0, 0, 43, 0, 0, 0], top: [64, 0, 67, 0, 0, 72, 0, 0, 65, 0, 69, 0, 0, 67, 0, 0], v: .32, soft: 1 },
  tense: { s: .5, bass: [33, 0, 0, 0, 33, 0, 0, 34, 33, 0, 0, 0, 31, 0, 0, 0], top: [0, 0, 0, 0, 57, 0, 0, 58, 0, 0, 0, 0, 0, 52, 0, 0], v: .55, soft: 1, pad: [45, 52, 53] },
  dread: { s: .8, bass: [28, 0, 0, 0, 0, 0, 27, 0, 0, 0, 0, 0], top: [0, 0, 0, 76, 0, 0, 0, 0, 0, 77, 0, 0], v: .5, soft: 1, pad: [40, 41] },
  snow: { s: .36, bass: [38, 0, 0, 45, 0, 0, 50, 0, 46, 0, 0, 41, 0, 0, 45, 0], top: [74, 0, 77, 0, 81, 0, 0, 77, 0, 74, 0, 0, 70, 0, 73, 0, 0, 0, 77, 0, 82, 0, 81, 0, 0, 76, 0, 73, 0, 0, 0, 0], v: .32, soft: 1 },
  space: { s: .16, bass: [36, 0, 48, 36, 0, 36, 48, 0, 39, 0, 51, 39, 0, 41, 53, 0], top: [0, 72, 0, 75, 0, 79, 0, 75, 0, 72, 0, 70, 0, 75, 0, 0], rest: 1, hat: 1, v: .42, type: 'square', tv: .035 },
  panic: { s: .11, bass: [36, 36, 48, 36, 37, 37, 49, 37, 38, 38, 50, 38, 39, 39, 51, 39], top: [84, 0, 83, 0, 82, 0, 81, 0, 80, 0, 79, 0, 78, 0, 77, 0], hat: 1, v: .42, type: 'square', tv: .03 },
  court: { s: .24, bass: [43, 0, 50, 0, 43, 0, 50, 0, 48, 0, 55, 0, 50, 0, 42, 0], top: [67, 0, 0, 71, 74, 0, 72, 71, 72, 0, 0, 76, 74, 0, 0, 0], rest: 1, v: .38, type: 'sawtooth', tv: .03 },
  dawn: { s: .46, bass: [41, 0, 0, 0, 48, 0, 0, 0, 45, 0, 0, 0, 46, 0, 0, 0], top: [69, 0, 72, 0, 76, 0, 77, 0, 72, 0, 69, 0, 74, 0, 0, 0], v: .36, soft: 1, pad: [53, 60, 65] },
};
const Score = {
  on: 1, duck: 0,
  play(name) { const c = Sound.ctx; if (!c || this.name === name) return; this.name = name; const old = this.g; if (old) { old.gain.cancelScheduledValues(c.currentTime); old.gain.setTargetAtTime(0, c.currentTime, .4); } this.pads?.forEach(o => { try { o.stop(c.currentTime + 2); } catch {} }); this.pads = []; const m = this.m = MUSIC[name]; if (!m) { this.g = null; return; } const g = this.g = c.createGain(); g.gain.value = .0001; g.connect(Sound.master); this.n = 0; this.t = c.currentTime + .15;
    for (const p of m.pad || []) for (const d of [-4, 5]) { const o = c.createOscillator(), a = c.createGain(), f = c.createBiquadFilter(); o.type = 'sawtooth'; o.frequency.value = 440 * 2 ** ((p - 69) / 12); o.detune.value = d; f.type = 'lowpass'; f.frequency.value = 320; a.gain.value = .035; o.connect(f).connect(a).connect(g); o.start(); this.pads.push(o); }
    if (!this.tm) this.tm = setInterval(() => this.step(), 110); },
  note(m, at, d, v, ty, soft) { const c = Sound.ctx, o = c.createOscillator(), a = c.createGain(); o.type = ty; o.frequency.value = 440 * 2 ** ((m - 69) / 12); a.gain.setValueAtTime(.0001, at); a.gain.exponentialRampToValueAtTime(v, at + (soft ? .05 : .008)); a.gain.exponentialRampToValueAtTime(.0001, at + d); o.connect(a).connect(this.g); o.start(at); o.stop(at + d + .03); },
  step() { const c = Sound.ctx, m = this.m; if (!m || !this.g || c.state !== 'running') return; if (this.t < c.currentTime) this.t = c.currentTime + .05; while (this.t < c.currentTime + .4) { const s = m.s, n = this.n++, b = m.bass[n % m.bass.length], p = m.top[n % m.top.length]; if (b) this.note(b, this.t, s * (m.soft ? 3.4 : 1.5), m.soft ? .16 : .2, 'triangle', m.soft); if (p && !(m.rest && !((n >> 5) % 2))) this.note(p, this.t, s * (m.soft ? 3 : .8), m.tv || .07, m.type || 'triangle', m.soft); if (m.hat && n % 4 === 2) this.note(95, this.t, .03, .025, 'square'); this.t += s; } this.g.gain.setTargetAtTime((this.on ? m.v : .0001) * (this.duck ? .42 : 1), c.currentTime, .14); },
};
