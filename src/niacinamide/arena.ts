import * as THREE from "three";
import { random } from "remotion";
import { kanvasTex, mesh, std } from "../foundation/alat";

/** Latar arena tinju: penonton, lampu sorot, spanduk. Y = tinggi kepala. */
export const buatArena = (Y: number) => {
  const s = new THREE.Scene(); s.background = new THREE.Color("#1B1240"); s.fog = new THREE.Fog("#2A1B5C", 3.4, 9); s.add(new THREE.HemisphereLight("#B9A8FF", "#3B1D66", 1.5)); const a = new THREE.PointLight("#36E0E0", 9, 7), b = new THREE.PointLight("#FF4F93", 9, 7); a.position.set(-1.7, Y + 0.7, -1.3); b.position.set(1.7, Y + 0.7, -1.3); s.add(a, b);
  mesh(new THREE.PlaneGeometry(14, 8), new THREE.MeshBasicMaterial({ fog: false, map: kanvasTex(256, 512, (g) => { const q = g.createLinearGradient(0, 0, 0, 512); q.addColorStop(0, "#170E38"); q.addColorStop(0.45, "#43278A"); q.addColorStop(0.7, "#7A3BA6"); q.addColorStop(1, "#2A1450"); g.fillStyle = q; g.fillRect(0, 0, 256, 512); }) }), [0, Y + 0.6, -6.5], s, undefined, false);
  // penonton berlapis
  const N = 150, kepala = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 16, 12), std("#fff", 0.7), N), badan = new THREE.InstancedMesh(new THREE.CapsuleGeometry(0.11, 0.2, 6, 12), std("#fff", 0.8), N); const C = new THREE.Color(); s.add(kepala, badan); const o = new THREE.Object3D(); for (let i = 0; i < N; i++) { kepala.setColorAt(i, C.set(["#6B4FA8", "#8C5FB5", "#5A44A0", "#A06AB8"][i % 4])); badan.setColorAt(i, C.set(["#3F2C82", "#54318E", "#2F2670", "#6E3A92"][(i * 7) % 4])); }
  // lampu sorot
  const sorot = [-0.85, -0.3, 0.3, 0.85].map((x, i) => { const t = kanvasTex(8, 256, (g) => { const q = g.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, "rgba(255,255,255,.75)"); q.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = q; g.fillRect(0, 0, 8, 256); }); const c = new THREE.ConeGeometry(0.42, 2.7, 40, 1, true); c.translate(0, -1.35, 0); const m = mesh(c, new THREE.MeshBasicMaterial({ map: t, color: ["#4BE3E3", "#FFE9B0", "#FFE9B0", "#FF6BA6"][i], transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }), [x, Y + 1.0, -2.0], s, undefined, false); mesh(new THREE.SphereGeometry(0.07, 20, 14), new THREE.MeshBasicMaterial({ color: "#FFFDF2", fog: false }), [x, Y + 0.98, -1.98], s, undefined, false); return m; });
  mesh(new THREE.BoxGeometry(3.4, 0.05, 0.05), std("#1A1236", 0.5), [0, Y + 1.03, -2], s);
  const kilat = Array.from({ length: 26 }, (_, i) => mesh(new THREE.SphereGeometry(0.03 + random(`k${i}`) * 0.03, 14, 10), new THREE.MeshBasicMaterial({ color: ["#FFE9A8", "#7FF0EE", "#FF9CC4"][i % 3], transparent: true, fog: false }), [(random(`x${i}`) - 0.5) * 3.4, Y - 0.15 + random(`y${i}`) * 0.75, -2.6 - random(`z${i}`)], s, undefined, false));
  const up = (t: number) => {
    for (let i = 0; i < N; i++) { const r = i % 6, k = Math.floor(i / 6); const x = (k - 12) * 0.27 + (r % 2) * 0.13, y = Y - 0.62 + r * 0.2 + 0.05 * Math.abs(Math.sin(t * 3.1 + i * 1.7)), z = -1.9 - r * 0.42; o.position.set(x, y + 0.27, z); o.rotation.set(0, 0, 0); o.scale.setScalar(0.105); o.updateMatrix(); kepala.setMatrixAt(i, o.matrix); o.position.set(x, y, z); o.scale.setScalar(1); o.updateMatrix(); badan.setMatrixAt(i, o.matrix); } kepala.instanceMatrix.needsUpdate = badan.instanceMatrix.needsUpdate = true;
    sorot.forEach((m, i) => { m.rotation.z = 0.24 * Math.sin(t * 1.1 + i * 1.6) + (i - 1.5) * -0.1; }); kilat.forEach((m, i) => { m.scale.setScalar(0.35 + 0.65 * Math.pow(0.5 + 0.5 * Math.sin(t * 2.4 + i * 2.3), 3)); });
  };
  return { s, up };
};
