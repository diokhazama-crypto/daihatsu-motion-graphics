import React from "react";
import { random } from "remotion";
import { OUT } from "./Toon";

// Depan toko skincare: langit, papan nama, rak produk, trotoar, jalan.
// Koordinat dunia = koordinat layar pada shot lebar (zoom 1).

const PRODUCT_COLORS = ["#F7A8C0", "#9FD6CF", "#FFE1A8", "#C9C1F0", "#FFFFFF", "#8EC9F2", "#F4B183", "#B5E3A0"];

const Shelf: React.FC<{ x: number; y: number; w: number; seed: string }> = ({ x, y, w, seed }) => {
  const items: React.ReactNode[] = [];
  let cx = x + 10;
  let i = 0;
  while (cx < x + w - 30) {
    const r = random(`${seed}${i}`);
    const kind = Math.floor(r * 4);
    const col = PRODUCT_COLORS[Math.floor(random(`${seed}c${i}`) * PRODUCT_COLORS.length)];
    const h = kind === 0 ? 70 : kind === 1 ? 50 : kind === 2 ? 84 : 40;
    const bw = kind === 3 ? 46 : kind === 1 ? 40 : 28;
    items.push(
      <g key={i}>
        <rect x={cx} y={y - h} width={bw} height={h} rx={kind === 1 ? 12 : 8} fill={col} stroke={OUT} strokeWidth={3} />
        {kind === 0 && <rect x={cx + 7} y={y - h - 14} width={14} height={16} rx={3} fill="#6FB8AE" stroke={OUT} strokeWidth={3} />}
        {kind === 2 && <rect x={cx + 4} y={y - h - 10} width={20} height={12} rx={3} fill="#E77F9F" stroke={OUT} strokeWidth={3} />}
        <rect x={cx + 4} y={y - h * 0.6} width={bw - 8} height={h * 0.25} rx={3} fill="#fff" opacity={0.7} />
      </g>,
    );
    cx += bw + 8;
    i++;
  }
  return (
    <g>
      {items}
      <rect x={x} y={y} width={w} height={14} fill="#B97A4E" stroke={OUT} strokeWidth={3} />
    </g>
  );
};

export const Store: React.FC<{ blur: number; t: number; sunUp: number }> = ({ blur, t, sunUp }) => (
  <g style={{ filter: blur > 0.2 ? `blur(${blur}px)` : undefined }}>
    {/* langit */}
    <defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#7FB8E6" />
        <stop offset="1" stopColor="#CDE6F7" />
      </linearGradient>
      <linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#7B7B82" />
        <stop offset="1" stopColor="#5E5E66" />
      </linearGradient>
    </defs>
    <rect x={-1200} y={-600} width={3500} height={1000} fill="url(#sky)" />
    {[
      [120, 120, 1],
      [760, 70, 0.8],
      [1300, 150, 1.1],
    ].map(([x, y, s], i) => (
      <g key={i} transform={`translate(${x + ((t * 8 + i * 300) % 1600) - 400},${y}) scale(${s})`}>
        <path d="M 0,40 Q 0,10 30,12 Q 40,-10 70,0 Q 100,-6 110,20 Q 140,22 136,44 Z" fill="#fff" opacity={0.95} />
      </g>
    ))}
    {/* matahari (adegan sinar UV) */}
    <g transform={`translate(190,${260 - sunUp * 120})`} opacity={sunUp}>
      <circle r={90} fill="#FFE27A" opacity={0.5} />
      <circle r={62} fill="#FFC93B" stroke={OUT} strokeWidth={5} />
    </g>

    {/* bangunan */}
    <rect x={-400} y={200} width={1880} height={1000} fill="#F2D2B6" stroke={OUT} strokeWidth={4} />
    <rect x={-400} y={200} width={1880} height={40} fill="#D9B08F" />
    {/* papan nama */}
    <g transform="translate(60,250)">
      <rect x={0} y={0} width={960} height={170} rx={12} fill="#E9506A" stroke={OUT} strokeWidth={6} />
      <rect x={14} y={14} width={932} height={142} rx={8} fill="none" stroke="#FFD1DA" strokeWidth={4} />
      <text x={480} y={96} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={900} fontSize={74} fill="#FFE27A" stroke={OUT} strokeWidth={4} paintOrder="stroke">
        TOKO SKINCARE RINA
      </text>
      <text x={480} y={138} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={700} fontSize={28} fill="#fff">
        Sedia: Sabun Muka - Pelembap - Sunscreen - Masker
      </text>
    </g>
    {/* atap / kanopi bergaris */}
    <g transform="translate(-60,440)">
      {Array.from({ length: 14 }).map((_, i) => (
        <path key={i} d={`M ${i * 90},0 L ${i * 90 + 90},0 L ${i * 90 + 90},50 Q ${i * 90 + 45},80 ${i * 90},50 Z`} fill={i % 2 ? "#fff" : "#F27BA0"} stroke={OUT} strokeWidth={4} />
      ))}
    </g>
    {/* bagian dalam toko */}
    <rect x={40} y={500} width={1000} height={640} fill="#8A5A3C" stroke={OUT} strokeWidth={5} />
    <rect x={40} y={500} width={1000} height={640} fill="#000" opacity={0.08} />
    <Shelf x={70} y={640} w={560} seed="a" />
    <Shelf x={70} y={780} w={560} seed="b" />
    <Shelf x={70} y={920} w={560} seed="c" />
    {/* cermin + poster */}
    <g transform="translate(700,560)">
      <rect x={0} y={0} width={300} height={220} rx={16} fill="#fff" stroke={OUT} strokeWidth={5} />
      <text x={150} y={70} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={900} fontSize={42} fill="#E9506A">
        PROMO
      </text>
      <text x={150} y={120} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={30} fill="#3B2330">
        Masker wajah
      </text>
      <rect x={70} y={146} width={160} height={46} rx={23} fill="#FFC531" stroke={OUT} strokeWidth={4} />
      <text x={150} y={179} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={900} fontSize={26} fill="#3B2330">
        BELI 2
      </text>
    </g>
    <g transform="translate(720,820)">
      <ellipse cx={130} cy={110} rx={120} ry={150} fill="#DDEFF4" stroke={OUT} strokeWidth={5} />
      <path d="M 70,40 L 120,-10 M 60,90 L 150,0" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.8} transform="translate(0,30)" />
    </g>
    {/* meja kasir */}
    <rect x={60} y={980} width={600} height={160} rx={8} fill="#F7E6D6" stroke={OUT} strokeWidth={5} />
    <rect x={60} y={980} width={600} height={30} fill="#E9B2C0" stroke={OUT} strokeWidth={5} />
    <text x={360} y={1090} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={900} fontSize={40} fill="#E9506A" opacity={0.85}>
      KONSULTASI GRATIS
    </text>
    {/* tiang */}
    <rect x={10} y={480} width={44} height={680} fill="#F2D2B6" stroke={OUT} strokeWidth={5} />
    <rect x={1026} y={480} width={44} height={680} fill="#F2D2B6" stroke={OUT} strokeWidth={5} />
    {/* trotoar */}
    <rect x={-400} y={1140} width={1880} height={210} fill="#E7D7BE" stroke={OUT} strokeWidth={4} />
    {Array.from({ length: 24 }).map((_, i) => (
      <line key={i} x1={-400 + i * 90} y1={1140} x2={-430 + i * 90} y2={1350} stroke="#CDB99B" strokeWidth={3} />
    ))}
    <rect x={-400} y={1340} width={1880} height={30} fill="#BFB2A0" stroke={OUT} strokeWidth={4} />
    {/* jalan */}
    <rect x={-400} y={1370} width={1880} height={900} fill="url(#road)" />
    {Array.from({ length: 10 }).map((_, i) => (
      <rect key={i} x={-380 + i * 220} y={1640} width={130} height={16} rx={6} fill="#EDEDED" />
    ))}
  </g>
);

// ------------------------------------------------------------------ kamar tidur dengan meja rias
export const Bedroom: React.FC<{ blur: number; t: number; sunUp: number }> = ({ blur, t, sunUp }) => (
  <g style={{ filter: blur > 0.2 ? `blur(${blur}px)` : undefined }}>
    <defs>
      <linearGradient id="bwall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#FBE3EA" />
        <stop offset="1" stopColor="#F6CFDB" />
      </linearGradient>
      <linearGradient id="bfloor" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#D9A877" />
        <stop offset="1" stopColor="#B98556" />
      </linearGradient>
      <clipPath id="winClip">
        <rect x={70} y={250} width={300} height={400} rx={10} />
      </clipPath>
      <linearGradient id="winSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#7FB8E6" />
        <stop offset="1" stopColor="#D5ECF9" />
      </linearGradient>
    </defs>
    {/* dinding + lis */}
    <rect x={-400} y={-600} width={1880} height={1790} fill="url(#bwall)" />
    <rect x={-400} y={1090} width={1880} height={60} fill="#fff" stroke={OUT} strokeWidth={4} />
    {Array.from({ length: 22 }).map((_, i) => (
      <circle key={i} cx={-380 + i * 88} cy={600 + (i % 2) * 8} r={4} fill="#F3B6C6" opacity={0.7} />
    ))}
    {/* lampu hias */}
    <path d="M -400,180 Q 100,260 540,190 Q 960,130 1480,230" stroke={OUT} strokeWidth={4} fill="none" />
    {Array.from({ length: 16 }).map((_, i) => {
      const x = -360 + i * 118;
      const y = 180 + 60 * Math.sin(i * 0.55) + (i % 2) * 6 + 30;
      return (
        <g key={i}>
          <circle cx={x} cy={y + 12} r={11} fill={["#FFE27A", "#FFC0D0", "#BFE6FF"][i % 3]} stroke={OUT} strokeWidth={3} opacity={0.75 + 0.25 * Math.sin(t * 3 + i)} />
        </g>
      );
    })}
    {/* jendela + matahari */}
    <g>
      <rect x={52} y={232} width={336} height={436} rx={14} fill="#fff" stroke={OUT} strokeWidth={6} />
      <rect x={70} y={250} width={300} height={400} rx={10} fill="url(#winSky)" />
      <g clipPath="url(#winClip)">
        <g transform={`translate(0,${(1 - sunUp) * 80})`} opacity={sunUp}>
          <circle cx={210} cy={360} r={80} fill="#FFE27A" opacity={0.55} />
          <circle cx={210} cy={360} r={52} fill="#FFC93B" stroke={OUT} strokeWidth={5} />
        </g>
        <g transform={`translate(${((t * 10) % 500) - 200},420)`}>
          <path d="M 0,40 Q 0,10 30,12 Q 40,-10 70,0 Q 100,-6 110,20 Q 140,22 136,44 Z" fill="#fff" />
        </g>
      </g>
      <path d="M 220,250 L 220,650 M 70,450 L 370,450" stroke="#fff" strokeWidth={10} />
      <path d="M 70,450 L 370,450 M 220,250 L 220,650" stroke={OUT} strokeWidth={3} opacity={0.5} />
      {/* tirai */}
      <path d="M 30,225 Q 50,450 20,690 L 120,690 Q 100,450 120,225 Z" fill="#F8B8CB" stroke={OUT} strokeWidth={5} opacity={0.95} />
      <path d="M 410,225 Q 390,450 420,690 L 320,690 Q 340,450 320,225 Z" fill="#F8B8CB" stroke={OUT} strokeWidth={5} opacity={0.95} />
    </g>
    {/* poster + rak gantung */}
    <g transform="translate(450,270)">
      <rect x={0} y={0} width={120} height={160} rx={6} fill="#fff" stroke={OUT} strokeWidth={5} />
      <circle cx={60} cy={62} r={30} fill="#FFD3DF" stroke={OUT} strokeWidth={4} />
      <path d="M 40,120 Q 60,98 80,120" stroke={OUT} strokeWidth={5} fill="none" />
      <rect x={20} y={134} width={80} height={10} rx={5} fill="#F2B233" />
    </g>
    {/* meja rias */}
    <g>
      {/* cermin lengkung */}
      <path d="M 590,760 L 590,520 Q 590,380 720,380 Q 850,380 850,520 L 850,760 Z" fill="#E7F4F8" stroke={OUT} strokeWidth={8} />
      <path d="M 590,760 L 590,520 Q 590,380 720,380 Q 850,380 850,520 L 850,760 Z" fill="none" stroke="#F3B6C6" strokeWidth={14} opacity={0.7} />
      <path d="M 622,560 L 700,430 M 622,650 L 760,430" stroke="#fff" strokeWidth={16} strokeLinecap="round" opacity={0.75} />
      {/* lampu cermin */}
      {Array.from({ length: 7 }).map((_, i) => (
        <circle key={i} cx={576} cy={440 + i * 52} r={10} fill="#FFF3B0" stroke={OUT} strokeWidth={3} />
      ))}
      {Array.from({ length: 7 }).map((_, i) => (
        <circle key={i} cx={864} cy={440 + i * 52} r={10} fill="#FFF3B0" stroke={OUT} strokeWidth={3} />
      ))}
      {/* meja */}
      <rect x={540} y={800} width={520} height={34} rx={8} fill="#FFFFFF" stroke={OUT} strokeWidth={6} />
      <rect x={560} y={834} width={480} height={316} fill="#F7E8EC" stroke={OUT} strokeWidth={6} />
      <rect x={580} y={850} width={210} height={120} rx={8} fill="#fff" stroke={OUT} strokeWidth={5} />
      <rect x={810} y={850} width={210} height={120} rx={8} fill="#fff" stroke={OUT} strokeWidth={5} />
      <circle cx={685} cy={910} r={9} fill="#F2B233" stroke={OUT} strokeWidth={3} />
      <circle cx={915} cy={910} r={9} fill="#F2B233" stroke={OUT} strokeWidth={3} />
      <rect x={580} y={990} width={440} height={140} rx={8} fill="#fff" stroke={OUT} strokeWidth={5} opacity={0} />
      {/* produk di atas meja */}
      <g>
        <rect x={880} y={720} width={32} height={80} rx={8} fill="#9FD6CF" stroke={OUT} strokeWidth={4} />
        <rect x={888} y={700} width={16} height={22} rx={3} fill="#6FB8AE" stroke={OUT} strokeWidth={4} />
        <rect x={930} y={744} width={54} height={56} rx={14} fill="#F7A8C0" stroke={OUT} strokeWidth={4} />
        <rect x={938} y={730} width={38} height={18} rx={5} fill="#E77F9F" stroke={OUT} strokeWidth={4} />
        <rect x={1000} y={730} width={34} height={70} rx={10} fill="#FFE1A8" stroke={OUT} strokeWidth={4} />
        <rect x={1006} y={714} width={22} height={18} rx={4} fill="#F2A33A" stroke={OUT} strokeWidth={4} />
        <rect x={560} y={756} width={46} height={44} rx={8} fill="#C9C1F0" stroke={OUT} strokeWidth={4} />
        <path d="M 868,800 L 868,770 M 876,800 L 876,760" stroke={OUT} strokeWidth={5} strokeLinecap="round" />
      </g>
      {/* bangku */}
      <g>
        <rect x={680} y={1040} width={200} height={50} rx={22} fill="#F27BA0" stroke={OUT} strokeWidth={6} />
        <rect x={700} y={1090} width={14} height={70} fill="#B97A4E" stroke={OUT} strokeWidth={4} />
        <rect x={846} y={1090} width={14} height={70} fill="#B97A4E" stroke={OUT} strokeWidth={4} />
      </g>
    </g>
    {/* tanaman pojok kanan */}
    <g transform="translate(1180,1130)">
      <path d="M -50,0 L -40,-90 L 40,-90 L 50,0 Z" fill="#E9B08A" stroke={OUT} strokeWidth={5} strokeLinejoin="round" />
      {[-50, -20, 10, 40].map((a, i) => (
        <ellipse key={i} cx={0} cy={-190} rx={26} ry={96} fill={i % 2 ? "#6DBF8F" : "#4FA874"} stroke={OUT} strokeWidth={4} transform={`rotate(${a} 0 -96)`} />
      ))}
    </g>
    {/* lantai kayu + karpet */}
    <rect x={-400} y={1150} width={1880} height={1000} fill="url(#bfloor)" stroke={OUT} strokeWidth={4} />
    {Array.from({ length: 12 }).map((_, i) => (
      <line key={i} x1={-400} x2={1480} y1={1150 + i * 85} y2={1150 + i * 85} stroke="#A9764B" strokeWidth={3} opacity={0.6} />
    ))}
    {Array.from({ length: 22 }).map((_, i) => (
      <line key={i} x1={-380 + i * 90 + ((i * 37) % 60)} x2={-380 + i * 90 + ((i * 37) % 60)} y1={1150 + (i % 3) * 85} y2={1150 + ((i % 3) + 1) * 85} stroke="#A9764B" strokeWidth={3} opacity={0.5} />
    ))}
    <ellipse cx={540} cy={1330} rx={620} ry={120} fill="#F8C8D6" stroke={OUT} strokeWidth={5} />
    <ellipse cx={540} cy={1330} rx={540} ry={92} fill="none" stroke="#fff" strokeWidth={6} strokeDasharray="14 14" opacity={0.8} />
  </g>
);
