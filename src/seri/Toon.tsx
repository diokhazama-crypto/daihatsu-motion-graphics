import React from "react";
import { random } from "remotion";

// Tokoh kartun badan penuh (gaya serial): kepala bulat besar, garis luar tebal, lengan "selang" lentur.
// Titik (0,0) = di antara kedua kaki (lantai). Tinggi ~ 540 unit.

export const OUT = "#2A1D17";
const OW = 6;

export type Face = {
  brow: number; // -1 marah/serius .. 1 kaget
  worry: number; // 0..1 alis dalam naik
  eye: number; // skala mata
  pupil: number; // skala pupil (kecil = kaget)
  lookX: number;
  lookY: number;
  mouth: "smile" | "grin" | "flat" | "frown" | "o";
  happyEyes?: boolean; // mata ^ ^
  tilt: number;
};
export type SkinFx = { dull: number; spots: number; oily: number; dry: number; mask: number; glow: number };
export type Hand = { x: number; y: number }; // relatif ke titik lantai tokoh
export type ToonLook = "sinta" | "rina";

export const F = {
  neutral: { brow: 0, worry: 0, eye: 1, pupil: 1, lookX: 0, lookY: 0, mouth: "smile", tilt: 0 } as Face,
};

const BLINKS = (seed: string) => {
  const out: number[] = [];
  let f = 25 + Math.floor(random(seed) * 40);
  for (let i = 0; i < 70; i++) {
    out.push(f);
    f += 75 + Math.floor(random(`${seed}${i}`) * 70);
  }
  return out;
};
const BL: Record<string, number[]> = { sinta: BLINKS("s"), rina: BLINKS("r") };
const blink = (who: string, frame: number) => {
  for (const b of BL[who]) {
    const d = frame - b;
    if (d >= 0 && d < 5) return [0.5, 0.08, 0.08, 0.5, 1][d];
  }
  return 1;
};

const Tube: React.FC<{ d: string; color: string; w: number }> = ({ d, color, w }) => (
  <>
    <path d={d} stroke={OUT} strokeWidth={w + OW * 2} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    <path d={d} stroke={color} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
  </>
);

const ArmV: React.FC<{ side: 1 | -1; hand: Hand; sleeve: string; skin: string }> = ({ side, hand, sleeve, skin }) => {
  const sx = side * 64;
  const sy = -332;
  // titik kontrol: siku menekuk ke luar
  const mx = (sx + hand.x) / 2 + side * 48;
  const my = (sy + hand.y) / 2 + 24;
  const d = `M ${sx},${sy} Q ${mx},${my} ${hand.x},${hand.y}`;
  // lengan baju: setengah awal kurva
  const qx = (sx + mx) / 2;
  const qy = (sy + my) / 2;
  const hx = (sx + 2 * mx + hand.x) / 4;
  const hy = (sy + 2 * my + hand.y) / 4;
  const dSleeve = `M ${sx},${sy} Q ${qx},${qy} ${hx},${hy}`;
  return (
    <g>
      <Tube d={d} color={skin} w={26} />
      <path d={dSleeve} stroke={OUT} strokeWidth={42 + OW} fill="none" strokeLinecap="round" />
      <path d={dSleeve} stroke={sleeve} strokeWidth={42 - OW} fill="none" strokeLinecap="round" />
      <circle cx={hand.x} cy={hand.y} r={19} fill={skin} stroke={OUT} strokeWidth={OW - 1} />
    </g>
  );
};

const FaceV: React.FC<{ f: Face; open: number; talk: number; fx: SkinFx; skin: string; frame: number; who: string }> = ({ f, open, talk, fx, skin, frame, who }) => {
  const e = open * f.eye;
  const eyeR = 17 * f.eye;
  const pr = 8 * f.pupil;
  const browY = -34 - f.brow * 10 - f.worry * 3;
  const browA = f.brow < 0 ? -f.brow * 16 : -f.worry * 18;
  const mo = talk;
  let mouth: React.ReactNode;
  const my = 34;
  if (f.mouth === "o" || (mo > 0.15 && f.mouth !== "grin")) {
    const h = f.mouth === "o" ? 14 + mo * 6 : 4 + mo * 14;
    const w = f.mouth === "o" ? 11 : 16 + (f.mouth === "smile" ? 4 : 0);
    mouth = (
      <g>
        <ellipse cx={0} cy={my + h * 0.3} rx={w} ry={h} fill="#7A2230" stroke={OUT} strokeWidth={4} />
        <ellipse cx={0} cy={my + h * 0.3 + h * 0.45} rx={w * 0.55} ry={h * 0.35} fill="#E86C7B" />
      </g>
    );
  } else if (f.mouth === "grin") {
    const h = 18 + mo * 8;
    mouth = (
      <g>
        <path d={`M -28,${my - 4} Q 0,${my - 2} 28,${my - 4} Q 22,${my + h + 6} 0,${my + h + 6} Q -22,${my + h + 6} -28,${my - 4} Z`} fill="#7A2230" stroke={OUT} strokeWidth={4} strokeLinejoin="round" />
        <path d={`M -24,${my - 2} Q 0,${my} 24,${my - 2} L 20,${my + 6} Q 0,${my + 8} -20,${my + 6} Z`} fill="#fff" />
        <ellipse cx={0} cy={my + h} rx={11} ry={5} fill="#E86C7B" />
      </g>
    );
  } else if (f.mouth === "smile") {
    mouth = <path d={`M -18,${my} Q 0,${my + 14} 18,${my}`} stroke={OUT} strokeWidth={5} fill="none" strokeLinecap="round" />;
  } else if (f.mouth === "frown") {
    mouth = <path d={`M -16,${my + 8} Q 0,${my - 4} 16,${my + 8}`} stroke={OUT} strokeWidth={5} fill="none" strokeLinecap="round" />;
  } else {
    mouth = <path d={`M -14,${my + 3} L 14,${my + 3}`} stroke={OUT} strokeWidth={5} strokeLinecap="round" />;
  }
  return (
    <g>
      {/* efek kulit (di bawah fitur) */}
      <clipPath id={`fc-${who}`}>
        <circle cx={0} cy={0} r={74} />
      </clipPath>
      <g clipPath={`url(#fc-${who})`}>
        <circle cx={0} cy={0} r={80} fill="#7C7262" opacity={fx.dull * 0.3} />
        <g opacity={fx.glow}>
          <circle cx={0} cy={0} r={80} fill="#FFE9C7" opacity={0.3} />
          <ellipse cx={-46} cy={16} rx={22} ry={13} fill="#fff" opacity={0.75} />
          <ellipse cx={46} cy={16} rx={22} ry={13} fill="#fff" opacity={0.75} />
          <ellipse cx={0} cy={-46} rx={28} ry={8} fill="#fff" opacity={0.8} />
          <ellipse cx={5} cy={6} rx={5} ry={12} fill="#fff" opacity={0.8} />
          <rect x={-140 + ((frame * 6) % 300)} y={-90} width={34} height={190} fill="#fff" opacity={0.4} transform="rotate(18 0 0)" />
        </g>
        <g fill="#8E5536" opacity={fx.spots * 0.85}>
          <circle cx={-44} cy={8} r={5} />
          <circle cx={-34} cy={20} r={3.5} />
          <circle cx={-54} cy={22} r={3} />
          <circle cx={46} cy={10} r={4.5} />
          <circle cx={38} cy={-48} r={3.5} />
          <circle cx={-20} cy={-54} r={3} />
        </g>
        <g opacity={fx.dry} stroke="#A9775E" strokeWidth={2.5} fill="none" strokeLinecap="round">
          <path d="M -56,4 l 10,-4 l 5,6 M -50,30 l 10,3 M 44,0 l 10,4 l 5,-5 M 48,28 l -10,3 M -10,-58 l 12,2" />
        </g>
        <g opacity={fx.mask}>
          <path d="M -70,-60 Q 0,-90 70,-60 L 74,40 Q 0,92 -74,40 Z M -46,-18 a 18,13 0 1,0 36,0 a 18,13 0 1,0 -36,0 Z M 10,-18 a 18,13 0 1,0 36,0 a 18,13 0 1,0 -36,0 Z M -20,38 a 20,13 0 1,0 40,0 a 20,13 0 1,0 -40,0 Z" fill="#F2FAFF" fillRule="evenodd" />
        </g>
      </g>
      {fx.mask < 0.5 && (
        <>
          <ellipse cx={-48} cy={22} rx={13} ry={8} fill="#F28B9A" opacity={0.55 * (1 - fx.dull * 0.6)} />
          <ellipse cx={48} cy={22} rx={13} ry={8} fill="#F28B9A" opacity={0.55 * (1 - fx.dull * 0.6)} />
        </>
      )}
      {/* kilap minyak */}
      <g opacity={fx.oily}>
        <ellipse cx={-6} cy={-52} rx={22} ry={7} fill="#fff" opacity={0.85} />
        <ellipse cx={4} cy={10} rx={5} ry={10} fill="#fff" opacity={0.8} />
        <path d={`M 34,-60 l 4,10 l 10,4 l -10,4 l -4,10 l -4,-10 l -10,-4 l 10,-4 Z`} fill="#fff" transform={`rotate(${frame * 3} 34 -46)`} />
      </g>
      {/* alis */}
      {[-1, 1].map((s) => (
        <path
          key={s}
          d={`M ${s * 14},${browY} L ${s * 42},${browY}`}
          stroke={OUT}
          strokeWidth={8}
          strokeLinecap="round"
          transform={`rotate(${s * browA} ${s * 28} ${browY})`}
        />
      ))}
      {/* mata */}
      {[-1, 1].map((s) =>
        f.happyEyes ? (
          <path key={s} d={`M ${s * 28 - 15},${-2} Q ${s * 28},${-20} ${s * 28 + 15},${-2}`} stroke={OUT} strokeWidth={6} fill="none" strokeLinecap="round" />
        ) : e < 0.2 ? (
          <path key={s} d={`M ${s * 28 - 14},${-4} L ${s * 28 + 14},${-4}`} stroke={OUT} strokeWidth={5} strokeLinecap="round" />
        ) : (
          <g key={s}>
            <ellipse cx={s * 28} cy={-6} rx={eyeR} ry={eyeR * Math.min(1.1, e)} fill="#fff" stroke={OUT} strokeWidth={4} />
            <circle cx={s * 28 + f.lookX * 6} cy={-6 + f.lookY * 6} r={pr * Math.min(1, e)} fill={OUT} />
            <circle cx={s * 28 + f.lookX * 6 - 2.5} cy={-9 + f.lookY * 6} r={2.6 * f.pupil} fill="#fff" />
          </g>
        ),
      )}
      {/* hidung */}
      <path d="M -4,8 Q 4,18 -2,22" stroke={OUT} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.75} />
      {mouth}
    </g>
  );
};

export const Toon: React.FC<{
  who: ToonLook;
  x: number;
  y: number;
  s?: number;
  flip?: boolean;
  frame: number;
  face: Face;
  talk: number;
  fx?: SkinFx;
  lHand: Hand;
  rHand: Hand;
  bob?: number;
  holdR?: React.ReactNode;
}> = ({ who, x, y, s = 1, flip, frame, face, talk, fx, lHand, rHand, bob = 0, holdR }) => {
  const skin = who === "sinta" ? "#F0BE96" : "#E9B48A";
  const fxx: SkinFx = fx ?? { dull: 0, spots: 0, oily: 0, dry: 0, mask: 0, glow: 0 };
  const breath = Math.sin(frame * 0.1 + (who === "rina" ? 1.5 : 0)) * 3;
  const headY = -448 + breath * 0.5 - bob;
  const tilt = face.tilt + Math.sin(frame * 0.05 + (who === "rina" ? 2 : 0)) * 1.5;
  const open = blink(who, frame);
  const isS = who === "sinta";
  const top = isS ? "#F08A5D" : "#8ED1B1";
  const sleeve = isS ? "#F08A5D" : "#8ED1B1";
  return (
    <g transform={`translate(${x},${y}) scale(${(flip ? -1 : 1) * s},${s})`}>
      {/* bayangan lantai */}
      <ellipse cx={0} cy={4} rx={95} ry={16} fill="#000" opacity={0.18} />
      {/* kaki / rok */}
      {isS ? (
        <>
          <ellipse cx={-26} cy={-6} rx={26} ry={12} fill="#6B4BB0" stroke={OUT} strokeWidth={5} />
          <ellipse cx={26} cy={-6} rx={26} ry={12} fill="#6B4BB0" stroke={OUT} strokeWidth={5} />
          <path d="M -66,-200 L 66,-200 L 84,-14 L -84,-14 Z" fill="#5C8FD6" stroke={OUT} strokeWidth={OW} strokeLinejoin="round" />
          <path d="M -30,-190 L -40,-20 M 22,-190 L 30,-20" stroke="#4A78BA" strokeWidth={5} />
        </>
      ) : (
        <>
          <rect x={-46} y={-190} width={38} height={178} fill="#3B3F5C" stroke={OUT} strokeWidth={OW} />
          <rect x={8} y={-190} width={38} height={178} fill="#3B3F5C" stroke={OUT} strokeWidth={OW} />
          <path d="M -60,-4 Q -60,-26 -30,-26 L -8,-26 L -8,0 Z" fill="#F2F2F2" stroke={OUT} strokeWidth={5} strokeLinejoin="round" />
          <path d="M 60,-4 Q 60,-26 30,-26 L 8,-26 L 8,0 Z" fill="#F2F2F2" stroke={OUT} strokeWidth={5} strokeLinejoin="round" />
          <path d="M -54,-12 L -12,-12 M 54,-12 L 12,-12" stroke="#E8546D" strokeWidth={5} />
        </>
      )}
      {/* badan */}
      <g transform={`translate(0,${breath * 0.3})`}>
        <path d="M -74,-348 Q -74,-372 -50,-372 L 50,-372 Q 74,-372 74,-348 L 78,-180 L -78,-180 Z" fill={top} stroke={OUT} strokeWidth={OW} strokeLinejoin="round" />
        {isS ? (
          <>
            <path d="M -78,-200 L 78,-200" stroke={OUT} strokeWidth={5} />
            <rect x={-78} y={-214} width={156} height={18} fill="#E06C45" stroke={OUT} strokeWidth={5} />
          </>
        ) : (
          <>
            {/* kaos santai + tali tas */}
            <path d="M -40,-372 Q 0,-340 40,-372" stroke={OUT} strokeWidth={5} fill="none" />
            <path d="M 56,-366 L -70,-216" stroke="#F27BA0" strokeWidth={14} />
            <path d="M 56,-366 L -70,-216" stroke={OUT} strokeWidth={3} strokeDasharray="8 8" />
            <path d="M -30,-300 Q 0,-286 30,-300" stroke="#fff" strokeWidth={5} fill="none" opacity={0.6} />
          </>
        )}
      </g>
      {/* kepala */}
      <g transform={`translate(0,${headY}) rotate(${tilt} 0 70)`}>
        {isS ? (
          <>
            {/* hijab */}
            <path d="M -98,0 C -100,-70 -56,-102 0,-102 C 56,-102 100,-70 98,0 C 96,50 112,92 92,104 L -92,104 C -112,92 -96,50 -98,0 Z" fill="#A383E6" stroke={OUT} strokeWidth={OW} strokeLinejoin="round" />
            <circle cx={0} cy={8} r={74} fill={skin} stroke={OUT} strokeWidth={OW - 1} />
            <g transform="translate(0,8)">
              <FaceV f={face} open={open} talk={talk} fx={fxx} skin={skin} frame={frame} who={who} />
            </g>
            <path d="M -80,-20 C -70,-80 70,-80 80,-20 C 60,-56 -60,-56 -80,-20 Z" fill="#A383E6" stroke={OUT} strokeWidth={5} strokeLinejoin="round" />
            <path d="M -40,-70 Q 0,-84 40,-70" stroke="#C7B2F2" strokeWidth={6} fill="none" strokeLinecap="round" />
            <circle cx={60} cy={80} r={8} fill="#FFD45C" stroke={OUT} strokeWidth={3} />
          </>
        ) : (
          <>
            {/* rambut bob + cepol */}
            <circle cx={0} cy={-92} r={34} fill="#2B2028" stroke={OUT} strokeWidth={OW} />
            <path d="M -92,40 C -104,-60 -60,-96 0,-96 C 60,-96 104,-60 92,40 L 70,40 L 70,0 L -70,0 L -70,40 Z" fill="#2B2028" stroke={OUT} strokeWidth={OW} strokeLinejoin="round" />
            <circle cx={0} cy={0} r={78} fill={skin} stroke={OUT} strokeWidth={OW} />
            <FaceV f={face} open={open} talk={talk} fx={fxx} skin={skin} frame={frame} who={who} />
            <path d="M -82,-4 C -84,-66 -40,-90 6,-88 C -20,-70 -30,-50 -80,-30 Z M 82,-4 C 84,-60 50,-88 6,-88 C 30,-62 60,-48 82,-30 Z" fill="#2B2028" stroke={OUT} strokeWidth={5} strokeLinejoin="round" />
          </>
        )}
      </g>
      {!isS && (
        <g transform="translate(-84,-210)">
          <path d="M -26,-34 Q -26,-76 0,-76 Q 26,-76 26,-34" stroke={OUT} strokeWidth={8} fill="none" />
          <rect x={-46} y={-40} width={92} height={96} rx={10} fill="#FFE1A8" stroke={OUT} strokeWidth={OW} />
          <path d="M -30,-10 Q 0,6 30,-10" stroke="#F2A33A" strokeWidth={6} fill="none" />
          <text x={0} y={34} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={900} fontSize={22} fill="#C9466D">GLOW</text>
        </g>
      )}
      {/* lengan */}
      <ArmV side={-1} hand={lHand} sleeve={sleeve} skin={skin} />
      <ArmV side={1} hand={rHand} sleeve={sleeve} skin={skin} />
      {holdR && <g transform={`translate(${rHand.x},${rHand.y})`}>{holdR}</g>}
      {/* glowing */}
      {fxx.glow > 0.01 &&
        [0, 1, 2, 3].map((i) => {
          const a = frame * 0.05 + i * 1.6;
          const r = 120 + Math.sin(frame * 0.1 + i) * 10;
          const sc = (0.6 + 0.4 * Math.sin(frame * 0.2 + i * 2)) * fxx.glow;
          return (
            <path
              key={i}
              d="M 0,-16 L 4,-4 L 16,0 L 4,4 L 0,16 L -4,4 L -16,0 L -4,-4 Z"
              fill="#FFE27A"
              stroke={OUT}
              strokeWidth={2}
              transform={`translate(${Math.cos(a) * r},${headY + Math.sin(a) * r * 0.8}) scale(${sc})`}
            />
          );
        })}
    </g>
  );
};
