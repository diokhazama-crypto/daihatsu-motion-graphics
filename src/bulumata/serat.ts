import * as THREE from "three";
import { kanvasTex, kilap, kotak, mesh, putar } from "../foundation/alat";

const V = () => new THREE.Vector3();
/** Kumpulan helai (rambut, pita, benang lem) yang bentuknya ditulis ulang tiap gambar */
export class Serat {
  mesh: THREE.Mesh; private P: Float32Array; private N: Float32Array; private g = new THREE.BufferGeometry(); private T = V(); private X = V(); private Z = V(); private R = new THREE.Vector3(0.23, 0.31, 1).normalize();
  constructor(public n: number, public seg: number, private sisi: number, mat: THREE.Material, sc: THREE.Object3D, bayang = true) {
    const v = n * (seg + 1) * sisi; this.P = new Float32Array(v * 3); this.N = new Float32Array(v * 3); const ix: number[] = [];
    for (let i = 0; i < n; i++) for (let s = 0; s < seg; s++) for (let k = 0; k < sisi; k++) { const o = (i * (seg + 1) + s) * sisi, a = o + k, b = o + ((k + 1) % sisi), c = a + sisi, d = b + sisi; ix.push(a, c, b, b, c, d); }
    this.g.setAttribute("position", new THREE.BufferAttribute(this.P, 3)); this.g.setAttribute("normal", new THREE.BufferAttribute(this.N, 3)); this.g.setIndex(ix); this.mesh = mesh(this.g, mat, [0, 0, 0], sc, undefined, bayang); this.mesh.frustumCulled = false; (mat as THREE.Material).side = THREE.DoubleSide;
  }
  tulis(i: number, titik: (v: number) => THREE.Vector3, r: (v: number) => number) {
    const { seg, sisi, P, N, T, X, Z, R } = this; const p: THREE.Vector3[] = []; for (let s = 0; s <= seg; s++) p.push(titik(s / seg).clone());
    for (let s = 0; s <= seg; s++) { T.subVectors(p[Math.min(seg, s + 1)], p[Math.max(0, s - 1)]).normalize(); X.crossVectors(T, R).normalize(); Z.crossVectors(X, T); const q = r(s / seg); for (let k = 0; k < sisi; k++) { const a = (k / sisi) * Math.PI * 2, c = Math.cos(a), d = Math.sin(a), o = ((i * (seg + 1) + s) * sisi + k) * 3; for (let j = 0; j < 3; j++) { const n = X.getComponent(j) * c + Z.getComponent(j) * d; N[o + j] = n; P[o + j] = p[s].getComponent(j) + n * q; } } }
  }
  hilang(i: number) { const L = (this.seg + 1) * this.sisi * 3; this.P.fill(0, i * L, (i + 1) * L); }
  kirim() { this.g.attributes.position.needsUpdate = true; this.g.attributes.normal.needsUpdate = true; }
}
/** Pinset: ujung jepit di (0,0,0), badan ke arah +y sepanjang 1 */
export const buatPinset = (c = "#F08DB4") => {
  const g = new THREE.Group(), m = kilap(c, 0.22, { metalness: 0.25 }); m.side = THREE.DoubleSide;
  [-1, 1].forEach((k) => { const n = 40, P: number[] = [], ix: number[] = []; for (let i = 0; i <= n; i++) { const v = i / n, w = 0.007 + 0.05 * Math.pow(Math.sin(Math.min(1, v * 1.15) * Math.PI * 0.5), 1.3), x = k * (0.004 + 0.075 * Math.sin(Math.PI * Math.pow(v, 0.85))), t = 0.011; [[x - t, -w], [x + t, -w], [x + t, w], [x - t, w]].forEach(([a, b]) => P.push(a, v, b)); } for (let i = 0; i < n; i++) for (let j = 0; j < 4; j++) { const a = i * 4 + j, b = i * 4 + ((j + 1) % 4); ix.push(a, a + 4, b, b, a + 4, b + 4); } const q = new THREE.BufferGeometry(); q.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); q.setIndex(ix); const r = q.toNonIndexed(); r.computeVertexNormals(); mesh(r, m, [0, 0, 0], g); });
  mesh(kotak(0.05, 0.06, 0.105, 0.015), m, [0, 0.985, 0], g); return g;
};
/** Letakkan pinset dari titik ujung ke titik pegangan */
export const arahkan = (g: THREE.Object3D, ujung: THREE.Vector3, pegang: THREE.Vector3, tebal = 1) => { const d = pegang.clone().sub(ujung), L = d.length(); g.position.copy(ujung); g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); g.scale.set(L * tebal, L, L * tebal); };
export const bintang = (c = "#FFFFFF") => { const t = kanvasTex(256, 256, (g) => { g.translate(128, 128); const q = g.createRadialGradient(0, 0, 0, 0, 0, 120); q.addColorStop(0, c); q.addColorStop(1, c + "00"); g.fillStyle = q; g.globalAlpha = 0.35; g.fillRect(-128, -128, 256, 256); g.globalAlpha = 1; g.fillStyle = c; g.beginPath(); for (let i = 0; i < 4; i++) { const a = (i * Math.PI) / 2, n = a + Math.PI / 2; if (!i) g.moveTo(120, 0); g.quadraticCurveTo(14 * Math.cos(a + Math.PI / 4), 14 * Math.sin(a + Math.PI / 4), 120 * Math.cos(n), 120 * Math.sin(n)); } g.fill(); }); return new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthTest: false, depthWrite: false })); };
export { putar };
