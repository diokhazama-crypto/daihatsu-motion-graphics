import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Easing, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import { ANCHOR, cameraAt, createSkin, ss } from "./skin3d";

const INK = "#2B1B3D", PINK = "#E8336D", SANS = "Montserrat, Arial, sans-serif";
const out = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.poly(4)) });
const pop = (t: number, a: number, d = 0.4) => interpolate(t, [a, a + d], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.back(1.8)) });

const TEKS = [
  { s: 0, e: 1.95, a: "Titik hitam di hidung", b: "itu kotoran?" },
  { s: 1.95, e: 3.85, a: "Di bawah pori, ada", b: "kelenjar minyak" },
  { s: 3.85, e: 5.95, a: "Minyak + sel kulit mati", b: "menyumbat pori" },
  { s: 5.95, e: 8.05, a: "Kena udara, sumbatan", b: "berubah jadi hitam" },
  { s: 8.05, e: 99, a: "Jadi, komedo itu", b: "bukan kotoran!" },
];

const Judul: React.FC<{ t: number }> = ({ t }) => (<>
  {TEKS.map((x, i) => {
    if (t < x.s || t >= x.e) return null;
    const row = (k: number, n: React.ReactNode) => { const p = i === 0 ? 1 : out(t, x.s + k * 0.09); return <div style={{ overflow: "hidden", padding: "2px 20px 16px" }}><div style={{ transform: `translateY(${(1 - p) * 120}%)` }}>{n}</div></div>; };
    return <div key={i} style={{ position: "absolute", top: 185, width: "100%", textAlign: "center", opacity: 1 - ss(t, x.e - 0.1, x.e) }}>
      {row(0, <div style={{ font: `800 64px/1.12 ${SANS}`, color: INK, letterSpacing: -1.5 }}>{x.a}</div>)}
      {row(1, <div style={{ font: "italic 700 108px/1.12 'Playfair Display', serif", color: PINK, letterSpacing: -1 }}>{x.b}</div>)}
    </div>;
  })}
</>);

// Wajah pembuka: lapisan-lapisan dengan paralaks
const DOTS = [[-62, 60], [-28, 22], [18, 48], [52, 8], [-8, 92], [66, 74], [-84, 104], [34, 112], [-40, 128], [4, -14]];
const Wajah: React.FC<{ t: number }> = ({ t }) => {
  const sw = Math.sin(t * 1.5 - 0.7) * 22;
  const z = 1 + 0.1 * ss(t, 0, 1.6);
  const blink = Math.abs(t - 0.62) < 0.08 ? 0.08 : 1;
  const L = ({ d, children }: { d: number; children: React.ReactNode }) => <g transform={`translate(${sw * d} 0)`}>{children}</g>;
  return (
    <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: "absolute" }}>
      <defs>
        <linearGradient id="kf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFE0C4" /><stop offset="1" stopColor="#F2AD88" /></linearGradient>
        <radialGradient id="kn" cx=".4" cy=".35"><stop offset="0" stopColor="#FFE9D4" /><stop offset=".65" stopColor="#FBC7A2" /><stop offset="1" stopColor="#E99A78" /></radialGradient>
        <radialGradient id="kb"><stop offset="0" stopColor="#FF7E86" stopOpacity=".6" /><stop offset="1" stopColor="#FF7E86" stopOpacity="0" /></radialGradient>
        <linearGradient id="kh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#5B3350" /><stop offset="1" stopColor="#2B1B3D" /></linearGradient>
        <filter id="ks" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="14" dy="26" stdDeviation="20" floodColor="#8A3B45" floodOpacity=".38" /></filter>
      </defs>
      <g transform={`translate(${540 * (1 - z)} ${1200 * (1 - z)}) scale(${z})`}>
        <L d={-1.1}><path d="M120 1950 V1000 Q120 540 540 540 Q960 540 960 1000 V1950Z" fill="url(#kh)" filter="url(#ks)" /></L>
        <L d={-0.6}><path d="M400 1600 h280 v400 h-280z" fill="#E39B7C" /><path d="M150 1950 Q180 1760 420 1730 Q540 1830 660 1730 Q900 1760 930 1950Z" fill="#7C6BE0" /></L>
        <L d={0}><path d="M195 1090 Q195 640 540 640 Q885 640 885 1090 Q885 1420 700 1610 Q540 1740 380 1610 Q195 1420 195 1090Z" fill="url(#kf)" filter="url(#ks)" /></L>
        <L d={0.5}>
          <circle cx="320" cy="1290" r="115" fill="url(#kb)" /><circle cx="760" cy="1290" r="115" fill="url(#kb)" />
          {[370, 710].map((x, i) => <g key={x}>
            <path d={`M${x - 78} ${925 + i * 0} Q${x} 872 ${x + 78} 925`} stroke="#3A2136" strokeWidth="24" fill="none" strokeLinecap="round" />
            <g transform={`translate(${x} 1055) scale(1 ${blink})`}><ellipse rx="72" ry="80" fill="#fff" stroke={INK} strokeWidth="9" /><ellipse cx={i ? -20 : 20} cy="22" rx="42" ry="48" fill="#4A2A3C" /><circle cx={i ? -36 : 4} cy="2" r="15" fill="#fff" /></g></g>)}
          <path d="M450 1500 Q540 1470 630 1500" stroke={INK} strokeWidth="14" fill="none" strokeLinecap="round" />
        </L>
        <L d={0.75}><path d="M200 900 Q230 610 540 600 Q850 610 880 900 Q800 760 610 745 Q400 740 200 900Z" fill="url(#kh)" filter="url(#ks)" /></L>
        <L d={1.6}>
          <g filter="url(#ks)"><path d="M500 1120 Q540 1080 580 1120 Q600 1210 668 1275 Q700 1360 610 1372 Q540 1406 470 1372 Q380 1360 412 1275 Q480 1210 500 1120Z" fill="url(#kn)" /></g>
          <path d="M452 1352 q24 -24 46 4 M582 1356 q24 -28 46 -4" stroke="#B9614F" strokeWidth="11" fill="none" strokeLinecap="round" />
          {DOTS.map(([x, y], i) => <circle key={i} cx={540 + x * 0.92} cy={1230 + y * 0.92} r={5.5 + (i % 3) * 1.6} fill="#3B211E" />)}
        </L>
      </g>
    </svg>
  );
};

const Kanvas: React.FC<{ t: number }> = ({ t }) => {
  const ref = useRef<HTMLCanvasElement>(null); const eng = useRef<ReturnType<typeof createSkin> | null>(null);
  useLayoutEffect(() => { if (!ref.current) return; eng.current ??= createSkin(ref.current); eng.current.draw(t); }, [t]);
  return <canvas ref={ref} width={1080} height={1920} style={{ position: "absolute", width: 1080, height: 1920 }} />;
};

const cam = new THREE.PerspectiveCamera(30, 1080 / 1920, 0.1, 60);
const Label: React.FC<{ t: number; a: number; b: number; at: string; x: number; y: number; text: string; c: string }> = ({ t, a, b, at, x, y, text, c }) => {
  const k = pop(t, a) * (1 - ss(t, b - 0.15, b)); if (k <= 0) return null;
  cameraAt(t, cam); const v = new THREE.Vector3(...(ANCHOR[at] as [number, number, number])).project(cam); const px = (v.x + 1) * 540, py = (1 - v.y) * 960;
  const w = text.length * 25 + 76; const l = out(t, a, 0.35);
  return <g opacity={Math.min(1, k * 1.5)}>
    <path d={`M${x} ${y} L${x + (px - x) * l} ${y + (py - y) * l}`} stroke="#fff" strokeWidth="13" strokeLinecap="round" /><path d={`M${x} ${y} L${x + (px - x) * l} ${y + (py - y) * l}`} stroke={c} strokeWidth="6" strokeLinecap="round" />
    <circle cx={px} cy={py} r={14 * l} fill={c} stroke="#fff" strokeWidth="6" />
    <g transform={`translate(${x} ${y}) scale(${k})`}><rect x={-w / 2} y="-42" width={w} height="84" rx="42" fill={c} stroke="#fff" strokeWidth="6" /><text textAnchor="middle" dominantBaseline="central" y="2" fontFamily={SANS} fontWeight="800" fontSize="40" fill="#fff">{text}</text></g>
  </g>;
};

export const Komedo: React.FC = () => {
  const { fps } = useVideoConfig(); const t = useCurrentFrame() / fps;
  const [ready, setReady] = useState(false); const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all(["700 30px Montserrat", "800 60px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => setReady(true)); }, []);
  useEffect(() => { if (ready) continueRender(h); }, [ready, h]);
  // kaca pembesar: datang ke hidung lalu membesar menjadi seluruh layar
  const come = out(t, 0.35, 0.75), grow = interpolate(t, [1.35, 2.0], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const lx = 1300 + (560 - 1300) * come, ly = 1650 + (1270 - 1650) * come, r = 205 + grow * 1500;
  const inside = ss(t, 1.3, 1.65);
  const bg = "radial-gradient(circle at 50% 55%, #FFFFFF 0%, #FFE9E6 45%, #F8C9D2 100%)";
  if (!ready) return null;
  return (
    <AbsoluteFill style={{ background: bg }}>
      <Audio src={staticFile("komedo_audio.wav")} />
      {t < 2.05 && <>
        <Wajah t={t} />
        <div style={{ position: "absolute", inset: 0, clipPath: `circle(${r}px at ${lx}px ${ly}px)` }}>
          <div style={{ position: "absolute", inset: 0, background: "#FFDCC5" }}><div style={{ position: "absolute", inset: 0, transformOrigin: "555px 1270px", transform: `translate(${(lx - 560) * 0.6}px, ${(ly - 1270) * 0.6}px) scale(2.1)` }}><Wajah t={t} /></div></div>
          <div style={{ position: "absolute", inset: 0, background: bg, opacity: inside }} />
        </div>
      </>}
      {t > 1.25 && <div style={{ position: "absolute", inset: 0, opacity: inside, clipPath: t < 2.05 ? `circle(${r}px at ${lx}px ${ly}px)` : undefined }}><Kanvas t={t} /></div>}
      {t < 2.05 && <svg width="1080" height="1920" style={{ position: "absolute" }}><g opacity={1 - ss(t, 1.8, 2.0)} transform={`translate(${lx} ${ly})`}>
        <path d={`M${r * 0.74} ${r * 0.74} l190 190`} stroke={INK} strokeWidth="66" strokeLinecap="round" /><path d={`M${r * 0.74 + 40} ${r * 0.74 + 40} l145 145`} stroke={PINK} strokeWidth="42" strokeLinecap="round" />
        <circle r={r} fill="none" stroke={INK} strokeWidth="34" /><circle r={r} fill="none" stroke="#fff" strokeWidth="14" /><path d={`M${-r * 0.72} ${-r * 0.32} A${r * 0.79} ${r * 0.79} 0 0 1 ${-r * 0.22} ${-r * 0.76}`} stroke="#fff" strokeWidth="16" fill="none" strokeLinecap="round" opacity=".8" /></g></svg>}
      <svg width="1080" height="1920" style={{ position: "absolute" }}>
        <Label t={t} a={2.25} b={3.9} at="gland" x={800} y={1500} text="Kelenjar minyak" c="#D97A00" />
        <Label t={t} a={4.15} b={5.95} at="cell" x={225} y={760} text="Sel kulit mati" c="#A8563F" />
        <Label t={t} a={4.75} b={5.95} at="plug" x={850} y={650} text="Minyak" c="#D97A00" />
        <Label t={t} a={7.1} b={8.1} at="tip" x={800} y={650} text="Teroksidasi" c={INK} />
        {t > 8.5 && <g transform={`translate(540 1560) scale(${pop(t, 8.5)})`}><rect x="-440" y="-62" width="880" height="124" rx="62" fill={INK} opacity=".18" transform="translate(0 12)" /><rect x="-440" y="-62" width="880" height="124" rx="62" fill="#17876F" stroke="#fff" strokeWidth="7" /><text textAnchor="middle" dominantBaseline="central" y="2" fontFamily={SANS} fontWeight="800" fontSize="42" fill="#fff">Jangan dipencet, cuci lembut ya!</text></g>}
      </svg>
      <Judul t={t} />
    </AbsoluteFill>
  );
};
