import * as THREE from "three";
import { kilap, mesh } from "../foundation/alat";

export const V = (x: number, y: number, z = 0) => new THREE.Vector3(x, y, z);
export const bola = new THREE.SphereGeometry(1, 28, 20); const kecil = new THREE.SphereGeometry(1, 14, 10);
export const permen = (c: string, r = 0.2, e = 0.24, o: THREE.MeshPhysicalMaterialParameters = {}) => kilap(c, r, { emissive: c, emissiveIntensity: e, ...o });
const hitam = kilap("#2B1640", 0.15), putih = new THREE.MeshBasicMaterial({ color: "#fff" }), pipi = new THREE.MeshBasicMaterial({ color: "#FF7FA8", transparent: true, opacity: 0.75 }), merah = kilap("#7A1D3A", 0.3), lidah = kilap("#FF7C93", 0.35);
const gSenyum = new THREE.TorusGeometry(0.2, 0.045, 8, 22, Math.PI), gAlis = new THREE.CapsuleGeometry(0.035, 0.2, 4, 8);
/** wajah permen kecil, lebar kira-kira 1. rasa(senyum lebar 0..1, kaget 0..1, kedip 0..1, alis -1 galak..1 cemas) */
export const buatMuka = (to: THREE.Object3D, p: [number, number, number], s: number) => {
  const g = new THREE.Group(); g.position.set(...p); g.scale.setScalar(s); to.add(g);
  const mata = [-1, 1].map((k) => { const m = new THREE.Group(); m.position.set(k * 0.3, 0.08, 0); g.add(m); mesh(kecil, hitam, [0, 0, 0], m, undefined, false).scale.set(0.115, 0.15, 0.06); mesh(kecil, putih, [-0.035, 0.055, 0.052], m, undefined, false).scale.setScalar(0.042); mesh(kecil, putih, [0.035, -0.045, 0.05], m, undefined, false).scale.setScalar(0.02); return m; });
  [-1, 1].forEach((k) => mesh(kecil, pipi, [k * 0.52, -0.12, -0.04], g, undefined, false).scale.set(0.12, 0.07, 0.03));
  const senyum = mesh(gSenyum, hitam, [0, -0.06, 0], g, [0, 0, Math.PI], false); const mulut = new THREE.Group(); mulut.position.set(0, -0.16, 0); g.add(mulut); mesh(kecil, merah, [0, 0, 0], mulut, undefined, false).scale.set(0.13, 0.13, 0.05); mesh(kecil, lidah, [0, -0.06, 0.03], mulut, undefined, false).scale.set(0.08, 0.045, 0.03);
  const alis = [-1, 1].map((k) => mesh(gAlis, hitam, [k * 0.31, 0.33, 0], g, [0, 0, Math.PI / 2], false));
  const rasa = (lebar: number, kaget: number, kedip = 1, al = 0) => { mata.forEach((m) => m.scale.set(1 + 0.15 * kaget, Math.max(0.08, kedip) * (1 + 0.22 * kaget), 1)); senyum.visible = kaget < 0.3; senyum.scale.set(0.75 + 0.35 * lebar, 0.55 + 0.6 * lebar, 1); mulut.visible = kaget >= 0.3; mulut.scale.set(0.7 + 0.4 * kaget, Math.max(0.1, kaget * 1.2), 1); alis.forEach((a, i) => { const k = i ? 1 : -1; a.visible = Math.abs(al) > 0.05; a.rotation.z = Math.PI / 2 - k * al * 0.45; a.position.y = 0.33 + 0.04 * Math.abs(al); }); };
  rasa(0.6, 0); return { g, rasa };
};
export type Muka = ReturnType<typeof buatMuka>;
export const kedip = (t: number, j: number) => { const p = 2.6 + (j % 7) * 0.31, x = Math.abs(((t + j * 1.37) % p) - p / 2); return Math.min(1, x / 0.09); };
export const bentukHati = (d = 0.25) => { const s = new THREE.Shape(); s.moveTo(0, -0.9); s.bezierCurveTo(-1.5, 0.1, -0.9, 1.15, 0, 0.45); s.bezierCurveTo(0.9, 1.15, 1.5, 0.1, 0, -0.9); return new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: 0.12, bevelThickness: 0.12, bevelSegments: 4, curveSegments: 20 }); };
