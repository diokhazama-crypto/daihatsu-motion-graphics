// "JERAWAT DI DAHI" — adegan. Sari: kemeja kuliah, kaos rumah, piyama, masker kain.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../dahi.json";
import { E, K, Pill, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Sari, Tag, shade } from "../sari/Sari";
import { Calendar, Jar, Magnifier, NoSign, Note } from "../sari/props";
import { StepHead, StepStrip, span } from "../sari/flow";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export const DH = { teal: "#14A39A", coral: "#FF6B5E", sun: "#FFB938", mint: "#D8F5EC", navy: "#2F4B7C", germ: "#7BCB5A" };
const INK = K.ink;
const SKIN = "#F6D2BA";

// ------------------------------------------------------------------ jerawat (kubah mulus)
export const Pimple: React.FC<{ x: number; y: number; s?: number; c?: string }> = ({ x, y, s = 1, c = "#E8536A" }) =>
  s <= 0.01 ? null : (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <circle r={20} fill={c} opacity={0.25} />
      <circle r={11} fill={c} stroke={shade(c, -0.3)} strokeWidth={2.5} />
      <circle cx={-3} cy={-4} r={3.4} fill="#fff" opacity={0.85} />
    </g>
  );

// ------------------------------------------------------------------ wajah generik untuk peta (bukan Sari)
type Zone = "dahi" | "pipi" | "dagu";
const ZONES: Record<Zone, { d: string; c: string }> = {
  dahi: { d: "M-104 -92 Q-100 -150 0 -154 Q100 -150 104 -92 Q60 -70 0 -72 Q-60 -70 -104 -92 Z", c: "#FFB938" },
  pipi: { d: "M-120 -10 Q-128 50 -84 74 Q-60 50 -62 6 Q-86 -14 -120 -10 Z M120 -10 Q128 50 84 74 Q60 50 62 6 Q86 -14 120 -10 Z", c: "#4FA9FF" },
  dagu: { d: "M-70 104 Q-40 150 0 154 Q40 150 70 104 Q40 118 0 118 Q-40 118 -70 104 Z", c: "#B57BFF" },
};
export const FaceMap: React.FC<{ t: number; zones?: Partial<Record<Zone, number>>; pimples?: Partial<Record<Zone, number>>; skin?: string; id: string; bangs?: number; hair?: string }> = ({
  t, zones = {}, pimples = {}, skin = SKIN, id, bangs = 0, hair = "#3A2A30",
}) => (
  <g>
    {/* rambut belakang */}
    <path d="M-150 -40 Q-170 -190 0 -200 Q170 -190 150 -40 L156 120 Q120 150 100 60 L-100 60 Q-120 150 -156 120 Z" fill={hair} stroke={INK} strokeWidth={6} />
    {/* telinga */}
    {[-1, 1].map((sg) => (
      <ellipse key={sg} cx={sg * 138} cy={6} rx={22} ry={32} fill={shade(skin, -0.05)} stroke={INK} strokeWidth={5} />
    ))}
    <defs>
      <radialGradient id={`${id}sk`} cx="45%" cy="35%" r="70%">
        <stop offset="0" stopColor={shade(skin, 0.25)} />
        <stop offset="1" stopColor={skin} />
      </radialGradient>
    </defs>
    <path d="M-134 -40 Q-140 -170 0 -172 Q140 -170 134 -40 Q134 90 60 146 Q0 180 -60 146 Q-134 90 -134 -40 Z" fill={`url(#${id}sk)`} stroke={INK} strokeWidth={6} />
    {/* zona */}
    {(Object.keys(ZONES) as Zone[]).map((z) => {
      const p = zones[z] ?? 0;
      if (p <= 0.01) return null;
      return (
        <g key={z} opacity={Math.min(1, p)}>
          <path d={ZONES[z].d} fill={ZONES[z].c} opacity={0.32 + 0.12 * Math.sin(t * 5)} />
          <path d={ZONES[z].d} fill="none" stroke={shade(ZONES[z].c, -0.2)} strokeWidth={4} strokeDasharray="12 9" strokeDashoffset={-t * 30} />
        </g>
      );
    })}
    {/* alis, mata, hidung, mulut — wajah netral */}
    {[-1, 1].map((sg) => (
      <g key={sg}>
        <path d={`M${sg * 40} -50 Q${sg * 62} -60 ${sg * 86} -50`} fill="none" stroke={hair} strokeWidth={8} strokeLinecap="round" />
        <ellipse cx={sg * 62} cy={-18} rx={14} ry={17} fill={INK} />
        <circle cx={sg * 62 - 4} cy={-24} r={5} fill="#fff" />
      </g>
    ))}
    <path d="M-6 10 Q0 32 10 30" fill="none" stroke={shade(skin, -0.35)} strokeWidth={5} strokeLinecap="round" />
    <path d="M-28 70 Q0 88 28 70" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
    {/* jerawat per zona */}
    {[[-30, -112], [34, -122], [6, -98]].map(([x, y], i) => <Pimple key={`d${i}`} x={x} y={y} s={ip(pimples.dahi ?? 0, [i * 0.25, i * 0.25 + 0.4], [0, 1])} />)}
    {[[-96, 30], [92, 22], [104, 50]].map(([x, y], i) => <Pimple key={`p${i}`} x={x} y={y} s={ip(pimples.pipi ?? 0, [i * 0.25, i * 0.25 + 0.4], [0, 1])} />)}
    {[[-30, 126], [22, 132], [80, 104]].map(([x, y], i) => <Pimple key={`g${i}`} x={x} y={y} s={ip(pimples.dagu ?? 0, [i * 0.25, i * 0.25 + 0.4], [0, 1])} />)}
    {/* poni turun menutup dahi */}
    {bangs > 0.01 ? (
      <g transform={`translate(0 ${-60 * (1 - bangs)})`} opacity={Math.min(1, bangs * 2)}>
        <path d="M-136 -60 Q-140 -176 0 -178 Q140 -176 136 -60 Q110 -96 80 -78 Q60 -110 30 -84 Q0 -116 -30 -84 Q-60 -110 -84 -78 Q-110 -96 -136 -60 Z" fill={hair} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
        <path d="M-80 -150 Q-40 -166 0 -160" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.25} />
      </g>
    ) : null}
  </g>
);

const Label: React.FC<{ x: number; y: number; s: number; text: string; c: string; strike?: number; lx?: number; ly?: number }> = ({ x, y, s, text, c, strike = 0, lx, ly }) => {
  if (s <= 0.01) return null;
  const w = text.length * 19 + 40;
  return (
    <g>
      {lx !== undefined && ly !== undefined ? <path d={`M${lx} ${ly} L${x} ${y}`} stroke={INK} strokeWidth={4} strokeDasharray="8 7" opacity={s} /> : null}
      <g transform={`translate(${x} ${y}) scale(${s})`}>
        <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={INK} transform="translate(0 5)" />
        <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill="#fff" stroke={INK} strokeWidth={4} />
        <circle cx={-w / 2 + 24} r={10} fill={c} />
        <text x={10} y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
          {text}
        </text>
        {strike > 0 ? <path d={`M${-w / 2 + 10} 0 L${-w / 2 + 10 + (w - 20) * strike} 0`} stroke={K.red} strokeWidth={7} strokeLinecap="round" /> : null}
      </g>
    </g>
  );
};

// ------------------------------------------------------------------ props kecil
const Stomach: React.FC<{ s?: number; mood?: "sad" | "happy" }> = ({ s = 1, mood = "sad" }) => (
  <g transform={`scale(${s})`}>
    <path d="M-20 -80 Q-24 -40 -40 -30 Q-90 -10 -80 40 Q-66 90 0 80 Q60 72 70 20 Q78 -30 30 -40 Q14 -44 14 -80" fill={INK} transform="translate(0 6)" />
    <path d="M-20 -80 Q-24 -40 -40 -30 Q-90 -10 -80 40 Q-66 90 0 80 Q60 72 70 20 Q78 -30 30 -40 Q14 -44 14 -80" fill="#FF9DB0" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-60 20 Q-50 60 0 62" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.4} />
    <circle cx={-22} cy={10} r={6} fill={INK} />
    <circle cx={20} cy={6} r={6} fill={INK} />
    {mood === "sad" ? <path d="M-16 40 Q0 28 16 40" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" /> : <path d="M-16 32 Q0 48 18 32" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" />}
  </g>
);

const Plate: React.FC<{ t: number; s?: number }> = ({ t, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <ellipse cy={12} rx={150} ry={56} fill={INK} />
    <ellipse rx={150} ry={56} fill="#fff" stroke={INK} strokeWidth={5} />
    <ellipse rx={110} ry={38} fill="none" stroke="#E4E9F0" strokeWidth={6} />
    {/* selada + tomat + timun */}
    {[[-60, -10, "#7BCB5A"], [-20, -22, "#5DB54A"], [30, -14, "#8CD86A"], [64, 0, "#6CC157"]].map(([x, y, c], i) => (
      <path key={i} d={`M${x as number - 34} ${y as number + 10} Q${x} ${y as number - 30} ${x as number + 34} ${y as number + 10} Q${x} ${y as number + 2} ${x as number - 34} ${y as number + 10} Z`} fill={c as string} stroke={INK} strokeWidth={3.5} transform={`rotate(${Math.sin(t * 2 + i) * 3} ${x} ${y})`} />
    ))}
    <circle cx={-10} cy={4} r={16} fill="#FF5B5B" stroke={INK} strokeWidth={3.5} />
    <circle cx={-14} cy={0} r={4} fill="#fff" opacity={0.6} />
    <ellipse cx={44} cy={10} rx={18} ry={10} fill="#C9F0B0" stroke={INK} strokeWidth={3.5} />
    <circle cx={44} cy={10} r={4} fill="#8CC66A" />
  </g>
);

const Gorengan: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <ellipse cy={30} rx={86} ry={22} fill="#E9E1D3" stroke={INK} strokeWidth={4} />
    {[[-40, 6, -12], [10, 0, 8], [44, 10, 20]].map(([x, y, r], i) => (
      <g key={i} transform={`translate(${x} ${y}) rotate(${r})`}>
        <path d="M-34 0 Q-30 -26 0 -26 Q30 -26 34 0 Q30 18 0 18 Q-30 18 -34 0 Z" fill="#E7A13A" stroke={INK} strokeWidth={4} />
        <path d="M-20 -10 l6 -4 M-4 -14 l6 4 M12 -8 l6 -4 M-14 4 l5 3 M8 6 l6 -2" stroke="#B66D1E" strokeWidth={3.5} strokeLinecap="round" />
      </g>
    ))}
  </g>
);

const Scale: React.FC<{ v: number; s?: number }> = ({ v, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <rect x={-90} y={-30} width={180} height={64} rx={20} fill={INK} transform="translate(0 6)" />
    <rect x={-90} y={-30} width={180} height={64} rx={20} fill="#EAF3FF" stroke={INK} strokeWidth={5} />
    <rect x={-44} y={-18} width={88} height={34} rx={8} fill="#2B3A55" />
    <text y={8} textAnchor="middle" fontFamily="monospace" fontWeight={900} fontSize={24} fill="#7CF5C8">
      {v.toFixed(1)}
    </text>
  </g>
);

const Phone: React.FC<{ s?: number; glow?: number }> = ({ s = 1, glow = 0 }) => (
  <g transform={`scale(${s})`}>
    <rect x={-52} y={-96} width={104} height={192} rx={20} fill={INK} transform="translate(0 6)" />
    <rect x={-52} y={-96} width={104} height={192} rx={20} fill="#3A3F58" stroke={INK} strokeWidth={5} />
    <rect x={-42} y={-82} width={84} height={164} rx={12} fill="#BFE3FF" />
    <rect x={-42} y={-82} width={84} height={164} rx={12} fill="#fff" opacity={glow * 0.5} />
    <rect x={-14} y={-92} width={28} height={6} rx={3} fill={INK} />
    <path d="M-30 -60 L10 -60 M-30 -42 L26 -42" stroke="#7DB8E8" strokeWidth={8} strokeLinecap="round" />
    <path d="M-34 70 L34 -76" stroke="#fff" strokeWidth={10} opacity={0.35} />
  </g>
);

const Pillow: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = "#FFE3A8" }) => (
  <g transform={`scale(${s})`}>
    <path d="M-130 -70 Q0 -90 130 -70 Q146 0 130 70 Q0 90 -130 70 Q-146 0 -130 -70 Z" fill={INK} transform="translate(0 7)" />
    <path d="M-130 -70 Q0 -90 130 -70 Q146 0 130 70 Q0 90 -130 70 Q-146 0 -130 -70 Z" fill={c} stroke={INK} strokeWidth={5} />
    {Array.from({ length: 6 }, (_, i) => (
      <circle key={i} cx={-80 + (i % 3) * 80} cy={-24 + Math.floor(i / 3) * 48} r={9} fill={shade(c, -0.12)} />
    ))}
    <path d="M-110 -50 Q-60 -64 -10 -60" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.6} />
  </g>
);

const Mask: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = "#9ED8F0" }) => (
  <g transform={`scale(${s})`}>
    <path d="M-80 -20 Q-130 -40 -120 10 Q-112 44 -80 30 M80 -20 Q130 -40 120 10 Q112 44 80 30" fill="none" stroke={INK} strokeWidth={6} />
    <path d="M-80 -44 Q0 -60 80 -44 L84 34 Q0 70 -84 34 Z" fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-70 -18 Q0 -30 70 -18 M-72 8 Q0 -2 72 8" fill="none" stroke={shade(c, -0.2)} strokeWidth={4} />
  </g>
);

/** kuman lucu: bulat mulus + mata */
const Germ: React.FC<{ x: number; y: number; s: number; t: number; i: number }> = ({ x, y, s, t, i }) =>
  s <= 0.01 ? null : (
    <g transform={`translate(${x + Math.sin(t * 3 + i) * 6} ${y + Math.cos(t * 2.6 + i) * 6}) scale(${s * (1 + 0.06 * Math.sin(t * 6 + i))}) rotate(${Math.sin(t * 2 + i) * 12})`}>
      {Array.from({ length: 6 }, (_, k) => (
        <circle key={k} cx={Math.cos((k / 6) * Math.PI * 2) * 22} cy={Math.sin((k / 6) * Math.PI * 2) * 22} r={6} fill={DH.germ} stroke={INK} strokeWidth={3} />
      ))}
      <circle r={20} fill={DH.germ} stroke={INK} strokeWidth={4} />
      <circle cx={-7} cy={-3} r={4} fill={INK} />
      <circle cx={7} cy={-3} r={4} fill={INK} />
      <path d="M-6 7 Q0 11 6 7" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />
    </g>
  );

const Title: React.FC<{ t: number; t0: number; kicker: string; a: string; b: string; c?: string }> = ({ t, t0, kicker, a, b, c = DH.teal }) => (
  <Title2 t={t} t0={t0} kicker={kicker} lines={[[a], [{ i: b }]]} color={c} hl="#FFE7A3" />
);

const bob = (t: number, k = 1) => Math.sin(t * 2.2 * k) * 5;

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const z = spr(t, EV.dahi0 - 0.1, 9, 220);
  const exp = t < EV.cerna ? "worry" : t < EV.ada ? "shock" : t < EV.ketiga ? "think" : "sneaky";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* peta wajah di kanan */}
        <g transform={`translate(700 ${860 + bob(t)}) scale(${spr(t, -1, 11, 200) * 1.05})`}>
          <circle r={220} fill="#fff" opacity={0.7} />
          <FaceMap t={t} id="hkf" zones={{ dahi: 1, pipi: z, dagu: z }} pimples={{ dahi: 1 }} />
          <Label x={0} y={-238} s={spr(t, -1, 10, 220)} text="DAHI = PENCERNAAN?" c={ZONES.dahi.c} lx={0} ly={-140} strike={0} />
          <Label x={-170} y={190} s={spr(t, EV.cerna + 0.15, 10, 220)} text="PIPI = PARU?" c={ZONES.pipi.c} lx={-96} ly={40} />
          <Label x={150} y={240} s={spr(t, EV.cerna + 0.35, 10, 220)} text="DAGU = ?" c={ZONES.dagu.c} lx={20} ly={140} />
        </g>
        {/* perut cemberut ditandai ? */}
        <g transform={`translate(920 ${640 + bob(t, 1.3)}) rotate(${Math.sin(t * 3) * 6}) scale(${spr(t, EV.cerna - 0.1, 9, 240) * 0.62})`}>
          <Stomach />
          <text x={70} y={-50} fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={90} fill={DH.coral} stroke={INK} strokeWidth={3}>
            ?
          </text>
        </g>
        {/* Sari: kemeja kuliah, nunjuk jerawat di dahinya */}
        <clipPath id="dhk">
          <rect x={0} y={560} width={1080} height={560} />
        </clipPath>
        <g clipPath="url(#dhk)">
          <g transform={`translate(250 ${890 + bob(t)}) scale(0.8) rotate(${Math.sin(t * 1.6) * 2})`}>
            <Sari t={t} o={{ outfit: "blouse", top: "#9FD7F2" }} exp={exp} pose={t < EV.ada ? "point" : "chin"} />
            <Pimple x={34} y={-92} s={1.3 * (1 + 0.12 * Math.sin(t * 6))} />
          </g>
        </g>
        <Burst t={t} t0={EV.masalah} x={920} y={640} c={DH.sun} n={9} r={120} />
        <LockStrip t={t} hot={hot} color={DH.teal} title="3 FAKTA" sub={["soal letak jerawat", "no. 3 paling banyak yang nggak tahu"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={560} y={1078} text="Tebak fakta no. 3?" word="" line2="tulis tebakanmu di komen" color={DH.teal} tail="down" />
      </Stage2>
      <Title t={t} t0={-1} kicker="KATANYA SIH…" a="Jerawat di dahi" b="= perut bermasalah?" />
    </AbsoluteFill>
  );
};

// ================================================================== 2. DIET KETAT
export const Diet: React.FC<P> = ({ t }) => {
  const s0 = ST.diet;
  const cross = ip(t, [EV.ketat - 0.05, EV.ketat + 0.3], [0, 1], E.io);
  const kg = ip(t, [EV.diet, EV.dahi1 + 0.4], [58.4, 56.9]);
  const exp = t < EV.ketat ? "proud" : t < EV.pernah - 0.05 ? "sad" : "shy";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* piring salad */}
        <g transform={`translate(640 ${800 + bob(t)}) scale(${spr(t, s0 + 0.1, 10, 220)})`}>
          <Plate t={t} s={1.15} />
          <Tag x={0} y={-110} text="DIET KETAT" bg={DH.teal} s={spr(t, EV.diet, 9, 260)} rot={-3} />
        </g>
        {/* gorengan dicoret */}
        <g transform={`translate(860 ${1010 + bob(t, 1.2)}) scale(${spr(t, EV.diet + 0.2, 10, 220) * 0.9})`}>
          <Gorengan />
          <g opacity={cross > 0 ? 1 : 0}>
            <path d={`M-90 -50 L${-90 + 180 * cross} ${-50 + 120 * cross}`} stroke={K.red} strokeWidth={16} strokeLinecap="round" />
            <path d={`M90 -50 L${90 - 180 * cross} ${-50 + 120 * cross}`} stroke={K.red} strokeWidth={16} strokeLinecap="round" />
          </g>
        </g>
        {/* timbangan */}
        <g transform={`translate(560 ${1030 + bob(t, 0.8)}) scale(${spr(t, EV.diet + 0.35, 10, 220) * 0.85})`}>
          <Scale v={kg} />
        </g>
        {/* Sari kaos rumah, pegang garpu (versi piring) */}
        <g transform={`translate(230 ${920 + bob(t)}) scale(0.72) rotate(${Math.sin(t * 1.7) * 3})`}>
          <Sari t={t} o={{ outfit: "tee", top: "#FFD36B", print: "dots" }} exp={exp} pose={t < EV.pernah - 0.05 ? "holdR" : "mouth"}
            item={t < EV.pernah - 0.05 ? <g transform="rotate(-20)"><path d="M0 40 L0 -60" stroke="#9AA7B8" strokeWidth={10} strokeLinecap="round" /><path d="M-14 -60 L-14 -96 M0 -60 L0 -100 M14 -60 L14 -96 M-14 -60 Q0 -46 14 -60" fill="none" stroke="#9AA7B8" strokeWidth={6} strokeLinecap="round" /><circle cx={0} cy={-104} r={14} fill="#7BCB5A" stroke={INK} strokeWidth={3} /></g> : undefined} />
          <Pimple x={34} y={-92} s={1.2} />
        </g>
        <Burst t={t} t0={EV.ketat} x={860} y={1000} c={K.red} n={9} r={110} />
        <CommentSticker t={t} t0={EV.pernah - 0.05} x={560} y={1220} text="Kamu pernah percaya juga?" word="PERNAH" color={DH.teal} rot={2} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KEBIASAAN" a="Langsung" b="diet ketat" />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="peta wajah belum terbukti!" bg={["#E2FBF5", "#5ED1C0"]} ray={["#BDF1E6", "#DDF8F2"]} dot={DH.teal} />
  </AbsoluteFill>
);

// ================================================================== 4. PETA ROBEK
export const Peta: React.FC<P> = ({ t }) => {
  const s0 = ST.peta;
  const tear = ip(t, [EV.belum - 0.05, EV.belum + 0.45], [0, 1], E.out);
  const stamp = spr(t, EV.terbukti, 7, 320);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 ${850 + bob(t)})`}>
          {/* kertas "peta wajah" robek jadi dua */}
          {[-1, 1].map((sg) => (
            <g key={sg} transform={`translate(${sg * tear * 60} ${tear * 30}) rotate(${sg * tear * 9})`}>
              <clipPath id={`pt${sg}`}>
                <path d={sg < 0 ? "M-300 -280 L10 -280 L-14 -180 L16 -80 L-12 20 L18 120 L-10 280 L-300 280 Z" : "M300 -280 L10 -280 L-14 -180 L16 -80 L-12 20 L18 120 L-10 280 L300 280 Z"} />
              </clipPath>
              <g clipPath={`url(#pt${sg})`}>
                <rect x={-260} y={-260} width={520} height={520} rx={24} fill={INK} transform="translate(0 8)" />
                <rect x={-260} y={-260} width={520} height={520} rx={24} fill="#FFFDF5" stroke={INK} strokeWidth={6} />
                <text y={-216} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={INK} letterSpacing={3}>
                  PETA WAJAH
                </text>
                <g transform="translate(0 30) scale(0.9)">
                  <FaceMap t={t} id="ptf" zones={{ dahi: 1, pipi: 1, dagu: 1 }} />
                </g>
              </g>
            </g>
          ))}
          <g transform={`rotate(-12) scale(${stamp * (1 + 0.4 * Math.max(0, 1 - (t - EV.terbukti) * 5))})`} opacity={Math.min(1, stamp * 1.5)}>
            <rect x={-230} y={-56} width={460} height={112} rx={16} fill="none" stroke={K.red} strokeWidth={10} />
            <rect x={-216} y={-42} width={432} height={84} rx={10} fill="none" stroke={K.red} strokeWidth={4} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={K.red} letterSpacing={2}>
              BELUM TERBUKTI
            </text>
          </g>
        </g>
        {/* kaca pembesar "ilmiah" */}
        <g transform={`translate(860 ${1060 + bob(t, 1.3)}) rotate(-10) scale(${spr(t, EV.ilmiah - 0.1, 9, 240) * 0.5})`}>
          <Magnifier id="ptm" r={110}>
            <rect x={-120} y={-120} width={240} height={240} fill="#EAF7FF" />
            <text y={40} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={120} fill={DH.navy}>
              ?
            </text>
          </Magnifier>
        </g>
        <g transform={`translate(170 ${1040 + bob(t)}) scale(0.5)`}>
          <Sari t={t} o={{ outfit: "tee", top: "#FFD36B", print: "dots" }} exp={t < EV.belum ? "shock" : "disgust"} pose="shrug" />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="FAKTANYA" a="Peta wajah" b="belum terbukti" />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: KEBIASAAN
const HABITS = [
  { a: -150, r: 250, k: "poni" },
  { a: -30, r: 250, k: "hp" },
  { a: 30, r: 250, k: "bantal" },
  { a: 150, r: 250, k: "masker" },
];
export const Ternyata: React.FC<P> = ({ t }) => {
  const s0 = ST.ternyata;
  const no = ip(t, [EV.bukan - 0.05, EV.bukan + 0.4], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 ${860 + bob(t)})`}>
          <g transform="scale(0.85)">
            <FaceMap t={t} id="tnf" pimples={{ dahi: ip(t, [EV.letak2, EV.letak2 + 0.6], [0, 1]), pipi: ip(t, [EV.letak2 + 0.3, EV.letak2 + 0.9], [0, 1]), dagu: ip(t, [EV.letak2 + 0.5, EV.letak2 + 1.1], [0, 1]) }} />
          </g>
          {HABITS.map((h, i) => {
            const p = spr(t, EV.kebiasaan + i * 0.16, 9, 240);
            const ang = (h.a * Math.PI) / 180;
            const x = Math.cos(ang) * h.r * 1.25, y = Math.sin(ang) * h.r * 0.72;
            return (
              <g key={i} opacity={Math.min(1, p * 2)}>
                <path d={`M${x * 0.42} ${y * 0.42} L${x * 0.82} ${y * 0.82}`} stroke={INK} strokeWidth={4} strokeDasharray="8 7" />
                <g transform={`translate(${x} ${y + Math.sin(t * 2.5 + i) * 6}) scale(${p})`}>
                  <circle r={70} fill="#fff" stroke={INK} strokeWidth={5} />
                  {h.k === "poni" ? <g transform="scale(0.5)"><Jar c="#FFCF7A" label="POMADE" /></g> : null}
                  {h.k === "hp" ? <Phone s={0.5} /> : null}
                  {h.k === "bantal" ? <Pillow s={0.36} /> : null}
                  {h.k === "masker" ? <Mask s={0.44} /> : null}
                </g>
              </g>
            );
          })}
        </g>
        {/* organ dalam dicoret */}
        <g transform={`translate(540 1090) scale(${spr(t, EV.bukan - 0.15, 9, 240) * 0.56})`}>
          <NoSign p={no}>
            <Stomach s={0.7} />
          </NoSign>
        </g>
        <Tag x={540} y={640} text="KEBIASAAN SEHARI-HARI" bg={DH.teal} s={spr(t, EV.sehari - 0.1, 9, 240)} size={26} />
        <g transform={`translate(150 ${1090 + bob(t)}) scale(0.42)`}>
          <Sari t={t} o={{ outfit: "knit", top: "#F7A8B8" }} exp={t < EV.kebiasaan ? "think" : "happy"} pose={t < EV.kebiasaan ? "chin" : "point"} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERNYATA" a="Letaknya nunjukin" b="kebiasaanmu" />
    </AbsoluteFill>
  );
};

// ================================================================== 6. 3 LANGKAH
const HormoneWave: React.FC<{ t: number; p: number }> = ({ t, p }) => {
  const pts = Array.from({ length: 41 }, (_, i) => {
    const x = -200 + i * 10;
    const y = -Math.sin((i / 40) * Math.PI * 2 - 0.6) * 46 - Math.sin((i / 40) * Math.PI * 4) * 10;
    return `${i ? "L" : "M"}${x} ${y.toFixed(1)}`;
  }).join(" ");
  return (
    <g>
      <rect x={-220} y={-80} width={440} height={160} rx={24} fill="#fff" stroke={INK} strokeWidth={5} />
      <path d={pts} fill="none" stroke="#E9DFF7" strokeWidth={8} strokeLinecap="round" />
      <path d={pts} fill="none" stroke="#B57BFF" strokeWidth={8} strokeLinecap="round" strokeDasharray={`${500 * p} 1000`} />
      <circle cx={-200 + 400 * p} cy={-Math.sin(p * Math.PI * 2 - 0.6) * 46 - Math.sin(p * Math.PI * 4) * 10} r={12} fill="#B57BFF" stroke={INK} strokeWidth={4} />
      <text x={-200} y={60} fontFamily={SANS} fontWeight={900} fontSize={20} fill="#8A6FB0">
        HORMON
      </text>
      <text x={200} y={60} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.red}>
        MENJELANG HAID
      </text>
      <circle cx={130} cy={-50} r={6 + 2 * Math.sin(t * 6)} fill={K.red} opacity={p > 0.7 ? 1 : 0} />
    </g>
  );
};

export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah, e = EN.langkah;
  const o = [EV.satu, EV.dua, EV.tiga];
  const w1 = span(t, s0 + 0.1, o[1] - 0.1), w2 = span(t, o[1] - 0.05, o[2] - 0.1), w3 = span(t, o[2] - 0.05, e + 0.5);
  const bangs = ip(t, [EV.poni - 0.2, EV.poni + 0.4], [0, 1], E.out);
  const drip = (k: number) => ip(t, [EV.minyak + k * 0.35, EV.minyak + k * 0.35 + 0.9], [0, 1], E.in);
  const germ = (t0: number) => spr(t, t0, 9, 260);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* 1: poni + minyak rambut */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <StepHead t={t} t0={EV.satu + 0.05} n={1} text="DAHI: PONI & PRODUK RAMBUT" color={ZONES.dahi.c} />
            <g transform={`translate(640 ${880 + bob(t)}) scale(1.0)`}>
              <FaceMap t={t} id="l1f" bangs={bangs} zones={{ dahi: ip(t, [EV.nempel, EV.nempel + 0.3], [0, 1]) }} pimples={{ dahi: ip(t, [EV.nempel, EV.nempel + 0.8], [0, 1]) }} />
              {/* tetes minyak bening menetes dari poni */}
              {[[-60, -80], [10, -84], [70, -78]].map(([x, y], k) => {
                const d = drip(k);
                if (d <= 0) return null;
                return (
                  <g key={k} transform={`translate(${x} ${y + d * 50}) scale(${0.6 + 0.4 * Math.min(1, d * 3)} ${1 + d * 0.2})`} opacity={1 - ip(d, [0.85, 1], [0, 1])}>
                    <path d="M0 -16 Q12 0 10 8 Q8 18 0 18 Q-8 18 -10 8 Q-12 0 0 -16 Z" fill="#FFE59A" stroke={shade("#FFC93C", -0.3)} strokeWidth={2.5} />
                    <circle cx={-3} cy={6} r={3} fill="#fff" opacity={0.9} />
                  </g>
                );
              })}
            </g>
            <g transform={`translate(860 ${700 + bob(t, 1.3)}) rotate(12) scale(${spr(t, EV.minyak - 0.15, 9, 240) * 0.6})`}>
              <Jar c="#FFCF7A" label="POMADE" open={ip(t, [EV.minyak, EV.minyak + 0.4], [0, 1])} />
            </g>
            <g transform={`translate(190 ${960 + bob(t)}) scale(0.56)`}>
              <Sari t={t} o={{ outfit: "blouse", top: "#9FD7F2" }} exp={t < EV.nempel ? "think" : "shock"} pose={t < EV.nempel ? "chin" : "facepalm"} />
            </g>
          </g>
        ) : null}
        {/* 2: HP, sarung bantal, masker */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <StepHead t={t} t0={EV.dua + 0.05} n={2} text="PIPI: HP, BANTAL, MASKER" color={ZONES.pipi.c} />
            <g transform={`translate(560 ${900 + bob(t)}) scale(0.95)`}>
              <FaceMap t={t} id="l2f" zones={{ pipi: 1 }} pimples={{ pipi: ip(t, [EV.diganti - 0.3, EV.diganti + 0.6], [0, 1]) }} />
            </g>
            {[
              { k: "hp", x: 220, y: 760, t0: EV.layar },
              { k: "bantal", x: 860, y: 760, t0: EV.sarung },
              { k: "masker", x: 860, y: 1030, t0: EV.masker },
            ].map((it, i) => {
              const p = spr(t, it.t0 - 0.1, 9, 240);
              return (
                <g key={i} transform={`translate(${it.x} ${it.y + Math.sin(t * 2.4 + i) * 6}) rotate(${Math.sin(t * 2 + i) * 5}) scale(${p})`}>
                  {it.k === "hp" ? <Phone s={0.9} glow={0.5 + 0.5 * Math.sin(t * 4)} /> : null}
                  {it.k === "bantal" ? <Pillow s={0.72} /> : null}
                  {it.k === "masker" ? <Mask s={0.8} /> : null}
                  {[0, 1, 2].map((g) => (
                    <Germ key={g} t={t} i={i * 3 + g} x={-40 + g * 40} y={-20 + (g % 2) * 34} s={germ(it.t0 + 0.2 + g * 0.1) * 0.8} />
                  ))}
                </g>
              );
            })}
            {/* kuman pindah ke pipi */}
            {[0, 1, 2, 3].map((g) => {
              const a = ip(t, [EV.diganti - 0.6 + g * 0.1, EV.diganti + 0.1 + g * 0.1], [0, 1], E.io);
              if (a <= 0 || a >= 1) return null;
              const sx = g % 2 ? 860 : 220, sy = 760, ex = g % 2 ? 650 : 470, ey = 930;
              return <Germ key={g} t={t} i={g + 10} x={sx + (ex - sx) * a} y={sy + (ey - sy) * a - Math.sin(a * Math.PI) * 80} s={0.6} />;
            })}
            <Tag x={540} y={1060} text="JARANG DIGANTI" bg={K.red} s={spr(t, EV.diganti, 9, 260)} size={24} rot={-3} />
            <g transform={`translate(170 ${1060 + bob(t)}) scale(0.42)`}>
              <Sari t={t} o={{ outfit: "pajama", top: "#A6D8FF" }} exp={t < EV.diganti ? "neutral" : "disgust"} pose="holdR" item={<g transform="scale(0.55)"><Phone /></g>} />
            </g>
          </g>
        ) : null}
        {/* 3: dagu & rahang — hormon */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <StepHead t={t} t0={EV.tiga + 0.05} n={3} text="DAGU & RAHANG: HORMON" color={ZONES.dagu.c} />
            <g transform={`translate(300 ${850 + bob(t)}) scale(0.78)`}>
              <FaceMap t={t} id="l3f" zones={{ dagu: spr(t, EV.dagu - 0.1, 9, 240) }} pimples={{ dagu: ip(t, [EV.rahang - 0.1, EV.rahang + 0.7], [0, 1]) }} />
            </g>
            <g transform={`translate(780 ${770 + bob(t, 1.2)}) scale(${spr(t, EV.hormon - 0.15, 9, 240) * 0.62})`}>
              <HormoneWave t={t} p={ip(t, [EV.hormon, EV.haid + 0.3], [0, 1], E.io)} />
            </g>
            <g transform={`translate(860 ${985 + bob(t, 0.9)}) rotate(5) scale(${spr(t, EV.haid - 0.2, 9, 240) * 0.5})`}>
              <Calendar title="HAID" n={ip(t, [EV.haid, EV.haid + 0.6], [0, 5]) | 0} days={14} c="#E8536A" />
            </g>
            <g transform={`translate(600 ${1005 + bob(t)}) scale(0.36)`}>
              <Sari t={t} o={{ outfit: "hoodie", top: "#C9B2FF" }} exp={t < EV.haid ? "pain" : "relief"} pose={t < EV.haid ? "cheeks" : "thumb"} />
            </g>
          </g>
        ) : null}
        <StepStrip t={t} t0={s0} opens={o} labels={["RAMBUT", "BARANG", "HORMON"]} color={DH.teal} title="3 FAKTA" end={e} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="LETAK = PENYEBAB" a="Cek letak" b="jerawatmu" />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCHLINE
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const flip = ip(t, [EV.cek - 0.1, EV.cek + 0.3], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(300 ${820 + bob(t)}) scale(${spr(t, s0 + 0.05, 9, 240)})`} opacity={1 - flip * 0.45}>
          <circle r={150} fill="#fff" stroke={INK} strokeWidth={5} />
          <Stomach s={1.25} mood="happy" />
          <Tag x={0} y={190} text="PERUT AMAN" bg={DH.teal} s={spr(t, EV.perut, 9, 260)} size={24} />
        </g>
        <g transform={`translate(760 ${840 + bob(t, 1.2)}) scale(${spr(t, EV.cek - 0.15, 9, 240)}) rotate(${-4 + Math.sin(t * 2) * 3})`}>
          <Pillow s={1.1} />
          {[0, 1, 2, 3, 4].map((g) => (
            <Germ key={g} t={t} i={g} x={-100 + g * 50} y={-20 + (g % 2) * 40} s={spr(t, EV.bantalmu - 0.1 + g * 0.08, 9, 260) * 0.9} />
          ))}
          <g transform={`translate(110 -110) scale(0.45)`}>
            <Magnifier id="pnm" r={100}>
              <rect x={-110} y={-110} width={220} height={220} fill="#FFE3A8" />
              <Germ t={t} i={9} x={0} y={0} s={2} />
            </Magnifier>
          </g>
        </g>
        <g transform={`translate(540 ${1070 + bob(t)}) scale(0.5)`}>
          <Sari t={t} o={{ outfit: "pajama", top: "#A6D8FF" }} exp={t < EV.cek ? "smug" : "laugh"} pose={t < EV.cek ? "pointL" : "pointR"} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="JADI" a="Jangan salahkan perut," b="cek sarung bantal!" />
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
          color={DH.teal}
          a={{ name: "DI DAHI", c: ZONES.dahi.c, bg: "#FFF3D6", t0: EV.tim1, art: (tt) => <g transform="translate(0 20) scale(0.62)"><FaceMap t={tt} id="ca" zones={{ dahi: 1 }} pimples={{ dahi: 1 }} /></g> }}
          b={{ name: "DI DAGU", c: ZONES.dagu.c, bg: "#F1E6FF", t0: EV.tim2, art: (tt) => <g transform="translate(0 20) scale(0.62)"><FaceMap t={tt} id="cb" zones={{ dagu: 1 }} pimples={{ dagu: 1 }} /></g> }}
        />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KAMU TIM MANA?" a="Jerawatmu" b="paling sering di…" />
    </AbsoluteFill>
  );
};
