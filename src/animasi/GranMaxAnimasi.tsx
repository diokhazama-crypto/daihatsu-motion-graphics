import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Easing, Sequence, continueRender, delayRender, random, staticFile, useCurrentFrame } from "remotion";
import data from "./data.json";
import { Box, C, City, Defs, G, Load, Note, Person, Pill, SANS, Shop, T, Truck, Veg, Wallet, out, pop, ramp } from "./art";

type Scene = (typeof data.scenes)[number];
type P = { t: number; D: number; talk: boolean };
const FPS = data.fps;
const TR = 26; // panjang transisi (frame)
const SCENE_Y = 452, SCENE_H = 1010;
const mix = (a: number, b: number, k: number) => a + (b - a) * k;

// ============================================================ adegan
const Ramai: React.FC<P> = ({ t, D, talk }) => {
  const w = ramp(t, D * 0.44, D * 0.52);
  const cam = 1 + 0.05 * ramp(t, 0, D);
  return (
    <G x={540 * (1 - cam)} y={600 * (1 - cam)} s={cam}>
      <Shop full={0.25 + t} />
      <G x={540} y={650} s={1.15}>
        <Person t={t} talk={talk} mood={w > 0.5 ? "worry" : "happy"} sweat={w > 0.5} look={w > 0.5 ? [0.7, 0.9] : [Math.sin(t * 2.4) * 0.8, -0.2]}
          l={w > 0.5 ? [mix(-190, -140, w), mix(60, -210, w)] : [-190, 60 + Math.sin(t * 9) * 14]} lOpen r={[190, 150]} />
        <G x={196} y={95} r={7}><rect x="-62" y="-92" width="124" height="190" rx="17" fill={C.ink} /><rect x="-51" y="-78" width="102" height="160" rx="8" fill="#fff" /><T x={0} y={-48} s={18}>ONGKOS</T><path d="M-36 62 L-12 24 L10 38 L38 -18" fill="none" stroke={C.red} strokeWidth="10" strokeLinecap="round" strokeDasharray="150" strokeDashoffset={150 * (1 - ramp(t, D * 0.45, D * 0.7))} />{[0, 1, 2].map((j) => <path key={j} d={`M66 ${34 + j * 19} h-16`} stroke={C.ink} strokeWidth="21" strokeLinecap="round" />)}{[0, 1, 2].map((j) => <path key={j} d={`M66 ${34 + j * 19} h-16`} stroke={C.skin} strokeWidth="12" strokeLinecap="round" />)}</G>
      </G>
      {[0, 1, 2].map((i) => <Pill key={i} x={[225, 850, 230][i]} y={[250, 330, 425][i] - ramp(t, D * 0.45, D * 0.6) * 40} k={pop(t, 0.35 + i * 0.4) * (1 - w)} text="Pesanan baru!" c={C.teal} s={27} />)}
      <Pill x={860} y={225 + Math.sin(t * 5) * 5} k={pop(t, D * 0.52)} text="Ongkos naik" c={C.red} s={36} />
      <G x={540} y={1015}>{[-460, -330, 330, 460].map((x, i) => <G key={x} x={x} y={0} s={1.6 * pop(t, 0.1 + i * 0.12)}>{i % 2 ? <Box /> : <Veg />}</G>)}</G>
    </G>
  );
};

const Sewa: React.FC<P> = ({ t, D, talk }) => {
  const step = Math.max(0, Math.min(4, Math.floor((t - 0.45) / 0.6)));
  const k = Math.max(0, t - 0.45 - step * 0.6);
  const cash = 1 - ramp(t, 0.8, D - 0.6, Easing.linear);
  const leave = (t * 420) % 1700;
  return (
    <g>
      <City d={t * 60} />
      {/* mobil sewaan bolak-balik */}
      <G x={leave < 850 ? leave * 1.7 - 200 : 1245 - (leave - 850) * 1.7} y={880} s={0.34} sx={leave < 850 ? 0.34 : -0.34}><Truck t={t} dist={t * 1500} plain /></G>
      <G x={330} y={690} s={1.12}>
        <Person t={t} talk={talk} mood={t > D * 0.6 ? "shock" : "worry"} look={[0.9, -0.5]} l={[-95, 178]} r={[125, 178]} sweat prop={<G x={10} y={170} s={0.95}><Wallet cash={cash} /></G>} />
      </G>
      {Array.from({ length: 9 }, (_, i) => { const p = ramp(t, 0.7 + i * 0.32, 2.0 + i * 0.32, Easing.in(Easing.quad)); return p > 0 && p < 1 ? <G key={i} x={345 + p * 700} y={800 - Math.sin(p * 2.2) * 420 + Math.sin(p * 9 + i) * 26} r={p * 240 + i * 40} s={1.05}><Note /></G> : null; })}
      <G x={805} y={320} r={4 + Math.sin(t * 2) * 1.5} s={1.05 * pop(t, 0.1)}>
        <rect x="-165" y="-160" width="330" height="350" rx="26" fill={C.ink} opacity=".15" transform="translate(8 12)" />
        <rect x="-165" y="-160" width="330" height="350" rx="26" fill="#fff" stroke={C.ink} strokeWidth="7" />
        <path d="M-165 -76 V-134 Q-165 -160 -139 -160 H139 Q165 -160 165 -134 V-76Z" fill={C.red} stroke={C.ink} strokeWidth="7" />
        {[-85, 85].map((x) => <rect key={x} x={x - 9} y={-188} width={18} height={50} rx={9} fill={C.ink} />)}
        <T x={0} y={-116} s={44} c="#fff">{["SENIN", "SELASA", "RABU", "KAMIS", "JUMAT"][step]}</T>
        <G x={0} y={58} r={-9} s={t < 0.45 ? 0 : 1 + 0.7 * (1 - out(k, 0, 0.18))}><rect x="-128" y="-48" width="256" height="96" rx="14" fill="none" stroke={C.red} strokeWidth="9" /><T x={0} y={2} s={37} c={C.red}>{step ? "SEWA LAGI" : "SEWA"}</T></G>
      </G>
    </g>
  );
};

const Kenalan: React.FC<P> = ({ t, talk }) => {
  const p = out(t, 1.1, 0.95);
  const hop = Math.abs(Math.sin(Math.max(0, t - 1.9) * 6)) * Math.max(0, 1 - (t - 1.9) / 1.4) * 40;
  return (
    <g>
      <City d={0} />
      <clipPath id="cpR"><rect width="1080" height="800" /></clipPath><g clipPath="url(#cpR)"><G x={610} y={640} s={pop(t, 1.5, 0.7)}><g transform={`rotate(${t * 14})`}>{Array.from({ length: 14 }, (_, i) => <path key={i} d="M0 0 L-52 -640 H52Z" fill="#FFE08A" opacity=".5" transform={`rotate(${(i * 360) / 14})`} />)}</g><circle r="430" fill="url(#gGlow)" /></G></g>
      <G x={mix(300, 205, p)} y={600 - hop} s={mix(1.05, 0.72, p)}>
        <Person t={t} talk={talk} look={p > 0.1 ? [1, 0.2] : [0, 0]} l={[p > 0.6 ? -205 : -165, p > 0.6 ? -110 + Math.sin(t * 11) * 20 : 200]} lOpen={p > 0.6} r={p > 0.1 ? [280, -30] : [90, 60 + Math.sin(t * 8) * 10]} rOpen={p < 0.1} />
      </G>
      <G x={mix(1750, 650, p)} y={960} s={0.9} r={-(1 - p) * 2}><Truck t={t} dist={-(1 - p) * 1220} lamp={t > 1.9 && t < 2.35} /></G>
      <Pill x={690} y={440} k={pop(t, 2.0)} text="GRAN MAX" c={C.red} s={58} />
      {t > 1.7 && Array.from({ length: 46 }, (_, i) => { const q = t - 1.7, a = random(`a${i}`) * 6.28, v = 260 + random(`v${i}`) * 560; return <rect key={i} x={620 + Math.cos(a) * v * (1 - Math.exp(-q * 2.4))} y={560 + Math.sin(a) * v * (1 - Math.exp(-q * 2.4)) - 160 + q * q * 85} width="18" height="26" rx="4" fill={[C.red, C.yellow, C.teal, C.apron][i % 4]} transform={`rotate(${q * 200 + i * 30} ${620 + Math.cos(a) * v * (1 - Math.exp(-q * 2.4))} ${560 + Math.sin(a) * v * (1 - Math.exp(-q * 2.4)) - 160 + q * q * 85})`} />; })}
    </g>
  );
};

const LOAD: Load[] = [
  { k: "Rice", x: -385 }, { k: "Rice", x: -275 }, { k: "Box", x: -165, s: 1.05 }, { k: "Gallon", x: -62 }, { k: "Veg", x: -325, y: 128 }, { k: "Box", x: -120, y: 116, s: 1.1 },
];
const bounce = Easing.bezier(0.5, 0, 0.9, 0.6);
const Bak: React.FC<P> = ({ t, D }) => {
  const land = LOAD.map((_, i) => 0.78 + i * 0.38);
  const load = LOAD.map((l, i) => ({ ...l, p: ramp(t, land[i] - 0.36, land[i], bounce) }));
  const squat = land.reduce((s, a) => s + (t > a ? 0.22 + 0.9 * Math.exp(-(t - a) * 8) * Math.cos((t - a) * 24) : 0), 0);
  const n = land.filter((a) => t > a).length;
  const go = ramp(t, D - 0.75, D + 0.5, Easing.in(Easing.quad));
  return (
    <g>
      <City d={go * 500} />
      <G x={560 + go * 500} y={960} s={1.06}>
        <Truck t={t} load={load} squat={squat * 0.6} driver dist={go * 530} />
        {/* garis ukuran bak */}
        <G o={ramp(t, 0.1, 0.4) * (1 - go)}><path d={`M${-174 - 270 * out(t, 0.15)} 28 H${-174 + 270 * out(t, 0.15)}`} stroke={C.yellow} strokeWidth="9" strokeLinecap="round" /><path d={`M${-174 - 270 * out(t, 0.15)} 14 v28 M${-174 + 270 * out(t, 0.15)} 14 v28`} stroke={C.yellow} strokeWidth="9" strokeLinecap="round" /></G>
      </G>
      {land.map((a, i) => t > a && t < a + 0.45 ? <G key={i} x={560 + LOAD[i].x * 1.06} y={790 - (LOAD[i].y ?? 0)} o={1 - (t - a) / 0.45}>{[-1, 1].map((k) => <circle key={k} cx={k * (50 + (t - a) * 190)} cy={-(t - a) * 40} r={16 + (t - a) * 30} fill="#fff" />)}</G> : null)}
      <Pill x={300} y={215} k={pop(t, 0.5)} text={`${n} muatan naik`} c={C.ink} s={38} />
      <Pill x={735} y={320} k={pop(t, land[5] + 0.15)} text="1x jalan, beres!" c={C.teal} s={38} />
    </g>
  );
};

const Mesin: React.FC<P> = ({ t, D }) => {
  // hari berganti: siang -> malam -> siang
  const ph = (t / D) * 2 * Math.PI;
  const night = ramp(-Math.cos(ph), 0.1, 0.75);
  const card = out(t, 0.3, 0.7);
  const rot = t * 9;
  return (
    <g>
      <G y={-210}><City d={t * 900} night={night} /></G>
      {[0, Math.PI].map((o) => { const a = ph + o - Math.PI / 2; const x = 540 + Math.cos(a) * 420, y = 480 + Math.sin(a) * 330; return y < 520 ? <g key={o} opacity={o ? night : 1 - night}><circle cx={x} cy={y} r="120" fill="url(#gGlow)" opacity=".7" /><circle cx={x} cy={y} r="52" fill={o ? "#F4F1DE" : "#FFD23F"} />{o ? <circle cx={x + 20} cy={y - 10} r="44" fill="#35396B" /> : null}</g> : null; })}
      <rect y="800" width="1080" height="240" fill="#59607C" />
      <G x={500 + Math.sin(t * 1.7) * 24} y={705} s={0.8}><Truck t={t} dist={t * 1100} driver lamp={night > 0.5} load={LOAD} xray={1} /></G>
      {/* potongan mesin 4 silinder */}
      <G x={540} y={mix(900, -14, card)}>
        <rect x="-490" y="725" width="980" height="288" rx="38" fill="#FFFDF8" stroke={C.ink} strokeWidth="7" />
        <g transform="translate(-215 0)">
          {[0, 1, 2, 3].map((i) => {
            const a = rot + (i === 1 || i === 2 ? Math.PI : 0);
            const y = 830 + Math.cos(a) * -26, x = -190 + i * 122;
            const fire = Math.max(0, Math.cos(rot / 2 - [0, 1.5, 0.5, 1][i] * Math.PI)) ** 8;
            return (
              <g key={i}>
                <rect x={x - 48} y="752" width="96" height="160" rx="10" fill="#DDE4EF" stroke={C.ink} strokeWidth="6" />
                <rect x={x - 38} y="758" width="76" height={Math.max(0, y - 758)} fill="#EAF6FF" /><circle cx={x} cy="778" r="44" fill="url(#gFire)" opacity={fire} />
                <path d={`M${x} ${y + 16} L${x + Math.sin(a) * 20} ${948 - Math.cos(a) * 26}`} stroke={C.ink} strokeWidth="20" strokeLinecap="round" /><path d={`M${x} ${y + 16} L${x + Math.sin(a) * 20} ${948 - Math.cos(a) * 26}`} stroke="#AEB9CC" strokeWidth="10" strokeLinecap="round" />
                <rect x={x - 39} y={y - 20} width="78" height="46" rx="7" fill="url(#gMetal)" stroke={C.ink} strokeWidth="5" /><path d={`M${x - 36} ${y - 6} h72`} stroke={C.ink} strokeWidth="4" />
                <circle cx={x} cy="948" r="33" fill="#AEB9CC" stroke={C.ink} strokeWidth="6" /><circle cx={x + Math.sin(a) * 20} cy={948 - Math.cos(a) * 20} r="9" fill={C.red} />
              </g>
            );
          })}
          <rect x="-236" y="986" width="460" height="14" rx="7" fill={C.ink} />
        </g>
        <T x={270} y={842} s={136} c={C.red}>{(1.5 * out(t, 0.6, 0.9)).toFixed(1)}L</T>
        <G x={270} y={945} s={pop(t, 1.3)}><rect x="-165" y="-33" width="330" height="66" rx="33" fill={C.ink} /><T x={0} y={1} s={31} c="#fff">Dual VVT-i</T></G>
      </G>
    </g>
  );
};

const Kabin: React.FC<P> = ({ t, talk }) => {
  const st = Math.sin(t * 2.1) * 24;
  const a = ((st - 0) * Math.PI) / 180;
  const h = (k: number): [number, number] => [k * Math.cos(a) * 128, 205 + k * Math.sin(a) * 128];
  return (
    <g>
      <City d={t * 500} road={false} />
      {/* interior */}
      <path d="M0 0 H1080 V1040 H0Z M95 150 Q100 105 150 105 H930 Q980 105 985 150 L1030 640 H50Z" fillRule="evenodd" fill="#DDE1EA" stroke={C.ink} strokeWidth="7" />
      <rect x="430" y="60" width="220" height="74" rx="30" fill={C.ink} /><rect x="442" y="72" width="196" height="50" rx="20" fill="#A9CDE2" />
      <path d="M330 1040 V430 Q330 330 430 330 H650 Q750 330 750 430 V1040Z" fill="#5C6482" stroke={C.ink} strokeWidth="7" /><rect x="430" y="235" width="220" height="130" rx="40" fill="#6E7797" stroke={C.ink} strokeWidth="7" />
      <G x={540} y={650} s={1.08}>
        <Person t={t} talk={talk} legs={false} look={[st / 34, 0]} l={h(-1)} r={h(1)}
          prop={<g>
            <path d="M-600 210 Q0 120 600 210 V420 H-600Z" fill="#3E4663" stroke={C.ink} strokeWidth="7" />
            {[-400, 400].map((x) => <g key={x}><rect x={x - 88} y={200} width="176" height="82" rx="16" fill="#20253A" stroke={C.ink} strokeWidth="6" />{[0, 1, 2].map((i) => <path key={i} d={`M${x - 68} ${222 + i * 19} h136`} stroke="#8A94B0" strokeWidth="7" strokeLinecap="round" />)}</g>)}
            <g transform={`translate(0 205) rotate(${st})`}><circle r="128" fill="none" stroke={C.ink} strokeWidth="38" /><circle r="128" fill="none" stroke="#6E7797" strokeWidth="25" /><path d="M-112 0 H112 M0 0 V112" stroke={C.ink} strokeWidth="34" /><path d="M-112 0 H112 M0 0 V112" stroke="#6E7797" strokeWidth="21" /><circle r="42" fill="#6E7797" stroke={C.ink} strokeWidth="6" /><circle r="16" fill={C.red} /></g>
          </g>} />
      </G>
      {/* angin AC */}
      {[-1, 1].map((k) => [0, 1, 2].map((i) => { const p = (t * 0.75 + i / 3) % 1; const on = ramp(t, 0.8, 1.2); return <G key={`${k}${i}`} x={540 + k * (430 - p * 150)} y={835 - p * 400} sx={k} s={1} o={Math.sin(p * Math.PI) * on}><path d="M-52 0 q26 -30 52 0 t52 0" fill="none" stroke="#4FB6E8" strokeWidth="15" strokeLinecap="round" /></G>; }))}
      <Pill x={225} y={270} k={pop(t, 0.9)} text="AC dingin" c="#1683B8" s={37} />
      <Pill x={815} y={270} k={pop(t, 1.9)} text="Setir ringan" c={C.red} s={37} />
    </g>
  );
};

const Van: React.FC<P> = ({ t, D }) => {
  const k = ramp(t, D * 0.38, D * 0.6);
  const x = mix(-480, 480, k);
  const rain = ramp(t, D * 0.55, D * 0.75);
  return (
    <g>
      <City d={t * 700} night={rain * 0.45} />
      <clipPath id="cp1"><rect x={x} y="-700" width="1400" height="760" /></clipPath><clipPath id="cp2"><rect x="-1400" y="-700" width={1400 + x} height="760" /></clipPath>
      <G x={540} y={955} s={1.08}>
        <g clipPath="url(#cp1)"><Truck t={t} dist={t * 800} driver load={LOAD.slice(0, 4)} /></g>
        <g clipPath="url(#cp2)"><Truck t={t} dist={t * 800} driver van /></g>
        {k > 0 && k < 1 && <g><path d={`M${x} -470 V20`} stroke="#fff" strokeWidth="16" strokeLinecap="round" /><circle cx={x} cy={-225} r="190" fill="url(#gGlow)" /></g>}
      </G>
      {Array.from({ length: 60 }, (_, i) => { const p = (random(`r${i}`) + t * 1.7) % 1; const rx = random(`x${i}`) * 1200 - 30, ry = p * 1040; const inside = rx > 60 && rx < 960 && ry > 520; return <path key={i} d={`M${rx} ${ry} l-9 42`} stroke="#fff" strokeWidth="5" strokeLinecap="round" opacity={inside ? 0 : rain * 0.7} />; })}
      {rain > 0 && Array.from({ length: 12 }, (_, i) => { const p = (t * 3 + random(`s${i}`)) % 1; return <path key={i} d={`M${110 + i * 58} 518 l${-10 * p - 4} ${-26 * p} M${110 + i * 58} 518 l${10 * p + 4} ${-26 * p}`} stroke="#fff" strokeWidth="5" strokeLinecap="round" opacity={(1 - p) * rain} />; })}
      <Pill x={270} y={220} k={pop(t, 0.3) * (1 - ramp(t, D * 0.42, D * 0.5))} text="Pick Up" s={46} />
      <Pill x={330} y={220} k={pop(t, D * 0.55)} text="BLIND VAN" c={C.red} s={50} />
      <Pill x={690} y={355} k={pop(t, D * 0.7)} text="Kargo tertutup" c={C.teal} s={36} />
    </g>
  );
};

const Dompet: React.FC<P> = ({ t, D, talk }) => {
  const b = D * 0.5;
  const bad = t > b;
  const q = Math.max(0, t - b);
  return (
    <g>
      <Shop full={1} />
      {bad && <rect width="1080" height="1040" fill="#2B2350" opacity={0.42 * ramp(t, b, b + 0.4)} />}
      <G x={540} y={600} s={1.22 + 0.1 * out(t, b, 0.35)}>
        <Person t={t} talk={talk && !bad} mood={bad ? (q > 1.1 ? "worry" : "shock") : "happy"} look={bad ? [0, 1] : [0, 0]} sweat={bad} l={[-125, 180]} r={[125, 180]}
          prop={<G x={0} y={165} s={1.12} r={bad ? Math.sin(q * 40) * 5 * Math.exp(-q * 5) : 0}><Wallet cash={bad ? 1 - out(t, b, 0.3) : pop(t, 0.35, 0.5)} crack={ramp(t, b, b + 0.35)} /></G>} />
      </G>
      {bad && Array.from({ length: 7 }, (_, i) => { const s = i % 2 ? 1 : -1; return <G key={i} x={540 + s * q * (260 + i * 60)} y={720 - Math.sin(Math.min(3.1, q * 2)) * (260 + i * 45)} r={q * 300 * s} o={1 - ramp(q, 0.7, 1.4)} s={1.15}><Note /></G>; })}
      {/* ngengat keluar dari dompet kosong */}
      {q > 0.55 && <G x={650 + Math.sin(q * 4) * 90} y={730 - (q - 0.55) * 150} r={Math.sin(q * 6) * 20} s={1.3}>{[-1, 1].map((k) => <path key={k} d={`M0 0 Q${k * 48 * Math.abs(Math.sin(q * 26))} -44 ${k * 46 * Math.abs(Math.sin(q * 26))} 4 Q${k * 20} 26 0 8Z`} fill="#E8D8B8" stroke={C.ink} strokeWidth="5" />)}<ellipse rx="6" ry="17" fill={C.ink} /></G>}
      <Pill x={235} y={275} k={pop(t, 0.5)} text="LARIS!" c={C.teal} s={48} />
      <Pill x={835} y={300} k={pop(t, b + 0.15)} text="ONGKOS" c={C.red} s={46} />
    </g>
  );
};

const Cta: React.FC<P> = ({ t, talk }) => {
  const p = out(t, 0.1, 0.9);
  const press = t > 2.9 ? Math.exp(-((t - 2.9) % 1.4) * 7) : 0;
  return (
    <g>
      <City d={0} />
      <G x={640} y={440} s={1}><circle r="430" fill="url(#gGlow)" /></G>
      <G x={mix(-300, 215, p)} y={430} s={0.68}><Person t={t} talk={talk} look={[0.3, 0.4]} l={[-215, -130 + Math.sin(t * 9) * 26]} lOpen r={[215, 90]} rOpen /></G>
      <G x={mix(1700, 690, p)} y={770} s={0.75}><Truck t={t} dist={-(1 - p) * 1300} load={LOAD} /></G>
      <Pill x={705} y={180} k={pop(t, 0.45)} text="DP RINGAN" c={C.red} s={50} />
      <Pill x={705} y={305} k={pop(t, 1.05)} text="Angsuran bersahabat" c={C.ink} s={36} />
      <G x={540} y={900} s={pop(t, 1.9, 0.6) * (1 - press * 0.05)}>
        {press > 0 && <rect x={-470 - (1 - press) * 30} y={-92 - (1 - press) * 30} width={940 + (1 - press) * 60} height={184 + (1 - press) * 60} rx={122 - press * 30} fill="none" stroke="#25A862" strokeWidth="9" opacity={press} />}
        <rect x="-470" y="-84" width="940" height="186" rx="93" fill={C.ink} opacity=".2" /><rect x="-470" y="-92" width="940" height="184" rx="92" fill="#1C9455" stroke="#fff" strokeWidth="7" />
        <circle cx="-376" r="64" fill="#fff" /><path d="M-376 -36 a36 36 0 1 1 -18 67 l-22 7 7 -21 a36 36 0 0 1 33 -53z" fill="#1C9455" /><path d="M-394 -4 h36 M-394 12 h24" stroke="#fff" strokeWidth="7" strokeLinecap="round" />
        <T x={-285} y={-40} s={32} a="start" c="#DDF7E8" w={700}>Chat WA  ·  DIO DAIHATSU</T><T x={-285} y={24} s={76} a="start" c="#fff">0822-5699-6949</T>
      </G>
    </g>
  );
};

const VIEW: Record<string, React.FC<P>> = { ramai: Ramai, sewa: Sewa, kenalan: Kenalan, bak: Bak, mesin: Mesin, kabin: Kabin, van: Van, dompet: Dompet, cta: Cta };

// ============================================================ bingkai: judul, caption, transisi
const Title: React.FC<{ s: Scene; t: number; D: number; last: boolean; first: boolean }> = ({ s, t, D, last, first }) => {
  const o = last ? 1 : 1 - ramp(t, D - 0.14, D);
  const row = (k: number, node: React.ReactNode) => { const p = first ? 1 : out(t, 0.02 + k * 0.1, 0.55); return <div style={{ overflow: "hidden", padding: "4px 12px 14px 0" }}><div style={{ transform: `translateY(${(1 - p) * 115}%)` }}>{node}</div></div>; };
  return (
    <div style={{ position: "absolute", left: 76, top: 212, opacity: o, color: C.ink, whiteSpace: "pre" }}>
      {row(0, <div style={{ font: `800 88px/1.02 ${SANS}`, letterSpacing: -2.5 }}>{s.a}</div>)}
      {row(1, <div style={{ font: "italic 700 80px/1.12 'Playfair Display', serif", color: C.red }}>{s.b}</div>)}
    </div>
  );
};

const Caption: React.FC<{ s: Scene; t: number }> = ({ s, t }) => {
  // potong jadi baris pendek (maks 4 kata / tanda baca)
  const ch: Scene["words"][] = [[]];
  s.words.forEach((w, i) => { const c = ch[ch.length - 1]; c.push(w); if (i < s.words.length - 1 && ((/[,.?!:]$/.test(w.w) && c.length > 1) || c.length >= 4) && s.words.length - i > 2) ch.push([]); });
  const cur = [...ch].reverse().find((c) => t >= c[0].s - 0.12) ?? ch[0];
  const k = out(t, cur[0].s - 0.12, 0.25);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 1492, textAlign: "center", font: `800 56px/1.5 ${SANS}`, letterSpacing: -0.5, transform: `translateY(${(1 - k) * 18}px)`, opacity: k }}>
      {cur.map((w, i) => { const on = t >= w.s && (t < w.e || i === cur.length - 1 && t < w.e + 0.15), past = t >= w.e; return <span key={i} style={{ display: "inline-block", padding: "0 13px", borderRadius: 16, color: on ? "#fff" : past ? C.red : C.ink, background: on ? C.ink : "transparent", transform: `scale(${on ? 1 + 0.07 * Math.exp(-(t - w.s) * 9) : 1})` }}>{w.w}</span>; })}
    </div>
  );
};

const wipe = (p: number, off = 0) => { const x = 1090 - p * 1400 + off; return x; };
const Stage: React.FC<{ s: Scene; i: number }> = ({ s, i }) => {
  const f = useCurrentFrame() - (i ? TR / 2 : 0);
  const t = Math.max(0, f / FPS), D = s.d / FPS;
  const V = VIEW[s.id];
  const p = i ? ramp(f, -TR / 2, TR / 2) : 1;
  const x = wipe(p);
  const talk = s.words.some((w) => t > w.s && t < w.e - 0.05);
  const band = (a: number, w: number, c: string) => <polygon points={`${x - w - a + 220},0 ${x - a + 222},0 ${x - a + 2},${SCENE_H} ${x - w - a},${SCENE_H}`} fill={c} />;
  return (
    <svg width="1080" height={SCENE_H} viewBox={`0 0 1080 ${SCENE_H}`} style={{ position: "absolute", top: SCENE_Y, left: 0 }}>
      <Defs />
      <clipPath id={`w${i}`}><polygon points={p < 1 ? `${x + 220},0 3000,0 3000,${SCENE_H} ${x},${SCENE_H}` : `0,0 1080,0 1080,${SCENE_H} 0,${SCENE_H}`} /></clipPath>
      <g clipPath={`url(#w${i})`}><V t={t} D={D} talk={talk} /></g>
      {p > 0 && p < 1 && <g>{band(0, 46, C.red)}{band(46, 24, C.yellow)}</g>}
    </svg>
  );
};

const Frame: React.FC = () => {
  const f = useCurrentFrame();
  const i = Math.max(0, data.scenes.findIndex((s) => f < s.f + s.d));
  const s = data.scenes[i];
  const t = (f - s.f) / FPS;
  const pr = f / (data.durationInFrames - 1);
  return (
    <>
      <div style={{ position: "absolute", left: 76, right: 76, top: 112, display: "flex", justifyContent: "space-between", alignItems: "center", color: C.ink, font: `800 30px/1 ${SANS}`, letterSpacing: 1.5 }}>
        <span>GRAN MAX <span style={{ color: C.red }}>/</span> TEMAN USAHA</span>
        <span style={{ background: C.ink, color: "#fff", borderRadius: 40, padding: "15px 28px", fontSize: 25 }}>{i + 1} / {data.scenes.length}</span>
      </div>
      <Title s={s} t={t} D={s.d / FPS} last={i === data.scenes.length - 1} first={i === 0} />
      <Caption s={s} t={t} />
      {/* progres = mobil kecil di jalan */}
      <svg width="1080" height="130" viewBox="0 0 1080 130" style={{ position: "absolute", top: 1672, left: 0 }}>
        <path d="M76 100 H1004" stroke={C.ink} strokeOpacity=".14" strokeWidth="12" strokeLinecap="round" /><path d={`M76 100 H${76 + 928 * pr}`} stroke={C.red} strokeWidth="12" strokeLinecap="round" />
        <g transform={`translate(${mix(120, 960, pr)} 94) scale(.17)`}><Truck t={f / FPS} dist={f * 6} load={LOAD} /></g>
      </svg>
      {i === data.scenes.length - 1 && <div style={{ position: "absolute", top: 1608, width: "100%", textAlign: "center", font: `500 25px ${SANS}`, color: C.ink, opacity: 0.75 * ramp(t, 1, 1.5) }}>*Syarat & ketentuan berlaku. Ilustrasi, bukan bentuk asli unit.</div>}
    </>
  );
};

export const GranMaxAnimasi: React.FC = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all(["500 30px Montserrat", "700 30px Montserrat", "800 60px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => continueRender(h)); }, [h]);
  return (
    <AbsoluteFill style={{ background: C.cream }}>
      <Audio src={staticFile("animasi_audio.wav")} />
      {data.scenes.map((s, i) => { const pre = i ? TR / 2 : 0; return <Sequence key={s.id} from={s.f - pre} durationInFrames={s.d + pre + TR / 2} layout="none"><Stage s={s} i={i} /></Sequence>; })}
      <Frame />
    </AbsoluteFill>
  );
};
export const animasiMeta = { durationInFrames: data.durationInFrames, fps: data.fps };
