/* Effects and music are sampled instruments (snd/). Anything without a file is made in the browser with Web Audio. */
const Sound = {
  ctx: null, buf: {}, raw: {}, pk: {},
  /* recorded effects: fetched once, decoded when first needed */
  PACK: 'bang vote pop tick chime win lose sting boom slam heart metal thud steps scare whoosh tinny roll nosegrow honest clap obj sad'.split(' '),
  async pack(base, more = []) { for (const n of [...this.PACK, ...more]) if (!this.pk[n]) for (let i = 0; i < 2; i++) try { const r = await fetch(`${base}snd/${n}.mp3`); if (!r.ok) break; this.pk[n] = { raw: await r.arrayBuffer() }; break; } catch { await new Promise(r => setTimeout(r, 900)); } },
  async sample(n) { const p = this.pk[n]; if (!p || !this.ctx) return null; return p.b ||= await (p.d ||= this.ctx.decodeAudioData(p.raw.slice(0)).catch(() => null)); },
  async hit(n, v = 1) { const b = await this.sample(n); if (!b) return null; const s = this.ctx.createBufferSource(), g = this.ctx.createGain(); s.buffer = b; g.gain.value = v; s.connect(g).connect(this.fx); s.start(); return { stop: () => { g.gain.setTargetAtTime(0, this.ctx.currentTime, .05); } }; },
  lineId(s) { let a = 5381; for (const c of s) a = (a * 33 ^ c.codePointAt(0)) >>> 0; return a.toString(36); },
  async preload() { for (let n = 0; n < 3; n++) try { const all = await (await fetch('voices.json')).json(); for (const id in all) this.raw[id] = Uint8Array.from(atob(all[id]), c => c.charCodeAt(0)).buffer; return; } catch { await new Promise(r => setTimeout(r, 1500)); } },
  start() {
    if (this.ctx) { this.ctx.resume(); return; }
    const c = this.ctx = new (window.AudioContext || window.webkitAudioContext)();
    this.master = c.createGain(); this.comp = c.createDynamicsCompressor(); this.master.connect(this.comp).connect(c.destination);
    this.amb = c.createGain(); this.amb.connect(this.master); this.fx = c.createGain(); this.fx.connect(this.master); this.voice = c.createGain(); this.voice.gain.value = 1.15; this.voice.connect(this.master);
    const n = c.sampleRate * 2, w = this.white = c.createBuffer(1, n, c.sampleRate), d = w.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
    const len = Math.floor(c.sampleRate * 1.5), t = this.rail = c.createBuffer(1, len * 2, c.sampleRate), r = t.getChannelData(0); let b = 0;
    for (let i = 0; i < len * 2; i++) { b = (b + (Math.random() * 2 - 1) * .03) * .996; r[i] = b * 1.5; }
    for (const at of [0, .17, 1.5, 1.67]) { const o = Math.floor(at * c.sampleRate); for (let i = 0; i < c.sampleRate * .16; i++) { const e = Math.exp(-i / (c.sampleRate * .028)); r[o + i] += e * (.5 * Math.sin(i / c.sampleRate * 2 * Math.PI * 88) + .25 * (Math.random() * 2 - 1)); } }
  },
  ambience(kind) {
    if (!this.ctx || this.kind === kind) return; this.kind = kind; const c = this.ctx, t = c.currentTime, old = this.cur;
    if (old) { old.g.gain.setTargetAtTime(0, t, .25); setTimeout(() => old.n.forEach(x => { try { x.stop(); } catch {} }), 2500); }
    const g = c.createGain(), n = []; g.gain.value = 0; g.connect(this.amb); this.cur = { g, n };
    const noise = (buf, type, f, q, v, rate = 1) => { const s = c.createBufferSource(), fl = c.createBiquadFilter(), k = c.createGain(); s.buffer = buf; s.loop = true; s.playbackRate.value = rate; fl.type = type; fl.frequency.value = f; fl.Q.value = q; k.gain.value = v; s.connect(fl).connect(k).connect(g); s.start(); n.push(s); return fl; };
    const osc = (f, type, v, lp = 400) => { const o = c.createOscillator(), fl = c.createBiquadFilter(), k = c.createGain(); o.type = type; o.frequency.value = f; fl.type = 'lowpass'; fl.frequency.value = lp; k.gain.value = v; o.connect(fl).connect(k).connect(g); o.start(); n.push(o); return o; };
    const lfo = (p, f, d) => { const o = c.createOscillator(), k = c.createGain(); o.frequency.value = f; k.gain.value = d; o.connect(k).connect(p); o.start(); n.push(o); };
    const drone = v => { osc(55, 'sawtooth', v, 170); osc(55.5, 'sawtooth', v, 170); osc(82.1, 'sawtooth', v * .5, 200); osc(233.5, 'sine', v * .1); };
    if (kind === 'train') { noise(this.rail, 'lowpass', 520, .5, .8); drone(.05); }
    if (kind === 'tunnel') { noise(this.rail, 'lowpass', 1400, .6, 1.25, 1.18); lfo(noise(this.white, 'bandpass', 420, 1.4, .1).frequency, .4, 140); drone(.07); }
    if (kind === 'station') { lfo(noise(this.white, 'bandpass', 480, 2.5, .07).frequency, .13, 190); drone(.035); }
    if (kind === 'stop') { lfo(noise(this.white, 'bandpass', 620, 3, .04).frequency, .1, 160); drone(.06); }
    if (kind === 'wind') { lfo(noise(this.white, 'bandpass', 700, 1, .26).frequency, .35, 330); noise(this.rail, 'lowpass', 900, .5, .9, 1.1); drone(.07); }
    if (kind === 'dawn') { for (const f of [130.8, 196, 261.6, 329.6, 392]) lfo(osc(f, 'triangle', .05, 900).detune, .2, 4); noise(this.white, 'highpass', 5000, .5, .006); }
    if (kind === 'crowd') { lfo(noise(this.white, 'bandpass', 520, 1.1, .1).frequency, .7, 120); noise(this.white, 'bandpass', 1300, 2, .025); drone(.05); }
    g.gain.setTargetAtTime(1, t, .5);
  },
  burst(at, dur, f, type = 'bandpass', q = 1, v = .5, f2) { const c = this.ctx, t = c.currentTime + at, s = c.createBufferSource(), fl = c.createBiquadFilter(), g = c.createGain(); s.buffer = this.white; s.loop = true; fl.type = type; fl.frequency.setValueAtTime(f, t); if (f2) fl.frequency.exponentialRampToValueAtTime(f2, t + dur); fl.Q.value = q; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + Math.min(.02, dur / 4)); g.gain.exponentialRampToValueAtTime(.0001, t + dur); s.connect(fl).connect(g).connect(this.fx); s.start(t, Math.random()); s.stop(t + dur + .05); },
  tone(at, dur, f, f2 = f, type = 'sine', v = .3, a = .01) { const c = this.ctx, t = c.currentTime + at, o = c.createOscillator(), g = c.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f2, t + dur); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(v, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + dur); o.connect(g).connect(this.fx); o.start(t); o.stop(t + dur + .05); },
  play(n) {
    if (!this.ctx) return; if (this.pk[n]) return this.hit(n); const B = (...a) => this.burst(...a), T = (...a) => this.tone(...a);
    const thump = (at, v = .8) => { T(at, .22, 120, 45, 'sine', v); B(at, .09, 420, 'lowpass', 1, v * .7); };
    const F = {
      bang: () => [0, .28, .62, .9, 1.24].forEach(t => { thump(t, .9); B(t, .12, 1500, 'bandpass', 3, .16); }), thud: () => thump(0, 1), steps: () => [0, .45, .9, 1.35, 1.8].forEach(t => thump(t, .3)), run: () => [0, .22, .44, .66, .88, 1.1, 1.32].forEach(t => thump(t, .4)),
      slam: () => { thump(0, 1); B(0, .5, 900, 'lowpass', 1, .5); }, doorbeep: () => [0, .32, .64, .96].forEach(t => T(t, .16, 990, 990, 'square', .05)), dooropen: () => { B(0, .9, 2600, 'highpass', .6, .14, 900); thump(.75, .5); }, doorshut: () => { B(0, .6, 900, 'highpass', .6, .1, 2600); thump(.5, .8); },
      squeak: () => [0, .5, .95, 1.5].forEach((t, i) => T(t, .3, 1150 + i * 140, 1600 + i * 60, 'sine', .05, .08)), grab: () => { B(0, .2, 800, 'bandpass', .8, .4); thump(.12, .5); }, cloth: () => [0, .5, 1.1, 1.7].forEach(t => B(t, .35, 2400, 'bandpass', .7, .09)), zip: () => B(.1, .7, 900, 'bandpass', 5, .4, 4200), drag: () => B(0, .9, 300, 'bandpass', 2, .5),
      whoosh: () => B(0, 1.8, 180, 'lowpass', 1, .9, 1400), breath: () => [0, 1.3].forEach(t => { B(t, .7, 1200, 'bandpass', 1.2, .12, 700); }), gasp: () => B(0, .35, 900, 'bandpass', 2, .5, 2400), sting: () => { T(0, 3.2, 311, 305, 'sawtooth', .05, .02); T(0, 3.2, 329, 331, 'sawtooth', .05, .02); T(0, 2.4, 78, 52, 'sine', .6); },
      boom: () => { T(0, 2.8, 70, 30, 'sine', 1); B(0, 1.2, 200, 'lowpass', 1, .8); }, chime: () => { T(0, 1, 659, 659, 'sine', .14); T(.32, 1.3, 523, 523, 'sine', .14); }, static: () => { B(0, 1.1, 3000, 'bandpass', .6, .16); B(.3, .2, 5000, 'highpass', .6, .2); }, metal: () => { T(0, 2.4, 210, 190, 'triangle', .12, .4); T(.6, 2, 317, 290, 'triangle', .07, .4); },
      ice: () => { for (let i = 0; i < 16; i++) B(i * .13 * Math.random() + i * .1, .05, 3500 + Math.random() * 4000, 'bandpass', 8, .5); T(.2, 2, 2400, 3100, 'sine', .02, .5); }, heart: () => [0, .28, 1.1, 1.38, 2.2, 2.48].forEach((t, i) => T(t, .2, i % 2 ? 62 : 74, 38, 'sine', .9)), jolt: () => { thump(0, 1); B(0, .9, 700, 'lowpass', 1, 1); B(.4, 1, 2200, 'bandpass', 3, .2); }, pour: () => { for (let i = 0; i < 14; i++) T(i * .12, .1, 500 + Math.random() * 500, 900, 'sine', .05); }, brake: () => { T(0, 3.6, 2100, 700, 'sawtooth', .03, .6); B(0, 4, 2600, 'bandpass', 3, .12, 500); }, fall: () => { B(0, 2, 1800, 'lowpass', 1, .8, 200); thump(.5, .6); },
      laugh: () => [0, .16, .3, .9, 1.05, 1.2].forEach((t, i) => T(t, .13, 420 + i * 30, 330, 'triangle', .05, .03)), scare: () => { B(0, .5, 1800, 'lowpass', 1, 1.6); thump(0, 1.3); thump(.06, 1.2); T(0, .9, 880, 820, 'sawtooth', .16, .004); T(0, .9, 932, 1010, 'sawtooth', .14, .004); T(0, 1.6, 58, 30, 'sine', 1); }, pulse: () => T(0, .22, 66, 40, 'sine', .55), pop: () => T(0, .09, 620, 900, 'sine', .07), tick: () => T(0, .05, 1200, 1200, 'square', .03), vote: () => T(0, .14, 520, 780, 'triangle', .14), win: () => { T(0, .7, 392, 392, 'triangle', .16); T(.12, .9, 587, 587, 'triangle', .16); },
      tinny: () => this.tune(.035, 5), music: () => this.tune(.05, 14), stopmusic: () => this.untune(),
    }; F[n] && F[n]();
  },
  tune(v, secs) { this.untune(); const c = this.ctx, g = this.tg = c.createGain(), f = c.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = 1400; g.gain.value = v; f.connect(g).connect(this.fx); const N = [0, 3, 7, 10, 7, 3, 5, 8, 12, 8, 5, 3]; for (let i = 0; i * .19 < secs; i++) { const o = c.createOscillator(), k = c.createGain(), t = c.currentTime + i * .19; o.type = 'square'; o.frequency.value = 523 * 2 ** (N[i % 12] / 12); k.gain.setValueAtTime(1, t); k.gain.exponentialRampToValueAtTime(.01, t + .17); o.connect(k).connect(f); o.start(t); o.stop(t + .18); if (i % 2 === 0) this.tb = o; } },
  untune() { if (this.tg) { this.tg.gain.setTargetAtTime(0, this.ctx.currentTime, .01); this.tg = null; } },
  async speak(id) { const raw = this.raw[id]; if (!this.ctx || !raw) return null; const c = this.ctx, b = this.buf[id] || (this.buf[id] = await c.decodeAudioData(raw.slice(0))); const s = c.createBufferSource(); s.buffer = b; s.connect(this.voice); this.amb.gain.setTargetAtTime(.5, c.currentTime, .1); s.start(); const done = new Promise(r => { s.onended = () => { this.amb.gain.setTargetAtTime(1, c.currentTime, .3); r(); }; }); return { done, stop: () => { try { s.stop(); } catch {} } }; },
};
