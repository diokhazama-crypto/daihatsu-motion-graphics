// "MENUJU 2027": film papercraft 45 detik, 9:16, 30 fps, 120 bpm, empat babak (window.BABAK), tiap babak satu dunia.
//  1  0-10 s  malam terakhir 2026: kota berdiri, Sigra menyala, 2026 roboh      3  22-33 s  hitung mundur 3-2-1, 2027 berdiri, kembang api
//  2 10-22 s  badai: papan RAGU, LELAH, TAKUT diterobos; jembatan membuka       4  33-45 s  fajar 2027: SEMANGAT, HARAPAN, REZEKI, lalu alun-alun
import * as P2 from 'papercraft/lib/paperkit-2d.js';
import { makeCard } from 'papercraft/lib/paperkit-3d.js';
import { createLife } from 'papercraft/lib/paper-life.js';
import { polarCameraPos, checkContinuity } from 'papercraft/lib/paper-motion.js';
import { createHarness, MOODS } from 'papercraft/templates/popup-3d/harness.js';
import { C, ss, mix, clamp, createKit, createSigra, cetakJalan } from './kit.js';
const BAB = window.BABAK, PI = Math.PI, sh = P2.shade, LANE = -2.2, NOSE = 5.1;
const BND = { 1: { x0: -96, x1: 92, z0: -84, z1: 40 }, 2: { x0: -96, x1: 190, z0: -70, z1: 44 }, 3: { x0: -142, x1: 150, z0: -70, z1: 44 }, 4: { x0: -150, x1: 130, z0: -90, z1: 44 } }[BAB];
const FACE = { 1: 0.4, 2: -1.0, 3: -0.95, 4: 0.55 }[BAB], GROUND = { 1: '#b9b7bd', 2: '#a9a99a', 3: '#b6b3b8', 4: '#c9cf9c' }[BAB];
const night = { ...MOODS.night, ki: 1.75, fi: 0.8, si: 0.95, glow: 1.25, lamp: 4, post: { ...MOODS.night.post, exposure: 1.02, haze: '#1a2658', hazeStart: 34, hazeEnd: 125, hazeAmount: 0.85 } };
const badai = { key: '#cdd6e6', ki: 1.9, dir: [-0.8, 0.7, 0.4], fill: '#8496b4', fi: 0.85, sky: '#8296be', skyG: '#4c4c5c', si: 0.9, leak: '#36456a', wrap: 0.4, glow: 1, lamp: 0, post: { exposure: 0.92, tint: [0.98, 0.99, 1.03], saturation: 0.95, haze: '#56658a', hazeStart: 36, hazeEnd: 130, hazeAmount: 0.85, vignette: 0.12, vignetteColor: '#141a30', shadowTint: '#1e2848' } };
const fajar = { ...MOODS.dusk, lamp: 0, glow: 0.9, post: { ...MOODS.dusk.post, exposure: 1.1, haze: '#e39a92', hazeStart: 40, hazeEnd: 130, hazeAmount: 0.7 } }, emas = { ...MOODS.golden, glow: 0.4, lamp: 0, post: { ...MOODS.golden.post, exposure: 1.1, haze: '#f4dcae', hazeStart: 44, hazeEnd: 140, hazeAmount: 0.6, saturation: 1.14 } };
const cerah = { key: '#fff0d8', fill: '#c6dcec', sky: '#cfe6f2', glow: 0.35, lamp: 0, post: { exposure: 1.16, tint: [1.0, 1.0, 1.0], saturation: 1.16, haze: '#cfe2e2', hazeStart: 44, hazeEnd: 140, hazeAmount: 0.6 } };
const H = createHarness({ ground: GROUND, stock: '#f7f1e6', autoOpen: false, roam: true, crossTurn: 40, view: { yaw: 25, pitch: 44, dist: 60, target: [0, 2, -4] }, bounds: BND, subject: [0, -2], light: { leak: '#6a4a58' },
  lens: { haze: '#d2cfd0', hazeStart: 40, hazeEnd: 120, hazeAmount: 0.4, shadowTint: '#2a1c30', aoTint: '#4a3038', focusBand: 0.42, maxBlur: 10, exposure: [0, 0.92, 0.92, 0.92, 1.06][BAB], saturation: [0, 1.04, 1.04, 1.04, 1.12][BAB] } });
const { THREE } = H, kit = createKit(H, { seed: 12 + BAB, face: FACE, faceAt: { 1: (x) => (x > 0 ? -0.55 : 0.45), 3: (x, z) => (x < (z > 0 ? -22 : -6) ? 0.9 : -0.95) }[BAB] }), { put, building, hill, papan, angka, between, pick, crowd, rnd } = kit;
const sigra = createSigra(H), life = createLife({ scene: H.scene, camera: H.camera, heroHeight: 3.6, seed: 5 + BAB }), AT = new THREE.Vector3();
const conf = life.bursts({ capacity: 420, colors: [C.red, C.must, C.cream, C.sea], size: [0.1, 0.17] });
// constant-acceleration start and smooth brake, integrated once: x(t) from a speed profile
const jalan = (x0, v) => { const N = 1500, dt = 0.01, X = new Float64Array(N + 1); X[0] = x0; for (let i = 0; i < N; i++) X[i + 1] = X[i] + v((i + 0.5) * dt) * dt; const f = (t) => { const u = Math.max(0, Math.min(N - 1e-6, t / dt)), i = Math.floor(u); return X[i] + (X[i + 1] - X[i]) * (u - i); }; f.saat = (x) => { let i = 0; while (i < N && X[i] < x) i++; return i * dt; }; return f; };
const hop = (t, t0, h = 0.9, d = 0.55) => { const u = (t - t0) / d; return u > 0 && u < 1 ? h * 4 * u * (1 - u) : 0; }, jolt = (t, t0) => { const u = t - t0; return u > 0 && u < 1.2 ? Math.exp(-5 * u) * Math.sin(22 * u) : 0; };
const P = (tgt, yaw, pitchDeg, dist) => ({ tgt, yaw, pitchDeg, dist });
const lerpC = (a, b, k) => P(a.tgt.map((v, i) => mix(v, b.tgt[i], k)), mix(a.yaw, b.yaw, k), mix(a.pitchDeg, b.pitchDeg, k), mix(a.dist, b.dist, k));
let DUR, carX, cam, CUT = [], step = () => {}, shake = () => 0, pose = () => ({}), after = [];

if (BAB === 1) { DUR = 10;
  cetakJalan(H, { washes: [GROUND, '#c6c2c4', '#a9aab4', '#c9c0b4'], rumput: '#8fa383', kota: true, zebra: [-9], lintas: [-46, 2, 50] });
  const X0 = -24; carX = jalan(X0, (t) => 15 * ss(5.85, 7.4, t));
  const t1 = (x, z) => 0.1 + Math.abs(x - X0) * 0.018 + (z < -20 ? 0.25 : 0) + (z < -38 ? 0.25 : 0) + (x > 20 ? Math.max(0, carX.saat(x - 34) - 1.5) : 0), cross = (x) => [-46, 2, 50].some((c) => Math.abs(x - c) < 7);
  let q = 0; for (let x = -84; x < 86; x += 8.2) { if (!cross(x) && Math.abs(x - X0) > 12.5) building(q % 3 === 2 ? 'flat' : 'ruko', x, -9.6, 6.8, 5.6, [7, 9.4, 11.5][q % 3], t1(x, -9), { res: 34 }); q++; }
  for (let x = -84; x < 88; x += 9.6) { if (![-46, 2, 50].some((c) => Math.abs(x - c) < 6.6)) building(q % 2 ? 'office' : 'flat', x, Math.abs(x - X0) < 14 ? -24 : -21, 7.2, 6, between(13, 19), t1(x, -21), { res: 24 }); q++; }
  for (let x = -90; x < 92; x += 10.4) { building(q % 2 ? 'flat' : 'office', x, -37, 8, 6, between(18, 27), t1(x, -39), { res: 20 }); q++; }
  for (let x = -90; x < 92; x += 12) building(q++ % 2 ? 'flat' : 'office', x, -54, 9, 6, between(24, 32), t1(x, -40), { res: 16 });
  const dg = ['2', '0', '2', '6'].map((c, i) => angka(c, X0 - 6.1 + i * 4.05, -9.4, 1.2 + i * 0.25, { sheets: ['#3c4a78', C.cream, '#7f9ccb'], lit: 0.35, scale: 1.12, yaw: 0.22 }));
  for (let x = -80, i = 0; x < 84; x += 3.9, i++) { if (cross(x) || Math.abs(x - X0) < 9) continue; const k = ['tree', 'orang', 'lamp', 'orang', 'umbul', 'palm', 'orang'][i % 7]; put(k, x, -7 + (i % 2) * 0.3, t1(x, -7) + 0.1, { scale: 0.86 }); if (k === 'lamp' && x > -45 && x < 34) H.lamp(x + 0.9, 5.2, -5.6, 0.8, 11); }
  for (const x of [-34, -14]) { put('lamp', x, -7.4, 0.6); H.lamp(x + 1, 5.6, -6, 1, 13); }
  for (let x = -71, i = 0; x < 74; x += 3.7, i++) { put('bunga', x + 1.2, 13.6, t1(x, 8), { scale: 1 }); put(i % 3 ? 'bunga' : 'orang', x, i % 3 ? 11 : 7.6, t1(x, 8), { scale: 0.8 }); put(i % 2 ? 'tree' : 'bunga', x + 2, 16 + (i % 3) * 1.5, t1(x, 8) + 0.1, { scale: 0.85 }); put('bunga', x, 21, t1(x, 8), { scale: 1.2 }); }
  CUT = [4, 6, 8]; after = dg.map((h, i) => [6.35 + i * 0.13, () => { H.fold(h, false); conf.spawn([X0 - 6 + i * 4, 3, -8], { count: 10, colors: ['#7f9ccb', C.cream], speed: [0.6, 1.4] }); }]);
  cam = (t) => { const x = carX(t); return t < 4 ? lerpC(P([X0 + 3, 4, -12], 0.62, 50, 92), P([X0, 3.4, -5], 0.24, 31, 56), ss(-0.5, 4.3, t)) : t < 6 ? lerpC(P([X0 + 3.4, 2, -2.4], 1.2, 20, 27), P([X0 + 3, 2, -2.4], 0.82, 24, 31), ss(3.9, 6.2, t))
    : t < 8 ? lerpC(P([x + 1, 3, -4], 0.5, 27, 46), P([x - 3, 3, -4], -0.1, 31, 52), ss(5.9, 8.1, t)) : lerpC(P([x + 6, 3, -3], -1.28, 30, 46), P([x + 5, 3, -4.5], -0.75, 34, 54), ss(7.9, 10.2, t)); };
  const kedip = (t) => (t < 4.5 ? 0 : t < 4.65 ? 1 : t < 5 ? 0.1 : t < 5.15 ? 1 : t < 5.5 ? 0.1 : 1); step = (t) => { H.mixMood(night); sigra.lampu(kedip(t)); }; pose = (t) => ({ goyang: t < 4.5 ? 0 : 1, pitch: 0.05 * (ss(5.8, 6.2, t) - ss(6.8, 7.6, t)) }); }

if (BAB === 2) { DUR = 12;
  const X0 = -66, V = 15; carX = jalan(X0, () => V); const SG = [61, 103]; cetakJalan(H, { washes: [GROUND, '#b4ae9a', '#92988c', '#a39c94'], sungai: SG });
  const hit = [2, 4, 6].map((t) => carX(t) + NOSE), dekat = (x, d = 44) => Math.max(0.05, carX.saat(x - d) + rnd() * 0.25), air = (x) => x > SG[0] - 5 && x < SG[1] + 2.5;
  const kata = ['RAGU', 'LELAH', 'TAKUT'].map((s, i) => papan(s, hit[i], 0, 10.6, 5.4, Math.max(0.1, 2 * i - 1.1), { bg: ['#4b5878', '#6a4560', '#3d3b4c'][i], fg: C.cream, garis: C.dark, yaw: -PI / 2, kaki: 0.45, size: 3.1 }));
  for (let x = -92; x < 186; x += 11) { const t = Math.max(0.05, carX.saat(x - 70)); if (!air(x)) { hill(x, -24 - rnd() * 4, 26, between(13, 19), pick(['#6d7a86', '#7c7f8c', '#5f7078']), t, 0.1, true); hill(x + 4, 30 + rnd() * 3, 22, between(8, 11), pick(['#6d7a86', '#5f7078']), t, -0.9, true); } hill(x, -46, 34, between(24, 32), pick(['#59677a', '#667085']), t, 0.05, true); }
  for (let x = -90; x < 186; x += 3.3) { if (air(x)) continue; put('pine', x, -8 - rnd() * 2.5, dekat(x), { scale: between(0.7, 1) }); put(rnd() < 0.4 ? 'batu' : 'pine', x + 1.4, -13 - rnd() * 4, dekat(x), { scale: between(0.9, 1.25) }); put(rnd() < 0.5 ? 'batu' : 'pine', x + 0.7, 8.6 + rnd() * 2, dekat(x), { scale: between(0.5, 0.72) }); if (rnd() < 0.7) put('pine', x + 2, 15 + rnd() * 6, dekat(x), { scale: between(0.8, 1.1) }); }
  for (const [x, z] of [[68, -13], [78, -22], [90, -14], [97, -30], [72, 13], [86, 17], [97, 11]]) put('perahu', x, z, dekat(x, 50), { yaw: 0.1, scale: between(0.8, 1.1) }); for (let x = 106; x < 150; x += 2.6) { put('pine', x, 10 + rnd() * 3, dekat(x), { scale: 0.7 }); put('bunga', x + 1, 15 + rnd() * 5, dekat(x), { yaw: 0.6 }); put('bunga', x, 7.5, dekat(x), { yaw: 0.6, scale: 0.7 }); }
  // the bridge: each span hinges on the far edge of the last one and slaps down just before the front wheels reach it
  const n = 6, L = (SG[1] - SG[0] + 6) / n, span = []; for (let i = 0; i < n; i++) { const g = new THREE.Group(); g.position.set(SG[0] - 3 + i * L, 0.1, 0); H.scene.add(g); const k = (c, w, h, x, y, z, ry, paint) => { const m = makeCard(P2.shape.rect(w, h), { paint, paper: H.paper, thickness: 0.16, edgeWidth: 0.08, pxPerUnit: 30, seed: 500 + i * 4 + z, folds: [], back: 'mirror' }); m.position.set(x, y, z); if (ry) m.rotation.x = -PI / 2; g.add(m); return m; };
    k(0, L, 11, L / 2, 0, 5.5, true, (Q) => { Q.gradient('#b98b5e', '#a67a50', 0.5); Q.felt(0.5); Q.layer((c) => { for (let u = -L / 2; u < L / 2; u += 1.15) { c.fillStyle = sh('#c79a6c', ((u * 7) % 3) * 0.05); c.fillRect(u + 0.07, 0.3, 0.98, 10.4); } }, '#c79a6c'); Q.draw((c) => { c.fillStyle = C.cream; c.fillRect(-L / 4, 5.35, L / 2, 0.3); }); });
    for (const z of [-5.4, 5.4]) k(0, L, 1.5, L / 2, 0, z, false, (Q) => { Q.fill(C.red); Q.layer((c) => { c.fillStyle = C.cream; for (let u = -L / 2 + 0.3; u < L / 2; u += 1.5) c.fillRect(u, 0.25, 0.9, 0.75); }, C.cream); });
    span.push([g, carX.saat(SG[0] - 3 + i * L - NOSE - 11)]); }
  const buka = (t) => { for (const [g, t0] of span) { const u = t - t0; g.visible = u > -1.3; g.rotation.z = u < 0 ? 1.9 * ss(-1.3, -0.5, u) + 0.012 : 1.9 * Math.max(0, 1 - (u / 0.42) ** 2) + 0.012 + (u > 0.42 ? 0.09 * Math.exp(-7 * (u - 0.42)) * Math.abs(Math.sin(15 * (u - 0.42))) : 0); } };
  life.fallers({ count: 260, cut: 'streak', streak: true, colors: ['#b9cbe0', '#8fa8c8'], size: [0.14, 0.24], fall: [6, 8], sway: 0, tumble: 0, wind: 3 });
  CUT = [3, 5, 7.5]; after = kata.map((h, i) => [2 * (i + 1) - 0.27, () => H.fold(h, false)]).concat([2, 4, 6].map((t, i) => [t - 0.05, () => { conf.spawn([hit[i], 3, -2], { count: 70, colors: [[ '#4b5878', C.cream], ['#8a5a7a', C.cream], ['#55536a', C.must]][i], speed: [1.6, 4], scale: 1.5 }); }]));
  cam = (t) => { const x = carX(t); return t < 3 ? lerpC(P([x + 7, 2.6, -1.4], -1.34, 31, 50), P([x + 5.5, 2.6, -1.6], -1.14, 27, 45), ss(-0.3, 3.2, t)) : t < 5 ? lerpC(P([x + 9, 2.6, -1], -1.95, 24, 42), P([x + 8, 2.6, -1], -1.62, 30, 46), ss(2.8, 5.1, t))
    : t < 7.5 ? lerpC(P([x + 6, 3, -1.6], -1.05, 28, 44), P([x + 8, 2, -1], -1.25, 40, 62), ss(4.9, 7.6, t)) : lerpC(P([x + 5, 1.5, -1], -0.35, 40, 62), P([x + 3, 2, -2], 0.85, 30, 46), ss(7.5, 12.1, t)); };
  shake = (t) => [2, 4, 6].reduce((s, a) => s + jolt(t, a), 0) + span.reduce((s, [, a]) => s + 0.3 * jolt(t, a + 0.42), 0);
  step = (t) => { H.mixMood(badai, emas, 0.75 * ss(8, 12, t)); sigra.lampu(1, 0.6); buka(t); }; pose = (t) => ({ hop: [2.02, 4.02, 6.02].reduce((s, a) => s + hop(t, a), 0) + (t > 7.9 && t < 11.3 ? 0.18 : 0), pitch: [2.02, 4.02, 6.02].reduce((s, a) => s + 0.11 * Math.sin(PI * clamp((t - a) / 0.55) * 2), 0) }); }

if (BAB === 3) { DUR = 11;
  const X0 = -58, XD = 62; carX = jalan(X0, (t) => 14.5 * (1 - ss(6.1, 8.3, t))); cetakJalan(H, { washes: [GROUND, '#c6c2c4', '#a9aab4', '#c9c0b4'], kota: true, zebra: [-30, 44] });
  const hit = [4, 5, 6].map((t) => carX(t) + NOSE), dekat = (x, d = 46) => Math.max(0.05, carX.saat(x - d) + rnd() * 0.2);
  const no = ['3', '2', '1'].map((s, i) => papan(s, hit[i], 0, 10.4, 8.4, 2.1 + i * 0.5, { bg: [C.sea, C.must, C.red][i], fg: C.white, garis: C.dark, yaw: -PI / 2, size: 7.4, lit: true, res: 0.8 }));
  let q = 0; for (let x = -136; x < 130; x += 8.4) { for (const s of [-1, 1]) { if (s > 0 && x < 20) continue; building(q++ % 3 ? 'ruko' : 'flat', x, s < 0 ? -12.6 : 23, 7, 5.6, s < 0 ? between(8, 12) : 7.5, dekat(x, 60), { res: 28, yaw: 0 }); } building(q % 2 ? 'office' : 'flat', x, -25, 7.4, 6, between(15, 21), dekat(x, 66), { res: 20 }); building(q % 2 ? 'flat' : 'office', x + 3, -42, 9, 6, between(22, 30), dekat(x, 70), { res: 16 }); }
  for (let z = -7; z < 30; z += 9.5) building(q++ % 2 ? 'office' : 'flat', XD + 32 + Math.abs(z) * 0.3, z, 8, 7, between(18, 27), 1.6, { res: 24, yaw: -PI / 2 });
  for (let z = -16; z < 40; z += 10.5) building(q++ % 2 ? 'office' : 'flat', XD + 52, z, 9.5, 7, between(28, 36), 1.8, { res: 18, yaw: -PI / 2 });
  for (let x = -136, i = 0; x < 48; x += 2.7, i++) { put('orang', x, -6.6 - (i % 2) * 1.3, dekat(x), { scale: between(0.85, 1) }); const buka = x > -46 && x < -7; if (i % 2 && !buka) put('orang', x + 0.9, 6.9 + (i % 4) * 0.5, dekat(x), { scale: between(0.75, 0.88) }); if (i % 4 === 0) { put('umbul', x, -9.9, dekat(x)); if (!buka && x > -4) put('umbul', x + 2, 10.6, dekat(x), { scale: 0.75 }); } if (i % 5 === 2) { put('lamp', x, -9.6, dekat(x)); H.lamp(x + 1, 5.4, -7, 0.9, 13); } if (i % 3 === 0 && !buka) put('tree', x, 14.5 + (i % 2) * 2, dekat(x), { scale: 0.8 }); }
  for (let i = 0; i < 22; i++) put('orang', XD - 10 + (i % 4) * 2.3, (i % 2 ? -1 : 1) * (8.2 + Math.floor(i / 4) * 1.7), 3 + rnd(), { scale: 0.9 });
  const dg = ['2', '0', '2', '7'].map((c, i) => angka(c, XD, -6.6 + i * 4.4, 7 + i * 0.25, { scale: 1.22, tall: 1.75, yaw: -PI / 2, lit: 0.5 })); H.lamp(XD - 8, 5, 0, 2.2, 24);
  const kf = [[7, -7, 15], [7.5, 9, 17], [8, 0, 21], [8.25, -13, 19], [8.5, 6, 13], [9, -4, 18], [9.25, 13, 20], [9.5, -11, 14], [10, 3, 22], [10.25, 10, 15], [10.5, -6, 19]].map(([t, z, y], i) => [t, XD + 9 + (i % 3) * 4, y, z, [C.redL, '#ffcf5a', '#7fd6c8', '#f7a8d0', '#9fc0ff'][i % 5], 8.5 + (i % 3) * 1.6]), api = kit.kembangApi(kf), kilat = kit.light('#ffd9a0', 90); kilat.position.set(XD - 6, 22, 4);
  CUT = [2, 3, 7]; after = no.map((h, i) => [4 + i - 0.3, () => H.fold(h, false)]).concat([4, 5, 6].map((t, i) => [t - 0.05, () => conf.spawn([hit[i], 4, -2], { count: 80, speed: [1.8, 4.2], scale: 1.4 })]), [8.4, 9.2].map((t) => [t, () => { for (const z of [-9, 0, 9]) conf.spawn([XD - 6, 7, z], { count: 36, speed: [1.5, 3.2], scale: 1.4 }); }]));
  cam = (t) => { const x = carX(t); return t < 2 ? lerpC(P([x + 1, 2.8, -2.5], 1.25, 23, 37), P([x + 1, 2.8, -2.5], 0.8, 26, 41), ss(-0.2, 2.2, t)) : t < 3 ? lerpC(P([x + 3.3, 1.2, -1], 0.42, 15, 22), P([x + 3.5, 1.4, -1], 0.75, 17, 24), ss(1.9, 3.1, t))
    : t < 7 ? lerpC(P([x + 9, 3.6, -1], -1.28, 30, 52), P([x + 10, 3.4, -0.5], -1.5, 25, 44), ss(2.8, 7.1, t)) : lerpC(P([XD - 13, 5.5, -0.3], -1.38, 27, 54), P([XD - 7, 8.6, 0], -1.62, 24, 72), ss(6.9, 10.6, t)); };
  shake = (t) => [4, 5, 6].reduce((s, a) => s + jolt(t, a), 0) + 0.7 * jolt(t, 7); step = (t) => { H.mixMood(night); sigra.lampu(1); api(t); kilat.intensity = 30 * kf.reduce((s, [a]) => s + (t > a ? Math.exp(-4.5 * (t - a)) : 0), 0); };
  pose = (t) => ({ goyang: t < 8.2 ? 1 : 0.3, hop: [4.02, 5.02, 6.02].reduce((s, a) => s + hop(t, a, 0.7, 0.45), 0), pitch: [4.02, 5.02, 6.02].reduce((s, a) => s + 0.09 * Math.sin(PI * clamp((t - a) / 0.45) * 2), 0) - 0.03 * (ss(6.3, 6.9, t) - ss(7.9, 8.5, t)) }); }

if (BAB === 4) { DUR = 12;
  const X0 = -76, V = 14.5; carX = jalan(X0, (t) => V * (1 - ss(6.2, 8.2, t))); const XE = carX(12), XP = XE - 0.5; cetakJalan(H, { washes: [GROUND, '#d8d49a', '#b3c38c', '#dcc9a0'], zebra: [XE + 7] });
  const dekat = (x, d = 40) => Math.max(0.05, carX.saat(x - d) + rnd() * 0.25), plaza = (x, r = 13) => Math.abs(x - XP) < r;
  const kataX = [carX(1.7) + 2, carX(2.95) + 1, carX(5) + 4];
  for (const [i, [s, bg]] of [['SEMANGAT', C.red], ['HARAPAN', C.sea], ['REZEKI', C.must]].entries()) { const t = 1 + i * 1.5; papan(s, kataX[i], -8.8, 12.4, 4.4, t, { bg, fg: C.white, garis: C.cream, yaw: [0.6, 0.6, 0][i], size: 2.5, kaki: 3.4 }); }
  const dkt = (x) => kataX.some((a) => Math.abs(x - a) < 8);
  for (let x = -144; x < 126; x += 12) { const t = dekat(x, 64); hill(x, -30 - rnd() * 3, 30, between(8, 12), pick(['#8fae6a', '#7ea066', '#a3b873']), t, 0.3); hill(x + 5, -46, 38, between(15, 20), pick(['#7ea083', '#86a890']), t, 0.25); hill(x, -66, 46, between(26, 33), pick(['#8fa5b0', '#9aaab8']), t, 0.2, true); }
  const sol = add0('matahari'); function add0() { const n = 20, pts = Array.from({ length: 40 }, (_, i) => { const a = i / 40 * 2 * PI, r = i % 2 ? 9 : 11.5; return [Math.cos(a) * r, 12 + Math.sin(a) * r]; }); return H.popup(pts, (Q) => { Q.gradient('#f6b84a', '#ef8f3c', 0.5); Q.felt(0.5); Q.layer((g) => { g.fillStyle = '#ffd879'; P2.draw2.ell(g, 0, 12, 7.6, 7.6); }, '#ffd879'); Q.glow((g) => { g.globalAlpha = 0.6; P2.draw2.ell(g, 0, 12, 7.6, 7.6); }); }, { x: XP - 9, z: -40, yaw: 0.3, res: 0.5, scale: 1.25 }); } H.glowing(sol.group); kit.items.push(Object.assign(sol, { riseT: 5.6 }));
  for (let x = -140, i = 0; x < 124; x += 3.1, i++) { if (!plaza(x)) { if (!dkt(x)) put(['palm', 'orang', 'tree', 'bunga', 'umbul', 'orang'][i % 6], x, -8 - (i % 2) * 0.8, dekat(x), { scale: 0.9 }); put(i % 3 ? 'tree' : 'palm', x + 1, -14.5 - rnd() * 3, dekat(x), { scale: between(0.95, 1.25) }); } put(i % 4 ? 'tree' : 'pine', x, -22 - rnd() * 2, dekat(x, 50), { scale: between(0.9, 1.2) }); put('bunga', x, 8 + rnd() * 1.4, dekat(x), { scale: between(0.6, 0.85) }); if (i % 3 === 1) put('orang', x + 1.4, 8.4, dekat(x), { scale: 0.78 }); put(i % 3 ? 'bunga' : 'tree', x + 1, 13.5 + rnd() * 3, dekat(x), { scale: between(0.8, 1.05) }); put('bunga', x, 20, dekat(x), { scale: 1.3 }); }
  let q = 0; for (let x = -141; x < 120; x += 17) { if (!plaza(x, 16) && !dkt(x)) building('ruko', x + 4, -11, 6.4, 5, 6.6, dekat(x), { res: 32, yaw: 0.06 * (q++ % 3 - 1) }); }
  papan(['SELAMAT', 'TAHUN BARU'], XP + 0.9, -13.5, 17.6, 6, 8, { bg: C.cream, fg: C.red, garis: C.red, yaw: 0.3, size: 2.5, kaki: 10 });
  ['2', '0', '2', '7'].forEach((c, i) => angka(c, XP - 5.6 + i * 4.1, -9.6, 8.5 + i * 0.125, { scale: 1.16, tall: 1.62, sheets: [C.must, C.cream, C.red] }));
  for (let i = 0; i < 9; i++) put('orang', XP - 13 + (i < 5 ? i * 1.1 : 17 + i * 1.1), -7.4 - (i % 2) * 1.5, 6.4 + rnd(), { scale: 1 }); for (const [x, z] of [[-9, 8.4], [-5, 9], [5, 8.6], [9, 9]]) put('orang', XP + x, z, 6.5, { scale: 0.85 });
  // hot-air balloons: a ribbed card balloon and its basket, drifting
  const balon = [0, 1, 2].map((i) => { const c = [C.red, C.must, C.sea][i], [pts, paint] = kit.piece(7, 10, 'balon', (g, ink) => { g.fillStyle = ink(C.bark); P2.draw2.rect(g, -0.7, 0, 1.4, 1.1, 0.1); P2.draw2.poly(g, [[-0.6, 1], [0.6, 1], [1.6, 3.2], [-1.6, 3.2]]); g.fillStyle = ink(c); P2.draw2.ell(g, 0, 6, 3.1, 3.4); g.fillStyle = ink(C.cream, 'print'); P2.draw2.ell(g, 0, 6, 1.9, 3.38); g.fillStyle = ink(c, 'print'); P2.draw2.ell(g, 0, 6, 0.75, 3.38); }), m = makeCard(pts, { paint, paper: H.paper, thickness: 0.1, seed: 900 + i, pxPerUnit: 30, back: 'mirror' }); m.rotation.y = 0.45; H.scene.add(m); return m; });
  life.flock({ size: 7, height: 6 }); life.fallers({ count: 40, cut: 'petal', colors: ['#f6ecd8', '#f2b7b0', C.must], size: [0.09, 0.14] });
  CUT = [3.5, 6]; after = [8.5, 9.5, 10.5].map((t) => [t + 0.3, () => { for (const d of [-8, 0, 8]) conf.spawn([XP + d, 9, -6], { count: 60, speed: [1.8, 3.8], scale: 1.5 }); }]);
  cam = (t) => { const x = carX(t); return t < 3.5 ? lerpC(P([x + 2, 3.6, -5], 1.0, 29, 52), P([x + 2, 3.6, -5], 0.62, 31, 50), ss(-0.3, 3.7, t)) : t < 6 ? lerpC(P([x + 3, 3.4, -4], -0.55, 30, 50), P([x + 3, 3.4, -5], 0.15, 33, 54), ss(3.3, 6.2, t)) : lerpC(lerpC(P([x + 1, 3, -4], 0.85, 27, 46), P([XP + 0.6, 7.6, -6.5], 0.3, 28, 75), ss(6, 9.4, t)), P([XP + 0.6, 7.9, -7], 0.12, 25, 64), ss(8.6, 12.6, t)); };
  step = (t) => { if (t < 4) H.mixMood(fajar, emas, ss(0, 4, t)); else H.mixMood(emas, cerah, ss(4, 9, t)); sigra.lampu(1 - 0.75 * ss(1, 4, t), 1 - ss(0.5, 3, t)); balon.forEach((m, i) => m.position.set(XP - 62 + i * 27 + t * 1.6, 9 + i * 2.5 + Math.sin(t * 0.8 + i * 2) * 0.7, -19 - i * 3)); };
  pose = (t) => ({ goyang: t < 8 ? 1 : 0.15, pitch: t < 8.2 ? -0.03 * ss(6.3, 6.8, t) : -0.03 * Math.exp(-5 * (t - 8.2)) * Math.cos(13 * (t - 8.2)) }); }

// ---- running it ------------------------------------------------------------------------------------------------------
const act = (t) => { sigra.pose(carX(t), t, pose(t)); AT.set(carX(t), 0, -2); for (const [h, p] of crowd) { const u = Math.abs(Math.sin(t * PI * 2 + p * 0.25)); h.group.position.y = 0.05 + (h.p > 0.9 ? 0.55 * u * u : 0); } };
H.onStep((t, dt) => { act(t); life.update(dt, AT); }); H.onRestart(() => { act(0); life.reset(AT); }); act(0); life.reset(AT);
// acts 3 and 4 open on a world that already stands beside the car; the rest rises on cue
for (const h of kit.items) { const t0 = Math.max(0.03, h.riseT ?? 0.1); H.cue(t0, BAB > 2 && t0 < 0.26 ? () => h.reset(1) : () => H.fold(h)); } for (const [t, f] of after) H.cue(t, f);
const view = (t) => { const c = cam(t), s = shake(t); return { ...c, pos: polarCameraPos({ target: [c.tgt[0], c.tgt[1] + s * 0.35, c.tgt[2] + s * 0.2], azim: c.yaw, pitchDeg: c.pitchDeg, dist: c.dist, time: t, drift: 0.05 }) }; };
const chk = checkContinuity(cam2, { duration: DUR, fps: 60, cuts: CUT }); function cam2(t) { const c = cam(t); return { ...c, pos: polarCameraPos({ target: c.tgt, azim: c.yaw, pitchDeg: c.pitchDeg, dist: c.dist }) }; } if (!chk.ok) console.warn('camera path', JSON.stringify(chk.issues).slice(0, 400));
H.setCameraController((t, dt, ctx) => { step(t); const c = view(t); ctx.target.set(...c.tgt); ctx.camera.position.set(...c.pos); ctx.camera.lookAt(ctx.target); ctx.setFocus(carX(t) + 2, 2.5, LANE); ctx.fitShadow(ctx.lights, ctx.target); });
H.start();
