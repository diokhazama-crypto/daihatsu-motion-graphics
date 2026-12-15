import React from "react";
import { O, Flower } from "./Karakter";

const W = 1080;
const STAR = "M0 -1 C0.1 -0.1 0.1 -0.1 1 0 C0.1 0.1 0.1 0.1 0 1 C-0.1 0.1 -0.1 0.1 -1 0 C-0.1 -0.1 -0.1 -0.1 0 -1 Z";

// Gedung kota 2 lapis (jauh pucat, dekat lebih biru) supaya ada kedalaman
export const Kota: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => {
  const jauh = [
    [0.0, 0.55, 0.09],
    [0.1, 0.7, 0.08],
    [0.2, 0.5, 0.1],
    [0.33, 0.75, 0.07],
    [0.45, 0.6, 0.09],
    [0.58, 0.8, 0.08],
    [0.7, 0.55, 0.1],
    [0.83, 0.72, 0.08],
    [0.92, 0.6, 0.08],
  ];
  const dekat = [
    [0.02, 0.42, 0.12],
    [0.15, 0.3, 0.1],
    [0.26, 0.52, 0.13],
    [0.41, 0.36, 0.09],
    [0.51, 0.58, 0.12],
    [0.64, 0.26, 0.11],
    [0.76, 0.48, 0.1],
    [0.87, 0.34, 0.12],
  ];
  return (
    <g>
      {jauh.map(([bx, bh, bw], i) => (
        <g key={`j${i}`}>
          <rect x={x + bx * w} y={y + h - bh * h} width={bw * w} height={bh * h} fill="#cfe5f7" />
          <rect x={x + bx * w + bw * w * 0.4} y={y + h - bh * h - 30} width={4} height={30} fill="#cfe5f7" />
        </g>
      ))}
      {dekat.map(([bx, bh, bw], i) => {
        const X = x + bx * w;
        const H = bh * h;
        const Y = y + h - H;
        const Bw = bw * w;
        const cols = 3;
        const rows = Math.floor((H - 20) / 34);
        return (
          <g key={i}>
            <rect x={X} y={Y} width={Bw} height={H} fill={i % 2 ? "#a3c9ee" : "#88b6e4"} />
            <rect x={X + Bw * 0.72} y={Y} width={Bw * 0.28} height={H} fill="#6f9fd4" opacity={0.5} />
            <rect x={X - 4} y={Y - 8} width={Bw + 8} height={10} fill="#7aa6d8" />
            {Array.from({ length: rows }).map((_, r) =>
              Array.from({ length: cols }).map((__, c) => (
                <rect
                  key={`${r}-${c}`}
                  x={X + 10 + c * ((Bw - 20) / cols)}
                  y={Y + 16 + r * 34}
                  width={(Bw - 20) / cols - 8}
                  height={18}
                  fill={(r + c + i) % 5 === 0 ? "#fff6d0" : "#e7f4ff"}
                  opacity={0.9}
                />
              ))
            )}
          </g>
        );
      })}
    </g>
  );
};

const Awan: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <g fill="#e3f1fb">
      <ellipse cx={0} cy={8} rx={74} ry={34} />
      <ellipse cx={-52} cy={16} rx={52} ry={26} />
      <ellipse cx={58} cy={18} rx={50} ry={24} />
    </g>
    <g fill="#fff">
      <ellipse cx={0} cy={0} rx={70} ry={32} />
      <ellipse cx={-50} cy={10} rx={48} ry={23} />
      <ellipse cx={55} cy={12} rx={46} ry={22} />
    </g>
  </g>
);

const Lampu: React.FC<{ x: number; y: number; glow: number }> = ({ x, y, glow }) => (
  <g>
    <line x1={x} y1={0} x2={x} y2={y - 30} stroke={O} strokeWidth={4} />
    <circle cx={x} cy={y} r={110} fill="url(#lampGlow)" opacity={glow} />
    <path d={`M${x - 16} ${y - 44} h32 l4 18 h-40 Z`} fill="#3a3550" stroke={O} strokeWidth={3} />
    <circle cx={x} cy={y} r={34} fill="url(#bohlam)" stroke={O} strokeWidth={4} />
    <ellipse cx={x - 11} cy={y - 12} rx={9} ry={7} fill="#fff" />
  </g>
);

const Tanaman: React.FC<{ x: number; y: number; s: number; flip?: boolean; sway: number }> = ({ x, y, s, flip, sway }) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s})`}>
    {[-58, -30, -8, 14, 36, 60].map((a, i) => (
      <g key={i} transform={`rotate(${a + sway * (i % 2 ? 1 : -1)})`}>
        <path d="M0 0 C-42 -60 -32 -160 0 -210 C32 -160 42 -60 0 0 Z" fill={i % 2 ? "url(#daun1)" : "url(#daun2)"} stroke={O} strokeWidth={4} />
        <path d="M0 -6 C-4 -70 -2 -140 0 -196" stroke="#1f7a62" strokeWidth={3} fill="none" />
      </g>
    ))}
  </g>
);

export const Defs: React.FC = () => (
  <defs>
    <radialGradient id="lampGlow">
      <stop offset="0" stopColor="#fff3a8" stopOpacity={0.95} />
      <stop offset="1" stopColor="#fff3a8" stopOpacity={0} />
    </radialGradient>
    <radialGradient id="bohlam" cx="0.4" cy="0.4">
      <stop offset="0" stopColor="#fffef2" />
      <stop offset="1" stopColor="#ffe58a" />
    </radialGradient>
    <linearGradient id="langit" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#9fd6f7" />
      <stop offset="0.6" stopColor="#cdebfb" />
      <stop offset="1" stopColor="#eef9ff" />
    </linearGradient>
    <linearGradient id="lantai" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#eef1f8" />
      <stop offset="1" stopColor="#c3cbe0" />
    </linearGradient>
    <linearGradient id="silver" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#f7f8fb" />
      <stop offset="0.5" stopColor="#d8dde6" />
      <stop offset="1" stopColor="#a9b1c0" />
    </linearGradient>
    <linearGradient id="gorden" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#ff9cc6" />
      <stop offset="0.3" stopColor="#f2629c" />
      <stop offset="0.55" stopColor="#ff8dbd" />
      <stop offset="0.8" stopColor="#e9558f" />
      <stop offset="1" stopColor="#ff9cc6" />
    </linearGradient>
    <linearGradient id="kaca" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffffff" stopOpacity={0.8} />
      <stop offset="1" stopColor="#d6ecfc" stopOpacity={0.45} />
    </linearGradient>
    <linearGradient id="wallPink" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#ffd9ec" />
      <stop offset="1" stopColor="#fff0f7" />
    </linearGradient>
    <linearGradient id="emas" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fbe39a" />
      <stop offset="0.5" stopColor="#e3b14c" />
      <stop offset="1" stopColor="#b9862e" />
    </linearGradient>
    <linearGradient id="mejaDepan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#b5ebe6" />
      <stop offset="1" stopColor="#7fcac4" />
    </linearGradient>
    <linearGradient id="laci" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#e4dafc" />
      <stop offset="1" stopColor="#c3b1f0" />
    </linearGradient>
    <linearGradient id="daun1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#5fd4ae" />
      <stop offset="1" stopColor="#2a9d7f" />
    </linearGradient>
    <linearGradient id="daun2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#3cb994" />
      <stop offset="1" stopColor="#1e7d65" />
    </linearGradient>
    <linearGradient id="sinar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff" stopOpacity={0.55} />
      <stop offset="1" stopColor="#fff" stopOpacity={0} />
    </linearGradient>
    <filter id="blur10">
      <feGaussianBlur stdDeviation="10" />
    </filter>
    <filter id="blur4">
      <feGaussianBlur stdDeviation="4" />
    </filter>
  </defs>
);

const Lantai: React.FC<{ y: number }> = ({ y }) => (
  <g>
    <rect x={0} y={y} width={W} height={1920 - y} fill="url(#lantai)" />
    {[-900, -600, -300, 0, 300, 600, 900, 1200, 1500, 1800].map((x) => (
      <line key={x} x1={540 + (x - 540) * 0.4} y1={y} x2={x} y2={1920} stroke="#fff" strokeWidth={3} opacity={0.7} />
    ))}
    {[y + 60, y + 150, y + 280, y + 470].map((yy) => (
      <line key={yy} x1={0} y1={yy} x2={W} y2={yy} stroke="#fff" strokeWidth={3} opacity={0.7} />
    ))}
  </g>
);

// Sinar matahari miring dari jendela
const Sinar: React.FC<{ f: number }> = ({ f }) => (
  <g opacity={0.5 + Math.sin(f / 30) * 0.1} style={{ mixBlendMode: "screen" }}>
    <path d="M120 70 L300 70 L620 1500 L260 1500 Z" fill="url(#sinar)" />
    <path d="M420 70 L520 70 L900 1500 L700 1500 Z" fill="url(#sinar)" />
  </g>
);

// ===================== KANTOR =====================
export const Kantor: React.FC<{ f: number }> = ({ f }) => {
  const sway = Math.sin(f / 22) * 2;
  return (
    <g>
      <rect width={W} height={1920} fill="#e9eff9" />
      <rect x={20} y={70} width={1040} height={1000} fill="url(#langit)" />
      <circle cx={760} cy={300} r={120} fill="#fffbe0" opacity={0.35} filter="url(#blur10)" />
      <circle cx={760} cy={300} r={60} fill="#fffbe6" />
      <Awan x={300 + ((f * 0.5) % 200)} y={330} s={1} />
      <Awan x={880 - ((f * 0.35) % 150)} y={240} s={0.7} />
      <Kota x={20} y={400} w={1040} h={670} />
      {[280, 540, 800].map((x) => (
        <g key={x}>
          <rect x={x - 8} y={70} width={16} height={1000} fill="#fff" />
          <rect x={x + 4} y={70} width={4} height={1000} fill="#c9d4e6" />
        </g>
      ))}
      <rect x={20} y={70} width={1040} height={1000} fill="none" stroke="#fff" strokeWidth={20} />
      <rect x={20} y={1060} width={1040} height={14} fill="#c9d4e6" />
      {/* kerai */}
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <g key={i}>
          <rect x={10} y={40 + i * 24} width={1060} height={18} rx={9} fill="#fbfdff" stroke="#c0cbdd" strokeWidth={3} />
          <rect x={20} y={44 + i * 24} width={1040} height={4} rx={2} fill="#fff" />
        </g>
      ))}
      <Lantai y={1074} />
      {/* pantulan jendela di lantai */}
      <rect x={20} y={1074} width={1040} height={260} fill="url(#sinar)" opacity={0.6} />
      <Sinar f={f} />
      <Lampu x={180} y={420} glow={0.8 + Math.sin(f / 8) * 0.15} />
      <Lampu x={930} y={360} glow={0.8 + Math.cos(f / 9) * 0.15} />
      {/* rak buku kanan */}
      <g>
        <rect x={985} y={760} width={100} height={320} fill="#f7f9fc" stroke={O} strokeWidth={4} />
        {[780, 900].map((y) =>
          ["#e8336e", "#2a9d7f", "#3f63ad", "#f2c14e"].map((c, i) => (
            <g key={y + c}>
              <rect x={995 + i * 20} y={y} width={16} height={90} fill={c} stroke={O} strokeWidth={2} />
              <rect x={998 + i * 20} y={y + 14} width={10} height={6} fill="#fff" opacity={0.7} />
            </g>
          ))
        )}
        <rect x={985} y={880} width={100} height={10} fill="#dfe5f0" stroke={O} strokeWidth={3} />
      </g>
      <ellipse cx={110} cy={1100} rx={120} ry={22} fill="#2a2450" opacity={0.15} filter="url(#blur10)" />
      <Tanaman x={70} y={1100} s={1.15} sway={sway} />
      <path d="M30 1100 h80 l-10 70 h-60 Z" fill="#f6f2ff" stroke={O} strokeWidth={4} />
    </g>
  );
};

// Kursi di belakang cowok
export const Kursi: React.FC = () => (
  <g>
    <rect x={630} y={560} width={340} height={480} rx={70} fill="#2f4b57" stroke={O} strokeWidth={6} />
    <rect x={650} y={580} width={60} height={420} rx={30} fill="#3f6371" opacity={0.7} />
  </g>
);

// Meja kerja + laptop
export const Meja: React.FC<{ layar?: string }> = ({ layar }) => (
  <g>
    <ellipse cx={800} cy={1440} rx={340} ry={30} fill="#2a2450" opacity={0.2} filter="url(#blur10)" />
    {/* laptop */}
    <path d="M630 880 Q630 860 650 860 H950 Q970 860 970 880 V1010 H630 Z" fill="url(#silver)" stroke={O} strokeWidth={6} />
    <path d="M660 870 L720 870 L660 960 Z" fill="#fff" opacity={0.6} />
    <Flower x={800} y={935} r={22} color="#ffb3cf" />
    {layar && (
      <g>
        <rect x={642} y={872} width={316} height={128} rx={10} fill="#2b2f45" stroke={O} strokeWidth={5} />
        <rect x={656} y={884} width={288} height={104} rx={6} fill="#fff" />
        <rect x={656} y={884} width={288} height={26} fill="#2a9d7f" />
        <text x={800} y={903} textAnchor="middle" fontFamily="'Barlow Condensed', sans-serif" fontWeight={800} fontSize={18} fill="#fff" letterSpacing={2}>
          LAPORAN
        </text>
        <text x={800} y={962} textAnchor="middle" fontFamily="'Barlow Condensed', sans-serif" fontWeight={800} fontSize={44} fill="#e8336e">
          {layar}
        </text>
      </g>
    )}
    <path d="M596 1006 H1004 L1014 1024 H586 Z" fill="#cfd5df" stroke={O} strokeWidth={5} strokeLinejoin="round" />
    {/* tempat pensil */}
    <path d="M532 930 l-8 -52 M548 930 l2 -62 M562 930 l12 -46" stroke={O} strokeWidth={11} strokeLinecap="round" />
    <path d="M532 930 l-8 -52 M562 930 l12 -46" stroke="#e8336e" strokeWidth={6} strokeLinecap="round" />
    <path d="M548 930 l2 -62" stroke="#f2c14e" strokeWidth={6} strokeLinecap="round" />
    <rect x={520} y={930} width={56} height={84} rx={8} fill="#b7a3e8" stroke={O} strokeWidth={5} />
    <rect x={528} y={940} width={10} height={64} rx={5} fill="#fff" opacity={0.4} />
    {/* mug */}
    <rect x={1010} y={940} width={56} height={74} rx={10} fill="#2a9d7f" stroke={O} strokeWidth={5} />
    <ellipse cx={1038} cy={944} rx={24} ry={6} fill="#5b3a2a" />
    <Flower x={1038} y={980} r={13} />
    {/* daun meja */}
    <rect x={470} y={1014} width={640} height={38} rx={8} fill="#fbfcfe" stroke={O} strokeWidth={6} />
    <rect x={480} y={1020} width={620} height={6} rx={3} fill="#fff" />
    <rect x={500} y={1052} width={600} height={378} fill="url(#mejaDepan)" stroke={O} strokeWidth={6} />
    {Array.from({ length: 19 }).map((_, i) => (
      <g key={i}>
        <line x1={515 + i * 30} y1={1066} x2={515 + i * 30} y2={1410} stroke="#dcfaf6" strokeWidth={7} />
        <line x1={524 + i * 30} y1={1066} x2={524 + i * 30} y2={1410} stroke="#6bb8b1" strokeWidth={3} opacity={0.6} />
      </g>
    ))}
    <rect x={500} y={1052} width={600} height={12} fill="url(#emas)" />
    <rect x={500} y={1414} width={600} height={16} fill="url(#emas)" stroke={O} strokeWidth={4} />
    <path d="M500 1060 L560 1060 L500 1200 Z" fill="#fff" opacity={0.25} />
  </g>
);

// ===================== MEJA RIAS =====================
const Gorden: React.FC<{ flip?: boolean; sway: number }> = ({ flip, sway }) => (
  <g transform={flip ? `translate(${W} 0) scale(-1 1)` : undefined}>
    <path
      d={`M-10 0 H250 C240 200 ${210 + sway} 420 170 560 C${150 + sway} 640 ${200 + sway} 900 230 1120 H-10 Z`}
      fill="url(#gorden)"
      stroke={O}
      strokeWidth={6}
      strokeLinejoin="round"
    />
    {[40, 100, 160, 215].map((x, i) => (
      <path key={x} d={`M${x} 10 C${x - 10} 300 ${x - 40 + sway} 560 ${x - 30 + i * 6} 1110`} stroke={i % 2 ? "#ffc0dc" : "#d2417c"} strokeWidth={i % 2 ? 5 : 7} fill="none" opacity={0.75} />
    ))}
    <rect x={-10} y={0} width={270} height={40} fill="#f25c98" stroke={O} strokeWidth={5} />
    <path d="M-10 560 Q90 610 190 560" stroke={O} strokeWidth={20} fill="none" strokeLinecap="round" />
    <path d="M-10 560 Q90 610 190 560" stroke="url(#emas)" strokeWidth={13} fill="none" strokeLinecap="round" />
    <path d="M148 572 l-10 80 h28 Z" fill="url(#emas)" stroke={O} strokeWidth={3} />
    <circle cx={152} cy={572} r={10} fill="url(#emas)" stroke={O} strokeWidth={3} />
  </g>
);

export const MejaRias: React.FC<{ f: number }> = ({ f }) => {
  const sway = Math.sin(f / 25) * 8;
  return (
    <g>
      <rect width={W} height={1920} fill="url(#wallPink)" />
      <rect x={140} y={60} width={800} height={1010} fill="url(#langit)" />
      <Kota x={140} y={440} w={800} h={630} />
      <Sinar f={f} />
      {/* cermin */}
      <ellipse cx={540} cy={600} rx={300} ry={480} fill="#fff3c4" opacity={0.35} filter="url(#blur10)" />
      <path d="M326 1060 V330 A214 214 0 0 1 754 330 V1060 Z" fill="url(#emas)" stroke={O} strokeWidth={6} />
      <path d="M356 1060 V334 A184 184 0 0 1 724 334 V1060 Z" fill="url(#kaca)" stroke={O} strokeWidth={4} />
      <path d="M420 300 L600 180 L640 220 L440 380 Z M430 460 L690 280 L700 320 L440 520 Z" fill="#fff" opacity={0.5} />
      {Array.from({ length: 16 }).map((_, i) => {
        const t = i / 15;
        let x: number, y: number;
        if (t < 0.3) {
          x = 341;
          y = 1020 - (t / 0.3) * 690;
        } else if (t > 0.7) {
          x = 739;
          y = 330 + ((t - 0.7) / 0.3) * 690;
        } else {
          const a = Math.PI - ((t - 0.3) / 0.4) * Math.PI;
          x = 540 + Math.cos(a) * 199;
          y = 330 - Math.sin(a) * 199;
        }
        const on = 0.6 + 0.4 * Math.sin(f / 5 + i);
        return (
          <g key={i}>
            <circle cx={x} cy={y} r={24} fill="#fff6b0" opacity={on * 0.55} />
            <circle cx={x} cy={y} r={9} fill="url(#bohlam)" stroke={O} strokeWidth={2} />
          </g>
        );
      })}
      <Gorden sway={sway} />
      <Gorden flip sway={-sway} />
      <Lantai y={1260} />
      {/* meja rias */}
      <ellipse cx={540} cy={1400} rx={480} ry={30} fill="#2a2450" opacity={0.2} filter="url(#blur10)" />
      <rect x={100} y={1080} width={880} height={300} fill="#b7a2ec" stroke={O} strokeWidth={6} />
      {[0, 1].map((r) =>
        [0, 1, 2].map((c) => (
          <g key={`${r}${c}`}>
            <rect x={120 + c * 290} y={1100 + r * 140} width={260} height={120} rx={12} fill="url(#laci)" stroke={O} strokeWidth={4} />
            <rect x={130 + c * 290} y={1108 + r * 140} width={240} height={8} rx={4} fill="#fff" opacity={0.55} />
            <rect x={210 + c * 290} y={1152 + r * 140} width={80} height={14} rx={7} fill="url(#emas)" stroke={O} strokeWidth={3} />
          </g>
        ))
      )}
      <rect x={70} y={1040} width={940} height={42} rx={10} fill="#fdfaff" stroke={O} strokeWidth={6} />
      <rect x={80} y={1046} width={920} height={8} rx={4} fill="#fff" />
      <rect x={70} y={1074} width={940} height={8} fill="url(#emas)" />
      {/* botol kecil & tanaman */}
      <rect x={150} y={960} width={44} height={80} rx={10} fill="#ffd1e3" stroke={O} strokeWidth={4} />
      <rect x={156} y={970} width={8} height={56} rx={4} fill="#fff" opacity={0.6} />
      <rect x={160} y={938} width={24} height={24} rx={4} fill="url(#emas)" stroke={O} strokeWidth={3} />
      <rect x={210} y={985} width={36} height={55} rx={8} fill="#e3f4ff" stroke={O} strokeWidth={4} />
      <rect x={218} y={968} width={20} height={18} rx={4} fill="#b7a3e8" stroke={O} strokeWidth={3} />
      <rect x={870} y={980} width={70} height={60} rx={10} fill="#ffb3cf" stroke={O} strokeWidth={4} />
      <Tanaman x={905} y={985} s={0.55} sway={Math.sin(f / 22) * 3} />
    </g>
  );
};

// ===================== PANGGUNG PARFUM =====================
export const Botol: React.FC<{ f: number; label: string; sub: string; uid?: string; liquid?: [string, string] }> = ({ f, label, sub, uid = "a", liquid = ["#ffc2b4", "#ef7f8f"] }) => {
  const wave = (k: number) =>
    `M-150 ${-150 + Math.sin(f / 10 + k) * 6} ` +
    Array.from({ length: 13 }, (_, i) => {
      const x = -150 + i * 25;
      return `L${x} ${-150 + Math.sin(f / 10 + i * 0.6 + k) * 6}`;
    }).join(" ") +
    " L150 0 L-150 0 Z";
  return (
    <g>
      <defs>
        <linearGradient id={`kacaBotol${uid}`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#fff" stopOpacity={0.95} />
          <stop offset="0.5" stopColor="#fff4ee" stopOpacity={0.85} />
          <stop offset="1" stopColor="#ffd9d3" stopOpacity={0.95} />
        </linearGradient>
        <linearGradient id={`cairan${uid}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={liquid[0]} />
          <stop offset="1" stopColor={liquid[1]} />
        </linearGradient>
        <linearGradient id={`tutup${uid}`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#4a1f3c" />
          <stop offset="0.35" stopColor="#7a3a62" />
          <stop offset="1" stopColor="#2a0f24" />
        </linearGradient>
        <clipPath id={`badanBotol${uid}`}>
          <rect x={-150} y={-290} width={300} height={290} rx={52} />
        </clipPath>
      </defs>
      <ellipse cx={0} cy={-150} rx={260} ry={260} fill="#fff" opacity={0.3} filter="url(#blur10)" />
      {/* tutup */}
      <rect x={-72} y={-430} width={144} height={112} rx={20} fill={`url(#tutup${uid})`} stroke={O} strokeWidth={7} />
      {[-48, -24, 0, 24, 48].map((x) => (
        <line key={x} x1={x} y1={-420} x2={x} y2={-326} stroke="#1c0817" strokeWidth={3} opacity={0.5} />
      ))}
      <rect x={-58} y={-420} width={14} height={90} rx={7} fill="#fff" opacity={0.35} />
      <rect x={-56} y={-322} width={112} height={30} rx={6} fill="url(#emas)" stroke={O} strokeWidth={6} />
      <rect x={-34} y={-296} width={68} height={16} fill="#fff1e6" stroke={O} strokeWidth={5} />
      {/* badan kaca */}
      <rect x={-150} y={-290} width={300} height={290} rx={52} fill={`url(#kacaBotol${uid})`} />
      <g clipPath={`url(#badanBotol${uid})`}>
        <path d={wave(0)} fill={`url(#cairan${uid})`} />
        <path d={wave(2)} fill="#fff" opacity={0.18} />
      </g>
      <rect x={-150} y={-290} width={300} height={290} rx={52} fill="none" stroke={O} strokeWidth={8} />
      <rect x={-136} y={-276} width={272} height={262} rx={42} fill="none" stroke="#fff" strokeWidth={4} opacity={0.7} />
      <rect x={-128} y={-262} width={20} height={200} rx={10} fill="#fff" opacity={0.75} />
      <rect x={112} y={-250} width={10} height={120} rx={5} fill="#fff" opacity={0.5} />
      {/* label */}
      <rect x={-96} y={-236} width={192} height={148} rx={6} fill="#fff6e4" stroke="url(#emas)" strokeWidth={8} />
      <rect x={-86} y={-226} width={172} height={128} rx={4} fill="none" stroke="#e3b14c" strokeWidth={2} />
      <Flower x={0} y={-206} r={11} color="#ffa8cb" />
      <text x={0} y={-150} textAnchor="middle" fontFamily="'Barlow Condensed', sans-serif" fontWeight={800} fontSize={label.length > 10 ? 28 : label.length > 6 ? 38 : 48} fill={O}>
        {label}
      </text>
      <text x={0} y={-120} textAnchor="middle" fontFamily="'Barlow Condensed', sans-serif" fontWeight={700} fontSize={19} fill="#e8336e" letterSpacing={1}>
        {sub}
      </text>
      <line x1={-50} y1={-106} x2={50} y2={-106} stroke="#e3b14c" strokeWidth={3} />
      {/* kilau sudut */}
      {[
        [-150, -150, 24, 0],
        [128, -268, 18, 2],
      ].map(([x, y, s, k], i) => (
        <path key={i} d={STAR} transform={`translate(${x} ${y}) scale(${s * (0.6 + 0.4 * Math.abs(Math.sin(f / 8 + k)))})`} fill="#fff" stroke="#ffe9a8" strokeWidth={0.05} />
      ))}
    </g>
  );
};

const Daun: React.FC<{ x: number; y: number; r: number; s: number }> = ({ x, y, r, s }) => (
  <path transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`} d="M0 0 C-14 -20 -10 -50 0 -64 C10 -50 14 -20 0 0 Z" fill="url(#daun1)" stroke={O} strokeWidth={3} />
);

export const Panggung: React.FC<{ f: number }> = ({ f }) => (
  <g>
    <defs>
      <linearGradient id="ungu" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#8a55c9" />
        <stop offset="0.45" stopColor="#d47fc9" />
        <stop offset="0.8" stopColor="#f7b3d6" />
        <stop offset="1" stopColor="#fbd6e8" />
      </linearGradient>
      <radialGradient id="sorot" cx="0.5" cy="0.45">
        <stop offset="0" stopColor="#fff" stopOpacity={0.55} />
        <stop offset="1" stopColor="#fff" stopOpacity={0} />
      </radialGradient>
      <linearGradient id="podium" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#fff8fc" />
        <stop offset="1" stopColor="#f3d4e6" />
      </linearGradient>
    </defs>
    <rect width={W} height={1920} fill="url(#ungu)" />
    <ellipse cx={540} cy={760} rx={520} ry={620} fill="url(#sorot)" />
    {/* lengkungan */}
    {[0, 1, 2, 3].map((i) => {
      const r = 300 + i * 40;
      return <path key={i} d={`M${540 - r} 1300 V${700} A${r} ${r} 0 0 1 ${540 + r} 700 V1300`} stroke="#fff" strokeWidth={3} fill="none" opacity={0.45 - i * 0.08} />;
    })}
    {/* bokeh */}
    {Array.from({ length: 14 }).map((_, i) => (
      <circle key={i} cx={(i * 173) % 1080} cy={180 + ((i * 251) % 1000)} r={20 + (i % 4) * 14} fill="#fff" opacity={0.08 + 0.05 * Math.sin(f / 15 + i)} />
    ))}
    {/* podium */}
    <ellipse cx={540} cy={1240} rx={470} ry={92} fill="#c78ab0" />
    <rect x={70} y={1170} width={940} height={70} fill="url(#podium)" />
    <ellipse cx={540} cy={1170} rx={470} ry={80} fill="url(#podium)" stroke="url(#emas)" strokeWidth={10} />
    <ellipse cx={540} cy={1240} rx={470} ry={92} fill="none" stroke="url(#emas)" strokeWidth={6} />
    <ellipse cx={540} cy={1160} rx={300} ry={40} fill="#fff" opacity={0.6} />
  </g>
);

// Semak bunga di depan podium
export const SemakBunga: React.FC<{ f: number }> = ({ f }) => (
  <g>
    {Array.from({ length: 22 }).map((_, i) => (
      <Daun key={`d${i}`} x={60 + i * 46} y={1250} r={-40 + ((i * 37) % 80)} s={1.2} />
    ))}
    {Array.from({ length: 18 }).map((_, i) => {
      const x = 60 + i * 56 + (i % 2) * 14;
      const y = 1210 + (i % 3) * 22;
      return <Flower key={i} x={x} y={y} r={26 + (i % 3) * 6} rot={f * 0.3 + i * 20} color={i % 3 ? "#ffb3d1" : "#ff8fbd"} />;
    })}
  </g>
);

// Botol lotion (properti meja rias)
export const Lotion: React.FC = () => (
  <g>
    <ellipse cx={0} cy={0} rx={90} ry={16} fill="#2a2450" opacity={0.2} filter="url(#blur10)" />
    <rect x={-14} y={-300} width={28} height={50} fill="#e6eaf2" stroke={O} strokeWidth={5} />
    <path d="M-14 -300 h70 v18 h-20 v-6 h-50 Z" fill="#e6eaf2" stroke={O} strokeWidth={5} strokeLinejoin="round" />
    <rect x={-40} y={-262} width={80} height={30} rx={8} fill="#2a9d7f" stroke={O} strokeWidth={5} />
    <rect x={-76} y={-240} width={152} height={240} rx={34} fill="#fbfdff" stroke={O} strokeWidth={7} />
    <rect x={-62} y={-226} width={18} height={200} rx={9} fill="#fff" />
    <rect x={44} y={-220} width={14} height={190} rx={7} fill="#dfe5f0" />
    <rect x={-56} y={-170} width={112} height={110} rx={10} fill="#fff1f6" stroke="#f2a3c2" strokeWidth={4} />
    <Flower x={0} y={-140} r={14} />
    <text x={0} y={-92} textAnchor="middle" fontFamily="'Barlow Condensed', sans-serif" fontWeight={800} fontSize={34} fill={O}>
      LOTION
    </text>
  </g>
);
