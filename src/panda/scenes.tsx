// "Mata Panda Nggak Hilang" — adegan. Tema lavender malam -> pagi cerah. Karakter: Sari (kuncir kuda, tanpa hijab), baju & pose beda tiap adegan.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../panda.json";
import { Card, E, K, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Arm2, Chibi2, Expr, HandPose, Look2, SARI, ik } from "../fpink/chars2";
import {
  AlarmClock, Blanket, ColdMist, EyeZoom, Gauge, HandMirror, INK, IcePack, Label, Magnifier, Mug, Note, PD, Panda, Pillow, Puzzle, Q, SunTube,
  WallClock, Window, Zzz, mix,
} from "./props";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export { PD };

// ------------------------------------------------------------------ baju per adegan
const BASE: Look2 = { ...SARI, id: "pdsr", outfit: undefined, band: undefined, towel: false, sweat: false, mouth: "smile" };
const PJ: Look2 = { ...BASE, id: "pdpj", top: "#AFC3F5", outfit: "pajama" };
const R1: Look2 = { ...BASE, id: "pdr1", top: "#FFF4E6", outfit: "cardigan", tote: "#E9D7B8" };
const R2: Look2 = { ...BASE, id: "pdr2", top: "#FFFFFF", outfit: "blazer", band: "#F4A6C0" };
const R3: Look2 = { ...BASE, id: "pdr3", top: "#FFD36E", outfit: "blouse" };
const SLEEVE: Record<string, [string, string]> = { pdpj: ["#AFC3F5", "#FFFFFF"], pdr1: ["#F7B6CE", "#FFF4E6"], pdr2: ["#2F3A66", "#FFFFFF"], pdr3: ["#FFD36E", "#FFFFFF"] };
const UNDER = "#6B4A6E";

const blinkAt = (t: number, k = 0) => (Math.abs(Math.sin(t * 0.85 + k)) > 0.986 ? 0.08 : 1);

type ArmSpec = { hide?: boolean; tx: number; ty: number; pose?: HandPose; hr?: number; front?: boolean; up?: boolean; children?: React.ReactNode; over?: React.ReactNode };
const L1 = 132, L2 = 120;
const arm = (side: 1 | -1, a: ArmSpec, l: Look2) => {
  if (a.hide) return null;
  const { a1, a2 } = ik(side, a.tx, a.ty, L1, L2, a.up);
  const [sl, cf] = SLEEVE[l.id];
  return <Arm2 side={side} a1={a1} a2={a2} hr={a.hr ?? 0} sleeve={sl} cuff={cf} skin={l.skin ?? "#F8D8C2"} pose={a.pose ?? "open"} over={a.over} l1={L1} l2={L2}>{a.children}</Arm2>;
};
/** total putaran tangan (untuk menegakkan props yang dipegang) */
const handRot = (side: 1 | -1, a: ArmSpec) => {
  const { a1, a2 } = ik(side, a.tx, a.ty, L1, L2, a.up);
  return a1 + a2 + (a.hr ?? 0);
};
const REST_L: ArmSpec = { hide: true, tx: -150, ty: 420, pose: "open" };
const REST_R: ArmSpec = { hide: true, tx: 150, ty: 420, pose: "open" };
const Hero: React.FC<{ l: Look2; ex: Expr; under?: number; underC?: string; puff?: number; blink?: number; L?: ArmSpec; R?: ArmSpec }> = ({
  l, ex, under = 0, underC = UNDER, puff = 0, blink = 1, L = REST_L, R = REST_R,
}) => (
  <g>
    {!L.front ? arm(-1, L, l) : null}
    {!R.front ? arm(1, R, l) : null}
    <Chibi2 l={l} ex={ex} under={under} underC={underC} puff={puff} blink={blink} />
    {L.front ? arm(-1, L, l) : null}
    {R.front ? arm(1, R, l) : null}
  </g>
);
const lerpArm = (a: ArmSpec, b: ArmSpec, p: number): ArmSpec => ({ ...(p < 0.5 ? a : b), tx: a.tx + (b.tx - a.tx) * p, ty: a.ty + (b.ty - a.ty) * p, hr: (a.hr ?? 0) + ((b.hr ?? 0) - (a.hr ?? 0)) * p });

const FF: React.FC = () => (
  <g transform="scale(0.9)">
    <path d="M-26 -18 L0 0 L-26 18 Z M0 -18 L26 0 L0 18 Z" fill={K.red} stroke={INK} strokeWidth={3} strokeLinejoin="round" />
  </g>
);
const Check: React.FC<{ s: number; r?: number }> = ({ s, r = 34 }) => (
  <g transform={`scale(${s})`}>
    <circle r={r} fill={INK} transform="translate(0 5)" />
    <circle r={r} fill="#3CC98B" stroke={INK} strokeWidth={5} />
    <path d={`M${-r * 0.45} 0 L${-r * 0.1} ${r * 0.35} L${r * 0.5} ${-r * 0.35}`} fill="none" stroke="#fff" strokeWidth={r * 0.26} strokeLinecap="round" strokeLinejoin="round" />
  </g>
);
const Arrow: React.FC<{ d: string; p: number; c?: string }> = ({ d, p, c = INK }) => (
  <path d={d} fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" strokeDasharray="12 10" strokeDashoffset={0} opacity={p} />
);

// ================================================================== 1. HOOK: wajah segar tapi mata panda jelas sejak frame 0
export const Hook: React.FC<P> = ({ t }) => {
  const ring = 1 - ip(t, [0.25, 0.9], [0, 1]);
  const shake = t > EV.hilang && t < EV.hilang + 0.7 ? Math.sin((t - EV.hilang) * 28) * 5 * Math.exp(-(t - EV.hilang) * 4) : 0;
  const ph2 = ip(t, [EV.ada3 - 0.25, EV.ada3 + 0.15], [0, 1], E.io);
  const ph3 = ip(t, [EV.ketiga - 0.2, EV.ketiga + 0.15], [0, 1], E.io);
  const touch: ArmSpec = { tx: 178, ty: 80, pose: "point", hr: 0, front: true, up: true };
  const chin: ArmSpec = { tx: 40, ty: 172, pose: "fist", hr: 0, front: true, up: true };
  const R = ph2 < 1 ? lerpArm(touch, chin, ph2) : chin;
  const ex: Expr =
    t < EV.ada3 - 0.1
      ? { brow: "angry", eye: "half", mouth: "pout", anger: t > 0.25 }
      : t < EV.ketiga
        ? { brow: "n", eye: "open", lx: 10, ly: 12, mouth: "flat" }
        : { brow: "up", eye: "wide", lx: 12, ly: 14, mouth: "o" };
  const bob = Math.sin(t * 2.2) * 5;
  const rings = spr(t, EV.mata0 - 0.05, 9, 240);
  const pulse = 1 + Math.sin(t * 7) * 0.04;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 880) rotate(${t * 10})`}>
          <circle r={320} fill="none" stroke={PD.lav} strokeWidth={4} strokeDasharray="4 18" strokeLinecap="round" opacity={0.6} />
        </g>
        <circle cx={540} cy={880} r={270} fill="#fff" opacity={0.6} />
        <clipPath id="hkc">
          <rect x={0} y={0} width={1080} height={1126} />
        </clipPath>
        <g clipPath="url(#hkc)">
          <g transform={`translate(560 ${872 + bob}) rotate(${shake}) scale(1.02)`}>
            <Hero l={PJ} ex={ex} under={1} blink={t < EV.ada3 ? 1 : blinkAt(t)} R={R} />
            {/* cincin sorot di bawah mata */}
            {rings > 0.01
              ? [-1, 1].map((s) => (
                  <g key={s} transform={`translate(${s * 56} 70) scale(${rings * pulse * (1 - ph3 * 0.0)})`} opacity={1 - ph2 * 0.6}>
                    <ellipse rx={64} ry={40} fill="none" stroke={K.red} strokeWidth={7} strokeDasharray="14 9" transform={`rotate(${t * 40 * s})`} />
                  </g>
                ))
              : null}
          </g>
        </g>
        {/* weker 8 JAM dicentang */}
        <g transform={`translate(190 ${770 + Math.sin(t * 2) * 5}) scale(0.78)`}>
          <AlarmClock t={t} ring={ring} hour={8} />
        </g>
        <g transform={`translate(272 664)`}>
          <Check s={spr(t, -1, 9, 260) * (1 + spr(t, EV.delapan, 6, 320) * 0.0 + (t > EV.delapan && t < EV.delapan + 0.4 ? Math.sin((t - EV.delapan) * 8) * 0.15 : 0))} />
        </g>
        <Label x={190} y={912} text="8 JAM" bg={INK} s={spr(t, -1, 10, 220) * (1 + (t > EV.delapan && t < EV.delapan + 0.35 ? Math.sin(((t - EV.delapan) / 0.35) * Math.PI) * 0.18 : 0))} rot={-4} size={30} />
        {/* label MATA PANDA + NGGAK HILANG */}
        <g opacity={rings}>
          <path d="M770 726 Q700 760 640 920" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" strokeDasharray="10 8" strokeDashoffset={-t * 40} />
          <circle cx={640} cy={920} r={8} fill={K.red} stroke={INK} strokeWidth={3} />
        </g>
        <Label x={790} y={700} text="MATA PANDA" bg={PD.lav} s={rings} rot={4} size={28} />
        <Label x={800} y={800} text="NGGAK HILANG" bg={K.red} s={spr(t, EV.hilang - 0.03, 8, 280)} rot={-5} size={26} />
        <Burst t={t} t0={EV.hilang} x={800} y={800} c={K.red} />
        <LockStrip t={t} hot={ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1])} color={PD.lav} title="3 CARA" sub={["biar nggak salah rawat", "no. 3 paling sering di-skip"]} teaser={t > EV.skip - 0.12 ? <FF /> : undefined} />
        <CommentSticker t={t} t0={EV.ketiga + 0.25} x={500} y={1080} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={PD.lav} rot={-3} />
        {(() => {
          const p = spr(t, EV.ketiga + 0.45, 10, 200);
          if (p < 0.01) return null;
          return (
            <g opacity={Math.min(1, p * 2)}>
              <path d={`M770 1070 Q${820 + Math.sin(t * 5) * 4} 1090 818 ${1120 + (1 - p) * -30}`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
              <path d="M804 1104 L818 1124 L834 1106" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
            </g>
          );
        })()}
        <Burst t={t} t0={EV.skip} x={820} y={1190} c={K.red} n={10} r={110} />
      </Stage2>
      <Title2 t={t} t0={-1} kicker="UDAH TIDUR 8 JAM" lines={[["Mata panda"], [{ i: "kok nggak hilang?" }]]} color={PD.lav} hl={PD.lav2} size={0.92} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. KEBIASAAN: nambah jam tidur lalu nunggu (bantal, Zzz, jam ngebut, jendela malam->pagi)
export const Tidur: React.FC<P> = ({ t }) => {
  const s0 = ST.tidur;
  const wake = EV.ketik - 0.3;
  const land = s0 + 0.28;
  const la = Math.max(0, t - land);
  const sq = t > land ? Math.sin(la * 20) * Math.exp(-la * 6) : 0;
  const drop = ip(t, [s0 - 0.1, land], [-260, 0], E.in);
  const spin = ip(t, [EV.jam1 - 0.1, wake], [0, 1], E.io);
  const day = ip(t, [EV.jam1, wake], [0, 1], E.io);
  const hrs = 8 + Math.min(3, Math.floor(spin * 3.999));
  const out = ip(t, [wake - 0.05, wake + 0.35], [0, 1], E.in);
  const up = spr(t, wake + 0.15, 9, 200);
  const breathe = Math.sin(t * 2.4) * 3;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${out * 700})`} opacity={1 - out}>
          <g transform={`translate(215 700) rotate(-3)`}>
            <Window t={t} day={day} w={210} h={190} />
          </g>
          <g transform={`translate(845 690) scale(0.82) rotate(${Math.sin(t * 2) * 2})`}>
            <WallClock t={t} spin={spin} />
          </g>
          <Label x={845} y={812} text={`${hrs} JAM`} bg={hrs > 8 ? PD.pink : INK} s={spr(t, s0 + 0.2, 10, 220) * (1 + (spin > 0 && spin < 1 ? Math.abs(Math.sin(spin * Math.PI * 4)) * 0.12 : 0))} size={28} />
          <Label x={700} y={612} text="+ TAMBAH JAM" bg={PD.lav} s={spr(t, EV.nambah - 0.05, 9, 260) * (1 - ip(t, [EV.nunggu, EV.nunggu + 0.3], [0, 1]))} rot={-4} size={24} />
          {/* kasur */}
          <rect x={92} y={958} width={846} height={190} rx={40} fill={INK} transform="translate(0 10)" />
          <rect x={92} y={958} width={846} height={190} rx={40} fill="#F3EDFF" stroke={INK} strokeWidth={6} />
          <rect x={92} y={1086} width={846} height={62} rx={30} fill="#D9CCFF" stroke={INK} strokeWidth={5} />
          <g transform={`translate(300 ${930 + drop * 0}) `}>
            <Pillow sq={sq * 0.9} c="#FFFFFF" />
          </g>
          {/* cewek tidur miring: kepala di bantal */}
          <g transform={`translate(308 ${872 + drop + sq * 10 + breathe * 0.4}) rotate(-80) scale(0.66)`}>
            <Hero l={PJ} ex={{ eye: "sleep", brow: "n", mouth: "o", blush: 1.1 }} under={1}  />
          </g>
          <g transform="translate(390 975)">
            <Blanket w={548} c="#B7A6F2" t={t} />
          </g>
          <Zzz t={t} t0={s0 + 0.4} x={480} y={770} n={3} />
          {/* gelembung "nunggu..." */}
          {(() => {
            const p = spr(t, EV.nunggu - 0.05, 10, 220);
            if (p < 0.01) return null;
            return (
              <g transform={`translate(560 720) scale(${p})`}>
                <circle cx={-90} cy={60} r={12} fill="#fff" stroke={INK} strokeWidth={4} />
                <circle cx={-60} cy={34} r={18} fill="#fff" stroke={INK} strokeWidth={4} />
                <rect x={-40} y={-40} width={150} height={74} rx={37} fill="#fff" stroke={INK} strokeWidth={5} />
                {[0, 1, 2].map((i) => (
                  <circle key={i} cx={-4 + i * 38} cy={-3 - Math.max(0, Math.sin(t * 8 - i)) * 8} r={10} fill={PD.lav} />
                ))}
              </g>
            );
          })()}
        </g>
        {/* bangun: masih panda -> malu ngaku */}
        {up > 0.01 ? (
          <g>
            <circle cx={540} cy={930} r={260 * up} fill="#fff" opacity={0.6} />
            <clipPath id="tdc">
              <rect x={0} y={0} width={1080} height={1150} />
            </clipPath>
            <g clipPath="url(#tdc)">
              <g transform={`translate(540 ${940 + (1 - up) * 300}) scale(${0.9 * (0.85 + 0.15 * up)})`}>
                <Hero
                  l={PJ}
                  ex={{ brow: "sad", eye: "open", lx: -12, ly: 6, mouth: "wavy", blush: 1.9, shy: true, sweat: true }}
                  under={1}
                  blink={blinkAt(t, 1)}
                  R={{ tx: 26, ty: 164, pose: "cover", hr: 0, front: true, up: true }}
                />
              </g>
            </g>
            <Label x={820} y={700} text="MASIH PANDA" bg={PD.lav} s={spr(t, wake + 0.3, 9, 260)} rot={5} size={26} />
          </g>
        ) : null}
        <CommentSticker t={t} t0={EV.ketik - 0.05} x={540} y={1192} text="Kamu pernah juga?" word="PERNAH" color={PD.lav} rot={2} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="TERUS..." lines={[["Nambah"], [{ i: "jam tidur?" }]]} color={PD.lav} hl={PD.lav2} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bukan cuma soal tidur!" bg={["#EEE8FF", "#A796F5"]} ray={["#C8BCFF", "#DDD5FF"]} dot={PD.lav} />
  </AbsoluteFill>
);

// ================================================================== 4. FAKTA: kurang tidur bikin parah (menguap + meteran), tapi bukan satu-satunya (puzzle)
export const Bukan: React.FC<P> = ({ t }) => {
  const s0 = ST.bukan;
  const v = ip(t, [EV.makin0 - 0.15, EV.parah + 0.25], [0.2, 0.93], E.back);
  const sw = ip(t, [EV.tapi - 0.1, EV.tapi + 0.25], [0, 1], E.io);
  const shrug = sw > 0.5;
  const gIn = spr(t, s0 + 0.15, 11, 180) * (1 - sw);
  const yawnR: ArmSpec = { tx: 90, ty: 236, pose: "grip", hr: 0, front: true, up: true };
  const shrugL: ArmSpec = { tx: -240, ty: 170, pose: "open", hr: -90, front: true };
  const shrugR: ArmSpec = { tx: 240, ty: 170, pose: "open", hr: -90, front: true };
  const lift = shrug ? Math.sin(Math.min(1, (t - EV.tapi) / 0.35) * Math.PI) * -14 : 0;
  const ex: Expr = shrug ? { brow: "up", eye: "open", lx: 10, mouth: "flat" } : t > EV.kurang + 0.05 && t < EV.parah ? { brow: "sad", eye: "closed", mouth: "yawn", tear: true } : { brow: "sad", eye: "half", mouth: "frown" };
  const R = shrug ? shrugR : yawnR;
  const pieces: [number, number, string, string][] = [
    [EV.bukan - 0.05, 700, PD.lav, "1"],
    [EV.satusatu - 0.05, 840, PD.peach, "?"],
    [EV.satusatu + 0.2, 980, PD.mint, "?"],
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={300} cy={930} r={230} fill="#fff" opacity={0.55} />
        <clipPath id="bkc">
          <rect x={0} y={0} width={1080} height={1232} />
        </clipPath>
        <g clipPath="url(#bkc)">
          <g transform={`translate(300 ${940 + lift + Math.sin(t * 2.2) * 4}) scale(0.78)`}>
            <Hero
              l={PJ}
              ex={ex}
              under={0.55 + 0.45 * v}
              blink={shrug ? blinkAt(t, 2) : 1}
              R={{ ...R, children: !shrug ? <g transform={`rotate(${-(handRot(1, yawnR))}) translate(-30 -6) scale(0.75)`}><Mug t={t} /></g> : undefined }}
              L={shrug ? shrugL : REST_L}
            />
          </g>
        </g>
        {/* meteran: makin parah */}
        <g transform={`translate(740 ${860}) scale(${gIn * 0.95})`} opacity={Math.min(1, gIn * 2)}>
          <Gauge v={v} t={t} label="MATA PANDA" />
        </g>
        <Label x={740} y={1010} text="MAKIN PARAH" bg={K.red} s={spr(t, EV.parah - 0.05, 8, 280) * (1 - sw)} rot={-4} size={30} />
        <Burst t={t} t0={EV.parah} x={740} y={860} c={K.red} r={140} />
        {/* puzzle: kurang tidur cuma 1 keping */}
        {pieces.map(([t0, y, c, txt], i) => {
          const p = spr(t, t0, 11, 230);
          if (p < 0.01) return null;
          const fromX = 760 + 340 * (1 - p);
          const set = t > t0 + 0.2 ? Math.max(0, Math.sin((t - t0 - 0.2) * 18)) * Math.exp(-(t - t0 - 0.2) * 7) : 0;
          return (
            <g key={i} transform={`translate(${fromX} ${y}) rotate(${(1 - p) * 40}) scale(${1 + set * 0.1})`}>
              <Puzzle c={c} locked={i > 0 && t < EV.penyebab}>
                {i === 0 ? (
                  <g>
                    <path transform="translate(0 -22)" d="M6 -22 A24 24 0 1 0 24 12 A18 18 0 1 1 6 -22 Z" fill="#FFF3C4" stroke={INK} strokeWidth={3.5} />
                    <text y={30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill="#fff" stroke={INK} strokeWidth={1}>
                      KURANG
                    </text>
                    <text y={52} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill="#fff" stroke={INK} strokeWidth={1}>
                      TIDUR
                    </text>
                  </g>
                ) : (
                  <text y={26} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={78} fill={t < EV.penyebab ? c : "#fff"} stroke={INK} strokeWidth={t < EV.penyebab ? 0 : 2}>
                    ?
                  </text>
                )}
              </Puzzle>
            </g>
          );
        })}
        {pieces.map(([t0], i) => (
          <Burst key={i} t={t} t0={t0 + 0.2} x={760} y={pieces[i][1]} n={8} c={pieces[i][2]} r={110} />
        ))}
        <Label x={560} y={1150} text="BUKAN SATU-SATUNYA" bg={INK} s={spr(t, EV.satusatu + 0.1, 10, 220)} rot={-3} size={28} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="FAKTANYA" lines={[["Kurang tidur"], [{ i: "bikin makin parah" }]]} color={PD.lav} hl={PD.lav2} size={0.9} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: ngaca -> 3 jenis mata panda (tab terkunci + kartu zoom)
const TYPES: { c: string; under: string; t0: () => number; tab: string; title: string; sub: string[] }[] = [
  { c: "#F4D3BE", under: PD.brown, t0: () => EV.c1, tab: "COKELAT", title: "PIGMEN", sub: ["kecokelatan"] },
  { c: "#DCDDFF", under: PD.blue, t0: () => EV.c2, tab: "KEBIRUAN", title: "KEBIRUAN", sub: ["kulit bawah mata tipis,", "pembuluh darah", "kelihatan"] },
  { c: "#FFEBC2", under: "#5E5470", t0: () => EV.c3, tab: "BAYANGAN", title: "BAYANGAN", sub: ["cekungan bawah mata", "kena cahaya dari atas"] },
];
const VEINS = [
  [[-150, 40], [-80, 20], [-20, 60], [60, 36]],
  [[-110, 90], [-40, 70], [30, 100], [130, 70]],
  [[-60, 30], [-20, 50], [20, 30], [80, 60]],
];
const bez = (p: number[][], u: number) => {
  const [a, b, c, d] = p;
  const k = 1 - u;
  return [0, 1].map((i) => k * k * k * a[i] + 3 * k * k * u * b[i] + 3 * k * u * u * c[i] + u * u * u * d[i]);
};
const TypeArt: React.FC<{ i: number; t: number }> = ({ i, t }) => {
  const ty = TYPES[i];
  if (i === 0) {
    const g = ip(t, [EV.pigmen - 0.1, EV.coklat + 0.4], [0, 1], E.out);
    return (
      <g>
        <EyeZoom under={0.35 + g * 0.65} c={ty.under} t={t} id="t0" />
        {Array.from({ length: 22 }, (_, k) => {
          const p = spr(t, EV.pigmen - 0.1 + k * 0.035, 10, 260);
          const a = rnd(`pg${k}`) * Math.PI;
          const r = 0.4 + rnd(`pr${k}`) * 0.6;
          const x = Math.cos(a) * 130 * r;
          const y = 50 + Math.sin(a) * 52 * r;
          return <circle key={k} cx={x} cy={y} r={(5 + rnd(`pz${k}`) * 8) * p} fill="#6B3A26" opacity={0.75} stroke="#4A2616" strokeWidth={1.5} />;
        })}
      </g>
    );
  }
  if (i === 1) {
    const thin = ip(t, [EV.tipis - 0.2, EV.tipis + 0.4], [0, 1], E.io);
    const vis = ip(t, [EV.pembuluh - 0.2, EV.pembuluh + 0.4], [0.25, 1], E.io) * (0.4 + 0.6 * thin);
    const beat = t > EV.pembuluh ? 1 + 0.06 * Math.max(0, Math.sin((t - EV.pembuluh) * 7)) : 1;
    return (
      <g>
        <EyeZoom under={0.3 + 0.6 * thin} c={ty.under} t={t} id="t1" blinkOff={1.3} />
        <clipPath id="vclip">
          <ellipse cy={56} rx={160} ry={70} />
        </clipPath>
        <g clipPath="url(#vclip)" opacity={vis}>
          <g transform={`translate(0 56) scale(${beat}) translate(0 -56)`}>
            {VEINS.map((v, k) => (
              <g key={k}>
                <path d={`M${v[0][0]} ${v[0][1]} C${v[1][0]} ${v[1][1]} ${v[2][0]} ${v[2][1]} ${v[3][0]} ${v[3][1]}`} fill="none" stroke="#3E3AA8" strokeWidth={k === 2 ? 6 : 10} strokeLinecap="round" opacity={0.75} />
                <path d={`M${v[0][0]} ${v[0][1]} C${v[1][0]} ${v[1][1]} ${v[2][0]} ${v[2][1]} ${v[3][0]} ${v[3][1]}`} fill="none" stroke="#9C98FF" strokeWidth={3} strokeLinecap="round" opacity={0.7} />
                {[0, 1, 2].map((j) => {
                  const [x, y] = bez(v, (t * 0.5 + j / 3 + k * 0.2) % 1);
                  return <circle key={j} cx={x} cy={y} r={4} fill="#FF6F9F" />;
                })}
              </g>
            ))}
          </g>
        </g>
      </g>
    );
  }
  const lamp = ip(t, [EV.bayangan - 0.15, EV.bayangan + 0.2], [0, 1]);
  const sh = ip(t, [EV.bayangan, EV.cekungan + 0.4], [0, 1], E.io);
  return (
    <g>
      <EyeZoom under={0.15 + sh * 0.7} c={ty.under} t={t} id="t2" blinkOff={2.1} />
      {/* lampu dari atas + sinar */}
      <g opacity={lamp}>
        <path d="M-150 -200 L-40 -200 L80 20 L-260 20 Z" fill="#FFF3B0" opacity={0.35} />
        <path d="M-150 -200 L-40 -200 L40 -60 L-200 -60 Z" fill="#FFF8D6" opacity={0.45} />
      </g>
      <g transform="translate(-95 -168)">
        <path d="M-50 0 Q-50 -40 0 -40 Q50 -40 50 0 Z" fill="#FFD36E" stroke={INK} strokeWidth={5} />
        <ellipse cy={2} rx={26} ry={10} fill={lamp > 0.5 ? "#FFFDE8" : "#ccc"} stroke={INK} strokeWidth={4} />
        <path d="M0 -40 L0 -80" stroke={INK} strokeWidth={5} />
      </g>
      {/* bayangan di cekungan */}
      <path d="M-130 34 Q0 120 130 34 Q0 86 -130 34 Z" fill="#3A3150" opacity={0.45 * sh} />
    </g>
  );
};
/** diagram mini samping: permukaan kulit + cekungan + sinar */
const SideDiagram: React.FC<{ t: number }> = ({ t }) => {
  const sh = ip(t, [EV.bayangan, EV.cekungan + 0.4], [0, 1], E.io);
  return (
    <g>
      <path d="M0 40 Q40 40 70 46 Q110 92 150 46 Q190 30 260 40 L260 90 L0 90 Z" fill="#F8D3BD" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      <path d="M76 52 Q110 88 144 50 Q112 70 76 52 Z" fill="#3A3150" opacity={0.55 * sh} />
      {[0, 1, 2].map((k) => {
        const p = ip(t, [EV.bayangan + k * 0.08, EV.bayangan + 0.4 + k * 0.08], [0, 1]);
        return <path key={k} d={`M${40 + k * 50} -30 L${60 + k * 50} ${-30 + 60 * p}`} stroke="#FFB020" strokeWidth={5} strokeLinecap="round" />;
      })}
      <text x={130} y={118} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={18} fill={K.ink2}>
        tampak samping
      </text>
    </g>
  );
};
export const Jenis: React.FC<P> = ({ t }) => {
  const s0 = ST.jenis;
  const go = ip(t, [EV.c1 - 0.45, EV.c1 - 0.05], [0, 1], E.in);
  const idx = t < EV.c2 - 0.12 ? 0 : t < EV.c3 - 0.12 ? 1 : 2;
  const tsw = [EV.c1, EV.c2, EV.c3][idx];
  const fl = idx === 0 ? 1 : ip(t, [tsw - 0.12, tsw + 0.2], [0, 1], E.io);
  const sx = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
  const shownIdx = fl < 0.5 ? idx - 1 : idx;
  const cardIn = spr(t, EV.c1 - 0.15, 11, 170);
  const mR: ArmSpec = { tx: 250, ty: 70, pose: "grip", hr: 0, front: true, up: true };
  const tot = handRot(1, mR);
  const ty = TYPES[Math.max(0, shownIdx)];
  return (
    <AbsoluteFill>
      <Stage2>
        {/* fase ngaca */}
        {go < 1 ? (
          <g transform={`translate(${-go * 900} 0)`} opacity={1 - go}>
            <circle cx={400} cy={930} r={250} fill="#fff" opacity={0.6} />
            <clipPath id="jnc">
              <rect x={0} y={0} width={1080} height={1232} />
            </clipPath>
            <g clipPath="url(#jnc)">
              <g transform={`translate(360 ${960 + Math.sin(t * 2.2) * 4}) scale(0.86)`}>
                <Hero
                  l={R1}
                  ex={{ brow: "up", eye: "open", lx: 14, ly: -2, mouth: "pout" }}
                  under={1}
                  blink={blinkAt(t, 3)}
                  L={{ tx: -40, ty: 172, pose: "fist", hr: 0, front: true, up: true }}
                  R={{ ...mR, children: <g transform={`rotate(${-tot})`}><g transform="translate(0 -118) scale(0.62)"><HandMirror t={t}><g transform="scale(0.42) translate(0 10)"><EyeZoom under={1} c={UNDER} t={t} id="mr" /></g></HandMirror></g></g> }}
                />
              </g>
            </g>
            {[0, 1, 2].map((k) => {
              const p = spr(t, EV.beberapa - 0.05 + k * 0.12, 9, 260);
              const a = -2.4 + k * 0.7;
              return (
                <g key={k} transform={`translate(${360 + Math.cos(a) * 240} ${800 + Math.sin(a) * 150 + Math.sin(t * 4 + k) * 6})`}>
                  <Q s={p} c={[PD.brown, PD.blue, "#5E5470"][k]} />
                </g>
              );
            })}
          </g>
        ) : null}
        {/* tab terkunci 1-2-3 */}
        {TYPES.map((tp, i) => {
          const x = 220 + i * 290;
          const p = spr(t, EV.c1 - 0.3 + i * 0.08, 11, 200);
          if (p < 0.01) return null;
          const f = ip(t, [tp.t0() - 0.12, tp.t0() + 0.18], [0, 1], E.io);
          const open = f >= 0.5;
          const syy = f < 0.5 ? 1 - f * 2 : (f - 0.5) * 2;
          const act = i === idx && open;
          return (
            <g key={i} transform={`translate(${x} 660) scale(${p * (act ? 1.06 : 0.96)} ${p * Math.max(0.04, syy) * (act ? 1.06 : 0.96)})`}>
              <rect x={-128} y={-44} width={256} height={88} rx={28} fill={INK} transform="translate(0 6)" />
              <rect x={-128} y={-44} width={256} height={88} rx={28} fill={open ? tp.under : "#fff"} stroke={act ? INK : open ? INK : PD.lav} strokeWidth={act ? 7 : 4} strokeDasharray={open ? undefined : "10 7"} />
              <circle cx={-86} cy={0} r={26} fill={open ? "#fff" : PD.lav2} stroke={INK} strokeWidth={4} />
              <text x={-86} y={11} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={INK}>
                {i + 1}
              </text>
              {open ? (
                <text x={22} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={tp.tab.length > 7 ? 26 : 28} fill="#fff">
                  {tp.tab}
                </text>
              ) : (
                <text x={22} y={18} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={54} fill={PD.lav}>
                  ?
                </text>
              )}
            </g>
          );
        })}
        {TYPES.map((tp, i) => (
          <Burst key={i} t={t} t0={tp.t0() + 0.12} x={220 + i * 290} y={660} n={8} c={tp.under} r={110} />
        ))}
        {/* kartu zoom besar */}
        {cardIn > 0.01 && shownIdx >= 0 ? (
          <g transform={`translate(510 975) scale(${cardIn * Math.max(0.03, sx)} ${cardIn}) translate(-510 -975)`}>
            <Card x={90} y={730} w={840} h={490} r={40} fill="#fff" />
            <rect x={90} y={730} width={840} height={490} rx={40} fill="none" stroke={INK} strokeWidth={5} />
            <rect x={110} y={750} width={800} height={450} rx={30} fill={ty.c} opacity={0.45} />
            <g transform="translate(300 950)">
              <Magnifier r={170} id={`jz${shownIdx}`}>
                <g transform="scale(0.78)">
                  <TypeArt i={shownIdx} t={t} />
                </g>
              </Magnifier>
            </g>
            <g transform="translate(540 0)">
              <circle cx={30} cy={810} r={32} fill={ty.under} stroke={INK} strokeWidth={5} />
              <text x={30} y={822} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
                {shownIdx + 1}
              </text>
              <text x={0} y={900} fontFamily={SANS} fontWeight={900} fontSize={ty.title.length > 7 ? 50 : 58} fill={ty.under} stroke={INK} strokeWidth={1.5}>
                {ty.title}
              </text>
              {ty.sub.map((ln, k) => (
                <text key={k} x={0} y={946 + k * 36} fontFamily={SANS} fontWeight={k === 0 && shownIdx === 0 ? 800 : 700} fontSize={shownIdx === 0 ? 34 : 27} fill={INK}>
                  {ln}
                </text>
              ))}
              {shownIdx === 0 ? (
                <g transform="translate(0 1010)">
                  {[0, 1, 2, 3, 4].map((k) => (
                    <circle key={k} cx={20 + k * 56} cy={30} r={22} fill={mix("#F4D3BE", "#6B3A26", k / 4)} stroke={INK} strokeWidth={3} />
                  ))}
                </g>
              ) : null}
              {shownIdx === 1 ? (
                <g transform="translate(0 1080)">
                  {(() => {
                    const thin = ip(t, [EV.tipis - 0.2, EV.tipis + 0.4], [0, 1], E.io);
                    const hh = 40 - thin * 26;
                    return (
                      <g>
                        <rect x={0} y={0} width={300} height={hh} rx={8} fill="#F8D3BD" stroke={INK} strokeWidth={3} />
                        <text x={310} y={hh / 2 + 7} fontFamily={SANS} fontWeight={800} fontSize={18} fill={INK}>
                          kulit
                        </text>
                        <rect x={0} y={hh + 6} width={300} height={22} rx={11} fill="#5A55C9" stroke={INK} strokeWidth={3} opacity={0.4 + thin * 0.6} />
                        <text x={310} y={hh + 24} fontFamily={SANS} fontWeight={800} fontSize={18} fill={INK}>
                          darah
                        </text>
                      </g>
                    );
                  })()}
                </g>
              ) : null}
              {shownIdx === 2 ? (
                <g transform="translate(10 1040)">
                  <SideDiagram t={t} />
                </g>
              ) : null}
            </g>
            <Note x={905} y={1205} />
          </g>
        ) : null}
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="TERNYATA..." lines={[["Mata panda"], [{ i: "ada beberapa jenis" }]]} color={PD.lav} hl={PD.lav2} size={0.88} />
    </AbsoluteFill>
  );
};

// ================================================================== 6. CARA: 3 langkah terkunci -> flip, aksi di cermin rias
const STEPS = [
  { t0: () => EV.open1, a: "JANGAN", b: "KUCEK", c: "#FF7A8A" },
  { t0: () => EV.open2, a: "KOMPRES", b: "DINGIN", c: "#56B6F0" },
  { t0: () => EV.open3, a: "SUN-", b: "SCREEN", c: "#FFB020" },
];
const StepIcon: React.FC<{ i: number; t: number }> = ({ i, t }) => {
  if (i === 0)
    return (
      <g>
        <circle r={30} fill="#FFE3E8" stroke={INK} strokeWidth={4} />
        <path d="M-12 -12 L12 12 M12 -12 L-12 12" stroke={K.red} strokeWidth={8} strokeLinecap="round" />
      </g>
    );
  if (i === 1)
    return (
      <g transform={`rotate(${Math.sin(t * 3) * 8})`}>
        <rect x={-26} y={-26} width={52} height={52} rx={12} fill="#BFE6FF" stroke={INK} strokeWidth={4} />
        <path d="M-14 -14 L-4 -18" stroke="#fff" strokeWidth={5} strokeLinecap="round" />
        <path d="M0 -14 L0 14 M-12 -7 L12 7 M-12 7 L12 -7" stroke="#fff" strokeWidth={4} strokeLinecap="round" />
      </g>
    );
  return (
    <g>
      <circle r={22} fill={K.yellow} stroke={INK} strokeWidth={4} />
      <g transform={`rotate(${t * 40})`}>
        {Array.from({ length: 8 }, (_, k) => (
          <rect key={k} x={-3} y={-36} width={6} height={10} rx={3} fill="#FF8A3D" transform={`rotate(${k * 45})`} />
        ))}
      </g>
    </g>
  );
};
export const Cara: React.FC<P> = ({ t }) => {
  const s0 = ST.cara;
  const step = t < EV.open2 - 0.1 ? 0 : t < EV.open3 - 0.1 ? 1 : 2;
  const CX = 510, CY = 1036, S = 0.9;
  // ---- langkah 1: mau ngucek -> disilang
  const rub0 = EV.jangan - 0.15;
  const stop = EV.kucek + 0.32;
  const rubbing = t > rub0 && t < stop;
  const raise = ip(t, [EV.satu + 0.2, rub0], [0, 1], E.io);
  const back = ip(t, [stop, stop + 0.3], [0, 1], E.io);
  const rubR: ArmSpec = { tx: 84 + (rubbing ? Math.sin(t * 34) * 12 : 0), ty: 76 + (rubbing ? Math.cos(t * 34) * 7 : 0), pose: "fist", hr: 0, front: true, up: true };
  const downR: ArmSpec = { tx: 170, ty: 420, pose: "fist", hr: 0, front: true, up: true };
  const midR: ArmSpec = { tx: 250, ty: 170, pose: "open", hr: -90, front: true };
  let R1arm: ArmSpec = raise < 1 ? lerpArm(downR, rubR, raise) : rubR;
  if (t > stop) R1arm = lerpArm(rubR, midR, back);
  const shake = t > stop && t < stop + 0.8 ? Math.sin((t - stop) * 26) * 6 * Math.exp(-(t - stop) * 3.5) : 0;
  // ---- langkah 2: kompres dingin
  const pk = ip(t, [EV.open2 + 0.1, EV.kompres + 0.05], [0, 1], E.io);
  const packAt: ArmSpec = { tx: 96, ty: 96, pose: "grip", hr: 0, front: true, up: true };
  const packLow: ArmSpec = { tx: 190, ty: 330, pose: "grip", hr: 0, front: true, up: true };
  const R2arm = lerpArm(packLow, packAt, pk);
  const puff = 1 - ip(t, [EV.bengkak, EV.bengkak + 0.7], [0, 1], E.io);
  const blue = 1 - 0.65 * ip(t, [EV.biru2 - 0.1, EV.biru2 + 0.6], [0, 1], E.io);
  // ---- langkah 3: sunscreen
  const tubeL: ArmSpec = { tx: -160, ty: 150, pose: "grip", hr: 0, front: true, up: true };
  const dollop = spr(t, EV.pakai + 0.15, 9, 240);
  const sq = t > EV.pakai - 0.05 && t < EV.pakai + 0.5 ? Math.sin(((t - EV.pakai + 0.05) / 0.55) * Math.PI) : 0;
  const toTube = ip(t, [EV.open3 + 0.3, EV.pakai - 0.05], [0, 1], E.io);
  const toEye = ip(t, [EV.bawah - 0.4, EV.bawah - 0.05], [0, 1], E.io);
  const dab = t > EV.bawah - 0.1 && t < EV.area ? Math.max(0, Math.sin((t - EV.bawah + 0.1) * 24)) : 0;
  const fingerTube: ArmSpec = { tx: -50, ty: 150, pose: "point", hr: 0, front: true, up: true };
  const fingerEye: ArmSpec = { tx: 124 - dab * 8, ty: 86 + dab * 6, pose: "point", hr: 0, front: true, up: true };
  const R3arm = toEye > 0 ? lerpArm(fingerTube, fingerEye, toEye) : lerpArm(downR, fingerTube, toTube);
  const dots = Array.from({ length: 4 }, (_, k) => spr(t, EV.bawah - 0.05 + k * 0.13, 10, 260));
  const blend = ip(t, [EV.area - 0.2, EV.area + 0.4], [0, 1]);
  const spot = ip(t, [EV.area - 0.1, EV.area + 0.25], [0, 1]) * (1 - ip(t, [ST.punch - 0.25, ST.punch], [0, 1]));
  // ---- pilih pose
  let R: ArmSpec = R1arm, L: ArmSpec = REST_L, ex: Expr = { eye: "open", mouth: "smile" }, under = 1, puffV = 0;
  if (step === 0) {
    ex = rubbing ? { brow: "sad", eye: "closed", mouth: "wavy" } : t > stop ? { brow: "up", eye: "wide", mouth: "o", sweat: true } : { brow: "n", eye: "open", lx: 6, mouth: "smile" };
    under = 1;
    puffV = 0;
  } else if (step === 1) {
    R = { ...R2arm, over: <g transform={`rotate(${-handRot(1, R2arm)})`}><g transform={`translate(-14 -44) rotate(-15) scale(0.72)`}><IcePack t={t} sq={pk > 0.95 ? Math.max(0, Math.sin((t - EV.kompres) * 10)) * 0.4 * Math.exp(-(t - EV.kompres) * 3) : 0} /></g></g> };
    ex = pk > 0.8 ? { brow: "n", eye: "closed", mouth: "smile", blush: 1.3 } : { brow: "n", eye: "open", lx: 8, mouth: "smile" };
    under = blue;
    puffV = puff;
  } else {
    L = { ...tubeL, children: <g transform={`rotate(${-handRot(-1, tubeL)}) scale(-1 1)`}><g transform={`translate(-10 -70) scale(0.6)`}><SunTube t={t} sq={sq} /></g></g> };
    R = { ...R3arm, over: dollop > 0.01 && blend < 0.5 ? <circle cx={14} cy={108} r={11 * dollop * (1 - toEye * 0.6)} fill="#FFFDF6" stroke={INK} strokeWidth={3} /> : undefined };
    ex = toEye > 0.5 ? { brow: "n", eye: "open", lx: 10, ly: 4, mouth: "smile" } : { brow: "n", eye: "open", lx: -12, ly: 14, mouth: "cat" };
    under = 1 - blend * 0.25;
  }
  const bob = Math.sin(t * 2.2) * 4;
  return (
    <AbsoluteFill>
      <Stage2>
        {/* kartu langkah terkunci */}
        {STEPS.map((sp, i) => {
          const x = 220 + i * 290;
          const p = spr(t, s0 + 0.05 + i * 0.08, 12, 170);
          if (p < 0.01) return null;
          const f = ip(t, [sp.t0() - 0.12, sp.t0() + 0.18], [0, 1], E.io);
          const open = f >= 0.5;
          const syy = f < 0.5 ? 1 - f * 2 : (f - 0.5) * 2;
          const act = i === step && open;
          const done = open && i < step;
          return (
            <g key={i} transform={`translate(${x} 680) scale(${p * (act ? 1.07 : 0.95)} ${p * Math.max(0.04, syy) * (act ? 1.07 : 0.95)})`}>
              <rect x={-130} y={-66} width={260} height={132} rx={30} fill={INK} transform="translate(0 7)" />
              <rect x={-130} y={-66} width={260} height={132} rx={30} fill={open ? "#fff" : "#F8F5FF"} stroke={open ? INK : PD.lav} strokeWidth={act ? 8 : 4} strokeDasharray={open ? undefined : "10 7"} />
              {open ? (
                <g>
                  <rect x={-118} y={-54} width={92} height={108} rx={22} fill={sp.c} opacity={0.3} />
                  <g transform="translate(-72 4)">
                    <StepIcon i={i} t={t} />
                  </g>
                  <text x={-14} y={-6} fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
                    {sp.a}
                  </text>
                  <text x={-14} y={28} fontFamily={SANS} fontWeight={900} fontSize={24} fill={sp.c} stroke={INK} strokeWidth={1}>
                    {sp.b}
                  </text>
                </g>
              ) : (
                <g>
                  <rect x={-10} y={-20} width={110} height={16} rx={8} fill={PD.lav} opacity={0.25} />
                  <rect x={-10} y={8} width={76} height={12} rx={6} fill={PD.lav} opacity={0.18} />
                  <text x={-74} y={20} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={64} fill={PD.lav}>
                    ?
                  </text>
                </g>
              )}
              <g transform="translate(-122 -60)">
                <circle r={26} fill={open ? sp.c : "#fff"} stroke={INK} strokeWidth={4} />
                <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={open ? "#fff" : PD.lav} stroke={open ? INK : "none"} strokeWidth={1}>
                  {i + 1}
                </text>
              </g>
              {done ? (
                <g transform="translate(118 -58)">
                  <Check s={0.62} />
                </g>
              ) : null}
            </g>
          );
        })}
        {STEPS.map((sp, i) => (
          <Burst key={i} t={t} t0={sp.t0() + 0.15} x={220 + i * 290} y={680} n={i === 2 ? 12 : 8} c={i === 2 ? K.yellow : sp.c} r={i === 2 ? 140 : 100} />
        ))}
        {/* cermin rias */}
        <rect x={90} y={782} width={840} height={448} rx={44} fill={INK} transform="translate(0 8)" />
        <rect x={90} y={782} width={840} height={448} rx={44} fill="#FFF7E6" stroke={INK} strokeWidth={6} />
        <clipPath id="crc">
          <rect x={112} y={804} width={796} height={404} rx={30} />
        </clipPath>
        <rect x={112} y={804} width={796} height={404} rx={30} fill={step === 1 ? "#E4F4FF" : step === 2 ? "#FFF3D6" : "#FFE9EE"} />
        <g clipPath="url(#crc)">
          <circle cx={CX} cy={CY - 40} r={230} fill="#fff" opacity={0.6} />
          <rect x={-200 + ((t * 0.35) % 1.5) * 1100} y={760} width={60} height={520} fill="#fff" opacity={0.4} transform="skewX(-20)" />
          <g transform={`translate(${CX} ${CY + bob}) rotate(${shake}) scale(${S})`}>
            <Hero l={R2} ex={ex} under={under} underC="#6A5A9C" puff={puffV} blink={step === 0 && rubbing ? 1 : blinkAt(t, 4)} R={R} L={L} />
            {/* langkah 1: partikel gesekan */}
            {rubbing
              ? Array.from({ length: 8 }, (_, k) => {
                  const f = ((t - rub0) * 2.2 + k / 8) % 1;
                  const a = rnd(`fr${k}`) * Math.PI * 2;
                  return (
                    <g key={k} transform={`translate(${70 + Math.cos(a) * (30 + f * 110)} ${70 + Math.sin(a) * (20 + f * 80)}) rotate(${a * 57}) scale(${1 - f})`}>
                      <Spark s={0.8} c={k % 2 ? "#FF7A8A" : K.yellow} />
                    </g>
                  );
                })
              : null}
            {/* langkah 2: uap dingin */}
            {step === 1 ? (
              <g transform="translate(70 20)">
                <ColdMist t={t} on={pk} />
              </g>
            ) : null}
            {/* langkah 3: titik sunscreen di bawah mata lalu diratakan */}
            {step === 2
              ? [-1, 1].map((sd) => (
                  <g key={sd}>
                    {sd === 1
                      ? dots.map((p, k) => <circle key={k} cx={30 + k * 18} cy={82 + Math.sin(k) * 4} r={7 * p * (1 - blend)} fill="#FFFDF6" stroke={INK} strokeWidth={2} />)
                      : null}
                    <path d={`M${sd * 56 - 40} 66 Q${sd * 56} 104 ${sd * 56 + 40} 66`} fill="none" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={blend * 0.55} />
                  </g>
                ))
              : null}
          </g>
          {/* sorotan area bawah mata */}
          {spot > 0.01 ? (
            <g opacity={spot}>
              <path
                fillRule="evenodd"
                d={`M0 760 L1080 760 L1080 1260 L0 1260 Z M${CX - 56 * S - 62} ${CY + 70 * S} a62 40 0 1 0 124 0 a62 40 0 1 0 -124 0 Z M${CX + 56 * S - 62} ${CY + 70 * S} a62 40 0 1 0 124 0 a62 40 0 1 0 -124 0 Z`}
                fill={INK}
                opacity={0.3}
              />
              {[-1, 1].map((sd) => (
                <ellipse key={sd} cx={CX + sd * 56 * S} cy={CY + 70 * S} rx={62 + Math.sin(t * 8) * 3} ry={40} fill="none" stroke={K.yellow} strokeWidth={6} strokeDasharray="12 8" strokeDashoffset={-t * 50} />
              ))}
            </g>
          ) : null}
        </g>
        {/* lampu bohlam cermin */}
        {Array.from({ length: 7 }, (_, k) => (
          <g key={k} transform={`translate(${170 + k * 113} 790)`}>
            <circle r={15} fill="#FFF3C4" stroke={INK} strokeWidth={4} />
            <circle r={24} fill="#FFF3C4" opacity={0.25 + 0.2 * Math.sin(t * 4 + k)} />
          </g>
        ))}
        {/* langkah 1: silang besar */}
        {(() => {
          const p = spr(t, stop, 8, 300);
          const o = 1 - ip(t, [EV.gesekan + 0.4, EV.gesekan + 0.7], [0, 1]);
          if (p < 0.01 || o < 0.01 || step !== 0) return null;
          return (
            <g transform={`translate(${CX + 120} ${CY - 30}) scale(${p}) rotate(${(1 - p) * 30})`} opacity={o}>
              <circle r={84} fill="none" stroke={K.red} strokeWidth={18} />
              <path d="M-58 -58 L58 58" stroke={K.red} strokeWidth={18} strokeLinecap="round" />
            </g>
          );
        })()}
        {step === 0 ? <Burst t={t} t0={stop} x={CX + 120} y={CY - 30} c={K.red} n={10} r={130} /> : null}
        {step === 0 ? <Label x={770} y={880} text="GESEKAN" bg={K.red} s={spr(t, EV.gesekan - 0.05, 9, 260)} rot={4} size={28} /> : null}
        {step === 0 ? <Label x={770} y={960} text="MAKIN GELAP" bg={INK} s={spr(t, EV.gelap - 0.05, 9, 260)} rot={-3} size={26} /> : null}
        {/* langkah 2: label pagi + bengkak */}
        {step === 1 ? (
          <g>
            <g transform={`translate(210 ${880 - spr(t, EV.pagi - 0.1, 10, 180) * 20})`} opacity={spr(t, EV.pagi - 0.1, 10, 180)}>
              <g transform={`rotate(${t * 30})`}>
                {Array.from({ length: 8 }, (_, k) => (
                  <rect key={k} x={-5} y={-58} width={10} height={18} rx={5} fill={K.yellow} transform={`rotate(${k * 45})`} />
                ))}
              </g>
              <circle r={34} fill={K.yellow} stroke={INK} strokeWidth={4} />
              <text y={84} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
                PAGI
              </text>
            </g>
            <Label x={780} y={880} text="DINGIN" bg="#56B6F0" s={spr(t, EV.dingin - 0.05, 9, 260)} rot={4} size={28} />
            <Label x={780} y={960} text="BENGKAK ↓" bg={INK} s={spr(t, EV.bengkak - 0.05, 9, 260)} rot={-3} size={26} />
          </g>
        ) : null}
        {/* langkah 3: label */}
        {step === 2 ? <Label x={760} y={870} text="SAMPAI BAWAH MATA" bg="#FFB020" s={spr(t, EV.bawah - 0.05, 9, 260) * (1 - spot)} rot={4} size={24} /> : null}
        {step === 2 ? <Label x={540} y={845} text="PALING SERING KELEWAT!" bg={K.red} s={spr(t, EV.area + 0.25, 8, 280)} rot={-3} size={28} /> : null}
        <CommentSticker t={t} t0={EV.open3 + 0.9} t1={EV.area} x={330} y={1250} text="Tebakanmu bener?" word="BENER" color={PD.lav} rot={-2} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="CARANYA" lines={[["3 cara"], [{ i: "rawat mata panda" }]]} color={PD.lav} hl={PD.lav2} size={0.9} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCHLINE: panda kecil lucu
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const pin = spr(t, EV.pandap - 0.05, 8, 220);
  const pa = Math.max(0, t - EV.pandap - 0.2);
  const psq = t > EV.pandap + 0.2 ? Math.sin(pa * 16) * 0.12 * Math.exp(-pa * 5) : 0;
  const clean = ip(t, [EV.nggak2 - 0.1, EV.jadip + 0.3], [0, 1], E.io);
  const laugh = Math.sin(t * 16) * (clean < 0.5 ? 1 : 0);
  const t2 = t > EV.tapi2 - 0.05;
  const point: ArmSpec = { tx: 270, ty: 160, pose: "point", hr: 0, front: true };
  const thumb: ArmSpec = { tx: 236, ty: 70 + Math.sin(t * 12) * 10, pose: "open", hr: -90, front: true };
  const R = clean > 0.5 ? thumb : point;
  const ex: Expr = clean > 0.5 ? { brow: "n", eye: "happy", mouth: "grin", blush: 1.3 } : { brow: "n", eye: "happy", mouth: "laugh", blush: 1.4 };
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 900) rotate(${t * 12})`} opacity={0.35}>
          {Array.from({ length: 12 }, (_, i) => (
            <path key={i} d="M0 0 L-60 -700 L60 -700 Z" fill="#fff" transform={`rotate(${i * 30})`} />
          ))}
        </g>
        <clipPath id="pnc">
          <rect x={0} y={0} width={1080} height={1232} />
        </clipPath>
        <g clipPath="url(#pnc)">
          <g transform={`translate(330 ${990 + laugh * 3}) scale(0.8 ${0.8 * (1 + laugh * 0.01)})`}>
            <Hero l={R3} ex={ex} under={1 - clean} blink={1} R={R} L={clean < 0.5 ? { tx: -30, ty: 168, pose: "cover", hr: 0, front: true, up: true } : REST_L} />
            {clean > 0.05 && clean < 0.98
              ? [-1, 1].map((sd) => (
                  <g key={sd} transform={`translate(${sd * 56} 70) scale(${Math.sin(clean * Math.PI) * 1.4}) rotate(${t * 120})`}>
                    <Spark s={1.6} c="#fff" />
                  </g>
                ))
              : null}
          </g>
        </g>
        <g transform={`translate(735 ${1090 + (1 - pin) * 500}) scale(${0.62 * (1 + psq)} ${0.62 * (1 - psq)})`}>
          <Panda t={t} wave={spr(t, EV.lucu - 0.1, 10, 200)} happy={t > EV.lucu ? 1 : 0} blink={blinkAt(t, 5)} />
        </g>
        {[0, 1, 2].map((k) => {
          const p = spr(t, EV.lucu + k * 0.12, 9, 240);
          const f = Math.max(0, t - EV.lucu - k * 0.12);
          if (p < 0.01 || f > 1.6) return null;
          return (
            <g key={k} transform={`translate(${700 + (k - 1) * 90} ${760 - f * 80}) scale(${p * (1 - f / 1.6)})`}>
              <path d="M0 14 C-30 -6 -24 -34 0 -20 C24 -34 30 -6 0 14 Z" fill={PD.pink} stroke={INK} strokeWidth={4} />
            </g>
          );
        })}
        <Label x={760} y={680} text="LUCU!" bg={PD.pink} s={spr(t, EV.lucu - 0.05, 8, 280) * (t2 ? 0 : 1)} rot={6} size={30} />
        <Label x={330} y={680} text="KAMU ≠ PANDA" bg={PD.mint} s={spr(t, EV.nggak2 - 0.05, 8, 280)} rot={-4} size={30} />
        <Burst t={t} t0={EV.jadip} x={330} y={900} c={K.yellow} n={12} r={160} />
      </Stage2>
      <div style={{ opacity: t2 ? 0 : 1 }}>
        <Title2 t={t} t0={s0 + 0.05} kicker="INTINYA" lines={[["Panda aja"], [{ i: "lucu..." }]]} color={PD.mint} hl="#DDF6EF" />
      </div>
      {t2 ? <Title2 t={t} t0={EV.tapi2 - 0.05} kicker="TAPI" lines={[["Kamu nggak"], [{ i: "harus jadi panda" }]]} color={PD.mint} hl="#DDF6EF" size={0.9} /> : null}
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA: tim cokelat vs tim kebiruan
const PollEye: React.FC<{ t: number; c: string; id: string }> = ({ t, c, id }) => (
  <g>
    <clipPath id={`pe${id}`}>
      <circle r={122} />
    </clipPath>
    <circle r={130} fill="#fff" stroke={INK} strokeWidth={6} />
    <g clipPath={`url(#pe${id})`}>
      <g transform="scale(0.6) translate(0 -10)">
        <EyeZoom under={1} c={c} t={t} id={id} blinkOff={id === "pa" ? 0 : 1.7} />
      </g>
    </g>
    <circle r={122} fill="none" stroke={INK} strokeWidth={3} opacity={0.3} />
  </g>
);
export const Cta: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Poll
        t={t}
        kamu={EV.kamu}
        atau={EV.atau}
        komen={EV.komen}
        color={PD.lav}
        a={{ name: "COKELAT", c: PD.brown, bg: "#FBE7DA", t0: EV.tim1, art: (tt) => <g transform={`translate(0 ${-10 + Math.sin(tt * 3) * 6}) rotate(${Math.sin(tt * 2) * 3})`}><PollEye t={tt} c={PD.brown} id="pa" /></g> }}
        b={{ name: "KEBIRUAN", c: PD.blue, bg: "#E6E5FF", t0: EV.tim2, art: (tt) => <g transform={`translate(0 ${-10 + Math.sin(tt * 3 + 1) * 6}) rotate(${Math.sin(tt * 2 + 1) * 3})`}><PollEye t={tt} c={PD.blue} id="pb" /></g> }}
      />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU?" color={PD.lav} hl={PD.lav2} lines={[["Tim", { i: "cokelat" }], ["atau", { i: "kebiruan?" }]]} size={0.92} />
  </AbsoluteFill>
);

