// "MINUM 8 GELAS, KULIT TETAP KERING" — adegan 1-6: hook, kebiasaan, SALAH!, ginjal, lapisan kulit, ember bocor.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../minum.json";
import { E, K, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, SalahScene } from "../body/common";
import { Mira, Outfit, P, Pose, ik, mixPose } from "./mira";
import { AQ, BUCKET_HOLES, Bucket, Check, Cross, Drop, Door, Glass, Kidneys, Plaster, Tag, Tumbler } from "./props";

type Pp = { t: number };
export const EV = data.ev as Record<string, number>;
export const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const MN = { blue: "#1E9BE0", aqua: "#3DB2EE", pale: "#E3F6FF", yellow: K.yellow, lemon: "#FFF3B0", coral: "#FF6F61" };
const INK = K.ink;
/** jendela tampil */
export const win = (t: number, a: number, b: number, fi = 0.2, fo = 0.2) => ip(t, [a, a + fi], [0, 1]) * (1 - ip(t, [b - fo, b], [0, 1]));
/** pose berganti halus pada waktu-waktu tertentu: [[t, pose], ...] */
export const poseAt = (t: number, keys: [number, Pose][], d = 0.22): Pose => {
  let p = keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [tk, q] = keys[i];
    if (t >= tk - d) p = mixPose(p, q, ip(t, [tk - d, tk], [0, 1], E.io));
  }
  return p;
};
export const pick = <T,>(t: number, keys: [number, T][]): T => {
  let v = keys[0][1];
  for (const [tk, x] of keys) if (t >= tk) v = x;
  return v;
};
/** gelembung "?!" komik */
export const Bubble: React.FC<{ x: number; y: number; s: number; text: string; c?: string }> = ({ x, y, s, text, c = K.white }) => {
  if (s <= 0.01) return null;
  const w = text.length * 34 + 50;
  return (
    <g transform={`translate(${x} ${y}) scale(${s}) rotate(${-6})`}>
      <path d={`M${-w / 2} -40 Q${-w / 2} -56 ${-w / 2 + 16} -56 L${w / 2 - 16} -56 Q${w / 2} -56 ${w / 2} -40 L${w / 2} 16 Q${w / 2} 32 ${w / 2 - 16} 32 L-6 32 L-26 58 L-24 32 L${-w / 2 + 16} 32 Q${-w / 2} 32 ${-w / 2} 16 Z`} fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <text y={4} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={INK}>
        {text}
      </text>
    </g>
  );
};

const OF: Record<string, Outfit> = {
  hook: { kind: "shirt", top: "#BFE3FF", bottom: "#2F3A66", bottomKind: "skirt", shoe: "#2B1D3A" },
  minum: { kind: "shirt", top: "#FFD36E", bottom: "#3B4A7A", bottomKind: "pants", shoe: "#7A4A33" },
  ginjal: { kind: "blazer", top: "#FFFFFF", second: "#2F7F9F", bottom: "#24406B", bottomKind: "pants" },
  lapis: { kind: "cardigan", top: "#FFF4E6", second: "#7FDCC4", bottom: "#C07A4A", bottomKind: "skirt" },
  ember: { kind: "hoodie", top: "#C9B5FF", bottom: "#3D4A80", bottomKind: "pants", shoe: "#fff" },
};

// ================================================================== 1. HOOK: 8 gelas dicentang, pipi tetap retak (frame 0)
export const Hook: React.FC<Pp> = ({ t }) => {
  const G0 = 0.12, GD = (EV.kok - 0.12) / 8;
  const crack = 0.72 + 0.28 * ip(t, [EV.kering - 0.05, EV.kering + 0.35], [0, 1], E.io);
  const dull = 0.12 + 0.5 * ip(t, [EV.kusam - 0.05, EV.kusam + 0.4], [0, 1], E.io);
  const shock = t >= EV.kering - 0.05 && t < EV.ada;
  const look = t >= EV.ada;
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const armR = poseAt(t, [[0, ik(206, 168, "open", true)], [EV.kering, ik(120, 150, "open", true)], [EV.ada, ik(176, 440, "open")], [EV.ketiga, ik(330, 440, "point")]]);
  const armL = poseAt(t, [[0, ik(206, 176, "hold")], [EV.ada, ik(206, 210, "hold")]]);
  const sh = shock ? Math.sin((t - EV.kering) * 40) * 4 * Math.exp(-(t - EV.kering) * 4) : 0;
  const ex = shock
    ? { eyes: "wide" as const, brow: "up" as const, mouth: "o" as const }
    : look
      ? t >= EV.ketiga
        ? { eyes: "wide" as const, brow: "up" as const, mouth: "o" as const, gx: 12, gy: 12 }
        : t >= EV.lembap - 0.1
          ? { eyes: "open" as const, brow: "worried" as const, mouth: "smile" as const, gx: 12, gy: 10 }
          : { eyes: "side" as const, brow: "flat" as const, mouth: "flat" as const, gx: 13, gy: 12 }
      : { eyes: "squint" as const, brow: "worried" as const, mouth: "frown" as const };
  const bob = Math.sin(t * 2.2) * 5;
  const nDone = Math.max(0, Math.min(8, Math.floor((t - G0) / GD) + 1));
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(300 890) rotate(${t * 10})`}>
          <circle r={290} fill="none" stroke={MN.aqua} strokeWidth={4} strokeDasharray="4 18" strokeLinecap="round" opacity={0.55} />
        </g>
        <circle cx={300} cy={890} r={240} fill="#fff" opacity={0.6} />
        <clipPath id="hkclip">
          <rect x={0} y={0} width={1080} height={1122} />
        </clipPath>
        <g clipPath="url(#hkclip)">
          <g transform={`translate(${300 + sh} ${885 + bob}) scale(0.92)`}>
            <Mira t={t} id="hook" outfit={OF.hook} ex={{ ...ex, crack, dull }} armL={armL} armR={armR} legs="none" propL={<Tumbler id="hk" s={0.62} c={AQ.mint} />} tilt={shock ? -4 : look ? 5 : -2} />
          </g>
        </g>
        {/* 8 gelas: dicentang satu-satu, air habis diminum */}
        {Array.from({ length: 8 }, (_, i) => {
          const x = 615 + (i % 4) * 84, y = 712 + Math.floor(i / 4) * 150;
          const tk = G0 + i * GD;
          const ck = spr(t, tk, 9, 260);
          const lv = 0.85 - 0.8 * ip(t, [tk - 0.15, tk + 0.1], [0, 1]);
          const hop = Math.sin(Math.min(1, Math.max(0, (t - tk + 0.12) / 0.3)) * Math.PI) * 14;
          return (
            <g key={i} transform={`translate(${x} ${y - hop})`}>
              <g transform="scale(0.62)">
                <Glass id={`hg${i}`} level={lv} t={t} />
              </g>
              {ck > 0.01 ? (
                <g transform={`translate(26 -40) scale(${ck * 0.7}) rotate(${(1 - ck) * -40})`}>
                  <Check />
                </g>
              ) : null}
              <Burst t={t} t0={tk} x={0} y={-20} n={6} r={50} c={MN.aqua} />
            </g>
          );
        })}
        <Tag x={740} y={630} text={nDone >= 8 ? "8/8 GELAS!" : `${nDone}/8 GELAS`} bg={nDone >= 8 ? K.teal : MN.blue} s={spr(t, -1, 10, 220) * (1 + (nDone >= 8 ? 0.08 * Math.sin(Math.min(1, (t - EV.kok) * 3) * Math.PI) : 0))} size={26} />
        <Bubble x={470} y={735} s={spr(t, EV.kok - 0.05, 9, 260) * (1 - ip(t, [EV.ada - 0.2, EV.ada], [0, 1]))} text="KOK?!" />
        {/* label masalah menunjuk pipi */}
        {([["KERING", EV.kering, 985, K.red], ["KUSAM", EV.kusam, 1062, "#8C7B70"]] as [string, number, number, string][]).map(([txt, t0, y, c], i) => {
          const p = spr(t, t0 - 0.05, 9, 260) * (1 - ip(t, [EV.dan0 - 0.2, EV.dan0], [0, 1]));
          if (p < 0.01) return null;
          return (
            <g key={txt}>
              <path d={`M405 ${960 + i * 30} L${640 + (1 - p) * 40} ${y}`} stroke={INK} strokeWidth={4} strokeLinecap="round" opacity={p} />
              <circle cx={405} cy={960 + i * 30} r={8} fill={c} stroke={INK} strokeWidth={3} opacity={p} />
              <Tag x={740} y={y} text={txt} bg={c} s={p} rot={(i ? 3 : -3)} size={30} />
            </g>
          );
        })}
        <Burst t={t} t0={EV.kering} x={400} y={960} n={10} c={K.red} r={110} />
        <LockStrip t={t} hot={hot} color={MN.blue} title="3 FAKTA" sub={["biar kulit beneran lembap", "no. 3 paling sering di-skip"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.25} x={540} y={1060} text="Tebak fakta no. 3?" word="" line2="tulis tebakanmu di komen" color={MN.blue} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-1} kicker="TIAP HARI 8 GELAS" lines={[["Minum banyak,"], [{ i: "kulit tetap kering?" }]]} color={MN.blue} hl={MN.lemon} size={0.92} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. KEBIASAAN: minum terus, bolak-balik ke toilet
const Dispenser: React.FC<{ t: number; glug: number }> = ({ t, glug }) => (
  <g>
    <defs>
      <linearGradient id="galg" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#5CC2F2" stopOpacity="0.75" />
        <stop offset="0.35" stopColor="#D8F3FF" stopOpacity="0.9" />
        <stop offset="1" stopColor="#3DA9E8" stopOpacity="0.8" />
      </linearGradient>
    </defs>
    {/* galon */}
    <path d="M-70 -250 Q-70 -300 -30 -306 L-20 -330 L20 -330 L30 -306 Q70 -300 70 -250 L70 -120 Q70 -100 50 -96 L-50 -96 Q-70 -100 -70 -120 Z" fill="url(#galg)" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    {[-210, -170, -130].map((y) => (
      <path key={y} d={`M-70 ${y} Q0 ${y + 12} 70 ${y}`} fill="none" stroke={INK} strokeWidth={3} opacity={0.3} />
    ))}
    <rect x={-56} y={-290} width={10} height={180} rx={5} fill="#fff" opacity={0.6} />
    {Array.from({ length: 5 }, (_, i) => {
      const q = (t * 1.4 + i / 5) % 1;
      return <circle key={i} cx={-20 + (i % 3) * 20} cy={-110 - q * 170} r={(5 + (i % 2) * 4) * (0.6 + glug)} fill="#fff" opacity={(1 - q) * (0.3 + glug * 0.7)} />;
    })}
    {/* kabinet */}
    <rect x={-90} y={-100} width={180} height={300} rx={18} fill="#FFFFFF" stroke={INK} strokeWidth={6} />
    <rect x={-70} y={-60} width={140} height={70} rx={12} fill="#EAF6FC" stroke={INK} strokeWidth={4} />
    <rect x={-36} y={-30} width={22} height={30} rx={6} fill={K.red} stroke={INK} strokeWidth={3} />
    <rect x={14} y={-30} width={22} height={30} rx={6} fill={MN.aqua} stroke={INK} strokeWidth={3} />
    <rect x={-60} y={40} width={120} height={14} rx={6} fill="#CFD8E3" stroke={INK} strokeWidth={3} />
    <path d="M-60 90 L60 90 M-60 130 L60 130" stroke={INK} strokeWidth={3} opacity={0.25} />
    <rect x={-80} y={-92} width={10} height={280} rx={5} fill="#fff" opacity={0.8} />
  </g>
);

export const Minum: React.FC<Pp> = ({ t }) => {
  const s0 = ST.minum;
  const g1 = EV.minum1, g2 = EV.makin + 0.08, g3 = EV.banyak + 0.12;
  const drinking = [g1, g2, g3].some((g) => t > g - 0.12 && t < g + 0.3);
  const glug = Math.max(...[g1, g2, g3].map((g) => Math.max(0, 1 - Math.abs(t - g - 0.1) / 0.3)));
  const wA = EV.bolak - 0.12, wB = EV.toilet - 0.08, wC = EV.toilet + 0.3, wD = EV.pernah - 0.02;
  const x = t < wA ? 330 : t < wB ? ip(t, [wA, wB], [330, 640], E.io) : t < wC ? 640 : ip(t, [wC, wD], [640, 470], E.io);
  const walking = (t > wA && t < wB) || (t > wC && t < wD);
  const door = t < EV.toilet - 0.1 ? 0 : t < EV.toilet + 0.2 ? ip(t, [EV.toilet - 0.1, EV.toilet + 0.1], [0, 1], E.out) : ip(t, [EV.toilet + 0.2, EV.toilet + 0.5], [1, 0], E.back);
  const shy = t >= EV.pernah;
  const armR = poseAt(t, [[0, ik(210, 250, "hold")], [g1, P.drink], [g1 + 0.32, ik(210, 250, "hold")], [g2, P.drink], [g2 + 0.3, ik(210, 250, "hold")], [g3, P.drink], [g3 + 0.32, ik(200, 330, "hold")], [wD, ik(170, 400, "fist")]], 0.12);
  const swing = walking ? Math.sin(t * 15) * 0.5 : 0;
  const armL = shy ? poseAt(t, [[0, ik(190, 420, "open")], [EV.pernah + 0.15, P.cover]]) : walking ? ik(180 + swing * 50, 440 - Math.abs(swing) * 20, "fist") : ik(180, 450, "open");
  const ex = shy
    ? { eyes: "side" as const, gx: -13, gy: 4, brow: "worried" as const, mouth: "wavy" as const, blush: 1 }
    : walking
      ? { eyes: "squint" as const, brow: "worried" as const, mouth: "teeth" as const }
      : drinking
        ? { eyes: "closed" as const, brow: "neutral" as const, mouth: "drink" as const }
        : { eyes: "happy" as const, mouth: "grin" as const };
  const plus = [g1, g2, g3];
  return (
    <AbsoluteFill>
      <Stage2>
        {/* lantai ubin */}
        <rect x={0} y={1140} width={1080} height={200} fill="#DFF3FB" />
        {Array.from({ length: 10 }, (_, i) => (
          <path key={i} d={`M${i * 120 - 40} 1140 L${i * 120 - 120} 1340`} stroke="#fff" strokeWidth={4} opacity={0.8} />
        ))}
        <path d="M0 1140 L1080 1140" stroke={INK} strokeWidth={5} />
        {/* jejak langkah */}
        {t > wA
          ? Array.from({ length: 7 }, (_, i) => {
              const fx = 360 + i * 44;
              const shown = ip(t, [wA + i * 0.06, wA + i * 0.06 + 0.1], [0, 1]) * (1 - ip(t, [wD + 0.3, wD + 0.6], [0, 0.7]));
              return <ellipse key={i} cx={fx} cy={1170 + (i % 2) * 22} rx={16} ry={8} fill={MN.aqua} opacity={0.45 * shown} />;
            })
          : null}
        <g transform={`translate(175 ${1140 - 200}) scale(${spr(t, s0 - 0.1, 11, 180)})`}>
          <Dispenser t={t} glug={glug} />
        </g>
        <g transform="translate(800 1140)">
          <Door swing={door} t={t} />
        </g>
        {door > 0.05 ? (
          <g transform={`translate(700 ${760 - door * 20})`} opacity={door}>
            {[0, 1, 2].map((k) => (
              <path key={k} d={`M${k * 30} 0 q10 -12 0 -24 q-10 -12 0 -24`} fill="none" stroke={MN.aqua} strokeWidth={5} strokeLinecap="round" transform={`translate(0 ${-((t * 60 + k * 10) % 30)})`} />
            ))}
          </g>
        ) : null}
        {/* Mira */}
        <g transform={`translate(${x} 794) scale(0.52)`}>
          <Mira t={t} id="minum" outfit={OF.minum} ex={ex} armL={armL} armR={armR} legs={walking ? "walk" : "stand"} walk={t * 15} propR={<Tumbler id="mn" s={0.6} c={AQ.mint} />} sweat={walking || shy} tilt={shy ? -7 : drinking ? -10 : 0} />
        </g>
        {/* +1 gelas melayang tiap teguk */}
        {plus.map((g, i) => {
          const a = t - g;
          if (a < 0 || a > 0.75) return null;
          return (
            <g key={i} transform={`translate(${330 + 70 + i * 26} ${650 - a * 90})`} opacity={1 - Math.max(0, a - 0.5) / 0.25}>
              <Tag x={0} y={0} text={`+${i + 1} GELAS`} bg={MN.blue} s={spr(t, g, 9, 260)} size={24} rot={-4 + i * 4} />
            </g>
          );
        })}
        <Burst t={t} t0={g3} x={420} y={690} n={8} c={K.yellow} r={80} />
        {/* panah bolak-balik */}
        {(() => {
          const p = spr(t, EV.bolak - 0.1, 10, 220) * (1 - ip(t, [EV.pernah - 0.1, EV.pernah + 0.1], [0, 1]));
          if (p < 0.01) return null;
          return (
            <g transform={`translate(500 730) scale(${p})`}>
              <path d="M-150 -14 L130 -14" stroke={INK} strokeWidth={8} strokeLinecap="round" strokeDasharray="20 14" strokeDashoffset={-t * 90} />
              <path d="M112 -34 L146 -14 L112 6" fill="none" stroke={INK} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
              <path d="M150 18 L-130 18" stroke={MN.blue} strokeWidth={8} strokeLinecap="round" strokeDasharray="20 14" strokeDashoffset={t * 90} />
              <path d="M-112 -2 L-146 18 L-112 38" fill="none" stroke={MN.blue} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
              <Tag x={0} y={-62} text="BOLAK-BALIK" bg={MN.coral} s={1} size={26} rot={-3} />
            </g>
          );
        })()}
        <Tag x={800} y={640} text="TOILET LAGI?!" bg={K.red} s={spr(t, EV.toilet, 9, 260) * (1 - ip(t, [EV.pernah + 0.4, EV.pernah + 0.6], [0, 1]))} size={26} rot={4} />
        <Burst t={t} t0={EV.toilet} x={800} y={760} n={10} c={MN.aqua} r={120} />
        <Bubble x={650} y={700} s={spr(t, EV.pernah + 0.05, 9, 260)} text="hehe.." c="#FFE3EE" />
        <CommentSticker t={t} t0={EV.ketik0 - 0.05} x={540} y={1210} text="Kamu pernah juga?" word="PERNAH" color={MN.blue} rot={2} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="TERUS..." lines={[["Minum makin"], [{ i: "banyak" }]]} color={MN.blue} hl={MN.lemon} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<Pp> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bukan langsung ke kulit!" bg={["#E6F7FF", "#6CC8F2"]} ray={["#A8E2FA", "#CDEFFF"]} dot={MN.blue} />
  </AbsoluteFill>
);

// ================================================================== 4. GINJAL: air lewat tubuh -> ginjal -> keluar; panah ke kulit dicoret
const PATH: [number, number][] = [[380, 600], [380, 712], [386, 800], [400, 872], [380, 952], [380, 1052], [380, 1180]];
const along = (u: number): [number, number] => {
  const segs = PATH.length - 1;
  const x = Math.max(0, Math.min(0.9999, u)) * segs;
  const i = Math.floor(x), f = x - i;
  return [PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * f, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * f];
};
export const Ginjal: React.FC<Pp> = ({ t }) => {
  const s0 = ST.ginjal;
  const pour = ip(t, [s0 + 0.15, s0 + 0.5], [0, 1], E.io);
  const flow = ip(t, [EV.kelebihan + 0.1, EV.kelebihan + 0.5], [0, 1]);
  const kg = ip(t, [EV.ginjal - 0.1, EV.ginjal + 0.2], [0, 1]);
  const out = ip(t, [EV.keluar - 0.05, EV.keluar + 0.3], [0, 1]);
  const umax = 4 / 6 + out * (2 / 6);
  const arrow = ip(t, [EV.bukan - 0.4, EV.bukan], [0, 1], E.io);
  const xx = spr(t, EV.bukan, 8, 300);
  const xa = Math.max(0, t - EV.bukan);
  const nod = t > EV.bukan && t < EV.bukan + 1 ? Math.sin(xa * 16) * 9 * Math.exp(-xa * 2.5) : 0;
  const ex = t >= EV.bukan ? { eyes: "squint" as const, brow: "angry" as const, mouth: "frown" as const } : t >= EV.ginjal ? { eyes: "happy" as const, mouth: "grin" as const } : { eyes: "open" as const, brow: "up" as const, mouth: "open" as const, gx: -12 };
  const armL = poseAt(t, [[0, ik(170, 420, "open")], [s0 + 0.4, P.point], [EV.bukan, ik(300, 200, "open")]]);
  const armR = poseAt(t, [[0, P.hip], [EV.bukan, ik(300, 200, "open")]]);
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={380} cy={930} r={300} fill="#fff" opacity={0.5} />
        {/* gelas menuang dari atas */}
        <g transform={`translate(${470 - pour * 40} ${640 - pour * 10}) rotate(${-pour * 70}) scale(0.6)`}>
          <Glass id="gjg" level={0.7 - flow * 0.4} t={t} />
        </g>
        {/* siluet tubuh */}
        <g>
          <path d="M318 790 Q380 770 442 790 L482 820 Q500 900 470 1000 L452 1090 L308 1090 L290 1000 Q260 900 278 820 Z" fill="#E8F7FF" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M290 830 Q246 920 254 1040 M470 830 Q514 920 506 1040" fill="none" stroke={INK} strokeWidth={42} strokeLinecap="round" />
          <path d="M290 830 Q246 920 254 1040 M470 830 Q514 920 506 1040" fill="none" stroke="#E8F7FF" strokeWidth={32} strokeLinecap="round" />
          <path d="M340 1080 L336 1215 M420 1080 L424 1215" fill="none" stroke={INK} strokeWidth={50} strokeLinecap="round" />
          <path d="M340 1080 L336 1215 M420 1080 L424 1215" fill="none" stroke="#E8F7FF" strokeWidth={40} strokeLinecap="round" />
          <path d="M310 1080 L450 1080 L452 1100 L308 1100 Z" fill="#E8F7FF" />
          <rect x={356} y={740} width={48} height={56} rx={16} fill="#E8F7FF" stroke={INK} strokeWidth={5} />
          <circle cx={380} cy={700} r={64} fill="#E8F7FF" stroke={INK} strokeWidth={6} />
          <path d="M366 716 Q380 726 394 716" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
          <circle cx={360} cy={694} r={5} fill={INK} />
          <circle cx={400} cy={694} r={5} fill={INK} />
          {/* saluran */}
          <path d={`M${PATH.map((p) => p.join(" ")).join(" L")}`} fill="none" stroke={MN.aqua} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" opacity={0.25} />
          <path d="M370 850 Q420 830 432 870 Q440 912 396 908 Q362 904 370 850 Z" fill="#FFD7DF" stroke={INK} strokeWidth={4} />
          <g transform="translate(380 952) scale(0.62)">
            <Kidneys glow={kg} t={t} />
          </g>
          <path d="M352 1030 Q380 1010 408 1030 Q418 1068 380 1074 Q342 1068 352 1030 Z" fill="#FFF3B0" stroke={INK} strokeWidth={4} />
          <path d={`M352 1050 Q380 ${1046 - out * 6} 408 1050 L404 1066 Q380 1072 356 1066 Z`} fill={MN.aqua} opacity={0.4 + out * 0.4} />
        </g>
        {/* tetes air mengalir */}
        {flow > 0.01
          ? Array.from({ length: 7 }, (_, i) => {
              const u = ((t - EV.kelebihan) * 0.38 + i / 7) % 1;
              const uu = u * umax;
              const [px, py] = along(uu);
              const fade = Math.min(1, u * 8) * (uu > 0.97 ? 0 : 1);
              return (
                <g key={i} transform={`translate(${px} ${py}) scale(${flow * 0.7})`} opacity={fade}>
                  <Drop />
                </g>
              );
            })
          : null}
        {/* label */}
        {(() => {
          const p = spr(t, EV.ginjal - 0.05, 9, 260);
          return p > 0.01 ? (
            <g>
              <path d="M225 952 L330 952" stroke={INK} strokeWidth={4} opacity={p} />
              <Tag x={170} y={952} text="GINJAL" bg={K.red} s={p} size={28} rot={-4} />
            </g>
          ) : null;
        })()}
        <Tag x={210} y={1160} text="KELUAR" bg={MN.blue} s={spr(t, EV.keluar, 9, 260)} size={26} rot={3} />
        <Burst t={t} t0={EV.ginjal} x={380} y={952} n={10} c={K.yellow} r={120} />
        {/* panah ke kulit (dicoret) */}
        <g opacity={arrow}>
          <path d="M470 870 Q560 790 640 800" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" strokeDasharray="16 12" strokeDashoffset={-t * 60} />
          <path d="M622 782 L646 800 L620 818" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
          <g transform="translate(720 800)">
            <rect x={-70} y={-62} width={140} height={124} rx={28} fill="#F7D3BC" stroke={INK} strokeWidth={5} />
            {Array.from({ length: 9 }, (_, i) => (
              <circle key={i} cx={-44 + (i % 3) * 44} cy={-36 + Math.floor(i / 3) * 34} r={4} fill="#D9A07E" opacity={0.7} />
            ))}
            <path d="M-50 -40 Q-10 -56 40 -44" stroke="#fff" strokeWidth={7} strokeLinecap="round" fill="none" opacity={0.5} />
          </g>
          <Tag x={720} y={905} text="KULIT" bg="#D9946C" s={spr(t, EV.kulit1 - 0.1, 9, 260)} size={26} />
        </g>
        {xx > 0.01 ? (
          <g transform={`translate(${560 + Math.sin(xa * 60) * 8 * Math.exp(-xa * 6)} 815) scale(${xx * 1.4}) rotate(${(1 - xx) * 60})`}>
            <Cross />
          </g>
        ) : null}
        <Burst t={t} t0={EV.bukan} x={560} y={815} n={10} c={K.red} r={100} />
        {/* Mira menjelaskan */}
        <clipPath id="gjclip">
          <rect x={0} y={0} width={1080} height={1228} />
        </clipPath>
        <g clipPath="url(#gjclip)">
          <g transform={`translate(810 ${1050 + Math.sin(t * 2.4) * 4}) scale(0.44)`}>
            <Mira t={t} id="ginjal" outfit={OF.ginjal} ex={ex} armL={armL} armR={armR} legs="none" tilt={nod} />
          </g>
        </g>
        <text x={90} y={1250} fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
          *ilustrasi
        </text>
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="FAKTANYA" lines={[["Kelebihan air"], [{ i: "lewat ginjal" }]]} color={MN.blue} hl={MN.lemon} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: penting buat tubuh -> lapisan terluar kehilangan air
export const Lapis: React.FC<Pp> = ({ t }) => {
  const s0 = ST.lapis;
  const B = EV.tapi - 0.05;
  const mv = ip(t, [B, B + 0.45], [0, 1], E.io);
  const mx = 540 + (180 - 540) * mv, my = 950 + (1080 - 950) * mv, ms = 0.78 + (0.4 - 0.78) * mv;
  const armL = t < B ? poseAt(t, [[0, ik(180, 440, "open")], [EV.penting, P.thumb]]) : P.chin;
  const armR = t < B ? ik(212, 240, "hold") : ik(180, 440, "open");
  const ex = t < B ? (t >= EV.penting ? { eyes: "happy" as const, mouth: "grin" as const } : { eyes: "open" as const, mouth: "smile" as const, brow: "up" as const }) : t >= EV.kehilangan ? { eyes: "wide" as const, brow: "worried" as const, mouth: "o" as const, gx: 10, gy: -10 } : { eyes: "side" as const, gx: 12, gy: -12, brow: "flat" as const, mouth: "flat" as const };
  const slab = spr(t, B + 0.1, 12, 160);
  const gaps = ip(t, [EV.kering2 - 0.1, EV.kering2 + 0.5], [0, 1]);
  const loss = ip(t, [EV.kehilangan - 0.1, EV.kehilangan + 1.2], [0, 1]);
  const hl = spr(t, EV.terluar - 0.05, 8, 240);
  const wa = win(t, s0, B + 0.2), wb = ip(t, [B, B + 0.3], [0, 1]);
  const X0 = 300, X1 = 880, Y0 = 740;
  return (
    <AbsoluteFill>
      <Stage2>
        {/* A: penting buat tubuh */}
        {wa > 0.01 ? (
          <g opacity={wa}>
            <g transform={`translate(540 900) rotate(${t * 14})`}>
              {Array.from({ length: 12 }, (_, i) => (
                <path key={i} d="M0 0 L-50 -560 L50 -560 Z" fill="#fff" opacity={0.5} transform={`rotate(${i * 30})`} />
              ))}
            </g>
            <Tag x={540} y={690} text="PENTING BUAT TUBUH" bg={K.teal} s={spr(t, EV.penting - 0.05, 10, 220)} size={30} rot={-2} />
            <g transform={`translate(830 820) scale(${spr(t, EV.penting, 9, 260) * 1.4})`}>
              <Check />
            </g>
            {[0, 1, 2, 3, 4].map((i) => {
              const a = (i / 5) * Math.PI * 2 + t * 1.2;
              const p = spr(t, EV.tubuh + i * 0.05, 10, 220);
              return (
                <g key={i} transform={`translate(${540 + Math.cos(a) * 300} ${900 + Math.sin(a) * 200}) scale(${p})`}>
                  <Drop s={0.9} />
                </g>
              );
            })}
          </g>
        ) : null}
        {/* B: penampang kulit */}
        {wb > 0.01 ? (
          <g opacity={wb} transform={`translate(590 ${900 + (1 - slab) * 200}) scale(${0.85 + 0.15 * slab}) translate(-590 -900)`}>
            <path d={`M${X0} ${Y0} L${X0 + 40} ${Y0 - 40} L${X1 + 40} ${Y0 - 40} L${X1} ${Y0} Z`} fill="#FFEDE2" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <path d={`M${X1} ${Y0} L${X1 + 40} ${Y0 - 40} L${X1 + 40} ${Y0 + 300} L${X1} ${Y0 + 340} Z`} fill="#E9A99A" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <rect x={X0} y={Y0 + 70} width={X1 - X0} height={170} fill="#F8CDB9" />
            <rect x={X0} y={Y0 + 240} width={X1 - X0} height={100} fill="#F2A9A0" />
            {Array.from({ length: 7 }, (_, i) => (
              <path key={i} d={`M${X0 + 20 + i * 80} ${Y0 + 330} q20 -40 40 0`} fill="none" stroke="#D9837A" strokeWidth={4} />
            ))}
            {/* bata sel (lapisan terluar) */}
            {Array.from({ length: 2 }, (_, r) =>
              Array.from({ length: 8 }, (_, c) => {
                const bx = X0 + 6 + c * 72 + (r % 2 ? 36 : 0) - (r % 2 && c === 7 ? 0 : 0);
                if (bx + 64 > X1) return null;
                const gapOpen = gaps * (rnd(`gp${r}${c}`) > 0.5 ? 1 : 0.3);
                return (
                  <g key={`${r}-${c}`} transform={`translate(${bx + 32} ${Y0 + 18 + r * 34}) scale(${1 - gapOpen * 0.12} 1)`}>
                    <rect x={-32} y={-14} width={64} height={28} rx={10} fill={hl > 0.01 ? "#FFF6D8" : "#FFE6D6"} stroke={INK} strokeWidth={3} />
                    <rect x={-24} y={-9} width={30} height={5} rx={2.5} fill="#fff" opacity={0.7} />
                  </g>
                );
              }),
            )}
            {hl > 0.01 ? <rect x={X0 - 6} y={Y0 - 6} width={X1 - X0 + 12} height={82} rx={14} fill="none" stroke={K.yellow} strokeWidth={8} opacity={Math.min(1, hl) * (0.6 + 0.4 * Math.sin(t * 10))} /> : null}
            <rect x={X0} y={Y0} width={X1 - X0} height={340} fill="none" stroke={INK} strokeWidth={5} />
            {/* tetes air di lapisan tengah, sebagian lolos ke atas saat kehilangan air */}
            {Array.from({ length: 9 }, (_, i) => {
              const bx = X0 + 50 + i * 62;
              const esc = i % 2 === 0 ? loss : loss * 0.0;
              const ph = ((t - EV.kehilangan) * 0.9 + i * 0.13) % 1;
              const rise = esc > 0.01 ? Math.max(0, ph) : 0;
              const y = Y0 + 150 + Math.sin(t * 3 + i) * 8 - rise * 260;
              const sc = 0.8 * (1 - (i % 2 === 0 ? loss * 0.3 : 0)) * (rise > 0.6 ? 1 - (rise - 0.6) / 0.4 : 1);
              return (
                <g key={i} transform={`translate(${bx} ${y}) scale(${Math.max(0, sc)})`} opacity={1 - (i % 2 === 1 ? loss * 0.6 : 0)}>
                  <Drop s={0.9} />
                </g>
              );
            })}
            {loss > 0.05
              ? Array.from({ length: 5 }, (_, i) => {
                  const q = (t * 0.7 + i / 5) % 1;
                  return <path key={i} d="M0 0 q14 -18 0 -36 q-14 -18 0 -36" fill="none" stroke={MN.aqua} strokeWidth={6} strokeLinecap="round" opacity={loss * (1 - q)} transform={`translate(${X0 + 60 + i * 120} ${Y0 - 30 - q * 90})`} />;
                })
              : null}
            {/* label */}
            {(() => {
              const p = spr(t, EV.lapisan - 0.05, 9, 240);
              return p > 0.01 ? (
                <g>
                  <path d={`M${X1 - 120} ${Y0 + 30} L${X1 - 90} ${Y0 - 70}`} stroke={INK} strokeWidth={4} opacity={p} />
                  <Tag x={X1 - 120} y={Y0 - 92} text="LAPISAN TERLUAR" bg={MN.coral} s={p} size={26} rot={-3} />
                </g>
              ) : null;
            })()}
            <Tag x={590} y={Y0 + 380} text="AIR GAMPANG HILANG" bg={MN.blue} s={spr(t, EV.kehilangan + 0.1, 9, 240)} size={26} rot={2} />
          </g>
        ) : null}
        {/* meter kelembapan (tanpa angka) */}
        {wb > 0.01 ? (
          <g transform="translate(206 760)" opacity={wb}>
            <rect x={-26} y={0} width={52} height={220} rx={26} fill="#fff" stroke={INK} strokeWidth={5} />
            <clipPath id="lpmeter">
              <rect x={-20} y={6} width={40} height={208} rx={20} />
            </clipPath>
            <rect x={-20} y={6 + 208 * (0.15 + loss * 0.55)} width={40} height={220} fill={MN.aqua} clipPath="url(#lpmeter)" />
            <g transform="translate(0 -30)">
              <Drop s={1.1} />
            </g>
          </g>
        ) : null}
        <clipPath id="lpclip">
          <rect x={0} y={0} width={1080} height={1228} />
        </clipPath>
        <g clipPath="url(#lpclip)">
          <g transform={`translate(${mx} ${my + Math.sin(t * 2.2) * 4}) scale(${ms})`}>
            <Mira t={t} id="lapis" outfit={OF.lapis} ex={ex} armL={armL} armR={armR} legs="none" propR={t < B ? <g transform="scale(0.55)"><Glass id="lpg" level={0.8} t={t} /></g> : undefined} tilt={t < B ? 4 : -6} />
          </g>
        </g>
        <Burst t={t} t0={EV.penting} x={830} y={820} n={10} c={K.teal} r={110} />
        <text x={930} y={1250} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2} opacity={wb}>
          *ilustrasi
        </text>
      </Stage2>
      <div style={{ opacity: 1 - ip(t, [B - 0.15, B + 0.05], [0, 1]) }}>
        <Title2 t={t} t0={s0 + 0.05} kicker="TERNYATA" lines={[["Minum air"], [{ i: "penting buat tubuh" }]]} color={MN.blue} hl={MN.lemon} size={0.92} />
      </div>
      {t > B ? <Title2 t={t} t0={B + 0.05} kicker="TAPI..." lines={[["Lapisan terluar"], [{ i: "kehilangan air" }]]} color={MN.coral} hl={MN.lemon} size={0.92} /> : null}
    </AbsoluteFill>
  );
};

// ================================================================== 6. EMBER BOCOR: diisi terus, menetes, lalu ditambal
const Can: React.FC<{ tilt: number }> = ({ tilt }) => (
  <g transform={`rotate(${tilt})`}>
    <defs>
      <linearGradient id="cang" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#FFB84D" />
        <stop offset="0.4" stopColor="#FFE08A" />
        <stop offset="1" stopColor="#E89A2E" />
      </linearGradient>
    </defs>
    <path d="M-40 -20 L-150 -70" stroke={INK} strokeWidth={22} strokeLinecap="round" />
    <path d="M-40 -20 L-150 -70" stroke="#FFD36E" strokeWidth={12} strokeLinecap="round" />
    <g transform="translate(-160 -74) rotate(-24)">
      <rect x={-12} y={-24} width={24} height={48} rx={8} fill="#FFD36E" stroke={INK} strokeWidth={4} />
      {[-12, 0, 12].map((y) => (
        <circle key={y} cx={-6} cy={y} r={2.5} fill={INK} />
      ))}
    </g>
    <path d="M30 -60 Q90 -60 90 -10 Q90 30 50 34" fill="none" stroke={INK} strokeWidth={16} strokeLinecap="round" />
    <path d="M30 -60 Q90 -60 90 -10 Q90 30 50 34" fill="none" stroke="#FFD36E" strokeWidth={8} strokeLinecap="round" />
    <rect x={-56} y={-56} width={112} height={112} rx={24} fill="url(#cang)" stroke={INK} strokeWidth={5} />
    <rect x={-44} y={-46} width={12} height={90} rx={6} fill="#fff" opacity={0.5} />
    <ellipse cy={-56} rx={52} ry={10} fill="#FFE9B0" stroke={INK} strokeWidth={4} />
  </g>
);
export const Ember: React.FC<Pp> = ({ t }) => {
  const s0 = ST.ember;
  const land = EV.ember - 0.05;
  const fall = ip(t, [s0 + 0.05, land], [0, 1], E.in);
  const la = Math.max(0, t - land);
  const sq = t > land ? Math.sin(la * 20) * 0.14 * Math.exp(-la * 5) : 0;
  const spurt = ip(t, [EV.bocor - 0.1, EV.bocor + 0.2], [0, 1]);
  const pour = ip(t, [EV.diisi - 0.2, EV.diisi + 0.1], [0, 1]) * (1 - ip(t, [EV.lubang, EV.lubang + 0.25], [0, 1]));
  const patch = BUCKET_HOLES.map((_, i) => ip(t, [EV.ditambal0 + i * 0.09, EV.ditambal0 + 0.14 + i * 0.09], [0, 1], E.back));
  const allP = patch[2];
  const level = 0.5 - 0.18 * ip(t, [EV.bocor, EV.diisi], [0, 1]) + 0.12 * pour * ip(t, [EV.diisi, EV.lubang], [0, 1]) + 0.4 * ip(t, [EV.ditambal0 + 0.3, ST.langkah - 0.3], [0, 1], E.io);
  const puddle = ip(t, [EV.bocor, EV.ditambal0 + 0.3], [0, 1]);
  const ex =
    t >= EV.ditambal0 + 0.15
      ? { eyes: "happy" as const, mouth: "laugh" as const }
      : t >= EV.lubang
        ? { eyes: "open" as const, gx: -14, gy: 8, brow: "worried" as const, mouth: "frown" as const }
        : t >= EV.diisi
          ? { eyes: "squint" as const, brow: "angry" as const, mouth: "teeth" as const, gx: -10 }
          : t >= EV.bocor
            ? { eyes: "wide" as const, brow: "up" as const, mouth: "o" as const, gx: -12, gy: 8 }
            : { eyes: "open" as const, mouth: "smile" as const, gx: -10 };
  const armL = poseAt(t, [[0, ik(180, 440, "open")], [EV.bocor, P.cheek], [EV.diisi, { a: 165, b: -20, hand: "hold" }], [EV.lubang, ik(300, 330, "point")], [EV.ditambal0 + 0.15, ik(180, 440, "open")]]);
  const armR = poseAt(t, [[0, ik(180, 440, "open")], [EV.bocor, P.cheek], [EV.diisi, P.hip], [EV.ditambal0 + 0.15, P.thumb]]);
  return (
    <AbsoluteFill>
      <Stage2>
        <rect x={0} y={1150} width={1080} height={200} fill="#E3F2F8" />
        <path d="M0 1150 L1080 1150" stroke={INK} strokeWidth={5} />
        {/* genangan + riak */}
        <ellipse cx={400} cy={1170} rx={60 + puddle * 200} ry={12 + puddle * 26} fill={MN.aqua} opacity={0.5} />
        {spurt * (1 - allP) > 0.05
          ? [0, 1, 2].map((k) => {
              const q = (t * 1.3 + k / 3) % 1;
              return <ellipse key={k} cx={300 + k * 110} cy={1172} rx={10 + q * 60} ry={3 + q * 12} fill="none" stroke="#fff" strokeWidth={4} opacity={(1 - q) * spurt * (1 - allP)} />;
            })
          : null}
        <g transform={`translate(400 ${1000 - (1 - fall) * 900}) scale(${0.95 * (1 + sq)} ${0.95 * (1 - sq)})`}>
          <Bucket level={level} t={t} patch={patch} id="emb" spurt={spurt} />
        </g>
        {t > land && la < 0.6
          ? Array.from({ length: 8 }, (_, i) => {
              const ang = Math.PI + (i / 7) * Math.PI;
              const d = 80 + la * 300;
              return <circle key={i} cx={400 + Math.cos(ang) * d * 1.5} cy={1140 + Math.sin(ang) * d * 0.4} r={(1 - la / 0.6) * 14} fill="#fff" stroke={INK} strokeWidth={2} />;
            })
          : null}
        {/* lingkar sorot lubang */}
        {BUCKET_HOLES.map(([hx, hy], i) => {
          const p = spr(t, EV.lubang + i * 0.06, 10, 240) * (1 - ip(t, [EV.ditambal0, EV.ditambal0 + 0.2], [0, 1]));
          if (p < 0.01) return null;
          return <circle key={i} cx={400 + hx * 0.95} cy={1000 + hy * 0.95} r={(34 + Math.sin(t * 10) * 4) * p} fill="none" stroke={K.red} strokeWidth={6} strokeDasharray="10 7" />;
        })}
        <Tag x={190} y={860} text="LUBANG!" bg={K.red} s={spr(t, EV.lubang, 9, 260) * (1 - ip(t, [EV.ditambal0, EV.ditambal0 + 0.2], [0, 1]))} size={28} rot={-6} />
        <Tag x={210} y={860} text="DITAMBAL!" bg={K.teal} s={spr(t, EV.ditambal0 + 0.35, 9, 240)} size={28} rot={-4} />
        {patch.map((p, i) => <Burst key={i} t={t} t0={EV.ditambal0 + 0.1 + i * 0.09} x={400 + BUCKET_HOLES[i][0] * 0.95} y={1000 + BUCKET_HOLES[i][1] * 0.95} n={6} r={60} c={K.yellow} />)}
        {/* aliran dari gembor */}
        {pour > 0.02
          ? Array.from({ length: 7 }, (_, k) => {
              const q = (t * 2.2 + k / 7) % 1;
              return (
                <g key={k} transform={`translate(${532 - q * 104} ${858 + q * 34 + q * q * 20}) rotate(${30 + q * 30}) scale(${pour * 0.55})`}>
                  <Drop />
                </g>
              );
            })
          : null}
        {/* Mira */}
        <clipPath id="emclip">
          <rect x={0} y={0} width={1080} height={1228} />
        </clipPath>
        <g clipPath="url(#emclip)">
          <g transform={`translate(790 ${910 + Math.sin(t * 2.3) * 4}) scale(0.56)`}>
            <Mira t={t} id="ember" outfit={OF.ember} ex={ex} armL={armL} armR={armR} legs="stand" propL={pour > 0.02 || (t > EV.diisi - 0.25 && t < EV.lubang + 0.25) ? <g transform="translate(-30 -40)"><Can tilt={-18 - pour * 22} /></g> : undefined} tilt={t >= EV.lubang && t < EV.ditambal0 ? -6 : 0} />
          </g>
        </g>
        <Bubble x={690} y={700} s={spr(t, EV.bocor + 0.05, 9, 260) * (1 - ip(t, [EV.diisi - 0.2, EV.diisi], [0, 1]))} text="BOCOR?!" />
        <text x={930} y={1250} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
          *analogi
        </text>
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="KAYAK..." lines={[["Ember"], [{ i: "bocor" }]]} color={MN.blue} hl={MN.lemon} />
    </AbsoluteFill>
  );
};

export { Plaster, Spark, SERIF, rnd };
