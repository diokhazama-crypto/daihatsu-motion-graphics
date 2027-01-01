// Film papercraft 10 detik: "Ayla di kota" (9:16, 30 fps, 120 bpm).
// SPEC  subject: a red Ayla-style city hatchback, folded from card, drives through a paper city that stands up as it passes
//       palette: warm cream / peach / sea-green facades on a pale page, slate road, one saturated red hero, mustard accents
//       shots  : 0-2.5 wide, the city opens | 2.5-6.5 tracking 3/4 front | 6.5-10 stop at the zebra, A-Y-L-A stands up
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard, layeredCard, prismFold } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { renderScoreOffline } from 'papercraft/lib/paper-music.js';
import { createHarness } from 'papercraft/templates/popup-3d/harness.js';

const C = { page: '#cfcabb', red: '#d3272f', redD: '#a51c28', redL: '#ec5a50', glass: '#33495a', glassL: '#8fb3bf', dark: '#2b2a33', cream: '#f6ecd8', peach: '#efb592', must: '#e8ad3e', sea: '#5fa39b',
  sky: '#8fb7c6', brick: '#c9785a', lilac: '#a99bbd', road: '#85868f', roadD: '#73747f', walk: '#e6dcc8', green: '#5f8f56', greenL: '#93b06a', bark: '#7c5640' };
const D = P2.draw2, PI = Math.PI, sh = P2.shade;
const H = createHarness({ ground: C.page, stock: '#f7f1e6', autoOpen: false, roam: true, crossTurn: 34, view: { yaw: 25, pitch: 44, dist: 60, target: [-30, 2, -4] },
  bounds: { x0: -84, x1: 46, z0: -62, z1: 32 }, subject: [-30, -2], light: { leak: '#6a4a58' },
  lens: { haze: '#d2cfd0', hazeStart: 30, hazeEnd: 80, hazeAmount: 0.4, shadowTint: '#2a1c30', aoTint: '#4a3038', focusBand: 0.36, maxBlur: 12, exposure: 0.93, saturation: 1.02 } });
const { THREE } = H;
let rnd = P2.rng(12);
const pick = (a) => a[Math.floor(rnd() * a.length)], between = (a, b) => a + rnd() * (b - a);
const clamp = (x) => Math.min(1, Math.max(0, x)), ss = (a, b, t) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); };

// ---- the drive: constant speed, a smooth brake to a stop before the zebra --------------------------------------------
const V = 9, T_B = 7.0, T_S = 8.3, X_S = 18, X_B = X_S - V * (T_S - T_B) / 2, LANE = -2.2;
const carX = (t) => (t < T_B ? X_B + V * (t - T_B) : t < T_S ? X_B + V * (t - T_B) - V * (t - T_B) ** 2 / (2 * (T_S - T_B)) : X_S);
const whenAt = (x) => T_B + (Math.min(x, X_B) - X_B) / V;

// ---- the printed page: road, kerbs, lane marks, zebras, paving, a park ------------------------------------------------
H.printGround(({ g, ppu, X, Z, rnd, washes, torn, drifts }) => {
  washes([C.page, '#d9d2c0', '#c2c2b4', '#dccdb6']);
  const strip = (z0, z1, c, f) => torn([[-90, z0], [52, z0], [52, z1], [-90, z1]], c, f);
  strip(8.6, 40, '#b4c092'); strip(-8.6, 8.6, C.walk); strip(-5.5, 5.5, '#f4ecdc'); strip(-5.1, 5.1, C.road, 'rgba(255,248,230,0.35)');
  for (const x of [-44, -12, 35]) { torn([[x - 3, -62], [x + 3, -62], [x + 3, -5], [x - 3, -5]], C.road, 'rgba(255,248,230,0.4)'); g.fillStyle = C.cream; for (let z = -60; z < -9; z += 3) g.fillRect(X(x - 0.12), Z(z), 0.24 * ppu, 1.5 * ppu); }
  for (let i = 0; i < 2600; i++) { g.fillStyle = P2.rgba(rnd() < 0.5 ? C.roadD : '#a2a3aa', 0.5); g.beginPath(); g.arc(X(-84 + rnd() * 130), Z(-5 + rnd() * 10), (0.03 + rnd() * 0.06) * ppu, 0, 7); g.fill(); }
  g.fillStyle = C.cream; for (let x = -84; x < 46; x += 4.4) if (x < 20 || x > 29) g.fillRect(X(x), Z(-0.14), 2.3 * ppu, 0.28 * ppu);
  for (const zx of [-22, 24.4]) for (let k = 0; k < 9; k++) g.fillRect(X(zx), Z(-4.8 + k * 1.1), 3.6 * ppu, 0.6 * ppu);
  g.fillRect(X(23.4), Z(-4.9), 0.35 * ppu, 4.6 * ppu);
  g.strokeStyle = 'rgba(120,90,70,0.28)'; g.lineWidth = 0.07 * ppu; for (let x = -84; x < 46; x += 1.5) for (const [a, b] of [[-8.5, -5.6], [5.6, 8.5]]) { g.beginPath(); g.moveTo(X(x), Z(a)); g.lineTo(X(x), Z(b)); g.stroke(); }
  for (const z of [-7, 7]) { g.beginPath(); g.moveTo(X(-84), Z(z)); g.lineTo(X(46), Z(z)); g.stroke(); }
  drifts((x, y) => { if (y < Z(9.5)) return; const r = rnd(); g.fillStyle = r < 0.5 ? C.green : r < 0.75 ? C.cream : C.red; g.beginPath(); g.arc(x, y, 2.2, 0, 7); g.fill(); });
});

// ---- pieces ----------------------------------------------------------------------------------------------------------
const piece = (w, h, name, draw) => P2.drawnPiece(draw, { w, h, name });
const items = [];   // [handle, rise time]
const riseAt = (x, lead = 5) => (x < -14 ? 0.12 + Math.abs(x + 40) * 0.024 : Math.max(1.6, whenAt(x - lead)));
const add = (h, t) => { items.push([h, t ?? riseAt(h.x)]); return h; };
// facades: every building is a folded prism; the walls are collages of floors, windows, awnings
const KIND = {
  ruko: (col) => { const aw = pick([C.red, C.sea, C.must]), sg = pick([C.cream, C.must, C.sky]); return (front) => (P) => { const b = P.box, W = b.w; P.gradient(sh(col, 0.08), sh(col, -0.1), 0.5); P.felt(0.5);
    P.layer((g) => { g.fillStyle = sh(col, -0.25); for (let y = 3.4; y < b.h; y += 2.6) g.fillRect(b.x0 - 1, y, W + 2, 0.24); }, sh(col, -0.25));
    P.layer((g) => { const n = Math.max(2, Math.round(W / 2)); for (let y = 4.2; y < b.h - 1; y += 2.6) for (let i = 0; i < n; i++) { g.fillStyle = C.cream; D.rect(g, b.x0 + W * (i + 0.5) / n - 0.62, y - 0.1, 1.24, 1.6, 0.12); } }, C.cream);
    P.layer((g) => { const n = Math.max(2, Math.round(W / 2)); for (let y = 4.2; y < b.h - 1; y += 2.6) for (let i = 0; i < n; i++) { g.fillStyle = (i + Math.round(y)) % 3 ? C.glass : '#f2c76a'; D.rect(g, b.x0 + W * (i + 0.5) / n - 0.44, y + 0.08, 0.88, 1.22, 0.08); } }, C.glass);
    if (front) { P.layer((g) => { g.fillStyle = C.glass; D.rect(g, b.x0 + 0.5, 0, W - 1, 2.1, 0.05); }, C.glass); P.layer((g) => { g.fillStyle = '#f2c76a'; D.rect(g, b.x0 + 0.8, 0.5, W * 0.34, 1.3, 0.05); g.fillStyle = C.cream; D.rect(g, b.x0 + W * 0.58, 0, 1.3, 1.8, 0.05); }, C.cream);
      P.layer((g) => { const n = 8; for (let i = 0; i < n; i++) { g.fillStyle = i % 2 ? C.cream : aw; const x = b.x0 + W * i / n, q = W / n; g.beginPath(); g.rect(x, 2.05, q, 0.85); g.ellipse(x + q / 2, 2.05, q / 2, 0.28, 0, 0, 7); g.fill(); } }, aw); P.layer((g) => { g.fillStyle = sg; D.rect(g, b.x0 + W * 0.2, 2.85, W * 0.6, 0.85, 0.15); }, sg); P.draw((g) => { g.fillStyle = C.dark; for (let i = 0; i < 4; i++) D.rect(g, b.x0 + W * (0.3 + i * 0.1), 3.1, W * 0.07, 0.34, 0.05); }); } }; },
  flat: (col) => () => (P) => { const b = P.box, W = b.w, n = Math.max(2, Math.round(W / 1.9)); P.gradient(sh(col, 0.1), sh(col, -0.12), 0.5); P.felt(0.5);
    P.layer((g) => { g.fillStyle = C.glass; for (let y = 1.6; y < b.h - 1.2; y += 2.1) for (let i = 0; i < n; i++) { g.fillStyle = (i * 7 + Math.round(y * 3)) % 5 ? C.glass : '#f2c76a'; D.rect(g, b.x0 + W * (i + 0.5) / n - 0.52, y, 1.04, 1.25, 0.08); } }, C.glass);
    P.layer((g) => { for (let y = 1.3; y < b.h - 1.2; y += 2.1) for (let i = 0; i < n; i++) { g.fillStyle = (i + Math.round(y)) % 2 ? C.cream : sh(col, -0.25); D.rect(g, b.x0 + W * (i + 0.5) / n - 0.7, y, 1.4, 0.55, 0.06); } }, C.cream);
    P.layer((g) => { g.fillStyle = sh(col, -0.3); g.fillRect(b.x0 - 1, b.y1 - 0.5, W + 2, 1); }, sh(col, -0.3)); },
  office: (col) => () => (P) => { const b = P.box, W = b.w, n = Math.round(W / 1.25); P.gradient(sh(col, 0.15), sh(col, -0.05), 0.5); P.felt(0.5);
    P.layer((g) => { for (let y = 2.6; y < b.h - 1; y += 1.55) { g.fillStyle = Math.round(y) % 3 ? sh(C.glass, 0.12) : C.glassL; g.fillRect(b.x0 + 0.35, y, W - 0.7, 0.95); } }, C.glass);
    P.layer((g) => { g.fillStyle = C.cream; for (let i = 0; i <= n; i++) D.rect(g, b.x0 + 0.35 + (W - 0.7) * i / n - 0.09, 2.3, 0.18, b.h - 3.1); g.fillRect(b.x0 - 1, 0, W + 2, 0.4); }, C.cream);
    P.layer((g) => { g.fillStyle = C.must; D.rect(g, b.x0 + W * 0.35, 0, W * 0.3, 1.9, 0.1); g.fillStyle = C.red; g.fillRect(b.x0 - 1, b.y1 - 0.7, W + 2, 1); }, C.must); },
};
const roofP = (c) => (P) => { const b = P.box; P.gradient(sh(c, 0.1), sh(c, -0.08), 0.5); P.felt(0.6); P.layer((g) => { g.fillStyle = sh(c, 0.18); D.rect(g, b.x0 + 0.5, b.y0 + 0.5, b.w - 1, b.h - 1, 0.2); }, sh(c, 0.18)); P.layer((g) => { g.fillStyle = sh(c, -0.2); D.rect(g, b.x0 + b.w * 0.55, b.y0 + b.h * 0.5, 1.5, 1.2, 0.1); }, sh(c, -0.2)); };
const tankP = piece(2.6, 2.7, 'toren', (g, ink) => { g.fillStyle = ink(C.dark); D.rect(g, -0.8, 0, 0.18, 0.8); D.rect(g, 0.62, 0, 0.18, 0.8); g.fillStyle = ink(C.must); D.rect(g, -1, 0.6, 2, 1.6, 0.25); D.rect(g, -0.45, 2, 0.9, 0.35, 0.12); g.fillStyle = ink(sh(C.must, -0.25), 'print'); D.rect(g, -1, 1.05, 2, 0.12); D.rect(g, -1, 1.6, 2, 0.12); });
function building(kind, x, z, w, d, h, col, seed) {
  const wall = KIND[kind](col), f = wall(true), s = wall(false);
  const node = prismFold([[-w / 2, 0], [w / 2, 0], [w / 2, -d], [-w / 2, -d]], { h, roof: 'flat', paper: H.paper, seed, paints: { wall: [f, s, s, s], roof: roofP(P2.mix(col, C.cream, 0.4)) }, print: { ...H.cardOpts(x, z), pxPerUnit: z < -14 ? 22 : 36 } });
  if (seed % 2) { const m = makeCard(tankP[0], { paint: tankP[1], paper: H.paper, seed }); m.position.set(-w * 0.2, 0.05, -0.4); m.rotation.y = 0.4; node.userData.top.add(m); }
  return add(H.popup(null, null, { node, height: Math.min(h, 9), x, z, yaw: 0, level: true }), riseAt(x) + (z < -14 ? 0.18 : 0) + (z < -26 ? 0.15 : 0));
}
const COL = [C.peach, C.cream, C.sea, '#e9c77d', C.sky, C.brick, C.lilac];
const cross = (x) => [-44, -12, 35].some((c) => Math.abs(x - c) < 7.2), plaza = (x) => x > 5 && x < 29;
let q = 0;
for (let x = -76; x < 44; x += 8.1) { const sx = cross(x) ? x + (x < -44 || (x > -19 && x < -12) ? -1.2 : 1.2) : x; if ([-44, -12, 35].some((c) => Math.abs(sx - c) < 6.4) || plaza(sx)) { q++; continue; } building(q % 4 === 3 ? 'flat' : 'ruko', sx, -9.4, between(6.2, 7), 5.5, [6.6, 9.2, 6.6, 11][q % 4], COL[(q * 3) % 7], 11 + q); q++; }
q = 0; for (let x = -80; x < 44; x += 9.4) { if (![-44, -12, 35].some((c) => Math.abs(x - c) < 6.6) && Math.abs(x - 9) > 6) building(q % 2 ? 'office' : 'flat', x, -20.5, 7, 6, between(13, 18), COL[(q * 2 + 1) % 7], 60 + q); q++; }
q = 0; for (let x = -84; x < 46; x += 10.5) { building(q % 2 ? 'flat' : 'office', x + 2, -35, 8, 6, between(16, 24), COL[(q * 5 + 2) % 7], 90 + q); q++; }
// the monument behind the plaza: an obelisk with a gold flame, a relief of two cards
{ const [pts, paint] = piece(11, 22, 'tugu', (g, ink) => { g.fillStyle = ink('#d9d0bf'); D.poly(g, [[-5, 0], [5, 0], [4.2, 1.2], [-4.2, 1.2]]); g.fillStyle = ink(C.cream); D.poly(g, [[-1.5, 1], [1.5, 1], [3.6, 4.4], [-3.6, 4.4]]); g.fillStyle = ink('#e3d8c4'); D.rect(g, -3.9, 4.1, 7.8, 0.8, 0.1); g.fillStyle = ink('#fbf4e6'); D.poly(g, [[-1.15, 4.6], [1.15, 4.6], [0.5, 17], [-0.5, 17]]); g.fillStyle = ink('#d8ccb6', 'print'); D.poly(g, [[0.25, 4.8], [1.1, 4.8], [0.48, 17], [0.1, 17]]); g.fillStyle = ink('#e3d8c4'); D.rect(g, -1.1, 16.7, 2.2, 0.6, 0.1); g.fillStyle = ink(C.must); P2.fillLeaf(g, -0.35, 17, 2.4, PI / 2 + 0.3, 0.42); P2.fillLeaf(g, 0.35, 17, 2.4, PI / 2 - 0.3, 0.42); g.fillStyle = ink('#f6cf6b'); P2.fillLeaf(g, 0, 17.1, 3, PI / 2, 0.34); });
  add(H.popup(null, null, { node: layeredCard([{ pts, paint, z: -0.5 }, { pts, paint, z: 0 }], { ...H.cardOpts(9, -19), pxPerUnit: 30 }), height: 12, x: 9, z: -20, yaw: 0.45 }), whenAt(4)); }

const K = {
  tree: () => { const c = pick([C.green, C.greenL, '#4f8062']), s = Math.floor(rnd() * 1e6); return piece(5.6, 7, 'tree', (g, ink) => { const r = P2.rng(s); g.fillStyle = ink(C.bark); D.poly(g, [[-0.5, 0], [0.5, 0], [0.3, 3.4], [-0.3, 3.4]]); g.fillStyle = ink(sh(c, -0.2)); for (const [x, y, k] of [[-1.15, 3.9, 1.25], [1.15, 3.9, 1.25], [0, 5.1, 1.5]]) D.ell(g, x, y, k, k * 0.95); for (let i = 0; i < 18; i++) { const a = i * 2.4, k = Math.sqrt((i + 0.6) / 18) * 1.7; g.fillStyle = ink([c, sh(c, 0.28), sh(c, 0.12)][i % 3]); P2.fillLeaf(g, Math.cos(a) * k, 4.4 + Math.sin(a) * k * 0.9, 0.75 + r() * 0.15, a, 0.33); } }); },
  palm: () => piece(7, 8.6, 'palm', (g, ink) => { g.fillStyle = ink('#a57d57'); P2.fillLimb(g, 0, 0, 0.5, 3, 0, 6.2, 0.75, 0.45); g.fillStyle = ink('#7c5640', 'print'); for (let k = 0; k < 7; k++) D.rect(g, -0.4 + Math.sin(k / 6 * PI) * 0.25, 0.6 + k * 0.8, 0.8, 0.16, 0.05); for (let i = 0; i < 9; i++) { g.fillStyle = ink(i % 2 ? C.green : C.greenL); P2.fillLeaf(g, 0, 6.1, 2.9 - Math.abs(i - 4) * 0.1, PI / 2 + (i - 4) * 0.52, 0.2); } g.fillStyle = ink(C.must); D.ell(g, 0, 6.1, 0.42, 0.42); }),
  lamp: () => piece(3, 7, 'lamp', (g, ink) => { g.fillStyle = ink('#3f5560'); D.rect(g, -0.16, 0, 0.32, 6, 0.05); D.rect(g, -0.45, 0, 0.9, 0.5, 0.1); P2.fillLimb(g, 0, 5.6, 0.1, 6.4, 1, 6.2, 0.26, 0.24); g.fillStyle = ink('#f8d77e'); D.ell(g, 1, 5.95, 0.4, 0.3); g.fillStyle = ink(C.red); D.poly(g, [[-0.16, 4.9], [-1.15, 4.7], [-0.16, 4.1]]); }),
  person: () => { const a = pick([C.must, C.sea, C.lilac, C.cream, C.sky]), b = pick([C.glass, C.bark, '#5a6a8a']), hijab = rnd() < 0.4, hc = pick([C.lilac, C.sea, C.red]); return piece(2.2, 3.8, 'person', (g, ink) => { g.fillStyle = ink(b); D.rect(g, -0.5, 0, 0.42, 1.5, 0.1); D.rect(g, 0.08, 0, 0.42, 1.5, 0.1); g.fillStyle = ink(a); D.rect(g, -0.85, 1.2, 0.36, 1.2, 0.16); D.rect(g, 0.49, 1.2, 0.36, 1.2, 0.16); D.rect(g, -0.58, 1.15, 1.16, 1.4, 0.24); g.fillStyle = ink(hijab ? hc : '#3a2a26'); D.ell(g, 0, 3.0, 0.58, 0.62); if (hijab) D.ell(g, 0, 2.5, 0.6, 0.3); g.fillStyle = ink('#dca77c'); D.ell(g, 0, 2.92, 0.4, 0.42); g.fillStyle = ink(C.dark, 'print'); D.ell(g, -0.14, 2.95, 0.05, 0.07); D.ell(g, 0.14, 2.95, 0.05, 0.07); D.rect(g, -0.1, 2.72, 0.2, 0.05, 0.02); }); },
  cart: () => piece(4.8, 4.9, 'gerobak', (g, ink) => { g.fillStyle = ink(C.bark); D.rect(g, -1.7, 1.6, 0.2, 2.4); D.rect(g, 1.5, 1.6, 0.2, 2.4); g.fillStyle = ink(C.sky); D.rect(g, -1.5, 1.8, 3, 1.5, 0.05); g.fillStyle = ink(C.must); for (const x of [-0.9, -0.2, 0.5]) D.ell(g, x, 2.2, 0.3, 0.3); g.fillStyle = ink(C.sea); D.rect(g, -1.9, 0.6, 3.8, 1.35, 0.1); g.fillStyle = ink(C.cream); D.rect(g, -1.5, 0.95, 3, 0.7, 0.1); g.fillStyle = ink(C.red, 'print'); for (let i = 0; i < 5; i++) D.rect(g, -1.2 + i * 0.5, 1.13, 0.34, 0.34, 0.06); for (let i = 0; i < 6; i++) { g.fillStyle = ink(i % 2 ? C.cream : C.red); D.rect(g, -2.1 + i * 0.7, 3.7, 0.7, 0.75, 0.05); } g.fillStyle = ink(C.dark); D.ell(g, -0.9, 0.55, 0.55, 0.55); D.ell(g, 1, 0.55, 0.55, 0.55); g.fillStyle = ink(C.cream, 'print'); D.ell(g, -0.9, 0.55, 0.2, 0.2); D.ell(g, 1, 0.55, 0.2, 0.2); }),
  tulip: () => { const c = pick([C.red, C.must, C.lilac, C.cream]); return piece(5, 3.4, 'bunga', (g, ink) => { g.fillStyle = ink(C.green); for (let i = 0; i < 6; i++) P2.fillLeaf(g, -1 + i * 0.4, 0, 1.4, PI / 2 + (2.5 - i) * 0.25, 0.2); for (const [x, h] of [[-1.3, 1.6], [0, 2.2], [1.3, 1.7]]) { g.fillStyle = ink(C.green); P2.fillLimb(g, x * 0.4, 0, x * 0.5, h * 0.5, x, h, 0.18, 0.14); g.fillStyle = ink(c); for (let k = 0; k < 7; k++) { const a = k / 7 * 2 * PI; D.ell(g, x + Math.cos(a) * 0.42, h + Math.sin(a) * 0.42, 0.3, 0.24, a); } g.fillStyle = ink(c === C.must ? C.red : C.must); D.ell(g, x, h, 0.24, 0.24); } g.fillStyle = ink(C.greenL); D.ell(g, 0, 0.1, 1.5, 0.45); }); },
  sign: () => piece(2.6, 5, 'rambu', (g, ink) => { g.fillStyle = ink('#7d858a'); D.rect(g, -0.13, 0, 0.26, 3.4); g.fillStyle = ink('#3b74a6'); D.rect(g, -1, 2.7, 2, 1.9, 0.25); g.fillStyle = ink(C.cream); D.poly(g, [[-0.6, 3], [0.6, 3], [0, 4.2]]); }),
};
const swayK = new Set(['tree', 'palm']);
const put = (k, x, z, o = {}) => add(H.popup(...K[k](), { x, z, sway: swayK.has(k) ? 0.6 : 0, ...(swayK.has(k) ? { cross: true } : { yaw: 0.55 + (rnd() - 0.5) * 0.25 }), ...o }), riseAt(x, 2) + 0.12);
const bush = (x, z, s = 1) => { const c = pick([C.green, '#4f8062', C.greenL]), dots = pick([C.red, C.must, C.cream]), mk = (w, h, col) => [P2.shape.mound(rnd, { w, h, lobes: 7, depth: 0.15 }), (P) => { P.gradient(sh(col, 0.1), sh(col, -0.14), 0.5); P.felt(); const r = P2.rng(Math.round(w * 97)); P.layer((g) => { for (let i = 0; i < 14; i++) { g.fillStyle = sh(col, i % 2 ? 0.2 : -0.18); P2.fillLeaf(g, (r() - 0.5) * w * 0.85, r() * h * 0.7, w * 0.15, PI / 2 + (r() - 0.5) * 2, 0.32); } }, col); P.layer((g) => { g.fillStyle = dots; for (let i = 0; i < 7; i++) D.ell(g, (i - 3) * w * 0.12, h * (0.3 + 0.35 * r()), w * 0.035, w * 0.035); }, dots); }];
  const [a, b] = mk(5, 2.6, sh(c, -0.1)), [e, f] = mk(3.8, 1.7, P2.mix(c, C.cream, 0.28)); return add(H.popup(null, null, { node: layeredCard([{ pts: a, paint: b }, { pts: e, paint: f, z: 0.4 }], H.cardOpts(x, z, s)), height: 2.6, x, z, scale: s, sway: 0.4, yaw: 0.35 + (rnd() - 0.5) * 0.3 }), riseAt(x, 2) + 0.1); };
// the far pavement
for (let x = -78, i = 0; x < 44; x += 3.6, i++) { if ([-44, -12, 35].some((c) => Math.abs(x - c) < 4) || (x > 8 && x < 26)) continue; put(['tree', 'person', 'lamp', 'person', 'sign', 'palm', 'person', 'cart'][i % 8], x, -6.9 + (i % 2) * 0.35, { scale: i % 8 === 5 ? 0.8 : 0.88 }); }
// the near pavement and park: low and sparse beside the road (the car must read), fuller toward the frame's foot
for (let x = -74, i = 0; x < 40; x += 5.2, i++) { bush(x + between(-0.6, 0.6), 9.8 + (i % 2) * 1.2, between(0.6, 0.78)); if (i % 3 === 0) put('person', x + 2.6, 7.3, { scale: 0.85 }); bush(x + 2, 14 + (i % 3), between(0.75, 0.95)); if (i % 7 === 2) put('cart', x + 2.4, 7.5, { scale: 0.8 }); put('tulip', x + 3.4, 11.6, { scale: between(0.7, 0.9) }); put('tulip', x + 0.4, 12.6, { scale: between(0.7, 0.9) }); if (i % 2) put('tree', x, 17.5, { scale: 0.75 }); else bush(x, 18, 1.2); bush(x + 2.6, 21.5, 1.3); }
// the plaza's own dressing
for (const [k, x, z] of [['palm', 4.6, -9.5], ['palm', 27.6, -9.5], ['tree', 3, -14], ['tree', 16, -15.5], ['tree', 22, -15], ['tree', 28, -15]]) put(k, x, z);
for (const x of [8.5, 13, 17.5, 22, 26]) bush(x, -12.4, 0.8);
for (const [k, x, z] of [['person', 6.3, -7], ['person', 26.6, -6.9], ['tree', 14.5, -21], ['tree', 20, -20.5], ['tree', 26, -21], ['tree', 3, -25], ['tulip', 11, -14.6], ['tulip', 19, -14.2], ['tulip', 25, -14.4], ['tulip', 6.5, -16], ['tree', 12, -27], ['tree', 18, -27], ['tree', 24, -27]]) put(k, x, z);

// ---- the car: one folded strip (front, bonnet, screen, roof, back) between two side cards, wheels as stacked discs ----
const car = new THREE.Group(), body = new THREE.Group(); car.add(body); H.scene.add(car);
const W = 4.3, T = 0.09, WR = 0.98, WX = [-3.15, 3.2], AR = 1.2;
const prof = [[4.72, 0.62], [4.8, 2.1], [2.85, 2.6], [0.95, 4.0], [-2.95, 4.0], [-4.55, 2.55], [-4.72, 0.62]];
const mk = (pts, paint, seed, o = {}) => makeCard(pts, { paint, paper: H.paper, thickness: T, edgeWidth: 0.06, pxPerUnit: 72, seed, folds: [], ...o });
const arch = (cx) => Array.from({ length: 15 }, (_, i) => { const a = PI - PI * i / 14; return [cx + Math.cos(a) * AR, 0.72 + Math.sin(a) * AR]; });
const sidePts = [[-4.72, 0.62], [WX[0] - AR, 0.62], ...arch(WX[0]), [WX[0] + AR, 0.62], [WX[1] - AR, 0.62], ...arch(WX[1]), [WX[1] + AR, 0.62], ...prof.slice(0, 6)];
const sidePaint = (P) => { P.gradient(sh(C.red, 0.06), sh(C.red, -0.08), 0.5); P.felt(0.4);
  P.layer((g) => { g.fillStyle = C.dark; for (const x of WX) { g.beginPath(); g.arc(x, 0.72, AR + 0.17, 0, PI); g.fill(); } g.fillRect(-5, 0.4, 10, 0.5); }, C.dark);
  P.layer((g) => { g.fillStyle = C.redL; D.poly(g, [[-4.6, 2.16], [4.7, 1.84], [4.7, 1.98], [-4.6, 2.36]]); }, C.redL);
  P.layer((g) => { g.fillStyle = C.dark; D.poly(g, [[-4.0, 2.62], [2.45, 2.62], [0.8, 3.8], [-2.8, 3.8]]); }, C.dark);
  P.layer((g) => { g.fillStyle = C.glass; D.poly(g, [[-0.55, 2.74], [2.1, 2.74], [0.72, 3.68], [-0.55, 3.68]]); D.poly(g, [[-2.75, 2.74], [-0.85, 2.74], [-0.85, 3.68], [-2.62, 3.68]]); D.poly(g, [[-3.62, 2.74], [-2.98, 2.74], [-2.86, 3.55]]); }, C.glass);
  P.layer((g) => { g.fillStyle = C.glassL; D.poly(g, [[0.25, 2.74], [0.75, 2.74], [0.2, 3.68], [-0.25, 3.68]]); D.poly(g, [[-1.75, 2.74], [-1.35, 2.74], [-1.85, 3.68], [-2.2, 3.68]]); }, C.glassL, { shadow: 0.3 });
  P.draw((g) => { g.strokeStyle = C.redD; g.lineWidth = 0.08; g.beginPath(); g.moveTo(-0.7, 0.95); g.lineTo(-0.7, 2.6); g.moveTo(2.05, 2.55); g.lineTo(1.9, 1.5); g.lineTo(1.8, 0.95); g.moveTo(-2.05, 1.9); g.lineTo(-2.3, 2.55); g.moveTo(-1.78, 1.2); g.lineTo(-1.6, 0.95); g.stroke(); });
  P.layer((g) => { g.fillStyle = C.cream; D.rect(g, -0.45, 2.24, 0.62, 0.17, 0.08); D.rect(g, -2.05, 2.28, 0.62, 0.17, 0.08); }, C.cream);
  P.layer((g) => { g.fillStyle = '#fff3cf'; D.poly(g, [[4.85, 2.02], [3.85, 2.16], [4.25, 1.72], [4.85, 1.62]]); g.fillStyle = '#8f1420'; D.poly(g, [[-4.75, 2.45], [-3.95, 2.35], [-4.15, 1.75], [-4.75, 1.7]]); }, C.cream); };
for (const s of [1, -1]) { const m = mk(sidePts, sidePaint, 700 + s, { back: 'mirror' }); m.position.z = s * (W / 2 - T / 2); body.add(m); }
const red = (P) => { P.gradient(sh(C.red, 0.1), sh(C.red, -0.06), 0.4); P.felt(0.4); };
const glassP = (P) => { const b = P.box; P.fill(C.dark); P.layer((g) => { g.fillStyle = C.glass; D.rect(g, b.x0 + 0.25, b.y0 + 0.16, b.w - 0.5, b.h - 0.32, 0.2); }, C.glass); P.layer((g) => { g.fillStyle = C.glassL; D.poly(g, [[-0.2, b.y0 + 0.16], [0.45, b.y0 + 0.16], [1.25, b.y1 - 0.16], [0.6, b.y1 - 0.16]]); D.poly(g, [[0.75, b.y0 + 0.16], [1, b.y0 + 0.16], [1.8, b.y1 - 0.16], [1.55, b.y1 - 0.16]]); }, C.glassL, { shadow: 0.3 }); };
const PAN = [
  (P) => { red(P);   // the face: a wide dark grille, swept lamps, fog lamps, the name on the plate
    P.layer((g) => { g.fillStyle = C.dark; D.poly(g, [[-1.45, 0.12], [1.45, 0.12], [1.7, 0.5], [1.2, 0.98], [-1.2, 0.98], [-1.7, 0.5]]); D.poly(g, [[-1.15, 1.08], [1.15, 1.08], [1.3, 1.24], [-1.3, 1.24]]); D.rect(g, -2.0, 0.28, 0.36, 0.34, 0.1); D.rect(g, 1.64, 0.28, 0.36, 0.34, 0.1); }, C.dark);
    P.draw((g) => { g.fillStyle = '#6a6a76'; for (let k = 0; k < 3; k++) D.rect(g, -1.3, 0.7 + k * 0.1, 2.6, 0.04); });
    P.layer((g) => { g.fillStyle = '#fff3cf'; for (const s of [-1, 1]) D.poly(g, [[s * 1.2, 1.12], [s * 2.15, 0.96], [s * 2.15, 1.42], [s * 1.35, 1.32]]); D.ell(g, -1.82, 0.45, 0.12, 0.12); D.ell(g, 1.82, 0.45, 0.12, 0.12); }, '#fff3cf');
    P.layer((g) => { g.fillStyle = C.cream; D.rect(g, -0.78, 0.2, 1.56, 0.44, 0.06); }, C.cream); P.text('AYLA', 0, 0.42, { size: 0.4, maxWidth: 1.4, color: C.dark, font: 'bold Arial, sans-serif' }); },
  (P) => { red(P); P.layer((g) => { g.fillStyle = C.redL; D.poly(g, [[-1.5, 0.15], [1.5, 0.15], [1.2, 1.85], [-1.2, 1.85]]); }, C.redL); P.layer((g) => { g.fillStyle = C.red; D.poly(g, [[-1.05, 0.25], [1.05, 0.25], [0.85, 1.85], [-0.85, 1.85]]); }, C.red); },
  glassP,
  (P) => { red(P); P.layer((g) => { g.fillStyle = C.redL; for (const x of [-1.25, 0, 1.25]) D.rect(g, x - 0.22, 0.4, 0.44, 3.1, 0.2); }, C.redL); },
  glassP,
  (P) => { red(P); P.layer((g) => { g.fillStyle = '#8f1420'; D.rect(g, -2.1, 0.1, 0.5, 0.9, 0.1); D.rect(g, 1.6, 0.1, 0.5, 0.9, 0.1); g.fillStyle = C.cream; D.rect(g, -0.7, 0.6, 1.4, 0.45, 0.06); }, C.cream); }];
for (let i = 0; i < prof.length - 1; i++) { const [x0, y0] = prof[i], [x1, y1] = prof[i + 1], L = Math.hypot(x1 - x0, y1 - y0), dx = (x1 - x0) / L, dy = (y1 - y0) / L;
  const m = mk(P2.shape.rect(W + 0.06, L), PAN[i], 720 + i), M = new THREE.Matrix4().makeBasis(new THREE.Vector3(0, 0, -1), new THREE.Vector3(dx, dy, 0), new THREE.Vector3(dy, -dx, 0)); m.quaternion.setFromRotationMatrix(M); m.position.set(x0 + dy * 0.05, y0 - dx * 0.05, 0); body.add(m); }
for (const s of [1, -1]) { const [pts, paint] = piece(1, 0.9, 'spion', (g, ink) => { g.fillStyle = ink(C.redD); D.rect(g, -0.36, 0.05, 0.72, 0.6, 0.2); g.fillStyle = ink(C.glassL, 'print'); D.rect(g, -0.24, 0.16, 0.48, 0.36, 0.1); }); const m = mk(pts, paint, 740, { back: 'mirror' }); m.position.set(1.75, 2.55, s * (W / 2 + 0.42)); m.rotation.y = PI / 2; body.add(m); }
const wheels = [];
for (const x of WX) for (const s of [1, -1]) { const w = new THREE.Group(); w.position.set(x, WR, s * (W / 2 - 0.3)); car.add(w); wheels.push(w);
  [[WR, 0], [WR, 0.16], [0.98 * WR, 0.32]].forEach(([r, z], i) => { const [pts, paint] = piece(2.3, 2.1, 'roda', (g, ink) => { g.fillStyle = ink(C.dark); D.ell(g, 0, WR + 0.02, r, r); if (i === 2) { g.fillStyle = ink('#c9ccd0'); D.ell(g, 0, WR + 0.02, 0.66, 0.66); g.fillStyle = ink('#4b4c58', 'print'); for (let k = 0; k < 5; k++) { g.save(); g.translate(0, WR + 0.02); g.rotate(k * 2 * PI / 5); D.poly(g, [[-0.15, 0.2], [0.15, 0.2], [0.24, 0.56], [-0.24, 0.56]]); g.restore(); } g.fillStyle = ink(C.red); D.ell(g, 0, WR + 0.02, 0.15, 0.15); } }); const m = mk(pts, paint, 750 + i, { back: 'mirror' }); m.position.set(0, -WR - 0.02, s * z); w.add(m); }); }
// a blue bajaj comes the other way in the wide shot
const bajaj = mk(...piece(5, 4.2, 'bajaj', (g, ink) => { g.fillStyle = ink('#3d78b0'); D.poly(g, [[-2, 0.6], [1.9, 0.6], [1.9, 2], [1.3, 3.5], [-1.5, 3.6], [-2.1, 2]]); g.fillStyle = ink(C.glassL); D.poly(g, [[-1.65, 2], [-0.6, 2], [-0.6, 3.2], [-1.3, 3.2]]); D.rect(g, -0.2, 1.1, 1.3, 2, 0.1); g.fillStyle = ink(C.cream); D.rect(g, -2.1, 1.5, 4.1, 0.22); g.fillStyle = ink(C.dark); D.ell(g, -1.5, 0.6, 0.6, 0.6); D.ell(g, 1.2, 0.6, 0.6, 0.6); g.fillStyle = ink('#c9ccd0', 'print'); D.ell(g, -1.5, 0.6, 0.25, 0.25); D.ell(g, 1.2, 0.6, 0.25, 0.25); g.fillStyle = ink('#fff3cf'); D.ell(g, -2.0, 1.25, 0.2, 0.2); }), 780, { back: 'mirror' });
H.scene.add(bajaj);

// ---- the name: four letter cards with a base, standing up on the plaza --------------------------------------------------
const GLY = { A: [[-1.7, 0], [-0.85, 0], [-0.55, 1.1], [0.55, 1.1], [0.85, 0], [1.7, 0], [0.55, 5], [-0.55, 5]], Y: [[-0.45, 0], [0.45, 0], [0.45, 2], [1.75, 5], [0.8, 5], [0, 3.05], [-0.8, 5], [-1.75, 5], [-0.45, 2]], L: [[-1.2, 0], [1.4, 0], [1.4, 0.95], [-0.25, 0.95], [-0.25, 5], [-1.2, 5]] };
const letters = ['A', 'Y', 'L', 'A'].map((ch, i) => { const c = C.red, print = (k) => (P) => { P.gradient(sh(k, 0.1), sh(k, -0.1), 0.5); P.felt(0.5); P.marks('dot', { color: sh(k, 0.35), alpha: 0.6, size: 0.09, density: 0.7 }); }, holes = ch === 'A' ? [[[-0.32, 1.95], [0, 3.35], [0.32, 1.95]]] : null;
  const g = new THREE.Group(); [[C.must, -0.45], [C.cream, -0.22], [c, 0]].forEach(([k, z], j) => { const m = makeCard(GLY[ch], { paint: print(k), paper: H.paper, thickness: 0.18, edgeWidth: 0.07, pxPerUnit: 50, seed: 800 + i * 5 + j, holes }); m.position.z = z; m.position.x = -z * 0.35; g.add(m); });
  return H.popup(null, null, { node: g, height: 5, x: 9.2 + i * 3.85, z: -8.9, yaw: 0.36, scale: 1.12, level: true }); });

// ---- life, acting, cues --------------------------------------------------------------------------------------------------
const life = createLife({ scene: H.scene, camera: H.camera, heroHeight: 3.6, seed: 5 }), AT = new THREE.Vector3();
life.cloudShadows({ count: 3 }); life.fallers({ count: 26, cut: 'leaf', colors: [C.greenL, C.must, C.green], size: [0.1, 0.15] }); life.flock({ size: 5, height: 5.5 });
const party = life.bursts({ capacity: 160, colors: [C.red, C.must, C.cream, C.sea], size: [0.1, 0.16] });
const act = (t) => { const x = carX(t); car.position.set(x, 0.03, LANE); for (const w of wheels) w.rotation.z = -x / WR;
  const u = t - T_S, nod = -0.022 * ss(T_B, T_B + 0.35, t) * (t < T_S ? 1 : Math.exp(-5 * u) * Math.cos(13 * u));
  body.rotation.z = nod; body.position.y = t < T_S ? 0.035 * Math.sin(t * 17) * (1 - ss(T_B, T_S, t)) : 0;
  bajaj.position.set(-14 - 9.5 * t, 0.03, 2.5); bajaj.visible = t < 2.5; AT.set(x, 0, -2); };
H.onStep((t, dt) => { act(t); life.update(dt, AT); }); H.onRestart(() => { act(0); life.reset(AT); }); act(0); life.reset(AT);
for (const [h, t] of items) H.cue(Math.max(0.05, t), () => H.fold(h));
letters.forEach((h, i) => H.cue(8.25 + i * 0.125, () => H.fold(h)));
H.cue(8.9, () => { for (const x of [11, 17, 23]) party.spawn([x, 6, -7], { count: 34, speed: [1.6, 3] }); });

const mixv = (a, b, k) => a + (b - a) * k, CUT = [2.5, 6.5];
const cam = (t) => { let c; const x = carX(t);
  if (t < CUT[0]) { const k = ss(-0.6, 2.9, t); c = { tgt: [mixv(-43, -35, k), 2, mixv(-7, -4, k)], yaw: mixv(0.2, 0.5, k), pitchDeg: mixv(50, 42, k), dist: mixv(84, 66, k) }; }
  else if (t < CUT[1]) { const k = ss(2.1, 6.9, t); c = { tgt: [x + 0.4, 3.2, -3.6], yaw: mixv(1.12, 0.78, k), pitchDeg: mixv(33, 38, k), dist: mixv(50, 45, k) }; }
  else { const k = ss(6.3, 9.2, t); c = { tgt: [mixv(x + 0.5, 16.6, k), mixv(3, 3.6, k), mixv(-3.5, -5, k)], yaw: mixv(0.9, 0.46, k), pitchDeg: mixv(38, 38, k), dist: mixv(48, 60, k) }; }
  return { ...c, pos: polarCameraPos({ target: c.tgt, azim: c.yaw, pitchDeg: c.pitchDeg, dist: c.dist, time: t, drift: 0.05 }) }; };
const chk = checkContinuity(cam, { duration: 10, fps: 60, cuts: CUT }); if (!chk.ok) console.warn('camera path', JSON.stringify(chk.issues).slice(0, 300));
H.setCameraController((t, dt, ctx) => { const c = cam(t); ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target); ctx.setFocus(t < CUT[0] ? c.tgt[0] : carX(t), 2.5, t > 8 ? -4 : LANE); ctx.fitShadow(ctx.lights, ctx.target); });
// 120 bpm, C major: walking bass, off-beat chords, a lift on the last bar for the name
const bar = (r, ch, mel) => ({ beats: 4, chord: [], bass: [[0, r, 0.32], [1, r + 7, 0.24], [2, r, 0.3], [3, r + 7, 0.24], ...[0.5, 1.5, 2.5, 3.5].flatMap((b) => ch.map((m) => [b, m, 0.13]))], melody: mel });
H.setMusicRenderer((sec, sr, from) => renderScoreOffline({ bpm: 120, startOffset: 0.02, fadeIn: 0.02, fadeOut: 0.7, reverbDuration: 1.5, wet: 0.24, seed: 9, bars: [
  bar(36, [52, 55, 60], [[0, 67, 0.24], [1, 64], [1.5, 67], [2.5, 72, 0.26], [3.5, 71]]), bar(33, [52, 57, 60], [[0, 69, 0.24], [1, 64], [1.5, 69], [2.5, 72, 0.26], [3.5, 74]]),
  bar(41, [53, 57, 60], [[0, 72, 0.26], [1, 69], [1.5, 72], [2.5, 77, 0.26], [3.5, 76]]), bar(43, [55, 59, 62], [[0, 74, 0.26], [1, 71], [1.5, 74], [2, 76], [2.5, 77], [3, 79, 0.28]]), { beats: 8, chord: [48, 55, 60, 64], bass: [[0, 36, 0.36], [2, 48, 0.24]], melody: [[2, 72, 0.28]] }],
  notes: [8.3, 8.43, 8.55, 8.68].map((t, i) => ({ t, midi: [72, 76, 79, 84][i], vel: 0.24, kind: 'harp', pan: -0.3 + i * 0.2 })).concat([{ t: 8.95, midi: 84, vel: 0.22, kind: 'bell' }]) }, sec, { sampleRate: sr, from }));
H.start();
