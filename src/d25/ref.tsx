// Adegan mengikuti komposisi video acuan (Foundation-Pink), dibangun ulang sebagai diorama 2.5D.
import React from "react";
import { AbsoluteFill } from "remotion";
import { Title2 } from "../cakey/kit";
import { Ask, C, Cam, Chip, Cream, EV, Halo, L, Note, SANS, ST, Slots, World, cl, ez, mix, proj, rnd, spr, useCam } from "./depth";
import { Ball, Cells, Cloud, Oil, OilDef, SH, Svg, waveEdge } from "./scenes";
import { Sari26 } from "./sari26";

type P = { t: number };
const BG = "linear-gradient(180deg,#FFF3F2,#FFF7F4 45%,#FDEBEE)";
const Stage: React.FC<{ children: React.ReactNode }> = ({ children }) => <AbsoluteFill style={{ background: BG, overflow: "hidden" }}>{children}</AbsoluteFill>;
const Orb: React.FC<{ r: number; f: string }> = ({ r, f }) => <g><circle r={r} fill={f} /><ellipse cx={-r * 0.36} cy={-r * 0.44} rx={r * 0.26} ry={r * 0.15} fill="#fff" opacity={0.9} transform={`rotate(-35 ${-r * 0.36} ${-r * 0.44})`} /></g>;
const Blur: React.FC = () => <Svg><defs><filter id="rb" x="-60%" y="-100%" width="220%" height="300%"><feGaussianBlur stdDeviation="14" /></filter></defs></Svg>;

// ---------------------------------------------------------------- 01 HOOK
const Clock: React.FC<{ h: number }> = ({ h }) => (
  <g>
    <ellipse cx={10} cy={26} rx={84} ry={82} fill="#7A2A50" opacity={0.22} filter="url(#rb)" />
    <circle cy={8} r={82} fill="#8E1F50" /><circle r={82} fill="#D63E7C" /><circle r={72} fill="#fff" /><path d="M-56 -40 A70 70 0 0 1 40 -56 A100 100 0 0 0 -56 -40 Z" fill="#F6E4EC" />
    {Array.from({ length: 12 }, (_, i) => <rect key={i} x={-2.5} y={-64} width={5} height={i % 3 ? 9 : 15} rx={2.5} fill={C.plum} transform={`rotate(${i * 30})`} />)}
    <rect x={-4.5} y={-38} width={9} height={44} rx={4.5} fill={C.plum} transform={`rotate(${h * 30})`} /><rect x={-3} y={-56} width={6} height={66} rx={3} fill={C.pink} transform={`rotate(${h * 360})`} /><circle r={8} fill="#E8A53C" />
    <g transform="translate(0 104)"><rect x={-84} y={-24} width={168} height={54} rx={27} fill="#1D0F24" /><rect x={-84} y={-29} width={168} height={54} rx={27} fill={C.plum} /><text textAnchor="middle" y={9} fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff">2 JAM</text></g>
  </g>
);
export const Hook: React.FC<P> = ({ t }) => {
  const p = ez(t, 0, 7.6);
  const back = ez(t, EV.wajah - 0.1, EV.cerah + 0.15), dark = ez(t, EV.tiba + 0.1, EV.gelap), rest = ez(t, EV.oren - 0.6, EV.oren + 0.1);
  const split = t < EV.tiba ? back * 150 : 150 - dark * 250 + rest * 100;
  const mood = t < EV.wajah ? 0.75 : t < EV.tiba ? 0.75 + back * 0.25 : 1 - 1.7 * dark;
  const yaw = Math.sin(t * 0.8 - 0.4) * 0.85;
  const cam: Cam = { x: -46 + 92 * p + Math.sin(t * 0.7) * 14, y: -yaw * 6, z: 120 - 90 * ez(t, 0, 2.4) + 80 * ez(t, EV.tiba, EV.oren), ap: 18, roll: -0.8 + 1.4 * p };
  const S = 1.17, Y = 46;
  const pt = (x: number, y: number) => { const q = proj(cam, x * S, y * S + Y, 0); return [q.X, q.Y] as [number, number]; };
  const g = (k: string) => spr(t, EV[k] - 0.05, 12, 190);
  const lab = (k: number) => cl(spr(t, -0.3 + k * 0.1, 12, 180) - ez(t, EV.wajah - 0.2, EV.wajah + 0.1) + (t > EV.berubah ? spr(t, EV.berubah + k * 0.12, 12, 180) : 0), 0, 1.1);
  const sm = pt(split, -146);
  return (
    <Stage>
      <Blur />
      <World cam={cam}>
        <Cream t={t} seed="hk" />
        <Halo t={t} y={40} r={350} z={300} />
        <L z={60} y={360}><ellipse rx={330} ry={300} cy={-160} cx={40} fill="#8E2F55" opacity={0.2} filter="url(#rb)" /></L>
        <L z={0} y={Y} s={S}><Sari26 t={t} yaw={yaw} pitch={Math.sin(t * 0.95) * 0.5} split={split} mood={mood} look={[yaw * 4, dark * 3]} /></L>
        <L z={-150} x={-338} y={-10 + Math.sin(t * 1.6) * 8} s={0.84} rot={-5 + Math.sin(t) * 2}><Clock h={12 + 2 * ez(t, 0, EV.jam + 0.7) - 2 * back + 2 * dark} /></L>
        <L z={-420} x={330} y={-300} rot={t * 20} o={0.8}><path d="M0 -40 L9 -9 L40 0 L9 9 L0 40 L-9 9 L-40 0 L-9 -9 Z" fill="#FF9DBE" /></L>
      </World>
      {/* di bawah kartu: kembali ke krem */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(255,246,243,0) 1180px,#FEF3F2 1200px)" }} />
      {split < 130 && split > -130 ? <Svg><g transform={`translate(${sm[0]} ${sm[1]}) rotate(${t * 60}) scale(${1 + 0.25 * Math.sin(t * 8)})`}><circle r={30} fill="#FFF6D0" opacity={0.6} filter="url(#rb)" /><path d="M0 -34 L6 -6 L34 0 L6 6 L0 34 L-6 6 L-34 0 L-6 -6 Z" fill="#fff" /></g></Svg> : null}
      <Title2 t={t} t0={-0.6} kicker="BARU 2 JAM" lines={[["Foundation-nya"], [{ i: "berubah warna?" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={296} y={640} text="PAGI" s={lab(0)} bg={C.plum} size={32} /><Chip x={724} y={640} text="2 JAM KEMUDIAN" s={lab(1)} bg={C.pink} size={32} />
      {([["gelap", "GELAP", 790, [92, -50]], ["kusam", "KUSAM", 890, [104, 20]], ["oren", "ORANYE", 990, [72, 92]]] as const).map(([k, tx, y, q]) => <Chip key={k} x={868} y={y} text={tx} s={g(k)} bg={C.pink} line={pt(q[0], q[1])} />)}
      <Ask t={t} t0={EV.jam + 0.3} t1={EV.tiba + 0.1} y={1486} text="Kamu pernah juga? Ketik" word="PERNAH" />
      <Slots t={t} t0={-1} hot={t < 2.4 ? 2 : -1} />
    </Stage>
  );
};

// ---------------------------------------------------------------- 02 BELI
export const Beli: React.FC<P> = ({ t }) => {
  const a = t - ST.beli;
  const pick = 2 - ez(t, EV.dua - 0.1, EV.dua + 0.14) - ez(t, EV.tingkat + 0.12, EV.tingkat + 0.36);
  const cam: Cam = { x: -36 + 26 * a, y: 10 - 16 * a, z: -60 + 46 * a, ap: 20, roll: 0.9 - a * 0.6 };
  const fly = ez(t, EV.putih - 0.32, EV.putih + 0.02), drop = ez(t, EV.putih + 0.02, EV.putih + 0.24);
  const land = t > EV.putih + 0.24 ? Math.exp(-(t - EV.putih - 0.24) * 7) * Math.sin((t - EV.putih - 0.24) * 30) : 0;
  const cols = [...SH].reverse();
  const cart = spr(t, ST.beli + 0.15, 13, 120);
  const cx = 150 + (1 - cart) * 700;
  const bx = 0 + fly * cx, by = -380 + fly * -20 + drop * 455;
  return (
    <Stage>
      <Blur /><Svg><defs>{cols.map((c, i) => <Ball key={i} id={`sw${i}`} c={[mix(c, "#ffffff", 0.35), c, mix(c, "#3A140C", 0.55)]} />)}
        <linearGradient id="ckt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FF7FAB" /><stop offset="1" stopColor="#E22E6E" /></linearGradient><linearGradient id="bto" x1="0" x2="1"><stop offset="0" stopColor="#D9A98A" /><stop offset="0.25" stopColor="#FFF4EA" /><stop offset="0.7" stopColor="#F8DEC6" /><stop offset="1" stopColor="#D09C7C" /></linearGradient></defs></Svg>
      <World cam={cam}>
        <Cream t={t} seed="bl" /><Halo t={t} y={20} r={350} />
        {/* deret bola shade melengkung ke dalam */}
        {cols.map((c, i) => {
          const sel = cl(1 - Math.abs(i - pick));
          const u = (i - 2) / 2, x = u * 335, z = 130 * u * u - sel * 90, s = spr(t, ST.beli - 0.05 + i * 0.06, 11, 170) * (1 + sel * 0.2);
          return <React.Fragment key={i}>
            <L z={z + 20} x={x} y={-36}><ellipse rx={76} ry={15} fill="#8E2F55" opacity={0.26} filter="url(#rb)" /></L>
            <L z={z} x={x} y={-134 - sel * 14 + Math.sin(t * 2.2 + i) * 5} s={s}><Orb r={78} f={`url(#sw${i})`} />{sel > 0.02 ? <circle r={94} fill="none" stroke={C.pink} strokeWidth={9} opacity={sel} /> : null}</L></React.Fragment>;
        })}
        {/* keranjang: sisi belakang, botol, sisi depan */}
        <L z={90} x={cx} y={330}><ellipse rx={250} ry={26} fill="#8E2F55" opacity={0.28} filter="url(#rb)" /></L>
        <L z={70} x={cx} y={150 + land * 7}><g><path d="M-176 -46 H196 L160 116 H-140 Z" fill="#A81C4E" /><path d="M-176 -46 H196" stroke={C.plum} strokeWidth={9} /></g></L>
        {t > EV.putih - 0.34 ? <L z={20} x={bx} y={by + land * 8} s={0.5 + fly * 0.6} rot={fly < 1 ? -20 * Math.sin(fly * 3.14) : land * 5}>
          <g><rect x={-58} y={-150} width={116} height={250} rx={30} fill="url(#bto)" stroke={C.plum} strokeWidth={6} /><rect x={-40} y={-132} width={17} height={208} rx={8} fill="#fff" opacity={0.75} /><rect x={-46} y={-232} width={92} height={88} rx={14} fill={C.plum} /><rect x={-32} y={-222} width={12} height={66} rx={6} fill="#fff" opacity={0.3} /><text textAnchor="middle" y={-10} fontFamily={SANS} fontWeight={900} fontSize={46} fill={C.plum}>+2</text></g>
        </L> : null}
        <L z={-20} x={cx} y={164 + land * 7}>
          <g><path d="M-250 -122 L-214 -118 L-188 -52" stroke={C.plum} strokeWidth={18} fill="none" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M-192 -52 H206 L170 124 Q168 134 158 134 H-138 Q-150 134 -152 124 Z" fill="url(#ckt)" stroke={C.plum} strokeWidth={9} strokeLinejoin="round" />
            <path d="M-180 -40 H194 L190 -20 H-176 Z" fill="#fff" opacity={0.35} />{[-110, -52, 6, 64, 122].map((x) => <path key={x} d={`M${x} -8 L${x * 0.88} 104`} stroke="#fff" strokeWidth={13} strokeLinecap="round" opacity={0.92} />)}
            {[-100, 120].map((x) => <g key={x} transform={`translate(${x} 160)`}><circle r={25} fill={C.plum} /><circle r={11} fill="#F6B84B" /></g>)}</g>
        </L>
        {t > EV.putih + 0.2 ? Array.from({ length: 10 }, (_, i) => { const u = cl((t - EV.putih - 0.22) / 0.7); const an = -Math.PI * (0.1 + (0.8 * i) / 9); return <L key={i} z={-60 - i * 22} x={cx + Math.cos(an) * 330 * u} y={100 + Math.sin(an) * 330 * u} o={1 - u} rot={u * 200}><path d="M0 -26 L6 -6 L26 0 L6 6 L0 26 L-6 6 L-26 0 L-6 -6 Z" fill={i % 2 ? "#FFC94A" : C.pink} /></L>; }) : null}
      </World>
      <Title2 t={t} t0={ST.beli - 0.05} kicker="TERUS..." lines={[["Beli shade"], [{ i: "2 tingkat lebih putih?" }]]} color={C.pink} hl="#FFE3A0" size={0.92} />
      <Chip {...(() => { const q = proj(cam, ((pick - 2) / 2) * 335, -290, 0); return { x: q.X, y: Math.max(626, q.Y) }; })()} text={pick > 1.5 ? "SHADE KAMU" : pick > 0.5 ? "+1" : "+2"} s={spr(t, ST.beli + 0.2, 12, 200)} bg={C.plum} size={38} />
      <Chip x={244} y={1010} text="BIAR PAS NANTI" s={spr(t, EV.tingkat + 0.1, 12, 190)} bg={C.plum} size={31} />
      <Ask t={t} t0={ST.beli + 0.7} t1={99} y={1486} text="Setuju? Ketik" word="YA / NGGAK" />
    </Stage>
  );
};

// ---------------------------------------------------------------- 03 OKSIDASI
export const Oks: React.FC<P> = ({ t }) => {
  const a = t - ST.oks;
  const no = spr(t, EV.nggak - 0.05, 11, 200);
  const cam: Cam = { x: Math.sin(a * 0.8 - 0.8) * 90, y: 20, z: -90 + a * 40 + no * 20, ap: 22, roll: Math.sin(a * 0.6) };
  const ox = ez(t, ST.oks + 0.5, EV.nggak);
  const D = "M0 -214 C50 -122 150 -46 150 60 C150 148 84 206 0 206 C-84 206 -150 148 -150 60 C-150 -46 -50 -122 0 -214 Z";
  type I = { z: number; el: React.ReactNode };
  const it: I[] = [];
  for (let i = 0; i < 54; i++) {
    const an = i * 0.36 + a * (0.9 - i * 0.004), R = 170 + (i % 9) * 26 + rnd(`or${i}`) * 26, z = Math.sin(an) * R * 1.1, r = 13 + rnd(`os${i}`) * 23;
    const s = spr(t, ST.oks - 0.05 + i * 0.012, 13, 150);
    it.push({ z, el: <L key={`b${i}`} z={z} x={Math.cos(an) * R} y={(rnd(`oy${i}`) - 0.5) * 330 + Math.sin(an + i) * 34} s={s} o={1 - no * (z < 0 ? 0.92 : 0.35)}><Orb r={r} f={`url(#ob${i % 3})`} /></L> });
  }
  for (let i = 0; i < 8; i++) {
    const an = (i / 8) * 6.283 - a * 0.7, R = 372 + (i % 2) * 40, z = Math.sin(an) * R;
    it.push({ z, el: <L key={`o${i}`} z={z} x={Math.cos(an) * R} y={Math.sin(i * 2.4) * 230 + Math.sin(a * 2 + i) * 14} rot={a * 50 + i * 50} o={1 - no * (z < 0 ? 0.85 : 0)}><g><g transform="translate(-20 12)"><Orb r={33} f="url(#o2p)" /></g><g transform="translate(20 -12)"><Orb r={33} f="url(#o2p)" /></g></g></L> });
  }
  it.push({ z: 0, el: <L key="d" z={0} y={0} s={spr(t, ST.oks - 0.1, 11, 130) * (1 - no)} rot={Math.sin(a * 1.6) * 3}><path d={D} fill="url(#drp)" /><path d="M-34 -110 C-78 -46 -116 0 -116 62 C-114 86 -96 84 -94 60 C-90 6 -54 -40 -20 -96 C-14 -114 -26 -122 -34 -110 Z" fill="#fff" opacity={0.85} /><ellipse cx={26} cy={160} rx={78} ry={22} fill="#FFE9D2" opacity={0.6} filter="url(#rb)" /></L> });
  it.push({ z: -10, el: <L key="q" z={-30} y={-10} s={no}><circle r={210} fill="#1E0A33" opacity={0.3} cy={24} filter="url(#rb)" /><circle r={180} fill="url(#qb)" /><path d="M-112 -92 A146 146 0 0 1 10 -146 A200 200 0 0 0 -112 -92 Z" fill="#fff" opacity={0.85} /><path d="M60 142 A156 156 0 0 0 146 50" stroke="#C9A2FF" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.8} /><text textAnchor="middle" y={82} fontFamily={SANS} fontWeight={900} fontSize={236} fill="#fff">?</text></L> });
  it.sort((p, q) => q.z - p.z);
  return (
    <Stage>
      <Blur /><Svg><defs>
        <Ball id="ob0" c={["#F2B98C", "#B8703F", "#5E2E16"]} /><Ball id="ob1" c={["#E0A070", "#985630", "#4A2210"]} /><Ball id="ob2" c={["#FFD9B4", "#D9965E", "#7E4422"]} /><Ball id="o2p" c={["#FFA6C4", "#E8457E", "#8A1848"]} />
        <radialGradient id="qb" cx="36%" cy="28%" r="80%"><stop offset="0" stopColor="#B98AF5" /><stop offset="0.4" stopColor="#6A35B8" /><stop offset="1" stopColor="#1E0A3C" /></radialGradient>
        <linearGradient id="drp" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stopColor={mix("#FFE4C4", "#E2A878", ox)} /><stop offset="0.6" stopColor={mix("#F3BE92", "#B06C42", ox)} /><stop offset="1" stopColor={mix("#D9966A", "#7A4226", ox)} /></linearGradient>
      </defs></Svg>
      <World cam={cam}>
        <Cream t={t} seed="ok" /><Halo t={t} r={330} />
        {[-18, 26].map((r, i) => <L key={r} z={0} rot={r} sharp><ellipse rx={400 + i * 30} ry={150 + i * 30} fill="none" stroke="#9FDCEB" strokeWidth={3.5} opacity={0.75} />{[0, 1].map((k) => { const an = a * 1.6 + k * 3.14 + i; return <circle key={k} cx={Math.cos(an) * (400 + i * 30)} cy={Math.sin(an) * (150 + i * 30)} r={11} fill="#4FA8E0" />; })}</L>)}
        <L z={40} y={300}><ellipse rx={260} ry={26} fill="#8E2F55" opacity={0.25} filter="url(#rb)" /></L>
        {it.map((i) => i.el)}
      </World>
      <Title2 t={t} t0={ST.oks + 0.05} kicker="PENYEBAB 1" lines={[["Oksidasi"], [{ i: "makeup?" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={540} y={1130} text="OKSIDASI" s={spr(t, ST.oks + 0.4, 12, 190) * (1 - no)} size={42} />
      {no > 0.01 ? <div style={{ position: "absolute", left: 0, width: 1080, top: 900, display: "flex", justifyContent: "center", transform: `scale(${1.8 - 0.8 * no}) rotate(-6deg)`, opacity: cl(no * 2) }}><div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 70, letterSpacing: -1, color: "#fff", background: "linear-gradient(180deg,#F95C90,#E8306D)", padding: "16px 48px", borderRadius: 40, border: "6px solid #fff", boxShadow: "0 11px 0 #9A1748, 0 36px 50px rgba(80,10,60,.35)" }}>NGGAK SELALU!</div></div> : null}
      <Chip x={540} y={1180} text="Ada faktor lain" s={spr(t, EV.oksidasi - 0.15, 12, 190)} size={36} />
      <Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- kartu diorama
const Card: React.FC<{ cam: Cam; id: string; children: React.ReactNode; rx?: number; ry?: number }> = ({ children, rx = 0, ry = 0 }) => (
  <div style={{ position: "absolute", left: 60, top: 860, width: 880, height: 380, perspective: 1600 }}>
    <div style={{ position: "absolute", inset: 0, borderRadius: 64, boxShadow: "0 14px 0 #D98AAA, 0 44px 60px rgba(110,30,70,.32)", transform: `rotateX(${rx}deg) rotateY(${ry}deg)`, overflow: "hidden", background: "#C24E86" }}>
      <div style={{ position: "absolute", left: -60, top: -860, width: 1080, height: 1920 }}>{children}</div>
      <div style={{ position: "absolute", inset: 0, borderRadius: 64, boxShadow: "inset 0 -26px 50px rgba(70,10,60,.35), inset 0 5px 0 rgba(255,255,255,.65)" }} />
    </div>
  </div>
);
const Skin: React.FC<{ t: number; gap: number; top: number }> = ({ t, gap, top }) => (
  <>
    <L z={420} y={top + 34}><Cells t={t} rows={5} cols={14} w={170} h={88} seed="cb" tone={["#E58AB4", "#C95C92", "#8E3672"]} /></L>
    <L z={90} y={top + 262}><g><path d="M-900 26 Q-780 -14 -660 26 T-420 26 T-180 26 T60 26 T300 26 T540 26 T780 26 T1020 26 V500 H-900 Z" fill="#F07FAE" />{Array.from({ length: 7 }, (_, i) => <path key={i} d={`M-900 ${70 + i * 34} C-400 ${20 + i * 34 + Math.sin(t + i) * 10} 100 ${130 + i * 34} 900 ${50 + i * 36}`} stroke={i % 2 ? "#FFC0D8" : "#9A5AC0"} strokeWidth={6 + (i % 3) * 4} fill="none" opacity={0.42} />)}</g></L>
    <L z={0} y={top}><Cells t={t} rows={3} cols={12} w={132} h={82} seed="cf" gap={gap} tone={["#FFB2DE", "#D977C8", "#9A48A8"]} /></L>
  </>
);

// ---------------------------------------------------------------- 03 MINYAK
export const Sebum: React.FC<P> = ({ t }) => {
  const a = t - ST.sebum;
  const cam: Cam = { x: -46 + a * 24, y: 0, z: -40 + 50 * ez(t, ST.sebum, EV.minyak), ap: 16 };
  const T0 = 26; // permukaan (y dunia)
  const g = spr(t, EV.menghasilkan - 0.2, 11, 130);
  const lens = spr(t, EV.minyak - 0.1, 12, 140);
  const dropS = ez(t, EV.minyak, EV.sebum);
  const gl = proj(cam, 210, 210, -20), lc: [number, number] = [262, 770];
  return (
    <Stage>
      <Blur /><Svg><OilDef /><defs>
        <linearGradient id="hr3" x1="0" x2="1"><stop offset="0" stopColor="#2A1020" /><stop offset="0.4" stopColor="#7E3F50" /><stop offset="1" stopColor="#2A1020" /></linearGradient>
        <radialGradient id="lns" cx="38%" cy="30%" r="80%"><stop offset="0" stopColor="#D98AB8" /><stop offset="0.6" stopColor="#8E3F86" /><stop offset="1" stopColor="#4A1650" /></radialGradient><clipPath id="lcp"><circle r={160} /></clipPath></defs></Svg>
      <World cam={cam}><Cream t={t} seed="sb" /></World>
      <Card cam={cam} id="s" rx={3} ry={Math.sin(a * 0.9 - 1) * 4}>
        <World cam={cam}>
          <Skin t={t} gap={62} top={T0} />
          <L z={-8} y={T0}><path d="M-54 -40 C-34 20 -30 120 -40 210 C-48 290 -30 330 0 330 C30 330 48 290 40 210 C30 120 34 20 54 -40 Z" fill="#6A2462" stroke="#FFB6D8" strokeWidth={8} /></L>
        </World>
      </Card>
      {/* keluar dari kartu */}
      <World cam={cam}>
        <L z={-12} y={T0}><path d="M-20 292 C-16 180 -20 60 -34 -40 C-44 -120 -84 -176 -120 -214 C-50 -180 4 -110 14 -40 C28 60 20 180 20 292 Z" fill="url(#hr3)" stroke="#2A1020" strokeWidth={4} /></L>
        {Array.from({ length: 20 }, (_, i) => <L key={i} z={-14} x={-428 + i * 42} y={T0 - 12 + Math.sin(i * 2 + t * 2) * 3} s={ez(t, EV.minyak + 0.1 + Math.abs(i - 10) * 0.06, EV.minyak + 0.4 + Math.abs(i - 10) * 0.06)}><Oil r={17 + (i % 3) * 4} /></L>)}
        {Array.from({ length: 11 }, (_, i) => { const u = (((t - EV.menghasilkan) * 0.75 - i * 0.09) % 1 + 1) % 1; if (t < EV.menghasilkan + i * 0.12) return null; const e = Math.min(1, u * 1.15); return <L key={`u${i}`} z={-24} x={150 * Math.max(0, 1 - e * 3.2) + Math.sin(e * 10 + i) * 9} y={T0 + 200 - e * 226}><Oil r={16 + rnd(`ur${i}`) * 9} /></L>; })}
        <L z={-40} x={196} y={T0 + 178} s={(0.5 + 0.36 * g) * (1 + 0.02 * Math.sin(t * 7))}><g>{[[0, -46, 50], [66, -22, 54], [-46, 18, 46], [30, 32, 62], [96, 42, 46], [-14, 78, 46], [58, 92, 46]].map(([x, y, r], i) => <g key={i} transform={`translate(${x} ${y})`}><circle r={r + 4} fill="#A85F10" /><Oil r={r} /></g>)}</g></L>
        {dropS > 0.02 ? <L z={-60} x={14} y={T0 - 70 - dropS * 34} s={dropS * (1 + 0.03 * Math.sin(t * 6))}><path d="M0 -92 C24 -44 64 -14 64 28 C64 66 36 88 0 88 C-36 88 -64 66 -64 28 C-64 -14 -24 -44 0 -92 Z" fill="url(#oil)" stroke="#D98A12" strokeWidth={4} /><path d="M-18 -30 C-38 -4 -44 12 -42 34" stroke="#fff" strokeWidth={11} fill="none" strokeLinecap="round" opacity={0.9} /></L> : null}
      </World>
      {/* lensa pembesar melayang */}
      <Svg><g opacity={cl(lens)}><line x1={lc[0] + 130} y1={lc[1] + 96} x2={gl.X - 30} y2={gl.Y - 20} stroke="#fff" strokeWidth={6} /><circle cx={gl.X - 30} cy={gl.Y - 20} r={22} fill="none" stroke="#fff" strokeWidth={6} /></g>
        <g transform={`translate(${lc[0]} ${lc[1] + Math.sin(t * 1.8) * 6}) scale(${lens})`}><circle r={176} cy={26} fill="#5B2440" opacity={0.28} filter="url(#rb)" /><circle r={174} fill="#9CC8F0" /><circle r={160} fill="url(#lns)" />
          <g clipPath="url(#lcp)">{Array.from({ length: 48 }, (_, i) => { const y = ((rnd(`ly${i}`) * 380 - t * (24 + rnd(`lv${i}`) * 40) + 3800) % 380) - 190; return <g key={i} transform={`translate(${(rnd(`lx${i}`) - 0.5) * 310} ${y})`}>{i % 3 ? <Orb r={17 + rnd(`lr${i}`) * 13} f="url(#lo)" /> : <Oil r={16 + rnd(`lr${i}`) * 14} />}</g>; })}</g>
          <defs><Ball id="lo" c={["#FFC9A4", "#E8855A", "#A0402E"]} /></defs><circle r={160} fill="none" stroke="#fff" strokeWidth={7} opacity={0.8} /><path d="M-124 -66 A140 140 0 0 1 -30 -136" stroke="#fff" strokeWidth={15} fill="none" strokeLinecap="round" opacity={0.92} /></g></Svg>
      <Title2 t={t} t0={ST.sebum + 0.05} kicker="PENYEBAB 2" lines={[["Minyak"], [{ i: "alami kulit" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={272} y={1190} text="Kelenjar minyak" s={spr(t, EV.menghasilkan, 12, 190)} size={31} line={[gl.X - 70, gl.Y + 46]} />
      <Chip x={690} y={690} text="SEBUM" s={spr(t, EV.sebum - 0.05, 10, 200)} size={48} bg="#E08A12" />
      <Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- 03 PANTULAN
const Beam: React.FC<{ a: [number, number]; b: [number, number]; p: number; c: string; w: number; o: number; t: number }> = ({ a, b, p, c, w, o, t }) => {
  if (p <= 0.01 || o <= 0.02) return null;
  const x = a[0] + (b[0] - a[0]) * p, y = a[1] + (b[1] - a[1]) * p, an = (Math.atan2(b[1] - a[1], b[0] - a[0]) * 180) / Math.PI;
  return <g opacity={o}><line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={c} strokeWidth={w * 3} opacity={0.2} strokeLinecap="round" /><line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={c} strokeWidth={w} strokeLinecap="round" /><path d="M-26 -17 L6 0 L-26 17 Z" fill={c} transform={`translate(${x} ${y}) rotate(${an})`} />
    {[0, 1].map((i) => { const u = (t * 0.9 + i / 2 + a[0] * 0.01) % 1; return u < p ? <g key={i} transform={`translate(${a[0] + (b[0] - a[0]) * u} ${a[1] + (b[1] - a[1]) * u})`}><circle r={24} fill={c} opacity={0.3} /><circle r={11} fill="#fff" stroke={c} strokeWidth={5} /></g> : null; })}</g>;
};
const Pig: React.FC<{ t: number; top: number; dark: number; wet: number }> = ({ t, top, dark, wet }) => {
  const cam = useCam();
  void cam;
  return <>{[260, 130, 0].map((z, r) => <L key={z} z={z} y={top - 26 - z * 0.13} >
    <g>{wet > 0 ? <path d={`M-800 40 V${10 - wet * 34} ${Array.from({ length: 17 }, (_, i) => `L${-800 + i * 100} ${10 - wet * (36 + Math.sin(i + t * 2 + r) * 6)}`).join(" ")} V40 Z`} fill="#FFC23A" opacity={0.75 * wet} /> : null}
      {Array.from({ length: 23 }, (_, i) => { const rr = 34 + rnd(`pr${r}${i}`) * 9; return <g key={i} transform={`translate(${-700 + i * 64 + (r % 2) * 32} ${(rnd(`pv${r}${i}`) - 0.5) * 14 + Math.sin(t * 2 + i) * 2.5 * wet})`}><circle r={rr} fill={`url(#pl${i % 3})`} /><circle r={rr} fill={`url(#pd${i % 3})`} opacity={dark} /><ellipse cx={-rr * 0.36} cy={-rr * 0.44} rx={rr * 0.26} ry={rr * 0.15} fill="#fff" opacity={0.9 - dark * 0.5} /></g>; })}
      {wet > 0 ? <path d={`M-800 44 V${26 - wet * 26} ${Array.from({ length: 17 }, (_, i) => `L${-800 + i * 100} ${26 - wet * (26 + Math.sin(i * 1.2 + t * 2.3 + r) * 6)}`).join(" ")} V44 Z`} fill="#FFD75E" opacity={0.5 * wet} /> : null}</g></L>)}</>;
};
export const Pantul: React.FC<P> = ({ t }) => {
  const a = t - ST.pantul;
  const wet = ez(t, EV.campur, EV.lapisan + 0.4), dark = ez(t, EV.bisa - 0.1, EV.gelap2);
  const cam: Cam = { x: -60 + a * 20, y: 0, z: -50 + a * 14, ap: 15 };
  const T0 = 118;
  const inn = ez(t, EV.cara - 0.15, EV.pantul), ot = ez(t, EV.pantul, EV.cahaya + 0.1);
  const HIT: [number, number][] = [[372, 906], [470, 918], [568, 906]];
  const s = spr(t, EV.bisa - 0.1, 13, 170);
  return (
    <Stage>
      <Blur /><Svg><OilDef /><defs>
        <Ball id="pl0" c={["#FFE2C6", "#E3AC80", "#9E5F38"]} /><Ball id="pl1" c={["#FFD6B2", "#D69A6C", "#8A4E2C"]} /><Ball id="pl2" c={["#FFEEDC", "#F0C49C", "#B07A50"]} />
        <Ball id="pd0" c={["#A86A44", "#6A3820", "#32150A"]} /><Ball id="pd1" c={["#94583A", "#582C18", "#280F06"]} /><Ball id="pd2" c={["#B87A50", "#7A4428", "#3E1C0E"]} />
        <radialGradient id="snr" cx="40%" cy="34%" r="70%"><stop offset="0" stopColor="#FFF9DA" /><stop offset="0.6" stopColor="#FFDC74" /><stop offset="1" stopColor="#F2A93A" /></radialGradient></defs></Svg>
      <World cam={cam}><Cream t={t} seed="pt" />
        <L z={-60} x={-300} y={-190} s={spr(t, ST.pantul, 12, 140)}><g><circle r={150} fill="#FFE08A" opacity={0.35} filter="url(#rb)" /><g transform={`rotate(${t * 14})`}>{Array.from({ length: 12 }, (_, i) => <rect key={i} x={-7} y={-122} width={14} height={30} rx={7} fill="#F6B84B" transform={`rotate(${i * 30})`} />)}</g><circle r={80} fill="url(#snr)" /><ellipse cx={-26} cy={-32} rx={22} ry={13} fill="#fff" opacity={0.9} transform="rotate(-35 -26 -32)" /></g></L></World>
      <Card cam={cam} id="p" rx={3} ry={Math.sin(a * 0.7 - 1) * 4}><AbsoluteFill style={{ background: "linear-gradient(180deg,#FFF3F2 940px,#C24E86 1000px)" }} /><World cam={cam}><Skin t={t} gap={0} top={T0 + 8} /></World></Card>
      <World cam={cam}>
        <div style={{ position: "absolute", inset: 0, clipPath: "inset(600px 140px 640px 60px round 40px)" }}><Pig t={t} top={T0} dark={dark} wet={wet} /></div>
        {Array.from({ length: 9 }, (_, i) => { const u = ez(t, EV.minyak + 2.05 * 0 + EV.campur - EV.minyak - 0.45 + i * 0.07, EV.campur + 0.2 + i * 0.07); return u <= 0 || u >= 1 ? null : <L key={i} z={-120 + i * 20} x={-330 + i * 84} y={-240 + u * u * 320}><path d="M0 -50 C13 -24 35 -8 35 15 C35 36 20 48 0 48 C-20 48 -35 36 -35 15 C-35 -8 -13 -24 0 -50 Z" fill="url(#oil)" /><circle cx={-11} cy={6} r={7} fill="#fff" opacity={0.9} /></L>; })}
      </World>
      <Svg>{HIT.map((h, i) => <Beam key={`i${i}`} t={t} a={[262 + i * 44, 742]} b={h} p={inn} c="#F28A2E" w={8} o={1} />)}{HIT.map((h, i) => <Beam key={`o${i}`} t={t} a={h} b={[h[0] + 150 + i * 32, 716]} p={ot * (1 - dark * 0.5)} c="#3E9CC4" w={8 - dark * 4} o={1 - dark * 0.55} />)}</Svg>
      <Title2 t={t} t0={ST.pantul + 0.05} kicker="PENYEBAB 3" lines={t < EV.cara - 0.25 ? [["Minyak +"], [{ i: "foundation" }]] : [["Pantulan"], [{ i: "cahaya berubah" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={690} y={690} text="+ MINYAK" s={spr(t, EV.campur, 11, 200) - ez(t, EV.cara - 0.3, EV.cara - 0.15)} bg="#E08A12" size={42} rot={-3} />
      <Chip x={724} y={668} text="Pantulan cahaya" s={spr(t, EV.pantul, 12, 190)} size={33} />
      <Chip x={500} y={1176} text="Pigmen foundation" s={spr(t, ST.pantul + 0.3, 12, 190) * (1 - ez(t, EV.bisa - 0.3, EV.bisa - 0.1))} size={33} />
      {s > 0.01 ? <div style={{ position: "absolute", left: 130, top: 1130, width: 740, height: 92, boxSizing: "border-box", border: `5px solid ${C.plum}`, borderRadius: 46, background: "#fff", boxShadow: "0 18px 34px rgba(70,20,10,.28)", transform: `scale(${s})`, fontFamily: SANS, fontWeight: 900, fontSize: 27, color: C.plum }}>
        <span style={{ position: "absolute", left: 30, top: 24 }}>TERANG</span><span style={{ position: "absolute", right: 30, top: 24, color: dark > 0.8 ? C.pink : C.plum }}>GELAP</span>
        <div style={{ position: "absolute", left: 178, right: 158, top: 28, height: 26, borderRadius: 13, background: "linear-gradient(90deg,#FFE8D2,#E3A87C,#6E3820)" }}><div style={{ position: "absolute", left: `${dark * 100}%`, top: -13, width: 52, height: 52, boxSizing: "border-box", marginLeft: -26, borderRadius: 26, background: mix("#F4CBA6", "#7A4226", dark), border: "7px solid #fff", boxShadow: "0 6px 14px rgba(60,10,10,.5)" }} /></div></div> : null}
      <Note />
    </Stage>
  );
};

// ---------------------------------------------------------------- 04 PASIR
const Disc: React.FC<{ id: string; wet: number; t: number }> = ({ id, wet, t }) => (
  <g><circle r={186} cy={26} fill="#3A1A10" opacity={0.32} filter="url(#rb)" /><circle r={184} cy={8} fill="#D9A85E" /><circle r={184} fill="#FFF3D2" /><circle r={168} fill={mix("#C99A58", "#4A2814", wet)} />
    <g clipPath="url(#dcp)">{Array.from({ length: 250 }, (_, i) => { const an = i * 2.39996, R = 11 * Math.sqrt(i); return <g key={i} transform={`translate(${Math.cos(an) * R + rnd(`${id}x${i}`) * 5} ${Math.sin(an) * R + rnd(`${id}y${i}`) * 5})`}><circle r={11.5} fill="url(#gdry)" /><circle r={11.5} fill="url(#gwet)" opacity={cl(wet * 2.2 - (Math.sin(an) * R + 168) / 280)} /></g>; })}
      {wet > 0.5 ? [[-70, -60], [60, 40], [-20, 90], [90, -70], [10, -110]].map(([x, y], i) => <path key={i} transform={`translate(${x} ${y}) scale(${(wet - 0.5) * 2 * (0.7 + 0.4 * Math.sin(t * 5 + i * 2))})`} d="M0 -26 L5 -5 L26 0 L5 5 L0 26 L-5 5 L-26 0 L-5 -5 Z" fill="#fff" />) : null}</g>
    <path d="M-132 -74 A150 150 0 0 1 -30 -146" stroke="#fff" strokeWidth={13} fill="none" strokeLinecap="round" opacity={0.8} /></g>
);
export const Pasir: React.FC<P> = ({ t }) => {
  const a = t - ST.pasir;
  const cam: Cam = { x: -60 + a * 18, y: 0, z: -50 + a * 14, ap: 15 };
  const wave = Math.sin(Math.PI * cl((t - EV.air + 0.7) / 1.7)), wet = ez(t, EV.air, EV.langsung + 0.4);
  const q = ez(t, EV.air - 0.75, EV.air - 0.45); // "?" -> pasir
  const dl = spr(t, EV.pasir - 0.1, 11, 140), dr = spr(t, EV.pasir + 0.15, 11, 140);
  const end = EV.kan + 0.35;
  return (
    <Stage>
      <Blur /><Svg><defs><Ball id="gdry" c={["#FFF0C8", "#E3BC7C", "#9A6C34"]} /><Ball id="gwet" c={["#B07A4C", "#6E4224", "#32180A"]} /><clipPath id="dcp"><circle r={168} /></clipPath>
        <linearGradient id="se2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1C6FB4" /><stop offset="0.6" stopColor="#25B0BC" /><stop offset="1" stopColor="#8BE4DC" /></linearGradient><linearGradient id="sn2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F6D79A" /><stop offset="1" stopColor="#DDA864" /></linearGradient></defs></Svg>
      <World cam={cam}><Cream t={t} seed="ps" />
        <L z={260} x={300} y={-190} s={spr(t, ST.pasir + 0.1, 12, 120)}><g><circle r={120} fill="#FFE9A0" opacity={0.5} filter="url(#rb)" /><circle r={70} fill="#FFE48A" /></g></L>
        <L z={240} x={40 + a * 8} y={-190} s={0.55}><Cloud /></L>
        <L z={130} x={-250} y={30}><path d="M-260 60 C-220 -80 -130 -130 -60 -100 C20 -60 120 20 260 60 Z" fill="#5FA89A" /><path d="M-60 -100 C20 -60 120 20 260 60 L20 60 Z" fill="#3E8A80" opacity={0.6} /></L>
        {[0, 1, 2].map((i) => <L key={i} z={100 - i * 60} x={-20 + i * 62 + a * 12} y={-120 - (i % 2) * 34}><path d={`M-26 ${Math.sin(t * 7 + i) * 7} Q-12 -14 0 0 Q12 -14 26 ${Math.sin(t * 7 + i) * 7}`} fill="none" stroke={C.plum} strokeWidth={5} strokeLinecap="round" /></L>)}
      </World>
      <Card cam={cam} id="b" rx={3} ry={Math.sin(a * 0.7 - 1) * 4}><World cam={cam}>
        <L z={500} y={-60} sharp><rect x={-1500} y={0} width={3000} height={1200} fill="url(#se2)" />{Array.from({ length: 26 }, (_, i) => <rect key={i} x={-900 + rnd(`q${i}`) * 1800 + Math.sin(t + i) * 24} y={20 + rnd(`w${i}`) * 230} width={50 + rnd(`e${i}`) * 60} height={5} rx={2.5} fill="#fff" opacity={0.6} />)}</L>
        {[[220, 90, 0], [90, 130, 2]].map(([z, y, p]) => <L key={z} z={z} y={y + Math.sin(t * 1.6 + p) * 9}><path d={`${waveEdge(t, 0, 11, p)} L1300 600 L-1300 600 Z`} fill={p ? "#7FDCD8" : "#4CC4CB"} /><path d={waveEdge(t, 0, 11, p)} stroke="#fff" strokeWidth={13} fill="none" /></L>)}
        <L z={0} y={186}><path d={`${waveEdge(0, 0, 14, 1)} L1300 600 L-1300 600 Z`} fill="url(#sn2)" /><path d={`${waveEdge(0, 0, 14, 1)} L1300 600 L-1300 600 Z`} fill="#7A4A28" opacity={wet * 0.75} />{Array.from({ length: 90 }, (_, i) => <circle key={i} cx={-560 + rnd(`z${i}`) * 1120} cy={24 + rnd(`c${i}`) * 220} r={2.5 + rnd(`v${i}`) * 3} fill={i % 2 ? "#A8733A" : "#FFF3D0"} opacity={0.7} />)}</L>
        {wave > 0.01 ? <L z={-30} y={470 - wave * 330}><path d={`${waveEdge(t, 0, 20, 2)} L1300 700 L-1300 700 Z`} fill="#6FD8DA" opacity={0.9} /><path d={waveEdge(t, 0, 20, 2)} stroke="#fff" strokeWidth={30} fill="none" strokeLinejoin="round" /></L> : null}
      </World></Card>
      {/* dua cakram pasir keluar dari kartu */}
      <World cam={cam}>
        <L z={-70} x={-232} y={110 + Math.sin(t * 1.8) * 6} s={dl} rot={Math.sin(t) * 1.5}><Disc id="d1" wet={0} t={t} /></L>
        <L z={-90} x={150} y={110 + Math.sin(t * 1.8 + 1) * 6} s={dr * (0.02 + Math.abs(Math.cos(q * Math.PI)) * 0.98)} rot={-Math.sin(t) * 1.5}>
          {q < 0.5 ? <g><circle r={184} cy={26} fill="#3A1A10" opacity={0.32} filter="url(#rb)" /><circle r={184} fill="#FFF3D2" /><circle r={170} fill={C.plum} /><path d="M-118 -84 A146 146 0 0 1 -20 -144" stroke="#fff" strokeWidth={13} fill="none" strokeLinecap="round" opacity={0.5} /><text textAnchor="middle" y={74} fontFamily={SANS} fontWeight={900} fontSize={210} fill="#fff">?</text></g> : <Disc id="d2" wet={wet} t={t} />}
        </L>
        {Array.from({ length: 18 }, (_, i) => { const u = (t - EV.air + 0.2 - rnd(`tu${i}`) * 0.2) / 0.9; return u < 0 || u > 1 ? null : <L key={i} z={-100 - rnd(`tz${i}`) * 420} x={150 + (rnd(`tx${i}`) - 0.5) * 520} y={260 - Math.sin(u * 2.8) * (180 + rnd(`ty${i}`) * 300)}><circle r={13 + rnd(`tr${i}`) * 14} fill="#8BE4EC" /><circle cx={-5} cy={-6} r={5} fill="#fff" /></L>; })}
      </World>
      <Title2 t={t} t0={ST.pasir + 0.1} kicker="BAYANGKAN" lines={[["Pasir"], [{ i: "di pantai" }]]} color={C.pink} hl="#FFE3A0" />
      <Chip x={288} y={1196} text="Kering = terang" s={dl * (1 - ez(t, end - 0.2, end))} size={32} />
      <Chip x={706} y={1196} text={wet > 0.5 ? "Basah = gelap" : "Bila basah?"} s={dr * (1 - ez(t, end - 0.2, end)) * (1 + 0.15 * Math.sin(Math.PI * cl((t - EV.gelap3 + 0.1) / 0.4)))} size={32} bg={wet > 0.5 ? C.pink : C.plum} />
      <Ask t={t} t0={ST.pasir + 0.5} t1={EV.air - 0.3} y={668} text="Mana yang lebih gelap?" word="TEBAK" />
      <Ask t={t} t0={end + 0.5} t1={99} y={632} text="Kamu pernah? Ketik" word="PERNAH" />
      {t > end - 0.1 ? <Slots t={t} t0={end - 0.1} open={[end + 0.15, end + 0.35, end + 0.55]} /> : <Note />}
    </Stage>
  );
};
