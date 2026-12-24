import * as THREE from "three";
import { kanvasTex, kilap, mesh } from "../foundation/alat";

export type P3 = [number, number, number];
/** mata 0 tutup .. 1.3 melotot; senyum -1..1; buka 0..1; pusing 0/1; L,R posisi tangan; roda: putaran sinar; pipih: gepeng */
export type Laku = { mata: number; senyum: number; buka: number; pusing: number; L: P3; R: P3; roda: number };
export const BIASA: Laku = { mata: 1, senyum: 1, buka: 0, pusing: 0, L: [1.05, -0.25, 0.35], R: [-1.05, -0.25, 0.35], roda: 0 };
export const laku = (o: Partial<Laku>): Laku => ({ ...BIASA, ...o });
const campurP = (a: P3, b: P3, u: number) => a.map((x, i) => x + (b[i] - x) * u) as P3;
export const campur = (a: Laku, b: Laku, u: number): Laku => { const m = (x: number, y: number) => x + (y - x) * u; return { mata: m(a.mata, b.mata), senyum: m(a.senyum, b.senyum), buka: m(a.buka, b.buka), pusing: u > 0.5 ? b.pusing : a.pusing, L: campurP(a.L, b.L, u), R: campurP(a.R, b.R, u), roda: m(a.roda, b.roda) }; };
export const kedip = (t: number, j: number) => { const p = 2.6 + (j % 5) * 0.31, x = Math.abs(((t + j * 1.13 + 50) % p) - p / 2); return Math.min(1, x / 0.09); };

const S1 = new THREE.SphereGeometry(1, 36, 26), S2 = new THREE.SphereGeometry(1, 18, 14), KAP = new THREE.CapsuleGeometry(0.15, 0.22, 8, 14), CIN = new THREE.TorusGeometry(0.13, 0.036, 8, 24), SENYUM = new THREE.TorusGeometry(0.17, 0.042, 10, 26, Math.PI);
const AIR = new THREE.BufferGeometry(); { const c = new THREE.SplineCurve([[0, -1], [0.5, -0.88], [0.88, -0.48], [0.99, 0], [0.86, 0.46], [0.58, 0.88], [0.3, 1.24], [0.1, 1.56], [0, 1.66]].map(([x, y]) => new THREE.Vector2(x, y))); AIR.copy(new THREE.LatheGeometry(c.getPoints(60), 44)); }
let bagian: Record<string, THREE.Material> | null = null;
const bahan = () => bagian ??= {
  hitam: kilap("#2B1A2E", 0.12), putih: new THREE.MeshBasicMaterial({ color: "#fff" }), pipi: new THREE.MeshBasicMaterial({ color: "#FF7F96", transparent: true, opacity: 0.75, depthWrite: false }), mulut: kilap("#7A1F33", 0.35), lidah: kilap("#FF7C93", 0.4),
  kuning: kilap("#FFD23F", 0.16, { emissive: "#FFB300", emissiveIntensity: 0.42 }), sinar: kilap("#FFB12B", 0.25, { emissive: "#FF9500", emissiveIntensity: 0.45 }), sarung: kilap("#FFFFFF", 0.3, { emissive: "#fff", emissiveIntensity: 0.3 }), sepatu: kilap("#FF6F7D", 0.25, { emissive: "#FF5A6E", emissiveIntensity: 0.25 }),
  air: kilap("#4FB9F5", 0.06, { emissive: "#1E90E0", emissiveIntensity: 0.32 }), sepatuAir: kilap("#2F7FD6", 0.25, { emissive: "#1E66C0", emissiveIntensity: 0.3 }), hitamKaca: kilap("#17101F", 0.05),
  halo: new THREE.SpriteMaterial({ map: kanvasTex(256, 256, (g) => { const q = g.createRadialGradient(128, 128, 10, 128, 128, 126); q.addColorStop(0, "rgba(255,226,130,.85)"); q.addColorStop(0.45, "rgba(255,200,90,.32)"); q.addColorStop(1, "rgba(255,190,80,0)"); g.fillStyle = q; g.fillRect(0, 0, 256, 256); }), transparent: true, depthWrite: false, opacity: 0.6 }),
};
/** Tokoh kecil berjari-jari 1: "cahaya" (matahari mungil) atau "air" (tetes hidrasi) */
export const buatButir = (jenis: "cahaya" | "air" | "kulit" = "cahaya", o: { kacamata?: boolean; halo?: number; warna?: string } = {}) => {
  const B = bahan(), g = new THREE.Group(), b = new THREE.Group(); g.add(b); const air = jenis === "air", sinar = jenis === "cahaya", utama = o.warna ? kilap(o.warna, 0.1, { emissive: o.warna, emissiveIntensity: 0.28 }) : air ? B.air : B.kuning;
  mesh(air ? AIR : S1, utama, [0, 0, 0], b); const roda = new THREE.Group(); b.add(roda); if (sinar) for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; mesh(KAP, B.sinar, [Math.sin(a) * 1.25, Math.cos(a) * 1.25, -0.08], roda, [0, 0, -a], false).scale.set(1, i % 2 ? 0.8 : 1.15, 1); }
  if (sinar && (o.halo ?? 1) > 0) { const h = new THREE.Sprite(B.halo as THREE.SpriteMaterial); h.scale.setScalar(5 * (o.halo ?? 1)); h.position.z = -0.7; b.add(h); }
  const muka = new THREE.Group(); b.add(muka); const zz = (x: number, y: number) => Math.sqrt(Math.max(0.05, 0.98 - x * x - y * y));
  const mata = [-1, 1].map((k) => { const m = new THREE.Group(), z = zz(0.33, 0.14); m.position.set(k * 0.33, 0.14, z - 0.02); m.rotation.y = k * 0.3; muka.add(m); const bul = new THREE.Group(); m.add(bul); mesh(S2, B.hitam, [0, 0, 0], bul, undefined, false).scale.set(0.135, 0.19, 0.07); mesh(S2, B.putih, [-0.04, 0.07, 0.06], bul, undefined, false).scale.setScalar(0.048); mesh(S2, B.putih, [0.045, -0.06, 0.06], bul, undefined, false).scale.setScalar(0.024); const cin = new THREE.Group(); m.add(cin); mesh(CIN, B.hitam, [0, 0, 0.04], cin, undefined, false); mesh(S2, B.hitam, [0, 0, 0.04], cin, undefined, false).scale.setScalar(0.045); return { bul, cin }; });
  [-1, 1].forEach((k) => { const m = mesh(S2, B.pipi, [k * 0.58, -0.13, zz(0.58, 0.13) + 0.005], muka, [0, k * 0.65, 0], false); m.scale.set(0.14, 0.09, 0.03); });
  const senyum = mesh(SENYUM, B.hitam, [0, -0.12, zz(0, 0.2)], muka, undefined, false), mulut = new THREE.Group(); mulut.position.set(0, -0.26, zz(0, 0.26) - 0.03); muka.add(mulut); mesh(S2, B.mulut, [0, 0, 0], mulut, undefined, false).scale.set(0.2, 0.2, 0.07); mesh(S2, B.lidah, [0, -0.09, 0.035], mulut, undefined, false).scale.set(0.12, 0.08, 0.05);
  if (o.kacamata) { [-1, 1].forEach((k) => { const l = mesh(S2, B.hitamKaca, [k * 0.34, 0.15, zz(0.33, 0.14) + 0.09], muka, [0, k * 0.25, 0], false); l.scale.set(0.3, 0.23, 0.05); mesh(S2, B.putih, [k * 0.34 - 0.09, 0.23, zz(0.33, 0.14) + 0.14], muka, [0, 0, 0.6], false).scale.set(0.07, 0.022, 0.01); }); mesh(KAP, B.hitamKaca, [0, 0.19, 1.05], muka, [0, 0, Math.PI / 2], false).scale.set(0.3, 0.6, 0.3); }
  const tangan = [1, -1].map((k) => { const m = mesh(S2, B.sarung, [k, 0, 0], b); m.scale.setScalar(0.24); return m; }); [1, -1].forEach((k) => mesh(S2, air ? B.sepatuAir : B.sepatu, [k * 0.38, -1.06, 0.18], b).scale.set(0.27, 0.18, 0.36));
  const pasang = (q: Laku) => { mata.forEach(({ bul, cin }) => { bul.visible = q.pusing < 0.5; cin.visible = !bul.visible; bul.scale.set(1, Math.max(0.09, q.mata), 1); cin.rotation.z = q.roda * 3; }); senyum.visible = q.buka < 0.12; senyum.rotation.z = q.senyum >= 0 ? Math.PI : 0; senyum.position.y = q.senyum >= 0 ? -0.12 : -0.34; senyum.scale.set(1, Math.max(0.2, Math.abs(q.senyum)), 1); mulut.visible = !senyum.visible; mulut.scale.set(0.8 + 0.3 * q.senyum, Math.max(0.15, q.buka), 1); tangan[0].position.set(...q.L); tangan[1].position.set(...q.R); roda.rotation.z = q.roda; };
  pasang(BIASA); return { g, b, pasang };
};
export type Butir = ReturnType<typeof buatButir>;
/** kilau bintang empat arah */
export const bentukKilau = () => { const s = new THREE.Shape(); for (let i = 0; i < 4; i++) { const a = (i * Math.PI) / 2; if (!i) s.moveTo(1, 0); s.quadraticCurveTo(0.1 * Math.cos(a + Math.PI / 4), 0.1 * Math.sin(a + Math.PI / 4), Math.cos(a + Math.PI / 2), Math.sin(a + Math.PI / 2)); } return new THREE.ShapeGeometry(s, 14); };
