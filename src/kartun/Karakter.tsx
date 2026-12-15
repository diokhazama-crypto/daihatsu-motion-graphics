import React from "react";

// Semua karakter digambar pakai SVG murni (tanpa gambar/foto).
export const O = "#272042"; // warna garis luar
const SKIN = "#ffe5d6";
const SKIN_SHADE = "#f4bfa9";
const HAIR_LINE = "#2a1410";

type Pt = [number, number];

// Tangan/kaki: polyline tebal dengan garis luar + bayangan di satu sisi
const Limb: React.FC<{ pts: Pt[]; color: string; shade?: string; w: number }> = ({ pts, color, shade, w }) => {
  const d = pts.map((p, i) => `${i ? "L" : "M"}${p[0]} ${p[1]}`).join(" ");
  const d2 = pts.map((p, i) => `${i ? "L" : "M"}${p[0] + w * 0.22} ${p[1] + w * 0.1}`).join(" ");
  return (
    <>
      <path d={d} stroke={O} strokeWidth={w + 12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={color} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      {shade && <path d={d2} stroke={shade} strokeWidth={w * 0.42} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.75} />}
      <path
        d={pts.map((p, i) => `${i ? "L" : "M"}${p[0] - w * 0.25} ${p[1] - w * 0.05}`).join(" ")}
        stroke="#fff"
        strokeWidth={w * 0.12}
        fill="none"
        strokeLinecap="round"
        strokeLinejoin="round"
        opacity={0.25}
      />
    </>
  );
};

const Hand: React.FC<{ x: number; y: number; r?: number; fist?: boolean }> = ({ x, y, r = 25, fist }) => (
  <g>
    <circle cx={x} cy={y} r={r} fill={SKIN} stroke={O} strokeWidth={6} />
    <path d={`M${x + r * 0.2} ${y + r * 0.75} A${r * 0.8} ${r * 0.8} 0 0 0 ${x + r * 0.78} ${y + r * 0.1}`} stroke={SKIN_SHADE} strokeWidth={6} fill="none" strokeLinecap="round" />
    {fist && (
      <path
        d={`M${x - r * 0.6} ${y - r * 0.25} h${r * 1.15} M${x - r * 0.6} ${y + r * 0.15} h${r * 1.15} M${x - r * 0.15} ${y - r * 0.6} v${r * 0.35}`}
        stroke={O}
        strokeWidth={4}
        strokeLinecap="round"
      />
    )}
  </g>
);

export type Eyes = "open" | "closed" | "happy" | "wide";
export type Mouth = "smile" | "flat" | "frown" | "o" | "grin";

const STAR = "M0 -1 C0.1 -0.1 0.1 -0.1 1 0 C0.1 0.1 0.1 0.1 0 1 C-0.1 0.1 -0.1 0.1 -1 0 C-0.1 -0.1 -0.1 -0.1 0 -1 Z";

// Mata besar ala chibi, berlapis: putih, iris gradasi, pupil, bayangan kelopak, kilau
const Eye: React.FC<{ x: number; y: number; mode: Eyes; iris: [string, string, string]; lashes?: boolean; id: string; flip?: boolean }> = ({
  x,
  y,
  mode,
  iris,
  lashes,
  id,
  flip,
}) => {
  const s = flip ? -1 : 1;
  if (mode === "closed")
    return (
      <g>
        <path d={`M${x - 30} ${y + 2} Q${x} ${y + 20} ${x + 30} ${y + 2}`} stroke={O} strokeWidth={8} fill="none" strokeLinecap="round" />
        {lashes && <path d={`M${x + s * 28} ${y + 4} l${s * 12} -7 M${x + s * 18} ${y + 12} l${s * 6} 9`} stroke={O} strokeWidth={5} strokeLinecap="round" />}
      </g>
    );
  if (mode === "happy")
    return (
      <g>
        <path d={`M${x - 28} ${y + 10} Q${x} ${y - 18} ${x + 28} ${y + 10}`} stroke={O} strokeWidth={8} fill="none" strokeLinecap="round" />
        {lashes && <path d={`M${x + s * 27} ${y + 6} l${s * 11} -4`} stroke={O} strokeWidth={5} strokeLinecap="round" />}
      </g>
    );
  const k = mode === "wide" ? 1.08 : 1;
  const rx = 30 * k;
  const ry = 37 * k;
  return (
    <g>
      <defs>
        <linearGradient id={`${id}g`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={iris[0]} />
          <stop offset="0.55" stopColor={iris[1]} />
          <stop offset="1" stopColor={iris[2]} />
        </linearGradient>
        <clipPath id={`${id}c`}>
          <ellipse cx={x} cy={y} rx={rx} ry={ry} />
        </clipPath>
      </defs>
      <ellipse cx={x} cy={y} rx={rx} ry={ry} fill="#fff" />
      <g clipPath={`url(#${id}c)`}>
        <ellipse cx={x} cy={y + 4} rx={25 * k} ry={32 * k} fill={`url(#${id}g)`} />
        <ellipse cx={x} cy={y + 4} rx={25 * k} ry={32 * k} fill="none" stroke={iris[0]} strokeWidth={3} />
        <ellipse cx={x} cy={y + 2} rx={12 * k} ry={16 * k} fill="#150c22" />
        <ellipse cx={x} cy={y - 42} rx={30} ry={12} fill={O} opacity={0.15} />
        <ellipse cx={x} cy={y + 26} rx={17} ry={8} fill="#fff" opacity={0.35} />
      </g>
      <ellipse cx={x} cy={y} rx={rx} ry={ry} fill="none" stroke={O} strokeWidth={4} />
      <ellipse cx={x - 9} cy={y - 11} rx={9} ry={11} fill="#fff" />
      <circle cx={x + 11} cy={y + 13} r={4.5} fill="#fff" />
      <path d={STAR} transform={`translate(${x + 10} ${y - 16}) scale(5)`} fill="#fff" />
      {lashes ? (
        <path
          d={`M${x - 30} ${y - 22} Q${x} ${y - 52} ${x + 30} ${y - 22} M${x + s * 27} ${y - 26} l${s * 14} -10 M${x + s * 31} ${y - 16} l${s * 13} -4`}
          stroke={O}
          strokeWidth={8}
          fill="none"
          strokeLinecap="round"
        />
      ) : (
        <path d={`M${x - 28} ${y - 22} Q${x} ${y - 50} ${x + 28} ${y - 22}`} stroke={O} strokeWidth={7} fill="none" strokeLinecap="round" />
      )}
      <path d={`M${x - 14} ${y + ry + 4} Q${x} ${y + ry + 8} ${x + 14} ${y + ry + 4}`} stroke={O} strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.5} />
    </g>
  );
};

const MouthShape: React.FC<{ x: number; y: number; m: Mouth }> = ({ x, y, m }) => {
  switch (m) {
    case "smile":
      return (
        <g>
          <path d={`M${x - 20} ${y} Q${x} ${y + 30} ${x + 20} ${y} Z`} fill="#9e1f48" stroke={O} strokeWidth={5} strokeLinejoin="round" />
          <path d={`M${x - 10} ${y + 14} Q${x} ${y + 6} ${x + 10} ${y + 14} Q${x} ${y + 21} ${x - 10} ${y + 14}`} fill="#ff8fa3" />
        </g>
      );
    case "grin":
      return (
        <g>
          <path d={`M${x - 28} ${y - 2} Q${x} ${y + 40} ${x + 28} ${y - 2} Z`} fill="#9e1f48" stroke={O} strokeWidth={5} strokeLinejoin="round" />
          <path d={`M${x - 23} ${y + 1} h46 l-3 7 h-40 Z`} fill="#fff" />
          <path d={`M${x - 12} ${y + 20} Q${x} ${y + 11} ${x + 12} ${y + 20} Q${x} ${y + 29} ${x - 12} ${y + 20}`} fill="#ff8fa3" />
        </g>
      );
    case "o":
      return (
        <g>
          <ellipse cx={x} cy={y + 7} rx={10} ry={12} fill="#9e1f48" stroke={O} strokeWidth={5} />
          <ellipse cx={x} cy={y + 12} rx={5} ry={4} fill="#ff8fa3" />
        </g>
      );
    case "frown":
      return <path d={`M${x - 15} ${y + 10} Q${x} ${y - 2} ${x + 15} ${y + 10}`} stroke={O} strokeWidth={6} fill="none" strokeLinecap="round" />;
    default:
      return <path d={`M${x - 13} ${y + 5} Q${x} ${y + 9} ${x + 13} ${y + 5}`} stroke={O} strokeWidth={6} fill="none" strokeLinecap="round" />;
  }
};

export const Flower: React.FC<{ x: number; y: number; r: number; color?: string; rot?: number }> = ({ x, y, r, color = "#ffa8cb", rot = 0 }) => (
  <g transform={`rotate(${rot} ${x} ${y})`}>
    {[0, 72, 144, 216, 288].map((a) => {
      const px = x + Math.cos(((a - 90) * Math.PI) / 180) * r * 0.6;
      const py = y + Math.sin(((a - 90) * Math.PI) / 180) * r * 0.6;
      return (
        <g key={a}>
          <circle cx={px} cy={py} r={r * 0.5} fill={color} stroke={O} strokeWidth={Math.max(2, r * 0.1)} />
          <circle cx={px - r * 0.12} cy={py - r * 0.12} r={r * 0.2} fill="#fff" opacity={0.45} />
        </g>
      );
    })}
    <circle cx={x} cy={y} r={r * 0.3} fill="#ffcf4d" stroke={O} strokeWidth={Math.max(2, r * 0.08)} />
    <circle cx={x - r * 0.08} cy={y - r * 0.08} r={r * 0.1} fill="#fff6c2" />
  </g>
);

// Pipi merona: gradasi lembut + garis-garis kecil
const Blush: React.FC<{ x: number; y: number; a: number; id: string }> = ({ x, y, a, id }) => (
  <g opacity={a}>
    <defs>
      <radialGradient id={id}>
        <stop offset="0" stopColor="#ff6f91" stopOpacity={0.9} />
        <stop offset="1" stopColor="#ff6f91" stopOpacity={0} />
      </radialGradient>
    </defs>
    <ellipse cx={x} cy={y} rx={34} ry={20} fill={`url(#${id})`} />
    {a > 0.6 && <path d={`M${x - 14} ${y + 4} l8 -10 M${x - 2} ${y + 4} l8 -10 M${x + 10} ${y + 4} l8 -10`} stroke="#e85a7c" strokeWidth={3} strokeLinecap="round" opacity={0.8} />}
  </g>
);

const HairDefs: React.FC<{ id: string }> = ({ id }) => (
  <defs>
    <linearGradient id={id} x1="0" y1="0" x2="0.3" y2="1">
      <stop offset="0" stopColor="#7b4636" />
      <stop offset="0.45" stopColor="#5a3027" />
      <stop offset="1" stopColor="#3a1d17" />
    </linearGradient>
  </defs>
);

export type ArmPose = "down" | "fist" | "sniff" | "hold" | "chest";

// ===================== CEWEK KANTORAN (berdiri) =====================
// Koordinat lokal: lebar 400, tinggi ~990, kepala di (200, 215)
const FACE_W = "M72 200 C72 120 130 86 200 86 C270 86 328 120 328 200 C328 290 280 338 200 338 C120 338 72 290 72 200 Z";
const BANGS_W =
  "M66 214 C56 108 128 56 204 58 C284 60 344 112 334 218 C326 186 312 160 292 140 C286 158 276 168 264 172 C262 150 256 136 248 128 C226 160 190 176 140 174 C150 156 160 136 166 120 C128 142 94 174 66 214 Z";

export const Cewek: React.FC<{ arm: ArmPose; eyes: Eyes; mouth: Mouth; blush?: number }> = ({ arm, eyes, mouth, blush = 0.6 }) => {
  const sleeve = "#cf1f63";
  const sleeveShade = "#8e0f42";
  return (
    <g>
      <HairDefs id="hairW" />
      <defs>
        <linearGradient id="blazer" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#ec3d7c" />
          <stop offset="0.6" stopColor="#c81a5c" />
          <stop offset="1" stopColor="#9b0f47" />
        </linearGradient>
        <pattern id="motif" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <rect width="18" height="18" fill="#fff4e2" />
          <rect x="6" y="6" width="6" height="6" fill="#e9be6a" />
        </pattern>
        <clipPath id="faceW">
          <path d={FACE_W} />
        </clipPath>
        <linearGradient id="kaki" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#ffe9dc" />
          <stop offset="1" stopColor="#f3c4af" />
        </linearGradient>
        <filter id="blurS">
          <feGaussianBlur stdDeviation="8" />
        </filter>
      </defs>
      {/* bayangan lantai */}
      <ellipse cx={200} cy={982} rx={160} ry={22} fill="#2a2450" opacity={0.18} filter="url(#blurS)" />
      {/* rambut belakang */}
      <path d="M72 210 C58 90 140 42 200 42 C272 42 350 92 330 212 L346 520 C322 548 290 545 270 522 L130 522 C110 545 76 548 54 520 Z" fill="url(#hairW)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M80 330 C84 400 76 460 70 510 M322 330 C318 400 326 460 332 510" stroke={HAIR_LINE} strokeWidth={4} fill="none" opacity={0.5} />
      {/* kaki */}
      <Limb pts={[[160, 760], [160, 940]]} color="#ffe5d6" shade={SKIN_SHADE} w={34} />
      <Limb pts={[[240, 760], [240, 940]]} color="#ffe5d6" shade={SKIN_SHADE} w={34} />
      <path d="M126 930 h58 q14 0 14 18 v16 q0 10 -12 10 h-66 q-14 0 -14 -12 q0 -32 20 -32 Z" fill="#1d1b33" stroke={O} strokeWidth={5} />
      <path d="M216 930 h58 q20 0 20 32 q0 12 -14 12 h-66 q-12 0 -12 -10 v-16 q0 -18 14 -18 Z" fill="#1d1b33" stroke={O} strokeWidth={5} />
      <path d="M118 946 q20 -10 40 -4 M240 942 q20 -6 40 4" stroke="#6b6894" strokeWidth={5} fill="none" strokeLinecap="round" />
      <path d="M150 952 h16 M234 952 h16" stroke="#f2c14e" strokeWidth={6} strokeLinecap="round" />
      {/* rok lipit */}
      {Array.from({ length: 6 }).map((_, i) => {
        const t0 = 100 + (i * 200) / 6;
        const t1 = 100 + ((i + 1) * 200) / 6;
        const b0 = 72 + (i * 256) / 6;
        const b1 = 72 + ((i + 1) * 256) / 6;
        return <path key={i} d={`M${t0} 600 L${t1} 600 L${b1} 765 L${b0} 765 Z`} fill={i % 2 ? "#232858" : "#323a72"} />;
      })}
      <path d="M100 600 L300 600 L328 765 L72 765 Z" fill="none" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M78 748 L322 748" stroke="#4d5799" strokeWidth={4} />
      {/* leher */}
      <rect x={180} y={315} width={40} height={40} fill={SKIN_SHADE} stroke={O} strokeWidth={5} />
      {/* blazer */}
      <path d="M112 372 C118 348 156 336 200 336 C244 336 282 348 288 372 L300 604 L100 604 Z" fill="url(#blazer)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M252 346 C278 352 286 366 288 372 L300 604 L258 604 C262 520 258 420 252 346 Z" fill={sleeveShade} opacity={0.45} />
      <path d="M122 384 L112 590" stroke="#ff7aa8" strokeWidth={6} opacity={0.6} strokeLinecap="round" />
      <path d="M168 340 L200 440 L232 340 Z" fill="url(#motif)" stroke={O} strokeWidth={4} strokeLinejoin="round" />
      <path d="M168 340 L148 402 L200 452 L252 402 L232 340" fill="none" stroke={O} strokeWidth={5} strokeLinejoin="round" />
      <path d="M168 340 L148 402 L172 426 L180 380 Z" fill="#f5d48a" stroke={O} strokeWidth={4} strokeLinejoin="round" />
      <path d="M232 340 L252 402 L228 426 L220 380 Z" fill="#f5d48a" stroke={O} strokeWidth={4} strokeLinejoin="round" />
      <path d="M178 344 L194 456 M222 344 L206 456" stroke="#ff5c8d" strokeWidth={6} />
      <rect x={170} y={452} width={60} height={70} rx={9} fill="#fff" stroke={O} strokeWidth={5} />
      <rect x={180} y={462} width={40} height={26} rx={4} fill="#e8336e" />
      <circle cx={200} cy={475} r={7} fill="#fff" opacity={0.8} />
      <path d="M182 498 h36 M182 508 h24" stroke="#8a8aa8" strokeWidth={4} />
      <circle cx={200} cy={556} r={7} fill="#f2c14e" stroke={O} strokeWidth={3} />
      {/* ikat pinggang */}
      <rect x={100} y={586} width={200} height={22} fill="#1d1b33" stroke={O} strokeWidth={4} />
      <rect x={186} y={584} width={28} height={26} rx={4} fill="none" stroke="#f2c14e" strokeWidth={5} />
      {/* tangan kiri */}
      {arm === "chest" ? (
        <>
          <Limb pts={[[110, 388], [86, 486], [170, 492]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M156 474 l4 38" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
        </>
      ) : (
        <>
          <Limb pts={[[110, 388], [80, 488], [94, 582]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M76 566 l38 -4" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
          <Hand x={96} y={600} />
        </>
      )}
      {arm === "down" && (
        <>
          <Limb pts={[[290, 388], [320, 488], [306, 582]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M286 562 l38 4" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
          <Hand x={304} y={600} />
        </>
      )}
      {arm === "chest" && (
        <>
          <Limb pts={[[290, 388], [316, 482], [228, 478]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M244 460 l-4 38" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
          <Hand x={186} y={492} r={24} />
          <Hand x={212} y={478} r={24} />
        </>
      )}
      {arm === "hold" && (
        <>
          <Limb pts={[[290, 388], [350, 476], [372, 400]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M352 414 l40 4" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
          {/* botol parfum mini */}
          <g transform="translate(374 300)">
            <rect x={-16} y={-58} width={32} height={26} rx={6} fill="#5a2a4a" stroke={O} strokeWidth={4} />
            <rect x={-12} y={-34} width={24} height={10} fill="#e3b14c" stroke={O} strokeWidth={3} />
            <rect x={-34} y={-26} width={68} height={86} rx={16} fill="#ffd9d3" stroke={O} strokeWidth={5} />
            <rect x={-34} y={10} width={68} height={50} rx={14} fill="#f59aa5" />
            <rect x={-34} y={-26} width={68} height={86} rx={16} fill="none" stroke={O} strokeWidth={5} />
            <rect x={-20} y={-10} width={40} height={30} rx={3} fill="#fff6e4" stroke="#e3b14c" strokeWidth={3} />
            <rect x={-28} y={-18} width={7} height={60} rx={3} fill="#fff" opacity={0.7} />
          </g>
          <Hand x={372} y={372} r={27} />
        </>
      )}
      {arm === "fist" && (
        <>
          <Limb pts={[[290, 388], [348, 470], [352, 350]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M332 366 l40 2" stroke="#f2c14e" strokeWidth={13} strokeLinecap="round" />
          <Hand x={352} y={326} r={30} fist />
        </>
      )}
      {/* kepala */}
      <circle cx={72} cy={236} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
      <circle cx={328} cy={236} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
      <circle cx={70} cy={268} r={10} fill="#f2c14e" stroke={O} strokeWidth={3} />
      <circle cx={330} cy={268} r={10} fill="#f2c14e" stroke={O} strokeWidth={3} />
      <circle cx={67} cy={265} r={3} fill="#fff7c9" />
      <circle cx={327} cy={265} r={3} fill="#fff7c9" />
      <path d={FACE_W} fill={SKIN} />
      <g clipPath="url(#faceW)">
        <path d={BANGS_W} transform="translate(4 16)" fill={SKIN_SHADE} opacity={0.85} />
        <ellipse cx={200} cy={352} rx={110} ry={30} fill={SKIN_SHADE} opacity={0.5} />
      </g>
      <path d={FACE_W} fill="none" stroke={O} strokeWidth={6} />
      <Blush x={122} y={280} a={blush} id="blW1" />
      <Blush x={278} y={280} a={blush} id="blW2" />
      <Eye x={146} y={234} mode={eyes} iris={["#2c1a48", "#6a42a3", "#c9a5f2"]} lashes id="eW1" flip />
      <Eye x={254} y={234} mode={eyes} iris={["#2c1a48", "#6a42a3", "#c9a5f2"]} lashes id="eW2" />
      <path d="M116 176 Q146 160 174 172 M226 172 Q254 160 284 176" stroke="#4a2a24" strokeWidth={6} fill="none" strokeLinecap="round" />
      <path d="M197 266 q4 6 8 0" stroke="#d08a78" strokeWidth={4} fill="none" strokeLinecap="round" />
      <MouthShape x={200} y={292} m={mouth} />
      {/* poni & rambut samping */}
      <path d={BANGS_W} fill="url(#hairW)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M204 64 C196 110 176 150 148 170 M204 64 C222 104 238 120 248 128 M240 70 C272 92 288 116 292 140 M160 76 C120 100 92 140 76 190" stroke={HAIR_LINE} strokeWidth={3.5} fill="none" opacity={0.55} strokeLinecap="round" />
      <path d="M70 200 C56 270 64 340 82 392 L108 380 C94 320 92 262 98 218 Z" fill="url(#hairW)" stroke={O} strokeWidth={5} strokeLinejoin="round" />
      <path d="M330 200 C344 270 336 340 318 392 L292 380 C306 320 308 262 302 218 Z" fill="url(#hairW)" stroke={O} strokeWidth={5} strokeLinejoin="round" />
      {/* kilau rambut */}
      <path d="M118 112 C160 84 236 82 290 114" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.22} strokeDasharray="34 14" />
      <path d="M140 100 C176 86 214 84 248 90" stroke="#d99a7e" strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} />
      <Flower x={126} y={148} r={24} />
      {arm === "sniff" && (
        <>
          <Limb pts={[[290, 388], [322, 488], [238, 298]]} color={sleeve} shade={sleeveShade} w={46} />
          <path d="M250 320 l-24 -18" stroke="#f2c14e" strokeWidth={14} strokeLinecap="round" />
          <Hand x={222} y={284} r={27} />
        </>
      )}
    </g>
  );
};

// ===================== COWOK (duduk di meja, kelihatan setengah badan) =====================
// Koordinat lokal: kepala di (200, 235)
const FACE_M = "M76 220 C76 140 132 108 200 108 C268 108 324 140 324 220 C324 305 276 350 200 350 C124 350 76 305 76 220 Z";
const HAIR_M =
  "M70 238 C58 130 128 70 206 72 C250 60 300 70 318 52 C318 80 306 92 300 98 C334 120 344 176 330 238 C318 200 304 180 288 170 L292 204 C262 186 236 172 214 148 C196 178 156 190 120 186 L128 160 C104 178 86 204 70 238 Z";

export const Cowok: React.FC<{ eyes: Eyes; mouth: Mouth; blush?: number }> = ({ eyes, mouth, blush = 0.35 }) => (
  <g>
    <HairDefs id="hairM" />
    <defs>
      <linearGradient id="kemeja" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#5a82d6" />
        <stop offset="1" stopColor="#2c4b94" />
      </linearGradient>
      <clipPath id="faceM">
        <path d={FACE_M} />
      </clipPath>
    </defs>
    <path d="M60 640 C60 488 116 418 200 412 C284 418 340 488 340 640 Z" fill="url(#kemeja)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
    <path d="M262 432 C310 460 330 520 336 640 L290 640 C292 560 284 490 262 432 Z" fill="#1f3878" opacity={0.5} />
    <path d="M110 470 C96 520 92 580 92 640" stroke="#8fb0f0" strokeWidth={6} opacity={0.6} fill="none" strokeLinecap="round" />
    <rect x={178} y={330} width={44} height={86} fill={SKIN_SHADE} stroke={O} strokeWidth={5} />
    <path d="M160 410 L200 462 L240 410 L222 404 L200 432 L178 404 Z" fill="#fff" stroke={O} strokeWidth={5} strokeLinejoin="round" />
    <path d="M200 462 L188 520 L200 600 L212 520 Z" fill="#e8336e" stroke={O} strokeWidth={4} strokeLinejoin="round" />
    <circle cx={76} cy={250} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
    <circle cx={324} cy={250} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
    <path d={FACE_M} fill={SKIN} />
    <g clipPath="url(#faceM)">
      <path d={HAIR_M} transform="translate(4 16)" fill={SKIN_SHADE} opacity={0.85} />
    </g>
    <path d={FACE_M} fill="none" stroke={O} strokeWidth={6} />
    <Blush x={126} y={294} a={blush} id="blM1" />
    <Blush x={274} y={294} a={blush} id="blM2" />
    <Eye x={150} y={252} mode={eyes} iris={["#2e1a10", "#7a4f34", "#d2a27a"]} id="eM1" />
    <Eye x={250} y={252} mode={eyes} iris={["#2e1a10", "#7a4f34", "#d2a27a"]} id="eM2" />
    <path d="M118 194 Q150 178 178 190 M222 190 Q250 178 282 194" stroke="#4a2a24" strokeWidth={10} fill="none" strokeLinecap="round" />
    <path d="M197 284 q4 6 8 0" stroke="#d08a78" strokeWidth={4} fill="none" strokeLinecap="round" />
    <MouthShape x={200} y={310} m={mouth} />
    <path d={HAIR_M} fill="url(#hairM)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
    <path d="M206 78 C196 120 170 160 128 176 M206 78 C224 120 250 150 288 168 M250 70 C284 84 310 110 320 150" stroke={HAIR_LINE} strokeWidth={3.5} fill="none" opacity={0.55} strokeLinecap="round" />
    <path d="M130 108 C170 86 238 84 292 110" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.22} strokeDasharray="34 14" />
    <path d="M150 98 C186 86 222 84 256 90" stroke="#d99a7e" strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.7} />
  </g>
);
