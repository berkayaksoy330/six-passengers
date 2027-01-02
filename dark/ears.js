/* Lights Out: working out who made a noise.
   All the phones are in one room, so every phone hears every voice. At the start each player says their name once, and the
   way that voice lands on all the phones is kept as a pattern. Later noises are matched against those patterns. */
const Ears = {
  reset() { this.m = {}; this.deafUntil = 0; this.cand = null; },
  /* db: loudness a phone measured just now (dBFS) */
  put(id, db) { const o = this.m[id] ||= { base: -50, db: -60, t: 0, ref: 18, tpl: null }, t = performance.now(); if (t - o.t > 900) o.pk = []; o.t = t; o.db = db; (o.pk ||= []).push([t, db]); while (o.pk.length && t - o.pk[0][0] > 320) o.pk.shift(); if (!this.cal) o.base += (db - o.base) * (db < o.base ? .06 : .0012); },
  ids() { const t = performance.now(); return Object.keys(this.m).filter(i => t - this.m[i].t < 900); },
  /* loudness above each phone's own quiet, best of the last third of a second */
  now() { const v = {}; for (const i of this.ids()) { const o = this.m[i]; v[i] = Math.max(0, Math.max(...o.pk.map(x => x[1])) - o.base); } return v; },
  /* who is this? o: {who, over: dB against that person's normal voice, sure: 0..1} */
  guess(v = this.now()) {
    const ids = Object.keys(v); if (!ids.length) return null; const top = ids.reduce((a, b) => v[b] > v[a] ? b : a); if (v[top] < 5) return null;
    const T = Object.keys(this.m).filter(i => this.m[i].tpl); let who = top, sure = .3;
    if (ids.length > 1 && T.length) { const sc = T.map(s => { const t = this.m[s].tpl, c = ids.filter(i => i in t); if (c.length < 2) return [s, 99]; const mv = c.reduce((a, i) => a + v[i], 0) / c.length, mt = c.reduce((a, i) => a + t[i], 0) / c.length; return [s, Math.sqrt(c.reduce((a, i) => a + ((v[i] - mv) - (t[i] - mt)) ** 2, 0) / c.length)]; }).sort((a, b) => a[1] - b[1]); if (sc[0][1] < 90) { who = sc[0][0]; sure = sc[1] ? Math.min(1, (sc[1][1] - sc[0][1]) / 6) : .6; } }
    else if (ids.length === 1) sure = .5;
    const o = this.m[who], lv = who in v ? v[who] - o.ref : v[top] - this.m[top].ref; return { who, over: lv, sure, v };
  },
};
