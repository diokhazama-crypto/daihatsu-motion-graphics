import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
} from "remotion";

/**
 * Majapahit - kartun sinematik 3 shot, 100% digambar dengan kode (SVG).
 * 1080x1920, 30 fps, 480 frame (16 dtk).
 *  Shot 1  0-135   : gapura Bajang Ratu saat senja (wide)
 *  Shot 2  135-285 : close-up putri, cahaya lilin
 *  Shot 3  285-435 : extreme close-up patih karikatur
 *  Penutup 435-480 : judul
 */

const INK = "#1d1226";
const C = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
const ink = (w: number) => ({ stroke: INK, strokeWidth: w, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });

/** Garis "boil": garis sedikit bergetar seperti animasi gambar tangan (ganti tiap 4 frame). */
const Boil: React.FC<{ id: string; f: number; scale?: number }> = ({ id, f, scale = 4 }) => (
  <filter id={id} x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves={2} seed={Math.floor(f / 4) % 6} />
    <feDisplacementMap in="SourceGraphic" scale={scale} xChannelSelector="R" yChannelSelector="G" />
  </filter>
);

const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    {children}
  </svg>
);

/* =====================================================================
   SHOT 1 - Gapura Bajang Ratu, senja
   ===================================================================== */

const Cloud: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x},${y}) scale(${s})`}>
    <ellipse cx={0} cy={18} rx={190} ry={38} fill="#9a5487" />
    {[
      [-120, 0, 70],
      [-40, -30, 90],
      [60, -20, 80],
      [140, 5, 60],
    ].map(([cx, cy, r], i) => (
      <g key={i}>
        <circle cx={cx} cy={cy} r={r} fill="#e88e9a" />
        <circle cx={cx + 8} cy={cy - 10} r={r * 0.8} fill="#ffb8a8" />
      </g>
    ))}
    <ellipse cx={0} cy={30} rx={200} ry={26} fill="#8a4a80" opacity={0.85} />
  </g>
);

const Palm: React.FC<{ x: number; y: number; h: number; lean: number; f: number; s?: number }> = ({ x, y, h, lean, f, s = 1 }) => {
  const tx = x + lean;
  const ty = y - h;
  const sway = Math.sin(f / 20 + x) * 3;
  return (
    <g>
      <path d={`M${x} ${y} Q${x + lean * 0.2} ${y - h * 0.6} ${tx} ${ty}`} stroke="#1a1532" strokeWidth={16 * s} fill="none" />
      <path d={`M${x + 5} ${y} Q${x + lean * 0.2 + 5} ${y - h * 0.6} ${tx + 4} ${ty}`} stroke="#d9785a" strokeWidth={3 * s} fill="none" opacity={0.7} />
      {Array.from({ length: 11 }).map((_, i) => {
        const a = -170 + i * 34 + sway;
        const L = (150 + (i % 3) * 25) * s;
        return (
          <path
            key={i}
            transform={`translate(${tx},${ty}) rotate(${a})`}
            d={`M0 0 Q${L * 0.5} ${-L * 0.28} ${L} ${L * 0.35} Q${L * 0.5} ${-L * 0.06} 0 ${8 * s}Z`}
            fill={i > 6 ? "#2a2550" : "#1a1532"}
          />
        );
      })}
    </g>
  );
};

const Gapura: React.FC = () => {
  const LIT = "#d36a48";
  const SHADE = "#8b3a3e";
  const HI = "#f6a774";
  const tiers: { y: number; h: number; w: number }[] = [];
  let y = 1150;
  let w = 300;
  for (let i = 0; i < 9; i++) {
    const h = 48 - i * 2.5;
    y -= h;
    tiers.push({ y, h, w });
    w -= 28;
  }
  const top = tiers[tiers.length - 1];
  return (
    <g>
      {/* tangga */}
      {Array.from({ length: 6 }).map((_, i) => {
        const ww = 200 - i * 12;
        return (
          <g key={i}>
            <rect x={540 - ww / 2} y={1560 - i * 16} width={ww} height={16} fill={i % 2 ? "#a75548" : "#bb6450"} {...ink(3)} />
            <rect x={540 - ww / 2} y={1560 - i * 16} width={ww * 0.35} height={16} fill="#6e2c3c" opacity={0.6} />
          </g>
        );
      })}
      {/* kaki / batur */}
      <path d="M340 1480 L360 1380 L720 1380 L740 1480Z" fill={LIT} {...ink(5)} />
      <path d="M340 1480 L360 1380 L470 1380 L460 1480Z" fill={SHADE} />
      <rect x={330} y={1470} width={420} height={20} fill={HI} {...ink(4)} />
      <rect x={350} y={1372} width={380} height={16} fill={HI} {...ink(4)} />
      {/* badan */}
      <rect x={400} y={1150} width={280} height={225} fill={LIT} {...ink(5)} />
      <rect x={400} y={1150} width={95} height={225} fill={SHADE} />
      {Array.from({ length: 15 }).map((_, i) => (
        <line key={i} x1={402} x2={678} y1={1164 + i * 14} y2={1164 + i * 14} stroke="#6b2533" strokeWidth={1.5} opacity={0.45} />
      ))}
      {/* pintu bercahaya */}
      <path d="M498 1375 L498 1255 Q540 1200 582 1255 L582 1375Z" fill="url(#doorGlow)" {...ink(5)} />
      {/* kala */}
      <g transform="translate(540,1182)">
        <path d="M-46 0 Q-40 -34 0 -38 Q40 -34 46 0 Q30 26 0 24 Q-30 26 -46 0Z" fill={SHADE} {...ink(4)} />
        <circle cx={-18} cy={-10} r={8} fill="#ffcf7a" {...ink(3)} />
        <circle cx={18} cy={-10} r={8} fill="#ffcf7a" {...ink(3)} />
        <path d="M-20 10 L-14 22 L-8 10 M8 10 L14 22 L20 10" fill="#fff4dd" {...ink(2)} />
      </g>
      {/* tingkat atap */}
      {tiers.map((t, i) => {
        const x0 = 540 - t.w / 2;
        const split = 540 - t.w * 0.18;
        return (
          <g key={i}>
            <polygon points={`${x0 - 8},${t.y + t.h} ${x0 + 6},${t.y + 6} ${x0 + t.w - 6},${t.y + 6} ${x0 + t.w + 8},${t.y + t.h}`} fill={LIT} {...ink(4)} />
            <polygon points={`${x0 - 8},${t.y + t.h} ${x0 + 6},${t.y + 6} ${split},${t.y + 6} ${split},${t.y + t.h}`} fill={SHADE} />
            <rect x={x0 - 2} y={t.y} width={t.w + 4} height={9} fill={HI} {...ink(3)} />
            {/* antefiks kecil */}
            {[x0 + 4, x0 + t.w - 4].map((ax) => (
              <path key={ax} d={`M${ax - 7} ${t.y + 2} L${ax} ${t.y - 14} L${ax + 7} ${t.y + 2}Z`} fill={HI} {...ink(2.5)} />
            ))}
          </g>
        );
      })}
      {/* puncak */}
      <rect x={522} y={top.y - 40} width={36} height={40} fill={LIT} {...ink(4)} />
      <path d={`M528 ${top.y - 40} Q540 ${top.y - 110} 552 ${top.y - 40}Z`} fill={HI} {...ink(4)} />
      {/* rim light dari matahari (kanan) */}
      <path d="M680 1150 L680 1375" stroke="#ffd29a" strokeWidth={5} />
      {tiers.map((t, i) => (
        <line key={i} x1={540 + t.w / 2 + 2} y1={t.y + 10} x2={540 + t.w / 2 + 7} y2={t.y + t.h - 2} stroke="#ffd29a" strokeWidth={4} />
      ))}
    </g>
  );
};

const Walker: React.FC<{ f: number }> = ({ f }) => {
  const t = f / 135;
  const x = interpolate(t, [0, 1], [600, 548]);
  const y = interpolate(t, [0, 1], [1830, 1640]);
  const s = interpolate(t, [0, 1], [0.85, 0.45]);
  const step = Math.sin(f / 4.5);
  const bob = Math.abs(step) * 4;
  return (
    <g transform={`translate(${x},${y - bob}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={34} ry={7} fill="#000" opacity={0.3} />
      {/* rambut panjang di belakang */}
      <path d="M-16 -236 Q-18 -262 0 -262 Q18 -262 16 -236 L17 -150 L-17 -150Z" fill="#0d0a18" {...ink(3)} />
      {/* kain panjang (langkah kaki) */}
      <path d={`M-24 0 L-19 -150 L19 -150 L24 0 Q${step * 6} -8 -24 0Z`} fill="#c22838" {...ink(3.5)} />
      <path d="M-19 -150 L-28 -60 L-14 -60Z" fill="#e8b64a" />
      {/* badan atas */}
      <path d="M-21 -150 Q0 -156 21 -150 L19 -206 Q0 -214 -19 -206Z" fill="#e8a27e" {...ink(3)} />
      <path d="M-21 -168 L21 -168 L20 -150 L-20 -150Z" fill="#c22838" />
      {/* lengan berayun */}
      <path d={`M-19 -202 L${-24 - step * 6} -128`} stroke="#e8a27e" strokeWidth={7} strokeLinecap="round" />
      <path d={`M19 -202 L${24 + step * 6} -128`} stroke="#e8a27e" strokeWidth={7} strokeLinecap="round" />
      {/* leher + kepala (1/7 tinggi) */}
      <rect x={-5} y={-220} width={10} height={16} fill="#e8a27e" />
      <ellipse cx={0} cy={-238} rx={14} ry={18} fill="#e8a27e" {...ink(3)} />
      <path d="M-15 -240 Q-16 -262 0 -262 Q16 -262 15 -240 Q0 -250 -15 -240Z" fill="#0d0a18" />
      <circle cx={0} cy={-264} r={5} fill="#e8b64a" />
    </g>
  );
};

export const Shot1: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 135], [1, 1.09], { easing: Easing.out(Easing.quad) });
  const layer = (p: number) => `translate(540 1250) scale(${1 + (zoom - 1) * p}) translate(-540 -1250)`;
  const textOp = interpolate(f, [18, 45, 120, 134], [0, 1, 1, 0], C);
  return (
    <AbsoluteFill>
      <Svg>
        <defs>
          <Boil id="b1" f={f} scale={3.5} />
          <linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#1f2157" />
            <stop offset="0.32" stopColor="#56408a" />
            <stop offset="0.52" stopColor="#c0617c" />
            <stop offset="0.64" stopColor="#f2995a" />
            <stop offset="0.7" stopColor="#ffd590" />
          </linearGradient>
          <radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#fff6d6" stopOpacity="1" />
            <stop offset="0.25" stopColor="#ffd590" stopOpacity="0.8" />
            <stop offset="1" stopColor="#ff9a5a" stopOpacity="0" />
          </radialGradient>
          <radialGradient id="doorGlow" cx="0.5" cy="0.6" r="0.7">
            <stop offset="0" stopColor="#fff8dc" />
            <stop offset="1" stopColor="#ffa155" />
          </radialGradient>
          <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#5a3060" />
            <stop offset="1" stopColor="#1a1030" />
          </linearGradient>
          <linearGradient id="mistG" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#ffd8c8" stopOpacity="0" />
            <stop offset="0.5" stopColor="#ffd8c8" stopOpacity="0.55" />
            <stop offset="1" stopColor="#ffd8c8" stopOpacity="0" />
          </linearGradient>
          <linearGradient id="ray1" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0" stopColor="#fff0c0" stopOpacity="0.55" />
            <stop offset="1" stopColor="#fff0c0" stopOpacity="0" />
          </linearGradient>
          <filter id="soft"><feGaussianBlur stdDeviation="3" /></filter>
          <filter id="soft2"><feGaussianBlur stdDeviation="8" /></filter>
        </defs>

        {/* langit */}
        <g transform={layer(0.2)}>
          <rect x={-100} y={-100} width={1280} height={2200} fill="url(#dusk)" />
          <circle cx={760} cy={1170} r={520} fill="url(#sun)" />
          <circle cx={760} cy={1170} r={95} fill="#fff4d0" />
          {/* bintang samar */}
          {Array.from({ length: 30 }).map((_, i) => (
            <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 50) * 500} r={1.5 + rnd(i + 9) * 2} fill="#fff" opacity={0.3 + 0.4 * Math.abs(Math.sin(f / 10 + i))} />
          ))}
        </g>
        {/* awan */}
        <g transform={layer(0.3)}>
          <Cloud x={150 + f * 0.35} y={600} s={1.0} />
          <Cloud x={860 - f * 0.25} y={760} s={0.75} />
          <Cloud x={420 + f * 0.2} y={880} s={0.6} />
        </g>
        {/* gunung Penanggungan berlapis */}
        <g transform={layer(0.4)}>
          <path d="M-100 1300 L120 1060 L200 1000 L300 880 L400 990 L470 1040 L620 1120 L760 1180 L1180 1240 L1180 1320 L-100 1320Z" fill="#8a5a92" opacity={0.85} />
          <path d="M-100 1320 L60 1180 L180 1140 L330 1200 L520 1170 L700 1220 L900 1150 L1180 1210 L1180 1340 L-100 1340Z" fill="#6a4382" />
          <rect x={-100} y={1150} width={1280} height={200} fill="url(#mistG)" />
        </g>
        {/* pepohonan & gapura */}
        <g transform={layer(0.6)} filter="url(#b1)">
          <rect x={-100} y={1320} width={1280} height={700} fill="url(#ground)" />
          {/* beringin */}
          <g>
            {[
              [150, 1180, 150],
              [260, 1130, 120],
              [70, 1110, 110],
              [210, 1260, 130],
              [900, 1200, 130],
              [1000, 1150, 120],
              [840, 1280, 110],
            ].map(([x, yy, r], i) => (
              <g key={i}>
                <circle cx={x} cy={yy} r={r} fill={i % 2 ? "#2b2a5a" : "#24234d"} />
                <path d={`M${x + r * 0.2} ${yy - r * 0.95} A${r} ${r} 0 0 1 ${x + r * 0.95} ${yy + r * 0.2}`} stroke="#f0926a" strokeWidth={6} fill="none" opacity={0.7} />
              </g>
            ))}
            <rect x={140} y={1240} width={30} height={160} fill="#1a1532" />
            <rect x={900} y={1250} width={30} height={160} fill="#1a1532" />
          </g>
          {/* jalan batu */}
          <path d="M470 1565 L610 1565 L760 1920 L330 1920Z" fill="#7a4558" />
          <path d="M470 1565 L520 1565 L470 1920 L330 1920Z" fill="#5a3048" opacity={0.6} />
          {Array.from({ length: 9 }).map((_, i) => (
            <line key={i} x1={470 - i * 16} x2={610 + i * 17} y1={1580 + i * i * 4.5} y2={1580 + i * i * 4.5} stroke="#4a2440" strokeWidth={2} opacity={0.6} />
          ))}
          <Gapura />
          <Palm x={330} y={1470} h={380} lean={-60} f={f} s={0.8} />
          <Palm x={760} y={1480} h={420} lean={70} f={f} s={0.85} />
          <Walker f={f} />
        </g>
        {/* kabut depan bergerak */}
        <g transform={layer(0.75)}>
          <rect x={-1200 + ((f * 1.4) % 1200)} y={1380} width={3600} height={220} fill="url(#mistG)" />
        </g>
        {/* sinar */}
        <g opacity={0.5 + Math.sin(f / 18) * 0.12} style={{ mixBlendMode: "screen" }} transform={layer(0.4)}>
          {[
            [-40, 600],
            [120, 450],
            [300, 320],
          ].map(([dx, top], i) => (
            <polygon key={i} points={`760,1170 ${dx},${top} ${dx + 90},${top - 40}`} fill="url(#ray1)" />
          ))}
        </g>
        {/* burung */}
        <g transform={layer(0.5)}>
          {Array.from({ length: 6 }).map((_, i) => {
            const flap = Math.sin(f / 3 + i * 1.7);
            const bx = -80 + f * (3.2 + i * 0.25) + i * 55;
            const by = 700 + i * 28 + Math.sin(f / 15 + i) * 10 - (i % 2) * 40;
            return <path key={i} d={`M${bx - 16} ${by} Q${bx - 8} ${by - 10 * flap} ${bx} ${by} Q${bx + 8} ${by - 10 * flap} ${bx + 16} ${by}`} stroke="#2a1838" strokeWidth={3.5} fill="none" />;
          })}
        </g>
        {/* rumput depan, parallax kuat */}
        <g transform={layer(1.4)} filter="url(#b1)">
          {Array.from({ length: 70 }).map((_, i) => {
            const x = (i / 70) * 1180 - 50;
            if (x > 300 && x < 780) return null;
            const hgt = 90 + rnd(i) * 160;
            const lean = (rnd(i + 3) - 0.5) * 60 + Math.sin(f / 15 + i) * 6;
            return <path key={i} d={`M${x - 14} 1930 Q${x + lean * 0.5} ${1930 - hgt * 0.6} ${x + lean} ${1930 - hgt} Q${x + lean * 0.3} ${1930 - hgt * 0.5} ${x + 14} 1930Z`} fill={i % 3 ? "#140b22" : "#22163a"} />;
          })}
        </g>
      </Svg>
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 250, opacity: textOp }}>
        <div style={{ fontFamily: "Playfair Display", fontStyle: "italic", fontSize: 46, color: "#ffe8c8", letterSpacing: 4, textShadow: "0 3px 18px rgba(0,0,0,.6)" }}>
          Trowulan, 1350 M
        </div>
        <div style={{ width: 120, height: 2, background: "#e8b64a", margin: "18px 0" }} />
        <div style={{ fontFamily: "Playfair Display", fontWeight: 700, fontSize: 30, color: "#ffd590", letterSpacing: 10, textShadow: "0 3px 18px rgba(0,0,0,.6)" }}>
          KERAJAAN MAJAPAHIT
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* =====================================================================
   SHOT 2 - Close-up putri
   ===================================================================== */

const SKIN = "#e8a97f";
const SKIN_SH = "#c07a5a";
const SKIN_HI = "#ffd6b2";
const HAIR = "#140d12";
const HAIR_HI = "#4d363b";
const GOLD2 = "#e3a43a";

/* Wajah oval lembut, dagu runcing (mengikuti character sheet) */
const FACE = "M372 690 C368 590 445 515 540 515 C635 515 712 590 708 690 C706 785 690 858 655 912 C622 962 582 990 540 994 C498 990 458 962 425 912 C390 858 374 785 372 690Z";

const Eye: React.FC<{ x: number; y: number; flip?: boolean; open: number; dx: number; dy: number; id: string }> = ({ x, y, flip, open, dx, dy, id }) => {
  const o = Math.max(0.05, open);
  const shape = `M-48 6 C-34 ${-36 * o} 20 ${-40 * o} 48 -2 C30 20 -24 24 -48 6Z`;
  const idx = flip ? -dx : dx;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -1 : 1},1)`}>
      <path d={shape} fill="#fff8f0" />
      <clipPath id={id}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#${id})`}>
        <circle cx={idx - 2} cy={dy + 2} r={24} fill="url(#iris)" />
        <circle cx={idx - 2} cy={dy + 2} r={24} fill="none" stroke="#2a140a" strokeWidth={2.5} />
        <circle cx={idx - 2} cy={dy + 2} r={11} fill="#1a0c06" />
        <circle cx={idx + 6} cy={dy - 7} r={6.5} fill="#fff" />
        <circle cx={idx - 10} cy={dy + 10} r={2.6} fill="#fff" opacity={0.75} />
        <path d={`M-60 ${-40 * o} L60 ${-40 * o} L60 ${-40 * o + 14} L-60 ${-40 * o + 14}Z`} fill="#8a5040" opacity={0.35} />
      </g>
      {/* kelopak atas tebal + eyeliner bersayap */}
      <path d={`M-50 8 C-34 ${-36 * o} 20 ${-40 * o} 48 -2`} fill="none" {...ink(7)} />
      <path d="M42 -6 L66 -18 L50 5Z" fill={INK} />
      <path d={`M36 ${-24 * o} l9 -10 M22 ${-32 * o} l6 -11`} stroke={INK} strokeWidth={3} strokeLinecap="round" />
      {/* lipatan kelopak */}
      <path d={`M-36 ${-26 - 16 * o} Q2 ${-44 - 16 * o} 40 ${-22 - 8 * o}`} fill="none" stroke="#8a5040" strokeWidth={3.2} strokeLinecap="round" />
      {/* bulu mata bawah */}
      <path d="M-40 14 C-14 24 20 20 44 4" fill="none" stroke="#6a3a2a" strokeWidth={2.5} strokeLinecap="round" />
    </g>
  );
};

/* Anting bunga emas */
const FlowerEarring: React.FC<{ x: number; y: number; a: number }> = ({ x, y, a }) => (
  <g transform={`translate(${x},${y}) rotate(${a})`}>
    <line x1={0} y1={0} x2={0} y2={12} stroke={GOLD2} strokeWidth={3} />
    <g transform="translate(0,28)">
      {[0, 60, 120, 180, 240, 300].map((r) => (
        <circle key={r} cx={Math.cos((r * Math.PI) / 180) * 13} cy={Math.sin((r * Math.PI) / 180) * 13} r={10} fill="#f0b43a" {...ink(2.5)} />
      ))}
      <circle r={8} fill="#ffd56a" {...ink(2.5)} />
      <circle r={3} fill="#b8701a" />
    </g>
  </g>
);

/* Poni penuh dengan ujung membulat, menyatu dengan volume rambut atas */
const frontHair = (() => {
  let d = "M356 772 C330 700 325 560 400 480 C450 432 500 420 540 420 C580 420 630 432 680 480 C755 560 750 700 724 772 C716 730 708 700 698 664";
  for (let i = 0; i < 10; i++) {
    const x0 = 698 - i * 30.8;
    const x1 = x0 - 30.8;
    const tip = (x0 + x1) / 2;
    const ty = 672 + (i % 2) * 7;
    d += ` Q${x0 - 3} ${ty} ${tip} ${ty} Q${x1 + 3} ${ty} ${x1} 658`;
  }
  d += " C374 700 364 730 356 772Z";
  return d;
})();

const Shot2: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 150], [1.28, 1.42], { easing: Easing.out(Easing.quad) });
  const look = interpolate(f, [40, 78], [0, 1], { ...C, easing: ease });
  const dx = -12 + look * 12;
  const dy = 5 - look * 5;
  let open = 0.8 + look * 0.1;
  const b = f - 112;
  if (b >= 0 && b <= 7) open *= Math.abs(b - 3.5) / 3.5;
  const smile = interpolate(f, [70, 100], [0, 1], { ...C, easing: ease });
  const tilt = interpolate(f, [0, 150], [-2.5, 1.2], { easing: ease });
  const breathe = Math.sin(f / 16) * 4;
  const sway = Math.sin(f / 20) * 8;
  const ear = Math.sin(f / 11) * 8;

  return (
    <AbsoluteFill>
      <Svg>
        <defs>
          <Boil id="b2" f={f} scale={2.5} />
          <linearGradient id="bg2" x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0" stopColor="#1e0f0a" />
            <stop offset="0.55" stopColor="#4e2410" />
            <stop offset="1" stopColor="#7a3a16" />
          </linearGradient>
          <radialGradient id="bok" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ffd890" stopOpacity="0.95" />
            <stop offset="0.7" stopColor="#ffa050" stopOpacity="0.5" />
            <stop offset="1" stopColor="#ff7a30" stopOpacity="0" />
          </radialGradient>
          <radialGradient id="skinG" cx="0.55" cy="0.35" r="0.8">
            <stop offset="0" stopColor={SKIN_HI} />
            <stop offset="0.55" stopColor={SKIN} />
            <stop offset="1" stopColor="#c98a66" />
          </radialGradient>
          <radialGradient id="iris" cx="0.45" cy="0.35" r="0.65">
            <stop offset="0" stopColor="#b0703a" />
            <stop offset="0.6" stopColor="#6a3a1a" />
            <stop offset="1" stopColor="#3a1a0c" />
          </radialGradient>
          <radialGradient id="blush" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#e86a5c" stopOpacity="0.45" />
            <stop offset="1" stopColor="#e86a5c" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="kembenG" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#5e1212" />
            <stop offset="0.45" stopColor="#8e2020" />
            <stop offset="0.8" stopColor="#a02a22" />
            <stop offset="1" stopColor="#6e1616" />
          </linearGradient>
          <clipPath id="faceClip">
            <path d={FACE} />
          </clipPath>
          <filter id="blur14"><feGaussianBlur stdDeviation="14" /></filter>
          <filter id="soft18"><feGaussianBlur stdDeviation="18" /></filter>
        </defs>

        {/* latar hangat, bokeh pelita */}
        <rect width={1080} height={1920} fill="url(#bg2)" />
        <g filter="url(#blur14)">
          <rect x={30} y={0} width={120} height={1920} fill="#3a1a0e" />
          <rect x={900} y={0} width={140} height={1920} fill="#3a1a0e" />
          <path d="M150 1400 L930 1400 L1080 1920 L0 1920Z" fill="#2a1208" />
        </g>
        <g style={{ mixBlendMode: "screen" }}>
          {Array.from({ length: 16 }).map((_, i) => {
            const r = 30 + rnd(i) * 70;
            const x = rnd(i + 20) * 1080 + Math.sin(f / 40 + i) * 12;
            const y = 200 + rnd(i + 40) * 1100 - f * 0.15 * (1 + rnd(i));
            return <circle key={i} cx={x} cy={y} r={r} fill="url(#bok)" opacity={0.3 + 0.3 * Math.abs(Math.sin(f / 13 + i))} />;
          })}
        </g>

        <g transform={`translate(540 900) scale(${zoom}) translate(-540 -860)`}>
          <g transform={`translate(0 ${breathe}) rotate(${tilt} 540 1100)`} filter="url(#b2)">
            {/* rambut belakang panjang + sanggul setengah */}
            <path d={`M330 700 C300 520 410 410 540 410 C670 410 780 520 750 700 C772 950 ${790 + sway} 1250 ${812 + sway} 1720 L ${268 + sway} 1720 C ${290 + sway} 1250 308 950 330 700Z`} fill={HAIR} {...ink(6)} />
            {[360, 410, 670, 720].map((x, i) => (
              <path key={i} d={`M${x} 760 C${x + (i < 2 ? -18 : 18)} 1000 ${x + (i < 2 ? -24 : 24) + sway * 0.7} 1300 ${x + (i < 2 ? -30 : 30) + sway} 1700`} stroke={HAIR_HI} strokeWidth={3.5} fill="none" opacity={0.7} />
            ))}
            <ellipse cx={540} cy={425} rx={115} ry={42} fill={HAIR} />
            <path d="M450 425 Q495 398 540 415 Q585 398 630 425" stroke={HAIR_HI} strokeWidth={4} fill="none" />

            {/* bahu & lengan */}
            <path d="M190 1960 C170 1700 170 1320 260 1200 C300 1165 340 1148 380 1138 C430 1122 455 1100 462 1075 Q540 1112 618 1075 C625 1100 650 1122 700 1138 C740 1148 780 1165 820 1200 C910 1320 910 1700 890 1960Z" fill="url(#skinG)" {...ink(5)} />
            <path d="M505 1110 Q445 1118 385 1142 M575 1110 Q635 1118 695 1142" stroke={SKIN_SH} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.8} />

            {/* leher */}
            <path d="M472 930 C470 990 466 1040 456 1100 L624 1100 C614 1040 610 990 608 930Z" fill={SKIN} />
            <path d="M472 930 C470 990 466 1040 460 1085 M608 930 C610 990 614 1040 620 1085" fill="none" {...ink(5)} />
            <path d="M470 935 Q540 1040 610 935 L612 1010 Q540 1060 468 1010Z" fill={SKIN_SH} opacity={0.6} />
            {/* kemben batik merah tua, motif bunga sulur emas */}
            <path d="M268 1330 C410 1298 670 1298 812 1330 L830 1960 L250 1960Z" fill="url(#kembenG)" {...ink(6)} />
            <clipPath id="kemb">
              <path d="M268 1330 C410 1298 670 1298 812 1330 L830 1960 L250 1960Z" />
            </clipPath>
            <g clipPath="url(#kemb)">
              {Array.from({ length: 5 }).map((_, r) =>
                Array.from({ length: 5 }).map((__, c) => {
                  const cx = 230 + c * 160 + (r % 2) * 80;
                  const cy = 1390 + r * 140;
                  return (
                    <g key={`${r}-${c}`} transform={`translate(${cx},${cy}) scale(1.45) rotate(${(r * 37 + c * 23) % 40 - 20})`}>
                      <path d="M-64 50 C-40 0 -10 70 10 20 C25 -20 50 10 64 -40" stroke={GOLD2} strokeWidth={4} fill="none" opacity={0.85} />
                      <ellipse cx={-30} cy={34} rx={10} ry={5} transform="rotate(-30 -30 34)" fill={GOLD2} opacity={0.85} />
                      <ellipse cx={34} cy={-6} rx={10} ry={5} transform="rotate(40 34 -6)" fill={GOLD2} opacity={0.85} />
                      {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => (
                        <ellipse key={a} transform={`rotate(${a}) translate(0,-13)`} rx={6} ry={11} fill="#f0b040" />
                      ))}
                      <circle r={6} fill="#8e2020" />
                    </g>
                  );
                })
              )}
              {[330, 460, 620, 750].map((x, i) => (
                <path key={i} d={`M${x} 1345 Q${x + (i % 2 ? 26 : -26)} 1620 ${x + (i % 2 ? -10 : 18)} 1960`} stroke="#3a0808" strokeWidth={12} fill="none" opacity={0.35} />
              ))}
            </g>
            <path d="M268 1330 C410 1298 670 1298 812 1330" stroke="#f0b040" strokeWidth={5} fill="none" />
            {/* sabuk emas berbunga */}
            <path d="M256 1700 Q540 1680 824 1700 L828 1770 Q540 1750 252 1770Z" fill={GOLD2} {...ink(5)} />
            <path d="M256 1716 Q540 1696 824 1716 M254 1754 Q540 1734 826 1754" stroke="#b8701a" strokeWidth={3} fill="none" />
            <g transform="translate(540,1728)">
              {[0, 60, 120, 180, 240, 300].map((r) => (
                <ellipse key={r} transform={`rotate(${r}) translate(0,-24)`} rx={16} ry={22} fill="#f6c450" {...ink(3)} />
              ))}
              <circle r={16} fill="#ffd56a" {...ink(3)} />
            </g>

            {/* telinga (rambut diselipkan ke belakang) */}
            <ellipse cx={376} cy={770} rx={20} ry={34} fill={SKIN} {...ink(4)} />
            <path d="M372 752 Q384 768 374 790" stroke={SKIN_SH} strokeWidth={3} fill="none" />
            <ellipse cx={704} cy={770} rx={20} ry={34} fill={SKIN} {...ink(4)} />
            <path d="M708 752 Q696 768 706 790" stroke={SKIN_SH} strokeWidth={3} fill="none" />

            {/* wajah + bayangan lembut */}
            <path d={FACE} fill="url(#skinG)" {...ink(5)} />
            <g clipPath="url(#faceClip)">
              <ellipse cx={380} cy={800} rx={70} ry={260} fill="#a85a48" opacity={0.35} filter="url(#soft18)" />
              <rect x={360} y={630} width={360} height={70} fill="#8a4838" opacity={0.35} filter="url(#soft18)" />
              <path d={FACE} transform="translate(-7,0)" fill="none" stroke="#ffc08a" strokeWidth={8} opacity={0.5} />
            </g>
            <ellipse cx={455} cy={818} rx={44} ry={22} fill="url(#blush)" />
            <ellipse cx={625} cy={818} rx={44} ry={22} fill="url(#blush)" />
            {/* alis tebal melengkung */}
            <path d="M418 694 Q455 664 508 680 Q462 678 420 700Z" fill="#2a1810" {...ink(2)} />
            <path d="M662 694 Q625 664 572 680 Q618 678 660 700Z" fill="#2a1810" {...ink(2)} />
            {/* mata besar */}
            <Eye x={468} y={744} flip open={open} dx={dx} dy={dy} id="eL" />
            <Eye x={612} y={744} open={open} dx={dx} dy={dy} id="eR" />
            {/* hidung kecil */}
            <path d="M530 768 Q522 815 528 838" stroke={SKIN_SH} strokeWidth={4} fill="none" opacity={0.7} strokeLinecap="round" />
            <path d="M520 846 Q530 853 538 848 M542 848 Q550 853 560 846" stroke="#9a5040" strokeWidth={3} fill="none" strokeLinecap="round" />
            <ellipse cx={545} cy={832} rx={8} ry={5} fill={SKIN_HI} opacity={0.9} />
            {/* bibir tersenyum */}
            <g transform={`translate(0 ${-smile * 2})`}>
              <path d="M492 886 C508 873 526 871 540 878 C554 871 572 873 588 886 C566 891 514 891 492 886Z" fill="#a8283a" {...ink(3)} />
              <path d="M492 886 C514 891 566 891 588 886 C578 912 558 920 540 920 C522 920 502 912 492 886Z" fill="#c8384a" {...ink(3)} />
              <ellipse cx={550} cy={904} rx={13} ry={5} fill="#f08a88" opacity={0.75} />
              <path d={`M488 ${883 - smile * 4} Q491 888 496 887 M592 ${883 - smile * 4} Q589 888 584 887`} stroke="#8a3030" strokeWidth={3} fill="none" strokeLinecap="round" />
            </g>
            <path d="M526 958 Q540 965 554 958" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.7} />

            {/* rambut depan: volume atas + poni penuh */}
            <path d={frontHair} fill={HAIR} {...ink(5)} />
            {[1, 3, 4, 6, 8].map((i) => {
              const x1 = 698 - i * 30.8;
              return <path key={i} d={`M${x1 + (x1 - 540) * 0.08} 590 Q${x1 + 2} 630 ${x1} 656`} stroke={HAIR_HI} strokeWidth={3} fill="none" opacity={0.7} />;
            })}
            <path d="M540 440 C470 450 410 500 392 600 M540 440 C610 450 670 500 688 600" stroke={HAIR_HI} strokeWidth={3} fill="none" opacity={0.6} />
            <path d="M430 492 Q540 456 650 492" stroke="#6a4c50" strokeWidth={14} fill="none" opacity={0.55} strokeLinecap="round" />
            {/* helai diselipkan di belakang telinga */}
            <path d="M362 690 Q350 740 366 790 M718 690 Q730 740 714 790" stroke={HAIR_HI} strokeWidth={3} fill="none" />
            {/* anting bunga */}
            <FlowerEarring x={374} y={800} a={ear} />
            <FlowerEarring x={706} y={800} a={-ear * 0.8} />
          </g>
        </g>

        {/* debu / bara melayang */}
        {Array.from({ length: 26 }).map((_, i) => {
          const x = rnd(i + 3) * 1080 + Math.sin(f / 20 + i) * 20;
          const y = ((rnd(i + 7) * 1920 - f * (1.2 + rnd(i) * 1.5)) % 1920 + 1920) % 1920;
          return <circle key={i} cx={x} cy={y} r={2 + rnd(i + 11) * 3} fill="#ffd28a" opacity={0.5 + 0.4 * Math.sin(f / 6 + i)} />;
        })}
      </Svg>
    </AbsoluteFill>
  );
};

/* =====================================================================
   SHOT 3 - Patih karikatur, extreme close-up
   ===================================================================== */

const FACE3 = "M160 900 C150 700 300 560 540 560 C780 560 930 700 920 900 C915 1100 900 1300 800 1430 C720 1520 620 1560 540 1560 C460 1560 360 1520 280 1430 C180 1300 165 1100 160 900Z";

export const Shot3: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 150], [1.08, 1.0], { easing: Easing.out(Easing.quad) });
  // lirikan curiga: kiri -> kanan -> tengah
  const eyeX = interpolate(f, [0, 25, 45, 85, 105, 150], [0, 0, -26, -26, 24, 24], { ...C, easing: ease });
  const browUp = interpolate(f, [95, 110, 140, 150], [0, 1, 1, 1], C);
  const twitch = f > 112 && f < 124 ? Math.sin((f - 112) * 1.6) * 4 : 0;
  const beadAmp = 6 * Math.exp(-f / 120) + 1.5;
  const fadeOut = interpolate(f, [132, 150], [0, 1], C);

  const freckles = Array.from({ length: 70 }).map((_, i) => {
    const side = i % 2 ? 1 : -1;
    return { x: 540 + side * (170 + rnd(i) * 200), y: 1020 + rnd(i + 99) * 220, r: 2 + rnd(i + 5) * 2.5 };
  });

  return (
    <AbsoluteFill>
      <Svg>
        <defs>
          <Boil id="b3" f={f} scale={4} />
          <linearGradient id="bg3" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#2a0f2e" />
            <stop offset="0.6" stopColor="#6a1e34" />
            <stop offset="1" stopColor="#b2442e" />
          </linearGradient>
          <radialGradient id="skin3" cx="0.62" cy="0.42" r="0.7">
            <stop offset="0" stopColor="#f4b893" />
            <stop offset="0.6" stopColor="#e19a7c" />
            <stop offset="1" stopColor="#b86c62" />
          </radialGradient>
          <linearGradient id="hat" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#0f0b1c" />
            <stop offset="0.7" stopColor="#1e1734" />
            <stop offset="1" stopColor="#2b2250" />
          </linearGradient>
          <clipPath id="face3"><path d={FACE3} /></clipPath>
          <filter id="blur10"><feGaussianBlur stdDeviation="10" /></filter>
        </defs>
        <rect width={1080} height={1920} fill="url(#bg3)" />
        {/* latar: tirai manik kabur */}
        <g filter="url(#blur10)" opacity={0.7}>
          {Array.from({ length: 12 }).map((_, i) => (
            <g key={i}>
              {Array.from({ length: 14 }).map((__, k) => (
                <circle key={k} cx={40 + i * 92} cy={60 + k * 130} r={18} fill={i % 3 ? "#7fbf9e" : "#ffcf80"} opacity={0.5} />
              ))}
            </g>
          ))}
        </g>

        <g transform={`translate(540 1000) scale(${zoom}) translate(-540 -1000)`} filter="url(#b3)">
          {/* ===== badan proporsional: leher kekar, bahu lebar ~2.2x kepala ===== */}
          <path d="M-60 1920 L-60 1720 C30 1610 210 1545 385 1505 Q540 1565 695 1505 C870 1545 1050 1610 1140 1720 L1140 1920Z" fill="#26493c" {...ink(7)} />
          <path d="M-60 1720 C30 1610 210 1545 385 1505 L400 1600 Q200 1650 60 1920 L-60 1920Z" fill="#132a24" opacity={0.55} />
          {/* leher */}
          <path d="M392 1180 C390 1300 385 1420 380 1520 L700 1520 C695 1420 690 1300 688 1180Z" fill="#d58a70" {...ink(7)} />
          <path d="M392 1280 Q540 1420 688 1280 L694 1400 Q540 1500 386 1400Z" fill="#a65a58" opacity={0.6} />
          <path d="M440 1330 L470 1500 M640 1330 L610 1500" stroke="#a65a58" strokeWidth={6} fill="none" opacity={0.7} />
          {/* dada terbuka (V) + tepi emas */}
          <path d="M385 1505 L540 1780 L695 1505 Q540 1565 385 1505Z" fill="#d58a70" {...ink(6)} />
          <path d="M385 1505 L540 1780 L695 1505" stroke="#e8b64a" strokeWidth={24} fill="none" />
          <path d="M385 1505 L540 1780 L695 1505" stroke={INK} strokeWidth={4} fill="none" />
          {/* kalung besar */}
          <path d="M405 1525 Q540 1680 675 1525" stroke="#e8b64a" strokeWidth={20} fill="none" />
          {Array.from({ length: 7 }).map((_, i) => {
            const t = (i + 1) / 8;
            return <circle key={i} cx={405 + 270 * t} cy={1525 + 310 * t * (1 - t)} r={10} fill="#c22838" {...ink(3)} />;
          })}
          {/* hiasan bahu */}
          <circle cx={150} cy={1680} r={46} fill="#e8b64a" {...ink(5)} />
          <circle cx={930} cy={1680} r={46} fill="#e8b64a" {...ink(5)} />
          <circle cx={150} cy={1680} r={18} fill="#c22838" {...ink(3)} />
          <circle cx={930} cy={1680} r={18} fill="#c22838" {...ink(3)} />

          {/* ===== kepala (skala 0.8 agar proporsional dengan badan) ===== */}
          <g transform="translate(540 960) scale(0.8) translate(-540 -1000)">
          {/* rambut samping / cambang */}
          <path d="M180 700 C160 850 168 1000 200 1110 L262 1080 C240 980 236 850 252 720Z" fill={INK} />
          <path d="M900 700 C920 850 912 1000 880 1110 L818 1080 C840 980 844 850 828 720Z" fill={INK} />
          {/* telinga + subeng */}
          <ellipse cx={160} cy={1000} rx={48} ry={80} fill="#d58a70" {...ink(6)} />
          <ellipse cx={920} cy={1000} rx={48} ry={80} fill="#d58a70" {...ink(6)} />
          <circle cx={150} cy={1095} r={42} fill="#f2c45a" {...ink(5)} />
          <circle cx={150} cy={1095} r={18} fill="#c22838" {...ink(3)} />
          <circle cx={930} cy={1095} r={42} fill="#f2c45a" {...ink(5)} />
          <circle cx={930} cy={1095} r={18} fill="#c22838" {...ink(3)} />
          {/* wajah */}
          <path d={FACE3} fill="url(#skin3)" {...ink(8)} />
          <g clipPath="url(#face3)">
            <ellipse cx={200} cy={1050} rx={120} ry={500} fill="#6a3a7a" opacity={0.3} />
            <path d={FACE3} transform="translate(-12,0)" fill="none" stroke="#ffb27a" strokeWidth={14} opacity={0.7} />
          </g>
          {/* bintik */}
          {freckles.map((p, i) => (
            <circle key={i} cx={p.x} cy={p.y} r={p.r} fill="#8a4040" opacity={0.55} />
          ))}
          {/* pipi */}
          <ellipse cx={300} cy={1150} rx={90} ry={50} fill="#e0606a" opacity={0.3} />
          <ellipse cx={780} cy={1150} rx={90} ry={50} fill="#e0606a" opacity={0.3} />
          {/* kerut dahi */}
          <path d="M380 760 Q540 735 700 760 M420 795 Q540 778 660 795" stroke="#9a5550" strokeWidth={5} fill="none" strokeLinecap="round" />

          {/* mata - setengah tertutup curiga */}
          {[
            { x: 380, flip: true },
            { x: 700, flip: false },
          ].map(({ x, flip }, i) => (
            <g key={i}>
              <path d={`M${x - 85} 945 C${x - 40} 915 ${x + 40} 912 ${x + 85} 935 C${x + 40} 975 ${x - 40} 978 ${x - 85} 945Z`} fill="#fbf2ea" {...ink(5)} />
              <clipPath id={`e3${i}`}>
                <path d={`M${x - 85} 945 C${x - 40} 915 ${x + 40} 912 ${x + 85} 935 C${x + 40} 975 ${x - 40} 978 ${x - 85} 945Z`} />
              </clipPath>
              <g clipPath={`url(#e3${i})`}>
                <circle cx={x + eyeX} cy={950} r={24} fill="#1a0f14" />
                <circle cx={x + eyeX + 7} cy={942} r={6} fill="#fff" />
              </g>
              {/* kelopak berat */}
              <path d={`M${x - 92} 942 C${x - 40} 922 ${x + 40} 920 ${x + 92} 936`} fill="none" {...ink(12)} />
              <path d={`M${x - 70} 985 Q${x} 1005 ${x + 70} 985`} stroke="#9a5550" strokeWidth={5} fill="none" strokeLinecap="round" />
              <path d={`M${x + (flip ? -95 : 95)} 945 l${flip ? -18 : 18} 8`} stroke={INK} strokeWidth={5} strokeLinecap="round" />
            </g>
          ))}
          {/* alis tebal */}
          <path d="M215 885 Q320 815 478 865 L470 900 Q330 858 228 918Z" fill={INK} />
          <g transform={`translate(0 ${-34 * browUp}) rotate(${-6 * browUp} 700 880)`}>
            <path d="M865 885 Q760 815 602 865 L610 900 Q750 858 852 918Z" fill={INK} />
          </g>
          {/* hidung besar */}
          <path d="M520 900 C504 1040 470 1130 468 1185 C466 1238 520 1258 560 1248 C612 1236 622 1192 602 1150 C586 1112 574 1020 560 900" fill="#d98870" {...ink(7)} />
          <path d="M520 920 C506 1040 480 1120 478 1180" stroke="#a65a58" strokeWidth={10} fill="none" opacity={0.55} />
          <ellipse cx={575} cy={1170} rx={16} ry={10} fill="#ffd2b0" opacity={0.85} />
          <path d="M498 1222 Q512 1236 526 1228 M570 1230 Q584 1236 594 1222" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" />
          {/* mulut cemberut */}
          <path d="M478 1372 Q540 1352 602 1372" stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />
          {/* kumis melengkung */}
          <g transform={`rotate(${twitch} 540 1270)`}>
            <path d="M540 1262 C600 1236 700 1244 780 1292 C838 1326 880 1300 898 1246 C910 1322 862 1374 790 1356 C700 1330 620 1306 540 1306Z" fill={INK} />
          </g>
          <g transform={`rotate(${-twitch} 540 1270)`}>
            <path d="M540 1262 C480 1236 380 1244 300 1292 C242 1326 200 1300 182 1246 C170 1322 218 1374 290 1356 C380 1330 460 1306 540 1306Z" fill={INK} />
          </g>
          <path d="M520 1430 Q540 1520 560 1430Z" fill={INK} />

          {/* kuluk / mahkota */}
          <path d="M250 700 L295 210 Q540 150 785 210 L830 700Z" fill="url(#hat)" {...ink(7)} />
          {/* kilau ungu ala referensi */}
          {[
            [360, 320],
            [470, 260],
            [620, 300],
            [700, 430],
            [400, 470],
          ].map(([x, y], i) => (
            <path key={i} d={`M${x} ${y} l18 -26 l6 20 l22 -18 l-8 34 l-24 -8Z`} fill="#8b7fe0" opacity={0.85} />
          ))}
          <rect x={240} y={640} width={600} height={64} rx={10} fill="#e8b64a" {...ink(6)} />
          {Array.from({ length: 10 }).map((_, i) => (
            <circle key={i} cx={275 + i * 59} cy={672} r={13} fill={i % 2 ? "#c22838" : "#2f8f7a"} {...ink(3)} />
          ))}
          <path d="M540 360 L590 440 L540 540 L490 440Z" fill="#f2c45a" {...ink(5)} />
          <circle cx={540} cy={445} r={22} fill="#c22838" {...ink(4)} />
          <rect x={290} y={395} width={500} height={14} fill="#e8b64a" opacity={0.9} />
          {/* papan atas + untaian manik berayun */}
          <rect x={130} y={130} width={820} height={44} rx={8} fill="#2a2040" {...ink(6)} />
          <rect x={130} y={130} width={820} height={12} fill="#e8b64a" />
          {Array.from({ length: 13 }).map((_, i) => {
            const x = 160 + i * 63;
            if (x > 300 && x < 780) {
              // tengah: lebih pendek agar mahkota terlihat
            }
            const len = x > 300 && x < 780 ? 6 : 10;
            const ang = Math.sin(f / 9 + i * 0.6) * beadAmp;
            return (
              <g key={i} transform={`rotate(${ang} ${x} 174)`}>
                <line x1={x} y1={174} x2={x} y2={174 + len * 34} stroke={INK} strokeWidth={3} />
                {Array.from({ length: len }).map((__, k) => (
                  <circle key={k} cx={x} cy={196 + k * 34} r={12} fill={k % 4 === 3 ? "#f2c45a" : "#8fd0b0"} {...ink(3)} />
                ))}
              </g>
            );
          })}
          </g>
        </g>
        <rect width={1080} height={1920} fill="#000" opacity={fadeOut} />
      </Svg>
    </AbsoluteFill>
  );
};

/* =====================================================================
   PENUTUP
   ===================================================================== */
const EndCard: React.FC = () => {
  const f = useCurrentFrame();
  const op = interpolate(f, [0, 15], [0, 1], C);
  const sp = interpolate(f, [0, 45], [30, 14], { ...C, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #2a1430 0%, #07040c 70%)", alignItems: "center", justifyContent: "center" }}>
      <div style={{ opacity: op, textAlign: "center" }}>
        <div style={{ fontFamily: "Playfair Display", fontWeight: 700, fontSize: 118, color: "#f2c45a", letterSpacing: sp, textShadow: "0 0 40px rgba(242,196,90,.35)" }}>
          MAJAPAHIT
        </div>
        <div style={{ fontFamily: "Playfair Display", fontStyle: "italic", fontSize: 42, color: "#ffe8c8", marginTop: 20 }}>
          Sang Penguasa Nusantara
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* =====================================================================
   KOMPOSISI
   ===================================================================== */
export const MajapahitCinematic: React.FC = () => {
  const frame = useCurrentFrame();
  const grainX = (frame * 137) % 400;
  const grainY = (frame * 71) % 400;
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      <Audio src={staticFile("majapahit_music.wav")} />
      <Sequence from={0} durationInFrames={135}>
        <Shot1 />
      </Sequence>
      <Sequence from={135} durationInFrames={150}>
        <Shot2 />
      </Sequence>
      <Sequence from={285} durationInFrames={150}>
        <Shot3 />
      </Sequence>
      <Sequence from={435} durationInFrames={45}>
        <EndCard />
      </Sequence>

      {/* tekstur kertas (statis) */}
      <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.22, pointerEvents: "none" }}>
        <svg width={1080} height={1920}>
          <filter id="paper">
            <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={3} seed={3} />
            <feColorMatrix type="saturate" values="0" />
            <feComponentTransfer>
              <feFuncA type="linear" slope="0" intercept="1" />
            </feComponentTransfer>
          </filter>
          <rect width={1080} height={1920} filter="url(#paper)" />
        </svg>
      </AbsoluteFill>
      {/* grain film bergerak */}
      <AbsoluteFill style={{ opacity: 0.14, mixBlendMode: "overlay", overflow: "hidden" }}>
        <Img src={staticFile("grain.png")} style={{ position: "absolute", left: -grainX, top: -grainY, width: 2400, height: 2400, objectFit: "cover" }} />
      </AbsoluteFill>
      {/* vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(8,3,16,.6) 100%)" }} />
    </AbsoluteFill>
  );
};
