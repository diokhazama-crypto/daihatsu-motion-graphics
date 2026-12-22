import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useRef, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, staticFile } from "remotion";
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { VRM, VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";

const LIST = [{ f: "a", n: "Baju A", bg: "#FFD9E2" }, { f: "b", n: "Baju B", bg: "#DDD8FA" }, { f: "c", n: "Baju C", bg: "#D2E8F7" }];
const W = 336, H = 860;
/** Katalog baju bawaan stok: tampak depan & belakang, seluruh badan. */
export const Baju: React.FC = () => {
  const refs = useRef<(HTMLCanvasElement | null)[]>([]); const [h] = useState(() => delayRender("baju", { timeoutInMilliseconds: 160000 }));
  useEffect(() => { (async () => {
    await Promise.all(["800 30px Montserrat", "700 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x)));
    const r = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true }); r.setSize(W * 2, H * 2, false); const L = new GLTFLoader(); L.register((p) => new VRMLoaderPlugin(p));
    for (let i = 0; i < 3; i++) { const v = (await L.loadAsync(staticFile(`vrm/${LIST[i].f}.vrm`))).userData.vrm as VRM; VRMUtils.rotateVRM0(v); const sc = new THREE.Scene(); const piv = new THREE.Group(); piv.add(v.scene); sc.add(piv); v.scene.traverse((q) => (q.frustumCulled = false));
      v.materials?.forEach((m) => { const q = m as unknown as { isMToonMaterial?: boolean; rimLightingMixFactor: number; parametricRimColorFactor: THREE.Color }; if (q.isMToonMaterial) { q.parametricRimColorFactor.set("#FFC7B0").multiplyScalar(0.3); q.rimLightingMixFactor = 0; } });
      sc.add(new THREE.AmbientLight("#fff0f2", 1.15)); const k = new THREE.DirectionalLight("#fff4ee", 1.8); k.position.set(1.2, 1.8, 2.6); sc.add(k);
      const b = (n: string) => v.humanoid.getNormalizedBoneNode(n as never)!; b("leftUpperArm").rotation.z = 1.12; b("rightUpperArm").rotation.z = -1.12; b("leftLowerArm").rotation.z = 0.12; b("rightLowerArm").rotation.z = -0.12; v.expressionManager!.setValue("relaxed", 0.4);
      v.update(0); v.springBoneManager?.reset(); for (let j = 0; j < 60; j++) v.update(1 / 60); const box = new THREE.Box3().setFromObject(v.scene); const top = b("head").getWorldPosition(new THREE.Vector3()).y + 0.27; const cy = (top + box.min.y) / 2, hh = (top - box.min.y) * 1.06; const cam = new THREE.PerspectiveCamera(16, W / H, 0.05, 40); const d = hh / 2 / Math.tan((8 * Math.PI) / 180); cam.position.set(0, cy, d); cam.lookAt(0, cy, 0);
      [0.18, Math.PI + 0.18].forEach((a, q) => { piv.rotation.y = a; piv.updateMatrixWorld(true); r.render(sc, cam); refs.current[i * 2 + q]!.getContext("2d")!.drawImage(r.domElement, 0, 0); }); VRMUtils.deepDispose(v.scene); }
    continueRender(h); })().catch(cancelRender); }, [h]);
  return <AbsoluteFill style={{ background: "linear-gradient(180deg,#FFF6F8,#FFE9EE)", color: "#5A2447" }}>
    <div style={{ textAlign: "center", marginTop: 30, font: "italic 700 84px/1.1 'Playfair Display'", color: "#D83A73" }}>Baju bawaan stok</div>
    {[0, 1].map((q) => <div key={q} style={{ display: "flex", gap: 16, padding: "18px 20px 0" }}>{LIST.map((s, i) => <div key={s.f} style={{ position: "relative", width: W, height: H + 62, borderRadius: 34, overflow: "hidden", background: s.bg }}><canvas ref={(e) => { refs.current[i * 2 + q] = e; }} width={W * 2} height={H * 2} style={{ width: W, height: H, position: "absolute", filter: "saturate(1.1) contrast(1.03)" }} /><div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: 62, background: "#fff", display: "grid", placeItems: "center", font: "800 28px/1 Montserrat" }}>{s.n}, {q ? "belakang" : "depan"}</div></div>)}</div>)}
  </AbsoluteFill>;
};
