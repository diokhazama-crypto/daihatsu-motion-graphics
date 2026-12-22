import React from "react";
import { AbsoluteFill, Audio, Img, interpolateColors, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/archivo-black";
import { Defs, Girl, Cat, Bottle, Spark, Oil, S, Stick, k, pop, R, range, rr, el } from "./parts";
import { Layer, C, Room, Vanity, Street, Shop, Board, Table, SkinCells, Beach, SHADES } from "./bg";

const FONT = "'Archivo Black', sans-serif";
const INK = "#241722";
const OK = "#fbe3cb", DARK = "#c79873", DULL = "#c0ada2", ORANGE = "#e39a52", GHOST = "#ffffff";
const mix = (t: number, a: string, b: string) => interpolateColors(t, [0, 1], [a, b]);
const cam = (s: number, a: number, b: number, f: C, t: C): C => ({ x: k(s, a, b, f.x, t.x), y: k(s, a, b, f.y, t.y), z: k(s, a, b, f.z, t.z) });

const T: React.FC<{ x: number; y: number; size: number; c?: string; children: React.ReactNode; r?: number; z?: number; w?: number }> = ({ x, y, size, c = "#fff", children, r = 0, z = 1, w = 0.24 }) => (
  <text transform={`translate(${x} ${y}) rotate(${r}) scale(${z})`} textAnchor="middle" fontFamily={FONT} fontSize={size} fill={c} stroke={INK} strokeWidth={size * w} strokeLinejoin="round" paintOrder="stroke">{children}</text>
);

/* ---------- ADEGAN (s = detik global) ---------- */
type Sc = React.FC<{ s: number }>;


const Sponge = <S d="M-13 -34Q0 -48 13 -34L15 -8Q0 0 -15 -8z" f="#d98a94" />;
const Mirror = <g transform="rotate(14)"><path d="M0 4V-34" stroke="#6d3f28" strokeWidth={11} strokeLinecap="round" /><S d={el(0, -70, 38, 44)} f="#a0623a" /><ellipse cy={-70} rx={29} ry={35} fill="#7fb0b8" /><path d="M-12 -58L10 -88" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity=".6" /></g>;

const S1: Sc = ({ s }) => {
  const c = cam(s, 0, 1.6, { x: 366, y: 640, z: 1 }, { x: 380, y: 620, z: 1.1 }), dab = Math.abs(Math.sin(s * 9)) * 12;
  return <><Room c={c} s={s} h={7 + k(s, 0.5, 1.5, 0, 2)} /><Layer c={c}><Vanity x={570} y={950} />
    <Girl x={300} y={972} z={0.98} s={s} face={OK} lx={0.4} mouth="smile" hr={[100 + dab, -372]} held={Sponge} />
    <Cat x={112} y={1008} z={0.72} s={s} pose="sit" turn={0.8} lx={0.9} ly={-0.6} /></Layer></>;
};
const S2: Sc = ({ s }) => {
  const c = cam(s, 1.6, 4.5, { x: 350, y: 640, z: 1 }, { x: 356, y: 620, z: 1.1 }), g = s > 3.12;
  return <><Room c={{ x: 330, y: 560, z: 1.3 * c.z }} s={s} h={9} /><Layer c={c}><Girl x={330} y={1400} z={1.95} s={s} face={OK} eye={g ? "happy" : "open"} mouth={g ? "grin" : "smile"} tilt={Math.sin(s * 2.4) * 3} hr={g ? "cheek" : "hip"} />
    {g && range(6).map((i) => { const a = -2.6 + i * 0.75, q = ((s - 3.1) * 0.9 + i * 0.21) % 1; return <Spark key={i} x={340 + Math.cos(a) * 285} y={600 + Math.sin(a) * 280} r={Math.sin(q * Math.PI) * R("z" + i, 16, 30)} o={0.9} />; })}</Layer></>;
};
const S3: Sc = ({ s }) => {
  const st = s > 5.0, x = k(s, 4.5, 5.0, 190, 330, (v) => v), c = cam(s, 5.05, 6.05, { x: 360, y: 640, z: 1 }, { x: 366, y: 600, z: 1.2 });
  return <><Street c={c} s={s} /><Layer c={c}><Girl x={x} y={966} z={0.98} s={s} legs={st ? "stand" : "walk"} face={mix(k(s, 5.05, 5.8), OK, DARK)} eye={st ? "wide" : "happy"} mouth={st ? "o" : "smile"} ticks={st ? k(s, 5.05, 5.15) * k(s, 5.6, 5.8, 1, 0) : 0} sweat={st ? 1 : 0}
      hl={st ? "cheek" : [-70 + Math.sin(s * 11) * 34, -170]} hr={st ? "cheek" : [70 - Math.sin(s * 11) * 34, -170]} />
    <Cat x={x + 235} y={992} z={0.86} s={s} pose={st ? "stand" : "walk"} flip={!st} eye={st ? "wide" : "open"} mouth={st ? "o" : "smile"} lx={st ? -0.9 : 0.4} ly={-0.6} turn={st ? -0.5 : 0.5} /></Layer></>;
};
const S4: Sc = ({ s }) => {
  const c = cam(s, 6.05, 6.8, { x: 350, y: 640, z: 1 }, { x: 354, y: 630, z: 1.07 });
  return <><Street c={{ x: 400, y: 560, z: 1.45 * c.z }} s={s} /><Layer c={c}><Girl x={330} y={1400} z={1.95} s={s} face={DULL} dull={1} eye="worry" mouth="sad" ly={0.3} sweat={1} tilt={5} /></Layer></>;
};
const S5: Sc = ({ s }) => {
  const c = cam(s, 6.8, 7.7, { x: 360, y: 640, z: 1.08 }, { x: 366, y: 680, z: 1.22 }), lk = s > 7.22;
  return <><Street c={c} s={s} /><Layer c={c}><Girl x={226} y={972} z={1.02} s={s} face={mix(k(s, 6.85, 7.2), DULL, ORANGE)} eye={lk ? "wide" : "worry"} mouth={lk ? "wave" : "sad"} lx={lk ? 1 : 0} ly={lk ? 0.7 : 0} tilt={lk ? 7 : 0} hr={lk ? [96, -250] : "hip"} />
    <Cat x={470} y={990} z={1.02} s={s} pose="stand" eye={lk ? "wide" : "open"} mouth={lk ? "flat" : "smile"} turn={lk ? -0.7 : 0} lx={lk ? -1 : 0} ly={-0.8} tilt={lk ? -6 : 0} /></Layer></>;
};
const S6: Sc = ({ s }) => {
  const w = s < 8.25, x = k(s, 7.7, 8.25, 20, 250, (v) => v), c = cam(s, 7.7, 8.9, { x: 360, y: 640, z: 1 }, { x: 366, y: 610, z: 1.12 }), q = k(s, 8.28, 8.55);
  return <><Shop c={c} s={s} /><Layer c={c}><Girl x={x} y={976} z={0.98} s={s} legs={w ? "walk" : "stand"} face={ORANGE} eye={w ? "angry" : "open"} mouth={w ? "flat" : "smirk"} hl={w ? [-70 + Math.sin(s * 11) * 34, -170] : "hip"} hr={w ? [70 - Math.sin(s * 11) * 34, -170] : [70 + q * 110, -170 - q * 150]} ly={-0.5} lx={0.5} />
    {!w && <Cat x={490} y={1006} z={0.84} s={s} pose="stand" eye="open" mouth="flat" turn={-0.5} lx={-0.9} ly={-0.8} />}</Layer></>;
};
const S7: Sc = ({ s }) => { // POV meja: tangan loncat 2 tingkat ke yang paling putih
  const c = cam(s, 8.9, 10.2, { x: 360, y: 640, z: 1 }, { x: 340, y: 620, z: 1.09 }), px = (i: number) => 128 + i * 118;
  const st = k(s, 9.02, 9.3) + k(s, 9.38, 9.64), hop = Math.sin(Math.min(1, st % 1) * Math.PI) * 40, hx = px(2) - st * 118, g = k(s, 9.66, 9.82), up = k(s, 9.84, 10.15, 0, 120);
  return <Layer c={c}><Table /><g><ellipse cx={360} cy={640} rx={420} ry={150} fill="#3a1c22" opacity=".12" /></g>
    {range(5).map((i) => <g key={i}><path d={`M${px(i) - 40} 640l-60 46h80l62 -46z`} fill="#3a1c22" opacity=".24" /><Bottle x={px(i)} y={640 + (i === 0 ? up : 0)} z={1.5 + (i === 0 ? up / 500 : 0)} c={SHADES[i]} r={i === 0 ? -g * 8 : 0} /></g>)}
    {([[hx + 50 - g * 14, 672 - hop + up, hx + 260], [hx - 120 + g * 82, 880 - g * 200 + up, hx - 210]] as number[][]).map(([x, y, bx], i) => <g key={i}><Stick p={[[bx, 1420], [x, y]]} w={36} /><circle cx={x} cy={y} r={31} fill="#1e151f" /><circle cx={x - 9} cy={y - 10} r={8} fill="#6b5270" /></g>)}</Layer>;
};
const S8: Sc = ({ s }) => {
  const c = cam(s, 10.17, 10.5, { x: 360, y: 640, z: 1.12 }, { x: 360, y: 640, z: 1 }), sh = k(s, 10.2, 10.6, 1, 0) * Math.sin(s * 70) * 7;
  return <><Street c={{ x: 400, y: 560, z: 1.45 * c.z }} s={s} /><Layer c={c}><Girl x={280 + sh} y={1330} z={1.72} s={s} face={GHOST} eye="wide" mouth="wave" sweat={1} ticks={1} lx={-0.2} hl="cheek" hr={[92, -200]} held={<Bottle z={0.6} y={6} c={GHOST} r={10} />} />
    <Cat x={600} y={1330} z={1.3} s={s} pose="sit" eye="happy" mouth="grin" turn={-0.5} tilt={Math.sin(s * 22) * 5} /></Layer></>;
};
const Drop: React.FC<{ x: number; y: number; z: number; c: string }> = ({ x, y, z, c }) => <S d="M0 -80C16 -44 52 -22 52 16C52 48 28 64 0 64C-28 64 -52 48 -52 16C-52 -22 -16 -44 0 -80z" f={c} sh="pearlbox" t={`translate(${x} ${y}) scale(${z})`} />;
const S9: Sc = ({ s }) => {
  const n = s > 13.15, c = n ? cam(s, 13.15, 15, { x: 364, y: 600, z: 1.2 }, { x: 360, y: 590, z: 1.28 }) : cam(s, 11.1, 13.15, { x: 360, y: 640, z: 1 }, { x: 360, y: 625, z: 1.09 });
  const Rod = <g transform={`rotate(${n ? 16 : -8 + Math.sin(s * 6) * 4})`}><path d="M0 14V-150" stroke="#5a3328" strokeWidth={9} strokeLinecap="round" /><path d="M0 14V-150" stroke="#cf9a5c" strokeWidth={5} strokeLinecap="round" /></g>;
  const x1 = k(s, 13.2, 13.4), x2 = k(s, 13.4, 13.6);
  return <><Street c={c} s={s} /><Layer c={c}><Board>
      <Drop x={220} y={500} z={1} c={OK} />{range(5).map((i) => { const q = k(s, 11.6 + i * 0.12, 12.3 + i * 0.12), a = i * 1.26 + s * 0.8; return <g key={i} opacity={q * 0.95} transform={`translate(${220 + Math.cos(a) * (150 - q * 60)} ${500 + Math.sin(a) * (150 - q * 56)})`}><circle r={19} fill="#86b8c4" stroke="#dcebe6" strokeWidth={2} /><text y={6} textAnchor="middle" fontFamily={FONT} fontSize={15} fill="#24343c">O₂</text></g>; })}
      <path d="M322 500q36 -12 76 0m-18 -17l20 17l-22 16" stroke="#e8e4d4" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={150} strokeDashoffset={150 - 150 * k(s, 12.1, 12.5)} />
      <g opacity={k(s, 12.4, 12.65)}><Drop x={490} y={500} z={1} c={mix(k(s, 12.5, 13), OK, DARK)} /></g>
      <g stroke="#d8564e" strokeWidth={17} strokeLinecap="round" fill="none" opacity={n ? 0.92 : 0}><path d="M180 400Q340 480 540 610" strokeDasharray={430} strokeDashoffset={430 - 430 * x1} /><path d="M540 392Q360 500 180 616" strokeDasharray={430} strokeDashoffset={430 - 430 * x2} opacity={x2 > 0 ? 1 : 0} /></g></Board>
    <Cat x={190} y={1000} z={0.98} s={s} pose="sit" glasses eye={n ? "angry" : "open"} mouth={n ? "flat" : "smile"} turn={0.5} lx={0.4} ly={-0.2} tilt={n ? Math.sin(s * 9) * 4 : 0} paw={[86, -132]} held={Rod} />
    <Girl x={530} y={1004} z={0.72} s={s} legs="sit" face={ORANGE} turn={-0.8} lx={-0.4} ly={-0.4} eye={n ? "wide" : "open"} mouth={n ? "o" : "flat"} hl={[-52, -186]} hr={[62, -170]} /></Layer></>;
};
const S10: Sc = ({ s }) => {
  const mx = k(s, 15, 15.6, 720, 292), my = k(s, 15, 15.6, 1000, 700), c = cam(s, 15.75, 16.55, { x: 356, y: 640, z: 1 }, { x: 292, y: 700, z: 3 });
  return <><Room c={{ x: 330, y: 560, z: 1.3 * (1 + (c.z - 1) * 0.5) }} s={s} h={9} /><Layer c={c}><Girl x={330} y={1400} z={1.95} s={s} still face={OK} eye="open" mouth="smile" lx={-0.9} ly={0.6} />
    <g transform={`translate(${mx} ${my})`}><path d="M56 60L128 150" stroke="#5a3328" strokeWidth={26} strokeLinecap="round" /><path d="M56 60L128 150" stroke="#a86a3f" strokeWidth={20} strokeLinecap="round" /><Stick p={[[330, 640], [250, 380], [132, 156]]} w={25} /><circle cx={130} cy={154} r={24} fill="#1e151f" />
      <clipPath id="lens"><circle r={74} /></clipPath><circle r={74} fill="#efc3a6" /><g clipPath="url(#lens)">{range(38).map((i) => <circle key={i} cx={R("m" + i, -72, 72)} cy={R("n" + i, -72, 72)} r={R("o" + i, 2, 5)} fill="#a8605a" opacity=".5" />)}{range(7).map((i) => <circle key={i} cx={R("mm" + i, -52, 52)} cy={R("nn" + i, -52, 52)} r={8 * pop(s, 15.55 + i * 0.07)} fill="url(#gold)" stroke="#8a5222" strokeWidth={1} />)}</g>
      <circle r={74} fill="url(#pearl)" opacity=".7" /><path d="M-48 -28Q-34 -54 -8 -58" stroke="#fff" strokeWidth={7} strokeLinecap="round" fill="none" opacity=".7" /><circle r={78} fill="none" stroke="#5a3328" strokeWidth={14} /><circle r={78} fill="none" stroke="#c08048" strokeWidth={9} /></g></Layer></>;
};
const Air: React.FC<{ s: number }> = ({ s }) => <><rect x={-300} y={-300} width={1320} height={1300} fill="#dcb692" /><circle cx={470} cy={260} r={640} fill="url(#glow)" opacity=".7" />{range(16).map((i) => <circle key={i} cx={R("ai" + i, 0, 720) + Math.sin(s + i) * 12} cy={R("aj" + i, 60, 760) - ((s * 14) % 60)} r={R("ak" + i, 2, 6)} fill="#fff4d0" opacity=".5" />)}</>;
const S11: Sc = ({ s }) => {
  const top = 590, c = cam(s, 16.55, 18.8, { x: 360, y: 800, z: 1.22 }, { x: 360, y: 640, z: 1 });
  return <Layer c={c}><Air s={s} /><SkinCells s={s} top={top} />
    <S d={`M312 ${top - 4}Q330 ${top + 30} 328 ${top + 130}Q322 ${top + 190} 252 ${top + 226}C176 ${top + 270} 196 ${top + 400} 360 ${top + 404}C524 ${top + 400} 544 ${top + 270} 468 ${top + 226}Q398 ${top + 190} 392 ${top + 130}Q390 ${top + 30} 408 ${top - 4}z`} f="#7a3450" sh="pearlbox" />
    {range(17).map((i) => <circle key={i} cx={360 + Math.cos(i * 2.4) * (12 + i * 6.6)} cy={top + 312 + Math.sin(i * 2.4) * (10 + i * 3.4) + Math.sin(s * 3 + i) * 3} r={R("g" + i, 17, 27)} fill="url(#gold)" stroke="#8a5222" strokeWidth={2} />)}
    {range(5).map((i) => { const st = 16.6 + i * 0.3, q = k(s, st, st + 0.7, 0, 1, (v) => v), sp = k(s, st + 0.62, st + 1.05), tx = [170, 550, 60, 660, 360][i];
      return s > st && <Oil key={i} x={360 + (tx - 360) * sp} y={top + 290 - q * 336 - Math.sin(sp * Math.PI) * 84 + sp * 6} z={0.6 + sp * 0.26} s={s} seed={i} r={Math.sin(s * 4 + i) * 5} mouth={i % 2 ? "smile" : "grin"} />; })}</Layer>;
};
const Grains: React.FC<{ s: number; top: number; mixed: number; dark: number }> = ({ s, top, mixed, dark }) => <g>
  <rect x={-300} y={top - 100} width={1320} height={106} fill={mix(dark, "#d9b48e", "#7d5136")} />
  {range(4).map((r) => range(24).map((i) => { const x = -200 + i * 47 + (r % 2) * 23, y = top - 14 - r * 27 + Math.sin(s * 3.4 + i * 1.3 + r) * 4 * mixed; return <g key={`${r}${i}`}><circle cx={x + Math.cos(s * 2.6 + i) * 5 * mixed} cy={y} r={R(`gr${r}${i}`, 20, 27)} fill={mix(dark, ["#f0d3b2", "#e6c096", "#f5dfc6"][(i + r) % 3], ["#97663f", "#845334", "#a57450"][(i + r) % 3])} stroke="#6d4430" strokeWidth={1.6} /><circle cx={x + 5} cy={y - 8} r={6} fill="#fff" opacity={0.42 - dark * 0.26} /></g>; }))}
  {mixed > 0 && <path d={`M-300 ${top + 4}V${top - 122 * mixed + Math.sin(s * 3) * 4}Q60 ${top - 136 * mixed} 360 ${top - 120 * mixed}T1020 ${top - 122 * mixed}V${top + 4}z`} fill="#e2a83c" opacity=".34" />}</g>;
const S12: Sc = ({ s }) => {
  const top = 830, c = cam(s, 18.8, 21.35, { x: 360, y: 640, z: 1 }, { x: 360, y: 670, z: 1.14 }), m = k(s, 19.6, 20.6);
  return <Layer c={c}><Air s={s} /><SkinCells s={s} top={top} />
    <Grains s={s} top={top} mixed={m} dark={m * 0.3} />
    {range(4).map((i) => { const st = 18.85 + i * 0.14, f = k(s, st, st + 0.6, -80, 668, (v) => v * v), sink = k(s, 19.7 + i * 0.1, 20.8 + i * 0.1), sq = s > st + 0.6 ? Math.sin(Math.min(1, (s - st - 0.6) * 4) * Math.PI) * 12 : 0; return <Oil key={i} x={102 + i * 172 + Math.sin(s * 3 + i) * 8 * sink} y={f + sink * 84 + sq} z={1.02 - sink * 0.2} s={s} seed={i} eye={sink > 0.05 ? "wide" : "happy"} mouth={sink > 0.05 ? "o" : "grin"} r={Math.sin(s * 4 + i) * 6} />; })}</Layer>;
};
const S13: Sc = ({ s }) => {
  const top = 830, c = cam(s, 21.35, 23.8, { x: 350, y: 640, z: 1.08 }, { x: 360, y: 640, z: 1 }), d = k(s, 22.7, 23.4);
  return <Layer c={c}><rect x={-300} y={-300} width={1320} height={1300} fill="url(#sky)" /><circle cx={150} cy={230} r={420} fill="url(#glow)" opacity=".85" /><circle cx={150} cy={230} r={76} fill="#f6d778" /><circle cx={150} cy={230} r={76} fill="url(#pearlbox)" opacity=".5" />
    <g transform="translate(163 236) scale(1.05)"><path d="M-30 -4q9 -12 18 0M12 -4q9 -12 18 0" stroke="#5a3328" strokeWidth={4.5} fill="none" strokeLinecap="round" /><path d="M-10 20Q2 32 14 20" stroke="#5a3328" strokeWidth={4.5} fill="none" strokeLinecap="round" /><ellipse cx={-34} cy={14} rx={10} ry={6} fill="#e8805a" opacity=".4" /><ellipse cx={42} cy={14} rx={10} ry={6} fill="#e8805a" opacity=".4" /></g>
    {range(5).map((i) => { const hx = 230 + i * 84, hy = 716, q = k(s, 21.45 + i * 0.08, 21.9 + i * 0.08, 0, 1, (v) => v), b = k(s, 21.9 + i * 0.08, 22.35 + i * 0.08, 0, 1, (v) => v), keep = i % 2 ? 1 - d * 0.55 : 1 - d, sx = 190 + i * 13, sy = 318 - i * 9, L = b * (1 - d * 0.55), ex = hx + 190 * L, ey = hy - 400 * L;
      return q > 0 && <g key={i} strokeLinecap="round"><path d={`M${sx} ${sy}L${sx + (hx - sx) * q} ${sy + (hy - sy) * q}`} stroke="#ffe9a4" strokeWidth={17} opacity=".3" /><path d={`M${sx} ${sy}L${sx + (hx - sx) * q} ${sy + (hy - sy) * q}`} stroke="#fff0b8" strokeWidth={6} opacity=".85" strokeDasharray="34 16" strokeDashoffset={-s * 130} />
        {b > 0 && <g opacity={keep} stroke="#fffbe8" fill="none"><path d={`M${hx} ${hy}L${ex} ${ey}`} strokeWidth={17} opacity=".25" /><path d={`M${hx} ${hy}L${ex} ${ey}`} strokeWidth={6} /><path d={`M${ex - 20} ${ey + 14}L${ex} ${ey}L${ex + 4} ${ey + 25}`} strokeWidth={6} strokeLinejoin="round" /></g>}</g>; })}
    <SkinCells s={s} top={top} /><Grains s={s} top={top} mixed={1} dark={0.3 + d * 0.7} /></Layer>;
};
const S14: Sc = ({ s }) => {
  const c = cam(s, 23.8, 25.45, { x: 350, y: 640, z: 1 }, { x: 356, y: 620, z: 1.12 }), d = k(s, 24.1, 25), w = s > 24.95;
  return <><Room c={{ x: 330, y: 560, z: 1.3 * c.z }} s={s} h={11} /><Layer c={c}><Girl x={300} y={1370} z={1.8} s={s} face={mix(d, OK, DARK)} shine={d} lx={0.8} ly={0.2} eye={w ? "wide" : "worry"} mouth={w ? "o" : "flat"} ticks={w ? 1 : 0} hr={[150, -300]} held={Mirror} hl={w ? "cheek" : "hip"} /></Layer></>;
};
const S15: Sc = ({ s }) => {
  const c = cam(s, 25.45, 27.55, { x: 360, y: 620, z: 1 }, { x: 356, y: 650, z: 1.14 });
  return <><Beach c={c} s={s} /><Layer c={c}><Girl x={262} y={980} z={0.98} s={s} legs="sit" face={OK} eye={s > 26.7 ? "shut" : "open"} mouth="smile" ly={-0.5} hl={[-60, -186]} hr={[14, -176]} /><Cat x={468} y={986} z={1.02} s={s} pose="sit" eye="open" mouth="smile" turn={-0.3} lx={-0.6} ly={-0.6} tilt={-4} /></Layer></>;
};
const S16: Sc = ({ s }) => {
  const c = cam(s, 27.55, 30.15, { x: 360, y: 640, z: 1 }, { x: 360, y: 620, z: 1.1 });
  const e = s < 28.65 ? k(s, 27.6, 28.55, -80, 830) : k(s, 28.65, 29.7, 830, 120), wet = k(s, 27.6, 28.55, -80, 825);
  const L = (y: number, a: number, ph: number) => `M-100 -200V${y}` + range(9).map((i) => `Q${-50 + i * 100} ${y + (i % 2 ? -a : a) * R("wa" + i, 0.5, 1.4) + Math.sin(s * 3 + i + ph) * 9} ${i * 100} ${y}`).join("") + "V-200z";
  return <Layer c={c}><rect x={-100} y={-100} width={920} height={1500} fill="#d3a36a" />
    {range(240).map((i) => <path key={i} d={`M${R("sa" + i, -80, 800)} ${R("sb" + i, -80, 1380)}l${R("sc" + i, 2, 9)} ${R("sd" + i, -3, 3)}`} stroke={["#9b6a42", "#f3d7a2", "#8a5a3a"][i % 3]} strokeWidth={R("se" + i, 2, 4)} strokeLinecap="round" opacity=".55" />)}
    <path d={L(wet + 14, 26, 2)} fill="#5e3527" opacity=".66" />
    {s > 28.65 && range(9).map((i) => <ellipse key={i} cx={R("gl" + i, 40, 680)} cy={R("gm" + i, 160, 740)} rx={R("gn" + i, 40, 110)} ry={9} fill="#f6c79a" opacity={0.16 * k(s, 29, 29.6)} />)}
    <path d={L(e, 30, 0)} fill="#f6e7d6" opacity=".88" /><path d={L(e - 26, 28, 0.6)} fill="#6fa3a6" /><path d={L(e - 60, 22, 1)} fill="none" stroke="#e8efe4" strokeWidth={5} opacity=".5" /><path d={L(e - 160, 26, 1.5)} fill="#47808e" opacity=".75" /><path d={L(e - 330, 26, 2.5)} fill="#355f7b" opacity=".75" />
    {range(20).map((i) => <circle key={i} cx={R("fo" + i, 0, 720)} cy={e - R("fp" + i, 10, 110)} r={R("fq" + i, 3, 9)} fill="#fff8ea" opacity=".6" />)}
    {[-1, 1].map((sd) => <g key={sd} transform={`translate(${360 + sd * 74} ${950 - (Math.sin(s * 7 + sd) > 0.6 ? 5 : 0)}) rotate(${sd * 9})`}><ellipse cx={-20} cy={18} rx={62} ry={74} fill="#3a1c22" opacity=".22" /><path d="M-46 62C-56 -14 -50 -70 0 -74C50 -70 56 -14 46 62C40 92 -40 92 -46 62z" fill="#33213f" stroke="#1e151f" strokeWidth={4} /><path d="M-46 62C-56 -14 -50 -70 0 -74C50 -70 56 -14 46 62C40 92 -40 92 -46 62z" fill="url(#pearlbox)" opacity=".6" /><path d="M-26 -8Q0 8 26 -8M-28 12Q0 28 28 12" stroke="#c9b3cf" strokeWidth={5} fill="none" strokeLinecap="round" /><ellipse cy={52} rx={28} ry={22} fill="#1e151f" /><Stick p={[[-sd * 20, 440], [0, 54]]} w={34} /></g>)}
    <rect x={-100} y={-100} width={920} height={1500} fill="#c0607a" opacity=".1" /></Layer>;
};
const S17: Sc = ({ s }) => {
  const c = cam(s, 30.15, 32.1, { x: 360, y: 640, z: 1.02 }, { x: 376, y: 680, z: 1.2 }), lk = s > 30.9;
  return <><Beach c={c} s={s} /><Layer c={c}><Girl x={240} y={984} z={1.02} s={s} face={OK} eye={lk ? "open" : "happy"} mouth={lk ? "smirk" : s < 30.5 ? "grin" : "smile"} lx={lk ? 0.9 : 0} ly={lk ? 0.9 : 0} tilt={lk ? 6 : 0} hr={lk ? "hip" : [128, -330 + Math.sin(s * 9) * 6]} />
    <Cat x={478} y={996} z={1.02} s={s} pose="stand" wet={1} eye="half" mouth="flat" turn={-0.1} ly={0.3} tilt={lk ? 0 : Math.sin(s * 52) * 7} />
    {range(10).map((i) => { const q = (s * 1.4 + i * 0.13) % 1, a = i * 0.7; return lk ? <path key={i} transform={`translate(${400 + i * 24} ${850 + q * 130})`} opacity={i % 2 ? 1 - q : 0} d="M0 -11q-8 14 0 16q9 -2 0 -16z" fill="#a4dcea" stroke="#4b8aa3" strokeWidth={1.4} /> : <circle key={i} cx={450 + Math.cos(a) * (110 + q * 90)} cy={830 + Math.sin(a) * (95 + q * 70)} r={7 * (1 - q)} fill="#a4dcea" stroke="#4b8aa3" strokeWidth={1.4} />; })}</Layer></>;
};

const SHOTS: [number, Sc][] = [[0, S1], [1.6, S2], [4.5, S3], [6.05, S4], [6.8, S5], [7.7, S6], [8.9, S7], [10.17, S8], [11.1, S9], [15, S10], [16.55, S11], [18.8, S12], [21.35, S13], [23.8, S14], [25.45, S15], [27.55, S16], [30.15, S17]];

/** [mulai, teks, kuning?] - waktu diambil dari teks per kata di video asal */
const CAPS: [number, string, 1?][] = [
  [0, "Pernah nggak?", 1], [0.55, "Baru 2 jam pakai"], [1.55, "foundation,"], [2.5, "wajah yang tadinya"], [3.12, "cerah", 1], [3.55, "dan warnanya pas,", 1],
  [4.5, "tiba-tiba berubah"], [5.35, "jadi lebih gelap,", 1], [6.1, "kusam,", 1], [6.75, "bahkan keorenan.", 1], [7.7, "Terus, kamu beli"], [8.5, "foundation"], [8.9, "2 tingkat"], [9.3, "lebih putih.", 1], [10.17, "SALAH!", 1],
  [11.1, "Tapi ternyata"], [11.95, "perubahan warna"], [12.75, "foundation"], [13.12, "nggak selalu", 1], [13.75, "disebabkan oleh"], [14.35, "oksidasi.", 1],
  [15.1, "Kulit kita"], [15.75, "secara alami"], [16.5, "menghasilkan"], [16.98, "minyak", 1], [17.35, "yang disebut"], [17.8, "sebum.", 1],
  [18.9, "Ketika minyak ini", 1], [19.55, "bercampur dengan"], [20.18, "lapisan foundation,"], [21.3, "cara pigmen"], [21.75, "memantulkan cahaya", 1], [22.75, "bisa berubah,"],
  [23.75, "sehingga warnanya"], [24.55, "terlihat"], [25.0, "lebih gelap.", 1], [25.65, "Bayangkan"], [26.15, "pasir di pantai.", 1], [27.5, "Tapi begitu"], [27.95, "terkena air,", 1],
  [28.7, "warnanya langsung"], [29.35, "terlihat"], [29.7, "lebih gelap,", 1], [30.15, "kan?", 1],
];
const last = <X extends [number, ...unknown[]]>(a: X[], s: number) => a.filter((q) => q[0] <= s + 0.001).pop() as X;

export const FoundationKartun: React.FC = () => {
  const s = useCurrentFrame() / useVideoConfig().fps;
  const Shot = last(SHOTS, s)[1], cap = last(CAPS, s);
  return (
    <AbsoluteFill style={{ background: INK }}>
      <Audio src={staticFile("narasi_foundation.m4a")} />
      <svg width={720} height={1280} viewBox="0 0 720 1280" style={{ position: "absolute" }}><Defs /><Shot s={s} /><rect width={720} height={1280} fill="url(#vig)" /></svg>
      <Img src={staticFile("grain.png")} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover", opacity: 0.05 }} />
      <svg width={720} height={1280} viewBox="0 0 720 1280" style={{ position: "absolute" }}>
        <T x={360} y={1062} size={cap[1] === "SALAH!" ? 66 : 43} c={cap[2] ? "#fdc63c" : "#fff"} z={k(s, cap[0], cap[0] + 0.1, 0.9, 1)}>{cap[1]}</T>
      </svg>
    </AbsoluteFill>
  );
};
