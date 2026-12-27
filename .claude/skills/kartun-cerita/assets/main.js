import * as THREE from 'three';
import { INK, clamp, lerp, smooth, pop, rng, mesh, board, inkMat, fitText } from './kit.js';
import { Tokoh, figuran, buatBenda, muatModel } from './tokoh.js';
import { LATAR, mobil } from './latar.js';

const D = await (await fetch('/data/timeline.json')).json();
await Promise.all([document.fonts.load('900 40px Pop'), document.fonts.load('800 40px Pop')]);
await muatModel(D.tokoh);
const W = D.lebar, H = D.tinggi, S = W / 1080, FPS = D.fps, out = document.getElementById('out');
out.width = W; out.height = H; const g = out.getContext('2d', { willReadFrequently: false });
const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false);
R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFShadowMap;
const cam = new THREE.PerspectiveCamera(30, W / H, .1, 90), PX = Math.tan(Math.PI / 12);

const tokoh = {}, latar = {}, scenes = D.adegan.map(siapkan);
function siapkan(a, i) {
  const s = new THREE.Scene(), T = { ...(D.tempat?.[a.tempat] || {}) }, jenis = T.jenis || a.tempat || 'kampung', malam = a.waktu === 'malam';
  if (!LATAR[jenis]) throw new Error(`Adegan ${i + 1}: tempat "${jenis}" tidak dikenal`);
  return { a, i, s, T, jenis, malam };
}
function bangun(q) {
  if (q.siap) return; q.siap = true; const { a, s, T, jenis, malam, i } = q;
  const lk = a.tempat + jenis; latar[lk] ||= LATAR[jenis](T); s.add(latar[lk]);
  const sky = document.createElement('canvas'); sky.width = 4; sky.height = 256; const sg = sky.getContext('2d'), gr = sg.createLinearGradient(0, 0, 0, 256);
  (malam ? ['#141a4a', '#3b3f86', '#7a5d94'] : a.waktu === 'sore' ? ['#f2784b', '#fbb35c', '#ffe3a0'] : ['#2f8fe8', '#79c4f5', '#e4f4e6']).forEach((c, k) => gr.addColorStop(k / 2, c)); sg.fillStyle = gr; sg.fillRect(0, 0, 4, 256);
  s.background = new THREE.CanvasTexture(sky); s.background.colorSpace = THREE.SRGBColorSpace;
  s.add(new THREE.HemisphereLight(malam ? '#c3b4e6' : '#fff6e2', malam ? '#8a5a78' : '#e0a874', malam ? 1.45 : 1.75));
  const L = new THREE.DirectionalLight(malam ? '#ffd2a6' : a.waktu === 'sore' ? '#ffb06a' : '#fff0cf', malam ? 1.35 : 2.1); L.position.set(-5, 9, 8); L.castShadow = true; L.shadow.mapSize.set(1536, 1536); Object.assign(L.shadow.camera, { left: -8, right: 8, top: 9, bottom: -6, near: 1, far: 32 }); L.shadow.bias = -.0008; L.shadow.normalBias = .04; L.shadow.radius = 2; s.add(L);
  q.akt = (a.aktor || []).map((o, k) => { if (!D.tokoh[o.id]) throw new Error(`Adegan ${i + 1}: tokoh "${o.id}" belum ada di daftar tokoh`); const key = o.id; return { o, t: tokoh[key] ||= new Tokoh(D.tokoh[o.id], Object.keys(D.tokoh).indexOf(o.id) + 1) }; });
  q.fig = []; if (a.warga) { const n = a.warga.jumlah || 8, r = rng(i + 3); for (let k = 0; k < n; k++) {
    let x, z, h; if (a.warga.susun === 'antre') { x = -1.5 + k * .82; z = 1.2 - k * 1.25; h = -.12; x += (r() - .5) * .12; } else { const row = Math.floor(k / 4), c = k % 4; x = (c - 1.5) * 1.6 + (row % 2) * .8 + (r() - .5) * .3; z = -.9 - row * 1.15; h = -x * .1; }
    q.fig.push({ o: { x: x + (a.warga.x || 0), z: z + (a.warga.z || 0), hadap: h, wajah: a.warga.wajah || ['senang', 'senyum', 'netral'][k % 3], pose: a.warga.pose || 'diam', pegang: a.warga.pegang, lompat: a.warga.lompat, skala: .93 + r() * .12, poseLangsung: 1 }, t: tokoh['fig' + k] ||= new Tokoh(figuran(k), k + 20) }); } }
  if (a.papan) { const p = a.papan, w = p.lebar || 1.7, h = p.tinggi || 2.1, m = board(w, h, { bg: p.latar || '#fff1c9', fg: INK, border: '#d3202f', lines: p.baris.map(b => typeof b === 'string' ? { t: b } : { t: b.teks, s: b.besar, c: b.warna, bg: b.pita }) }); m.position.set(p.x ?? 1, (p.y ?? 1.15) + h / 2, p.z ?? .3); s.add(m); if (!p.gantung) mesh(new THREE.CylinderGeometry(.06, .06, 1.6, 10), '#8d5a36', { pos: [p.x ?? 1, .8, (p.z ?? .3) - .1], parent: s }); q.papan = m; }
  if (a.mobil) { const m = mobil(a.mobil.warna, a.mobil.jenis); m.position.set(a.mobil.x || 0, 0, a.mobil.z ?? -1.4); m.rotation.y = a.mobil.hadap ?? -.4; s.add(m); q.mobil = m; }
  if (a.benda) { const b = buatBenda(a.benda.nama); b.scale.setScalar(a.benda.skala || 3); b.position.set(a.benda.x || 0, a.benda.y ?? 1.6, a.benda.z ?? -1.3); s.add(b); q.benda = b; }
}
const LEBAR = { dekat: 2.5, sedang: 3.05, penuh: 4.2, berdua: 4.7, lebar: 6.0, ekstrem: 1.75 };
function kamera(q, lt) {
  const { a, i } = q, k = clamp(lt / q.a.durasi), shot = a.kamera || 'sedang', f = a.fokus ? q.akt.find(z => z.o.id === a.fokus) : null;
  const xs = f ? [f.o.x || 0] : q.akt.length ? q.akt.map(z => z.o.x || 0) : [0], cx = a.kameraX ?? xs.reduce((m, v) => m + v, 0) / xs.length, cz = f ? (f.o.z || 0) : q.akt.length ? Math.max(...q.akt.map(z => z.o.z || 0)) : 0;
  let w = LEBAR[shot] || a.kameraLebar || 3; if (a.kameraLebar) w = a.kameraLebar;
  w *= lerp(1.0, a.mundur ? 1.09 : .93, smooth(k)) * (1 + .07 * (1 - smooth(lt / .22)));
  const h = w * H / W, dist = h / 2 / PX, duduk = f?.o.duduk || (!f && q.akt[0]?.o.duduk) ? .3 : 0;
  // kepala ditaruh ±sepertiga atas; subtitle duduk di badan/kaki, bukan di wajah
  const cy = a.kameraY ?? ({ dekat: 2.0, ekstrem: 2.35, lebar: 2.9, penuh: 2.35, berdua: 2.5 }[shot] ?? 2.2) - duduk;
  const yaw = a.kameraPutar ?? (i % 2 ? .07 : -.07), g2 = D.goyang && a.guncang ? Math.exp(-lt * 6) * .08 * Math.sin(lt * 70) : 0;
  cam.position.set(cx + Math.sin(yaw) * dist + (k - .5) * .12, cy + .25 + g2 + (a.kameraTinggi ?? (a.warga && a.warga.susun !== 'antre' ? 6 : 0)), cz + Math.cos(yaw) * dist); cam.lookAt(cx, cy, cz); cam.rotateZ((a.kameraMiring ?? (i % 3 - 1) * .012)); cam.updateMatrixWorld();
}
const kep = new THREE.Vector3();
function layarKepala(z, dy = 1) { z.t.head.getWorldPosition(kep); kep.y += dy; kep.project(cam); return [(kep.x + 1) / 2 * W, (1 - kep.y) / 2 * H]; }

function teksTepi(t, x, y, size, col, lw = .24) { g.font = `900 ${size}px Pop`; g.lineJoin = 'round'; g.strokeStyle = INK; g.fillStyle = INK; g.lineWidth = size * lw; g.strokeText(t, x, y + size * .07); g.strokeText(t, x, y); g.fillStyle = col; g.fillText(t, x, y); }
function judul(j, lt, dur) {
  const o = clamp((dur - lt) / .15), L = [].concat(j.teks), y0 = (j.y ?? .1) * H; g.save(); g.globalAlpha = o; g.translate(W / 2, y0); g.rotate((j.miring ?? -3) * Math.PI / 180); let y = 0;
  L.forEach((t, k) => { const p = pop((lt - .06 - k * .12) / .28); let s = (k === 0 && L.length > 1 ? 122 : 104) * S * (j.besar || 1); g.font = `900 ${s}px Pop`; s *= Math.min(1, W * .88 / g.measureText(t).width); if (lt > .06 + k * .12) { g.save(); g.translate(0, y + s / 2); g.scale(p, p); g.textAlign = 'center'; g.textBaseline = 'middle'; teksTepi(t, 0, 0, s, k === 0 && L.length > 1 ? '#fff' : '#ffd91f'); g.restore(); } y += s * 1.16; }); g.restore();
}
function subtitle(a, lt) {
  const c = a.sub?.find(c => lt >= c.dari && lt < c.sampai); if (!c) return;
  const size = 68 * S, sp = size * .27, maxW = W * .8; g.font = `900 ${size}px Pop`; g.textBaseline = 'middle'; g.textAlign = 'left';
  const kata = c.kata.map(k => ({ ...k, w: g.measureText(k.t).width })), tot = kata.reduce((m, k) => m + k.w + sp, -sp), lines = [];
  if (tot <= maxW) lines.push([kata, tot]); else { // dua baris, titik potong yang paling seimbang
    const lebar = z => z.reduce((m, k) => m + k.w + sp, -sp); let b = 1, best = 1e9; for (let i = 1; i < kata.length; i++) { const m = Math.max(lebar(kata.slice(0, i)), lebar(kata.slice(i))); if (m < best) { best = m; b = i; } } for (const z of [kata.slice(0, b), kata.slice(b)]) if (z.length) lines.push([z, lebar(z)]); }
  const p = .86 + .14 * pop((lt - c.dari) / .16), y0 = (a.subY ?? .705) * H; g.save(); g.translate(W / 2, y0); g.scale(p, p);
  // dua lintasan: tepi dulu, isi belakangan, supaya tepi kata tidak menimpa huruf sebelah
  for (const pass of [0, 1]) lines.forEach(([L, lw], r) => { let x = -lw / 2; const y = (r - (lines.length - 1) / 2) * size * 1.22; for (const k of L) { if (!pass) { g.lineJoin = 'round'; g.strokeStyle = INK; g.lineWidth = size * .3; g.strokeText(k.t, x, y); g.strokeText(k.t, x, y + size * .07); } else { g.fillStyle = k.h ? '#ffd91f' : '#fff'; g.fillText(k.t, x, y); } x += k.w + sp; } }); g.restore();
}
function sinar(lt, col = '255,250,215') { g.save(); g.translate(W / 2, H * .42); g.rotate(lt * .12); const n = 26, r = H; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, w = .055 + .03 * Math.sin(i * 5); const gr = g.createRadialGradient(0, 0, W * .42, 0, 0, W * 1.0); gr.addColorStop(0, `rgba(${col},0)`); gr.addColorStop(1, `rgba(${col},.5)`); g.fillStyle = gr; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a - w) * r, Math.sin(a - w) * r); g.lineTo(Math.cos(a + w) * r, Math.sin(a + w) * r); g.fill(); } g.restore(); }
function uang(lt, seed) { const r = rng(seed + 11); for (let i = 0; i < 16; i++) { const x = r() * W, sp = .22 + r() * .2, ph = r(), y = ((ph + lt * sp) % 1.25 - .12) * H, k = Math.cos(lt * (2 + r() * 3) + i), col = r() < .7 ? ['#5fb576', '#2f7d4c'] : ['#ee91a4', '#b04a66'], s = (.75 + r() * .5) * S; if (Math.abs(x / W - .5) < .24 && y > H * .2 && y < H * .72) continue; g.save(); g.translate(x + Math.sin(lt * 2 + i) * 22 * S, y); g.rotate(Math.sin(lt * 1.6 + i * 2) * .7); g.scale(s, s * (Math.abs(k) * .8 + .2)); g.lineWidth = 6; g.strokeStyle = INK; g.fillStyle = col[0]; g.beginPath(); g.roundRect(-72, -34, 144, 68, 5); g.fill(); g.stroke(); g.fillStyle = col[1]; g.beginPath(); g.arc(-32, 0, 17, 0, 7); g.fill(); g.font = '900 30px Pop'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('Rp', 30, 2); g.restore(); } }
function kilau(lt, seed) { const r = rng(seed + 2); for (let i = 0; i < 9; i++) { const x = r() * W, y = (.1 + r() * .5) * H, p = Math.max(0, Math.sin(lt * 5 + r() * 7)), s = (20 + r() * 26) * p * S; if (s < 2) continue; g.save(); g.translate(x, y); g.fillStyle = r() < .5 ? '#fff' : '#ffd91f'; g.strokeStyle = INK; g.lineWidth = 4 * S; g.beginPath(); for (let k = 0; k < 8; k++) { const q = k % 2 ? s * .3 : s, a = k * Math.PI / 4; g[k ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q); } g.closePath(); g.stroke(); g.fill(); g.restore(); } }
function hp(o, lt) {
  const w = W * .66, h = H * .56, p = pop(lt / .3), x = W / 2, y = H * .39 + (1 - p) * H * .5; g.save(); g.translate(x, y); g.rotate(-.025); g.lineJoin = 'round'; g.fillStyle = INK; g.beginPath(); g.roundRect(-w / 2 - 18 * S, -h / 2 - 18 * S, w + 36 * S, h + 36 * S, 46 * S); g.fill(); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 32 * S); g.clip(); g.fillStyle = '#f3e9dc'; g.fillRect(-w / 2, -h / 2, w, h); g.fillStyle = '#0c5a48'; g.fillRect(-w / 2, -h / 2, w, 130 * S); g.fillStyle = '#ffce1f'; g.beginPath(); g.arc(-w / 2 + 72 * S, -h / 2 + 66 * S, 42 * S, 0, 7); g.fill(); g.fillStyle = INK; g.font = `900 ${30 * S}px Pop`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText((o.grup || 'RT')[0], -w / 2 + 72 * S, -h / 2 + 68 * S); g.fillStyle = '#fff'; g.textAlign = 'left'; g.font = `900 ${40 * S}px Pop`; g.fillText(o.grup || 'Grup Warga', -w / 2 + 132 * S, -h / 2 + 68 * S);
  let yy = -h / 2 + 165 * S; (o.pesan || []).forEach((m, i) => { const at = .35 + i * (o.jeda || .9); const obj = typeof m === 'string' ? { teks: m } : m; if (lt < at) return; const q = pop((lt - at) / .22), bw = w * .88, words = obj.teks.split(' '); g.font = `800 ${50 * S}px Pop`; const L = ['']; for (const k of words) { const c = L.at(-1) + (L.at(-1) ? ' ' : '') + k; if (g.measureText(c).width > bw - 60 * S) L.push(k); else L[L.length - 1] = c; } const bh = (L.length * 64 + (obj.dari ? 84 : 44)) * S, bx = obj.aku ? w / 2 - bw - 24 * S : -w / 2 + 24 * S; g.save(); g.translate(bx + bw / 2, yy + bh / 2); g.scale(q, q); g.translate(-bw / 2, -bh / 2); g.fillStyle = obj.aku ? '#cdf5bd' : '#fff'; g.beginPath(); g.roundRect(0, 0, bw, bh, 22 * S); g.fill(); let ty = 54 * S; if (obj.dari) { g.fillStyle = '#d6478a'; g.font = `900 ${30 * S}px Pop`; g.fillText(obj.dari, 30 * S, 36 * S); ty = 92 * S; g.font = `800 ${50 * S}px Pop`; } g.fillStyle = INK; L.forEach((l, k) => g.fillText(l, 30 * S, ty + k * 64 * S)); g.restore(); yy += bh + 22 * S; }); g.restore();
}
function efek(q, lt) {
  const { a, i } = q; for (const e of a.efek || []) {
    const [n, id] = e.split(':'), z = q.akt.find(k => k.o.id === id) || q.akt.find(k => k.o.id === a.fokus) || q.akt[0];
    if (n === 'sinar') sinar(lt); else if (n === 'uang') uang(lt, i); else if (n === 'kilau') kilau(lt, i);
    else if (n === 'redup') { g.fillStyle = 'rgba(20,10,50,.38)'; g.fillRect(0, 0, W, H); }
    else if (z) { const [x, y] = layarKepala(z), [, y2] = layarKepala(z, -1), r = Math.abs(y2 - y) / 2;
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.save();
      if (n === 'keringat') { const d = (lt * .9) % 1; g.translate(x + r * .92, y + r * (.55 + d * .5)); g.globalAlpha = 1 - d ** 3; g.scale(r / 100, r / 100); g.fillStyle = '#4cc3f5'; g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.moveTo(0, -34); g.bezierCurveTo(26, 4, 22, 28, 0, 28); g.bezierCurveTo(-22, 28, -26, 4, 0, -34); g.stroke(); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(-7, 10, 4, 8, .3, 0, 7); g.fill(); }
      else if (n === 'tanya' || n === 'seru') [[1.02, -.02, .62, .05], [-1.05, .16, .42, .25], [.5, -.32, .4, .45]].slice(0, n === 'seru' ? 1 : 3).forEach(([dx, dy, s, at]) => { if (lt < at) return; const p = pop((lt - at) / .22); g.save(); g.translate(clamp(x + dx * r, W * .09, W * (n === 'seru' ? .84 : .9)), Math.max(H * .07, y + dy * r) + Math.sin(lt * 5 + dx) * r * .04); g.rotate(dx * .2); g.scale(p, p); teksTepi(n === 'seru' ? '?!' : '?', 0, 0, s * r, '#ffd91f'); g.restore(); });
      else if (n === 'zzz') for (let k = 0; k < 3; k++) { const d = (lt * .45 + k / 3) % 1; g.save(); g.globalAlpha = Math.sin(d * Math.PI); g.translate(x + r * (.6 + d * .5), y + r * (.35 - d * .75)); teksTepi('Z', 0, 0, r * (.25 + d * .35), '#fff'); g.restore(); }
      else if (n === 'marah') { const p = 1 + .12 * Math.sin(lt * 14); g.translate(x + r * .72, y + r * .35); g.scale(p * r / 100, p * r / 100); for (const [c, lw] of [[INK, 24], ['#ff3b30', 12]]) { g.strokeStyle = c; g.lineWidth = lw; g.lineCap = 'round'; for (let k = 0; k < 4; k++) { g.save(); g.rotate(k * Math.PI / 2); g.beginPath(); g.moveTo(8, 30); g.quadraticCurveTo(9, 9, 30, 8); g.stroke(); g.restore(); } } }
      g.restore(); }
  }
}
const vig = (() => { const c = document.createElement('canvas'); c.width = 270; c.height = 480; const x = c.getContext('2d'), r = x.createRadialGradient(135, 220, 130, 135, 240, 300); r.addColorStop(0, 'rgba(60,20,60,0)'); r.addColorStop(1, 'rgba(60,20,60,.3)'); x.fillStyle = r; x.fillRect(0, 0, 270, 480); return c; })();
export function frame(n) {
  const t = n / FPS; let q = scenes.findLast(z => t >= z.a.mulai - 1e-6) || scenes[0]; bangun(q); const lt = Math.max(0, t - q.a.mulai), a = q.a;
  q.s.add(latar[a.tempat + q.jenis]);
  const mulut = D.mulut[n] || 0;
  // tokoh dipakai ulang antar adegan: pindahkan ke scene aktif
  for (const z of [...q.akt, ...q.fig]) { q.s.add(z.t.root); z.t.update(z.o, t, lt, a.oleh === z.o.id || (a.oleh === 'warga' && q.fig.includes(z)) ? mulut : 0); }
  if (q.papan) { q.papan.scale.setScalar(pop(lt / .35)); } if (q.benda) q.benda.rotation.y = Math.sin(lt * 1.5) * .4;
  if (q.mobil && a.mobil.dari !== undefined) q.mobil.position.x = lerp(a.mobil.dari, a.mobil.x || 0, smooth(lt / (a.mobil.lama || 1.2)));
  kamera(q, lt); R.render(q.s, cam); g.drawImage(R.domElement, 0, 0, W, H);
  efek(q, lt); g.drawImage(vig, 0, 0, W, H); if (a.hp) hp(a.hp, lt); if (a.judul) judul(Array.isArray(a.judul) || typeof a.judul === 'string' ? { teks: a.judul } : a.judul, lt, a.durasi); subtitle(a, lt);
  if (D.tandaAir) { g.textAlign = 'center'; g.textBaseline = 'middle'; g.globalAlpha = .75; g.font = `800 ${30 * S}px Pop`; g.strokeStyle = INK; g.lineWidth = 6 * S; g.strokeText(D.tandaAir, W / 2, H * .955); g.fillStyle = '#fff'; g.fillText(D.tandaAir, W / 2, H * .955); g.globalAlpha = 1; }
}
window.jpg = async (n, q = .94) => { frame(n); const b = await new Promise(r => out.toBlob(r, 'image/jpeg', q)); return await fetch('/frame/' + n, { method: 'POST', body: b }).then(r => r.ok); };
window.siap = true;
