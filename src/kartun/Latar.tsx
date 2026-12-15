import React from "react";
import { O, Flower } from "./Karakter";

const W = 1080;

// Gedung-gedung kota di balik jendela
export const Kota: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => {
  const b = [
    [0.02, 0.45, 0.12],
    [0.13, 0.3, 0.1],
    [0.24, 0.55, 0.13],
    [0.38, 0.38, 0.09],
    [0.48, 0.6, 0.12],
    [0.61, 0.25, 0.11],
    [0.73, 0.5, 0.1],
    [0.84, 0.35, 0.13],
  ];
  return (
    <g>
      {b.map(([bx, bh, bw], i) => {
        const X = x + bx * w;
        const H = bh * h;
        const Y = y + h - H;
        const Bw = bw * w;
        const cols = 3;
        const rows = Math.floor(H / 34);
        return (
          <g key={i}>
            <rect x={X} y={Y} width={Bw} height={H} fill={i % 2 ? "#a7cdef" : "#8fbbe6"} />
            {Array.from({ length: rows }).map((_, r) =>
              Array.from({ length: cols }).map((__, c) => (
                <rect key={`${r}-${c}`} x={X + 10 + c * ((Bw - 20) / cols)} y={Y + 14 + r * 34} width={(Bw - 20) / cols - 8} height={18} fill="#e4f3ff" opacity={0.9} />
              ))
            )}
          </g>
        );
      })}
    </g>
  );
};

const Awan: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} fill="#fff" opacity={0.95}>
    <ellipse cx={0} cy={0} rx={70} ry={34} />
    <ellipse cx={-50} cy={10} rx={50} ry={26} />
    <ellipse cx={55} cy={12} rx={48} ry={24} />
  </g>
);

const Lampu: React.FC<{ x: number; y: number; glow: number }> = ({ x, y, glow }) => (
  <g>
    <line x1={x} y1={0} x2={x} y2={y - 30} stroke={O} strokeWidth={4} />
    <rect x={x - 14} y={y - 42} width={28} height={18} rx={4} fill="#3a3550" />
    <circle cx={x} cy={y} r={70} fill="url(#lampGlow)" opacity={glow} />
    <circle cx={x} cy={y} r={32} fill="#fff6c7" stroke={O} strokeWidth={4} />
    <circle cx={x - 10} cy={y - 10} r={8} fill="#fff" />
  </g>
);

const Tanaman: React.FC<{ x: number; y: number; s: number; flip?: boolean; sway: number }> = ({ x, y, s, flip, sway }) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s})`}>
    {[-50, -25, 0, 25, 50].map((a, i) => (
      <path
        key={i}
        transform={`rotate(${a + sway * (i % 2 ? 1 : -1)})`}
        d="M0 0 C-40 -60 -30 -150 0 -200 C30 -150 40 -60 0 0 Z"
        fill={i % 2 ? "#3fbf9b" : "#2a9d7f"}
        stroke={O}
        strokeWidth={4}
      />
    ))}
  </g>
);

export const Defs: React.FC = () => (
  <defs>
    <radialGradient id="lampGlow">
      <stop offset="0" stopColor="#fff3a8" stopOpacity={0.9} />
      <stop offset="1" stopColor="#fff3a8" stopOpacity={0} />
    </radialGradient>
    <linearGradient id="langit" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#bfe6fb" />
      <stop offset="1" stopColor="#eaf7ff" />
    </linearGradient>
    <linearGradient id="lantai" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#e6ebf5" />
      <stop offset="1" stopColor="#c7cfe3" />
    </linearGradient>
    <linearGradient id="silver" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#f2f4f8" />
      <stop offset="1" stopColor="#b6bdca" />
    </linearGradient>
    <linearGradient id="gorden" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#ff8cbc" />
      <stop offset="0.5" stopColor="#f25c98" />
      <stop offset="1" stopColor="#ff8cbc" />
    </linearGradient>
    <linearGradient id="kaca" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffffff" stopOpacity={0.75} />
      <stop offset="1" stopColor="#dbeefc" stopOpacity={0.35} />
    </linearGradient>
    <linearGradient id="wallPink" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#ffe3f1" />
      <stop offset="1" stopColor="#fff2f8" />
    </linearGradient>
  </defs>
);

const Lantai: React.FC<{ y: number }> = ({ y }) => (
  <g>
    <rect x={0} y={y} width={W} height={1920 - y} fill="url(#lantai)" />
    {[-600, -300, 0, 300, 600, 900, 1200, 1500].map((x) => (
      <line key={x} x1={540 + (x - 540) * 0.35} y1={y} x2={x} y2={1920} stroke="#fff" strokeWidth={3} opacity={0.6} />
    ))}
    {[y + 70, y + 190, y + 360].map((yy) => (
      <line key={yy} x1={0} y1={yy} x2={W} y2={yy} stroke="#fff" strokeWidth={3} opacity={0.6} />
    ))}
  </g>
);

// ===================== KANTOR =====================
export const Kantor: React.FC<{ f: number }> = ({ f }) => {
  const sway = Math.sin(f / 22) * 2;
  return (
    <g>
      <rect width={W} height={1920} fill="#eef3fb" />
      <rect x={20} y={70} width={1040} height={1000} fill="url(#langit)" />
      <circle cx={760} cy={300} r={60} fill="#fffbe0" opacity={0.9} />
      <Awan x={300 + ((f * 0.4) % 200)} y={330} s={1} />
      <Awan x={880 - ((f * 0.3) % 150)} y={250} s={0.7} />
      <Kota x={20} y={420} w={1040} h={650} />
      {[280, 540, 800].map((x) => (
        <rect key={x} x={x - 7} y={70} width={14} height={1000} fill="#fff" stroke="#cfd8e6" strokeWidth={2} />
      ))}
      <rect x={20} y={70} width={1040} height={1000} fill="none" stroke="#fff" strokeWidth={18} />
      {/* kerai */}
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <rect key={i} x={10} y={40 + i * 24} width={1060} height={18} rx={9} fill="#fbfdff" stroke="#c8d2e2" strokeWidth={3} />
      ))}
      <Lampu x={180} y={420} glow={0.75 + Math.sin(f / 8) * 0.15} />
      <Lampu x={930} y={360} glow={0.75 + Math.cos(f / 9) * 0.15} />
      <Lantai y={1070} />
      <rect x={0} y={1060} width={W} height={16} fill="#d4dcea" />
      {/* rak buku kanan */}
      <g>
        <rect x={985} y={780} width={95} height={300} fill="#f7f9fc" stroke={O} strokeWidth={4} />
        {[800, 900].map((y) =>
          ["#e8336e", "#2a9d7f", "#3f63ad", "#f2c14e"].map((c, i) => <rect key={y + c} x={995 + i * 20} y={y} width={16} height={80} fill={c} stroke={O} strokeWidth={2} />)
        )}
      </g>
      <Tanaman x={70} y={1090} s={1.1} sway={sway} />
    </g>
  );
};

// Meja kerja + laptop + kursi (dipisah supaya bisa di depan / belakang cowok)
export const Kursi: React.FC = () => <rect x={630} y={560} width={340} height={480} rx={70} fill="#2f4b57" stroke={O} strokeWidth={6} />;

export const Meja: React.FC = () => (
  <g>
    {/* laptop */}
    <path d="M630 880 Q630 860 650 860 H950 Q970 860 970 880 V1010 H630 Z" fill="url(#silver)" stroke={O} strokeWidth={6} />
    <Flower x={800} y={935} r={22} color="#ffb3cf" />
    <path d="M600 1006 H1000 L1010 1022 H590 Z" fill="#d6dbe4" stroke={O} strokeWidth={5} strokeLinejoin="round" />
    {/* tempat pensil */}
    <rect x={520} y={930} width={56} height={84} rx={8} fill="#b7a3e8" stroke={O} strokeWidth={5} />
    <path d="M532 930 l-6 -50 M548 930 l2 -60 M562 930 l10 -44" stroke="#e8336e" strokeWidth={7} strokeLinecap="round" />
    <path d="M548 930 l2 -60" stroke="#f2c14e" strokeWidth={7} strokeLinecap="round" />
    {/* mug */}
    <rect x={1010} y={940} width={56} height={74} rx={10} fill="#2a9d7f" stroke={O} strokeWidth={5} />
    <Flower x={1038} y={978} r={13} />
    {/* daun meja */}
    <rect x={470} y={1014} width={640} height={36} rx={8} fill="#f8fafd" stroke={O} strokeWidth={6} />
    <rect x={500} y={1050} width={600} height={380} fill="#9edbd6" stroke={O} strokeWidth={6} />
    {Array.from({ length: 19 }).map((_, i) => (
      <line key={i} x1={515 + i * 30} y1={1060} x2={515 + i * 30} y2={1410} stroke="#c9f0ec" strokeWidth={8} />
    ))}
    <rect x={500} y={1050} width={600} height={10} fill="#e7c36a" />
    <rect x={500} y={1416} width={600} height={14} fill="#e7c36a" stroke={O} strokeWidth={4} />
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
    {[50, 110, 170].map((x) => (
      <path key={x} d={`M${x} 10 C${x - 10} 300 ${x - 40 + sway} 560 ${x - 30} 1110`} stroke="#d94683" strokeWidth={6} fill="none" opacity={0.7} />
    ))}
    <path d="M-10 560 Q90 600 190 560" stroke="#e7c36a" strokeWidth={14} fill="none" strokeLinecap="round" />
    <path d="M150 570 l-6 70 h20 Z" fill="#e7c36a" stroke={O} strokeWidth={3} />
  </g>
);

export const MejaRias: React.FC<{ f: number }> = ({ f }) => {
  const sway = Math.sin(f / 25) * 8;
  return (
    <g>
      <rect width={W} height={1920} fill="url(#wallPink)" />
      <rect x={140} y={60} width={800} height={1010} fill="url(#langit)" />
      <Kota x={140} y={460} w={800} h={610} />
      {/* cermin */}
      <path d="M330 1060 V330 A210 210 0 0 1 750 330 V1060 Z" fill="#e8b94e" stroke={O} strokeWidth={6} />
      <path d="M356 1060 V334 A184 184 0 0 1 724 334 V1060 Z" fill="url(#kaca)" stroke={O} strokeWidth={4} />
      <path d="M420 300 L600 180 L640 220 L440 380 Z M430 460 L690 280 L700 320 L440 520 Z" fill="#fff" opacity={0.45} />
      {Array.from({ length: 16 }).map((_, i) => {
        // bohlam di pinggir cermin
        const t = i / 15;
        let x: number, y: number;
        if (t < 0.3) {
          x = 343;
          y = 1020 - (t / 0.3) * 690;
        } else if (t > 0.7) {
          x = 737;
          y = 330 + ((t - 0.7) / 0.3) * 690;
        } else {
          const a = Math.PI - ((t - 0.3) / 0.4) * Math.PI;
          x = 540 + Math.cos(a) * 197;
          y = 330 - Math.sin(a) * 197;
        }
        const on = 0.6 + 0.4 * Math.sin(f / 5 + i);
        return (
          <g key={i}>
            <circle cx={x} cy={y} r={20} fill="#fff6b0" opacity={on * 0.5} />
            <circle cx={x} cy={y} r={9} fill="#fffdf0" stroke={O} strokeWidth={2} />
          </g>
        );
      })}
      <Gorden sway={sway} />
      <Gorden flip sway={-sway} />
      <Lantai y={1260} />
      {/* meja rias */}
      <rect x={70} y={1040} width={940} height={40} rx={10} fill="#fbf7ff" stroke={O} strokeWidth={6} />
      <rect x={100} y={1080} width={880} height={300} fill="#c9b8f2" stroke={O} strokeWidth={6} />
      {[0, 1].map((r) =>
        [0, 1, 2].map((c) => (
          <g key={`${r}${c}`}>
            <rect x={120 + c * 290} y={1100 + r * 140} width={260} height={120} rx={12} fill="#d9cdf8" stroke={O} strokeWidth={4} />
            <rect x={210 + c * 290} y={1152 + r * 140} width={80} height={14} rx={7} fill="#e7c36a" stroke={O} strokeWidth={3} />
          </g>
        ))
      )}
      {/* botol kecil & tanaman di meja */}
      <rect x={150} y={960} width={44} height={80} rx={10} fill="#ffd1e3" stroke={O} strokeWidth={4} />
      <rect x={160} y={938} width={24} height={24} rx={4} fill="#e7c36a" stroke={O} strokeWidth={3} />
      <rect x={210} y={985} width={36} height={55} rx={8} fill="#e3f4ff" stroke={O} strokeWidth={4} />
      <rect x={218} y={968} width={20} height={18} rx={4} fill="#b7a3e8" stroke={O} strokeWidth={3} />
      <rect x={870} y={980} width={70} height={60} rx={10} fill="#ffb3cf" stroke={O} strokeWidth={4} />
      <Tanaman x={905} y={985} s={0.55} sway={Math.sin(f / 22) * 3} />
    </g>
  );
};
