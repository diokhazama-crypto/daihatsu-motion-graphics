import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { Bust2, EXPR2, HairBack2, HeadFront2, V2Defs } from "./PutriV2";

/**
 * Character sheet "Putri" (Majapahit) - gambar diam 2400x1600, 100% kode SVG.
 * Semua bagian kepala digambar di koordinat "kepala" (pusat x=540, dagu y=994),
 * lalu diskalakan untuk tampak depan seluruh badan & 4 ekspresi.
 */

const INK = "#24140f";
const SKIN = "#e8a97f";
const SKIN_SH = "#c27b5a";
const SKIN_HI = "#ffd8b6";
const HAIR = "#161012";
const HAIR_HI = "#5a3e3a";
const GOLD = "#e3a43a";
const GOLD_L = "#f4c75a";
const RED = "#8e2020";

const ink = (w: number) => ({ stroke: INK, strokeWidth: w, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });

export type Expr = {
  open: number; // bukaan mata 0..1
  dx: number; // arah lirikan
  dy: number;
  browL: number; // naik (+) / turun (-)
  browR: number;
  mouth: "smile" | "neutral" | "open" | "smirk";
  hand?: boolean;
};

export const EXPR: Record<string, Expr> = {
  senyum: { open: 0.66, dx: 0, dy: 2, browL: 0, browR: 0, mouth: "smile" },
  netral: { open: 0.78, dx: 0, dy: 0, browL: -2, browR: -2, mouth: "neutral" },
  terkejut: { open: 1.0, dx: 0, dy: 0, browL: 16, browR: 16, mouth: "open" },
  berpikir: { open: 0.74, dx: 13, dy: -9, browL: -4, browR: 12, mouth: "smirk", hand: true },
};

const FACE = "M372 690 C368 590 445 515 540 515 C635 515 712 590 708 690 C706 785 690 858 655 912 C622 962 582 990 540 994 C498 990 458 962 425 912 C390 858 374 785 372 690Z";

/* ------------------------------------------------------------------ */
/* Defs bersama                                                         */
/* ------------------------------------------------------------------ */
const SharedDefs: React.FC = () => (
  <defs>
    <radialGradient id="skinG" cx="0.55" cy="0.32" r="0.85">
      <stop offset="0" stopColor={SKIN_HI} />
      <stop offset="0.55" stopColor={SKIN} />
      <stop offset="1" stopColor="#c98a66" />
    </radialGradient>
    <linearGradient id="skinArm" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#c98a66" />
      <stop offset="0.5" stopColor={SKIN} />
      <stop offset="1" stopColor={SKIN_HI} />
    </linearGradient>
    <radialGradient id="iris" cx="0.45" cy="0.35" r="0.65">
      <stop offset="0" stopColor="#c07c40" />
      <stop offset="0.6" stopColor="#6a3a1a" />
      <stop offset="1" stopColor="#331608" />
    </radialGradient>
    <radialGradient id="blush" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#e86a5c" stopOpacity="0.45" />
      <stop offset="1" stopColor="#e86a5c" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="hairSheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#7a5448" stopOpacity="0" />
      <stop offset="0.5" stopColor="#8a6052" stopOpacity="0.85" />
      <stop offset="1" stopColor="#7a5448" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="dressG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#5a1010" />
      <stop offset="0.35" stopColor={RED} />
      <stop offset="0.75" stopColor="#a62c24" />
      <stop offset="1" stopColor="#6a1414" />
    </linearGradient>
    <linearGradient id="scarfG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#8a3014" />
      <stop offset="0.5" stopColor="#c0521e" />
      <stop offset="1" stopColor="#9a3a16" />
    </linearGradient>
    <linearGradient id="fadeDown" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#fff" />
      <stop offset="0.72" stopColor="#fff" />
      <stop offset="1" stopColor="#000" />
    </linearGradient>
    <filter id="soft18"><feGaussianBlur stdDeviation="18" /></filter>
    <filter id="soft8"><feGaussianBlur stdDeviation="8" /></filter>
    <filter id="glow"><feGaussianBlur stdDeviation="60" /></filter>
  </defs>
);

/* ------------------------------------------------------------------ */
/* Kepala                                                               */
/* ------------------------------------------------------------------ */
const Eye: React.FC<{ x: number; y: number; flip?: boolean; e: Expr; id: string }> = ({ x, y, flip, e, id }) => {
  const o = e.open;
  const shape = `M-48 6 C-34 ${-34 * o} 20 ${-38 * o} 48 -2 C30 20 -24 24 -48 6Z`;
  const idx = flip ? -e.dx : e.dx;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -1 : 1},1)`}>
      <path d={shape} fill="#fbf3ea" />
      <clipPath id={id}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#${id})`}>
        <circle cx={idx - 2} cy={e.dy + 3} r={27} fill="url(#iris)" />
        <circle cx={idx - 2} cy={e.dy + 3} r={27} fill="none" stroke="#2a140a" strokeWidth={2.5} />
        <circle cx={idx - 2} cy={e.dy + 3} r={12} fill="#160a05" />
        <circle cx={idx + 7} cy={e.dy - 7} r={7} fill="#fff" />
        <circle cx={idx - 11} cy={e.dy + 12} r={2.8} fill="#fff" opacity={0.75} />
        {/* bayangan kelopak di bola mata */}
        <path d={`M-60 ${-38 * o - 2} C-20 ${-30 * o + 6} 20 ${-34 * o + 6} 60 ${-12 * o}`} stroke="#9a5a48" strokeWidth={16} fill="none" opacity={0.35} />
      </g>
      {/* kelopak atas: tebal di luar, tipis di dalam */}
      <path d={`M-50 8 C-34 ${-34 * o} 20 ${-38 * o} 48 -2`} fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
      <path d={`M-8 ${-34 * o + 2} C14 ${-36 * o} 34 ${-26 * o} 48 -2 L68 -16 L50 6 C46 2 40 ${-20 * o} 10 ${-30 * o}Z`} fill={INK} />
      <path d={`M30 ${-27 * o} l8 -9 M16 ${-33 * o} l5 -10`} stroke={INK} strokeWidth={3} strokeLinecap="round" />
      {/* lipatan kelopak */}
      <path d={`M-34 ${-24 - 16 * o} Q2 ${-42 - 16 * o} 40 ${-20 - 8 * o}`} fill="none" stroke="#9a5a48" strokeWidth={3} strokeLinecap="round" />
      {/* bulu mata bawah */}
      <path d="M-40 14 C-14 24 20 20 44 4" fill="none" stroke="#7a4a36" strokeWidth={2.5} strokeLinecap="round" />
    </g>
  );
};

const FlowerEarring: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x},${y})`}>
    <line x1={0} y1={0} x2={0} y2={12} stroke={GOLD} strokeWidth={3} />
    <g transform="translate(0,29)">
      {[0, 60, 120, 180, 240, 300].map((r) => (
        <circle key={r} cx={Math.cos((r * Math.PI) / 180) * 13} cy={Math.sin((r * Math.PI) / 180) * 13} r={10} fill="#f0b43a" {...ink(2.5)} />
      ))}
      <circle r={8} fill="#ffd56a" {...ink(2.5)} />
      <circle r={3} fill="#b8701a" />
      <circle cx={-6} cy={-18} r={3} fill="#fff6c8" opacity={0.8} />
    </g>
  </g>
);

const frontHair = (() => {
  let d = "M356 772 C330 700 325 560 400 480 C450 432 500 420 540 420 C580 420 630 432 680 480 C755 560 750 700 724 772 C716 730 708 700 698 664";
  for (let i = 0; i < 10; i++) {
    const x0 = 698 - i * 30.8;
    const x1 = x0 - 30.8;
    const tip = (x0 + x1) / 2;
    const ty = 670 + (i % 3) * 5;
    d += ` Q${x0 - 3} ${ty} ${tip} ${ty} Q${x1 + 3} ${ty} ${x1} 656`;
  }
  return d + " C374 700 364 730 356 772Z";
})();

/** Rambut belakang (panjang diatur), digambar paling belakang. */
const HairBack: React.FC<{ bottom: number }> = ({ bottom }) => (
  <g>
    <path d={`M330 700 C300 520 410 410 540 410 C670 410 780 520 750 700 C772 950 792 ${bottom * 0.55 + 400} 780 ${bottom} L300 ${bottom} C288 ${bottom * 0.55 + 400} 308 950 330 700Z`} fill={HAIR} {...ink(5)} />
    {[350, 395, 685, 730].map((x, i) => (
      <path key={i} d={`M${x} 760 C${x + (i < 2 ? -14 : 14)} 1000 ${x + (i < 2 ? -18 : 18)} ${bottom * 0.6} ${x + (i < 2 ? -22 : 22)} ${bottom - 20}`} stroke={HAIR_HI} strokeWidth={3} fill="none" opacity={0.7} />
    ))}
    {/* sanggul setengah di puncak belakang */}
    <ellipse cx={540} cy={418} rx={118} ry={44} fill={HAIR} {...ink(4)} />
    <path d="M440 420 Q490 392 540 410 Q590 392 640 420 M470 438 Q540 418 610 438" stroke={HAIR_HI} strokeWidth={3.5} fill="none" />
  </g>
);

const Mouth: React.FC<{ m: Expr["mouth"] }> = ({ m }) => {
  if (m === "open")
    return (
      <g>
        <ellipse cx={540} cy={900} rx={30} ry={34} fill="#c8384a" {...ink(3)} />
        <ellipse cx={540} cy={903} rx={18} ry={23} fill="#5a1418" />
        <path d="M526 884 Q540 880 554 884 L552 890 Q540 887 528 890Z" fill="#fff4ec" />
        <ellipse cx={540} cy={916} rx={11} ry={6} fill="#c85a5a" />
      </g>
    );
  if (m === "neutral")
    return (
      <g>
        <path d="M498 886 C512 876 528 874 540 880 C552 874 568 876 582 886 C562 889 518 889 498 886Z" fill="#a8283a" {...ink(3)} />
        <path d="M498 886 C518 889 562 889 582 886 C572 906 556 912 540 912 C524 912 508 906 498 886Z" fill="#c03646" {...ink(3)} />
        <ellipse cx={550} cy={899} rx={11} ry={4} fill="#f08a88" opacity={0.7} />
      </g>
    );
  if (m === "smirk")
    return (
      <g transform="rotate(-4 540 890)">
        <path d="M506 890 C518 880 530 879 540 884 C552 878 566 878 580 882 C562 891 524 893 506 890Z" fill="#a8283a" {...ink(3)} />
        <path d="M506 890 C524 893 562 891 580 882 C574 902 556 910 542 910 C526 910 512 904 506 890Z" fill="#c03646" {...ink(3)} />
        <path d="M580 882 Q588 876 590 870" stroke="#8a3030" strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    );
  return (
    <g>
      <path d="M490 884 C506 871 526 869 540 876 C554 869 574 871 590 884 C566 893 514 893 490 884Z" fill="#a8283a" {...ink(3)} />
      <path d="M490 884 C514 893 566 893 590 884 C580 912 558 920 540 920 C522 920 500 912 490 884Z" fill="#c8384a" {...ink(3)} />
      <ellipse cx={550} cy={905} rx={13} ry={5} fill="#f08a88" opacity={0.75} />
      <path d="M484 878 Q489 887 496 887 M596 878 Q591 887 584 887" stroke="#8a3030" strokeWidth={3} fill="none" strokeLinecap="round" />
    </g>
  );
};

/** Bagian depan kepala: telinga, wajah, fitur, poni, anting. */
const HeadFront: React.FC<{ e: Expr; id: string }> = ({ e, id }) => (
  <g>
    {/* telinga */}
    <ellipse cx={376} cy={770} rx={20} ry={34} fill={SKIN} {...ink(4)} />
    <path d="M372 752 Q384 768 374 790" stroke={SKIN_SH} strokeWidth={3} fill="none" />
    <ellipse cx={704} cy={770} rx={20} ry={34} fill={SKIN} {...ink(4)} />
    <path d="M708 752 Q696 768 706 790" stroke={SKIN_SH} strokeWidth={3} fill="none" />
    {/* wajah */}
    <path d={FACE} fill="url(#skinG)" {...ink(5.5)} />
    <clipPath id={`fc${id}`}>
      <path d={FACE} />
    </clipPath>
    <g clipPath={`url(#fc${id})`}>
      <ellipse cx={384} cy={810} rx={60} ry={250} fill="#a85a48" opacity={0.32} filter="url(#soft18)" />
      <rect x={360} y={628} width={360} height={70} fill="#8a4838" opacity={0.35} filter="url(#soft18)" />
      <path d="M455 950 Q540 1010 625 950 L625 1010 L455 1010Z" fill="#a85a48" opacity={0.25} filter="url(#soft8)" />
      {/* sorot tulang pipi */}
      <ellipse cx={605} cy={790} rx={40} ry={18} fill={SKIN_HI} opacity={0.55} filter="url(#soft8)" />
      <ellipse cx={478} cy={792} rx={34} ry={15} fill={SKIN_HI} opacity={0.35} filter="url(#soft8)" />
      <path d={FACE} transform="translate(-7,0)" fill="none" stroke="#ffc08a" strokeWidth={8} opacity={0.5} />
    </g>
    <ellipse cx={455} cy={822} rx={44} ry={22} fill="url(#blush)" />
    <ellipse cx={625} cy={822} rx={44} ry={22} fill="url(#blush)" />
    {/* alis */}
    <g transform={`translate(0 ${-e.browL})`}>
      <path d="M418 694 Q455 662 510 680 Q462 678 420 700Z" fill="#2a1810" {...ink(2)} />
    </g>
    <g transform={`translate(0 ${-e.browR})`}>
      <path d="M662 694 Q625 662 570 680 Q618 678 660 700Z" fill="#2a1810" {...ink(2)} />
    </g>
    {/* mata */}
    <Eye x={468} y={746} flip e={e} id={`eL${id}`} />
    <Eye x={612} y={746} e={e} id={`eR${id}`} />
    {/* hidung bervolume */}
    <path d="M532 760 Q520 812 526 836" stroke={SKIN_SH} strokeWidth={6} fill="none" opacity={0.5} strokeLinecap="round" filter="url(#soft8)" />
    <path d="M534 770 Q526 812 530 834" stroke={SKIN_SH} strokeWidth={3} fill="none" opacity={0.8} strokeLinecap="round" />
    <path d="M520 846 Q530 853 538 848 M542 848 Q550 853 560 846" stroke="#9a5040" strokeWidth={3} fill="none" strokeLinecap="round" />
    <ellipse cx={546} cy={832} rx={9} ry={5} fill={SKIN_HI} opacity={0.95} />
    {/* mulut */}
    <Mouth m={e.mouth} />
    <path d="M526 958 Q540 965 554 958" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.7} />
    {/* rambut depan */}
    <path d={frontHair} fill={HAIR} {...ink(5.5)} />
    <path d="M415 520 Q540 462 665 520" stroke="url(#hairSheen)" strokeWidth={22} fill="none" strokeLinecap="round" />
    {[1, 3, 4, 6, 8].map((i) => {
      const x1 = 698 - i * 30.8;
      return <path key={i} d={`M${x1 + (x1 - 540) * 0.08} 588 Q${x1 + 2} 628 ${x1} 654`} stroke={HAIR_HI} strokeWidth={3} fill="none" opacity={0.75} />;
    })}
    <path d="M420 560 Q408 600 404 640 M660 560 Q672 600 676 640" stroke={HAIR_HI} strokeWidth={3} fill="none" opacity={0.6} />
    <path d="M362 690 Q350 740 366 790 M718 690 Q730 740 714 790" stroke={HAIR_HI} strokeWidth={3} fill="none" />
    <FlowerEarring x={374} y={802} />
    <FlowerEarring x={706} y={802} />
  </g>
);

/* ------------------------------------------------------------------ */
/* Motif batik                                                          */
/* ------------------------------------------------------------------ */
const BatikFlower: React.FC<{ x: number; y: number; s: number; r: number }> = ({ x, y, s, r }) => (
  <g transform={`translate(${x},${y}) scale(${s}) rotate(${r})`}>
    <path d="M-70 60 C-46 0 -14 80 10 24 C26 -16 52 14 70 -46" stroke={GOLD} strokeWidth={4.5} fill="none" />
    <path d="M-40 40 q-14 -16 -2 -28 q10 14 2 28Z M30 -8 q16 -10 24 4 q-14 8 -24 -4Z M0 50 q-4 18 12 22 q2 -14 -12 -22Z" fill={GOLD} />
    {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => (
      <ellipse key={a} transform={`rotate(${a}) translate(0,-15)`} rx={7} ry={13} fill="#f0b040" stroke="#b8701a" strokeWidth={1.5} />
    ))}
    <circle r={7} fill={RED} stroke="#f0b040" strokeWidth={2} />
  </g>
);

const BatikFill: React.FC<{ x0: number; y0: number; x1: number; y1: number; step: number; s: number }> = ({ x0, y0, x1, y1, step, s }) => {
  const items: React.ReactNode[] = [];
  let r = 0;
  for (let y = y0; y < y1; y += step * 0.9, r++) {
    for (let x = x0 + (r % 2) * (step / 2); x < x1; x += step) {
      const k = Math.round(x * 7 + y * 3);
      items.push(<BatikFlower key={`${x}-${y}`} x={x} y={y} s={s} r={(k % 60) - 30} />);
    }
  }
  return <g>{items}</g>;
};

/* ------------------------------------------------------------------ */
/* Bust (untuk ekspresi)                                                */
/* ------------------------------------------------------------------ */
const Bust: React.FC<{ e: Expr; id: string }> = ({ e, id }) => (
  <g>
    <mask id={`m${id}`}>
      <rect x={0} y={300} width={1080} height={1000} fill={`url(#fadeDown)`} />
    </mask>
    <g mask={`url(#m${id})`}>
      <HairBack bottom={1300} />
      <path d="M190 1400 C175 1290 230 1200 300 1170 C340 1152 380 1142 420 1132 C445 1120 458 1100 462 1075 Q540 1112 618 1075 C622 1100 635 1120 660 1132 C700 1142 740 1152 780 1170 C850 1200 905 1290 890 1400Z" fill="url(#skinG)" {...ink(5)} />
      <path d="M472 930 C470 990 466 1040 456 1100 L624 1100 C614 1040 610 990 608 930Z" fill={SKIN} />
      <path d="M472 930 C470 990 466 1040 460 1085 M608 930 C610 990 614 1040 620 1085" fill="none" {...ink(5)} />
      <path d="M470 935 Q540 1040 610 935 L612 1010 Q540 1060 468 1010Z" fill={SKIN_SH} opacity={0.55} />
      <path d="M505 1112 Q445 1120 385 1144 M575 1112 Q635 1120 695 1144" stroke={SKIN_SH} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.8} />
    </g>
    <HeadFront e={e} id={id} />
    {e.hand && (
      <g transform="translate(556 950) scale(1.35) translate(-556 -950)">
        {/* tangan di dagu */}
        <path d="M600 1230 C602 1180 610 1120 626 1060 L690 1080 C676 1130 670 1190 672 1230Z" fill="url(#skinArm)" {...ink(4.5)} />
        <path d="M600 1060 C590 1030 600 1000 630 995 C665 990 700 1010 704 1045 C708 1080 690 1100 660 1104 C630 1108 606 1092 600 1060Z" fill={SKIN} {...ink(4.5)} />
        <path d="M612 1002 C600 985 580 975 562 968 C548 963 545 950 556 946 C576 940 610 955 632 990" fill={SKIN} {...ink(4)} />
        <path d="M622 1040 Q650 1036 680 1046 M618 1066 Q648 1064 676 1074" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    )}
  </g>
);

/* ------------------------------------------------------------------ */
/* Tampak depan seluruh badan (~7,5 kepala)                             */
/* ------------------------------------------------------------------ */
const DRESS =
  "M300 1420 C420 1388 660 1388 780 1420 C772 1560 742 1700 700 1850 C690 1980 690 2080 692 2150 C740 2300 772 2500 772 2750 C772 3200 762 3800 752 4420 L328 4420 C318 3800 308 3200 308 2750 C308 2500 340 2300 388 2150 C390 2080 390 1980 380 1850 C338 1700 308 1560 300 1420Z";


/* ------------------------------------------------------------------ */
/* Tangan bertaut: digambar di luar grup yang dilebarkan agar proporsinya benar */
/* ------------------------------------------------------------------ */
/** Satu jari: kapsul meruncing dari pangkal (x0,y0) ke ujung (x1,y1), dengan kuku. */
const Finger: React.FC<{ x0: number; y0: number; x1: number; y1: number; w: number; nail?: boolean; fill?: string }> = ({ x0, y0, x1, y1, w, nail = true, fill = SKIN }) => {
  const dx = x1 - x0;
  const dy = y1 - y0;
  const L = Math.hypot(dx, dy);
  const ux = dx / L;
  const uy = dy / L;
  const px = -uy;
  const py = ux;
  const wb = w / 2;
  const wt = w * 0.42;
  const P = (t: number, s: number) => `${(x0 + dx * t + px * s).toFixed(1)} ${(y0 + dy * t + py * s).toFixed(1)}`;
  // sedikit melengkung (ruas tengah lebih lebar) agar tidak kaku
  const d = `M${P(0, -wb)} C${P(0.4, -wb * 1.05)} ${P(0.75, -wt * 1.1)} ${P(0.92, -wt)} A${wt} ${wt} 0 0 0 ${P(0.92, wt)} C${P(0.75, wt * 1.1)} ${P(0.4, wb * 1.05)} ${P(0, wb)}`;
  const nx = x0 + dx * 0.86;
  const ny = y0 + dy * 0.86;
  const ang = (Math.atan2(dy, dx) * 180) / Math.PI;
  return (
    <g>
      <path d={d} fill={fill} {...ink(3.5)} />
      {/* lipatan ruas jari */}
      <path d={`M${P(0.5, -wb * 0.5)} Q${P(0.53, 0)} ${P(0.5, wb * 0.5)}`} stroke={SKIN_SH} strokeWidth={2.5} fill="none" strokeLinecap="round" />
      {nail && (
        <g transform={`translate(${nx} ${ny}) rotate(${ang})`}>
          <ellipse rx={L * 0.09} ry={wt * 0.72} fill="#f6c7b0" stroke="#b86a58" strokeWidth={2} />
          <ellipse cx={-L * 0.02} cy={-wt * 0.25} rx={L * 0.035} ry={wt * 0.18} fill="#fff4ea" opacity={0.85} />
        </g>
      )}
    </g>
  );
};

const HAND_MID = "#d9956f";
const ClaspedHands: React.FC = () => (
  <g transform="translate(540 2462) scale(1.22) translate(-540 -2462)">
    {/* tangan kanan (bawah): telapak menadah, jari melengkung ke kiri dan keluar di bawah tangan atas */}
    <path d="M609 2452 C640 2470 660 2510 650 2560 C640 2610 600 2640 556 2650 C520 2656 500 2640 512 2616 C540 2590 560 2560 566 2520 C570 2490 584 2464 609 2452Z" fill={HAND_MID} {...ink(4)} />
    <Finger x0={560} y0={2620} x1={474} y1={2668} w={30} fill={HAND_MID} />
    <Finger x0={566} y0={2640} x1={486} y1={2694} w={28} fill={HAND_MID} />
    <Finger x0={574} y0={2656} x1={506} y1={2712} w={25} fill={HAND_MID} />
    {/* tangan kiri (atas): punggung tangan terlihat, jari menjuntai ke kanan bawah */}
    <path d="M454 2470 C480 2446 520 2452 548 2476 C580 2502 610 2530 626 2566 L616 2584 C600 2600 560 2604 530 2596 C500 2588 476 2560 462 2530 C454 2512 448 2490 454 2470Z" fill={SKIN} {...ink(4)} />
    {/* jempol kiri: melingkar di sisi dalam */}
    <Finger x0={496} y0={2540} x1={548} y1={2618} w={30} />
    {/* empat jari kiri, dari telunjuk sampai kelingking */}
    <Finger x0={604} y0={2560} x1={662} y1={2648} w={30} />
    <Finger x0={586} y0={2580} x1={640} y1={2676} w={31} />
    <Finger x0={566} y0={2592} x1={612} y1={2690} w={30} />
    <Finger x0={546} y0={2596} x1={582} y1={2684} w={27} />
    {/* buku jari & urat halus di punggung tangan */}
    <ellipse cx={545} cy={2530} rx={50} ry={28} fill={SKIN_HI} opacity={0.55} filter="url(#soft8)" />
    <path d="M498 2492 Q540 2520 584 2546 M494 2510 Q528 2540 560 2572" stroke={SKIN_SH} strokeWidth={2.5} fill="none" strokeLinecap="round" opacity={0.6} />
    {[[600, 2556], [584, 2574], [564, 2586], [546, 2592]].map(([x, y], i) => (
      <path key={i} d={`M${x - 8} ${y + 2} q8 -6 16 0`} stroke={SKIN_SH} strokeWidth={2.5} fill="none" strokeLinecap="round" />
    ))}
  </g>
);

const FullBody: React.FC = () => {
  const e = EXPR.senyum;
  return (
    <g>
      <g transform="translate(540 0) scale(1.12 1) translate(-540 0)"><HairBack2 bottom={2650} id="fb" /></g>
      <g transform="translate(540 0) scale(1.28 1) translate(-540 0)">
      {/* leher & bahu */}
      <path d="M232 1290 C238 1215 300 1185 380 1170 C430 1160 455 1110 462 1075 L618 1075 C625 1110 650 1160 700 1170 C780 1185 842 1215 848 1290 L820 1470 L260 1470Z" fill={SKIN} />
      <ellipse cx={540} cy={1250} rx={200} ry={90} fill={SKIN_HI} opacity={0.45} filter="url(#soft18)" />
      <path d="M232 1290 C238 1215 300 1185 380 1170 C430 1160 455 1110 462 1075 M618 1075 C625 1110 650 1160 700 1170 C780 1185 842 1215 848 1290" fill="none" {...ink(5)} />
      <path d="M472 930 C470 990 466 1040 456 1100 L624 1100 C614 1040 610 990 608 930Z" fill={SKIN} />
      <path d="M472 930 C470 990 466 1040 460 1085 M608 930 C610 990 614 1040 620 1085" fill="none" {...ink(5)} />
      <path d="M470 935 Q540 1040 610 935 L612 1010 Q540 1060 468 1010Z" fill={SKIN_SH} opacity={0.55} />
      <path d="M505 1112 Q445 1120 385 1144 M575 1112 Q635 1120 695 1144" stroke={SKIN_SH} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.8} />

      {/* kemben + kain panjang batik */}
      <path d={DRESS} fill="url(#dressG)" {...ink(6)} />
      <clipPath id="dressClip">
        <path d={DRESS} />
      </clipPath>
      <g clipPath="url(#dressClip)">
        <BatikFill x0={280} y0={1460} x1={820} y1={4260} step={210} s={1.7} />
        {/* bayangan sisi kiri & lipatan */}
        <rect x={290} y={1400} width={120} height={3100} fill="#2a0606" opacity={0.3} />
        <path d="M742 2260 C700 2800 650 3600 610 4420" stroke="#2a0606" strokeWidth={18} fill="none" opacity={0.35} />
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M${600 + i * 18} 3300 L${612 + i * 18} 4420`} stroke="#3a0808" strokeWidth={5} opacity={0.5} />
        ))}
        {/* border tumpal bawah */}
        <rect x={280} y={4240} width={520} height={180} fill="#c9862a" />
        <rect x={280} y={4240} width={520} height={16} fill="#7a3a10" />
        <rect x={280} y={4404} width={520} height={16} fill="#7a3a10" />
        {Array.from({ length: 12 }).map((_, i) => (
          <g key={i}>
            <path d={`M${290 + i * 44} 4400 L${312 + i * 44} 4266 L${334 + i * 44} 4400Z`} fill="#8e2020" stroke="#5a1010" strokeWidth={2} />
            <path d={`M${304 + i * 44} 4390 L${312 + i * 44} 4320 L${320 + i * 44} 4390Z`} fill={GOLD_L} />
          </g>
        ))}
      </g>
      {/* garis lilitan kain */}
      <path d="M742 2260 C700 2800 650 3600 610 4420" stroke={INK} strokeWidth={4.5} fill="none" />
      {/* tepi atas kemben */}
      <path d="M300 1420 C420 1388 660 1388 780 1420" stroke="#f0b040" strokeWidth={6} fill="none" />
      {/* sabuk emas berbunga */}
      <path d="M384 2108 Q540 2088 696 2108 L700 2192 Q540 2172 380 2192Z" fill={GOLD} {...ink(5)} />
      <path d="M384 2126 Q540 2106 696 2126 M382 2174 Q540 2154 698 2174" stroke="#a8641a" strokeWidth={3} fill="none" />
      <g transform="translate(540,2148)">
        {[0, 60, 120, 180, 240, 300].map((r) => (
          <ellipse key={r} transform={`rotate(${r}) translate(0,-30)`} rx={19} ry={27} fill={GOLD_L} {...ink(3.5)} />
        ))}
        <circle r={19} fill="#ffd56a" {...ink(3.5)} />
        <circle r={7} fill="#b8701a" />
      </g>

      {/* lengan utuh: bahu -> siku -> pergelangan, satu bentuk tanpa sambungan */}
      {[false, true].map((m) => {
        const X = (x: number) => (m ? 1080 - x : x);
        const outer = `M${X(232)} 1290 C${X(212)} 1500 ${X(222)} 1810 ${X(276)} 2120 C${X(320)} 2320 ${X(400)} 2440 ${X(468)} 2494`;
        const inner = `M${X(504)} 2440 C${X(432)} 2390 ${X(370)} 2260 ${X(350)} 2100 C${X(334)} 1850 ${X(326)} 1560 ${X(336)} 1380`;
        return (
          <g key={String(m)}>
            <path d={`${outer} L${X(504)} 2440 C${X(432)} 2390 ${X(370)} 2260 ${X(350)} 2100 C${X(334)} 1850 ${X(326)} 1560 ${X(336)} 1380 C${X(320)} 1330 ${X(290)} 1290 ${X(250)} 1240Z`} fill={SKIN} />
            <path d={inner} stroke={SKIN_SH} strokeWidth={26} fill="none" opacity={0.45} filter="url(#soft8)" />
            <path d={outer} fill="none" {...ink(5)} />
            <path d={inner} fill="none" {...ink(4)} />
            <path d={`M${X(344)} 2088 q${m ? 10 : -10} 18 ${m ? 4 : -4} 38`} stroke={SKIN_SH} strokeWidth={3.5} fill="none" strokeLinecap="round" />
            {/* gelang */}
            <path d={`M${X(462)} 2486 L${X(500)} 2434`} stroke={GOLD} strokeWidth={18} strokeLinecap="round" />
            <path d={`M${X(462)} 2486 L${X(500)} 2434`} stroke={INK} strokeWidth={2} />
          </g>
        );
      })}
      {/* selendang batik tersampir di lengan */}
      <path d="M352 2280 C318 2480 292 2900 300 3520 L322 3490 L342 3530 L362 3490 L382 3530 L402 3490 L422 3530 L444 3490 C446 3020 466 2660 520 2480 Z" fill="url(#scarfG)" {...ink(5)} />
      <clipPath id="scarfClip">
        <path d="M352 2280 C318 2480 292 2900 300 3520 L444 3520 C446 3020 466 2660 520 2480Z" />
      </clipPath>
      <g clipPath="url(#scarfClip)">
        <BatikFill x0={300} y0={2400} x1={520} y1={3500} step={130} s={0.9} />
        <path d="M380 2400 C360 2700 350 3100 356 3480 M420 2440 C405 2750 400 3100 404 3480" stroke="#5a1a08" strokeWidth={6} fill="none" opacity={0.5} />
        <rect x={296} y={3420} width={160} height={30} fill={GOLD} opacity={0.85} />
      </g>
      {/* kaki & sandal */}
      {[false, true].map((m) => {
        const X = (x: number) => (m ? 1080 - x : x);
        return (
          <g key={`k${m}`}>
            <path d={`M${X(452)} 4418 C${X(440)} 4460 ${X(428)} 4505 ${X(462)} 4514 C${X(500)} 4520 ${X(522)} 4486 ${X(518)} 4418Z`} fill={SKIN} {...ink(4)} />
            <path d={`M${X(424)} 4512 Q${X(470)} 4530 ${X(528)} 4512 L${X(528)} 4530 Q${X(470)} 4548 ${X(424)} 4530Z`} fill="#6a3a1c" {...ink(3.5)} />
            <path d={`M${X(446)} 4470 Q${X(476)} 4458 ${X(514)} 4472`} stroke="#6a3a1c" strokeWidth={10} fill="none" strokeLinecap="round" />
          </g>
        );
      })}
      </g>
      <ClaspedHands />
      <HeadFront2 e={EXPR2.senyum} id="full" />
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Lembar                                                               */
/* ------------------------------------------------------------------ */
const PALETTE: [string, string][] = [
  ["#161012", "Rambut"],
  ["#5a3420", "Cokelat"],
  ["#e8a97f", "Kulit"],
  ["#c8343a", "Bibir"],
  ["#8e2020", "Batik"],
  ["#e3a43a", "Emas"],
  ["#f4c75a", "Emas muda"],
  ["#f6e6c8", "Krem"],
];

const HEADS: { key: keyof typeof EXPR; label: string; x: number; y: number }[] = [
  { key: "senyum", label: "Senyum", x: 1180, y: 110 },
  { key: "netral", label: "Netral", x: 1820, y: 110 },
  { key: "terkejut", label: "Terkejut", x: 1180, y: 700 },
  { key: "berpikir", label: "Berpikir", x: 1820, y: 700 },
];

export const PutriSheet: React.FC = () => {
  const S_HEAD = 0.6;
  const S_BODY = 0.33;
  return (
    <AbsoluteFill style={{ background: "#120a07" }}>
      <svg viewBox="0 0 2400 1600" width={2400} height={1600} style={{ position: "absolute", inset: 0 }}>
        <SharedDefs />
        <V2Defs />
        {/* latar hangat dengan cahaya di belakang tokoh */}
        <rect width={2400} height={1600} fill="#1c0f09" />
        <g filter="url(#glow)">
          <ellipse cx={480} cy={820} rx={330} ry={720} fill="#7a3e18" opacity={0.85} />
          <ellipse cx={1500} cy={420} rx={330} ry={260} fill="#6a3416" opacity={0.7} />
          <ellipse cx={2140} cy={420} rx={330} ry={260} fill="#6a3416" opacity={0.7} />
          <ellipse cx={1500} cy={1010} rx={330} ry={260} fill="#6a3416" opacity={0.7} />
          <ellipse cx={2140} cy={1010} rx={330} ry={260} fill="#6a3416" opacity={0.7} />
          <ellipse cx={2000} cy={1440} rx={500} ry={120} fill="#c87a2a" opacity={0.35} />
        </g>

        {/* judul */}
        <text x={70} y={92} fontFamily="Playfair Display" fontWeight={700} fontSize={54} fill="#f4c75a" letterSpacing={6}>
          PUTRI
        </text>
        <text x={72} y={136} fontFamily="Playfair Display" fontStyle="italic" fontSize={28} fill="#f6e6c8">
          Character sheet · Majapahit, abad ke-14
        </text>

        {/* tampak depan */}
        <g transform={`translate(480 175) scale(${S_BODY}) translate(-540 -374)`}>
          <FullBody />
        </g>
        <text x={480} y={1585} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={26} fill="#e8c8a0">
          Tampak depan · tinggi ±7,5 kepala
        </text>

        {/* ekspresi */}
        {HEADS.map((h) => (
          <g key={h.key}>
            <g transform={`translate(${h.x + 320} ${h.y}) scale(${S_HEAD}) translate(-540 -372)`}>
              <Bust2 e={EXPR2[h.key]} id={h.key} />
            </g>
            <text x={h.x + 320} y={h.y + 590} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={28} fill="#f6e6c8">
              {h.label}
            </text>
          </g>
        ))}

        {/* palet warna */}
        {PALETTE.map(([c, n], i) => (
          <g key={c} transform={`translate(${1240 + i * 132} 1360)`}>
            <rect width={108} height={108} rx={14} fill={c} stroke="#f6e6c8" strokeOpacity={0.35} strokeWidth={2} />
            <text x={54} y={142} textAnchor="middle" fontFamily="Playfair Display" fontSize={20} fill="#e8c8a0">
              {n}
            </text>
            <text x={54} y={168} textAnchor="middle" fontFamily="monospace" fontSize={16} fill="#a88a6a">
              {c}
            </text>
          </g>
        ))}
      </svg>
      {/* tekstur kertas + grain */}
      <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.18 }}>
        <svg width={2400} height={1600}>
          <filter id="paper">
            <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={3} seed={4} />
            <feColorMatrix type="saturate" values="0" />
          </filter>
          <rect width={2400} height={1600} filter="url(#paper)" />
        </svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ opacity: 0.1, mixBlendMode: "overlay" }}>
        <Img src={staticFile("grain.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
