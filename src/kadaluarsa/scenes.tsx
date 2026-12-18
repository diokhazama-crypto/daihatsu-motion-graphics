// "MAKEUP KEDALUWARSA" — adegan. Sari: bathrobe di meja rias, blus rapi, kaos rumah, piyama, cardigan.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../kadaluarsa.json";
import { E, K, SANS, SERIF, Spark, Stage2, Title2, ip, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Sari, Tag, shade } from "../sari/Sari";
import { Calendar, Magnifier } from "../sari/props";
import { StepHead, StepStrip, span } from "../sari/flow";

type P = { t: number };
/** satu baju utama untuk seluruh video (aturan: tiap video beda baju, bukan tiap adegan) */
const OUTFIT = { outfit: "cardigan", top: "#F2B8C6" } as const;
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export const KD = { berry: "#C2407A", rosegold: "#E8A48A", plum: "#5B2A55", gold: "#F2B84B", sage: "#8FBF9F", bact: "#9C7BFF" };
const INK = K.ink;
const bob = (t: number, k = 1) => Math.sin(t * 2.2 * k) * 5;

// ------------------------------------------------------------------ props
/** maskara: tabung + tutup/wand; old = 0..1 gumpalan kering */
const Mascara: React.FC<{ t: number; open?: number; old?: number; s?: number; c?: string }> = ({ t, open = 0, old = 0, s = 1, c = "#2B1D3A" }) => (
  <g transform={`scale(${s})`}>
    {/* tabung */}
    <rect x={-30} y={-10} width={60} height={190} rx={22} fill={INK} transform="translate(0 6)" />
    <rect x={-30} y={-10} width={60} height={190} rx={22} fill={c} stroke={INK} strokeWidth={5} />
    <rect x={-20} y={10} width={10} height={150} rx={5} fill="#fff" opacity={0.22} />
    <rect x={-30} y={60} width={60} height={46} fill={KD.rosegold} stroke={INK} strokeWidth={4} />
    <text y={90} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={15} fill={INK}>
      LASH
    </text>
    {/* tutup + wand terangkat */}
    <g transform={`translate(${open * 70} ${-open * 150}) rotate(${open * 24})`}>
      {open > 0.05 ? (
        <g>
          <rect x={-4} y={-6} width={8} height={120} fill="#3A3A44" transform="translate(0 0)" />
          {/* sikat */}
          <g transform="translate(0 116)">
            <rect x={-12} y={0} width={24} height={64} rx={12} fill="#1A1420" stroke={INK} strokeWidth={3} />
            {Array.from({ length: 7 }, (_, i) => (
              <path key={i} d={`M-18 ${6 + i * 9} L18 ${6 + i * 9}`} stroke="#1A1420" strokeWidth={4} strokeLinecap="round" />
            ))}
            {/* gumpalan kering */}
            {[[-16, 14], [14, 30], [-12, 46], [16, 56]].map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r={7 * old} fill="#4A3B3A" stroke={INK} strokeWidth={2} />
            ))}
          </g>
        </g>
      ) : null}
      <rect x={-26} y={-60} width={52} height={70} rx={14} fill={INK} transform="translate(0 5)" />
      <rect x={-26} y={-60} width={52} height={70} rx={14} fill={KD.rosegold} stroke={INK} strokeWidth={5} />
      <rect x={-16} y={-50} width={8} height={50} rx={4} fill="#fff" opacity={0.5} />
    </g>
    {/* kerak di leher tabung */}
    {old > 0.05 ? [[-18, -8], [0, -12], [16, -6]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={6 * old} fill="#5A4A48" stroke={INK} strokeWidth={2} />) : null}
  </g>
);

const Lipstick: React.FC<{ s?: number; c?: string; up?: number }> = ({ s = 1, c = KD.berry, up = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d={`M-22 ${-20 - 40 * up} L-22 ${-60 - 40 * up} Q0 ${-96 - 40 * up} 22 ${-70 - 40 * up} L22 ${-20 - 40 * up} Z`} fill={c} stroke={INK} strokeWidth={4} transform={`translate(0 ${40 * up})`} />
    <rect x={-26} y={-24} width={52} height={40} rx={4} fill={KD.gold} stroke={INK} strokeWidth={4} />
    <rect x={-32} y={14} width={64} height={110} rx={10} fill={INK} transform="translate(0 5)" />
    <rect x={-32} y={14} width={64} height={110} rx={10} fill="#3A2440" stroke={INK} strokeWidth={4} />
    <rect x={-22} y={24} width={8} height={90} rx={4} fill="#fff" opacity={0.25} />
  </g>
);

const Eyeliner: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s}) rotate(-10)`}>
    <rect x={-16} y={-100} width={32} height={200} rx={14} fill={INK} transform="translate(0 5)" />
    <rect x={-16} y={-30} width={32} height={130} rx={12} fill="#2B2B38" stroke={INK} strokeWidth={4} />
    <rect x={-16} y={-100} width={32} height={74} rx={12} fill={KD.gold} stroke={INK} strokeWidth={4} />
    <rect x={-8} y={-20} width={6} height={110} rx={3} fill="#fff" opacity={0.25} />
  </g>
);

const Compact: React.FC<{ s?: number; c?: string; open?: number }> = ({ s = 1, c = "#F2C2A6", open = 1 }) => (
  <g transform={`scale(${s})`}>
    <ellipse cy={10} rx={90} ry={34} fill={INK} />
    <ellipse rx={90} ry={34} fill="#F7E1E8" stroke={INK} strokeWidth={4} />
    <ellipse rx={68} ry={24} fill={c} stroke={INK} strokeWidth={3} />
    <g transform={`translate(0 -4) rotate(${-open * 0}) scale(1 ${1 - open * 1.9})`}>
      <ellipse rx={90} ry={34} fill="#F7E1E8" stroke={INK} strokeWidth={4} opacity={open > 0.5 ? 0 : 1} />
    </g>
  </g>
);

/** simbol PAO (wadah terbuka + angka) */
const PAO: React.FC<{ n?: string; s?: number; p?: number }> = ({ n = "12M", s = 1, p = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d="M-80 -10 L-70 80 Q-68 92 -56 92 L56 92 Q68 92 70 80 L80 -10 Z" fill="#fff" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <g transform={`translate(-80 -10) rotate(${-34 * p})`}>
      <path d="M0 0 L160 0 L160 -24 Q160 -32 152 -32 L8 -32 Q0 -32 0 -24 Z" fill="#fff" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    </g>
    <text y={62} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={INK}>
      {n}
    </text>
  </g>
);

/** kotak kemasan dengan EXP */
const Box: React.FC<{ s?: number; open?: number; hl?: number }> = ({ s = 1, open = 0, hl = 0 }) => (
  <g transform={`scale(${s})`}>
    <rect x={-110} y={-140} width={220} height={280} rx={10} fill={INK} transform="translate(0 7)" />
    <rect x={-110} y={-140} width={220} height={280} rx={10} fill="#FBE6EF" stroke={INK} strokeWidth={5} />
    <rect x={-110} y={-80} width={220} height={60} fill={KD.berry} />
    <text y={-40} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={34} fill="#fff">
      lash
    </text>
    <path d="M-80 20 L80 20 M-80 44 L40 44" stroke="#E0B8C8" strokeWidth={8} strokeLinecap="round" />
    <g transform="translate(0 96)">
      <rect x={-90} y={-26} width={180} height={52} rx={10} fill={hl > 0 ? "#FFF3A6" : "#fff"} stroke={hl > 0 ? K.red : INK} strokeWidth={hl > 0 ? 6 : 4} />
      <text y={10} textAnchor="middle" fontFamily="monospace" fontWeight={900} fontSize={24} fill={INK}>
        EXP 12/2028
      </text>
    </g>
    {/* tutup atas membuka */}
    <g transform={`translate(-110 -140) rotate(${-open * 120})`}>
      <rect x={0} y={-30} width={220} height={30} rx={6} fill="#F3CFDD" stroke={INK} strokeWidth={5} />
    </g>
  </g>
);

/** bakteri lucu: kapsul mulus + kaki silia */
const Bact: React.FC<{ x: number; y: number; s: number; t: number; i: number; c?: string }> = ({ x, y, s, t, i, c = KD.bact }) =>
  s <= 0.01 ? null : (
    <g transform={`translate(${x + Math.sin(t * 3 + i * 1.7) * 7} ${y + Math.cos(t * 2.4 + i) * 7}) rotate(${(i * 47) % 180 + Math.sin(t * 2 + i) * 10}) scale(${s})`}>
      {Array.from({ length: 6 }, (_, k) => (
        <path key={k} d={`M${-26 + k * 10} -18 q${Math.sin(t * 8 + k) * 4} -10 0 -16`} fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />
      ))}
      <rect x={-34} y={-20} width={68} height={40} rx={20} fill={c} stroke={INK} strokeWidth={4} />
      <rect x={-24} y={-14} width={20} height={8} rx={4} fill="#fff" opacity={0.5} />
      <circle cx={-8} cy={2} r={4} fill={INK} />
      <circle cx={10} cy={2} r={4} fill={INK} />
      <path d="M-4 10 Q1 14 6 10" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />
    </g>
  );

const Bin: React.FC<{ s?: number; lid?: number }> = ({ s = 1, lid = 0 }) => (
  <g transform={`scale(${s})`}>
    <path d="M-80 -60 L-66 110 Q-64 124 -50 124 L50 124 Q64 124 66 110 L80 -60 Z" fill={INK} transform="translate(0 7)" />
    <path d="M-80 -60 L-66 110 Q-64 124 -50 124 L50 124 Q64 124 66 110 L80 -60 Z" fill="#9ED3B4" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    {[-36, 0, 36].map((x) => <path key={x} d={`M${x} -30 L${x * 0.9} 96`} stroke={shade("#9ED3B4", -0.2)} strokeWidth={8} strokeLinecap="round" />)}
    <g transform={`translate(-90 -64) rotate(${-lid * 60})`}>
      <rect x={0} y={-22} width={180} height={24} rx={10} fill="#7FC29C" stroke={INK} strokeWidth={5} />
      <rect x={70} y={-38} width={40} height={18} rx={8} fill="#7FC29C" stroke={INK} strokeWidth={4} />
    </g>
  </g>
);

const PriceTag: React.FC<{ s?: number; text?: string }> = ({ s = 1, text = "MAHAL!" }) => (
  <g transform={`scale(${s})`}>
    <path d="M-90 -40 L60 -40 L100 0 L60 40 L-90 40 Q-100 40 -100 30 L-100 -30 Q-100 -40 -90 -40 Z" fill={INK} transform="translate(0 6)" />
    <path d="M-90 -40 L60 -40 L100 0 L60 40 L-90 40 Q-100 40 -100 30 L-100 -30 Q-100 -40 -90 -40 Z" fill={KD.gold} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <circle cx={64} cy={0} r={8} fill="#fff" stroke={INK} strokeWidth={4} />
    <text x={-20} y={11} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={INK}>
      {text}
    </text>
  </g>
);

/** mata close-up; red = 0..1 iritasi */
const EyeClose: React.FC<{ t: number; red?: number; s?: number }> = ({ t, red = 0, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d="M-150 0 Q0 -110 150 0 Q0 110 -150 0 Z" fill="#F6D2BA" stroke={INK} strokeWidth={6} />
    <path d="M-120 0 Q0 -76 120 0 Q0 76 -120 0 Z" fill="#fff" stroke={INK} strokeWidth={4} />
    {red > 0 ? (
      <g opacity={red} stroke="#E8475E" strokeWidth={3} fill="none" strokeLinecap="round">
        <path d="M-110 4 Q-80 -6 -60 4 M-100 -14 Q-80 -24 -66 -16 M110 0 Q84 -10 64 2 M100 18 Q80 10 66 18" />
        <path d="M-120 0 Q0 -76 120 0 Q0 76 -120 0 Z" fill="#FF8A9A" stroke="none" opacity={0.25} />
      </g>
    ) : null}
    <circle r={48} fill="#6A4030" stroke={INK} strokeWidth={4} />
    <circle r={22} fill={INK} />
    <circle cx={-16} cy={-18} r={10} fill="#fff" />
    {/* bulu mata */}
    {Array.from({ length: 7 }, (_, i) => {
      const a = -0.9 + i * 0.3;
      const x = Math.sin(a) * 130, y = -Math.cos(a) * 56 - 4;
      return <path key={i} d={`M${x} ${y} q${x * 0.12} -22 ${x * 0.2} -30`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
    })}
    {/* air mata */}
    {red > 0.5 ? <path d={`M120 20 q8 ${14 + 10 * Math.sin(t * 4)} 0 24 q-8 -10 0 -24 Z`} fill="#9CD7FF" stroke={INK} strokeWidth={3} /> : null}
  </g>
);

const Title: React.FC<{ t: number; t0: number; kicker: string; a: string; b: string; c?: string }> = ({ t, t0, kicker, a, b, c = KD.berry }) => (
  <Title2 t={t} t0={t0} kicker={kicker} lines={[[a], [{ i: b }]]} color={c} hl="#FFE2EC" />
);

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const open = ip(t, [EV.masih - 0.1, EV.masih + 0.5], [0.55, 1], E.out);
  const exp = t < EV.ada ? "disgust" : t < EV.ketiga ? "shock" : "sneaky";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* meja rias: cermin bulat */}
        <g transform={`translate(700 ${860 + bob(t)})`}>
          <circle r={230} fill="#fff" stroke={INK} strokeWidth={6} />
          <circle r={206} fill="#F4E9F7" />
          <path d="M-140 -110 Q-60 -190 40 -190" fill="none" stroke="#fff" strokeWidth={18} strokeLinecap="round" opacity={0.8} />
          {/* maskara tua dengan wand bergumpal */}
          <g transform={`translate(-30 20) rotate(-8) scale(${spr(t, -1, 10, 200) * 0.95})`}>
            <Mascara t={t} open={open} old={1} />
          </g>
          {/* kalender setahun */}
          <g transform={`translate(150 -150) rotate(8) scale(${spr(t, EV.setahun - 0.2, 9, 240) * 0.55})`}>
            <Calendar title="DIBUKA" big="1 THN" c={KD.berry} />
          </g>
          {/* lalat-lalat bau */}
          {[0, 1, 2].map((i) => (
            <path key={i} d={`M${100 + i * 30} ${60 - i * 10} q10 -20 0 -40 q-10 -20 0 -40`} fill="none" stroke="#9BBF7A" strokeWidth={6} strokeLinecap="round" opacity={0.5 + 0.4 * Math.sin(t * 4 + i)} transform={`translate(0 ${-((t * 30 + i * 20) % 40)})`} />
          ))}
          <Tag x={-10} y={240} text="UDAH SETAHUN" bg={KD.berry} s={spr(t, EV.setahun, 9, 260)} rot={-3} />
        </g>
        {/* Sari bathrobe + handuk kepala, jijik */}
        <clipPath id="kdh">
          <rect x={0} y={560} width={1080} height={560} />
        </clipPath>
        <g clipPath="url(#kdh)">
          <g transform={`translate(240 ${890 + bob(t)}) scale(0.78) rotate(${Math.sin(t * 1.6) * 2})`}>
            <Sari t={t} o={OUTFIT} exp={exp} pose={t < EV.ada ? "nose" : "point"} />
          </g>
        </g>
        <Burst t={t} t0={EV.setahun} x={850} y={700} c={KD.gold} n={9} r={120} />
        <LockStrip t={t} hot={hot} color={KD.berry} title="3 TANDA" sub={["makeup harus dibuang", "no. 3 hampir semua nggak tahu"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={560} y={1078} text="Tebak tanda no. 3?" word="" line2="tulis tebakanmu di komen" color={KD.berry} tail="down" />
      </Stage2>
      <Title t={t} t0={-1} kicker="MASCARA UDAH SETAHUN" a="Masih kamu" b="pakai?" />
    </AbsoluteFill>
  );
};

// ================================================================== 2. PAKAI SAMPAI HABIS
export const Habis: React.FC<P> = ({ t }) => {
  const s0 = ST.habis;
  const scrape = Math.max(0, t - EV.sampai0);
  const level = ip(t, [EV.sampai0, EV.sayang], [0.35, 0.04]);
  const exp = t < EV.sayang ? "think" : t < EV.pernah - 0.05 ? "sad" : "shy";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* lipstik tinggal pangkal dikorek kuas */}
        <g transform={`translate(660 ${840 + bob(t)}) scale(${spr(t, s0 + 0.05, 10, 220) * 1.25})`}>
          <Lipstick up={level} />
          {scrape > 0 ? (
            <g transform={`translate(${30 + Math.sin(scrape * 14) * 14} ${-40 + Math.cos(scrape * 14) * 6}) rotate(-40)`}>
              <rect x={-4} y={-110} width={8} height={100} rx={4} fill="#C9A27A" stroke={INK} strokeWidth={3} />
              <path d="M-8 -10 L8 -10 L4 16 Q0 22 -4 16 Z" fill={KD.berry} stroke={INK} strokeWidth={3} />
            </g>
          ) : null}
        </g>
        {/* compact bedak habis tengahnya */}
        <g transform={`translate(860 ${1040 + bob(t, 1.2)}) scale(${spr(t, EV.habis - 0.1, 10, 220) * 0.8})`}>
          <Compact />
          <ellipse rx={30} ry={11} fill="#F7E1E8" stroke="#D9B5C2" strokeWidth={3} />
        </g>
        <g transform={`translate(860 ${650 + bob(t, 1.3)}) rotate(${10 + Math.sin(t * 3) * 4}) scale(${spr(t, EV.mahal - 0.1, 8, 300) * 0.9})`}>
          <PriceTag />
        </g>
        <g transform={`translate(230 ${920 + bob(t)}) scale(0.72) rotate(${Math.sin(t * 1.7) * 3})`}>
          <Sari t={t} o={OUTFIT} exp={exp} pose={t < EV.sayang ? "holdR" : t < EV.pernah - 0.05 ? "cheeks" : "mouth"} item={t < EV.sayang ? <g transform="scale(0.45)"><Lipstick up={level} /></g> : undefined} />
        </g>
        <Burst t={t} t0={EV.mahal} x={860} y={650} c={KD.gold} n={10} r={130} />
        <CommentSticker t={t} t0={EV.pernah - 0.05} x={560} y={1220} text="Kamu pernah juga?" word="PERNAH" color={KD.berry} rot={2} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KEBIASAAN" a="Dipakai" b="sampai habis" />
    </AbsoluteFill>
  );
};

export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bisa jadi sarang bakteri!" bg={["#FFE6EF", "#F07AA6"]} ray={["#FFC6DA", "#FFE0EA"]} dot={KD.berry} />
  </AbsoluteFill>
);

// ================================================================== 4. SARANG BAKTERI
export const Bakteri: React.FC<P> = ({ t }) => {
  const s0 = ST.bakteri;
  const zoom = ip(t, [s0, EV.sarang], [0.7, 1], E.out);
  const red = ip(t, [EV.mata - 0.1, EV.iritasi + 0.3], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* wand dalam kaca pembesar dengan koloni bakteri */}
        <g transform={`translate(430 ${820 + bob(t)}) scale(${zoom})`}>
          <Magnifier id="bkm" r={190}>
            <rect x={-200} y={-200} width={400} height={400} fill="#F8F0FF" />
            <g transform="rotate(-30) scale(2.4) translate(0 -150)">
              <Mascara t={t} open={1} old={1} />
            </g>
            {Array.from({ length: 9 }, (_, i) => (
              <Bact key={i} t={t} i={i} x={-120 + (i % 3) * 110} y={-110 + Math.floor(i / 3) * 100} s={spr(t, EV.bakteri - 0.1 + i * 0.07, 9, 260) * 0.9} c={i % 3 === 0 ? "#7FD3A8" : KD.bact} />
            ))}
          </Magnifier>
          <Tag x={0} y={-235} text="SARANG BAKTERI" bg={KD.bact} s={spr(t, EV.sarang, 9, 260)} rot={-3} />
        </g>
        {/* mata merah + jerawat */}
        <g transform={`translate(810 ${700 + bob(t, 1.2)}) scale(${spr(t, EV.mata - 0.2, 9, 240) * 0.62})`}>
          <rect x={-180} y={-110} width={360} height={220} rx={40} fill="#fff" stroke={INK} strokeWidth={6} />
          <EyeClose t={t} red={red} s={0.95} />
          <Tag x={0} y={140} text="IRITASI" bg={K.red} s={spr(t, EV.iritasi, 9, 260)} size={26} />
        </g>
        <g transform={`translate(840 ${1030 + bob(t)}) scale(0.46)`}>
          <Sari t={t} o={OUTFIT} exp={t < EV.jerawat ? "shock" : "cry"} pose={t < EV.mata ? "cheeks" : "facepalm"} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KENAPA?" a="Makeup lama =" b="sarang bakteri" />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: EXP vs SETELAH DIBUKA
export const Ternyata: React.FC<P> = ({ t }) => {
  const s0 = ST.ternyata;
  const open = ip(t, [EV.dibuka1 - 0.1, EV.dibuka1 + 0.4], [0, 1], E.out);
  const timer = ip(t, [EV.dibuka1 + 0.2, EN.ternyata], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* kotak dengan EXP */}
        <g transform={`translate(300 ${850 + bob(t)}) scale(${spr(t, s0 + 0.05, 10, 220) * 0.95})`}>
          <Box open={open} hl={ip(t, [EV.tanggal - 0.1, EV.tanggal], [0, 1])} />
          <Tag x={0} y={-200} text="BELUM DIBUKA" bg={KD.sage} s={spr(t, EV.belum - 0.05, 9, 260)} size={26} rot={-3} />
          {/* maskara keluar dari kotak */}
          <g transform={`translate(${open * 40} ${-open * 210}) rotate(${open * 14}) scale(${0.6 * Math.min(1, open * 1.5)})`}>
            <Mascara t={t} />
          </g>
        </g>
        {/* panah ke timer */}
        <g opacity={ip(t, [EV.begitu, EV.begitu + 0.3], [0, 1])}>
          <path d="M470 850 Q540 800 600 850" fill="none" stroke={INK} strokeWidth={8} strokeLinecap="round" strokeDasharray="14 10" strokeDashoffset={-t * 40} />
          <path d="M590 826 L606 852 L578 860" fill="none" stroke={INK} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
        </g>
        {/* timer mulai jalan */}
        <g transform={`translate(780 ${850 + bob(t, 1.2)}) scale(${spr(t, EV.begitu - 0.1, 9, 240)})`}>
          <circle r={150} fill={INK} transform="translate(0 8)" />
          <circle r={150} fill="#fff" stroke={INK} strokeWidth={6} />
          <circle r={124} fill="none" stroke="#F3E3EA" strokeWidth={22} />
          <circle r={124} fill="none" stroke={KD.berry} strokeWidth={22} strokeDasharray={`${779 * timer} 800`} transform="rotate(-90)" strokeLinecap="round" />
          <path d={`M0 0 L${Math.sin(timer * 12) * 80} ${-Math.cos(timer * 12) * 80}`} stroke={INK} strokeWidth={8} strokeLinecap="round" />
          <circle r={12} fill={INK} />
          <rect x={-24} y={-180} width={48} height={30} rx={8} fill={KD.rosegold} stroke={INK} strokeWidth={5} />
          <Tag x={0} y={190} text="HITUNGAN BEDA" bg={KD.berry} s={spr(t, EV.beda - 0.05, 9, 260)} size={26} rot={3} />
        </g>
        <g transform={`translate(540 ${1090 + bob(t)}) scale(0.4)`}>
          <Sari t={t} o={OUTFIT} exp={t < EV.begitu ? "think" : "shock"} pose={t < EV.begitu ? "pointL" : "pointR"} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERNYATA" a="EXP di kotak" b="= belum dibuka" />
    </AbsoluteFill>
  );
};

// ================================================================== 6. 3 TANDA
export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah, e = EN.langkah;
  const o = [EV.satu, EV.dua, EV.tiga];
  const w1 = span(t, s0 + 0.1, o[1] - 0.1), w2 = span(t, o[1] - 0.05, o[2] - 0.1), w3 = span(t, o[2] - 0.05, e + 0.5);
  const throwP = ip(t, [EV.buang - 0.1, EV.buang + 0.45], [0, 1], E.in);
  const cards = [
    { k: "BAU", t0: EV.bau, c: "#9BBF7A" },
    { k: "WARNA", t0: EV.warna, c: KD.berry },
    { k: "TEKSTUR", t0: EV.tekstur, c: KD.gold },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <StepHead t={t} t0={EV.satu + 0.05} n={1} text="CEK BAU, WARNA, TEKSTUR" color={KD.berry} />
            {cards.map((c, i) => {
              const p = spr(t, c.t0 - 0.1, 9, 240);
              const bad = t > EV.berubah;
              return (
                <g key={i} transform={`translate(${250 + i * 250} ${800 + Math.sin(t * 2.4 + i) * 6}) scale(${p})`}>
                  <rect x={-105} y={-110} width={210} height={220} rx={26} fill={INK} transform="translate(0 7)" />
                  <rect x={-105} y={-110} width={210} height={220} rx={26} fill="#fff" stroke={INK} strokeWidth={5} />
                  {i === 0 ? (
                    <g>
                      <path d="M-30 -40 Q-40 0 -20 20 Q0 34 20 20" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
                      {[0, 1, 2].map((k) => <path key={k} d={`M${20 + k * 22} ${-30} q8 -16 0 -32 q-8 -16 0 -32`} fill="none" stroke={c.c} strokeWidth={6} strokeLinecap="round" transform={`translate(0 ${-((t * 26 + k * 12) % 20)})`} opacity={0.8} />)}
                    </g>
                  ) : null}
                  {i === 1 ? (
                    <g>
                      <circle cx={-34} cy={-10} r={34} fill={KD.berry} stroke={INK} strokeWidth={4} />
                      <circle cx={34} cy={-10} r={34} fill={bad ? "#8E6A5A" : KD.berry} stroke={INK} strokeWidth={4} />
                      <path d="M-6 -10 L6 -10" stroke={INK} strokeWidth={5} />
                    </g>
                  ) : null}
                  {i === 2 ? (
                    <g>
                      <path d="M-60 0 Q-30 -30 0 0 Q30 30 60 0" fill="none" stroke={KD.gold} strokeWidth={16} strokeLinecap="round" />
                      {[[-40, 20], [0, -16], [36, 18]].map(([x, y], k) => <circle key={k} cx={x} cy={y} r={7} fill="#B58A3A" stroke={INK} strokeWidth={2} />)}
                    </g>
                  ) : null}
                  <text y={86} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={INK}>
                    {c.k}
                  </text>
                  {bad ? <circle cx={80} cy={-86} r={22} fill={K.red} stroke={INK} strokeWidth={4} /> : null}
                  {bad ? <text x={80} y={-78} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill="#fff">!</text> : null}
                </g>
              );
            })}
            {/* tong sampah + produk dilempar */}
            <g transform={`translate(800 ${1020 + bob(t)}) scale(${spr(t, EV.berubah, 9, 240) * 0.6})`}>
              <Bin lid={ip(t, [EV.buang - 0.4, EV.buang], [0, 1]) - ip(t, [EV.buang + 0.5, EV.buang + 0.8], [0, 1])} />
            </g>
            {throwP > 0 && throwP < 1 ? (
              <g transform={`translate(${380 + throwP * 420} ${980 - Math.sin(throwP * Math.PI) * 220 + throwP * 30}) rotate(${throwP * 540}) scale(0.4)`}>
                <Lipstick up={0.2} />
              </g>
            ) : null}
            <g transform={`translate(270 ${1030 + bob(t)}) scale(0.44)`}>
              <Sari t={t} o={OUTFIT} exp={t < EV.berubah ? "think" : t < EV.buang ? "disgust" : "proud"} pose={t < EV.berubah ? "nose" : "thumb"} />
            </g>
          </g>
        ) : null}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <StepHead t={t} t0={EV.dua + 0.05} n={2} text="MASCARA & EYELINER CAIR" color={KD.plum} />
            <g transform={`translate(330 ${860 + bob(t)}) rotate(-8) scale(${spr(t, EV.mascara2 - 0.1, 9, 240) * 0.9})`}>
              <Mascara t={t} open={ip(t, [EV.mascara2, EV.mascara2 + 0.4], [0, 0.8])} />
            </g>
            <g transform={`translate(500 ${880 + bob(t, 1.2)}) scale(${spr(t, EV.eyeliner - 0.1, 9, 240) * 1.1})`}>
              <Eyeliner />
            </g>
            <Tag x={420} y={1060} text="PALING CEPAT!" bg={K.red} s={spr(t, EV.cepat - 0.05, 9, 260)} size={26} rot={-3} />
            <g transform={`translate(790 ${830 + bob(t, 0.9)}) scale(${spr(t, EV.ganti - 0.1, 9, 240) * 0.85})`}>
              <Calendar title="GANTI TIAP" big="3 BLN" c={KD.plum} />
              <g transform={`translate(80 100) scale(${spr(t, EV.bulan, 9, 260)})`}>
                <circle r={34} fill={K.teal} stroke={INK} strokeWidth={4} />
                <path d="M-14 0 L-4 10 L16 -12" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
              </g>
            </g>
            <g transform={`translate(810 ${1070 + bob(t)}) scale(0.36)`}>
              <Sari t={t} o={OUTFIT} exp={t < EV.cepat ? "shock" : "happy"} pose={t < EV.cepat ? "cheeks" : "peace"} />
            </g>
          </g>
        ) : null}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <StepHead t={t} t0={EV.tiga + 0.05} n={3} text="CARI SIMBOL WADAH TERBUKA" color={KD.sage} />
            {/* botol foundation dengan simbol di belakang */}
            <g transform={`translate(330 ${860 + bob(t)}) scale(${spr(t, EV.gambar - 0.15, 9, 240)})`}>
              <rect x={-110} y={-150} width={220} height={300} rx={40} fill={INK} transform="translate(0 8)" />
              <rect x={-110} y={-150} width={220} height={300} rx={40} fill="#F2D1BC" stroke={INK} strokeWidth={6} />
              <rect x={-40} y={-210} width={80} height={64} rx={14} fill={KD.rosegold} stroke={INK} strokeWidth={5} />
              <rect x={-90} y={-130} width={22} height={240} rx={11} fill="#fff" opacity={0.35} />
              <g transform={`translate(20 40) scale(${0.62 + 0.04 * Math.sin(t * 5)})`}>
                <PAO p={ip(t, [EV.terbuka - 0.1, EV.terbuka + 0.4], [0, 1])} n={t < EV.m12 - 0.1 ? "" : "12M"} />
              </g>
            </g>
            {/* kaca pembesar ke simbol */}
            <g transform={`translate(${720 + Math.sin(t * 1.5) * 10} ${850 + bob(t, 1.3)}) scale(${spr(t, EV.angka - 0.1, 9, 240) * 0.72})`}>
              <Magnifier id="pao" r={140}>
                <rect x={-150} y={-150} width={300} height={300} fill="#F2D1BC" />
                <g transform="translate(0 -20) scale(1.25)">
                  <PAO n={t < EV.m12 - 0.1 ? "" : "12M"} />
                </g>
              </Magnifier>
            </g>
            <g transform={`translate(760 ${1080}) scale(${spr(t, EV.aman - 0.05, 9, 260)})`}>
              <rect x={-180} y={-34} width={360} height={68} rx={34} fill={K.teal} stroke={INK} strokeWidth={5} />
              <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill="#fff">
                AMAN 12 BULAN
              </text>
            </g>
            <g transform={`translate(160 ${1070 + bob(t)}) scale(0.36)`}>
              <Sari t={t} o={OUTFIT} exp={t < EV.m12 ? "think" : "proud"} pose={t < EV.m12 ? "chin" : "pointR"} />
            </g>
          </g>
        ) : null}
        <StepStrip t={t} t0={s0} opens={o} labels={["BAU BERUBAH", "3 BULAN", "12M"]} color={KD.berry} title="3 TANDA" end={e} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KAPAN DIBUANG?" a="3 tanda" b="buang makeup" />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCH: jangan jadi warisan
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const old = spr(t, EV.warisan - 0.15, 8, 260);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* lipstik nenek: kacamata + tongkat */}
        <g transform={`translate(600 ${850 + Math.abs(Math.sin(t * 3)) * -14}) rotate(${Math.sin(t * 3) * 4}) scale(${spr(t, s0 + 0.05, 9, 240) * 1.5})`}>
          <Lipstick up={0.7} c="#B3567E" />
          {/* wajah */}
          <circle cx={-8} cy={60} r={4} fill="#fff" />
          <circle cx={10} cy={60} r={4} fill="#fff" />
          <path d="M-8 80 Q1 86 10 80" fill="none" stroke="#fff" strokeWidth={3} strokeLinecap="round" />
          <g opacity={old} transform={`translate(0 ${(1 - old) * -30})`}>
            <circle cx={-12} cy={60} r={13} fill="none" stroke={KD.gold} strokeWidth={4} />
            <circle cx={14} cy={60} r={13} fill="none" stroke={KD.gold} strokeWidth={4} />
            <path d="M1 60 L1 60" stroke={KD.gold} strokeWidth={4} />
            {/* tongkat */}
            <path d="M50 30 L50 140 M50 30 Q50 14 66 14 Q80 14 80 28" fill="none" stroke="#8B5A3C" strokeWidth={8} strokeLinecap="round" />
            <path d="M-50 -30 q-10 -10 -4 -22 M-60 -10 q-14 -4 -14 -16" fill="none" stroke="#C9C2D6" strokeWidth={4} strokeLinecap="round" />
          </g>
        </g>
        <g transform={`translate(860 ${640 + bob(t)}) scale(${spr(t, EV.warisan, 9, 260)}) rotate(8)`}>
          <rect x={-120} y={-36} width={240} height={72} rx={14} fill="#FFF7E0" stroke={INK} strokeWidth={5} />
          <text y={12} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={36} fill={KD.plum}>
            warisan…
          </text>
        </g>
        {Array.from({ length: 6 }, (_, i) => (
          <g key={i} transform={`translate(${430 + i * 60} ${640 + (i % 2) * 40}) scale(${spr(t, EV.disayang + i * 0.06, 9, 260) * (0.6 + 0.3 * Math.sin(t * 5 + i))})`}>
            <Spark s={1} c={i % 2 ? KD.gold : "#fff"} />
          </g>
        ))}
        <g transform={`translate(220 ${1030 + bob(t)}) scale(0.52)`}>
          <Sari t={t} o={OUTFIT} exp={t < EV.jangan ? "happy" : "laugh"} pose={t < EV.jangan ? "holdR" : "stop"} item={t < EV.jangan ? <g transform="scale(0.45)"><Lipstick /></g> : undefined} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="INGAT" a="Boleh disayang," b="jangan jadi warisan" />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA
export const Cta: React.FC<P> = ({ t }) => {
  const s0 = ST.cta;
  return (
    <AbsoluteFill>
      <Stage2>
        <Poll
          t={t}
          kamu={EV.kamu}
          atau={EV.atau}
          komen={EV.komen}
          color={KD.berry}
          a={{ name: "SAMPAI HABIS", c: KD.berry, bg: "#FFE6EF", t0: EV.tim1, art: () => <g transform="translate(0 30) scale(0.9)"><Lipstick up={0.05} /></g> }}
          b={{ name: "BUANG KALAU BAU", c: "#5FA77B", bg: "#E6F6EC", t0: EV.tim2, art: () => <g transform="translate(0 20) scale(0.55)"><Bin lid={0.4} /></g> }}
        />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KAMU TIM MANA?" a="Pakai sampai habis" b="atau buang?" />
    </AbsoluteFill>
  );
};
