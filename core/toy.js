/* The toy look. Every player is a small 3D figure, drawn from pictures in toys/. Loaded by the big screen and by the phone.
   Head in the middle (0,0), 150 units for one "metre" of toy. */
const ROOT = document.currentScript.src.replace(/core\/toy\.js.*$/, ''), toySrc = n => `${ROOT}toys/${n}.webp`;
const DEFS = '';
const MOOD = { neutral: 'neutral', smile: 'smile', happy: 'cheer', cheer: 'cheer', scared: 'scared', sad: 'sad', angry: 'angry', talk: 'talk' };
const toyImg = (n, c = '') => `<image class="${c}" href="${toySrc(n)}" x="-180" y="-151" width="360" height="360"/>`;
const toy = (n, e = 'neutral') => `<g class="idle">${toyImg(n + '_' + (MOOD[e] || 'neutral'), 'm0')}${toyImg(n + '_talk', 'm1')}</g>`;
/* sideways, with a nose of length k (0 honest, 8 terrible) */
const noseImg = (l, k, c = '') => `<image class="${c}" href="${toySrc(`${l}_nose${k}`)}" x="-149" y="-152" width="${k > 6 ? 721 : 515}" height="360.5"/>`;
/* a full picture, or a see-through layer in front of somebody */
const plate = (film, n) => `<image href="${ROOT}${film}/p/${n}.webp" width="1600" height="900" preserveAspectRatio="xMidYMid slice"/>`;
const Toys = {
  c: {}, get(src) { return this.c[src] ||= new Promise(r => { const i = new Image(); i.onload = () => (i.decode ? i.decode().catch(() => {}) : Promise.resolve()).then(() => r(i)); i.onerror = () => { delete this.c[src]; r(null); }; i.src = src; }); },
  sprite(n) { return this.get(toySrc(n)); },
  look(l) { for (const m of ['neutral', 'talk', 'smile', 'scared', 'sad', 'angry', 'cheer']) this.sprite(`${l}_${m}`); }, noses(l) { return Promise.all([...Array(9)].map((_, k) => this.sprite(`${l}_nose${k}`))); },
  plates(film, a) { return Promise.all(a.map(n => this.get(`${ROOT}${film}/p/${n}.webp`))); },
};
