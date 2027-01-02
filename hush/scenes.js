/* Not a Sound: every picture. The sets are in hush/p. Players by candle light are toys/n<look>_<mood> */
const NP = n => plate('hush', n), night = (p, m = 'neutral') => `<g class="idle">${toyImg(`n${p.look}_${m}`, 'm0 mx')}${toyImg(`n${p.look}_neutral`, 'mn')}${toyImg(`n${p.look}_talk`, 'm1')}</g>`, lay = n => `<image href="${ROOT}hush/p/${n}.webp" x="-800" y="-872" width="1600" height="900"/>`;
const cand = (x, y, s, on) => `<g transform="translate(${x},${y}) scale(${s})">${on ? '<circle cy="-420" r="620" fill="url(#ncan)" class="nfl"/>' : ''}<image href="${ROOT}hush/p/candle_${on ? 'on' : 'off'}.webp" x="-800" y="-857" width="1600" height="900"/></g>`, cands = (n, y = 905, s = .36) => [0, 1, 2].map(i => cand(590 + i * 210, y, s, i < n)).join('');
const NDEF = `<defs><radialGradient id="ncan"><stop offset="0" stop-color="#ffb860" stop-opacity=".55"/><stop offset=".45" stop-color="#e8913a" stop-opacity=".18"/><stop offset="1" stop-color="#e8913a" stop-opacity="0"/></radialGradient></defs>`;
const itAt = z => `translate(${800 + Math.sin(z * 9) * 26}px,${640 + z * z * 400}px) scale(${.4 + z * .98})`;
const NS = {
  z: 0, out: () => F16(NP('out')), stairs: () => F16(NP('stairs')), shut: () => F16(NP('shut')), wallphone: () => F16(`<g class="shake">${NP('phone')}</g>`), scare: (k = 1) => F16(NP('scare' + k)),
  radio: n => F16(`${NDEF}${NP('radio')}${[0, 1, 2].map(i => cand([250, 410, 1330][i], [800, 850, 820][i], .5, i < n)).join('')}`),
  room(n, z, ps, prop = 'plain') { this.z = z; const s = ps.length > 6 ? 1.12 : ps.length > 4 ? 1.3 : 1.55; return F16(`${NDEF}${NP('room_b')}<g id="itg" style="transform:${itAt(z)}">${['plain', 'hat', 'sock', 'wig', 'open'].map(k => `<g class="itp" data-p="${k}" style="display:${k === prop ? '' : 'none'}">${lay('it_' + k)}</g>`).join('')}</g>${row(ps, 530, s, 'x', 110, 1490, p => night(p, z > .45 ? 'scared' : 'neutral')).replace(/<g class="ch"/g, '<g class="ch nch"')}${NP('room_f')}${cands(n)}<rect width="1600" height="900" fill="#02040a" opacity="${(3 - n) * .17}"/>`); },
  move(z) { if (Math.abs(z - this.z) < .03) return; const b = this.z < .45 !== z < .45; this.z = z; const g = $('#itg'); if (g) g.style.transform = itAt(z); if (b) document.querySelectorAll('.nch .m0').forEach(i => i.setAttribute('href', i.getAttribute('href').replace(/_(neutral|scared)/, z > .45 ? '_scared' : '_neutral'))); },
  dress(p) { document.querySelectorAll('.itp').forEach(g => g.style.display = g.dataset.p === p ? '' : 'none'); },
  door: (a, b) => F16(`${NP('porch_b')}${at(520, 470, 2, night(a, 'scared'), a.id)}${at(1080, 470, 2, night(b, 'scared'), b.id)}${NP('porch_f')}`),
  back: ps => F16(`${NP('back')}${row(ps, 560, ps.length > 6 ? 1.15 : ps.length > 4 ? 1.35 : 1.6, 'x', 80, 1520, p => night(p))}`),
  fake: p => F16(`${NP('porch_b')}${at(800, 430, 2.5, `<g class="idle">${toyImg(`n${p.look}_fake`)}</g>`, p.id)}`),
  free: (ps, f) => F16(`${NP('free')}${row(ps, 590, ps.length > 6 ? 1.15 : ps.length > 4 ? 1.35 : 1.6, 'x', 120, 1480, p => f(p) ? `<g class="idle">${toyImg(`n${p.look}_fake`)}</g>` : toy(p.look, 'cheer'))}`),
};
