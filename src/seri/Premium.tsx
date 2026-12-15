import React from "react";
import { random } from "remotion";
import { clamp01, ease, kf, outBack, ramp } from "../edukasi/util";
import { MONT } from "./parts";
import { OUT } from "./Toon";

// Panel edukasi "mahal": gradasi pastel, garis emas, cahaya lembut, label dengan garis penunjuk.
const GOLD = "#E5A92B";
const W = 920;
const H = 470;

const Defs: React.FC<{ id: string }> = ({ id }) => (
  <defs>
    <linearGradient id={`${id}-bg`} x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#FFF4F7" />
      <stop offset="0.55" stopColor="#FFE3EB" />
      <stop offset="1" stopColor="#F9D0DD" />
    </linearGradient>
    <radialGradient id={`${id}-glow`} cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#FFF6C9" stopOpacity={0.95} />
      <stop offset="1" stopColor="#FFF6C9" stopOpacity={0} />
    </radialGradient>
    <linearGradient id={`${id}-epi`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FBD7C2" />
      <stop offset="1" stopColor="#F4B898" />
    </linearGradient>
    <linearGradient id={`${id}-derm`} x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#F4B898" />
      <stop offset="1" stopColor="#E99E80" />
    </linearGradient>
  </defs>
);

const Frame: React.FC<{ id: string; children: React.ReactNode }> = ({ id, children }) => (
  <svg viewBox={`0 0 ${W} ${H}`} width="100%" style={{ display: "block", borderRadius: 24 }}>
    <Defs id={id} />
    <rect width={W} height={H} fill={`url(#${id}-bg)`} />
    {/* bokeh halus */}
    {Array.from({ length: 9 }).map((_, i) => (
      <circle key={i} cx={random(`bx${i}`) * W} cy={random(`by${i}`) * H} r={14 + random(`br${i}`) * 34} fill="#fff" opacity={0.28} />
    ))}
    {children}
    <rect x={5} y={5} width={W - 10} height={H - 10} rx={20} fill="none" stroke={GOLD} strokeWidth={2.5} opacity={0.85} />
  </svg>
);

/** Label dengan garis penunjuk */
const Callout: React.FC<{ x: number; y: number; tx: number; ty: number; p: number; text: string; color?: string; w?: number }> = ({ x, y, tx, ty, p, text, color = OUT, w: wIn }) => {
  if (p <= 0.01) return null;
  const w = Math.round(text.length * 18.2 + 56);
  return (
    <g opacity={Math.min(1, p * 1.5)}>
      <line x1={x} y1={y} x2={tx} y2={ty} stroke={color} strokeWidth={3.5} strokeDasharray="2 8" strokeLinecap="round" />
      <circle cx={tx} cy={ty} r={7} fill="#fff" stroke={color} strokeWidth={3.5} />
      <g transform={`translate(${x - w / 2},${y - 28}) scale(${p})`} style={{ transformOrigin: `${w / 2}px 28px` }}>
        <rect width={w} height={56} rx={28} fill="#fff" stroke={color} strokeWidth={3.5} />
        <text x={w / 2} y={38} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={29} fill={color}>
          {text}
        </text>
      </g>
    </g>
  );
};

const LivingCells: React.FC<{ id: string; y0: number }> = ({ id, y0 }) => (
  <g>
    <rect x={0} y={y0} width={W} height={H - y0} fill={`url(#${id}-derm)`} />
    {Array.from({ length: 9 }).map((_, i) => (
      <g key={i} transform={`translate(${60 + i * 105 + ((i * 17) % 20)},${y0 + 62 + (i % 2) * 34})`}>
        <ellipse rx={46} ry={36} fill="#FFF1E4" stroke="#C9806A" strokeWidth={3} />
        <circle cx={4} cy={0} r={11} fill="#E8A596" stroke="#C9806A" strokeWidth={2.5} />
      </g>
    ))}
  </g>
);

// ============================================================ #1 sel kulit mati (zoom mikroskop)
export const MicroSkin: React.FC<{ t: number }> = ({ t }) => {
  const id = "ms";
  const clear = ease(ramp(t, 19.5, 20.4)); // sel terangkat -> permukaan cerah
  const flakes = Array.from({ length: 13 }).map((_, i) => {
    const x = 50 + i * 68 + (random(`fx${i}`) - 0.5) * 22;
    const stack = i % 3;
    const y = 226 - stack * 17 - random(`fy${i}`) * 5;
    const r = (random(`fr${i}`) - 0.5) * 30;
    const appear = outBack(clamp01((t - 17.4 - i * 0.07) / 0.3));
    return { x, y, r, appear, i };
  });
  // sinar: sebelum -> pantul acak, sesudah -> pantul rata
  const rays = [0, 1, 2].map((i) => {
    const x0 = 180 + i * 250;
    const k = ease(clamp01((t - 18.2 - i * 0.18) / 0.45));
    const k2 = ease(clamp01((t - 18.6 - i * 0.18) / 0.5));
    const angRandom = [-150, -60, -115][i];
    const angClear = -90 - 26 + i * 26;
    const ang = (angRandom + (angClear - angRandom) * clear) * (Math.PI / 180);
    const len = 120 * k2;
    return { x0, k, k2, ex: x0 + Math.cos(ang) * len, ey: 230 + Math.sin(ang) * len };
  });
  return (
    <Frame id={id}>
      <LivingCells id={id} y0={266} />
      <rect x={0} y={238} width={W} height={42} fill={`url(#${id}-epi)`} />
      <path d={`M 0,238 ${Array.from({ length: 24 }).map((_, i) => `L ${i * 40 + 20},${238 - (1 - clear) * 6 * Math.sin(i * 2.1) - 1}`).join(" ")} L ${W},238`} stroke="#E49C84" strokeWidth={3} fill="none" />
      {/* permukaan halus bersinar */}
      <ellipse cx={W / 2} cy={236} rx={380} ry={36} fill={`url(#${id}-glow)`} opacity={clear * 0.95} />
      {/* serpihan sel mati */}
      {flakes.map((f) => {
        const lift = clear * (60 + f.i * 6);
        return (
          <g key={f.i} transform={`translate(${f.x},${f.y - lift}) rotate(${f.r + clear * 40}) scale(${Math.max(0, f.appear)})`} opacity={1 - clear}>
            <path d="M -32,6 Q -34,-10 -14,-12 Q 6,-18 26,-8 Q 36,0 28,10 Q 0,16 -32,6 Z" fill="#CDB9A6" stroke="#8F7B6A" strokeWidth={3} strokeLinejoin="round" />
            <path d="M -16,-2 l 12,4 M 4,-6 l 12,3" stroke="#8F7B6A" strokeWidth={2.5} strokeLinecap="round" />
          </g>
        );
      })}
      {/* sinar */}
      {rays.map((r, i) => (
        <g key={i} opacity={r.k > 0 ? 1 : 0}>
          <line x1={r.x0 - 90} y1={40} x2={r.x0 - 90 + 90 * r.k} y2={40 + 190 * r.k} stroke="#FFC531" strokeWidth={9} strokeLinecap="round" />
          {r.k2 > 0 && <line x1={r.x0} y1={230} x2={r.ex} y2={r.ey} stroke="#FFC531" strokeWidth={8} strokeLinecap="round" strokeDasharray={clear > 0.5 ? "0" : "3 14"} />}
          {r.k2 > 0 && <circle cx={r.x0} cy={230} r={16 + 14 * (1 - r.k2)} fill="#FFE27A" opacity={0.75} />}
        </g>
      ))}
      <Callout x={235} y={92} tx={200} ty={214} p={outBack(clamp01((t - 17.9) / 0.3)) * (1 - clear)} text="SEL MATI MENUMPUK" color="#8F5A3E" />
      <Callout x={690} y={104} tx={600} ty={224} p={outBack(clamp01((t - 19.0) / 0.3)) * (1 - clear)} text="CAHAYA PANTUL ACAK" color="#B07A00" />
      <g opacity={clear} transform={`translate(${W / 2},96) scale(${0.9 + 0.1 * clear})`}>
        <rect x={-330} y={-32} width={660} height={64} rx={32} fill="#fff" stroke={GOLD} strokeWidth={4} />
        <text x={0} y={11} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={31} fill="#B07A00">
          PERMUKAAN RATA = KULIT CERAH
        </text>
      </g>
      <text x={34} y={H - 22} fontFamily={MONT} fontWeight={800} fontSize={24} fill="#7C5A4C" opacity={0.9}>
        PERBESARAN PERMUKAAN KULIT
      </text>
    </Frame>
  );
};

// ============================================================ #2 UV -> pigmentasi
export const UVSkin: React.FC<{ t: number }> = ({ t }) => {
  const id = "uv";
  const spots = [150, 290, 430, 590, 730, 850].map((x, i) => ({ x, k: outBack(clamp01((t - 23.0 - i * 0.12) / 0.35)) }));
  return (
    <Frame id={id}>
      <LivingCells id={id} y0={290} />
      <rect x={0} y={238} width={W} height={56} fill={`url(#${id}-epi)`} />
      {/* matahari kecil */}
      <g transform="translate(110,70)">
        <circle r={64} fill={`url(#${id}-glow)`} />
        <circle r={32} fill="#FFC93B" stroke={OUT} strokeWidth={4} />
      </g>
      {/* gelombang UV menembus lapisan */}
      {[0, 1, 2, 3].map((i) => {
        const x0 = 230 + i * 180;
        const k = ease(clamp01((t - 21.5 - i * 0.2) / 0.9));
        const y1 = 60 + (310 - 60) * k;
        const pts = Array.from({ length: 26 }, (_, j) => {
          const y = 40 + (y1 - 40) * (j / 25);
          return `${x0 + Math.sin(j * 1.3 + t * 10) * 12},${y}`;
        }).join(" ");
        return (
          <g key={i} opacity={k > 0 ? 1 : 0}>
            <polyline points={pts} stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.7} />
            <polyline points={pts} stroke="#9B59D9" strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          </g>
        );
      })}
      {/* sel pigmen (melanosit) memproduksi bintik gelap */}
      {spots.map((s, i) => (
        <g key={i} transform={`translate(${s.x},${322 + (i % 2) * 26})`}>
          <circle r={54 * s.k} fill="#9B59D9" opacity={0.22 * s.k} />
          <ellipse rx={26} ry={20} fill="#8E5536" stroke={OUT} strokeWidth={3} transform={`scale(${s.k})`} />
          <circle cx={0} cy={-(s.k * 84)} r={9 * s.k} fill="#8E5536" stroke={OUT} strokeWidth={2.5} opacity={s.k} />
        </g>
      ))}
      <Callout x={620} y={96} tx={590} ty={300} p={outBack(clamp01((t - 22.6) / 0.3))} text="UV MERANGSANG SEL PIGMEN" color="#7B3FB8" />
      <Callout x={265} y={432} tx={290} ty={338} p={outBack(clamp01((t - 23.4) / 0.3))} text="MUNCUL BINTIK GELAP" color="#8E3B2F" />
    </Frame>
  );
};

// ============================================================ #3 dehidrasi: sel penuh air vs sel kempis
export const DehydSkin: React.FC<{ t: number }> = ({ t }) => {
  const id = "dh";
  const water = kf(t, [[29.5, 0.95], [30.6, 0.22]]);
  const pct = Math.round(water * 100);
  const wob = Math.sin(t * 6) * 1.5;
  const star = (cx: number, cy: number, r: number, n: number, dent: number) =>
    Array.from({ length: n * 2 }, (_, i) => {
      const a = (i / (n * 2)) * Math.PI * 2;
      const rr = i % 2 ? r * (1 - dent) : r;
      return `${cx + Math.cos(a) * rr},${cy + Math.sin(a) * rr * 0.86}`;
    }).join(" ");
  return (
    <Frame id={id}>
      {/* kiri: cukup air */}
      <g transform="translate(240,236)">
        <circle r={112} fill="#fff" opacity={0.55} />
        <ellipse rx={92} ry={80} fill="#CFEAFB" stroke="#3D9BE9" strokeWidth={5} />
        {[[-34, -16], [24, -30], [4, 24], [-14, 38], [40, 10]].map(([x, y], i) => (
          <path key={i} transform={`translate(${x},${y + wob * (i % 2 ? 1 : -1)})`} d="M 0,-15 C 9,-3 12,3 12,8 A 12,12 0 0 1 -12,8 C -12,3 -9,-3 0,-15 Z" fill="#5DB8F0" stroke="#2B7FC4" strokeWidth={2.5} />
        ))}
        <circle cx={-10} cy={-52} r={12} fill="#9BD0F2" stroke="#3D9BE9" strokeWidth={3} />
      </g>
      <text x={240} y={388} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={31} fill="#2B7FC4">
        CUKUP AIR
      </text>
      {/* kanan: minyak banyak, air kurang */}
      <g transform="translate(680,236)">
        <circle r={112} fill="#fff" opacity={0.55} />
        <polygon points={star(0, 0, 86, 9, 0.17)} fill="#F4E2B0" stroke="#C9923A" strokeWidth={5} strokeLinejoin="round" />
        <path d="M 0,-12 C 5,-4 7,0 7,4 A 7,7 0 0 1 -7,4 C -7,0 -5,-4 0,-12 Z" fill="#5DB8F0" stroke="#2B7FC4" strokeWidth={2} transform="translate(-6,4)" />
        {[[-120, -60], [118, -76], [-104, 70], [126, 52], [4, -118]].map(([x, y], i) => (
          <g key={i} transform={`translate(${x},${y + wob * (i % 2 ? -1 : 1)})`}>
            <circle r={15} fill="#FFD866" stroke="#C9923A" strokeWidth={3} />
            <ellipse cx={-4} cy={-5} rx={4} ry={3} fill="#fff" opacity={0.8} />
          </g>
        ))}
      </g>
      <text x={680} y={388} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={31} fill="#B26E00">
        BERMINYAK, KURANG AIR
      </text>
      <Callout x={640} y={52} tx={640} ty={156} p={outBack(clamp01((t - 30.2) / 0.3))} text="SEL KEMPIS = DEHIDRASI" color="#B2402F" />
      {/* meter air */}
      <g transform="translate(60,414)">
        <rect width={W - 120} height={30} rx={15} fill="#fff" stroke={OUT} strokeWidth={4} />
        <rect x={3} y={3} width={Math.max(10, (W - 126) * water)} height={24} rx={12} fill="#3D9BE9" />
        <text x={(W - 120) / 2} y={23} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={22} fill="#fff" stroke={OUT} strokeWidth={5} paintOrder="stroke">
          KADAR AIR KULIT {pct}%
        </text>
      </g>
    </Frame>
  );
};
