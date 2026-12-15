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
