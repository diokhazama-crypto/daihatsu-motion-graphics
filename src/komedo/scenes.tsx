// "Komedo Hidung Balik Lagi" — adegan. Tema mint/aqua kamar mandi.
// Karakter: cewek kuncir kuda; baju, pose, dan ekspresi berganti tiap adegan (Chibi2 + ex/arms).
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../komedo.json";
import { Card, E, K, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene, win } from "../body/common";
import { ArmPose, Chibi2, Expr, Look2, SARI } from "../fpink/chars2";
import {
  Ban, Calendar, CottonPad, Counter, CrossSection, DROP, Jar, KM, LENS_DOTS, LoopArrow, NoseLens, NoseMascot, OilMeter,
  PinchIcon, PoreStrip, Shield, Straw, Tag, Tiles, TonerBottle, WorkSign, mix,
} from "./props";

type P = { t: number };
const INK = K.ink;
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export { KM };

// ------------------------------------------------------------------ karakter + jadwal ekspresi/pose
// identitas tetap SARI (wajah/rambut/iris); baju berganti sesuai adegan, headband hanya di kamar mandi
const BASE: Look2 = { ...SARI, sweat: false, towel: false, band: undefined, mouth: undefined, earring: "none" };
export const LOOK = {
  mirror: { ...BASE, id: "km1", outfit: "tee", top: "#FFD66B", bandana: KM.pink, towel: true } as Look2,
  robe: { ...BASE, id: "km2", outfit: "robe", top: "#FFC9DA", turban: "#FFFFFF" } as Look2,
  coat: { ...BASE, id: "km3", outfit: "coat", top: "#CFEFFF", glasses: true } as Look2,
  hoodie: { ...BASE, id: "km4", outfit: "hoodie", top: "#B9A6FF" } as Look2,
  pajama: { ...BASE, id: "km5", outfit: "pajama", top: "#8FCBFF" } as Look2,
  cardigan: { ...BASE, id: "km6", outfit: "cardigan", top: "#FFF4E6", clip: KM.teal } as Look2,
  tee2: { ...BASE, id: "km7", outfit: "tee", top: "#7FDCCB" } as Look2,
};
type Beat = [number, Expr, ArmPose | undefined];
const poseAt = (t: number, seq: Beat[]) => {
  let i = 0;
  seq.forEach((b, k) => {
    if (t >= b[0]) i = k;
  });
  const [t0, ex, arms] = seq[i];
  const prev = i > 0 ? seq[i - 1][2] : undefined;
  const k = ip(t, [t0, t0 + 0.22], [0, 1], E.io);
  const bump = i > 0 ? 0.05 * Math.exp(-Math.max(0, t - t0) * 10) * (t >= t0 ? 1 : 0) : 0;
  return { ex, arms, from: prev !== arms ? prev : undefined, k, bump, t0 };
};
const Girl: React.FC<{
  t: number; x: number; y: number; s: number; l: Look2; seq: Beat[]; flip?: boolean; rot?: number;
  dots?: number; noseRed?: number; overNose?: React.ReactNode; look?: [number, number];
}> = ({ t, x, y, s, l, seq, flip, rot = 0, dots, noseRed, overNose, look }) => {
  const p = poseAt(t, seq);
  const br = Math.sin(t * 2.3) * 4;
  const sc = s * (1 + p.bump);
  return (
    <g transform={`translate(${x} ${y + br}) rotate(${rot}) scale(${flip ? -sc : sc} ${sc})`}>
      <Chibi2 l={l} t={t} ex={p.ex} arms={p.arms} armsFrom={p.from} armsK={p.k} dots={dots} noseRed={noseRed} overNose={overNose} look={look} />
    </g>
  );
};

/** cincin/sinar lembut di belakang karakter */
const Halo: React.FC<{ x: number; y: number; r: number; t: number; c?: string }> = ({ x, y, r, t, c = "#fff" }) => (
  <g>
    <circle cx={x} cy={y} r={r} fill={c} opacity={0.6} />
    <g transform={`translate(${x} ${y}) rotate(${t * 14})`}>
      <circle r={r + 26} fill="none" stroke={KM.teal} strokeWidth={4} strokeDasharray="4 18" strokeLinecap="round" opacity={0.55} />
    </g>
  </g>
);

/** gelembung sabun melayang (khas kamar mandi) */
const Bubbles: React.FC<{ t: number; n?: number; seed: string }> = ({ t, n = 9, seed }) => (
  <g>
    {Array.from({ length: n }, (_, i) => {
      const x = 90 + rnd(`${seed}x${i}`) * 840 + Math.sin(t * 1.3 + i) * 16;
      const y = ((1250 - t * (40 + rnd(`${seed}v${i}`) * 50) - i * 130) % 700 + 700) % 700 + 580;
      const r = 10 + rnd(`${seed}r${i}`) * 20;
      return (
        <g key={i} opacity={0.75}>
          <circle cx={x} cy={y} r={r} fill="#fff" fillOpacity={0.25} stroke="#fff" strokeWidth={3} />
          <path d={`M${x - r * 0.5} ${y - r * 0.2} A${r * 0.6} ${r * 0.6} 0 0 1 ${x - r * 0.1} ${y - r * 0.6}`} fill="none" stroke="#fff" strokeWidth={3} strokeLinecap="round" />
        </g>
      );
    })}
  </g>
);

const ilustrasi = (x = 930, y = 1236) => (
  <text x={x} y={y} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
    *ilustrasi
  </text>
);

/** judul yang bisa berganti (fade) */
const TitleAt: React.FC<{ t: number; a: number; b: number; kicker: string; lines: Parameters<typeof Title2>[0]["lines"]; size?: number; color?: string }> = ({ t, a, b, kicker, lines, size, color = KM.teal }) => {
  const o = win(t, a, b);
  if (o <= 0.001) return null;
  return (
    <div style={{ position: "absolute", inset: 0, opacity: o }}>
      <Title2 t={t} t0={a} kicker={kicker} lines={lines} color={color} hl={KM.mint} size={size} />
    </div>
  );
};

// ================================================================== 1. HOOK — kaca pembesar hidung penuh titik hitam sejak frame 0
export const Hook: React.FC<P> = ({ t }) => {
  const clean = ip(t, [EV.sampai + 0.05, EV.bersih + 0.1], [0, 1]);
  const back = (i: number) => spr(t, EV.besok + 0.12 + i * 0.055, 9, 300);
  const vis = (i: number) => {
    const gone = ip(t, [EV.sampai + 0.05 + i * 0.022, EV.sampai + 0.15 + i * 0.022], [1, 0]);
    return t < EV.besok ? gone : back(i);
  };
  const sq = (t0: number) => Math.max(0, Math.sin(ip(t, [t0 - 0.1, t0 + 0.35], [0, 1]) * Math.PI));
  const pinch = Math.max(sq(EV.pencet + 0.12), sq(EV.sampai + 0.05)) * (t < EV.bersih + 0.4 ? 1 : 0);
  const pinchIn = ip(t, [EV.pencet - 0.25, EV.pencet + 0.05], [0, 1]) * (1 - ip(t, [EV.bersih, EV.bersih + 0.3], [0, 1]));
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const lensIn = spr(t, -1, 10, 200);
  const shake = t > EV.eh && t < EV.eh + 0.5 ? Math.sin((t - EV.eh) * 60) * 8 * Math.exp(-(t - EV.eh) * 7) : 0;
  const seq: Beat[] = [
    [0, "worried", "mirror"], [EV.pencet - 0.15, "wince", "pinch"], [EV.bersih, "smug", "thumb"], [EV.eh - 0.05, "shock", "cheeks"],
    [EV.lagi0 + 0.15, "annoyed", undefined], [EV.ada - 0.05, "neutral", "point"], [EV.ketiga, "think", "chin"],
  ];
  const lagiT = EV.muncul;
  return (
    <AbsoluteFill>
      <Stage2>
        <Tiles t={t} />
        <Bubbles t={t} seed="hk" n={7} />
        {/* cermin di dinding */}
        <g>
          <rect x={110} y={630} width={430} height={430} rx={200} fill={INK} transform="translate(0 8)" />
          <rect x={110} y={630} width={430} height={430} rx={200} fill="#fff" stroke={INK} strokeWidth={6} />
          <rect x={130} y={650} width={390} height={400} rx={180} fill="#DDF5FF" />
          <path d="M200 760 L300 680 M190 830 L360 690" stroke="#fff" strokeWidth={16} strokeLinecap="round" opacity={0.8} />
        </g>
        <clipPath id="hkcut">
          <rect x={0} y={0} width={1080} height={1078} />
        </clipPath>
        <g clipPath="url(#hkcut)">
          <g transform={`translate(${shake} 0)`}>
            <Girl t={t} x={325} y={872} s={0.78} l={LOOK.mirror} seq={seq} dots={t < EV.sampai ? 1 : t < EV.besok ? 1 - clean : ip(t, [EV.besok, EV.lagi0 + 0.2], [0, 1])} noseRed={pinch * 0.8} />
          </g>
        </g>
        <Counter y={1070} t={t} />
        {/* garis penghubung hidung -> lensa */}
        <path d="M370 932 Q470 960 580 900" fill="none" stroke={INK} strokeWidth={4} strokeDasharray="10 9" strokeDashoffset={-t * 40} opacity={0.6 * lensIn} />
        <circle cx={340} cy={932} r={12} fill="none" stroke={KM.teal} strokeWidth={5} opacity={lensIn} />
        <g transform={`translate(745 840) scale(${lensIn}) rotate(${Math.sin(t * 1.8) * 2})`}>
          <NoseLens t={t} id="hkl" r={172} vis={vis} pinch={pinch * pinchIn + pinchIn * 0.35} red={pinch * 0.7} handle={128} />
          {/* asap kecil saat titik hilang */}
          {t > EV.sampai && t < EV.bersih + 0.6
            ? LENS_DOTS.slice(0, 10).map(([x, y], i) => {
                const a = (t - EV.sampai - i * 0.022) / 0.5;
                if (a < 0 || a > 1) return null;
                return <circle key={i} cx={x * 0.95 + Math.sin(i) * a * 30} cy={y * 0.95 - a * 50} r={(1 - a) * 12} fill="#fff" opacity={0.9 * (1 - a)} />;
              })
            : null}
          {/* kilau "bersih" */}
          {t > EV.bersih && t < EV.besok
            ? [[-40, 20], [40, 60], [0, -40]].map(([x, y], i) => (
                <g key={i} transform={`translate(${x} ${y}) scale(${spr(t, EV.bersih + i * 0.08, 9, 260) * (0.8 + 0.3 * Math.sin(t * 9 + i))})`}>
                  <Spark s={1.3} c="#fff" />
                </g>
              ))
            : null}
        </g>
        <Burst t={t} t0={EV.bersih + 0.1} x={745} y={840} n={10} c={KM.teal} r={150} />
        {/* label masalah */}
        <Tag x={760} y={660} text="KOMEDO" bg={INK} s={spr(t, EV.komedo - 0.05, 10, 230) * (1 - ip(t, [EV.bersih - 0.1, EV.bersih], [0, 1]))} rot={-4} />
        <Tag x={760} y={660} text="BERSIH ✓" bg={KM.teal} s={spr(t, EV.bersih, 9, 260) * (1 - ip(t, [lagiT - 0.1, lagiT], [0, 1]))} rot={3} />
        <Tag x={760} y={660} text="MUNCUL LAGI!" bg={KM.red} s={spr(t, lagiT, 8, 280)} rot={-3} size={30} />
        {/* "!?" saat Eh */}
        <g transform={`translate(205 700) rotate(-12) scale(${spr(t, EV.eh - 0.05, 8, 300) * (1 - ip(t, [EV.ada - 0.2, EV.ada], [0, 1]))})`}>
          <path d="M-58 -40 Q-60 -70 -30 -70 L36 -70 Q64 -70 62 -40 L60 20 Q58 46 30 46 L0 46 L-26 72 L-20 46 L-30 46 Q-58 46 -58 20 Z" fill={KM.yellow} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={66} fill={INK}>
            !?
          </text>
        </g>
        <Burst t={t} t0={lagiT} x={760} y={660} n={10} c={KM.red} r={130} />
        <LockStrip t={t} hot={hot} color={KM.teal} title="3 HAL" sub={["yang harus kamu tahu", "no. 3 paling sering di-skip"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.2} x={610} y={1072} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={KM.teal} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-1} kicker="UDAH DIPENCET..." lines={[["Komedo hidung"], [{ i: "balik lagi?" }]]} color={KM.teal} hl={KM.mint} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. KEBIASAAN — pencet tiap hari + pore strip "srek"
export const Habit: React.FC<P> = ({ t }) => {
  const s0 = ST.habit;
  const calOut = ip(t, [EV.atau - 0.2, EV.atau + 0.2], [0, 1], E.io);
  const calIn = spr(t, s0 + 0.05, 11, 190);
  const zoom = ip(t, [EV.atau - 0.2, EV.atau + 0.25], [0, 1], E.io);
  const gx = 540, gy = 990 - zoom * 90, gs = 0.82 + zoom * 0.3;
  // pore strip: terbang -> menempel -> ditarik
  const fly = ip(t, [EV.tempel - 0.15, EV.tempel + 0.25], [0, 1], E.out);
  const stuck = t >= EV.tempel + 0.25;
  const pullT = EV.terus2 + 0.12;
  const pull = ip(t, [pullT, pullT + 0.3], [0, 1], E.in);
  const away = ip(t, [pullT + 0.3, pullT + 0.75], [0, 1], E.io);
  const peeled = t > pullT;
  const land = Math.max(0, t - EV.tempel - 0.25);
  const sqS = stuck && !peeled ? Math.sin(land * 24) * 0.12 * Math.exp(-land * 6) : 0;
  const stripChibi = !peeled ? (
    <g transform={`translate(${(1 - fly) * 520} ${78 - (1 - fly) * 420}) rotate(${(1 - fly) * 200}) scale(${0.46 * (1 + sqS)} ${0.46 * (1 - sqS)})`} opacity={t > EV.tempel - 0.15 ? 1 : 0}>
      <PoreStrip id="hbs" />
    </g>
  ) : pull < 1 ? (
    <g transform={`translate(${118 * pull + 0} ${78 - 70 * pull}) rotate(${pull * 70}) scale(${0.46} ${0.46 * Math.cos(pull * Math.PI)})`}>
      <PoreStrip id="hbs2" back={pull > 0.5 ? 1 : 0} />
    </g>
  ) : null;
  const seq: Beat[] = [
    [0, "wince", "pinch"], [EV.atau - 0.1, "neutral", undefined], [EV.strip, "smug", "mirror"], [pullT - 0.2, "firm", "grab"],
    [pullT, "wince", "pull"], [pullT + 0.5, "wince", "cheeks"], [EV.kalau - 0.05, "shy", "cover"],
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        <Tiles t={t} />
        <Bubbles t={t} seed="hb" n={8} />
        <Halo x={gx} y={gy - 10} r={210 * gs} t={t} />
        {/* kalender "tiap hari" */}
        <g transform={`translate(${120} ${625 - calOut * 420 + (1 - calIn) * -300})`} opacity={1 - calOut}>
          <Calendar
            w={840}
            title="TIAP HARI"
            hl={(i) => spr(t, EV.tiap - 0.05 + i * 0.085, 10, 260)}
            mark={(i) => {
              const p = spr(t, EV.tiap - 0.05 + i * 0.085, 8, 300);
              return p > 0.01 ? (
                <g transform={`scale(${p * 0.62}) rotate(${(1 - p) * 30})`}>
                  <PinchIcon p={0.6} />
                </g>
              ) : null;
            }}
          />
        </g>
        <clipPath id="hbcut">
          <rect x={0} y={0} width={1080} height={1172} />
        </clipPath>
        <g clipPath="url(#hbcut)">
          <Girl t={t} x={gx} y={gy} s={gs} l={LOOK.robe} seq={seq} dots={peeled ? 0.6 : 1} noseRed={peeled ? 1 - ip(t, [pullT + 0.6, pullT + 2.2], [0, 1]) : 0} overNose={stripChibi} />
        </g>
        <Counter y={1166} t={t} />
        {/* strip yang ditarik terbang & mendarat di wastafel, sisi kotor menghadap atas */}
        {peeled && pull >= 1
          ? (() => {
              const x0 = gx + 118 * gs, y0 = gy + 8 * gs;
              const x = x0 + (790 - x0) * away;
              const y = y0 + (1110 - y0) * away - Math.sin(away * Math.PI) * 220;
              const l = Math.max(0, t - pullT - 0.75);
              const b = away >= 1 ? Math.sin(l * 20) * 0.1 * Math.exp(-l * 6) : 0;
              return (
                <g transform={`translate(${x} ${y}) rotate(${70 + away * 280}) scale(${(0.46 * gs + away * 0.25) * (1 + b)} ${(0.46 * gs + away * 0.25) * (1 - b)})`}>
                  <PoreStrip id="hbs3" back={1} />
                </g>
              );
            })()
          : null}
        {/* efek "SREK!" */}
        {(() => {
          const p = spr(t, pullT, 8, 320) * (1 - ip(t, [pullT + 0.7, pullT + 0.9], [0, 1]));
          if (p < 0.01) return null;
          return (
            <g transform={`translate(${gx + 210} ${gy - 120}) rotate(-10) scale(${p})`}>
              <path d="M-120 -60 L-70 -80 L-30 -54 L20 -90 L60 -56 L110 -74 L130 -20 L106 20 L130 60 L70 64 L30 96 L-10 66 L-60 86 L-90 50 L-136 40 L-110 0 Z" fill="#fff" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
              <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={62} fill={KM.red} stroke={INK} strokeWidth={3} paintOrder="stroke">
                SREK!
              </text>
            </g>
          );
        })()}
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const a = (t - pullT - i * 0.02) / 0.5;
          if (a < 0 || a > 1) return null;
          const ang = -0.9 + i * 0.35;
          return <path key={i} d={`M${gx + 60 + Math.cos(ang) * (60 + a * 140)} ${gy + Math.sin(ang) * (60 + a * 140)} l${Math.cos(ang) * 40} ${Math.sin(ang) * 40}`} stroke={INK} strokeWidth={7} strokeLinecap="round" opacity={1 - a} />;
        })}
        <Burst t={t} t0={EV.tempel + 0.25} x={gx} y={gy + 80 * gs} n={8} c={KM.teal} r={110} />
        <Tag x={300} y={700} text="+ PORE STRIP" bg={KM.pink} s={spr(t, EV.pore, 10, 230) * (1 - ip(t, [EV.kalau - 0.2, EV.kalau], [0, 1]))} rot={-5} />
        <Tag x={290} y={1075} text="TERUS-TERUSAN" bg={INK} s={spr(t, EV.terus2 - 0.05, 10, 230) * (1 - ip(t, [EV.kalau - 0.2, EV.kalau], [0, 1]))} rot={4} size={24} />
        <CommentSticker t={t} t0={EV.ketik - 0.2} x={500} y={1222} text="Kamu pernah juga?" word="PERNAH" color={KM.teal} rot={2} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="TERUS..." lines={[["Dipencet"], [{ i: "tiap hari?" }]]} color={KM.teal} hl={KM.mint} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="pori malah melar & merah" bg={["#E8FFF9", "#55D3BE"]} ray={["#98E6D7", "#C6F3EA"]} dot={KM.teal} />
  </AbsoluteFill>
);

// ================================================================== 4. PORI MELAR & MERAH
const PORES: [number, number][] = [[-130, -110], [10, -150], [140, -90], [-170, 20], [-30, -10], [110, 40], [-110, 140], [40, 130], [170, 170], [-20, 230]];
export const Pori: React.FC<P> = ({ t }) => {
  const s0 = ST.pori;
  const inP = spr(t, s0, 11, 190);
  const melar = ip(t, [EV.melar - 0.1, EV.melar + 0.45], [0, 1], E.back);
  const merah = ip(t, [EV.merah - 0.1, EV.merah + 0.5], [0, 1], E.io);
  const pulse = 1 + Math.sin(t * 8) * 0.03 * melar;
  return (
    <AbsoluteFill>
      <Stage2>
        <defs>
          <radialGradient id="prsk" cx="45%" cy="40%" r="70%">
            <stop offset="0" stopColor={mix("#FFEDE3", "#FFD3D0", merah)} />
            <stop offset="0.7" stopColor={mix(KM.skin, "#F5B0A8", merah)} />
            <stop offset="1" stopColor={mix(KM.skin2, "#E88A86", merah)} />
          </radialGradient>
          <radialGradient id="prred">
            <stop offset="0" stopColor="#FF4D5E" stopOpacity="0.6" />
            <stop offset="1" stopColor="#FF4D5E" stopOpacity="0" />
          </radialGradient>
          <clipPath id="prc">
            <circle r={270} />
          </clipPath>
        </defs>
        <Bubbles t={t} seed="pr" n={6} />
        <g transform={`translate(540 900) scale(${inP})`}>
          <circle r={282} fill={INK} transform="translate(0 10)" />
          <g clipPath="url(#prc)">
            <rect x={-280} y={-280} width={560} height={560} fill="url(#prsk)" />
            {Array.from({ length: 40 }, (_, i) => (
              <circle key={i} cx={-260 + rnd(`pq${i}`) * 520} cy={-260 + rnd(`pw${i}`) * 520} r={2} fill={KM.skin3} opacity={0.4} />
            ))}
            {PORES.map(([x, y], i) => {
              const s = (1 + melar * (0.9 + (i % 3) * 0.15)) * pulse;
              return (
                <g key={i} transform={`translate(${x} ${y})`}>
                  <circle r={54 * s} fill="url(#prred)" opacity={merah} />
                  <g transform={`scale(${s})`}>
                    <ellipse rx={20} ry={16} fill={mix(KM.skin2, "#E07C78", merah)} />
                    <ellipse rx={13} ry={10} fill="#9C5E4E" />
                    <ellipse cx={-3} cy={-4} rx={5} ry={3} fill="#fff" opacity={0.5} />
                  </g>
                </g>
              );
            })}
            <ellipse cx={-110} cy={-170} rx={90} ry={34} fill="#fff" opacity={0.25} transform="rotate(-20)" />
          </g>
          <circle r={270} fill="none" stroke={INK} strokeWidth={8} />
          {/* panah melar */}
          {[0, 90, 180, 270].map((r) => (
            <g key={r} transform={`rotate(${r + 45}) translate(${300 + melar * 20 + Math.sin(t * 9) * 6 * melar} 0)`} opacity={melar}>
              <path d="M0 -20 L34 0 L0 20 Z" fill={KM.coral} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
            </g>
          ))}
        </g>
        <Tag x={300} y={680} text="MELAR" bg={KM.coral} s={spr(t, EV.melar, 9, 260)} rot={-6} size={34} />
        <Tag x={790} y={1130} text="MERAH" bg={KM.red} s={spr(t, EV.merah, 9, 260)} rot={5} size={34} />
        <Burst t={t} t0={EV.melar} x={540} y={900} n={10} c={KM.coral} r={240} />
        {/* karakter kecil panik */}
        <g transform={`translate(190 1100) scale(${spr(t, s0 + 0.2, 10, 220)})`}>
          <circle r={118} fill="#fff" stroke={INK} strokeWidth={6} />
          <clipPath id="prch">
            <circle r={112} />
          </clipPath>
          <g clipPath="url(#prch)">
            <rect x={-120} y={-120} width={240} height={240} fill={KM.mint} />
            <Girl t={t} x={0} y={20} s={0.42} l={LOOK.robe} seq={[[0, "worried", "cheeks"], [EV.merah, "shock", "cheeks"]]} noseRed={merah} />
          </g>
        </g>
        {ilustrasi()}
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="AKIBATNYA" lines={[["Pori-pori"], [{ i: "melar & merah" }]]} color={KM.red} hl="#FFE0E3" />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA — sebaceous filament = sedotan minyak
export const Fil: React.FC<P> = ({ t }) => {
  const s0 = ST.fil;
  const A1 = EV.namanya - 0.1, C0 = EV.saluran - 0.15;
  const lensO = 1 - ip(t, [A1, A1 + 0.35], [0, 1]);
  const lensZ = 1 + ip(t, [A1 - 0.1, A1 + 0.35], [0, 1.6], E.in);
  const card = ip(t, [EV.namanya - 0.05, EV.namanya + 0.3], [0, 1], E.back) * (1 - ip(t, [C0 - 0.2, C0 + 0.1], [0, 1]));
  const csIn = spr(t, C0, 11, 180);
  const oilIn = ip(t, [EV.minyak, EV.minyak + 0.6], [0, 0.85], E.io);
  const drain = ip(t, [EV.kosong - 0.05, EV.kosong + 0.5], [0, 1], E.io);
  const refill = ip(t, [EV.keisi - 0.1, EV.keisi + 0.7], [0, 1], E.io);
  const oil = oilIn * (1 - drain) + 0.85 * refill;
  const dot = Math.min(1, oil / 0.8) * (1 - drain * 0.8) + refill * 0.0;
  const blob = ip(t, [EV.kosong, EV.kosong + 0.6], [0, 1]);
  const straw = spr(t, EV.kayak - 0.05, 10, 200);
  const strawX = 640 - ip(t, [EV.sedotan, EV.sedotan + 0.4], [0, 1], E.io) * 0;
  const strike = ip(t, [EV.bukan - 0.05, EV.bukan + 0.25], [0, 1], E.out);
  const shakeHead = t > EV.bukan - 0.05 && t < EV.bukan + 0.7 ? Math.sin((t - EV.bukan) * 22) * 7 * (1 - (t - EV.bukan) / 0.75) : 0;
  const seq: Beat[] = [
    [0, "think", "chin"], [EV.bukan - 0.1, "firm", undefined], [EV.namanya - 0.05, "smug", "point"], [C0, "neutral", "pointSide"],
    [EV.normal, "relief", "thumb"], [EV.kayak - 0.05, "smug", "pointSide"], [EV.kosong - 0.05, "shock", "cheeks"], [EV.keisi - 0.05, "laugh", "shrug"],
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(560 880) rotate(${-t * 8})`} opacity={0.35}>
          {Array.from({ length: 12 }, (_, i) => (
            <path key={i} d="M0 0 L-60 -720 L60 -720 Z" fill="#fff" transform={`rotate(${i * 30})`} />
          ))}
        </g>
        <Bubbles t={t} seed="fl" n={6} />
        {/* A: lensa titik-titik + KOMEDO? dicoret */}
        {lensO > 0.01 ? (
          <g transform={`translate(400 900) scale(${spr(t, s0 + 0.05, 10, 200) * lensZ})`} opacity={lensO}>
            <NoseLens t={t} id="fll" r={200} vis={() => 1} handle={140} />
          </g>
        ) : null}
        {lensO > 0.01 ? (
          <g opacity={lensO} transform={`translate(400 668) rotate(-4) scale(${spr(t, EV.titik - 0.05, 10, 230)})`}>
            <rect x={-150} y={-42} width={300} height={84} rx={42} fill={INK} transform="translate(0 6)" />
            <rect x={-150} y={-42} width={300} height={84} rx={42} fill="#fff" stroke={INK} strokeWidth={5} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={44} fill={INK}>
              KOMEDO?
            </text>
            <path d={`M-160 6 L${-160 + 320 * strike} -6`} stroke={KM.red} strokeWidth={14} strokeLinecap="round" />
            <g transform={`translate(170 -40) scale(${spr(t, EV.bukan, 8, 300)})`}>
              <circle r={36} fill={KM.red} stroke={INK} strokeWidth={5} />
              <path d="M-14 -14 L14 14 M14 -14 L-14 14" stroke="#fff" strokeWidth={9} strokeLinecap="round" />
            </g>
          </g>
        ) : null}
        {/* B: kartu nama */}
        {card > 0.01 ? (
          <g transform={`translate(400 900) scale(${Math.max(0.02, card)} ${card}) rotate(${(1 - card) * 10})`}>
            <Card x={-280} y={-150} w={560} h={300} r={40} fill="#fff" />
            <rect x={-280} y={-150} width={560} height={300} rx={40} fill="none" stroke={INK} strokeWidth={6} />
            <rect x={-280} y={-150} width={560} height={70} rx={40} fill={KM.teal} />
            <rect x={-280} y={-110} width={560} height={30} fill={KM.teal} />
            <text y={-104} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill="#fff" letterSpacing={4}>
              NAMANYA
            </text>
            <text y={22} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={78} fill={INK} opacity={ip(t, [EV.sebaceous - 0.05, EV.sebaceous + 0.15], [0, 1])}>
              Sebaceous
            </text>
            <text y={112} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={70} fill={KM.teal} opacity={ip(t, [EV.filament - 0.05, EV.filament + 0.15], [0, 1])}>
              FILAMENT
            </text>
            <g transform={`translate(240 -150) rotate(${t * 60})`}>
              <Spark s={1.6} c={KM.yellow} />
            </g>
          </g>
        ) : null}
        {/* C-E: penampang kulit */}
        {csIn > 0.01 ? (
          <g transform={`translate(390 ${955 + (1 - csIn) * 500})`} opacity={Math.min(1, csIn * 2)}>
            <CrossSection t={t} id="flc" oil={oil} dot={dot} blob={blob} />
            {/* label saluran minyak */}
            <g opacity={ip(t, [EV.saluran, EV.saluran + 0.3], [0, 1])}>
              <path d="M40 -40 L150 -150" stroke={INK} strokeWidth={4} />
              <circle cx={40} cy={-40} r={8} fill={KM.teal} stroke={INK} strokeWidth={3} />
            </g>
            <Tag x={160} y={-170} text="SALURAN MINYAK" bg={KM.oil2} s={spr(t, EV.saluran + 0.1, 10, 220)} rot={-3} size={24} />
            <Tag x={-150} y={180} text="NORMAL ✓" bg={KM.teal} s={spr(t, EV.normal, 9, 260)} rot={-5} size={30} />
            <g transform={`translate(-170 -60) scale(${ip(t, [EV.kosong - 0.1, EV.kosong + 0.2], [0, 1]) * (1 - ip(t, [EV.lagi1 + 0.6, EV.lagi1 + 0.9], [0, 1]))})`}>
              <LoopArrow r={56} rot={t * 220} />
            </g>
            <Tag x={-150} y={-130} text={refill > 0.3 ? "KEISI LAGI" : "DIKOSONGIN"} bg={refill > 0.3 ? KM.oil2 : INK} s={spr(t, EV.kosong, 9, 260)} rot={4} size={24} />
            {ilustrasi(250, 286)}
          </g>
        ) : null}
        {/* D: sedotan */}
        {straw > 0.01 ? (
          <g transform={`translate(${strawX} ${930 + (1 - straw) * 600}) rotate(${10 + Math.sin(t * 2) * 3})`}>
            <Straw id="fls" h={360} />
          </g>
        ) : null}
        <Tag x={630} y={722} text="= SEDOTAN" bg={KM.teal} s={spr(t, EV.sedotan, 9, 260)} rot={-4} size={26} />
        <Burst t={t} t0={EV.sedotan} x={640} y={760} n={8} c={KM.teal} r={110} />
        <Burst t={t} t0={EV.filament} x={400} y={900} n={10} c={KM.yellow} r={220} />
        <Girl t={t} x={830 + shakeHead} y={1055} s={0.5} l={LOOK.coat} seq={seq} flip rot={shakeHead * 0.4} />
      </Stage2>
      <TitleAt t={t} a={s0 + 0.05} b={A1} kicker="TERNYATA..." lines={[["Titik itu"], [{ i: "bukan komedo?" }]]} />
      <TitleAt t={t} a={A1} b={C0} kicker="NAMANYA" lines={[["Sebaceous"], [{ i: "filament" }]]} />
      <TitleAt t={t} a={C0} b={EN.fil + 0.4} kicker="SALURAN MINYAK" lines={[["Normal"], [{ i: "ada di hidung" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 6. 3 LANGKAH — kartu terkunci FLIP terbuka saat "Satu/Dua/Dan tiga"
const STEPS = [
  { k: "satu", a: "STOP", b: "MENCET", c: KM.red },
  { k: "dua", a: "BHA", b: "2-3x SEMINGGU", c: KM.oil2 },
  { k: "dan3", a: "PELEMBAP", b: "JANGAN LUPA", c: KM.teal },
];
const StepCards: React.FC<{ t: number; s0: number }> = ({ t, s0 }) => (
  <g>
    {STEPS.map((st, i) => {
      const x = 230 + i * 280, y = 692;
      const t0 = EV[st.k];
      const pop = spr(t, s0 + 0.05 + i * 0.08, 11, 200);
      const fl = ip(t, [t0 - 0.14, t0 + 0.16], [0, 1], E.io);
      const sx = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
      const shown = fl >= 0.5;
      const nxt = STEPS[i + 1] ? EV[STEPS[i + 1].k] : 99;
      const act = shown && t < nxt - 0.15 ? 1 : 0;
      const wob = !shown ? Math.sin(t * 4 + i) * 2 : 0;
      if (pop < 0.01) return null;
      return (
        <g key={i} transform={`translate(${x} ${y}) scale(${pop * Math.max(0.02, sx) * (1 + act * 0.06)} ${pop * (1 + act * 0.06)}) rotate(${wob})`} opacity={shown && !act ? 0.8 : 1}>
          {act ? <rect x={-142} y={-88} width={284} height={176} rx={34} fill={st.c} opacity={0.25 + 0.1 * Math.sin(t * 6)} /> : null}
          <rect x={-130} y={-76} width={260} height={152} rx={28} fill={INK} transform="translate(0 7)" />
          <rect x={-130} y={-76} width={260} height={152} rx={28} fill={shown ? "#fff" : "#F2FBF8"} stroke={INK} strokeWidth={act ? 7 : 4} />
          {shown ? (
            <>
              <circle cx={-96} cy={-44} r={26} fill={st.c} stroke={INK} strokeWidth={4} />
              <text x={-96} y={-33} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill="#fff">
                {i + 1}
              </text>
              <text x={14} y={-4} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={st.a.length > 6 ? 30 : st.a.length > 4 ? 38 : 46} fill={INK}>
                {st.a}
              </text>
              <text x={0} y={44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={st.b.length > 11 ? 19 : 22} fill={st.c}>
                {st.b}
              </text>
              <clipPath id={`stc${i}`}>
                <rect x={-130} y={-76} width={260} height={152} rx={28} />
              </clipPath>
              <g clipPath={`url(#stc${i})`}>
                <g transform={`translate(${ip(t, [t0 + 0.1, t0 + 0.6], [-200, 260], E.io)} 0) skewX(-22)`}>
                  <rect x={0} y={-90} width={50} height={180} fill="#fff" opacity={0.7} />
                </g>
              </g>
            </>
          ) : (
            <>
              <circle cx={-70} cy={0} r={38} fill="#fff" stroke={KM.teal} strokeWidth={5} strokeDasharray="9 7" />
              <text x={-70} y={15} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill={KM.teal}>
                {i + 1}
              </text>
              <rect x={-14} y={-18} width={100} height={16} rx={8} fill={KM.teal} opacity={0.2} />
              <rect x={-14} y={10} width={64} height={12} rx={6} fill={KM.teal} opacity={0.15} />
              <text x={96} y={20} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={56} fill={KM.teal}>
                ?
              </text>
            </>
          )}
        </g>
      );
    })}
    {STEPS.map((st, i) => (
      <Burst key={i} t={t} t0={EV[st.k] + 0.12} x={230 + i * 280} y={692} n={i === 2 ? 12 : 8} r={i === 2 ? 150 : 110} c={i === 2 ? K.yellow : st.c} />
    ))}
  </g>
);

export const Step: React.FC<P> = ({ t }) => {
  const s0 = ST.step;
  const w1 = win(t, EV.satu - 0.1, EV.dua - 0.05);
  const w2 = win(t, EV.dua - 0.05, EV.dan3 - 0.05);
  const w3 = win(t, EV.dan3 - 0.05, EN.step + 0.3);
  // langkah 1
  const ban = spr(t, EV.berhenti - 0.05, 8, 320, 1);
  const shield = spr(t, EV.biar, 10, 220);
  const sa = Math.max(0, t - EV.berhenti);
  const banShake = sa > 0 && sa < 0.6 ? Math.sin(sa * 60) * 10 * Math.exp(-sa * 7) : 0;
  // langkah 2
  const tilt = ip(t, [EV.bha - 0.25, EV.bha + 0.05], [0, 38], E.io) * (1 - ip(t, [EV.x23 - 0.1, EV.x23 + 0.2], [0, 1], E.io));
  const shine = ((t - EV.dua) * 0.7) % 1.4;
  const drops = [0, 1].map((k) => ip(t, [EV.bha + 0.05 + k * 0.32, EV.bha + 0.4 + k * 0.32], [0, 1], E.in));
  const wet = ip(t, [EV.bha + 0.4, EV.bha + 1.1], [0, 1], E.out);
  const cal = spr(t, EV.x23 - 0.2, 11, 200);
  // langkah 3
  const open = ip(t, [EV.jangan - 0.1, EV.jangan + 0.45], [0, 1], E.io);
  const dab = ip(t, [EV.pelembap + 0.1, EV.pelembap + 0.55], [0, 1], E.io);
  const applied = t > EV.pelembap + 0.55;
  const m1 = 0.7 - 0.42 * ip(t, [EV.pelembap + 0.55, EV.pelembap + 1.3], [0, 1], E.io);
  const m2In = spr(t, EV.kering - 0.05, 10, 220);
  const m2 = 0.35 + 0.6 * ip(t, [EV.produksi - 0.1, EV.banyak + 0.1], [0, 1], E.io);
  const seq1: Beat[] = [[0, "neutral", "point"], [EV.berhenti - 0.1, "firm", "cross"], [EV.biar, "relief", "thumb"]];
  const seq2: Beat[] = [[0, "smug", "hold"], [EV.bha, "think", "hold"], [EV.x23 - 0.05, "smug", "peace"]];
  const seq3: Beat[] = [[0, "neutral", "wave"], [EV.pelembap + 0.45, "relief", "cheeks"], [EV.kering - 0.05, "worried", "shrug"], [EV.banyak - 0.1, "shock", "cheeks"]];
  return (
    <AbsoluteFill>
      <Stage2>
        <Bubbles t={t} seed="sp" n={7} />
        <StepCards t={t} s0={s0} />
        {/* ---------- 1: STOP mencet */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <Halo x={300} y={1010} r={170} t={t} />
            <clipPath id="sp1c">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#sp1c)">
              <Girl t={t} x={300} y={1015} s={0.62} l={LOOK.hoodie} seq={seq1} />
            </g>
            <g transform={`translate(${700 + banShake} 990)`}>
              <circle r={150} fill="#fff" stroke={INK} strokeWidth={5} />
              <g transform={`scale(${1.9 - ban * 0.0}) translate(0 -6)`}>
                <PinchIcon s={1} p={0.5 + 0.5 * Math.abs(Math.sin(t * 6)) * (1 - ban)} />
              </g>
              <g transform={`scale(${2.2 - 1.2 * ban}) rotate(${(1 - ban) * -30})`} opacity={Math.min(1, ban * 2) * (1 - shield)}>
                <Ban r={132} />
              </g>
              <g transform={`scale(${shield})`} opacity={shield}>
                <circle r={150} fill="#fff" />
                <Shield p={ip(t, [EV.biar + 0.15, EV.biar + 0.6], [0, 1])} />
              </g>
            </g>
            <Tag x={700} y={1185} text={shield > 0.5 ? "BIAR NGGAK LUKA" : "BERHENTI!"} bg={shield > 0.5 ? KM.teal : KM.red} s={spr(t, EV.berhenti, 9, 260)} rot={-3} size={26} />
          </g>
        ) : null}
        {/* ---------- 2: toner BHA 2-3x seminggu */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <g transform={`translate(250 ${985 + (1 - spr(t, EV.dua, 10, 200)) * 400}) rotate(${tilt})`}>
              <TonerBottle t={t} id="spb" tilt={tilt} shine={Math.max(0, Math.min(1, shine))} />
            </g>
            {drops.map((d, k) =>
              d > 0 && d < 1 ? (
                <g key={k} transform={`translate(${352 + d * 40} ${880 + d * 270}) scale(${0.9 - d * 0.1} ${1 + d * 0.4})`}>
                  <path d={DROP} fill="#F3C77A" stroke={INK} strokeWidth={4} />
                  <ellipse cx={-5} cy={8} rx={4} ry={7} fill="#fff" opacity={0.8} />
                </g>
              ) : null,
            )}
            <g transform={`translate(420 1170) scale(${spr(t, EV.toner, 10, 220)})`}>
              <CottonPad wet={wet} />
            </g>
            {wet > 0.05 && wet < 0.9 ? <circle cx={420} cy={1166} r={20 + wet * 80} fill="none" stroke="#F3C77A" strokeWidth={5} opacity={1 - wet} /> : null}
            <Tag x={330} y={830} text="BHA" bg={KM.oil2} s={spr(t, EV.bha, 9, 260)} rot={-6} size={30} />
            {cal > 0.01 ? (
              <g transform={`translate(480 ${818}) scale(${cal * 0.52})`}>
                <Calendar
                  w={820}
                  title="2-3x SEMINGGU"
                  color={KM.oil2}
                  hl={(i) => ([0, 2, 4].includes(i) ? spr(t, EV.x23 + [0, 0.35, 0.8][[0, 2, 4].indexOf(i)], 9, 260) * (i === 4 ? 0.6 : 1) : 0)}
                  mark={(i) => {
                    const j = [0, 2, 4].indexOf(i);
                    if (j < 0) return null;
                    const p = spr(t, EV.x23 + [0, 0.35, 0.8][j], 8, 300);
                    return p > 0.01 ? (
                      <g transform={`scale(${p})`} opacity={j === 2 ? 0.6 : 1}>
                        <circle r={24} fill={KM.oil2} stroke={INK} strokeWidth={4} />
                        <path d="M-10 0 L-3 8 L11 -8" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
                      </g>
                    ) : null;
                  }}
                />
              </g>
            ) : null}
            <clipPath id="sp2c">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#sp2c)">
              <Girl t={t} x={790} y={1112} s={0.44} l={LOOK.pajama} seq={seq2} />
            </g>
          </g>
        ) : null}
        {/* ---------- 3: pelembap */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <g transform={`translate(215 ${1085 + (1 - spr(t, EV.dan3, 10, 200)) * 400})`}>
              <Jar id="spj" open={open} scoop={dab > 0 ? 1 : 0} shine={((t - EV.dan3) * 0.6) % 1.3} />
            </g>
            {open > 0.4 && open < 0.95 ? <Burst t={t} t0={EV.jangan + 0.2} x={215} y={1040} n={8} c={KM.teal} r={110} /> : null}
            {/* krim terbang ke pipi */}
            {dab > 0 && dab < 1 ? (
              <g transform={`translate(${215 + (470 - 215) * dab} ${1030 - Math.sin(dab * Math.PI) * 140 + (985 - 1030) * dab}) rotate(${dab * 360})`}>
                <path d="M-18 6 Q-16 -14 0 -20 Q16 -14 18 6 Q0 16 -18 6 Z" fill="#fff" stroke={INK} strokeWidth={4} />
              </g>
            ) : null}
            <clipPath id="sp3c">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#sp3c)">
              <Girl
                t={t} x={480} y={1060} s={0.5} l={LOOK.cardigan} seq={seq3}
                overNose={applied ? <g transform={`translate(-80 52) scale(${spr(t, EV.pelembap + 0.55, 9, 260)})`}><ellipse rx={24} ry={14} fill="#fff" stroke={INK} strokeWidth={3} opacity={0.95 * (1 - ip(t, [EV.pelembap + 1.3, EV.pelembap + 2], [0, 1]))} /></g> : null}
              />
            </g>
            {applied ? (
              [[400, 930], [520, 900], [450, 1000]].map(([x, y], i) => (
                <g key={i} transform={`translate(${x} ${y}) scale(${spr(t, EV.pelembap + 0.6 + i * 0.1, 9, 260) * (0.7 + 0.3 * Math.sin(t * 8 + i)) * (1 - ip(t, [EV.kering - 0.2, EV.kering], [0, 1]))})`}>
                  <Spark s={1.1} c="#fff" />
                </g>
              ))
            ) : null}
            <g transform={`translate(720 1000) scale(${spr(t, EV.pelembap + 0.3, 10, 220)})`}>
              <OilMeter v={m1} t={t} label="LEMBAP" id="spm1" h={260} />
            </g>
            <g transform={`translate(860 1000) scale(${m2In})`}>
              <OilMeter v={m2} t={t} label="KERING" id="spm2" h={260} />
            </g>
            <Tag x={630} y={870} text="MINYAK" bg={KM.oil2} s={spr(t, EV.pelembap + 0.35, 10, 230)} rot={-3} size={24} />
            <Burst t={t} t0={EV.banyak} x={860} y={880} n={8} c={KM.red} r={100} />
          </g>
        ) : null}
        <CommentSticker t={t} t0={EV.dan3 + 0.45} t1={EV.karena + 0.1} x={470} y={1250} text="Tebakanmu bener?" word="BENER" color={KM.teal} rot={-2} />
        {w2 > 0.5 ? null : null}
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="SOLUSINYA" lines={[["3 hal"], [{ i: "yang harus kamu tahu" }]]} color={KM.teal} hl={KM.mint} size={0.86} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCHLINE — hidung pakai helm proyek
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const sign = spr(t, EV.kerja - 0.1, 9, 260);
  const swing = Math.max(0, Math.sin((t - EV.cuma) * 14)) * (t > EV.cuma && t < EV.kerja + 0.6 ? 1 : 0);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(560 900) rotate(${t * 12})`} opacity={0.45}>
          {Array.from({ length: 14 }, (_, i) => (
            <path key={i} d="M0 0 L-60 -760 L60 -760 Z" fill={i % 2 ? "#fff" : "#FFF3C4"} transform={`rotate(${i * (360 / 14)})`} />
          ))}
        </g>
        <Bubbles t={t} seed="pc" n={6} />
        <g transform={`translate(630 ${965}) scale(${spr(t, s0, 10, 200) * 1.22})`}>
          <NoseMascot t={t} t0={s0} id="pcn" swing={swing} />
        </g>
        {[0, 1].map((k) => (
          <Burst key={k} t={t} t0={EV.cuma + k * 0.3} x={790} y={960} n={6} c={K.yellow} r={70} />
        ))}
        <g transform={`translate(260 700) rotate(-8) scale(${spr(t, EV.rusak - 0.05, 9, 260)})`}>
          <rect x={-150} y={-40} width={300} height={80} rx={40} fill={INK} transform="translate(0 6)" />
          <rect x={-150} y={-40} width={300} height={80} rx={40} fill="#fff" stroke={INK} strokeWidth={5} />
          <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill={INK}>
            BUKAN RUSAK
          </text>
          <path d={`M-150 -4 L${-150 + 300 * ip(t, [EV.rusak + 0.1, EV.rusak + 0.35], [0, 1])} 4`} stroke={KM.red} strokeWidth={10} strokeLinecap="round" />
        </g>
        <g transform={`translate(600 1170) scale(${sign}) rotate(${(1 - sign) * 8})`}>
          <WorkSign text="LAGI KERJA" id="pcw" t={t} />
        </g>
        <Burst t={t} t0={EV.kerja} x={560} y={1160} n={12} c={K.yellow} r={220} />
        <g transform={`translate(170 1010) scale(${spr(t, EV.dia - 0.1, 10, 220)})`}>
          <circle r={110} fill="#fff" stroke={INK} strokeWidth={6} />
          <clipPath id="pcch">
            <circle r={104} />
          </clipPath>
          <g clipPath="url(#pcch)">
            <rect x={-110} y={-110} width={220} height={220} fill={KM.mint} />
            <Girl t={t} x={0} y={24} s={0.36} l={LOOK.tee2} seq={[[0, "smug", "shrug"], [EV.kerja, "laugh", "shrug"]]} />
          </g>
        </g>
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="INGAT YA" lines={[["Hidungmu"], [{ i: "lagi kerja!" }]]} color={KM.teal} hl={KM.mint} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. POLLING — tim 1 mencet vs tim 2 pore strip
export const PollScene: React.FC<P> = ({ t }) => {
  const s0 = ST.poll;
  return (
    <AbsoluteFill>
      <Stage2>
        <Bubbles t={t} seed="pl" n={7} />
        <Poll
          t={t}
          kamu={EV.kamu2}
          atau={EV.atau2}
          komen={EV.ketik2}
          color={KM.teal}
          a={{
            name: "MENCET", c: KM.teal, bg: "#E3FAF4", t0: EV.tim1,
            art: (tt) => (
              <g transform="scale(2.2)">
                <PinchIcon p={0.5 + 0.5 * Math.abs(Math.sin(tt * 5))} />
              </g>
            ),
          }}
          b={{
            name: "PORE STRIP", c: KM.pink, bg: "#FFEAF0", t0: EV.tim2,
            art: (tt) => (
              <g transform={`translate(0 ${Math.sin(tt * 3) * 8}) rotate(${-12 + Math.sin(tt * 4) * 6}) scale(1.05)`}>
                <PoreStrip id="plst" back={Math.sin(tt * 2) > 0 ? 1 : 0} />
              </g>
            ),
          }}
        />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="VOTE DI KOMEN" lines={[["Kamu tim"], [{ i: "yang mana?" }]]} color={KM.teal} hl={KM.mint} />
    </AbsoluteFill>
  );
};
