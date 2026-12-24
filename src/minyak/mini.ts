import * as THREE from "three";
import { kanvasTex, kilap, mesh, putar } from "../foundation/alat";
import { Gaya, TEGAK } from "../niacinamide/maskot";

export type Jenis = "tetes" | "jar" | "gliserin" | "ha";
const V = (x: number, y: number, z = 0) => new THREE.Vector3(x, y, z);
const pipa = (a: THREE.Vector3, m: THREE.Vector3, b: THREE.Vector3, r: number) => new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a, m, b), 14, r, 12);
export const glow = (c: string, r = 0.2, e = 0.24) => kilap(c, r, { emissive: c, emissiveIntensity: e });
export const profilTetes = () => new THREE.SplineCurve([[0, 0], [0.1, 0.005], [0.19, 0.05], [0.255, 0.15], [0.27, 0.26], [0.245, 0.37], [0.19, 0.48], [0.12, 0.6], [0.055, 0.71], [0.018, 0.78], [0, 0.8]].map(([x, y]) => new THREE.Vector2(x, y))).getPoints(64).map((p) => new THREE.Vector2(Math.max(0, p.x), p.y));
export const tetesGeo = (n = 48) => new THREE.LatheGeometry(profilTetes(), n);
/** segi enam membulat setebal d, jari-jari 1 */
export const segiEnam = (d = 0.3, b = 0.16) => { const h = new THREE.Shape(); for (let i = 0; i < 6; i++) { const a = (i / 6) * 6.2832 + Math.PI / 6; i ? h.lineTo(Math.cos(a), Math.sin(a)) : h.moveTo(Math.cos(a), Math.sin(a)); } h.closePath(); const g = new THREE.ExtrudeGeometry(h, { depth: d, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: 8 }); g.translate(0, 0, -d / 2); return g; };

/** Tokoh mungil berwajah, bertangan, dan berkaki. Tinggi kira-kira 1, telapak di y=0 */
export const buatMini = (jenis: Jenis, warna: string, tua: string) => {
  const g = new THREE.Group(), b = new THREE.Group(); g.add(b);
  const R = jenis === "jar" ? 0.3 : 0.27, YM = jenis === "jar" ? 0.4 : 0.41; const tempel = (x: number) => (jenis === "ha" ? 0.165 : Math.sqrt(R * R - x * x));
  const kulit = glow(warna, 0.14);
  if (jenis === "tetes") mesh(tetesGeo(72), kulit, [0, 0.13, 0], b);
  if (jenis === "gliserin") { mesh(new THREE.SphereGeometry(R, 56, 40), kulit, [0, 0.4, 0], b); [[-0.2, 0.7], [0, 0.79], [0.2, 0.7]].forEach(([x, y]) => { const l = mesh(new THREE.CylinderGeometry(0.028, 0.028, 0.2, 16), glow("#FFFFFF", 0.3), [x * 0.8, y - 0.09, 0], b, [0, 0, -x * 1.6]); void l; mesh(new THREE.SphereGeometry(0.085, 32, 24), glow("#FF8FB4", 0.15), [x, y, 0], b); }); }
  if (jenis === "ha") { mesh(segiEnam(0.5, 0.2), kulit, [0, 0.4, 0], b).scale.setScalar(0.235); for (let i = 0; i < 5; i++) { const u = (i + 1) / 5, x = 0.02 + 0.13 * Math.sin(u * 4.5), y = 0.68 + u * 0.36, s = 0.086 - u * 0.022; mesh(segiEnam(0.4, 0.2), glow(i % 2 ? warna : "#FFFFFF", 0.15), [x, y, -0.08], b, [0, 0, i * 0.4]).scale.setScalar(s); } mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([0, 0.35, 0.7, 1].map((u) => V(0.02 + 0.13 * Math.sin(u * 4.5), 0.68 + u * 0.36, -0.08))), 30, 0.02, 10), glow(tua), [0, 0, 0], b); }
  if (jenis === "jar") {
    mesh(putar([[0, 0.13], [0.26, 0.13], [0.29, 0.15], [0.3, 0.18], [0.3, 0.6], [0.29, 0.62], [0, 0.62]], 72), kulit, [0, 0, 0], b); mesh(putar([[0, 0.61], [0.31, 0.61], [0.322, 0.63], [0.322, 0.8], [0.31, 0.825], [0, 0.83]], 72), glow("#FFFFFF", 0.2), [0, 0, 0], b);
    const l = kanvasTex(1024, 256, (c) => { c.fillStyle = "#FFFDF9"; c.beginPath(); c.roundRect(6, 6, 1012, 244, 70); c.fill(); c.textAlign = "center"; c.fillStyle = tua; c.font = "800 132px Poppins"; c.fillText("PELEMBAP", 512, 174); }); mesh(new THREE.CylinderGeometry(0.3035, 0.3035, 0.135, 48, 1, true, -0.95, 1.9), new THREE.MeshBasicMaterial({ map: l, transparent: true }), [0, 0.235, 0], b, undefined, false).renderOrder = 2;
  }
  if (jenis !== "jar" && jenis !== "ha") { const k = mesh(new THREE.SphereGeometry(1, 20, 14), new THREE.MeshBasicMaterial({ color: "#fff", transparent: true, opacity: 0.75 }), [-0.13, 0.56, jenis === "tetes" ? 0.13 : 0.175], b, [-0.5, -0.5, 0.5], false); k.scale.set(0.018, 0.045, 0.008); }
  // wajah
  const muka = new THREE.Group(); muka.position.set(0, YM, 0); b.add(muka); const hitam = kilap("#2A1B2E", 0.12);
  const mata = [-1, 1].map((k) => { const m = new THREE.Group(); m.position.set(k * 0.092, 0.035, tempel(0.092) - 0.008); m.rotation.y = jenis === "ha" ? 0 : k * 0.34; muka.add(m); mesh(new THREE.SphereGeometry(1, 28, 20), kilap("#FFFFFF", 0.15, { emissive: "#fff", emissiveIntensity: 0.35 }), [0, 0, 0], m, undefined, false).scale.set(0.06, 0.07, 0.024); const p = new THREE.Group(); m.add(p); mesh(new THREE.SphereGeometry(1, 24, 18), hitam, [0, 0, 0.014], p, undefined, false).scale.set(0.036, 0.044, 0.018); mesh(new THREE.SphereGeometry(0.0125, 14, 10), new THREE.MeshBasicMaterial({ color: "#fff" }), [-0.012, 0.017, 0.031], p, undefined, false); return { m, p }; });
  const alis = [-1, 1].map((k) => mesh(new THREE.CapsuleGeometry(0.011, 0.07, 6, 12), hitam, [k * 0.095, 0.12, tempel(0.095) + 0.004], muka, [0, 0, Math.PI / 2], false));
  [-1, 1].forEach((k) => mesh(new THREE.SphereGeometry(1, 20, 14), new THREE.MeshBasicMaterial({ color: "#FF7F9E", transparent: true, opacity: 0.7 }), [k * 0.165, -0.04, tempel(0.165) - 0.002], muka, [0, jenis === "ha" ? 0 : k * 0.7, 0], false).scale.set(0.032, 0.021, 0.007));
  const senyum = mesh(new THREE.TorusGeometry(0.036, 0.0088, 10, 28, Math.PI), hitam, [0, -0.045, tempel(0) + 0.002], muka, undefined, false); const mulut = new THREE.Group(); mulut.position.set(0, -0.055, tempel(0) - 0.008); muka.add(mulut); mesh(new THREE.SphereGeometry(1, 24, 18), kilap("#5B1830", 0.3), [0, 0, 0], mulut, undefined, false).scale.set(0.048, 0.046, 0.018); mesh(new THREE.SphereGeometry(1, 20, 14), kilap("#FF7C93", 0.35), [0, -0.02, 0.009], mulut, undefined, false).scale.set(0.03, 0.018, 0.012);
  const lengan = glow(tua, 0.3, 0.2), putih = glow("#FFFFFF", 0.35, 0.3), s = 0.62;
  const tangan = [1, -1].map((k) => { const t = new THREE.Group(); b.add(t); mesh(new THREE.SphereGeometry(1, 32, 24), putih, [0, 0, 0.02], t).scale.set(0.118 * s, 0.112 * s, 0.128 * s); mesh(new THREE.SphereGeometry(1, 20, 16), putih, [-k * 0.082 * s, 0.05 * s, 0.03 * s], t).scale.set(0.045 * s, 0.05 * s, 0.07 * s); mesh(new THREE.TorusGeometry(0.045, 0.012, 10, 28), putih, [0, 0, -0.055], t); const l = mesh(new THREE.BufferGeometry(), lengan, [0, 0, 0], b); return { t, l, k }; });
  const kaki = [1, -1].map((k) => { const t = new THREE.Group(); g.add(t); mesh(new THREE.SphereGeometry(1, 28, 20), lengan, [0, 0.05, 0.03], t).scale.set(0.066, 0.052, 0.1); const l = mesh(new THREE.BufferGeometry(), lengan, [0, 0, 0], g); return { t, l, k }; });
  const bahu = jenis === "jar" ? 0.285 : jenis === "ha" ? 0.235 : 0.25;
  const pasang = (q: Gaya) => {
    b.rotation.set(0, 0, q.badan); const r = q.rasa; mata.forEach(({ m, p }) => { m.scale.set(1, Math.max(0.06, r.mata), 1); p.position.x = (r.lirik ?? 0) * 0.02; }); alis.forEach((a, i) => { const k = i ? 1 : -1; a.rotation.z = Math.PI / 2 + k * (r.alis < 0 ? -r.alis * 0.55 : -r.alis * 0.3); a.position.y = 0.122 + (r.alis < 0 ? r.alis * 0.014 : r.alis * 0.016); });
    senyum.visible = r.buka < 0.12; senyum.rotation.z = r.senyum >= 0 ? Math.PI : 0; senyum.position.y = r.senyum >= 0 ? -0.03 : -0.07; senyum.scale.set(1, Math.max(0.12, Math.abs(r.senyum)), 1); mulut.visible = r.buka >= 0.12; mulut.scale.set(0.75 + 0.35 * r.senyum, Math.max(0.1, r.buka), 1);
    tangan.forEach(({ t, l, k }) => { const e = V(...(k > 0 ? q.L : q.R)), a = V(k * bahu, 0.4, 0.03), d = e.clone().sub(a); const mid = a.clone().lerp(e, 0.5).add(V(k * 0.07, -0.13 * Math.max(0.15, 1 - d.length() * 1.1), 0)); t.position.copy(e); const arah = e.clone().sub(mid).normalize(); t.quaternion.setFromUnitVectors(V(0, 0, 1), arah); l.geometry.dispose(); l.geometry = pipa(a, mid, e.clone().addScaledVector(arah, -0.03), 0.032); });
    kaki.forEach(({ t, l, k }) => { const e = V(...(k > 0 ? q.kl : q.kr)); t.position.copy(e); t.rotation.x = Math.max(-0.7, Math.min(0.9, -e.z * 2.2 + (e.y > 0.02 ? e.y * 2 : 0))); const a = V(k * 0.1, 0.18, 0).applyAxisAngle(V(0, 0, 1), q.badan), ab = e.clone().add(V(0, 0.07, -0.01)); l.geometry.dispose(); l.geometry = pipa(a, a.clone().lerp(ab, 0.5).add(V(0, 0, 0.03)), ab, 0.032); });
  };
  pasang(TEGAK); return { g, b, pasang };
};
export type Mini = ReturnType<typeof buatMini>;
export const rasa = (alis: number, senyum: number, buka: number, mata: number, lirik = 0) => ({ alis, senyum, buka, mata, lirik });
export const gaya = (o: Partial<Gaya>): Gaya => ({ ...TEGAK, ...o });
export const MINYAK: [string, string] = ["#FFBE2B", "#D98200"], AIR: [string, string] = ["#45B8F7", "#1478C4"];
