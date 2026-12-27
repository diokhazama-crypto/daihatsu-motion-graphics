// Tokoh: kepala bulat besar, badan kecil, tangan-kaki lidi. Wajah digambar di canvas tiap frame.
import * as THREE from 'three';
import { INK, mesh, ball, cyl, box, toon, canvasTex, clamp, lerp, smooth, rng } from './kit.js';

export const WAJAH = {
  // mata: titik|sipit|lengkung|besar|tutup ; alis: [miring, naik] kiri & kanan ; mulut dasar saat diam
  netral: { mata: 'titik', alis: [[0, 0], [0, 0]], mulut: 'garis' },
  senang: { mata: 'lengkung', alis: [[-.1, 6], [.1, 6]], mulut: 'tawa', pipi: 1 },
  senyum: { mata: 'titik', alis: [[-.08, 3], [.08, 3]], mulut: 'senyum', pipi: 1 },
  licik: { mata: 'sipit', alis: [[.32, -5], [-.32, -5]], mulut: 'miring' },
  bingung: { mata: 'titik', alis: [[.12, -4], [.22, 16]], mulut: 'cemberut' },
  sedih: { mata: 'sipit', alis: [[-.35, 2], [.35, 2]], mulut: 'cemberut' },
  kaget: { mata: 'besar', alis: [[-.12, 18], [.12, 18]], mulut: 'o' },
  marah: { mata: 'titik', alis: [[.42, -9], [-.42, -9]], mulut: 'cemberut' },
  panik: { mata: 'besar', alis: [[-.4, 14], [.4, 14]], mulut: 'gelombang' },
  tidur: { mata: 'tutup', alis: [[-.1, 0], [.1, 0]], mulut: 'o-kecil', pipi: 1 },
};
export function gambarWajah(g, W, H, c, wajah, buka, t, seed) {
  const f = WAJAH[wajah] || WAJAH.netral, rambut = c.warnaRambut || '#231733';
  g.clearRect(0, 0, W, H); g.lineCap = g.lineJoin = 'round';
  const cx = W / 2, ey = H * .40, dx = 78;
  const kedip = f.mata !== 'tutup' && ((t + seed * 1.7) % 3.4) < .11;
  for (const s of [-1, 1]) {
    const x = cx + s * dx; g.fillStyle = g.strokeStyle = INK;
    if (f.pipi || c.pipi) { g.fillStyle = 'rgba(240,110,95,.6)'; g.strokeStyle = 'rgba(150,50,50,.7)'; g.lineWidth = 2.5; g.beginPath(); g.ellipse(x + s * 34, ey + 62, 21, 10, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = g.strokeStyle = INK; }
    if (kedip || f.mata === 'tutup') { g.lineWidth = 8; g.beginPath(); g.arc(x, ey - 9, 21, .3, Math.PI - .3); g.stroke(); }
    else if (f.mata === 'lengkung') { g.lineWidth = 9; g.beginPath(); g.arc(x, ey + 12, 22, Math.PI + .25, -.25); g.stroke(); }
    else if (f.mata === 'besar') {
      g.lineWidth = 8; g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, ey + 2, 35, 41, 0, 0, 7); g.fill(); g.stroke();
      g.fillStyle = INK; g.beginPath(); g.ellipse(x - s * 3 + Math.sin(t * 19) * 1.2, ey + 4, 11, 16, 0, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x - s * 3 + 4, ey - 3, 4, 0, 7); g.fill();
    } else {
      g.save(); if (f.mata === 'sipit') { g.beginPath(); g.rect(x - 40, ey - 3, 80, 40); g.clip(); }
      g.beginPath(); g.ellipse(x, ey + 3, 13, 19, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 4, ey, 4, 0, 7); g.fill(); g.restore();
      if (f.mata === 'sipit') { g.lineWidth = 8; g.beginPath(); g.moveTo(x - 25, ey - 3); g.lineTo(x + 25, ey - 3); g.stroke(); }
    }
    const [mir, naik] = f.alis[s < 0 ? 0 : 1];
    g.save(); g.translate(x, ey - (f.mata === 'besar' ? 48 : 40) - naik); g.rotate(mir); g.fillStyle = rambut;
    const tb = c.gender === 'p' ? 5 : 10; g.beginPath(); g.moveTo(-32, 4); g.quadraticCurveTo(0, -tb * 1.7, 32, 2); g.quadraticCurveTo(0, tb * .6, -32, 4); g.fill(); g.lineWidth = 4; g.strokeStyle = rambut; g.stroke(); g.restore();
    if (c.gender === 'p' && f.mata !== 'besar') { g.lineWidth = 5; g.beginPath(); g.moveTo(x + s * 15, ey - 7); g.lineTo(x + s * 28, ey - 16); g.stroke(); }
  }
  if (c.kacamata) { g.strokeStyle = INK; g.lineWidth = 7; for (const s of [-1, 1]) { g.beginPath(); g.arc(cx + s * dx, ey + 3, 47, 0, 7); g.stroke(); } g.beginPath(); g.moveTo(cx - dx + 47, ey); g.quadraticCurveTo(cx, ey - 13, cx + dx - 47, ey); g.stroke(); }
  // mulut
  const my = H * .72; g.strokeStyle = INK; g.lineWidth = 8;
  const lubang = (w, h) => {
    const m = new Path2D(); m.moveTo(cx - w, my - h * .35); m.quadraticCurveTo(cx, my - h * .75, cx + w, my - h * .35); m.bezierCurveTo(cx + w, my + h * .95, cx - w, my + h * .95, cx - w, my - h * .35); m.closePath();
    g.save(); g.clip(m); g.fillStyle = '#4a1024'; g.fillRect(cx - w, my - h, w * 2, h * 2); g.fillStyle = '#f0607a'; g.beginPath(); g.ellipse(cx, my + h * .62, w * .7, h * .42, 0, 0, 7); g.fill();
    if (h > 14) { g.fillStyle = '#fff'; g.fillRect(cx - w, my - h, w * 2, h * .62); } g.restore(); g.stroke(m);
  };
  if (buka > .08) lubang(lerp(26, 38, buka) * (f.mulut === 'tawa' ? 1.2 : 1), lerp(8, 40, buka));
  else if (f.mulut === 'tawa') lubang(46, 34);
  else if (f.mulut === 'o') { g.fillStyle = '#4a1024'; g.beginPath(); g.ellipse(cx, my, 18, 26, 0, 0, 7); g.fill(); g.stroke(); }
  else if (f.mulut === 'o-kecil') { const r = 9 + 5 * Math.sin(t * 2.2); g.fillStyle = '#4a1024'; g.beginPath(); g.ellipse(cx, my, r, r, 0, 0, 7); g.fill(); g.stroke(); }
  else {
    g.beginPath();
    if (f.mulut === 'senyum') g.arc(cx, my - 30, 42, .6, Math.PI - .6);
    else if (f.mulut === 'miring') { g.moveTo(cx - 34, my + 2); g.quadraticCurveTo(cx + 8, my + 26, cx + 40, my - 12); }
    else if (f.mulut === 'cemberut') g.arc(cx, my + 36, 40, Math.PI + .75, -.75);
    else if (f.mulut === 'gelombang') for (let i = 0; i <= 20; i++) g[i ? 'lineTo' : 'moveTo'](cx - 40 + i * 4, my + Math.sin(i * .95 + t * 14) * 6);
    else { g.moveTo(cx - 22, my); g.lineTo(cx + 22, my); }
    g.stroke();
  }
  if (c.kumis) { // digambar setelah mulut supaya menutupi bibir atas
    g.fillStyle = rambut; const y = my - 42;
    for (const s of [-1, 1]) { g.beginPath(); g.moveTo(cx, y - 8); g.bezierCurveTo(cx + s * 30, y - 24, cx + s * 58, y - 4, cx + s * 92, y - 16); g.bezierCurveTo(cx + s * 78, y + 28, cx + s * 30, y + 26, cx, y + 12); g.fill(); }
  }
  if (c.jenggot) { g.fillStyle = rambut; g.beginPath(); g.ellipse(cx, my + 62, 34, 18, 0, 0, 7); g.fill(); }
}

const KY = 2.62; // tinggi pusat kepala
const bodyGeo = new THREE.LatheGeometry([[0, 0], [.3, .02], [.42, .14], [.46, .35], [.43, .62], [.36, .9], [.24, 1.02], [0, 1.04]].map(p => new THREE.Vector2(...p)), 28);
const lengan = cyl(.062, .062, 1, 10), sleeve = cyl(.115, .165, .36, 14);
const up = new THREE.Vector3(0, 1, 0), va = new THREE.Vector3(), vb = new THREE.Vector3();
function antara(m, a, b, full = true) { va.copy(b).sub(a); const L = va.length(); m.position.copy(a).addScaledVector(va, .5); m.quaternion.setFromUnitVectors(up, va.normalize()); if (full) { m.scale.y = L; } }

function pakaian(body, c) {
  const jenis = c.baju || 'kemeja', w = c.warna || '#1e6fd8';
  const btn = (x, y, z, col = '#231733', r = .028) => mesh(ball(r, 8), col, { ink: false, shadow: false, pos: [x, y, z], parent: body });
  if (jenis === 'dasi') {
    mesh(box(.11, .5, .04), '#d3202f', { pos: [0, .6, .45], rot: [-.1, 0, 0], parent: body });
    for (const s of [-1, 1]) mesh(box(.22, .13, .04), '#ffffff', { pos: [s * .12, .9, .35], rot: [-.5, 0, s * .6], parent: body });
  } else if (jenis === 'batik') {
    for (let i = 0; i < 4; i++) for (const x of [-.2, .2]) mesh(box(.085, .085, .02), '#f4c23c', { ink: false, shadow: false, pos: [x, .22 + i * .19, .43 - Math.abs(i - 1) * .03], rot: [0, x, Math.PI / 4], parent: body });
  } else if (jenis === 'celemek') {
    mesh(new THREE.CylinderGeometry(.44, .485, .6, 20, 1, true, -.75, 1.5), toon('#fff4dc', { side: THREE.DoubleSide }), { ink: false, pos: [0, .42, .01], parent: body });
    mesh(box(.3, .15, .03), w, { pos: [0, .34, .48], parent: body });
  } else if (jenis === 'kemeja') {
    for (const y of [.22, .42, .62]) btn(0, y, y > .5 ? .44 : .465);
    mesh(box(.17, .15, .03), w, { pos: [.2, .6, .43], rot: [-.12, .4, 0], parent: body });
  }
}
function kepalaAtas(head, c) {
  const r = c.warnaRambut || '#231733', H = c.rambut || 'pendek', cap = (rad, th, col, tilt = -.38, k = 1) => mesh(new THREE.SphereGeometry(rad, 32, 18, 0, Math.PI * 2, 0, th), toon(col, { side: THREE.DoubleSide }), { rot: [tilt, 0, 0], scale: [1.06, k, 1.02], parent: head });
  if (H === 'jilbab') {
    const col = c.warnaJilbab || '#e8558c';
    // cangkang dari tepi elips wajah melingkar ke belakang kepala
    const nA = 56, nR = 22, P = [], I = [], back = new THREE.Vector3(0, 0, -1);
    for (let r = 0; r <= nR; r++) for (let a = 0; a <= nA; a++) {
      const t = a / nA * Math.PI * 2, ex = Math.cos(t) * .74, ey = Math.sin(t) * .66 - .07, e = new THREE.Vector3(ex, ey, Math.sqrt(1 - ex * ex - ey * ey));
      const th = e.angleTo(back), k = r / nR, v = e.multiplyScalar(Math.sin((1 - k) * th)).addScaledVector(back, Math.sin(k * th)).divideScalar(Math.sin(th)).normalize(), R = .93 + .07 * Math.min(1, Math.sqrt(k * 9));
      P.push(v.x * R, v.y * R, v.z * R); if (r < nR && a < nA) { const q = r * (nA + 1) + a; I.push(q, q + nA + 1, q + 1, q + 1, q + nA + 1, q + nA + 2); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
    { const n = g.attributes.normal, p = g.attributes.position; if (n.getX(300) * p.getX(300) + n.getY(300) * p.getY(300) + n.getZ(300) * p.getZ(300) < 0) { for (let i = 0; i < I.length; i += 3) [I[i], I[i + 1]] = [I[i + 1], I[i]]; g.setIndex(I); g.computeVertexNormals(); } }
    mesh(g, toon(col, { side: THREE.DoubleSide }), { scale: [1.06, 1, 1.01], parent: head });
    mesh(cyl(.42, .7, .55, 24), col, { pos: [0, -.98, .02], parent: head });
    return;
  }
  if (H !== 'botak') {
    cap(.945, 1.3, r);
    if (c.topi) { /* rambut depan tertutup topi */ } else if (H === 'pendek') { mesh(ball(.42, 20), r, { pos: [-.3, .74, .42], scale: [1.5, .62, .8], rot: [.3, 0, .18], parent: head }); mesh(ball(.36, 20), r, { pos: [.38, .74, .4], scale: [1.35, .6, .8], rot: [.3, 0, -.32], parent: head }); mesh(ball(.13, 12), r, { pos: [.02, 1.02, .28], scale: [1.4, .8, 1], rot: [0, 0, .5], parent: head }); }
    if (H === 'sanggul') { mesh(ball(.34), r, { pos: [0, 1.08, -.1], scale: [1, .85, 1], parent: head }); for (const s of [-1, 1]) mesh(ball(.4, 20), r, { pos: [s * .42, .68, .44], scale: [1.2, .5, .7], rot: [.2, 0, -s * .55], parent: head }); }
    if (H === 'panjang') { for (const s of [-1, 1]) { mesh(ball(.4, 20), r, { pos: [s * .42, .66, .46], scale: [1.2, .5, .7], rot: [.2, 0, -s * .55], parent: head }); mesh(ball(.3, 18), r, { pos: [s * .86, -.4, -.12], scale: [.6, 2.1, .9], parent: head }); } }
    if (H === 'keriting' && !c.topi) for (let i = 0; i < 15; i++) { const a = i * 2.4, q = .25 + .6 * (i / 15); mesh(ball(.27, 12), r, { pos: [Math.cos(a) * q * .95, .98 - q * .45, Math.sin(a) * q * .8 + .02], parent: head }); }
  }
  const T = c.topi, w = c.warnaTopi;
  if (T === 'songkok') { mesh(cyl(.8, .86, .5, 32), w || '#17131f', { pos: [0, .82, -.04], rot: [-.1, 0, 0], scale: [1.05, 1, 1], parent: head }); mesh(box(.1, .15, .03), '#f4b92c', { pos: [.42, .86, .73], rot: [-.1, .5, 0], parent: head }); }
  if (T === 'peci') { mesh(cyl(.72, .84, .42, 32), w || '#fff6e4', { pos: [0, .84, -.04], rot: [-.1, 0, 0], scale: [1.05, 1, 1], parent: head }); mesh(cyl(.85, .86, .08, 32), '#d9a766', { pos: [0, .7, -.02], rot: [-.1, 0, 0], scale: [1.05, 1, 1], parent: head }); }
  if (T === 'topi') { mesh(new THREE.SphereGeometry(.93, 28, 12, 0, 7, 0, 1.25), w || '#e02b2b', { pos: [0, .12, 0], rot: [-.15, 0, 0], scale: [1.06, 1, 1.02], parent: head }); mesh(cyl(.6, .6, .07, 28), w || '#e02b2b', { pos: [0, .5, .72], rot: [.2, 0, 0], scale: [1.1, 1, .8], parent: head }); }
  if (T === 'caping') mesh(new THREE.ConeGeometry(1.35, .72, 36), w || '#e8c877', { pos: [0, .92, 0], parent: head });
  if (T === 'helm') { mesh(new THREE.SphereGeometry(1.0, 28, 14, 0, 7, 0, 1.45), w || '#f4b92c', { pos: [0, .08, -.03], rot: [-.2, 0, 0], scale: [1.05, 1, 1], parent: head }); }
}
export const POSE = { // posisi tangan [kiri, kanan] relatif pangkal lengan; t = waktu
  diam: t => [[-.16, -.78, .06], [.16, -.78, .06]],
  tunjuk: t => [[-.16, -.78, .06], [.66, -.05 + .05 * Math.sin(t * 5), .4]],
  sapa: t => [[-.16, -.78, .06], [.5 + .1 * Math.sin(t * 9), .5, .3]],
  angkat: t => [[-.58, .42 + .06 * Math.sin(t * 9), .25], [.58, .42 + .06 * Math.cos(t * 9), .25]],
  pikir: t => [[-.16, -.78, .06], [-.12, .06, .66]],
  pinggang: t => [[-.22, -.5, .16], [.22, -.5, .16]],
  pegang: t => [[-.16, -.78, .06], [.44, -.2, .52]],
  sodor: t => [[-.3, -.2, .62], [.3, -.2, .62]],
  bahu: t => [[-.55, -.18, .4], [.55, -.18, .4]],
  lipat: t => [[.3, -.3, .52], [-.3, -.4, .5]],
};
export function buatBenda(nama) {
  const g = new THREE.Group();
  if (nama === 'kopi' || nama === 'gelas') {
    mesh(cyl(.17, .13, .36, 20), nama === 'kopi' ? '#6b3a1e' : '#cfe4f2', { pos: [0, .12, 0], parent: g }); mesh(new THREE.TorusGeometry(.1, .028, 8, 18), '#cfe4f2', { pos: [.2, .13, 0], parent: g });
    mesh(cyl(.155, .155, .02, 20), nama === 'kopi' ? '#a8683a' : '#eef8ff', { pos: [0, .31, 0], ink: false, parent: g });
  } else if (nama === 'sendok') { mesh(cyl(.028, .028, .6, 10), '#cdd6e6', { pos: [0, .25, 0], parent: g }); mesh(ball(.12, 16), '#e6ecf6', { pos: [0, .63, 0], scale: [1, 1.35, .35], parent: g }); }
  else if (nama === 'uang') for (let i = 0; i < 3; i++) mesh(box(.5, .24, .015), ['#59b06f', '#e8879a', '#59b06f'][i], { pos: [0, .14 + i * .03, i * .04], rot: [0, 0, (i - 1) * .3], parent: g });
  else if (nama === 'hp') { mesh(box(.22, .4, .04), INK, { pos: [0, .2, 0], parent: g }); }
  else if (nama === 'kunci') { mesh(new THREE.TorusGeometry(.1, .03, 8, 18), '#f4b92c', { pos: [0, .1, 0], parent: g }); mesh(box(.06, .34, .03), '#dfe6f2', { pos: [0, .36, 0], parent: g }); }
  else if (nama === 'kertas') mesh(box(.42, .56, .02), '#fffdf2', { pos: [0, .28, 0], parent: g });
  return g;
}
export class Tokoh {
  constructor(c, seed = 1) {
    this.c = c; this.seed = seed; const kulit = c.kulit || '#f6c98f', baju = c.warna || '#1e6fd8', celana = c.celana || '#231733';
    const R = this.root = new THREE.Group(), T = this.torso = new THREE.Group(); R.add(T);
    const body = this.body = mesh(bodyGeo, c.baju === 'dasi' ? '#f6f6ff' : baju, { pos: [0, .8, 0], parent: T });
    const lenganBaju = c.baju === 'dasi' ? '#f6f6ff' : baju;
    pakaian(body, c);
    const head = this.head = new THREE.Group(); head.position.y = KY; T.add(head);
    this.bola = mesh(ball(.92, 40), kulit, { scale: [1.06, 1, 1], parent: head });
    if (c.rambut !== 'jilbab') for (const s of [-1, 1]) mesh(ball(.17, 16), kulit, { pos: [s * .97, -.08, -.02], scale: [.6, 1, .8], parent: head });
    this.tex = canvasTex(512, 384, () => { });
    const face = new THREE.Mesh(new THREE.SphereGeometry(.932, 36, 24, Math.PI / 2 - 1, 2, .92, 1.45), new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, depthWrite: false }));
    face.scale.set(1.06, 1, 1); head.add(face);
    kepalaAtas(head, c);
    this.arms = [-1, 1].map(s => ({ s, a: new THREE.Vector3(s * .36, 1.62, .02), u: mesh(lengan, celana, { parent: T }), l: mesh(lengan, celana, { parent: T }), e: mesh(ball(.063, 10), celana, { ink: false, parent: T }), sl: mesh(sleeve, lenganBaju, { parent: T }), h: mesh(ball(.105, 14), kulit, { parent: T }) }));
    this.legs = [-1, 1].map(s => ({ s, u: mesh(cyl(.075, .075, 1, 10), celana, { parent: R }), l: mesh(cyl(.075, .075, 1, 10), celana, { parent: R }), f: mesh(ball(.15, 16), c.sepatu || '#2c1d3d', { scale: [.95, .75, 1.35], parent: R }) }));
    this.benda = {};
  }
  update(o, t, lt, bicara) {
    // o = data aktor pada adegan; lt = waktu lokal adegan; bicara = 0..1 bukaan mulut
    const s = this.seed, jalan = o.jalan && lt < (o.jalan.lama || 1.2), bob = Math.sin(t * 2.6 + s * 2) * .018, duduk = !!o.duduk;
    let x = o.x || 0; if (o.jalan) x = lerp(o.jalan.dari, x, smooth(lt / (o.jalan.lama || 1.2)));
    const lompat = o.lompat ? Math.abs(Math.sin(lt * 7)) * .22 : 0;
    const step = jalan ? t * 13 : 0;
    this.root.position.set(x, 0, o.z || 0); this.root.rotation.y = jalan ? Math.sign((o.x || 0) - o.jalan.dari) * .8 : (o.hadap || 0); this.root.scale.setScalar(o.skala || 1);
    const drop = duduk ? .38 : 0;
    this.torso.position.y = lompat - drop + (jalan ? Math.abs(Math.sin(step)) * .07 : 0);
    const gem = (o.wajah === 'panik' || o.gemetar) ? Math.sin(t * 60) * .012 : 0; this.torso.position.x = gem;
    this.body.scale.set(1 - bob * .6, 1 + bob, 1 - bob * .6);
    this.head.position.y = KY + bob * 1.5 + bicara * .025;
    this.head.rotation.set(o.wajah === 'tidur' ? .2 + Math.sin(t * 2.2) * .05 : -bicara * .05, (o.toleh || 0) + Math.sin(t * 1.1 + s) * .04, (o.miring || 0) + (o.wajah === 'tidur' ? .2 : 0) + Math.sin(t * 1.7 + s * 3) * .025 + (o.geleng ? Math.sin(t * 12) * .08 : 0));
    this.head.scale.set(1 - bicara * .012, 1 + bicara * .02, 1);
    const ganti = o.wajahLalu && lt > o.wajahLalu[1];
    gambarWajah(this.tex.userData.g, 512, 384, this.c, ganti ? o.wajahLalu[0] : (o.wajah || 'netral'), bicara, t, s); this.tex.needsUpdate = true;
    const P = (POSE[o.pose] || POSE.diam)(t), D = POSE.diam(t), k = o.poseLangsung ? 1 : smooth(lt / .28);
    this.arms.forEach((A, i) => {
      const h = new THREE.Vector3(...D[i]).lerp(new THREE.Vector3(...P[i]), k); if (jalan) h.set(D[i][0], D[i][1] + .08, Math.sin(step + i * Math.PI) * .4);
      h.add(A.a); if (bicara && o.pose && o.pose !== 'diam') h.y += bicara * .05;
      const mid = A.a.clone().add(h).multiplyScalar(.5), len = h.distanceTo(A.a), bend = Math.sqrt(Math.max(0, .45 ** 2 - (len / 2) ** 2)); mid.x += A.s * bend * .8; mid.y -= bend * .6;
      antara(A.u, A.a, mid); antara(A.l, mid, h); A.e.position.copy(mid); A.h.position.copy(h);
      vb.copy(mid).sub(A.a).normalize().multiplyScalar(.3).add(A.a); antara(A.sl, vb.clone(), A.a, false);
    });
    this.legs.forEach((L, i) => {
      const sw = jalan ? Math.sin(step + i * Math.PI) : 0;
      const hip = new THREE.Vector3(L.s * .17, .92 - drop + lompat, 0), foot = new THREE.Vector3(L.s * .19, .13 + lompat + Math.max(0, sw) * .15, duduk ? .55 : sw * .32), knee = duduk ? new THREE.Vector3(L.s * .2, .56, .55) : hip.clone().add(foot).multiplyScalar(.5);
      antara(L.u, hip, knee); antara(L.l, knee, foot); L.f.position.set(foot.x, foot.y - .02, foot.z + .06);
    });
    for (const n in this.benda) this.benda[n].visible = false;
    if (o.pegang) { const b = this.benda[o.pegang] ||= buatBenda(o.pegang); if (!b.parent) this.torso.add(b); b.visible = true; b.position.copy(this.arms[1].h.position).add(new THREE.Vector3(.02, -.02, .12)); b.scale.setScalar(1.25); }
    if (duduk && !this.kursi) { const k = this.kursi = new THREE.Group(); mesh(cyl(.42, .42, .1, 20), '#d8452f', { pos: [0, .43, -.05], parent: k }); for (const a of [-1, 1]) for (const b of [-1, 1]) mesh(cyl(.04, .04, .4, 8), '#8d2a1d', { pos: [a * .26, .2, b * .22 - .05], parent: k }); this.root.add(k); }
    if (this.kursi) this.kursi.visible = duduk;
  }
}
export function figuran(i) {
  const r = rng(i * 77 + 5), pick = a => a[Math.floor(r() * a.length)], p = r() < .45;
  return { gender: p ? 'p' : 'l', kulit: pick(['#f6c98f', '#eab078', '#d9945c', '#f9d9ac']), warna: pick(['#e02b2b', '#f4b92c', '#8bc53f', '#1e9bb8', '#9b4fc0', '#f07f2a', '#d6478a', '#2f6fd0']), baju: pick(['kemeja', 'polos']), rambut: p ? pick(['sanggul', 'jilbab', 'panjang']) : pick(['pendek', 'keriting', 'pendek']), warnaJilbab: pick(['#e8558c', '#4aa3a2', '#8e6fc9', '#f0a04b']), topi: !p && r() < .4 ? pick(['topi', 'songkok', 'peci']) : undefined, pipi: 1 };
}
