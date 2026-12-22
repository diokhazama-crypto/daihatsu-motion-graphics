import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Easing, cancelRender, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import { ss } from "../glow/world";
import { B, FPS, LABEL, bell, createWorld } from "./world";

const TUA = "#17405C", BIRU = "#0E86A8", SANS = "Montserrat, Arial, sans-serif"; const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = (t: number, a: number, d = 0.4) => interpolate(t, [a, a + d], [0, 1], { ...cl, easing: Easing.out(Easing.poly(4)) });
const BABAK: [number, string, string, string, string?][] = [
  [0, "Kenapa gigi", "Bisa bolong?", "Bukan karena ulat gigi, lho"],
  [B.gula, "Sisa gula", "Dimakan bakteri", "Bakteri di gigi suka sisa makanan manis", "1"],
  [B.asam, "Bakteri membuat", "Asam perusak", "Asam mengikis gigi sampai bolong dan kena saraf", "2"],
  [B.sikat, "Cegah dengan", "Sikat gigi", "2x sehari, pakai pasta gigi berfluoride", "3"],
  [B.akhir, "Kurangi manis,", "Senyum sehat", "Rutin periksa ke dokter gigi, ya"],
];
const KamarMandi: React.FC = () => <svg viewBox="0 0 1080 1920" style={{ position: "absolute", width: 1080, height: 1920, filter: "blur(5px)", transform: "scale(1.03)" }}>
  <defs><linearGradient id="d" x2="0" y2="1"><stop offset="0" stopColor="#E6FAF8" /><stop offset="1" stopColor="#A9E2E0" /></linearGradient><linearGradient id="m" x2="1" y2="1"><stop offset="0" stopColor="#FFFFFF" /><stop offset=".5" stopColor="#DDF1FA" /><stop offset="1" stopColor="#F7FDFF" /></linearGradient></defs>
  <rect width="1080" height="1920" fill="url(#d)" />{Array.from({ length: 13 }, (_, y) => Array.from({ length: 8 }, (_, x) => <rect key={`${x}${y}`} x={x * 150 - 60} y={y * 150 + 10} width="140" height="140" rx="16" fill="#fff" opacity={0.28 + ((x * 3 + y * 5) % 4) * 0.08} />))}
  <circle cx="770" cy="640" r="345" fill="#F2C48E" /><circle cx="770" cy="640" r="318" fill="url(#m)" /><path d="M590 800 L860 420 M660 850 L940 460" stroke="#fff" strokeWidth="34" opacity=".8" strokeLinecap="round" />
  <rect x="-20" y="900" width="420" height="32" rx="10" fill="#EDB982" /><rect x="60" y="770" width="92" height="130" rx="20" fill="#FF9DB8" /><rect x="86" y="640" width="16" height="150" rx="8" fill="#5CC8C0" /><rect x="118" y="660" width="16" height="130" rx="8" fill="#FFD25E" /><rect x="190" y="800" width="80" height="100" rx="16" fill="#fff" />{[0, 1, 2, 3, 4].map((i) => <ellipse key={i} cx={230 + (i - 2) * 26} cy={755 - (i % 2) * 34} rx="26" ry="50" fill={i % 2 ? "#5FB98A" : "#7FCF9F"} transform={`rotate(${(i - 2) * 22} ${230 + (i - 2) * 26} 790)`} />)}
  <rect y="1330" width="1080" height="600" fill="#fff" opacity=".75" /><rect y="1318" width="1080" height="24" fill="#F2C48E" />
</svg>;
export const Gigi: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS; const cv = useRef<HTMLCanvasElement>(null), bl = useRef<HTMLCanvasElement>(null); const [w, setW] = useState<Awaited<ReturnType<typeof createWorld>> | null>(null); const [h] = useState(() => delayRender("gigi", { timeoutInMilliseconds: 160000 })); const [lb, setLb] = useState<number[][] | null>(null);
  useEffect(() => { Promise.all(["700 30px Montserrat", "800 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => createWorld(cv.current!)).then(setW).catch(cancelRender); }, []);
  useLayoutEffect(() => { if (!w) return; const d = delayRender("gambar"); setLb(w.draw(f)); const g = bl.current!.getContext("2d")!; g.clearRect(0, 0, 216, 384); g.drawImage(cv.current!, 0, 0, 216, 384); continueRender(h); continueRender(d); }, [w, f, h]);
  let i = BABAK.length - 1; while (i > 0 && t < BABAK[i][0]) i--; const [s, a, b, c, no] = BABAK[i]; const e = BABAK[i + 1]?.[0] ?? 99; const o = 1 - ss(t, e - 0.12, e), k = (d: number) => (i ? out(t, s + d) : 1); const gigi = t >= B.gula && t < B.akhir; const asam = bell(t, B.asam, B.sikat, 0.4);
  const full: React.CSSProperties = { position: "absolute", width: 1080, height: 1920 }; const flash = Math.max(...[B.gula, B.sikat, B.akhir].map((x) => Math.max(0, 1 - Math.abs(t - x + 0.017) / 0.2)));
  return <AbsoluteFill style={{ background: "#DFF6F6" }}>
    <Audio src={staticFile("gigi_audio.wav")} />
    {gigi ? <div style={{ ...full, background: `linear-gradient(180deg,#D9F5F8 0%,#FFE9EE 45%,#FFC4D0 100%)` }}><div style={{ ...full, opacity: asam, background: "linear-gradient(180deg,#F1F8C8 0%,#FFE6D2 45%,#FFB3BE 100%)" }} /></div> : <KamarMandi />}
    <svg style={full} viewBox="0 0 1080 1920">{Array.from({ length: 16 }, (_, j) => { const y = (((j * 311) % 1920) - t * (50 + (j % 5) * 18) + 5760) % 1920; return <circle key={j} cx={((j * 137.5) % 1080) + Math.sin(t + j) * 22} cy={y} r={14 + ((j * 29) % 44)} fill="#fff" opacity={0.28} />; })}</svg>
    <div style={{ ...full, background: "linear-gradient(180deg, rgba(255,255,255,.65), rgba(255,255,255,.25) 18%, transparent 30%)" }} />
    <canvas ref={cv} style={{ ...full, filter: "saturate(1.14) contrast(1.04)" }} /><canvas ref={bl} width={216} height={384} style={{ ...full, filter: "blur(16px)", mixBlendMode: "screen", opacity: 0.14 }} />
    {gigi && lb && <svg style={full} viewBox="0 0 1080 1920">{LABEL.map((l, j) => { const q = out(t, l.a, 0.35) * (1 - ss(t, B.sikat - 0.2, B.sikat)); if (q <= 0) return null; const [x, y] = lb[j], X = l.x - 100; return <g key={j} opacity={q}><path d={`M${x} ${y} L${x + (X - x) * q} ${y + (l.y - y) * q}`} stroke={TUA} strokeWidth="6" /><circle cx={x} cy={y} r="13" fill="#fff" stroke={TUA} strokeWidth="6" /><g transform={`translate(${l.x} ${l.y}) scale(${0.7 + 0.3 * q})`}><rect x="-105" y="-38" width="210" height="76" rx="38" fill={["#fff", "#FFE3A6", "#FF6F86"][j]} stroke={TUA} strokeWidth="5" /><text textAnchor="middle" y="14" style={{ font: `800 40px ${SANS}` }} fill={j === 2 ? "#fff" : TUA}>{l.n}</text></g></g>; })}</svg>}
    <div style={{ ...full, background: "#fff", opacity: flash * 0.35 }} />
    <div style={{ position: "absolute", top: 138, width: "100%", textAlign: "center", opacity: o, textShadow: "0 0 24px rgba(255,255,255,.95), 0 0 60px rgba(255,255,255,.85)" }}>
      <div style={{ font: `700 54px/1.25 ${SANS}`, color: TUA, display: "flex", justifyContent: "center", alignItems: "center", gap: 18, opacity: k(0), transform: `translateY(${(1 - k(0)) * 40}px)` }}>{no && <span style={{ width: 70, height: 70, borderRadius: 40, background: BIRU, color: "#fff", display: "grid", placeItems: "center", font: `800 42px/1 ${SANS}`, textShadow: "none" }}>{no}</span>}{a}</div>
      <div style={{ font: "italic 700 124px/1.16 'Playfair Display', serif", color: BIRU, letterSpacing: -2, opacity: k(0.08), transform: `translateY(${(1 - k(0.08)) * 40}px)` }}>{b}</div></div>
    <div style={{ position: "absolute", left: 70, right: 70, top: 1500, display: "flex", justifyContent: "center", opacity: o * k(0.15) }}><div style={{ background: "rgba(255,255,255,.95)", borderRadius: 40, padding: "24px 40px", maxWidth: 860, textAlign: "center", textWrap: "balance", font: `800 48px/1.32 ${SANS}`, color: TUA, boxShadow: "0 14px 44px rgba(20,90,120,.2)" }}>{c}</div></div>
  </AbsoluteFill>;
};
export const gigiMeta = { fps: FPS, durationInFrames: B.end * FPS };
