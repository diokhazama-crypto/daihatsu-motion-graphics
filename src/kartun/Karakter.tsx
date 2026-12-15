import React from "react";

// Semua karakter digambar pakai SVG murni (tanpa gambar/foto).
export const O = "#2b2140"; // warna garis luar
const SKIN = "#ffe3d3";
const SKIN_SHADE = "#f6c9b6";
const HAIR = "#4a2a24";
const HAIR_HI = "#7a4a3c";

type Pt = [number, number];

// Tangan/kaki: polyline tebal dengan garis luar (gambar dua kali).
const Limb: React.FC<{ pts: Pt[]; color: string; w: number }> = ({ pts, color, w }) => {
  const d = pts.map((p, i) => `${i ? "L" : "M"}${p[0]} ${p[1]}`).join(" ");
  return (
    <>
      <path d={d} stroke={O} strokeWidth={w + 12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={color} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </>
  );
};

const Hand: React.FC<{ x: number; y: number; r?: number; fist?: boolean }> = ({ x, y, r = 25, fist }) => (
  <g>
    <circle cx={x} cy={y} r={r} fill={SKIN} stroke={O} strokeWidth={6} />
    {fist && (
      <path
        d={`M${x - r * 0.55} ${y - r * 0.2} h${r * 1.1} M${x - r * 0.55} ${y + r * 0.2} h${r * 1.1}`}
        stroke={O}
        strokeWidth={4}
        strokeLinecap="round"
      />
    )}
  </g>
);

export type Eyes = "open" | "closed" | "happy";
export type Mouth = "smile" | "flat" | "frown" | "o" | "grin";

// Mata besar ala chibi
const Eye: React.FC<{ x: number; y: number; mode: Eyes; iris: [string, string]; lashes?: boolean; id: string; flip?: boolean }> = ({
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
        <path d={`M${x - 28} ${y + 2} Q${x} ${y + 18} ${x + 28} ${y + 2}`} stroke={O} strokeWidth={7} fill="none" strokeLinecap="round" />
        {lashes && <path d={`M${x + s * 26} ${y + 3} l${s * 10} -6`} stroke={O} strokeWidth={5} strokeLinecap="round" />}
      </g>
    );
  if (mode === "happy")
    return <path d={`M${x - 26} ${y + 8} Q${x} ${y - 16} ${x + 26} ${y + 8}`} stroke={O} strokeWidth={7} fill="none" strokeLinecap="round" />;
  return (
    <g>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={iris[0]} />
          <stop offset="1" stopColor={iris[1]} />
        </linearGradient>
      </defs>
      <ellipse cx={x} cy={y} rx={27} ry={33} fill="#fff" stroke={O} strokeWidth={5} />
      <ellipse cx={x} cy={y + 3} rx={21} ry={27} fill={`url(#${id})`} />
      <ellipse cx={x} cy={y + 4} rx={11} ry={15} fill="#1d1430" />
      <circle cx={x - 8} cy={y - 9} r={8} fill="#fff" />
      <circle cx={x + 8} cy={y + 13} r={4} fill="#fff" opacity={0.9} />
      {lashes && (
        <path
          d={`M${x - 30} ${y - 18} Q${x} ${y - 42} ${x + 30} ${y - 18} M${x + s * 28} ${y - 22} l${s * 12} -8`}
          stroke={O}
          strokeWidth={7}
          fill="none"
          strokeLinecap="round"
        />
      )}
    </g>
  );
};

const MouthShape: React.FC<{ x: number; y: number; m: Mouth }> = ({ x, y, m }) => {
  switch (m) {
    case "smile":
      return (
        <g>
          <path d={`M${x - 20} ${y} Q${x} ${y + 30} ${x + 20} ${y} Z`} fill="#b3264f" stroke={O} strokeWidth={5} strokeLinejoin="round" />
          <path d={`M${x - 9} ${y + 13} Q${x} ${y + 6} ${x + 9} ${y + 13} Q${x} ${y + 20} ${x - 9} ${y + 13}`} fill="#ff8fa3" />
        </g>
      );
    case "grin":
      return (
        <g>
          <path d={`M${x - 26} ${y - 2} Q${x} ${y + 38} ${x + 26} ${y - 2} Z`} fill="#b3264f" stroke={O} strokeWidth={5} strokeLinejoin="round" />
          <path d={`M${x - 22} ${y} h44 v6 h-44 Z`} fill="#fff" />
          <path d={`M${x - 11} ${y + 18} Q${x} ${y + 10} ${x + 11} ${y + 18} Q${x} ${y + 27} ${x - 11} ${y + 18}`} fill="#ff8fa3" />
        </g>
      );
    case "o":
      return <ellipse cx={x} cy={y + 6} rx={9} ry={11} fill="#b3264f" stroke={O} strokeWidth={5} />;
    case "frown":
      return <path d={`M${x - 15} ${y + 10} Q${x} ${y - 2} ${x + 15} ${y + 10}`} stroke={O} strokeWidth={6} fill="none" strokeLinecap="round" />;
    default:
      return <path d={`M${x - 13} ${y + 5} Q${x} ${y + 9} ${x + 13} ${y + 5}`} stroke={O} strokeWidth={6} fill="none" strokeLinecap="round" />;
  }
};

const Flower: React.FC<{ x: number; y: number; r: number; color?: string }> = ({ x, y, r, color = "#ff9ec4" }) => (
  <g>
    {[0, 72, 144, 216, 288].map((a) => (
      <circle
        key={a}
        cx={x + Math.cos(((a - 90) * Math.PI) / 180) * r * 0.62}
        cy={y + Math.sin(((a - 90) * Math.PI) / 180) * r * 0.62}
        r={r * 0.5}
        fill={color}
        stroke={O}
        strokeWidth={3}
      />
    ))}
    <circle cx={x} cy={y} r={r * 0.32} fill="#ffd54f" stroke={O} strokeWidth={3} />
  </g>
);
export { Flower };

export type ArmPose = "down" | "fist" | "sniff";

// ===================== CEWEK KANTORAN (berdiri) =====================
// Koordinat lokal: lebar 400, tinggi ~990, kepala di (200, 215)
export const Cewek: React.FC<{ arm: ArmPose; eyes: Eyes; mouth: Mouth; blush?: number }> = ({ arm, eyes, mouth, blush = 0.55 }) => {
  const sleeve = "#c2185b";
  const sniffArm = (
    <>
      <Limb pts={[[290, 388], [322, 488], [238, 298]]} color={sleeve} w={46} />
      <path d="M248 318 l-22 -16" stroke="#f2c14e" strokeWidth={14} strokeLinecap="round" />
      <Hand x={222} y={284} r={26} />
    </>
  );
  return (
    <g>
      <defs>
        <linearGradient id="blazer" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#e3306f" />
          <stop offset="1" stopColor="#a8124c" />
        </linearGradient>
        <linearGradient id="rok" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2f3566" />
          <stop offset="1" stopColor="#1f2247" />
        </linearGradient>
      </defs>
      {/* bayangan lantai */}
      <ellipse cx={200} cy={985} rx={150} ry={18} fill="#000" opacity={0.12} />
      {/* rambut belakang */}
      <path d="M72 210 C58 90 140 42 200 42 C272 42 350 92 330 212 L346 520 C322 548 290 545 270 522 L130 522 C110 545 76 548 54 520 Z" fill={HAIR} stroke={O} strokeWidth={6} strokeLinejoin="round" />
      {/* kaki */}
      <Limb pts={[[160, 760], [160, 940]]} color={SKIN} w={34} />
      <Limb pts={[[240, 760], [240, 940]]} color={SKIN} w={34} />
      <path d="M126 932 h58 q14 0 14 18 v14 q0 10 -12 10 h-64 q-14 0 -14 -12 q0 -30 18 -30 Z" fill="#1d1b33" stroke={O} strokeWidth={5} />
      <path d="M216 932 h58 q18 0 18 30 q0 12 -14 12 h-64 q-12 0 -12 -10 v-14 q0 -18 14 -18 Z" fill="#1d1b33" stroke={O} strokeWidth={5} />
      <path d="M150 952 h14 M236 952 h14" stroke="#f2c14e" strokeWidth={6} strokeLinecap="round" />
      {/* rok */}
      <path d="M100 600 L300 600 L328 765 L72 765 Z" fill="url(#rok)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      {[130, 165, 200, 235, 270].map((x, i) => (
        <path key={x} d={`M${x} 612 L${x + (i - 2) * 9} 758`} stroke="#4a5294" strokeWidth={4} />
      ))}
      {/* leher */}
      <rect x={180} y={315} width={40} height={40} fill={SKIN_SHADE} stroke={O} strokeWidth={5} />
      {/* blazer */}
      <path d="M112 372 C118 348 156 336 200 336 C244 336 282 348 288 372 L300 604 L100 604 Z" fill="url(#blazer)" stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M168 340 L200 440 L232 340 Z" fill="#fff3e0" stroke={O} strokeWidth={4} strokeLinejoin="round" />
      <path d="M182 360 l8 10 M210 360 l8 10 M190 395 l8 10 M204 388 l6 8" stroke="#e0b25a" strokeWidth={3} />
      <path d="M168 340 L148 402 L200 452 M232 340 L252 402 L200 452" stroke={O} strokeWidth={5} fill="none" strokeLinejoin="round" />
      <path d="M178 344 L194 456 M222 344 L206 456" stroke="#ff5c8d" strokeWidth={6} />
      <rect x={170} y={452} width={60} height={68} rx={9} fill="#fff" stroke={O} strokeWidth={5} />
      <rect x={180} y={462} width={40} height={24} rx={4} fill="#e8336e" />
      <path d="M182 496 h36 M182 506 h24" stroke="#8a8aa8" strokeWidth={4} />
      {/* ikat pinggang */}
      <rect x={100} y={588} width={200} height={20} fill="#1d1b33" stroke={O} strokeWidth={4} />
      <rect x={186} y={586} width={28} height={24} rx={4} fill="none" stroke="#f2c14e" strokeWidth={5} />
      {/* tangan kiri (selalu turun) */}
      <Limb pts={[[110, 388], [80, 488], [94, 582]]} color={sleeve} w={46} />
      <path d="M78 568 l34 -4" stroke="#f2c14e" strokeWidth={12} strokeLinecap="round" />
      <Hand x={96} y={600} />
      {arm === "down" && (
        <>
          <Limb pts={[[290, 388], [320, 488], [306, 582]]} color={sleeve} w={46} />
          <path d="M288 564 l34 4" stroke="#f2c14e" strokeWidth={12} strokeLinecap="round" />
          <Hand x={304} y={600} />
        </>
      )}
      {arm === "fist" && (
        <>
          <Limb pts={[[290, 388], [348, 470], [352, 350]]} color={sleeve} w={46} />
          <path d="M334 366 l36 2" stroke="#f2c14e" strokeWidth={12} strokeLinecap="round" />
          <Hand x={352} y={326} r={29} fist />
        </>
      )}
      {/* kepala */}
      <circle cx={72} cy={236} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
      <circle cx={328} cy={236} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
      <circle cx={70} cy={266} r={9} fill="#f2c14e" stroke={O} strokeWidth={3} />
      <circle cx={330} cy={266} r={9} fill="#f2c14e" stroke={O} strokeWidth={3} />
      <path d="M72 200 C72 120 130 86 200 86 C270 86 328 120 328 200 C328 290 280 338 200 338 C120 338 72 290 72 200 Z" fill={SKIN} stroke={O} strokeWidth={6} />
      <ellipse cx={124} cy={276} rx={24} ry={13} fill="#ff7f9f" opacity={blush} />
      <ellipse cx={276} cy={276} rx={24} ry={13} fill="#ff7f9f" opacity={blush} />
      <Eye x={146} y={232} mode={eyes} iris={["#4b2a6b", "#a77ad6"]} lashes id="irisW1" flip />
      <Eye x={254} y={232} mode={eyes} iris={["#4b2a6b", "#a77ad6"]} lashes id="irisW2" />
      <path d="M118 186 Q146 176 172 184 M228 184 Q254 176 282 186" stroke={HAIR} strokeWidth={6} fill="none" strokeLinecap="round" />
      <path d="M197 262 q4 6 8 0" stroke="#d08a78" strokeWidth={4} fill="none" strokeLinecap="round" />
      <MouthShape x={200} y={290} m={mouth} />
      {/* poni & rambut samping */}
      <path d="M66 214 C56 108 128 56 204 58 C284 60 344 112 334 218 C322 172 300 142 268 126 C248 162 196 178 134 172 C148 152 160 132 166 118 C128 140 96 172 66 214 Z" fill={HAIR} stroke={O} strokeWidth={6} strokeLinejoin="round" />
      <path d="M70 200 C56 270 64 340 82 392 L108 380 C94 320 92 262 98 218 Z" fill={HAIR} stroke={O} strokeWidth={5} strokeLinejoin="round" />
      <path d="M330 200 C344 270 336 340 318 392 L292 380 C306 320 308 262 302 218 Z" fill={HAIR} stroke={O} strokeWidth={5} strokeLinejoin="round" />
      <path d="M150 96 C190 80 250 84 290 112" stroke={HAIR_HI} strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.8} />
      <Flower x={126} y={150} r={22} />
      {arm === "sniff" && sniffArm}
    </g>
  );
};

// ===================== COWOK (duduk di meja, kelihatan setengah badan) =====================
// Koordinat lokal: kepala di (200, 235)
export const Cowok: React.FC<{ eyes: Eyes; mouth: Mouth; blush?: number }> = ({ eyes, mouth, blush = 0.35 }) => (
  <g>
    <path d="M60 640 C60 488 116 418 200 412 C284 418 340 488 340 640 Z" fill="#3f63ad" stroke={O} strokeWidth={6} strokeLinejoin="round" />
    <rect x={178} y={330} width={44} height={86} fill={SKIN_SHADE} stroke={O} strokeWidth={5} />
    <path d="M160 410 L200 462 L240 410 L222 404 L200 432 L178 404 Z" fill="#fff" stroke={O} strokeWidth={5} strokeLinejoin="round" />
    <circle cx={76} cy={250} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
    <circle cx={324} cy={250} r={20} fill={SKIN} stroke={O} strokeWidth={5} />
    <path d="M76 220 C76 140 132 108 200 108 C268 108 324 140 324 220 C324 305 276 350 200 350 C124 350 76 305 76 220 Z" fill={SKIN} stroke={O} strokeWidth={6} />
    <ellipse cx={128} cy={290} rx={24} ry={13} fill="#ff6f91" opacity={blush} />
    <ellipse cx={272} cy={290} rx={24} ry={13} fill="#ff6f91" opacity={blush} />
    <Eye x={150} y={250} mode={eyes} iris={["#3b2418", "#9a6a4a"]} id="irisM1" />
    <Eye x={250} y={250} mode={eyes} iris={["#3b2418", "#9a6a4a"]} id="irisM2" />
    <path d="M120 202 Q150 190 176 200 M224 200 Q250 190 280 202" stroke={HAIR} strokeWidth={9} fill="none" strokeLinecap="round" />
    <path d="M197 280 q4 6 8 0" stroke="#d08a78" strokeWidth={4} fill="none" strokeLinecap="round" />
    <MouthShape x={200} y={306} m={mouth} />
    <path
      d="M70 238 C58 130 128 70 206 72 C250 60 300 70 318 52 C318 80 306 92 300 98 C334 120 344 176 330 238 C318 200 304 180 288 170 L292 204 C262 186 236 172 214 148 C196 178 156 190 120 186 L128 160 C104 178 86 204 70 238 Z"
      fill={HAIR}
      stroke={O}
      strokeWidth={6}
      strokeLinejoin="round"
    />
    <path d="M150 100 C190 86 246 88 282 108" stroke={HAIR_HI} strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.8} />
  </g>
);
