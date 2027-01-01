// Film papercraft 5 detik: "Kucing & bola benang" (9:16, 30 fps).
// SPEC  subject: a ginger tabby on a braided rug in a forest clearing; it pats a yarn ball, two kittens pop out of hollow stumps
//       palette: pale moss page, deep pine + moss planting, ginger hero, raspberry yarn, mustard accents
//       motion : 0 flat print | 0.15 forest ripples up | 0.85 cat | 1.5 yarn rolls in | 3.05 pat | 3.5 kittens | 4.5 blink
//       camera : one crane-in, 5 s; life: petals, butterflies, cloud shadows, tail / ears / gaze
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, layeredCard, boxFold } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { glideSchedule, polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { renderScoreOffline } from 'papercraft/lib/paper-music.js';
import { createHarness } from 'papercraft/templates/popup-3d/harness.js';

const C = { page: '#aebd98', washA: '#8fa67c', washB: '#bcc6a2', teal: '#3f7355', tealL: '#86a468', plum: '#2f5a4c', lilac: '#a893b8', bark: '#7a5138', rust: '#b5573a', pink: '#e39aa6',
  berry: '#c23a5c', must: '#e0a63c', cream: '#f5ead2', ginger: '#dd8336', gingerD: '#b55a22', gingerL: '#f0aa5c', wood: '#a9714a', ink: '#33222c' };
const D = P2.draw2, PI = Math.PI, sh = P2.shade;
const H = createHarness({ ground: C.page, stock: '#f4f0ea', autoOpen: false, roam: true, crossTurn: 32, view: { pitch: 46, dist: 52, target: [0, 2, -2] },
  bounds: { x0: -30, x1: 30, z0: -50, z1: 26 }, subject: [0, 0],
  light: { leak: '#4f5a3a' },
  lens: { haze: '#9fb8a4', hazeStart: 26, hazeEnd: 70, hazeAmount: 0.4, shadowTint: '#14281e', aoTint: '#2e3a22', focusBand: 0.34, maxBlur: 13, exposure: 0.9, saturation: 1.02 } });
const { THREE } = H;
let rnd = P2.rng(5);
const between = (a, b) => a + rnd() * (b - a), pick = (a) => a[Math.floor(rnd() * a.length)];
const clamp = (x) => Math.min(1, Math.max(0, x)), ss = (a, b, t) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); };

// ---- the yarn's route: in from the right, a stop at the cat's paw, then away to the front ---------------------------
const BR = 1.25, HIT = [4.15, 1.3];
const inP = P2.pathLine([[15, -7], [11.5, -2.6], [9, 2.2], [6.4, 3], HIT], { step: 0.2 }).pts;
const outP = P2.pathLine([HIT, [5.3, 3.2], [4.4, 5.6], [2.4, 6.9], [0.6, 6.9]], { step: 0.2 }).pts;
const route = inP.concat(outP.slice(1)), cum = [0];
for (let i = 1; i < route.length; i++) cum.push(cum[i - 1] + Math.hypot(route[i][0] - route[i - 1][0], route[i][1] - route[i - 1][1]));
const L1 = cum[inP.length - 1], L2 = cum[cum.length - 1];
const T_IN = [1.35, 2.75], T_HIT = 3.08;
const easeOut = (k) => 1 - (1 - k) ** 2.4;
const along = (t) => (t < T_HIT ? L1 * easeOut(clamp((t - T_IN[0]) / (T_IN[1] - T_IN[0]))) : L1 + (L2 - L1) * easeOut(clamp((t - T_HIT) / 1.75)));
const posAt = (s) => { let i = 1; while (i < cum.length - 1 && cum[i] < s) i++; const k = clamp((s - cum[i - 1]) / (cum[i] - cum[i - 1])); return [0, 1].map((j) => route[i - 1][j] + (route[i][j] - route[i - 1][j]) * k); };
const routeDist = (x, z) => Math.min(...route.map(([a, b]) => Math.hypot(a - x, b - z)));

// ---- printed page: washes, a stepping trail of paw prints from the cat house to the rug, the braided rug -------------
const RUG = [0, 0.6, 5.6, 4.5];
const trail = P2.pathLine([[-6, -9], [-7.6, -5.5], [-5, -3.5], [-3, -3]], { step: 0.4 }), trail2 = P2.pathLine([[-3.5, 26], [-6.5, 16], [-3, 10], [-2, 4]], { step: 0.4 });
H.printGround(({ g, ppu, X, Z, rnd, washes, torn, bandOf, drifts }) => {
  washes([C.washA, C.washA, C.washB, '#9db08f', C.washB]);
  const ell = (k) => Array.from({ length: 60 }, (_, i) => { const a = i / 60 * 2 * PI, w = 1 + 0.012 * Math.sin(a * 9); return [RUG[0] + Math.cos(a) * RUG[2] * k * w, RUG[1] + Math.sin(a) * RUG[3] * k * w]; });
  const paw = (x, z, a, s, col) => { g.save(); g.translate(X(x), Z(z)); g.rotate(a); g.fillStyle = col; const e = (u, v, r, q) => { g.beginPath(); g.ellipse(u * s * ppu, v * s * ppu, r * s * ppu, q * s * ppu, 0, 0, 7); g.fill(); };
    e(0, 0.16, 0.36, 0.28); e(-0.38, -0.2, 0.13, 0.17); e(-0.14, -0.4, 0.13, 0.18); e(0.14, -0.4, 0.13, 0.18); e(0.38, -0.2, 0.13, 0.17); g.restore(); };
  for (const tr of [trail, trail2]) {
    torn(bandOf(tr.pts, (u) => 1.25 + 0.15 * Math.sin(u * 17)), '#d3c3a0');
    for (let i = 3; i < tr.pts.length - 2; i += 3) { const [ax, az] = tr.pts[i - 1], [bx, bz] = tr.pts[i + 1], a = Math.atan2(bx - ax, -(bz - az)), sd = (i / 3) % 2 ? 1 : -1; paw(tr.pts[i][0] + Math.cos(a) * sd * 0.45, tr.pts[i][1] + Math.sin(a) * sd * 0.45, a, 0.8, P2.rgba('#6b4a38', 0.62)); }
  }
  const rings = [[1.0, C.cream], [0.94, C.teal], [0.79, C.cream], [0.73, C.must], [0.58, C.cream], [0.52, C.rust], [0.36, '#d9a5a8']];
  for (const [k, c] of rings) torn(ell(k), c, 'rgba(255,248,235,0.55)');
  for (const k of [0.97, 0.865, 0.76, 0.655, 0.55, 0.44]) { g.strokeStyle = 'rgba(50,25,45,0.28)'; g.lineWidth = 0.09 * ppu; g.setLineDash([0.3 * ppu, 0.24 * ppu]); g.beginPath(); ell(k).forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.closePath(); g.stroke(); } g.setLineDash([]);
  drifts((x, y) => { const r = rnd(); if (r < 0.6) { g.strokeStyle = P2.rgba(r < 0.3 ? C.teal : '#6f8f94', 0.6); g.lineWidth = 1.8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rnd() - 0.5) * 4, y - 5 - rnd() * 5); g.stroke(); }
    else { g.fillStyle = r < 0.8 ? C.cream : C.pink; for (let q = 0; q < 5; q++) { const t = q / 5 * 6.283; g.beginPath(); g.arc(x + Math.cos(t) * 2.6, y + Math.sin(t) * 2.6, 1.9, 0, 7); g.fill(); } } });
});

// ---- small printing helpers ------------------------------------------------------------------------------------------
const piece = (w, h, name, draw) => P2.drawnPiece(draw, { w, h, name });
const flower = (g, ink, x, y, r, petal, mid, n = 6) => { g.fillStyle = ink(petal); for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + 0.3; D.ell(g, x + Math.cos(a) * r * 0.62, y + Math.sin(a) * r * 0.62, r * 0.46, r * 0.36, a); } g.fillStyle = ink(mid); D.ell(g, x, y, r * 0.36, r * 0.36); };
const fishArt = (g, ink, x, y, s, c, how) => { g.fillStyle = ink(c, how); g.beginPath(); g.ellipse(x, y, 0.62 * s, 0.34 * s, 0, 0, 7); g.fill(); D.poly(g, [[x + 0.45 * s, y], [x + 0.98 * s, y + 0.36 * s], [x + 0.98 * s, y - 0.36 * s]]); g.fillStyle = ink(C.cream, 'print'); D.ell(g, x - 0.34 * s, y + 0.07 * s, 0.08 * s, 0.08 * s); D.rect(g, x - 0.1 * s, y - 0.2 * s, 0.07 * s, 0.4 * s); D.rect(g, x + 0.1 * s, y - 0.16 * s, 0.07 * s, 0.32 * s); };

// ---- the planting and props ------------------------------------------------------------------------------------------
const K = {
  tulips: () => { const c = pick([C.berry, C.must, C.pink]), s = Math.floor(rnd() * 1e6); return piece(6, 4.8, 'tulips', (g, ink) => { const r = P2.rng(s);
    g.fillStyle = ink(sh(C.teal, -0.12)); for (let i = 0; i < 7; i++) P2.fillLeaf(g, -1.2 + i * 0.4, 0, 1.9 + r() * 0.7, PI / 2 + (3 - i) * 0.17, 0.17);
    g.fillStyle = ink(C.tealL); D.ell(g, 0, 0.1, 1.4, 0.42);
    for (const [x, h] of [[-1.25, 2.3], [0, 3.0], [1.25, 2.5]]) { g.fillStyle = ink(C.teal); P2.fillLimb(g, x * 0.5, 0, x * 0.6, h * 0.5, x, h, 0.2, 0.16); g.fillStyle = ink(c); P2.fillLeaf(g, x - 0.1, h - 0.15, 1.05, PI / 2 + 0.45, 0.34); P2.fillLeaf(g, x + 0.1, h - 0.15, 1.05, PI / 2 - 0.45, 0.34); g.fillStyle = ink(sh(c, 0.22)); P2.fillLeaf(g, x, h - 0.2, 1.0, PI / 2, 0.36); } }); },
  daisies: () => { const c = pick([C.cream, C.cream, C.lilac]); return piece(7, 5, 'daisies', (g, ink) => { g.fillStyle = ink(sh(C.tealL, -0.2)); for (let i = 0; i < 6; i++) P2.fillLeaf(g, -1 + i * 0.4, 0, 1.7, PI / 2 + (2.5 - i) * 0.24, 0.2);
    for (const [x, h, r] of [[-1.5, 2.1, 0.8], [0.15, 3.2, 0.95], [1.6, 2.3, 0.75]]) { g.fillStyle = ink(C.teal); P2.fillLimb(g, x * 0.35, 0, x * 0.5, h * 0.6, x, h, 0.2, 0.15); flower(g, ink, x, h, r, c, C.must, 8); } g.fillStyle = ink(C.tealL); D.ell(g, 0, 0.1, 1.3, 0.4); }); },
  lavender: () => piece(4.6, 4.6, 'lavender', (g, ink) => { for (const [x, h] of [[-1.15, 2.5], [-0.4, 3.3], [0.4, 3.0], [1.15, 2.4]]) { g.fillStyle = ink(C.teal); P2.fillLimb(g, x * 0.4, 0, x * 0.5, h * 0.5, x, h, 0.18, 0.13); for (let k = 0; k < 5; k++) { g.fillStyle = ink(k % 2 ? C.lilac : C.plum); D.ell(g, x * (0.72 + k * 0.07), h - 1.1 + k * 0.3, 0.34 - k * 0.035, 0.2); } } g.fillStyle = ink(C.tealL); D.ell(g, 0, 0.1, 1.0, 0.45); }),
  bowl: () => piece(3.6, 2, 'bowl', (g, ink) => { fishArt(g, ink, -0.15, 1.3, 1.1, C.must); g.fillStyle = ink(C.berry); D.poly(g, [[-1.6, 1.05], [1.6, 1.05], [1.2, 0], [-1.2, 0]]); g.fillStyle = ink(C.cream); D.rect(g, -1.65, 0.9, 3.3, 0.22, 0.1); g.fillStyle = ink(C.cream, 'print'); D.ell(g, 0, 0.4, 0.2, 0.16); for (const x of [-0.24, -0.08, 0.08, 0.24]) D.ell(g, x, 0.66, 0.07, 0.09); }),
  milk: () => piece(1.7, 3.1, 'milk', (g, ink) => { g.fillStyle = ink('#dfe7ea'); D.rect(g, -0.65, 0, 1.3, 2.0, 0.28); D.rect(g, -0.34, 1.7, 0.68, 0.95, 0.1); g.fillStyle = ink(C.berry); D.rect(g, -0.42, 2.5, 0.84, 0.32, 0.1); g.fillStyle = ink(C.teal); D.rect(g, -0.65, 0.5, 1.3, 0.85); g.fillStyle = ink(C.cream, 'print'); D.ell(g, 0, 0.9, 0.3, 0.26); D.poly(g, [[-0.29, 0.95], [-0.25, 1.28], [-0.05, 1.1]]); D.poly(g, [[0.29, 0.95], [0.25, 1.28], [0.05, 1.1]]); }),
  basket: () => piece(4.2, 3.2, 'basket', (g, ink) => { for (const [x, y, r, c] of [[-0.85, 1.75, 0.85, C.teal], [0.9, 1.7, 0.8, C.must], [0.05, 2.1, 0.9, C.plum]]) { g.fillStyle = ink(c); D.ell(g, x, y, r, r); g.fillStyle = ink(sh(c, 0.3), 'print'); for (let k = -2; k < 3; k++) { D.rect(g, x - r * 0.7, y + k * r * 0.28, r * 1.4, 0.07); } }
    g.fillStyle = ink(C.wood); D.poly(g, [[-1.85, 1.5], [1.85, 1.5], [1.45, 0], [-1.45, 0]]); g.fillStyle = ink(sh(C.wood, 0.28), 'print'); for (let j = 0; j < 3; j++) for (let i = 0; i < 5; i++) D.rect(g, -1.45 + i * 0.6 + (j % 2) * 0.28, 0.2 + j * 0.4, 0.38, 0.2, 0.06); g.fillStyle = ink(sh(C.wood, 0.15)); D.rect(g, -1.95, 1.35, 3.9, 0.32, 0.14); }),
  mouse: () => piece(3.6, 1.7, 'mouse', (g, ink) => { g.fillStyle = ink(C.pink); P2.fillLimb(g, 0.8, 0.35, 1.3, 1.2, 1.6, 0.75, 0.17, 0.12); g.fillStyle = ink('#8d8a9c'); g.beginPath(); g.ellipse(0, 0, 1.15, 1.1, 0, 0, PI); g.fill(); D.poly(g, [[-0.9, 0], [-1.6, 0.25], [-0.75, 0.8]]); g.fillStyle = ink('#b3afc0'); D.ell(g, -0.35, 1.05, 0.36, 0.36); g.fillStyle = ink(C.pink); D.ell(g, -0.35, 1.05, 0.2, 0.2); g.fillStyle = ink(C.ink, 'print'); D.ell(g, -0.95, 0.5, 0.09, 0.1); g.fillStyle = ink(C.berry); D.ell(g, -1.55, 0.25, 0.13, 0.12); }),
  sign: () => piece(4, 4, 'sign', (g, ink) => { g.fillStyle = ink(sh(C.wood, -0.2)); D.rect(g, -0.2, 0, 0.4, 2.3); g.fillStyle = ink(C.wood); D.rect(g, -1.65, 1.8, 3.3, 1.5, 0.25); fishArt(g, ink, -0.15, 2.55, 1.15, C.cream); }),
  fence: () => piece(6.2, 2.9, 'fence', (g, ink) => { g.fillStyle = ink(sh(C.cream, -0.2)); D.rect(g, -3, 0.5, 6, 0.3); D.rect(g, -3, 1.4, 6, 0.3); for (let i = 0; i < 6; i++) { const x = -2.5 + i; g.fillStyle = ink(i % 2 ? C.cream : '#e7dfd6'); D.poly(g, [[x - 0.36, 0], [x + 0.36, 0], [x + 0.36, 2.55], [x + 0.13, 2.15], [x - 0.13, 2.15], [x - 0.36, 2.55]]); g.fillStyle = ink(C.pink, 'print'); D.ell(g, x, 1.1, 0.11, 0.11); } }),
  fern: () => { const c = pick([C.teal, C.plum, C.tealL]); return piece(6, 3.4, 'fern', (g, ink) => { for (let k = 0; k < 2; k++) for (let i = 0; i < 7; i++) { g.fillStyle = ink(sh(c, k ? 0.2 : -0.12)); P2.fillLeaf(g, (i - 3) * 0.16, 0, (k ? 1.7 : 2.4) - Math.abs(i - 3) * 0.12, PI / 2 - (i - 3) * (k ? 0.36 : 0.32), 0.21); } g.fillStyle = ink(C.must, 'print'); for (let i = 0; i < 5; i++) D.ell(g, (i - 2) * 0.55, 1.15 - Math.abs(i - 2) * 0.15, 0.1, 0.1); }); },
  tree: () => { const c = pick(['#5f8a4e', '#7d9a4c', '#4c7a58']), s = Math.floor(rnd() * 1e6); return piece(8, 10.4, 'tree', (g, ink) => { const r = P2.rng(s);
    g.fillStyle = ink(C.bark); D.poly(g, [[-1, 0], [1, 0], [0.5, 4.6], [-0.5, 4.6]]); g.fillStyle = ink(sh(c, -0.25)); for (const [x, y, q] of [[-2, 5.4, 1.7], [2, 5.4, 1.7], [0, 5.7, 2.1], [-1.2, 7.6, 1.8], [1.3, 7.5, 1.8], [0, 8.3, 1.7]]) D.ell(g, x, y, q, q * 0.95);
    g.fillStyle = ink('#5d3c2c', 'print'); P2.fillLimb(g, 0, 3.4, 0, 5.2, -1.7, 6.5, 0.45, 0.15); P2.fillLimb(g, 0, 3.6, 0.2, 5.2, 1.7, 6.8, 0.42, 0.15); P2.fillLimb(g, 0, 4, 0, 6, 0.1, 8, 0.4, 0.15); D.ell(g, 0.05, 2.2, 0.26, 0.36);
    for (let i = 0; i < 26; i++) { const a = i * 2.4, q = Math.sqrt((i + 0.6) / 26) * 2.9; g.fillStyle = ink([c, sh(c, 0.25), '#c9b455', sh(c, 0.12)][i % 4]); P2.fillLeaf(g, Math.cos(a) * q, 6.5 + Math.sin(a) * q * 0.9, 1 + r() * 0.25, a, 0.32); } }); },
  pine: () => { const c = pick(['#2f6650', '#3c7352', '#275a4f']); return piece(8, 13, 'pine', (g, ink) => { g.fillStyle = ink(C.bark); D.rect(g, -0.5, 0, 1, 3); for (let k = 0; k < 5; k++) { const w = 3.6 - k * 0.58, y = 1.7 + k * 1.95, h = 3.1 - k * 0.12; g.fillStyle = ink(sh(c, -0.14 + k * 0.07)); D.poly(g, [[0, y + h], [-w * 0.55, y + h * 0.42], [-w, y], [-w * 0.66, y + 0.28], [-w * 0.33, y - 0.12], [0, y + 0.24], [w * 0.33, y - 0.12], [w * 0.66, y + 0.28], [w, y], [w * 0.55, y + h * 0.42]]); g.fillStyle = ink(k % 2 ? '#a9bd72' : sh(c, 0.3)); for (let i = -1; i < 2; i++) P2.fillLeaf(g, i * w * 0.42, y + 1.0 - Math.abs(i) * 0.25, 0.8, -PI / 2, 0.24); } }); },
  mushroom: () => { const c = pick([C.berry, C.must, C.rust]); return piece(4, 3.6, 'mushroom', (g, ink) => { for (const [x, h, q] of [[0.95, 1.1, 0.75], [-0.35, 1.8, 1.25]]) { g.fillStyle = ink(C.cream); D.rect(g, x - q * 0.26, 0, q * 0.52, h + 0.2, 0.1); g.fillStyle = ink(c); g.beginPath(); g.ellipse(x, h, q, q * 0.95, 0, 0, PI); g.fill(); g.fillStyle = ink(C.cream); for (const [u, v, w] of [[-0.45, 0.3, 0.16], [0.1, 0.58, 0.19], [0.55, 0.25, 0.14]]) D.ell(g, x + u * q, h + v * q, w * q, w * q); } g.fillStyle = ink(C.tealL); D.ell(g, 0, 0.1, 1.4, 0.36); }); },
  rock: () => piece(4.6, 2.9, 'rock', (g, ink) => { g.fillStyle = ink('#7f8a82'); D.poly(g, [[-2, 0], [2, 0], [1.75, 1.2], [0.7, 2.3], [-0.8, 2.15], [-1.8, 1.1]]); g.fillStyle = ink('#9fa89c'); D.poly(g, [[-1.8, 0], [0.2, 0], [0.5, 1.9], [-0.7, 1.95], [-1.6, 1]]); g.fillStyle = ink(C.tealL); D.ell(g, -0.1, 2.1, 0.95, 0.34); D.ell(g, 1.3, 0.2, 0.7, 0.3); }),
  log: () => piece(6.4, 2.6, 'log', (g, ink) => { g.fillStyle = ink(C.bark); D.rect(g, -2.8, 0, 5.3, 1.7, 0.4); g.fillStyle = ink('#5d3c2c', 'print'); for (let k = 0; k < 3; k++) D.rect(g, -2.3 + k * 0.5, 0.35 + k * 0.42, 3.2, 0.13, 0.05); g.fillStyle = ink('#dcb98a'); D.ell(g, 2.3, 0.85, 0.62, 0.85); g.fillStyle = ink('#b58658'); D.ell(g, 2.3, 0.85, 0.34, 0.5); g.fillStyle = ink(C.tealL); D.ell(g, -1.1, 1.7, 1.2, 0.36); g.fillStyle = ink(C.rust); D.ell(g, 0.6, 1.85, 0.4, 0.3); }),
};
const put = (k, x, z, o = {}) => { const [p, paint] = K[k](); return H.popup(p, paint, { x, z, sway: ['tulips', 'daisies', 'lavender', 'fern', 'tree', 'pine'].includes(k) ? 0.6 : 0, ...(k === 'tree' || k === 'pine' ? { cross: true } : {}), ...o }); };
const bush = (x, z, s = 1, c = pick([C.teal, C.plum, C.tealL])) => {
  const mk = (w, h, col, dots) => [P2.shape.mound(rnd, { w, h, lobes: 7, depth: 0.16 }), (P) => { P.gradient(sh(col, 0.1), sh(col, -0.14), 0.5); P.felt(); const r = P2.rng(Math.round(w * 99));
    P.layer((g) => { for (let i = 0; i < 16; i++) { g.fillStyle = sh(col, i % 2 ? 0.2 : -0.18); P2.fillLeaf(g, (r() - 0.5) * w * 0.85, r() * h * 0.75, w * 0.14, PI / 2 + (r() - 0.5) * 2, 0.32); } }, col);
    if (dots) P.layer((g) => { g.fillStyle = dots; for (let i = 0; i < 9; i++) D.ell(g, (i - 4) * w * 0.095, h * (0.25 + 0.4 * r()), w * 0.03, w * 0.03); }, dots); }];
  const [p1, a1] = mk(6, 3.1, sh(c, -0.1)), [p2, a2] = mk(4.5, 2.1, P2.mix(c, C.cream, 0.35), pick([C.berry, C.must, C.cream]));
  return H.popup(null, null, { node: layeredCard([{ pts: p1, paint: a1 }, { pts: p2, paint: a2, z: 0.42 }], H.cardOpts(x, z, s)), height: 3, x, z, scale: s, sway: 0.5, yaw: (rnd() - 0.5) * 0.3 });
};

const garden = [];   // everything that rises with the ripple
const add = (h) => { garden.push(h); return h; };
// the cat house: a folded box with a round door, cat ears on its ridge
{
  const wall = (door) => (P) => { const { box: b } = P; P.gradient('#b98657', '#946440', 0.5); P.felt();
    P.layer((g) => { for (let k = 0; k < 9; k++) { g.fillStyle = k % 2 ? '#a87448' : '#c08f60'; g.fillRect(b.x0 - 1, b.y0 + k * 0.75 + 0.03, b.w + 2, 0.69); } }, '#b07c50');
    if (door) { P.layer((g) => { g.fillStyle = C.must; D.ell(g, 0, 1.75, 1.5, 1.6); }, C.must); P.layer((g) => { g.fillStyle = '#4a2f45'; D.ell(g, 0, 1.65, 1.15, 1.3); }, '#4a2f45');
      for (const x of [-2.25, 2.25]) { P.layer((g) => { g.fillStyle = C.berry; D.ell(g, x, 2.5, 0.42, 0.34); for (let i = 0; i < 4; i++) D.ell(g, x - 0.45 + i * 0.3, 2.98 - Math.abs(i - 1.5) * 0.08, 0.13, 0.18); }, C.berry); } } };
  const roof = (P) => { P.gradient(sh(C.plum, 0.12), sh(C.plum, -0.1), 0.5); P2.scallopTiles(P, P.box, { color: C.plum, rows: 5 }); };
  const node = boxFold({ w: 6.4, d: 4.6, wallH: 3.9, roofH: 2.6, paper: H.paper, seed: 12, paints: { front: wall(true), gable: wall(false), roof }, print: H.cardOpts(-6, -11) });
  for (const x of [-2.3, 2.3]) { const [p, paint] = piece(2.2, 2, 'ear', (g, ink) => { g.fillStyle = ink(C.plum); D.poly(g, [[-1, 0], [1, 0], [x > 0 ? 0.55 : -0.55, 1.8]]); g.fillStyle = ink(C.pink); D.poly(g, [[-0.5, 0.2], [0.5, 0.2], [x > 0 ? 0.32 : -0.32, 1.2]]); }); const m = makeCard(p, { paint, paper: H.paper, seed: 30 }); m.position.set(x, -0.15, 0); node.userData.ridge.add(m); }
  add(H.popup(null, null, { node, height: 6.5, x: -6, z: -11, yaw: 0.22, level: true }));
}
// hills at the far side: nested sails
for (const [hx, hz, c] of [[-12, -31, C.plum], [9, -32, C.teal], [-1, -38, '#5d8a72'], [20, -37, C.plum], [-22, -40, C.teal]])
  for (let k = 0; k < 3; k++) { const col = P2.mix(sh(c, -0.05 + k * 0.1), '#c0cacf', 0.3); add(H.popup(P2.shape.hill(rnd, { w: 15 - k * 2.5, h: 8 - k * 2, bumps: 2 }), (P) => { P.gradient(sh(col, 0.08), sh(col, -0.1), 0.5); P.felt(); P.marks('scallop', { color: sh(col, 0.25), alpha: 0.5, size: 0.12 }); }, { x: hx + k * 0.9, z: hz + k * 1.3, yaw: 0, res: 0.6 })); }
// hand-placed groups round the rug
const placed = [], mark = (x, z, r) => placed.push([x, z, r]);
mark(-6, -10.5, 4.6); mark(-4.2, 5.9, 2.2); mark(-6.2, 2, 2.2); mark(0, 0.6, 6.0);
for (const [k, x, z, o] of [['bowl', -4.6, -4.4, { yaw: 0.2 }], ['milk', -2.2, -5.2, {}], ['log', 6.6, -4.4, { yaw: -0.15 }], ['mouse', 7.6, 7.2, { yaw: -0.3 }], ['sign', -10.2, -5.2, { yaw: 0.3 }],
  ['mushroom', 3.6, -5.6, { scale: 1.1 }], ['rock', 9.6, -6.6, {}], ['fern', 1.2, -6.6, {}], ['mushroom', -9, -1.6, { scale: 1.15 }], ['daisies', 9.4, -1.6, {}]]) { add(put(k, x, z, o)); mark(x, z, 1.9); }
for (const [k, x, z, sc] of [['daisies', 6.4, 9.8, 0.85], ['fern', 3.4, 10.2, 0.8], ['mushroom', 1, 11.2, 0.9], ['mushroom', -8.8, 7, 0.9], ['daisies', -9.6, 4.6, 0.9], ['fern', -8, 10, 0.8]]) { add(put(k, x, z, { scale: sc })); mark(x, z, 1.5); }
for (const [k, x, z, sc] of [['pine', 2.2, -11.5, 1], ['tree', 7.2, -11, 1], ['pine', 12, -9.5, 1.1], ['pine', -12.5, -9.5, 1.1], ['tree', -11, -15.5, 1], ['pine', -5, -17.5, 1.15], ['tree', 0.4, -17.5, 1], ['pine', 5.4, -17, 1.1], ['tree', 11.5, -16.5, 1.05], ['pine', 16.5, -14, 1.1], ['tree', -17, -13, 1], ['pine', -15.5, -21, 1.15], ['tree', -9, -23, 1.1], ['pine', -1.8, -24, 1.2], ['tree', 4.6, -24, 1.1], ['pine', 10.6, -23, 1.2], ['tree', 17, -22, 1.1], ['pine', -13.5, -2, 1], ['pine', 14, -2.5, 1], ['tree', -15.5, 5, 0.9]]) { add(put(k, x, z, { scale: sc, res: 0.8 })); mark(x, z, 1.5); }
// the fill: everything round the rug, off the trails and the yarn's route
for (let gz = -30; gz < 21; gz += 2.7) for (let gx = -19; gx < 20; gx += 2.9) {
  const x = gx + (rnd() - 0.5) * 1.7, z = gz + (rnd() - 0.5) * 1.5;
  if (trail.dist(x, z) < 1.8 || trail2.dist(x, z) < 1.8 || routeDist(x, z) < 2 || placed.some(([a, b, r]) => Math.hypot(a - x, b - z) < r + 0.55)) continue;
  mark(x, z, 1); const r = rnd(); if (r < 0.3) add(bush(x, z, between(0.7, 1))); else add(put(pick(['fern', 'fern', 'fern', 'mushroom', 'rock', 'daisies', 'tulips', 'log']), x, z, { scale: between(0.72, 0.98) }));
}
for (const [x, z, s] of [[-7.5, 17.5, 1.7], [7.8, 18, 1.8], [0.8, 20.5, 1.5]]) add(bush(x, z, s));

// ---- the cat: layered cards, head / ears / arm / tail on their own pivots --------------------------------------------
const cat = new THREE.Group(), T = 0.1;
const card = ([pts, paint], parent, { x = 0, y = 0, z = 0, ry = 0, name = '', seed = 400 } = {}) => { const m = makeCard(pts, { paint, paper: H.paper, thickness: T, edgeWidth: 0.07, pxPerUnit: 64, seed, back: 'mirror', folds: [] }); m.position.set(x, y, z); m.rotation.y = ry; m.name = name; parent.add(m); return m; };
const pivot = (parent, x, y, z) => { const p = new THREE.Group(); p.position.set(x, y, z); parent.add(p); return p; };
const stripes = (g, ink, list) => { g.fillStyle = ink(C.gingerD); for (const [x0, y0, cx, cy, x1, y1, w] of list) P2.fillLimb(g, x0, y0, cx, cy, x1, y1, w, w * 0.3); };
const tail = pivot(cat, 1.9, 0.55, -0.75);
card(piece(5, 6.2, 'tail', (g, ink) => { g.fillStyle = ink(C.ginger); P2.fillLimb(g, -1.6, 0.5, 2.9, 0.1, 1.1, 3.4, 0.95, 0.95, 30); P2.fillLimb(g, 1.1, 3.4, 0.5, 4.6, 1.5, 5.1, 0.95, 0.85); g.fillStyle = ink(C.cream); P2.fillLimb(g, 0.93, 4.35, 0.95, 4.9, 1.5, 5.1, 0.9, 0.9); g.fillStyle = ink(C.gingerD, 'print'); for (const [x, y, a] of [[0.2, 0.9, 1.0], [1.15, 1.75, 0.35], [1.35, 2.75, -0.2]]) { g.save(); g.translate(x, y); g.rotate(a); D.rect(g, -0.6, -0.14, 1.2, 0.28, 0.1); g.restore(); } }), tail, { x: 1.6, y: -0.5, name: 'tail' });
card(piece(6.4, 4, 'haunch', (g, ink) => { g.fillStyle = ink(sh(C.ginger, -0.1)); D.ell(g, -1.45, 1.65, 1.55, 1.75); D.ell(g, 1.45, 1.65, 1.55, 1.75); D.rect(g, -1.6, 0, 3.2, 2); g.fillStyle = ink(C.cream); D.ell(g, -1.95, 0.38, 0.95, 0.38); D.ell(g, 1.95, 0.38, 0.95, 0.38); g.fillStyle = ink(C.gingerD, 'print'); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { g.save(); g.translate(s * 2.45, 1.3 + k * 0.62); g.rotate(s * (0.1 + k * 0.28)); D.rect(g, -0.42, -0.12, 0.85, 0.24, 0.1); g.restore(); } }), cat, { z: -0.28, name: 'haunch' });
card(piece(3, 5, 'side', (g, ink) => { g.fillStyle = ink(sh(C.ginger, -0.16)); g.beginPath(); g.ellipse(0, 0, 1.2, 4.7, 0, 0, PI); g.fill(); g.fillStyle = ink(C.gingerD, 'print'); for (let k = 0; k < 4; k++) D.rect(g, -1.2, 0.9 + k * 0.9, 1.1, 0.28, 0.1); }), cat, { z: -1.7, ry: -PI / 2, name: 'body side' });
card(piece(4.6, 6.8, 'torso', (g, ink) => { g.fillStyle = ink(C.ginger); D.ell(g, 0, 2.5, 1.85, 2.5); D.ell(g, 0, 4.2, 1.5, 2.2); D.rect(g, -1.3, 0, 2.6, 2); stripes(g, ink, [[-1.8, 3, -1.3, 3.1, -0.85, 2.9, 0.36], [1.8, 3, 1.3, 3.1, 0.85, 2.9, 0.36], [-1.8, 2.05, -1.4, 2.1, -1, 1.95, 0.34], [1.8, 2.05, 1.4, 2.1, 1, 1.95, 0.34]]); g.fillStyle = ink(C.cream); D.ell(g, 0, 3.7, 0.98, 1.65); for (const [x, y] of [[-0.45, 2.3], [0, 2.05], [0.45, 2.3]]) P2.fillLeaf(g, x, y + 0.6, 1.0, -PI / 2, 0.34); }), cat, { name: 'torso' });
const leg = (seed) => piece(1.5, 3.6, 'leg' + seed, (g, ink) => { g.fillStyle = ink(C.gingerL); D.rect(g, -0.5, 0.25, 1, 3.2, 0.5); g.fillStyle = ink(C.gingerD, 'print'); D.rect(g, -0.5, 1.5, 0.62, 0.22, 0.08); D.rect(g, -0.5, 2.05, 0.5, 0.22, 0.08); g.fillStyle = ink(C.cream); D.ell(g, 0, 0.45, 0.66, 0.45); g.fillStyle = ink('#b98a78', 'print'); D.rect(g, -0.26, 0.05, 0.08, 0.36); D.rect(g, 0.18, 0.05, 0.08, 0.36); });
card(leg(1), cat, { x: -0.72, z: 0.3, name: 'leg' });
const arm = pivot(cat, 0.78, 3.0, 0.32); card(leg(2), arm, { y: -3.0, name: 'arm' });
card(piece(3.4, 1.9, 'collar', (g, ink) => { g.fillStyle = ink(C.teal); P2.fillLimb(g, -1.35, 1.45, 0, 0.75, 1.35, 1.45, 0.46, 0.46, 24); g.fillStyle = ink(C.must); D.ell(g, 0, 0.66, 0.44, 0.44); g.fillStyle = ink(C.ink, 'print'); D.rect(g, -0.3, 0.58, 0.6, 0.09); D.ell(g, 0, 0.42, 0.09, 0.1); }), cat, { y: 4.0, z: 0.32, name: 'collar' });
const head = pivot(cat, 0, 5.5, 0.62);
const ears = [-1, 1].map((s) => { const e = pivot(head, s * 1.5, 2.9, -0.15); card(piece(2.6, 2.6, 'ear' + s, (g, ink) => { g.fillStyle = ink(sh(C.ginger, -0.08)); D.poly(g, [[-1.05, 0], [1.05, 0], [s * 0.62 + 0.14, 2.25], [s * 0.62 - 0.14, 2.25]]); g.fillStyle = ink(C.pink); D.poly(g, [[-0.5, 0.3], [0.6, 0.3], [s * 0.5, 1.6]]); }), e, { y: -0.5, name: 'ear' + s }); return e; });
card(piece(2.6, 3, 'head side', (g, ink) => { g.fillStyle = ink(sh(C.ginger, -0.2)); g.beginPath(); g.ellipse(0, 0, 1, 1.75, 0, 0, PI); g.fill(); g.fillStyle = ink(C.gingerD, 'print'); D.rect(g, -0.9, 0.5, 1.4, 0.26, 0.1); D.rect(g, -0.9, 1.15, 1.1, 0.26, 0.1); }), head, { y: 1.35, z: -1.35, ry: -PI / 2, name: 'head side' });
card(piece(6, 4.4, 'face', (g, ink) => { g.fillStyle = ink(C.ginger); D.ell(g, 0, 2.05, 2.55, 1.95); D.ell(g, -1.75, 1.45, 0.95, 0.9); D.ell(g, 1.75, 1.45, 0.95, 0.9);
  stripes(g, ink, [[0, 3.95, 0, 3.4, 0, 2.85, 0.42], [-0.72, 3.85, -0.62, 3.4, -0.5, 3.05, 0.36], [0.72, 3.85, 0.62, 3.4, 0.5, 3.05, 0.36], [-2.65, 1.75, -2.2, 1.72, -1.85, 1.5, 0.3], [2.65, 1.75, 2.2, 1.72, 1.85, 1.5, 0.3], [-2.45, 1.1, -2.1, 1.14, -1.8, 1.05, 0.28], [2.45, 1.1, 2.1, 1.14, 1.8, 1.05, 0.28]]);
  for (const s of [-1, 1]) { g.fillStyle = ink(C.gingerL); D.ell(g, s * 1.05, 2.15, 0.8, 0.84); g.fillStyle = ink('#f7efcf'); D.ell(g, s * 1.05, 2.15, 0.63, 0.69); g.fillStyle = ink('#8fbf7c', 'print'); D.ell(g, s * 1.05, 2.15, 0.52, 0.59); g.fillStyle = ink('#ec9a86', 'print'); D.ell(g, s * 1.85, 1.12, 0.3, 0.19); } }), head, { name: 'face' });
const pupils = [-1, 1].map((s) => card(piece(0.9, 1.1, 'pupil', (g, ink) => { g.fillStyle = ink('#2a1a24'); D.ell(g, 0, 0.5, 0.33, 0.45); g.fillStyle = ink('#fffaf0', 'print'); D.ell(g, -0.1, 0.7, 0.115, 0.125); D.ell(g, 0.12, 0.3, 0.055, 0.06); }), head, { x: s * 1.05, y: 1.65, z: 0.11, name: 'pupil' + s }));
const lids = [-1, 1].map((s) => card(piece(1.7, 1.8, 'lid', (g, ink) => { g.fillStyle = ink(C.gingerL); D.ell(g, 0, 0.85, 0.74, 0.79); g.fillStyle = ink(C.ink, 'print'); P2.fillLimb(g, -0.5, 0.85, 0, 0.35, 0.5, 0.85, 0.15, 0.15); }), head, { x: s * 1.05, y: 1.3, z: 0.24, name: 'lid' + s }));
card(piece(6.6, 2, 'muzzle', (g, ink) => { g.fillStyle = ink(C.cream); for (const s of [-1, 1]) { P2.fillLimb(g, s * 0.5, 0.9, s * 1.6, 1.1, s * 3.0, 1.2, 0.13, 0.08); P2.fillLimb(g, s * 0.5, 0.75, s * 1.6, 0.66, s * 2.95, 0.5, 0.13, 0.08); } D.ell(g, 0, 0.45, 0.5, 0.38); D.ell(g, -0.52, 0.85, 0.7, 0.55); D.ell(g, 0.52, 0.85, 0.7, 0.55); g.fillStyle = ink(C.ink, 'print'); P2.fillLimb(g, 0, 1.05, 0, 0.45, -0.5, 0.62, 0.11, 0.09); P2.fillLimb(g, 0, 1.05, 0, 0.45, 0.5, 0.62, 0.11, 0.09); g.fillStyle = ink('#d2566a'); D.poly(g, [[-0.32, 1.4], [0.32, 1.4], [0.06, 1.0], [-0.06, 1.0]]); }), head, { y: 0.2, z: 0.3, name: 'muzzle' });
const catH = H.popup(null, null, { node: cat, height: 10, x: 0, z: 0, yaw: 0.02, scale: 0.92 });

// ---- two kittens hidden behind their pots ----------------------------------------------------------------------------
// a pull-tab: the card slides up out of the pot (the page hides it below y = 0)
const tabs = [], tab = (x, z, yaw, sc, [pts, paint]) => { const g = new THREE.Group(); g.position.set(x - Math.sin(yaw) * 0.32, 0, z - Math.cos(yaw) * 0.32); g.rotation.y = yaw; g.scale.setScalar(sc); g.add(makeCard(pts, { paint, paper: H.paper, seed: 77 + tabs.length, edgeWidth: 0.07 })); H.scene.add(g); tabs.push(g); return g; };
const pull = (t, t0) => { const u = t - t0; return u <= 0 ? 0 : 1 - Math.exp(-7.5 * u) * Math.cos(15 * u); };
const kitten = (x, z, yaw, fur, dark, potC, sc) => {
  add(H.popup(...piece(3.6, 2.6, 'pot', (g, ink) => { g.fillStyle = ink(potC); D.poly(g, [[-1.35, 2], [1.35, 2], [1.4, 0.6], [1.75, 0], [-1.75, 0], [-1.4, 0.6]]); g.fillStyle = ink(sh(potC, -0.3), 'print'); for (const [x, y, h] of [[-0.9, 0.3, 1.1], [-0.35, 0.5, 0.9], [0.4, 0.2, 1.2], [0.95, 0.5, 0.8]]) D.rect(g, x, y, 0.13, h, 0.06); g.fillStyle = ink('#dcb98a'); D.rect(g, -1.5, 1.7, 3, 0.42, 0.18); g.fillStyle = ink(C.tealL); D.ell(g, -0.95, 0.22, 0.85, 0.3); D.ell(g, 1.1, 1.72, 0.5, 0.2); }), { x, z, yaw, scale: sc }));
  return tab(x, z, yaw, sc, piece(3.8, 5, 'kitten', (g, ink) => { g.fillStyle = ink(fur); D.rect(g, -0.95, 0, 1.9, 2.8, 0.3); for (const s of [-1, 1]) { g.fillStyle = ink(dark); D.poly(g, [[s * 0.35, 4.0], [s * 1.45, 3.5], [s * 1.35, 4.8]]); g.fillStyle = ink(C.pink); D.poly(g, [[s * 0.75, 4.0], [s * 1.25, 3.8], [s * 1.2, 4.4]]); } g.fillStyle = ink(fur); D.ell(g, 0, 3.15, 1.6, 1.2);
    g.fillStyle = ink(dark); P2.fillLimb(g, 0, 4.3, 0, 4, 0, 3.65, 0.32, 0.12); P2.fillLimb(g, -0.5, 4.2, -0.45, 4, -0.4, 3.75, 0.26, 0.1); P2.fillLimb(g, 0.5, 4.2, 0.45, 4, 0.4, 3.75, 0.26, 0.1);
    for (const s of [-1, 1]) { g.fillStyle = ink('#fbf3da'); D.ell(g, s * 0.68, 3.2, 0.42, 0.46); g.fillStyle = ink('#2a1a24', 'print'); D.ell(g, s * 0.66, 3.2, 0.29, 0.37); g.fillStyle = ink('#fffaf0', 'print'); D.ell(g, s * 0.66 - 0.08, 3.36, 0.1, 0.1); g.fillStyle = ink(C.cream); D.ell(g, s * 0.25, 2.58, 0.33, 0.25); g.fillStyle = ink(sh(fur, 0.15)); D.ell(g, s * 0.8, 1.98, 0.4, 0.32); } g.fillStyle = ink('#d2566a'); D.ell(g, 0, 2.78, 0.16, 0.11); }));
};
const kitA = kitten(-4.2, 5.9, 0.2, '#8d8ba0', '#5f5c74', C.bark, 0.95), kitB = kitten(-6.2, 2.0, 0.28, '#f0e0c2', '#c9965c', '#8d5f40', 0.9);

// ---- the yarn ball: a stepped stack of discs; its strand lies on the page behind it -----------------------------------
const ball = new THREE.Group(); H.scene.add(ball);
for (let i = 0; i < 7; i++) { const d = (i - 3) * 0.3, r = Math.sqrt(BR * BR - d * d); const [p, paint] = P2.drawnPiece((g, ink) => { g.fillStyle = ink(i < 6 ? sh(C.berry, -0.16 + i * 0.05) : C.berry); D.ell(g, 0, BR + 0.1, r, r); for (let k = 0; k < 3; k++) { g.save(); g.beginPath(); g.ellipse(0, BR + 0.1, r * 0.99, r * 0.99, 0, 0, 7); g.clip(); g.translate(0, BR + 0.1); g.rotate(k * 2.1); g.fillStyle = ink(k % 2 ? '#e0718a' : '#eda0a8', 'print'); for (let q = 0; q < 3; q++) P2.fillLimb(g, -1.4, 0.25 + q * 0.3, 0, 0.75 + q * 0.3, 1.4, 0.25 + q * 0.3, 0.12, 0.12); g.restore(); } }, { w: 2 * BR + 0.3, h: 2 * BR + 0.3, name: 'yarn' });
  const m = makeCard(p, { paint, paper: H.paper, thickness: 0.12, edgeWidth: 0.05, pxPerUnit: 60, seed: 500 + i, folds: [], back: 'mirror' }); m.position.set(0, -BR - 0.1, d); const s = new THREE.Group(); s.add(m); ball.add(s); }
const strand = (() => { const v = [], n = [], uv = [], ix = [], w = 0.13; route.forEach(([x, z], i) => { const a = route[Math.max(0, i - 1)], b = route[Math.min(route.length - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz), wob = Math.sin(i * 0.35) * 0.1; for (const s of [-1, 1]) { v.push(x - dz / l * (w * s + wob), 0.07, z + dx / l * (w * s + wob)); n.push(0, 1, 0); uv.push(i * 0.1, s); } if (i) { const q = i * 2; ix.push(q - 2, q - 1, q, q - 1, q + 1, q); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix);
  const m = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: C.berry, side: THREE.DoubleSide })); m.receiveShadow = true; m.castShadow = true; m.frustumCulled = false; H.scene.add(m); return m; })();

// ---- life ------------------------------------------------------------------------------------------------------------
const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: 3.6, seed: 21 });
life.fallers({ count: 70, cut: 'leaf', colors: ['#8fa553', C.must, '#6f9458', '#c97a3c'], size: [0.11, 0.17] });
life.flyers({ count: 5, colors: [C.must, '#fff6e0', C.pink], anchors: [[-7.5, -3], [8.5, -5], [3.3, -7], [-8, 4], [7, 5]], roam: 1.3, size: 0.24 });
life.cloudShadows({ count: 3 });
const AT = new THREE.Vector3(0, 0, -2); life.reset(AT); H.onRestart(() => life.reset(AT));

// ---- acting: every pose is a function of film time --------------------------------------------------------------------
const act = (t) => {
  const s = along(t), [bx, bz] = posAt(s);
  ball.position.set(bx, BR + 0.06, bz); for (const c of ball.children) c.rotation.z = -(bx - HIT[0]) / BR * 1.15; ball.visible = t > T_IN[0];
  strand.geometry.setDrawRange(0, Math.max(0, cum.findIndex((c) => c >= s - 0.3)) * 6);
  // gaze: the ball, then a glance at the kittens, then the viewer
  const k1 = ss(3.75, 4.05, t), k2 = ss(4.4, 4.65, t), on = ss(1.5, 1.85, t), gx0 = on * clamp((bx + 9) / 18) * 2 - on, gy0 = -on * 0.7;
  const gx = (gx0 + (-0.9 - gx0) * k1) * (1 - k2), gy = (gy0 + (-0.6 - gy0) * k1) * (1 - k2);
  for (const [i, p] of pupils.entries()) { p.position.x = (i ? 1 : -1) * 1.05 + gx * 0.19; p.position.y = 1.65 + gy * 0.12; }
  head.rotation.z = -gx * 0.13 + 0.05 * Math.sin(t * 1.7) * (1 - k2) + k2 * 0.12; head.rotation.y = gx * 0.1;
  // the pat: wind up, strike, follow through, back down
  arm.rotation.z = 1.75 * ss(2.62, 2.92, t) - 0.95 * ss(2.96, 3.08, t) + 0.25 * ss(3.08, 3.2, t) - 1.05 * ss(3.3, 3.65, t);
  tail.rotation.z = 0.13 * Math.sin(t * 4.2) - 0.04; ears[0].rotation.z = 0.16 * ss(3.6, 3.7, t) * (1 - ss(3.75, 3.95, t)); ears[1].rotation.z = -0.18 * ss(1.55, 1.65, t) * (1 - ss(1.72, 1.95, t));
  kitA.position.y = -5.2 * (1 - pull(t, 3.5)); kitB.position.y = -5.2 * (1 - pull(t, 3.8)); kitA.rotation.z = 0.05 * Math.sin(t * 3); kitB.rotation.z = -0.05 * Math.sin(t * 3.4);
  const shut = t < 1.3 || (t > 2.2 && t < 2.32) || t > 4.62; for (const l of lids) l.visible = shut; for (const p of pupils) p.visible = !shut;
};
H.onStep((t, dt) => { act(t); life.update(dt, AT); }); H.onRestart(() => act(0)); act(0);

// ---- cues, camera, score ----------------------------------------------------------------------------------------------
H.cue(0.12, () => garden.forEach((h, i) => H.fold(h, true, Math.max(0, Math.hypot(h.x, h.z - 1) - 5) * 0.034 + (i % 5) * 0.02)));
H.cue(0.8, () => H.fold(catH)); H.cue(3.5, () => H.recordFlap({ size: 0.3, pan: -0.4, key: 'a' })); H.cue(3.8, () => H.recordFlap({ size: 0.25, pan: -0.5, key: 'b' }));
H.cue(T_HIT, () => H.recordFlap({ size: 0.25, up: false, pan: 0.3, key: 'pat' }));
const glide = glideSchedule({ duration: 5, fps: 60, holdStart: 0.1, easeIn: 1.0, easeOut: 2.2, holdEnd: 0.1 });
const cam = (t) => { const u = glide(t), tgt = [0.3 * (1 - u) - 0.9 * u, 1 + 2.3 * u, -2.5 + 3.3 * u], azim = 0.26 - 0.34 * u, pitchDeg = 52 - 11 * u, dist = 62 - 15 * u; return { tgt, yaw: azim, dist, pitchDeg, pos: polarCameraPos({ target: tgt, azim, pitchDeg, dist, time: t, drift: 0.05 }) }; };
const chk = checkContinuity(cam, { duration: 5, fps: 60 }); if (!chk.ok) console.warn('camera path', chk.issues);
H.setCameraController((t, dt, ctx) => { const c = cam(t); ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target); ctx.setFocus(0, 3, 1); ctx.fitShadow(ctx.lights, ctx.target); });
const N = (t, midi, vel = 0.24, kind = 'piano', pan = 0) => ({ t, midi, vel, kind, pan }), b = 0.27;   // ~111 bpm eighths, F major, playful
H.setMusicRenderer((sec, sr, from) => renderScoreOffline({ bpm: 111, bars: [], seed: 4, wet: 0.26, startOffset: 0, fadeIn: 0.02, fadeOut: 0.5, reverbDuration: 1.6,
  notes: [[0, 41, 0.3], [2, 60], [3, 57], [4, 48, 0.28], [5, 60], [6, 65, 0.27], [8, 38, 0.3], [9, 57], [10, 62], [11, 65, 0.27], [12, 45, 0.28], [13, 64], [14, 62], [15, 60], [16, 46, 0.3], [17, 58], [18, 62], [19, 65, 0.27], [20, 48, 0.28], [21, 64]].map(([k, m, v]) => N(0.1 + (k * b) / 2 * 1.02, m, v ?? 0.2))
    .concat([N(3.08, 72, 0.3, 'bell', 0.3), N(3.1, 41, 0.32), N(3.1, 57, 0.2), N(3.52, 69, 0.24, 'harp', -0.3), N(3.8, 72, 0.24, 'harp', -0.4), N(4.05, 48, 0.28), N(4.05, 64, 0.22), N(4.35, 41, 0.3), N(4.35, 53, 0.2), N(4.35, 60, 0.2), N(4.35, 69, 0.28)]) }, sec, { sampleRate: sr, from }));
H.start();
