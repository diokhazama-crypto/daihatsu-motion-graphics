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
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2f7fae" /><stop offset=".6" stopColor="#8fc9d6" /><stop offset="1" stopColor="#f6ebc0" /></linearGradient>
    <linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6b4a8f" /><stop offset=".45" stopColor="#d9708d" /><stop offset=".8" stopColor="#ffab6b" /><stop offset="1" stopColor="#ffd58c" /></linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#e79a7d" /><stop offset=".3" stopColor="#7c6fa6" /><stop offset="1" stopColor="#2f8c9e" /></linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff0a0" /><stop offset=".5" stopColor="#ffc63b" /><stop offset="1" stopColor="#ee8f1a" /></linearGradient>
    <linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6b3b46" /><stop offset=".5" stopColor="#46243a" /><stop offset="1" stopColor="#2c1530" /></linearGradient>
  </defs>
);

/** path berwarna + outline + bayangan */
export const S: React.FC<{ d: string; f: string; sh?: string; w?: number; st?: string; t?: string; o?: number }> = ({ d, f, sh = "down", w = 4, st = INK, t, o }) => (
  <g transform={t} opacity={o}>
    <path d={d} fill={f} />
    <path d={d} fill={`url(#${sh})`} stroke={w ? st : "none"} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" />
  </g>
);
export const rr = (x: number, y: number, w: number, h: number, r = 8) =>
  `M${x + r} ${y}h${w - 2 * r}q${r} 0 ${r} ${r}v${h - 2 * r}q0 ${r} ${-r} ${r}h${-(w - 2 * r)}q${-r} 0 ${-r} ${-r}v${-(h - 2 * r)}q0 ${-r} ${r} ${-r}z`;
export const el = (cx: number, cy: number, rx: number, ry = rx) => `M${cx - rx} ${cy}a${rx} ${ry} 0 1 0 ${2 * rx} 0a${rx} ${ry} 0 1 0 ${-2 * rx} 0z`;

export type Eye = "open" | "happy" | "wide" | "half" | "worry" | "angry" | "shut";
export type Mouth = "smile" | "grin" | "o" | "flat" | "sad" | "wave" | "smirk";

const blinkAt = (s: number, seed: number) => ((s + seed * 0.7) % 2.7) < 0.11;

const Face: React.FC<{ eye: Eye; mouth: Mouth; s: number; seed: number; lx?: number; ly?: number; gap: number; er: number; iris: string; my: number; lid?: string }> = ({ lid = SKIN, eye, mouth, s, seed, lx = 0, ly = 0, gap, er, iris, my }) => {
  const b = eye !== "wide" && eye !== "happy" && eye !== "shut" && blinkAt(s, seed);
  const one = (sd: number) => {
    const x = sd * gap;
    const curve = eye === "happy" ? -er * 0.95 : er * 0.6;
    const brow = { open: [0, 0], happy: [-3, 4], wide: [-9, 9], half: [7, -3], worry: [-3, 17], angry: [5, -16], shut: [2, 5] }[eye];
    const r = eye === "wide" ? er * 1.18 : er;
    return (
      <g key={sd} transform={`translate(${x} 0)`}>
        <path d={`M${-er} ${-er * 1.7}Q0 ${-er * 2.15} ${er} ${-er * 1.7}`} transform={`translate(0 ${brow[0]}) rotate(${sd * brow[1]} 0 ${-er * 1.8})`} stroke={INK} strokeWidth={er * 0.3} fill="none" strokeLinecap="round" />
        {b || eye === "happy" || eye === "shut" ? (
          <path d={`M${-er * 0.8} ${er * 0.2}Q0 ${(b ? er * 0.6 : curve) + er * 0.1} ${er * 0.8} ${er * 0.2}`} stroke={INK} strokeWidth={er * 0.2} fill="none" strokeLinecap="round" />
        ) : (
          <g>
            <ellipse rx={r * 0.9} ry={r} fill="#fff" stroke={INK} strokeWidth={er * 0.14} />
            <g transform={`translate(${lx * er * 0.3} ${ly * er * 0.3})`}>
              <circle r={eye === "wide" ? r * 0.42 : r * 0.68} fill={iris} />
              <circle r={eye === "wide" ? r * 0.26 : r * 0.42} fill="#1c0e1e" />
              <circle cx={-r * 0.2} cy={-r * 0.25} r={r * 0.2} fill="#fff" />
              <circle cx={r * 0.24} cy={r * 0.26} r={r * 0.1} fill="#fff" />
            </g>
            <path d={`M${-r * 0.95} ${-r * 0.35}Q0 ${-r * 1.4} ${r * 0.95} ${-r * 0.35}`} stroke={INK} strokeWidth={er * 0.26} fill="none" strokeLinecap="round" />
            {eye === "half" && <path d={`M${-r * 0.95} 0A${r * 0.95} ${r * 1.05} 0 0 1 ${r * 0.95} 0z`} fill={lid} stroke={INK} strokeWidth={er * 0.16} strokeLinejoin="round" />}
            {seed === 1 && <path d={`M${sd * r * 0.92} ${-r * 0.4}l${sd * er * 0.35} ${-er * 0.25}`} stroke={INK} strokeWidth={er * 0.2} strokeLinecap="round" />}
          </g>
        )}
      </g>
    );
  };
  const m = er * 0.75, mw = er * 0.2;
  return (
    <g>
      {eye === "half" ? <g><g>{one(-1)}{one(1)}</g></g> : <>{one(-1)}{one(1)}</>}
      <g transform={`translate(0 ${my})`} stroke={INK} strokeWidth={mw} strokeLinecap="round" strokeLinejoin="round" fill="none">
        {mouth === "smile" && <path d={`M${-m} 0Q0 ${m * 1.1} ${m} 0`} />}
        {mouth === "smirk" && <path d={`M${-m * 0.7} ${m * 0.3}Q${m * 0.3} ${m * 0.8} ${m} ${-m * 0.2}`} />}
        {mouth === "flat" && <path d={`M${-m * 0.8} ${m * 0.2}h${m * 1.6}`} />}
        {mouth === "sad" && <path d={`M${-m * 0.8} ${m * 0.6}Q0 ${-m * 0.5} ${m * 0.8} ${m * 0.6}`} />}
        {mouth === "wave" && <path d={`M${-m} ${m * 0.2}q${m * 0.25} ${-m * 0.6} ${m * 0.5} 0t${m * 0.5} 0t${m * 0.5} 0t${m * 0.5} 0`} />}
        {mouth === "o" && <ellipse cy={m * 0.3} rx={m * 0.55} ry={m * 0.8} fill="#8e2c3f" />}
        {mouth === "grin" && <g><path d={`M${-m * 1.15} ${-m * 0.1}Q0 ${m * 0.2} ${m * 1.15} ${-m * 0.1}Q${m * 0.8} ${m * 1.3} 0 ${m * 1.3}Q${-m * 0.8} ${m * 1.3} ${-m * 1.15} ${-m * 0.1}z`} fill="#8e2c3f" /><path d={`M${-m * 0.5} ${m * 1.05}Q0 ${m * 0.55} ${m * 0.5} ${m * 1.05}`} stroke="none" fill="#ff8a93" /></g>}
      </g>
    </g>
  );
};

type V2 = [number, number];
/** lengan/kaki: garis berisi dengan outline */
export const Limb: React.FC<{ a: V2; m: V2; b: V2; c?: string; w?: number }> = ({ a, m, b, c = SKIN, w = 17 }) => {
  const d = `M${a}Q${m} ${b}`;
  return (
    <g fill="none" strokeLinecap="round">
      <path d={d} stroke={INK} strokeWidth={w + 7} />
      <path d={d} stroke={c} strokeWidth={w} />
      <path d={d} stroke="#5a2050" strokeOpacity=".16" strokeWidth={w * 0.4} transform={`translate(${w * 0.25} ${w * 0.1})`} />
    </g>
  );
};

export type GirlP = {
  x: number; y: number; z?: number; s: number; face?: string; eye?: Eye; mouth?: Mouth; lx?: number; ly?: number;
  hl?: V2; hr?: V2; legs?: "stand" | "walk" | "sit"; tilt?: number; turn?: number; dull?: number; shine?: number; flip?: boolean;
  held?: React.ReactNode; heldL?: React.ReactNode; sweat?: number; glow?: string;
};
/** Rara. Titik asal di telapak kaki; tinggi +-480 */
export const Girl: React.FC<GirlP> = (p) => {
  const { s, face = "#f7d3ad", eye = "open", mouth = "smile", hl = [-78, -118], hr = [78, -118], legs = "stand", tilt = 0, turn = 0, dull = 0, shine = 0 } = p;
  const w = legs === "walk" ? Math.sin(s * 11) : 0;
  const bob = legs === "walk" ? -Math.abs(Math.cos(s * 11)) * 9 : Math.sin(s * 2.6) * 2.5;
  const dy = legs === "sit" ? 78 : 0;
  const shoe = (x: number, y: number, r = 0) => <S d="M-17 4Q-19 -17 2 -17Q27 -14 27 4z" f="#f05a7e" t={`translate(${x} ${y}) rotate(${r})`} />;
  const hd = `translate(0 ${-312}) rotate(${tilt + Math.sin(s * 1.9) * 1.2})`;
  const elbow = (sx: number, h: V2): V2 => [(sx + h[0]) / 2 + Math.sign(sx) * 30, (-205 + h[1]) / 2 + 26];
  return (
    <g transform={`translate(${p.x} ${p.y}) scale(${(p.z ?? 1) * (p.flip ? -1 : 1)} ${p.z ?? 1})`}>
      <ellipse cx={8} cy={legs === "sit" ? 6 : 4} rx={legs === "sit" ? 135 : 100} ry={18} fill="url(#shadow)" />
      {legs !== "sit" && <>
        <Limb a={[-24, -92]} m={[-26 + w * 12, -50]} b={[-26 + w * 34, -12 - Math.max(0, w) * 14]} />{shoe(-27 + w * 34, -2 - Math.max(0, w) * 14, w * -14)}
        <Limb a={[24, -92]} m={[26 - w * 12, -50]} b={[24 - w * 34, -12 - Math.max(0, -w) * 14]} />{shoe(24 - w * 34, -2 - Math.max(0, -w) * 14, w * 14)}
      </>}
      <g transform={`translate(0 ${dy + bob})`}>
        {/* rambut belakang */}
        <g transform={hd}>
          <S d="M-122 -20C-128 -130 128 -130 122 -20C128 40 146 92 116 118C70 138 -70 138 -116 118C-146 92 -128 40 -122 -20z" f="url(#hair)" sh="side" />
        </g>
        <S d="M-17 -240h34v40h-34z" f={SKIN} />
        <S d="M-42 -218Q0 -204 42 -218Q62 -210 64 -180L62 -120L-62 -120L-64 -180Q-62 -210 -42 -218z" f="#ffe2a3" />
        <S d="M-46 -172Q0 -160 46 -172L64 -112Q70 -78 44 -76L-44 -76Q-70 -78 -64 -112z" f="#4b7fc4" />
        <path d="M-42 -170L-36 -214M42 -170L36 -214" stroke={INK} strokeWidth={17} /><path d="M-42 -170L-36 -214M42 -170L36 -214" stroke="#4b7fc4" strokeWidth={10} />
        <S d={rr(-24, -142, 48, 36, 9)} f="#5f95d8" w={3} />
        <circle cx={-41} cy={-168} r={5.5} fill="#ffd25e" stroke={INK} strokeWidth={2.5} /><circle cx={41} cy={-168} r={5.5} fill="#ffd25e" stroke={INK} strokeWidth={2.5} />
        {legs === "sit" && <>
          <Limb a={[-34, -88]} m={[-70, -150]} b={[-52, -82]} c="#4b7fc4" w={27} />{shoe(-60, -72)}
          <Limb a={[34, -88]} m={[80, -150]} b={[62, -82]} c="#4b7fc4" w={27} />{shoe(56, -72)}
        </>}
        <g transform={hd}>
          {/* telinga pakai warna kulit asli: beda warna jadi kelihatan */}
          <S d={el(-107, 10, 17, 22)} f={SKIN} /><S d={el(107, 10, 17, 22)} f={SKIN} />
          <circle cx={-110} cy={37} r={6} fill="#ffd25e" stroke={INK} strokeWidth={2.5} /><circle cx={110} cy={37} r={6} fill="#ffd25e" stroke={INK} strokeWidth={2.5} />
          <S d="M-106 -6C-108 -112 108 -112 106 -6C108 62 58 104 0 106C-58 104 -108 62 -106 -6z" f={face} sh="ball" />
          {dull > 0 && <g opacity={dull} fill="#6b4a3c">
            <ellipse cx={-62} cy={40} rx={30} ry={20} opacity=".26" /><ellipse cx={52} cy={56} rx={36} ry={18} opacity=".24" /><ellipse cx={4} cy={-34} rx={40} ry={14} opacity=".2" />
            <ellipse cx={turn * 18 - 42} cy={34} rx={24} ry={7} opacity=".35" /><ellipse cx={turn * 18 + 42} cy={34} rx={24} ry={7} opacity=".35" />
          </g>}
          <g transform={`translate(${turn * 18} 10)`}>
            <ellipse cx={-62} cy={34} rx={27} ry={19} fill="url(#blush)" /><ellipse cx={62} cy={34} rx={27} ry={19} fill="url(#blush)" />
            <Face eye={eye} mouth={mouth} s={s} seed={1} lx={p.lx} ly={p.ly} gap={42} er={21} iris="#7a4326" my={53} />
            <path d="M-4 27Q2 32 7 27" stroke="#9a4a40" strokeWidth={4} fill="none" strokeLinecap="round" />
          </g>
          {shine > 0 && <g opacity={shine} fill="#fffbe0"><ellipse cx={-54} cy={-18} rx={8} ry={16} transform="rotate(25 -54 -18)" /><ellipse cx={turn * 18 + 2} cy={24} rx={5} ry={11} /><ellipse cx={74} cy={42} rx={7} ry={13} transform="rotate(-25 74 42)" /></g>}
          {/* poni */}
          <S d="M-116 4C-134 -140 134 -140 116 4C108 -22 98 -44 78 -58C66 -44 40 -34 14 -36C26 -44 32 -52 34 -62C4 -34 -52 -28 -86 -40C-100 -28 -110 -14 -116 4z" f="url(#hair)" sh="side" />
          <path d="M-86 -58C-62 -82 -24 -88 10 -84" stroke="#c98a92" strokeOpacity=".65" strokeWidth={8} fill="none" strokeLinecap="round" />
          <S d="M0 0C-34 -28 -40 14 0 4C40 14 34 -28 0 0z" f="#f05a7e" t="translate(76 -84) rotate(24)" /><circle cx={76} cy={-83} r={8} fill="#ff96ac" stroke={INK} strokeWidth={3} />
          {!!p.sweat && <g opacity={p.sweat}><path d={`M96 ${-52 + ((s * 30) % 26)}q-14 24 0 27q15 -3 0 -27z`} fill="#8fe0f5" stroke="#3b8fb5" strokeWidth={3} /></g>}
        </g>
        {/* tangan di depan */}
        {([[-1, hl, p.heldL], [1, hr, p.held]] as [number, V2, React.ReactNode][]).map(([sd, h, held]) => (
          <g key={sd}>
            <Limb a={[sd * 56, -196]} m={elbow(sd * 56, h)} b={h} />
            <S d={el(sd * 55, -193, 18, 16)} f="#ffe2a3" />
            <g transform={`translate(${h[0]} ${h[1]})`}>{held}<circle r={14} fill={SKIN} stroke={INK} strokeWidth={4} /></g>
          </g>
        ))}
      </g>
    </g>
  );
};

/** Oyen si kucing. Titik asal di kaki, tinggi +-230 */
export const Cat: React.FC<{ x: number; y: number; z?: number; s: number; eye?: Eye; mouth?: Mouth; lx?: number; ly?: number; tilt?: number; wet?: number; glasses?: boolean; paw?: V2; held?: React.ReactNode; turn?: number }> = (p) => {
  const { s, eye = "open", mouth = "smile", wet = 0, tilt = 0, turn = 0 } = p;
  const c = wet ? "#c4651d" : "#f59a3e", d = wet ? "#8f4312" : "#d8701c", cream = wet ? "#e0b88a" : "#fff0d6";
  const tail = Math.sin(s * 4) * 16;
  return (
    <g transform={`translate(${p.x} ${p.y}) scale(${p.z ?? 1})`}>
      <ellipse cx={6} cy={2} rx={86} ry={14} fill="url(#shadow)" />
      <g fill="none" strokeLinecap="round"><path d={`M46 -24Q104 -20 98 -70Q${94} -96 ${112 + tail} -112`} stroke={INK} strokeWidth={27} /><path d={`M46 -24Q104 -20 98 -70Q${94} -96 ${112 + tail} -112`} stroke={c} strokeWidth={20} /></g>
      <S d="M-40 -104C-66 -60 -66 -4 -44 0L44 0C66 -4 66 -60 40 -104z" f={c} />
      <path d="M-26 -84C-38 -40 -30 -8 0 -8C30 -8 38 -40 26 -84z" fill={cream} />
      <S d={el(-26, -6, 21, 13)} f={cream} /><S d={el(26, -6, 21, 13)} f={cream} />
      <path d="M52 -62l-14 4M56 -42l-15 2M-52 -62l14 4M-56 -42l15 2" stroke={d} strokeWidth={8} strokeLinecap="round" />
      <g transform={`translate(0 ${-150 + Math.sin(s * 3) * 2}) rotate(${tilt})`}>
        <S d="M-84 -14L-78 -92Q-72 -98 -30 -58z" f={c} /><path d="M-70 -42L-68 -74L-46 -54z" fill="#ff9aa2" />
        <S d="M84 -14L78 -92Q72 -98 30 -58z" f={c} /><path d="M70 -42L68 -74L46 -54z" fill="#ff9aa2" />
        <S d="M-92 0C-92 -84 92 -84 92 0C92 56 48 70 0 70C-48 70 -92 56 -92 0z" f={c} sh="ball" />
        <path d="M0 -60v24M-24 -56l5 20M24 -56l-5 20M-88 4l22 3M-84 24l20 -2M88 4l-22 3M84 24l-20 -2" stroke={d} strokeWidth={9} strokeLinecap="round" />
        <g transform={`translate(${turn * 14} 0)`}>
          <ellipse cx={0} cy={38} rx={40} ry={26} fill={cream} />
          <path d="M-8 22h16l-8 9z" fill="#ef6f7c" stroke={INK} strokeWidth={2.5} strokeLinejoin="round" />
          <Face eye={eye} mouth={mouth} s={s} seed={2} lx={p.lx} ly={p.ly} gap={40} er={19} iris="#5f9a3a" my={40} lid={c} />
          {p.glasses && <g fill="#bfe8ff" fillOpacity=".25" stroke={INK} strokeWidth={6}><circle cx={-40} r={30} /><circle cx={40} r={30} /><path d="M-10 -3h20" /></g>}
          <g stroke={INK} strokeWidth={2.5} strokeOpacity=".6"><path d="M-48 38l-44 -5M-48 45l-42 7M48 38l44 -5M48 45l42 7" /></g>
        </g>
      </g>
      {p.paw && <g><Limb a={[42, -86]} m={[78, -70]} b={p.paw} c={c} w={24} /><g transform={`translate(${p.paw[0]} ${p.paw[1]})`}>{p.held}<circle r={16} fill={cream} stroke={INK} strokeWidth={4} /></g></g>}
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
      <g transform="translate(2 10)"><Face eye={eye} mouth={mouth} s={s} seed={seed} gap={18} er={10} iris="#5b2b12" my={19} /></g>
    </g>
  );
};
