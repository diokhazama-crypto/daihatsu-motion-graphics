// "MINUM 8 GELAS, KULIT TETAP KERING" — adegan 7-9: 3 langkah (kartu terkunci -> flip), punchline, polling.
import React from "react";
import { AbsoluteFill } from "remotion";
import { E, K, SANS, SERIF, Stage2, Title2, ip, spr } from "../cakey/kit";
import { Burst, CommentSticker, Poll } from "../body/common";
import { Mira, Outfit, P, ik } from "./mira";
import { AQ, Check, Cross, Drop, Glass, Jar, Plaster, Ring, Shower, Tag, Thermo } from "./props";
import { Bubble, EV, MN, ST, poseAt, win } from "./scenesA";

type Pp = { t: number };
const INK = K.ink;
const OF: Record<string, Outfit> = {
  s1: { kind: "shirt", top: "#FFB3C7", bottom: "#5A6378", bottomKind: "skirt" },
  s2: { kind: "robe", top: "#FFE3EE", second: "#FF8FB5" },
  s3: { kind: "robe", top: "#E3F4FF", second: "#7FC8E8" },
  punch: { kind: "tee", top: "#7FDCC4", second: "#1E9BE0", bottom: "#24406B", bottomKind: "pants" },
  cta: { kind: "tee", top: "#FFD36E", second: "#1E9BE0", bottom: "#24406B", bottomKind: "pants" },
};

// ------------------------------------------------------------------ kartu langkah terkunci -> flip
const STEPS: { a: string; b: string; c: string; icon: (t: number) => React.ReactNode }[] = [
  { a: "MINUM", b: "secukupnya", c: "#DFF5FF", icon: (t) => <g transform="scale(0.42)"><Glass id="ic1" level={0.7} t={t} /></g> },
  { a: "PELEMBAP", b: "pas lembap", c: "#FFE3EE", icon: () => <g transform="translate(0 6) scale(0.34)"><Jar lid={0} /></g> },
  { a: "STOP AIR", b: "panas lama", c: "#FFF1D6", icon: () => <g transform="translate(0 4) scale(0.36)"><Thermo v={0.8} hot={1} /></g> },
];
const StepCards: React.FC<{ t: number; opens: number[] }> = ({ t, opens }) => (
  <g>
    {STEPS.map((st, i) => {
      const x = 90 + i * 285, y = 615, w = 262, h = 160;
      const pop = spr(t, ST.langkah + 0.05 + i * 0.08, 12, 170);
      const fl = ip(t, [opens[i] - 0.12, opens[i] + 0.18], [0, 1], E.io);
      const sx = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
      const shown = fl >= 0.5;
      const act = shown && t < (opens[i + 1] ?? 99) - 0.15;
      const done = shown && !act;
      const pulse = act ? 1 + 0.03 * Math.sin(t * 6) : 1;
      if (pop < 0.01) return null;
      return (
        <g key={i} transform={`translate(${x + w / 2} ${y + h / 2}) scale(${pop * Math.max(0.02, sx) * pulse} ${pop * pulse}) translate(${-w / 2} ${-h / 2})`} opacity={done ? 0.75 : 1}>
          <rect x={0} y={7} width={w} height={h} rx={26} fill={INK} opacity={0.9} />
          <rect x={0} y={0} width={w} height={h} rx={26} fill={shown ? K.white : "#F3FAFE"} stroke={shown ? INK : MN.blue} strokeWidth={shown ? (act ? 7 : 4) : 4} strokeDasharray={shown ? undefined : "12 8"} />
          {shown ? (
            <>
              <rect x={12} y={12} width={70} height={h - 24} rx={18} fill={st.c} />
              <g transform={`translate(47 ${h / 2}) scale(0.85)`}>{st.icon(t)}</g>
              <circle cx={18} cy={18} r={24} fill={INK} />
              <text x={18} y={28} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff">
                {i + 1}
              </text>
              <text x={94} y={74} fontFamily={SANS} fontWeight={900} fontSize={i === 1 ? 24 : i === 2 ? 26 : 30} fill={INK}>
                {st.a}
              </text>
              <text x={94} y={106} fontFamily={SANS} fontWeight={700} fontSize={19} fill={K.ink2}>
                {st.b}
              </text>
              {done ? (
                <g transform={`translate(${w - 14} 14) scale(0.6)`}>
                  <Check />
                </g>
              ) : null}
              <clipPath id={`lkc${i}`}>
                <rect x={0} y={0} width={w} height={h} rx={26} />
              </clipPath>
              <g clipPath={`url(#lkc${i})`}>
                <g transform={`translate(${ip(t, [opens[i] + 0.1, opens[i] + 0.7], [-200, 420], E.io)} 0) skewX(-22)`}>
                  <rect x={0} y={-20} width={60} height={220} fill="#fff" opacity={0.6} />
                </g>
              </g>
            </>
          ) : (
            <>
              <circle cx={56} cy={h / 2} r={36} fill="#fff" stroke={MN.blue} strokeWidth={4} strokeDasharray="9 7" />
              <text x={56} y={h / 2 + 14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill={MN.blue}>
                {i + 1}
              </text>
              <rect x={108} y={60} width={100} height={18} rx={9} fill={MN.blue} opacity={0.22} />
              <rect x={108} y={90} width={70} height={14} rx={7} fill={MN.blue} opacity={0.15} />
              <text x={w - 34} y={h / 2 + 22} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={60} fill={MN.blue}>
                ?
              </text>
            </>
          )}
        </g>
      );
    })}
    {opens.map((o, i) => (
      <Burst key={i} t={t} t0={o + 0.15} x={90 + i * 285 + 18} y={633} n={i === 2 ? 12 : 8} r={i === 2 ? 120 : 80} c={i === 2 ? K.yellow : MN.aqua} />
    ))}
  </g>
);

// ================================================================== 7. 3 LANGKAH
export const Langkah: React.FC<Pp> = ({ t }) => {
  const o = [EV.open1, EV.open2, EV.open3];
  const w1 = win(t, ST.langkah + 0.1, o[1] + 0.05), w2 = win(t, o[1] - 0.05, o[2] + 0.05), w3 = win(t, o[2] - 0.05, 99);
  // langkah 1: gelas terisi sampai garis CUKUP, lalu dipaksa -> tumpah
  const lv = 0.1 + 0.62 * ip(t, [EV.minum2 - 0.1, EV.cukup + 0.3], [0, 1], E.io) + 0.32 * ip(t, [EV.dipaksa, EV.berlebihan], [0, 1], E.in);
  const over = ip(t, [EV.berlebihan - 0.15, EV.berlebihan + 0.2], [0, 1]);
  const ex1 = t >= EV.dipaksa ? { eyes: "squint" as const, brow: "angry" as const, mouth: "frown" as const } : t >= EV.cukup ? { eyes: "happy" as const, mouth: "grin" as const } : { eyes: "open" as const, mouth: "smile" as const, gx: 12 };
  const nod1 = t > EV.dipaksa && t < EV.dipaksa + 1.1 ? Math.sin((t - EV.dipaksa) * 16) * 8 * Math.exp(-(t - EV.dipaksa) * 2) : 0;
  // langkah 2: wajah basah, jar dibuka, krim dioles
  const lid = ip(t, [EV.pelembap - 0.1, EV.pelembap + 0.35], [0, 1], E.back);
  const cream = ip(t, [EV.lembap2 - 0.1, EV.muka + 0.3], [0, 1]);
  const dewy = ip(t, [EV.muka - 0.1, EV.muka + 0.4], [0, 1]);
  const drops = ip(t, [o[1] + 0.2, o[1] + 0.7], [0, 1]) * (1 - cream * 0.7);
  const armR2 = poseAt(t, [[0, ik(180, 440, "open")], [EV.pelembap + 0.3, ik(280, 330, "point")], [EV.lembap2 - 0.05, ik(150, 176, "point", true)], [EV.muka + 0.2, ik(156, 170, "open", true)]]);
  const armL2 = poseAt(t, [[0, ik(180, 440, "open")], [EV.muka + 0.2, ik(156, 170, "open", true)]]);
  // langkah 3: shower panas + uap -> X, termometer turun, minyak alami terkikis
  const xs = spr(t, EV.lama - 0.02, 8, 300);
  const flow = 1 - ip(t, [EV.lama + 0.25, EV.lama + 0.6], [0, 1]);
  const steam = ip(t, [o[2], o[2] + 0.4], [0, 1]) * (1 - ip(t, [EV.panas2, EV.panas2 + 0.8], [0, 1]));
  const cool = ip(t, [EV.panas2 - 0.05, EV.panas2 + 0.6], [0, 1], E.io);
  const ex3 = t >= EV.ngikis ? { eyes: "squint" as const, brow: "worried" as const, mouth: "wavy" as const } : t >= EV.lama ? { eyes: "wide" as const, brow: "up" as const, mouth: "o" as const } : { eyes: "closed" as const, mouth: "smile" as const };
  const nod3 = t > EV.panas2 && t < EV.panas2 + 1.2 ? Math.sin((t - EV.panas2) * 15) * 8 * Math.exp(-(t - EV.panas2) * 2) : 0;
  const armL3 = poseAt(t, [[0, { a: 150, b: 30, hand: "open" }], [EV.lama, P.cover], [EV.panas2, ik(180, 440, "open")]]);
  const armR3 = poseAt(t, [[0, { a: 150, b: 30, hand: "open" }], [EV.lama, ik(330, 260, "point")], [EV.ngikis, P.cheek]]);
  return (
    <AbsoluteFill>
      <Stage2>
        <rect x={60} y={800} width={900} height={430} rx={40} fill="#fff" opacity={0.55} />
        {/* ---------- 1 */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <clipPath id="lk1">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#lk1)">
              <g transform={`translate(300 ${1020 + Math.sin(t * 2.3) * 4}) scale(0.5)`}>
                <Mira t={t} id="s1" outfit={OF.s1} ex={ex1} armL={poseAt(t, [[0, ik(180, 440, "open")], [EV.cukup, P.thumb], [EV.dipaksa, ik(300, 200, "open")]])} armR={poseAt(t, [[0, P.hip], [EV.dipaksa, ik(300, 200, "open")]])} legs="none" tilt={nod1} />
              </g>
            </g>
            <g transform={`translate(700 ${1030}) scale(${1.5 * spr(t, o[0] + 0.1, 11, 200)})`}>
              <Glass id="lkg" level={Math.min(1, lv)} t={t} />
              <path d="M-62 -40 L62 -40" stroke={K.teal} strokeWidth={4} strokeDasharray="8 6" />
              {over > 0.01
                ? Array.from({ length: 6 }, (_, k) => {
                    const q = ((t - EV.berlebihan) * 1.3 + k / 6) % 1;
                    const dir = k % 2 ? 1 : -1;
                    return (
                      <g key={k} transform={`translate(${dir * (50 + q * 30)} ${-70 + q * q * 150}) scale(${over * 0.45})`}>
                        <Drop />
                      </g>
                    );
                  })
                : null}
            </g>
            <Tag x={850} y={968} text="CUKUP" bg={K.teal} s={spr(t, EV.cukup, 9, 260) * (1 - over)} size={24} rot={4} />
            <Tag x={700} y={1180} text="JANGAN DIPAKSA" bg={K.red} s={spr(t, EV.dipaksa, 9, 260)} size={26} rot={-2} />
            {over > 0.01 ? (
              <g transform={`translate(830 900) scale(${spr(t, EV.berlebihan, 8, 300) * 1.2})`}>
                <Cross />
              </g>
            ) : null}
            <Burst t={t} t0={EV.cukup} x={700} y={970} n={10} c={K.teal} r={120} />
          </g>
        ) : null}
        {/* ---------- 2 */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <clipPath id="lk2">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#lk2)">
              <g transform={`translate(380 ${1010 + Math.sin(t * 2.1) * 4}) scale(0.66)`}>
                <Mira t={t} id="s2" outfit={OF.s2} band="#FF8FB5" ex={{ eyes: "happy", mouth: dewy > 0.5 ? "laugh" : "grin", drops, cream, dewy, blush: 0.4 }} armL={armL2} armR={armR2} legs="none" propR={t > EV.pelembap + 0.3 && t < EV.lembap2 + 0.2 ? <ellipse cx={0} cy={-6} rx={12} ry={8} fill="#fff" stroke="#E0D2E6" strokeWidth={2} /> : undefined} />
              </g>
            </g>
            <g transform={`translate(745 1120) scale(${0.85 * spr(t, o[1] + 0.15, 11, 200)})`}>
              <Jar lid={lid} />
            </g>
            <Tag x={720} y={840} text="KULIT MASIH LEMBAP" bg={MN.blue} s={spr(t, EV.lembap2 - 0.05, 9, 240)} size={24} rot={3} />
            <Tag x={730} y={905} text="HABIS CUCI MUKA" bg="#FF8FB5" s={spr(t, EV.cuci, 9, 240)} size={22} rot={-3} />
            <Burst t={t} t0={EV.muka} x={380} y={1000} n={12} c={K.yellow} r={170} />
          </g>
        ) : null}
        {/* ---------- 3 */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <g transform="translate(650 870) scale(0.9)">
              <Shower t={t} flow={flow} steam={steam} />
            </g>
            <g transform={`translate(880 1050) scale(0.8) translate(0 ${Math.sin(t * 3) * 3})`}>
              <Thermo v={0.85 - 0.55 * cool} hot={1 - cool} />
            </g>
            <clipPath id="lk3">
              <rect x={0} y={790} width={1080} height={440} />
            </clipPath>
            <g clipPath="url(#lk3)">
              <g transform={`translate(300 ${1030 + Math.sin(t * 2.2) * 4}) scale(0.54)`}>
                <Mira t={t} id="s3" outfit={OF.s3} turban ex={{ ...ex3, blush: 0.6 * (1 - cool) }} armL={armL3} armR={armR3} legs="none" tilt={nod3} />
              </g>
            </g>
            {/* minyak alami (butir emas) terkikis */}
            {t > EV.ngikis - 0.1
              ? Array.from({ length: 6 }, (_, k) => {
                  const a = Math.max(0, t - EV.ngikis - k * 0.06);
                  if (a <= 0 || a > 1.4) return null;
                  return <circle key={k} cx={300 + (k % 2 ? 50 : -50) + (k % 2 ? 1 : -1) * a * 140} cy={1060 - 40 + a * a * 200 + k * 6} r={9 * (1 - a / 1.4)} fill="#FFD36E" stroke={INK} strokeWidth={2.5} />;
                })
              : null}
            {xs > 0.01 ? (
              <g transform={`translate(650 980) scale(${xs * 2.2}) rotate(${(1 - xs) * 60})`}>
                <Cross />
              </g>
            ) : null}
            <Tag x={650} y={1110} text="JANGAN LAMA-LAMA" bg={K.red} s={spr(t, EV.lama + 0.1, 9, 260)} size={24} rot={-3} />
            <Tag x={330} y={835} text="NGIKIS MINYAK ALAMI" bg="#E8A33A" s={spr(t, EV.ngikis, 9, 240)} size={22} rot={-3} />
            <Burst t={t} t0={EV.lama} x={650} y={980} n={12} c={K.red} r={150} />
          </g>
        ) : null}
        <StepCards t={t} opens={o} />
        <CommentSticker t={t} t0={o[2] + 0.9} t1={ST.punch} x={340} y={1250} text="Tebakanmu bener?" word="BENER" color={MN.blue} rot={-2} />
      </Stage2>
      <Title2 t={t} t0={ST.langkah + 0.05} kicker="3 FAKTA" lines={[["Biar kulit"], [{ i: "beneran lembap" }]]} color={MN.blue} hl={MN.lemon} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. PUNCHLINE: ditambal vs dibanjiri
export const Punch: React.FC<Pp> = ({ t }) => {
  const s0 = ST.punch;
  const ca = spr(t, s0 + 0.1, 12, 170), cb = spr(t, EV.bukan2 - 0.2, 12, 170);
  const pl = spr(t, EV.ditambal - 0.02, 8, 300);
  const flood = ip(t, [EV.bukan2 - 0.1, EV.dibanjiri + 0.4], [0, 1], E.io);
  const wy = 1150 - flood * 230;
  const splash = Math.max(0, t - EV.dibanjiri);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* kiri: ditambal */}
        <g transform={`translate(295 910) scale(${ca}) rotate(${(1 - ca) * -10}) translate(-295 -910)`}>
          <rect x={90} y={640} width={410} height={540} rx={36} fill={INK} transform="translate(0 8)" />
          <rect x={90} y={640} width={410} height={540} rx={36} fill="#E3F8F1" stroke={INK} strokeWidth={5} />
          <defs>
            <linearGradient id="pskin" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#FCE3D2" />
              <stop offset="1" stopColor="#F2BFA0" />
            </linearGradient>
          </defs>
          <rect x={130} y={720} width={330} height={250} rx={40} fill="url(#pskin)" stroke={INK} strokeWidth={5} />
          {Array.from({ length: 6 }, (_, i) => (
            <g key={i} transform={`translate(${180 + (i % 3) * 110} ${790 + Math.floor(i / 3) * 110 + Math.sin(t * 3 + i) * 5})`}>
              <Drop s={0.9} />
            </g>
          ))}
          <g transform={`translate(295 845) rotate(${-14 + (1 - pl) * 30}) scale(${pl > 0.01 ? 1 + (1 - pl) * 1.5 : 0})`} opacity={Math.min(1, pl * 3)}>
            <Plaster w={230} />
          </g>
          <path d="M150 740 Q220 716 300 726" stroke="#fff" strokeWidth={10} strokeLinecap="round" fill="none" opacity={0.6} />
          <text x={295} y={1040} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill={K.teal} stroke={INK} strokeWidth={2}>
            DITAMBAL
          </text>
          <g transform={`translate(295 1110) scale(${spr(t, EV.ditambal + 0.2, 9, 260)})`}>
            <Check s={1.1} />
          </g>
          <Burst t={t} t0={EV.ditambal + 0.05} x={295} y={845} n={12} c={K.yellow} r={160} />
        </g>
        {/* kanan: dibanjiri (lucu) */}
        <g transform={`translate(730 910) scale(${cb}) rotate(${(1 - cb) * 10}) translate(-730 -910)`}>
          <rect x={530} y={640} width={400} height={540} rx={36} fill={INK} transform="translate(0 8)" />
          <rect x={530} y={640} width={400} height={540} rx={36} fill="#EAF7FF" stroke={INK} strokeWidth={5} />
          <clipPath id="pflood">
            <rect x={530} y={640} width={400} height={540} rx={36} />
          </clipPath>
          <g clipPath="url(#pflood)">
            <g transform={`translate(730 ${wy - 126 + Math.sin(t * 4) * 8}) rotate(${Math.sin(t * 3) * 6}) scale(0.42)`}>
              <Mira t={t} id="punch" outfit={OF.punch} ex={{ eyes: "happy", mouth: "laugh", blush: 0.6 }} armL={P.wave} armR={{ a: 140, b: 30, hand: "wave" }} legs="none" />
              <g transform="translate(0 330)">
                <Ring r={150} />
              </g>
            </g>
            {/* air banjir: bentuk gelombang tetap, digeser (transform) */}
            {[0, 1].map((k) => (
              <g key={k} transform={`translate(${((t * (80 + k * 50)) % 200) - 200 + 530} ${wy + k * 26})`}>
                <path d={`M0 20 ${Array.from({ length: 6 }, (_, i) => `q50 -${30 - k * 8} 100 0 t100 0`).join(" ")} L1200 600 L0 600 Z`} fill={k ? AQ.mid : AQ.light} opacity={k ? 0.85 : 0.75} stroke={INK} strokeWidth={k ? 0 : 4} />
              </g>
            ))}
            {splash > 0 && splash < 0.8
              ? Array.from({ length: 8 }, (_, i) => {
                  const ang = -Math.PI * (0.15 + 0.7 * (i / 7));
                  const d = splash * 260;
                  return (
                    <g key={i} transform={`translate(${730 + Math.cos(ang) * d} ${wy + Math.sin(ang) * d + 600 * splash * splash})`}>
                      <Drop s={0.6 * (1 - splash / 0.8)} />
                    </g>
                  );
                })
              : null}
          </g>
          <text x={730} y={1140} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill="#fff" stroke={INK} strokeWidth={3} paintOrder="stroke">
            DIBANJIRI
          </text>
          <g transform={`translate(872 700) scale(${spr(t, EV.dibanjiri + 0.1, 9, 260)})`}>
            <Cross s={1.1} />
          </g>
        </g>
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="INTINYA" lines={[["Ditambal,"], [{ i: "bukan dibanjiri" }]]} color={MN.blue} hl={MN.lemon} />
    </AbsoluteFill>
  );
};

// ================================================================== 9. CTA polling
export const Cta: React.FC<Pp> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Poll
        t={t}
        kamu={EV.kamu}
        atau={EV.atau}
        komen={EV.komen}
        color={MN.blue}
        a={{
          name: "8 GELAS", c: MN.blue, bg: "#DFF5FF", t0: EV.satu2,
          art: (tt) => (
            <g>
              {Array.from({ length: 8 }, (_, i) => {
                const row = i < 4 ? 0 : 1;
                const x = (i % 4) * 78 - 117, y = row * 120 - 40;
                const hop = Math.max(0, Math.sin(tt * 5 - i * 0.6)) * 10;
                return (
                  <g key={i} transform={`translate(${x} ${y - hop}) scale(0.5)`}>
                    <Glass id={`pa${i}`} level={0.8} t={tt} />
                  </g>
                );
              })}
            </g>
          ),
        }}
        b={{
          name: "KALAU HAUS", c: MN.coral, bg: "#FFE9E3", t0: EV.dua2,
          art: (tt) => (
            <g>
              <clipPath id="ctab">
                <rect x={-200} y={-200} width={400} height={340} />
              </clipPath>
              <g clipPath="url(#ctab)">
                <g transform={`translate(0 ${-6 + Math.sin(tt * 2.4) * 4}) scale(0.4)`}>
                  <Mira t={tt} id="cta" outfit={OF.cta} ex={tt > EV.haus ? { eyes: "closed", mouth: "drink" } : { eyes: "squint", brow: "worried", mouth: "open" }} armL={ik(180, 440, "open")} armR={tt > EV.haus ? P.drink : ik(210, 250, "hold")} legs="none" sweat={tt < EV.haus} propR={<g transform="scale(0.55)"><Glass id="ctg" level={0.7} t={tt} /></g>} tilt={tt > EV.haus ? -10 : 0} />
                </g>
              </g>
            </g>
          ),
        }}
      />
      <Bubble x={760} y={640} s={0} text="" />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU TIM MANA?" lines={[["Minum 8 gelas"], [{ i: "atau kalau haus?" }]]} color={MN.blue} hl={MN.lemon} size={0.9} />
  </AbsoluteFill>
);
