import * as THREE from "three";
import { kilap, mesh } from "../foundation/alat";

const bl = new THREE.SphereGeometry(1, 24, 18); let M: Record<string, THREE.Material> | null = null;
/** wajah lucu menempel di bola berjari-jari R, menghadap +z */
export const mukaLucu = (to: THREE.Object3D, R: number, mood: "senang" | "sedih" | "marah" | "kaget" = "senang", p: [number, number, number] = [0, 0, 0]) => {
  M ??= { hitam: kilap("#3A1C2C", 0.15), putih: new THREE.MeshBasicMaterial({ color: "#fff" }), pipi: new THREE.MeshBasicMaterial({ color: "#FF6F8E", transparent: true, opacity: 0.6 }), mulut: new THREE.MeshBasicMaterial({ color: "#7E2338" }) };
  const g = new THREE.Group(); g.position.set(...p); to.add(g); const di = (x: number, y: number, k = 1): [number, number, number] => [x * R, y * R, Math.sqrt(Math.max(0, 1 - x * x - y * y)) * R * k];
  const mata = [-1, 1].map((k) => { const e = new THREE.Group(); e.position.set(...di(k * 0.33, 0.1, 0.98)); g.add(e); mesh(bl, M!.hitam, [0, 0, 0], e, undefined, false).scale.set(0.105 * R, (mood === "kaget" ? 0.18 : 0.15) * R, 0.06 * R); mesh(bl, M!.putih, [0.03 * R, 0.055 * R, 0.05 * R], e, undefined, false).scale.setScalar(0.042 * R); mesh(bl, M!.pipi, di(k * 0.56, -0.13, 0.99), g, [0, k * 0.6, 0], false).scale.set(0.12 * R, 0.075 * R, 0.03 * R); if (mood === "marah") mesh(new THREE.CapsuleGeometry(0.035 * R, 0.26 * R, 6, 12), M!.hitam, di(k * 0.32, 0.36, 1.0), g, [0, 0, k * (Math.PI / 2 + 0.45)], false); return e; });
  if (mood === "kaget") mesh(bl, M.mulut, di(0, -0.24, 1), g, undefined, false).scale.set(0.09 * R, 0.12 * R, 0.03 * R); else { const s = mood === "senang" ? 1 : -1; const m = mesh(new THREE.TorusGeometry(0.15 * R, 0.032 * R, 10, 30, Math.PI), M.mulut, di(0, s > 0 ? -0.13 : -0.33, 1.0), g, [0, 0, s > 0 ? Math.PI : 0], false); m.scale.y = 0.75; }
  return { g, mata };
};
