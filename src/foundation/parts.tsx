import React from "react";
import { Easing, interpolate, random } from "remotion";

export const INK = "#2b1a33";
export const SKIN = "#f3c9a2";

/** interpolasi detik global -> nilai, dengan ease halus */
export const k = (s: number, a: number, b: number, from = 0, to = 1, e = Easing.inOut(Easing.cubic)) =>
  interpolate(s, [a, b], [from, to], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
export const pop = (s: number, a: number, d = 0.35) => k(s, a, a + d, 0, 1, Easing.out(Easing.back(2.2)));
export const R = (seed: string | number, a = 0, b = 1) => a + random(seed) * (b - a);
export const range = (n: number) => Array.from({ length: n }, (_, i) => i);

export const Defs: React.FC = () => (
  <defs>
    {/* bayangan & kilau generik: ditumpuk di atas warna dasar */}
    <radialGradient id="ball" cx=".36" cy=".3" r=".8">
      <stop offset="0" stopColor="#fff" stopOpacity=".5" />
      <stop offset=".45" stopColor="#fff" stopOpacity="0" />
      <stop offset=".7" stopColor="#5a2050" stopOpacity=".05" />
      <stop offset="1" stopColor="#3d1550" stopOpacity=".42" />
    </radialGradient>
    <linearGradient id="down" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff" stopOpacity=".22" />
      <stop offset=".4" stopColor="#fff" stopOpacity="0" />
      <stop offset="1" stopColor="#2b0f45" stopOpacity=".42" />
    </linearGradient>
    <linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#fff" stopOpacity=".2" />
      <stop offset=".45" stopColor="#fff" stopOpacity="0" />
      <stop offset="1" stopColor="#2b0f45" stopOpacity=".38" />
    </linearGradient>
    <radialGradient id="blush"><stop offset="0" stopColor="#ff5a6e" stopOpacity=".5" /><stop offset="1" stopColor="#ff5a6e" stopOpacity="0" /></radialGradient>
    <radialGradient id="glow"><stop offset="0" stopColor="#fff3b8" stopOpacity=".95" /><stop offset=".3" stopColor="#ffe08a" stopOpacity=".5" /><stop offset="1" stopColor="#ffd070" stopOpacity="0" /></radialGradient>
    <radialGradient id="shadow"><stop offset="0" stopColor="#2b0f30" stopOpacity=".5" /><stop offset=".6" stopColor="#2b0f30" stopOpacity=".28" /><stop offset="1" stopColor="#2b0f30" stopOpacity="0" /></radialGradient>
    <radialGradient id="vig" cx=".5" cy=".47" r=".75"><stop offset=".55" stopColor="#1c0a2a" stopOpacity="0" /><stop offset="1" stopColor="#1c0a2a" stopOpacity=".5" /></radialGradient>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2b6c98" /><stop offset=".5" stopColor="#6eaabf" /><stop offset="1" stopColor="#ead9a4" /></linearGradient>
    <linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5d4a80" /><stop offset=".45" stopColor="#b4688c" /><stop offset=".78" stopColor="#ec8f68" /><stop offset="1" stopColor="#f6b872" /></linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#e79a7d" /><stop offset=".3" stopColor="#7c6fa6" /><stop offset="1" stopColor="#2f8c9e" /></linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f8e3a0" /><stop offset=".5" stopColor="#e9b64a" /><stop offset="1" stopColor="#c27a26" /></linearGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6b3b46" /><stop offset=".5" stopColor="#46243a" /><stop offset="1" stopColor="#2c1530" /></linearGradient>
    {/* kepala: putih mutiara, tepi keunguan */}
    <radialGradient id="pearl" cx=".6" cy=".36" r=".68"><stop offset="0" stopColor="#fff" stopOpacity=".42" /><stop offset=".55" stopColor="#fff" stopOpacity="0" /><stop offset=".8" stopColor="#a987a8" stopOpacity=".16" /><stop offset="1" stopColor="#80608f" stopOpacity=".55" /></radialGradient>
    <radialGradient id="pearlbox" cx=".45" cy=".25" r=".85"><stop offset="0" stopColor="#fff" stopOpacity=".34" /><stop offset=".45" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#5d2f57" stopOpacity=".52" /></radialGradient>
    <linearGradient id="capsule" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#1d1230" stopOpacity=".72" /><stop offset=".22" stopColor="#1d1230" stopOpacity=".28" /><stop offset=".5" stopColor="#fff" stopOpacity=".07" /><stop offset=".82" stopColor="#1d1230" stopOpacity=".1" /><stop offset=".93" stopColor="#6d5a3c" stopOpacity=".45" /><stop offset="1" stopColor="#3b3024" stopOpacity=".7" /></linearGradient>
    <linearGradient id="dirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#c79a5e" /><stop offset=".35" stopColor="#d3a363" /><stop offset="1" stopColor="#7d4a30" /></linearGradient>
    <linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f2e3b4" stopOpacity="0" /><stop offset="1" stopColor="#f2e3b4" stopOpacity=".55" /></linearGradient>
    <linearGradient id="ray" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffeeb5" stopOpacity=".34" /><stop offset="1" stopColor="#ffeeb5" stopOpacity="0" /></linearGradient>
  </defs>
);

/** path berwarna + outline + bayangan */
export const S: React.FC<{ d: string; f: string; sh?: string; w?: number; st?: string; t?: string; o?: number }> = ({ d, f, sh = "down", w = 2.6, st = "#4a2c33", t, o }) => (
  <g transform={t} opacity={o}>
    <path d={d} fill={f} />
    <path d={d} fill={`url(#${sh})`} stroke={w ? st : "none"} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" vectorEffect="non-scaling-stroke" />
  </g>
);
export const rr = (x: number, y: number, w: number, h: number, r = 8) =>
  `M${x + r} ${y}h${w - 2 * r}q${r} 0 ${r} ${r}v${h - 2 * r}q0 ${r} ${-r} ${r}h${-(w - 2 * r)}q${-r} 0 ${-r} ${-r}v${-(h - 2 * r)}q0 ${-r} ${r} ${-r}z`;
export const el = (cx: number, cy: number, rx: number, ry = rx) => `M${cx - rx} ${cy}a${rx} ${ry} 0 1 0 ${2 * rx} 0a${rx} ${ry} 0 1 0 ${-2 * rx} 0z`;

export type Eye = "open" | "happy" | "wide" | "half" | "worry" | "angry" | "shut";
export type Mouth = "smile" | "grin" | "o" | "flat" | "sad" | "wave" | "smirk";
type V2 = [number, number];
const BLK = "#1e151f";
const blink = (s: number, seed: number) => ((s + seed * 0.7) % 2.9) < 0.12;

const MouthP: React.FC<{ m: Mouth; u: number; w: number }> = ({ m, u, w }) => (
  <g stroke={BLK} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none">
    {m === "smile" && <path d={`M${-u * 0.8} ${-u * 0.1}Q0 ${u * 0.8} ${u * 0.8} ${-u * 0.1}`} />}
    {m === "smirk" && <path d={`M${-u * 0.6} ${u * 0.2}Q${u * 0.2} ${u * 0.35} ${u * 0.7} ${-u * 0.12}`} />}
    {m === "flat" && <path d={`M${-u * 0.65} 0H${u * 0.65}`} />}
    {m === "sad" && <path d={`M${-u * 0.8} ${u * 0.35}Q0 ${-u * 0.35} ${u * 0.8} ${u * 0.35}`} />}
    {m === "wave" && <path d={`M${-u * 0.8} ${u * 0.1}q${u * 0.2} ${-u * 0.4} ${u * 0.4} 0t${u * 0.4} 0t${u * 0.4} 0t${u * 0.4} 0`} />}
    {m === "o" && <ellipse rx={u * 0.42} ry={u * 0.62} fill="#7d2132" />}
    {m === "grin" && <><path d={`M${-u * 0.85} ${-u * 0.35}Q0 ${-u * 0.1} ${u * 0.85} ${-u * 0.5}Q${u * 0.8} ${u * 0.95} ${u * 0.05} ${u * 0.95}Q${-u * 0.7} ${u * 0.85} ${-u * 0.85} ${-u * 0.35}z`} fill="#7d2132" /><path d={`M${-u * 0.4} ${u * 0.72}Q${u * 0.1} ${u * 0.2} ${u * 0.5} ${u * 0.62}Q0 ${u * 1.05} ${-u * 0.4} ${u * 0.72}z`} fill="#e8737c" stroke="none" /></>}
  </g>
);

/** wajah orang: fitur kecil & sederhana */
const Human: React.FC<{ eye: Eye; mouth: Mouth; s: number; lx: number; ly: number }> = ({ eye, mouth, s, lx, ly }) => {
  const b = (eye === "open" || eye === "worry" || eye === "half" || eye === "angry") && blink(s, 1);
  const [by, br] = { open: [-34, -4], happy: [-36, -6], wide: [-42, -10], half: [-28, 2], worry: [-34, -20], angry: [-27, 22], shut: [-30, 6] }[eye];
  return (
    <g>
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`translate(${sd * 25} 0)`}>
          <path d="M-17 2Q0 -8 17 1Q0 -1 -17 2z" transform={`translate(${sd * 2} ${by}) rotate(${-sd * br})`} fill={BLK} stroke={BLK} strokeWidth={4.5} strokeLinejoin="round" />
          {b || eye === "shut" ? <path d="M-9 0Q0 9 9 0" stroke={BLK} strokeWidth={4.5} fill="none" strokeLinecap="round" />
            : eye === "happy" ? <path d="M-10 4Q0 -11 10 4" stroke={BLK} strokeWidth={4.5} fill="none" strokeLinecap="round" />
            : eye === "wide" ? <g><circle r={15} fill="#fff" stroke={BLK} strokeWidth={3.5} /><circle cx={lx * 5} cy={ly * 5} r={5.5} fill={BLK} /></g>
            : eye === "angry" || eye === "half" ? <g transform={`translate(${lx * 4} ${ly * 3})`}><path d="M-9 -5H9Q9 13 0 13Q-9 13 -9 -5z" fill={BLK} /><path d="M-13 -6H13" stroke={BLK} strokeWidth={4} strokeLinecap="round" /><circle cx={-3} cy={1} r={2} fill="#fff" /></g>
            : <g transform={`translate(${lx * 5} ${ly * 4})`}><ellipse rx={7.5} ry={12} fill={BLK} /><circle cx={-2} cy={-5} r={2.8} fill="#fff" /></g>}
        </g>
      ))}
      <ellipse cx={-48} cy={26} rx={13} ry={9} fill="#f2788a" opacity=".32" /><ellipse cx={49} cy={26} rx={13} ry={9} fill="#f2788a" opacity=".32" />
      <g transform="translate(4 47)"><MouthP m={mouth} u={17} w={4.2} /></g>
    </g>
  );
};

/** hewan: mata besar berkilau, alis tebal */
const Beast: React.FC<{ eye: Eye; mouth: Mouth; s: number; lx: number; ly: number; lid: string }> = ({ eye, mouth, s, lx, ly, lid }) => {
  const b = (eye === "open" || eye === "worry" || eye === "angry") && blink(s, 2);
  const [by, br] = { open: [-31, -3], happy: [-31, -8], wide: [-37, -12], half: [-26, 4], worry: [-32, -20], angry: [-27, 20], shut: [-28, -4] }[eye];
  return (
    <g>
      {[-1, 1].map((sd) => (
        <g key={sd} transform={`translate(${sd * 37} 0)`}>
          <path d="M-16 0Q0 -7 16 0" transform={`translate(0 ${by}) rotate(${-sd * br})`} stroke={BLK} strokeWidth={9} fill="none" strokeLinecap="round" />
          {b || eye === "happy" || eye === "shut" ? <path d={eye === "happy" ? "M-13 5Q0 -13 13 5" : "M-13 0Q0 10 13 0"} stroke={BLK} strokeWidth={4.5} fill="none" strokeLinecap="round" />
            : <g><ellipse rx={18} ry={eye === "wide" ? 21 : 19} fill="#fffdf8" stroke="#3a2430" strokeWidth={2.6} />
              <g transform={`translate(${lx * 5} ${ly * 5})`}><circle r={eye === "wide" ? 8.5 : 13} fill="#5a2f1d" /><circle r={eye === "wide" ? 6 : 9} fill="#150b10" /><circle cx={-4} cy={-5} r={eye === "wide" ? 2.4 : 4.2} fill="#fff" /><circle cx={4} cy={5} r={1.9} fill="#fff" /></g>
              {eye === "half" && <path d="M-19 1A19 20 0 0 1 19 1z" fill={lid} stroke="#3a2430" strokeWidth={3} strokeLinejoin="round" />}</g>}
        </g>
      ))}
      <g transform="translate(0 52)"><MouthP m={mouth} u={15} w={4} /></g>
    </g>
  );
};

/** dua ruas lurus dengan siku (IK) */
const bend = (a: V2, b: V2, L: number, score: (p: V2) => number): V2 => {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.max(1, Math.hypot(dx, dy)), h = Math.sqrt(Math.max(0, L * L - (d * d) / 4));
  const m: V2 = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], p: V2 = [m[0] - (dy / d) * h, m[1] + (dx / d) * h], q: V2 = [m[0] + (dy / d) * h, m[1] - (dx / d) * h];
  return score(p) > score(q) ? p : q;
};
export const Stick: React.FC<{ p: V2[]; w?: number }> = ({ p, w = 13 }) => (
  <g fill="none" strokeLinecap="round" strokeLinejoin="round"><path d={`M${p.map((q) => q.join(" ")).join("L")}`} stroke={BLK} strokeWidth={w} /><path d={`M${p.map((q) => q.join(" ")).join("L")}`} stroke="#5b4460" strokeWidth={w * 0.22} transform={`translate(${-w * 0.2} 0)`} opacity=".7" /></g>
);
export const Limb: React.FC<{ a: V2; m: V2; b: V2; c?: string; w?: number }> = ({ a, m, b, c = SKIN, w = 17 }) => (
  <g fill="none" strokeLinecap="round"><path d={`M${a}Q${m} ${b}`} stroke="#4a2c33" strokeWidth={w + 5} /><path d={`M${a}Q${m} ${b}`} stroke={c} strokeWidth={w} /></g>
);

export type GirlP = {
  x: number; y: number; z?: number; s: number; face?: string; eye?: Eye; mouth?: Mouth; lx?: number; ly?: number;
  hl?: V2 | "hip" | "cheek"; hr?: V2 | "hip" | "cheek"; legs?: "stand" | "walk" | "sit"; tilt?: number; turn?: number; dull?: number; shine?: number;
  held?: React.ReactNode; sweat?: number; ticks?: number; still?: boolean;
};
export const NAT = "#f3e3da";
/** Rara: kepala bulat bercincin rambut, badan kapsul, kaki-tangan stik. Asal di telapak kaki, tinggi +-530 */
export const Girl: React.FC<GirlP> = (p) => {
  const { s, face = "#fbe6d2", eye = "open", mouth = "smile", hl = "hip", hr = "hip", legs = "stand", tilt = 0, turn = 0.8, dull = 0, shine = 0 } = p;
  const walk = legs === "walk", sit = legs === "sit", ph = s * 11;
  const bob = p.still ? 0 : walk ? -Math.abs(Math.cos(ph)) * 8 : Math.sin(s * 2.6) * 2;
  const dy = sit ? 92 : 0;
  const foot = (x: number, y: number, r = 0, d = 1) => <g transform={`translate(${x} ${y}) rotate(${r}) scale(${d} 1)`}><path d="M-17 2Q-20 -20 0 -20Q24 -18 27 2z" fill="#2a1c33" /><path d="M-17 2H27" stroke="#7a5a86" strokeWidth={4} strokeLinecap="round" /></g>;
  const hand = (h: GirlP["hl"], sd: number): V2 => (h === "hip" ? [sd * 66, -168] : h === "cheek" ? [sd * 96, -352] : (h as V2));
  const leg = (sd: number) => {
    const q = Math.sin(ph) * sd, fx = sd * 27 + (walk ? q * 38 : 0), fy = -14 - (walk ? Math.max(0, Math.cos(ph) * sd) * 20 : 0);
    const kn = bend([sd * 25, -104], [fx, fy], 47, (v) => v[0]);
    return <g key={sd}><Stick p={[[sd * 25, -108], walk ? kn : [sd * 31, -62], [fx, fy]]} />{foot(fx, fy + 12, walk ? -q * 12 : 0, walk ? 1 : sd)}</g>;
  };
  const hd = `translate(0 -408) rotate(${tilt + (p.still ? 0 : Math.sin(s * 1.9) * 1.2)})`;
  const sway = Math.sin(walk ? ph : s * 2.2) * (walk ? 9 : 3);
  const arm = (sd: number, h: GirlP["hl"]) => {
    const a: V2 = [sd * 57, -286], b = hand(h, sd), e = bend(a, b, 74, (v) => sd * v[0] + v[1] * 0.7);
    return <g key={sd}><Stick p={[a, e, b]} />{sd === 1 && p.held && <g transform={`translate(${b[0]} ${b[1]})`}>{p.held}</g>}<circle cx={b[0]} cy={b[1]} r={12} fill={BLK} /><circle cx={b[0] - 3} cy={b[1] - 4} r={3.5} fill="#6b5270" /></g>;
  };
  return (
    <g transform={`translate(${p.x} ${p.y}) scale(${p.z ?? 1})`}>
      {!sit && <path d="M-46 4Q-90 0 -320 128Q-372 168 -300 160Q-110 92 48 12z" fill="#3a1c22" opacity=".2" />}
      <ellipse cx={sit ? 0 : 2} cy={4} rx={sit ? 128 : 92} ry={15} fill="url(#shadow)" />
      {!sit && [-1, 1].map(leg)}
      <g transform={`translate(0 ${dy + bob})`}>
        {/* kuncir */}
        <g transform={hd}><g transform={`translate(-104 -44) rotate(${sway})`}><path d="M6 -6C-40 -44 -92 -8 -88 52C-86 96 -64 122 -44 138C-52 96 -34 60 14 32z" fill="#1f1523" /><path d="M-64 8C-76 40 -70 74 -58 96" stroke="#7a4b4c" strokeWidth={5} fill="none" strokeLinecap="round" opacity=".7" /></g></g>
        {/* badan kapsul */}
        <path d="M-74 -262Q-72 -318 0 -318Q72 -318 74 -262V-140Q72 -92 0 -92Q-72 -92 -74 -140z" fill="#a83d56" />
        <path d="M-74 -172H74V-140Q72 -92 0 -92Q-72 -92 -74 -140z" fill="#382845" />
        <path d="M-74 -262Q-72 -318 0 -318Q72 -318 74 -262V-140Q72 -92 0 -92Q-72 -92 -74 -140z" fill="url(#capsule)" />
        <path d="M-75 -173H75" stroke="#6d3b33" strokeWidth={7} /><rect x={-8} y={-179} width={16} height={12} rx={2} fill="#dba94f" />
        <path d="M-14 -314L0 -288L14 -314z" fill="#f0dccb" />{[-266, -236, -206].map((y) => <circle key={y} cx={0} cy={y} r={4.8} fill="#f0dccb" stroke="#6d2438" strokeWidth={1.6} />)}
        {sit && <><Stick p={[[-22, -118], [-62, -196], [-92, -108]]} />{foot(-98, -96, 0, -1)}<Stick p={[[22, -118], [-10, -190], [-40, -108]]} />{foot(-46, -96, 0, -1)}</>}
        {arm(-1, hl)}
        <g transform={hd}>
          {/* cincin rambut + wajah */}
          <circle r={121} fill={BLK} /><circle cx={2} cy={4} r={105} fill={NAT} />
          <ellipse cx={4} cy={3} rx={102} ry={100} fill={face} />
          {dull > 0 && <g opacity={dull} fill="#5d4a4e"><ellipse cx={-40} cy={44} rx={34} ry={20} opacity=".18" /><ellipse cx={62} cy={56} rx={28} ry={16} opacity=".18" /><ellipse cx={turn * 44 - 25} cy={20} rx={15} ry={5} opacity=".34" /><ellipse cx={turn * 44 + 25} cy={20} rx={15} ry={5} opacity=".34" /></g>}
          <circle cx={2} cy={4} r={105} fill="url(#pearl)" />
          <g transform={`translate(${turn * 44} 8) scale(${1 - Math.abs(turn) * 0.05} 1)`}><Human eye={eye} mouth={mouth} s={s} lx={p.lx ?? 0} ly={p.ly ?? 0} /></g>
          {shine > 0 && <g opacity={shine * 0.85} fill="#fffbe6"><ellipse cx={-52} cy={30} rx={6} ry={17} transform="rotate(24 -52 30)" /><ellipse cx={turn * 44 + 2} cy={30} rx={4} ry={9} /><ellipse cx={82} cy={30} rx={5} ry={13} transform="rotate(-22 82 30)" /></g>}
          {/* poni */}
          <path d="M-112 26C-128 -76 -66 -122 0 -121C74 -121 126 -70 112 14C106 -18 86 -36 58 -46C14 -58 -22 -66 -42 -92C-46 -76 -58 -62 -72 -52C-76 -58 -80 -60 -84 -64C-98 -40 -92 0 -112 26z" fill="#221623" />
          <path d="M-112 26C-122 -30 -104 -60 -88 -78C-96 -40 -92 0 -112 26z" fill="#573338" opacity=".8" />
          <path d="M-88 -72C-70 -96 -44 -107 -14 -111" stroke="#a07468" strokeWidth={4.5} fill="none" strokeLinecap="round" />
          <g transform="translate(-98 -60) rotate(-34)"><path d="M0 0C-26 -24 -34 12 0 4C34 12 26 -24 0 0z" fill="#c9425c" stroke="#5e1d30" strokeWidth={2.5} /><circle r={6} fill="#ee8a98" stroke="#5e1d30" strokeWidth={2} /></g>
          {!!p.sweat && <path opacity={p.sweat} d={`M104 ${-46 + ((s * 26) % 24)}q-11 19 0 22q12 -3 0 -22z`} fill="#a4dcea" stroke="#4b8aa3" strokeWidth={2} />}
          {!!p.ticks && <g opacity={p.ticks} stroke="#f3e07e" strokeWidth={7} strokeLinecap="round"><path d="M88 -112L98 -140M106 -98L130 -118M116 -80L146 -84" /></g>}
        </g>
        {arm(1, hr)}
      </g>
    </g>
  );
};

const CatHead: React.FC<{ s: number; eye: Eye; mouth: Mouth; lx: number; ly: number; wet: number; turn: number; glasses?: boolean }> = ({ s, eye, mouth, lx, ly, wet, turn, glasses }) => {
  const c = wet ? "#a8622e" : "#e39a52", d = wet ? "#70391a" : "#b8642c", cr = wet ? "#cfae8c" : "#fbeedb", o = "#5a3328";
  const tw = Math.sin(s * 5) > 0.94 ? 7 : 0;
  return (
    <g>
      <g transform={`rotate(${-tw})`}><S d="M-84 -20Q-96 -74 -80 -98Q-50 -86 -26 -62z" f={c} st={o} /><path d="M-74 -40Q-82 -66 -74 -80Q-54 -70 -42 -58z" fill="#eebfa8" /></g>
      <g transform={`rotate(${tw})`}><S d="M84 -20Q96 -74 80 -98Q50 -86 26 -62z" f={c} st={o} /><path d="M74 -40Q82 -66 74 -80Q54 -70 42 -58z" fill="#eebfa8" /></g>
      <S d="M-86 -12C-80 -92 80 -92 86 -12C98 40 74 82 0 84C-74 82 -98 40 -86 -12z" f={c} st={o} sh="pearlbox" />
      <g fill="none" stroke={d} strokeWidth={10} strokeLinecap="round"><path d="M0 -70V-46M-24 -66Q-24 -54 -19 -46M24 -66Q24 -54 19 -46" /><path d="M-88 14L-70 17M-86 36L-69 35M88 14L70 17M86 36L69 35" /></g>
      <g transform={`translate(${turn * 17} 0)`}>
        <ellipse cx={0} cy={42} rx={59} ry={37} fill={cr} opacity=".95" /><ellipse cx={0} cy={56} rx={42} ry={20} fill="#e9a89a" opacity=".22" />
        <ellipse cx={-52} cy={22} rx={16} ry={10} fill="#ee7a70" opacity=".28" /><ellipse cx={52} cy={22} rx={16} ry={10} fill="#ee7a70" opacity=".28" />
        <path d="M-8 25Q0 21 8 25Q5 34 0 35Q-5 34 -8 25z" fill="#a34f52" />
        <Beast eye={eye} mouth={mouth} s={s} lx={lx} ly={ly} lid={c} />
        <path d="M-56 38L-100 30M-56 46L-98 52M56 38L100 30M56 46L98 52" stroke="#5a3328" strokeWidth={1.8} opacity=".55" />
        {glasses && <g fill="#d6eef5" fillOpacity=".22" stroke="#2a1c26" strokeWidth={5}><circle cx={-37} r={27} /><circle cx={37} r={27} /><path d="M-10 -2Q0 -7 10 -2" fill="none" /></g>}
      </g>
    </g>
  );
};
/** Oyen. pose jalan/berdiri = badan samping empat kaki; duduk = badan pir. Asal di kaki, tinggi +-265 */
export const Cat: React.FC<{ x: number; y: number; z?: number; s: number; eye?: Eye; mouth?: Mouth; lx?: number; ly?: number; tilt?: number; wet?: number; glasses?: boolean; paw?: V2; held?: React.ReactNode; turn?: number; pose?: "stand" | "walk" | "sit"; flip?: boolean }> = (p) => {
  const { s, eye = "open", mouth = "smile", wet = 0, tilt = 0, turn = 0, pose = "sit", flip } = p;
  const c = wet ? "#a8622e" : "#e39a52", d = wet ? "#70391a" : "#b8642c", cr = wet ? "#cfae8c" : "#fbeedb", o = "#5a3328";
  const f = flip ? -1 : 1, walk = pose === "walk", ph = s * 12, sw = Math.sin(s * 3.4) * 10, br = Math.sin(s * 3) * 2;
  const tail = (x: number, y: number) => { const q = `M${x} ${y}C${x + 46} ${y + 4} ${x + 56} ${y - 40} ${x + 40 + sw * 0.5} ${y - 68}S${x + 46 + sw} ${y - 104} ${x + 62 + sw} ${y - 112}`; return <g fill="none" strokeLinecap="round"><path d={q} stroke={o} strokeWidth={21} /><path d={q} stroke={c} strokeWidth={16.5} /><path d={q} stroke={d} strokeWidth={16.5} strokeDasharray="9 19" strokeLinecap="butt" opacity=".75" /></g>; };
  const leg = (x: number, i: number, back: boolean) => { const q = walk ? Math.sin(ph + i * Math.PI) * 22 : 0, up = walk ? Math.max(0, Math.cos(ph + i * Math.PI)) * 10 : 0; return <g key={x} transform={`translate(${x} -52) rotate(${-q})`}><S d={rr(-13, -14, 26, 66 - up, 10)} f={c} st={o} sh="side" />{back && <path d={rr(-13, -14, 26, 60, 10)} fill="#5a2438" opacity=".25" />}<S d={rr(-15, 36 - up, 30, 16, 8)} f={cr} st={o} /></g>; };
  const head = { s, eye, mouth, lx: (p.lx ?? 0) * f, ly: p.ly ?? 0, wet, turn: turn * f, glasses: p.glasses };
  return (
    <g transform={`translate(${p.x} ${p.y}) scale(${(p.z ?? 1) * f} ${p.z ?? 1})`}>
      <path d={flip ? "M-20 6Q80 0 250 74Q280 96 220 98Q80 60 -70 12z" : "M-40 6Q-90 2 -200 60Q-240 92 -170 92Q-20 70 130 12z"} fill="#3a1c22" opacity=".18" />
      <ellipse cx={pose === "sit" ? 4 : 50} cy={3} rx={pose === "sit" ? 84 : 118} ry={12} fill="url(#shadow)" />
      {pose === "sit" ? <>
        {tail(48, -24)}
        <S d="M-46 -128C-66 -80 -84 -14 -50 -2C-20 4 34 4 60 -4C88 -30 66 -90 46 -128z" f={c} st={o} sh="pearlbox" />
        <path d="M-26 -110C-46 -60 -44 -14 -8 -8C26 -8 36 -50 26 -110z" fill={cr} opacity=".95" />
        <path d="M66 -70L46 -66M73 -48L51 -46M72 -26L52 -28" stroke={d} strokeWidth={8} strokeLinecap="round" />
        <S d={rr(-46, -34, 34, 36, 13)} f={cr} st={o} /><S d={rr(-2, -34, 34, 36, 13)} f={cr} st={o} />
        {!p.paw && <><Limb a={[-42, -96]} m={[-58, -58]} b={[-18, -58]} c={c} w={21} /><Limb a={[42, -96]} m={[56, -56]} b={[12, -56]} c={c} w={21} /><S d={el(-16, -57, 13, 12)} f={cr} st={o} /><S d={el(12, -55, 13, 12)} f={cr} st={o} /></>}
        <g transform={`translate(0 ${-186 + br}) rotate(${tilt})`}><CatHead {...head} /></g>
        {p.paw && <><Limb a={[-42, -96]} m={[-58, -58]} b={[-18, -58]} c={c} w={21} /><S d={el(-16, -57, 13, 12)} f={cr} st={o} /><Limb a={[42, -96]} m={[70, -84]} b={p.paw} c={c} w={21} /><g transform={`translate(${p.paw[0]} ${p.paw[1]})`}>{p.held}<S d={el(0, 0, 14)} f={cr} st={o} /></g></>}
      </> : <g transform={`translate(0 ${walk ? -Math.abs(Math.sin(ph)) * 5 : 0})`}>
        {tail(134, -96)}
        {leg(18, 1, true)}{leg(118, 0, true)}
        <S d="M-30 -112C-34 -156 40 -162 90 -154C142 -148 160 -118 152 -82C146 -44 110 -34 58 -36C2 -34 -26 -62 -30 -112z" f={c} st={o} sh="pearlbox" />
        <path d="M-14 -60C20 -36 90 -32 128 -48C100 -60 30 -74 -14 -60z" fill={cr} opacity=".85" />
        <g fill="none" stroke={d} strokeWidth={10} strokeLinecap="round"><path d="M70 -150Q76 -130 70 -112M98 -148Q106 -126 98 -106M125 -138Q132 -120 126 -100" /></g>
        {leg(-6, 0, false)}{leg(92, 1, false)}
        <g transform={`translate(-34 ${-166 + br}) rotate(${tilt + (walk ? Math.sin(ph) * 2.5 : 0)})`}><CatHead {...head} /></g>
      </g>}
    </g>
  );
};

/** botol foundation, titik asal di tengah bawah, tinggi 130 */
export const Bottle: React.FC<{ x?: number; y?: number; z?: number; c: string; r?: number }> = ({ x = 0, y = 0, z = 1, c, r = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${z})`}>
    <S d={rr(-17, -130, 34, 46, 7)} f="#3b2344" sh="side" />
    <S d={rr(-31, -86, 62, 86, 13)} f={c} sh="side" />
    <path d="M-20 -72v54" stroke="#fff" strokeOpacity=".7" strokeWidth={6} strokeLinecap="round" />
    <rect x={-12} y={-56} width={32} height={26} rx={4} fill="#fff" fillOpacity=".85" /><path d="M-5 -47h18M-5 -39h12" stroke={INK} strokeWidth={3} />
  </g>
);

export const Spark: React.FC<{ x: number; y: number; r: number; o?: number; c?: string }> = ({ x, y, r, o = 1, c = "#fff8c9" }) => (
  <path opacity={o} transform={`translate(${x} ${y}) scale(${r})`} d="M0 -1Q.12 -.12 1 0Q.12 .12 0 1Q-.12 .12 -1 0Q-.12 -.12 0 -1z" fill={c} />
);

/** tetes minyak lucu */
export const Oil: React.FC<{ x: number; y: number; z?: number; s: number; seed?: number; eye?: Eye; mouth?: Mouth; r?: number }> = ({ x, y, z = 1, s, seed = 2, eye = "happy", mouth = "grin", r = 0 }) => {
  const q = 1 + Math.sin(s * 9 + seed) * 0.05;
  return (
    <g transform={`translate(${x} ${y}) rotate(${r}) scale(${z * q} ${z / q})`}>
      <S d="M0 -78C14 -44 50 -22 50 14C50 46 28 62 0 62C-28 62 -50 46 -50 14C-50 -22 -14 -44 0 -78z" f="url(#gold)" st="#8a4a12" sh="ball" />
      <ellipse cx={-24} cy={-4} rx={8} ry={17} fill="#fff" opacity=".75" transform="rotate(22 -24 -4)" />
      <g transform="translate(2 8) scale(.46)"><Beast eye={eye} mouth={mouth} s={s + seed} lx={0} ly={0} lid="#ffc63b" /></g>
    </g>
  );
};
