import "@fontsource/montserrat/600.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Easing, cancelRender, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import { B, FPS, createWorld, ss } from "./world";

const PLUM = "#5A2447", ROSE = "#D83A73", SANS = "Montserrat, Arial, sans-serif";
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const TEKS = [
  { s: 0, e: B.cuci, no: "", a: "3 langkah", b: "Cegah komedo", c: "" },
  { s: B.cuci, e: B.lembap, no: "1", a: "Cuci muka", b: "Lembut saja", c: "2x sehari, jangan digosok keras" },
  { s: B.lembap, e: B.spf, no: "2", a: "Pelembap", b: "Tekstur ringan", c: "Pilih label non-comedogenic" },
  { s: B.spf, e: B.akhir, no: "3", a: "Sunscreen", b: "Setiap pagi", c: "Lindungi kulit dari sinar UV" },
  { s: B.akhir, e: 99, no: "", a: "Kuncinya", b: "Konsisten, ya!", c: "" },
];
const Teks: React.FC<{ t: number }> = ({ t }) => <>{TEKS.map((x, i) => {
  if (t < x.s || t >= x.e) return null;
  const k = (d: number) => (i ? interpolate(t, [x.s + d, x.s + d + 0.6], [0, 1], { ...cl, easing: Easing.out(Easing.poly(4)) }) : 1); const o = 1 - ss(t, x.e - 0.16, x.e);
  const rise = (d: number, n: React.ReactNode) => <div style={{ opacity: k(d), transform: `translateY(${(1 - k(d)) * 46}px)`, filter: `blur(${(1 - k(d)) * 10}px)` }}>{n}</div>;
  return <div key={i} style={{ position: "absolute", top: 150, width: "100%", textAlign: "center", opacity: o, textShadow: "0 0 30px rgba(255,255,255,.95), 0 0 70px rgba(255,255,255,.8)" }}>
    {rise(0.05, <div style={{ font: `700 52px/1.2 ${SANS}`, color: PLUM, letterSpacing: 1, display: "flex", justifyContent: "center", alignItems: "center", gap: 20 }}>{x.no && <span style={{ width: 70, height: 70, borderRadius: 40, background: ROSE, color: "#fff", display: "grid", placeItems: "center", font: `800 42px/1 ${SANS}`, textShadow: "none", boxShadow: "0 8px 24px rgba(216,58,115,.35)" }}>{x.no}</span>}{x.a}</div>)}
    {rise(0.14, <div style={{ font: "italic 700 128px/1.14 'Playfair Display', serif", color: ROSE, letterSpacing: -2 }}>{x.b}</div>)}
    {x.c && <div style={{ position: "fixed", top: 1560, left: 0, width: "100%", display: "flex", justifyContent: "center" }}>{rise(0.4, <div style={{ font: `700 41px/1 ${SANS}`, color: PLUM, background: "rgba(255,255,255,.9)", padding: "28px 44px", borderRadius: 60, boxShadow: "0 14px 44px rgba(160,60,100,.25)", textShadow: "none" }}>{x.c}</div>)}</div>}
  </div>;
})}</>;

export const Glow: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS; const bg = useRef<HTMLCanvasElement>(null), ch = useRef<HTMLCanvasElement>(null), fg = useRef<HTMLCanvasElement>(null), bl = useRef<HTMLCanvasElement>(null);
  const [w, setW] = useState<Awaited<ReturnType<typeof createWorld>> | null>(null); const [h] = useState(() => delayRender("memuat karakter", { timeoutInMilliseconds: 110000 }));
  useEffect(() => { Promise.all(["600 30px Montserrat", "700 30px Montserrat", "800 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => createWorld({ bg: bg.current!, ch: ch.current!, fg: fg.current! })).then(setW).catch(cancelRender); }, []);
  useLayoutEffect(() => { if (!w) return; w.draw(f); const g = bl.current!.getContext("2d")!; g.clearRect(0, 0, 270, 480); g.drawImage(ch.current!, 0, 0, 270, 480); continueRender(h); }, [w, f, h]);
  const full: React.CSSProperties = { position: "absolute", width: 1080, height: 1920 };
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#BFDDFB 0%,#E4DBFA 34%,#FFDCE6 62%,#FFEBD2 100%)" }}>
      <Audio src={staticFile("glow_audio.wav")} />
      <canvas ref={bg} style={{ ...full, filter: "blur(5px) saturate(1.05)", transform: "scale(1.02)" }} />
      <div style={{ ...full, background: "radial-gradient(circle at 84% 16%, rgba(255,246,214,.95), rgba(255,226,180,.45) 26%, transparent 58%)" }} />
      {/* bokeh & cahaya */}
      <svg style={full} viewBox="0 0 1080 1920">{Array.from({ length: 16 }, (_, i) => { const a = (i * 137.5) % 1080, y = (((i * 311) % 1920) - t * (22 + (i % 5) * 9) + 3840) % 1920; return <circle key={i} cx={a + Math.sin(t + i) * 22} cy={y} r={16 + ((i * 29) % 46)} fill={["#fff", "#FFE7B8", "#FFCFE0"][i % 3]} opacity={0.13 + 0.09 * Math.sin(t * 1.6 + i * 2)} />; })}</svg>
      <canvas ref={ch} style={{ ...full, filter: "saturate(1.16) contrast(1.05)" }} />
      <canvas ref={bl} width={270} height={480} style={{ ...full, filter: "blur(22px) brightness(1.05)", mixBlendMode: "screen", opacity: 0.16 }} />
      <canvas ref={fg} style={{ ...full, filter: "blur(9px)" }} />
      <div style={{ ...full, background: "radial-gradient(ellipse at 90% 6%, rgba(255,236,196,.4), transparent 42%), linear-gradient(180deg, rgba(255,255,255,.32), transparent 22%)", mixBlendMode: "screen" }} />
      <Teks t={t} />
      <div style={{ ...full, background: "#fff", opacity: 0.55 * (1 - ss(t, 0, 0.35)) * (f > 2 ? 1 : 0) }} />
    </AbsoluteFill>
  );
};
