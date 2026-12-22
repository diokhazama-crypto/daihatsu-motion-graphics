// Sari versi video acuan (chibi lembut) dalam 2.5D: tiap bagian punya kedalaman sendiri -> kepala bisa menoleh.
import React from "react";
import { mix } from "./depth";

const INK = "#2E1A38";
const FACE = "M-133 -12 C-133 -92 -82 -146 0 -146 C82 -146 133 -92 133 -12 C133 84 76 158 0 158 C-76 158 -133 84 -133 -12 Z";
const Eye: React.FC<{ s: 1 | -1; o: number; lx: number; ly: number }> = ({ s, o, lx, ly }) => {
  const u = Math.max(0.05, o);
  return (
    <g>
      <g transform={`scale(1 ${u})`}>
        <ellipse rx={27} ry={31} fill="#fff" />
        <g transform={`translate(${lx} ${ly})`}>
          <ellipse rx={24.5} ry={28.5} fill="url(#s6i)" /><ellipse cy={9} rx={14} ry={11} fill="#B4646A" opacity={0.55} /><ellipse rx={12} ry={15} fill="#190A1C" />
          <circle cx={-6} cy={-11} r={8} fill="#fff" /><circle cx={9} cy={9} r={4} fill="#fff" /><circle cx={-9} cy={11} r={2.4} fill="#fff" opacity={0.8} />
        </g>
        <ellipse rx={27} ry={31} fill="none" stroke={INK} strokeWidth={2.6 / Math.max(0.4, u)} />
      </g>
      <path d={`M-27 ${-6 * u + 4 * (1 - u)} C-22 ${-42 * u} 22 ${-42 * u} 27 ${-6 * u + 4 * (1 - u)}`} fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      {[[24, -15, 33, -21], [20, -22, 28, -30], [14, -27, 20, -36]].map(([a, b, c, d]) => <path key={a} d={`M${s * a} ${b * u} L${s * c} ${d * u}`} stroke={INK} strokeWidth={3} strokeLinecap="round" />)}
    </g>
  );
};
const HAIR_F = "M0 -148 C34 -112 116 -108 134 -26 C136 -6 139 10 146 22 C150 -6 172 -20 168 -62 C152 -166 70 -202 0 -196 Z";

export const Sari26: React.FC<{ t: number; yaw?: number; pitch?: number; split?: number; mood?: number; id?: string; look?: [number, number]; seam?: number; hand?: React.ReactNode }> = ({
  t, yaw = 0, pitch = 0, split = 200, mood = 1, id = "a", look = [0, 0], seam = 1,
}) => {
  const at = (d: number, x = 0, y = 0) => `translate(${(x + yaw * d).toFixed(2)} ${(y + pitch * d * 0.6).toFixed(2)})`;
  const ph = (t + 1.1) % 3.2;
  const blink = ph < 0.17 ? 1 - Math.sin((ph / 0.17) * Math.PI) : 1;
  const sw = Math.sin(t * 1.4) * 7 - yaw * 10;
  const br = Math.sin(t * 2.1) * 2;
  const w = Math.max(0, -mood), g = Math.max(0, mood);
  const half = split < 134 && split > -134;
  return (
    <g strokeLinejoin="round">
      <defs>
        <linearGradient id="s6f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#EFC5AB" /><stop offset="0.3" stopColor="#FFEADC" /><stop offset="0.62" stopColor="#FFE3D2" /><stop offset="1" stopColor="#F6B9A0" /></linearGradient>
        <linearGradient id="s6d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8E5638" /><stop offset="0.35" stopColor="#C08052" /><stop offset="0.68" stopColor="#B3714A" /><stop offset="1" stopColor="#8A4E33" /></linearGradient>
        <linearGradient id="s6i" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2A1230" /><stop offset="0.55" stopColor="#5A2B3C" /><stop offset="1" stopColor="#9A5458" /></linearGradient>
        <linearGradient id={`s6h${id}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#2A1720" /><stop offset="0.3" stopColor="#5C3A2C" /><stop offset="0.5" stopColor="#38211F" /><stop offset="0.75" stopColor="#5C3A2C" /><stop offset="1" stopColor="#2A1720" /></linearGradient>
        <linearGradient id="s6b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#4A2D28" /><stop offset="0.2" stopColor="#2A161E" /><stop offset="0.8" stopColor="#2A161E" /><stop offset="1" stopColor="#5E3E34" /></linearGradient>
        <linearGradient id="s6s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#EDE4FC" /><stop offset="0.6" stopColor="#CDBDEE" /><stop offset="1" stopColor="#A892D8" /></linearGradient>
        <radialGradient id="s6bl"><stop offset="0" stopColor="#FF6E8E" stopOpacity="0.7" /><stop offset="1" stopColor="#FF6E8E" stopOpacity="0" /></radialGradient>
        <radialGradient id="s6p" cx="35%" cy="30%" r="75%"><stop offset="0" stopColor="#fff" /><stop offset="0.55" stopColor="#F3E2DA" /><stop offset="1" stopColor="#A87E72" /></radialGradient>
        <filter id="s6bb" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9" /></filter>
        <clipPath id={`s6c${id}`}><path d={FACE} /></clipPath>
        <clipPath id={`s6x${id}`}><rect x={split} y={-240} width={700} height={900} /></clipPath>
      </defs>
      {/* rambut belakang */}
      <g transform={at(-26)}><path d={`M0 -196 C112 -200 170 -130 170 -22 C172 110 ${184 + sw * 0.4} 230 ${192 + sw} 470 L${-192 + sw} 470 C${-184 + sw * 0.4} 230 -172 110 -170 -22 C-170 -130 -112 -200 0 -196 Z`} fill="url(#s6b)" stroke={INK} strokeWidth={6} />
        <path d={`M150 60 C158 170 ${166 + sw * 0.5} 300 ${168 + sw} 460`} stroke="#8A624E" strokeWidth={7} opacity={0.35} fill="none" /></g>
      {/* badan */}
      <g transform={at(-9, 0, br)}>
        <path d="M-44 130 L-44 214 L44 214 L44 130 Z" fill={split < -20 ? "#A4633F" : "#F2B79C"} stroke={INK} strokeWidth={5} /><path d="M-42 140 H42 V170 Q0 200 -42 176 Z" fill="#8E3F3A" opacity={0.32} />
        <path d="M-50 196 C-130 206 -196 226 -214 300 L-226 520 L226 520 L214 300 C196 226 130 206 50 196 L0 250 Z" fill="url(#s6s)" stroke={INK} strokeWidth={6} />
        <path d="M0 250 V520" stroke="#8E78C4" strokeWidth={4} />{[290, 350, 410].map((y) => <circle key={y} cy={y} r={7.5} fill="#fff" stroke="#8E78C4" strokeWidth={3} />)}
        <path d="M-46 186 L-92 224 L-58 276 L0 250 Z" fill="#fff" stroke={INK} strokeWidth={5} /><path d="M46 186 L92 224 L58 276 L0 250 Z" fill="#F4EEFD" stroke={INK} strokeWidth={5} />
      </g>
      {/* telinga + anting */}
      {[-1, 1].map((s) => <g key={s} transform={at(-15, s * 137, 22)}>
        <ellipse rx={17} ry={33} fill={s > 0 && split < 134 ? "#B3714A" : "#FBD3BF"} stroke={INK} strokeWidth={5} /><path d={`M${s * 2} -14 q${s * 9} 12 0 26`} stroke={INK} strokeWidth={3} fill="none" opacity={0.45} />
        <g transform={`translate(0 ${42 + Math.sin(t * 3) * 1.4})`}><circle r={13} fill="url(#s6p)" stroke={INK} strokeWidth={2.5} /></g></g>)}
      {/* wajah */}
      <g transform={`scale(${1 - Math.abs(yaw) * 0.03} 1)`}>
        <path d={FACE} fill="url(#s6f)" />
        <g clipPath={`url(#s6c${id})`}>
          <g clipPath={`url(#s6x${id})`}><path d={FACE} fill="url(#s6d)" /></g>
          <path d="M-150 60 C-140 -70 -60 -104 0 -126 C60 -104 140 -70 150 60 L150 -200 L-150 -200 Z" fill="#7A3330" opacity={0.26} filter="url(#s6bb)" />
          <path d="M133 -12 C133 84 76 158 0 158 C60 130 104 70 104 -20 Z" fill="#8E3F3A" opacity={0.18} filter="url(#s6bb)" />
          <g transform={at(9)}>{[-1, 1].map((s) => <g key={s} transform={`translate(${s * 84} 42)`}><circle r={36} fill="url(#s6bl)" />{[[-9, -3], [1, 3], [9, -4]].map(([x, y]) => <circle key={x} cx={x} cy={y} r={2} fill="#D9486A" />)}</g>)}<circle cx={-104} cy={-16} r={3.6} fill="#5A2B2E" /></g>
          {half ? <><rect x={split - 18} y={-200} width={36} height={400} fill="#FFF6DC" opacity={0.4 * seam} filter="url(#s6bb)" /><rect x={split - 2} y={-200} width={4} height={400} fill="#fff" opacity={seam} /></> : null}
        </g>
        <path d={FACE} fill="none" stroke={INK} strokeWidth={5} />
      </g>
      {/* fitur wajah (lebih dekat ke kamera) */}
      {([-1, 1] as const).map((s) => (
        <g key={s}>
          <g transform={at(15, s * 57, 0)}><Eye s={s} o={blink} lx={look[0]} ly={look[1]} /></g>
          <g transform={`${at(17, s * 57, -48 - 5 * w)} rotate(${s * (4 + 15 * w)})`}><path d="M-27 6 Q0 -14 27 6" fill="none" stroke="#4E2230" strokeWidth={6} strokeLinecap="round" /></g>
        </g>
      ))}
      <path transform={at(24, 0, 30)} d="M-8 0 Q0 9 9 0" fill="none" stroke="#A85A50" strokeWidth={4} strokeLinecap="round" />
      <g transform={at(17, 0, 82)}>
        {g > 0.12 ? <><path d={`M-28 ${-6 * g} Q0 ${5 * g} 28 ${-6 * g} Q18 ${20 * g + 2} 0 ${21 * g + 2} Q-18 ${20 * g + 2} -28 ${-6 * g} Z`} fill="#E5506C" stroke={INK} strokeWidth={4} /><path d={`M-13 ${13 * g + 2} Q0 ${9 * g} 13 ${13 * g + 2} Q0 ${23 * g} -13 ${13 * g + 2} Z`} fill="#FF9DB0" /></>
          : <path d={`M-19 ${9 * w} Q0 ${-13 * w} 19 ${9 * w}`} fill="none" stroke={INK} strokeWidth={5.5} strokeLinecap="round" />}
      </g>
      {/* poni belah tengah */}
      <g transform={at(8)}>
        {[-1, 1].map((s) => (
          <g key={s} transform={s < 0 ? "scale(-1 1)" : undefined}>
            <path d={HAIR_F} fill={`url(#s6h${id})`} stroke={INK} strokeWidth={6} />
            {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${10 + i * 3} ${-158 - i * 5} C${60 + i * 6} ${-134 - i * 9} ${116 + i * 5} ${-118 - i * 7} ${138 + i * 4} ${-40 - i * 6}`} fill="none" stroke={i % 2 ? "#A8806A" : "#8A6250"} strokeWidth={2.4} opacity={0.6} strokeLinecap="round" />)}
            <path d="M52 -158 C92 -146 128 -120 142 -84" fill="none" stroke="#FFE2CF" strokeWidth={11} opacity={0.28} strokeLinecap="round" />
          </g>
        ))}
        <path d="M0 -194 V-150" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      </g>
      {/* helai depan kiri */}
      <g transform={at(5)}><path d={`M-134 74 C-122 150 ${-112 + sw * 0.4} 270 ${-104 + sw} 480 L${-196 + sw} 480 C${-190 + sw * 0.4} 290 -176 160 -158 70 C-152 50 -138 54 -134 74 Z`} fill="url(#s6b)" stroke={INK} strokeWidth={6} /><path d={`M-146 90 C-142 190 ${-140 + sw * 0.5} 300 ${-140 + sw} 470`} stroke={mix("#8A624E", "#ffffff", 0.1)} strokeWidth={6} opacity={0.45} fill="none" /></g>
    </g>
  );
};
