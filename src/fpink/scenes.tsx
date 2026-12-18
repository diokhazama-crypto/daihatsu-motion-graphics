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

// ================================================================== 2. KEBIASAAN: rak swatch, pilih 2 tingkat lebih terang, masuk keranjang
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
export const Beli: React.FC<P> = ({ t }) => {
  const s0 = ST.beli;
  const step = ip(t, [EV.dua - 0.1, EV.dua + 0.2], [0, 1], E.back) + ip(t, [EV.tingkat, EV.tingkat + 0.28], [0, 1], E.back);
  const sel = 2 - step;
  const X = (i: number) => 220 + i * 160;
  const fly = ip(t, [EV.putih - 0.05, EV.putih + 0.6], [0, 1], E.io);
  const land = spr(t, EV.putih + 0.55, 7, 300);
  const bx = X(0) + (735 - X(0)) * fly;
  const by = 760 + (-260 * Math.sin(fly * Math.PI)) + (930 - 760) * fly;
  return (
    <AbsoluteFill>
      <Stage2>
        {/* rak */}
        <Card x={110} y={660} w={860} h={210} r={34} fill={K.white} />
        <rect x={110} y={660} width={860} height={210} rx={34} fill="none" stroke={K.ink} strokeWidth={4} />
        <rect x={130} y={834} width={820} height={14} rx={7} fill={FP.rose} />
        {SW.map((c, i) => {
          const p = spr(t, s0 + 0.1 + i * 0.06, 10, 230);
          const on = Math.abs(sel - i) < 0.5;
          return (
            <g key={i} transform={`translate(${X(i)} 760) scale(${p * (on ? 1.08 : 1)})`}>
              <circle r={62} fill={c} stroke={K.ink} strokeWidth={5} />
              <ellipse cx={-20} cy={-24} rx={20} ry={13} fill="#fff" opacity={0.6} />
              {i === 2 ? (
                <text y={110} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink2}>
                  KULITMU
                </text>
              ) : null}
            </g>
          );
        })}
        {/* cincin pilihan bergerak ke kiri (lebih terang) */}
        <g transform={`translate(${X(sel)} 760)`}>
          <circle r={80} fill="none" stroke={FP.pink} strokeWidth={10} />
          <circle r={80} fill="none" stroke={K.ink} strokeWidth={3} />
          <g transform={`translate(0 -128) scale(${step > 0.3 ? 1 + Math.max(0, Math.sin((t - EV.dua) * 8)) * 0.15 * Math.exp(-(t - EV.dua) * 2) : 0})`}>
            <rect x={-46} y={-30} width={92} height={60} rx={30} fill={K.ink} />
            <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
              {`+${Math.max(1, Math.round(step))}`}
            </text>
          </g>
        </g>
        {/* panah "lebih terang" */}
        <g opacity={ip(t, [EV.dua, EV.dua + 0.2], [0, 1]) * (1 - fly)}>
          <path d={`M${X(2) - 10} 900 L${X(0) + 10} 900`} stroke={K.ink} strokeWidth={6} strokeDasharray="14 10" strokeLinecap="round" />
          <path d={`M${X(0) + 30} 884 L${X(0) + 6} 900 L${X(0) + 30} 916`} fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
          <text x={X(1)} y={944} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={FP.pink}>
            LEBIH TERANG
          </text>
        </g>
        {/* keranjang */}
        <g transform={`translate(735 1010) scale(${spr(t, s0 + 0.35, 10, 200)}) rotate(${(land - 1) * 0 + Math.sin(Math.max(0, t - EV.putih - 0.55) * 14) * 5 * Math.exp(-Math.max(0, t - EV.putih - 0.55) * 4)})`}>
          <path d="M-150 -60 L-200 -110" stroke={K.ink} strokeWidth={10} strokeLinecap="round" />
          {fly > 0.85 ? (
            <g transform={`translate(0 ${-40 + (1 - land) * -30})`}>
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
        {fly > 0 && fly < 0.85 ? (
          <g transform={`translate(${bx} ${by}) rotate(${fly * 340})`}>
            <Bottle c={SW[0]} s={0.62} label="+2" />
          </g>
        ) : null}
        <Pill t={t} t0={EV.supaya} x={330} y={1010} text="BIAR PAS NANTI" bg={K.ink} rot={-4} size={30} />
        <CommentSticker t={t} t0={EV.pas1 - 0.1} x={540} y={1190} text="Kamu pernah juga?" word="PERNAH" color={FP.pink} rot={2} />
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

// ================================================================== 4. "OKSIDASI?" tetes foundation dikerubungi O₂ -> balik jadi "?" -> NGGAK SELALU
const DROP = "M0 -170 C60 -92 132 -22 132 60 C132 142 72 192 0 192 C-72 192 -132 142 -132 60 C-132 -22 -60 -92 0 -170 Z";
export const Oks: React.FC<P> = ({ t }) => {
  const s0 = ST.oks;
  const dive = ip(t, [EV.oksidasi - 0.1, EV.oksidasi + 0.7], [0, 1], E.io);
  const dark = ip(t, [EV.oksidasi + 0.2, EV.oksidasi + 1.2], [0, 1], E.io);
  const flip = ip(t, [EV.ternyata - 0.05, EV.ternyata + 0.4], [0, 1], E.io);
  const sx = Math.abs(Math.cos(flip * Math.PI));
  const back = flip > 0.5;
  const stamp = spr(t, EV.nggak - 0.02, 8, 320, 1);
  const sa = Math.max(0, t - EV.nggak);
  const shake = Math.exp(-sa * 7) * (sa > 0 ? 1 : 0);
  const top = mix("#F6CFAE", "#E3A06A", dark);
  const bot = mix("#E0A47C", "#B46A38", dark);
  return (
    <AbsoluteFill>
      <Stage2>
        <defs>
          <linearGradient id="okdrop" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={top} />
            <stop offset="1" stopColor={bot} />
          </linearGradient>
          <radialGradient id="okmol" cx="35%" cy="30%" r="70%">
            <stop offset="0" stopColor="#FFD3E3" />
            <stop offset="1" stopColor="#E23C78" />
          </radialGradient>
          <radialGradient id="okq" cx="35%" cy="30%" r="75%">
            <stop offset="0" stopColor="#B99BFF" />
            <stop offset="1" stopColor="#5B2FC9" />
          </radialGradient>
        </defs>
        <g transform={`translate(540 860) scale(1.12)`}>
          <circle r={270} fill="#fff" opacity={0.55} />
          <ellipse rx={300} ry={230} fill="none" stroke={K.purple} strokeWidth={3} strokeDasharray="3 14" strokeLinecap="round" opacity={0.5} transform={`rotate(${t * 8})`} />
          {/* molekul O₂ mengorbit lalu menyelam ke tetes */}
          {!back
            ? Array.from({ length: 7 }, (_, i) => {
                const a = (i / 7) * Math.PI * 2 + t * (0.7 + (i % 3) * 0.15);
                const r = (300 - dive * 150) * (1 + Math.sin(t * 2 + i) * 0.04);
                const x = Math.cos(a) * r;
                const y = Math.sin(a) * r * 0.78;
                const p = spr(t, s0 + 0.15 + i * 0.07, 10, 220);
                return (
                  <g key={i} transform={`translate(${x} ${y}) rotate(${a * 57}) scale(${p * 1.45 * (1 - dive * 0.3)})`}>
                    <circle cx={-15} r={22} fill="url(#okmol)" stroke={K.ink} strokeWidth={3} />
                    <circle cx={15} r={22} fill="url(#okmol)" stroke={K.ink} strokeWidth={3} />
                    <text x={0} y={-30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink} transform={`rotate(${-a * 57})`}>
                      O₂
                    </text>
                  </g>
                );
              })
            : null}
          <g transform={`scale(${sx * (1 + Math.max(0, Math.sin((t - EV.oksidasi) * 10)) * 0.05 * Math.exp(-Math.max(0, t - EV.oksidasi) * 2))} 1)`}>
            {!back ? (
              <g>
                <path d={DROP} fill="url(#okdrop)" stroke={K.ink} strokeWidth={7} />
                {Array.from({ length: 14 }, (_, i) => {
                  const x = (rnd(`pd${i}`) - 0.5) * 170;
                  const y = 20 + rnd(`pe${i}`) * 140;
                  return <circle key={i} cx={x} cy={y} r={5 + rnd(`pf${i}`) * 6} fill={bot} opacity={0.35 + dark * 0.4} />;
                })}
                <path d="M-70 10 Q-80 -40 -40 -90" fill="none" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.65} />
                {/* gelembung reaksi */}
                {dark > 0.02
                  ? Array.from({ length: 6 }, (_, i) => {
                      const ph = ((t * 0.9 + i / 6) % 1);
                      return <circle key={i} cx={(rnd(`bb${i}`) - 0.5) * 160} cy={150 - ph * 220} r={6 + i % 3 * 3} fill="#fff" opacity={(1 - ph) * 0.8 * dark} />;
                    })
                  : null}
              </g>
            ) : (
              <g>
                <circle r={150} fill="url(#okq)" stroke={K.ink} strokeWidth={7} />
                <ellipse cx={-50} cy={-62} rx={44} ry={26} fill="#fff" opacity={0.45} transform="rotate(-30)" />
                <text y={64} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={200} fill="#fff">
                  ?
                </text>
              </g>
            )}
          </g>
        </g>
        {/* tanda panah "makin gelap" */}
        <g opacity={dark * (1 - flip)} transform="translate(845 800)">
          <circle r={24} fill={SW[0]} stroke={K.ink} strokeWidth={4} />
          <path d="M0 34 L0 82" stroke={K.ink} strokeWidth={6} strokeLinecap="round" />
          <path d="M-14 70 L0 86 L14 70" fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
          <circle cy={120} r={24} fill={SW[3]} stroke={K.ink} strokeWidth={4} />
        </g>
        {back ? (
          <Pill t={t} t0={EV.ternyata + 0.25} x={540} y={1100} text="ADA FAKTOR LAIN" bg={K.purple} size={32} />
        ) : (
          <Pill t={t} t0={EV.oksidasi - 0.05} x={540} y={1100} text="OKSIDASI" bg={K.ink} size={34} />
        )}
        {/* stempel NGGAK SELALU! */}
        {stamp > 0.01 ? (
          <g transform={`translate(${540 + Math.sin(sa * 80) * 16 * shake} ${960 + Math.cos(sa * 60) * 10 * shake}) rotate(-9) scale(${2.2 - 1.2 * stamp})`} opacity={Math.min(1, stamp * 3)}>
            <rect x={-350} y={-70} width={700} height={140} rx={30} fill={K.ink} transform="translate(0 10)" />
            <rect x={-350} y={-70} width={700} height={140} rx={30} fill={FP.pink} stroke={K.ink} strokeWidth={7} />
            <rect x={-334} y={-54} width={668} height={108} rx={22} fill="none" stroke="#fff" strokeWidth={4} strokeDasharray="12 9" />
            <text y={26} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={66} fill="#fff" letterSpacing={1}>
              NGGAK SELALU!
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.nggak} x={540} y={960} n={10} c={K.yellow} r={130} />
        <text x={930} y={1240} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
          *ilustrasi
        </text>
      </Stage2>
      <Title2 t={t} t0={s0 + 0.05} kicker="KATANYA..." lines={[["Oksidasi"], [{ i: "makeup?" }]]} color={FP.pink} hl="#EADFFB" />
    </AbsoluteFill>
  );
};
