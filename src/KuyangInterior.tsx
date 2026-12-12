import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill } from "remotion";

/**
 * Interior detail untuk "Kuyang": ruang tengah, kamar, lorong (adegan lari), dan ponsel
 * bergaya iPhone 16 Pro (tanpa logo). Semua dalam koordinat adegan 1080x1920.
 */

const LN = "#1e120a";
const k = (w: number) => ({ stroke: LN, strokeWidth: w, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });
const rr = (i: number) => {
  const x = Math.sin(i * 57.31 + 1.7) * 43758.5453;
  return x - Math.floor(x);
};

export const InteriorDefs: React.FC = () => (
  <defs>
    <filter id="ib3" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="3" /></filter>
    <filter id="ib8" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="8" /></filter>
    <filter id="ib20" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="20" /></filter>
    <filter id="ib50" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="50" /></filter>
    <filter id="iwood">
      <feTurbulence type="fractalNoise" baseFrequency="0.006 0.16" numOctaves={3} seed={5} />
      <feColorMatrix type="matrix" values="0 0 0 0 0.12  0 0 0 0 0.07  0 0 0 0 0.03  0 0 0 0.9 -0.25" />
    </filter>
    <filter id="iwoodH">
      <feTurbulence type="fractalNoise" baseFrequency="0.16 0.006" numOctaves={3} seed={9} />
      <feColorMatrix type="matrix" values="0 0 0 0 0.12  0 0 0 0 0.07  0 0 0 0 0.03  0 0 0 0.9 -0.25" />
    </filter>
    {/* anyaman bambu: tiap sel bergradasi */}
    <linearGradient id="iBamH" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#d8b47a" />
      <stop offset="0.5" stopColor="#c69c60" />
      <stop offset="1" stopColor="#a07844" />
    </linearGradient>
    <linearGradient id="iBamV" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#a8804a" />
      <stop offset="0.5" stopColor="#bc9258" />
      <stop offset="1" stopColor="#8e6a3a" />
    </linearGradient>
    <pattern id="iAnyam" width={64} height={64} patternUnits="userSpaceOnUse">
      <rect width={64} height={64} fill="#7a5a30" />
      <rect x={2} y={4} width={28} height={24} rx={3} fill="url(#iBamH)" />
      <rect x={34} y={36} width={28} height={24} rx={3} fill="url(#iBamH)" />
      <rect x={36} y={2} width={24} height={28} rx={3} fill="url(#iBamV)" />
      <rect x={4} y={34} width={24} height={28} rx={3} fill="url(#iBamV)" />
      <line x1={4} y1={10} x2={28} y2={10} stroke="#e8c890" strokeWidth={1.2} opacity={0.6} />
      <line x1={36} y1={42} x2={60} y2={42} stroke="#e8c890" strokeWidth={1.2} opacity={0.6} />
    </pattern>
    {/* tikar purun */}
    <pattern id="iTikar" width={40} height={40} patternUnits="userSpaceOnUse">
      <rect width={40} height={40} fill="#b89458" />
      <path d="M0 10 L40 10 M0 30 L40 30" stroke="#8e6a34" strokeWidth={6} />
      <path d="M10 0 L10 40 M30 0 L30 40" stroke="#d4b47a" strokeWidth={4} opacity={0.7} />
      <rect x={0} y={18} width={40} height={4} fill="#8a2a24" opacity={0.6} />
    </pattern>
    <pattern id="iBatik" width={90} height={90} patternUnits="userSpaceOnUse">
      <rect width={90} height={90} fill="#3a5a8a" />
      <circle cx={45} cy={45} r={22} fill="none" stroke="#e8d8a8" strokeWidth={4} />
      <circle cx={45} cy={45} r={8} fill="#e8d8a8" />
      {[0, 90, 180, 270].map((a) => (
        <ellipse key={a} cx={45} cy={12} rx={6} ry={10} fill="#c89a48" transform={`rotate(${a} 45 45)`} />
      ))}
      <circle cx={0} cy={0} r={10} fill="#2a4470" />
      <circle cx={90} cy={90} r={10} fill="#2a4470" />
    </pattern>
    <pattern id="iNet" width={14} height={14} patternUnits="userSpaceOnUse">
      <path d="M0 0 L14 0 M0 0 L0 14" stroke="#ffffff" strokeWidth={1.4} opacity={0.55} />
    </pattern>
    <linearGradient id="iPost" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#2e1c10" />
      <stop offset="0.55" stopColor="#6a4428" />
      <stop offset="0.8" stopColor="#7a5232" />
      <stop offset="1" stopColor="#3e2616" />
    </linearGradient>
    <linearGradient id="iBeam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#7a5232" />
      <stop offset="1" stopColor="#3a2414" />
    </linearGradient>
    <radialGradient id="iBulb" cx="0.4" cy="0.35" r="0.65">
      <stop offset="0" stopColor="#ffffff" />
      <stop offset="0.6" stopColor="#fff2c0" />
      <stop offset="1" stopColor="#e8c878" />
    </radialGradient>
    <linearGradient id="iCurtain" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#8e2a20" />
      <stop offset="0.3" stopColor="#c8483a" />
      <stop offset="0.55" stopColor="#a8362a" />
      <stop offset="0.8" stopColor="#d0544a" />
      <stop offset="1" stopColor="#8e2a20" />
    </linearGradient>
    <linearGradient id="iNight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#101c3a" />
      <stop offset="1" stopColor="#2e4272" />
    </linearGradient>
  </defs>
);

/** Tiang kayu vertikal dengan serat. */
const Post: React.FC<{ x: number; y0: number; y1: number; w?: number }> = ({ x, y0, y1, w = 60 }) => (
  <g>
    <rect x={x} y={y0} width={w} height={y1 - y0} fill="url(#iPost)" {...k(4)} />
    <rect x={x} y={y0} width={w} height={y1 - y0} filter="url(#iwood)" opacity={0.6} />
  </g>
);

/** Balok horizontal. */
const Beam: React.FC<{ y: number; h?: number; x0?: number; x1?: number }> = ({ y, h = 44, x0 = -400, x1 = 2200 }) => (
  <g>
    <rect x={x0} y={y} width={x1 - x0} height={h} fill="url(#iBeam)" {...k(4)} />
    <rect x={x0} y={y} width={x1 - x0} height={h} filter="url(#iwoodH)" opacity={0.6} />
    <rect x={x0} y={y + h} width={x1 - x0} height={18} fill="#000" opacity={0.3} filter="url(#ib8)" />
  </g>
);

/** Bohlam dengan kabel & fitting. */
const Bulb: React.FC<{ x: number; y: number; top?: number }> = ({ x, y, top = -400 }) => (
  <g>
    <line x1={x} y1={top} x2={x} y2={y - 40} stroke="#1a1a1a" strokeWidth={4} />
    <rect x={x - 14} y={y - 44} width={28} height={30} rx={4} fill="#d8d0c0" {...k(3)} />
    <circle cx={x} cy={y} r={30} fill="url(#iBulb)" {...k(3)} />
    <path d={`M${x - 8} ${y - 6} q8 -12 16 0`} stroke="#c8a050" strokeWidth={2.5} fill="none" />
  </g>
);

/** Jendela bertirai dengan pemandangan malam (koordinat sama dengan animasi). */
export const WindowHD: React.FC<{ wind?: number; outside?: React.ReactNode; x?: number; y?: number; w?: number; h?: number; id?: string }> = ({ wind = 0, outside, x = 60, y = 380, w = 420, h = 560, id = "w" }) => (
  <g>
    <clipPath id={`wc${id}`}>
      <rect x={x} y={y} width={w} height={h} />
    </clipPath>
    <rect x={x} y={y} width={w} height={h} fill="url(#iNight)" />
    <g clipPath={`url(#wc${id})`}>
      <circle cx={x + w * 0.76} cy={y + h * 0.18} r={34} fill="#f0f0dc" />
      <circle cx={x + w * 0.76} cy={y + h * 0.18} r={60} fill="#c8d4f0" opacity={0.2} filter="url(#ib8)" />
      <path d={`M${x} ${y + h * 0.86} Q${x + w * 0.2} ${y + h * 0.66} ${x + w * 0.36} ${y + h * 0.8} Q${x + w * 0.52} ${y + h * 0.6} ${x + w * 0.7} ${y + h * 0.78} Q${x + w * 0.85} ${y + h * 0.66} ${x + w} ${y + h * 0.8} L${x + w} ${y + h} L${x} ${y + h}Z`} fill="#0c1426" />
      {outside}
      {/* pantulan kaca */}
      <path d={`M${x + w * 0.1} ${y + h} L${x + w * 0.35} ${y} L${x + w * 0.45} ${y} L${x + w * 0.2} ${y + h}Z`} fill="#ffffff" opacity={0.06} />
    </g>
    <rect x={x} y={y} width={w} height={h} fill="none" stroke="#3a2414" strokeWidth={28} />
    <rect x={x} y={y} width={w} height={h} fill="none" stroke="#6a4428" strokeWidth={10} />
    <line x1={x + w / 2} y1={y} x2={x + w / 2} y2={y + h} stroke="#3a2414" strokeWidth={18} />
    <line x1={x} y1={y + h * 0.45} x2={x + w} y2={y + h * 0.45} stroke="#3a2414" strokeWidth={12} />
    <rect x={x - 30} y={y + h - 10} width={w + 60} height={40} fill="url(#iBeam)" {...k(4)} />
    {/* tirai berlipat dengan gradasi */}
    <path d={`M${x - 20} ${y - 20} L${x + w * 0.33} ${y - 20} C${x + w * 0.31 + wind * 30} ${y + h * 0.4} ${x + w * 0.36 + wind * 50} ${y + h * 0.75} ${x + w * 0.31 + wind * 60} ${y + h + 20} L${x - 20} ${y + h + 20}Z`} fill="url(#iCurtain)" {...k(4)} />
    <path d={`M${x + w + 20} ${y - 20} L${x + w * 0.67} ${y - 20} C${x + w * 0.69 + wind * 20} ${y + h * 0.4} ${x + w * 0.64 + wind * 40} ${y + h * 0.75} ${x + w * 0.69 + wind * 50} ${y + h + 20} L${x + w + 20} ${y + h + 20}Z`} fill="url(#iCurtain)" {...k(4)} />
    {[0.05, 0.14, 0.24, 0.76, 0.86, 0.95].map((t, i) => (
      <g key={i}>
        <path d={`M${x + w * t} ${y - 10} Q${x + w * t + (i < 3 ? 8 : -8) + wind * 20} ${y + h * 0.55} ${x + w * t + wind * 40} ${y + h + 14}`} stroke="#6a1a14" strokeWidth={9} fill="none" opacity={0.6} />
        <path d={`M${x + w * t + 10} ${y - 10} Q${x + w * t + 18 + wind * 20} ${y + h * 0.55} ${x + w * t + 10 + wind * 40} ${y + h + 14}`} stroke="#f08070" strokeWidth={3} fill="none" opacity={0.45} />
      </g>
    ))}
    {/* gantungan tirai */}
    <rect x={x - 40} y={y - 44} width={w + 80} height={20} rx={10} fill="#4a2e1c" {...k(3)} />
    {Array.from({ length: 9 }).map((_, i) => (
      <circle key={i} cx={x - 20 + (i * (w + 40)) / 8} cy={y - 34} r={7} fill="#c8a050" stroke="#5a3a10" strokeWidth={2} />
    ))}
  </g>
);

/** Jam dinding menunjuk 12 malam. */
const Clock: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    <circle r={96} fill="#000" opacity={0.3} filter="url(#ib8)" transform="translate(8 10)" />
    <circle r={92} fill="#6a4428" {...k(5)} />
    <circle r={78} fill="#f8f2e2" {...k(3)} />
    <circle r={78} fill="none" stroke="#d8ccb0" strokeWidth={8} opacity={0.6} />
    {Array.from({ length: 12 }).map((_, i) => (
      <line key={i} x1={0} y1={-68} x2={0} y2={i % 3 ? -62 : -56} stroke={LN} strokeWidth={i % 3 ? 3 : 6} transform={`rotate(${i * 30})`} />
    ))}
    <path d="M-5 0 L0 -48 L5 0Z" fill={LN} />
    <path d="M-3 0 L0 -64 L3 0Z" fill={LN} transform="rotate(3)" />
    <line x1={0} y1={12} x2={0} y2={-66} stroke="#c8343a" strokeWidth={2} transform="rotate(178)" />
    <circle r={6} fill="#c8a050" {...k(2)} />
    <path d="M-60 -40 Q-30 -70 20 -72" stroke="#fff" strokeWidth={6} opacity={0.5} fill="none" />
  </g>
);

/** Bingkai foto/kaligrafi. */
const Frame: React.FC<{ x: number; y: number; w: number; h: number; children?: React.ReactNode }> = ({ x, y, w, h, children }) => (
  <g>
    <rect x={x + 6} y={y + 10} width={w} height={h} fill="#000" opacity={0.3} filter="url(#ib8)" />
    <rect x={x} y={y} width={w} height={h} fill="#c8a050" {...k(4)} />
    <rect x={x + 12} y={y + 12} width={w - 24} height={h - 24} fill="#8a6428" />
    <rect x={x + 18} y={y + 18} width={w - 36} height={h - 36} fill="#f4ecd8" />
    <g>{children}</g>
    <path d={`M${x + 22} ${y + 22} L${x + w * 0.5} ${y + 22} L${x + 22} ${y + h * 0.5}Z`} fill="#fff" opacity={0.25} />
  </g>
);

const WeddingPhoto: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <Frame x={x} y={y} w={150} h={190}>
    <rect x={x + 18} y={y + 18} width={114} height={154} fill="#8aa8c0" />
    <circle cx={x + 58} cy={y + 80} r={20} fill="#eaa983" />
    <path d={`M${x + 40} ${y + 70} Q${x + 58} ${y + 50} ${x + 76} ${y + 70} L${x + 76} ${y + 100} L${x + 40} ${y + 100}Z`} fill="#1e1416" />
    <circle cx={x + 58} cy={y + 82} r={16} fill="#eaa983" />
    <circle cx={x + 96} cy={y + 78} r={19} fill="#d39a72" />
    <path d={`M${x + 78} ${y + 66} Q${x + 96} ${y + 52} ${x + 114} ${y + 66}`} fill="#141012" stroke="#141012" strokeWidth={6} />
    <path d={`M${x + 30} ${y + 172} Q${x + 58} ${y + 104} ${x + 82} ${y + 172}Z`} fill="#f4f0e8" />
    <path d={`M${x + 72} ${y + 172} Q${x + 96} ${y + 104} ${x + 122} ${y + 172}Z`} fill="#2a2a3a" />
    <rect x={x + 18} y={y + 150} width={114} height={22} fill="#c8a050" opacity={0.6} />
  </Frame>
);

const Calendar: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g>
    <rect x={x + 6} y={y + 10} width={170} height={240} fill="#000" opacity={0.25} filter="url(#ib8)" />
    <rect x={x} y={y} width={170} height={240} fill="#fbf6ea" {...k(3)} />
    <rect x={x} y={y} width={170} height={110} fill="#5a8ab0" />
    <path d={`M${x} ${y + 110} Q${x + 40} ${y + 60} ${x + 90} ${y + 90} Q${x + 130} ${y + 60} ${x + 170} ${y + 100} L${x + 170} ${y + 110}Z`} fill="#3a6a4a" />
    <rect x={x} y={y + 110} width={170} height={26} fill="#c83a32" />
    <text x={x + 85} y={y + 130} textAnchor="middle" fontFamily="sans-serif" fontWeight={700} fontSize={18} fill="#fff">
      DESEMBER
    </text>
    {Array.from({ length: 28 }).map((_, i) => (
      <rect key={i} x={x + 10 + (i % 7) * 22} y={y + 146 + Math.floor(i / 7) * 22} width={16} height={16} fill={i % 7 === 0 ? "#e8a0a0" : "#d8d0c0"} />
    ))}
    <circle cx={x + 85} cy={y - 6} r={5} fill="#555" />
  </g>
);

/* ------------------------------------------------------------------ */
/* RUANG TENGAH                                                          */
/* ------------------------------------------------------------------ */
export const LivingRoomHD: React.FC<{ wind?: number; outside?: React.ReactNode }> = ({ wind = 0, outside }) => (
  <g>
    {/* plafon: kasau & sisi bawah atap */}
    <rect x={-400} y={-400} width={2600} height={700} fill="#2a1a10" />
    {Array.from({ length: 16 }).map((_, i) => (
      <g key={i}>
        <path d={`M${-400 + i * 180} 300 L${-300 + i * 180} -400`} stroke="#4a2e1c" strokeWidth={26} />
        <path d={`M${-392 + i * 180} 300 L${-292 + i * 180} -400`} stroke="#6a4428" strokeWidth={6} />
      </g>
    ))}
    <rect x={-400} y={-400} width={2600} height={700} fill="#000" opacity={0.25} />
    {/* dinding anyaman dengan bayangan sudut */}
    <rect x={-400} y={290} width={2600} height={1200} fill="url(#iAnyam)" />
    <rect x={-400} y={290} width={2600} height={160} fill="#000" opacity={0.35} filter="url(#ib50)" />
    <rect x={-400} y={1340} width={2600} height={160} fill="#000" opacity={0.3} filter="url(#ib50)" />
    <Beam y={268} h={46} />
    <Beam y={1460} h={36} />
    <Post x={-10} y0={260} y1={1500} w={70} />
    <Post x={1030} y0={260} y1={1500} w={70} />
    <Post x={560} y0={260} y1={360} w={50} />
    <Bulb x={560} y={430} top={300} />
    <WindowHD wind={wind} outside={outside} id="lr" />
    <Clock x={800} y={520} />
    {/* rak dinding: termos, radio, toples kerupuk */}
    <rect x={650} y={760} width={340} height={22} fill="url(#iBeam)" {...k(3)} />
    <path d="M670 782 L690 820 M970 782 L950 820" stroke="#3a2414" strokeWidth={8} />
    <g>
      <rect x={672} y={652} width={58} height={108} rx={14} fill="#2a6ab0" {...k(3)} />
      <rect x={672} y={652} width={58} height={108} rx={14} fill="#fff" opacity={0.15} transform="translate(-14 0) scale(1 1)" clipPath="none" />
      <rect x={684} y={638} width={34} height={18} rx={4} fill="#d8d0c0" {...k(2.5)} />
      <path d="M684 680 L684 740" stroke="#8ac0f0" strokeWidth={6} opacity={0.6} />
    </g>
    <g>
      <rect x={750} y={680} width={150} height={80} rx={8} fill="#7a4a2a" {...k(3)} />
      <circle cx={790} cy={720} r={24} fill="#3a2a1a" {...k(2)} />
      {[0, 1, 2, 3].map((i) => (
        <circle key={i} cx={790} cy={720} r={6 + i * 5} fill="none" stroke="#5a4a3a" strokeWidth={1.5} />
      ))}
      <rect x={830} y={700} width={56} height={16} fill="#e8d8a8" {...k(1.5)} />
      <circle cx={846} cy={738} r={6} fill="#c8a050" />
      <circle cx={870} cy={738} r={6} fill="#c8a050" />
      <line x1={890} y1={680} x2={940} y2={600} stroke="#888" strokeWidth={3} />
    </g>
    <g>
      <path d="M916 690 L976 690 L970 760 L922 760Z" fill="#d8eaf0" opacity={0.75} {...k(2.5)} />
      <rect x={914} y={680} width={64} height={14} rx={4} fill="#c83a32" {...k(2)} />
      {[0, 1, 2].map((i) => (
        <ellipse key={i} cx={932 + i * 14} cy={730 + (i % 2) * 12} rx={10} ry={6} fill="#f0d8a0" />
      ))}
    </g>
    {/* kaligrafi */}
    <Frame x={300} y={1040} w={230} h={130}>
      <rect x={318} y={1058} width={194} height={94} fill="#1e3a2a" />
      <path d="M340 1120 q20 -30 40 0 q20 -40 40 0 q14 -20 30 -6 q14 10 40 -14" stroke="#e8c870" strokeWidth={5} fill="none" strokeLinecap="round" />
      <circle cx={400} cy={1080} r={4} fill="#e8c870" />
      <circle cx={460} cy={1084} r={4} fill="#e8c870" />
    </Frame>
    {/* lemari TV & TV tabung */}
    <g>
      <rect x={620} y={1120} width={380} height={340} fill="url(#iPost)" {...k(5)} />
      <rect x={620} y={1120} width={380} height={340} filter="url(#iwood)" opacity={0.5} />
      <rect x={640} y={1260} width={160} height={180} fill="#4a2e1c" {...k(3)} />
      <rect x={820} y={1260} width={160} height={180} fill="#4a2e1c" {...k(3)} />
      <circle cx={790} cy={1350} r={7} fill="#c8a050" />
      <circle cx={830} cy={1350} r={7} fill="#c8a050" />
      <rect x={640} y={1140} width={340} height={100} fill="#3a2414" {...k(3)} />
      <rect x={660} y={1160} width={70} height={70} fill="#c8a050" opacity={0.5} />
      <rect x={680} y={940} width={260} height={190} rx={22} fill="#2a2a2e" {...k(4)} />
      <rect x={700} y={958} width={180} height={150} rx={26} fill="#1a2a2a" />
      <path d="M712 970 Q760 962 800 980" stroke="#fff" strokeWidth={8} opacity={0.18} fill="none" />
      <circle cx={914} cy={990} r={9} fill="#555" />
      <circle cx={914} cy={1022} r={9} fill="#555" />
      {[0, 1, 2, 3, 4].map((i) => (
        <line key={i} x1={902} y1={1052 + i * 10} x2={926} y2={1052 + i * 10} stroke="#444" strokeWidth={3} />
      ))}
      <path d="M760 940 L720 870 M800 940 L850 860" stroke="#888" strokeWidth={4} />
      <rect x={760} y={1128} width={100} height={12} fill="#e8e0d0" opacity={0.8} />
    </g>
    {/* kipas angin berdiri */}
    <g transform="translate(150 1200)">
      <rect x={-6} y={0} width={12} height={250} fill="#d8d8d8" {...k(2)} />
      <ellipse cx={0} cy={260} rx={60} ry={16} fill="#3a7ac0" {...k(3)} />
      <circle cx={0} cy={-40} r={86} fill="none" stroke="#c8c8c8" strokeWidth={4} />
      {Array.from({ length: 12 }).map((_, i) => (
        <line key={i} x1={0} y1={-40} x2={Math.cos((i * Math.PI) / 6) * 86} y2={-40 + Math.sin((i * Math.PI) / 6) * 86} stroke="#c8c8c8" strokeWidth={2} />
      ))}
      {[0, 120, 240].map((a) => (
        <ellipse key={a} cx={0} cy={-80} rx={22} ry={38} fill="#5aa0e0" opacity={0.85} transform={`rotate(${a} 0 -40)`} />
      ))}
      <circle cx={0} cy={-40} r={14} fill="#3a7ac0" {...k(2)} />
    </g>
    {/* lantai papan + tikar purun */}
    <rect x={-400} y={1496} width={2600} height={900} fill="#5a3a24" />
    {Array.from({ length: 18 }).map((_, i) => (
      <line key={i} x1={-400 + i * 150} y1={1496} x2={-400 + i * 150 + (i * 150 - 940) * 0.4} y2={2400} stroke="#3a2414" strokeWidth={4} />
    ))}
    <rect x={-400} y={1496} width={2600} height={900} filter="url(#iwood)" opacity={0.4} />
    <path d="M120 1560 L960 1560 L1140 1920 L-60 1920Z" fill="url(#iTikar)" {...k(4)} />
    <path d="M120 1560 L960 1560 L1140 1920 L-60 1920Z" fill="#000" opacity={0.12} />
    <path d="M120 1560 L960 1560" stroke="#8a2a24" strokeWidth={10} />
    {/* bantal & sandal */}
    <ellipse cx={300} cy={1640} rx={110} ry={44} fill="url(#iBatik)" {...k(3.5)} />
    <ellipse cx={280} cy={1626} rx={70} ry={14} fill="#fff" opacity={0.2} />
    <g>
      <ellipse cx={900} cy={1530} rx={34} ry={14} fill="#3a7ac0" {...k(2.5)} />
      <ellipse cx={960} cy={1534} rx={34} ry={14} fill="#3a7ac0" {...k(2.5)} />
      <path d="M886 1526 l14 -10 l14 10 M946 1530 l14 -10 l14 10" stroke="#f0f0f0" strokeWidth={4} fill="none" />
    </g>
    {/* gelas teh di nampan */}
    <g transform="translate(560 1680)">
      <ellipse cx={0} cy={20} rx={110} ry={26} fill="#a8a8b0" {...k(3)} />
      <ellipse cx={0} cy={14} rx={96} ry={20} fill="#c8c8d0" />
      <path d="M-50 -40 L-30 -40 L-32 14 L-48 14Z" fill="#c86a2a" opacity={0.8} {...k(2)} />
      <path d="M20 -50 L60 -50 L56 14 L24 14Z" fill="#e8e8f0" {...k(2.5)} />
      <ellipse cx={40} cy={-50} rx={20} ry={6} fill="#c8a050" {...k(2)} />
    </g>
  </g>
);

/* ------------------------------------------------------------------ */
/* KAMAR TIDUR                                                           */
/* ------------------------------------------------------------------ */
export const BedroomHD: React.FC<{ bed?: boolean; window?: boolean }> = ({ bed = true, window = true }) => (
  <g>
    <rect x={-400} y={-400} width={2600} height={700} fill="#2a1a10" />
    {Array.from({ length: 10 }).map((_, i) => (
      <rect key={i} x={-400 + i * 280} y={-400} width={40} height={700} fill="#4a2e1c" {...k(3)} />
    ))}
    {/* dinding papan vertikal: tiap papan bergradasi + serat */}
    {Array.from({ length: 30 }).map((_, i) => (
      <g key={i}>
        <rect x={-400 + i * 90} y={290} width={90} height={1220} fill={["#8c6246", "#7e5640", "#946a4c"][i % 3]} />
        <rect x={-400 + i * 90} y={290} width={14} height={1220} fill="#5a3a24" opacity={0.6} />
        <rect x={-322 + i * 90} y={290} width={10} height={1220} fill="#b88a64" opacity={0.35} />
        <ellipse cx={-360 + i * 90} cy={420 + rr(i) * 900} rx={8} ry={14} fill="#5a3a24" opacity={0.7} />
      </g>
    ))}
    <rect x={-400} y={290} width={2600} height={1220} filter="url(#iwood)" opacity={0.45} />
    <rect x={-400} y={290} width={2600} height={180} fill="#000" opacity={0.35} filter="url(#ib50)" />
    <Beam y={268} h={46} />
    <rect x={-400} y={1500} width={2600} height={900} fill="#5a3a24" />
    {Array.from({ length: 18 }).map((_, i) => (
      <line key={i} x1={-400 + i * 150} y1={1500} x2={-400 + i * 150 + (i * 150 - 940) * 0.4} y2={2400} stroke="#3a2414" strokeWidth={4} />
    ))}
    <rect x={-400} y={1500} width={2600} height={900} filter="url(#iwood)" opacity={0.4} />
    <path d="M200 1700 L900 1700 L980 1920 L120 1920Z" fill="url(#iTikar)" {...k(4)} />
    <Bulb x={540} y={420} top={300} />
    <WeddingPhoto x={465} y={560} />
    <Calendar x={140} y={500} />
    {window && <WindowHD x={720} y={460} w={280} h={400} id="br" />}
    {/* paku dengan sarung terlipat tergantung */}
    <circle cx={380} cy={820} r={6} fill="#888" {...k(1.5)} />
    <path d="M330 830 L430 830 L440 1060 L320 1060Z" fill="#2a5a4a" {...k(3)} />
    <path d="M330 830 L430 830 L424 870 L336 870Z" fill="#1e4a3c" />
    <path d="M326 920 L434 920 M323 990 L437 990" stroke="#d8b04a" strokeWidth={4} />
    <path d="M360 830 L354 1060 M400 830 L406 1060" stroke="#3e7a62" strokeWidth={8} opacity={0.7} />
    <path d="M320 1060 L440 1060" stroke="#e8e0d0" strokeWidth={4} strokeDasharray="6 6" />
    {/* lemari kayu dengan cermin */}
    <g>
      <rect x={-120} y={560} width={240} height={900} fill="url(#iPost)" {...k(5)} />
      <rect x={-120} y={560} width={240} height={900} filter="url(#iwood)" opacity={0.5} />
      <rect x={-100} y={600} width={200} height={500} fill="#9ab0c0" {...k(3)} />
      <path d="M-80 620 L40 620 L-80 900Z" fill="#fff" opacity={0.3} />
      <rect x={-100} y={1140} width={200} height={290} fill="#4a2e1c" {...k(3)} />
      <circle cx={80} cy={1280} r={7} fill="#c8a050" />
    </g>
    {bed && (
      <g>
        {/* kelambu dari plafon */}
        <path d="M60 300 L1020 300 L1100 1500 L-20 1500Z" fill="#ffffff" opacity={0.08} />
        <path d="M60 300 L1020 300" stroke="#ffffff" strokeWidth={6} opacity={0.6} />
        {/* sandaran ranjang berukir */}
        <rect x={120} y={1040} width={840} height={300} rx={20} fill="url(#iPost)" {...k(5)} />
        <rect x={120} y={1040} width={840} height={300} rx={20} filter="url(#iwood)" opacity={0.5} />
        {[0, 1, 2, 3].map((i) => (
          <g key={i} transform={`translate(${230 + i * 210} 1130)`}>
            <ellipse rx={70} ry={50} fill="#4a2e1c" {...k(3)} />
            <path d="M-40 0 Q0 -40 40 0 Q0 40 -40 0Z" fill="#7a5232" />
            <circle r={10} fill="#c8a050" />
          </g>
        ))}
        {/* kasur & sprei batik */}
        <path d="M60 1300 L1020 1300 L1080 1560 L0 1560Z" fill="url(#iBatik)" {...k(5)} />
        <path d="M60 1300 L1020 1300 L1080 1560 L0 1560Z" fill="#000" opacity={0.1} />
        <rect x={0} y={1560} width={1080} height={80} fill="#2a4470" {...k(4)} />
        {/* bantal & guling */}
        <ellipse cx={300} cy={1300} rx={150} ry={50} fill="#f8f4ec" {...k(3.5)} />
        <ellipse cx={780} cy={1300} rx={150} ry={50} fill="#f8f4ec" {...k(3.5)} />
        <ellipse cx={300} cy={1288} rx={110} ry={20} fill="#fff" opacity={0.7} />
        <ellipse cx={780} cy={1288} rx={110} ry={20} fill="#fff" opacity={0.7} />
        <path d="M200 1320 Q300 1340 400 1320 M680 1320 Q780 1340 880 1320" stroke="#c8c0b0" strokeWidth={4} fill="none" />
        <rect x={420} y={1370} width={300} height={70} rx={35} fill="#e8e0f0" {...k(3)} />
        <path d="M480 1372 L480 1438 M660 1372 L660 1438" stroke="#a8a0c8" strokeWidth={6} />
        {/* tirai kelambu tersibak di sisi */}
        <path d="M60 300 C20 700 40 1100 -20 1500 L80 1500 C110 1100 100 700 120 300Z" fill="#ffffff" opacity={0.35} {...k(2)} />
        <path d="M1020 300 C1060 700 1040 1100 1100 1500 L1000 1500 C970 1100 980 700 960 300Z" fill="#ffffff" opacity={0.35} {...k(2)} />
      </g>
    )}
  </g>
);

/* ------------------------------------------------------------------ */
/* LORONG (adegan lari) - perspektif satu titik, p = jarak tempuh         */
/* ------------------------------------------------------------------ */
const VP = { x: 540, y: 820 };
const P3 = (X: number, Y: number, z: number) => ({ x: VP.x + (X * 560) / z, y: VP.y - (Y * (Y > 0 ? 840 : 1100)) / z });
const quad = (a: { x: number; y: number }, b: { x: number; y: number }, c: { x: number; y: number }, d: { x: number; y: number }) =>
  `M${a.x} ${a.y} L${b.x} ${b.y} L${c.x} ${c.y} L${d.x} ${d.y}Z`;

export const HallwayHD: React.FC<{ p?: number }> = ({ p = 0 }) => {
  const zB = 5;
  const back = { l: P3(-1, -1, zB), r: P3(1, -1, zB), tl: P3(-1, 1, zB), tr: P3(1, 1, zB) };
  const zs = (n: number, gap: number, off: number) =>
    Array.from({ length: n })
      .map((_, i) => 1 + ((((i * gap - p + off) % (n * gap)) + n * gap) % (n * gap)))
      .filter((z) => z < zB)
      .sort((a, b) => b - a);
  return (
    <g>
      {/* lantai, plafon, dinding */}
      <path d={quad(P3(-1, -1, 0.6), P3(1, -1, 0.6), back.r, back.l)} fill="#5a3a24" />
      <path d={quad(P3(-1, 1, 0.6), P3(1, 1, 0.6), back.tr, back.tl)} fill="#2a1a10" />
      <path d={quad(P3(-1, 1, 0.6), back.tl, back.l, P3(-1, -1, 0.6))} fill="#86603f" />
      <path d={quad(P3(1, 1, 0.6), back.tr, back.r, P3(1, -1, 0.6))} fill="#7a5638" />
      {/* papan lantai menuju titik hilang */}
      {Array.from({ length: 11 }).map((_, i) => {
        const X = -1 + i * 0.2;
        const a = P3(X, -1, 0.6);
        const b = P3(X, -1, zB);
        return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke="#3a2414" strokeWidth={4} />;
      })}
      {/* papan dinding horizontal */}
      {[-0.7, -0.35, 0, 0.35, 0.7].map((Y) => (
        <g key={Y}>
          <line x1={P3(-1, Y, 0.6).x} y1={P3(-1, Y, 0.6).y} x2={P3(-1, Y, zB).x} y2={P3(-1, Y, zB).y} stroke="#5a3a24" strokeWidth={4} />
          <line x1={P3(1, Y, 0.6).x} y1={P3(1, Y, 0.6).y} x2={P3(1, Y, zB).x} y2={P3(1, Y, zB).y} stroke="#4e321e" strokeWidth={4} />
        </g>
      ))}
      {/* sambungan papan vertikal di dinding */}
      {zs(10, 0.45, 0.1).map((z, i) => (
        <g key={`s${i}`}>
          <line x1={P3(-1, 1, z).x} y1={P3(-1, 1, z).y} x2={P3(-1, -1, z).x} y2={P3(-1, -1, z).y} stroke="#5a3a24" strokeWidth={5 / z} />
          <line x1={P3(1, 1, z).x} y1={P3(1, 1, z).y} x2={P3(1, -1, z).x} y2={P3(1, -1, z).y} stroke="#4e321e" strokeWidth={5 / z} />
        </g>
      ))}
      <rect x={0} y={0} width={1080} height={1920} filter="url(#iwood)" opacity={0.35} />
      {/* bayangan sudut */}
      <path d={quad(P3(-1, -1, 0.6), P3(1, -1, 0.6), P3(0.9, -1, 2), P3(-0.9, -1, 2))} fill="#000" opacity={0.15} />
      <defs>
        <radialGradient id="hwFog" cx="0.5" cy="0.43" r="0.5">
          <stop offset="0" stopColor="#1a0e08" stopOpacity="0.55" />
          <stop offset="0.35" stopColor="#1a0e08" stopOpacity="0.25" />
          <stop offset="1" stopColor="#1a0e08" stopOpacity="0" />
        </radialGradient>
      </defs>
      {/* ujung lorong: dinding & pintu kamar */}
      <path d={quad(back.tl, back.tr, back.r, back.l)} fill="#6a4a30" />
      {(() => {
        const a = P3(-0.45, 0.45, zB);
        const b = P3(0.45, -1, zB);
        return (
          <g>
            <rect x={a.x} y={a.y} width={b.x - a.x} height={b.y - a.y} fill="#3a2414" {...k(4)} />
            <rect x={a.x + 10} y={a.y + 10} width={b.x - a.x - 20} height={b.y - a.y - 10} fill="#7a5232" />
            <rect x={a.x + 22} y={a.y + 24} width={b.x - a.x - 44} height={(b.y - a.y) * 0.4} fill="none" stroke="#4a2e1c" strokeWidth={4} />
            <rect x={a.x + 22} y={a.y + 34 + (b.y - a.y) * 0.45} width={b.x - a.x - 44} height={(b.y - a.y) * 0.4} fill="none" stroke="#4a2e1c" strokeWidth={4} />
            <circle cx={b.x - 22} cy={(a.y + b.y) / 2 + 20} r={5} fill="#c8a050" />
          </g>
        );
      })()}
      <rect x={0} y={0} width={1080} height={1920} fill="url(#hwFog)" />
      {/* balok plafon bergerak */}
      {zs(6, 0.8, 0.3).map((z, i) => (
        <path key={`b${i}`} d={quad(P3(-1, 1, z), P3(1, 1, z), P3(1, 0.93, z), P3(-1, 0.93, z))} fill="url(#iBeam)" {...k(3 / z)} />
      ))}
      {/* pintu bergorden di dinding kiri, foto & kalender di kanan */}
      {zs(3, 1.6, 0).map((z, i) => (
        <g key={`d${i}`}>
          <path d={quad(P3(-1, 0.55, z), P3(-1, 0.55, z + 0.5), P3(-1, -1, z + 0.5), P3(-1, -1, z))} fill="#2a1a10" {...k(4 / z)} />
          <path d={quad(P3(-1, 0.52, z + 0.02), P3(-1, 0.52, z + 0.48), P3(-1, -0.6, z + 0.48), P3(-1, -0.75, z + 0.02))} fill="#c8483a" />
          {[0.12, 0.24, 0.36].map((t) => (
            <line key={t} x1={P3(-1, 0.5, z + t).x} y1={P3(-1, 0.5, z + t).y} x2={P3(-1, -0.7, z + t).x} y2={P3(-1, -0.7, z + t).y} stroke="#8e2a20" strokeWidth={6 / z} />
          ))}
        </g>
      ))}
      {zs(3, 1.6, 0.8).map((z, i) => (
        <g key={`f${i}`}>
          <path d={quad(P3(1, 0.5, z), P3(1, 0.5, z + 0.35), P3(1, 0.05, z + 0.35), P3(1, 0.05, z))} fill="#c8a050" {...k(3 / z)} />
          <path d={quad(P3(1, 0.44, z + 0.04), P3(1, 0.44, z + 0.31), P3(1, 0.11, z + 0.31), P3(1, 0.11, z + 0.04))} fill={i % 2 ? "#8aa8c0" : "#e8d8b0"} />
        </g>
      ))}
      {/* bohlam di tengah lorong */}
      {(() => {
        const b = P3(0, 0.6, 2.6);
        return <Bulb x={b.x} y={b.y} top={P3(0, 1, 2.6).y} />;
      })()}
      {/* sapu & jeriken dekat dinding kanan */}
      {(() => {
        const a = P3(0.9, -1, 3.2);
        const t = P3(0.97, -0.1, 3.2);
        return (
          <g>
            <line x1={a.x} y1={a.y - 40} x2={t.x} y2={t.y} stroke="#c8a060" strokeWidth={5} />
            <path d={`M${a.x - 20} ${a.y} L${a.x + 16} ${a.y} L${a.x + 6} ${a.y - 44} L${a.x - 10} ${a.y - 44}Z`} fill="#d8b878" {...k(2)} />
            <rect x={a.x - 70} y={a.y - 60} width={46} height={60} rx={6} fill="#2a6ab0" {...k(2)} />
            <rect x={a.x - 60} y={a.y - 72} width={18} height={14} fill="#c83a32" {...k(1.5)} />
          </g>
        );
      })()}
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* PONSEL bergaya iPhone 16 Pro (Desert Titanium, tanpa logo)            */
/* ------------------------------------------------------------------ */
export type PhoneScreen = "ring" | "call";
export const IPhone16Pro: React.FC<{ screen: PhoneScreen; t?: number; secs?: number; swipe?: number; x?: number; y?: number; s?: number }> = ({ screen, t = 0, secs = 0, swipe = 0, x = 540, y = 960, s = 1 }) => {
  const Wd = 470;
  const Ht = 1010;
  const X0 = -Wd / 2;
  const Y0 = -Ht / 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <defs>
        <linearGradient id="ipTi" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#8a7a68" />
          <stop offset="0.08" stopColor="#e8d8c0" />
          <stop offset="0.2" stopColor="#b8a48a" />
          <stop offset="0.8" stopColor="#b8a48a" />
          <stop offset="0.92" stopColor="#f0e2cc" />
          <stop offset="1" stopColor="#7a6a58" />
        </linearGradient>
        <linearGradient id="ipWall" x1="0" y1="0" x2="0.4" y2="1">
          <stop offset="0" stopColor="#3a2a5a" />
          <stop offset="0.5" stopColor="#7a3a6a" />
          <stop offset="1" stopColor="#d07a5a" />
        </linearGradient>
        <linearGradient id="ipCall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a4250" />
          <stop offset="1" stopColor="#141820" />
        </linearGradient>
        <clipPath id="ipScr">
          <rect x={X0 + 20} y={Y0 + 20} width={Wd - 40} height={Ht - 40} rx={62} />
        </clipPath>
      </defs>
      {/* bayangan */}
      <rect x={X0 + 14} y={Y0 + 24} width={Wd} height={Ht} rx={80} fill="#000" opacity={0.35} filter="url(#ib20)" />
      {/* tombol samping: Action, volume (kiri), power & Camera Control (kanan) */}
      <rect x={X0 - 8} y={Y0 + 200} width={12} height={56} rx={5} fill="url(#ipTi)" {...k(2)} />
      <rect x={X0 - 8} y={Y0 + 290} width={12} height={92} rx={5} fill="url(#ipTi)" {...k(2)} />
      <rect x={X0 - 8} y={Y0 + 400} width={12} height={92} rx={5} fill="url(#ipTi)" {...k(2)} />
      <rect x={-X0 - 4} y={Y0 + 300} width={12} height={140} rx={5} fill="url(#ipTi)" {...k(2)} />
      <rect x={-X0 - 2} y={Y0 + 640} width={8} height={90} rx={4} fill="#5a4a3a" {...k(1.5)} />
      {/* bingkai titanium */}
      <rect x={X0} y={Y0} width={Wd} height={Ht} rx={80} fill="url(#ipTi)" {...k(3)} />
      <rect x={X0 + 6} y={Y0 + 6} width={Wd - 12} height={Ht - 12} rx={75} fill="#0a0a0c" />
      {/* layar */}
      <g clipPath="url(#ipScr)">
        {screen === "ring" ? (
          <g>
            <rect x={X0} y={Y0} width={Wd} height={Ht} fill="url(#ipWall)" />
            <circle cx={120} cy={-260} r={180} fill="#f0a070" opacity={0.25} filter="url(#ib50)" />
            <text x={0} y={Y0 + 190} textAnchor="middle" fontFamily="sans-serif" fontSize={26} fill="#e8e0f0" opacity={0.85}>
              seluler
            </text>
            <text x={0} y={Y0 + 250} textAnchor="middle" fontFamily="sans-serif" fontWeight={600} fontSize={54} fill="#fff">
              Suami ❤
            </text>
            <circle cx={0} cy={Y0 + 420} r={86} fill="#ffffff" opacity={0.18} />
            <circle cx={0} cy={Y0 + 400} r={40} fill="#d39a72" />
            <path d={`M-70 ${Y0 + 480} Q0 ${Y0 + 420} 70 ${Y0 + 480}`} fill="#6a7484" />
            {/* tombol bulat Pengingat / Pesan */}
            {[-110, 110].map((bx, i) => (
              <g key={bx}>
                <circle cx={bx} cy={Y0 + 700} r={34} fill="#ffffff" opacity={0.2} />
                <text x={bx} y={Y0 + 765} textAnchor="middle" fontFamily="sans-serif" fontSize={20} fill="#fff">
                  {i ? "Pesan" : "Pengingat"}
                </text>
              </g>
            ))}
            {/* geser untuk menjawab */}
            <rect x={X0 + 50} y={Y0 + 830} width={Wd - 100} height={92} rx={46} fill="#ffffff" opacity={0.22} />
            <text x={30} y={Y0 + 886} textAnchor="middle" fontFamily="sans-serif" fontSize={26} fill="#fff" opacity={0.9 - swipe}>
              geser untuk menjawab
            </text>
            <circle cx={X0 + 96 + swipe * (Wd - 192)} cy={Y0 + 876} r={40} fill="#ffffff" />
            <path d={`M${X0 + 82 + swipe * (Wd - 192)} ${Y0 + 880} q14 -16 28 0`} stroke="#3ac46a" strokeWidth={8} fill="none" strokeLinecap="round" />
          </g>
        ) : (
          <g>
            <rect x={X0} y={Y0} width={Wd} height={Ht} fill="url(#ipCall)" />
            <text x={0} y={Y0 + 230} textAnchor="middle" fontFamily="sans-serif" fontWeight={600} fontSize={52} fill="#fff">
              Suami ❤
            </text>
            <text x={0} y={Y0 + 278} textAnchor="middle" fontFamily="sans-serif" fontSize={28} fill="#c8ccd4">
              {`00:${String(secs).padStart(2, "0")}`}
            </text>
            {[
              ["audio", -130, 470],
              ["FaceTime", 0, 470],
              ["bisu", 130, 470],
              ["tambah", -130, 620],
              ["papan", 130, 620],
            ].map(([l, bx, by]) => (
              <g key={l as string}>
                <circle cx={bx as number} cy={Y0 + (by as number)} r={48} fill="#ffffff" opacity={l === "audio" ? 0.85 : 0.18} />
                <text x={bx as number} y={Y0 + (by as number) + 80} textAnchor="middle" fontFamily="sans-serif" fontSize={20} fill="#e8eaf0">
                  {l}
                </text>
              </g>
            ))}
            <circle cx={0} cy={Y0 + 620} r={48} fill="#ff3b30" />
            <path d={`M-20 ${Y0 + 624} q20 -16 40 0`} stroke="#fff" strokeWidth={8} fill="none" strokeLinecap="round" />
            {Array.from({ length: 9 }).map((_, i) => {
              const h = 12 + Math.abs(Math.sin(t / 3 + i)) * 40;
              return <rect key={i} x={-110 + i * 26} y={Y0 + 360 - h / 2} width={12} height={h} rx={6} fill="#7ab8ff" />;
            })}
          </g>
        )}
        {/* pantulan kaca */}
        <path d={`M${X0} ${Y0 + 100} L${X0 + 200} ${Y0} L${X0 + 300} ${Y0} L${X0} ${Y0 + 280}Z`} fill="#fff" opacity={0.08} />
      </g>
      {/* Dynamic Island */}
      <rect x={-64} y={Y0 + 46} width={128} height={38} rx={19} fill="#000" />
      <circle cx={40} cy={Y0 + 65} r={8} fill="#111a2a" />
      <circle cx={42} cy={Y0 + 63} r={3} fill="#3a4a6a" />
      {/* garis bezel tipis */}
      <rect x={X0 + 20} y={Y0 + 20} width={Wd - 40} height={Ht - 40} rx={62} fill="none" stroke="#000" strokeWidth={3} />
    </g>
  );
};

/** Bagian belakang: kaca doff + modul tiga kamera, flash, LiDAR. */
const IPhoneBack: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <defs>
      <linearGradient id="ipBack" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#d8c8b0" />
        <stop offset="0.5" stopColor="#c4b298" />
        <stop offset="1" stopColor="#a89878" />
      </linearGradient>
      <radialGradient id="ipLens" cx="0.4" cy="0.35" r="0.65">
        <stop offset="0" stopColor="#4a5a8a" />
        <stop offset="0.4" stopColor="#141828" />
        <stop offset="1" stopColor="#000" />
      </radialGradient>
    </defs>
    <rect x={-235 + 14} y={-505 + 24} width={470} height={1010} rx={80} fill="#000" opacity={0.35} filter="url(#ib20)" />
    <rect x={-235} y={-505} width={470} height={1010} rx={80} fill="url(#ipTi)" {...k(3)} />
    <rect x={-227} y={-497} width={454} height={994} rx={74} fill="url(#ipBack)" />
    <rect x={-210} y={-480} width={230} height={230} rx={56} fill="#b8a688" stroke="#8a7a60" strokeWidth={3} />
    <rect x={-210} y={-480} width={230} height={230} rx={56} fill="#fff" opacity={0.12} />
    {[[-150, -420], [-150, -310], [-50, -365]].map(([cx, cy], i) => (
      <g key={i}>
        <circle cx={cx} cy={cy} r={50} fill="#2a2a2e" stroke="#7a6a58" strokeWidth={4} />
        <circle cx={cx} cy={cy} r={36} fill="url(#ipLens)" />
        <circle cx={cx} cy={cy} r={14} fill="#05060a" />
        <circle cx={cx - 12} cy={cy - 14} r={7} fill="#fff" opacity={0.55} />
      </g>
    ))}
    <circle cx={-40} cy={-440} r={16} fill="#f4ecd8" stroke="#7a6a58" strokeWidth={2} />
    <circle cx={-40} cy={-290} r={14} fill="#1a1a1e" stroke="#7a6a58" strokeWidth={2} />
    <circle cx={-90} cy={-458} r={5} fill="#2a2a2e" />
  </g>
);

/* ------------------------------------------------------------------ */
/* Lembar desain                                                         */
/* ------------------------------------------------------------------ */
const Poster: React.FC<{ title: string; children: React.ReactNode; bg?: string }> = ({ title, children, bg = "#000" }) => (
  <AbsoluteFill style={{ background: bg }}>
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <InteriorDefs />
      {children}
      <rect x={0} y={1820} width={1080} height={100} fill="#000" opacity={0.55} />
      <text x={540} y={1884} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={38} fill="#f4ead8">
        {title}
      </text>
    </svg>
  </AbsoluteFill>
);

export const InteriorRuangTengah: React.FC = () => (
  <Poster title="Ruang tengah · dinding anyaman bambu, jam 12 malam">
    <LivingRoomHD />
  </Poster>
);

export const InteriorKamar: React.FC = () => (
  <Poster title="Kamar · ranjang berukir, kelambu, lemari bercermin">
    <BedroomHD />
  </Poster>
);

export const InteriorLorong: React.FC = () => (
  <Poster title="Lorong · adegan lari menuju pintu kamar">
    <HallwayHD p={0.4} />
  </Poster>
);

export const IPhoneSheet: React.FC = () => (
  <AbsoluteFill style={{ background: "#14161c" }}>
    <svg viewBox="0 0 2400 1600" width={2400} height={1600} style={{ position: "absolute", inset: 0 }}>
      <InteriorDefs />
      <defs>
        <radialGradient id="ipBg" cx="0.5" cy="0.4" r="0.8">
          <stop offset="0" stopColor="#2e323e" />
          <stop offset="1" stopColor="#0c0d12" />
        </radialGradient>
      </defs>
      <rect width={2400} height={1600} fill="url(#ipBg)" />
      <text x={70} y={96} fontFamily="Playfair Display" fontWeight={700} fontSize={58} fill="#e8d8c0" letterSpacing={6}>
        PONSEL
      </text>
      <text x={72} y={142} fontFamily="Playfair Display" fontStyle="italic" fontSize={28} fill="#f0e4d4">
        Properti · gaya iPhone 16 Pro, Desert Titanium
      </text>
      <IPhone16Pro screen="ring" x={480} y={830} s={1.18} swipe={0} />
      <IPhone16Pro screen="call" t={6} secs={14} x={1120} y={830} s={1.18} />
      <IPhoneBack x={1760} y={830} s={1.18} />
      {[
        [480, "Panggilan masuk · geser untuk menjawab"],
        [1120, "Sedang tersambung"],
        [1760, "Belakang · tiga kamera"],
      ].map(([x, t]) => (
        <text key={x as number} x={x as number} y={1520} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={30} fill="#f0e4d4">
          {t}
        </text>
      ))}
    </svg>
  </AbsoluteFill>
);
