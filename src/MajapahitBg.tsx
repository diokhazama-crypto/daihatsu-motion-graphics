import React from "react";
import { random } from "remotion";

/**
 * Latar statis "Majapahit senja": SVG 1080x1920.
 * Di-bake jadi PNG (still MajapahitBG) supaya render video ringan.
 */

const Guard: React.FC<{ x: number; y: number; s: number; flip?: boolean; spearSide?: number }> = ({
  x,
  y,
  s,
  flip,
  spearSide = 52,
}) => {
  const line = "#2a1424";
  return (
    <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s})`} stroke={line} strokeWidth={3} strokeLinejoin="round">
      {/* tombak */}
      <line x1={spearSide} y1={-690} x2={spearSide} y2={0} stroke="#4d2f25" strokeWidth={7} />
      <polygon points={`${spearSide},-720 ${spearSide - 11},-668 ${spearSide + 11},-668`} fill="#f0903c" />
      <path d={`M${spearSide - 12},-664 q12,30 24,0 z`} fill="#b3262e" />
      {/* kaki */}
      <rect x={-27} y={-190} width={22} height={190} rx={8} fill="#b9814d" />
      <rect x={5} y={-190} width={22} height={190} rx={8} fill="#c58b52" />
      {/* kain */}
      <path d="M-46,-330 L46,-330 L58,-150 L-58,-150 Z" fill="#8d2d3d" />
      <path d="M-58,-150 L58,-150 L52,-120 L-52,-120 Z" fill="#3a3f7c" />
      <path d="M-30,-320 l12,22 l-12,22 l-12,-22 z M26,-290 l10,18 l-10,18 l-10,-18 z M-8,-230 l10,18 l-10,18 l-10,-18 z" fill="#e1a548" stroke="none" opacity={0.85} />
      <rect x={-50} y={-342} width={100} height={18} rx={6} fill="#d6a243" />
      {/* badan */}
      <path d="M-58,-470 Q0,-492 58,-470 L48,-340 L-48,-340 Z" fill="#cf955a" />
      <path d="M26,-470 L58,-470 L48,-340 L20,-340 Z" fill="#a8703f" stroke="none" opacity={0.55} />
      {/* lengan */}
      <path d={`M-58,-466 Q-82,-400 -66,-330`} fill="none" stroke="#cf955a" strokeWidth={22} strokeLinecap="round" />
      <path d={`M58,-466 Q${spearSide + 8},-420 ${spearSide},-370`} fill="none" stroke="#c58b52" strokeWidth={22} strokeLinecap="round" />
      {/* kepala */}
      <ellipse cx={0} cy={-530} rx={34} ry={40} fill="#d9a066" />
      <path d="M-40,-546 Q0,-600 40,-546 L38,-566 Q0,-620 -38,-566 Z" fill="#2c3a86" />
      <path d="M-38,-548 Q0,-590 38,-548 L36,-538 Q0,-566 -36,-538 Z" fill="#e1a548" stroke="none" />
      <path d="M-24,-504 Q-12,-516 0,-508 Q12,-516 24,-504 Q10,-494 0,-500 Q-10,-494 -24,-504 Z" fill="#241218" />
      <circle cx={-12} cy={-532} r={3.4} fill="#241218" stroke="none" />
      <circle cx={12} cy={-532} r={3.4} fill="#241218" stroke="none" />
      <path d="M-18,-542 l12,-3 M6,-545 l12,3" stroke="#241218" strokeWidth={3.5} fill="none" />
      <path d="M0,-526 l-4,12 h8" fill="none" strokeWidth={2.2} />
    </g>
  );
};

export const MajapahitBg: React.FC = () => {
  const bricks = Array.from({ length: 22 }, (_, i) => i);
  const leaves = Array.from({ length: 34 }, (_, i) => ({
    x: random(`lx${i}`) * 1000 + 20,
    y: random(`ly${i}`) * 560 + 230,
    rx: 90 + random(`lr${i}`) * 150,
    ry: 70 + random(`lq${i}`) * 110,
    c: ["#2b3472", "#34408a", "#27306a", "#3d4a96", "#2f3b7c"][i % 5],
  }));
  const stones = Array.from({ length: 15 }, (_, i) => i);

  return (
    <svg viewBox="0 0 1080 1920" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2a2a66" />
          <stop offset="0.28" stopColor="#5a58a6" />
          <stop offset="0.52" stopColor="#9a96d2" />
          <stop offset="0.66" stopColor="#c6bddf" />
        </linearGradient>
        <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#8a82bd" />
          <stop offset="0.4" stopColor="#5a5694" />
          <stop offset="1" stopColor="#262552" />
        </linearGradient>
        <linearGradient id="brick" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#c35a43" />
          <stop offset="0.6" stopColor="#9b4440" />
          <stop offset="1" stopColor="#6e3a5e" />
        </linearGradient>
        <linearGradient id="door" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#e9e6ff" />
          <stop offset="1" stopColor="#8f93d4" />
        </linearGradient>
        <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#4a1c1a" />
          <stop offset="1" stopColor="#7a2d23" />
        </linearGradient>
        <linearGradient id="fog" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#c9c3ec" stopOpacity="0" />
          <stop offset="0.5" stopColor="#c9c3ec" stopOpacity="0.55" />
          <stop offset="1" stopColor="#c9c3ec" stopOpacity="0" />
        </linearGradient>
        <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75">
          <stop offset="0.55" stopColor="#0c0b24" stopOpacity="0" />
          <stop offset="1" stopColor="#0c0b24" stopOpacity="0.62" />
        </radialGradient>
        <radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ffc15a" stopOpacity="0.85" />
          <stop offset="1" stopColor="#ffc15a" stopOpacity="0" />
        </radialGradient>
        <pattern id="brickpat" width="46" height="22" patternUnits="userSpaceOnUse">
          <rect width="46" height="22" fill="none" />
          <path d="M0,22 H46 M0,0 H46 M0,0 V11 M23,11 V22 M46,0 V11" stroke="#4a2236" strokeOpacity="0.45" strokeWidth="2" fill="none" />
        </pattern>
        <pattern id="carve" width="44" height="44" patternUnits="userSpaceOnUse">
          <path d="M22,4 L40,22 L22,40 L4,22 Z" fill="none" stroke="#e2a548" strokeWidth="2.6" />
          <circle cx="22" cy="22" r="4" fill="#e2a548" />
        </pattern>
        <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="22" />
        </filter>
        <filter id="soft2">
          <feGaussianBlur stdDeviation="3.2" />
        </filter>
        <filter id="soft3" x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="9" />
        </filter>
        <clipPath id="floorclip">
          <rect x="0" y="1230" width="1080" height="690" />
        </clipPath>
      </defs>

      {/* langit */}
      <rect width="1080" height="1920" fill="url(#sky)" />

      {/* pepohonan jauh */}
      <g filter="url(#soft)" opacity={0.95}>
        {leaves.map((l, i) => (
          <ellipse key={i} cx={l.x} cy={l.y} rx={l.rx} ry={l.ry} fill={l.c} />
        ))}
      </g>
      <rect x="0" y="780" width="1080" height="470" fill="url(#fog)" opacity={0.7} />

      {/* ---------- GAPURA ---------- */}
      <g id="gate" transform="translate(0 0)">
        {/* tangga */}
        <path d="M772,1236 L928,1236 L880,1010 L820,1010 Z" fill="#a9a5dc" stroke="#33295a" strokeWidth={3} />
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
          <path key={i} d={`M${820 - i * 5 * 1.1},${1010 + i * 28} H${880 + i * 5 * 1.1}`} stroke="#4a4390" strokeWidth={3} opacity={0.7} />
        ))}
        {/* pintu terang */}
        <rect x="786" y="640" width="108" height="372" fill="url(#door)" />
        <path d="M786,640 Q840,596 894,640 L894,1012 L786,1012 Z" fill="url(#door)" stroke="#33295a" strokeWidth={4} />
        {/* siluet orang kecil di balik pintu */}
        <g fill="#6a6db3" opacity={0.7}>
          <ellipse cx="822" cy="800" rx="8" ry="10" />
          <rect x="813" y="808" width="18" height="48" rx="7" />
          <ellipse cx="858" cy="790" rx="8" ry="10" />
          <rect x="849" y="798" width="18" height="52" rx="7" />
        </g>
        {/* tiang kiri-kanan */}
        <path d="M700,1012 L786,1012 L786,590 L714,590 Z" fill="url(#brick)" stroke="#33192e" strokeWidth={4} />
        <path d="M894,1012 L986,1012 L972,590 L894,590 Z" fill="url(#brick)" stroke="#33192e" strokeWidth={4} />
        <path d="M700,1012 L786,1012 L786,590 L714,590 Z M894,1012 L986,1012 L972,590 L894,590 Z" fill="url(#brickpat)" />
        {/* tingkat-tingkat atap candi */}
        {[
          { y: 540, w: 310, h: 52 },
          { y: 492, w: 270, h: 50 },
          { y: 446, w: 230, h: 48 },
          { y: 404, w: 190, h: 44 },
          { y: 366, w: 150, h: 40 },
          { y: 332, w: 110, h: 36 },
        ].map((t, i) => (
          <g key={i}>
            <rect x={840 - t.w / 2} y={t.y} width={t.w} height={t.h} fill="url(#brick)" stroke="#33192e" strokeWidth={4} />
            <rect x={840 - t.w / 2} y={t.y} width={t.w} height={t.h} fill="url(#brickpat)" />
            <rect x={840 - t.w / 2 - 8} y={t.y + t.h - 9} width={t.w + 16} height={11} fill="#8a3a38" stroke="#33192e" strokeWidth={3.5} />
            {bricks.slice(0, Math.floor(t.w / 36)).map((b) => (
              <rect key={b} x={840 - t.w / 2 - 4 + b * 36 + 6} y={t.y - 9} width={12} height={10} fill="#b3523f" stroke="#33192e" strokeWidth={2.5} />
            ))}
          </g>
        ))}
        <polygon points="840,276 818,334 862,334" fill="#a74a3c" stroke="#33192e" strokeWidth={4} />
        {/* kepala kala di atas pintu */}
        <path d="M790,626 Q840,570 890,626 Q840,604 790,626 Z" fill="#7d3340" stroke="#33192e" strokeWidth={3} />
        {/* bayangan kabut di dasar gapura */}
        <rect x="660" y="940" width="360" height="330" fill="url(#fog)" opacity={0.9} />
      </g>

      {/* penjaga */}
      <g opacity={0.82}>
        <Guard x={1004} y={1278} s={0.86} spearSide={50} />
        <Guard x={118} y={1290} s={0.9} flip spearSide={50} />
      </g>

      {/* kabut tengah */}
      <rect x="0" y="900" width="1080" height="420" fill="url(#fog)" opacity={0.55} />

      {/* ---------- LANTAI BASAH ---------- */}
      <rect x="0" y="1230" width="1080" height="690" fill="url(#floor)" />
      <g clipPath="url(#floorclip)">
        {/* pantulan gapura */}
        <g transform="translate(0 2460) scale(1 -1)" opacity={0.18} filter="url(#soft3)">
          <rect x="700" y="590" width="286" height="422" fill="#c35a43" />
          <rect x="786" y="640" width="108" height="372" fill="#e9e6ff" />
        </g>
        {/* pantulan lampu */}
        <ellipse cx="60" cy="1420" rx="90" ry="150" fill="url(#lampglow)" opacity={0.55} />
        {/* garis lantai batu */}
        {stones.map((i) => {
          const x = -1500 + i * 280;
          return <line key={i} x1={x} y1={1920} x2={840 + (x - 840) * 0.12} y2={1232} stroke="#2a2858" strokeOpacity="0.28" strokeWidth={3} />;
        })}
        {[1260, 1300, 1360, 1450, 1580, 1760].map((y, i) => (
          <line key={i} x1="0" y1={y} x2="1080" y2={y} stroke="#2a2858" strokeOpacity="0.25" strokeWidth={2 + i * 0.8} />
        ))}
        {/* kilau air */}
        <ellipse cx="520" cy="1500" rx="420" ry="60" fill="#d6cff5" opacity={0.18} filter="url(#soft3)" />
        <ellipse cx="860" cy="1330" rx="200" ry="30" fill="#f4eeff" opacity={0.28} filter="url(#soft3)" />
        <ellipse cx="260" cy="1760" rx="360" ry="70" fill="#b8b0ee" opacity={0.18} filter="url(#soft3)" />
      </g>

      {/* lampu minyak emas (kanan-kiri) */}
      <g stroke="#2a1424" strokeWidth={3} strokeLinejoin="round">
        <ellipse cx="40" cy="1262" rx="42" ry="140" fill="url(#lampglow)" stroke="none" opacity={0.45} />
        <path d="M18,1304 h44 l-8,-40 h-28 z" fill="#d49a36" />
        <rect x="32" y="1304" width="16" height="80" fill="#c98a2c" />
        <path d="M14,1384 h52 l-8,-18 h-36 z" fill="#d49a36" />
        <path d="M40,1226 q16,22 0,38 q-16,-16 0,-38 z" fill="#ffd26a" stroke="none" />
      </g>

      {/* ---------- ATAP KAYU BERUKIR (atas) ---------- */}
      <g>
        <rect x="0" y="0" width="1080" height="138" fill="url(#beam)" />
        <rect x="0" y="0" width="1080" height="138" fill="url(#carve)" opacity={0.35} />
        <path
          d={`M0,138 ${Array.from({ length: 28 }, (_, i) => `l19,26 l19,-26`).join(" ")} V0 H0 Z`}
          fill="#5a2320"
          stroke="#2a1424"
          strokeWidth={3}
        />
        <rect x="0" y="118" width="1080" height="22" fill="#d9a244" stroke="#2a1424" strokeWidth={3} />
        <rect x="0" y="148" width="1080" height="10" fill="#2a1424" opacity={0.35} />
        {/* tiang kiri berukir */}
        <rect x="-6" y="130" width="52" height="780" fill="url(#beam)" stroke="#2a1424" strokeWidth={4} />
        <rect x="-6" y="130" width="52" height="780" fill="url(#carve)" opacity={0.3} />
        <rect x="-10" y="610" width="62" height="26" fill="#d9a244" stroke="#2a1424" strokeWidth={3} />
        <path d="M46,160 q40,10 54,60 q-30,-20 -54,-30 z" fill="#d9a244" stroke="#2a1424" strokeWidth={3} />
      </g>

      {/* vignette */}
      <rect width="1080" height="1920" fill="url(#vig)" />
    </svg>
  );
};
