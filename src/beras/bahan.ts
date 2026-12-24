import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { halus, kilap, lerp, mesh } from "../foundation/alat";

export const bola = new THREE.SphereGeometry(1, 32, 22);
const basic = (c: string, o = 1) => new THREE.MeshBasicMaterial({ color: c, transparent: o < 1, opacity: o });
/** butir beras: panjang 2 (y), satu ujung agak miring seperti beras asli */
export const geoBeras = (w = 14, h = 10, r = 0.4) => { const g = new THREE.SphereGeometry(1, w, h), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), x = p.getX(i), z = p.getZ(i); const k = r * (1 - 0.1 * y) * Math.pow(Math.max(0.03, 1 - y * y), -0.12); p.setXYZ(i, x * k + 0.05 * (1 - y * y) - (y > 0.62 ? (y - 0.62) * 0.28 * (x > 0 ? x : 0) : 0), y, z * k * 0.92); } g.computeVertexNormals(); return g; };
export const matBeras = (e = 0.16) => new THREE.MeshPhysicalMaterial({ color: "#FBF3E0", roughness: 0.3, clearcoat: 0.7, clearcoatRoughness: 0.2, emissive: "#F8E9C8", emissiveIntensity: e });
export type Rasa = { alis?: number; senyum?: number; buka?: number; mata?: number; kedip?: number };
/** wajah kecil lucu; skala 1 = kira-kira selebar 1 satuan. alis: -1 galak, 1 cemas */
const gSenyum = new THREE.TorusGeometry(0.1, 0.022, 10, 28, Math.PI), gAlis = new THREE.CapsuleGeometry(0.018, 0.13, 6, 10), hitam = kilap("#2B1640", 0.15), putih = basic("#ffffff"), pipi = basic("#FF7FA8", 0.75), lidah = basic("#F2607F"), dalam = basic("#5A1730");
export const wajahLucu = (to: THREE.Object3D, p: [number, number, number], s = 1, alis = false) => {
  const g = new THREE.Group(); g.position.set(...p); g.scale.setScalar(s); to.add(g);
  const mt = [-1, 1].map((k) => { const m = new THREE.Group(); m.position.set(k * 0.22, 0.05, 0); g.add(m); mesh(bola, hitam, [0, 0, 0], m, undefined, false).scale.set(0.072, 0.095, 0.035); mesh(bola, putih, [-0.02, 0.034, 0.032], m, undefined, false).scale.setScalar(0.024); mesh(bola, putih, [0.022, -0.03, 0.032], m, undefined, false).scale.setScalar(0.011); return m; });
  [-1, 1].forEach((k) => mesh(bola, pipi, [k * 0.35, -0.08, -0.02], g, undefined, false).scale.set(0.07, 0.04, 0.015));
  const al = alis ? [-1, 1].map((k) => mesh(gAlis, hitam, [k * 0.22, 0.21, 0], g, [0, 0, Math.PI / 2], false)) : [];
  const sn = mesh(gSenyum, hitam, [0, -0.07, 0], g, [0, 0, Math.PI], false); const mu = new THREE.Group(); mu.position.set(0, -0.12, 0); g.add(mu); mesh(bola, dalam, [0, 0, 0], mu, undefined, false).scale.set(0.085, 0.085, 0.02); mesh(bola, lidah, [0, -0.04, 0.014], mu, undefined, false).scale.set(0.05, 0.034, 0.012);
  return (r: Rasa) => { const { alis: a = 0, senyum = 1, buka = 0, mata = 1, kedip = 1 } = r; mt.forEach((m) => m.scale.set(mata, Math.max(0.08, mata * kedip), 1)); al.forEach((m, i) => { const k = i ? 1 : -1; m.rotation.z = Math.PI / 2 - k * a * 0.45; m.position.y = 0.2 + (a > 0 ? 0.03 : -0.015); }); sn.visible = buka < 0.12; sn.scale.set(1, senyum, 1); sn.position.y = senyum < 0 ? -0.15 : -0.07; mu.visible = buka >= 0.12; mu.scale.set(0.8 + 0.2 * buka, Math.max(0.05, buka), 1); };
};
export const kedip = (t: number, j: number) => { const p = 2.7 + (j % 5) * 0.37, x = Math.abs((((t + j * 1.3) % p) + p) % p - p / 2); return Math.min(1, x / 0.09); };
/** Tokoh senyawa fenolik: cincin segi enam (benzena) + gugus OH di kepala. Tinggi kira-kira 2 */
const hexa = (R: number, d: number, b: number) => { const s = new THREE.Shape(); for (let i = 0; i < 6; i++) { const a = (i / 6) * 6.28318 + Math.PI / 6; if (i) s.lineTo(Math.cos(a) * R, Math.sin(a) * R); else s.moveTo(Math.cos(a) * R, Math.sin(a) * R); } s.closePath(); const g = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: 8 }); g.translate(0, 0, -d / 2); return g; };
let gH: THREE.BufferGeometry, gC: THREE.BufferGeometry; let mt: Record<string, THREE.Material>;
export const buatFeno = () => {
  gH ??= hexa(0.62, 0.3, 0.17); gC ??= new THREE.TorusGeometry(0.62, 0.035, 12, 6); const e = (c: string, k = 0.22) => kilap(c, 0.16, { emissive: c, emissiveIntensity: k }); mt ??= { u: e("#8D62E8"), g: e("#C9B2FF", 0.35), o: e("#FF5C7A"), h: e("#FFFFFF", 0.3), t: e("#6A40C4"), el: kilap("#FFD43A", 0.1, { emissive: "#FFC400", emissiveIntensity: 0.55 }) };
  const g = new THREE.Group(); mesh(gH, mt.u, [0, 0, 0], g); mesh(gC, mt.g, [0, 0, 0.325], g, [0, 0, Math.PI / 6], false);
  mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.3, 14), mt.h, [0, 0.92, 0], g); mesh(bola, mt.o, [0, 1.13, 0], g).scale.setScalar(0.2); mesh(bola, mt.h, [0.2, 1.27, 0.03], g).scale.setScalar(0.13);
  const w = wajahLucu(g, [0, 0.02, 0.35], 0.95, true);
  const tg = [-1, 1].map((k) => { const a = new THREE.Group(); a.position.set(k * 0.66, -0.12, 0.05); g.add(a); const c = new THREE.CapsuleGeometry(0.07, 0.3, 8, 14); c.translate(0, 0.2, 0); mesh(c, mt.t, [0, 0, 0], a); mesh(bola, mt.t, [0, 0.45, 0], a).scale.setScalar(0.115); return a; });
  [-1, 1].forEach((k) => { mesh(new THREE.CapsuleGeometry(0.075, 0.16, 8, 14), mt.t, [k * 0.24, -0.86, 0], g); mesh(bola, mt.t, [k * 0.25, -0.99, 0.06], g).scale.set(0.13, 0.085, 0.17); });
  const el = mesh(bola, mt.el, [0, 0, 0], g, undefined, false); el.scale.setScalar(0.15);
  /** lengan: sudut (0 = ke atas, + = keluar); e = 0..1 bola elektron di tangan kanan */
  return { g, atur: (l: number, r: number, rasa: Rasa, e2 = 0) => { tg[0].rotation.z = l; tg[1].rotation.z = -r; w(rasa); el.visible = e2 > 0.01; el.scale.setScalar(Math.max(0.001, 0.17 * e2)); el.position.set(0.66 + Math.sin(r) * 0.66, -0.12 + Math.cos(r) * 0.66, 0.16); } };
};
export type Feno = ReturnType<typeof buatFeno>;
/** Radikal bebas: bola merah nakal berduri, orbitnya kekurangan satu elektron */
let gR: { b: THREE.BufferGeometry; d: THREE.BufferGeometry } | undefined;
export const buatRadikal = () => {
  if (!gR) { const ic = new THREE.IcosahedronGeometry(1, 0).attributes.position, v: THREE.Vector3[] = []; for (let i = 0; i < ic.count; i++) { const q = new THREE.Vector3().fromBufferAttribute(ic, i); if (!v.some((x) => x.distanceTo(q) < 0.1)) v.push(q); } gR = { b: new THREE.SphereGeometry(0.62, 40, 28), d: mergeGeometries(v.filter((q) => q.clone().applyEuler(new THREE.Euler(0.35, 0.3, 0.2)).z < 0.6).map((q) => { const c = new THREE.ConeGeometry(0.17, 0.42, 18); c.translate(0, 0.72, 0); c.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), q.clone().applyEuler(new THREE.Euler(0.35, 0.3, 0.2)))); return c; })) }; }
  const g = new THREE.Group(), m = kilap("#F0304B", 0.15, { emissive: "#D81535", emissiveIntensity: 0.3 }), md = kilap("#B3122E", 0.25, { emissive: "#8E0A22", emissiveIntensity: 0.25 }); mesh(gR.b, m, [0, 0, 0], g); const duri = mesh(gR.d, md, [0, 0, 0], g); const w = wajahLucu(g, [0, 0.02, 0.6], 0.95, true);
  const orb = new THREE.Group(); g.add(orb); mesh(new THREE.TorusGeometry(1.02, 0.018, 8, 64), basic("#FFE9A8", 0.75), [0, 0, 0], orb, undefined, false); const kuning = kilap("#FFD43A", 0.1, { emissive: "#FFC400", emissiveIntensity: 0.55 }); mesh(bola, kuning, [1.02, 0, 0], orb, undefined, false).scale.setScalar(0.11); const kosong = mesh(new THREE.TorusGeometry(0.11, 0.022, 8, 24), basic("#FFFFFF"), [-1.02, 0, 0], orb, undefined, false); const isi = mesh(bola, kuning, [-1.02, 0, 0], orb, undefined, false);
  const M = new THREE.Color("#F0304B"), T = new THREE.Color("#4CCFB4"), E0 = new THREE.Color("#D81535"), E1 = new THREE.Color("#2BB79C");
  /** n: 0 = radikal, 1 = sudah dinetralkan */
  return { g, atur: (n: number, t: number, rasa: Rasa) => { m.color.copy(M).lerp(T, n); m.emissive.copy(E0).lerp(E1, n); md.color.set("#B3122E").lerp(T, n); duri.scale.setScalar(lerp(1, 0.55, halus(n, 0, 1))); orb.rotation.set(1.15, 0.25, t * 1.6); kosong.visible = n < 0.5; isi.visible = n > 0.02; isi.scale.setScalar(Math.max(0.001, 0.11 * n)); w(rasa); } };
};
export type Radikal = ReturnType<typeof buatRadikal>;
