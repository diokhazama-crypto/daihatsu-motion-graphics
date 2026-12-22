import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, cancelRender, continueRender, delayRender, useCurrentFrame } from "remotion";
import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { buatAyla, RODA } from "./mobil";

const FPS = 30, DTK = 8; export const aylaMeta = { fps: FPS, durationInFrames: FPS * DTK };
const ss = (x: number, a: number, b: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const buat = (cv: HTMLCanvasElement) => {
  const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true }); r.setSize(1080, 1920, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  const s = new THREE.Scene(); s.background = new THREE.Color("#CFE0EE"); s.fog = new THREE.Fog("#CFE0EE", 14, 30); s.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), 0.03).texture; s.environmentIntensity = 0.5;
  const k = new THREE.DirectionalLight("#FFF6EA", 1.9); k.position.set(3.5, 6, 4.5); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, { left: -3.2, right: 3.2, top: 3.2, bottom: -3.2 }); k.shadow.bias = -0.0005; k.shadow.normalBias = 0.02; k.shadow.radius = 5; s.add(k);
  const rata = (g: THREE.BufferGeometry, c: string, y: number) => { const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: c, roughness: 0.85 })); m.rotation.x = -Math.PI / 2; m.position.y = y; m.receiveShadow = true; s.add(m); };
  rata(new THREE.CircleGeometry(40, 80), "#BFD2E2", -0.12); const pg = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.56, 0.12, 120), new THREE.MeshStandardMaterial({ color: "#F4F7FA", roughness: 0.5 })); pg.position.y = -0.06; pg.receiveShadow = true; s.add(pg);
  const { mobil, roda } = buatAyla(); s.add(mobil); const c = new THREE.PerspectiveCamera(25, 1080 / 1920, 0.1, 80);
  return (t: number) => { const a = (t / DTK) * Math.PI * 2 + 0.72, masuk = 1 - ss(t, 0, 1.3); mobil.rotation.y = -0.0; mobil.position.x = -masuk * 5; roda.forEach((q) => { q.rotation.z = (q.userData.sisi * masuk * 5) / RODA.r; }); const d = 11.6, y = 2.5 + Math.sin(a * 1) * 0.5; c.position.set(Math.cos(a) * d, y, Math.sin(a) * d); c.lookAt(0, 0.72, 0); r.render(s, c); };
};
export const Ayla: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS; const cv = useRef<HTMLCanvasElement>(null); const [w, setW] = useState<((t: number) => void) | null>(null); const [h] = useState(() => delayRender("ayla", { timeoutInMilliseconds: 160000 }));
  useEffect(() => { Promise.all(["700 30px Montserrat", "800 30px Montserrat", "italic 800 30px Montserrat"].map((x) => document.fonts.load(x))).then(() => setW(() => buat(cv.current!))).catch(cancelRender); }, []);
  useLayoutEffect(() => { if (!w) return; w(t); continueRender(h); }, [w, t, h]); const o = ss(t, 0.5, 1.2);
  return <AbsoluteFill style={{ background: "#CFE0EE" }}><canvas ref={cv} style={{ width: 1080, height: 1920 }} />
    <div style={{ position: "absolute", top: 210, width: "100%", textAlign: "center", opacity: o, transform: `translateY(${(1 - o) * 30}px)`, fontFamily: "Montserrat", color: "#17324A" }}><div style={{ fontWeight: 700, fontSize: 52 }}>Daihatsu</div><div style={{ fontWeight: 800, fontSize: 170, lineHeight: 1.05, color: "#C20E16", letterSpacing: -4 }}>Ayla</div></div></AbsoluteFill>;
};
