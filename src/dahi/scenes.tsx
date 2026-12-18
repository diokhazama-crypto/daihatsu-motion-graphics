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
/** satu baju utama untuk seluruh video (aturan: tiap video beda baju, bukan tiap adegan) */
const OUTFIT = { outfit: "blouse", top: "#9FD7F2" } as const;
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


// ------------------------------------------------------------------ Sari besar (koordinat wajah Sari: pusat 0,0; poni s/d y≈-60; pipi ±86,80; dagu y≈150)
const SP: Record<Zone, [number, number][]> = {
  dahi: [[78, -64], [108, -34], [-96, -24], [-44, -30]],
  pipi: [[-96, 50], [-70, 92], [100, 44], [80, 96]],
  dagu: [[-20, 150], [26, 146], [-84, 118], [88, 116]],
};
const SZ: Record<Zone, string> = {
  dahi: "M-130 -6 Q-120 -70 -40 -56 Q20 -110 80 -100 Q130 -70 132 -8 Q60 -24 0 -22 Q-60 -24 -130 -6 Z",
  pipi: "M-134 20 Q-140 90 -96 124 Q-56 100 -60 40 Q-96 10 -134 20 Z M134 20 Q140 90 96 124 Q56 100 60 40 Q96 10 134 20 Z",
  dagu: "M-104 100 Q-60 168 0 170 Q60 168 104 100 Q60 130 0 132 Q-60 130 -104 100 Z",
};
const BigSari: React.FC<{ t: number; x?: number; y?: number; s?: number; exp: string; pose: string; item?: React.ReactNode; zones?: Partial<Record<Zone, number>>; pimples?: Partial<Record<Zone, number>>; clipY?: number; id: string }> = ({
  t, x = 540, y = 868, s = 1.26, exp, pose, item, zones = {}, pimples = {}, clipY = 1125, id,
}) => (
  <g>
    <clipPath id={`bs${id}`}>
      <rect x={0} y={560} width={1080} height={clipY - 560} />
    </clipPath>
    <g clipPath={`url(#bs${id})`}>
      <g transform={`translate(${x} ${y + Math.sin(t * 2) * 4}) scale(${s}) rotate(${Math.sin(t * 1.5) * 1.5})`}>
        <Sari t={t} o={OUTFIT} exp={exp} pose={pose} item={item} />
        {(Object.keys(SZ) as Zone[]).map((z) => {
          const p = zones[z] ?? 0;
          if (p <= 0.01) return null;
          return (
            <g key={z} opacity={Math.min(1, p)}>
              <path d={SZ[z]} fill={ZONES[z].c} opacity={0.28 + 0.1 * Math.sin(t * 5)} />
              <path d={SZ[z]} fill="none" stroke={shade(ZONES[z].c, -0.2)} strokeWidth={3.5} strokeDasharray="10 8" strokeDashoffset={-t * 30} />
            </g>
          );
        })}
        {(Object.keys(SP) as Zone[]).flatMap((z) =>
          SP[z].map(([px, py], i) => <Pimple key={z + i} x={px} y={py} s={0.85 * ip(pimples[z] ?? 0, [i * 0.2, i * 0.2 + 0.4], [0, 1]) * (1 + 0.06 * Math.sin(t * 6 + i))} />),
        )}
      </g>
    </g>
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

// ================================================================== 1. HOOK — wajah Sari besar, jerawat di dahinya
export const Hook: React.FC<P> = ({ t }) => {
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const z = spr(t, EV.dahi0 - 0.1, 9, 220);
  const exp = t < EV.cerna ? "worry" : t < EV.ada ? "shock" : t < EV.ketiga ? "think" : "sneaky";
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={540} cy={860} r={300} fill="#fff" opacity={0.55} />
        <BigSari t={t} id="hk" exp={exp} pose={t < EV.ada ? "pointR" : "chin"} zones={{ dahi: 1, pipi: z * 0.8, dagu: z * 0.8 }} pimples={{ dahi: 1 }} />
        {/* label menunjuk ke wajah */}
        <Label x={230} y={720} s={spr(t, -1, 10, 220)} text="DAHI = PENCERNAAN?" c={ZONES.dahi.c} lx={450} ly={790} />
        <Label x={190} y={930} s={spr(t, EV.cerna + 0.15, 10, 220)} text="PIPI = PARU?" c={ZONES.pipi.c} lx={430} ly={950} />
        <Label x={850} y={1040} s={spr(t, EV.cerna + 0.35, 10, 220)} text="DAGU = ?" c={ZONES.dagu.c} lx={600} ly={1050} />
        {/* perut cemberut kecil */}
        <g transform={`translate(860 ${730 + Math.sin(t * 2.8) * 6}) rotate(${Math.sin(t * 3) * 6}) scale(${spr(t, EV.cerna - 0.1, 9, 240) * 0.55})`}>
          <circle r={110} fill="#fff" stroke={INK} strokeWidth={5} />
          <Stomach s={1} />
          <text x={70} y={-50} fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={90} fill={DH.coral} stroke={INK} strokeWidth={3}>
            ?
          </text>
        </g>
        <Burst t={t} t0={EV.masalah} x={860} y={720} c={DH.sun} n={9} r={110} />
        <LockStrip t={t} hot={hot} color={DH.teal} title="3 FAKTA" sub={["soal letak jerawat", "no. 3 paling banyak yang nggak tahu"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={560} y={1078} text="Tebak fakta no. 3?" word="" line2="tulis tebakanmu di komen" color={DH.teal} tail="down" />
      </Stage2>
      <Title t={t} t0={-1} kicker="KATANYA SIH…" a="Jerawat di dahi" b="= perut bermasalah?" />
    </AbsoluteFill>
  );
};

// ================================================================== 2. DIET KETAT — objek besar di tengah (tanpa karakter)
export const Diet: React.FC<P> = ({ t }) => {
  const s0 = ST.diet;
  const cross = ip(t, [EV.ketat - 0.05, EV.ketat + 0.3], [0, 1], E.io);
  const kg = ip(t, [EV.diet, EV.dahi1 + 0.4], [58.4, 56.9]);
  const swap = ip(t, [EV.diet - 0.1, EV.diet + 0.4], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={540} cy={860} r={290} fill="#fff" opacity={0.5} stroke="#E9DFF2" strokeWidth={3} strokeDasharray="10 12" />
        {/* gorengan keluar (dicoret), salad masuk */}
        <g transform={`translate(${540 - swap * 330} ${820 - swap * 120}) scale(${1.9 - swap * 1.1})`}>
          <Gorengan />
          <g opacity={cross > 0 ? 1 : 0}>
            <path d={`M-90 -60 L${-90 + 180 * cross} ${-60 + 130 * cross}`} stroke={K.red} strokeWidth={18} strokeLinecap="round" />
            <path d={`M90 -60 L${90 - 180 * cross} ${-60 + 130 * cross}`} stroke={K.red} strokeWidth={18} strokeLinecap="round" />
          </g>
        </g>
        <g transform={`translate(${560 + (1 - swap) * 420} ${880}) scale(${0.6 + swap * 1.3}) rotate(${(1 - swap) * 20})`} opacity={Math.min(1, swap * 2)}>
          <Plate t={t} />
          {/* garpu menancap */}
          <g transform="translate(110 -70) rotate(28)">
            <path d="M0 40 L0 -60" stroke="#9AA7B8" strokeWidth={10} strokeLinecap="round" />
            <path d="M-14 -60 L-14 -96 M0 -60 L0 -100 M14 -60 L14 -96 M-14 -60 Q0 -46 14 -60" fill="none" stroke="#9AA7B8" strokeWidth={6} strokeLinecap="round" />
          </g>
        </g>
        <g transform={`translate(830 ${1090 + Math.sin(t * 2) * 5}) scale(${spr(t, EV.ketat + 0.2, 10, 220) * 0.85})`}>
          <Scale v={kg} />
          <path d="M-60 -60 L-60 -96 M-74 -82 L-60 -100 L-46 -82" fill="none" stroke={DH.teal} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" transform="rotate(180 -60 -78)" />
        </g>
        <Tag x={700} y={660} text="DIET KETAT" bg={DH.teal} s={spr(t, EV.diet, 9, 260)} rot={-3} />
        <Tag x={300} y={1100} text={"GARA-GARA JERAWAT"} bg={DH.coral} s={spr(t, EV.gara, 9, 260)} rot={3} size={22} />
        <Burst t={t} t0={EV.ketat} x={300} y={760} c={K.red} n={9} r={110} />
        <CommentSticker t={t} t0={EV.pernah - 0.05} x={560} y={1220} text="Kamu pernah percaya juga?" word="PERNAH" color={DH.teal} rot={2} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERUS…" a="Langsung" b="diet ketat?" />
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
        <g transform={`translate(540 ${895 + bob(t)}) scale(1.16)`}>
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
        <g transform={`translate(540 ${880 + bob(t)})`}>
          <g transform="scale(1.5)">
            <FaceMap t={t} id="tnf" pimples={{ dahi: ip(t, [EV.letak2, EV.letak2 + 0.6], [0, 1]), pipi: ip(t, [EV.letak2 + 0.3, EV.letak2 + 0.9], [0, 1]), dagu: ip(t, [EV.letak2 + 0.5, EV.letak2 + 1.1], [0, 1]) }} />
          </g>
          {HABITS.map((h, i) => {
            const p = spr(t, EV.kebiasaan + i * 0.16, 9, 240);
            const ang = (h.a * Math.PI) / 180;
            const x = Math.cos(ang) * h.r * 1.45, y = Math.sin(ang) * h.r * 0.95;
            return (
              <g key={i} opacity={Math.min(1, p * 2)}>
                <path d={`M${x * 0.42} ${y * 0.42} L${x * 0.82} ${y * 0.82}`} stroke={INK} strokeWidth={4} strokeDasharray="8 7" />
                <g transform={`translate(${x} ${y + Math.sin(t * 2.5 + i) * 6}) scale(${p * 1.2})`}>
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
        <g transform={`translate(540 1110) scale(${spr(t, EV.bukan - 0.15, 9, 240) * 0.5})`}>
          <NoSign p={no}>
            <Stomach s={0.7} />
          </NoSign>
        </g>
        <Tag x={540} y={630} text="KEBIASAAN SEHARI-HARI" bg={DH.teal} s={spr(t, EV.sehari - 0.1, 9, 240)} size={26} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERNYATA" a="Letaknya nunjukin" b="kebiasaanmu" />
    </AbsoluteFill>
  );
};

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

// ================================================================== 6. 3 FAKTA — Sari besar memeragakan tiap fakta
export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah, e = EN.langkah;
  const o = [EV.satu, EV.dua, EV.tiga];
  const step = t < o[1] - 0.1 ? 0 : t < o[2] - 0.1 ? 1 : 2;
  const w = [span(t, s0 + 0.1, o[1] - 0.1), span(t, o[1] - 0.05, o[2] - 0.1), span(t, o[2] - 0.05, e + 0.5)];
  const drip = (k: number) => ip(t, [EV.minyak + k * 0.35, EV.minyak + k * 0.35 + 1], [0, 1], E.in);
  const TT: [string, string, string][] = [["FAKTA 1 · DAHI", "Poni & produk", "rambut nempel"], ["FAKTA 2 · PIPI", "HP, bantal,", "masker kotor"], ["FAKTA 3 · DAGU", "Rahang & dagu:", "hormon"]];
  const phone = <g transform="rotate(10) scale(0.42)"><Phone glow={0.5 + 0.5 * Math.sin(t * 4)} /></g>;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={540} cy={870} r={300} fill="#fff" opacity={0.5} />
        {/* 1: dahi — poni, minyak rambut menetes ke dahi */}
        {w[0] > 0.01 ? (
          <g opacity={w[0]}>
            <BigSari t={t} id="l1" exp={t < EV.nempel ? "think" : "shock"} pose={t < EV.produk ? "pointR" : "facepalm"} zones={{ dahi: ip(t, [EV.nempel - 0.2, EV.nempel + 0.2], [0, 1]) }} pimples={{ dahi: ip(t, [EV.nempel, EV.nempel + 0.8], [0, 1]) }} />
            {[[440, 800], [560, 790], [650, 800]].map(([x, y], k) => {
              const d = drip(k);
              if (d <= 0 || d >= 1) return null;
              return (
                <g key={k} transform={`translate(${x} ${y + d * 60}) scale(${0.8 + 0.4 * Math.min(1, d * 3)} ${1 + d * 0.2})`} opacity={1 - ip(d, [0.85, 1], [0, 1])}>
                  <path d="M0 -16 Q12 0 10 8 Q8 18 0 18 Q-8 18 -10 8 Q-12 0 0 -16 Z" fill="#FFE59A" stroke="#C99A2E" strokeWidth={2.5} />
                  <circle cx={-3} cy={6} r={3} fill="#fff" />
                </g>
              );
            })}
            <g transform={`translate(860 ${760 + bob(t, 1.3)}) rotate(12) scale(${spr(t, EV.minyak - 0.15, 9, 240) * 0.55})`}>
              <Jar c="#FFCF7A" label="POMADE" open={ip(t, [EV.minyak, EV.minyak + 0.4], [0, 1])} />
            </g>
            <Tag x={250} y={1010} text="PONI + MINYAK RAMBUT" bg={ZONES.dahi.c} fg={INK} s={spr(t, EV.poni, 9, 260)} size={24} rot={-2} />
          </g>
        ) : null}
        {/* 2: pipi — HP, sarung bantal, masker */}
        {w[1] > 0.01 ? (
          <g opacity={w[1]}>
            <BigSari t={t} id="l2" exp={t < EV.diganti ? "neutral" : "disgust"} pose="holdR" item={t < EV.sarung ? phone : undefined} zones={{ pipi: ip(t, [EV.pipi - 0.1, EV.pipi + 0.3], [0, 1]) }} pimples={{ pipi: ip(t, [EV.diganti - 0.3, EV.diganti + 0.6], [0, 1]) }} />
            {[
              { k: "bantal", x: 200, y: 760, t0: EV.sarung },
              { k: "masker", x: 880, y: 760, t0: EV.masker },
            ].map((it, i) => {
              const p = spr(t, it.t0 - 0.1, 9, 240);
              return (
                <g key={i} transform={`translate(${it.x} ${it.y + Math.sin(t * 2.4 + i) * 6}) rotate(${Math.sin(t * 2 + i) * 5}) scale(${p * 0.55})`}>
                  <circle r={150} fill="#fff" stroke={INK} strokeWidth={6} />
                  {it.k === "bantal" ? <Pillow s={0.85} /> : <Mask s={1} />}
                  {[0, 1, 2].map((g) => <Germ key={g} t={t} i={i * 3 + g} x={-50 + g * 50} y={-30 + (g % 2) * 50} s={spr(t, it.t0 + 0.2 + g * 0.1, 9, 260)} />)}
                </g>
              );
            })}
            {[0, 1, 2, 3].map((g) => {
              const a = ip(t, [EV.diganti - 0.5 + g * 0.1, EV.diganti + 0.2 + g * 0.1], [0, 1], E.io);
              if (a <= 0 || a >= 1) return null;
              const sx = g % 2 ? 880 : 200, ex = g % 2 ? 660 : 420;
              return <Germ key={g} t={t} i={g + 10} x={sx + (ex - sx) * a} y={760 + 220 * a - Math.sin(a * Math.PI) * 80} s={0.7} />;
            })}
            <Tag x={540} y={1060} text="JARANG DIGANTI" bg={K.red} s={spr(t, EV.diganti, 9, 260)} size={24} rot={-3} />
          </g>
        ) : null}
        {/* 3: dagu & rahang — hormon menjelang haid */}
        {w[2] > 0.01 ? (
          <g opacity={w[2]}>
            <BigSari t={t} id="l3" exp={t < EV.haid ? "pain" : "relief"} pose={t < EV.haid ? "chin" : "cheeks"} zones={{ dagu: spr(t, EV.dagu - 0.1, 9, 240) }} pimples={{ dagu: ip(t, [EV.rahang - 0.1, EV.rahang + 0.7], [0, 1]) }} />
            <g transform={`translate(830 ${700 + bob(t, 1.2)}) scale(${spr(t, EV.hormon - 0.15, 9, 240) * 0.48})`}>
              <HormoneWave t={t} p={ip(t, [EV.hormon, EV.haid + 0.3], [0, 1], E.io)} />
            </g>
            <g transform={`translate(200 ${740 + bob(t, 0.9)}) rotate(-5) scale(${spr(t, EV.haid - 0.2, 9, 240) * 0.5})`}>
              <Calendar title="HAID" n={ip(t, [EV.haid, EV.haid + 0.6], [0, 5]) | 0} days={14} c="#E8536A" />
            </g>
          </g>
        ) : null}
        <StepStrip t={t} t0={s0} opens={o} labels={["RAMBUT", "BARANG", "HORMON"]} color={DH.teal} title="3 FAKTA" end={e} />
      </Stage2>
      <Title key={step} t={t} t0={step === 0 ? s0 + 0.05 : o[step] - 0.1} kicker={TT[step][0]} a={TT[step][1]} b={TT[step][2]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCHLINE — Sari besar peluk bantal berkuman
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const pil = spr(t, EV.cek - 0.15, 9, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={540} cy={860} r={300} fill="#fff" opacity={0.55} />
        <BigSari t={t} id="pn" exp={t < EV.cek ? "smug" : "laugh"} pose={t < EV.cek ? "pointL" : "none"} pimples={{ pipi: 1 }} clipY={1240} />
        {/* perut tersenyum kecil */}
        <g transform={`translate(200 ${720 + Math.sin(t * 2.4) * 6}) scale(${spr(t, s0 + 0.05, 9, 240) * 0.55})`} opacity={1 - pil * 0.4}>
          <circle r={110} fill="#fff" stroke={INK} strokeWidth={5} />
          <Stomach s={1} mood="happy" />
        </g>
        <Tag x={200} y={830} text="PERUT AMAN" bg={DH.teal} s={spr(t, EV.perut, 9, 260)} size={22} />
        {/* bantal dipeluk di depan badan */}
        <g transform={`translate(540 ${1120 - pil * 40}) rotate(${-3 + Math.sin(t * 2) * 2}) scale(${pil * 1.05})`}>
          <Pillow />
          {[0, 1, 2, 3, 4].map((g) => (
            <Germ key={g} t={t} i={g} x={-100 + g * 50} y={-20 + (g % 2) * 40} s={spr(t, EV.bantalmu - 0.1 + g * 0.08, 9, 260) * 0.9} />
          ))}
        </g>
        <g transform={`translate(870 ${1000 + Math.sin(t * 1.7) * 6}) scale(${spr(t, EV.bantalmu, 9, 240) * 0.45})`}>
          <Magnifier id="pnm" r={100}>
            <rect x={-110} y={-110} width={220} height={220} fill="#FFE3A8" />
            <Germ t={t} i={9} x={0} y={0} s={2} />
          </Magnifier>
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
