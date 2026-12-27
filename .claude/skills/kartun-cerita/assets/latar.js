// Latar tempat. Tiap fungsi mengembalikan Group; teks papan bisa diganti lewat cerita.json > tempat.
import * as THREE from 'three';
import { INK, mesh, box, ball, cyl, board, toon, canvasTex, rng } from './kit.js';

function tanah(g, col = '#f7dc8b') {
  mesh(new THREE.PlaneGeometry(80, 60), col, { ink: false, shadow: false, rot: [-Math.PI / 2, 0, 0], pos: [0, 0, 0], parent: g });
  const r = rng(9); for (let i = 0; i < 46; i++) mesh(cyl(.07, .07, .02, 10), '#c9a35a', { ink: false, shadow: false, pos: [(r() - .5) * 14, .01, -1 + r() * 7], scale: [1 + r(), 1, .7], parent: g });
}
function pohon(g, x, z, s, col) { mesh(cyl(.18, .26, 2.6, 10), '#8a5230', { pos: [x, 1.3 * s, z], scale: s, parent: g }); for (const [a, b, c, q] of [[0, 3.6, 0, 1.35], [-.95, 2.9, .2, 1], [.95, 2.95, .1, 1.05]]) mesh(new THREE.IcosahedronGeometry(1, 2), col, { pos: [x + a * s, b * s, z + c * s], scale: q * s, parent: g }); }
function rumah(g, x, z, wall, roof) {
  mesh(box(4.4, 2.4, 2.4), wall, { pos: [x, 1.2, z], parent: g });
  const p = new THREE.Shape(); p.moveTo(-2.7, 0); p.lineTo(-1.9, 1.3); p.lineTo(1.9, 1.3); p.lineTo(2.7, 0); mesh(new THREE.ExtrudeGeometry(p, { depth: 3, bevelEnabled: false }), roof, { pos: [x, 2.35, z - 1.5], parent: g });
  mesh(box(.8, 1.7, .1), '#8d4f32', { pos: [x - 1.2, .85, z + 1.22], parent: g });
  mesh(box(1.1, .9, .1), '#5b7fa8', { pos: [x + .9, 1.4, z + 1.22], parent: g }); mesh(box(.06, .9, .14), '#f5e6c4', { ink: false, pos: [x + .9, 1.4, z + 1.23], parent: g });
}
export function kampung(o) {
  const g = new THREE.Group(); tanah(g);
  mesh(new THREE.PlaneGeometry(80, 40), '#8fd05a', { ink: false, shadow: false, rot: [-Math.PI / 2, 0, 0], pos: [0, .02, -22.8], parent: g });
  mesh(box(60, .04, 1.5), '#4cc3c7', { shadow: false, pos: [0, .03, -3.6], parent: g });
  const r = rng(4); for (let i = 0; i < 34; i++) { const x = -9 + i * .55; for (const a of [-.3, 0, .3]) mesh(new THREE.ConeGeometry(.04, .55, 5), '#2f7d3b', { ink: false, shadow: false, pos: [x + a * .3, .28, -3.5 + (i % 2) * .5], rot: [0, 0, a], parent: g }); }
  for (let x = -9; x <= 9; x += 1.2) mesh(box(.12, .95, .12), '#8d5a36', { pos: [x, .47, -2.75], parent: g }); mesh(box(20, .1, .08), '#a86c42', { pos: [0, .72, -2.73], parent: g });
  rumah(g, -2.9, -7.5, '#f3cf94', '#cf5636'); rumah(g, 3.1, -8, '#f0e0b4', '#b8452f');
  for (const [x, z, s, c] of [[-4.6, -9.6, 1.35, '#4aa83c'], [0, -10.5, 1.7, '#5cbf45'], [4.9, -9.8, 1.4, '#3f9a43'], [-1.6, -12, 1.9, '#7fd150'], [2.4, -12.5, 1.9, '#4aa83c'], [-7, -11, 1.8, '#5cbf45'], [7, -11, 1.8, '#5cbf45']]) pohon(g, x, z, s, c);
  for (const [x, s] of [[-9, 6], [0, 7.5], [9, 6.5]]) mesh(ball(1, 24), '#9cc6d6', { shadow: false, pos: [x, -.5, -26], scale: [s * 1.3, s, 2], parent: g });
  for (const y of [7, 7.35]) { const c = new THREE.CatmullRomCurve3([new THREE.Vector3(-9, y + 1, -8), new THREE.Vector3(0, y - .4, -8), new THREE.Vector3(9, y + 1, -8)]); mesh(new THREE.TubeGeometry(c, 24, .025, 5), INK, { ink: false, shadow: false, parent: g }); }
  return g;
}
export function warung(o) {
  const g = new THREE.Group(); tanah(g);
  const W = 7.4, dinding = o.dinding || '#4fa6a0', kayu = '#b8713c', gelap = '#8a2b22';
  mesh(box(W, 5.2, .2), dinding, { pos: [0, 2.6, -4], parent: g }); mesh(box(3.6, 2.1, .1), '#e9b468', { pos: [.4, 2.75, -3.86], parent: g });
  mesh(box(W + 1, .16, 4.4), '#e8c79a', { pos: [0, .06, -2.6], parent: g });
  for (const y of [2.35, 3.05]) { mesh(box(2.3, .09, .4), kayu, { pos: [1.65, y, -3.6], parent: g }); const c = ['#8bc53f', '#1e9bb8', '#f07f2a', '#d6478a', '#f4b92c']; for (let i = 0; i < 6; i++) { mesh(cyl(.13, .13, .32, 14), c[(i + (y > 3 ? 2 : 0)) % 5], { pos: [.75 + i * .36, y + .21, -3.6], parent: g }); mesh(cyl(.14, .14, .07, 14), '#7b4326', { ink: false, pos: [.75 + i * .36, y + .4, -3.6], parent: g }); } }
  mesh(cyl(.36, .36, .1, 28), INK, { pos: [-1.75, 3.05, -3.8], rot: [Math.PI / 2, 0, 0], parent: g }); mesh(cyl(.3, .3, .1, 28), '#fff8e6', { ink: false, pos: [-1.75, 3.05, -3.77], rot: [Math.PI / 2, 0, 0], parent: g }); mesh(box(.035, .2, .02), INK, { ink: false, pos: [-1.75, 3.14, -3.7], parent: g }); mesh(box(.16, .035, .02), INK, { ink: false, pos: [-1.68, 3.05, -3.7], parent: g });
  const meja = -1.55; // z depan meja
  mesh(box(W - .6, 1.4, .8), kayu, { pos: [0, .75, meja - .4], parent: g }); for (let i = -7; i <= 7; i++) mesh(box(.03, 1.3, .02), '#8b4e27', { ink: false, shadow: false, pos: [i * .46, .75, meja + .01], parent: g });
  mesh(box(W - .2, .16, 1.1), '#e2a55c', { pos: [0, 1.5, meja - .4], parent: g });
  const menu = board(4.1, .95, { lines: [{ t: o.menu || 'KOPI • TEH • SUSU' }] }); menu.position.set(0, .82, meja + .09); g.add(menu);
  for (const [x, c] of [[-2.3, '#f07f2a'], [-1.95, '#f4b92c'], [2.1, '#6b3a1e'], [2.5, '#6b3a1e']]) { mesh(cyl(.17, .13, .4, 16), c, { pos: [x, 1.78, meja - .3], parent: g }); mesh(cyl(.18, .18, .06, 16), '#fff2d8', { pos: [x, 1.99, meja - .3], parent: g }); }
  for (const x of [-3.6, 3.6]) mesh(box(.2, 5, .2), gelap, { pos: [x, 2.5, -1.15], parent: g });
  mesh(box(W + .5, .45, .3), gelap, { pos: [0, 4.55, -1.3], parent: g });
  for (let i = 0; i < 13; i++) { const x = -3.78 + i * .63; mesh(box(.63, .09, 1.15), i % 2 ? '#fff0d6' : '#dd3526', { ink: false, pos: [x, 4.36, -.75], rot: [.5, 0, 0], parent: g }); mesh(box(.63, .34, .06), i % 2 ? '#fff0d6' : '#dd3526', { pos: [x, 3.95, -.24], parent: g }); }
  const s = board(W + .4, 1.35, { bg: '#ffce1f', fg: INK, border: INK, lines: [{ t: o.papan || 'WARUNG BERKAH' }] }); s.position.set(0, 5.5, -1.05); g.add(s);
  for (const x of [-5.4, 5.6]) pohon(g, x, -4, 1.1, '#4aa83c');
  mesh(cyl(.26, .2, .45, 16), '#c65a33', { pos: [3.1, .35, -.75], parent: g }); for (let i = 0; i < 6; i++) mesh(new THREE.ConeGeometry(.08, .9, 6), '#3f9a43', { pos: [3.1 + (i - 2.5) * .08, .95, -.75 + (i % 2) * .1], rot: [0, 0, -(i - 2.5) * .22], parent: g });
  return g;
}
export function kantor(o) {
  const g = new THREE.Group(); mesh(new THREE.PlaneGeometry(40, 30), '#d9a26a', { ink: false, shadow: false, rot: [-Math.PI / 2, 0, 0], parent: g });
  for (let i = -8; i < 9; i++) mesh(box(.03, .01, 14), '#b67f4b', { ink: false, shadow: false, pos: [i * .9, .01, 0], parent: g });
  mesh(box(16, 8, .2), o.dinding || '#7cc0b4', { pos: [0, 4, -3.6], parent: g }); mesh(box(16, .3, .3), '#f6ead0', { pos: [0, .15, -3.4], parent: g });
  mesh(box(2, 1.9, .12), '#f6ead0', { pos: [-1.7, 3.5, -3.45], parent: g }); mesh(box(1.75, 1.65, .14), '#8fd0f5', { ink: false, pos: [-1.7, 3.5, -3.44], parent: g }); mesh(box(.07, 1.65, .18), '#f6ead0', { ink: false, pos: [-1.7, 3.5, -3.43], parent: g }); mesh(box(1.75, .07, .18), '#f6ead0', { ink: false, pos: [-1.7, 3.5, -3.43], parent: g });
  const b = board(2.5, 1.2, { bg: '#1c4f9c', lines: [{ t: o.papan || 'KANTOR' }] }); b.position.set(1.4, 4.1, -3.4); g.add(b);
  mesh(box(4.4, .14, 1.1), '#a4622f', { pos: [.2, 1.35, -1.9], parent: g }); mesh(box(4, 1.25, .1), '#8a4e25', { pos: [.2, .65, -1.6], parent: g });
  mesh(box(.95, .62, .07), INK, { pos: [1.4, 1.85, -1.9], rot: [0, -.25, 0], parent: g }); for (let i = 0; i < 4; i++) mesh(box(.7, .07, .5), ['#e02b2b', '#1e9bb8', '#f4b92c', '#8bc53f'][i], { pos: [-1.3 + (i % 2) * .05, 1.47 + i * .075, -1.8], parent: g });
  return g;
}
export function mobil(col = '#f4f4f8', jenis = 'pickup') {
  // Bentuk umum (tanpa merek): pickup atau minibus, menghadap kanan (+x)
  const g = new THREE.Group(), B = (w, h, d, c, x, y, z = 0, o = {}) => mesh(box(w, h, d), c, { pos: [x, y, z], parent: g, ...o });
  B(4.5, .22, 1.7, '#2b2140', 0, .55);
  if (jenis === 'pickup') { B(1.65, 1, 1.75, col, 1.35, 1.12); const s = new THREE.Shape(); s.moveTo(-.82, 0); s.lineTo(-.75, .85); s.lineTo(.35, .85); s.lineTo(.8, 0); mesh(new THREE.ExtrudeGeometry(s, { depth: 1.65, bevelEnabled: false }), col, { pos: [1.35, 1.6, -.82], parent: g }); const q = new THREE.Shape(); q.moveTo(-.5, .08); q.lineTo(-.46, .7); q.lineTo(.27, .7); q.lineTo(.58, .08); mesh(new THREE.ExtrudeGeometry(q, { depth: 1.7, bevelEnabled: false }), '#3b5675', { ink: false, pos: [1.35, 1.6, -.85], parent: g }); B(2.75, .12, 1.8, col, -.9, .78); for (const z of [-.86, .86]) B(2.75, .55, .08, col, -.9, 1.08, z); B(.08, .55, 1.8, col, -2.25, 1.08); }
  else { B(4.3, .95, 1.75, col, 0, 1.12); const s = new THREE.Shape(); s.moveTo(-2.1, 0); s.lineTo(-1.95, .85); s.lineTo(.8, .85); s.lineTo(1.6, 0); mesh(new THREE.ExtrudeGeometry(s, { depth: 1.65, bevelEnabled: false }), col, { pos: [0, 1.6, -.82], parent: g }); for (const [a, w] of [[-1.75, .95], [-.65, .95]]) B(w, .55, .04, '#3b5675', a + w / 2, 2, .84, { ink: false }); const q = new THREE.Shape(); q.moveTo(.45, 0); q.lineTo(.45, .55); q.lineTo(.78, .55); q.lineTo(1.28, 0); mesh(new THREE.ExtrudeGeometry(q, { depth: .04, bevelEnabled: false }), '#3b5675', { ink: false, pos: [0, 1.72, .82], parent: g }); }
  for (const x of [-1.35, 1.45]) for (const z of [-.78, .78]) { mesh(cyl(.42, .42, .3, 24), '#211830', { pos: [x, .42, z], rot: [Math.PI / 2, 0, 0], parent: g }); mesh(cyl(.2, .2, .32, 18), '#cfd6e4', { ink: false, pos: [x, .42, z], rot: [Math.PI / 2, 0, 0], parent: g }); }
  for (const z of [-.6, .6]) B(.06, .22, .34, '#ffe27a', 2.2, 1.15, z); B(.3, .06, .06, '#2b2140', jenis === 'pickup' ? .95 : .3, 1.38, .9, { ink: false });
  return g;
}
export function showroom(o) {
  const g = new THREE.Group(); mesh(new THREE.PlaneGeometry(60, 40), '#c9d3de', { ink: false, shadow: false, rot: [-Math.PI / 2, 0, 0], parent: g });
  for (let i = -8; i < 9; i++) mesh(box(.03, .01, 14), '#a8b5c4', { ink: false, shadow: false, pos: [i * 1.4, .01, 0], parent: g });
  mesh(box(13, 4.6, .2), '#a9dcee', { pos: [0, 2.3, -5], parent: g }); for (let i = -4; i <= 4; i++) mesh(box(.14, 4.6, .3), '#f3f5fa', { pos: [i * 1.55, 2.3, -4.9], parent: g }); mesh(box(13, .14, .3), '#f3f5fa', { pos: [0, 3.3, -4.9], parent: g });
  const w = o.warnaPapan || '#d81f2a'; mesh(box(13.4, 1.9, .9), w, { pos: [0, 5.4, -4.8], parent: g }); const b = board(6.4, 1.3, { bg: w, fg: o.warnaTeks || '#ffffff', border: null, lines: [{ t: o.papan || 'DEALER MOBIL' }] }); b.position.set(0, 5.4, -4.3); g.add(b);
  const a = mobil(o.warnaMobil || '#f4f4f8', o.mobil || 'pickup'); a.position.set(-1.1, 0, -2.7); a.rotation.y = -.45; g.add(a);
  const c = mobil('#e0453a', 'minibus'); c.position.set(4.6, 0, -3.1); c.rotation.y = -.6; g.add(c);
  return g;
}
export const LATAR = { kampung, warung, kantor, showroom };
