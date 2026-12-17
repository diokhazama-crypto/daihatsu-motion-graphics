// "Lotion Pencerah Habis 2 Botol Kok Gitu-Gitu Aja?" — adegan. Ciri khas video ini: perlombaan TEBAL vs TIPIS yang sampai bareng,
// tetes air yang "terkunci" lotion di kulit lembap, streak 7 hari, siluet badan (tangan & kaki) dilapisi sunscreen, tangga hasil bertahap.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../lotion.json";
import { Card, E, K, Pill, SANS, SERIF, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "../cakey/kit";
import { Arm, Burst, CommentSticker, CauseCards, LockStrip, Poll, SKIN, SalahScene, ToneScale, Tracker, win } from "../body/common";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const LT = { peach: "#FF9466", peach2: "#FFE6D8", mint: "#2FBF95", mint2: "#D4F6EA", cream: "#FFF8F0", sun: "#FFB42E", night: "#3B3470" };

// ------------------------------------------------------------------ properti
/** botol lotion tube (tutup flip), level 0-1 */
const Tube: React.FC<{ s?: number; level?: number; c?: string }> = ({ s = 1, level = 1, c = LT.peach }) => (
  <g transform={`scale(${s})`}>
    <path d="M-60 -120 L60 -120 L48 110 L-48 110 Z" fill="#fff" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
    <clipPath id={`tube${c}${Math.round(level * 100)}`}>
      <path d="M-60 -120 L60 -120 L48 110 L-48 110 Z" />
    </clipPath>
    <rect x={-60} y={110 - level * 230} width={120} height={level * 230} fill={c} opacity={0.75} clipPath={`url(#tube${c}${Math.round(level * 100)})`} />
    <path d="M-60 -120 L60 -120 L48 110 L-48 110 Z" fill="none" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
    <rect x={-50} y={110} width={100} height={46} rx={12} fill={c} stroke={K.ink} strokeWidth={6} />
    <rect x={-32} y={-60} width={64} height={70} rx={14} fill="#fff" stroke={K.ink} strokeWidth={3} />
    <path d="M-12 -32 Q0 -50 12 -32 Q12 -14 0 -12 Q-12 -14 -12 -32 Z" fill={c} />
    <rect x={-46} y={-110} width={10} height={200} rx={5} fill="#fff" opacity={0.4} />
  </g>
);
/** botol pump */
const Pump: React.FC<{ s?: number; press?: number; c?: string }> = ({ s = 1, press = 0, c = LT.peach }) => (
  <g transform={`scale(${s})`}>
    <g transform={`translate(0 ${press * 18})`}>
      <path d="M-14 -150 L-14 -190 L54 -190 L54 -176 L6 -176 L6 -150 Z" fill="#F4F5F9" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-24} y={-150} width={48} height={30} rx={8} fill="#F4F5F9" stroke={K.ink} strokeWidth={5} />
    </g>
    <rect x={-70} y={-122} width={140} height={240} rx={40} fill={c} stroke={K.ink} strokeWidth={6} />
    <rect x={-48} y={-60} width={96} height={90} rx={18} fill="#fff" opacity={0.9} />
    <text y={-2} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={c}>
      LOTION
    </text>
  </g>
);
const Sun: React.FC<{ t: number; s?: number }> = ({ t, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <g transform={`rotate(${t * 30})`}>
      {Array.from({ length: 10 }, (_, i) => (
        <rect key={i} x={-6} y={-96} width={12} height={28} rx={6} fill={LT.sun} transform={`rotate(${i * 36})`} />
      ))}
    </g>
    <circle r={56} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
  </g>
);
const Moon: React.FC<{ s?: number; bg?: string }> = ({ s = 1, bg = LT.night }) => (
  <g transform={`scale(${s})`}>
    <circle r={56} fill="#FFE9A8" stroke={K.ink} strokeWidth={5} />
    <circle cx={26} cy={-18} r={50} fill={bg} />
  </g>
);
/** orang berdiri (kaus + celana pendek), proporsi manusia; glowA = lengan dilapisi sunscreen, glowL = kaki */
const Body: React.FC<{ t: number; glowA: number; glowL: number }> = ({ t, glowA, glowL }) => {
  const col = SKIN.base;
  const shade = SKIN.mid;
  const HAIR = "#4A2F25";
  const blink = Math.abs(Math.sin(t * 0.8)) > 0.985 ? 0.15 : 1;
  /** anggota badan: dua ruas (pangkal→sendi→ujung) dengan lebar mengecil */
  const limb = (pts: [number, number][], w: [number, number], g: number, key: string) => {
    const [p0, p1, p2] = pts;
    const d1 = `M${p0[0]} ${p0[1]} L${p1[0]} ${p1[1]}`;
    const d2 = `M${p1[0]} ${p1[1]} L${p2[0]} ${p2[1]}`;
    const all = `M${p0[0]} ${p0[1]} L${p1[0]} ${p1[1]} L${p2[0]} ${p2[1]}`;
    return (
      <g key={key}>
        {g > 0.01 ? <path d={all} fill="none" stroke={LT.sun} strokeWidth={w[0] + 40} strokeLinecap="round" strokeLinejoin="round" opacity={g * (0.28 + 0.12 * Math.sin(t * 6))} /> : null}
        <path d={d1} stroke={K.ink} strokeWidth={w[0] + 11} strokeLinecap="round" />
        <path d={d2} stroke={K.ink} strokeWidth={w[1] + 11} strokeLinecap="round" />
        <path d={d1} stroke={col} strokeWidth={w[0]} strokeLinecap="round" />
        <path d={d2} stroke={col} strokeWidth={w[1]} strokeLinecap="round" />
        {/* bayangan sisi */}
        <path d={all} fill="none" stroke={shade} strokeWidth={w[1] * 0.28} strokeLinecap="round" strokeLinejoin="round" opacity={0.55} transform={`translate(${p2[0] > 0 ? 9 : -9} 0)`} />
        {/* krim sunscreen menyapu sepanjang lengan/kaki */}
        {g > 0.01 ? (
          <>
            <path d={all} fill="none" stroke="#FFFFFF" strokeWidth={w[1] * 0.62} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${g} 1`} opacity={0.55} />
            <path d={all} fill="none" stroke="#FFFFFF" strokeWidth={4} strokeLinecap="round" pathLength={1} strokeDasharray={`${g * 0.9} 1`} opacity={0.9} transform={`translate(${p2[0] > 0 ? -8 : 8} 0)`} />
          </>
        ) : null}
      </g>
    );
  };
  const hand = (x: number, y: number, dir: number) => (
    <g transform={`translate(${x} ${y}) scale(${dir} 1)`}>
      {[-12, -4, 4, 12].map((fx, i) => (
        <rect key={i} x={fx - 5} y={8} width={10} height={[22, 28, 27, 20][i]} rx={5} fill={col} stroke={K.ink} strokeWidth={4} />
      ))}
      <ellipse cx={0} cy={4} rx={20} ry={22} fill={col} stroke={K.ink} strokeWidth={5} />
      <path d="M-16 -2 Q-30 8 -26 24" fill="none" stroke={K.ink} strokeWidth={14} strokeLinecap="round" />
      <path d="M-16 -2 Q-30 8 -26 24" fill="none" stroke={col} strokeWidth={6} strokeLinecap="round" />
    </g>
  );
  const shoe = (x: number, dir: number) => (
    <g transform={`translate(${x} 402) scale(${dir} 1)`}>
      <path d="M-26 -14 Q-28 -30 -6 -30 L10 -30 Q40 -24 46 -4 Q48 10 30 12 L-24 12 Q-32 4 -26 -14 Z" fill="#FFFFFF" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-26 4 L44 4" stroke={LT.peach} strokeWidth={6} />
    </g>
  );
  return (
    <g>
      {/* rambut belakang (bob) */}
      <path d="M-74 -250 Q-80 -330 0 -334 Q80 -330 74 -250 L78 -182 Q40 -170 30 -196 L-30 -196 Q-40 -170 -78 -182 Z" fill={HAIR} stroke={K.ink} strokeWidth={5} />
      {/* kaki */}
      {limb([[-36, 190], [-40, 290], [-38, 385]], [56, 44], glowL, "kl")}
      {limb([[36, 190], [40, 290], [38, 385]], [56, 44], glowL, "kr")}
      {shoe(-44, -1)}
      {shoe(44, 1)}
      {/* celana pendek */}
      <path d="M-82 80 L82 80 L92 205 L10 210 L0 150 L-10 210 L-92 205 Z" fill="#6C8BD8" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M0 96 L0 150" stroke={K.ink} strokeWidth={4} opacity={0.5} />
      {/* lengan */}
      {limb([[-118, -78], [-148, 28], [-160, 128]], [44, 37], glowA, "al")}
      {limb([[118, -78], [148, 28], [160, 128]], [44, 37], glowA, "ar")}
      {hand(-161, 140, -1)}
      {hand(161, 140, 1)}
      {/* leher */}
      <path d="M-20 -196 L-22 -150 L22 -150 L20 -196 Z" fill={col} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-20 -170 Q0 -160 20 -170" fill="none" stroke={shade} strokeWidth={6} opacity={0.6} />
      {/* kaus berlengan pendek */}
      <path d="M-34 -160 Q0 -136 34 -160 L92 -146 Q120 -132 142 -76 L104 -54 L90 -86 L84 92 L-84 92 L-90 -86 L-104 -54 L-142 -76 Q-120 -132 -92 -146 Z" fill={LT.mint} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M-34 -160 Q0 -128 34 -160" fill="none" stroke={K.ink} strokeWidth={5} />
      <path d="M-60 -30 Q-50 20 -58 70" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.3} />
      {/* kepala */}
      <ellipse cx={-56} cy={-238} rx={10} ry={15} fill={col} stroke={K.ink} strokeWidth={4} />
      <ellipse cx={56} cy={-238} rx={10} ry={15} fill={col} stroke={K.ink} strokeWidth={4} />
      <ellipse cy={-240} rx={54} ry={62} fill={col} stroke={K.ink} strokeWidth={6} />
      <path d="M-56 -258 Q-50 -306 0 -306 Q52 -306 58 -256 Q24 -276 6 -296 Q-12 -270 -56 -258 Z" fill={HAIR} />
      <path d="M-34 -258 Q-24 -264 -12 -258 M12 -258 Q24 -264 34 -258" fill="none" stroke={HAIR} strokeWidth={5} strokeLinecap="round" />
      <ellipse cx={-22} cy={-238} rx={6.5} ry={9 * blink} fill={K.ink} />
      <ellipse cx={22} cy={-238} rx={6.5} ry={9 * blink} fill={K.ink} />
      <circle cx={-20} cy={-241} r={2.4} fill="#fff" opacity={blink} />
      <circle cx={24} cy={-241} r={2.4} fill="#fff" opacity={blink} />
      <path d="M0 -228 Q4 -216 -3 -212" fill="none" stroke={K.ink} strokeWidth={3.5} strokeLinecap="round" opacity={0.6} />
      <circle cx={-34} cy={-216} r={9} fill={K.pink} opacity={0.35} />
      <circle cx={34} cy={-216} r={9} fill={K.pink} opacity={0.35} />
      <path d="M-14 -201 Q0 -190 14 -201" fill="none" stroke={K.ink} strokeWidth={4.5} strokeLinecap="round" />
      {/* kilau krim */}
      {glowA + glowL > 0.05
        ? [[-170, -20], [175, 60], [-60, 330], [60, 250]].map(([x, y], i) => (
            <g key={i} transform={`translate(${x} ${y}) scale(${(i < 2 ? glowA : glowL) * (0.6 + 0.4 * Math.sin(t * 7 + i))})`}>
              <Spark s={0.9} c="#FFFFFF" />
            </g>
          ))
        : null}
    </g>
  );
};

// ================================================================== 1. HOOK: 2 botol kosong, sebelum = sesudah
export const Hook: React.FC<P> = ({ t }) => {
  const clink = spr(t, EV.botol, 7, 260);
  const eq = spr(t, EV.gitu - 0.1, 8, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* botol kosong */}
        {[0, 1].map((k) => (
          <g key={k} transform={`translate(${190 + k * 120} ${905 + k * 10}) rotate(${(k ? 74 : -12) + Math.sin(t * 3 + k) * 3 + (k ? -1 : 1) * clink * 6})`}>
            <Tube s={0.82} level={0.03} />
          </g>
        ))}
        <text x={250} y={1080} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.ink2}>
          2 BOTOL HABIS
        </text>
        {/* sebelum = sesudah */}
        {[0, 1].map((k) => {
          const y = 700 + k * 290;
          return (
            <g key={k}>
              <Card x={460} y={y - 100} w={420} h={200} r={28} fill={K.white} />
              <rect x={460} y={y - 100} width={420} height={200} rx={28} fill="none" stroke={K.ink} strokeWidth={4} />
              <text x={485} y={y - 62} fontFamily={SANS} fontWeight={900} fontSize={24} fill={k ? LT.peach : K.ink2}>
                {k ? "SESUDAH 2 BOTOL" : "SEBELUM"}
              </text>
              <g transform={`translate(630 ${y + 20}) scale(0.62)`}>
                <Arm tone={0.55} id={`lth${k}`} w={300} sheen={0.2} />
              </g>
            </g>
          );
        })}
        <g transform={`translate(670 845) scale(${1 + eq * 0.25 * Math.max(0, Math.sin((t - EV.gitu) * 6))})`}>
          <circle r={44} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
          <path d="M-20 -9 L20 -9 M-20 9 L20 9" stroke={K.ink} strokeWidth={8} strokeLinecap="round" />
        </g>
        <Pill t={t} t0={EV.gitu} x={810} y={845} text="SAMA" bg={K.red} rot={6} size={26} />
        <LockStrip
          t={t}
          hot={ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.1], [0, 1])}
          color={LT.peach}
          title="3 KESALAHAN"
          sub={["tonton sampai no. 3", "no. 3 hampir semua lakuin"]}
          teaser={
            <g>
              {[-14, 0, 14].map((x, i) => (
                <g key={i} transform={`translate(${x} ${i === 1 ? -4 : 2})`}>
                  <circle cy={-8} r={6} fill={K.red} />
                  <path d="M-8 10 Q0 -2 8 10 Z" fill={K.red} />
                </g>
              ))}
            </g>
          }
        />
        <CommentSticker t={t} t0={EV.ketiga + 0.35} x={600} y={1058} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={LT.peach} rot={-3} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-2} size={0.9} kicker="LOTION HABIS 2 BOTOL" color={LT.peach} hl={LT.peach2} lines={[["Kulit"], [{ i: "gitu-gitu aja?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. OLES TEBAL: pump berkali-kali, tumpukan krim meninggi, speedometer "biar cepet"
export const Tebal: React.FC<P> = ({ t }) => {
  const a = Math.max(0, t - EV.oles + 0.2);
  const press = Math.max(0, Math.sin(a * 11));
  const pile = ip(t, [EV.oles - 0.1, EV.cepet + 0.2], [0, 1]);
  const needle = ip(t, [EV.tebal, EV.cepet + 0.2], [-110, 85], E.back);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform="translate(400 1010)">
          <Arm tone={0.5} id="lttb" w={480} />
        </g>
        {/* tumpukan krim */}
        {Array.from({ length: 5 }, (_, i) => {
          const p = ip(pile, [i / 5, (i + 1) / 5], [0, 1], E.back);
          if (p <= 0) return null;
          return <ellipse key={i} cx={360 + Math.sin(i * 1.7) * 14} cy={950 - i * 26} rx={(90 - i * 10) * p} ry={30 * p} fill="#FFFDF9" stroke={K.ink} strokeWidth={4} />;
        })}
        <g transform="translate(372 705)">
          <Pump s={0.75} press={press} />
        </g>
        {Array.from({ length: 3 }, (_, k) => {
          const ph = (a * 1.8 + k / 3) % 1;
          return <ellipse key={k} cx={380} cy={800 + ph * 40} rx={14} ry={10} fill="#FFFDF9" stroke={K.ink} strokeWidth={3} opacity={a > 0 ? 1 - ph : 0} />;
        })}
        {/* speedometer */}
        <g transform="translate(770 760)">
          <path d="M-120 0 A120 120 0 0 1 120 0" fill="none" stroke={K.ink} strokeWidth={34} strokeLinecap="round" />
          <path d="M-120 0 A120 120 0 0 1 -60 -104" fill="none" stroke={LT.mint} strokeWidth={22} />
          <path d="M-60 -104 A120 120 0 0 1 60 -104" fill="none" stroke={K.yellow} strokeWidth={22} />
          <path d="M60 -104 A120 120 0 0 1 120 0" fill="none" stroke={K.red} strokeWidth={22} />
          <g transform={`rotate(${needle})`}>
            <path d="M-8 0 L0 -100 L8 0 Z" fill={K.ink} />
          </g>
          <circle r={16} fill={K.ink} />
          <text y={60} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink}>
            BIAR CEPET?
          </text>
        </g>
        <Pill t={t} t0={EV.tebal} x={250} y={1160} text="TEBAL-TEBAL" bg={LT.peach} rot={-4} size={28} />
        <CommentSticker t={t} t0={ST.tebal + 0.45} t1={ST.salah} x={680} y={1178} text="Kamu pernah juga?" word="PERNAH" color={LT.peach} rot={3} />
      </Stage2>
      <Title2 t={t} t0={ST.tebal - 0.05} kicker="TERUS..." color={K.orange} lines={[["Oles"], [{ i: "tebal-tebal?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="tipis aja cukup!" bg={["#FFE0CC", LT.peach]} ray={["#FFB894", "#FFCBB0"]} dot={K.pink} />
  </AbsoluteFill>
);

// ================================================================== 4. AKIBAT: jari ditarik, krim molor lengket + balapan TEBAL vs TIPIS finis bareng
export const Akibat: React.FC<P> = ({ t }) => {
  const lift = ip(t, [EV.kebanyakan, EV.lengket + 0.3], [0, 1], E.io);
  const race = ip(t, [EV.hasilnya - 0.1, EV.cepet2 + 0.5], [0, 1], E.io);
  const sticky = spr(t, EV.lengket, 9, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* krim lengket */}
        <Card x={90} y={600} w={840} h={290} r={30} fill={K.white} />
        <rect x={90} y={600} width={840} height={290} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
        <path d="M110 840 Q510 800 910 840 L910 870 Q510 890 110 870 Z" fill={SKIN.base} />
        <ellipse cx={510} cy={830} rx={240} ry={34} fill="#FFFDF9" stroke={K.ink} strokeWidth={4} />
        {Array.from({ length: 5 }, (_, k) => {
          const x0 = 430 + k * 40;
          const yT = 830 - lift * 140;
          const wob = Math.sin(t * 6 + k) * 6 * lift;
          const th = Math.max(2, 10 - lift * 7);
          return <path key={k} d={`M${x0} 826 C ${x0 + wob} ${780 - lift * 40}, ${x0 + 20 - wob} ${yT + 30}, ${470 + k * 20} ${yT}`} fill="none" stroke="#FFF6EA" strokeWidth={th + 4} strokeLinecap="round" />;
        })}
        {Array.from({ length: 5 }, (_, k) => {
          const x0 = 430 + k * 40;
          const yT = 830 - lift * 140;
          const wob = Math.sin(t * 6 + k) * 6 * lift;
          return <path key={k} d={`M${x0} 826 C ${x0 + wob} ${780 - lift * 40}, ${x0 + 20 - wob} ${yT + 30}, ${470 + k * 20} ${yT}`} fill="none" stroke={K.ink} strokeWidth={1.5} opacity={0.35} />;
        })}
        <clipPath id="ltfing">
          <rect x={90} y={600} width={840} height={290} rx={30} />
        </clipPath>
        <g clipPath="url(#ltfing)">
          <g transform={`translate(520 ${800 - lift * 140})`}>
            <rect x={-46} y={-260} width={92} height={300} rx={46} fill={SKIN.base} stroke={K.ink} strokeWidth={6} />
            <rect x={-28} y={-20} width={56} height={46} rx={20} fill="#FFE6DA" stroke={K.ink} strokeWidth={3} opacity={0.9} />
            <path d="M-26 -90 Q0 -80 26 -90 M-22 -76 Q0 -68 22 -76" fill="none" stroke={K.ink} strokeWidth={3} opacity={0.45} />
            <ellipse cx={0} cy={30} rx={34} ry={10} fill="#FFFDF9" opacity={0.95} />
          </g>
        </g>
        {sticky > 0.01 ? (
          <g transform={`translate(780 700) scale(${sticky}) rotate(6)`}>
            <rect x={-110} y={-36} width={220} height={72} rx={36} fill={K.ink} transform="translate(0 6)" />
            <rect x={-110} y={-36} width={220} height={72} rx={36} fill={LT.peach} stroke={K.ink} strokeWidth={5} />
            <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
              LENGKET
            </text>
          </g>
        ) : null}
        {/* balapan */}
        {[
          { l: "TEBAL", c: LT.peach, wob: 0.03 },
          { l: "TIPIS", c: LT.mint, wob: -0.03 },
        ].map((r, k) => {
          const y = 960 + k * 110;
          const v = Math.min(1, race * (1 + r.wob * Math.sin(race * Math.PI * 3)));
          const X0 = 250, X1 = 830;
          return (
            <g key={k} opacity={ip(t, [EV.hasilnya - 0.3, EV.hasilnya], [0, 1])}>
              <text x={110} y={y + 12} fontFamily={SANS} fontWeight={900} fontSize={30} fill={r.c}>
                {r.l}
              </text>
              <rect x={X0} y={y - 22} width={X1 - X0} height={44} rx={22} fill={K.white} stroke={K.ink} strokeWidth={4} />
              <rect x={X0 + 6} y={y - 16} width={Math.max(0, (X1 - X0 - 12) * v)} height={32} rx={16} fill={r.c} />
              <g transform={`translate(${X0 + 6 + (X1 - X0 - 12) * v} ${y})`}>
                <circle r={26} fill={r.c} stroke={K.ink} strokeWidth={4} />
                <ellipse rx={k ? 14 : 18} ry={k ? 4 : 12} fill="#fff" />
              </g>
            </g>
          );
        })}
        <g opacity={ip(t, [EV.hasilnya - 0.3, EV.hasilnya], [0, 1])}>
          <path d="M860 920 L860 1110" stroke={K.ink} strokeWidth={6} />
          {Array.from({ length: 4 }, (_, r) =>
            Array.from({ length: 2 }, (_, c) => <rect key={`${r}${c}`} x={860 + c * 22} y={920 + r * 22} width={22} height={22} fill={(r + c) % 2 ? K.ink : "#fff"} stroke={K.ink} strokeWidth={2} />),
          )}
        </g>
        <Pill t={t} t0={EV.cepet2} x={540} y={1190} text="SAMPAI BARENG" bg={K.ink} rot={-2} size={26} />
        <text x={110} y={1225} fontFamily={SANS} fontWeight={600} fontSize={20} fill={K.ink2} opacity={0.8}>
          *ilustrasi
        </text>
      </Stage2>
      <Title2 t={t} t0={ST.akibat - 0.05} kicker="KEBANYAKAN" color={K.red} hl={K.pink2} lines={[["Cuma"], [{ i: "bikin lengket" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. SEBAB
const causeArt = (i: number, a: number, t: number) => {
  if (i === 0) {
    // kalender bolong-bolong: hari tercentang, ada yang kosong berkedip
    const miss = [2, 4, 5];
    return (
      <g>
        {Array.from({ length: 7 }, (_, d) => {
          const x = -96 + d * 32;
          const p = ip(a, [d * 0.07, d * 0.07 + 0.15], [0, 1]);
          const m = miss.includes(d);
          return (
            <g key={d} transform={`translate(${x} 0) scale(${p})`}>
              <rect x={-13} y={-20} width={26} height={40} rx={6} fill={m ? "#FFE3E8" : LT.mint2} stroke={K.ink} strokeWidth={2.5} />
              {m ? (
                <path d="M-6 -6 L6 6 M6 -6 L-6 6" stroke={K.red} strokeWidth={4} strokeLinecap="round" opacity={0.5 + 0.5 * Math.sin(t * 8 + d)} />
              ) : (
                <path d="M-6 0 L-2 5 L7 -6" fill="none" stroke={LT.mint} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
              )}
            </g>
          );
        })}
        <text y={50} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={18} fill={K.ink2}>
          4 dari 7 hari
        </text>
      </g>
    );
  }
  if (i === 1) {
    // kulit kering pecah-pecah: tetes lotion cuma menggenang di atas
    return (
      <g>
        <rect x={-120} y={10} width={240} height={80} fill="#E9C2A4" />
        <path d="M-120 10 L120 10" stroke={K.ink} strokeWidth={4} />
        {[-90, -40, 10, 60].map((x, k) => (
          <path key={k} d={`M${x} 10 l10 22 l-8 18 l12 16`} fill="none" stroke="#B98A6A" strokeWidth={3} />
        ))}
        {[-60, 0, 60].map((x, k) => {
          const ph = (t * 0.9 + k * 0.3) % 1;
          return (
            <g key={k} transform={`translate(${x + Math.sin(t * 3 + k) * 6} ${-6 - Math.max(0, 0.4 - ph) * 60})`}>
              <ellipse rx={16} ry={11} fill="#FFFDF9" stroke={K.ink} strokeWidth={3} />
              <ellipse cx={-4} cy={-3} rx={5} ry={3} fill="#fff" />
            </g>
          );
        })}
        <g transform="translate(80 -48)">
          <circle r={18} fill="#FFE3E8" stroke={K.ink} strokeWidth={3} />
          <path d="M-4 -8 Q4 0 -4 8" fill="none" stroke={K.red} strokeWidth={3} />
        </g>
      </g>
    );
  }
  // progres malam naik, siang turun lagi (tanpa sunscreen)
  const cyc = (t * 0.45) % 1;
  const day = cyc > 0.5;
  const v = day ? 0.8 - ip(cyc, [0.55, 0.85], [0, 0.55]) : ip(cyc, [0.05, 0.45], [0.25, 0.8]);
  return (
    <g>
      <g transform="translate(-70 -32)">{day ? <Sun t={t} s={0.36} /> : <Moon s={0.36} bg={LT.peach2} />}</g>
      <rect x={-20} y={-56} width={30} height={112} rx={12} fill="#fff" stroke={K.ink} strokeWidth={3} />
      <rect x={-15} y={50 - v * 100} width={20} height={v * 100} rx={8} fill={day ? K.red : LT.mint} />
      <path d={day ? "M40 -20 L40 30 M28 18 L40 30 L52 18" : "M40 30 L40 -20 M28 -8 L40 -20 L52 -8"} fill="none" stroke={day ? K.red : LT.mint} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
    </g>
  );
};

export const Sebab: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <CauseCards
        t={t}
        end={ST.cara}
        st={ST.sebab}
        id="lt"
        color={LT.peach}
        hot="HAMPIR SEMUA!"
        art={causeArt}
        items={[
          { t0: EV.open1, a: "Pakainya bolong-bolong", b: "padahal butuh rutin berminggu-minggu", c: LT.mint2 },
          { t0: EV.open2, a: "Dipakai pas kulit kering", b: "bukan habis mandi", c: "#FBE8DA" },
          { t0: EV.open3, a: "Siang tanpa sunscreen", b: "jadi gelap lagi", c: "#FFF1C9" },
        ]}
      />
    </Stage2>
    <Title2 t={t} t0={ST.sebab - 0.05} kicker="KESALAHAN" color={LT.peach} hl={LT.peach2} lines={[["3", "kesalahan"], [{ i: "pakai lotion" }]]} />
  </AbsoluteFill>
);

// ================================================================== 6. CARA: tipis di kulit lembap → streak 7 hari → siluet badan disunscreen
export const Cara: React.FC<P> = ({ t }) => {
  const b1 = EV.pakai_rutin - 0.1, b2 = EV.pagi - 0.1;
  const step = t < b1 ? 0 : t < b2 ? 1 : 2;
  const w0 = win(t, ST.cara, b1 + 0.05), w1 = win(t, b1, b2 + 0.05), w2 = win(t, b2, 99);
  // 1
  const thin = ip(t, [EV.tipis - 0.1, EV.tipis + 0.8], [0, 1], E.io);
  const drops = ip(t, [EV.mandi2 - 0.2, EV.mandi2 + 0.3], [0, 1]);
  const seal = ip(t, [EV.lembap - 0.2, EV.lembap + 0.4], [0, 1], E.io);
  // 2
  const days = ["SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN"];
  const dayP = (d: number) => spr(t, b1 + 0.2 + d * 0.16, 9, 240);
  const streak = Math.min(7, Math.max(0, Math.floor((t - b1 - 0.2) / 0.16) + 1));
  // 3
  const ga = ip(t, [EV.tangan - 0.1, EV.tangan + 0.4], [0, 1]);
  const gl = ip(t, [EV.kaki - 0.1, EV.kaki + 0.4], [0, 1]);
  const sunIn = spr(t, EV.pagi - 0.1, 12, 150);
  const ss = spr(t, EV.sunscreen2, 10, 200);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* 1. TIPIS di kulit lembap */}
        {w0 > 0.01 ? (
          <g opacity={w0}>
            <Card x={90} y={620} w={840} h={470} r={34} fill={K.white} />
            <rect x={90} y={620} width={840} height={470} rx={34} fill="none" stroke={K.ink} strokeWidth={4} />
            {/* penampang */}
            <clipPath id="ltc1">
              <rect x={90} y={620} width={840} height={470} rx={34} />
            </clipPath>
            <g clipPath="url(#ltc1)">
              <rect x={90} y={900} width={840} height={200} fill={SKIN.light} />
              <rect x={90} y={990} width={840} height={110} fill="#F6B6A4" />
              <path d={`M90 900 ${Array.from({ length: 10 }, (_, i) => `Q${90 + i * 84 + 42} 888 ${90 + (i + 1) * 84} 900`).join(" ")}`} fill="none" stroke={SKIN.line} strokeWidth={4} />
              {/* tetes air (habis mandi) */}
              {Array.from({ length: 9 }, (_, k) => {
                const x = 140 + k * 90 + (k % 2) * 20;
                const p = spr(t, EV.mandi2 - 0.2 + k * 0.05, 10, 220);
                const sink = seal * 18;
                return (
                  <g key={k} transform={`translate(${x} ${868 + sink}) scale(${1.5 * p * (1 - seal * 0.3)})`} opacity={drops}>
                    <path d="M0 -24 Q16 -2 0 10 Q-16 -2 0 -24 Z" fill="#9EE3F5" stroke={K.ink} strokeWidth={3} />
                    <ellipse cx={-4} cy={-6} rx={3} ry={5} fill="#fff" />
                  </g>
                );
              })}
              {/* lapisan lotion tipis menyebar dari kiri */}
              <rect x={90} y={858} width={840 * thin} height={36} fill="#FFFDF9" opacity={0.55} />
              <rect x={90} y={858} width={840 * thin} height={36} fill="none" stroke={LT.peach} strokeWidth={3} strokeDasharray="10 8" />
              {/* tangan meratakan */}
              {thin > 0 && thin < 1 ? (
                <g transform={`translate(${90 + 840 * thin} 850)`}>
                  <ellipse rx={56} ry={30} fill={SKIN.base} stroke={K.ink} strokeWidth={5} />
                </g>
              ) : null}
              {/* uap / handuk */}
              <g transform="translate(220 720)">
                <rect x={-90} y={-40} width={180} height={80} rx={18} fill={LT.mint2} stroke={K.ink} strokeWidth={4} />
                {[-50, -20, 10, 40].map((x) => (
                  <path key={x} d={`M${x} -40 L${x} 40`} stroke="#fff" strokeWidth={8} opacity={0.6} />
                ))}
                <text y={80} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={K.ink2}>
                  habis mandi
                </text>
              </g>
            </g>
            <g opacity={drops}>
              <text x={610} y={808} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={LT.mint}>
                kulit masih agak lembap
              </text>
            </g>
            {/* ukuran: tipis */}
            <g transform="translate(700 700)">
              <text x={-30} y={-40} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={K.ink2}>
                takaran
              </text>
              <ellipse cx={-30} cy={10} rx={30} ry={22} fill="#FFFDF9" stroke={K.ink} strokeWidth={4} />
              <text x={30} y={20} fontFamily={SANS} fontWeight={900} fontSize={34} fill={LT.peach}>
                TIPIS
              </text>
            </g>
            <Pill t={t} t0={EV.lembap} x={680} y={1040} text="KUNCI LEMBAPNYA" bg={LT.mint} rot={-3} size={26} />
          </g>
        ) : null}
        {/* 2. RUTIN tiap hari: streak */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <g transform="translate(510 760)">
              <path d="M0 -90 C 50 -40, 70 0, 40 50 C 20 80, -20 80, -40 50 C -70 10, -30 -20, -10 -40 C -10 -10, 10 0, 20 -10 C 30 -40, 10 -60, 0 -90 Z" fill={K.orange} stroke={K.ink} strokeWidth={6} transform={`scale(${1 + 0.06 * Math.sin(t * 10)})`} />
              <path d="M0 -20 C 20 0, 24 20, 10 40 C 0 50, -14 46, -18 30 C -22 14, -6 6, 0 -20 Z" fill={K.yellow} />
              <text x={150} y={20} fontFamily={SANS} fontWeight={900} fontSize={78} fill={K.ink}>
                {streak}
              </text>
              <text x={150} y={56} fontFamily={SANS} fontWeight={800} fontSize={24} fill={K.ink2}>
                hari berturut
              </text>
            </g>
            {days.map((d, i) => {
              const x = 150 + i * 120;
              const p = dayP(i);
              return (
                <g key={i} transform={`translate(${x} 1000)`}>
                  <rect x={-50} y={-70} width={100} height={140} rx={22} fill={p > 0.5 ? LT.mint : K.white} stroke={K.ink} strokeWidth={4} />
                  <text y={-30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={p > 0.5 ? "#fff" : K.ink2}>
                    {d}
                  </text>
                  <g transform={`translate(0 18) scale(${p})`}>
                    <circle r={26} fill="#fff" />
                    <path d="M-12 0 L-3 9 L13 -9" fill="none" stroke={LT.mint} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
                  </g>
                </g>
              );
            })}
            <Pill t={t} t0={EV.hari} x={510} y={1150} text="TIAP HARI" bg={K.orange} rot={-2} size={28} />
          </g>
        ) : null}
        {/* 3. SUNSCREEN di tangan & kaki */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <g transform={`translate(820 ${700 + (1 - sunIn) * 100})`} opacity={sunIn}>
              <Sun t={t} s={0.9} />
            </g>
            <g transform="translate(430 858) scale(0.78)">
              <Body t={t} glowA={ga} glowL={gl} />
            </g>
            {/* tube sunscreen */}
            <g transform={`translate(800 1020) rotate(${-20 + Math.sin(t * 4) * 4}) scale(${ss * 0.75})`}>
              <Tube level={0.8} c={K.yellow} />
            </g>
            <Pill t={t} t0={EV.tangan} x={180} y={760} text="TANGAN" bg={LT.sun} fg={K.ink} rot={-5} size={26} />
            <Pill t={t} t0={EV.kaki} x={210} y={1110} text="KAKI" bg={LT.sun} fg={K.ink} rot={4} size={26} />
          </g>
        ) : null}
        <Tracker t={t} t0={ST.cara} labels={["TIPIS & LEMBAP", "RUTIN", "SUNSCREEN PAGI"]} step={step} color={LT.peach} />
      </Stage2>
      <Title2 t={t} t0={ST.cara - 0.05} kicker="SOLUSINYA" color={LT.mint} hl={LT.mint2} lines={[["Pakai", "yang"], [{ i: "benar" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. BERTAHAP + stop kalau perih/gatal
export const Bertahap: React.FC<P> = ({ t }) => {
  const walk = ip(t, [EV.bertahap - 0.3, EV.kalau], [0, 1], E.io);
  const warn = spr(t, EV.perih - 0.1, 11, 190);
  const pause = spr(t, EV.stop - 0.05, 9, 240);
  const steps = 6;
  const cols = ["#C9906E", "#CC9472", "#D09A78", "#D4A07F", "#D8A787", "#DCAE8F"];
  return (
    <AbsoluteFill>
      <Stage2>
        {/* tangga minggu */}
        <g opacity={1 - warn * 0.65}>
          {cols.map((c, i) => {
            const x = 140 + i * 130, y = 1080 - i * 60;
            const p = spr(t, ST.bertahap + 0.1 + i * 0.08, 12, 180);
            return (
              <g key={i} transform={`translate(0 ${(1 - p) * 60})`} opacity={p}>
                <rect x={x - 55} y={y - 40} width={110} height={1150 - y + 40} rx={16} fill={K.white} stroke={K.ink} strokeWidth={4} />
                <rect x={x - 40} y={y - 26} width={80} height={52} rx={12} fill={c} />
                <text x={x} y={y + 64} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={20} fill={K.ink2}>
                  mg {i + 1}
                </text>
              </g>
            );
          })}
          {(() => {
            const u = walk * (steps - 1);
            const i0 = Math.floor(u), f = u - i0;
            const x = 140 + (i0 + f) * 130;
            const y = 1080 - (i0 + f) * 60 - 100 - Math.sin(f * Math.PI) * 30;
            return (
              <g transform={`translate(${x} ${y})`}>
                <circle r={30} fill={LT.mint} stroke={K.ink} strokeWidth={5} />
                <circle cx={-9} cy={-4} r={4} fill={K.ink} />
                <circle cx={9} cy={-4} r={4} fill={K.ink} />
                <path d="M-8 10 Q0 16 8 10" fill="none" stroke={K.ink} strokeWidth={3} strokeLinecap="round" />
              </g>
            );
          })()}
          <text x={130} y={1210} fontFamily={SANS} fontWeight={600} fontSize={20} fill={K.ink2} opacity={0.8}>
            *ilustrasi, hasil tiap orang beda
          </text>
        </g>
        <g opacity={1 - warn}>
          <Pill t={t} t0={EV.bertahap} x={300} y={680} text="PELAN TAPI PASTI" bg={LT.mint} rot={-4} size={26} />
        </g>
        {/* peringatan */}
        {warn > 0.01 ? (
          <g transform={`translate(510 ${860 + (1 - warn) * 500})`}>
            <rect x={-360} y={-170} width={720} height={340} rx={36} fill={K.ink} transform="translate(0 10)" />
            <rect x={-360} y={-170} width={720} height={340} rx={36} fill={K.white} stroke={K.ink} strokeWidth={6} />
            <rect x={-360} y={-170} width={720} height={70} rx={36} fill={K.red} />
            <rect x={-360} y={-130} width={720} height={30} fill={K.red} />
            <text y={-122} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill="#fff" letterSpacing={2}>
              KALAU KULIT...
            </text>
            {[
              { l: "PERIH", t0: EV.perih, x: -170 },
              { l: "GATAL", t0: EV.gatal, x: 170 },
            ].map((c, k) => {
              const p = spr(t, c.t0, 9, 240);
              return (
                <g key={k} transform={`translate(${c.x} -20) scale(${p})`}>
                  <rect x={-130} y={-40} width={260} height={80} rx={40} fill={k ? K.purple : K.orange} stroke={K.ink} strokeWidth={4} />
                  <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill="#fff">
                    {c.l}
                  </text>
                </g>
              );
            })}
            <g transform={`translate(0 100) scale(${pause})`}>
              <rect x={-200} y={-42} width={400} height={84} rx={42} fill={K.red} stroke={K.ink} strokeWidth={5} />
              <rect x={-170} y={-20} width={12} height={40} rx={4} fill="#fff" />
              <rect x={-150} y={-20} width={12} height={40} rx={4} fill="#fff" />
              <text x={20} y={13} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill="#fff">
                STOP DULU
              </text>
            </g>
          </g>
        ) : null}
      </Stage2>
      <Title2 t={t} t0={ST.bertahap - 0.05} kicker="INGAT" color={LT.mint} hl={LT.mint2} lines={[["Hasilnya"], [{ i: "bertahap" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA: tim pagi vs tim malam
export const Cta: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Poll
        t={t}
        kamu={EV.kamu_tim}
        atau={EV.atau}
        komen={EV.komen}
        color={LT.peach}
        a={{ name: "PAGI", c: LT.sun, bg: "#FFF1C9", t0: EV.pagi2, art: (tt) => <g transform="translate(0 10)"><Sun t={tt} s={1.1} /></g> }}
        b={{ name: "MALAM", c: K.purple, bg: "#E4DEFF", t0: EV.malam, art: (tt) => <g transform={`translate(0 10) rotate(${Math.sin(tt * 2) * 8})`}><Moon s={1.2} bg="#E4DEFF" /></g> }}
      />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU?" color={LT.peach} hl={LT.peach2} lines={[["Lotion", { i: "pagi" }], ["atau", { i: "malam?" }]]} />
  </AbsoluteFill>
);
