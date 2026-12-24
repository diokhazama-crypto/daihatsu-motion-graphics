import * as THREE from "three";
import { random } from "remotion";
import { kanvasTex, kilap, kotak, mesh, putar, std } from "../foundation/alat";
import { WARNA, buatProduk } from "./botol";

const terang = (s: THREE.Scene, Y: number, k = 1.6) => { s.add(new THREE.HemisphereLight("#FFFFFF", "#F2C6D8", k)); const d = new THREE.DirectionalLight("#FFF1DD", 1.9); d.position.set(-1.5, Y + 2.4, 2.6); d.target.position.set(0, Y, -1); s.add(d, d.target); };
/** Latar hook: sinar komik berputar pelan + botol hujan di kejauhan */
export const buatHook = (Y: number) => {
  const s = new THREE.Scene(); terang(s, Y, 2); const sinar = kanvasTex(1536, 1536, (g) => { g.fillStyle = "#F0306E"; g.fillRect(0, 0, 1536, 1536); g.translate(768, 768); for (let i = 0; i < 18; i++) { g.fillStyle = i % 2 ? "#F0306E" : "#FFB800"; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 1200, (i / 18) * 6.2832, ((i + 1) / 18) * 6.2832); g.fill(); } const q = g.createRadialGradient(0, 0, 40, 0, 0, 380); q.addColorStop(0, "rgba(255,236,170,.9)"); q.addColorStop(1, "rgba(255,236,170,0)"); g.fillStyle = q; g.fillRect(-768, -768, 1536, 1536); }); const b = mesh(new THREE.PlaneGeometry(4.2, 4.2), new THREE.MeshBasicMaterial({ map: sinar }), [0, Y + 0.08, -1.7], s, undefined, false);
  const p = Array.from({ length: 26 }, (_, i) => { const [j, a, c] = WARNA[i % 10], g = buatProduk(j, a, c); g.scale.setScalar(0.17 + 0.07 * random(`hs${i}`)); s.add(g); return g; });
  return { s, up: (t: number) => { b.rotation.z = t * 0.1; p.forEach((g, i) => { const v = 0.8 + random(`hv${i}`) * 0.5, u = (t * v + random(`hu${i}`) * 2.2) % 2.2; g.visible = t < 4.95 || Y + 1.1 - u < Y + 1.1 - (t - 4.95) * v; g.position.set((random(`hx${i}`) - 0.5) * 1.5, Y + 1.0 - u, -0.7 - 0.6 * random(`hz${i}`)); g.rotation.set(t * 1.6 + i, i, t * 1.3 + i * 2); }); } };
};
/** Laboratorium kartun */
export const buatLab = (Y: number) => {
  const s = new THREE.Scene(); terang(s, Y, 1.5); const Z = -1.5; const M = (c: string, r = 0.7) => std(c, r); const ubin = kanvasTex(512, 512, (g) => { g.fillStyle = "#BFEBE7"; g.fillRect(0, 0, 512, 512); g.strokeStyle = "#E9FBF9"; g.lineWidth = 10; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, 512); g.moveTo(0, i * 128); g.lineTo(512, i * 128); g.stroke(); } }); ubin.wrapS = ubin.wrapT = THREE.RepeatWrapping; ubin.repeat.set(5, 5); mesh(new THREE.PlaneGeometry(4.5, 4.5), new THREE.MeshStandardMaterial({ map: ubin, roughness: 0.4 }), [0, Y, Z], s);
  const labu = (c: string, k: number) => { const g = new THREE.Group(); mesh(putar([[0, 0], [0.42, 0], [0.47, 0.05], [0.45, 0.14], [0.27, 0.5], [0, 0.5]], 40), kilap(c, 0.15, { emissive: c, emissiveIntensity: 0.35 }), [0, 0.01, 0], g); mesh(putar([[0.44, 0], [0.5, 0.05], [0.47, 0.15], [0.14, 0.72], [0.13, 1.0], [0.18, 1.02]], 40), new THREE.MeshPhysicalMaterial({ color: "#fff", transparent: true, opacity: 0.32, roughness: 0.03, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide }), [0, 0, 0], g, undefined, false); g.scale.setScalar(k); return g; };
  [Y - 0.05, Y + 0.33, Y + 0.7].forEach((y, r) => { mesh(kotak(1.7, 0.03, 0.2, 0.008), M("#7A5AC8", 0.45), [0, y, Z + 0.12], s); for (let i = 0; i < 7; i++) { const x = -0.6 + i * 0.2; if ((i + r) % 3 === 2) { const [j, a, c] = WARNA[(i * 3 + r) % 10], g = buatProduk(j, a, c); g.scale.setScalar(0.19); g.position.set(x, y + 0.015, Z + 0.13); s.add(g); } else { const g = labu(["#FF6E9F", "#5FD3CF", "#FFC93C", "#9C7BE8", "#8BD45F"][(i * 2 + r) % 5], 0.17 + 0.03 * (i % 2)); g.position.set(x, y + 0.015, Z + 0.13); s.add(g); } } });
  const lampu = [-0.42, 0.42].map((x) => { mesh(new THREE.CylinderGeometry(0.006, 0.006, 0.5, 10), M("#555"), [x, Y + 1.0, -1.0], s); return mesh(new THREE.SphereGeometry(0.06, 24, 18), new THREE.MeshBasicMaterial({ color: "#FFF2B0" }), [x, Y + 0.74, -1.0], s, undefined, false); });
  return { s, up: (t: number) => lampu.forEach((l, i) => l.scale.setScalar(1 + 0.05 * Math.sin(t * 3 + i * 2))), labu };
};
