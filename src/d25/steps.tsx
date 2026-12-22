// Bagian solusi: 3 langkah pilih shade, akibat lucu (jeruk vs vanila), polling 1 atau 2. Diorama 2.5D.
import React from "react";
import { AbsoluteFill } from "remotion";
import { Title2 } from "../cakey/kit";
import { Ask, C, Cam, Chip, Cream, EV, Halo, L, Note, SANS, ST, Slots, World, cl, ez, mix, rnd, spr } from "./depth";
import { Blur, Orb, Stage } from "./ref";
import { Ball, Svg } from "./scenes";
import { Sari26 } from "./sari26";

type P = { t: number };
const INK = "#2E1A38";
const LIGHT = "#FFF0DC", MID = "#F3C3A0", DARK = "#B8713E";
const STAR = "M0 -30 L6 -6 L30 0 L6 6 L0 30 L-6 6 L-30 0 L-6 -6 Z";

const Steps: React.FC<{ t: number; t0?: number; hot?: number }> = ({ t, t0 = -9, hot }) => (
  <Slots t={t} t0={t0} hot={hot} title="3 LANGKAH" sub="Pilih shade pas" names={[["Tes", "di rahang"], ["Undertone", "cek dulu"], ["Kering", "baru pilih"]]} open={[EV.rahang + 0.25, EV.neutral - 0.02, EV.kering + 0.05]} />
);
/** latar krem di bawah kartu supaya badan tidak bocor ke area caption */
const Floor: React.FC = () => <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(255,246,243,0) 1180px,#FEF3F2 1200px)" }} />;

const Skin: React.FC = () => (
  <Svg><defs>
    <linearGradient id="hnd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFE9DB" /><stop offset="1" stopColor="#F5BEA2" /></linearGradient>
    <linearGradient id="gld" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#FFF0B8" /><stop offset="0.5" stopColor="#F2BE57" /><stop offset="1" stopColor="#C8852A" /></linearGradient>
    <linearGradient id="gls" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#F4FBFF" /><stop offset="0.45" stopColor="#CBE6F6" /><stop offset="0.55" stopColor="#F4FBFF" /><stop offset="1" stopColor="#A9CFE8" /></linearGradient>
    <linearGradient id="slv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#E2D7F8" /><stop offset="1" stopColor="#B9A6E2" /></linearGradient>
  </defs></Svg>
);
/** tangan menggenggam (kepalan + 3 garis jari + lengan ke bawah) */
const Fist: React.FC<{ arm?: number }> = ({ arm = 300 }) => (
  <g strokeLinejoin="round" strokeLinecap="round">
    <path d={`M-27 26 L-34 ${arm} H36 L29 26 Z`} fill="url(#hnd)" stroke={INK} strokeWidth={6} />
    <rect x={-42} y={-40} width={84} height={82} rx={37} fill="url(#hnd)" stroke={INK} strokeWidth={6} />
    {[-14, 5, 24].map((y) => <path key={y} d={`M-38 ${y} H-10`} stroke={INK} strokeWidth={3.5} opacity={0.6} />)}
    <path d="M36 -10 C14 -22 -6 -16 -14 -2 C-6 8 14 8 34 14" fill="url(#hnd)" stroke={INK} strokeWidth={5} />
  </g>
);
const Mirror: React.FC<{ t: number }> = ({ t }) => (
  <g>
    <rect x={-13} y={120} width={26} height={150} rx={13} fill="url(#gld)" stroke={INK} strokeWidth={6} />
    <ellipse rx={104} ry={128} fill="url(#gld)" stroke={INK} strokeWidth={7} /><ellipse rx={85} ry={108} fill="url(#gls)" stroke={INK} strokeWidth={5} />
    <g transform={`translate(${Math.sin(t * 0.9) * 12} 0)`}><path d="M-44 28 L16 -62 M-20 48 L40 -42" stroke="#fff" strokeWidth={11} strokeLinecap="round" opacity={0.85} /></g>
    <g transform="translate(0 214)"><Fist /></g>
  </g>
);
const Brush: React.FC<{ c: string }> = ({ c }) => (
  <g>
    <g transform="rotate(-38)"><rect x={-13} y={34} width={26} height={150} rx={13} fill={C.plum} stroke={INK} strokeWidth={5} /><rect x={-17} y={16} width={34} height={30} rx={6} fill="url(#gld)" stroke={INK} strokeWidth={5} /><path d="M-17 18 C-22 -12 -10 -34 0 -36 C10 -34 22 -12 17 18 Z" fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" /></g>
    <g transform="translate(88 128) rotate(-24)"><Fist arm={330} /></g>
  </g>
);
/** tiga goresan foundation di garis rahang (koordinat wajah) */
const Swatch: React.FC<{ p: number[]; cs?: string[]; blend?: number; t?: number; ring?: number }> = ({ p, cs = [LIGHT, MID, DARK], blend = 0, ring = -1 }) => (
  <g>
    {[[52, 116], [78, 102], [100, 80]].map(([x, y], i) => p[i] > 0.01 ? (
      <g key={i} transform={`translate(${x} ${y}) rotate(24)`} opacity={i === 1 ? 1 - blend * 0.72 : 1}>
        <rect x={-10} y={-25} width={20} height={50 * p[i]} rx={10} fill={cs[i]} stroke={mix(cs[i], "#5A2A1A", 0.35)} strokeWidth={i === 1 ? 1.6 * (1 - blend) : 1.6} />
        <rect x={-5} y={-18} width={4} height={28 * p[i]} rx={2} fill="#fff" opacity={0.55} />
      </g>
    ) : null)}
    {ring >= 0 ? (() => { const Q = [[52, 116], [78, 102], [100, 80]]; const i = Math.min(1, Math.floor(ring)), u = ring - i; return <g transform={`translate(${Q[i][0] + (Q[i + 1][0] - Q[i][0]) * u} ${Q[i][1] + (Q[i + 1][1] - Q[i][1]) * u})`}><ellipse rx={24} ry={36} transform="rotate(24)" fill="none" stroke={C.pink} strokeWidth={5} /></g>; })() : null}
  </g>
);

// ---------------------------------------------------------------- LANGKAH 1
export const Tes: React.FC<P> = ({ t }) => {
  const a = t - ST.tes, w = ez(t, EV.tunggu - 0.12, EV.tunggu + 0.3), sun = ez(t, EV.periksa - 0.1, EV.alami);
  const near = ez(t, EV.aplikasi, EV.rahang) * (1 - w);
  const yaw = -0.55 * near + Math.sin(t * 0.8) * 0.4 + 0.5 * w;
  const cam: Cam = { x: -24 + near * 30 + Math.sin(t * 0.7) * 10, y: near * 26, z: 10 + near * 70 + a * 6, ap: 9, roll: Math.sin(t * 0.5) * 0.7 };
  const sw = ["aplikasi", "sedikit", "rahang"].map((k) => ez(t, EV[k], EV[k] + 0.3));
  const k = sw[0] + sw[1] + sw[2]; // 0..3 posisi kuas
  const q = [[52, 116], [78, 102], [100, 80]], i = Math.min(2, Math.floor(k)), S = 1.2, Y = -4;
  const arrive = spr(t, ST.tes + 0.02, 14, 150) * (1 - w);
  const bx = q[i][0] * S + yaw * 12, by = q[i][1] * S + Y + (k % 1) * 30 * (k < 3 ? 1 : 0);
  const cs = [mix(LIGHT, "#F3D6B6", sun), mix(MID, "#E9AE84", sun), mix(DARK, "#8E4F28", sun)];
  return (
    <Stage>
      <Blur /><Skin />
      <World cam={cam}>
        <Cream t={t} seed="ts" /><Halo t={t} y={20} r={330} z={300} />
        <L z={380} x={-330} y={-250} s={sun}><g><circle r={190} fill="#FFE08A" opacity={0.4} filter="url(#rb)" /><g transform={`rotate(${t * 14})`}>{Array.from({ length: 12 }, (_, j) => <rect key={j} x={-8} y={-138} width={16} height={36} rx={8} fill="#F6B84B" transform={`rotate(${j * 30})`} />)}</g><circle r={90} fill="#FFDC74" /><ellipse cx={-28} cy={-34} rx={24} ry={14} fill="#fff" opacity={0.9} transform="rotate(-35 -28 -34)" /></g></L>
        <L z={0} x={-10} y={Y} s={S}><Sari26 id="ts" t={t} yaw={yaw} pitch={Math.sin(t) * 0.3} mood={0.75} look={[near * -5 + w * 4, near * 3]} jaw={<Swatch p={sw} cs={cs} />} /></L>
        <L z={-150} x={-300 - (1 - spr(t, ST.tes - 0.1, 14, 130)) * 300} y={10 + Math.sin(t * 1.6) * 6} s={0.8} rot={-7 + Math.sin(t * 1.2) * 2}><Mirror t={t} /></L>
        {arrive > 0.01 ? <L z={-60} x={bx - 10 + (1 - arrive) * 420} y={by + (1 - arrive) * 330} s={0.86}><Brush c={[LIGHT, MID, DARK][i]} /></L> : null}
        <L z={-120} x={262} y={-90 + Math.sin(t * 1.7) * 6} s={0.82 * spr(t, EV.tunggu - 0.02, 12, 160)} rot={3}>
          <ellipse cx={8} cy={24} rx={92} ry={90} fill="#7A2A50" opacity={0.22} filter="url(#rb)" /><circle cy={8} r={90} fill="#8E1F50" /><circle r={90} fill="#D63E7C" /><circle r={78} fill="#fff" />
          <path d={(() => { const u = 0.5 * ez(t, EV.tunggu + 0.1, EV.menit + 0.3); const an = u * 2 * Math.PI; return `M0 0 L0 -68 A68 68 0 ${u > 0.5 ? 1 : 0} 1 ${68 * Math.sin(an)} ${-68 * Math.cos(an)} Z`; })()} fill="#FFC7DB" />
          {Array.from({ length: 12 }, (_, j) => <rect key={j} x={-3} y={-70} width={6} height={j % 3 ? 9 : 16} rx={3} fill={C.plum} transform={`rotate(${j * 30})`} />)}
          <rect x={-4} y={-62} width={8} height={68} rx={4} fill={C.pink} transform={`rotate(${180 * ez(t, EV.tunggu + 0.1, EV.menit + 0.3)})`} /><circle r={9} fill="#E8A53C" />
          <g transform="translate(0 116)"><rect x={-118} y={-24} width={236} height={56} rx={28} fill="#1D0F24" /><rect x={-118} y={-29} width={236} height={56} rx={28} fill={C.plum} /><text textAnchor="middle" y={9} fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff">15–30 MENIT</text></g>
        </L>
      </World>
      {sun > 0.01 ? <AbsoluteFill style={{ mixBlendMode: "soft-light", opacity: sun * 0.8, clipPath: "inset(560px 0 640px 0)", background: `linear-gradient(${118 + Math.sin(t) * 4}deg, rgba(255,232,150,.95) 0%, rgba(255,232,150,0) 26%, rgba(255,240,180,.85) 34%, rgba(255,240,180,0) 52%, rgba(255,240,180,.6) 60%, rgba(255,240,180,0) 74%)` }} /> : null}
      <Floor />
      <Title2 t={t} t0={(w < 0.5 ? ST.tes : EV.tunggu) + 0.02} kicker="LANGKAH 1" lines={w < 0.5 ? [["Sebelum beli,"], [{ i: "tes dulu" }]] : [["Tunggu, lalu cek"], [{ i: "di cahaya alami" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={822} y={790} text="RAHANG" s={spr(t, EV.rahang - 0.05, 12, 190) * (1 - w)} size={31} bg={C.pink} line={[668, 968]} />
      <Chip x={250} y={650} text="CAHAYA ALAMI" s={spr(t, EV.alami - 0.45, 12, 190)} size={29} bg="#E08A12" />
      <Steps t={t} t0={ST.tes + 0.05} hot={0} /><Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- LANGKAH 2
export const Under: React.FC<P> = ({ t }) => {
  const a = t - ST.under;
  const st = t < EV.warm - 0.05 ? -1 : t < EV.cool - 0.05 ? 0 : t < EV.neutral - 0.05 ? 1 : 2;
  const on = (i: number, k: string, n?: string) => ez(t, EV[k] - 0.1, EV[k] + 0.18) * (n ? 1 - ez(t, EV[n] - 0.1, EV[n] + 0.18) : 1) + i * 0;
  const wA = on(0, "warm", "cool"), cA = on(0, "cool", "neutral");
  const yaw = 0.7 + Math.sin(t * 0.8) * 0.35;
  const cam: Cam = { x: 26 - a * 10, y: 0, z: 10 + a * 12, ap: 9, roll: -0.4 };
  const lens = spr(t, ST.under + 0.05, 12, 130);
  const skin = mix(mix("#F5C6A6", "#F2C07E", wA), "#F6BFC4", cA);
  const vein = mix(mix("#7FA48E", "#5FA05A", wA), "#6C6CC8", cA), vein2 = mix(mix("#9A86B8", "#7DB070", wA), "#8A62C4", cA);
  const N: [string, string, string][] = [["warm", "WARM", "#E39A2D"], ["cool", "COOL", "#D8558F"], ["neutral", "NEUTRAL", "#B98462"]];
  return (
    <Stage>
      <Blur /><Skin /><Svg><defs><Ball id="uw" c={["#FFE9A8", "#E9A83C", "#9A5E12"]} /><Ball id="uc" c={["#FFD0E0", "#E0709C", "#8E2C5C"]} /><Ball id="un" c={["#FBE3CC", "#D3A17C", "#865638"]} /><clipPath id="ulp"><circle r={162} /></clipPath></defs></Svg>
      <World cam={cam}>
        <Cream t={t} seed="un" /><Halo t={t} y={10} r={330} z={300} />
        <L z={30} x={-172} y={-12} s={1.1}><Sari26 id="un" t={t} yaw={yaw} pitch={0.2} mood={0.75} look={[5, 1]} tint={["#FFE3C0", "#F2BE86", 0]} jaw={<Swatch p={[1, 1, 1]} cs={["#F3D6B6", "#E9AE84", "#8E4F28"]} />} /></L>
        <L z={-110} x={184} y={-92 + Math.sin(t * 1.7) * 7} s={lens} rot={Math.sin(t) * 1.4}>
          <circle r={176} cy={26} fill="#5B2440" opacity={0.26} filter="url(#rb)" /><circle r={178} fill={C.plum} /><circle r={166} fill="#fff" /><circle r={160} fill="#FDF1EA" />
          <g clipPath="url(#ulp)"><path d="M-104 -200 C-92 -60 -96 60 -118 200 H122 C98 60 92 -60 108 -200 Z" fill={skin} stroke={INK} strokeWidth={5} /><path d="M-104 -200 C-92 -60 -96 60 -118 200 H-76 C-60 60 -58 -60 -70 -200 Z" fill="#fff" opacity={0.25} />
            <path d="M-6 -190 C16 -110 -22 -60 2 -8 C22 40 -44 90 -50 190" stroke={vein} strokeWidth={12} fill="none" strokeLinecap="round" opacity={0.72} /><path d="M2 -8 C40 10 50 70 62 190" stroke={vein2} strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.65} /><path d="M-8 -70 C-40 -50 -56 -20 -62 20" stroke={vein2} strokeWidth={7} fill="none" strokeLinecap="round" opacity={0.55} />
            <path d="M-90 128 Q0 146 96 126 M-92 146 Q0 162 98 144" stroke="#B26B54" strokeWidth={4} fill="none" opacity={0.5} /></g>
          <path d="M-126 -78 A148 148 0 0 1 -30 -145" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.95} />
        </L>
      </World>
      <Floor />
      {/* pilihan undertone */}
      <Svg>{N.map(([k, n, c], i) => {
        const s = spr(t, EV.under + 0.1 + i * 0.09, 12, 180), h = st === i ? 1 : 0, b = st === i ? spr(t, EV[k] - 0.05, 9, 220) : 0;
        return <g key={k} transform={`translate(${210 + i * 290} 1052) scale(${s * (1 + b * 0.12)})`}><rect x={-126} y={-28} width={252} height={70} rx={35} fill={h ? mix(c, "#1A0A18", 0.45) : "#C9B6CC"} /><rect x={-126} y={-36} width={252} height={70} rx={35} fill={h ? c : "#fff"} stroke={h ? "#fff" : C.plum} strokeWidth={5} /><g transform="translate(-88 -1)"><Orb r={27} f={`url(#u${k[0]})`} /></g><text x={24} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={h ? "#fff" : C.plum}>{n}</text></g>;
      })}</Svg>
      <Chip x={736} y={958} text={st === 0 ? "urat kehijauan" : st === 1 ? "urat kebiruan" : st === 2 ? "campuran" : "cek urat nadi"} s={spr(t, ST.under + 0.4, 12, 190)} size={27} />
      <Title2 t={t} t0={ST.under + 0.02} kicker="LANGKAH 2" lines={[["Kenali"], [{ i: "undertone kamu" }]]} color={C.pink} hl="#FFE3A0" />
      <Steps t={t} hot={1} />
      <Ask t={t} t0={EV.warm} t1={99} y={1520} text="Ketik" word="WARM / COOL / NEUTRAL" /><Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- LANGKAH 3
export const Pilih: React.FC<P> = ({ t }) => {
  const a = t - ST.pilih;
  const bl = ez(t, EV.menyatu, EV.menyatu + 0.6), done = spr(t, EV.kering + 0.05, 10, 200);
  const ring = t < EV.menyatu - 0.1 ? 2 - 2 * ez(t, ST.pilih + 0.35, ST.pilih + 0.75) : ez(t, EV.menyatu - 0.1, EV.menyatu + 0.12);
  const yaw = -0.5 + Math.sin(t * 0.8) * 0.3;
  const cam: Cam = { x: 20 + a * 6, y: 14, z: 30 + 60 * ez(t, ST.pilih, EV.menyatu + 0.3), ap: 9, roll: 0.5 };
  const dry = ez(t, EV.menyatu + 0.7, EV.kering + 0.2);
  return (
    <Stage>
      <Blur /><Skin />
      <World cam={cam}>
        <Cream t={t} seed="pl" /><Halo t={t} y={20} r={330} z={300} />
        <L z={0} x={0} y={-4} s={1.2}><Sari26 id="pl" t={t} yaw={yaw} pitch={0.1} mood={0.75 + 0.25 * done} look={[-4, 2]} jaw={<><Swatch p={[1, 1, 1]} cs={["#F3D6B6", "#FBD0B6", "#8E4F28"]} blend={bl} ring={done > 0.5 ? undefined : ring} />{bl > 0.05 ? [[78, 78], [66, 100], [96, 106]].map(([x, y], i) => <path key={i} transform={`translate(${x} ${y}) scale(${0.55 * bl * (0.6 + 0.5 * Math.sin(t * 7 + i * 2))})`} d={STAR} fill="#fff" />) : null}</>} /></L>
        <L z={-150} x={-296} y={10 + Math.sin(t * 1.6) * 6} s={0.8} rot={-7 + Math.sin(t * 1.2) * 2}><Mirror t={t} /></L>
        {/* tetes basah -> kering */}
        {[0, 1, 2, 3].map((i) => { const u = ((t * 0.7 + i / 4) % 1); return <L key={i} z={-90} x={236 + Math.sin(u * 7 + i) * 26} y={90 - u * 190} s={0.5} o={dry > 0 && dry < 1 ? Math.sin(u * 3.14) : 0}><path d="M0 -34 C10 -14 25 0 25 15 C25 31 14 40 0 40 C-14 40 -25 31 -25 15 C-25 0 -10 -14 0 -34 Z" fill="#8FD6F0" stroke="#4FA8D0" strokeWidth={5} /></L>; })}
        <L z={-140} x={256} y={-60} s={done * 0.85} rot={(1 - done) * -60}><circle cy={12} r={76} fill="#0C6B4C" /><circle r={76} fill="#1FA777" stroke="#fff" strokeWidth={8} /><path d="M-34 2 L-10 28 L36 -24" stroke="#fff" strokeWidth={17} fill="none" strokeLinecap="round" strokeLinejoin="round" /></L>
      </World>
      <Floor />
      <Title2 t={t} t0={ST.pilih + 0.02} kicker="LANGKAH 3" lines={[["Pilih shade"], [{ i: "setelah kering" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={744} y={1050} text={done > 0.4 ? "SUDAH KERING" : "PALING MENYATU"} s={spr(t, EV.menyatu, 12, 190)} size={29} bg={done > 0.4 ? "#1FA777" : C.pink} />
      <Steps t={t} hot={2} />
      <Ask t={t} t0={EV.kering + 0.1} t1={99} y={1520} text="Siap coba? Ketik" word="SIAP" /><Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- JANGAN SAMPAI
export const Jeruk: React.FC<P> = ({ t }) => {
  const a = t - ST.jeruk;
  const org = ez(t, EV.jangan + 0.35, EV.jeruk + 0.1), glow = ez(t, EV.glowing - 0.2, EV.glowing + 0.2) * (1 - ez(t, EV.jangan, EV.jangan + 0.3));
  const van = ez(t, EV.leher, EV.vanila);
  const fr = spr(t, EV.jeruk - 0.1, 9, 170), ic = spr(t, EV.vanila - 0.12, 9, 170);
  const cam: Cam = { x: -16 + a * 8, y: 12 * van, z: 10 + 40 * van + a * 4, ap: 10, roll: Math.sin(t * 0.6) * 0.8 };
  const shake = t > EV.jeruk ? Math.exp(-(t - EV.jeruk) * 6) * Math.sin((t - EV.jeruk) * 45) * 8 : 0;
  return (
    <Stage>
      <Blur /><Svg><defs><Ball id="jr" c={["#FFD28A", "#F58A1E", "#B34E06"]} /><linearGradient id="cn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#F0BE74" /><stop offset="1" stopColor="#C07E36" /></linearGradient><Ball id="vn" c={["#FFFFFF", "#FFF0CC", "#D9B87E"]} /></defs></Svg>
      <World cam={cam}>
        <Cream t={t} seed="jr" /><Halo t={t} y={20} r={330} z={300} />
        <L z={160} o={glow}><circle r={330} fill="#FFE9A0" opacity={0.6} filter="url(#rb)" /></L>
        <L z={0} x={shake} y={-20} s={1.16}><Sari26 id="jr" t={t} yaw={Math.sin(t * 0.8) * 0.6} pitch={van * 0.5} mood={org < 0.4 ? 0.95 : 0} omg={ez(t, EV.jeruk - 0.15, EV.jeruk + 0.05)} look={[org * 5 - van * 10, van * 8]} tint={["#F0A04C", "#D9742C", org]} neck={mix("#F2B79C", "#FFF1D6", van)} /></L>
        {glow > 0.02 ? [[-190, -150], [200, -120], [-230, 60], [230, 90], [120, -250]].map(([x, y], i) => <L key={i} z={-60 - i * 30} x={x} y={y} s={glow * (0.9 + 0.5 * Math.sin(t * 7 + i * 1.7))} rot={t * 40}><path d={STAR} fill="#FFC94A" /></L>) : null}
        <L z={-170} x={250} y={-120 + Math.sin(t * 2) * 8} s={fr} rot={Math.sin(t * 1.5) * 6}><circle r={92} cy={22} fill="#7A2A10" opacity={0.25} filter="url(#rb)" /><circle r={92} fill="url(#jr)" stroke={INK} strokeWidth={6} />{Array.from({ length: 16 }, (_, i) => <circle key={i} cx={(rnd(`jx${i}`) - 0.5) * 120} cy={(rnd(`jy${i}`) - 0.3) * 100} r={2.6} fill="#B9560A" opacity={0.5} />)}<ellipse cx={-34} cy={-40} rx={24} ry={14} fill="#fff" opacity={0.85} transform="rotate(-35 -34 -40)" /><path d="M0 -90 C14 -132 62 -134 82 -112 C60 -88 24 -80 0 -90 Z" fill="#3FA06A" stroke={INK} strokeWidth={5} strokeLinejoin="round" /><path d="M0 -88 V-108" stroke={INK} strokeWidth={8} strokeLinecap="round" /></L>
        <L z={-190} x={-262} y={70 + Math.sin(t * 2 + 1) * 8} s={ic * 0.92} rot={-8 + Math.sin(t * 1.5) * 5}><path d="M-52 10 L0 146 L52 10 Z" fill="url(#cn)" stroke={INK} strokeWidth={6} strokeLinejoin="round" /><path d="M-36 40 L22 86 M-14 14 L36 50 M36 40 L-22 86 M14 14 L-36 50" stroke="#8E5520" strokeWidth={4} opacity={0.7} />{[[0, -4, 62, 34], [0, -44, 48, 30], [0, -80, 33, 24], [0, -108, 17, 17]].map(([x, y, rx, ry], i) => <ellipse key={i} cx={x} cy={y} rx={rx} ry={ry} fill="url(#vn)" stroke={INK} strokeWidth={5} />)}</L>
      </World>
      <Floor />
      <div style={{ position: "absolute", left: 60, top: 1118, width: 880, height: 150, boxSizing: "border-box", borderRadius: 36, background: "#fff", border: `5px solid ${C.plum}`, boxShadow: "0 9px 0 rgba(240,67,127,.35), 0 30px 46px rgba(110,30,70,.2)", display: "flex", gap: 18, padding: 18, fontFamily: SANS, fontWeight: 900, color: C.plum }}>
        {([["MUKA", org > 0.5 ? "ORANYE" : glow > 0.4 ? "GLOWING" : "…", org > 0.5 ? "#EE8B2C" : "#FFE3EC", fr], ["LEHER", van > 0.6 ? "VANILA" : "…", van > 0.6 ? "#FFF0CC" : "#FFE3EC", ic]] as const).map(([l, v, bg, s]) => <div key={l} style={{ flex: 1, borderRadius: 22, background: bg, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 30px", fontSize: 38, transform: `scale(${1 + 0.07 * Math.sin(cl(s) * 3.14)})` }}><span style={{ fontSize: 28, opacity: 0.8 }}>{l}</span>{v}</div>)}
      </div>
      <Title2 t={t} t0={(t < EV.jangan - 0.1 ? ST.jeruk : EV.jangan - 0.1) + 0.02} kicker={t < EV.jangan - 0.1 ? "NIATNYA" : "JANGAN SAMPAI"} lines={t < EV.jangan - 0.1 ? [["Mau tampil"], [{ i: "glowing" }]] : [["Muka jeruk,"], [{ i: "leher vanila" }]]} color={C.pink} hl="#FFE3A0" />
      <Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- POLLING
export const PollScene: React.FC<P> = ({ t }) => {
  const a = t - ST.poll;
  const vs = spr(t, EV.atau - 0.05, 8, 240), ban = spr(t, EV.server + 0.25, 11, 190);
  const cam: Cam = { x: Math.sin(t * 0.6) * 24, y: 0, z: a * 6, ap: 12 };
  const T = [
    { k: 1, x: 60, c: "#C8501C", l: "#FFE4CF", n: "MAKIN GELAP", t0: EV.makin, tint: ["#C98047", "#9A5428"] as const, neck: "#F2B79C", hit: EV.gelap4 },
    { k: 2, x: 512, c: "#6A3CC0", l: "#E9DEFF", n: "BEDA SERVER", t0: EV.putih2 - 0.35, tint: ["#FFFDF8", "#F3EAE4"] as const, neck: "#C68A62", hit: EV.leher2 },
  ];
  const act = t > EV.server + 0.5 ? (Math.floor((t - EV.server) / 0.6) % 2) : -1;
  return (
    <Stage>
      <Blur />
      <World cam={cam}><Cream t={t} seed="po" /></World>
      {T.map((q, i) => {
        const s = spr(t, ST.poll + 0.1 + i * 0.14, 13, 140), f = ez(t, q.t0 - 0.1, q.t0 + 0.35), open = f > 0.5;
        const ry = (i ? -1 : 1) * (9 + Math.sin(t * 1.1 + i) * 3) * (1 - 0.4 * f) + (open ? (1 - f) * -180 : f * 180);
        const bump = 1 + (act === i ? 0.03 : 0) + 0.05 * Math.sin(cl((t - q.hit) / 0.35) * 3.14);
        return (
          <div key={q.k} style={{ position: "absolute", left: q.x, top: 596, width: 428, height: 500, perspective: 1300, transform: `translateY(${(1 - s) * 500}px) scale(${bump})`, opacity: cl(s * 1.5) }}>
            <div style={{ position: "absolute", inset: 0, borderRadius: 44, transform: `rotateY(${ry}deg)`, overflow: "hidden", background: open ? `linear-gradient(180deg,#fff,${q.l})` : `linear-gradient(160deg,${mix(q.c, "#ffffff", 0.25)},${q.c})`, border: `8px solid ${q.c}`, boxSizing: "border-box", boxShadow: `0 14px 0 ${mix(q.c, "#1A0A18", 0.45)}, 0 40px 54px rgba(80,20,60,.3)` }}>
              {open ? <svg width={412} height={484} style={{ position: "absolute", inset: 0 }}>
                <circle cx={206} cy={210} r={180} fill="none" stroke={q.c} strokeWidth={4} strokeDasharray="4 16" opacity={0.4} transform={`rotate(${t * 9} 206 210)`} />
                <g transform={`translate(${206 + Math.sin(t * 1.1 + i) * 5} 222) scale(0.93)`}><Sari26 id={`p${i}`} t={t + i * 1.3} yaw={Math.sin(t * 1.1 + i) * 0.7} mood={i ? 0.7 : 0} omg={i ? 0 : ez(t, EV.gelap4 - 0.2, EV.gelap4)} look={[i ? -5 : 5, 2]} tint={[q.tint[0], q.tint[1], i ? 1 : ez(t, EV.makin + 0.1, EV.gelap4 + 0.1)]} neck={q.neck} /></g>
              </svg> : <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: SANS, fontWeight: 900, fontSize: 230, color: "#fff" }}>?</div>}
              {open ? <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 92, background: q.c, color: "#fff", fontFamily: SANS, fontWeight: 900, fontSize: 37, display: "flex", alignItems: "center", justifyContent: "center" }}>{q.n}</div> : null}
            </div>
            <div style={{ position: "absolute", left: -6, top: -22, width: 96, height: 96, borderRadius: 48, background: q.c, border: "7px solid #fff", boxSizing: "border-box", boxShadow: "0 8px 16px rgba(60,10,40,.35)", color: "#fff", fontFamily: SANS, fontWeight: 900, fontSize: 52, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${1 + (act === i ? 0.16 : 0)})` }}>{q.k}</div>
          </div>
        );
      })}
      {vs > 0.01 ? <div style={{ position: "absolute", left: 438, top: 776, width: 124, height: 124, borderRadius: 62, transform: `scale(${vs}) rotate(${(1 - vs) * 120 - 8}deg)`, background: "radial-gradient(circle at 35% 28%,#FFF3C4,#F6B84B 55%,#C07A1C)", border: "7px solid #fff", boxSizing: "border-box", boxShadow: "0 12px 22px rgba(80,30,10,.4)", fontFamily: SANS, fontWeight: 900, fontSize: 50, color: C.plum, display: "flex", alignItems: "center", justifyContent: "center" }}>VS</div> : null}
      <div style={{ position: "absolute", left: 60, width: 880, top: 1158, display: "flex", justifyContent: "center", transform: `scale(${ban * (1 + 0.025 * Math.sin(t * 6))})` }}><div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 48, color: "#fff", background: "linear-gradient(180deg,#F95C90,#E8306D)", border: "6px solid #fff", borderRadius: 60, padding: "16px 50px", boxShadow: "0 10px 0 #9A1748, 0 30px 40px rgba(80,10,60,.3)" }}>Ketik 1 atau 2 di komen</div></div>
      <Title2 t={t} t0={ST.poll + 0.05} kicker="KAMU?" lines={[["Foundation kamu"], [{ i: "tim yang mana?" }]]} color={C.pink} hl="#FFE3A0" />
    </Stage>
  );
};
