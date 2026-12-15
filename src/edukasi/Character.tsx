import React from "react";
import { random } from "remotion";

// Tokoh "Kak Nisa": perempuan berhijab, digambar penuh dengan SVG.
// Titik (0,0) = pangkal leher. Ukuran wajah kira-kira 210 x 260 unit.

export type HandMode = "point" | "open" | "hold" | "hidden";
export type Arm = { x: number; y: number; mode: HandMode; wag?: number; item?: React.ReactNode };
export type Expr = {
  brow: number; // -1 turun/serius .. 1 naik/kaget
  worry: number; // 0..1 alis bagian dalam naik (bingung/sedih)
  eye: number; // 1 normal, 1.25 melotot, 0.7 menyipit
  smile: number; // -1 cemberut .. 1 senyum lebar
  o: number; // 0..1 mulut "O" kaget
  lookX: number; // -1..1
  lookY: number; // -1..1
  tilt: number; // derajat
};
export type Skin = {
  dull: number; // 0..1 kusam
  glow: number; // 0..1 cerah berkilau sehat
  spots: number; // 0..1 noda pigmentasi
  oily: number; // 0..1 kilap minyak T-zone
  dry: number; // 0..1 garis kering/bersisik
  mask: number; // 0..1 sheet mask
  wet: number; // 0..1 percikan air
};

export const NEUTRAL: Expr = { brow: 0, worry: 0, eye: 1, smile: 0.35, o: 0, lookX: 0, lookY: 0, tilt: 0 };
export const CLEAN: Skin = { dull: 0, glow: 0, spots: 0, oily: 0, dry: 0, mask: 0, wet: 0 };

const SKIN = "#F1C3A0";
const SKIN_SH = "#DFA27F";
const HIJAB = "#E59AAE";
const HIJAB_SH = "#C97790";
const HIJAB_DK = "#B4637C";
const CARDI = "#FFF3E2";
const CARDI_SH = "#E7D3B9";
const INNER = "#7FB7B0";
const LINE = "#3A2218";

const FACE =
  "M 0,-48 C 52,-48 98,-95 104,-160 C 110,-230 92,-300 0,-310 C -92,-300 -110,-230 -104,-160 C -98,-95 -52,-48 0,-48 Z";
const OPENING =
  "M 0,-280 C 70,-280 99,-228 99,-170 C 99,-104 62,-56 0,-52 C -62,-56 -99,-104 -99,-170 C -99,-228 -70,-280 0,-280 Z";
const HEAD =
  "M 0,-398 C 122,-398 184,-312 182,-200 C 180,-112 156,-40 124,8 L -124,8 C -156,-40 -180,-112 -182,-200 C -184,-312 -122,-398 0,-398 Z";

// Kedipan: jadwal acak tetap (deterministik)
const BLINKS: number[] = (() => {
  const out: number[] = [];
  let f = 40;
  for (let i = 0; i < 80; i++) {
    out.push(f);
    f += 70 + Math.floor(random(`blink${i}`) * 60);
    if (random(`dbl${i}`) > 0.8) out.push(f - 62);
  }
  return out;
})();
const blinkAt = (frame: number) => {
  for (const b of BLINKS) {
    const d = frame - b;
    if (d >= 0 && d < 6) return [1, 0.45, 0.05, 0.05, 0.45, 1][d];
  }
  return 1;
};

const Eye: React.FC<{ side: 1 | -1; open: number; e: Expr; happyClosed: boolean; id: string }> = ({ side, open, e, happyClosed, id }) => {
  const rx = 25;
  const ry = Math.max(0.5, 17 * open);
  const ix = e.lookX * 9;
  const iy = e.lookY * 6 + (1 - Math.min(1, open)) * 4;
  if (happyClosed || open < 0.12) {
    const up = happyClosed ? -1 : 1;
    return (
      <g transform={`translate(${side * 45},-180)`}>
        <path d={`M -24,2 Q 0,${up * 12 + 2} 24,2`} fill="none" stroke={LINE} strokeWidth={5} strokeLinecap="round" />
      </g>
    );
  }
  return (
    <g transform={`translate(${side * 45},-180)`}>
      <clipPath id={id}>
        <ellipse cx={0} cy={0} rx={rx} ry={ry} />
      </clipPath>
      <ellipse cx={0} cy={0} rx={rx} ry={ry} fill="#FFFDFB" />
      <g clipPath={`url(#${id})`}>
        <circle cx={ix} cy={iy} r={14} fill="#5A3523" />
        <circle cx={ix} cy={iy} r={9.5} fill="#2B160D" />
        <circle cx={ix - 4.5} cy={iy - 5} r={4.2} fill="#fff" />
        <circle cx={ix + 5} cy={iy + 4} r={1.8} fill="#fff" opacity={0.8} />
        <ellipse cx={0} cy={-ry} rx={rx} ry={6} fill="#C98C70" opacity={0.25} />
      </g>
      {/* kelopak & bulu mata */}
      <path
        d={`M ${-rx - 3},2 Q 0,${-ry * 2 - 3} ${rx + 3},0`}
        fill="none"
        stroke={LINE}
        strokeWidth={5.5}
        strokeLinecap="round"
        transform={`scale(${side},1)`}
      />
      <path d={`M ${-rx + 2},${-ry - 9} Q 0,${-ry - 17} ${rx - 2},${-ry - 8}`} fill="none" stroke="#C48A6E" strokeWidth={2.5} opacity={0.7} />
      <path d={`M ${side * (rx + 1)},-1 l ${side * 9},-7`} stroke={LINE} strokeWidth={4} strokeLinecap="round" />
      <path d={`M ${-rx + 4},${ry * 0.9 + 1} Q 0,${ry * 1.15 + 3} ${rx - 4},${ry * 0.9 + 1}`} fill="none" stroke="#B57A60" strokeWidth={2} opacity={0.5} />
    </g>
  );
};

const Brow: React.FC<{ side: 1 | -1; e: Expr }> = ({ side, e }) => {
  const lift = -e.brow * 12 - e.worry * 4;
  const innerLift = e.worry * 10 - Math.min(0, e.brow) * -6;
  return (
    <g transform={`translate(${side * 46},${-222 + lift}) scale(${side},1)`}>
      <path
        d={`M -26,${4 - innerLift} Q -4,${-8 - innerLift * 0.5} 26,2 Q 0,${-2 - innerLift * 0.4} -26,${9 - innerLift} Z`}
        fill="#4A2C1E"
        transform={`scale(-1,1)`}
      />
    </g>
  );
};

const Mouth: React.FC<{ open: number; e: Expr }> = ({ open, e }) => {
  const s = e.smile * 9;
  const w = (46 + e.smile * 8) * (1 - 0.38 * e.o);
  const h = open * 24 + e.o * 22;
  if (h < 3) {
    return (
      <g transform="translate(0,-96)">
        <path d={`M ${-w / 2},${-s * 0.3} Q ${-w / 4},${-9 - s * 0.2} 0,${-5 + s * 0.2} Q ${w / 4},${-9 - s * 0.2} ${w / 2},${-s * 0.3} Q 0,${s + 1} ${-w / 2},${-s * 0.3} Z`} fill="#D06A74" />
        <path d={`M ${-w / 2},${-s * 0.3} Q 0,${s + 2} ${w / 2},${-s * 0.3} Q 0,${s + 14} ${-w / 2},${-s * 0.3} Z`} fill="#E58A90" />
        <path d={`M ${-w / 2},${-s * 0.3} Q 0,${s + 2} ${w / 2},${-s * 0.3}`} fill="none" stroke="#8E3440" strokeWidth={3.5} strokeLinecap="round" />
        <ellipse cx={4} cy={s * 0.5 + 7} rx={8} ry={2.5} fill="#fff" opacity={0.45} />
        {e.smile > 0.3 && (
          <>
            <path d={`M ${-w / 2 - 2},${-s * 0.3 - 3} q -4,3 -2,7`} stroke="#C27C66" strokeWidth={2.5} fill="none" strokeLinecap="round" />
            <path d={`M ${w / 2 + 2},${-s * 0.3 - 3} q 4,3 2,7`} stroke="#C27C66" strokeWidth={2.5} fill="none" strokeLinecap="round" />
          </>
        )}
      </g>
    );
  }
  const top = -2 - s * 0.35;
  const bot = h + s * 0.5;
  const outer = `M ${-w / 2},${-s * 0.3} C ${-w / 4},${top - 3} ${w / 4},${top - 3} ${w / 2},${-s * 0.3} C ${w / 2.6},${bot} ${-w / 2.6},${bot} ${-w / 2},${-s * 0.3} Z`;
  return (
    <g transform="translate(0,-96)">
      <clipPath id="mouthclip">
        <path d={outer} />
      </clipPath>
      <path d={outer} fill="#6E1E2A" />
      <g clipPath="url(#mouthclip)">
        <rect x={-w / 2} y={top - 6} width={w} height={Math.min(10, h * 0.45) + 4} rx={3} fill="#FFFDF8" />
        <ellipse cx={0} cy={bot + 2} rx={w * 0.3} ry={h * 0.35} fill="#E06A78" />
      </g>
      <path d={outer} fill="none" stroke="#9A3D45" strokeWidth={3.5} strokeLinejoin="round" />
    </g>
  );
};

// ---- lengan (IK dua ruas)
const L1 = 205;
const L2 = 195;
const ArmView: React.FC<{ side: 1 | -1; arm: Arm; frame: number }> = ({ side, arm, frame }) => {
  if (arm.mode === "hidden" && arm.y > 900) return null;
  const sx = side * 238;
  const sy = 150;
  let dx = arm.x - sx;
  let dy = arm.y - sy;
  let d = Math.hypot(dx, dy);
  const maxD = L1 + L2 - 2;
  if (d > maxD) {
    dx *= maxD / d;
    dy *= maxD / d;
    d = maxD;
  }
  const a = Math.atan2(dy, dx);
  const cosB = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d);
  const b = Math.acos(Math.max(-1, Math.min(1, cosB)));
  const ang = a + side * b; // siku menekuk ke luar/bawah
  const ex = sx + Math.cos(ang) * L1;
  const ey = sy + Math.sin(ang) * L1;
  const wx = sx + dx;
  const wy = sy + dy;
  const fore = (Math.atan2(wy - ey, wx - ex) * 180) / Math.PI + 90; // tangan "ke atas" = searah lengan bawah
  const wag = (arm.wag ?? 0) * Math.sin(frame * 0.55) * 14;
  const path = `M ${sx},${sy} L ${ex},${ey} L ${wx},${wy}`;
  return (
    <g>
      <path d={path} stroke={CARDI_SH} strokeWidth={74} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <path d={path} stroke={CARDI} strokeWidth={64} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <g transform={`translate(${wx},${wy}) rotate(${fore + wag})`}>
        <rect x={-36} y={-6} width={72} height={22} rx={10} fill={CARDI_SH} />
        <Hand mode={arm.mode} side={side} />
      </g>
      {arm.item && <g transform={`translate(${wx},${wy - 40})`}>{arm.item}</g>}
    </g>
  );
};

const Hand: React.FC<{ mode: HandMode; side: 1 | -1 }> = ({ mode, side }) => {
  const st = { fill: SKIN, stroke: SKIN_SH, strokeWidth: 3 };
  return (
    <g transform={`translate(0,-34) scale(${-side},1)`}>
      {mode === "point" && (
        <>
          <rect x={-20} y={-74} width={19} height={62} rx={9.5} {...st} />
          <rect x={-26} y={-28} width={56} height={52} rx={22} {...st} />
          <path d="M 0,-22 q 12,-6 24,0 M 2,-8 q 12,-6 24,0" stroke={SKIN_SH} strokeWidth={3} fill="none" />
          <ellipse cx={-28} cy={2} rx={11} ry={20} transform="rotate(-25 -28 2)" {...st} />
        </>
      )}
      {mode === "open" && (
        <>
          {[-21, -7, 7, 21].map((x, i) => (
            <rect key={i} x={x - 7} y={-70 + Math.abs(x) * 0.5} width={14} height={50} rx={7} transform={`rotate(${x * 0.5} ${x} -20)`} {...st} />
          ))}
          <rect x={-28} y={-30} width={56} height={54} rx={22} {...st} />
          <ellipse cx={-31} cy={-2} rx={11} ry={22} transform="rotate(-35 -31 -2)" {...st} />
        </>
      )}
      {(mode === "hold" || mode === "hidden") && (
        <>
          <rect x={-28} y={-30} width={56} height={54} rx={22} {...st} />
          <path d="M -24,-26 q 12,-10 24,0 q 12,-10 24,0" stroke={SKIN_SH} strokeWidth={3} fill="none" />
          <ellipse cx={-26} cy={-8} rx={11} ry={19} transform="rotate(20 -26 -8)" {...st} />
        </>
      )}
    </g>
  );
};

export const Character: React.FC<{
  x: number;
  y: number;
  scale: number;
  frame: number;
  mouth: number;
  expr: Expr;
  skin: Skin;
  rArm: Arm;
  lArm: Arm;
}> = ({ x, y, scale, frame, mouth, expr, skin, rArm, lArm }) => {
  const breath = Math.sin(frame * 0.09) * 0.006;
  const sway = Math.sin(frame * 0.043) * 1.6 + expr.tilt;
  const talkBob = mouth * 2.5;
  const open = blinkAt(frame) * expr.eye;
  const happyClosed = expr.smile > 0.85 && expr.eye < 0.8;
  const faceTone = skin.dull;
  return (
    <g transform={`translate(${x},${y}) scale(${scale})`}>
      <defs>
        <radialGradient id="cheek" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#F2788A" stopOpacity={0.55 * (1 - faceTone * 0.7)} />
          <stop offset="1" stopColor="#F2788A" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="faceShade" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.12} />
          <stop offset="0.6" stopColor="#FFFFFF" stopOpacity={0} />
          <stop offset="1" stopColor="#B8775A" stopOpacity={0.22} />
        </linearGradient>
        <radialGradient id="glowSpot" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.9} />
          <stop offset="1" stopColor="#FFFFFF" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="drape" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={HIJAB} />
          <stop offset="1" stopColor={HIJAB_SH} />
        </linearGradient>
        <clipPath id="faceClip">
          <path d={OPENING} />
        </clipPath>
      </defs>

      {/* bayangan lembut di belakang tokoh (kesan 2.5D) */}
      <ellipse cx={30} cy={60} rx={360} ry={420} fill="#000" opacity={0.08} filter="url(#softBlur)" />

      <g transform={`scale(1,${1 + breath}) `}>
        {/* badan: kardigan + kaos dalam */}
        <path d="M -350,210 C -345,120 -260,82 -140,62 L 140,62 C 260,82 345,120 350,210 L 370,760 L -370,760 Z" fill={CARDI} stroke={CARDI_SH} strokeWidth={4} />
        <path d="M -120,60 L 120,60 L 90,760 L -90,760 Z" fill={INNER} />
        <path d="M -120,60 L -60,760 M 120,60 L 60,760" stroke={CARDI_SH} strokeWidth={6} />

        <g transform={`rotate(${sway} 0 -40) translate(0,${-talkBob})`}>
          {/* hijab: bagian belakang + juntaian */}
          <path
            d={`${HEAD} M -124,4 C -150,60 -250,150 -268,330 Q 0,430 268,330 C 250,150 150,60 124,4 Z`}
            fill="url(#drape)"
          />
          <path d="M -60,60 Q -110,200 -150,360 M 70,70 Q 120,200 150,362 M 0,40 Q 6,200 0,400" stroke={HIJAB_SH} strokeWidth={6} fill="none" opacity={0.55} strokeLinecap="round" />

          {/* wajah */}
          <path d={FACE} fill={SKIN} />
          <g clipPath="url(#faceClip)">
            <path d={FACE} fill="url(#faceShade)" />
            <ellipse cx={-64} cy={-128} rx={34} ry={22} fill="url(#cheek)" />
            <ellipse cx={64} cy={-128} rx={34} ry={22} fill="url(#cheek)" />
            {/* kusam: lapisan abu-abu kekuningan */}
            <path d={FACE} fill="#8E8170" opacity={skin.dull * 0.26} />
            <path d={FACE} fill="#C9B79A" opacity={skin.dull * 0.14} />
            {/* kering: garis-garis halus bersisik */}
            <g opacity={skin.dry} stroke="#C99A80" strokeWidth={2.2} fill="none" strokeLinecap="round">
              <path d="M -80,-150 l 14,-4 l 6,7 M -70,-120 l 12,3 M 62,-154 l 12,5 l 6,-6 M 72,-118 l -12,4 M -20,-262 l 14,2 M 10,-250 l 12,-3 M -48,-80 l 10,4" />
            </g>
            {/* noda pigmentasi */}
            <g fill="#A8694A" opacity={skin.spots * 0.75}>
              <circle cx={-72} cy={-148} r={6} />
              <circle cx={-56} cy={-136} r={4} />
              <circle cx={-84} cy={-126} r={3.5} />
              <circle cx={68} cy={-150} r={5} />
              <circle cx={80} cy={-132} r={3.5} />
              <circle cx={30} cy={-246} r={4} />
              <circle cx={-30} cy={-254} r={3} />
            </g>
            {/* kilap minyak di T-zone */}
            <g opacity={skin.oily}>
              <ellipse cx={0} cy={-256} rx={46} ry={11} fill="url(#glowSpot)" />
              <ellipse cx={2} cy={-150} rx={8} ry={20} fill="url(#glowSpot)" />
              <ellipse cx={-6} cy={-70} rx={16} ry={7} fill="url(#glowSpot)" />
            </g>
            {/* glowing sehat */}
            <g opacity={skin.glow}>
              <ellipse cx={-62} cy={-150} rx={22} ry={12} fill="url(#glowSpot)" />
              <ellipse cx={62} cy={-150} rx={22} ry={12} fill="url(#glowSpot)" />
              <ellipse cx={0} cy={-250} rx={30} ry={9} fill="url(#glowSpot)" />
              <ellipse cx={3} cy={-140} rx={5} ry={12} fill="url(#glowSpot)" />
            </g>
            {/* sheet mask */}
            <g opacity={skin.mask}>
              <path
                d={`${FACE} M -70,-196 a 31,22 0 1,0 50,0 a 31,22 0 1,0 -50,0 Z M 20,-196 a 31,22 0 1,0 50,0 a 31,22 0 1,0 -50,0 Z M -32,-96 a 32,20 0 1,0 64,0 a 32,20 0 1,0 -64,0 Z`}
                fill="#F4FBFF"
                fillRule="evenodd"
              />
              <path d="M -90,-230 Q -60,-220 -40,-232 M 50,-140 q 20,8 40,0 M -80,-110 q 14,10 28,4" stroke="#CFE3F0" strokeWidth={3} fill="none" />
              <path d={FACE} fill="#BFE6FF" opacity={0.18} />
            </g>
          </g>

          {/* bingkai hijab di sekeliling wajah */}
          <path d={`${HEAD} ${OPENING}`} fill={HIJAB} fillRule="evenodd" />
          <path d={OPENING} fill="none" stroke={HIJAB_DK} strokeWidth={9} opacity={0.35} />
          <path d="M -86,-252 C -50,-286 50,-286 86,-252" stroke={INNER} strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.9} />
          <path d="M -150,-300 Q -120,-360 -40,-380 M 150,-280 Q 140,-330 90,-366" stroke="#F4BCCB" strokeWidth={8} fill="none" opacity={0.6} strokeLinecap="round" />
          <circle cx={62} cy={-14} r={11} fill="#F5D27A" stroke="#C9A04A" strokeWidth={3} />

          {/* fitur wajah */}
          <Brow side={-1} e={expr} />
          <Brow side={1} e={expr} />
          <Eye side={-1} open={open} e={expr} happyClosed={happyClosed} id="eyeL" />
          <Eye side={1} open={open} e={expr} happyClosed={happyClosed} id="eyeR" />
          <ellipse cx={6} cy={-140} rx={9} ry={22} fill="#D99878" opacity={0.25} />
          <path d="M -3,-160 Q -12,-132 -4,-126 Q 3,-122 11,-128" stroke="#C68A6E" strokeWidth={3.6} fill="none" strokeLinecap="round" />
          <Mouth open={mouth} e={expr} />

          {/* percikan air */}
          <g opacity={skin.wet}>
            {[
              [-70, -160, 9],
              [58, -205, 7],
              [80, -120, 10],
              [-40, -250, 6],
              [20, -70, 7],
              [-90, -95, 6],
            ].map(([cx, cy, r], i) => (
              <g key={i} transform={`translate(${cx},${cy + ((frame * 1.5 + i * 13) % 26)})`}>
                <path d={`M 0,${-r * 1.6} C ${r},${-r * 0.3} ${r},${r} 0,${r} C ${-r},${r} ${-r},${-r * 0.3} 0,${-r * 1.6} Z`} fill="#BFE9FF" stroke="#7CC6EC" strokeWidth={2} />
                <circle cx={-r * 0.3} cy={-r * 0.1} r={r * 0.25} fill="#fff" />
              </g>
            ))}
          </g>
        </g>

        <ArmView side={-1} arm={lArm} frame={frame} />
        <ArmView side={1} arm={rArm} frame={frame} />
      </g>
    </g>
  );
};
