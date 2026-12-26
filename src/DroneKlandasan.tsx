import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/800.css";
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Easing, OffthreadVideo, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import data from "./drone.json";

// Drone POV 16:9. Gambar 3D dari drone/scene.py, teks & posisi penunjuk dari drone/make_overlay.py
const W = 1920, H = 1080, RED = "#E0162B";
const F = "Montserrat, Arial, sans-serif";
const SH = "0 2px 6px rgba(0,0,0,.65), 0 4px 26px rgba(0,0,0,.55)";
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = Easing.out(Easing.cubic);
type Stop = { side: string; title: string; body: string; f0: number; f1: number; track: number[][] };

const Callout: React.FC<{ s: Stop }> = ({ s }) => {
  const f = useCurrentFrame() - s.f0, n = s.f1 - s.f0;
  if (f < 0 || f > n) return null;
  const o = interpolate(f, [n - 12, n], [1, 0], cl);
  const dot = interpolate(f, [0, 9], [0, 1], { ...cl, easing: Easing.out(Easing.back(2)) });
  const line = interpolate(f, [5, 20], [0, 1], { ...cl, easing: out });
  const txt = interpolate(f, [14, 28], [0, 1], { ...cl, easing: out });
  const bar = interpolate(f, [20, 36], [0, 1], { ...cl, easing: out });
  const [x, y] = [s.track[f][0] * W, s.track[f][1] * H];
  const right = s.side === "right";
  const bx = right ? 1330 : 90, by = 92, ex = right ? bx - 18 : bx + 560, ey = by + 34;
  const kx = ex + (right ? -70 : 70);
  const L = Math.hypot(kx - x, ey - y) + 70;
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <div style={{ position: "absolute", left: bx - 90, top: by - 80, width: 720, height: 400, opacity: txt * 0.62, background: "radial-gradient(closest-side, rgba(10,14,24,.85), rgba(10,14,24,0))" }} />
      <svg width={W} height={H} style={{ position: "absolute", filter: "drop-shadow(0 1px 4px rgba(0,0,0,.6))" }}>
        <polyline points={`${x},${y} ${kx},${ey} ${ex},${ey}`} fill="none" stroke="#fff" strokeWidth={3.5} strokeDasharray={L} strokeDashoffset={L * (1 - line)} />
        <circle cx={x} cy={y} r={15 * dot} fill="#fff" /><circle cx={x} cy={y} r={9 * dot} fill={RED} />
        <circle cx={x} cy={y} r={15 + ((f * 0.9) % 36)} fill="none" stroke="#fff" strokeWidth={2} opacity={dot * (1 - ((f * 0.9) % 36) / 36) * 0.7} />
      </svg>
      <div style={{ position: "absolute", left: bx, top: by, width: 540, opacity: txt, transform: `translateY(${(1 - txt) * 16}px)`, fontFamily: F, color: "#fff", textShadow: SH }}>
        <div style={{ fontWeight: 800, fontSize: 45, lineHeight: 1.1, letterSpacing: 0.3 }}>{s.title}</div>
        <div style={{ width: 92 * bar, height: 7, background: RED, margin: "15px 0 16px" }} />
        <div style={{ fontWeight: 500, fontSize: 30, lineHeight: 1.38 }}>{s.body}</div>
      </div>
    </AbsoluteFill>
  );
};

const Title: React.FC<{ f0: number; f1?: number; title: string; sub: string; top: number }> = ({ f0, f1, title, sub, top }) => {
  const f = useCurrentFrame() - f0;
  if (f < 0) return null;
  const a = interpolate(f, [0, 18], [0, 1], { ...cl, easing: out }), b = interpolate(f, [12, 30], [0, 1], { ...cl, easing: out });
  const o = f1 ? interpolate(f, [f1 - f0 - 14, f1 - f0], [1, 0], cl) : 1;
  return (
    <div style={{ position: "absolute", top, width: W, textAlign: "center", opacity: o, fontFamily: F, color: "#fff", textShadow: SH }}>
      <div style={{ fontWeight: 800, fontSize: 96, letterSpacing: -1 + (1 - a) * 10, opacity: a }}>{title}</div>
      <div style={{ width: 120 * b, height: 8, background: RED, margin: "14px auto 18px" }} />
      <div style={{ fontWeight: 500, fontSize: 40, opacity: b }}>{sub}</div>
    </div>
  );
};

export const DroneKlandasan: React.FC = () => {
  const f = useCurrentFrame();
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all([document.fonts.load(`800 40px Montserrat`), document.fonts.load(`500 40px Montserrat`)]).then(() => continueRender(h)); }, [h]);
  const c = interpolate(f, [data.outro.f0 + 30, data.outro.f0 + 48], [0, 1], { ...cl, easing: out });
  const black = interpolate(f, [0, 14, data.durationInFrames - 22, data.durationInFrames - 2], [1, 0, 0, 1], cl);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <OffthreadVideo src={staticFile("drone/base.mp4")} muted />
      <Audio src={staticFile("drone/audio.wav")} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,0,.34) 100%)" }} />
      <Title {...data.intro} top={215} />
      {(data.stops as Stop[]).map((s) => <Callout key={s.title} s={s} />)}
      <Title {...data.outro} top={95} />
      <div style={{ position: "absolute", bottom: 88, width: W, display: "flex", justifyContent: "center", opacity: c, transform: `translateY(${(1 - c) * 20}px)` }}>
        <div style={{ background: RED, borderRadius: 14, padding: "20px 46px", fontFamily: F, color: "#fff", fontWeight: 800, fontSize: 50, display: "flex", gap: 24, alignItems: "baseline", boxShadow: "0 10px 40px rgba(0,0,0,.45)" }}>
          <span style={{ fontWeight: 500, fontSize: 36 }}>{data.outro.cta}</span>{data.outro.phone}
        </div>
      </div>
      <AbsoluteFill style={{ background: "#000", opacity: black }} />
    </AbsoluteFill>
  );
};
