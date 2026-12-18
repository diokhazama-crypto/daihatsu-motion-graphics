// "Foundation 2 Jam Jadi Gelap" (versi 20 dtk, tema pink) — adegan.
// Ciri khas: karakter chibi yang sama di hook (wajah belah dua pagi vs 2 jam), rak swatch + keranjang, tetes foundation dikerubungi O₂.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../fpink.json";
import { Card, E, K, Pill, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, SalahScene } from "../body/common";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const FP = { pink: "#FF4F8B", rose: "#FFE3EE", plum: "#3A2340", lilac: "#EADFFB", hair: "#3B2A2E", hair2: "#5B4045" };

const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const mix = (a: string, b: string, p: number) => {
  const A = hex(a), B = hex(b);
  const q = Math.max(0, Math.min(1, p));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * q).toString(16).padStart(2, "0")).join("");
};

// ------------------------------------------------------------------ karakter chibi (pusat wajah 0,0; lebar wajah ±140)
const FACE = "M-138 0 C-138 -102 -80 -152 0 -152 C80 -152 138 -102 138 0 C138 96 72 166 0 166 C-72 166 -138 96 -138 0 Z";
type ChibiProps = { t: number; left: string; right: string; sadR?: number; grey?: number; id: string };
export const Chibi: React.FC<ChibiProps> = ({ t, left, right, sadR = 0, grey = 0, id }) => {
  const blink = Math.abs(Math.sin(t * 0.9 + 0.6)) > 0.988 ? 0.12 : 1;
  const eye = (x: number, side: number) => {
    const droop = side > 0 ? sadR : 0;
    return (
      <g transform={`translate(${x} 22)`}>
        <ellipse rx={31} ry={39 * blink} fill="#fff" stroke={K.ink} strokeWidth={3} />
        <g transform={`scale(1 ${blink})`}>
          <ellipse cy={3} rx={25} ry={32} fill={`url(#iris${id})`} />
          <ellipse cy={4} rx={12} ry={16} fill={FP.plum} />
          <circle cx={-9} cy={-12} r={10} fill="#fff" />
          <circle cx={9} cy={13} r={4.5} fill="#fff" opacity={0.9} />
        </g>
        {/* bulu mata atas + kibasan */}
        <path d={`M-36 ${-14 + droop * 6} Q0 -46 34 ${-18 - droop * 4}`} fill="none" stroke={K.ink} strokeWidth={8} strokeLinecap="round" transform={`scale(${side} 1)`} />
        <path d="M30 -20 L44 -30 M26 -28 L36 -40" stroke={K.ink} strokeWidth={5} strokeLinecap="round" transform={`scale(${side} 1)`} />
        {/* alis */}
        <path d={`M-28 ${-62 - droop * 2} Q0 ${-74 + droop * 10} 30 ${-64 + droop * 12}`} fill="none" stroke={FP.hair} strokeWidth={7} strokeLinecap="round" transform={`scale(${side} 1)`} />
      </g>
    );
  };
  return (
    <g>
      <defs>
        <linearGradient id={`iris${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2A1730" />
          <stop offset="1" stopColor="#8A5A7E" />
        </linearGradient>
        <clipPath id={`L${id}`}>
          <rect x={-300} y={-300} width={300} height={700} />
        </clipPath>
        <clipPath id={`R${id}`}>
          <rect x={0} y={-300} width={300} height={700} />
        </clipPath>
      </defs>
      {/* rambut belakang panjang */}
      <path d="M-160 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 160 -40 L176 250 Q120 290 70 262 L-70 262 Q-120 290 -176 250 Z" fill={FP.hair} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      {/* badan: blus lilac + kerah */}
      <path d="M-34 150 L-34 196 Q-150 206 -196 270 L-210 340 L210 340 L196 270 Q150 206 34 196 L34 150 Z" fill={FP.lilac} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M-34 150 L-34 196 L0 214 L34 196 L34 150 Z" fill={left} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-40 196 L0 230 L-30 262 L-82 214 Z M40 196 L0 230 L30 262 L82 214 Z" fill="#fff" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      {/* telinga + anting mutiara */}
      {[-1, 1].map((s) => (
        <g key={s}>
          <ellipse cx={s * 136} cy={22} rx={18} ry={26} fill={s < 0 ? left : right} stroke={K.ink} strokeWidth={5} />
          <circle cx={s * 140} cy={56} r={9} fill="#fff" stroke={K.ink} strokeWidth={3} />
        </g>
      ))}
      {/* wajah belah dua */}
      <path d={FACE} fill={left} clipPath={`url(#L${id})`} />
      <path d={FACE} fill={right} clipPath={`url(#R${id})`} />
      {grey > 0 ? <path d={FACE} fill="#8C8494" opacity={grey * 0.28} clipPath={`url(#R${id})`} /> : null}
      <path d={FACE} fill="none" stroke={K.ink} strokeWidth={6} />
      {/* pipi */}
      <ellipse cx={-84} cy={78} rx={28} ry={16} fill={K.pink} opacity={0.32} />
      <ellipse cx={84} cy={78} rx={28} ry={16} fill={K.pink} opacity={0.32 * (1 - grey * 0.7)} />
      {eye(-56, -1)}
      {eye(56, 1)}
      {/* hidung + mulut */}
      <path d="M2 64 Q8 74 0 78" fill="none" stroke={K.ink} strokeWidth={4} strokeLinecap="round" opacity={0.55} />
      <path d={`M-24 ${102 + sadR * 2} Q0 ${124 - sadR * 16} 24 ${102 + sadR * 2} Q0 ${112 - sadR * 8} -24 ${102 + sadR * 2} Z`} fill="#E8446E" stroke={K.ink} strokeWidth={4} strokeLinejoin="round" />
      {/* poni */}
      <path d="M-146 -10 C-150 -150 -40 -176 20 -168 C100 -160 156 -100 146 -6 C120 -60 90 -96 52 -112 C40 -80 0 -58 -40 -52 C-20 -78 -14 -100 -14 -112 C-60 -96 -110 -60 -146 -10 Z" fill={FP.hair} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M-90 -120 Q-40 -150 20 -150" fill="none" stroke={FP.hair2} strokeWidth={10} strokeLinecap="round" opacity={0.9} />
      <path d="M-158 30 Q-170 130 -150 230 M158 30 Q170 130 150 230" fill="none" stroke={FP.hair2} strokeWidth={8} strokeLinecap="round" opacity={0.7} />
    </g>
  );
};

/** jam dinding kecil, jarum berputar selama spin (0-1) */
const Clock: React.FC<{ t: number; spin: number }> = ({ t, spin }) => (
  <g>
    <circle r={78} fill="#fff" stroke={FP.pink} strokeWidth={12} />
    <circle r={78} fill="none" stroke={K.ink} strokeWidth={4} />
    {Array.from({ length: 12 }, (_, i) => (
      <rect key={i} x={-3} y={-66} width={6} height={i % 3 ? 8 : 14} rx={3} fill={K.ink} transform={`rotate(${i * 30})`} />
    ))}
    <rect x={-4} y={-38} width={8} height={42} rx={4} fill={K.ink} transform={`rotate(${spin * 60 + 60})`} />
    <rect x={-3} y={-56} width={6} height={60} rx={3} fill={FP.pink} transform={`rotate(${spin * 720 + Math.sin(t * 3) * 1.5})`} />
    <circle r={8} fill={K.ink} />
  </g>
);

const Tag: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number }> = ({ x, y, text, bg, s, rot = 0 }) => {
  const w = text.length * 21 + 50;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-28} width={w} height={56} rx={28} fill={K.ink} transform="translate(0 5)" />
      <rect x={-w / 2} y={-28} width={w} height={56} rx={28} fill={bg} stroke={K.ink} strokeWidth={4} />
      <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff" letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};

// ================================================================== 1. HOOK: wajah belah dua sejak frame 0
const SKIN_AM = "#F9DCC8";
export const Hook: React.FC<P> = ({ t }) => {
  const g = ip(t, [EV.berubah, EV.gelap + 0.3], [0, 1], E.io);
  const k = ip(t, [EV.kusam - 0.1, EV.kusam + 0.3], [0, 1], E.io);
  const o = ip(t, [EV.oren - 0.1, EV.oren + 0.35], [0, 1], E.io);
  let right = mix(SKIN_AM, "#C98654", 0.6 + g * 0.4);
  right = mix(right, "#C0773E", o * 0.75);
  const spin = ip(t, [EV.jam - 0.2, EV.jam + 1.1], [0, 1], E.io);
  const sweep = ((t * 0.55) % 1.6) / 1.6;
  const hot = ip(t, [EV.tiba - 0.1, EV.tiba + 0.15], [0, 1]);
  const bob = Math.sin(t * 2.2) * 6;
  const labels: [string, number, number][] = [["GELAP", EV.gelap, 800], ["KUSAM", EV.kusam, 890], ["ORANYE", EV.oren, 980]];
  return (
    <AbsoluteFill>
      <Stage2>
        {/* lingkaran putus-putus berputar */}
        <g transform={`translate(540 880) rotate(${t * 12})`}>
          <circle r={300} fill="none" stroke={FP.pink} strokeWidth={4} strokeDasharray="4 18" strokeLinecap="round" opacity={0.6} />
        </g>
        <circle cx={540} cy={880} r={250} fill="#fff" opacity={0.55} />
        <clipPath id="hookbust">
          <rect x={0} y={0} width={1080} height={1150} />
        </clipPath>
        <g clipPath="url(#hookbust)">
          <g transform={`translate(540 ${860 + bob}) scale(1.12)`}>
            <Chibi t={t} left={SKIN_AM} right={right} sadR={k} grey={k} id="hk" />
            {/* garis pembelah berkilau */}
            <path d="M0 -160 L0 170" stroke="#fff" strokeWidth={5} opacity={0.9} />
            <rect x={-6} y={-160 + sweep * 330} width={12} height={40} rx={6} fill="#fff" />
            <g transform="translate(0 -168)">
              <Spark s={1.4 + Math.sin(t * 6) * 0.25} c="#fff" />
            </g>
            {/* kilap minyak di sisi kanan */}
            {o > 0.05
              ? [[70, -30], [96, 40], [40, 130]].map(([x, y], i) => (
                  <g key={i} transform={`translate(${x} ${y}) scale(${o * (0.5 + 0.35 * Math.sin(t * 7 + i))})`}>
                    <Spark s={0.9} c="#FFF3C4" />
                  </g>
                ))
              : null}
          </g>
        </g>
        {/* PAGI | 2 JAM KEMUDIAN */}
        <Tag x={405} y={655} text="PAGI" bg={K.ink} s={spr(t, -1, 10, 220)} rot={-3} />
        <Tag x={705} y={655} text="2 JAM KEMUDIAN" bg={FP.pink} s={spr(t, -0.95, 10, 220)} rot={3} />
        {/* jam */}
        <g transform={`translate(170 ${860 + Math.sin(t * 2) * 5}) rotate(${Math.sin(t * 2.4) * 4}) scale(${spr(t, -1, 10, 200) * (1 + spr(t, EV.jam, 6, 300) * 0.0)})`}>
          <Clock t={t} spin={spin} />
          <g transform="translate(0 112)">
            <rect x={-62} y={-24} width={124} height={48} rx={24} fill={K.ink} />
            <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill="#fff">
              {spin > 0.98 ? "+2 JAM" : `+${Math.floor(spin * 120)} MNT`}
            </text>
          </g>
        </g>
        {/* label masalah muncul satu-satu, menunjuk sisi kanan wajah */}
        {labels.map(([txt, t0, y], i) => {
          const p = spr(t, t0 - 0.05, 9, 260);
          if (p < 0.01) return null;
          return (
            <g key={txt}>
              <path d={`M690 ${860 + i * 70 - 40} L${760 + (1 - p) * 40} ${y}`} stroke={K.ink} strokeWidth={4} strokeLinecap="round" opacity={p} />
              <circle cx={690} cy={860 + i * 70 - 40} r={7} fill={FP.pink} stroke={K.ink} strokeWidth={3} opacity={p} />
              <Tag x={850} y={y} text={txt} bg={i === 2 ? K.orange : K.red} s={p} rot={(i - 1) * 3} />
            </g>
          );
        })}
        {/* tanda seru waktu "tiba-tiba" */}
        <g transform={`translate(760 700) scale(${spr(t, EV.tiba, 8, 260) * (1 - ip(t, [EV.gelap, EV.gelap + 0.3], [0, 1]))})`}>
          <circle r={34} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
          <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={K.ink}>
            !
          </text>
        </g>
        <Burst t={t} t0={EV.oren} x={850} y={980} c={K.orange} />
        <LockStrip t={t} hot={hot} color={FP.pink} title="3 LANGKAH" sub={["anti salah shade", "no. 3 paling sering di-skip"]} />
        <CommentSticker t={t} t0={EV.tiba + 0.25} x={520} y={1078} text="Tebak langkah no. 3?" word="" line2="tulis tebakanmu di komen" color={FP.pink} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-1} kicker="BARU 2 JAM" lines={[["Foundation-nya"], [{ i: "berubah warna?" }]]} color={FP.pink} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. KEBIASAAN: rak swatch 3D, tangan memilih 2 tingkat lebih terang, botol terbang ke keranjang
const SW = ["#FAE2CF", "#F0CBAA", "#DFAC84", "#C68A60", "#A06642"];
const Bottle: React.FC<{ c: string; s?: number; label?: string }> = ({ c, s = 1, label }) => (
  <g transform={`scale(${s})`}>
    <rect x={-22} y={-150} width={44} height={46} rx={8} fill={K.ink} />
    <rect x={-50} y={-108} width={100} height={200} rx={20} fill="#fff" stroke={K.ink} strokeWidth={6} />
    <rect x={-40} y={-60} width={80} height={142} rx={14} fill={c} />
    <rect x={-36} y={-96} width={12} height={170} rx={6} fill="#fff" opacity={0.5} />
    {label ? (
      <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.ink}>
        {label}
      </text>
    ) : null}
  </g>
);
/** tangan menunjuk (telunjuk ke atas) */
const Hand: React.FC<{ press: number }> = ({ press }) => (
  <g transform={`scale(${1 - press * 0.12})`}>
    <rect x={-14} y={-90} width={28} height={80} rx={14} fill={SKIN_AM} stroke={K.ink} strokeWidth={5} />
    <path d="M-40 -20 Q-44 -40 -26 -42 L30 -42 Q46 -40 46 -22 L44 40 Q40 70 10 72 L-20 72 Q-44 68 -46 40 Z" fill={SKIN_AM} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-20 -40 L-20 -10 M2 -40 L2 -12 M22 -40 L22 -14" stroke={K.ink} strokeWidth={4} strokeLinecap="round" opacity={0.5} />
    <rect x={-48} y={66} width={96} height={30} rx={10} fill={FP.pink} stroke={K.ink} strokeWidth={5} />
  </g>
);
export const Beli: React.FC<P> = ({ t }) => {
  const s0 = ST.beli;
  const st1 = ip(t, [EV.dua - 0.1, EV.dua + 0.22], [0, 1], E.back);
  const st2 = ip(t, [EV.tingkat - 0.02, EV.tingkat + 0.25], [0, 1], E.back);
  const sel = 2 - st1 - st2;
  const X = (i: number) => 220 + i * 160;
  const fly = ip(t, [EV.putih - 0.05, EV.putih + 0.6], [0, 1], E.io);
  const landT = EV.putih + 0.55;
  const la = Math.max(0, t - landT);
  const squash = t > landT ? Math.sin(la * 22) * 0.16 * Math.exp(-la * 6) : 0;
  const bpos = (f: number) => [X(0) + (735 - X(0)) * f, 760 - 210 * Math.sin(f * Math.PI) + (950 - 760) * f] as [number, number];
  const shelfIn = spr(t, s0 - 0.1, 11, 170);
  const tap = (t0: number) => Math.max(0, Math.sin(Math.min(1, Math.max(0, (t - t0 + 0.12) / 0.24)) * Math.PI));
  const press = Math.max(tap(EV.dua), tap(EV.tingkat));
  const handOut = ip(t, [EV.putih - 0.2, EV.putih + 0.1], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        <defs>
          {SW.map((c, i) => (
            <radialGradient key={i} id={`sw${i}`} cx="35%" cy="30%" r="75%">
              <stop offset="0" stopColor={mix(c, "#FFFFFF", 0.55)} />
              <stop offset="0.55" stopColor={c} />
              <stop offset="1" stopColor={mix(c, "#5A3020", 0.35)} />
            </radialGradient>
          ))}
        </defs>
        {/* sinar lembut di belakang */}
        <g transform={`translate(540 800) rotate(${t * 10})`} opacity={0.35}>
          {Array.from({ length: 12 }, (_, i) => (
            <path key={i} d="M0 0 L-60 -700 L60 -700 Z" fill="#fff" transform={`rotate(${i * 30})`} />
          ))}
        </g>
        {/* rak meluncur masuk sambil miring */}
        <g transform={`translate(${(1 - shelfIn) * -900} 0) rotate(${(1 - shelfIn) * -6} 540 760)`}>
          <Card x={110} y={650} w={860} h={230} r={34} fill={K.white} />
          <rect x={110} y={650} width={860} height={230} rx={34} fill="none" stroke={K.ink} strokeWidth={4} />
          <rect x={130} y={846} width={820} height={14} rx={7} fill={FP.rose} />
          {SW.map((c, i) => {
            const d = s0 + 0.25 + i * 0.08;
            const p = spr(t, d, 9, 260);
            const yy = (1 - p) * -260;
            const sq = Math.sin(Math.max(0, t - d - 0.18) * 20) * 0.12 * Math.exp(-Math.max(0, t - d - 0.18) * 6) * (t > d + 0.18 ? 1 : 0);
            const near = Math.max(0, 1 - Math.abs(sel - i));
            const hop = near * Math.max(0, Math.sin((t - EV.dua) * 9)) * 10 * Math.exp(-Math.max(0, t - EV.dua) * 1.5);
            return (
              <g key={i}>
                <ellipse cx={X(i)} cy={836} rx={50 * (0.6 + 0.4 * p)} ry={9} fill={K.ink} opacity={0.15 * p} />
                <g transform={`translate(${X(i)} ${760 + yy - hop}) scale(${(1 + sq) * (1 + near * 0.1)} ${(1 - sq) * (1 + near * 0.1)})`} opacity={Math.min(1, p * 3)}>
                  <circle r={62} fill={`url(#sw${i})`} stroke={K.ink} strokeWidth={5} />
                  <ellipse cx={-20} cy={-26} rx={18} ry={11} fill="#fff" opacity={0.75} transform="rotate(-30)" />
                </g>
                {i === 2 ? (
                  <text x={X(i)} y={876} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink2} opacity={p}>
                    KULITMU
                  </text>
                ) : null}
              </g>
            );
          })}
          {/* cincin pilihan + jejak gerak */}
          {[3, 2, 1, 0].map((k) => {
            const tt = t - k * 0.035;
            const sl = 2 - ip(tt, [EV.dua - 0.1, EV.dua + 0.22], [0, 1], E.back) - ip(tt, [EV.tingkat - 0.02, EV.tingkat + 0.25], [0, 1], E.back);
            return (
              <g key={k} transform={`translate(${X(sl)} 760)`} opacity={k ? 0.18 / k : 1}>
                <circle r={80} fill="none" stroke={FP.pink} strokeWidth={10} />
                {k === 0 ? <circle r={80} fill="none" stroke={K.ink} strokeWidth={3} /> : null}
                {k === 0 ? <circle r={92 + Math.sin(t * 6) * 4} fill="none" stroke={FP.pink} strokeWidth={3} opacity={0.4} /> : null}
              </g>
            );
          })}
        </g>
        {/* badge +1/+2 dengan pop */}
        {st1 > 0.05 ? (
          <g transform={`translate(${X(sel)} ${632}) scale(${spr(t, EV.dua - 0.05, 8, 300) * (1 + spr(t, EV.tingkat, 6, 320) * 0.0)}) rotate(${Math.sin(t * 5) * 4})`}>
            <rect x={-50} y={-32} width={100} height={64} rx={32} fill={K.ink} />
            <text y={13} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill="#fff">
              {st2 > 0.5 ? "+2" : "+1"}
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.dua} x={X(1)} y={760} n={8} c={FP.pink} r={110} />
        <Burst t={t} t0={EV.tingkat} x={X(0)} y={760} n={10} c={K.yellow} r={120} />
        {/* tangan mengetuk dari kanan bawah */}
        {(() => {
          const hin = spr(t, EV.dua - 0.45, 10, 200);
          const op = Math.min(1, hin * 2) * (1 - handOut);
          if (op < 0.01) return null;
          return (
            <g transform={`translate(${X(sel) + 70 + (1 - hin) * 260} ${895 + handOut * 60}) rotate(-28)`} opacity={op}>
              <Hand press={press} />
            </g>
          );
        })()}
        {/* panah "lebih terang" */}
        <g opacity={ip(t, [EV.dua, EV.dua + 0.2], [0, 1]) * (1 - fly)}>
          <path d={`M${X(2) - 10} 912 L${X(0) + 10} 912`} stroke={K.ink} strokeWidth={6} strokeDasharray="14 10" strokeDashoffset={-t * 60} strokeLinecap="round" />
          <path d={`M${X(0) + 30} 896 L${X(0) + 6} 912 L${X(0) + 30} 928`} fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
          
        </g>
        {/* keranjang: squash saat botol mendarat + debu */}
        <g transform={`translate(735 1030) scale(${spr(t, s0 + 0.45, 10, 200) * (1 + squash)} ${spr(t, s0 + 0.45, 10, 200) * (1 - squash)})`}>
          <path d="M-150 -60 L-200 -110" stroke={K.ink} strokeWidth={10} strokeLinecap="round" />
          {fly >= 1 ? (
            <g transform={`translate(0 ${-50 - Math.sin(la * 3) * 4})`}>
              <Bottle c={SW[0]} s={0.62} label="+2" />
            </g>
          ) : null}
          <path d="M-150 -60 L150 -60 L120 70 L-120 70 Z" fill={FP.pink} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
          {[-90, -45, 0, 45, 90].map((x) => (
            <path key={x} d={`M${x} -40 L${x * 0.85} 52`} stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.8} />
          ))}
          <circle cx={-80} cy={92} r={16} fill={K.ink} />
          <circle cx={80} cy={92} r={16} fill={K.ink} />
        </g>
        {t > landT && la < 0.8
          ? Array.from({ length: 8 }, (_, i) => {
              const ang = Math.PI + (i / 7) * Math.PI;
              const d = 60 + la * 260;
              return <circle key={i} cx={735 + Math.cos(ang) * d * 1.4} cy={980 + Math.sin(ang) * d * 0.5} r={(1 - la / 0.8) * 16} fill="#fff" stroke={K.ink} strokeWidth={2} opacity={0.8} />;
            })
          : null}
        <Burst t={t} t0={landT} x={735} y={960} n={8} c={K.yellow} r={150} />
        {/* botol terbang + jejak */}
        {fly > 0 && fly < 1
          ? [4, 3, 2, 1, 0].map((k) => {
              const f = Math.max(0, ip(t - k * 0.03, [EV.putih - 0.05, EV.putih + 0.6], [0, 1], E.io));
              const [x, y] = bpos(f);
              return (
                <g key={k} transform={`translate(${x} ${y}) rotate(${f * 360})`} opacity={k ? 0.25 / k : 1}>
                  <Bottle c={SW[0]} s={0.62} label={k ? undefined : "+2"} />
                </g>
              );
            })
          : null}
        <Pill t={t} t0={EV.supaya} x={330} y={1030} text="BIAR PAS NANTI" bg={K.ink} rot={-4} size={30} />
        <CommentSticker t={t} t0={EV.pas1 - 0.1} x={540} y={1200} text="Kamu pernah juga?" word="PERNAH" color={FP.pink} rot={2} />
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="TERUS..." lines={[["Beli shade"], [{ i: "2 tingkat lebih putih?" }]]} color={FP.pink} size={0.92} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bukan cuma soal shade!" bg={["#FFE6F0", "#FF8DB4"]} ray={["#FFB2CD", "#FFCADD"]} dot={FP.pink} />
  </AbsoluteFill>
);

// ================================================================== 4. "OKSIDASI?" tetes foundation jatuh & bergoyang, O₂ mengorbit 3D lalu menyelam -> flip jadi "?" -> NGGAK SELALU
/** tetes air mata bergoyang: ujung di atas, w = kekuatan goyang */
const dropPath = (t: number, w: number) => {
  let d = "";
  const N = 48;
  for (let i = 0; i <= N; i++) {
    const th = (i / N) * Math.PI * 2;
    const sh = Math.pow(Math.abs(Math.sin(th / 2)), 1.25);
    const wob = 1 + Math.sin(th * 3 + t * 6) * 0.025 * w + Math.sin(th * 5 - t * 4) * 0.015 * w;
    const x = 150 * Math.sin(th) * sh * wob;
    const y = -175 * Math.cos(th) * wob + 20;
    d += `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)} `;
  }
  return d + "Z";
};
export const Oks: React.FC<P> = ({ t }) => {
  const s0 = ST.oks;
  const fall = ip(t, [s0 + 0.15, s0 + 0.55], [0, 1], E.in);
  const fa = Math.max(0, t - s0 - 0.55);
  const landed = t > s0 + 0.55;
  const sq = landed ? Math.sin(fa * 18) * 0.2 * Math.exp(-fa * 5) : -0.15 * fall;
  const dark = ip(t, [EV.oksidasi + 0.2, EV.oksidasi + 1.4], [0, 1], E.io);
  const flip = ip(t, [EV.ternyata - 0.05, EV.ternyata + 0.42], [0, 1], E.io);
  const sx = Math.cos(flip * Math.PI);
  const back = flip > 0.5;
  const stamp = spr(t, EV.nggak - 0.02, 8, 320, 1);
  const sa = Math.max(0, t - EV.nggak);
  const shake = sa > 0 ? Math.exp(-sa * 7) : 0;
  const push = 1 + ip(t, [s0, EV.nggak], [0, 0.06]);
  const top = mix("#F8D6B8", "#D99058", dark);
  const bot = mix("#E3A87E", "#A65A2A", dark);
  // molekul: orbit 3D (z dari sin), menyelam bergiliran saat "oksidasi"
  const mol = (i: number, tt: number) => {
    const dv = ip(tt, [EV.oksidasi - 0.15 + i * 0.09, EV.oksidasi + 0.45 + i * 0.09], [0, 1], E.in);
    const a = (i / 7) * Math.PI * 2 + tt * (1.1 + (i % 3) * 0.2) + dv * 2;
    const R = 310 * (1 - dv) + 10;
    return { x: Math.cos(a) * R, y: Math.sin(a) * R * 0.38 + Math.sin(i * 2.1) * 90 * (1 - dv), z: Math.sin(a), dv };
  };
  const mols = Array.from({ length: 7 }, (_, i) => ({ i, ...mol(i, t), p: spr(t, s0 + 0.5 + i * 0.07, 10, 220) }));
  const Mol = (m: (typeof mols)[number], behind: boolean) =>
    (m.z < 0) === behind && m.dv < 0.92 && !back ? (
      <g key={m.i}>
        {[3, 2, 1].map((k) => {
          const g = mol(m.i, t - k * 0.04);
          return <circle key={k} cx={g.x} cy={g.y} r={(18 - k * 3) * (0.8 + 0.25 * g.z)} fill="#FF8DB4" opacity={0.25 / k} />;
        })}
        <g transform={`translate(${m.x} ${m.y}) scale(${m.p * (0.85 + 0.3 * m.z) * (1 - m.dv * 0.5) * 1.3}) rotate(${t * 90 + m.i * 40})`} opacity={0.55 + 0.45 * (m.z + 1) / 2}>
          <circle r={34} fill="#FF4F8B" opacity={0.18} />
          <circle cx={-15} r={21} fill="url(#okmol)" stroke={K.ink} strokeWidth={3} />
          <circle cx={15} r={21} fill="url(#okmol)" stroke={K.ink} strokeWidth={3} />
          <text y={-28} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.ink} transform={`rotate(${-(t * 90 + m.i * 40)} 0 -22)`}>
            O₂
          </text>
        </g>
      </g>
    ) : null;
  return (
    <AbsoluteFill>
      <Stage2>
        <defs>
          <linearGradient id="okdrop" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={top} />
            <stop offset={Math.max(0.05, Math.min(0.95, dark))} stopColor={mix(top, bot, 0.6)} />
            <stop offset="1" stopColor={bot} />
          </linearGradient>
          <radialGradient id="okmol" cx="35%" cy="30%" r="70%">
            <stop offset="0" stopColor="#FFE0EC" />
            <stop offset="1" stopColor="#E23C78" />
          </radialGradient>
          <radialGradient id="okq" cx="35%" cy="30%" r="75%">
            <stop offset="0" stopColor="#C9B0FF" />
            <stop offset="1" stopColor="#4E22B8" />
          </radialGradient>
          <radialGradient id="okglow">
            <stop offset="0" stopColor="#fff" stopOpacity="0.95" />
            <stop offset="1" stopColor="#fff" stopOpacity="0" />
          </radialGradient>
        </defs>
        {/* sinar berputar + bokeh */}
        <g transform={`translate(540 880) rotate(${-t * 9})`} opacity={0.4}>
          {Array.from({ length: 14 }, (_, i) => (
            <path key={i} d="M0 0 L-55 -760 L55 -760 Z" fill={i % 2 ? "#fff" : "#E6D8FF"} transform={`rotate(${i * (360 / 14)})`} />
          ))}
        </g>
        {Array.from({ length: 10 }, (_, i) => {
          const y = ((1150 - t * (20 + i * 4) - i * 97) % 600 + 600) % 600 + 620;
          return <circle key={i} cx={130 + rnd(`bk${i}`) * 820} cy={y} r={10 + rnd(`bs${i}`) * 26} fill={i % 2 ? "#fff" : "#D9C6FF"} opacity={0.35} filter="url(#ksoft)" />;
        })}
        <clipPath id="okarea">
          <rect x={0} y={250} width={1080} height={1100} />
        </clipPath>
        <g clipPath="url(#okarea)">
        <g transform={`translate(540 880) scale(${push * 1.1})`}>
          <circle r={290} fill="url(#okglow)" opacity={0.8} />
          <ellipse rx={320} ry={125} fill="none" stroke={K.purple} strokeWidth={3} strokeDasharray="3 14" strokeLinecap="round" opacity={0.5 * (1 - flip)} />
          {/* bayangan lantai */}
          <ellipse cy={235} rx={130 * (0.5 + 0.5 * fall) * (1 + sq)} ry={18} fill={K.ink} opacity={0.12 * fall} />
          {mols.map((m) => Mol(m, true))}
          {/* tetes / bola ? dengan flip 3D */}
          <g transform={`translate(0 ${(1 - fall) * -900}) scale(${Math.max(0.02, Math.abs(sx)) * (1 + sq)} ${1 - sq})`}>
            {!back ? (
              <g>
                <path d={dropPath(t, landed ? 1 + Math.exp(-fa * 3) * 1.6 : 1)} fill="url(#okdrop)" stroke={K.ink} strokeWidth={7} strokeLinejoin="round" />
                <clipPath id="okclip">
                  <path d={dropPath(t, 1)} />
                </clipPath>
                <g clipPath="url(#okclip)">
                  {/* pigmen berputar di dalam */}
                  {Array.from({ length: 22 }, (_, i) => {
                    const a = rnd(`pa${i}`) * 6.28 + t * (0.5 + rnd(`pv${i}`) * 0.6);
                    const r = 30 + rnd(`pr${i}`) * 95;
                    return <circle key={i} cx={Math.cos(a) * r} cy={70 + Math.sin(a) * r * 0.7} r={4 + rnd(`pz${i}`) * 7} fill={bot} opacity={0.3 + dark * 0.45} />;
                  })}
                  {/* gelembung reaksi naik */}
                  {dark > 0.02
                    ? Array.from({ length: 9 }, (_, i) => {
                        const ph = (t * 0.8 + i / 9) % 1;
                        return <circle key={i} cx={(rnd(`bb${i}`) - 0.5) * 180 + Math.sin(t * 4 + i) * 8} cy={170 - ph * 260} r={5 + (i % 3) * 4} fill="none" stroke="#fff" strokeWidth={3} opacity={(1 - ph) * dark} />;
                      })
                    : null}
                  {/* kilau menyapu */}
                  <rect x={-260 + ((t * 0.6) % 1.5) * 520} y={-220} width={50} height={460} fill="#fff" opacity={0.3} transform="rotate(20)" />
                </g>
                <path d="M-80 30 Q-92 -30 -42 -100" fill="none" stroke="#fff" strokeWidth={16} strokeLinecap="round" opacity={0.7} />
                <circle cx={-30} cy={-120} r={8} fill="#fff" opacity={0.8} />
                {/* sisi gelap saat menghadap samping (flip) */}
                <path d={dropPath(t, 1)} fill={K.ink} opacity={flip * 0.5} />
              </g>
            ) : (
              <g transform={`translate(0 ${Math.sin(t * 3) * 10})`}>
                <circle r={155} fill="url(#okq)" stroke={K.ink} strokeWidth={7} />
                <ellipse cx={-52} cy={-64} rx={46} ry={26} fill="#fff" opacity={0.5} transform="rotate(-30)" />
                <text y={68} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={210} fill="#fff">
                  ?
                </text>
                <circle r={155} fill={K.ink} opacity={(1 - flip) * 0.5} />
              </g>
            )}
          </g>
          {mols.map((m) => Mol(m, false))}
          {/* riak saat tiap molekul masuk */}
          {!back
            ? mols.map((m) => {
                const te = EV.oksidasi + 0.4 + m.i * 0.09;
                const q = (t - te) / 0.6;
                if (q < 0 || q > 1) return null;
                return <ellipse key={`r${m.i}`} cx={0} cy={60} rx={60 + q * 160} ry={(60 + q * 160) * 0.6} fill="none" stroke="#fff" strokeWidth={6 * (1 - q)} opacity={1 - q} />;
              })
            : null}
          {/* cipratan saat mendarat */}
          {landed && fa < 0.7
            ? Array.from({ length: 10 }, (_, i) => {
                const ang = -Math.PI * (0.1 + 0.8 * (i / 9));
                const v = 300 + rnd(`sp${i}`) * 200;
                const x = Math.cos(ang) * v * fa;
                const y = 180 + Math.sin(ang) * v * fa + 900 * fa * fa;
                return <circle key={i} cx={x} cy={y} r={(1 - fa / 0.7) * (8 + rnd(`ss${i}`) * 8)} fill={top} stroke={K.ink} strokeWidth={2} />;
              })
            : null}
          {/* tanda tanya kecil mengorbit bola */}
          {back
            ? [0, 1, 2, 3].map((i) => {
                const a = t * 1.6 + i * (Math.PI / 2);
                const p = spr(t, EV.ternyata + 0.3 + i * 0.08, 10, 220);
                return (
                  <g key={i} transform={`translate(${Math.cos(a) * 240} ${Math.sin(a) * 90}) scale(${p * (0.8 + 0.3 * Math.sin(a))})`}>
                    <circle r={30} fill="#fff" stroke={K.ink} strokeWidth={4} />
                    <text y={14} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={40} fill={K.purple}>
                      ?
                    </text>
                  </g>
                );
              })
            : null}
        </g>
        </g>
        <Burst t={t} t0={EV.ternyata + 0.2} x={540} y={880} n={12} c={K.purple} r={200} />
        {/* panah "makin gelap" */}
        <g opacity={dark * (1 - flip)} transform={`translate(880 ${790 + Math.sin(t * 3) * 6})`}>
          <circle r={24} fill={SW[0]} stroke={K.ink} strokeWidth={4} />
          <path d="M0 34 L0 82" stroke={K.ink} strokeWidth={6} strokeLinecap="round" />
          <path d="M-14 70 L0 86 L14 70" fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
          <circle cy={120} r={24} fill={SW[4]} stroke={K.ink} strokeWidth={4} />
        </g>
        {back ? (
          <Pill t={t} t0={EV.ternyata + 0.25} x={540} y={1120} text="ADA FAKTOR LAIN" bg={K.purple} size={32} />
        ) : (
          <Pill t={t} t0={EV.oksidasi - 0.05} x={540} y={1120} text="OKSIDASI" bg={K.ink} size={34} />
        )}
        {/* stempel NGGAK SELALU! + gelombang kejut */}
        {sa > 0 && sa < 0.8 ? <circle cx={540} cy={990} r={80 + sa * 900} fill="none" stroke="#fff" strokeWidth={30 * (1 - sa / 0.8)} opacity={1 - sa / 0.8} /> : null}
        {stamp > 0.01 ? (
          <g transform={`translate(${540 + Math.sin(sa * 80) * 16 * shake} ${990 + Math.cos(sa * 60) * 10 * shake}) rotate(-9) scale(${2.2 - 1.2 * stamp})`} opacity={Math.min(1, stamp * 3)}>
            <path d="M-380 -40 L-330 -110 L-200 -90 L-60 -130 L80 -95 L220 -125 L370 -80 L390 30 L330 110 L180 95 L30 130 L-120 100 L-280 125 L-390 60 Z" fill={K.yellow} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
            <rect x={-350} y={-70} width={700} height={140} rx={30} fill={K.ink} transform="translate(0 10)" />
            <rect x={-350} y={-70} width={700} height={140} rx={30} fill={FP.pink} stroke={K.ink} strokeWidth={7} />
            <rect x={-334} y={-54} width={668} height={108} rx={22} fill="none" stroke="#fff" strokeWidth={4} strokeDasharray="12 9" />
            <text y={26} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={66} fill="#fff" letterSpacing={1}>
              NGGAK SELALU!
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.nggak} x={540} y={990} n={12} c={K.yellow} r={170} />
        <text x={930} y={1250} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
          *ilustrasi
        </text>
      </Stage2>
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: ip(t, [EV.nggak, EV.nggak + 0.03, EV.nggak + 0.15], [0, 0.6, 0]) }} />
      <Title2 t={t} t0={s0 + 0.05} kicker="KATANYA..." lines={[["Oksidasi"], [{ i: "makeup?" }]]} color={FP.pink} hl="#EADFFB" />
    </AbsoluteFill>
  );
};
