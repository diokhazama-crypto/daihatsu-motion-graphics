import React from "react";
import { Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import data from "./roasting.json";

// Karakter sales Daihatsu digambar dengan kode (SVG) + rig sederhana:
// kepala (miring/angguk), alis, mata (kedip/lirik), mulut (viseme), dua lengan IK (bahu-siku-tangan).
// Pose meniru presenter kartun referensi: menunjuk konten, tangan di pinggang, tangan terbuka, dll.

type Word = { f: number; e: number; cap: string; hl: boolean; react: boolean };
type Line = { f: number; d: number; kind: string; face: number; text: string; i: number; pose?: string | null };
const words = data.words as Word[];
const lines = data.lines as Line[];
const talkLines = lines.filter((l) => l.kind === "talk");
const reacts = lines.filter((l) => l.kind === "react");

type P = [number, number];
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const kick = (t: number, len = 10) => (t < 0 || t > len * 2 ? 0 : Math.sin((t / len) * Math.PI) * Math.exp(-t / len));
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const lerpP = (a: P, b: P, t: number): P => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];

// ------------------------------------------------------------------ warna
const SKIN = "#F6C7A4";
const SKIN_SH = "#E5A783";
const SKIN_LN = "#C98767";
const HAIR = "#17171B";
const HAIR_HI = "#3A3A44";
const NAVY = "#1C2B63";
const NAVY_DK = "#121C45";
const NAVY_LN = "#0B1233";
const SKY = "#5BB4EC";
const RED = "#E4002B";

// ------------------------------------------------------------------ rig
const SH_L: P = [178, 598]; // bahu kiri layar (= tangan kanan karakter)
const SH_R: P = [522, 598];
const UPPER = 172;
const FORE = 162;
const NECK: P = [350, 482];
const HEAD = 1.24; // kepala besar ala kartun
const FACE_Y = NECK[1] + 22 - (NECK[1] - 340) * HEAD; // pusat wajah setelah diperbesar
const BODY = 1.12;

type HandKind = "fist" | "point" | "palm" | "thumb" | "up";
type Arm = { t: P; side: 1 | -1; hand: HandKind };
type Pose = { L: Arm; R: Arm; shrug?: number };

const POSES: Record<string, Pose> = {
  // tangan kanan karakter menunjuk ke kiri layar, tangan kiri di pinggang (pose khas referensi)
  point: { L: { t: [-150, 585], side: 1, hand: "point" }, R: { t: [462, 905], side: -1, hand: "fist" } },
  pointUp: { L: { t: [-60, 330], side: 1, hand: "point" }, R: { t: [462, 905], side: -1, hand: "fist" } },
  explain: { L: { t: [238, 905], side: 1, hand: "fist" }, R: { t: [600, 690], side: -1, hand: "palm" } },
  open: { L: { t: [20, 800], side: 1, hand: "palm" }, R: { t: [680, 800], side: -1, hand: "palm" } },
  hip: { L: { t: [238, 905], side: 1, hand: "fist" }, R: { t: [462, 905], side: -1, hand: "fist" } },
  // reaksi
  belly: { L: { t: [290, 850], side: 1, hand: "palm" }, R: { t: [425, 870], side: -1, hand: "palm" } },
  cheeks: { L: { t: [236, 440], side: -1, hand: "palm" }, R: { t: [464, 440], side: 1, hand: "palm" } },
  wag: { L: { t: [238, 905], side: 1, hand: "fist" }, R: { t: [585, 420], side: -1, hand: "up" } },
  pump: { L: { t: [238, 905], side: 1, hand: "fist" }, R: { t: [610, 360], side: -1, hand: "fist" } },
  thumb: { L: { t: [238, 905], side: 1, hand: "fist" }, R: { t: [600, 640], side: -1, hand: "thumb" } },
  shrug: { L: { t: [70, 610], side: 1, hand: "palm" }, R: { t: [630, 610], side: -1, hand: "palm" }, shrug: 1 },
  think: { L: { t: [430, 770], side: 1, hand: "fist" }, R: { t: [385, 505], side: -1, hand: "fist" } },
};
const TALK_CYCLE = ["point", "explain", "point", "open", "hip"];
// face (0..7) -> pose reaksi
const REACT_POSE = ["thumb", "cheeks", "hip", "belly", "pump", "wag", "shrug", "think"];

const ik = (s: P, t: P, side: number): { e: P; h: P } => {
  const dx = t[0] - s[0];
  const dy = t[1] - s[1];
  const d = Math.min(Math.hypot(dx, dy), UPPER + FORE - 2);
  const base = Math.atan2(dy, dx);
  const c = (UPPER * UPPER + d * d - FORE * FORE) / (2 * UPPER * d);
  const a = Math.acos(Math.max(-1, Math.min(1, c))) * side;
  const e: P = [s[0] + Math.cos(base + a) * UPPER, s[1] + Math.sin(base + a) * UPPER];
  const fa = Math.atan2(t[1] - e[1], t[0] - e[0]);
  const reach = Math.min(Math.hypot(t[0] - e[0], t[1] - e[1]), FORE);
  return { e, h: [e[0] + Math.cos(fa) * reach, e[1] + Math.sin(fa) * reach] };
};

// ------------------------------------------------------------------ wajah
type Face = {
  brL: [number, number]; // [naik(px, negatif=naik), sudut(deg)]
  brR: [number, number];
  eye: number; // 1 = normal, <1 = sayu, >1 = melotot
  squint: boolean; // mata ^ ^ (ketawa)
  look: P;
  mouth: Mouth;
  sweat?: boolean;
  tilt: number;
};
type Mouth = { w: number; h: number; c: number; asym: number; teeth: number };
const M = (w: number, h: number, c: number, teeth = 0, asym = 0): Mouth => ({ w, h, c, asym, teeth });

// viseme 0..6 (sama dengan build_roasting.py)
const VIS: Mouth[] = [M(58, 0, 9), M(52, 11, 6, 0.6), M(58, 22, 4, 0.7), M(64, 36, 3, 0.8), M(32, 26, 0), M(72, 17, 9, 1), M(48, 0, 2)];

const NEUTRAL: Face = { brL: [0, 0], brR: [0, 0], eye: 1, squint: false, look: [0, 0], mouth: VIS[0], tilt: 0 };
const REACT_FACE: Face[] = [
  { ...NEUTRAL, brL: [2, 4], brR: [-10, -6], eye: 0.72, mouth: M(66, 0, 13, 0, 9), tilt: 5 }, // senyum miring
  { ...NEUTRAL, brL: [-20, -4], brR: [-20, 4], eye: 1.28, mouth: M(42, 52, -3), tilt: 0 }, // kaget
  { ...NEUTRAL, brL: [6, 12], brR: [-16, -6], eye: 0.85, look: [9, 0], mouth: M(44, 0, -4, 0, -7), tilt: 7 }, // curiga
  { ...NEUTRAL, brL: [-12, -4], brR: [-12, 4], squint: true, mouth: M(96, 54, 15, 1), tilt: -6 }, // ketawa
  { ...NEUTRAL, brL: [4, 6], brR: [4, -6], eye: 0.6, mouth: M(72, 0, 14), tilt: -4 }, // sombong
  { ...NEUTRAL, brL: [8, 22], brR: [8, -22], eye: 0.86, mouth: M(50, 6, -9), tilt: 3 }, // marah
  { ...NEUTRAL, brL: [-8, -18], brR: [-8, 18], eye: 1.12, mouth: M(70, 16, -6, 1), sweat: true, tilt: -3 }, // panik
  { ...NEUTRAL, brL: [2, 6], brR: [-14, -4], eye: 0.95, look: [9, -9], mouth: M(34, 0, -2, 0, 5), tilt: 6 }, // mikir
];

const MouthShape: React.FC<{ m: Mouth }> = ({ m }) => {
  const cx = 350;
  const cy = 438;
  const L: P = [cx - m.w / 2, cy - m.c + m.asym * 0.5];
  const R: P = [cx + m.w / 2, cy - m.c - m.asym * 0.5];
  if (m.h < 3) {
    const d = `M ${L[0]} ${L[1]} Q ${cx} ${cy + m.c * 0.9 + 2} ${R[0]} ${R[1]}`;
    return <path d={d} fill="none" stroke="#8E3B3B" strokeWidth={6} strokeLinecap="round" />;
  }
  const top = cy - m.h * 0.28;
  const bot = cy + m.h + m.c * 0.5;
  const d = `M ${L[0]} ${L[1]} Q ${cx} ${top} ${R[0]} ${R[1]} Q ${cx} ${bot + m.h * 0.35} ${L[0]} ${L[1]} Z`;
  return (
    <g>
      <clipPath id="mclip">
        <path d={d} />
      </clipPath>
      <path d={d} fill="#5C1521" />
      <g clipPath="url(#mclip)">
        <ellipse cx={cx} cy={bot + 6} rx={m.w * 0.32} ry={m.h * 0.38} fill="#E06A72" />
        {m.teeth > 0 && <rect x={cx - m.w} y={top - 10} width={m.w * 2} height={10 + Math.min(m.h * 0.42, 15) * m.teeth} fill="#FFFFFF" />}
        {m.teeth > 0.9 && m.h < 22 && <rect x={cx - m.w} y={bot - 7} width={m.w * 2} height={14} fill="#F1F1F1" />}
      </g>
      <path d={d} fill="none" stroke="#9C4048" strokeWidth={3.5} strokeLinejoin="round" />
    </g>
  );
};

const Eye: React.FC<{ cx: number; f: Face; blink: number; id: string }> = ({ cx, f, blink, id }) => {
  const cy = 346;
  if (f.squint || blink > 0.85) {
    const d = f.squint ? `M ${cx - 26} ${cy + 6} Q ${cx} ${cy - 18} ${cx + 26} ${cy + 6}` : `M ${cx - 27} ${cy + 2} Q ${cx} ${cy + 12} ${cx + 27} ${cy + 2}`;
    return <path d={d} fill="none" stroke="#2A1A14" strokeWidth={7} strokeLinecap="round" />;
  }
  const ry = 25 * f.eye * (1 - blink);
  const rx = 28 * (f.eye > 1 ? 1 + (f.eye - 1) * 0.5 : 1);
  const lid = f.eye < 0.9; // kelopak atas (mata sayu)
  const iris = f.eye > 1.2 ? 13 : 17;
  return (
    <g>
      <clipPath id={id}>
        <ellipse cx={cx} cy={cy} rx={rx} ry={Math.max(ry, 0.5)} />
      </clipPath>
      <ellipse cx={cx} cy={cy} rx={rx} ry={Math.max(ry, 0.5)} fill="#FFFFFF" />
      <g clipPath={`url(#${id})`}>
        <circle cx={cx + f.look[0]} cy={cy + 2 + f.look[1]} r={iris} fill="#4A2A18" />
        <circle cx={cx + f.look[0]} cy={cy + 2 + f.look[1]} r={iris * 0.52} fill="#120A06" />
        <circle cx={cx + f.look[0] + 6} cy={cy - 4 + f.look[1]} r={5} fill="#FFFFFF" />
        {lid && <rect x={cx - 40} y={cy - 40} width={80} height={40 - ry * 0.25} fill={SKIN} />}
      </g>
      <path
        d={`M ${cx - rx - 2} ${cy + (lid ? -ry * 0.2 : 0)} Q ${cx} ${cy - ry * (lid ? 0.55 : 1.35)} ${cx + rx + 2} ${cy + (lid ? -ry * 0.2 : 0)}`}
        fill="none"
        stroke="#1E1410"
        strokeWidth={6}
        strokeLinecap="round"
      />
    </g>
  );
};

const Brow: React.FC<{ cx: number; dir: 1 | -1; b: [number, number] }> = ({ cx, dir, b }) => {
  const cy = 290 + b[0];
  return (
    <g transform={`rotate(${b[1]} ${cx} ${cy})`}>
      <path
        d={`M ${cx - 34 * dir} ${cy + 6} Q ${cx - 4 * dir} ${cy - 12} ${cx + 34 * dir} ${cy + 2}`}
        fill="none"
        stroke="#1A1A1E"
        strokeWidth={15}
        strokeLinecap="round"
      />
    </g>
  );
};

const Head: React.FC<{ f: Face; blink: number }> = ({ f, blink }) => (
  <g>
    {/* telinga */}
    <ellipse cx={226} cy={360} rx={24} ry={36} fill={SKIN} stroke={SKIN_LN} strokeWidth={3} />
    <ellipse cx={474} cy={360} rx={24} ry={36} fill={SKIN} stroke={SKIN_LN} strokeWidth={3} />
    <ellipse cx={230} cy={362} rx={10} ry={18} fill={SKIN_SH} />
    <ellipse cx={470} cy={362} rx={10} ry={18} fill={SKIN_SH} />
    {/* wajah */}
    <path
      d="M 232 300 C 230 222 288 196 350 196 C 412 196 470 222 468 300 C 470 392 446 452 398 478 C 374 491 326 491 302 478 C 254 452 230 392 232 300 Z"
      fill="url(#skinG)"
      stroke={SKIN_LN}
      strokeWidth={3}
    />
    <ellipse cx={282} cy={402} rx={24} ry={13} fill="#F2A28E" opacity={0.35} />
    <ellipse cx={418} cy={402} rx={24} ry={13} fill="#F2A28E" opacity={0.35} />
    {/* rambut: belah samping, jambul ke atas-kanan */}
    <path
      d="M 222 352 C 205 262 228 188 296 158 C 330 140 372 134 410 148 C 470 168 500 226 482 352
         C 476 316 470 288 458 268 C 440 250 420 246 396 250 C 352 258 300 246 270 262
         C 248 276 238 306 236 340 Z"
      fill={HAIR}
    />
    <path
      d="M 262 196 C 300 130 404 112 462 176 C 438 160 396 152 360 166 C 330 178 296 176 262 196 Z"
      fill={HAIR}
    />
    {/* jambul tebal disisir ke atas-kanan (seperti foto) */}
    <path
      d="M 244 262 C 238 190 286 132 360 122 C 424 114 482 138 498 190 C 504 210 500 236 490 262
         C 482 222 462 196 432 188 C 404 166 366 160 334 172 C 300 184 268 214 244 262 Z"
      fill={HAIR}
    />
    <path d="M 268 214 C 290 160 350 136 412 140 C 448 144 474 160 486 182" fill="none" stroke={HAIR_HI} strokeWidth={7} strokeLinecap="round" />
    <path d="M 296 196 C 320 160 370 146 420 154 C 446 160 466 176 476 194" fill="none" stroke={HAIR_HI} strokeWidth={5} strokeLinecap="round" opacity={0.8} />
    <path d="M 330 150 C 370 136 420 138 456 156" fill="none" stroke="#55555F" strokeWidth={4} strokeLinecap="round" opacity={0.7} />
    <path d="M 290 190 C 330 158 392 150 440 172" fill="none" stroke={HAIR_HI} strokeWidth={6} strokeLinecap="round" />
    <path d="M 300 214 C 340 192 392 188 432 204" fill="none" stroke={HAIR_HI} strokeWidth={4} strokeLinecap="round" opacity={0.7} />
    <path d="M 236 300 C 240 268 252 252 270 244" fill="none" stroke={HAIR_HI} strokeWidth={4} strokeLinecap="round" opacity={0.6} />
    {/* alis, mata, hidung, mulut */}
    <Brow cx={300} dir={1} b={f.brL} />
    <Brow cx={400} dir={-1} b={f.brR} />
    <Eye cx={300} f={f} blink={blink} id="eyeL" />
    <Eye cx={400} f={f} blink={blink} id="eyeR" />
    <path d="M 340 400 Q 350 410 362 400" fill="none" stroke={SKIN_LN} strokeWidth={4} strokeLinecap="round" />
    <path d="M 346 360 Q 342 384 340 396" fill="none" stroke={SKIN_SH} strokeWidth={4} strokeLinecap="round" />
    <MouthShape m={f.mouth} />
    {f.sweat && (
      <g fill="#BFE6FF" stroke="#6FB5E8" strokeWidth={2.5}>
        <path d="M 452 250 Q 466 276 452 288 Q 438 276 452 250 Z" />
        <path d="M 240 270 Q 250 290 240 298 Q 230 290 240 270 Z" />
      </g>
    )}
  </g>
);

// ------------------------------------------------------------------ badan & lengan
const Torso: React.FC<{ shrug: number }> = ({ shrug }) => {
  const s = -shrug * 22;
  return (
    <g>
      <rect x={316} y={440} width={68} height={130} rx={20} fill={SKIN_SH} />
      <path
        d={`M 150 ${700 + s} C 150 ${630 + s} 170 ${590 + s} 226 ${574 + s} L 474 ${574 + s} C 530 ${590 + s} 550 ${630 + s} 550 ${700 + s} L 560 1010 L 140 1010 Z`}
        fill={NAVY}
        stroke={NAVY_LN}
        strokeWidth={4}
      />
      {/* panel samping biru muda */}
      <path d="M 156 800 L 196 790 L 186 1010 L 146 1010 Z" fill={SKY} opacity={0.85} />
      <path d="M 544 800 L 504 790 L 514 1010 L 554 1010 Z" fill={SKY} opacity={0.85} />
      {/* kerah */}
      <path d={`M 300 ${566 + s} L 350 640 L 312 664 L 270 ${590 + s} Z`} fill={NAVY_DK} stroke={NAVY_LN} strokeWidth={3} />
      <path d={`M 400 ${566 + s} L 350 640 L 388 664 L 430 ${590 + s} Z`} fill={NAVY_DK} stroke={NAVY_LN} strokeWidth={3} />
      <path d="M 350 640 L 350 820" stroke={NAVY_LN} strokeWidth={3} />
      {[690, 740, 790].map((y) => (
        <circle key={y} cx={350} cy={y} r={5} fill="#2E3D7A" />
      ))}
      {/* saku + logo Daihatsu */}
      <rect x={400} y={700} width={92} height={96} rx={8} fill="none" stroke={NAVY_LN} strokeWidth={3} opacity={0.7} />
      <rect x={404} y={630} width={76} height={50} rx={5} fill={RED} />
      <path d="M 418 640 L 466 640 L 448 670 L 418 670 Z M 428 648 L 450 648 L 440 662 L 428 662 Z" fill="#FFFFFF" fillRule="evenodd" />
      <text x={442} y={697} textAnchor="middle" fontFamily="Montserrat, Arial" fontWeight={800} fontSize={14} fill="#FFFFFF">
        DAIHATSU
      </text>
      {/* lanyard + ID card */}
      <path d="M 304 588 L 344 808" stroke={SKY} strokeWidth={14} strokeLinecap="round" />
      <path d="M 396 588 L 356 808" stroke={SKY} strokeWidth={14} strokeLinecap="round" />
      <path d="M 308 610 L 342 800" stroke={RED} strokeWidth={4} strokeDasharray="10 22" />
      <path d="M 392 610 L 358 800" stroke={RED} strokeWidth={4} strokeDasharray="10 22" />
      <rect x={340} y={806} width={20} height={16} rx={3} fill="#C9CED8" />
      <rect x={316} y={820} width={68} height={92} rx={8} fill="#F7F8FA" stroke="#B9BFCB" strokeWidth={3} />
      <rect x={328} y={834} width={44} height={34} rx={4} fill="#DDE2EA" />
    </g>
  );
};

const Hand: React.FC<{ p: P; ang: number; kind: HandKind; flip: number }> = ({ p, ang, kind, flip }) => {
  const sk = { fill: SKIN, stroke: SKIN_LN, strokeWidth: 3 };
  const deg = (ang * 180) / Math.PI;
  if (kind === "thumb" || kind === "up") {
    return (
      <g transform={`translate(${p[0]} ${p[1]})`}>
        <circle r={30} {...sk} />
        {kind === "thumb" ? <rect x={-11} y={-62} width={22} height={46} rx={11} {...sk} /> : <rect x={-10} y={-78} width={20} height={62} rx={10} {...sk} />}
        <path d="M -18 -6 L 16 -6 M -18 8 L 16 8" stroke={SKIN_LN} strokeWidth={3} strokeLinecap="round" />
      </g>
    );
  }
  return (
    <g transform={`translate(${p[0]} ${p[1]}) rotate(${deg}) scale(1 ${flip})`}>
      {kind === "fist" && (
        <>
          <circle cx={10} r={30} {...sk} />
          <path d="M 24 -16 L 24 16" stroke={SKIN_LN} strokeWidth={3} strokeLinecap="round" />
        </>
      )}
      {kind === "point" && (
        <>
          <circle cx={8} r={27} {...sk} />
          <rect x={18} y={-22} width={66} height={19} rx={9.5} {...sk} />
          <ellipse cx={14} cy={22} rx={18} ry={11} {...sk} />
        </>
      )}
      {kind === "palm" && (
        <>
          {[-21, -7, 7, 21].map((y, i) => (
            <rect key={y} x={22} y={y - 7} width={i === 0 || i === 3 ? 38 : 46} height={15} rx={7.5} {...sk} />
          ))}
          <ellipse cx={18} rx={30} ry={31} {...sk} />
          <rect x={-4} y={-52} width={16} height={40} rx={8} transform="rotate(-30)" {...sk} />
        </>
      )}
    </g>
  );
};

const ArmView: React.FC<{ s: P; e: P; h: P; kind: HandKind; flip: number }> = ({ s, e, h, kind, flip }) => {
  const ua = Math.atan2(e[1] - s[1], e[0] - s[0]);
  const sleeveEnd: P = [s[0] + Math.cos(ua) * 92, s[1] + Math.sin(ua) * 92];
  const fa = Math.atan2(h[1] - e[1], h[0] - e[0]);
  return (
    <g>
      <line x1={s[0]} y1={s[1]} x2={e[0]} y2={e[1]} stroke={SKIN_LN} strokeWidth={52} strokeLinecap="round" />
      <line x1={s[0]} y1={s[1]} x2={e[0]} y2={e[1]} stroke={SKIN} strokeWidth={46} strokeLinecap="round" />
      <line x1={e[0]} y1={e[1]} x2={h[0]} y2={h[1]} stroke={SKIN_LN} strokeWidth={48} strokeLinecap="round" />
      <line x1={e[0]} y1={e[1]} x2={h[0]} y2={h[1]} stroke={SKIN} strokeWidth={42} strokeLinecap="round" />
      {/* lengan baju pendek */}
      <line x1={s[0]} y1={s[1]} x2={sleeveEnd[0]} y2={sleeveEnd[1]} stroke={NAVY_LN} strokeWidth={84} strokeLinecap="round" />
      <line x1={s[0]} y1={s[1]} x2={sleeveEnd[0]} y2={sleeveEnd[1]} stroke={NAVY} strokeWidth={78} strokeLinecap="round" />
      <Hand p={h} ang={fa} kind={kind} flip={flip} />
    </g>
  );
};

// ------------------------------------------------------------------ karakter (pose + wajah -> SVG)
export const ToonFigure: React.FC<{
  pose: Pose;
  face: Face;
  blink: number;
  headRot: number;
  headY: number;
  beat: number;
}> = ({ pose, face, blink, headRot, headY, beat }) => {
  const shrug = pose.shrug ?? 0;
  const sh = (p: P): P => [p[0], p[1] - shrug * 22];
  const arm = (s: P, a: Arm) => {
    const t: P = [a.t[0], a.t[1] - beat * 18];
    const { e, h } = ik(sh(s), t, a.side);
    return <ArmView s={sh(s)} e={e} h={h} kind={a.hand} flip={a.side} />;
  };
  // tangan di pinggang/perut digambar di belakang? tetap di depan (gaya kartun flat)
  return (
    <svg width={700} height={1010} viewBox="0 0 700 1010" style={{ overflow: "visible" }}>
      <defs>
        <radialGradient id="skinG" cx="50%" cy="40%" r="65%">
          <stop offset="0%" stopColor="#FBD5B8" />
          <stop offset="75%" stopColor={SKIN} />
          <stop offset="100%" stopColor={SKIN_SH} />
        </radialGradient>
      </defs>
      <Torso shrug={shrug} />
      <g transform={`translate(0 ${headY + 22 - shrug * 10}) rotate(${headRot} ${NECK[0]} ${NECK[1]}) translate(${NECK[0]} ${NECK[1]}) scale(${HEAD}) translate(${-NECK[0]} ${-NECK[1]})`}>
        <Head f={face} blink={blink} />
      </g>
      {arm(SH_L, pose.L)}
      {arm(SH_R, pose.R)}
    </svg>
  );
};

// ------------------------------------------------------------------ animasi dari data
const lerpFace = (a: Face, b: Face, t: number): Face => ({
  ...b,
  brL: [lerp(a.brL[0], b.brL[0], t), lerp(a.brL[1], b.brL[1], t)],
  brR: [lerp(a.brR[0], b.brR[0], t), lerp(a.brR[1], b.brR[1], t)],
  eye: lerp(a.eye, b.eye, t),
  look: lerpP(a.look, b.look, t),
  tilt: lerp(a.tilt, b.tilt, t),
});
const lerpMouth = (a: Mouth, b: Mouth, t: number): Mouth => ({
  w: lerp(a.w, b.w, t),
  h: lerp(a.h, b.h, t),
  c: lerp(a.c, b.c, t),
  asym: lerp(a.asym, b.asym, t),
  teeth: lerp(a.teeth, b.teeth, t),
});
const lerpPose = (a: Pose, b: Pose, t: number): Pose => ({
  L: { ...(t < 0.5 ? a.L : b.L), t: lerpP(a.L.t, b.L.t, t) },
  R: { ...(t < 0.5 ? a.R : b.R), t: lerpP(a.R.t, b.R.t, t) },
  shrug: lerp(a.shrug ?? 0, b.shrug ?? 0, t),
});

const mouthAt = (f: number): Mouth => {
  const code = (k: number) => {
    const c = data.mouth[Math.max(0, Math.min(k, data.mouth.length - 1))] ?? "0";
    return c >= "a" ? c.charCodeAt(0) - 97 : Number(c);
  };
  // haluskan 3 frame -> mulut bergerak lentur, bukan meloncat
  const m0 = VIS[code(f)];
  const m1 = VIS[code(f - 1)];
  const m2 = VIS[code(f - 2)];
  return lerpMouth(lerpMouth(m2, m1, 0.6), m0, 0.6);
};

const blinkAt = (f: number) => {
  const c = data.mouth[Math.min(f, data.mouth.length - 1)] ?? "0";
  if (c < "a") return 0;
  // posisi dalam kedipan 4 frame: tutup-tutup-buka
  let k = 0;
  while (k < 4 && (data.mouth[f - k - 1] ?? "0") >= "a") k++;
  return [0.6, 1, 1, 0.5][k] ?? 0;
};

const reactAt = (f: number) => reacts.find((r) => f >= r.f - 1 && f < r.f + r.d + 10);

const talkPoseName = (l: Line, idx: number) => l.pose ?? TALK_CYCLE[idx % TALK_CYCLE.length];

export const ToonAvatar: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = f / fps;
  const r = reactAt(f);

  // pose bicara (transisi 8 frame antar kalimat)
  const idx = talkLines.findIndex((l, i) => f >= l.f - 6 && (i === talkLines.length - 1 || f < talkLines[i + 1].f - 6));
  const curName = idx < 0 ? "hip" : talkPoseName(talkLines[idx], idx);
  const prevName = idx <= 0 ? "hip" : talkPoseName(talkLines[idx - 1], idx - 1);
  const tp = idx < 0 ? 1 : interpolate(f, [talkLines[idx].f - 6, talkLines[idx].f + 3], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  let pose = lerpPose(POSES[prevName], POSES[curName], tp);

  // ketukan kata: tangan & kepala "menekan" di tiap kata, lebih kuat di kata penting
  let beat = 0;
  let nod = 0;
  let brow = 0;
  for (const w of words) {
    if (w.react || w.f > f || f - w.f > 24) continue;
    beat += kick(f - w.f, 5) * (w.hl ? 1.4 : 0.6);
    nod += kick(f - w.f, 5) * (w.hl ? 1.6 : 0.8);
    if (w.hl) brow += kick(f - w.f, 7);
  }

  let face: Face = { ...NEUTRAL, mouth: mouthAt(f), brL: [-brow * 9, 0], brR: [-brow * 9, 0] };
  // lirik ke arah yang ditunjuk
  if (curName.startsWith("point")) face = { ...face, look: [lerp(0, -6, tp), curName === "pointUp" ? -6 : 0] };

  let blink = blinkAt(f);
  let scale = BODY;
  let left = 430;
  let top = 1920 - 1010 + 150;
  let rot = 1.3 * Math.sin(t * 2 * Math.PI * 0.3) + 0.6 * Math.sin(t * 2 * Math.PI * 0.73 + 1.1);
  let headRot = 2.5 * Math.sin(t * 2 * Math.PI * 0.45 + 0.4) - nod * 3 + (curName === "point" ? -3 : 0);
  let headY = nod * 7;

  if (r) {
    // potong keras ke close-up + pose & ekspresi reaksi
    const k = f - r.f;
    const rf = REACT_FACE[r.face] ?? NEUTRAL;
    pose = POSES[REACT_POSE[r.face] ?? "hip"];
    const ease = interpolate(k, [-1, 4], [0, 1], clamp);
    face = lerpFace(NEUTRAL, rf, ease);
    face.mouth = rf.mouth;
    blink = 0;
    const pop = interpolate(k, [-1, 5], [0.86, 1], { ...clamp, easing: Easing.out(Easing.back(2.5)) });
    scale = 1.85 * pop;
    left = 540 - 350;
    top = 1330 - FACE_Y;
    rot = Math.sin(k * 1.8) * 4 * Math.exp(-Math.max(0, k) / 5);
    headRot = rf.tilt + (r.face === 3 ? Math.sin(k * 1.3) * 4 : 0) + (r.face === 5 ? Math.sin(k * 2.2) * 2 : 0);
    headY = r.face === 3 ? Math.abs(Math.sin(k * 0.65)) * -8 : 0;
    beat = r.face === 5 ? Math.sin(k * 1.4) * 0.8 : r.face === 4 ? kick(k, 6) * 1.5 : 0;
  }

  const enter = interpolate(f, [0, 16], [800, 0], { ...clamp, easing: Easing.out(Easing.back(1.8)) });
  return (
    <div
      style={{
        position: "absolute",
        left,
        top: top + enter,
        width: 700,
        height: 1010,
        transformOrigin: r ? `350px ${FACE_Y}px` : "350px 1010px",
        transform: `rotate(${rot}deg) scale(${scale})`,
        filter: "drop-shadow(0 14px 26px rgba(0,0,0,0.45))",
      }}
    >
      <ToonFigure pose={pose} face={face} blink={blink} headRot={headRot} headY={headY} beat={beat} />
    </div>
  );
};
