// "Ketek Hitam Padahal Rajin Luluran?" — adegan. Ciri khas video ini: penampang kulit dengan MELANOSIT yang memompa pigmen
// saat kulit iritasi (gesekan, cabut bulu, deodoran), lalu krim malam "menahan" pigmen.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../ketiak.json";
import { Card, E, K, Pill, SANS, SERIF, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, Bust, CommentSticker, CauseCards, LockStrip, Poll, SKIN, SalahScene, ToneScale, Tracker, win } from "../body/common";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const KT = { lilac: "#9C7BFF", lilac2: "#E9E0FF", peach: "#FFB38A", peach2: "#FFE6D6", mel: "#6B3E26", melL: "#9A6343", leaf: "#7BC043" };

// ------------------------------------------------------------------ properti
/** pinset; gap 0 = menjepit */
export const Tweezers: React.FC<{ gap?: number; s?: number }> = ({ gap = 14, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d={`M-10 -150 L${-4 - gap} 0 L${-4 - gap * 0.2} 6`} fill="none" stroke={K.ink} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" />
    <path d={`M-10 -150 L${-4 - gap} 0 L${-4 - gap * 0.2} 6`} fill="none" stroke="#C9CED8" strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
    <path d={`M10 -150 L${4 + gap} 0 L${4 + gap * 0.2} 6`} fill="none" stroke={K.ink} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" />
    <path d={`M10 -150 L${4 + gap} 0 L${4 + gap * 0.2} 6`} fill="none" stroke="#E4E8EF" strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
    <circle cy={-150} r={14} fill={KT.lilac} stroke={K.ink} strokeWidth={4} />
  </g>
);
/** pisau cukur generik */
export const Razor: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <rect x={-12} y={-10} width={24} height={150} rx={12} fill={KT.lilac} stroke={K.ink} strokeWidth={5} />
    <rect x={-6} y={30} width={12} height={70} rx={6} fill="#fff" opacity={0.5} />
    <rect x={-62} y={-50} width={124} height={44} rx={14} fill="#F4F5F9" stroke={K.ink} strokeWidth={5} />
    <path d="M-50 -38 L50 -38 M-50 -24 L50 -24" stroke="#9AA3B5" strokeWidth={4} strokeLinecap="round" />
  </g>
);
/** deodoran semprot generik */
const Spray: React.FC<{ s?: number; c?: string; flower?: boolean; label?: string }> = ({ s = 1, c = KT.lilac, flower, label }) => (
  <g transform={`scale(${s})`}>
    <rect x={-44} y={-90} width={88} height={190} rx={26} fill={c} stroke={K.ink} strokeWidth={5} />
    <rect x={-34} y={-140} width={68} height={56} rx={12} fill="#F4F5F9" stroke={K.ink} strokeWidth={5} />
    <rect x={10} y={-132} width={22} height={16} rx={4} fill={K.ink} />
    <rect x={-30} y={-40} width={60} height={70} rx={12} fill="#fff" opacity={0.85} />
    {flower ? (
      <g transform="translate(0 -6)">
        {[0, 72, 144, 216, 288].map((a) => (
          <ellipse key={a} cx={0} cy={-11} rx={7} ry={11} fill={K.pink} transform={`rotate(${a})`} />
        ))}
        <circle r={6} fill={K.yellow} />
      </g>
    ) : (
      <text y={4} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={18} fill={K.ink}>
        {label ?? "0%"}
      </text>
    )}
    <rect x={-26} y={-80} width={10} height={160} rx={5} fill="#fff" opacity={0.35} />
  </g>
);
/** jeruk nipis dibelah */
const Lime: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle r={86} fill={KT.leaf} stroke={K.ink} strokeWidth={6} />
    <circle r={70} fill="#E6F7B5" />
    {Array.from({ length: 8 }, (_, i) => (
      <path key={i} d="M0 0 L-22 -62 Q0 -70 22 -62 Z" fill="#C9EB6A" stroke="#F4FFD8" strokeWidth={3} transform={`rotate(${i * 45})`} />
    ))}
    <circle r={10} fill="#F4FFD8" />
  </g>
);
/** melanosit: sel bercabang (seperti bintang laut) dengan butir pigmen di ujung cabang — pump 0-1 berdenyut */
const Melano: React.FC<{ x: number; y: number; pump: number; t: number; seed: number }> = ({ x, y, pump, t, seed }) => {
  const b = 1 + pump * 0.15 * (0.5 + 0.5 * Math.sin(t * 9 + seed));
  const arms = [-150, -115, -80, -50, -20, 15];
  return (
    <g transform={`translate(${x} ${y}) scale(${b})`}>
      {arms.map((a, i) => {
        const r = (a * Math.PI) / 180;
        const L = 62 + (i % 2) * 14;
        const ex = Math.cos(r) * L, ey = Math.sin(r) * L * 0.8;
        const wv = Math.sin(t * 3 + i + seed) * 5;
        return (
          <g key={i}>
            <path d={`M0 0 Q${ex * 0.5 + wv} ${ey * 0.5 - 8} ${ex} ${ey}`} fill="none" stroke={K.ink} strokeWidth={13} strokeLinecap="round" />
            <path d={`M0 0 Q${ex * 0.5 + wv} ${ey * 0.5 - 8} ${ex} ${ey}`} fill="none" stroke="#C48A62" strokeWidth={8} strokeLinecap="round" />
            <circle cx={ex} cy={ey} r={6} fill={KT.mel} />
          </g>
        );
      })}
      <path d="M-30 4 Q-34 -18 -8 -22 Q22 -26 30 -2 Q32 18 4 20 Q-26 22 -30 4 Z" fill="#C48A62" stroke={K.ink} strokeWidth={4} />
      <ellipse cx={2} cy={-1} rx={11} ry={8} fill="#E8B58E" />
    </g>
  );
};
/** kaus; loose 0-1 melonggar */
const Shirt: React.FC<{ loose: number; c?: string }> = ({ loose, c = KT.lilac }) => {
  const w = 150 + loose * 60;
  const sl = 70 + loose * 40;
  return (
    <path
      d={`M${-w / 2} -150 L-40 -175 Q0 -150 40 -175 L${w / 2} -150 L${w / 2 + sl} -60 L${w / 2 + sl - 40} -30 L${w / 2} -70 L${w / 2 + loose * 20} 170 L${-w / 2 - loose * 20} 170 L${-w / 2} -70 L${-w / 2 - sl + 40} -30 L${-w / 2 - sl} -60 Z`}
      fill={c} stroke={K.ink} strokeWidth={6} strokeLinejoin="round"
    />
  );
};
const NoSign: React.FC<{ p: number; r?: number }> = ({ p, r = 120 }) => (
  <g transform={`scale(${p})`} opacity={Math.min(1, p * 2)}>
    <circle r={r} fill="none" stroke={K.red} strokeWidth={22} />
    <path d={`M${-r * 0.7} ${-r * 0.7} L${r * 0.7} ${r * 0.7}`} stroke={K.red} strokeWidth={22} strokeLinecap="round" />
  </g>
);

// ================================================================== 1. HOOK: ketek gelap di frame 0 + kaca pembesar + "KAMU DEKIL?" dicoret
export const Hook: React.FC<P> = ({ t }) => {
  const AX = 650, AY = 860, S = 0.62;
  const scrub = ip(t, [EV.luluran - 0.1, EV.luluran + 0.2], [0, 1]) * (1 - ip(t, [EV.bukan, EV.bukan + 0.3], [0, 1]));
  const sx = Math.sin(t * 22) * 26 * scrub;
  const dekil = spr(t, EV.dekil - 0.35, 11, 200);
  const cross = ip(t, [EV.dekil + 0.25, EV.dekil + 0.55], [0, 1], E.io);
  const bukan = spr(t, EV.dekil + 0.45, 9, 260);
  const lens = 1 + Math.sin(t * 2.2) * 0.04;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={AX - 80} cy={AY + 20} r={300} fill={K.white} opacity={0.55} />
        <g transform={`translate(${AX} ${AY}) scale(${S})`}>
          <Bust t={t} dark={1} lift={1} mood={bukan > 0.5 ? "ok" : "sad"} blush={0.3} />
        </g>
        {/* spons luluran menggosok */}
        {scrub > 0.01 ? (
          <g transform={`translate(${AX + 30 + sx} ${AY + 10}) rotate(${-20 + sx * 0.3})`} opacity={scrub}>
            <ellipse rx={62} ry={40} fill="#FFD36E" stroke={K.ink} strokeWidth={5} />
            {[[-30, -8], [-6, 10], [18, -12], [32, 8], [-16, -22]].map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r={5} fill="#E6A93A" />
            ))}
            {[0, 1, 2, 3].map((i) => {
              const a = (t * 1.6 + i * 0.25) % 1;
              return <circle key={i} cx={-40 + i * 30} cy={-50 - a * 70} r={8 + i * 2} fill="#fff" stroke={K.sky} strokeWidth={3} opacity={1 - a} />;
            })}
          </g>
        ) : null}
        {/* kaca pembesar: ketek tetap gelap */}
        <g transform={`translate(${AX + 185} ${AY - 165}) scale(${lens})`}>
          <path d="M70 70 L135 135" stroke={K.ink} strokeWidth={26} strokeLinecap="round" />
          <path d="M70 70 L135 135" stroke={KT.lilac} strokeWidth={14} strokeLinecap="round" />
          <clipPath id="kthlens">
            <circle r={96} />
          </clipPath>
          <circle r={96} fill={SKIN.base} />
          <g clipPath="url(#kthlens)">
            <ellipse cx={-6} cy={14} rx={92} ry={64} fill={SKIN.dark} opacity={0.85} />
            {Array.from({ length: 14 }, (_, i) => (
              <path key={i} d={`M${-70 + i * 11} ${-10 + rnd(`kh${i}`) * 50} q4 -12 ${2 + rnd(`kq${i}`) * 6} -22`} stroke="#3A2418" strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.6} />
            ))}
          </g>
          <circle r={96} fill="none" stroke={K.ink} strokeWidth={10} />
          <path d="M-60 -50 A80 80 0 0 1 -10 -82" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.7} />
        </g>
        {/* KAMU DEKIL? -> dicoret -> BUKAN! */}
        {dekil > 0.01 ? (
          <g transform={`translate(255 700) rotate(-8) scale(${dekil})`}>
            <rect x={-150} y={-46} width={300} height={92} rx={22} fill={K.white} stroke={K.ink} strokeWidth={5} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={42} fill={K.ink2}>
              KAMU DEKIL?
            </text>
            <path d={`M-140 6 L${-140 + 280 * cross} ${6 - 8 * cross}`} stroke={K.red} strokeWidth={14} strokeLinecap="round" />
          </g>
        ) : null}
        {bukan > 0.01 ? (
          <g transform={`translate(225 800) rotate(${-4 + (1 - bukan) * 20}) scale(${bukan})`}>
            <rect x={-110} y={-42} width={220} height={84} rx={42} fill={K.ink} transform="translate(0 6)" />
            <rect x={-110} y={-42} width={220} height={84} rx={42} fill={K.red} stroke={K.ink} strokeWidth={5} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={K.white}>
              BUKAN!
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.dekil + 0.45} x={225} y={800} n={10} r={150} c={K.yellow} />
        <LockStrip
          t={t}
          hot={ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.1], [0, 1])}
          color={KT.lilac}
          title="3 PENYEBAB"
          sub={["tonton sampai no. 3", "no. 3 kamu pakai tiap pagi"]}
          teaser={
            <g transform={`rotate(${t * 40})`}>
              <circle r={14} fill={K.yellow} stroke={K.ink} strokeWidth={3} />
              {Array.from({ length: 8 }, (_, i) => (
                <path key={i} d="M0 -20 L0 -27" stroke={K.orange} strokeWidth={4} strokeLinecap="round" transform={`rotate(${i * 45})`} />
              ))}
            </g>
          }
        />
        <CommentSticker t={t} t0={EV.ketiga + 0.35} x={600} y={1058} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={KT.lilac} rot={-3} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-2} size={0.9} kicker="PADAHAL RAJIN LULURAN" color={KT.lilac} hl={KT.lilac2} lines={[["Ketek"], [{ i: "hitam?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. DIGOSOK JERUK NIPIS (gosokan makin kencang, air jeruk menetes, kulit memerah)
export const Gosok: React.FC<P> = ({ t }) => {
  const cx = 520, cy = 900;
  const on = spr(t, EV.gosok - 0.2, 12, 160);
  const sp = ip(t, [EV.gosok, EV.jeruk + 0.6], [8, 26]);
  const a0 = Math.max(0, t - EV.gosok);
  const lx = Math.sin(a0 * sp) * 130;
  const red = ip(t, [EV.gosok + 0.2, EV.jeruk + 0.9], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(${cx} ${cy})`}>
          <ellipse rx={360} ry={230} fill={SKIN.base} stroke={K.ink} strokeWidth={6} />
          <ellipse cy={10} rx={250} ry={150} fill={SKIN.dark} opacity={0.75} />
          <ellipse cy={10} rx={260} ry={160} fill={K.red} opacity={red * 0.2} />
          {Array.from({ length: 10 }, (_, i) => {
            const p = ip(t, [EV.gosok + 0.3 + i * 0.08, EV.gosok + 0.6 + i * 0.08], [0, 1]);
            return <path key={i} d={`M${-200 + i * 44} ${-60 + rnd(`gs${i}`) * 120} l18 ${8 - rnd(`gz${i}`) * 16}`} stroke={K.red} strokeWidth={5} strokeLinecap="round" opacity={p * 0.8} />;
          })}
          {/* tetesan air jeruk */}
          {Array.from({ length: 8 }, (_, i) => {
            const ph = (a0 * 1.4 + i / 8) % 1;
            if (a0 < 0.15) return null;
            return <path key={i} d="M0 -12 Q8 0 0 8 Q-8 0 0 -12 Z" fill="#D8F27A" stroke={K.ink} strokeWidth={2} transform={`translate(${lx + (rnd(`gd${i}`) - 0.5) * 150} ${40 + ph * 220})`} opacity={1 - ph} />;
          })}
          <g transform={`translate(${lx} ${-20 + (1 - on) * -500}) rotate(${lx * 0.12})`}>
            <Lime s={1.05} />
          </g>
          {/* garis gerak */}
          {[0, 1, 2].map((i) => (
            <path key={i} d={`M${-220} ${-130 + i * 26} L${-150} ${-130 + i * 26}`} stroke={K.ink} strokeWidth={6} strokeLinecap="round" opacity={on * 0.5 * (0.5 + 0.5 * Math.sin(a0 * sp + i))} transform={`translate(${lx > 0 ? 0 : 370} 0)`} />
          ))}
        </g>
        <Pill t={t} t0={EV.gosok + 0.05} x={260} y={700} text="GOSOK KERAS" bg={K.orange} rot={-6} size={30} />
        <Pill t={t} t0={EV.jeruk + 0.1} x={760} y={1130} text="PERIH..." bg={K.red} rot={5} size={30} />
        <CommentSticker t={t} t0={ST.gosok + 0.45} t1={ST.salah} x={320} y={1175} text="Kamu pernah juga?" word="PERNAH" color={KT.lilac} rot={-3} />
      </Stage2>
      <Title2 t={t} t0={ST.gosok - 0.05} kicker="TERUS..." color={K.orange} lines={[["Digosok"], [{ i: "jeruk nipis?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="jangan digosok kasar!" bg={["#D9CCFF", KT.lilac]} ray={["#B9A2FF", "#CDBDFF"]} dot={K.pink} />
  </AbsoluteFill>
);

// ================================================================== 4. AKIBAT: penampang kulit — digosok → iritasi → melanosit memompa pigmen → permukaan menggelap
export const Akibat: React.FC<P> = ({ t }) => {
  const X0 = 110, X1 = 930, TOP = 740, MID = 870, BOT = 1080;
  const rub = ip(t, [EV.digosok - 0.1, EV.digosok + 0.2], [0, 1]) * (1 - ip(t, [EV.iritasi + 0.2, EV.iritasi + 0.5], [0, 1]));
  const rx = Math.sin(t * 20) * 220 * rub;
  const irr = ip(t, [EV.digosok + 0.2, EV.iritasi + 0.4], [0, 1]);
  const pump = ip(t, [EV.iritasi + 0.1, EV.iritasi + 0.6], [0, 1]);
  const dark = ip(t, [EV.iritasi + 0.4, EV.gelap + 0.5], [0, 1], E.io);
  const cells = [210, 400, 610, 810];
  return (
    <AbsoluteFill>
      <Stage2>
        <clipPath id="ktak">
          <rect x={X0} y={TOP - 90} width={X1 - X0} height={BOT - TOP + 90} rx={34} />
        </clipPath>
        <Card x={X0} y={TOP - 90} w={X1 - X0} h={BOT - TOP + 90} r={34} fill={K.white} />
        <g clipPath="url(#ktak)">
          <rect x={X0} y={TOP - 90} width={X1 - X0} height={110} fill="#F6F1FF" />
          {/* lapisan atas (epidermis) dengan permukaan bergelombang */}
          <path d={`M${X0} ${TOP} ${Array.from({ length: 18 }, (_, i) => `Q${X0 + i * 48 + 24} ${TOP - 12} ${X0 + (i + 1) * 48} ${TOP}`).join(" ")} L${X1} ${MID} L${X0} ${MID} Z`} fill={SKIN.light} />
          <rect x={X0} y={MID} width={X1 - X0} height={BOT - MID} fill="#F6B6A4" />
          <path d={`M${X0} ${MID} ${Array.from({ length: 9 }, (_, i) => `Q${X0 + i * 92 + 46} ${MID + 26} ${X0 + (i + 1) * 92} ${MID}`).join(" ")}`} fill="none" stroke={SKIN.line} strokeWidth={4} />
          {/* pembuluh di dermis */}
          <path d={`M${X0} ${BOT - 60} C 300 ${BOT - 110}, 600 ${BOT - 10}, ${X1} ${BOT - 70}`} fill="none" stroke="#E0707A" strokeWidth={10} opacity={0.5} />
          {/* radang iritasi */}
          <rect x={X0} y={TOP - 10} width={X1 - X0} height={MID - TOP + 30} fill={K.red} opacity={irr * 0.18 * (0.8 + 0.2 * Math.sin(t * 8))} />
          {/* pigmen naik dari melanosit */}
          {cells.map((cx, ci) =>
            Array.from({ length: 9 }, (_, k) => {
              const st = EV.iritasi + 0.15 + k * 0.17 + ci * 0.05;
              const p = ip(t, [st, st + 0.9], [0, 1], E.out);
              if (p <= 0) return null;
              const tx = cx + (rnd(`mx${ci}${k}`) - 0.5) * 150;
              const ty = TOP + 18 + rnd(`my${ci}${k}`) * 70;
              return <circle key={`${ci}-${k}`} cx={cx + (tx - cx) * p} cy={MID - 6 + (ty - MID + 6) * p} r={7 + rnd(`mr${ci}${k}`) * 5} fill={KT.mel} opacity={0.9} />;
            }),
          )}
          {/* permukaan menggelap */}
          <path d={`M${X0} ${TOP} ${Array.from({ length: 18 }, (_, i) => `Q${X0 + i * 48 + 24} ${TOP - 12} ${X0 + (i + 1) * 48} ${TOP}`).join(" ")} L${X1} ${TOP + 70} L${X0} ${TOP + 70} Z`} fill={KT.melL} opacity={dark * 0.55} />
          {cells.map((cx, i) => (
            <Melano key={i} x={cx} y={MID - 2} pump={pump} t={t} seed={i} />
          ))}
          {/* spons kasar menggesek permukaan */}
          {rub > 0.01 ? (
            <g transform={`translate(${520 + rx} ${TOP - 40})`} opacity={rub}>
              <rect x={-90} y={-34} width={180} height={56} rx={20} fill="#FFD36E" stroke={K.ink} strokeWidth={5} />
              {Array.from({ length: 7 }, (_, i) => (
                <path key={i} d={`M${-78 + i * 26} 22 l8 10 l8 -10`} fill="#E6A93A" stroke={K.ink} strokeWidth={3} strokeLinejoin="round" />
              ))}
            </g>
          ) : null}
          {/* tanda iritasi di permukaan */}
          {Array.from({ length: 6 }, (_, i) => {
            const p = spr(t, EV.digosok + 0.25 + i * 0.1, 9, 260);
            return (
              <g key={i} transform={`translate(${180 + i * 130} ${TOP - 6}) scale(${p})`}>
                <path d="M-12 -4 L-4 -16 L4 -4 L12 -16" fill="none" stroke={K.red} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
              </g>
            );
          })}
        </g>
        <rect x={X0} y={TOP - 90} width={X1 - X0} height={BOT - TOP + 90} rx={34} fill="none" stroke={K.ink} strokeWidth={5} />
        {/* label */}
        <g opacity={ip(t, [EV.iritasi + 0.2, EV.iritasi + 0.5], [0, 1])}>
          <path d={`M${cells[3] + 30} ${MID + 30} L${cells[3] + 50} ${MID + 120}`} stroke={K.ink} strokeWidth={3} strokeDasharray="6 6" />
          <rect x={cells[3] - 100} y={MID + 116} width={200} height={50} rx={25} fill={K.ink} />
          <text x={cells[3]} y={MID + 150} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill={K.white}>
            sel pigmen
          </text>
        </g>
        <Pill t={t} t0={EV.iritasi} x={300} y={632} text="IRITASI" bg={K.red} rot={-5} size={30} />
        <Pill t={t} t0={EV.iritasi + 0.6} x={700} y={632} text="PIGMEN NAIK" bg={KT.mel} rot={4} size={28} />
        <g opacity={spr(t, EV.iritasi + 0.3, 12, 160)}>
          <ToneScale x={200} y={1120} v={0.25 + dark * 0.6} label="warna ketiak" w={420} />
        </g>
        <Pill t={t} t0={EV.gelap + 0.1} x={790} y={1145} text="MAKIN GELAP" bg={KT.mel} rot={-4} size={26} />
        <text x={130} y={1222} fontFamily={SANS} fontWeight={600} fontSize={20} fill={K.ink2} opacity={0.8}>
          *ilustrasi
        </text>
      </Stage2>
      <Title2 t={t} t0={ST.akibat - 0.05} kicker="MALAH" color={K.red} hl={K.pink2} lines={[["Iritasi,"], ["makin", { i: "gelap" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. SEBAB: 3 kartu terkunci → flip, tiap kartu punya aksi kecil
const causeArt = (i: number, a: number, t: number) => {
  if (i === 0) {
    // baju ketat menggesek kulit: kain bergeser, percik panas
    const sh = Math.sin(t * 10) * 18;
    return (
      <g>
        <path d="M-120 20 Q0 -10 120 20 L120 90 L-120 90 Z" fill={SKIN.base} stroke={K.ink} strokeWidth={4} />
        <path d="M-130 6 Q0 -24 130 6" fill="none" stroke={SKIN.dark} strokeWidth={14} opacity={0.6} />
        <g transform={`translate(${sh} 0)`}>
          <path d="M-140 -80 L140 -80 L140 -8 Q0 -40 -140 -8 Z" fill={KT.lilac} stroke={K.ink} strokeWidth={4} />
          {[-100, -60, -20, 20, 60, 100].map((x) => (
            <path key={x} d={`M${x} -74 L${x + 10} -26`} stroke="#fff" strokeWidth={4} opacity={0.4} />
          ))}
        </g>
        {[-60, 0, 60].map((x, k) => {
          const ph = (t * 2.2 + k * 0.33) % 1;
          return (
            <g key={k} transform={`translate(${x} ${-6 - ph * 40}) scale(${0.6 + ph * 0.4})`} opacity={(1 - ph) * Math.min(1, a * 3)}>
              <Spark s={0.8} c={K.orange} />
            </g>
          );
        })}
      </g>
    );
  }
  if (i === 1) {
    // pinset mencabut bulu (pop!) lalu titik merah
    const cyc = (t * 0.9) % 1;
    const pull = ip(cyc, [0.3, 0.55], [0, 1], E.in);
    return (
      <g>
        <rect x={-120} y={10} width={240} height={80} fill={SKIN.base} />
        <path d="M-120 10 L120 10" stroke={K.ink} strokeWidth={4} />
        {[-70, -30, 40, 80].map((x, k) => (
          <path key={k} d={`M${x} 10 q6 -22 ${2 + k} -40`} stroke="#3A2418" strokeWidth={4} fill="none" strokeLinecap="round" />
        ))}
        <path d={`M6 ${10 - pull * 60} q6 -22 2 -44`} stroke="#3A2418" strokeWidth={4} fill="none" strokeLinecap="round" />
        <circle cx={6} cy={14} r={5 + pull * 5} fill={K.red} opacity={pull} />
        <g transform={`translate(6 ${-30 - pull * 60})`}>
          <Tweezers gap={pull > 0 || cyc > 0.25 ? 2 : 14} s={0.55} />
        </g>
        {[-60, 60].map((x, k) => (
          <circle key={k} cx={x} cy={30} r={6} fill={K.red} opacity={0.7} />
        ))}
      </g>
    );
  }
  // deodoran disemprot: kabut + titik iritasi muncul
  const mist = (t * 1.2) % 1;
  return (
    <g>
      <rect x={-120} y={30} width={240} height={60} fill={SKIN.base} />
      <path d="M-120 30 L120 30" stroke={K.ink} strokeWidth={4} />
      <g transform="translate(-62 -10) rotate(-25)">
        <Spray s={0.42} flower />
      </g>
      {Array.from({ length: 10 }, (_, k) => {
        const ph = (mist + k / 10) % 1;
        return <circle key={k} cx={-30 + ph * 120} cy={-40 + ph * 60 + (rnd(`sp${k}`) - 0.5) * 50 * ph} r={4 + ph * 8} fill="#fff" stroke={KT.lilac} strokeWidth={2} opacity={1 - ph} />;
      })}
      {Array.from({ length: 5 }, (_, k) => {
        const p = ip(a, [0.2 + k * 0.1, 0.4 + k * 0.1], [0, 1]);
        return <circle key={k} cx={10 + k * 22} cy={44 + (k % 2) * 16} r={6 * p} fill={K.red} opacity={0.8} />;
      })}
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
        id="kt"
        color={KT.lilac}
        hot="TIAP PAGI!"
        art={causeArt}
        items={[
          { t0: EV.open1, a: "Baju terlalu ketat", b: "gesekan tiap kamu gerak", c: KT.lilac2 },
          { t0: EV.open2, a: "Bulu dicabut/dicukur", b: "kasar = kulit luka kecil", c: KT.peach2 },
          { t0: EV.open3, a: "Deodoran bikin iritasi", b: "dipakai tiap hari", c: "#FFE0E8" },
        ]}
      />
    </Stage2>
    <Title2 t={t} t0={ST.sebab - 0.05} kicker="PENYEBAB" color={KT.lilac} hl={KT.lilac2} lines={[["3", "penyebab"], [{ i: "ketek hitam" }]]} />
  </AbsoluteFill>
);

// ================================================================== 6. CARA: 4 langkah, tiap panel punya aksi sendiri
export const Cara: React.FC<P> = ({ t }) => {
  const b1 = EV.pilih - 0.1, b2 = EV.oles - 0.1, b3 = EV.pakai_baju - 0.1;
  const step = t < b1 ? 0 : t < b2 ? 1 : t < b3 ? 2 : 3;
  const w0 = win(t, ST.cara, b1 + 0.05), w1 = win(t, b1, b2 + 0.05), w2 = win(t, b2, b3 + 0.05), w3 = win(t, b3, 99);
  const CX = 510, CY = 900;
  // langkah 1
  const no = spr(t, EV.stop - 0.05, 8, 260);
  const heal = ip(t, [EV.stop + 0.4, EV.pilih - 0.2], [0, 1]);
  // langkah 2
  const xA = spr(t, EV.pewangi + 0.05, 9, 260);
  // langkah 3
  const lid = ip(t, [EV.krim - 0.1, EV.krim + 0.3], [0, 1], E.out);
  const m1 = spr(t, EV.niacinamide, 11, 200);
  const m2 = spr(t, EV.alpha, 11, 200);
  const block = ip(t, [EV.niacinamide + 0.2, EV.alpha + 0.8], [0, 1]);
  const moon = spr(t, EV.malam - 0.05, 12, 140);
  // langkah 4
  const loose = ip(t, [EV.longgar - 0.2, EV.longgar + 0.4], [0, 1], E.back);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* 1. STOP CABUT */}
        {w0 > 0.01 ? (
          <g opacity={w0}>
            <g transform={`translate(${CX} ${CY + 80})`}>
              <rect x={-330} y={0} width={660} height={160} rx={30} fill={SKIN.base} stroke={K.ink} strokeWidth={5} />
              {Array.from({ length: 9 }, (_, i) => (
                <g key={i} transform={`translate(${-260 + i * 65} 0)`}>
                  <circle cy={20} r={14} fill={K.red} opacity={0.6 * (1 - heal)} />
                  <path d={`M0 0 q6 -20 ${2 + (i % 3)} -${30 + heal * 20}`} stroke="#3A2418" strokeWidth={4} fill="none" strokeLinecap="round" opacity={heal} />
                </g>
              ))}
              <text y={120} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={26} fill={K.ink2}>
                {heal > 0.5 ? "kulit sempat pulih" : "luka kecil tiap dicabut"}
              </text>
            </g>
            <g transform={`translate(${CX} ${CY - 60})`}>
              <g transform={`translate(0 90) rotate(${-18 + Math.sin(t * 6) * 4})`}>
                <Tweezers s={1.5} gap={10} />
              </g>
              <NoSign p={no} r={150} />
            </g>
          </g>
        ) : null}
        {/* 2. DEO LEMBUT */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            {[0, 1].map((k) => {
              const x = k ? 690 : 330;
              const s = spr(t, b1 + 0.05 + k * 0.12, 12, 170);
              return (
                <g key={k} transform={`translate(${x} ${CY}) scale(${s})`}>
                  <circle r={165} fill={k ? K.mint : "#FFE0E8"} />
                  {!k
                    ? [0, 1, 2].map((j) => {
                        const ph = (t * 0.8 + j / 3) % 1;
                        return <path key={j} d={`M${-50 + j * 50} ${-150 - ph * 60} q14 -16 0 -30 q-14 -16 0 -30`} fill="none" stroke={K.pink} strokeWidth={6} strokeLinecap="round" opacity={1 - ph} />;
                      })
                    : null}
                  <Spray s={1.15} c={k ? "#9DE3D0" : "#FFB3C8"} flower={!k} label={k ? "TANPA" : undefined} />
                  <text y={240} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink}>
                    {k ? "tanpa pewangi" : "berpewangi"}
                  </text>
                  {k ? (
                    <g transform="translate(110 -150)" opacity={xA}>
                      <circle r={40 * xA} fill={K.teal} stroke={K.ink} strokeWidth={4} />
                      <g transform="scale(1.1)">
                        <Tick p={xA} size={34} />
                      </g>
                    </g>
                  ) : (
                    <g transform="translate(110 -150)">
                      <circle r={40 * xA} fill={K.red} stroke={K.ink} strokeWidth={4} />
                      <path d="M-14 -14 L14 14 M14 -14 L-14 14" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={xA} />
                    </g>
                  )}
                </g>
              );
            })}
          </g>
        ) : null}
        {/* 3. KRIM MALAM: bahan aktif menahan transfer pigmen */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            {/* langit malam di belakang */}
            <g opacity={moon}>
              <rect x={110} y={620} width={820} height={250} rx={34} fill="#3B3470" />
              <g transform={`translate(830 ${700 + (1 - moon) * 80})`}>
                <circle r={46} fill="#FFE9A8" />
                <circle cx={18} cy={-12} r={42} fill="#3B3470" />
              </g>
              {Array.from({ length: 9 }, (_, i) => (
                <g key={i} transform={`translate(${150 + rnd(`st${i}`) * 600} ${650 + rnd(`sy${i}`) * 180}) scale(${0.4 + 0.3 * Math.sin(t * 4 + i)})`}>
                  <Spark s={0.7} c="#FFE9A8" />
                </g>
              ))}
            </g>
            {/* toples krim */}
            <g transform="translate(260 760)">
              <g transform={`translate(${-lid * 70} ${-lid * 70}) rotate(${-lid * 25})`}>
                <rect x={-80} y={-60} width={160} height={40} rx={14} fill={KT.lilac} stroke={K.ink} strokeWidth={5} />
              </g>
              <rect x={-90} y={-22} width={180} height={100} rx={22} fill="#fff" stroke={K.ink} strokeWidth={5} />
              <path d="M-70 -22 Q-30 -50 0 -30 Q40 -54 70 -22 Z" fill="#FFF7F0" stroke={K.ink} strokeWidth={4} opacity={lid} />
              <text y={42} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.ink2}>
                krim ketiak
              </text>
            </g>
            {/* bahan aktif */}
            {[
              { p: m1, l: "NIACINAMIDE", x: 560, y: 700, c: K.teal },
              { p: m2, l: "ALPHA ARBUTIN", x: 560, y: 780, c: KT.lilac },
            ].map((m, k) => (
              <g key={k} transform={`translate(${m.x} ${m.y}) scale(${m.p})`} opacity={Math.min(1, m.p * 2)}>
                <rect x={-175} y={-30} width={350} height={60} rx={30} fill={m.c} stroke={K.ink} strokeWidth={4} />
                <path d="M-150 -12 l14 -8 l14 8 l0 16 l-14 8 l-14 -8 Z" fill="none" stroke="#fff" strokeWidth={4} />
                <text x={20} y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill="#fff">
                  {m.l}
                </text>
              </g>
            ))}
            {/* penampang mini: pigmen terhalang perisai */}
            <g transform="translate(0 0)">
              <rect x={110} y={900} width={820} height={200} rx={30} fill={SKIN.light} stroke={K.ink} strokeWidth={5} />
              <rect x={113} y={1020} width={814} height={77} rx={0} fill="#F6B6A4" />
              {[260, 520, 780].map((cx, i) => (
                <React.Fragment key={i}>
                  <Melano x={cx} y={1040} pump={0.4} t={t} seed={i} />
                  {Array.from({ length: 4 }, (_, k) => {
                    const ph = (t * 0.9 + k / 4 + i * 0.2) % 1;
                    const stop = 1000 - (1 - block) * 80;
                    const y = Math.max(stop, 1020 - ph * 110);
                    const held = y <= stop + 1 && block > 0.3;
                    return <circle key={k} cx={cx + (k - 1.5) * 26} cy={y} r={8} fill={KT.mel} opacity={held ? 0.4 : 0.9} />;
                  })}
                  
                </React.Fragment>
              ))}
              <path d={`M130 ${1000 - (1 - block) * 0} L910 1000`} stroke={K.teal} strokeWidth={10} strokeDasharray="26 14" strokeLinecap="round" opacity={block} strokeDashoffset={-t * 40} />
              <text x={520} y={950} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} fill={K.ink2} opacity={block}>
                bantu menahan pigmen naik*
              </text>
            </g>
            <text x={130} y={1210} fontFamily={SANS} fontWeight={600} fontSize={20} fill={K.ink2} opacity={0.8}>
              *ilustrasi
            </text>
            <Pill t={t} t0={EV.malam} x={800} y={852} text="TIAP MALAM" bg="#3B3470" rot={-4} size={24} />
          </g>
        ) : null}
        {/* 4. BAJU LONGGAR: udara mengalir, gesekan turun */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <g transform={`translate(${CX - 90} ${CY + 10})`}>
              <Shirt loose={loose} />
              {Array.from({ length: 5 }, (_, i) => {
                const ph = (t * 1.3 + i / 5) % 1;
                return <path key={i} d={`M${-260 + ph * 520} ${-60 + i * 30} q20 -12 40 0 q20 12 40 0`} fill="none" stroke={K.sky} strokeWidth={6} strokeLinecap="round" opacity={loose * (1 - Math.abs(ph - 0.5) * 2)} />;
              })}
            </g>
            <g transform="translate(790 760)">
              <rect x={-60} y={0} width={120} height={300} rx={26} fill={K.white} stroke={K.ink} strokeWidth={5} />
              <rect x={-44} y={16 + (1 - (1 - loose * 0.75)) * 268} width={88} height={(1 - loose * 0.75) * 268} rx={16} fill={loose > 0.5 ? K.teal : K.red} />
              <text y={340} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={K.ink}>
                gesekan
              </text>
            </g>
            <Pill t={t} t0={EV.longgar + 0.1} x={420} y={1150} text="LONGGAR = ADEM" bg={K.teal} rot={-3} size={28} />
          </g>
        ) : null}
        <Tracker t={t} t0={ST.cara} labels={["STOP CABUT", "DEO LEMBUT", "KRIM MALAM", "BAJU LONGGAR"]} step={step} color={KT.lilac} />
      </Stage2>
      <Title2 t={t} t0={ST.cara - 0.05} kicker="SOLUSINYA" color={K.teal} hl={K.mint} lines={[["4", "langkah"], [{ i: "ketek cerah" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. KAPAN KE DOKTER: tekstur tebal seperti beludru + juga di leher
export const Dokter: React.FC<P> = ({ t }) => {
  const sw = spr(t, EV.tebal - 0.1, 12, 170);
  const vel = ip(t, [EV.beludru - 0.1, EV.beludru + 0.5], [0, 1]);
  const neck = spr(t, EV.leher - 0.1, 12, 170);
  const doc = spr(t, EV.dokter - 0.05, 9, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* sampel tekstur */}
        <g transform={`translate(290 830) scale(${sw * 0.92})`}>
          <circle r={200} fill={K.white} stroke={K.ink} strokeWidth={6} />
          <clipPath id="ktvel">
            <circle r={186} />
          </clipPath>
          <g clipPath="url(#ktvel)">
            <rect x={-200} y={-200} width={400} height={400} fill={SKIN.base} />
            <ellipse rx={170} ry={130} fill={SKIN.dark} />
            {Array.from({ length: 16 }, (_, r) => (
              <path key={r} d={`M-180 ${-130 + r * 17} ${Array.from({ length: 12 }, (_, i) => `q8 ${-6 - vel * 6} 16 0 q8 ${6 + vel * 6} 16 0`).join(" ")}`} fill="none" stroke="#5A3626" strokeWidth={2 + vel * 2} opacity={0.25 + vel * 0.45} />
            ))}
          </g>
          <circle r={200} fill="none" stroke={K.ink} strokeWidth={10} />
          <path d="M170 170 L240 240" stroke={K.ink} strokeWidth={30} strokeLinecap="round" />
        </g>
        <Pill t={t} t0={EV.tebal} x={200} y={640} text="TEBAL" bg={KT.mel} rot={-6} size={30} />
        <Pill t={t} t0={EV.beludru} x={300} y={1045} text="KAYAK BELUDRU" bg={KT.lilac} rot={3} size={28} />
        {/* juga di leher */}
        {neck > 0.01 ? (
          <g transform={`translate(760 840) scale(${neck})`}>
            <circle r={150} fill={K.white} />
            <clipPath id="ktneck">
              <circle r={144} />
            </clipPath>
            <g clipPath="url(#ktneck)">
              <g transform="translate(110 90) scale(0.62)">
                <Bust t={t} dark={0.8} lift={1} neck={0.6 + 0.4 * Math.sin(t * 6)} mood="ok" />
              </g>
            </g>
            <circle r={150} fill="none" stroke={K.ink} strokeWidth={5} />
            <circle cx={110 - 105} cy={90 - 40} r={46 + Math.sin(t * 6) * 6} fill="none" stroke={K.red} strokeWidth={6} strokeDasharray="10 8" />
            <text y={190} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink}>
              muncul di leher
            </text>
          </g>
        ) : null}
        {doc > 0.01 ? (
          <g transform={`translate(540 1165) scale(${doc})`}>
            <rect x={-230} y={-44} width={460} height={88} rx={44} fill={K.ink} transform="translate(0 6)" />
            <rect x={-230} y={-44} width={460} height={88} rx={44} fill={K.teal} stroke={K.ink} strokeWidth={5} />
            <g transform="translate(-170 0)">
              <circle r={28} fill="#fff" stroke={K.ink} strokeWidth={4} />
              <path d="M-12 0 L12 0 M0 -12 L0 12" stroke={K.red} strokeWidth={8} strokeLinecap="round" />
            </g>
            <text x={30} y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill="#fff">
              CEK KE DOKTER
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.dokter} x={540} y={1165} n={10} r={160} c={K.yellow} />
      </Stage2>
      <Title2 t={t} t0={ST.dokter - 0.05} kicker="TAPI KALAU..." color={K.red} hl={K.pink2} lines={[["Gelapnya"], [{ i: "tebal?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA: tim cukur vs tim cabut
export const Cta: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Poll
        t={t}
        kamu={EV.kamu_tim}
        atau={EV.atau}
        komen={EV.komen}
        color={KT.lilac}
        a={{ name: "CUKUR", c: K.teal, bg: K.mint, t0: EV.cukur, art: (tt) => <g transform={`rotate(${-20 + Math.sin(tt * 4) * 8}) translate(0 -20)`}><Razor s={1.05} /></g> }}
        b={{ name: "CABUT", c: KT.lilac, bg: KT.lilac2, t0: EV.cabut2, art: (tt) => <g transform={`rotate(${15 + Math.sin(tt * 4 + 1) * 8}) translate(0 70)`}><Tweezers s={1.05} gap={8 + Math.sin(tt * 6) * 6} /></g> }}
      />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU?" color={KT.lilac} hl={KT.lilac2} lines={[["Tim", { i: "cukur" }], ["atau", { i: "cabut?" }]]} />
  </AbsoluteFill>
);
