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
  const s = interpolate(t, [0, 1], [1.0, 0.55]);
  const bob = Math.abs(Math.sin(f / 4.5)) * 5;
  return (
    <g transform={`translate(${x},${y - bob}) scale(${s})`}>
      <ellipse cx={0} cy={6} rx={40} ry={8} fill="#000" opacity={0.3} />
      <path d="M-30 0 L-18 -110 L18 -110 L30 0Z" fill="#c22838" {...ink(4)} />
      <path d="M-18 -110 L-28 -40 L-14 -40Z" fill="#e8b64a" />
      <path d="M-22 -112 Q0 -122 22 -112 L18 -160 L-18 -160Z" fill="#e8a27e" {...ink(4)} />
      <path d="M-20 -150 Q-24 -200 0 -200 Q24 -200 20 -150 L22 -60 L-22 -60Z" fill="#0d0a18" {...ink(4)} />
      <circle cx={0} cy={-205} r={7} fill="#e8b64a" />
    </g>
  );
};

const Shot1: React.FC = () => {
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

const SKIN = "#f1b08c";
const SKIN_SH = "#c97a6c";
const HAIR = "#0e0b1c";

const FACE = "M395 760 C395 640 460 570 540 570 C620 570 685 640 685 760 C685 860 660 930 610 975 C585 998 562 1008 540 1008 C518 1008 495 998 470 975 C420 930 395 860 395 760Z";

const Eye: React.FC<{ x: number; y: number; flip?: boolean; open: number; dx: number; dy: number; id: string }> = ({ x, y, flip, open, dx, dy, id }) => {
  const o = Math.max(0.04, open);
  const shape = `M-44 2 C-24 ${-30 * o} 20 ${-32 * o} 44 -4 C24 16 -22 18 -44 2Z`;
  const idx = flip ? -dx : dx;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -1.15 : 1.15},1.15)`}>
      <path d={shape} fill="#fbf2ea" />
      <clipPath id={id}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#${id})`}>
        <circle cx={idx} cy={dy - 2} r={19} fill="#4a2616" />
        <circle cx={idx} cy={dy - 2} r={13} fill="#24120c" />
        <circle cx={idx + 6} cy={dy - 9} r={5} fill="#fff" />
        <circle cx={idx - 6} cy={dy + 5} r={2.2} fill="#fff" opacity={0.7} />
        {/* bayangan kelopak di bola mata */}
        <path d={`M-50 ${-34 * o} L50 ${-34 * o} L50 ${-34 * o + 12} L-50 ${-34 * o + 12}Z`} fill="#b07a7a" opacity={0.5} />
      </g>
      {/* garis kelopak atas tebal + eyeliner bersayap */}
      <path d={`M-46 3 C-24 ${-30 * o} 20 ${-32 * o} 44 -4 L60 -16`} fill="none" {...ink(8)} />
      {/* lipatan kelopak */}
      <path d={`M-34 ${-22 - 14 * o} Q4 ${-38 - 14 * o} 40 ${-18 - 6 * o}`} fill="none" stroke={INK} strokeWidth={3.5} strokeLinecap="round" opacity={0.85} />
      {/* bulu mata bawah */}
      <path d="M-30 13 C-10 20 18 18 40 2" fill="none" stroke="#5a2a2a" strokeWidth={2.5} />
      <path d="M44 -4 l10 -2 M40 0 l9 3" stroke={INK} strokeWidth={3} strokeLinecap="round" />
      {/* garis di bawah mata (gaya referensi) */}
      <path d="M-16 30 l8 -3 M0 32 l8 -3" stroke="#a6505a" strokeWidth={2.5} strokeLinecap="round" />
    </g>
  );
};

const Earring: React.FC<{ x: number; y: number; a: number }> = ({ x, y, a }) => (
  <g transform={`translate(${x},${y}) rotate(${a})`}>
    <circle r={9} fill="#f2c45a" {...ink(3)} />
    <line x1={0} y1={9} x2={0} y2={70} stroke="#e8b64a" strokeWidth={4} />
    <path d="M0 70 L14 92 L0 116 L-14 92Z" fill="#f2c45a" {...ink(3)} />
    <circle cx={0} cy={93} r={5} fill="#c22838" />
    <path d="M0 116 Q10 132 0 146 Q-10 132 0 116Z" fill="#f2c45a" {...ink(2.5)} />
  </g>
);

const Shot2: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 150], [1.0, 1.12], { easing: Easing.out(Easing.quad) });
  const look = interpolate(f, [40, 78], [0, 1], { ...C, easing: ease });
  const dx = -12 + look * 12;
  const dy = 6 - look * 6;
  let open = 0.52 + look * 0.2;
  // kedip
  const b = f - 112;
  if (b >= 0 && b <= 7) open *= Math.abs(b - 3.5) / 3.5;
  const tilt = interpolate(f, [0, 150], [-2.5, 1.2], { easing: ease });
  const breathe = Math.sin(f / 16) * 4;
  const sway = Math.sin(f / 20) * 9;
  const ear = Math.sin(f / 11) * 7;

  return (
    <AbsoluteFill>
      <Svg>
        <defs>
          <Boil id="b2" f={f} scale={3} />
          <linearGradient id="bg2" x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0" stopColor="#2b2156" />
            <stop offset="0.6" stopColor="#4a2756" />
            <stop offset="1" stopColor="#2a1230" />
          </linearGradient>
          <radialGradient id="bok" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ffcf80" stopOpacity="0.95" />
            <stop offset="0.7" stopColor="#ff9a50" stopOpacity="0.55" />
            <stop offset="1" stopColor="#ff7a40" stopOpacity="0" />
          </radialGradient>
          <radialGradient id="skinG" cx="0.62" cy="0.4" r="0.75">
            <stop offset="0" stopColor="#ffd2b2" />
            <stop offset="0.55" stopColor={SKIN} />
            <stop offset="1" stopColor="#d58a76" />
          </radialGradient>
          <radialGradient id="blush" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ec6f78" stopOpacity="0.6" />
            <stop offset="1" stopColor="#ec6f78" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="kembenG" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#7c1424" />
            <stop offset="0.45" stopColor="#c0242f" />
            <stop offset="0.8" stopColor="#d8343a" />
            <stop offset="1" stopColor="#a01c2c" />
          </linearGradient>
          <linearGradient id="scarfG" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#f6cf63" />
            <stop offset="1" stopColor="#c98a22" />
          </linearGradient>
          <linearGradient id="hairHi" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#6c66c4" stopOpacity="0" />
            <stop offset="0.5" stopColor="#8d86e0" stopOpacity="0.9" />
            <stop offset="1" stopColor="#6c66c4" stopOpacity="0" />
          </linearGradient>
          <clipPath id="faceClip">
            <path d={FACE} />
          </clipPath>
          <filter id="blur14"><feGaussianBlur stdDeviation="14" /></filter>
          <filter id="blur6"><feGaussianBlur stdDeviation="6" /></filter>
        </defs>

        {/* latar: pendopo malam, bokeh pelita */}
        <rect width={1080} height={1920} fill="url(#bg2)" />
        <g filter="url(#blur14)">
          <rect x={30} y={0} width={120} height={1920} fill="#5e1628" />
          <rect x={900} y={0} width={140} height={1920} fill="#5e1628" />
          <rect x={0} y={0} width={1080} height={180} fill="#3a0f22" />
          <path d="M150 1400 L930 1400 L1080 1920 L0 1920Z" fill="#26102a" />
        </g>
        <g style={{ mixBlendMode: "screen" }}>
          {Array.from({ length: 16 }).map((_, i) => {
            const r = 30 + rnd(i) * 70;
            const x = rnd(i + 20) * 1080 + Math.sin(f / 40 + i) * 12;
            const y = 200 + rnd(i + 40) * 1100 - f * 0.15 * (1 + rnd(i));
            return <circle key={i} cx={x} cy={y} r={r} fill="url(#bok)" opacity={0.35 + 0.35 * Math.abs(Math.sin(f / 13 + i))} />;
          })}
        </g>

        <g transform={`translate(540 860) scale(${zoom}) translate(-540 -860)`}>
          <g transform={`translate(0 ${breathe}) rotate(${tilt} 540 1100)`} filter="url(#b2)">
            {/* rambut belakang */}
            <path
              d={`M380 720 C360 560 450 478 540 478 C630 478 720 560 700 720 C722 950 ${760 + sway} 1250 ${790 + sway} 1660
                  L ${750 + sway} 1630 L ${715 + sway} 1680 L ${670 + sway} 1640 L ${400 + sway} 1650 L ${355 + sway} 1690 L ${320 + sway} 1640 L ${290 + sway} 1670
                  C ${318 + sway} 1250 358 950 380 720Z`}
              fill={HAIR}
              {...ink(6)}
            />
            {/* leher */}
            <path d="M480 950 L476 1095 Q540 1128 604 1095 L600 950Z" fill={SKIN} {...ink(6)} />
            <path d="M470 975 Q540 1070 610 975 L604 1045 Q540 1080 476 1045Z" fill={SKIN_SH} opacity={0.8} />
            {/* bahu */}
            <path d="M120 1560 C130 1300 280 1140 478 1082 Q540 1112 602 1082 C800 1140 950 1300 960 1560Z" fill="url(#skinG)" {...ink(6)} />
            <path d="M120 1560 C130 1300 280 1140 478 1082 L470 1200 Q300 1220 200 1560Z" fill="#8a4f8a" opacity={0.28} />
            <path d="M400 1170 Q450 1150 500 1160 M580 1160 Q630 1150 680 1170" stroke={SKIN_SH} strokeWidth={5} fill="none" strokeLinecap="round" />
            {/* kalung */}
            <path d="M440 1120 Q540 1190 640 1120" stroke="#e8b64a" strokeWidth={10} fill="none" />
            <path d="M440 1120 Q540 1190 640 1120" fill="none" {...ink(2)} />
            {Array.from({ length: 7 }).map((_, i) => {
              const t = (i + 1) / 8;
              const px = 440 + 200 * t;
              const py = 1120 + 140 * t * (1 - t) * 2;
              return <path key={i} d={`M${px} ${py} L${px + 7} ${py + 18} L${px} ${py + 32} L${px - 7} ${py + 18}Z`} fill="#f2c45a" {...ink(2)} />;
            })}
            <circle cx={540} cy={1180} r={16} fill="#c22838" {...ink(3)} />

            {/* kemben batik kawung */}
            <path d="M225 1315 C400 1272 680 1272 855 1315 L910 1920 L170 1920Z" fill="url(#kembenG)" {...ink(7)} />
            <clipPath id="kemb">
              <path d="M225 1315 C400 1272 680 1272 855 1315 L910 1920 L170 1920Z" />
            </clipPath>
            <g clipPath="url(#kemb)">
              {Array.from({ length: 8 }).map((_, r) =>
                Array.from({ length: 9 }).map((__, c) => {
                  const cx = 200 + c * 86 + (r % 2) * 43;
                  const cy = 1360 + r * 80;
                  return (
                    <g key={`${r}-${c}`} transform={`translate(${cx},${cy})`} opacity={0.85}>
                      {[0, 90, 180, 270].map((a) => (
                        <ellipse key={a} transform={`rotate(${a}) translate(0,-17)`} rx={10} ry={15} fill="none" stroke="#efc25a" strokeWidth={3.5} />
                      ))}
                      <circle r={4} fill="#efc25a" />
                    </g>
                  );
                })
              )}
              {/* lipatan kain */}
              {[300, 420, 610, 760].map((x, i) => (
                <path key={i} d={`M${x} 1330 Q${x + (i % 2 ? 30 : -30)} 1620 ${x + (i % 2 ? -10 : 20)} 1920`} stroke="#5a0e1c" strokeWidth={14} fill="none" opacity={0.45} />
              ))}
              <rect x={150} y={1300} width={250} height={700} fill="#3a1050" opacity={0.25} />
            </g>
            <path d="M225 1315 C400 1272 680 1272 855 1315 L860 1350 C680 1308 400 1308 220 1350Z" fill="#e8b64a" {...ink(4)} />
            {/* selendang emas di bahu kanan */}
            <path d="M700 1110 C780 1140 860 1200 880 1290 C860 1420 820 1600 760 1920 L620 1920 C680 1650 720 1450 740 1320 C730 1240 700 1170 660 1130Z" fill="url(#scarfG)" {...ink(6)} />
            <path d="M720 1180 C760 1300 740 1500 700 1900 M790 1220 C810 1350 790 1550 740 1900" stroke="#b07316" strokeWidth={5} fill="none" opacity={0.7} />

            {/* rambut samping belakang wajah (gelap) */}
            <path d="M392 700 C372 860 362 1060 352 1420 L392 1440 L414 1400 C420 1100 425 900 432 760Z" fill={HAIR} {...ink(5)} />

            {/* wajah */}
            <path d={FACE} fill="url(#skinG)" {...ink(6)} />
            <g clipPath="url(#faceClip)">
              {/* bayangan ungu sisi kiri */}
              <ellipse cx={392} cy={820} rx={95} ry={320} fill="#7a4a9a" opacity={0.35} />
              <path d="M395 680 Q540 760 685 680 L685 600 L395 600Z" fill="#6a3a7a" opacity={0.3} />
              {/* rim light hangat sisi kanan */}
              <path d={FACE} transform="translate(-9,0)" fill="none" stroke="#ffb27a" strokeWidth={10} opacity={0.85} />
            </g>
            {/* blush + arsir */}
            <ellipse cx={462} cy={890} rx={50} ry={26} fill="url(#blush)" />
            <ellipse cx={618} cy={890} rx={50} ry={26} fill="url(#blush)" />
            {[0, 1, 2].map((i) => (
              <g key={i}>
                <path d={`M${444 + i * 12} 900 l9 -14`} stroke="#c0505a" strokeWidth={2.5} strokeLinecap="round" />
                <path d={`M${606 + i * 12} 900 l9 -14`} stroke="#c0505a" strokeWidth={2.5} strokeLinecap="round" />
              </g>
            ))}
            {/* alis */}
            <path d="M428 735 Q468 708 516 726" stroke={INK} strokeWidth={6.5} fill="none" strokeLinecap="round" />
            <path d="M652 735 Q612 708 564 726" stroke={INK} strokeWidth={6.5} fill="none" strokeLinecap="round" />
            {/* mata */}
            <Eye x={478} y={792} flip open={open} dx={dx} dy={dy} id="eL" />
            <Eye x={602} y={792} open={open} dx={dx} dy={dy} id="eR" />
            {/* hidung */}
            <path d="M552 815 Q562 868 550 892" stroke={SKIN_SH} strokeWidth={5} fill="none" strokeLinecap="round" />
            <path d="M524 898 Q538 908 556 898" stroke="#9a5050" strokeWidth={4} fill="none" strokeLinecap="round" />
            {/* bibir */}
            <path d="M496 946 C512 930 528 925 540 934 C552 925 568 930 584 946 C560 951 520 951 496 946Z" fill="#a01a2e" {...ink(4)} />
            <path d="M496 946 C520 951 560 951 584 946 C574 976 554 984 540 984 C526 984 506 976 496 946Z" fill="#cf2a3e" {...ink(4)} />
            <ellipse cx={552} cy={962} rx={16} ry={6} fill="#ff9a96" opacity={0.75} />

            {/* poni lurus */}
            <path
              d="M386 744 C378 578 450 503 540 503 C630 503 702 578 694 744 L672 716 L645 732 L612 714 L578 730 L540 712 L502 730 L468 714 L435 732 L408 716Z"
              fill={HAIR}
              {...ink(6)}
            />
            <path d="M440 560 Q540 520 640 560" stroke="url(#hairHi)" strokeWidth={16} fill="none" />
            <path d="M425 610 Q470 580 500 600 M590 595 Q630 578 660 610" stroke="#7d74c9" strokeWidth={5} fill="none" opacity={0.8} />
            {[460, 500, 540, 580, 620].map((x) => (
              <path key={x} d={`M${x} 540 Q${x + 4} 640 ${x} 705`} stroke="#2a2550" strokeWidth={3} fill="none" />
            ))}
            {/* rambut samping depan */}
            <path d={`M396 720 C384 900 386 1150 ${400 + sway * 0.6} 1420 L ${430 + sway * 0.6} 1395 L ${448 + sway * 0.6} 1430 C 440 1150 438 900 432 760Z`} fill={HAIR} {...ink(5)} />
            <path d={`M684 720 C696 900 694 1150 ${680 + sway * 0.6} 1420 L ${650 + sway * 0.6} 1395 L ${632 + sway * 0.6} 1430 C 640 1150 642 900 648 760Z`} fill={HAIR} {...ink(5)} />
            <path d="M405 800 Q400 1000 412 1250" stroke="#5b55a8" strokeWidth={4} fill="none" opacity={0.7} />
            <path d="M675 800 Q680 1000 668 1250" stroke="#5b55a8" strokeWidth={4} fill="none" opacity={0.7} />
            {/* jamang (mahkota) emas */}
            <g>
              <path d="M410 600 Q540 520 670 600 L664 622 Q540 548 416 622Z" fill="#e8b64a" {...ink(4)} />
              {[-2, -1, 0, 1, 2].map((k) => {
                const x = 540 + k * 52;
                const y0 = 556 + Math.abs(k) * 12 + k * k * 2;
                const hh = k === 0 ? 70 : 44 - Math.abs(k) * 6;
                return (
                  <g key={k}>
                    <path d={`M${x - 18} ${y0 + 6} Q${x} ${y0 - hh} ${x + 18} ${y0 + 6}Z`} fill="#f2c45a" {...ink(3.5)} />
                    <circle cx={x} cy={y0 - hh * 0.35} r={k === 0 ? 9 : 6} fill={k === 0 ? "#c22838" : "#2f8f7a"} {...ink(2)} />
                  </g>
                );
              })}
            </g>
            {/* anting */}
            <Earring x={412} y={880} a={ear} />
            <Earring x={668} y={880} a={-ear * 0.8} />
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

const Shot3: React.FC = () => {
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
          {/* badan & kerah */}
          <path d="M60 1920 C80 1650 260 1520 420 1500 L660 1500 C820 1520 1000 1650 1020 1920Z" fill="#26493c" {...ink(7)} />
          <path d="M300 1560 Q540 1700 780 1560 L800 1620 Q540 1770 280 1620Z" fill="#e8b64a" {...ink(5)} />
          {Array.from({ length: 9 }).map((_, i) => (
            <circle key={i} cx={320 + i * 55} cy={1600 + Math.sin((i / 8) * Math.PI) * 95} r={11} fill="#c22838" {...ink(3)} />
          ))}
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
