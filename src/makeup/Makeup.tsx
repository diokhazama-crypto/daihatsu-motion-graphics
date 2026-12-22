import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Easing, cancelRender, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import { ss } from "../glow/world";
import { B, FPS, createWorld, garis } from "./world";

const PLUM = "#5A2447", ROSE = "#D83A73", ABU = "#6F6A7D", SANS = "Montserrat, Arial, sans-serif"; const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = (t: number, a: number, d = 0.35) => interpolate(t, [a, a + d], [0, 1], { ...cl, easing: Easing.out(Easing.poly(4)) });
const BABAK: [number, string, string, string, string?][] = [
  [0, "Makeup", "Apa bedanya?", "Lihat wajah yang sama, dua sisi"],
  [B.dasar, "Foundation", "Ratakan kulit", "Menyamarkan kemerahan, jerawat, mata panda", "1"], [B.blush, "Blush on", "Pipi merona", "Wajah terlihat lebih segar", "2"], [B.mata, "Eyeshadow & eyeliner", "Mata tegas", "Mata tampak lebih hidup", "3"], [B.bibir, "Lipstik", "Bibir cerah", "Warna bibir jadi pusat perhatian", "4"],
  [B.banding, "Wajah yang sama", "Beda, kan?", "Kulit lebih rata, mata tegas, bibir cerah"], [9.0, "Dengan atau tanpa makeup", "Tetap cantik", "Simpan buat contekan makeup harianmu"],
];
const Rias: React.FC<{ t: number }> = ({ t }) => <svg viewBox="0 0 1080 1920" style={{ position: "absolute", width: 1080, height: 1920, filter: "blur(4px)", transform: "scale(1.02)" }}>
  <defs><linearGradient id="w" x2="0" y2="1"><stop offset="0" stopColor="#FFE9EF" /><stop offset="1" stopColor="#FFC3D3" /></linearGradient><radialGradient id="k"><stop offset="0" stopColor="#FFFDFB" /><stop offset="1" stopColor="#FFE4E4" /></radialGradient></defs>
  <rect width="1080" height="1920" fill="url(#w)" />{Array.from({ length: 13 }, (_, i) => <rect key={i} x={i * 90 - 8} width="4" height="1920" fill="#fff" opacity=".45" />)}
  <circle cx="540" cy="880" r="505" fill="#F2BE92" /><circle cx="540" cy="880" r="470" fill="url(#k)" />
  {Array.from({ length: 20 }, (_, i) => { const a = (i / 20) * 6.283; return <g key={i}><circle cx={540 + Math.cos(a) * 488} cy={880 + Math.sin(a) * 488} r="46" fill="#FFF3C9" opacity={0.4 + 0.14 * Math.sin(t * 2.5 + i)} /><circle cx={540 + Math.cos(a) * 488} cy={880 + Math.sin(a) * 488} r="25" fill="#FFFBEA" /></g>; })}
  <rect y="1500" width="1080" height="420" fill="#FFF6F6" /><rect y="1488" width="1080" height="22" fill="#F2BE92" />
</svg>;
export const Makeup: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS; const cv = useRef<HTMLCanvasElement>(null), bl = useRef<HTMLCanvasElement>(null); const [w, setW] = useState<Awaited<ReturnType<typeof createWorld>> | null>(null); const [h] = useState(() => delayRender("makeup", { timeoutInMilliseconds: 160000 }));
  useEffect(() => { Promise.all(["700 30px Montserrat", "800 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => createWorld(cv.current!)).then(setW).catch(cancelRender); }, []);
  useLayoutEffect(() => { if (!w) return; w.draw(f); const g = bl.current!.getContext("2d")!; g.clearRect(0, 0, 216, 384); g.drawImage(cv.current!, 0, 0, 216, 384); continueRender(h); }, [w, f, h]);
  let i = BABAK.length - 1; while (i > 0 && t < BABAK[i][0]) i--; const [s, a, b, c, no] = BABAK[i]; const e = BABAK[i + 1]?.[0] ?? 99; const o = 1 - ss(t, e - 0.1, e), k = (d: number) => (i ? out(t, s + d) : 1);
  const full: React.CSSProperties = { position: "absolute", width: 1080, height: 1920 }; const g = garis(t), x = g * 1080, ada = g > 0 && g < 1;
  const label = (kiri: boolean) => { const lebar = kiri ? x : 1080 - x; const q = Math.max(0, Math.min(1, (lebar - 190) / 130)); return <div style={{ position: "absolute", top: 1345, left: kiri ? Math.min(x / 2, 250) : Math.max((x + 1080) / 2, 830), transform: `translateX(-50%) scale(${0.7 + 0.3 * q})`, opacity: ada ? q : 0, background: kiri ? ABU : ROSE, color: "#fff", border: "5px solid #fff", borderRadius: 60, padding: "18px 34px", font: `800 42px/1 ${SANS}`, whiteSpace: "nowrap", boxShadow: "0 12px 30px rgba(100,30,70,.25)" }}>{kiri ? "Sebelum" : "Sesudah"}</div>; };
  return <AbsoluteFill style={{ background: "#FFE3EA" }}>
    <Audio src={staticFile("makeup_audio.wav")} /><Rias t={t} />
    {ada && <div style={{ ...full, width: x, background: "rgba(150,155,185,.34)", opacity: 1 - ss(g, 0.6, 0.98) * (t < 3 ? 1 : 0) }} />}
    <div style={{ ...full, background: "linear-gradient(180deg, rgba(255,255,255,.72), rgba(255,255,255,.35) 18%, transparent 28%)" }} />
    <canvas ref={cv} style={{ ...full, filter: "saturate(1.12) contrast(1.04)" }} /><canvas ref={bl} width={216} height={384} style={{ ...full, filter: "blur(16px)", mixBlendMode: "screen", opacity: 0.1 }} />
    {ada && <><div style={{ position: "absolute", left: x - 5, top: 400, width: 10, height: 1070, borderRadius: 9, background: "#fff", boxShadow: "0 0 24px rgba(90,36,71,.45)" }} /><div style={{ position: "absolute", left: x - 46, top: 1160, width: 92, height: 92, borderRadius: 60, background: "#fff", display: "grid", placeItems: "center", boxShadow: "0 8px 24px rgba(90,36,71,.4)" }}><svg width="56" height="34" viewBox="0 0 56 34"><path d="M16 4 L4 17 L16 30 M40 4 L52 17 L40 30" fill="none" stroke={ROSE} strokeWidth="7" strokeLinecap="round" strokeLinejoin="round" /></svg></div></>}
    {label(true)}{label(false)}
    <div style={{ position: "absolute", top: 138, width: "100%", textAlign: "center", opacity: o, textShadow: "0 0 24px rgba(255,255,255,.95), 0 0 60px rgba(255,255,255,.85)" }}>
      <div style={{ font: `700 54px/1.25 ${SANS}`, color: PLUM, display: "flex", justifyContent: "center", alignItems: "center", gap: 18, opacity: k(0), transform: `translateY(${(1 - k(0)) * 40}px)` }}>{no && <span style={{ width: 70, height: 70, borderRadius: 40, background: ROSE, color: "#fff", display: "grid", placeItems: "center", font: `800 42px/1 ${SANS}`, textShadow: "none" }}>{no}</span>}{a}</div>
      <div style={{ font: "italic 700 124px/1.16 'Playfair Display', serif", color: ROSE, letterSpacing: -2, opacity: k(0.07), transform: `translateY(${(1 - k(0.07)) * 40}px)` }}>{b}</div></div>
    <div style={{ position: "absolute", left: 70, right: 70, top: 1500, display: "flex", justifyContent: "center", opacity: o * k(0.12) }}><div style={{ background: "rgba(255,255,255,.95)", borderRadius: 40, padding: "24px 40px", maxWidth: 860, textAlign: "center", textWrap: "balance", font: `800 46px/1.32 ${SANS}`, color: PLUM, boxShadow: "0 14px 44px rgba(140,60,100,.22)" }}>{c}</div></div>
  </AbsoluteFill>;
};
export const makeupMeta = { fps: FPS, durationInFrames: B.end * FPS };
