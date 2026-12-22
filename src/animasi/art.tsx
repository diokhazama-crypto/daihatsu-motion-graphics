import React from "react";
import { Easing, interpolate, random } from "remotion";

// Semua gambar = SVG dari kode. Satuan waktu: detik (t).
export const C = {
  ink: "#1F2542", red: "#D7001B", cream: "#FFF8EF", yellow: "#FFC445", teal: "#2A9D8F",
  sky: "#CFE9F7", skin: "#F6C79C", skinD: "#E9A878", shirt: "#F7B733", apron: "#33508C", money: "#7ED6A5",
};
export const SANS = "Montserrat, Arial, sans-serif";
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const ramp = (t: number, a: number, b: number, e = Easing.inOut(Easing.cubic)) =>
  interpolate(t, [a, b], [0, 1], { ...cl, easing: e });
export const pop = (t: number, a: number, d = 0.45) => ramp(t, a, a + d, Easing.out(Easing.back(1.9)));
export const out = (t: number, a: number, d = 0.6) => ramp(t, a, a + d, Easing.out(Easing.poly(4)));
const L = { stroke: C.ink, strokeWidth: 6, strokeLinejoin: "round", strokeLinecap: "round" } as const;

export const Defs: React.FC = () => (
  <defs>
    <linearGradient id="gSkin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFDDB9" /><stop offset="1" stopColor="#F0B384" /></linearGradient>
    <linearGradient id="gHair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#4A3230" /><stop offset="1" stopColor="#241823" /></linearGradient>
    <linearGradient id="gShirt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFD065" /><stop offset="1" stopColor="#F2A42A" /></linearGradient>
    <linearGradient id="gApron" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#4568AE" /><stop offset="1" stopColor="#2A4279" /></linearGradient>
    <linearGradient id="gBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFFFFF" /><stop offset=".5" stopColor="#E6EBF3" /><stop offset="1" stopColor="#B7C1D3" /></linearGradient>
    <linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#5B7FA8" /><stop offset="1" stopColor="#22344F" /></linearGradient>
    <linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#BFE3F7" /><stop offset="1" stopColor="#FFF3DC" /></linearGradient>
    <linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1E2853" /><stop offset="1" stopColor="#6A5C93" /></linearGradient>
    <linearGradient id="gWallet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#B5713F" /><stop offset="1" stopColor="#7A4526" /></linearGradient>
    <linearGradient id="gMetal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#8E9AB0" /><stop offset=".4" stopColor="#F4F7FB" /><stop offset="1" stopColor="#8794AB" /></linearGradient>
    <radialGradient id="gGlow"><stop offset="0" stopColor="#FFF6CF" /><stop offset="1" stopColor="#FFE08A" stopOpacity="0" /></radialGradient>
    <radialGradient id="gFire"><stop offset="0" stopColor="#FFF3B0" /><stop offset=".5" stopColor="#FF9F1C" /><stop offset="1" stopColor="#E8323C" stopOpacity="0" /></radialGradient>
    <radialGradient id="gBlush"><stop offset="0" stopColor="#F2705E" stopOpacity=".55" /><stop offset="1" stopColor="#F2705E" stopOpacity="0" /></radialGradient>
  </defs>
);

export const T: React.FC<{ x: number; y: number; s: number; c?: string; w?: number; a?: "start" | "middle" | "end"; children: React.ReactNode }> = ({ x, y, s, c = C.ink, w = 800, a = "middle", children }) => (
  <text x={x} y={y} fontSize={s} fill={c} fontFamily={SANS} fontWeight={w} textAnchor={a} dominantBaseline="central">{children}</text>
);
export const G: React.FC<{ x?: number; y?: number; s?: number; sx?: number; r?: number; o?: number; children: React.ReactNode }> = ({ x = 0, y = 0, s = 1, sx, r = 0, o = 1, children }) =>
  o <= 0 || s <= 0 ? null : <g opacity={o} transform={`translate(${x} ${y}) rotate(${r}) scale(${sx ?? s} ${s})`}>{children}</g>;

export const Pill: React.FC<{ x: number; y: number; k: number; text: string; c?: string; s?: number; tc?: string }> = ({ x, y, k, text, c = C.ink, s = 34, tc = "#fff" }) => {
  const w = text.length * s * 0.68 + s * 1.9, h = s * 2;
  return (
    <G x={x} y={y} s={k} o={Math.min(1, k * 2)}>
      <rect x={-w / 2} y={-h / 2 + 7} width={w} height={h} rx={h / 2} fill={C.ink} opacity=".16" />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={c} stroke="#fff" strokeWidth="4" />
      <T x={0} y={1} s={s} c={tc}>{text}</T>
    </G>
  );
};

// ------------------------------------------------------------ tokoh
const Arm: React.FC<{ s: [number, number]; h: [number, number]; side: number; open?: boolean; r?: number }> = ({ s, h, side, open, r = 0 }) => {
  const len = 122;
  const dx = h[0] - s[0], dy = h[1] - s[1];
  const d = Math.min(Math.hypot(dx, dy), len * 2 - 1) || 1;
  const up = Math.sqrt(len * len - (d / 2) ** 2);
  const ux = dx / Math.hypot(dx, dy), uy = dy / Math.hypot(dx, dy);
  const hx = s[0] + ux * d, hy = s[1] + uy * d;
  let n: [number, number] = [-uy, ux];
  if (n[0] * side < 0) n = [-n[0], -n[1]]; // siku selalu ke luar
  const e = [s[0] + (ux * d) / 2 + n[0] * up, s[1] + (uy * d) / 2 + n[1] * up];
  const path = `M${s[0]} ${s[1]} L${e[0]} ${e[1]} L${hx} ${hy}`;
  const m = [s[0] + (e[0] - s[0]) * 0.72, s[1] + (e[1] - s[1]) * 0.72];
  const ang = (Math.atan2(hy - e[1], hx - e[0]) * 180) / Math.PI + 90 + r;
  const fingers = open ? [-22, -8, 7, 21] : [-15, -5, 5, 15];
  return (
    <g fill="none" strokeLinejoin="round" strokeLinecap="round">
      <path d={path} stroke={C.ink} strokeWidth="56" />
      <path d={path} stroke={C.skin} strokeWidth="44" />
      <path d={`M${s[0]} ${s[1]} L${m[0]} ${m[1]}`} stroke={C.ink} strokeWidth="76" />
      <path d={`M${s[0]} ${s[1]} L${m[0]} ${m[1]}`} stroke={C.shirt} strokeWidth="64" />
      <g transform={`translate(${hx} ${hy}) rotate(${ang})`}>
        {[C.ink, C.skin].map((c, i) => (
          <g key={c} stroke={c} fill={c}>
            {fingers.map((a, j) => <path key={a} d={`M${j * 11 - 17} -10 l${Math.sin((a * Math.PI) / 180) * 34} ${-34 - (j % 3 ? 8 : 0)}`} strokeWidth={i ? 13 : 23} />)}
            <path d={`M${-side * 20} 4 l${-side * 22} ${open ? -20 : -12}`} strokeWidth={i ? 14 : 24} />
            <circle r={i ? 25 : 30} strokeWidth="0" />
          </g>
        ))}
      </g>
    </g>
  );
};

export type Mood = "happy" | "worry" | "shock" | "flat";
export const Person: React.FC<{
  t: number; mood?: Mood; look?: [number, number]; talk?: boolean; l?: [number, number]; r?: [number, number]; lOpen?: boolean; rOpen?: boolean; rRot?: number; sweat?: boolean; prop?: React.ReactNode; legs?: boolean;
}> = ({ t, mood = "happy", look = [0, 0], talk, l = [-150, 215], r = [150, 215], lOpen, rOpen, rRot, sweat, prop, legs = true }) => {
  const br = Math.sin(t * 2.6) * 4;
  const bl = (t + 0.8) % 2.7;
  const lid = bl < 0.16 ? Math.abs(bl - 0.08) / 0.08 : 1;
  const tilt = Math.sin(t * 1.5) * 2.2 + (mood === "worry" ? -3 : 0);
  const open = talk ? 0.35 + 0.65 * Math.abs(Math.sin(t * 13) * Math.cos(t * 5.3)) : 0;
  const eyeR = mood === "shock" ? 1.14 : 1;
  const brow = mood === "worry" ? 16 : mood === "shock" ? 5 : mood === "flat" ? 0 : 3;
  const by = mood === "shock" ? -24 : 0;
  return (
    <g>
      {legs && (
        <g>
          {[-52, 52].map((x) => (
            <g key={x}>
              <path d={`M${x - 38} 225 h76 l-6 205 h-64 z`} fill="#4B5578" {...L} />
              <path d={`M${x - 36} 428 h66 q30 6 30 36 h-100 z`} fill="#fff" {...L} />
              <path d={`M${x - 38} 462 h100`} {...L} stroke={C.red} strokeWidth="9" />
            </g>
          ))}
        </g>
      )}
      <g transform={`translate(0 ${br * 0.5})`}>
        <rect x="-32" y="-75" width="64" height="80" fill={C.skinD} {...L} />
        <path d="M-60 -28 Q-138 -20 -142 50 L-118 245 Q0 268 118 245 L142 50 Q138 -20 60 -28 Q0 22 -60 -28Z" fill="url(#gShirt)" {...L} />
        <path d="M-74 -26 L-66 70 M74 -26 L66 70" stroke={C.ink} strokeWidth="24" />
        <path d="M-74 -26 L-66 70 M74 -26 L66 70" stroke={C.apron} strokeWidth="13" />
        <path d="M-80 66 Q0 84 80 66 L112 250 Q0 276 -112 250Z" fill="url(#gApron)" {...L} />
        <path d="M-50 150 h100 v48 q-50 20 -100 0z" fill="#5B7EC4" {...L} strokeWidth="4" />
        {/* handuk leher khas pedagang */}
        <path d="M-66 -40 Q0 26 66 -40 L88 -20 Q50 40 34 34 L40 108 L4 108 L0 34 Q-60 30 -88 -18Z" fill="#fff" {...L} />
        <path d="M6 88 h34 M5 76 h34" stroke={C.red} strokeWidth="5" />
      </g>
      {/* kepala */}
      <g transform={`translate(0 ${br}) rotate(${tilt} 0 -60)`}>
        <ellipse cx="-152" cy="-200" rx="27" ry="34" fill={C.skin} {...L} />
        <ellipse cx="152" cy="-200" rx="27" ry="34" fill={C.skin} {...L} />
        <path d="M-150 -235 Q-150 -375 0 -375 Q150 -375 150 -235 Q152 -130 92 -78 Q0 -26 -92 -78 Q-152 -130 -150 -235Z" fill="url(#gSkin)" {...L} />
        <path d="M-160 -212 Q-186 -352 -98 -400 Q-62 -432 -6 -418 Q88 -442 140 -376 Q184 -318 160 -212 Q144 -232 138 -284 Q86 -286 50 -326 Q-20 -272 -128 -290 Q-146 -248 -160 -212Z" fill="url(#gHair)" {...L} />
        <path d="M-108 -372 Q-60 -404 -8 -392 M40 -394 Q96 -398 126 -356" fill="none" stroke="#8A655B" strokeWidth="7" strokeLinecap="round" opacity=".7" />
        <circle cx="-92" cy="-150" r="40" fill="url(#gBlush)" /><circle cx="92" cy="-150" r="40" fill="url(#gBlush)" />
        {[-1, 1].map((k) => (
          <g key={k}>
            <g transform={`translate(${k * 62} -205) scale(${eyeR} ${eyeR * Math.max(0.06, lid)})`}>
              <ellipse rx="31" ry="38" fill="#fff" {...L} />
              <g transform={`translate(${look[0] * 11} ${look[1] * 12})`}>
                <ellipse rx="21" ry="26" fill="#3A2433" /><ellipse cy="9" rx="13" ry="12" fill="#8A5A48" /><circle cx="-7" cy="-10" r="8" fill="#fff" /><circle cx="8" cy="7" r="4" fill="#fff" />
              </g>
            </g>
            <path d={`M${k * 32} ${-262 - brow + by} Q${k * 62} ${-286 + by} ${k * 94} ${-260 + brow + by}`} fill="none" stroke="#2D1D24" strokeWidth="12" strokeLinecap="round" />
          </g>
        ))}
        <path d="M-7 -158 Q2 -146 11 -158" fill="none" stroke="#C57E55" strokeWidth="6" strokeLinecap="round" />
        {mood === "shock" ? (
          <ellipse cx="0" cy="-104" rx="17" ry={20 + open * 6} fill="#7A1F2B" {...L} strokeWidth="5" />
        ) : talk ? (
          <g><path d={`M-34 -120 Q0 ${mood === "happy" ? -110 : -126} 34 -120 Q26 ${-104 + open * 26} 0 ${-102 + open * 28} Q-26 ${-104 + open * 26} -34 -120Z`} fill="#8C2333" {...L} strokeWidth="5" /><path d="M-22 -115 Q0 -108 22 -115" stroke="#fff" strokeWidth="7" fill="none" strokeLinecap="round" /></g>
        ) : mood === "happy" ? (
          <path d="M-40 -124 Q0 -108 40 -124 Q30 -80 0 -78 Q-30 -80 -40 -124Z" fill="#8C2333" {...L} strokeWidth="5" />
        ) : (
          <path d={mood === "worry" ? "M-26 -98 Q0 -118 26 -98" : "M-22 -106 h44"} fill="none" {...L} />
        )}
        {sweat && [0, 0.5].map((o) => { const p = (t * 0.8 + o) % 1; return <path key={o} d="M0 -16 Q14 6 0 12 Q-14 6 0 -16Z" fill="#7CC8EE" stroke={C.ink} strokeWidth="4" opacity={1 - p} transform={`translate(${o ? -172 : 172} ${-310 + p * 80})`} />; })}
      </g>
      {prop}
      <g transform={`translate(0 ${br * 0.5})`}>
        <Arm s={[-122, 22]} h={l} side={-1} open={lOpen} />
        <Arm s={[122, 22]} h={r} side={1} open={rOpen} r={rRot} />
      </g>
    </g>
  );
};

// ------------------------------------------------------------ muatan (titik 0,0 = tengah bawah)
export const Box: React.FC = () => (<g><rect x="-52" y="-84" width="104" height="84" rx="5" fill="#D9A066" {...L} /><rect x="-13" y="-84" width="26" height="84" fill="#F0C592" /><path d="M24 -18 h18 M24 -28 h18" stroke={C.ink} strokeWidth="4" /></g>);
export const Rice: React.FC = () => (<g><path d="M-46 -4 Q-58 -60 -42 -112 L-50 -128 H50 L42 -112 Q58 -60 46 -4 Q0 8 -46 -4Z" fill="#FFFDF6" {...L} /><path d="M-51 -84 H51 V-40 H-51Z" fill={C.red} /><T x={0} y={-62} s={25} c="#fff">BERAS</T></g>);
export const Veg: React.FC = () => (<g>{[-42, -14, 16, 42].map((x, i) => (<g key={x}><circle cx={x} cy={-64 - (i % 2) * 10} r="25" fill={i % 2 ? "#5DB35A" : "#8CCB5E"} {...L} strokeWidth="5" /><path d={`M${x - 10} ${-66 - (i % 2) * 10} q10 -12 20 0`} fill="none" stroke="#3B7F3F" strokeWidth="4" /></g>))}<rect x="-68" y="-54" width="136" height="54" rx="5" fill="#C98544" {...L} /><path d="M-66 -28 H66" stroke={C.ink} strokeWidth="5" /></g>);
export const Gallon: React.FC = () => (<g><path d="M-14 -118 h28 v18 q30 8 30 34 v58 q0 8 -8 8 h-72 q-8 0 -8 -8 v-58 q0 -26 30 -34z" fill="#8FD0F0" {...L} /><path d="M-44 -46 h88 M-44 -28 h88" stroke="#fff" strokeWidth="5" opacity=".8" /></g>);
const ITEM = { Box, Rice, Veg, Gallon };
export type Load = { k: keyof typeof ITEM; x: number; y?: number; s?: number; p?: number };

// ------------------------------------------------------------ Gran Max (tampak samping, tanah = y0)
const Wheel: React.FC<{ x: number; a: number }> = ({ x, a }) => (
  <g transform={`translate(${x} -62)`}>
    <circle r="61" fill="#262B3F" stroke={C.ink} strokeWidth="6" /><circle r="38" fill="url(#gBody)" stroke={C.ink} strokeWidth="5" />
    <g transform={`rotate(${a})`}>{[0, 72, 144, 216, 288].map((q) => <rect key={q} x="-5" y="-31" width="10" height="17" rx="4" fill={C.ink} transform={`rotate(${q})`} />)}</g><circle r="9" fill={C.ink} />
  </g>
);
export const Truck: React.FC<{ t: number; dist?: number; van?: boolean; load?: Load[]; squat?: number; driver?: boolean; lamp?: boolean; xray?: number; plain?: boolean }> = ({ t, dist = 0, van, load = [], squat = 0, driver, lamp, xray = 0, plain }) => {
  const bob = Math.sin(t * 22) * 1.3 + squat * 9;
  return (
    <g>
      <ellipse cx="0" cy="4" rx="500" ry="22" fill={C.ink} opacity=".2" />
      <g transform={`translate(0 ${bob})`}>
        {!van && load.map((i, n) => { const I = ITEM[i.k]; const p = i.p ?? 1; return <G key={n} x={i.x} y={-205 - (i.y ?? 0) - (1 - p) * 620} s={i.s ?? 1} r={(1 - p) * 14} o={p > 0 ? 1 : 0}><I /></G>; })}
        {!van && <g><path d="M-430 -145 H110 V-105 H-430Z" fill="#3A415C" {...L} /><path d="M92 -250 V-362 M66 -250 V-362 M60 -362 H100 M60 -306 H100" fill="none" stroke={C.ink} strokeWidth="11" strokeLinecap="round" /></g>}
        {van ? (
          <g>
            <path d="M-440 -80 L-446 -350 Q-446 -402 -396 -402 H262 Q290 -402 305 -382 L398 -250 Q436 -238 444 -200 L450 -110 Q452 -72 430 -72 H-430Z" fill="url(#gBody)" {...L} />
            <path d="M112 -396 V-78 M-190 -390 V-78" stroke={C.ink} strokeWidth="4" opacity=".7" /><path d="M-430 -300 H96" stroke="#A9B4C8" strokeWidth="6" />
            <rect x="60" y="-232" width="34" height="11" rx="5" fill={C.ink} /><path d="M-446 -300 v70" stroke={C.red} strokeWidth="16" strokeLinecap="round" />
          </g>
        ) : (
          <path d="M112 -72 V-372 Q112 -402 142 -402 H262 Q290 -402 305 -382 L398 -250 Q436 -238 444 -200 L450 -110 Q452 -72 430 -72Z" fill="url(#gBody)" {...L} />
        )}
        {/* kaca, pengemudi, pintu, lampu */}
        <path d="M146 -372 H256 Q271 -372 280 -360 L362 -246 H146Z" fill="url(#gGlass)" {...L} strokeWidth="5" />
        {driver && <g><circle cx="222" cy="-296" r="33" fill={C.skin} stroke={C.ink} strokeWidth="5" /><path d="M187 -300 Q188 -342 226 -340 Q258 -338 256 -312 Q228 -308 214 -318 Q204 -300 187 -300Z" fill="#3A2630" /><circle cx="240" cy="-296" r="4" fill={C.ink} /><path d="M236 -281 q8 3 12 -3" stroke={C.ink} strokeWidth="4" fill="none" /><path d="M188 -248 Q194 -266 224 -264 Q250 -262 254 -248Z" fill={C.shirt} /></g>}
        <path d="M168 -360 l34 0 -54 88 v-54z" fill="#fff" opacity=".25" />
        <path d="M284 -355 V-246" stroke={C.ink} strokeWidth="9" />
        <path d="M134 -250 V-120 M350 -246 L344 -175" stroke={C.ink} strokeWidth="4" opacity=".7" fill="none" /><rect x="152" y="-222" width="42" height="12" rx="6" fill={C.ink} />
        <path d="M352 -262 h26 q8 0 8 9 v30 q0 9 -9 9 h-20 q-9 0 -9 -9 v-34z" fill="#3A415C" {...L} strokeWidth="5" />
        <path d="M400 -222 Q434 -214 440 -166 L408 -172 Q396 -196 400 -222Z" fill={lamp ? "#FFF1A8" : "#EFF6FF"} {...L} strokeWidth="5" />
        {lamp && <path d="M442 -196 L760 -270 V-60 Z" fill="#FFF1A8" opacity=".35" />}
        <path d="M396 -122 H452 L450 -86 Q448 -70 430 -70 H396Z" fill="#3A415C" {...L} strokeWidth="5" />
        {!van && (
          <g>
            <rect x="-452" y="-258" width="556" height="112" rx="7" fill="url(#gBody)" {...L} />
            <path d="M-452 -232 H104 M-452 -172 H104" stroke="#9EABC2" strokeWidth="5" />
            {[-350, -262, -174, -86, 2].map((x) => <path key={x} d={`M${x} -226 V-178`} stroke="#9EABC2" strokeWidth="6" strokeLinecap="round" />)}
            <rect x="-456" y="-228" width="14" height="50" rx="5" fill={C.red} stroke={C.ink} strokeWidth="4" />
          </g>
        )}
        {!plain && <T x={van ? -40 : -174} y={van ? -150 : -202} s={34} c={C.red}>GRAN MAX</T>}
        <path d="M-338 -72 A80 80 0 0 1 -178 -72Z M230 -72 A80 80 0 0 1 390 -72Z" fill="#20253A" />
        {xray > 0 && <g opacity={xray}><circle cx="215" cy="-150" r="50" fill="#FFF6CF" stroke={C.red} strokeWidth="8" /><g transform={`translate(215 -150) rotate(${t * 120})`}>{[0, 45, 90, 135].map((q) => <rect key={q} x="-7" y="-33" width="14" height="66" rx="3" fill={C.ink} transform={`rotate(${q})`} />)}<circle r="23" fill={C.ink} /><circle r="10" fill="#FFF6CF" /></g></g>}
      </g>
      <Wheel x={-258} a={dist / 1.06} /><Wheel x={310} a={dist / 1.06} />
    </g>
  );
};

// ------------------------------------------------------------ uang, dompet
export const Note: React.FC = () => (<g><rect x="-52" y="-28" width="104" height="56" rx="7" fill={C.money} {...L} strokeWidth="5" /><circle r="17" fill="#C9F2DA" /><T x={0} y={1} s={20}>Rp</T></g>);
export const Wallet: React.FC<{ crack?: number; cash?: number }> = ({ crack = 0, cash = 1 }) => (
  <g>
    <path d="M-120 -40 Q-120 -78 -90 -78 H90 Q120 -78 120 -40 V20 H-120Z" fill="#5C311A" {...L} />
    {[-2, -1, 0, 1, 2].map((i) => <G key={i} x={i * 32} y={-62 + (1 - cash) * 100 + Math.abs(i) * 7} r={90 + i * 11} o={cash > 0.02 ? 1 : 0}><Note /></G>)}
    <rect x="-130" y="-46" width="260" height="142" rx="24" fill="url(#gWallet)" {...L} />
    <rect x="-116" y="-32" width="232" height="114" rx="16" fill="none" stroke="#F2CFA0" strokeWidth="4" strokeDasharray="11 9" />
    <path d="M130 0 H72 Q54 0 54 25 Q54 50 72 50 H130Z" fill="#9C5A31" {...L} /><circle cx="82" cy="25" r="10" fill={C.yellow} stroke={C.ink} strokeWidth="4" />
    {crack > 0 && <path d="M-40 -46 l16 34 -24 22 26 30 -14 56 M-24 -12 l38 14 M-22 40 l-42 16" fill="none" {...L} strokeDasharray="260" strokeDashoffset={260 * (1 - crack)} />}
  </g>
);

// ------------------------------------------------------------ latar
export const City: React.FC<{ d?: number; night?: number; road?: boolean }> = ({ d = 0, night = 0, road = true }) => {
  const wrap = (x: number, w: number) => ((x % w) + w) % w;
  return (
    <g>
      <rect width="1080" height="1040" fill="url(#gSky)" />{night > 0 && <rect width="1080" height="1040" fill="url(#gNight)" opacity={night} />}
      {[0, 1, 2, 3].map((i) => (<g key={i} transform={`translate(${wrap(i * 380 - d * 0.05, 1520) - 200} ${130 + (i % 2) * 95})`} fill="#fff" opacity={0.85 - night * 0.6}><ellipse rx="85" ry="27" /><circle cx="-26" cy="-20" r="32" /><circle cx="22" cy="-27" r="40" /></g>))}
      {Array.from({ length: 12 }, (_, i) => { const h = 190 + random(`b${i}`) * 260; return (
        <g key={i} transform={`translate(${wrap(i * 130 - d * 0.18, 1560) - 200} ${800 - h})`}>
          <rect width="112" height={h} rx="6" fill={night > 0.5 ? "#4C4F80" : ["#A9CDE2", "#BBD9E8", "#9DC3DB"][i % 3]} />
          {Array.from({ length: Math.floor(h / 48) }, (_, r) => [18, 48, 78].map((x) => <rect key={`${r}${x}`} x={x} y={20 + r * 46} width="17" height="24" rx="3" fill={night > 0.5 && random(`${i}${r}${x}`) > 0.4 ? "#FFE08A" : "#fff"} opacity={night > 0.5 ? 0.85 : 0.55} />))}
        </g>); })}
      <rect y="760" width="1080" height="70" fill={night > 0.5 ? "#4E7A66" : "#A8D58B"} />
      {Array.from({ length: 6 }, (_, i) => (<g key={i} transform={`translate(${wrap(i * 260 - d * 0.5, 1560) - 200} 800)`}><path d="M-9 0 L-6 -110 H6 L9 0Z" fill="#8B5E3C" /><circle cy="-150" r="66" fill={night > 0.5 ? "#3F7A5A" : "#6DBB6A"} /><circle cx="-20" cy="-166" r="36" fill="#8ED07F" opacity=".7" /></g>))}
      <rect y="800" width="1080" height="26" fill="#E9DFCF" /><rect y="826" width="1080" height="214" fill="#59607C" />
      {road && Array.from({ length: 7 }, (_, i) => <rect key={i} x={wrap(i * 230 - d, 1610) - 240} y="936" width="130" height="13" rx="6" fill="#FFF3D2" />)}
    </g>
  );
};
export const Shop: React.FC<{ full: number }> = ({ full }) => (
  <g>
    <rect width="1080" height="1040" fill="#FFE9C7" /><rect y="800" width="1080" height="240" fill="#E3B98A" />
    <path d="M0 880 H1080 M0 965 H1080" stroke="#D2A472" strokeWidth="5" />
    {[330, 520, 710].map((y) => <g key={y}><rect x="40" y={y} width="1000" height="20" rx="5" fill="#B97A47" /><rect x="40" y={y + 20} width="1000" height="12" fill="#8E5A33" opacity=".35" /></g>)}
    {[330, 520, 710].map((y, r) => Array.from({ length: 8 }, (_, i) => { const K = [Box, Rice, Gallon, Veg][(i + r * 3) % 4]; const p = pop(full, (i * 3 + r * 5) % 8 * 0.03, 0.1); return <G key={`${y}${i}`} x={105 + i * 124} y={y} s={0.8 * p}><K /></G>; }))}
    <rect width="1080" height="1040" fill="#FFF3DF" opacity=".42" />
    <g>{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${i * 120} 60 h120 v90 a60 48 0 0 1 -120 0z`} fill={i % 2 ? "#fff" : C.red} {...L} strokeWidth="5" />)}<rect width="1080" height="64" fill="#A80016" /></g>
  </g>
);
