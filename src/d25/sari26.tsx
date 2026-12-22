// Sari versi video acuan (chibi lembut) dalam 2.5D: tiap bagian punya kedalaman sendiri -> kepala bisa menoleh.
import React from "react";

const INK = "#2E1A38";
const FACE = "M-136 -12 C-136 -96 -84 -150 0 -150 C84 -150 136 -96 136 -12 C136 82 88 157 0 157 C-88 157 -136 82 -136 -12 Z";
const Eye: React.FC<{ s: 1 | -1; o: number; lx: number; ly: number }> = ({ s, o, lx, ly }) => {
  const u = Math.max(0.05, o);
  return (
    <g>
      <g transform={`scale(1 ${u})`}>
        <ellipse rx={26} ry={29} fill="#fff" />
        <g transform={`translate(${lx - s * 1.5} ${ly - 1})`}>
          <ellipse rx={20.5} ry={26.5} fill="url(#s6i)" /><ellipse rx={14} ry={19} cy={-1} fill="#221024" />
          <circle cx={-6} cy={-10} r={7} fill="#fff" /><circle cx={7} cy={9} r={3.2} fill="#fff" />
        </g>
        <ellipse rx={26} ry={29} fill="none" stroke={INK} strokeWidth={2 / Math.max(0.4, u)} />
      </g>
      <path d={`M${-s * 23} ${-13 * u + 3 * (1 - u)} C${-s * 14} ${-35 * u} ${s * 14} ${-35 * u} ${s * 25} ${-9 * u + 3 * (1 - u)}`} fill="none" stroke={INK} strokeWidth={3.6} strokeLinecap="round" />
      {[[25, -9, 34, -16], [22, -16, 30, -25], [17, -22, 23, -32]].map(([a, b, c, d]) => <path key={a} d={`M${s * a} ${b * u} Q${s * (a + c + 2) / 2} ${((b + d) / 2 + 2) * u} ${s * c} ${d * u}`} fill="none" stroke={INK} strokeWidth={2.8} strokeLinecap="round" />)}
    </g>
  );
};
const HAIR_F = "M0 -152 C28 -122 58 -106 88 -90 C116 -74 134 -44 137 -8 C139 4 142 14 147 26 C151 6 158 -8 164 -20 L169 -26 C166 -134 108 -206 0 -203 Z";
const HAIR_E = "M0 -152 C28 -122 58 -106 88 -90 C116 -74 134 -44 137 -8 C139 4 142 14 147 26 C151 6 158 -8 162 -22";

export const Sari26: React.FC<{ t: number; yaw?: number; pitch?: number; split?: number; mood?: number; id?: string; look?: [number, number]; seam?: number; tint?: [string, string, number]; neck?: string; omg?: number; shut?: number; jaw?: React.ReactNode }> = ({
  t, yaw = 0, pitch = 0, split = 200, mood = 1, id = "a", look = [0, 0], seam = 1, tint, neck, omg = 0, shut = 0, jaw,
}) => {
  const at = (d: number, x = 0, y = 0) => `translate(${(x + yaw * d).toFixed(2)} ${(y + pitch * d * 0.6).toFixed(2)})`;
  const ph = (t + 1.1) % 3.2;
  const blink = Math.min(1 - shut * 0.62, ph < 0.17 ? 1 - Math.sin((ph / 0.17) * Math.PI) : 1);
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
        <linearGradient id={`s6h${id}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#2E1A20" /><stop offset="0.45" stopColor="#55352A" /><stop offset="0.8" stopColor="#40271F" /><stop offset="1" stopColor="#2A1622" /></linearGradient>
        <linearGradient id="s6b" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#2A1622" /><stop offset="0.13" stopColor="#4A2E28" /><stop offset="0.3" stopColor="#2E1A20" /><stop offset="0.7" stopColor="#3A221F" /><stop offset="0.86" stopColor="#5E3E34" /><stop offset="1" stopColor="#2A1622" /></linearGradient>
        <linearGradient id="s6s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#EDE4FC" /><stop offset="0.6" stopColor="#CDBDEE" /><stop offset="1" stopColor="#A892D8" /></linearGradient>
        <radialGradient id="s6bl"><stop offset="0" stopColor="#FF6E8E" stopOpacity="0.55" /><stop offset="1" stopColor="#FF6E8E" stopOpacity="0" /></radialGradient>
        <radialGradient id="s6p" cx="35%" cy="30%" r="75%"><stop offset="0" stopColor="#fff" /><stop offset="0.55" stopColor="#F3E2DA" /><stop offset="1" stopColor="#A87E72" /></radialGradient>
        <filter id="s6bb" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9" /></filter>
        {tint ? <linearGradient id={`s6t${id}`} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={tint[1]} /><stop offset="0.35" stopColor={tint[0]} /><stop offset="1" stopColor={tint[1]} /></linearGradient> : null}
        <clipPath id={`s6c${id}`}><path d={FACE} /></clipPath>
        <clipPath id={`s6x${id}`}><rect x={split} y={-240} width={700} height={900} /></clipPath>
      </defs>
      {/* rambut belakang */}
      <g transform={at(-7)}><path d={`M0 -203 C108 -206 168 -134 170 -26 C173 110 ${184 + sw * 0.4} 230 ${192 + sw} 470 L${-192 + sw} 470 C${-184 + sw * 0.4} 230 -173 110 -170 -26 C-168 -134 -108 -206 0 -203 Z`} fill="url(#s6b)" stroke={INK} strokeWidth={6} /></g>
      {/* badan */}
      <g transform={at(-5, 0, br)}>
        <path d="M-44 130 L-44 214 L0 256 L44 214 L44 130 Z" fill={neck ?? (split < -20 ? "#A4633F" : "#F2B79C")} stroke={INK} strokeWidth={5} /><path d="M-42 140 H42 V170 Q0 200 -42 176 Z" fill="#8E3F3A" opacity={neck ? 0.14 : 0.32} />
        <path d="M-50 196 C-130 206 -196 226 -214 300 L-226 520 L226 520 L214 300 C196 226 130 206 50 196 L0 250 Z" fill="url(#s6s)" stroke={INK} strokeWidth={6} />
        <path d="M0 250 V520" stroke="#8E78C4" strokeWidth={4} />{[290, 350, 410].map((y) => <circle key={y} cy={y} r={7.5} fill="#fff" stroke="#8E78C4" strokeWidth={3} />)}
        <path d="M-46 186 L-92 224 L-58 276 L0 250 Z" fill="#fff" stroke={INK} strokeWidth={5} /><path d="M46 186 L92 224 L58 276 L0 250 Z" fill="#F4EEFD" stroke={INK} strokeWidth={5} />
      </g>
      {/* telinga + anting */}
      {[-1, 1].map((s) => <g key={s} transform={at(-5, s * 140, 24)}>
        <ellipse rx={17} ry={33} fill={s > 0 && split < 134 ? "#B3714A" : "#FBD3BF"} stroke={INK} strokeWidth={5} /><path d={`M${s * 2} -14 q${s * 9} 12 0 26`} stroke={INK} strokeWidth={3} fill="none" opacity={0.45} />
        <g transform={`translate(0 ${42 + Math.sin(t * 3) * 1.4})`}><circle r={13} fill="url(#s6p)" stroke={INK} strokeWidth={2.5} /></g></g>)}
      {/* wajah */}
      <g transform={`scale(${1 - Math.abs(yaw) * 0.03} 1)`}>
        <path d={FACE} fill="url(#s6f)" />
        <g clipPath={`url(#s6c${id})`}>
          <g clipPath={`url(#s6x${id})`}><path d={FACE} fill="url(#s6d)" /></g>
          {tint ? <rect x={-150} y={170 - 340 * tint[2]} width={300} height={340} fill={`url(#s6t${id})`} /> : null}
          <path d="M-150 60 C-140 -70 -60 -104 0 -126 C60 -104 140 -70 150 60 L150 -200 L-150 -200 Z" fill="#7A3330" opacity={0.16} filter="url(#s6bb)" />
          <path d="M133 -12 C133 84 76 158 0 158 C60 130 104 70 104 -20 Z" fill="#8E3F3A" opacity={0.1} filter="url(#s6bb)" />
          <g transform={at(8)}>{[-1, 1].map((s) => <g key={s} transform={`translate(${s * 86} 41)`}><circle r={36} fill="url(#s6bl)" />{[[-9, -3], [1, 3], [9, -4]].map(([x, y]) => <circle key={x} cx={x} cy={y} r={2} fill="#D9486A" />)}</g>)}<circle cx={-104} cy={-16} r={3.6} fill="#5A2B2E" /></g>
          {half ? <rect x={split - 1.8} y={-200} width={3.6} height={400} fill="#fff" opacity={seam} /> : null}
        </g>
        <path d={FACE} fill="none" stroke={INK} strokeWidth={5} />
      </g>
      {/* fitur wajah (lebih dekat ke kamera) */}
      {([-1, 1] as const).map((s) => (
        <g key={s}>
          <g transform={at(11, s * 57, 0)}><Eye s={s} o={blink} lx={look[0]} ly={look[1]} /></g>
          <g transform={`${at(12, s * 57, -52 - 4 * w)} rotate(${s * (1 + 13 * w)})`}><path d="M-28 5 C-14 -9 14 -9 28 5" fill="none" stroke="#4E2230" strokeWidth={6} strokeLinecap="round" /></g>
        </g>
      ))}
      <path transform={at(17, 0, 27)} d="M2 -10 C-8 2 -9 9 6 7" fill="none" stroke="#A85A50" strokeWidth={3.2} strokeLinecap="round" />
      <g transform={at(13, 0, 80)}>
        {omg > 0.05 ? <ellipse cy={6} rx={11 + 2 * omg} ry={4 + 14 * omg} fill="#7A2036" stroke={INK} strokeWidth={4} /> : g > 0.12 ? <path d={`M-27 ${-7 * g} C-14 ${-3 * g} 14 ${-3 * g} 27 ${-7 * g} C21 ${19 * g} -21 ${19 * g} -27 ${-7 * g} Z`} fill="#E24F68" stroke={INK} strokeWidth={3.6} />
          : <path d={`M-16 ${6 * w} Q0 ${-9 * w} 16 ${6 * w}`} fill="none" stroke={INK} strokeWidth={4.5} strokeLinecap="round" />}
      </g>
      {jaw ? <g transform={at(10)}>{jaw}</g> : null}
      {/* poni belah tengah */}
      <g transform={at(3)}>
        {[-1, 1].map((s) => (
          <g key={s} transform={s < 0 ? "scale(-1 1)" : undefined}>
            <path d={HAIR_F} fill={`url(#s6h${id})`} /><path d={HAIR_E} fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" />
            {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${6 + i * 1.5} ${-162 - i * 6.5} C${46 + i * 3} ${-140 - i * 9} ${106 + i * 5} ${-118 - i * 9} ${130 + i * 3} ${-64 - i * 6}`} fill="none" stroke="#9A7660" strokeWidth={2.2} opacity={0.6} strokeLinecap="round" />)}
          </g>
        ))}
        <path d="M0 -200 V-152" stroke={INK} strokeWidth={4.5} strokeLinecap="round" />
        <path d="M2 -192 C-8 -217 -48 -219 -84 -194 C-60 -198 -26 -200 2 -192 Z" fill="#3A221F" stroke={INK} strokeWidth={5} />
      </g>
      {/* helai depan kiri */}
      <g transform={at(4)}><path d={`M-134 74 C-122 150 ${-112 + sw * 0.4} 270 ${-104 + sw} 480 L${-196 + sw} 480 C${-190 + sw * 0.4} 290 -176 170 -162 90 C-156 66 -148 48 -137 34 C-137 50 -136 62 -134 74 Z`} fill="url(#s6b)" stroke={INK} strokeWidth={6} /></g>
    </g>
  );
};
