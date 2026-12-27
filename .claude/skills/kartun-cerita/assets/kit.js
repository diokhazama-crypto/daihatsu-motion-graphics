// Bahan dasar: material toon, garis tepi, papan teks, bentuk.
import * as THREE from 'three';
export const INK = '#1d1330';
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const pop = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const rng = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

const ramp = new THREE.DataTexture(new Uint8Array([120, 150, 205, 240, 255, 255].flatMap(v => [v, v, v, 255])), 6, 1);
ramp.minFilter = ramp.magFilter = THREE.LinearFilter; ramp.needsUpdate = true;
const mats = new Map();
export function toon(color, extra) {
  if (extra) return new THREE.MeshToonMaterial({ color, gradientMap: ramp, ...extra });
  if (!mats.has(color)) mats.set(color, new THREE.MeshToonMaterial({ color, gradientMap: ramp }));
  return mats.get(color);
}
// Garis tepi: salinan mesh yang digembungkan searah normal, hanya sisi belakang yang digambar.
// Tebalnya dihitung di ruang layar supaya sama untuk close-up maupun wide.
export const inkMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, uniforms: { w: { value: 0.0031 }, c: { value: new THREE.Color(INK) } },
  vertexShader: `attribute vec3 sn; uniform float w; void main(){
    vec4 p = projectionMatrix*modelViewMatrix*vec4(position,1.);
    vec3 n = normalize(mat3(modelViewMatrix)*sn);
    float d = min(p.w, 16.);
    vec4 q = projectionMatrix*vec4((modelViewMatrix*vec4(position,1.)).xyz + n*w*d,1.);
    gl_Position = q; }`,
  fragmentShader: `uniform vec3 c; void main(){ gl_FragColor = vec4(c,1.);
#include <colorspace_fragment>
}`,
});
function smoothNormals(g) {
  if (g.attributes.sn) return;
  const p = g.attributes.position, n = g.attributes.normal, m = new Map(), key = i => [p.getX(i), p.getY(i), p.getZ(i)].map(v => Math.round(v * 1e3)).join();
  for (let i = 0; i < p.count; i++) { const k = key(i), v = m.get(k) || new THREE.Vector3(); v.x += n.getX(i); v.y += n.getY(i); v.z += n.getZ(i); m.set(k, v); }
  const a = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) m.get(key(i)).clone().normalize().toArray(a, i * 3);
  g.setAttribute('sn', new THREE.BufferAttribute(a, 3));
}
export function mesh(geo, mat, { ink = true, shadow = true, pos, rot, scale, parent } = {}) {
  const m = new THREE.Mesh(geo, typeof mat === 'string' ? toon(mat) : mat);
  m.castShadow = shadow; m.receiveShadow = true;
  if (ink) { smoothNormals(geo); m.add(new THREE.Mesh(geo, inkMat)); }
  if (pos) m.position.set(...pos); if (rot) m.rotation.set(...rot);
  if (scale) typeof scale === 'number' ? m.scale.setScalar(scale) : m.scale.set(...scale);
  if (parent) parent.add(m);
  return m;
}
const geos = new Map();
const cached = (k, f) => { if (!geos.has(k)) geos.set(k, f()); return geos.get(k); };
export const box = (w, h, d) => cached(`b${w},${h},${d}`, () => new THREE.BoxGeometry(w, h, d));
export const ball = (r = 1, s = 28) => cached(`s${r},${s}`, () => new THREE.SphereGeometry(r, s, Math.round(s * .7)));
export const cyl = (a, b, h, s = 20) => cached(`c${a},${b},${h},${s}`, () => new THREE.CylinderGeometry(a, b, h, s));

export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData = { g, w, h };
  return t;
}
export function fitText(g, text, x, y, maxW, size, weight = 900) {
  g.font = `${weight} ${size}px Pop`; const w = g.measureText(text).width;
  if (w > maxW) g.font = `${weight} ${size * maxW / w}px Pop`;
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, x, y + size * .04);
}
// Papan bertulisan. lines: [{t:'TEKS', s:ukuranRelatif, c:warna, bg:warnaPita}]
export function board(w, h, { bg = '#0c5a48', fg = '#fbf3dc', border = '#fbf3dc', lines }) {
  const R = 220, tex = canvasTex(Math.round(w * R), Math.round(h * R), (g, W, H) => {
    g.fillStyle = bg; g.fillRect(0, 0, W, H);
    const pad = Math.min(W, H) * .05;
    if (border) { g.strokeStyle = border; g.lineWidth = pad * .35; g.strokeRect(pad, pad, W - 2 * pad, H - 2 * pad); }
    const tot = lines.reduce((a, l) => a + (l.s || 1), 0), unit = (H - 4 * pad) / tot; let y = 2 * pad;
    for (const l of lines) {
      const lh = unit * (l.s || 1);
      if (l.bg) { g.fillStyle = l.bg; g.fillRect(pad * 1.5, y, W - 3 * pad, lh * .94); }
      g.fillStyle = l.c || fg; fitText(g, l.t, W / 2, y + lh * .47, W - 5 * pad, lh * .72); y += lh;
    }
  });
  const m = mesh(box(w, h, .1), INK);
  const f = new THREE.Mesh(new THREE.PlaneGeometry(w * .97, h * .97), new THREE.MeshBasicMaterial({ map: tex })); f.position.z = .056; m.add(f);
  return m;
}
