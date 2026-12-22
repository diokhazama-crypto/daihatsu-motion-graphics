import React from "react";
import { AbsoluteFill, Audio, Img, interpolateColors, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/archivo-black";
import { Defs, Girl, Cat, Bottle, Spark, Oil, S, Limb, SKIN, INK, k, pop, R, range, rr, el } from "./parts";
import { Layer, C, Room, Vanity, Street, Shop, Class, SkinCells, Beach, SHADES } from "./bg";

const FONT = "'Archivo Black', sans-serif";
const OK = "#f8d5b0", DARK = "#cf9a6c", DULL = "#c4a48e", ORANGE = "#ef9444", GHOST = "#fffdfb";
const mix = (t: number, a: string, b: string) => interpolateColors(t, [0, 1], [a, b]);
const cam = (s: number, a: number, b: number, f: C, t: C): C => ({ x: k(s, a, b, f.x, t.x), y: k(s, a, b, f.y, t.y), z: k(s, a, b, f.z, t.z) });

const T: React.FC<{ x: number; y: number; size: number; c?: string; children: React.ReactNode; r?: number; z?: number; w?: number }> = ({ x, y, size, c = "#fff", children, r = 0, z = 1, w = 0.24 }) => (
  <text transform={`translate(${x} ${y}) rotate(${r}) scale(${z})`} textAnchor="middle" fontFamily={FONT} fontSize={size} fill={c} stroke={INK} strokeWidth={size * w} strokeLinejoin="round" paintOrder="stroke">{children}</text>
);

/* ---------- ADEGAN (s = detik global) ---------- */
type Sc = React.FC<{ s: number }>;

const Sponge = <S d="M-15 -34Q0 -52 15 -34L17 -8Q0 2 -17 -8z" f="#f48aa4" />;
const Mirror = <g transform="rotate(16)"><path d="M0 0V-34" stroke={INK} strokeWidth={19} strokeLinecap="round" /><path d="M0 0V-34" stroke="#f05a7e" strokeWidth={11} strokeLinecap="round" /><S d={el(0, -76, 42, 48)} f="#f05a7e" /><ellipse cy={-76} rx={31} ry={37} fill="#bfe3ea" /><path d="M-14 -62L10 -94" stroke="#fff" strokeWidth={8} strokeLinecap="round" /></g>;

const S1: Sc = ({ s }) => { // dandan, jam berputar
  const c = cam(s, 0, 1.6, { x: 372, y: 610, z: 1.02 }, { x: 390, y: 585, z: 1.14 });
  const dab = Math.abs(Math.sin(s * 9)) * 16;
  return <><Room c={c} s={s} h={7 + k(s, 0.6, 1.5, 0, 2)} />
    <Layer c={c}><Vanity x={556} y={945} /><Cat x={96} y={1000} z={0.85} s={s} lx={0.9} ly={-0.4} turn={0.8} />
      <Girl x={318} y={975} z={1.12} s={s} turn={0.5} lx={0.8} ly={0} eye="open" mouth="smile" hr={[86 + dab, -276 - dab * 0.3]} held={Sponge} hl={[-84, -130]} />
      <g opacity={k(s, 0.55, 0.75)}><T x={545} y={148} size={44} c="#ffd23f" z={pop(s, 0.75)}>2 JAM</T></g></Layer></>;
};
const S2: Sc = ({ s }) => { // close-up cerah
  const c = cam(s, 1.6, 4.5, { x: 350, y: 620, z: 1 }, { x: 350, y: 600, z: 1.13 });
  const grin = s > 3.15;
  return <><Room c={{ ...c, z: c.z * 1.35, y: c.y - 60 }} s={s} h={9} />
    <Layer c={c}><circle cx={350} cy={560} r={440} fill="url(#glow)" opacity={k(s, 3, 3.4, 0, 0.75)} />
      <Girl x={350} y={1370} z={2.35} s={s} eye={grin ? "happy" : "open"} mouth={grin ? "grin" : "smile"} tilt={Math.sin(s * 2.4) * 4} face={OK} hl={grin ? [-92, -232] : [-70, -120]} hr={grin ? [92, -232] : [70, -120]} />
      {range(9).map((i) => { const a = i * 0.7 + 0.2, p = ((s - 3.1) * 1.1 + i * 0.23) % 1; return s > 3.1 && <Spark key={i} x={350 + Math.cos(a) * (300 + p * 30)} y={520 + Math.sin(a) * (330 + p * 30)} r={Math.sin(p * Math.PI) * R("z" + i, 24, 48)} />; })}</Layer></>;
};
const S3: Sc = ({ s }) => { // jalan, tiba-tiba berubah
  const stop = s > 5.0, x = k(s, 4.5, 5.0, 210, 350, (v) => v);
  const c = cam(s, 5.0, 5.7, { x: x + 10, y: 650, z: 1.08 }, { x: 352, y: 640, z: 1.42 });
  const f = mix(k(s, 5.0, 5.85), OK, DARK);
  return <><Street c={c} s={s} /><Layer c={c}><Cat x={x - 190} y={985 - (stop ? 0 : Math.abs(Math.sin(s * 11)) * 16)} z={0.8} s={s} eye={stop ? "wide" : "happy"} mouth={stop ? "o" : "smile"} lx={0.8} ly={-0.6} turn={0.6} />
    <Girl x={x} y={970} z={1.15} s={s} legs={stop ? "stand" : "walk"} face={f} eye={stop ? "wide" : "happy"} mouth={stop ? "o" : "grin"} turn={stop ? 0 : 0.5} sweat={stop ? 1 : 0} hl={stop ? [-96, -250] : [-86, -140 + Math.sin(s * 11) * 26]} hr={stop ? [96, -250] : [86, -140 - Math.sin(s * 11) * 26]} />
    {stop && range(6).map((i) => { const a = -Math.PI / 2 + (i - 2.5) * 0.36, q = k(s, 5, 5.25, 150, 205); return <path key={i} d={`M${x + Math.cos(a) * q} ${610 + Math.sin(a) * q}L${x + Math.cos(a) * (q + 34)} ${610 + Math.sin(a) * (q + 34)}`} stroke="#ffe27a" strokeWidth={9} strokeLinecap="round" opacity={k(s, 5.4, 5.8, 1, 0)} />; })}</Layer></>;
};
const S4: Sc = ({ s }) => { // kusam
  const c = cam(s, 6.05, 6.8, { x: 350, y: 640, z: 1.12 }, { x: 350, y: 640, z: 1.24 });
  return <><Street c={{ ...c, z: 1.7, y: 560 }} s={s} /><rect width={720} height={1280} fill="#5a4a70" opacity=".3" /><Layer c={c}><Girl x={350} y={1370} z={2.35} s={s} face={DULL} dull={1} eye="worry" mouth="wave" ly={-0.3} sweat={1} tilt={-4} hr={[60, -110]} /></Layer></>;
};
const S5: Sc = ({ s }) => { // keorenan = warna kucing
  const c = cam(s, 6.8, 7.7, { x: 350, y: 660, z: 1.05 }, { x: 364, y: 690, z: 1.22 }), lk = s > 7.25;
  return <><Street c={c} s={s} /><Layer c={c}>
    <Girl x={236} y={1010} z={1.42} s={s} face={mix(k(s, 6.85, 7.3), DULL, ORANGE)} eye={lk ? "wide" : "worry"} mouth={lk ? "wave" : "sad"} turn={lk ? 0.9 : 0} lx={lk ? 1 : 0} ly={0.4} sweat={1} />
    <Cat x={522} y={1016} z={1.42} s={s} eye={lk ? "wide" : "happy"} mouth={lk ? "flat" : "smile"} turn={lk ? -0.9 : 0} lx={lk ? -1 : 0} ly={-0.4} />
    {lk && <T x={418} y={590} size={96} c="#ffd23f" z={pop(s, 7.25)} r={6}>=</T>}</Layer></>;
};
const S6: Sc = ({ s }) => { // toko
  const c = cam(s, 7.7, 8.9, { x: 350, y: 640, z: 1.04 }, { x: 370, y: 610, z: 1.16 }), x = k(s, 7.7, 8.25, 40, 290, (v) => v), w = s < 8.25;
  return <><Shop c={c} s={s} /><Layer c={c}><Cat x={x - 175} y={1000 - (w ? Math.abs(Math.sin(s * 11)) * 16 : 0)} z={0.8} s={s} lx={0.7} ly={-0.8} turn={0.5} />
    <Girl x={x} y={985} z={1.15} s={s} legs={w ? "walk" : "stand"} face={ORANGE} eye={w ? "angry" : "open"} mouth={w ? "flat" : "smirk"} turn={0.8} lx={0.9} ly={-0.6} hr={w ? [86, -150] : [k(s, 8.25, 8.6, 86, 132), k(s, 8.25, 8.6, -150, -300)]} /></Layer></>;
};
const S7: Sc = ({ s }) => { // geser 2 tingkat lebih putih
  const c = cam(s, 8.9, 10.2, { x: 360, y: 620, z: 1.0 }, { x: 330, y: 610, z: 1.1 });
  const px = (i: number) => 96 + i * 132;
  const step = k(s, 9.05, 9.35) + k(s, 9.4, 9.65), hx = px(2) - step * 132, grab = k(s, 9.68, 9.85), lift = k(s, 9.85, 10.15, 0, 70);
  return <Layer c={c}><rect x={-100} y={-100} width={920} height={1500} fill="#c9768f" /><rect x={-100} y={-100} width={920} height={1500} fill="url(#down)" />
    <S d={rr(-60, 250, 840, 26, 5)} f="#ffe3ea" />{range(9).map((i) => <Bottle key={i} x={20 + i * 88} y={250} z={1.3} c={["#f48aa4", "#ffd9a0", "#a8d8e0", "#c9a4e0"][i % 4]} />)}
    {range(6).map((i) => <g key={i}><ellipse cx={px(i)} cy={722} rx={60} ry={10} fill="url(#shadow)" /><Bottle x={px(i)} y={720 - (i === 0 ? lift : 0)} z={1.85} c={SHADES[i]} /></g>)}
    <S d={rr(-60, 720, 840, 34, 6)} f="#ffe3ea" /><rect x={-60} y={754} width={840} height={60} fill="#2b0f45" opacity=".18" />
    {range(6).map((i) => <g key={i}><S d={rr(px(i) - 42, 770, 84, 46, 8)} f={i === 2 ? "#ffd23f" : "#fff"} w={3} /><text x={px(i)} y={803} textAnchor="middle" fontFamily={FONT} fontSize={28} fill={INK}>{["01", "02", "03", "04", "05", "06"][i]}</text></g>)}
    <T x={px(2)} y={420} size={30} z={pop(s, 8.95)}>warnamu</T>
    <Limb a={[hx + 130, 1330]} m={[hx + 70, 1000]} b={[hx + 26, 700 - lift]} w={66} />
    <g transform={`translate(${hx} ${660 - lift})`}><S d={el(24, 20, 44, 40)} f={SKIN} />{range(3).map((i) => <Limb key={i} a={[14, 2 + i * 22]} m={[-20, -8 + i * 22]} b={[-20 - grab * 22 + (1 - grab) * 14, 0 + i * 22]} w={20} />)}</g>
    {step > 0.4 && <T x={px(1) - 30} y={330} size={82} c="#ffd23f" r={-6} z={pop(s, 9.2)}>+{step > 1.4 ? 2 : 1}</T>}</Layer>;
};
const S8: Sc = ({ s }) => { // SALAH!
  const z = pop(s, 10.22, 0.3), sh = k(s, 10.3, 10.8, 1, 0) * Math.sin(s * 70) * 7;
  return <g><rect width={720} height={1280} fill="#d81f5e" /><g transform={`translate(360 700) rotate(${s * 14})`}>{range(14).map((i) => <path key={i} d="M0 0L-110 -1200H110z" fill="#ff5f8d" opacity=".55" transform={`rotate(${i * 25.7})`} />)}</g>
    <circle cx={360} cy={700} r={480} fill="url(#glow)" opacity=".5" />
    <Girl x={330 + sh} y={1230} z={1.85} s={s} face={GHOST} eye="wide" mouth="wave" hl={[-94, -240]} hr={[94, -240]} sweat={1} held={<Bottle z={0.55} y={4} c={GHOST} r={14} />} />
    <Cat x={600} y={1235} z={1.05} s={s} eye="happy" mouth="grin" tilt={Math.sin(s * 24) * 7} />
    <T x={360 - sh} y={300} size={142} r={-6} z={z}>SALAH!</T></g>;
};
const Drop: React.FC<{ x: number; y: number; z: number; c: string }> = ({ x, y, z, c }) => <S d="M0 -80C16 -44 52 -22 52 16C52 48 28 64 0 64C-28 64 -52 48 -52 16C-52 -22 -16 -44 0 -80z" f={c} sh="ball" t={`translate(${x} ${y}) scale(${z})`} />;
const S9: Sc = ({ s }) => { // Pak guru Oyen
  const no = s > 13.35, c = no ? cam(s, 13.35, 15, { x: 372, y: 590, z: 1.14 }, { x: 360, y: 560, z: 1.24 }) : cam(s, 11.1, 13.35, { x: 360, y: 640, z: 1.02 }, { x: 360, y: 610, z: 1.1 });
  const br = k(s, 12.5, 13.1), o = (i: number) => k(s, 11.7 + i * 0.13, 12.4 + i * 0.13);
  const Stick = <g transform="rotate(-28)"><path d="M0 14V-150" stroke={INK} strokeWidth={13} strokeLinecap="round" /><path d="M0 14V-150" stroke="#ffd9a0" strokeWidth={6} strokeLinecap="round" /></g>;
  return <><Class c={c}>
    <g><Drop x={200} y={400} z={1.15} c={OK} /><T x={200} y={556} size={26} w={0}>foundation</T>
      <path d="M296 400h120m-26 -22l26 22l-26 22" stroke="#fff" strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={220} strokeDashoffset={220 - 220 * k(s, 12.2, 12.6)} />
      {range(5).map((i) => { const q = o(i), a = i * 1.26 + s; return <g key={i} opacity={q} transform={`translate(${200 + Math.cos(a) * (180 - q * 78)} ${395 + Math.sin(a) * (170 - q * 70)})`}><circle r={24} fill="#8fd6ea" stroke="#fff" strokeWidth={3} /><text y={8} textAnchor="middle" fontFamily={FONT} fontSize={20} fill={INK}>O₂</text></g>; })}
      <g opacity={k(s, 12.45, 12.7)}><Drop x={520} y={400} z={1.15 * pop(s, 12.45)} c={mix(br, OK, DARK)} /><T x={520} y={556} size={26} w={0}>oksidasi</T></g>
      {no && <g transform={`translate(360 420) rotate(-8) scale(${k(s, 13.35, 13.55, 2.2, 1)})`} opacity={k(s, 13.35, 13.45)}><S d={rr(-250, -58, 500, 112, 18)} f="#e8315f" /><T x={0} y={20} size={52}>NGGAK SELALU!</T></g>}</g></Class>
    <Layer c={c}><Cat x={170} y={990} z={1.25} s={s} glasses eye={no ? "angry" : "open"} mouth={no ? "smirk" : "smile"} turn={0.4} lx={0.4} paw={no ? [94, -150] : [100, -120 + Math.sin(s * 7) * 6]} held={Stick} />
      <Girl x={520} y={1010} z={0.98} s={s} face={ORANGE} legs="sit" eye={no ? "wide" : "open"} mouth={no ? "o" : "flat"} turn={-0.7} lx={-0.9} ly={-0.5} tilt={no ? 0 : 8} hl={no ? [-70, -120] : [-46, -222]} hr={[50, -105]} /></Layer></>;
};
const S10: Sc = ({ s }) => { // kaca pembesar ke pipi
  const c = cam(s, 15.7, 16.55, { x: 360, y: 640, z: 1.03 }, { x: 462, y: 742, z: 2.6 });
  const mx = k(s, 15, 15.7, 760, 462), my = k(s, 15, 15.7, 900, 742);
  return <><Room c={{ ...c, z: c.z * 1.35, y: c.y - 60 }} s={s} h={9} /><Layer c={c}><Girl x={350} y={1370} z={2.35} s={0.4} face={OK} eye="open" mouth="smile" lx={k(s, 15, 15.6, 0, 0.9)} ly={0.4} hl={[-70, -120]} />
    <g transform={`translate(${mx} ${my})`}><path d="M70 74L190 210" stroke={INK} strokeWidth={42} strokeLinecap="round" /><path d="M70 74L190 210" stroke="#8c5fa8" strokeWidth={30} strokeLinecap="round" />
      <circle r={92} fill="#ffc9a8" /><clipPath id="lens"><circle r={92} /></clipPath><g clipPath="url(#lens)">{range(44).map((i) => <circle key={i} cx={R("m" + i, -90, 90)} cy={R("n" + i, -90, 90)} r={R("o" + i, 3, 7)} fill="#c26d62" opacity=".6" />)}{range(6).map((i) => <circle key={i} cx={R("mm" + i, -60, 60)} cy={R("nn" + i, -60, 60)} r={11 * pop(s, 15.6 + i * 0.08)} fill="url(#gold)" stroke="#8a4a12" strokeWidth={2} />)}</g>
      <circle r={92} fill="url(#ball)" opacity=".5" /><circle r={92} fill="none" stroke={INK} strokeWidth={22} /><circle r={92} fill="none" stroke="#ffd25e" strokeWidth={13} /></g></Layer></>;
};
const SkyIn: React.FC = () => <><rect x={-300} y={-200} width={1320} height={900} fill="#fde3cf" /><rect x={-300} y={-200} width={1320} height={900} fill="url(#glow)" opacity=".4" /></>;
const S11: Sc = ({ s }) => { // kelenjar minyak
  const c = cam(s, 16.55, 18.8, { x: 360, y: 760, z: 1.24 }, { x: 360, y: 610, z: 1.02 }), top = 560;
  const n = 6;
  return <Layer c={c}><SkyIn /><SkinCells s={s} top={top} />
    <S d={`M300 ${top - 6}Q318 ${top + 40} 316 ${top + 150}Q300 ${top + 210} 220 ${top + 240}C140 ${top + 280} 170 ${top + 430} 360 ${top + 430}C550 ${top + 430} 580 ${top + 280} 500 ${top + 240}Q420 ${top + 210} 404 ${top + 150}Q402 ${top + 40} 420 ${top - 6}z`} f="#8c2f58" w={6} />
    {range(11).map((i) => <circle key={i} cx={360 + Math.cos(i * 2.4) * (26 + i * 11)} cy={top + 325 + Math.sin(i * 2.4) * (14 + i * 5) + Math.sin(s * 3 + i) * 3} r={R("g" + i, 20, 34)} fill="url(#gold)" stroke="#8a4a12" strokeWidth={3} />)}
    {range(n).map((i) => { const st = 16.7 + i * 0.26, q = k(s, st, st + 0.75), sd = i % 2 ? 1 : -1, sp = k(s, st + 0.6, st + 1.05), tx = 360 + sd * (70 + Math.floor(i / 2) * 112);
      const y = k(q, 0, 1, top + 320, top - 70, (v) => v); return s > st && <Oil key={i} x={360 + (tx - 360) * sp} y={y - Math.sin(sp * Math.PI) * 90 + sp * 16} z={0.66 + sp * 0.24} s={s} seed={i + 2} r={sd * (1 - sp) * 6} />; })}
    <g opacity={k(s, 17.8, 17.95)}><T x={360} y={330} size={98} c="#ffd23f" r={-4} z={pop(s, 17.85)}>SEBUM</T></g></Layer>;
};
const Grains: React.FC<{ s: number; top: number; mixed: number; dark: number; rows?: number }> = ({ s, top, mixed, dark, rows = 4 }) => <g>
  {mixed > 0 && <path d={`M-300 ${top + 4}V${top - 116 * mixed + Math.sin(s * 3) * 4}Q60 ${top - 130 * mixed} 360 ${top - 116 * mixed}T1020 ${top - 118 * mixed}V${top + 4}z`} fill="#ffc63b" opacity=".85" />}
  {range(rows).map((r) => range(20).map((i) => { const x = -200 + i * 58 + (r % 2) * 29, y = top - 22 - r * 30 + Math.sin(s * 4 + i * 1.3 + r) * 5 * mixed; return <g key={`${r}${i}`}><circle cx={x + Math.cos(s * 3 + i) * 6 * mixed} cy={y} r={27} fill={mix(dark, ["#f8d5b0", "#f2c497", "#fbe0c2"][(i + r) % 3], ["#a86d42", "#94592f", "#b87c50"][(i + r) % 3])} stroke="#7a4632" strokeWidth={3} /><circle cx={x - 8} cy={y - 9} r={7} fill="#fff" opacity={0.6 - dark * 0.35} /></g>; }))}</g>;
const S12: Sc = ({ s }) => { // campur
  const c = cam(s, 18.8, 21.35, { x: 360, y: 600, z: 1.04 }, { x: 360, y: 650, z: 1.2 }), top = 800, m = k(s, 19.6, 20.6);
  return <Layer c={c}><SkyIn /><SkinCells s={s} top={top} /><Grains s={s} top={top} mixed={m} dark={m * 0.35} />
    {range(5).map((i) => { const st = 18.95 + i * 0.13, f = k(s, st, st + 0.65, -80, 610, (v) => v * v), sink = k(s, 19.75 + i * 0.1, 20.7 + i * 0.08); return <Oil key={i} x={92 + i * 134 + Math.sin(s * 3 + i) * 10 * sink} y={f + sink * 130} z={0.98 - sink * 0.25} s={s} seed={i + 2} eye={sink > 0.05 ? "wide" : "happy"} mouth={sink > 0.05 ? "o" : "grin"} r={Math.sin(s * 5 + i) * 8} />; })}
    {m > 0 && range(8).map((i) => <circle key={i} cx={R("bb" + i, 40, 680)} cy={690 - ((s * 60 + i * 37) % 120)} r={R("bc" + i, 6, 15) * m} fill="url(#gold)" stroke="#8a4a12" strokeWidth={2} />)}
    <T x={360} y={330} size={44} z={pop(s, 20.35)}>lapisan foundation</T></Layer>;
};
const S13: Sc = ({ s }) => { // pantulan cahaya
  const c = cam(s, 21.35, 23.8, { x: 340, y: 600, z: 1.12 }, { x: 360, y: 620, z: 1.0 }), top = 800, d = k(s, 22.7, 23.4);
  return <Layer c={c}><rect x={-300} y={-200} width={1320} height={1100} fill="url(#sky)" /><circle cx={130} cy={210} r={360} fill="url(#glow)" />
    <g transform="translate(130 210)"><g transform={`rotate(${s * 24})`}>{range(12).map((i) => <path key={i} d="M-13 -94L0 -134L13 -94z" fill="#ffc63b" stroke="#c9771a" strokeWidth={3} transform={`rotate(${i * 30})`} />)}</g><S d={el(0, 0, 84)} f="#ffd85a" sh="ball" st="#c9771a" /><path d="M-32 -6q10 -13 20 0M12 -6q10 -13 20 0M-18 20Q0 40 18 20" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" /></g>
    <SkinCells s={s} top={top} /><Grains s={s} top={top} mixed={1} dark={0.35 + d * 0.65} />
    {range(5).map((i) => { const hx = 200 + i * 84, hy = 672, q = k(s, 21.5 + i * 0.09, 21.95 + i * 0.09, 0, 1, (v) => v), b = k(s, 21.95 + i * 0.09, 22.4 + i * 0.09, 0, 1, (v) => v), keep = i % 2 ? 1 : 1 - d, len = 1 - d * 0.5; const sx = 190 + i * 12, sy = 280; const ex = hx + 150 * b * len, ey = hy - 330 * b * len;
      return q > 0 && <g key={i} strokeLinecap="round" fill="none"><path d={`M${sx} ${sy}L${sx + (hx - sx) * q} ${sy + (hy - sy) * q}`} stroke="#c9771a" strokeWidth={15} /><path d={`M${sx} ${sy}L${sx + (hx - sx) * q} ${sy + (hy - sy) * q}`} stroke="#ffd23f" strokeWidth={9} strokeDasharray="26 14" strokeDashoffset={-s * 130} />
        {b > 0 && <g opacity={keep * (1 - d * 0.35)}><path d={`M${hx} ${hy}L${ex} ${ey}`} stroke="#fff" strokeWidth={13 - d * 5} /><path d={`M${ex - 24} ${ey + 12}L${ex + 3} ${ey - 8}L${ex + 9} ${ey + 26}`} stroke="#fff" strokeWidth={11 - d * 4} strokeLinejoin="round" /></g>}</g>; })}
    <T x={478} y={210} size={d > 0.3 ? 32 : 36} z={pop(s, 22.4)} c="#fff">{d > 0.3 ? "pantulan berkurang" : "pantulan cahaya"}</T></Layer>;
};
const S14: Sc = ({ s }) => { // wajah menggelap di cermin
  const c = cam(s, 23.8, 25.45, { x: 330, y: 640, z: 1.0 }, { x: 330, y: 600, z: 1.14 }), d = k(s, 24.2, 25.1), w = s > 24.9;
  return <><Room c={{ ...c, z: c.z * 1.35, y: c.y - 60 }} s={s} h={11} /><Layer c={c}><Girl x={320} y={1300} z={2.1} s={s} face={mix(d, OK, DARK)} shine={d} turn={0.4} lx={0.9} ly={0.2} eye={w ? "wide" : "worry"} mouth={w ? "o" : "flat"} hr={[128, -178]} held={Mirror} hl={w ? [-92, -236] : [-70, -120]} /></Layer></>;
};
const S15: Sc = ({ s }) => { // pantai
  const c = cam(s, 25.45, 27.55, { x: 360, y: 590, z: 1.0 }, { x: 350, y: 660, z: 1.16 });
  return <><Beach c={c} s={s} /><Layer c={c}><Girl x={270} y={1000} z={1.15} s={s} legs="sit" face={OK} eye={s > 26.6 ? "happy" : "open"} mouth="smile" lx={0.6} ly={-0.5} turn={0.4} hl={[-60, -96]} hr={[62, -96]} /><Cat x={490} y={1004} z={1.0} s={s} eye={s > 26.2 ? "shut" : "open"} mouth="smile" lx={-0.5} ly={-0.4} tilt={-5} /></Layer></>;
};
const S16: Sc = ({ s }) => { // ombak dari atas -> pasir basah
  const c = cam(s, 27.55, 30.15, { x: 360, y: 640, z: 1.02 }, { x: 360, y: 610, z: 1.14 });
  const edge = s < 28.65 ? k(s, 27.6, 28.55, -80, 835) : k(s, 28.65, 29.7, 835, 60), wet = k(s, 27.6, 28.55, -80, 825);
  const line = (y: number, a: number, ph: number) => `M-100 -200V${y}` + range(9).map((i) => `Q${-50 + i * 100} ${y + (i % 2 ? -a : a) + Math.sin(s * 3 + i + ph) * 10} ${(i + 1) * 100 - 100} ${y}`).join("") + "V-200z";
  const toe = k(s, 28.0, 28.35);
  return <Layer c={c}><rect x={-100} y={-100} width={920} height={1500} fill="#f3c98c" />
    {range(150).map((i) => <circle key={i} cx={R("sa" + i, -80, 800)} cy={R("sb" + i, -80, 1380)} r={R("sc" + i, 2, 6)} fill={["#d99f62", "#fff0c9", "#c98a50"][i % 3]} opacity=".8" />)}
    <path d={line(wet + 16, 28, 2)} fill="#7a4526" opacity=".72" /><path d={line(wet + 16, 28, 2)} fill="none" stroke="#5c3018" strokeOpacity=".35" strokeWidth={10} />
    {s > 28.65 && range(7).map((i) => <ellipse key={i} cx={R("gl" + i, 60, 660)} cy={R("gm" + i, 120, 700)} rx={R("gn" + i, 30, 80)} ry={7} fill="#fff" opacity={0.28 * k(s, 29, 29.6)} />)}
    <path d={line(edge, 34, 0)} fill="#fff" opacity=".9" /><path d={line(edge - 34, 30, 0.6)} fill="#5fc3cf" /><path d={line(edge - 150, 30, 1.5)} fill="#3a9fb5" opacity=".75" /><path d={line(edge - 300, 30, 2.5)} fill="#2b7f9e" opacity=".7" />
    {range(14).map((i) => <circle key={i} cx={R("fo" + i, 0, 720)} cy={edge - R("fp" + i, 20, 120)} r={R("fq" + i, 5, 13)} fill="#fff" opacity=".7" />)}
    <g>{[-1, 1].map((sd) => <g key={sd} transform={`translate(${360 + sd * 74} ${905 - toe * 14}) rotate(${sd * 7})`}><Limb a={[0, 480]} m={[sd * 6, 300]} b={[0, 90]} w={62} /><S d="M-44 60C-50 0 -40 -34 0 -36C40 -34 50 0 44 60C40 110 -40 110 -44 60z" f={SKIN} w={5} />{range(5).map((i) => <S key={i} d={el(-34 + i * 17, -34 - [0, 10, 13, 9, 0][i] - (toe > 0 && toe < 1 ? 5 : 0), 10, 13)} f={SKIN} w={4} />)}</g>)}</g>
    {s > 29.3 && <g><T x={184} y={690} size={42} c="#ffd23f" z={pop(s, 29.35)}>basah</T><T x={572} y={872} size={38} z={pop(s, 29.5)}>kering</T></g>}</Layer>;
};
const S17: Sc = ({ s }) => { // kan? + kucing basah
  const c = cam(s, 30.15, 32.1, { x: 360, y: 640, z: 1.08 }, { x: 384, y: 700, z: 1.3 }), lk = s > 30.95;
  return <><Beach c={c} s={s} /><Layer c={c}><Girl x={240} y={1000} z={1.3} s={s} face={OK} eye={lk ? "open" : "happy"} mouth={lk ? "smirk" : "grin"} turn={lk ? 0.9 : 0} lx={1} ly={0.4} hl={[-84, -130]} hr={lk ? [78, -118] : [100, -262 + Math.sin(s * 9) * 6]} tilt={lk ? 5 : -3} />
    <Cat x={520} y={1010} z={1.3} s={s} wet={1} eye="half" mouth="flat" lx={-0.2} ly={0.2} tilt={lk ? 0 : Math.sin(s * 55) * 5} />
    {range(9).map((i) => { const q = (s * 1.5 + i * 0.13) % 1, a = i * 0.7; return lk ? <path key={i} transform={`translate(${430 + i * 23} ${800 + q * 190})`} opacity={i % 2 ? 1 - q : 0} d="M0 -14q-10 17 0 19q11 -2 0 -19z" fill="#8fe0f5" stroke="#3b8fb5" strokeWidth={2} /> : <circle key={i} cx={520 + Math.cos(a) * (120 + q * 90)} cy={810 + Math.sin(a) * (100 + q * 80)} r={9 * (1 - q)} fill="#8fe0f5" stroke="#3b8fb5" strokeWidth={2} />; })}</Layer></>;
};

const SHOTS: [number, Sc][] = [[0, S1], [1.6, S2], [4.5, S3], [6.05, S4], [6.8, S5], [7.7, S6], [8.9, S7], [10.17, S8], [11.1, S9], [15, S10], [16.55, S11], [18.8, S12], [21.35, S13], [23.8, S14], [25.45, S15], [27.55, S16], [30.15, S17]];

/** [mulai, teks, kuning?] - waktu diambil dari teks per kata di video asal */
const CAPS: [number, string, 1?][] = [
  [0, "Pernah nggak?", 1], [0.55, "Baru 2 jam pakai"], [1.55, "foundation,"], [2.5, "wajah yang tadinya"], [3.12, "cerah", 1], [3.55, "dan warnanya pas,", 1],
  [4.5, "tiba-tiba berubah"], [5.35, "jadi lebih gelap,", 1], [6.1, "kusam,", 1], [6.75, "bahkan keorenan.", 1], [7.7, "Terus, kamu beli"], [8.5, "foundation"], [8.9, "2 tingkat"], [9.3, "lebih putih.", 1], [10.17, ""],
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
        <T x={360} y={1088} size={46} c={cap[2] ? "#ffc933" : "#fff"} z={k(s, cap[0], cap[0] + 0.1, 0.9, 1)}>{cap[1]}</T>
      </svg>
    </AbsoluteFill>
  );
};
