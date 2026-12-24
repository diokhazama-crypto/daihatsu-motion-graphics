import * as THREE from "three";
import { random } from "remotion";
import { bell, halus, kilap, lerp, mesh, pantul, trek } from "../foundation/alat";
import { Gaya, campur, kedip } from "../niacinamide/maskot";
import { AIR, MINYAK, buatMini, gaya, rasa } from "./mini";

/** Tokoh minyak dan tokoh air mencoba berpelukan, tetapi selalu mental; di belakangnya gelas besar dua lapis */
export const PELUK = [23.75, 24.75];
export const buatBeda = (r: THREE.WebGLRenderer, cam: THREE.PerspectiveCamera, lampu: (s: THREE.Scene) => void) => {
  const s = new THREE.Scene(); lampu(s); const bola = new THREE.SphereGeometry(1, 32, 22);
  [-1, 1].forEach((k) => mesh(new THREE.PlaneGeometry(20, 30), new THREE.MeshStandardMaterial({ color: k < 0 ? "#FFD77A" : "#8FD6FB", roughness: 0.35 }), [k * 10, 0, 0], s, [-Math.PI / 2, 0, 0]));
  const gen = [-1, 1].map((k) => { const m = mesh(bola, kilap(k < 0 ? "#FFB81F" : "#3DB2F5", 0.05, { emissive: k < 0 ? "#FFA200" : "#1E8FE0", emissiveIntensity: 0.25 }), [k * 0.62, 0, 0.45], s); return m; });
  // gelas dua lapis
  const RG = 0.98, HG = 2.05, GY = 0.06, gl = new THREE.Group(); gl.position.set(0, GY, -1.5); s.add(gl);
  const cair = (c: string, e: string) => { const g = new THREE.CylinderGeometry(RG * 0.95, RG * 0.95, 1, 96, 1); const p0 = Float32Array.from(g.attributes.position.array); const m = mesh(g, new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.08, clearcoat: 1, emissive: e, emissiveIntensity: 0.3 }), [0, 0, 0], gl); return { g, p0, m }; };
  const biru = cair("#46B6F6", "#1E8FE0"), kuning = cair("#FFC233", "#FFA200"); const isi = (q: ReturnType<typeof cair>, bw: (x: number, z: number) => number, at: (x: number, z: number) => number) => { const p = q.g.attributes.position; for (let i = 0; i < p.count; i++) { const x = q.p0[i * 3], z = q.p0[i * 3 + 2]; p.setY(i, q.p0[i * 3 + 1] > 0 ? at(x, z) : bw(x, z)); } p.needsUpdate = true; q.g.computeVertexNormals(); };
  const kaca = mesh(new THREE.CylinderGeometry(RG, RG, HG, 96, 1, true), new THREE.MeshPhysicalMaterial({ color: "#fff", transparent: true, opacity: 0.16, roughness: 0.02, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide }), [0, HG / 2, 0], gl, undefined, false); kaca.renderOrder = 5; mesh(new THREE.TorusGeometry(RG, 0.035, 16, 96), kilap("#FFFFFF", 0.1, { emissive: "#fff", emissiveIntensity: 0.25 }), [0, HG, 0], gl, [Math.PI / 2, 0, 0]);
  const gel = Array.from({ length: 22 }, (_, i) => mesh(bola, kilap(i % 2 ? "#BFE8FF" : "#FFE9A8", 0.08, { emissive: "#fff", emissiveIntensity: 0.15 }), [0, 0, 0], gl, undefined, false));
  const mi = buatMini("tetes", ...MINYAK), ai = buatMini("tetes", ...AIR); s.add(mi.g, ai.g); const cip = Array.from({ length: 24 }, (_, i) => mesh(bola, kilap(i % 2 ? AIR[0] : MINYAK[0], 0.08, { emissive: i % 2 ? AIR[0] : MINYAK[0], emissiveIntensity: 0.3 }), [0, 0, 0], s, undefined, false));
  const KK = [[22.2, 9.6, 1.1, -0.12], [23.6, 9.0, 1.04, 0.04], [25.2, 9.0, 1.04, -0.03], [27.3, 8.6, 1.02, 0.05]];
  const rindu = gaya({ L: [0.42, 0.55, 0.22], R: [-0.42, 0.55, 0.22], rasa: rasa(0.4, 1, 0.7, 1) }), mental: Gaya = gaya({ L: [0.4, 0.75, 0.05], R: [-0.4, 0.75, 0.05], kl: [0.16, 0.06, 0.16], kr: [-0.16, 0.06, 0.16], rasa: rasa(1, -0.5, 0.9, 0.5) }), pasrah = (k: number) => gaya({ L: [0.36, 0.42, 0.18], R: [-0.36, 0.42, 0.18], rasa: rasa(0.5, 0.5, 0, 1, k) });
  const posisi = (t: number) => trek([[22.2, 0.78], [22.9, 0.78], [PELUK[0], 0.245], [PELUK[0] + 0.45, 0.66], [PELUK[1] - 0.35, 0.66], [PELUK[1], 0.245], [PELUK[1] + 0.5, 0.6], [28, 0.6]], t)[0];
  return (t: number) => {
    const [d, y, a] = trek(KK, t); cam.position.set(Math.sin(a) * d, y + 0.55, Math.cos(a) * d); cam.lookAt(0, y, 0); cam.updateMatrixWorld();
    const lp = bell(t, PELUK[0], PELUK[0] + 1.2, 0.2) + bell(t, PELUK[1], PELUK[1] + 1.4, 0.2), om = (x: number, z: number) => 1.12 + (0.025 + 0.05 * lp) * Math.sin(x * 4 + t * 3) + 0.015 * Math.sin(z * 5 - t * 2); isi(biru, () => 0.02, (x, z) => om(x, z)); isi(kuning, (x, z) => om(x, z) + 0.002, (x) => 1.82 + (0.012 + 0.03 * lp) * Math.sin(x * 3.2 - t * 2.4));
    gel.forEach((m, i) => { const at = i % 2, u = (((t * (0.12 + 0.06 * random(`v${i}`)) + random(`u${i}`)) % 1) + 1) % 1, an = -0.9 + 1.8 * random(`n${i}`); m.position.set(Math.sin(an) * RG * 0.96, at ? lerp(0.1, 0.98, u) : lerp(1.28, 1.72, u), Math.cos(an) * RG * 0.96); m.scale.setScalar(Math.max(1e-3, (0.022 + 0.03 * random(`s${i}`)) * Math.sin(u * Math.PI))); });
    const x = posisi(t), peg = PELUK.reduce((q, p) => q + bell(t, p - 0.07, p + 0.17, 0.1), 0), lm = PELUK.reduce((q, p) => q + bell(t, p + 0.02, p + 0.55, 0.22), 0), akhir = halus(t, 25.3, 25.8);
    ([[mi, -1], [ai, 1]] as const).forEach(([m, k], j) => { const lari = t < PELUK[1] ? Math.abs(Math.sin(t * 11 + j)) * 0.04 * (1 - lm) : 0; m.g.position.set(k * x, lari + 0.24 * lm, 0.6); m.g.rotation.set(0, -k * lerp(0.62, 0.3, akhir), k * -0.14 * lm); m.g.scale.set(0.98 * (1 - 0.2 * peg), 0.98 * (1 + 0.09 * peg + 0.01 * Math.sin(t * 3 + j)), 0.98); const q = campur(campur(rindu, mental, lm), pasrah(-k * 0.8), akhir); m.pasang({ ...q, rasa: { ...q.rasa, mata: q.rasa.mata * kedip(t, j) } }); });
    gen.forEach((m, i) => { m.position.x = (i ? 1 : -1) * x; m.scale.set(0.42 + 0.01 * Math.sin(t * 2 + i), 0.02, 0.3); });
    cip.forEach((m, i) => { const p = PELUK[i % 4 < 2 ? 0 : 1], u = (t - p) / 0.75; m.visible = u > 0 && u < 1; if (!m.visible) return; const an = lerp(0.4, 2.74, random(`c${i}`)), v = 0.7 + 0.6 * random(`w${i}`); m.position.set(Math.cos(an) * v * u, 0.55 + Math.sin(an) * v * u - 1.1 * u * u, 0.8 + 0.2 * random(`q${i}`)); m.scale.setScalar(Math.max(1e-3, 0.05 * (1 - u))); });
    void pantul; r.render(s, cam);
  };
};
