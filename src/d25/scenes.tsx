import React from "react";
import { AbsoluteFill } from "remotion";
import { Title2 } from "../cakey/kit";
import { C, Chip, EV, Fade, L, Motes, Note, SANS, ST, World, cl, ez, ip, mix, proj, rnd, spr, useCam } from "./depth";

type P = { t: number };
const full: React.CSSProperties = { position: "absolute", inset: 0, overflow: "visible" };
export const Svg: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => <svg width={1080} height={1920} style={{ ...full, ...style }}>{children}</svg>;

// ================================================================== 02 BELI: komidi putar botol shade
export const SH = ["#8E5636", "#B57B50", "#D7A277", "#EBC19B", "#F8DEC6"];
const Bottle: React.FC<{ c: string; glow?: number; n: number }> = ({ c, glow = 0, n }) => (
  <g>
    <defs>
      <linearGradient id={`bt${n}`} x1="0" x2="1"><stop offset="0" stopColor={mix(c, "#3A1420", 0.35)} /><stop offset="0.2" stopColor={mix(c, "#ffffff", 0.3)} /><stop offset="0.6" stopColor={c} /><stop offset="1" stopColor={mix(c, "#3A1420", 0.4)} /></linearGradient>
      <linearGradient id="btcap" x1="0" x2="1"><stop offset="0" stopColor="#22101F" /><stop offset="0.25" stopColor="#8A6A86" /><stop offset="0.5" stopColor="#3A1F35" /><stop offset="1" stopColor="#170913" /></linearGradient>
      <linearGradient id="btgold" x1="0" x2="1"><stop offset="0" stopColor="#A86A2E" /><stop offset="0.3" stopColor="#FFE9B4" /><stop offset="0.6" stopColor="#D99A48" /><stop offset="1" stopColor="#8A5220" /></linearGradient>
      <radialGradient id="btgl"><stop offset="0" stopColor="#FFF4C8" stopOpacity="0.95" /><stop offset="1" stopColor="#FFD9A0" stopOpacity="0" /></radialGradient>
    </defs>
    {glow > 0 ? <circle cy={-190} r={330} fill="url(#btgl)" opacity={glow} /> : null}
    <rect x={-92} y={-300} width={184} height={300} rx={44} fill="#fff" opacity={0.55} />
    <rect x={-92} y={-300} width={184} height={300} rx={44} fill="none" stroke="#fff" strokeWidth={5} opacity={0.9} />
    <path d="M-76 -262 H76 V-52 Q76 -14 38 -14 H-38 Q-76 -14 -76 -52 Z" fill={`url(#bt${n})`} />
    <ellipse cy={-262} rx={76} ry={10} fill={mix(c, "#ffffff", 0.45)} />
    <rect x={-64} y={-276} width={20} height={236} rx={10} fill="#fff" opacity={0.75} /><rect x={-36} y={-266} width={8} height={200} rx={4} fill="#fff" opacity={0.4} /><rect x={66} y={-250} width={9} height={190} rx={4} fill="#fff" opacity={0.45} />
    <rect x={-46} y={-190} width={92} height={78} rx={12} fill="#fff" opacity={0.9} /><rect x={-28} y={-172} width={56} height={8} rx={4} fill={C.plum} /><rect x={-20} y={-154} width={40} height={6} rx={3} fill={C.plum} opacity={0.45} /><circle cy={-131} r={9} fill={c} />
    <rect x={-50} y={-326} width={100} height={30} rx={8} fill="url(#btgold)" /><rect x={-60} y={-462} width={120} height={140} rx={20} fill="url(#btcap)" /><rect x={-40} y={-450} width={14} height={114} rx={7} fill="#fff" opacity={0.35} />
  </g>
);
export const Beli: React.FC<P> = ({ t }) => {
  const a = t - ST.beli;
  // indeks botol di depan: mulai 1.3 -> 2 (shade kamu) -> 3 (+1) -> 4 (+2)
  const f = 1 + 1 * ez(t, ST.beli - 0.3, EV.beli) + ez(t, EV.dua - 0.12, EV.dua + 0.2) + ez(t, EV.tingkat + 0.12, EV.tingkat + 0.5);
  const lift = spr(t, EV.putih - 0.08, 9, 130);
  const cam = { x: -60 + 45 * a, y: -20 - lift * 10, z: -60 + 60 * a + lift * 60, ap: 22, roll: 1.6 - a * 1.1 };
  const list = Array.from({ length: 15 }, (_, i) => {
    const th = ((i - 5 - f) / 15) * Math.PI * 2;
    return { i, sh: SH[((i % 5) + 5) % 5], x: Math.sin(th) * 560, z: 560 - Math.cos(th) * 560, front: Math.abs(i - 5 - f) };
  }).sort((p, q) => q.z - p.z);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#FFE3EC,#FBC3D5 55%,#F29DB9)", overflow: "hidden" }}>
      <World cam={cam}>
        {[1700, 1000].map((z, k) => (
          <L key={z} z={z} y={k ? -40 : -120}>
            <g>
              {[-760, -330, 100, 530].map((y, r) => (
                <g key={y}>
                  <rect x={-1500} y={y - 330} width={3000} height={330} fill={k ? "#F7A9C2" : "#F3B9CC"} opacity={k ? 0 : 0.5} />
                  {Array.from({ length: k ? 0 : 20 }, (_, i) => <g key={i} transform={`translate(${-1400 + i * 148} ${y}) scale(.62)`}><rect x={-80} y={-290} width={160} height={290} rx={40} fill={SH[(i + r) % 5]} /><rect x={-54} y={-260} width={24} height={220} rx={12} fill="#fff" opacity={0.6} /><rect x={-52} y={-420} width={104} height={130} rx={18} fill="#4A2440" /></g>)}
                  {k ? null : <><rect x={-1500} y={y} width={3000} height={42} fill="#FFF3F6" /><rect x={-1500} y={y + 42} width={3000} height={22} fill="#D9799A" /><rect x={-1500} y={y + 64} width={3000} height={60} fill="#FFF0B8" opacity={0.35} /></>}
                </g>
              ))}
            </g>
          </L>
        ))}
        {[-1, 1].map((s) => <L key={s} z={900} x={s * 760} y={-1200} blend="soft-light" sharp><path d="M-60 0 H60 L520 2400 H-520 Z" fill="#fff" opacity={0.7} /></L>)}
        {/* podium */}
        <L z={560} y={236} sharp>
          <g>
            <defs><linearGradient id="pod" x1="0" x2="1"><stop offset="0" stopColor="#D65F8B" /><stop offset="0.3" stopColor="#FFC2D7" /><stop offset="0.65" stopColor="#F58FB2" /><stop offset="1" stopColor="#B53F6E" /></linearGradient><radialGradient id="podt"><stop offset="0" stopColor="#FFF7FA" /><stop offset="1" stopColor="#FFC9DB" /></radialGradient></defs>
            <path d="M-1080 0 A1080 250 0 0 0 1080 0 V190 A1080 250 0 0 1 -1080 190 Z" fill="url(#pod)" /><ellipse rx={1080} ry={250} fill="url(#podt)" /><ellipse rx={1000} ry={226} fill="none" stroke={C.pink} strokeWidth={8} opacity={0.35} strokeDasharray="30 24" strokeDashoffset={-f * 180} />
          </g>
        </L>
        {list.map((b) => {
          const near = cl(1 - b.front);
          const up = near * (b.i === 9 ? lift : 0);
          return (
            <React.Fragment key={b.i}>
              <L z={b.z} x={b.x} y={262 - (b.z / 1120) * 70}><ellipse rx={(110 - up * 26)} ry={26} fill="#8E2F55" opacity={0.38 - up * 0.14} filter="url(#blr)" /></L>
              <L z={b.z} x={b.x} y={258 - (b.z / 1120) * 70 - up * 70} s={0.94 + near * 0.2 + up * 0.08} rot={up * Math.sin(t * 5) * 3}><Bottle c={b.sh} n={b.i} glow={up} /></L>
            </React.Fragment>
          );
        })}
        <Svg><defs><filter id="blr" x="-50%" y="-100%" width="200%" height="300%"><feGaussianBlur stdDeviation="9" /></filter></defs></Svg>
        <Motes t={t} seed="bl" n={24} c="#FFF8E6" />
      </World>
      <Fade c="255,232,240" bot={0.5} />
      <Title2 t={t} t0={ST.beli - 0.05} kicker="TERUS..." lines={[["Beli shade"], [{ i: "2 tingkat lebih putih?" }]]} color={C.pink} size={0.92} />
      <Chip x={540} y={650} text="SHADE KAMU" s={spr(t, ST.beli + 0.15, 12, 200) - ez(t, EV.dua - 0.2, EV.dua - 0.05)} bg={C.plum} size={36} />
      <Chip x={540} y={650} text="+1" s={spr(t, EV.dua, 10, 240) - ez(t, EV.tingkat + 0.12, EV.tingkat + 0.24)} bg={C.pink} size={60} />
      <Chip x={540} y={650} text="+2 TINGKAT" s={spr(t, EV.tingkat + 0.25, 10, 200)} bg={C.pink} size={54} rot={-3} />
    </AbsoluteFill>
  );
};

// ================================================================== SALAH!: huruf tebal berlapis + pecahan kaca
export const Salah: React.FC<P> = ({ t }) => {
  const a = t - EV.salah;
  const p = spr(t, EV.salah - 0.04, 11, 260);
  const ry = -26 + 34 * cl(a / 1), rx = 14 - 12 * cl(a / 1);
  const cam = { x: 0, y: 0, z: a * 90, ap: 10 };
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 46%,#FF6C9C,#E2266A 55%,#7C0F40)", overflow: "hidden" }}>
      <Svg><g transform={`translate(540 880) rotate(${a * 14})`}>{Array.from({ length: 18 }, (_, i) => <path key={i} d="M0 0 L1500 -120 L1500 120 Z" fill="#fff" opacity={i % 2 ? 0.05 : 0.15} transform={`rotate(${i * 20})`} />)}</g></Svg>
      <World cam={cam}>
        {Array.from({ length: 34 }, (_, i) => {
          const an = rnd(`sa${i}`) * 6.28, r = (140 + rnd(`sr${i}`) * 520) * (0.35 + 1.1 * (1 - Math.exp(-3.4 * Math.max(0, a + 0.05))));
          const z = 500 - rnd(`sz${i}`) * 1300 * (0.4 + a * 0.9);
          const sz = 26 + rnd(`ss${i}`) * 60;
          const c = ["#FFD9E6", "#F8DEC6", "#EBC19B", "#ffffff", "#FFC04D"][i % 5];
          return <L key={i} z={z} x={Math.cos(an) * r * 1.1} y={Math.sin(an) * r * 1.4 + a * a * 160} rot={rnd(`so${i}`) * 360 + a * 260 * (i % 2 ? 1 : -1)}><g><path d={`M${-sz} ${sz * 0.5} L${-sz * 0.1} ${-sz} L${sz * 0.9} ${sz * 0.4} Z`} fill={c} opacity={0.92} /><path d={`M${-sz * 0.1} ${-sz} L${sz * 0.9} ${sz * 0.4} L${sz * 0.1} ${sz * 0.1} Z`} fill="#fff" opacity={0.6} /></g></L>;
        })}
      </World>
      <AbsoluteFill style={{ perspective: 1300, alignItems: "center", justifyContent: "center" }}>
        <div style={{ position: "relative", width: 1080, height: 420, transformStyle: "preserve-3d", transform: `translateY(-70px) scale(${2.3 - 1.3 * p}) rotateY(${ry}deg) rotateX(${rx}deg) rotateZ(-7deg)` }}>
          {Array.from({ length: 22 }, (_, i) => (
            <div key={i} style={{ position: "absolute", inset: 0, transform: `translateZ(${i * 4 - 60}px)`, textAlign: "center", fontFamily: SANS, fontWeight: 900, fontSize: 236, lineHeight: "420px", letterSpacing: -10, color: i === 21 ? "#FFFFFF" : i > 18 ? "#FFD9E6" : mix("#4A0A2A", "#A81550", i / 18), WebkitTextStroke: i < 21 ? "8px currentColor" : undefined, textShadow: i === 0 ? "0 50px 70px rgba(50,0,25,.75)" : undefined }}>SALAH!</div>
          ))}
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "#fff", opacity: ip(t, [EV.salah - 0.04, EV.salah + 0.03, EV.salah + 0.2], [0.2, 0.85, 0]) }} />
    </AbsoluteFill>
  );
};

// ================================================================== 03a OKSIDASI
export const Ball: React.FC<{ id: string; c: [string, string, string] }> = ({ id, c }) => <radialGradient id={id} cx="34%" cy="28%" r="78%"><stop offset="0" stopColor="#fff" /><stop offset="0.16" stopColor={c[0]} /><stop offset="0.62" stopColor={c[1]} /><stop offset="1" stopColor={c[2]} /></radialGradient>;
export const O2: React.FC<{ r?: number }> = ({ r = 40 }) => (
  <g><circle cx={-r * 0.62} r={r} fill="url(#o2b)" /><circle cx={r * 0.62} r={r} fill="url(#o2b)" /><ellipse cx={-r * 0.9} cy={-r * 0.45} rx={r * 0.24} ry={r * 0.15} fill="#fff" opacity={0.9} transform={`rotate(-30 ${-r * 0.9} ${-r * 0.45})`} /><text textAnchor="middle" y={r * 0.26} fontFamily={SANS} fontWeight={900} fontSize={r * 0.72} fill="#fff">O₂</text></g>
);
export const Oks: React.FC<P> = ({ t }) => {
  const a = t - ST.oks;
  const ox = ez(t, EV.perubahan - 0.1, EV.nggak - 0.1);
  const no = spr(t, EV.nggak - 0.03, 10, 230);
  const cam = { x: Math.sin(a * 0.7 - 0.8) * 120, y: Math.sin(a * 0.5) * 36, z: -160 + a * 62 + no * 40, ap: 24, roll: Math.sin(a * 0.6) * 1.6 };
  const mol = Array.from({ length: 11 }, (_, i) => {
    const an = (i / 11) * 6.283 + a * (0.75 + (i % 3) * 0.12);
    const R = 330 + (i % 4) * 62 + no * 60;
    const tl = 0.5 + (i % 3) * 0.35;
    return { i, x: Math.cos(an) * R, z: Math.sin(an) * R, y: Math.sin(an * 1 + i * 2) * 210 * tl - 20 };
  }).sort((p, q) => q.z - p.z);
  const cl_ = mix("#F3C39A", "#9A5A36", ox), hi = mix("#FFF0DC", "#E0A276", ox), dk = mix("#CE8E62", "#5E2F1E", ox);
  const D = "M0 -290 C70 -160 214 -50 214 90 C214 214 118 296 0 296 C-118 296 -214 214 -214 90 C-214 -50 -70 -160 0 -290 Z";
  const drop = (
    <L z={0} y={-10 + Math.sin(a * 2) * 9} s={spr(t, ST.oks - 0.1, 11, 120) * (1 + 0.012 * Math.sin(a * 4))} rot={Math.sin(a * 1.2) * 2.5}>
      <defs><radialGradient id="dr" cx="38%" cy="42%" r="72%"><stop offset="0" stopColor={hi} /><stop offset="0.5" stopColor={cl_} /><stop offset="1" stopColor={dk} /></radialGradient><clipPath id="drc"><path d={D} /></clipPath><filter id="b14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" /></filter></defs>
      <path d={D} fill="url(#dr)" />
      <g clipPath="url(#drc)">
        {Array.from({ length: 46 }, (_, i) => { const r = 12 + rnd(`pg${i}`) * 26; return <circle key={i} cx={(rnd(`px${i}`) - 0.5) * 420 + Math.sin(t + i) * 14} cy={-110 + rnd(`py${i}`) * 400 + Math.cos(t * 0.8 + i) * 12} r={r} fill={mix("#E3A679", "#6E3820", cl(ox * 1.5 - rnd(`pd${i}`) * 0.5))} opacity={0.3 + 0.35 * rnd(`po${i}`)} />; })}
        <path d="M214 90 C214 214 118 296 0 296 C-118 296 -200 230 -214 120 C-150 240 130 280 176 -20 Z" fill={dk} opacity={0.6} filter="url(#b14)" />
        <ellipse cx={30} cy={232} rx={118} ry={34} fill="#FFE2C2" opacity={0.6} filter="url(#b14)" />
      </g>
      <path d="M-44 -170 C-104 -78 -164 -14 -166 74 C-166 110 -138 112 -134 78 C-124 -4 -74 -66 -26 -146 C-18 -164 -32 -184 -44 -170 Z" fill="#fff" opacity={0.85} /><circle cx={-138} cy={146} r={15} fill="#fff" opacity={0.8} />
      <path d={D} fill="none" stroke="#fff" strokeWidth={4} opacity={0.5} />
    </L>
  );
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 44%,#FFF6F0,${mix("#F6CFEA", "#D9BDF2", no)} 45%,${mix("#C79BE4", "#8560C2", no)})`, overflow: "hidden" }}>
      <Svg><defs><Ball id="o2b" c={["#FF9DBB", "#EE3F7B", "#8E1748"]} /><Ball id="gb" c={["#fff", "#D7C2F4", "#8E6CC8"]} /></defs></Svg>
      <World cam={cam}>
        {Array.from({ length: 9 }, (_, i) => <L key={i} z={900 + (i % 4) * 260} x={(rnd(`gx${i}`) - 0.5) * 1900} y={(rnd(`gy${i}`) - 0.5) * 2200 - a * 16}><circle r={70 + rnd(`gr${i}`) * 130} fill="url(#gb)" opacity={0.6} /></L>)}
        <L z={30} y={330}><ellipse rx={250} ry={44} fill="#5B2A80" opacity={0.3} /></L>
        {[0, 1].map((i) => <L key={i} z={0} y={-10} rot={i ? 24 : -20} sharp><ellipse rx={420 + i * 70} ry={130 + i * 20} fill="none" stroke="#fff" strokeWidth={3} strokeDasharray="4 16" strokeLinecap="round" strokeDashoffset={-t * 40} opacity={0.8} /></L>)}
        {mol.filter((m) => m.z > 0).map((m) => <L key={m.i} z={m.z} x={m.x} y={m.y} rot={t * 40 + m.i * 40}><O2 /></L>)}
        {drop}
        {mol.filter((m) => m.z <= 0).map((m) => <L key={m.i} z={m.z} x={m.x} y={m.y} rot={Math.sin(t + m.i) * 24}><O2 /></L>)}
        <L z={-620} x={-250} y={330 + Math.sin(t) * 20}><O2 r={62} /></L><L z={-560} x={262} y={-250 + Math.cos(t) * 20}><O2 r={54} /></L>
        <Motes t={t} seed="ok" n={26} />
      </World>
      <Fade c="255,240,248" bot={0.7} />
      <Title2 t={t} t0={ST.oks + 0.05} kicker="KATANYA..." lines={[["Gara-gara"], [{ i: "oksidasi?" }]]} color="#7C5BB8" hl="#E9DBFF" />
      {no > 0.01 ? (
        <div style={{ position: "absolute", left: 0, width: 1080, top: 800, display: "flex", justifyContent: "center", transform: `scale(${2.2 - 1.2 * no}) rotate(-7deg)`, opacity: cl(no * 2) }}>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 86, letterSpacing: -2, color: "#fff", background: "linear-gradient(180deg,#FF5E93,#E21F62)", padding: "20px 48px", borderRadius: 34, border: "8px solid #fff", boxShadow: "0 12px 0 #8E1040, 0 40px 60px rgba(80,10,60,.45)" }}>NGGAK SELALU!</div>
        </div>
      ) : null}
      <Note />
    </AbsoluteFill>
  );
};

// ================================================================== 03b SEBUM: kamera menyelam ke dalam kulit
const cellRow = (n: number, y: number, w: number, h: number, seed: string) => Array.from({ length: n }, (_, i) => ({ x: (i - n / 2) * w + (rnd(`${seed}${i}`) - 0.5) * 12 + (Math.round(y / h) % 2 ? w / 2 : 0), y: y + (rnd(`${seed}v${i}`) - 0.5) * 8, w: w - 10, h: h - 10, k: i }));
export const Cells: React.FC<{ rows: number; cols: number; w: number; h: number; seed: string; gap?: number; t: number; tone: [string, string, string] }> = ({ rows, cols, w, h, seed, gap = 0, t, tone }) => (
  <g>
    <defs><linearGradient id={`ce${seed}`} x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stopColor={tone[0]} /><stop offset="0.5" stopColor={tone[1]} /><stop offset="1" stopColor={tone[2]} /></linearGradient><Ball id={`nu${seed}`} c={["#C9A2F5", "#7A3FBF", "#3D1670"]} /></defs>
    {Array.from({ length: rows }, (_, r) => cellRow(cols, r * h, w, h, `${seed}${r}`).filter((c) => Math.abs(c.x + c.w / 2) > gap).map((c) => (
      <g key={`${r}-${c.k}`} transform={`translate(${c.x} ${c.y + Math.sin(t * 1.6 + c.x * 0.01 + r) * 2.5})`}>
        <rect y={7} width={c.w} height={c.h} rx={c.h * 0.42} fill="#7C1F5C" opacity={0.55} /><rect width={c.w} height={c.h} rx={c.h * 0.42} fill={`url(#ce${seed})`} />
        <rect x={c.w * 0.1} y={c.h * 0.1} width={c.w * 0.62} height={c.h * 0.17} rx={c.h * 0.09} fill="#fff" opacity={0.5} />
        <ellipse cx={c.w * 0.5} cy={c.h * 0.56} rx={c.h * 0.23} ry={c.h * 0.21} fill={`url(#nu${seed})`} />
      </g>
    )))}
  </g>
);
export const Oil: React.FC<{ r: number }> = ({ r }) => <g><circle r={r} fill="url(#oil)" /><ellipse cx={-r * 0.35} cy={-r * 0.4} rx={r * 0.26} ry={r * 0.16} fill="#fff" opacity={0.95} transform={`rotate(-35 ${-r * 0.35} ${-r * 0.4})`} /><path d={`M${r * 0.1} ${r * 0.72} A${r * 0.74} ${r * 0.74} 0 0 0 ${r * 0.7} ${r * 0.15}`} stroke="#FFF6C8" strokeWidth={r * 0.1} fill="none" strokeLinecap="round" opacity={0.8} /></g>;
export const OilDef = () => <defs><radialGradient id="oil" cx="36%" cy="30%" r="76%"><stop offset="0" stopColor="#FFF8D2" /><stop offset="0.35" stopColor="#FFD766" /><stop offset="0.75" stopColor="#F0A528" /><stop offset="1" stopColor="#A85F10" /></radialGradient></defs>;
export const Sebum: React.FC<P> = ({ t }) => {
  const dive = ez(t, ST.sebum - 0.2, EV.menghasilkan);
  const rise = ez(t, EV.minyak - 0.1, EV.sebum + 0.35);
  const cam = { x: 90 * (1 - dive) + 110 * dive * (1 - rise) - 20 * rise, y: -330 + 520 * dive - 330 * rise, z: -140 + 330 * dive - 220 * rise, ap: 26, roll: -2 + 3 * dive - 1.5 * rise };
  const SURF = -40; // garis permukaan
  const g = spr(t, EV.menghasilkan - 0.25, 11, 120);
  const beads = Array.from({ length: 16 }, (_, i) => {
    const u = (t - EV.menghasilkan - i * 0.13) / 1.15;
    if (u < 0) return null;
    const e = cl(u);
    const up = cl(e / 0.75), sp = cl((e - 0.75) / 0.25);
    const dir = i % 2 ? 1 : -1;
    const x = 132 * (1 - ez(up, 0, 0.35)) + Math.sin(up * 9 + i) * 11 + dir * sp * (60 + i * 24);
    const y = 330 - up * 392 + Math.sin(sp * 3.14) * -36;
    return <L key={i} z={-34} x={x} y={SURF + y + 40}><Oil r={19 + rnd(`or${i}`) * 13 + (1 - up) * 5} /></L>;
  });
  const film = ez(t, EV.minyak + 0.3, EV.sebum + 0.5);
  const Lb: React.FC<{ x: number; y: number; z: number; to: [number, number]; text: string; s: number; bg?: string }> = ({ x, y, z, to, text, s, bg }) => { const q = proj(cam, to[0], to[1], z); return <Chip x={x} y={y} text={text} s={s} bg={bg} line={[q.X, q.Y]} />; };
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#FFEDE6,#FFD0D8 40%,#E67FA4)", overflow: "hidden" }}>
      <Svg><OilDef /></Svg>
      <World cam={cam}>
        <L z={900} y={SURF}><g><rect x={-2200} y={60} width={4400} height={3000} fill="#C24E86" /><rect x={-2200} y={0} width={4400} height={90} rx={45} fill="#FFC9B2" /></g></L>
        <L z={430} y={SURF + 46}><Cells t={t} rows={7} cols={18} w={178} h={96} seed="bk" tone={["#F59CC0", "#DD6B9E", "#A83E7C"]} /></L>
        {/* dermis */}
        <L z={120} y={SURF + 450}>
          <g><defs><linearGradient id="derm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F77FA6" /><stop offset="0.5" stopColor="#B53F78" /><stop offset="1" stopColor="#5E1A52" /></linearGradient></defs>
            <path d="M-1500 40 Q-1300 -20 -1100 40 T-700 40 T-300 40 T100 40 T500 40 T900 40 T1300 40 T1700 40 V1600 H-1500 Z" fill="url(#derm)" />
            {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M-1400 ${120 + i * 74} C-700 ${60 + i * 74 + Math.sin(t + i) * 12} 200 ${220 + i * 74} 1500 ${100 + i * 70}`} stroke={i % 2 ? "#FFB3C9" : "#8E2A66"} strokeWidth={8 + (i % 3) * 5} fill="none" opacity={0.28} strokeLinecap="round" />)}
          </g>
        </L>
        <L z={0} y={SURF}>
          <g>
            <Cells t={t} rows={4} cols={13} w={186} h={106} seed="fr" gap={96} tone={["#FFC2D6", "#F584AE", "#C94A88"]} />
            {/* lapisan tanduk */}
            {Array.from({ length: 22 }, (_, i) => { const x = -1180 + i * 110; return Math.abs(x + 55) < 86 ? null : <g key={i}><rect x={x} y={-36} width={124} height={34} rx={16} fill="#E79A86" /><rect x={x} y={-42} width={124} height={32} rx={16} fill={i % 2 ? "#FFDCC8" : "#FFCDB6"} /><rect x={x + 14} y={-37} width={74} height={7} rx={3.5} fill="#fff" opacity={0.7} /></g>; })}
          </g>
        </L>
        {/* folikel + rambut */}
        <L z={-6} y={SURF}>
          <g>
            <defs><linearGradient id="fol" x1="0" x2="1"><stop offset="0" stopColor="#7E2560" /><stop offset="0.5" stopColor="#4A1240" /><stop offset="1" stopColor="#8E3070" /></linearGradient><linearGradient id="hrr" x1="0" x2="1"><stop offset="0" stopColor="#2A1016" /><stop offset="0.35" stopColor="#8A5240" /><stop offset="1" stopColor="#1E090F" /></linearGradient></defs>
            <path d="M-96 -44 C-62 -20 -58 40 -56 140 C-54 360 -66 470 -84 540 C-100 620 -40 664 0 664 C40 664 100 620 84 540 C66 470 54 360 56 140 C58 40 62 -20 96 -44 Z" fill="url(#fol)" stroke="#FFB6CC" strokeWidth={12} />
            <ellipse cy={590} rx={56} ry={50} fill="#F6A3BE" /><ellipse cy={596} rx={30} ry={28} fill="#D9517F" />
            <path d="M-22 580 C-20 300 -22 60 -40 -120 C-56 -260 -110 -380 -190 -470 C-90 -400 -14 -270 6 -120 C22 60 20 300 22 580 Z" fill="url(#hrr)" />
          </g>
        </L>
        {/* kelenjar */}
        <L z={-20} x={196} y={SURF + 392} s={0.5 + 0.5 * g + Math.sin(t * 6) * 0.012 * dive}>
          <g>
            <path d="M-150 -62 Q-90 -90 -46 -34 L-26 26 Q-90 8 -150 0 Z" fill="#F6B546" stroke="#B0660F" strokeWidth={5} />
            {[[0, -64, 74], [92, -24, 76], [-56, 22, 66], [42, 44, 84], [128, 66, 62], [-22, 104, 62], [72, 130, 64]].map(([x, y, r], i) => <g key={i} transform={`translate(${x} ${y}) scale(${1 + 0.05 * Math.sin(t * 5 + i)})`}><circle r={r + 5} fill="#A55A10" opacity={0.75} /><Oil r={r} /></g>)}
          </g>
        </L>
        {beads}
        <L z={-40} y={SURF - 40} o={film}><g><path d={`M${-900 * film} 6 Q${-450 * film} ${-40 + Math.sin(t * 3) * 5} 0 -34 Q${450 * film} ${-40 - Math.sin(t * 3) * 5} ${900 * film} 6 Z`} fill="#FFC94A" opacity={0.82} /><path d={`M${-640 * film} -14 Q0 -44 ${520 * film} -18`} stroke="#fff" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.85} /></g></L>
        <L z={-520} x={-330} y={SURF + 330}><Cells t={t} rows={3} cols={2} w={180} h={110} seed="nr" tone={["#FFB6CE", "#EE6FA0", "#B53A7A"]} /></L>
        <Motes t={t} seed="sb" n={18} c="#FFE9A8" />
      </World>
      <Fade c="255,238,238" bot={0.55} />
      <Title2 t={t} t0={ST.sebum + 0.05} kicker="PELAKU LAIN" lines={[["Minyak"], [{ i: "alami kulit" }]]} color={C.pink} />
      <Lb x={790} y={690} z={-20} to={[270, 340]} text="KELENJAR MINYAK" s={spr(t, EV.menghasilkan - 0.05, 12, 190) - ez(t, EV.minyak + 0.25, EV.minyak + 0.45)} />
      <Chip x={540} y={650} text="SEBUM = MINYAK KULIT" s={spr(t, EV.sebum - 0.05, 11, 200)} bg="#E08A12" size={42} rot={-2} />
      <Note />
    </AbsoluteFill>
  );
};

// ================================================================== 03c PANTULAN CAHAYA: hamparan pigmen
const Field: React.FC<{ t: number; wet: number; dark: number }> = ({ t, wet, dark }) => {
  const cam = useCam();
  const out: React.ReactNode[] = [];
  const ground = (x: number, z: number, h = 0) => proj(cam, x, 300 - z * 0.235 - h, z);
  for (let r = 13; r >= 0; r--) {
    const z = -430 + r * 128;
    const row: React.ReactNode[] = [];
    let blur = 0;
    for (let c = -8; c <= 8; c++) {
      const k = `${r}_${c}`;
      const x = c * 124 + (r % 2 ? 62 : 0) + (rnd(`fx${k}`) - 0.5) * 26;
      const p = ground(x, z);
      if (p.X < -160 || p.X > 1240) continue;
      blur = p.blur;
      const R = (66 + rnd(`fr${k}`) * 12) * p.s;
      const kind = Math.floor(rnd(`fk${k}`) * 3);
      const bob = Math.sin(t * 1.7 + c + r) * 3 * wet * p.s;
      row.push(
        <g key={k} transform={`translate(${p.X} ${p.Y + bob})`}>
          <ellipse cy={R * 0.86} rx={R * 1.02} ry={R * 0.3} fill="#5E2414" opacity={0.32} />
          <circle r={R} fill={`url(#pgl${kind})`} />
          {dark > 0 ? <circle r={R} fill={`url(#pgd${kind})`} opacity={dark} /> : null}
          <ellipse cx={-R * 0.36} cy={-R * 0.44} rx={R * 0.24} ry={R * 0.14} fill="#fff" opacity={0.85 - dark * 0.5} transform={`rotate(-35 ${-R * 0.36} ${-R * 0.44})`} />
        </g>,
      );
    }
    out.push(<svg key={r} width={1080} height={1920} style={{ ...full, filter: blur > 0.8 ? `blur(${blur.toFixed(1)}px)` : undefined }}>{row}
      {wet > 0 && r % 2 === 0 ? (() => { const p = ground(0, z - 60, 0); const h = 66 * wet * p.s; return <g opacity={0.5}><path d={`M-80 ${p.Y + 90 * p.s} L-80 ${p.Y + 70 * p.s - h} ${Array.from({ length: 13 }, (_, i) => `L${-80 + i * 104} ${(p.Y + 70 * p.s - h + Math.sin(i * 0.9 + t * 2 + r) * 9 * p.s).toFixed(1)}`).join(" ")} L1240 ${p.Y + 90 * p.s} Z`} fill="url(#oilg)" /></g>; })() : null}
    </svg>);
  }
  return <>{out}</>;
};
export const Ray: React.FC<{ a: [number, number]; b: [number, number]; p: number; c: string; w: number; o: number; t: number }> = ({ a, b, p, c, w, o, t }) => {
  if (p <= 0 || o <= 0.01) return null;
  const x = a[0] + (b[0] - a[0]) * p, y = a[1] + (b[1] - a[1]) * p;
  const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
  return (
    <g opacity={o}>
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={c} strokeWidth={w * 3.4} opacity={0.28} strokeLinecap="round" filter="url(#glo)" />
      <line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke={c} strokeWidth={w} strokeLinecap="round" /><line x1={a[0]} y1={a[1]} x2={x} y2={y} stroke="#fff" strokeWidth={w * 0.4} strokeLinecap="round" />
      {[0, 1, 2].map((i) => { const u = ((t * 700) / len + i / 3) % 1; return u < p ? <circle key={i} cx={a[0] + (b[0] - a[0]) * u} cy={a[1] + (b[1] - a[1]) * u} r={w * 1.1} fill="#fff" /> : null; })}
    </g>
  );
};
export const Pantul: React.FC<P> = ({ t }) => {
  const a = t - ST.pantul;
  const wet = ez(t, EV.campur, EV.lapisan + 0.5);
  const dark = ez(t, EV.bisa - 0.1, EV.gelap2);
  const cam = { x: -110 + a * 34, y: -40 + 30 * ez(a, 0, 6), z: -120 + a * 34 + 60 * ez(t, EV.sehingga, EV.gelap2), ap: 22, roll: 1.4 - a * 0.4 };
  const inn = ez(t, EV.cara - 0.1, EV.pantul), ot = ez(t, EV.pantul, EV.cahaya + 0.1);
  const HIT: [number, number][] = [[300, 990], [440, 1040], [590, 985]];
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg,${mix("#FFF7E6", "#E9C3A4", dark)},${mix("#FFE0C4", "#C98D6C", dark)} 45%,${mix("#F1B48C", "#8A4F33", dark)})`, overflow: "hidden" }}>
      <Svg>
        <defs>
          {[["#FFE6CE", "#EDB98F", "#B8764C"], ["#FFDCC0", "#E3A87C", "#A8663E"], ["#FFEEDC", "#F4CBA6", "#C48A60"]].map((c, i) => <Ball key={i} id={`pgl${i}`} c={c as [string, string, string]} />)}
          {[["#C98A5E", "#8E5230", "#4A2412"], ["#B87850", "#7A4226", "#3C1B0E"], ["#D29468", "#9A5C38", "#552C18"]].map((c, i) => <radialGradient key={i} id={`pgd${i}`} cx="34%" cy="28%" r="78%"><stop offset="0" stopColor={c[0]} /><stop offset="0.6" stopColor={c[1]} /><stop offset="1" stopColor={c[2]} /></radialGradient>)}
          <linearGradient id="oilg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFF1A8" stopOpacity="0.95" /><stop offset="0.12" stopColor="#FFC83D" stopOpacity="0.75" /><stop offset="1" stopColor="#D98A12" stopOpacity="0.15" /></linearGradient>
          <filter id="glo" x="-50%" y="-50%" width="200%" height="200%" filterUnits="userSpaceOnUse"><feGaussianBlur stdDeviation="10" /></filter>
          <radialGradient id="sung"><stop offset="0" stopColor="#fff" /><stop offset="0.3" stopColor="#FFF0A8" /><stop offset="0.45" stopColor="#FFD45E" stopOpacity="0.7" /><stop offset="1" stopColor="#FFD45E" stopOpacity="0" /></radialGradient>
        </defs>
      </Svg>
      <World cam={cam}>
        <L z={1500} x={-560} y={-330}><circle r={520} fill="url(#sung)" opacity={0.95 - dark * 0.45} /></L>
        <Field t={t} wet={wet} dark={dark} />
        {Array.from({ length: 12 }, (_, i) => { const u = ez(t, EV.campur - 0.35 + i * 0.05, EV.campur + 0.35 + i * 0.05); return u <= 0 || u >= 1 ? null : <L key={i} z={-200 + (i % 5) * 150} x={(rnd(`ob${i}`) - 0.5) * 900} y={-500 + u * u * 700}><Oil r={34 + rnd(`oq${i}`) * 26} /></L>; })}
        <Motes t={t} seed="pt" n={20} c="#FFF3C4" />
      </World>
      <Svg>
        {HIT.map((h, i) => <Ray key={`i${i}`} t={t} a={[90 + i * 60, 640]} b={h} p={inn} c="#FFD23F" w={13} o={1} />)}
        {HIT.map((h, i) => <Ray key={`o${i}`} t={t} a={h} b={[h[0] + 250 + i * 40, 650 + i * 8]} p={ot * (1 - dark * 0.45)} c={mix("#FFE98A", "#C9803E", dark)} w={13 - dark * 8} o={ot * (1 - dark * 0.55)} />)}
        {HIT.map((h, i) => { const k = Math.max(inn > 0.95 ? 1 : 0, 0); return <circle key={i} cx={h[0]} cy={h[1]} r={(34 + Math.sin(t * 9 + i) * 7) * k * (1 - dark * 0.5)} fill="url(#sung)" />; })}
      </Svg>
      <Fade c="255,243,232" bot={0.55} top={0.94 - dark * 0.1} />
      <Title2 t={t} t0={ST.pantul + 0.05} kicker="YANG TERJADI" lines={t < EV.cara - 0.25 ? [["Minyak +"], [{ i: "foundation" }]] : [["Pantulan"], [{ i: "cahaya berubah" }]]} color={C.pink} />
      <Chip x={720} y={690} text="PIGMEN FOUNDATION" s={spr(t, ST.pantul + 0.3, 12, 190) - ez(t, EV.campur - 0.1, EV.campur + 0.05)} line={[590, 930]} />
      <Chip x={720} y={690} text="+ MINYAK" s={spr(t, EV.campur + 0.15, 11, 200) - ez(t, EV.cara - 0.3, EV.cara - 0.15)} bg="#E08A12" size={46} rot={-3} />
      {t > EV.bisa - 0.2 ? (() => { const s = spr(t, EV.bisa - 0.1, 13, 170); return (
        <div style={{ position: "absolute", left: 160, top: 1010, width: 690, height: 92, borderRadius: 46, background: "rgba(255,255,255,.96)", boxShadow: "0 18px 34px rgba(70,20,10,.35),0 6px 0 #C99A84", transform: `scale(${s})`, fontFamily: SANS, fontWeight: 900, fontSize: 27, color: C.plum }}>
          <span style={{ position: "absolute", left: 30, top: 28 }}>TERANG</span><span style={{ position: "absolute", right: 30, top: 28, color: dark > 0.8 ? C.pink : C.plum }}>GELAP</span>
          <div style={{ position: "absolute", left: 172, right: 152, top: 33, height: 26, borderRadius: 13, background: "linear-gradient(90deg,#FFE8D2,#E3A87C,#6E3820)", boxShadow: "inset 0 3px 5px rgba(60,10,10,.35)" }}><div style={{ position: "absolute", left: `${dark * 100}%`, top: -13, width: 52, height: 52, marginLeft: -26, borderRadius: 26, background: mix("#F4CBA6", "#7A4226", dark), border: "7px solid #fff", boxShadow: "0 6px 14px rgba(60,10,10,.5)" }} /></div>
        </div>); })() : null}
      <Note c="#5E2A20" />
    </AbsoluteFill>
  );
};

// ================================================================== 04 PASIR
export const Cloud: React.FC = () => <g><ellipse cx={0} cy={0} rx={190} ry={58} fill="#fff" /><circle cx={-70} cy={-40} r={70} fill="#fff" /><circle cx={30} cy={-66} r={94} fill="#fff" /><circle cx={120} cy={-24} r={58} fill="#fff" /><ellipse cx={0} cy={26} rx={180} ry={34} fill="#BFE3F2" opacity={0.7} /></g>;
export const waveEdge = (t: number, y: number, amp: number, ph: number) => { let d = ""; for (let i = 0; i <= 26; i++) { const x = -1300 + i * 100; d += `${i ? "L" : "M"}${x} ${(y + Math.sin(i * 0.8 + ph + t * 1.3) * amp + Math.sin(i * 0.37 - t * 0.9 + ph) * amp * 0.8).toFixed(1)} `; } return d; };
export const Pasir: React.FC<P> = ({ t }) => {
  const a = t - ST.pasir;
  const come = ez(t, EV.air - 0.85, EV.air + 0.12), go = ez(t, EV.air + 0.35, EV.langsung + 0.75);
  const reach = -60 + 640 * come - 690 * go; // tepi ombak di pasir (y lokal)
  const wetTo = -60 + 640 * come;
  const cam = { x: 120 - 34 * a, y: -210 + 210 * ez(t, ST.pasir, EV.air - 0.6), z: -260 + 300 * ez(t, ST.pasir, EV.air) + a * 10, ap: 20, roll: -1.4 + a * 0.35 };
  const eq = spr(t, EV.kan - 0.05, 12, 170);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#7FD0F2,#CFF1FA 38%,#FFF2DC 52%)", overflow: "hidden" }}>
      <Svg><defs>
        <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1583A8" /><stop offset="0.5" stopColor="#2DB6C4" /><stop offset="1" stopColor="#9BEBE4" /></linearGradient>
        <linearGradient id="snd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FBE3B0" /><stop offset="0.5" stopColor="#F2C98A" /><stop offset="1" stopColor="#D9A25E" /></linearGradient>
        <linearGradient id="wtr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3FC3CC" /><stop offset="0.75" stopColor="#A6F0EA" stopOpacity="0.85" /><stop offset="1" stopColor="#E9FFFC" stopOpacity="0.7" /></linearGradient>
        <linearGradient id="wet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#6E4426" /><stop offset="1" stopColor="#8A5A34" /></linearGradient>
        <radialGradient id="sunp"><stop offset="0" stopColor="#fff" /><stop offset="0.35" stopColor="#FFF6CF" /><stop offset="1" stopColor="#FFF0B0" stopOpacity="0" /></radialGradient>
        <filter id="b10" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" /></filter>
      </defs></Svg>
      <World cam={cam}>
        <L z={3200} x={760} y={-900}><circle r={620} fill="url(#sunp)" /></L>
        <L z={2400} x={-560 + a * 14} y={-720} s={1.4}><Cloud /></L><L z={2700} x={520 - a * 10} y={-420}><Cloud /></L>
        <L z={2100} x={-820} y={-120} s={1.6}><g><path d="M-520 80 C-360 -120 -220 -190 -90 -150 C40 -240 200 -120 420 80 Z" fill="#4FA38C" /><path d="M-90 -150 C40 -240 200 -120 420 80 L60 80 Z" fill="#2F7F74" opacity={0.6} /></g></L>
        <L z={1300} y={-20} sharp>
          <g><rect x={-3000} y={0} width={6000} height={900} fill="url(#sea)" />
            {Array.from({ length: 46 }, (_, i) => { const y = 14 + Math.pow(rnd(`gy${i}`), 1.6) * 420; const w = 40 + y * 0.35; return <rect key={i} x={-1500 + rnd(`gx${i}`) * 3000 + Math.sin(t + i) * 26} y={y} width={w} height={4 + y * 0.018} rx={4} fill="#fff" opacity={0.25 + 0.5 * Math.abs(Math.sin(t * 1.8 + i * 2))} />; })}
          </g>
        </L>
        {[[900, 60, 0], [560, 96, 2]].map(([z, y, ph], i) => <L key={z} z={z} y={y + Math.sin(t * 1.4 + i) * 10}><g><path d={`${waveEdge(t, 0, 13, ph)} L1300 700 L-1300 700 Z`} fill={i ? "#58CDD2" : "#36B3C6"} /><path d={waveEdge(t, 0, 13, ph)} stroke="#fff" strokeWidth={14} fill="none" opacity={0.92} strokeLinejoin="round" /><path d={waveEdge(t, 26, 13, ph)} stroke="#fff" strokeWidth={6} fill="none" opacity={0.4} strokeLinejoin="round" /></g></L>)}
        {/* pasir */}
        <L z={120} y={130} sharp>
          <g>
            <path d={`${waveEdge(0, 0, 12, 1)} L1300 2200 L-1300 2200 Z`} fill="url(#snd)" />
            {Array.from({ length: 11 }, (_, i) => <path key={i} d={waveEdge(0, 90 + i * 74, 10 + i, i)} stroke={i % 2 ? "#C98F50" : "#FFF0C8"} strokeWidth={8 + i} fill="none" opacity={0.3} />)}
            {Array.from({ length: 330 }, (_, i) => { const y = 30 + rnd(`sy${i}`) * 1000; return <circle key={i} cx={-900 + rnd(`sx${i}`) * 1800} cy={y} r={2 + rnd(`sr${i}`) * 3.4 * (0.6 + y / 900)} fill={["#B9803F", "#FFF6DA", "#E3AE68", "#9A6632"][i % 4]} opacity={0.65} />; })}
            {/* bekas basah */}
            {come > 0.02 ? <g>
              <clipPath id="wetc"><path d={`${waveEdge(0, wetTo + 16, 26, 2)} L1300 -200 L-1300 -200 Z`} /></clipPath>
              <g clipPath="url(#wetc)"><path d={`${waveEdge(0, 0, 12, 1)} L1300 1200 L-1300 1200 Z`} fill="url(#wet)" opacity={0.93} />
                {Array.from({ length: 8 }, (_, i) => <path key={i} d={waveEdge(0, 90 + i * 74, 10 + i, i)} stroke={i % 2 ? "#4A2A14" : "#B58358"} strokeWidth={8 + i} fill="none" opacity={0.4} />)}
                {Array.from({ length: 120 }, (_, i) => <circle key={i} cx={-900 + rnd(`wx${i}`) * 1800} cy={20 + rnd(`wy${i}`) * 560} r={2 + rnd(`wr${i}`) * 3.5} fill={i % 3 ? "#4A2A14" : "#D9A878"} opacity={0.6} />)}
                {[[-260, 200, 260], [180, 330, 330], [-60, 460, 220]].map(([x, y, w], i) => <ellipse key={i} cx={x + Math.sin(t * 0.8 + i) * 20} cy={y} rx={w} ry={26} fill="#CFF6F4" opacity={0.42 * go} filter="url(#b10)" />)}
              </g>
            </g> : null}
            {/* bintang laut + kerang */}
            <g transform="translate(330 640) rotate(18)"><path d="M0 -92 C16 -40 24 -34 88 -30 C42 8 38 18 56 76 C12 44 -12 44 -56 76 C-38 18 -42 8 -88 -30 C-24 -34 -16 -40 0 -92 Z" fill="#8A4A20" opacity={0.35} transform="translate(8 14)" /><path d="M0 -92 C16 -40 24 -34 88 -30 C42 8 38 18 56 76 C12 44 -12 44 -56 76 C-38 18 -42 8 -88 -30 C-24 -34 -16 -40 0 -92 Z" fill="#FF7E5E" stroke="#C9452E" strokeWidth={5} strokeLinejoin="round" />{[0, 72, 144, 216, 288].map((r) => <g key={r} transform={`rotate(${r})`}>{[24, 42, 58].map((y) => <circle key={y} cy={-y} r={5} fill="#FFD0B8" />)}</g>)}</g>
            <g transform="translate(-330 690) rotate(-14)"><path d="M0 60 C-90 40 -96 -40 -50 -66 C-20 -84 20 -84 50 -66 C96 -40 90 40 0 60 Z" fill="#8A4A20" opacity={0.3} transform="translate(8 12)" /><path d="M0 60 C-90 40 -96 -40 -50 -66 C-20 -84 20 -84 50 -66 C96 -40 90 40 0 60 Z" fill="#FFE3EC" stroke="#D9799A" strokeWidth={5} />{[-46, -24, 0, 24, 46].map((x) => <path key={x} d={`M0 54 Q${x} 0 ${x * 1.1} -62`} stroke="#F2A0BC" strokeWidth={6} fill="none" />)}</g>
            {/* ombak menyapu */}
            {come > 0.02 && go < 0.99 ? <g>
              <path d={`${waveEdge(t, reach + 26, 26, 2)} L1300 -260 L-1300 -260 Z`} fill="#4A2A14" opacity={0.3} />
              <path d={`${waveEdge(t, reach, 26, 2)} L1300 -260 L-1300 -260 Z`} fill="url(#wtr)" opacity={0.94} />
              <path d={waveEdge(t, reach, 26, 2)} stroke="#fff" strokeWidth={38} fill="none" strokeLinejoin="round" opacity={0.96} /><path d={waveEdge(t, reach - 58, 22, 3)} stroke="#fff" strokeWidth={13} fill="none" opacity={0.6} strokeLinejoin="round" /><path d={waveEdge(t, reach - 130, 20, 4)} stroke="#fff" strokeWidth={8} fill="none" opacity={0.4} strokeLinejoin="round" />
              {Array.from({ length: 40 }, (_, i) => <circle key={i} cx={-900 + rnd(`fo${i}`) * 1800} cy={reach - 90 + rnd(`fp${i}`) * 130 + Math.sin(t * 3 + i) * 6} r={5 + rnd(`fq${i}`) * 13} fill="#fff" opacity={0.85} />)}
            </g> : null}
          </g>
        </L>
        {/* cipratan depan */}
        {Array.from({ length: 22 }, (_, i) => { const u = (t - EV.air + 0.25 - rnd(`du${i}`) * 0.2) / 0.9; if (u < 0 || u > 1) return null; return <L key={i} z={60 - rnd(`dz${i}`) * 620} x={(rnd(`dx${i}`) - 0.5) * 900} y={420 - Math.sin(u * 2.7) * (260 + rnd(`dy${i}`) * 320)}><g><circle r={13 + rnd(`dr${i}`) * 16} fill="#BFF3F0" opacity={0.9} /><circle cx={-5} cy={-6} r={5} fill="#fff" /></g></L>; })}
        <L z={-520} x={-250} y={-330} rot={Math.sin(t * 1.1) * 4 + 18}><g>{Array.from({ length: 6 }, (_, i) => <path key={i} d="M0 0 C90 -80 240 -90 380 10 C240 -30 100 -10 0 0 Z" fill={i % 2 ? "#2F8F6A" : "#4DB586"} transform={`rotate(${i * 26 - 20})`} />)}</g></L>
        <Motes t={t} seed="ps" n={18} c="#FFFFFF" />
      </World>
      <Fade c="238,250,253" bot={0.3} top={0.86} />
      <Title2 t={t} t0={ST.pasir + 0.1} kicker="BAYANGKAN" lines={[["Kayak pasir"], [{ i: "kena air" }]]} color="#0E8FA8" hl="#FFF0A6" />
      <Chip x={540} y={1050} text="KERING = TERANG" s={spr(t, EV.pantai - 0.1, 12, 180) - ez(t, EV.air - 0.5, EV.air - 0.35)} bg="#D98A2B" size={42} />
      <Chip x={540} y={900} text="BASAH = GELAP" s={spr(t, EV.gelap3 - 0.05, 10, 210) - ez(t, EV.kan + 0.35, EV.kan + 0.5)} bg="#5E3820" size={50} rot={-2} />
      {eq > 0.01 && t > EV.kan + 0.4 ? (() => { const s = spr(t, EV.kan + 0.42, 12, 170); return (
        <div style={{ position: "absolute", left: 96, width: 820, top: 700, transform: `scale(${s})`, fontFamily: SANS, fontWeight: 900, textAlign: "center" }}>
          <div style={{ background: "rgba(255,255,255,.97)", borderRadius: 46, padding: "34px 20px 40px", boxShadow: "0 34px 60px rgba(60,30,10,.4),0 9px 0 #E0C2A0" }}>
            <div style={{ fontSize: 34, color: "#5E3820" }}>FOUNDATION + MINYAK</div><div style={{ fontSize: 82, lineHeight: 1.1, color: C.pink, letterSpacing: -2 }}>JADI GELAP</div>
            <div style={{ display: "inline-block", marginTop: 20, background: C.plum, color: "#fff", borderRadius: 40, padding: "14px 34px", fontSize: 38, transform: `scale(${1 + 0.03 * Math.sin(t * 9)})`, boxShadow: "0 8px 0 #1A0A1E" }}>Pernah? Ketik <span style={{ color: "#FFD45E" }}>PERNAH</span></div>
          </div>
        </div>); })() : null}
      <Note c="#3E5A60" />
    </AbsoluteFill>
  );
};
