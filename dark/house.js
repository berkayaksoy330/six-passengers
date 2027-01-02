/* Lights Out: the house. 32 by 18 tiles, seen from above. Walls, doors, furniture, and how to walk through them */
const DW = 32, DH = 18, DT = 50;
const DROOM = [
  { n: 'Kitchen', x: 1, y: 1, w: 8, h: 6, c: '#56604a' }, { n: 'Living room', x: 10, y: 1, w: 11, h: 6, c: '#6b4a3c' }, { n: 'Study', x: 22, y: 1, w: 9, h: 6, c: '#4d4a68' }, { n: 'Hall', x: 1, y: 8, w: 30, h: 2, c: '#5c4a44' },
  { n: 'Bedroom', x: 1, y: 11, w: 7, h: 6, c: '#4b5570' }, { n: 'Bathroom', x: 9, y: 11, w: 5, h: 6, c: '#5b7376' }, { n: 'Nursery', x: 15, y: 11, w: 7, h: 6, c: '#70506a' }, { n: 'Garage', x: 23, y: 11, w: 8, h: 6, c: '#4c4f55' }];
const DDOOR = [[4, 7, 2, 1], [14, 7, 2, 1], [26, 7, 2, 1], [4, 10, 2, 1], [11, 10, 2, 1], [18, 10, 2, 1], [26, 10, 2, 1], [9, 3, 1, 2], [21, 4, 1, 2], [8, 13, 1, 2], [22, 13, 1, 2]];
/* s: can be searched, w: a wardrobe somebody can be locked in */
const DFURN = [
  { n: 'fridge', x: 1, y: 1, w: 1, h: 2, c: '#d9e2e8', s: 1 }, { n: 'oven', x: 4, y: 1, w: 2, h: 1, c: '#3c4046', s: 1 }, { n: 'bin', x: 8, y: 6, w: 1, h: 1, c: '#7d8a5a', s: 1 },
  { n: 'bookshelf', x: 11, y: 1, w: 3, h: 1, c: '#8a5630', s: 1 }, { n: 'sofa', x: 13, y: 4, w: 4, h: 1, c: '#2f8a80', s: 1 }, { n: 'piano', x: 16, y: 1, w: 2, h: 1, c: '#1f1a20', s: 1 }, { n: 'wardrobe', x: 20, y: 1, w: 1, h: 2, c: '#7a4528', w1: 1 },
  { n: 'desk', x: 25, y: 2, w: 3, h: 1, c: '#8a5630', s: 1 }, { n: 'safe', x: 30, y: 1, w: 1, h: 1, c: '#8d99ad', s: 1 }, { n: 'globe', x: 30, y: 6, w: 1, h: 1, c: '#3aa0d8', s: 1 }, { n: 'wardrobe', x: 22, y: 1, w: 1, h: 2, c: '#7a4528', w1: 1 },
  { n: 'bed', x: 1, y: 14, w: 2, h: 3, c: '#b8c4e0', s: 1 }, { n: 'drawers', x: 7, y: 11, w: 1, h: 1, c: '#9a6a3c', s: 1 }, { n: 'wardrobe', x: 1, y: 11, w: 1, h: 2, c: '#7a4528', w1: 1 },
  { n: 'bathtub', x: 10, y: 16, w: 3, h: 1, c: '#eef4f6', s: 1 }, { n: 'toilet', x: 13, y: 11, w: 1, h: 1, c: '#eef4f6', s: 1 },
  { n: 'toy box', x: 15, y: 16, w: 2, h: 1, c: '#e0b84a', s: 1 }, { n: 'crib', x: 17, y: 13, w: 2, h: 1, c: '#e8d6e0', s: 1 }, { n: 'wardrobe', x: 21, y: 16, w: 1, h: 1, c: '#7a4528', w1: 1 },
  { n: 'car', x: 26, y: 13, w: 3, h: 2, c: '#b8403a', s: 1 }, { n: 'tool shelf', x: 23, y: 16, w: 3, h: 1, c: '#8a7a50', s: 1 }, { n: 'workbench', x: 29, y: 11, w: 2, h: 1, c: '#8a5630', s: 1 }];
const DBOX = { n: 'fuse box', x: 1, y: 8, w: .3, h: 1 }, DEXIT = { x: 31, y: 8, w: 1, h: 2 };
const House = {
  reset() { this.g = Array.from({ length: DH }, () => new Uint8Array(DW)); this.f = Array.from({ length: DH }, () => new Uint8Array(DW)); const fill = (g, r, v) => { for (let y = r.y ?? r[1]; y < (r.y ?? r[1]) + (r.h ?? r[3]); y++) for (let x = r.x ?? r[0]; x < (r.x ?? r[0]) + (r.w ?? r[2]); x++) g[y][x] = v; }; DROOM.forEach(r => fill(this.g, r, 1)); DDOOR.forEach(d => fill(this.g, d, 1)); DFURN.forEach(f => fill(this.f, f, 1)); this.open = 0; },
  exit() { this.open = 1; this.g[8][31] = this.g[9][31] = 1; },
  floor(x, y) { return !!(this.g[Math.floor(y)]?.[Math.floor(x)]); }, free(x, y) { const a = Math.floor(x), b = Math.floor(y); return !!(this.g[b]?.[a]) && !this.f[b][a]; },
  fits(x, y, r = .3) { return this.free(x - r, y - r) && this.free(x + r, y - r) && this.free(x - r, y + r) && this.free(x + r, y + r); },
  room(x, y) { const r = DROOM.find(r => x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h); return r || DROOM[3]; },
  move(o, dx, dy) { if (this.fits(o.x + dx, o.y)) o.x += dx; if (this.fits(o.x, o.y + dy)) o.y += dy; },
  gap(o, f) { const dx = Math.max(f.x - o.x, 0, o.x - f.x - f.w), dy = Math.max(f.y - o.y, 0, o.y - f.y - f.h); return Math.hypot(dx, dy); },
  /* a free tile beside a piece of furniture */
  beside(f) { let b = null, bd = 9; for (let y = Math.floor(f.y) - 1; y <= f.y + f.h; y++) for (let x = Math.floor(f.x) - 1; x <= f.x + f.w; x++) { const c = { x: x + .5, y: y + .5 }, d = this.gap(c, f); if (this.free(c.x, c.y) && d < bd) { bd = d; b = c; } } return b; },
  spot(r) { for (let i = 0; i < 60; i++) { const x = r.x + .5 + rnd(r.w), y = r.y + .5 + rnd(r.h); if (this.free(x, y)) return { x, y }; } return { x: r.x + 1.5, y: r.y + 1.5 }; },
  /* distance from every tile to one goal */
  flow(gx, gy) { const D = new Int16Array(DW * DH).fill(-1), q = [Math.floor(gy) * DW + Math.floor(gx)]; D[q[0]] = 0; for (let i = 0; i < q.length; i++) { const k = q[i], x = k % DW, y = (k - x) / DW; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + a, Y = y + b, n = Y * DW + X; if (X < 0 || Y < 0 || X >= DW || Y >= DH || D[n] >= 0 || !this.g[Y][X] || this.f[Y][X]) continue; D[n] = D[k] + 1; q.push(n); } } return D; },
  /* walk one step along the way. Returns tiles left */
  step(o, D, d) { const x = Math.floor(o.x), y = Math.floor(o.y), here = D[y * DW + x]; if (here <= 0) return here; let b = null, bd = here; for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const v = D[(y + c) * DW + x + a]; if (v >= 0 && v < bd) { bd = v; b = [x + a + .5, y + c + .5]; } } if (!b) return here; const dx = b[0] - o.x, dy = b[1] - o.y, l = Math.hypot(dx, dy) || 1, s = Math.min(d, l); o.x += dx / l * s; o.y += dy / l * s; o.a = Math.atan2(dy, dx); return here; },
  /* how far light gets in one direction */
  ray(x, y, a, R) { const c = Math.cos(a) * .12, s = Math.sin(a) * .12; let d = 0; while (d < R) { x += c; y += s; d += .12; if (!this.floor(x, y)) return Math.min(R, d + .4); } return R; },
};
