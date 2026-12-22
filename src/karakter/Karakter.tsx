import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useRef, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile } from "remotion";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { VRM, VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";
import { std } from "../glow/world";

type RGB = [number, number, number];
export type Gaya = { file: "a" | "b" | "c"; nama: string; ket: string; bg: string; hair?: string; eye?: string; top?: string; aksen?: string; kacamata?: string; bando?: string; topi?: string; ex: Record<string, number>; roll?: number };
export const KATALOG: Gaya[] = [
  { file: "a", nama: "Stok A", ket: "asli, yang dipakai sekarang", bg: "#FFD9E2", ex: { happy: 0.4 } },
  { file: "b", nama: "Stok B", ket: "asli", bg: "#DDD8FA", ex: { happy: 0.4 }, roll: -0.06 },
  { file: "c", nama: "Stok C", ket: "asli, cowok", bg: "#D2E8F7", ex: { relaxed: 0.4 } },
  { file: "a", nama: "A1", ket: "rambut hitam + kacamata, baju biru", bg: "#D5E6FB", hair: "#3B3A4A", eye: "#6B4A35", top: "#A9CBF5", aksen: "#2E4E8C", kacamata: "#3A3344", ex: { happy: 0.35 }, roll: 0.05 },
  { file: "a", nama: "A2", ket: "rambut & mata pink + pita", bg: "#FFE7C9", hair: "#F59BB8", eye: "#D9568B", top: "#FFF6EC", aksen: "#E0567F", bando: "#E84F7E", ex: { happy: 0.6 }, roll: -0.07 },
  { file: "b", nama: "B1", ket: "rambut oranye, mata hijau", bg: "#D9F0DF", hair: "#C98A4B", eye: "#4FA36B", ex: { happy: 0.5 }, roll: 0.06 },
  { file: "b", nama: "B2", ket: "rambut hitam + topi kuncup", bg: "#FFDCD2", hair: "#38323F", eye: "#7A4B2E", topi: "#E8604C", ex: { relaxed: 0.5 }, roll: -0.05 },
  { file: "c", nama: "C1", ket: "rambut cokelat + kacamata", bg: "#E9E0D2", hair: "#8A5A3B", eye: "#5A7A3A", kacamata: "#6B4A2F", ex: { happy: 0.35 }, roll: 0.05 },
];
const rgb = (h: string): RGB => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)) as RGB;
const ramp = (l: number, c: RGB): RGB => c.map((q) => (l < 0.5 ? q * (0.25 + 1.5 * l) : q + (255 - q) * (l - 0.5) * 1.35)) as RGB;
export const ubahWarna = (m: unknown, f: (r: number, g: number, b: number, n: number) => RGB | null) => {
  const q = m as Record<string, THREE.Texture | null>; const done = new Map<unknown, THREE.Texture>();
  for (const k of ["map", "shadeMultiplyTexture"]) { const t = q[k]; if (!t?.image) continue; let n = done.get(t.image); if (!n) { const im = t.image as HTMLImageElement, c = document.createElement("canvas"); c.width = im.width; c.height = im.height; const g = c.getContext("2d", { willReadFrequently: true })!; g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, c.width, c.height), a = d.data; let s = 0, w = 0; for (let i = 0; i < a.length; i += 64) if (a[i + 3] > 128) { s += a[i] * 0.3 + a[i + 1] * 0.59 + a[i + 2] * 0.11; w++; } const avg = s / Math.max(1, w) / 255; for (let i = 0; i < a.length; i += 4) { const r = f(a[i], a[i + 1], a[i + 2], avg); if (r) { a[i] = r[0]; a[i + 1] = r[1]; a[i + 2] = r[2]; } } g.putImageData(d, 0, 0); n = t.clone(); n.image = c; n.needsUpdate = true; done.set(im, n); } q[k] = n; }
};
export const lum = (r: number, g: number, b: number) => (r * 0.3 + g * 0.59 + b * 0.11) / 255;
export const dandani = (vrm: VRM, s: Gaya) => {
  vrm.materials?.forEach((m) => { const n = m.name; const o = m as unknown as { shadeColorFactor?: THREE.Color; color?: THREE.Color; outlineColorFactor?: THREE.Color };
    if (s.hair && /HAIR|FaceBrow/.test(n)) { const c = rgb(s.hair); ubahWarna(m, (r, g, b, a) => ramp(Math.min(1, 0.5 + (lum(r, g, b) - a) * 1.1), c)); o.color?.set("#fff"); o.shadeColorFactor?.set(s.hair).lerp(new THREE.Color("#fff"), 0.55); }
    if (s.eye && /EyeIris/.test(n)) { const c = rgb(s.eye); ubahWarna(m, (r, g, b, a) => ramp(Math.max(0, Math.min(1, 0.5 + (lum(r, g, b) - a) * 1.25)), c)); }
    if (s.top && /Tops/.test(n)) { const c = rgb(s.top), k = rgb(s.aksen!); ubahWarna(m, (r, g, b) => { const l = lum(r, g, b); if (l > 0.6) return c.map((q) => q * Math.min(1.05, l * 1.08)) as RGB; if (b > r + 12) return ramp(Math.min(1, l * 1.5), k); return null; }); } });
  if (!s.kacamata && !s.bando && !s.topi) return;
  const H = vrm.humanoid.getRawBoneNode("head")!, g = new THREE.Group(); vrm.scene.updateMatrixWorld(true); g.quaternion.copy(H.getWorldQuaternion(new THREE.Quaternion()).invert()); H.add(g); const hp = H.getWorldPosition(new THREE.Vector3()); const ray = new THREE.Raycaster();
  // cari permukaan asli dari mesh supaya aksesori pas
  const hit = (from: THREE.Vector3, dir: THREE.Vector3) => { ray.set(from.add(hp), dir); const r = ray.intersectObject(vrm.scene, true)[0]; return r ? r.point.sub(hp) : null; };
  const le = vrm.humanoid.getRawBoneNode("leftEye")!.getWorldPosition(new THREE.Vector3()).sub(hp); const top = hit(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, -1, 0))!; const side = hit(new THREE.Vector3(1, (top.y + le.y) / 2, 0), new THREE.Vector3(-1, 0, 0))!;
  const add = (geo: THREE.BufferGeometry, c: string, p: number[], r = [0, 0, 0]) => { const m = new THREE.Mesh(geo, std(c, 0.35, { emissive: c, emissiveIntensity: 0.3 })); m.position.set(p[0], p[1], p[2]); m.rotation.set(r[0], r[1], r[2]); g.add(m); return m; };
  if (s.kacamata) { const z = hit(new THREE.Vector3(0, le.y - 0.02, 1), new THREE.Vector3(0, 0, -1))!.z + 0.004; const y = le.y - 0.008, x = Math.abs(le.x) * 1.0 + 0.017; [-1, 1].forEach((k) => { const q = add(new THREE.TorusGeometry(0.0255, 0.0019, 12, 48), s.kacamata!, [k * x, y, z - 0.006], [0, k * 0.2, 0]); q.scale.set(1.08, 0.95, 1); const l = add(new THREE.CircleGeometry(0.0255, 40), "#fff", [k * x, y, z - 0.006], [0, k * 0.2, 0]); (l.material as THREE.Material).transparent = true; (l.material as THREE.Material).opacity = 0.1; (l.material as THREE.Material).depthWrite = false; l.renderOrder = 50; add(new THREE.CylinderGeometry(0.0016, 0.0016, 0.085, 8), s.kacamata!, [k * (x + 0.031), y + 0.004, z - 0.052], [Math.PI / 2, 0, 0]); }); add(new THREE.TorusGeometry(x - 0.0275, 0.0017, 10, 20, Math.PI), s.kacamata!, [0, y, z]); }
  const cy = le.y + 0.01, ry = top.y - cy + 0.002, rx = side.x + 0.003;
  if (s.bando) { const b = add(new THREE.TorusGeometry(1, 0.055, 14, 60, Math.PI), s.bando, [0, cy, top.z + 0.012], [-0.12, 0, 0]); b.scale.set(rx, ry, 0.12); [-1, 1].forEach((k) => { const w = add(new THREE.SphereGeometry(0.026, 24, 18), s.bando!, [0.045 + k * 0.025, cy + ry * 0.97, top.z + 0.03], [0, 0, k * 0.45 - 0.25]); w.scale.set(1.1, 0.75, 0.42); }); add(new THREE.SphereGeometry(0.011, 18, 14), "#FFF3F6", [0.045, cy + ry * 0.97, top.z + 0.042]); }
  if (s.topi) { const d = add(new THREE.SphereGeometry(1, 48, 30, 0, Math.PI * 2, 0, Math.PI * 0.5), s.topi, [0, top.y - 0.075, -0.004], [-0.16, 0, 0]); d.scale.set(rx * 1.05, 0.098, rx * 1.17); (d.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; const c = add(new THREE.TorusGeometry(1, 0.13, 14, 60), "#FFF1E6", [0, top.y - 0.075, -0.004], [Math.PI / 2 - 0.16, 0, 0]); c.scale.set(rx * 1.04, rx * 1.16, 0.12); add(new THREE.SphereGeometry(0.023, 24, 18), "#FFF1E6", [0, top.y + 0.035, -0.02]); }
};
export const Karakter: React.FC = () => {
  const refs = useRef<(HTMLCanvasElement | null)[]>([]); const [h] = useState(() => delayRender("karakter", { timeoutInMilliseconds: 160000 }));
  useEffect(() => { (async () => {
    await Promise.all(["700 30px Montserrat", "800 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x)));
    const W = 510, Hh = 440; const r = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true }); r.setSize(W * 2, Hh * 2, false); const L = new GLTFLoader(); L.register((p) => new VRMLoaderPlugin(p));
    for (let i = 0; i < KATALOG.length; i++) { const s = KATALOG[i]; const v = (await L.loadAsync(staticFile(`vrm/${s.file}.vrm`))).userData.vrm as VRM; VRMUtils.rotateVRM0(v); const sc = new THREE.Scene(); sc.add(v.scene); v.scene.traverse((q) => (q.frustumCulled = false)); v.scene.updateMatrixWorld(true); dandani(v, s);
      v.materials?.forEach((m) => { const q = m as unknown as { isMToonMaterial?: boolean; parametricRimColorFactor: THREE.Color; rimLightingMixFactor: number }; if (q.isMToonMaterial) { q.parametricRimColorFactor.set("#FFC7B0").multiplyScalar(0.35); q.rimLightingMixFactor = 0; } });
      sc.add(new THREE.AmbientLight("#ffe6ee", 1.05)); const k = new THREE.DirectionalLight("#fff1ea", 1.8); k.position.set(1.4, 1.6, 2.4); sc.add(k);
      const b = (n: string) => v.humanoid.getNormalizedBoneNode(n as never)!; b("leftUpperArm").rotation.z = 1.25; b("rightUpperArm").rotation.z = -1.25; b("head").rotation.set(0.02, 0.1 * (i % 2 ? 1 : -1), s.roll ?? 0.04); b("spine").rotation.y = 0.08 * (i % 2 ? 1 : -1);
      Object.entries(s.ex).forEach(([n, x]) => v.expressionManager!.setValue(n, x)); const cam = new THREE.PerspectiveCamera(20.5, W / Hh, 0.05, 20); const y = b("head").getWorldPosition(new THREE.Vector3()).y + 0.05; cam.position.set(0, y, 1.25); cam.lookAt(0, y, 0); const t = new THREE.Object3D(); t.position.copy(cam.position); sc.add(t); if (v.lookAt) v.lookAt.target = t;
      v.update(0); v.springBoneManager?.reset(); for (let j = 0; j < 60; j++) v.update(1 / 60); r.render(sc, cam); refs.current[i]!.getContext("2d")!.drawImage(r.domElement, 0, 0); VRMUtils.deepDispose(v.scene); }
    continueRender(h); })().catch(cancelRender); }, [h]);
  return <AbsoluteFill style={{ background: "linear-gradient(180deg,#FFF6F8,#FFE9EE)", fontFamily: "Montserrat" }}>
    <div style={{ textAlign: "center", marginTop: 34, font: "italic 700 84px/1.1 'Playfair Display'", color: "#D83A73" }}>Pilih karakter</div>
    <div style={{ display: "grid", gridTemplateColumns: "510px 510px", gap: 20, padding: "26px 20px" }}>{KATALOG.map((s, i) => <div key={i} style={{ position: "relative", height: 540, borderRadius: 40, overflow: "hidden", background: s.bg }}>
      <canvas ref={(e) => { refs.current[i] = e; }} width={1020} height={880} style={{ width: 510, height: 440, position: "absolute", top: 0, filter: "saturate(1.12) contrast(1.04)" }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 104, background: "#fff", padding: "14px 24px", boxSizing: "border-box", color: "#5A2447" }}><div style={{ font: "800 34px/1.15 Montserrat" }}>{s.nama}</div><div style={{ font: "700 22px/1.4 Montserrat", color: "#8A5A76" }}>{s.ket}</div></div></div>)}</div>
  </AbsoluteFill>;
};
