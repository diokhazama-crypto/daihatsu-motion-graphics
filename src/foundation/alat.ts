import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { V3, lerp, ss, std } from "../glow/world";

export const FPS = 30, FRAMES = 2478;
/** awal adegan, disamakan dengan video acuan (detik) */
export const A = { bedak: 0, kerja: 3, cermin: 5, oranye: 7.6, putih: 9.5, salah: 13.67, kulit: 15.5, sebum: 23.6, pigmen: 28, gelap: 33.2, pantai: 36, basah: 40.7, rahang: 44.6, tunggu: 49, cahaya: 51.3, cocok: 54, undertone: 54.3, produk: 59.7, minyak: 63.3, pilih: 65.9, glowing: 70, jeruk: 72.43, vanila: 74, tim: 76.9, end: 82.6 };
export const bell = (t: number, a: number, b: number, e = 0.35) => ss(t, a, a + e) * (1 - ss(t, b - e, b));
export const halus = (t: number, a: number, b: number) => { const k = Math.max(0, Math.min(1, (t - a) / (b - a))); return k * k * k * (k * (k * 6 - 15) + 10); };
/** nilai antar kunci [t, ...nilai] */
export const trek = (K: number[][], t: number, f = halus) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const u = f(t, K[i][0], K[i + 1][0]); return K[i].slice(1).map((q, j) => lerp(q, K[i + 1][j + 1], u)); };
export const pantul = (t: number, a: number, d = 0.7) => { const u = (t - a) / d; if (u <= 0) return 0; if (u >= 1) return 1; return 1 - Math.pow(2, -9 * u) * Math.cos(u * 11) ; };
export const kanvasTex = (w: number, h: number, f: (g: CanvasRenderingContext2D) => void) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d")!); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
export const mesh = (g: THREE.BufferGeometry, m: THREE.Material, p: V3, to: THREE.Object3D, r?: V3, bayang = true) => { const x = new THREE.Mesh(g, m); x.position.set(...p); if (r) x.rotation.set(...r); x.castShadow = x.receiveShadow = bayang; to.add(x); return x; };
export const kotak = (w: number, h: number, d: number, r = 0.02) => new RoundedBoxGeometry(w, h, d, 6, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
export const putar = (p: number[][], n = 48) => new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), n);
export const kilap = (c: string, r = 0.25, o: THREE.MeshPhysicalMaterialParameters = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: r, clearcoat: 1, clearcoatRoughness: 0.12, ...o });
export { std, ss, lerp };

/** Botol foundation, tinggi 1, alas di y=0 */
export const botol = (warna: string) => {
  const g = new THREE.Group(), W = 0.46, D = 0.3; const isi = new THREE.Color(warna);
  const cair = kanvasTex(512, 64, (c) => { const q = c.createLinearGradient(0, 0, 512, 0); const a = isi.clone().multiplyScalar(0.72).getStyle(), b = isi.clone().lerp(new THREE.Color("#fff"), 0.45).getStyle(), m = isi.getStyle(); [[0, a], [0.13, b], [0.3, m], [0.66, a], [0.86, b], [1, a]].forEach(([k, s]) => q.addColorStop(k as number, s as string)); c.fillStyle = q; c.fillRect(0, 0, 512, 64); });
  const badan = kotak(W, 0.72, D, 0.035); { const p = badan.attributes.position, u = badan.attributes.uv; for (let i = 0; i < p.count; i++) u.setXY(i, p.getX(i) / W + 0.5, 0.5); }
  mesh(badan, new THREE.MeshPhysicalMaterial({ map: cair, roughness: 0.16, clearcoat: 1, clearcoatRoughness: 0.03 }), [0, 0.385, 0], g);
  const kaca = mesh(kotak(W + 0.025, 0.765, D + 0.025, 0.045), new THREE.MeshPhysicalMaterial({ color: "#ffffff", transparent: true, opacity: 0.13, roughness: 0.02, clearcoat: 1, depthWrite: false }), [0, 0.3825, 0], g); kaca.renderOrder = 3; kaca.castShadow = false;
  mesh(kotak(W * 0.9, 0.03, D * 0.9, 0.01), kilap("#2A2A2E", 0.3), [0, 0.765, 0], g); mesh(kotak(W + 0.035, 0.235, D + 0.035, 0.022), kilap("#17171A", 0.32), [0, 0.88, 0], g);
  const L = kanvasTex(920, 1440, (c) => { c.textAlign = "center"; c.fillStyle = "#141416"; c.beginPath(); c.roundRect(40, 20, 840, 660, 14); c.fill(); c.fillStyle = "#fff"; c.font = "800 270px Poppins"; c.fillText("FIT", 460, 300); c.fillStyle = "#58D6CB"; c.font = "800 280px 'Playfair Display'"; c.fillText("me!", 460, 560); c.fillStyle = "#4A2618"; c.font = "700 108px Poppins"; c.fillText("MATTE +", 460, 850); c.fillText("PORELESS", 460, 978); c.font = "600 66px Poppins"; c.fillText("FOUNDATION", 460, 1190); c.font = "500 44px Poppins"; c.fillText("30 mL", 460, 1290); });
  const z = D / 2 + 0.0145; mesh(new THREE.PlaneGeometry(W * 0.96, 0.7), new THREE.MeshPhysicalMaterial({ map: L, transparent: true, roughness: 0.35, clearcoat: 0.6 }), [0, 0.385, z], g).renderOrder = 4;
  const T = kanvasTex(920, 200, (c) => { c.fillStyle = "#fff"; c.textAlign = "center"; c.font = "700 104px Poppins"; c.fillText("MAYBELLINE", 460, 136); }); mesh(new THREE.PlaneGeometry(W * 0.96, W * 0.96 * 0.2174), new THREE.MeshBasicMaterial({ map: T, transparent: true }), [0, 0.88, z + 0.006], g, undefined, false).renderOrder = 4;
  return g;
};
