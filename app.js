const $ = s => document.querySelector(s), esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), wait = ms => new Promise(r => setTimeout(r, ms));
const rnd = n => crypto.getRandomValues(new Uint32Array(1))[0] % n, shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const ENDS = { A: ['Daylight', 'You found it, and you kept the door shut.'], B: ['It Got Off With You', 'You saved the one you threw out. It walked away.'], C: ['Six Passengers', 'The train is still running.'] };
const WHO = { SPEAKER: 'Train speaker', WHISPER: 'Whisper' };
const TALK = 75, VOTE = 30, RX = ['😱', '😂', '🤨', '🔪', '❤️'];
const WHY = { INES: 'The creature was Ines, the kind nurse. She was on the train first, she bandaged the hand that disappeared, and her breath never fogged the glass.', COLE: 'The creature was Cole. He got on with Theo and put his hands on him, and he was never anyone\'s brother. His breath never fogged the glass.', JUNE: 'The creature was June. She was the last one on. Remember her at the door? She was banging on the glass, and it never fogged.' };
const badText = X => `You work for the creature. It is ${NAMES[X]}. Make them throw out anyone else. If they throw out ${NAMES[X]}, make them open the door.`;
const mug = (n, e = 'neutral') => `<span class="f"><svg viewBox="-125 -150 250 250">${person(n, e)}</svg></span>`;

const Game = {
  players: [], n: 0, paused: false, speed: +(new URLSearchParams(location.search).get('speed')) || 1,
  /* ---- lobby ---- */
  init() {
    document.body.className = 'host'; Stage.mount($('#stage')); this.code = this.load()?.code || Array.from({ length: 4 }, () => 'ABCDEFGJKLMNPQRSTUVWXYZ'[rnd(23)]).join(''); this.sid = Math.random().toString(36).slice(2, 8); this.q = null; this.phase = 'lobby';
    this.online = location.protocol.startsWith('http') && !/claude/.test(location.hostname) && window.mqtt; const u = new URL(location.href); u.search = ''; u.hash = ''; const b = new URLSearchParams(location.search).get('b'); u.searchParams.set('j', this.code); if (b) u.searchParams.set('b', b); this.url = u.href;
    if (this.online) { const q = qrcode(0, 'M'); q.addData(this.url); q.make(); $('#qr').innerHTML = q.createSvgTag({ cellSize: 6, margin: 2, scalable: true }); $('#code').textContent = this.code; $('#addr').textContent = u.host + u.pathname.replace(/index\.html$/, '').replace(/\/$/, '');
      this.link = new Link(this.code, { onState: up => { $('#net').textContent = up ? '' : 'Connecting to the phone service. If this stays, check your internet or play without phones.'; if (up) this.push(); }, onMsg: (t, m) => t === 'h' && this.hear(m) }); this.link.open(['h']); $('#net').textContent = 'Connecting to the phone service.';
      setInterval(() => { let ch = 0; for (const p of this.players) { const on = Date.now() - p.seen < 16000; if (on !== p.on) { p.on = on; ch = 1; } } if (ch) { this.names(); this.push(); } }, 3000); setInterval(() => this.push(), 12000); }
    else { $('#joinbox').hidden = $('#codeform').hidden = true; $('#start').style.display = 'none'; $('#savec').style.display = 'none'; }
    this.names(); $('#start').onclick = () => this.begin(false); $('#manual').onclick = () => { $('#count').hidden = false; $('#manual').hidden = true; $('#start').hidden = true; }; document.querySelectorAll('[data-n]').forEach(x => x.onclick = () => { this.players = Array.from({ length: +x.dataset.n }, (_, i) => ({ id: 'm' + i, name: 'Player ' + (i + 1), on: true, seen: 1e15 })); this.begin(true); });
    const sv = this.load(); if (sv && sv.step > 3) { $('#resume').hidden = false; $('#resume').onclick = () => this.resume(sv); }
    $('#pause').onclick = () => this.pause(); $('#skip').onclick = () => this.skip(); $('#full').onclick = () => document.fullscreenElement ? document.exitFullscreen() : (parent===window?()=>document.documentElement.requestFullscreen?.()??Promise.resolve():()=>Promise.resolve())().catch(() => {}); $('#mute').onclick = () => { this.muted = !this.muted; if (Sound.master) Sound.master.gain.value = this.muted ? 0 : 1; $('#mute').textContent = this.muted ? 'Sound on' : 'Sound off'; };
    addEventListener('keydown', e => { if ($('#film').hidden || /INPUT|BUTTON/.test(e.target.tagName)) return; if (e.code === 'Space') { e.preventDefault(); this.pause(); } if (e.code === 'ArrowRight') this.skip(); if (e.key === 'f') $('#full').click(); });
    let aw; const wake = () => { document.body.classList.add('awake'); clearTimeout(aw); aw = setTimeout(() => document.body.classList.remove('awake'), 2600); }; addEventListener('pointermove', wake); addEventListener('pointerdown', wake);
    Sound.preload();
  },
  hear(m) {
    let p = this.players.find(x => x.id === m.id);
    if (m.t === 'hi') { const nm = String(m.name || '').trim().slice(0, 14) || 'Player'; if (!p) { if (this.players.length >= 8 || this.manual) { this.push(); return; } let k = nm, i = 2; while (this.players.some(x => x.name === k)) k = nm + ' ' + i++; p = { id: String(m.id).slice(0, 12), name: k, on: true, sus: {}, rx: 0, c1: '', c2: '' }; if (this.phase !== 'lobby' && this.phase !== 'end') { p.role = 'good'; if (this.phase === 'clue') p['c' + this.q.n] = clueList(this.X, this.q.n)[this.players.length % 5]; } this.players.push(p); Sound.ctx && Sound.play('vote'); } const fresh = !p.seen || !p.on || Date.now() - p.seen > 9000; p.seen = Date.now(); if (fresh || !p.on) { p.on = true; this.names(); this.push(); this.priv(p); } return; }
    if (!p) return; p.seen = Date.now();
    if (m.t === 'sus' && this.phase === 'clue' && this.q.who.includes(m.v)) { (p.sus ||= {})[this.q.n] = m.v; Sound.play('pop'); this.suspects(); }
    if (m.t === 'rx' && RX[m.e] && !$('#film').hidden && Date.now() - (p.rt || 0) > 350) { p.rt = Date.now(); p.rx = (p.rx || 0) + 1; const i = document.createElement('i'); i.textContent = RX[m.e]; const b = document.createElement('b'); b.textContent = p.name; i.append(b); i.style.left = 4 + rnd(88) + '%'; i.style.setProperty('--r', rnd(30) - 15 + 'deg'); $('#react').append(i); setTimeout(() => i.remove(), 3700); }
    if (m.t === 'ready' && m.sid === this.sid) { p.ready = true; this.dots(); }
    if (m.t === 'vote' && this.q && m.k === this.q.k && this.q.opts.some(o => o[0] === m.v)) { const first = !(p.id in this.votes); this.votes[p.id] = m.v; if (first) Sound.play('vote'); this.dots(); }
  },
  names() { $('#names').innerHTML = this.players.map(p => `<li>${esc(p.name)}</li>`).join(''); const n = this.players.filter(p => p.on).length; $('#start').disabled = n < 2; $('#start').textContent = n < 2 ? 'Waiting for players' : `Start with ${n} players`; $('#tip').textContent = n === 2 ? 'Better with 4 or 5. With 2 there is never a traitor.' : ''; },
  push() { if (!this.link || this.manual) return; this.n++; this.link.send('s', { sid: this.sid, n: this.n + Date.now() * 10, phase: this.phase, players: this.players.map(p => ({ id: p.id, name: p.name })), q: this.q, end: this.endInfo }, true); },
  priv(p) { if (this.link && p.role) this.link.send('p/' + p.id, { sid: this.sid, bad: p.role === 'bad', c1: p.c1, c2: p.c2, role: p.role === 'bad' ? badText(this.X) : '', award: p.award || '' }, true); },
  /* ---- start ---- */
  begin(manual) {
    this.manual = manual; this.sid = Math.random().toString(36).slice(2, 8); this.votes = {}; this.log = {}; this.endInfo = null; this.players = this.players.filter(p => p.on || Date.now() - p.seen < 240000);
    let last; try { last = localStorage.getItem('six-last'); } catch {} const pool = CREATURES.filter(c => c !== last); this.X = pool[rnd(pool.length)]; try { localStorage.setItem('six-last', this.X); } catch {}
    const awake = this.players.filter(p => p.on), bad = awake.length >= 3 && rnd(3) < 2 ? this.players.indexOf(awake[rnd(awake.length)]) : -1; this.players.forEach((p, i) => { p.role = i === bad ? 'bad' : 'good'; p.c1 = p.c2 = p.award = ''; p.ready = false; p.sus = {}; p.rx = 0; });
    this.enter(); this.run(0, []);
  },
  enter() { $('#poster').innerHTML = ''; Stage.key = ''; Sound.start(); $('#lobby').hidden = true; $('#film').hidden = false; document.body.style.overflow = 'hidden'; $('#result').hidden = true; try { navigator.wakeLock?.request('screen').catch(() => {}); } catch {} if (!/claude/.test(location.hostname)) (parent===window?()=>document.documentElement.requestFullscreen?.()??Promise.resolve():()=>Promise.resolve())().catch(() => {}); },
  save(step, res) { try { sessionStorage.setItem('six-game', JSON.stringify({ code: this.code, sid: this.sid, manual: this.manual, step, res, X: this.X, log: this.log, players: this.players.map(({ id, name, role, c1, c2, sus, rx }) => ({ id, name, role, c1, c2, sus, rx })) })); } catch {} },
  load() { try { return JSON.parse(sessionStorage.getItem('six-game')); } catch { return null; } },
  resume(sv) { this.X = sv.X; this.manual = sv.manual; this.sid = sv.sid; this.log = sv.log; this.votes = {}; this.players = sv.players.map(p => ({ ...p, on: true, seen: sv.manual ? 1e15 : Date.now() })); this.enter(); this.run(sv.step, sv.res); },
  /* ---- the film ---- */
  async run(from, res) {
    const S = this.S = { X: this.X }, token = this.token = {}; Stage.reset(); Stage.draw(); this.paused = false;
    if (!from) { await this.roles(); if (token !== this.token) return; }
    const g = story(S); let r = g.next(), i = 0, k = 0;
    while (!r.done) {
      const s = r.value; let a;
      if (i < from) { if (s.v) Stage.apply({ ...s.v, pan: undefined }, s.who); if (s.k === 'choice') a = res[k++]; }
      else {
        if (i % 1 === 0) this.save(i, res);
        if (s.k === 'say') await this.sayLine(s); else if (s.k === 'act') { this.show(s.v); await this.hold(s.ms); } else if (s.k === 'clues') await this.clues(s.n, s.who); else if (s.k === 'choice') { a = await this.choose(s); res = [...res, a]; k++; } else if (s.k === 'guess') await this.guess(); else if (s.k === 'end') { this.finish(); return; }
        if (token !== this.token) return;
      }
      r = g.next(a); i++;
    }
  },
  show(v, who) { Stage.apply(v, who); if (v.amb) Sound.ambience(v.amb); if (v.sfx) Sound.play(v.sfx); },
  async hold(ms) { this.skipf = false; let t = 0; ms /= this.speed; while (t < ms && !this.skipf) { await wait(Math.min(50, ms - t)); if (!this.paused) t += 50; } },
  skip() { if (this.paused) this.pause(); this.skipf = true; this.cur?.stop(); },
  pause() { if (!$('#panel').hidden && !this.paused) return; this.paused = !this.paused; $('#pause').textContent = this.paused ? 'Play' : 'Pause'; if (Sound.ctx) this.paused ? Sound.ctx.suspend() : Sound.ctx.resume(); $('#film').classList.toggle('paused', this.paused); },
  async sayLine(s) {
    this.show(s.v, s.who); $('#cap').innerHTML = `<b>${esc(s.v.blind ? 'In the dark' : NAMES[s.who] || (s.who === 'ROSE' ? 'Rose' : WHO[s.who]))}</b>${esc(s.t)}`; this.skipf = false; await this.hold(s.v.sfx ? 380 : 90); Stage.talk(s.who, true);
    const a = this.speed > 1 ? null : await Sound.speak(Sound.lineId(s.who + s.t)).catch(() => null); if (a) { this.cur = a; await a.done; this.cur = null; } else await this.hold(s.t.length * 62 + 700);
    Stage.talk(s.who, false); await this.hold(430); $('#cap').innerHTML = '';
  },
  /* ---- panels ---- */
  panel(h) { const p = $('#panel'); p.hidden = false; p.innerHTML = h; return p; },
  close() { $('#panel').hidden = true; $('#panel').innerHTML = ''; },
  dots() { const d = $('#dots'); if (d) d.innerHTML = this.players.map(p => `<span class="${(this.phase === 'role' ? p.ready : p.id in this.votes) ? 'in' : ''} ${p.on ? '' : 'off'}">${esc(p.name)}</span>`).join(''); },
  async clock(secs, done) { this.more = 0; const t0 = Date.now(), el = $('#clock'); let last; const S = secs * 1000 / this.speed; this.skipf = false; for (;;) { const left = Math.ceil((S + (this.more || 0) - (Date.now() - t0)) / 1000 * this.speed); if (left <= 0 || this.skipf || done?.()) break; if (left !== last) { last = left; if (el) el.textContent = left; Sound.play(left <= 5 ? 'tick' : 'pulse'); } await wait(80); } },
  here() { return this.players.filter(p => p.on); },
  async roles() {
    this.phase = 'role'; this.q = null; this.players.forEach(p => this.priv(p)); this.push(); Sound.ambience('station');
    if (this.manual) await this.pass(p => p.role === 'bad' ? '<b>You are the traitor.</b> ' + badText(this.X) : '<b>You are a passenger.</b> Find the creature. Someone in this room may be working for it.', 'Your secret role');
    else { this.panel(`<h2>Look at your phone.</h2><p>Everyone has a secret role. One of you may be a traitor. Or maybe nobody is.</p><div class="clock" id="clock"></div><div class="dots" id="dots"></div>`); this.dots(); await this.clock(40, () => this.here().every(p => p.ready)); }
    this.phase = 'watch'; this.push(); this.panel(`<h2>Six passengers. One of them is not human.</h2><p>Find it before the last stop. Throw it off the train.</p>`); Sound.play('boom'); await this.hold(6500); this.close();
  },
  async pass(text, title) { for (const p of this.players) { await new Promise(r => { this.panel(`<h2>${esc(p.name)}, come closer.</h2><p>Everybody else, close your eyes.</p><button class="btn">Show me</button>`).querySelector('button').onclick = r; }); await new Promise(r => { this.panel(`<p>${title}</p><div class="secret" style="max-width:24em">${text(p)}</div><button class="btn">Hide it</button>`).querySelector('button').onclick = r; }); } this.close(); },
  suspects() { const d = $('#sus'); if (!d) return; const q = this.q, c = q.who.map(w => this.players.filter(p => p.sus?.[q.n] === w).length), mx = Math.max(...c, 1); d.innerHTML = q.who.map((w, i) => `<div class="${c[i] && c[i] === mx ? 'hot' : ''}">${mug(w)}<b>${NAMES[w]} ${c[i]}</b><em style="--w:${c[i] / Math.max(1, this.here().length) * 100}%"></em></div>`).join(''); },
  async clues(n, who) {
    const good = shuffle(this.players.filter(p => p.role === 'good')); good.forEach((p, i) => p['c' + n] = clueList(this.X, n)[i % 5]); this.players.filter(p => p.role === 'bad').forEach(p => p['c' + n] = lie(this.X, n));
    this.phase = 'clue'; this.q = { n, who }; this.players.forEach(p => this.priv(p)); this.push();
    if (this.manual) await this.pass(p => (p.role === 'bad' ? '<b>Your lie. Say this, or make up your own:</b><br>' : '') + esc(p['c' + n]), 'Your secret clue');
    this.panel(`<h2>${n === 1 ? 'Everyone has a clue. Talk.' : 'New clues. Who is lying?'}</h2><p>${this.manual ? 'Say what you know, or keep it to yourself.' : 'It is on your phone. Say what it says, or keep it to yourself. Then mark your suspect. Nobody sees who marked whom.'}</p>${this.manual ? '' : '<div class="sus" id="sus"></div>'}<div class="clock" id="clock"></div><div class="row"><button class="btn ghost" id="more">30 more seconds</button><button class="btn ghost" id="go">We\'re done talking</button></div>`); this.suspects(); $('#more').onclick = () => this.more += 30000 / this.speed;
    let d = false; $('#go').onclick = () => d = true; await this.clock(TALK, () => d); this.phase = 'watch'; this.q = null; this.close(); this.push();
  },
  async poll(id, text, opts, secs, again) {
    this.votes = {}; this.phase = 'vote'; this.q = { k: id + (again ? '2' : '') + this.sid, text, opts, again }; this.push(); let pick = null;
    this.panel(`<h2>${esc(text)}</h2><div class="opts">${opts.map(([v, l]) => `<button data-o="${v}">${id === 'out' ? mug(v, 'scared') : ''}${esc(l)}</button>`).join('')}</div>${this.manual ? '<p>Talk, then close your eyes and raise your hands. Click the winner.</p>' : '<div class="clock" id="clock"></div><div class="dots" id="dots"></div>'}`);
    document.querySelectorAll('[data-o]').forEach(b => b.onclick = () => { if (this.manual || !this.here().length) pick = b.dataset.o; }); this.dots();
    if (this.manual) { while (!pick) await wait(80); return { top: [pick], n: null }; }
    let full = 0; await this.clock(secs, () => { if (pick) return true; const all = this.here().length && this.here().every(p => p.id in this.votes); if (!all) { full = 0; return false; } full = full || Date.now(); return Date.now() - full > 1200 / this.speed; });
    const n = Object.fromEntries(opts.map(o => [o[0], 0])); Object.values(this.votes).forEach(v => n[v]++); const mx = Math.max(...Object.values(n)); return { top: pick ? [pick] : mx ? opts.map(o => o[0]).filter(v => n[v] === mx) : [], n };
  },
  async choose(s) {
    Sound.play('chime'); let r = await this.poll(s.id, s.q, s.opts, VOTE), train = false;
    if (r.top.length > 1) { this.phase = 'watch'; this.push(); this.panel(`<h2>It's a tie. Argue.</h2><div class="clock" id="clock"></div>`); await this.clock(10); r = await this.poll(s.id, s.q, s.opts, 15, true); }
    if (r.top.length !== 1) train = true; const w = train ? s.star : r.top[0]; this.log[s.id] = { w, n: r.n, train }; if (s.id === 'out') this.log.by = { ...this.votes };
    this.phase = 'watch'; this.q = null; this.push(); Sound.play('win'); this.panel(`<h2>${train ? 'You could not decide. The train did.' : esc(s.q)}</h2><div class="opts">${s.opts.map(([v, l]) => `<div class="${v === w ? 'win' : 'lose'}">${s.id === 'out' ? mug(v, v === w ? 'scared' : 'neutral') : ''}${esc(l)}${r.n ? `<small>${r.n[v]} ${r.n[v] === 1 ? 'vote' : 'votes'}</small>` : ''}</div>`).join('')}</div>`); await wait(2600 / this.speed); this.close(); return w;
  },
  async guess() { if (this.manual || this.players.length < 3) return; const r = await this.poll('guess', 'Who was the traitor?', [...this.players.map(p => [p.id, p.name]), ['-', 'Nobody']], 25); const bad = this.players.find(p => p.role === 'bad'), ans = bad ? bad.id : '-'; this.log.guess = this.players.filter(p => this.votes[p.id] === ans && p !== bad).map(p => p.name); this.phase = 'watch'; this.q = null; this.push(); this.close(); },
  /* ---- result ---- */
  finish() {
    const S = this.S, bad = this.players.find(p => p.role === 'bad'), e = ENDS[S.end], v = this.log.out?.n, out = NAMES[S.out]; Sound.ambience('none');
    const nums = v ? Object.values(v).sort((a, b) => b - a) : null, threw = `We threw out ${out}${nums && !this.log.out.train ? `, ${nums[0]} to ${nums.slice(1).reduce((a, b) => a + b, 0)}` : ''}.`, inn = S.out === S.X ? `It was ${S.X === 'COLE' ? 'him' : 'her'}.` : `${out} was innocent.`;
    const tr = bad ? (S.end === 'A' ? `${bad.name} was working for it. You threw it out anyway.` : `${bad.name} was working for it. You never had a chance.`) : this.players.length < 3 ? 'There was no traitor.' : S.end === 'A' ? 'There was no traitor. You trusted each other.' : 'There was no traitor. You did this to each other.';
    const g = this.log.guess, gl = g ? (g.length ? `${g.join(', ')} guessed right.` : 'Nobody guessed right.') : '';
    const aw = [], got = new Set(), give = (p, t, d) => { if (!p || got.has(p.id) || aw.length > 3) return; got.add(p.id); p.award = `${t}: ${d}`; aw.push([t, `${p.name} ${d}`]); }, N = NAMES[S.X], good = this.players.filter(p => p.role === 'good');
    if (!this.manual) { const k = (this.log.by || {}); if (bad && S.end !== 'A') give(bad, 'Silver tongue', 'lied to all of you and got away with it.'); if (bad && S.end === 'A') give(bad, 'Worst liar on board', 'had one job.');
      give(good.find(p => p.sus?.[1] === S.X) , 'Sharpest eyes', `suspected ${N} from the very first clue.`); give(good.find(p => p.sus?.[2] === S.X || k[p.id] === S.X), 'Detective', `worked out it was ${N}.`);
      give([...this.players].sort((a, b) => (b.rx || 0) - (a.rx || 0)).find(p => p.rx > 4), 'Loudest passenger', 'could not stop reacting.'); give(good.find(p => p.sus?.[1] && p.sus[1] !== S.X && p.sus[2] !== S.X && k[p.id] && k[p.id] !== S.X), 'Would pet the monster', `never once suspected ${N}.`); }
    $('#ra').innerHTML = aw.map(([t, d]) => `<li><b>${esc(t)}</b>${esc(d)}</li>`).join(''); this.players.forEach(p => this.priv(p));
    this.endInfo = { id: S.end, name: e[0], line: tr, share: `SIX PASSENGERS\n${threw} ${inn}\nEnding: ${e[0]}` }; this.phase = 'end'; this.push();
    $('#result').hidden = false; $('#rt').textContent = tr; $('#rg').textContent = gl; $('#rs').textContent = WHY[S.X] + ' Next time it will be somebody else.';
    const c = $('#rc'), x = c.getContext('2d'), F = '"Barlow Condensed","Arial Narrow",sans-serif'; c.width = 1080; c.height = 1080; x.fillStyle = '#0a1024'; x.fillRect(0, 0, 1080, 1080);
    for (let i = 0; i < 6; i++) { const X = 72 + i * 158; x.fillStyle = i === ({ COLE: 2, INES: 5, HALE: 0, JUNE: 4 }[S.out]) ? '#05070f' : '#ffcf7d'; x.beginPath(); x.roundRect(X, 90, 136, 200, 20); x.fill(); x.fillStyle = '#1a1420'; if (x.fillStyle && !(i === ({ COLE: 2, INES: 5, HALE: 0, JUNE: 4 }[S.out]))) { x.beginPath(); x.arc(X + 68, 190, 34, 0, 7); x.fill(); x.beginPath(); x.ellipse(X + 68, 290, 56, 62, 0, Math.PI, 0); x.fill(); } }
    const T = (t, y, s, col, w = 700) => { x.fillStyle = col; x.font = `${w} ${s}px ${F}`; let l = ''; for (const k of t.split(' ')) { if (x.measureText(l + k).width > 930 && l) { x.fillText(l, 72, y); y += s * 1.08; l = ''; } l += k + ' '; } x.fillText(l, 72, y); return y + s * 1.15; };
    let y = T(e[0], 440, 128, '#f3efe4'); y = T(threw, y + 8, 60, '#ffcf7d'); y = T(inn, y, 60, '#ffcf7d'); T(tr, y + 26, 46, '#a9b0c2'); T('SIX PASSENGERS', 1020, 40, '#f3efe4');
    $('#savec').onclick = () => { const a = document.createElement('a'); a.download = 'six-passengers.png'; a.href = c.toDataURL('image/png'); a.click(); }; $('#again').onclick = () => { this.players.forEach(p => p.ready = false); this.begin(this.manual); }; $('#home').onclick = () => { try { sessionStorage.removeItem('six-game'); } catch {} location.reload(); };
    try { sessionStorage.removeItem('six-game'); } catch {}
  },
};
{ const j = new URLSearchParams(location.search).get('j'); if (j && /^[A-Za-z]{4}$/.test(j)) Phone.go(j.toUpperCase()); else { Game.init(); if (parent !== window) { document.body.classList.add('inframe'); parent.postMessage({ nl: 'train', code: Game.code }, location.origin); } }
  if ($('#codeform')) $('#codeform').onsubmit = e => { e.preventDefault(); const v = $('#codein').value.trim().toUpperCase(); if (/^[A-Z]{4}$/.test(v)) { const u = new URL(location.href); u.searchParams.set('j', v); location.href = u.href; } }; }
