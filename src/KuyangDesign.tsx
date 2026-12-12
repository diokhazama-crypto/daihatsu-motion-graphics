import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill } from "remotion";
import { FACE2, V2Defs } from "./PutriV2";

/**
 * Lembar desain "Kuyang": bayi, suami, kuyang (2400x1600) dan latar pembuka (1080x1920).
 * Gaya detail: 3 tingkat bayangan lembut, gradasi warna, highlight, garis berwarna tebal-tipis.
 */

/* ------------------------------------------------------------------ */
/* Bantuan umum                                                          */
/* ------------------------------------------------------------------ */
export const Defs: React.FC = () => (
  <defs>
    <filter id="b2" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="2" /></filter>
    <filter id="b5" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="5" /></filter>
    <filter id="b10" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="10" /></filter>
    <filter id="b20" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="20" /></filter>
    <filter id="b40" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="40" /></filter>
    <filter id="grainF">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={3} />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <filter id="woodF">
      <feTurbulence type="fractalNoise" baseFrequency="0.004 0.12" numOctaves={3} seed={8} />
      <feColorMatrix type="saturate" values="0" />
    </filter>
    <pattern id="stubble" width={9} height={9} patternUnits="userSpaceOnUse">
      <circle cx={2} cy={3} r={1.1} fill="#3a2418" />
      <circle cx={6.5} cy={7} r={1} fill="#3a2418" />
      <circle cx={7} cy={1.5} r={0.8} fill="#3a2418" />
    </pattern>
  </defs>
);

/** Garis tebal-tipis: garis tipis + garis tebal hanya di sisi bayangan (kiri). */
export const VL: React.FC<{ d: string; c: string; w?: number; W?: number; cut?: number }> = ({ d, c, w = 3, W = 7, cut = 520 }) => (
  <g>
    <clipPath id={`vl${cut}`}>
      <rect x={-2000} y={-2000} width={2000 + cut} height={6000} />
    </clipPath>
    <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" />
    <path d={d} fill="none" stroke={c} strokeWidth={W} strokeLinejoin="round" strokeLinecap="round" clipPath={`url(#vl${cut})`} />
  </g>
);

/** Bingkai lembar desain 2400x1600. */
export const Sheet: React.FC<{ title: string; sub: string; bg: [string, string]; accent: string; children: React.ReactNode }> = ({ title, sub, bg, accent, children }) => (
  <AbsoluteFill>
    <svg viewBox="0 0 2400 1600" width={2400} height={1600} style={{ position: "absolute", inset: 0 }}>
      <Defs />
      <V2Defs />
      <defs>
        <radialGradient id="sheetBg" cx="0.3" cy="0.45" r="0.9">
          <stop offset="0" stopColor={bg[0]} />
          <stop offset="1" stopColor={bg[1]} />
        </radialGradient>
      </defs>
      <rect width={2400} height={1600} fill="url(#sheetBg)" />
      <rect width={2400} height={1600} filter="url(#grainF)" opacity={0.06} />
      <line x1={1040} y1={200} x2={1040} y2={1520} stroke={accent} strokeOpacity={0.25} strokeWidth={2} />
      <text x={70} y={96} fontFamily="Playfair Display" fontWeight={700} fontSize={58} fill={accent} letterSpacing={6}>
        {title}
      </text>
      <text x={72} y={142} fontFamily="Playfair Display" fontStyle="italic" fontSize={28} fill="#f0e4d4">
        {sub}
      </text>
      {children}
    </svg>
  </AbsoluteFill>
);

export const Label: React.FC<{ x: number; y: number; t: string; size?: number }> = ({ x, y, t, size = 28 }) => (
  <text x={x} y={y} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={size} fill="#f0e4d4">
    {t}
  </text>
);

export const Palette: React.FC<{ x: number; y: number; items: [string, string][] }> = ({ x, y, items }) => (
  <g>
    {items.map(([c, n], i) => (
      <g key={c + n} transform={`translate(${x + i * 128} ${y})`}>
        <rect width={100} height={100} rx={14} fill={c} stroke="#f0e4d4" strokeOpacity={0.35} strokeWidth={2} />
        <text x={50} y={132} textAnchor="middle" fontFamily="Playfair Display" fontSize={19} fill="#e8d8c4">
          {n}
        </text>
        <text x={50} y={156} textAnchor="middle" fontFamily="monospace" fontSize={15} fill="#a8988a">
          {c}
        </text>
      </g>
    ))}
  </g>
);

/** Sel ekspresi: isi dipotong ke rentang y0..y1 (koordinat karakter), diskalakan ke titik (x,y). */
export const Cell: React.FC<{ x: number; y: number; s: number; y0: number; y1: number; label: string; id: string; children: React.ReactNode }> = ({ x, y, s, y0, y1, label, id, children }) => (
  <g>
    <clipPath id={`cell${id}`}>
      <rect x={-200} y={y0} width={1480} height={y1 - y0} rx={30} />
    </clipPath>
    <g transform={`translate(${x} ${y}) scale(${s}) translate(-540 ${-(y0 + y1) / 2})`}>
      <g clipPath={`url(#cell${id})`}>{children}</g>
    </g>
    <Label x={x} y={y + ((y1 - y0) / 2) * s + 44} t={label} />
  </g>
);

/* ================================================================== */
/* BAYI                                                                 */
/* ================================================================== */
const B = { skin: "#f6bfa0", sh1: "#e0957c", sh2: "#c27068", hi: "#fff0e2", line: "#8a4436", blush: "#ff8a7a" };
const BABY_HEAD = "M352 690 C346 540 440 462 540 460 C648 458 736 540 728 690 C726 772 712 824 690 856 C658 902 600 924 540 924 C480 924 422 902 390 856 C368 824 354 772 352 690Z";

export type BabyMood = "tidur" | "bangun" | "nangis" | "senyum";

export const BabyHead: React.FC<{ m: BabyMood; id: string }> = ({ m, id }) => (
  <g>
    <defs>
      <radialGradient id={`bsk${id}`} cx="0.58" cy="0.38" r="0.72">
        <stop offset="0" stopColor="#ffd9c0" />
        <stop offset="0.55" stopColor={B.skin} />
        <stop offset="1" stopColor={B.sh1} />
      </radialGradient>
      <radialGradient id={`bbl${id}`} cx="0.5" cy="0.5" r="0.5">
        <stop offset="0" stopColor={B.blush} stopOpacity={m === "nangis" ? 0.85 : 0.6} />
        <stop offset="1" stopColor={B.blush} stopOpacity="0" />
      </radialGradient>
      <radialGradient id={`beye${id}`} cx="0.5" cy="0.6" r="0.6">
        <stop offset="0" stopColor="#6a3a1e" />
        <stop offset="0.6" stopColor="#2e160a" />
        <stop offset="1" stopColor="#120604" />
      </radialGradient>
    </defs>
    {/* telinga */}
    {[358, 722].map((x, i) => (
      <g key={x}>
        <ellipse cx={x} cy={724} rx={22} ry={30} fill={B.skin} />
        <ellipse cx={x + (i ? -4 : 4)} cy={726} rx={10} ry={18} fill={B.sh1} opacity={0.8} />
        <ellipse cx={x} cy={724} rx={22} ry={30} fill="none" stroke={B.line} strokeWidth={i ? 2.6 : 4.5} />
      </g>
    ))}
    <path d={BABY_HEAD} fill={`url(#bsk${id})`} />
    <clipPath id={`bh${id}`}>
      <path d={BABY_HEAD} />
    </clipPath>
    <g clipPath={`url(#bh${id})`}>
      {/* bayangan sisi kiri, bawah dagu, dan kilau dahi */}
      <path d="M330 520 L440 520 C410 620 404 720 424 800 C444 870 486 910 540 950 L330 950Z" fill={B.sh1} opacity={0.55} filter="url(#b10)" />
      <path d="M330 600 L410 600 C392 700 400 780 430 840 L330 900Z" fill={B.sh2} opacity={0.35} filter="url(#b10)" />
      <ellipse cx={540} cy={918} rx={130} ry={30} fill={B.sh2} opacity={0.4} filter="url(#b10)" />
      <ellipse cx={590} cy={560} rx={110} ry={60} fill={B.hi} opacity={0.75} filter="url(#b20)" />
      <ellipse cx={640} cy={800} rx={50} ry={30} fill={B.hi} opacity={0.6} filter="url(#b10)" />
      {/* rambut halus tipis di kepala */}
      <ellipse cx={540} cy={462} rx={150} ry={34} fill="#3a2418" opacity={0.14} filter="url(#b10)" />
    </g>
    <VL d={BABY_HEAD} c={B.line} w={3} W={6.5} cut={500} />
    {/* helai rambut bayi */}
    <path d="M520 470 C506 436 520 412 552 418 C540 430 538 448 548 468 M560 466 C574 440 600 436 618 452 C600 452 588 460 580 474 M490 478 C478 458 482 440 496 432" stroke="#3a2418" strokeWidth={4} fill="none" strokeLinecap="round" />
    {/* pipi tembam */}
    <ellipse cx={440} cy={800} rx={66} ry={42} fill={`url(#bbl${id})`} />
    <ellipse cx={640} cy={800} rx={66} ry={42} fill={`url(#bbl${id})`} />
    {/* mata */}
    {m === "bangun" &&
      [468, 612].map((x) => (
        <g key={x}>
          <ellipse cx={x} cy={738} rx={34} ry={38} fill="#fbf4ee" stroke={B.line} strokeWidth={3} />
          <ellipse cx={x + 2} cy={742} rx={28} ry={32} fill={`url(#beye${id})`} />
          <ellipse cx={x + 12} cy={726} rx={10} ry={11} fill="#fff" />
          <circle cx={x - 8} cy={754} r={4.5} fill="#fff" opacity={0.85} />
          <path d={`M${x - 36} 726 Q${x} 692 ${x + 36} 722`} stroke="#3a1a14" strokeWidth={5} fill="none" strokeLinecap="round" />
        </g>
      ))}
    {m === "senyum" &&
      [468, 612].map((x) => (
        <g key={x}>
          <path d={`M${x - 34} 744 Q${x} 712 ${x + 34} 744`} stroke="#3a1a14" strokeWidth={6} fill="none" strokeLinecap="round" />
          <path d={`M${x - 30} 762 Q${x} 772 ${x + 30} 762`} stroke={B.sh1} strokeWidth={3} fill="none" strokeLinecap="round" />
        </g>
      ))}
    {m === "tidur" &&
      [468, 612].map((x, i) => (
        <g key={x}>
          <path d={`M${x - 34} 740 Q${x} 764 ${x + 34} 740`} stroke="#3a1a14" strokeWidth={5.5} fill="none" strokeLinecap="round" />
          {[-20, -6, 8, 22].map((o) => (
            <line key={o} x1={x + o} y1={752 - Math.abs(o) * 0.25} x2={x + o + (i ? 3 : -3)} y2={764 - Math.abs(o) * 0.25} stroke="#3a1a14" strokeWidth={2.4} strokeLinecap="round" />
          ))}
          <path d={`M${x - 30} 724 Q${x} 712 ${x + 30} 724`} stroke={B.sh1} strokeWidth={3} fill="none" opacity={0.7} />
        </g>
      ))}
    {m === "nangis" &&
      [468, 612].map((x, i) => (
        <g key={x}>
          <path d={`M${x - 34} ${i ? 730 : 744} L${x} 740 L${x + 34} ${i ? 744 : 730}`} stroke="#3a1a14" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          <path d={`M${x - 30} 718 Q${x} ${i ? 706 : 726} ${x + 30} ${i ? 726 : 706}`} stroke={B.sh1} strokeWidth={4} fill="none" />
          {/* air mata */}
          <path d={`M${x + (i ? 30 : -30)} 750 C${x + (i ? 40 : -40)} 790 ${x + (i ? 30 : -30)} 820 ${x + (i ? 36 : -36)} 850`} stroke="#bfe6ff" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.85} />
          <ellipse cx={x + (i ? 36 : -36)} cy={856} rx={8} ry={11} fill="#d8f0ff" stroke="#7ab0d0" strokeWidth={2} />
        </g>
      ))}
    {/* alis tipis */}
    {m !== "nangis" && <path d="M436 686 Q466 676 494 684 M586 684 Q614 676 644 686" stroke="#8a5a44" strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.6} />}
    {m === "nangis" && <path d="M436 676 Q466 690 494 700 M586 700 Q614 690 644 676" stroke="#8a5a44" strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.7} />}
    {/* hidung kancing */}
    <ellipse cx={540} cy={800} rx={16} ry={11} fill={B.sh1} opacity={0.5} />
    <ellipse cx={546} cy={794} rx={7} ry={5} fill={B.hi} />
    <circle cx={532} cy={806} r={3} fill={B.line} opacity={0.6} />
    <circle cx={550} cy={806} r={3} fill={B.line} opacity={0.6} />
    {/* mulut */}
    {m === "tidur" && <path d="M524 846 Q540 856 556 846 Q540 864 524 846Z" fill="#e0707a" stroke={B.line} strokeWidth={2.5} />}
    {m === "bangun" && <ellipse cx={540} cy={852} rx={13} ry={10} fill="#c8505e" stroke={B.line} strokeWidth={2.5} />}
    {m === "senyum" && (
      <g>
        <path d="M506 836 Q540 880 574 836 Q540 852 506 836Z" fill="#b8404e" stroke={B.line} strokeWidth={3} />
        <ellipse cx={540} cy={858} rx={14} ry={7} fill="#f08890" />
      </g>
    )}
    {m === "nangis" && (
      <g>
        <path d="M494 836 C500 812 580 812 586 836 C592 880 564 900 540 900 C516 900 488 880 494 836Z" fill="#6a1a2a" stroke={B.line} strokeWidth={3} />
        <path d="M502 832 C520 822 560 822 578 832 L574 842 C556 834 524 834 506 842Z" fill="#f2a0a8" />
        <ellipse cx={540} cy={884} rx={24} ry={12} fill="#e86a7a" />
      </g>
    )}
  </g>
);

/** Bedong batik kawung yang membungkus badan, dengan tudung & kepalan tangan kecil. */
export const Swaddle: React.FC<{ id: string; children?: React.ReactNode }> = ({ id, children }) => {
  const body = "M330 840 C300 960 300 1180 360 1360 C410 1500 480 1560 540 1564 C600 1560 670 1500 720 1360 C780 1180 780 960 750 840 C700 900 620 930 540 932 C460 930 380 900 330 840Z";
  const hood = "M318 860 C270 700 300 470 420 400 C480 368 600 368 660 400 C780 470 810 700 762 860 C740 820 728 760 724 690 C718 560 640 470 540 468 C440 470 362 560 356 690 C352 760 340 820 318 860Z";
  return (
    <g>
      <defs>
        <linearGradient id={`sw${id}`} x1="0" y1="0" x2="1" y2="0.2">
          <stop offset="0" stopColor="#c9984e" />
          <stop offset="0.45" stopColor="#f2d48c" />
          <stop offset="0.75" stopColor="#f8e2a8" />
          <stop offset="1" stopColor="#d8ae62" />
        </linearGradient>
        <pattern id={`kawung${id}`} width={70} height={70} patternUnits="userSpaceOnUse">
          {[0, 90, 180, 270].map((a) => (
            <ellipse key={a} cx={35} cy={18} rx={10} ry={15} fill="none" stroke="#9a5a22" strokeWidth={3} transform={`rotate(${a} 35 35)`} />
          ))}
          <circle cx={35} cy={35} r={4} fill="#9a5a22" />
          <circle cx={0} cy={0} r={5} fill="#b8743a" />
          <circle cx={70} cy={70} r={5} fill="#b8743a" />
        </pattern>
      </defs>
      {/* tudung di belakang kepala */}
      <path d={hood} fill={`url(#sw${id})`} />
      <clipPath id={`hd${id}`}>
        <path d={hood} />
      </clipPath>
      <g clipPath={`url(#hd${id})`}>
        <rect x={250} y={350} width={600} height={560} fill={`url(#kawung${id})`} opacity={0.55} />
        <path d="M356 690 C362 560 440 470 540 468 C640 470 718 560 724 690" stroke="#7a4a1a" strokeWidth={40} fill="none" opacity={0.35} filter="url(#b10)" />
        <path d="M300 500 L380 500 L360 900 L280 900Z" fill="#7a4a1a" opacity={0.3} filter="url(#b10)" />
      </g>
      <VL d={hood} c="#5a3410" w={3} W={6} cut={520} />
      {children}
      {/* badan terbungkus */}
      <path d={body} fill={`url(#sw${id})`} />
      <clipPath id={`bd${id}`}>
        <path d={body} />
      </clipPath>
      <g clipPath={`url(#bd${id})`}>
        <rect x={280} y={820} width={520} height={760} fill={`url(#kawung${id})`} opacity={0.6} />
        {/* lipatan kain melilit diagonal */}
        {[0, 1, 2].map((i) => (
          <g key={i}>
            <path d={`M300 ${1000 + i * 170} C430 ${960 + i * 170} 600 ${1040 + i * 170} 780 ${940 + i * 170}`} stroke="#7a4a1a" strokeWidth={26} fill="none" opacity={0.3} filter="url(#b5)" />
            <path d={`M300 ${1016 + i * 170} C430 ${976 + i * 170} 600 ${1056 + i * 170} 780 ${956 + i * 170}`} stroke="#fff4d0" strokeWidth={8} fill="none" opacity={0.5} filter="url(#b2)" />
            <path d={`M300 ${1000 + i * 170} C430 ${960 + i * 170} 600 ${1040 + i * 170} 780 ${940 + i * 170}`} stroke="#5a3410" strokeWidth={3} fill="none" opacity={0.7} />
          </g>
        ))}
        <path d="M300 820 L400 820 C380 1000 390 1300 450 1600 L300 1600Z" fill="#7a4a1a" opacity={0.3} filter="url(#b20)" />
        <ellipse cx={540} cy={880} rx={210} ry={50} fill="#7a4a1a" opacity={0.35} filter="url(#b10)" />
      </g>
      <VL d={body} c="#5a3410" w={3} W={6.5} cut={520} />
      {/* kepalan tangan kecil menyembul di bawah dagu */}
      <g>
        <path d="M600 930 C590 900 610 880 640 884 C668 888 680 912 672 936 C664 958 620 962 600 930Z" fill={B.skin} stroke={B.line} strokeWidth={3.5} />
        <path d="M616 900 q8 -8 18 -4 M630 896 q8 -6 18 0 M646 900 q8 -2 14 6" stroke={B.sh1} strokeWidth={3} fill="none" strokeLinecap="round" />
        <ellipse cx={650} cy={920} rx={12} ry={8} fill={B.hi} opacity={0.7} />
      </g>
    </g>
  );
};

export const BayiSheet: React.FC = () => (
  <Sheet title="BAYI" sub="Desain karakter · anak sang ibu, ±4 bulan, dibedong kain kawung" bg={["#4a3a2a", "#1a120c"]} accent="#f2c46a">
    <g transform="translate(540 820) scale(0.98) translate(-540 -966)">
      <Swaddle id="main">
        <BabyHead m="tidur" id="main" />
      </Swaddle>
    </g>
    <Label x={540} y={1560} t="Tampak depan · tertidur dalam bedong" />
    {(
      [
        ["tidur", "Tidur", 1340, 440],
        ["bangun", "Bangun", 1880, 440],
        ["senyum", "Tertawa", 1340, 1000],
        ["nangis", "Menangis", 1880, 1000],
      ] as [BabyMood, string, number, number][]
    ).map(([m, l, x, y]) => (
      <Cell key={m} x={x} y={y} s={0.6} y0={380} y1={1100} label={l} id={`b${m}`}>
        <Swaddle id={m}>
          <BabyHead m={m} id={m} />
        </Swaddle>
      </Cell>
    ))}
    <Palette x={1230} y={1400} items={[["#f6bfa0", "Kulit"], ["#e0957c", "Bayangan"], ["#ff8a7a", "Pipi"], ["#f2d48c", "Bedong"], ["#9a5a22", "Kawung"], ["#3a2418", "Rambut"]]} />
  </Sheet>
);

/* ================================================================== */
/* SUAMI                                                                */
/* ================================================================== */
const M = { skin: "#d39a72", sh1: "#b07454", sh2: "#80493c", hi: "#f2c8a4", rim: "#ffd8b0", line: "#4a2418", hair: "#141012", hairMid: "#2e2628" };
const MFACE = "M380 690 C376 580 450 506 540 506 C630 506 704 580 700 690 C700 790 694 860 668 918 C640 976 596 1004 540 1006 C484 1004 440 976 412 918 C386 860 380 790 380 690Z";
export type HMood = "senyum" | "bicara" | "serius" | "janggal";

export const MaleEye: React.FC<{ x: number; flip?: boolean; dx?: number; open?: number; id: string }> = ({ x, flip, dx = 0, open = 1, id }) => {
  const o = open;
  const shape = `M-42 4 C-28 ${-26 * o} 22 ${-28 * o} 42 -2 C26 16 -22 18 -42 4Z`;
  return (
    <g transform={`translate(${x} 750) scale(${flip ? -1 : 1} 1)`}>
      <defs>
        <radialGradient id={`mi${id}`} cx="0.5" cy="0.62" r="0.62">
          <stop offset="0" stopColor="#8a5a2e" />
          <stop offset="0.55" stopColor="#4a2610" />
          <stop offset="1" stopColor="#1a0a04" />
        </radialGradient>
      </defs>
      <path d={shape} fill="url(#v2white)" />
      <clipPath id={`me${id}`}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#me${id})`}>
        <circle cx={(flip ? -dx : dx) - 2} cy={1} r={20} fill={`url(#mi${id})`} />
        <circle cx={(flip ? -dx : dx) - 2} cy={1} r={20} fill="none" stroke="#120604" strokeWidth={2.5} />
        <circle cx={(flip ? -dx : dx) - 2} cy={1} r={8.5} fill="#0a0402" />
        <path d={`M-50 ${-26 * o} C-10 ${-16 * o} 20 ${-20 * o} 50 ${-6 * o}`} stroke="#5a2a20" strokeWidth={16} fill="none" opacity={0.45} />
        <circle cx={(flip ? -dx : dx) + 5} cy={-6} r={5.5} fill="#fff" />
        <circle cx={(flip ? -dx : dx) - 8} cy={8} r={2.4} fill="#fff" opacity={0.8} />
      </g>
      <path d={`M-44 6 C-28 ${-26 * o} 22 ${-28 * o} 42 -2 L48 -6 C30 ${-20 * o} -18 ${-24 * o} -44 6Z`} fill="#1a0c08" stroke="#1a0c08" strokeWidth={3} strokeLinejoin="round" />
      <path d="M-36 12 C-14 20 18 18 38 4" fill="none" stroke="#6a3424" strokeWidth={2} strokeLinecap="round" />
      <path d={`M-30 ${-20 - 14 * o} Q4 ${-36 - 14 * o} 38 ${-18 - 6 * o}`} fill="none" stroke={M.line} strokeWidth={2.4} strokeLinecap="round" opacity={0.7} />
    </g>
  );
};

export const HusbandHead: React.FC<{ m: HMood; id: string }> = ({ m, id }) => {
  const smile = m === "senyum" ? 1 : m === "janggal" ? 1.6 : m === "bicara" ? 0.3 : 0;
  return (
    <g>
      <defs>
        <radialGradient id={`hs${id}`} cx="0.6" cy="0.4" r="0.75">
          <stop offset="0" stopColor="#e2ae86" />
          <stop offset="0.6" stopColor={M.skin} />
          <stop offset="1" stopColor={M.sh1} />
        </radialGradient>
        <linearGradient id={`hh${id}`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#0c0a0c" />
          <stop offset="0.55" stopColor="#221c1e" />
          <stop offset="1" stopColor="#141012" />
        </linearGradient>
      </defs>
      {/* telinga */}
      {[384, 696].map((x, i) => (
        <g key={x}>
          <ellipse cx={x} cy={770} rx={24} ry={38} fill={M.skin} />
          <ellipse cx={x + (i ? -4 : 4)} cy={772} rx={11} ry={22} fill={M.sh1} />
          <path d={`M${x + (i ? -6 : 6)} 752 q${i ? -10 : 10} 18 0 36`} stroke={M.sh2} strokeWidth={3} fill="none" />
          <ellipse cx={x} cy={770} rx={24} ry={38} fill="none" stroke={M.line} strokeWidth={i ? 2.8 : 5} />
        </g>
      ))}
      <path d={MFACE} fill={`url(#hs${id})`} />
      <clipPath id={`hf${id}`}>
        <path d={MFACE} />
      </clipPath>
      <g clipPath={`url(#hf${id})`}>
        <path d="M360 600 L470 600 C444 690 440 780 458 852 C476 914 506 960 552 1012 L360 1012Z" fill={M.sh1} opacity={0.6} filter="url(#b20)" />
        <path d="M360 640 L430 640 C416 720 420 800 438 860 L360 900Z" fill={M.sh2} opacity={0.35} filter="url(#b10)" />
        <path d="M360 690 L720 690 L720 720 Q620 740 540 732 Q450 740 360 722Z" fill={M.sh1} opacity={0.5} filter="url(#b5)" />
        {/* bayangan janggut tipis kebiruan + tekstur titik */}
        <path d="M420 860 Q440 960 540 1000 Q640 960 660 860 Q620 930 540 940 Q460 930 420 860Z" fill="#5a4a52" opacity={0.28} filter="url(#b5)" />
        <path d="M420 860 Q440 960 540 1000 Q640 960 660 860 Q620 930 540 940 Q460 930 420 860Z" fill="url(#stubble)" opacity={0.45} />
        <path d="M488 878 Q540 862 592 878 L592 890 Q540 876 488 890Z" fill="url(#stubble)" opacity={0.5} />
        <ellipse cx={612} cy={640} rx={70} ry={40} fill={M.hi} opacity={0.6} filter="url(#b10)" />
        <ellipse cx={622} cy={812} rx={44} ry={20} fill={M.hi} opacity={0.55} filter="url(#b10)" />
        <path d={MFACE} transform="translate(-7 1)" fill="none" stroke={M.rim} strokeWidth={7} opacity={0.5} filter="url(#b2)" />
      </g>
      <VL d={MFACE} c={M.line} w={3} W={7} />
      {/* alis tebal dari helai */}
      {[false, true].map((f) => (
        <g key={String(f)} transform={f ? "translate(1080 0) scale(-1 1)" : undefined}>
          <path d={m === "serius" ? "M414 690 Q460 676 512 694 L510 710 Q460 694 416 706Z" : "M414 690 Q460 664 512 684 L510 700 Q460 684 416 704Z"} fill="#18100e" />
          {[0, 1, 2, 3, 4, 5].map((i) => (
            <line key={i} x1={424 + i * 15} y1={700 - i * 1.5} x2={434 + i * 15} y2={684 - i * 1.5} stroke="#3a2a24" strokeWidth={2} />
          ))}
        </g>
      ))}
      <MaleEye x={468} flip dx={m === "bicara" ? 4 : 0} open={m === "janggal" ? 1.15 : 1} id={`${id}L`} />
      <MaleEye x={612} dx={m === "bicara" ? 4 : 0} open={m === "janggal" ? 1.15 : 1} id={`${id}R`} />
      {/* hidung tegas */}
      <path d="M538 760 C532 800 528 830 532 852" stroke={M.sh1} strokeWidth={8} fill="none" opacity={0.7} filter="url(#b2)" />
      <path d="M512 852 Q520 866 534 862 M546 862 Q560 866 568 852" stroke={M.line} strokeWidth={3} fill="none" strokeLinecap="round" />
      <path d="M512 852 C506 838 514 828 526 830 M568 852 C574 838 566 828 554 830" stroke={M.line} strokeWidth={2.4} fill="none" strokeLinecap="round" />
      <ellipse cx={548} cy={838} rx={10} ry={6} fill={M.hi} />
      <path d="M552 770 Q558 805 554 826" stroke={M.hi} strokeWidth={3.5} fill="none" strokeLinecap="round" opacity={0.85} />
      {/* kumis tipis */}
      <path d="M494 884 Q540 870 586 884 Q540 878 494 884Z" fill="#241816" opacity={0.75} />
      {/* mulut */}
      {m === "bicara" ? (
        <g>
          <path d="M500 902 C506 892 574 892 580 902 C580 936 560 950 540 950 C520 950 500 936 500 902Z" fill="#5a1a1e" stroke={M.line} strokeWidth={3} />
          <path d="M506 900 L574 900 L570 910 L510 910Z" fill="#f4ece0" />
          <ellipse cx={540} cy={938} rx={20} ry={8} fill="#b8505a" />
        </g>
      ) : (
        <g>
          <path d={`M${498 - smile * 10} ${900 - smile * 10} Q540 ${906 + smile * 10} ${582 + smile * 10} ${900 - smile * 10}`} stroke={M.line} strokeWidth={4} fill="none" strokeLinecap="round" />
          {m === "janggal" && (
            <g>
              <path d="M482 884 Q540 932 598 884 Q540 914 482 884Z" fill="#f4ece0" stroke={M.line} strokeWidth={3} />
              {[500, 516, 532, 548, 564, 580].map((x) => (
                <line key={x} x1={x} y1={890} x2={x} y2={906} stroke="#a8988a" strokeWidth={1.5} />
              ))}
            </g>
          )}
          <path d={`M510 ${916 + smile * 4} Q540 ${928 + smile * 4} 570 ${916 + smile * 4}`} stroke={M.sh1} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.8} />
        </g>
      )}
      {/* rambut: jambul berhelai + poni runcing, tipis di pelipis */}
      <path d="M376 700 C372 740 378 772 386 792 M704 700 C708 740 702 772 694 792" stroke="#141012" strokeWidth={14} opacity={0.4} filter="url(#b2)" />
      <path d="M368 724 C350 610 368 530 414 484 L424 452 L452 468 L468 434 L498 454 L520 422 L546 448 L572 424 L592 452 L622 434 L636 462 L666 456 L668 490 C710 520 732 566 726 616 C724 662 716 694 708 724 C700 676 690 646 676 626 L662 646 L648 612 L630 660 L612 600 L590 632 L570 606 L546 672 L524 604 L500 640 L480 612 L458 662 L440 616 L414 650 C396 676 380 696 368 724Z" fill={`url(#hh${id})`} />
      <clipPath id={`hr${id}`}>
        <path d="M368 724 C350 610 368 530 414 484 L424 452 L452 468 L468 434 L498 454 L520 422 L546 448 L572 424 L592 452 L622 434 L636 462 L666 456 L668 490 C710 520 732 566 726 616 C724 662 716 694 708 724 C700 676 690 646 676 626 L662 646 L648 612 L630 660 L612 600 L590 632 L570 606 L546 672 L524 604 L500 640 L480 612 L458 662 L440 616 L414 650 C396 676 380 696 368 724Z" />
      </clipPath>
      <g clipPath={`url(#hr${id})`}>
        {[[420, 650], [452, 640], [490, 632], [530, 624], [566, 592], [600, 610], [640, 630], [676, 640], [700, 690]].map(([x, y], i) => (
          <path key={i} d={`M${560 + (i - 4) * 12} 448 Q${(x + 560) / 2 + (i % 2 ? 14 : -10)} ${(y + 448) / 2} ${x} ${y}`} stroke={i % 2 ? M.hairMid : "#3a3236"} strokeWidth={i % 3 ? 9 : 5} fill="none" strokeLinecap="round" />
        ))}
        {[[470, 486, 510, 470], [530, 470, 570, 462], [590, 474, 626, 486], [500, 520, 536, 508], [560, 506, 598, 516]].map(([x1, y1, x2, y2], i) => (
          <path key={i} d={`M${x1} ${y1} Q${(x1 + x2) / 2} ${Math.min(y1, y2) - 8} ${x2} ${y2}`} stroke="#8a8088" strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.75} />
        ))}
        <path d="M368 724 L368 520 L430 520 C404 600 396 660 392 724Z" fill="#000" opacity={0.35} filter="url(#b10)" />
      </g>
      <VL d="M368 724 C350 610 368 530 414 484 L424 452 L452 468 L468 434 L498 454 L520 422 L546 448 L572 424 L592 452 L622 434 L636 462 L666 456 L668 490 C710 520 732 566 726 616 C724 662 716 694 708 724 C700 676 690 646 676 626 L662 646 L648 612 L630 660 L612 600 L590 632 L570 606 L546 672 L524 604 L500 640 L480 612 L458 662 L440 616 L414 650 C396 676 380 696 368 724Z" c="#0a0608" w={2.6} W={5.5} />
    </g>
  );
};

export const HusbandBust: React.FC<{ m: HMood; id: string }> = ({ m, id }) => (
  <g>
    <defs>
      <linearGradient id={`kaos${id}`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#3e4654" />
        <stop offset="0.45" stopColor="#6a7484" />
        <stop offset="0.8" stopColor="#7c8696" />
        <stop offset="1" stopColor="#525a68" />
      </linearGradient>
      <pattern id={`plaid${id}`} width={80} height={80} patternUnits="userSpaceOnUse">
        <rect width={80} height={80} fill="#2a5a4a" />
        <rect y={0} width={80} height={22} fill="#3e7a62" opacity={0.9} />
        <rect x={0} width={22} height={80} fill="#3e7a62" opacity={0.7} />
        <rect y={36} width={80} height={6} fill="#d8b04a" />
        <rect x={36} width={6} height={80} fill="#d8b04a" opacity={0.8} />
        <rect y={60} width={80} height={3} fill="#e8e0d0" opacity={0.6} />
      </pattern>
    </defs>
    {/* leher kokoh bersambung ke bahu */}
    <path d="M466 930 C464 990 458 1040 446 1090 C430 1124 390 1140 340 1150 L740 1150 C690 1140 650 1124 634 1090 C622 1040 616 990 614 930Z" fill={M.skin} />
    <clipPath id={`nk${id}`}>
      <path d="M466 930 C464 990 458 1040 446 1090 C430 1124 390 1140 340 1150 L740 1150 C690 1140 650 1124 634 1090 C622 1040 616 990 614 930Z" />
    </clipPath>
    <g clipPath={`url(#nk${id})`}>
      <path d="M440 930 L640 930 L640 1010 Q540 1080 440 1010Z" fill={M.sh1} opacity={0.85} filter="url(#b5)" />
      <path d="M430 930 L496 930 L486 1100 L430 1120Z" fill={M.sh2} opacity={0.35} filter="url(#b10)" />
      <ellipse cx={560} cy={1140} rx={160} ry={24} fill={M.sh1} opacity={0.5} filter="url(#b5)" />
    </g>
    <path d="M530 1030 q10 18 0 34" stroke={M.sh1} strokeWidth={5} fill="none" />
    <path d="M466 930 C464 990 458 1040 446 1090 C430 1124 390 1140 340 1150 M614 930 C616 990 622 1040 634 1090 C650 1124 690 1140 740 1150" fill="none" stroke={M.line} strokeWidth={4} strokeLinecap="round" />
    {/* kaos oblong */}
    <path d="M190 1720 C186 1480 200 1300 280 1220 C330 1176 380 1158 420 1150 Q540 1200 660 1150 C700 1158 750 1176 800 1220 C880 1300 894 1480 890 1720Z" fill={`url(#kaos${id})`} />
    <clipPath id={`ks${id}`}>
      <path d="M190 1720 C186 1480 200 1300 280 1220 C330 1176 380 1158 420 1150 Q540 1200 660 1150 C700 1158 750 1176 800 1220 C880 1300 894 1480 890 1720Z" />
    </clipPath>
    <g clipPath={`url(#ks${id})`}>
      <path d="M270 1250 C300 1400 300 1560 290 1720 M810 1250 C780 1400 780 1560 790 1720" stroke="#2e3440" strokeWidth={30} fill="none" opacity={0.45} filter="url(#b10)" />
      <path d="M620 1420 Q660 1520 640 1640" stroke="#2e3440" strokeWidth={10} fill="none" opacity={0.35} filter="url(#b5)" />
      <ellipse cx={540} cy={1180} rx={180} ry={50} fill="#2e3440" opacity={0.5} filter="url(#b10)" />
      <ellipse cx={720} cy={1300} rx={120} ry={160} fill="#a8b4c4" opacity={0.35} filter="url(#b20)" />
    </g>
    <path d="M420 1150 Q540 1200 660 1150" stroke="#3a4250" strokeWidth={22} fill="none" />
    <path d="M420 1150 Q540 1200 660 1150" stroke="#8a94a4" strokeWidth={5} fill="none" transform="translate(0 -8)" />
    <VL d="M190 1720 C186 1480 200 1300 280 1220 C330 1176 380 1158 420 1150 M660 1150 C700 1158 750 1176 800 1220 C880 1300 894 1480 890 1720" c="#1e222a" w={3} W={6.5} />
    {/* sarung kotak-kotak disampirkan di bahu kiri */}
    <path d="M210 1720 C210 1500 226 1320 290 1220 C330 1176 390 1154 440 1152 C400 1250 384 1450 404 1720Z" fill={`url(#plaid${id})`} />
    <path d="M210 1720 C210 1500 226 1320 290 1220 C330 1176 390 1154 440 1152 C400 1250 384 1450 404 1720Z" fill="#000" opacity={0.18} />
    <path d="M250 1300 C262 1420 272 1560 266 1720 M330 1220 C328 1400 328 1560 330 1720" stroke="#123a2e" strokeWidth={18} fill="none" opacity={0.5} filter="url(#b5)" />
    <path d="M380 1172 C362 1300 352 1500 372 1720" stroke="#a8e0c8" strokeWidth={6} fill="none" opacity={0.4} filter="url(#b2)" />
    <VL d="M210 1720 C210 1500 226 1320 290 1220 C330 1176 390 1154 440 1152 C400 1250 384 1450 404 1720Z" c="#0e2a20" w={3} W={6} />
    <HusbandHead m={m} id={id} />
  </g>
);

export const SuamiSheet: React.FC = () => (
  <Sheet title="SUAMI" sub="Desain karakter · ±30 tahun, kaos oblong & sarung kotak-kotak di bahu" bg={["#2e3a46", "#0e1218"]} accent="#9ad0c0">
    <g transform="translate(540 270) scale(0.9) translate(-540 -446)">
      <HusbandBust m="senyum" id="main" />
    </g>
    <Label x={540} y={1560} t="Tampak depan · tenang, ramah" />
    {(
      [
        ["senyum", "Senyum", 1340, 450],
        ["bicara", "Bicara", 1880, 450],
        ["serius", "Serius", 1340, 1000],
        ["janggal", "Senyum janggal (twist)", 1880, 1000],
      ] as [HMood, string, number, number][]
    ).map(([m, l, x, y]) => (
      <Cell key={m} x={x} y={y} s={0.56} y0={430} y1={1300} label={l} id={`h${m}`}>
        <HusbandBust m={m} id={m} />
      </Cell>
    ))}
    <Palette x={1230} y={1400} items={[["#d39a72", "Kulit"], ["#80493c", "Bayangan"], ["#141012", "Rambut"], ["#6a7484", "Kaos"], ["#2a5a4a", "Sarung"], ["#d8b04a", "Garis emas"]]} />
  </Sheet>
);

/* ================================================================== */
/* KUYANG                                                               */
/* ================================================================== */
export type KMood = { grin: number; open: number; stare: number; brow: number };
export const KM: Record<string, KMood> = {
  tatap: { grin: 0, open: 0, stare: 1, brow: 0 },
  seringai: { grin: 1, open: 0.35, stare: 0.6, brow: 6 },
  bisik: { grin: 0.4, open: 0.45, stare: 0.8, brow: 2 },
  jerit: { grin: 0.3, open: 1, stare: 1.2, brow: 14 },
};

export const KuyangDetail: React.FC<{ m: KMood; id: string; organs?: boolean; sway?: number }> = ({ m, id, organs = true, sway = 0 }) => {
  const sw = sway;
  const half = 64 + m.grin * 46;
  const lift = 4 + m.grin * 24;
  const open = 8 + m.open * 70 + m.grin * 10;
  const mouthTop = `M${540 - half} ${900 - lift} C${540 - half * 0.5} ${896 - lift * 0.3} ${540 + half * 0.5} ${896 - lift * 0.3} ${540 + half} ${900 - lift}`;
  const mouth = `${mouthTop} C${540 + half * 0.6} ${910 + open} ${540 - half * 0.6} ${910 + open} ${540 - half} ${900 - lift}Z`;
  const clumps = Array.from({ length: 22 }).map((_, i) => {
    const a = -1 + (i / 21) * 2;
    const x0 = 540 + a * 210;
    const y0 = 600 + Math.abs(a) * 110;
    const len = 700 + Math.cos(i * 2.3) * 140 + (1 - Math.abs(a)) * 60;
    const xe = 540 + a * (250 + Math.abs(a) * 70) + sw * (0.5 + Math.abs(a));
    const w = 26 + (i % 4) * 9;
    const wv = Math.sin(i * 1.9) * 30;
    return `M${x0 - w} ${y0} C${x0 - w + a * 40 + wv} ${y0 + len * 0.35} ${xe - w * 0.6 - wv} ${y0 + len * 0.7} ${xe} ${y0 + len} C${xe + w * 0.3 - wv} ${y0 + len * 0.72} ${x0 + w + a * 40 + wv} ${y0 + len * 0.37} ${x0 + w} ${y0}Z`;
  });
  return (
    <g>
      <defs>
        <radialGradient id={`ks${id}`} cx="0.6" cy="0.38" r="0.75">
          <stop offset="0" stopColor="#e6ede8" />
          <stop offset="0.55" stopColor="#b9c6c3" />
          <stop offset="1" stopColor="#7e8f92" />
        </radialGradient>
        <radialGradient id={`kso${id}`} cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#241c2a" stopOpacity="0.9" />
          <stop offset="0.6" stopColor="#3a3040" stopOpacity="0.55" />
          <stop offset="1" stopColor="#3a3040" stopOpacity="0" />
        </radialGradient>
        <radialGradient id={`kscl${id}`} cx="0.5" cy="0.4" r="0.7">
          <stop offset="0" stopColor="#f2ead6" />
          <stop offset="1" stopColor="#b8aa94" />
        </radialGradient>
        <radialGradient id={`kir${id}`} cx="0.45" cy="0.4" r="0.6">
          <stop offset="0" stopColor="#ff7a4a" />
          <stop offset="0.5" stopColor="#d01414" />
          <stop offset="1" stopColor="#3a0204" />
        </radialGradient>
        <linearGradient id={`kh${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#221a28" />
          <stop offset="0.5" stopColor="#100c14" />
          <stop offset="1" stopColor="#040205" />
        </linearGradient>
        <radialGradient id={`kht${id}`} cx="0.35" cy="0.3" r="0.75">
          <stop offset="0" stopColor="#ff6a74" />
          <stop offset="0.45" stopColor="#a8182a" />
          <stop offset="1" stopColor="#3a040c" />
        </radialGradient>
        <radialGradient id={`klg${id}`} cx="0.4" cy="0.35" r="0.7">
          <stop offset="0" stopColor="#f6b0b8" />
          <stop offset="0.6" stopColor="#c8606e" />
          <stop offset="1" stopColor="#7a2a3a" />
        </radialGradient>
        <linearGradient id={`kt${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#f2e8cc" />
          <stop offset="1" stopColor="#a8967a" />
        </linearGradient>
      </defs>
      {/* rambut belakang: gumpalan basah runcing */}
      {clumps.map((d, i) => (
        <path key={i} d={d} fill={`url(#kh${id})`} stroke="#020103" strokeWidth={2} />
      ))}
      {clumps.map((d, i) =>
        i % 2 ? null : <path key={`h${i}`} d={d} fill="none" stroke="#7a8098" strokeWidth={2} opacity={0.4} transform="translate(-5 0)" strokeDasharray="80 120" />
      )}
      <path d="M330 690 C290 500 410 380 540 380 C670 380 790 500 750 690 C756 760 740 820 720 860 L360 860 C340 820 324 760 330 690Z" fill={`url(#kh${id})`} />
      {organs && (
        <g>
          {(
            [
              [500, 46, 360, 30, "#b83a4c"],
              [566, -56, 430, 28, "#c8505e"],
              [528, 70, 500, 22, "#9e2a3a"],
              [594, 34, 320, 20, "#d06a76"],
            ] as [number, number, number, number, string][]
          ).map(([x, a, l, w, c], i) => {
            const d = `M${x} 1040 C${x + a + sw * 0.4} ${1040 + l * 0.3} ${x - a + sw * 0.8} ${1040 + l * 0.6} ${x + a * 0.5 + sw} ${1040 + l}`;
            return (
              <g key={i}>
                <path d={d} stroke="#2a0a10" strokeWidth={w + 10} fill="none" strokeLinecap="round" />
                <path d={d} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" />
                <path d={d} transform="translate(5 3)" stroke="#6a1424" strokeWidth={w * 0.45} fill="none" strokeLinecap="round" opacity={0.7} />
                <path d={d} transform="translate(-5 -2)" stroke="#ffc4cc" strokeWidth={4} fill="none" strokeLinecap="round" strokeDasharray="26 22" opacity={0.85} />
              </g>
            );
          })}
          {/* paru-paru & jantung mengilap */}
          <path d="M446 1030 C410 1084 420 1172 476 1184 C522 1192 538 1126 532 1060Z" fill={`url(#klg${id})`} stroke="#3a0a14" strokeWidth={4} />
          <path d="M634 1030 C670 1084 660 1172 604 1184 C558 1192 542 1126 548 1060Z" fill={`url(#klg${id})`} stroke="#3a0a14" strokeWidth={4} />
          {[[470, 1100], [490, 1140], [460, 1150], [610, 1100], [590, 1140], [620, 1150]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={3} fill="#8a3040" opacity={0.6} />
          ))}
          <path d="M540 1062 C508 1028 462 1060 484 1106 C500 1140 540 1160 540 1186 C540 1160 580 1140 596 1106 C618 1060 572 1028 540 1062Z" fill={`url(#kht${id})`} stroke="#2a0408" strokeWidth={4} />
          <ellipse cx={514} cy={1080} rx={12} ry={7} fill="#fff" opacity={0.8} transform="rotate(-30 514 1080)" />
          <path d="M556 1040 q10 -24 28 -30 M530 1044 q-6 -22 -22 -32" stroke="#7a1020" strokeWidth={9} fill="none" strokeLinecap="round" />
          {[[504, 1420], [590, 1480], [548, 1560]].map(([x, y], i) => (
            <g key={i}>
              <ellipse cx={x + sw} cy={y} rx={8} ry={12} fill="#8e1a2a" />
              <ellipse cx={x + sw - 2} cy={y - 4} rx={2.5} ry={4} fill="#ffb0b8" />
            </g>
          ))}
        </g>
      )}
      {/* leher putus */}
      <path d="M470 950 C470 990 472 1010 480 1030 L500 1020 L520 1042 L545 1022 L570 1044 L590 1020 L604 1030 C610 1010 612 990 610 950Z" fill="#a8b4b2" stroke="#2a1a20" strokeWidth={4} />
      <path d="M484 1026 L500 1020 L520 1042 L545 1022 L570 1044 L590 1020 L598 1026" stroke="#7a0a1a" strokeWidth={9} fill="none" strokeLinejoin="round" />
      <path d="M470 950 L540 950 L530 1020 L480 1030Z" fill="#6a7a80" opacity={0.5} filter="url(#b5)" />
      {/* wajah */}
      <path d={FACE2} fill={`url(#ks${id})`} />
      <clipPath id={`kf${id}`}>
        <path d={FACE2} />
      </clipPath>
      <g clipPath={`url(#kf${id})`}>
        <path d="M352 600 L470 600 C440 690 436 780 456 850 C476 912 506 958 550 1010 L352 1010Z" fill="#6e7e88" opacity={0.6} filter="url(#b10)" />
        {/* pipi cekung */}
        <path d="M420 820 Q450 900 500 940 Q440 920 410 860Z M660 820 Q630 900 580 940 Q640 920 670 860Z" fill="#5e6e7a" opacity={0.55} filter="url(#b5)" />
        <ellipse cx={468} cy={756} rx={84} ry={62} fill={`url(#kso${id})`} />
        <ellipse cx={612} cy={756} rx={84} ry={62} fill={`url(#kso${id})`} />
        {/* urat kebiruan */}
        <g stroke="#4e6a86" fill="none" strokeLinecap="round">
          <path d="M398 610 q22 22 10 52 q-10 20 6 46 M408 662 l-16 14" strokeWidth={3.5} />
          <path d="M688 600 q-26 26 -12 56 q8 22 -6 42 M676 656 l18 10" strokeWidth={3.5} />
          <path d="M556 556 q-12 26 6 44 q10 12 0 30" strokeWidth={3} />
        </g>
        <ellipse cx={612} cy={640} rx={80} ry={40} fill="#f4faf6" opacity={0.5} filter="url(#b20)" />
        <path d="M512 850 Q500 900 470 920 M568 850 Q580 900 610 920" stroke="#6e7e88" strokeWidth={4} fill="none" opacity={0.7} />
      </g>
      <VL d={FACE2} c="#2a2230" w={3} W={6.5} />
      {/* mata merah melotot */}
      {[468, 612].map((x, i) => {
        const o = 0.8 + m.stare * 0.25;
        const sh = `M${x - 46} 754 C${x - 30} ${754 - 34 * o} ${x + 30} ${754 - 34 * o} ${x + 46} 754 C${x + 30} ${754 + 26 * o} ${x - 30} ${754 + 26 * o} ${x - 46} 754Z`;
        return (
          <g key={x}>
            <path d={sh} fill={`url(#kscl${id})`} />
            <clipPath id={`ke${id}${i}`}>
              <path d={sh} />
            </clipPath>
            <g clipPath={`url(#ke${id}${i})`}>
              <path d={`M${x - 46} 748 l18 2 l8 -6 M${x + 46} 760 l-16 -2 l-8 6 M${x - 40} 768 l14 -4 M${x + 38} 742 l-14 6`} stroke="#c0141c" strokeWidth={2} fill="none" />
              <circle cx={x + (i ? -3 : 3)} cy={754} r={17 - m.stare * 3} fill={`url(#kir${id})`} />
              <circle cx={x + (i ? -3 : 3)} cy={754} r={4} fill="#080102" />
              <path d={`M${x - 50} ${734 - 6 * o} Q${x} ${722 - 8 * o} ${x + 50} ${734 - 6 * o}`} stroke="#4a3a48" strokeWidth={12} fill="none" opacity={0.5} />
              <circle cx={x + (i ? -3 : 3) + 6} cy={746} r={4.5} fill="#fff" opacity={0.9} />
            </g>
            <path d={sh} fill="none" stroke="#1a1018" strokeWidth={4.5} />
            <path d={`M${x - 40} ${788} Q${x} ${804} ${x + 40} ${788}`} stroke="#3a2e3e" strokeWidth={3} fill="none" opacity={0.7} />
          </g>
        );
      })}
      {/* alis menukik */}
      <path d={`M402 ${688 + m.brow} L514 ${712 + m.brow * 1.6} L510 ${726 + m.brow * 1.6} L400 ${704 + m.brow}Z M678 ${688 + m.brow} L566 ${712 + m.brow * 1.6} L570 ${726 + m.brow * 1.6} L680 ${704 + m.brow}Z`} fill="#120a10" />
      {/* hidung */}
      <path d="M546 780 Q554 822 546 842" stroke="#6e7e88" strokeWidth={6} fill="none" opacity={0.6} filter="url(#b2)" />
      <path d="M524 852 Q532 862 540 856 M540 856 Q548 862 556 852" stroke="#2a2230" strokeWidth={3.2} fill="none" strokeLinecap="round" />
      {/* mulut: bibir pecah, gusi, gigi runcing */}
      <path d={mouth} fill="#2a0410" />
      <clipPath id={`km${id}`}>
        <path d={mouth} />
      </clipPath>
      <g clipPath={`url(#km${id})`}>
        <path d={`${mouthTop} L${540 + half} ${880 - lift} L${540 - half} ${880 - lift}Z`} fill="#8e2236" transform="translate(0 10)" />
        {Array.from({ length: 12 }).map((_, i) => {
          const x = 540 - half + ((i + 0.5) * 2 * half) / 12;
          const ty = 900 - lift + Math.abs(x - 540) * (lift / half) * -0.1;
          return <path key={i} d={`M${x - 8} ${ty - 10} L${x + 8} ${ty - 10} L${x + 1} ${ty + 26}Z`} fill={`url(#kt${id})`} stroke="#5a4a3a" strokeWidth={1.4} />;
        })}
        {Array.from({ length: 10 }).map((_, i) => {
          const x = 540 - half * 0.8 + ((i + 0.5) * 1.6 * half) / 10;
          const by = 906 + open * 0.9;
          return <path key={i} d={`M${x - 7} ${by + 8} L${x + 7} ${by + 8} L${x} ${by - 18}Z`} fill={`url(#kt${id})`} stroke="#5a4a3a" strokeWidth={1.4} />;
        })}
        {m.open > 0.5 && <ellipse cx={540} cy={910 + open * 0.6} rx={half * 0.4} ry={open * 0.2} fill="#6a1424" />}
      </g>
      <path d={mouth} fill="none" stroke="#4a2a3e" strokeWidth={6} strokeLinejoin="round" />
      <path d={`M${540 - half * 0.5} ${898 - lift * 0.6} l6 6 M${540 + half * 0.3} ${897 - lift * 0.5} l-4 7`} stroke="#c8b8c4" strokeWidth={2} />
      {/* rambut depan belah tengah + helai basah menyilang wajah */}
      <path d={`M540 400 C470 400 400 440 370 520 C340 600 350 720 330 860 C326 940 ${312 - sw * 0.5} 1000 ${300 - sw} 1060 L366 1010 C380 980 400 880 410 760 C420 640 460 520 540 440 C620 520 660 640 670 760 C680 880 700 960 714 1010 L${780 + sw} 1060 C${768 + sw * 0.5} 1000 754 940 750 860 C730 720 740 600 710 520 C680 440 610 400 540 400Z`} fill={`url(#kh${id})`} stroke="#020103" strokeWidth={3} />
      {[
        `M514 432 C490 520 474 640 456 724 C448 770 446 812 ${432 + sw * 0.2} 870`,
        `M570 432 C596 540 614 640 636 744 C646 794 656 862 ${672 + sw * 0.2} 936`,
        `M530 442 C522 520 516 600 504 662`,
      ].map((d, i) => (
        <g key={i}>
          <path d={d} stroke="#0a060c" strokeWidth={i === 2 ? 6 : 9} fill="none" strokeLinecap="round" />
          <path d={d} transform="translate(-3 0)" stroke="#8a90a8" strokeWidth={2} fill="none" strokeLinecap="round" opacity={0.55} strokeDasharray="40 30" />
        </g>
      ))}
      <path d="M540 410 C480 470 440 560 420 680 M540 410 C600 470 640 560 660 680 M500 430 C440 520 410 640 396 800 M580 430 C640 520 670 640 684 800" stroke="#6a7088" strokeWidth={3} fill="none" opacity={0.5} />
    </g>
  );
};

export const KuyangSheet: React.FC = () => (
  <Sheet title="KUYANG" sub="Desain karakter · kepala perempuan melayang dengan organ bergelantungan" bg={["#2a3440", "#07090c"]} accent="#ff5a4a">
    <g transform="translate(540 250) scale(0.98) translate(-540 380) translate(0 -760)">
      <KuyangDetail m={KM.seringai} id="main" sway={-10} />
    </g>
    <Label x={540} y={1560} t="Tampak depan · melayang, organ & darah menetes" />
    {(
      [
        ["tatap", "Menatap", 1340, 450],
        ["seringai", "Menyeringai", 1880, 450],
        ["bisik", "Berbisik", 1340, 1000],
        ["jerit", "Menjerit", 1880, 1000],
      ] as [string, string, number, number][]
    ).map(([k, l, x, y]) => (
      <Cell key={k} x={x} y={y} s={0.62} y0={390} y1={1060} label={l} id={`k${k}`}>
        <KuyangDetail m={KM[k]} id={k} organs={false} />
      </Cell>
    ))}
    <Palette x={1230} y={1400} items={[["#b9c6c3", "Kulit pucat"], ["#4e6a86", "Urat"], ["#d01414", "Mata"], ["#100c14", "Rambut"], ["#a8182a", "Jantung"], ["#c8606e", "Organ"]]} />
  </Sheet>
);

/* ================================================================== */
/* LATAR PEMBUKA: rumah panggung di tepi sungai, malam purnama           */
/* ================================================================== */
const rr = (i: number) => {
  const x = Math.sin(i * 91.17 + 3.3) * 43758.5453;
  return x - Math.floor(x);
};

/** Siluet hutan bergelombang. */
const Forest: React.FC<{ y: number; amp: number; step: number; seed: number; fill: string }> = ({ y, amp, step, seed, fill }) => {
  let d = `M-40 ${y + 600} L-40 ${y}`;
  for (let x = -40; x <= 1120; x += step) {
    const h = amp * (0.5 + rr(seed + x) * 0.8);
    d += ` Q${x + step / 2} ${y - h} ${x + step} ${y - rr(seed + x * 3) * amp * 0.3}`;
  }
  return <path d={`${d} L1120 ${y + 600}Z`} fill={fill} />;
};

/** Daun pisang dengan tulang daun dan sobekan. */
const BananaLeaf: React.FC<{ x: number; y: number; r: number; s: number; c1: string; c2: string }> = ({ x, y, r, s, c1, c2 }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
    <path d="M0 0 C60 -60 220 -90 380 -40 C300 -10 200 40 0 0Z" fill={c1} stroke="#0a140e" strokeWidth={3} />
    <path d="M0 0 C140 -30 260 -46 380 -40" stroke={c2} strokeWidth={6} fill="none" />
    {[60, 110, 160, 210, 260, 310].map((t) => (
      <path key={t} d={`M${t} ${-10 - t * 0.08} l${30} ${-34 + t * 0.02}`} stroke={c2} strokeWidth={2.5} opacity={0.7} />
    ))}
    <path d="M170 -66 l-10 30 M250 -62 l-6 26" stroke="#0a140e" strokeWidth={4} />
  </g>
);

export const LatarPembuka: React.FC = () => (
  <AbsoluteFill>
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <Defs />
      <LatarPembukaArt />
    </svg>
  </AbsoluteFill>
);

/** Isi latar pembuka (koordinat 1080x1920). t = frame untuk animasi kecil (air, kunang-kunang). */
export const LatarPembukaArt: React.FC<{ t?: number }> = ({ t = 0 }) => (
    <g>
      <defs>
        <linearGradient id="lpSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0a1228" />
          <stop offset="0.35" stopColor="#1a2a56" />
          <stop offset="0.62" stopColor="#3a5088" />
          <stop offset="0.75" stopColor="#5a6ea0" />
        </linearGradient>
        <radialGradient id="lpMoon" cx="0.42" cy="0.4" r="0.6">
          <stop offset="0" stopColor="#fffdf0" />
          <stop offset="0.7" stopColor="#ece8cc" />
          <stop offset="1" stopColor="#c8c4a8" />
        </radialGradient>
        <radialGradient id="lpHalo" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#c8d4f0" stopOpacity="0.45" />
          <stop offset="1" stopColor="#c8d4f0" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="lpWater" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a5088" />
          <stop offset="0.4" stopColor="#22365e" />
          <stop offset="1" stopColor="#0e1a32" />
        </linearGradient>
        <linearGradient id="lpPlank" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#4a3020" />
          <stop offset="0.5" stopColor="#7a5236" />
          <stop offset="1" stopColor="#5a3a26" />
        </linearGradient>
        <linearGradient id="lpRoof" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5e5650" />
          <stop offset="1" stopColor="#3a3230" />
        </linearGradient>
        <linearGradient id="lpWin" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffe8a0" />
          <stop offset="1" stopColor="#f0a848" />
        </linearGradient>
        <linearGradient id="lpPost" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#2a1a10" />
          <stop offset="0.6" stopColor="#5a3a24" />
          <stop offset="1" stopColor="#3a2416" />
        </linearGradient>
        <clipPath id="lpWall">
          <path d="M250 1010 L830 1010 L830 1290 L250 1290Z" />
        </clipPath>
      </defs>
      {/* langit bertingkat + bintang */}
      <rect width={1080} height={1920} fill="url(#lpSky)" />
      {Array.from({ length: 90 }).map((_, i) => (
        <circle key={i} cx={rr(i) * 1080} cy={rr(i + 200) * 900} r={rr(i + 400) * 2.4 + 0.6} fill="#fff" opacity={0.35 + rr(i + 600) * 0.6} />
      ))}
      {/* bulan purnama + halo lembut + kawah */}
      <circle cx={780} cy={380} r={300} fill="url(#lpHalo)" />
      <circle cx={780} cy={380} r={108} fill="url(#lpMoon)" />
      {[[740, 350, 20], [810, 410, 14], [800, 330, 9], [752, 420, 11]].map(([x, y, r], i) => (
        <g key={i}>
          <circle cx={x} cy={y} r={r} fill="#c8c4a8" opacity={0.7} />
          <circle cx={x + r * 0.2} cy={y + r * 0.2} r={r * 0.8} fill="#dcd8bc" opacity={0.6} />
        </g>
      ))}
      {/* awan tipis bertepi terang */}
      {[[620, 470, 1.2], [930, 540, 0.8], [200, 300, 1.1], [380, 640, 1.3]].map(([x, y, k], i) => (
        <g key={i} transform={`translate(${x} ${y}) scale(${k})`}>
          {[[-120, 10, 70, 30], [-50, -14, 80, 40], [30, -6, 90, 36], [110, 12, 70, 26], [0, 18, 160, 26]].map(([cx, cy, rx, ry], j) => (
            <ellipse key={j} cx={cx} cy={cy} rx={rx} ry={ry} fill="#22305a" />
          ))}
          {[[-50, -30, 60, 14], [30, -22, 70, 14], [-120, -4, 46, 10]].map(([cx, cy, rx, ry], j) => (
            <ellipse key={j} cx={cx} cy={cy} rx={rx} ry={ry} fill="#9aa8d4" opacity={0.55} filter="url(#b5)" />
          ))}
          <ellipse cx={0} cy={30} rx={170} ry={14} fill="#121c38" opacity={0.6} filter="url(#b5)" />
        </g>
      ))}
      {/* hutan berlapis: jauh kebiruan -> dekat gelap */}
      <Forest y={1010} amp={90} step={70} seed={1} fill="#3a4e7a" />
      <Forest y={1060} amp={120} step={90} seed={7} fill="#26385e" />
      <Forest y={1110} amp={150} step={110} seed={13} fill="#182640" />
      {/* pohon kelapa di kejauhan */}
      {[[130, 1080, 260], [940, 1060, 300]].map(([x, y, h], i) => (
        <g key={i}>
          <path d={`M${x} ${y} Q${x + 20} ${y - h * 0.5} ${x + 8} ${y - h}`} stroke="#141e34" strokeWidth={12} fill="none" />
          {[-140, -100, -60, -20, 20, 60].map((a, k) => (
            <path key={k} d={`M${x + 8} ${y - h} q${Math.cos((a * Math.PI) / 180) * 70} ${Math.sin((a * Math.PI) / 180) * 50 - 10} ${Math.cos((a * Math.PI) / 180) * 130} ${Math.sin((a * Math.PI) / 180) * 70 + 40}`} stroke="#141e34" strokeWidth={14} fill="none" strokeLinecap="round" />
          ))}
        </g>
      ))}
      {/* sungai: gradasi, pantulan bulan pecah, riak */}
      <rect x={0} y={1300} width={1080} height={620} fill="url(#lpWater)" />
      {Array.from({ length: 14 }).map((_, i) => (
        <rect key={i} x={760 - (40 + i * 6) / 2 + Math.sin(i * 2.1) * 24} y={1320 + i * 26} width={40 + i * 6} height={5} rx={2.5} fill="#f4f0d4" opacity={0.75 - i * 0.045} />
      ))}
      {Array.from({ length: 30 }).map((_, i) => (
        <path key={i} d={`M${rr(i + 30) * 1080} ${1330 + rr(i + 60) * 560} q${20} ${-6} ${40} 0 q${20} ${6} ${40} 0`} stroke="#7a90c0" strokeWidth={2.5} fill="none" opacity={0.45} />
      ))}
      {/* rumah panggung */}
      <g>
        {/* tiang kayu ulin + bayangan di air */}
        {[280, 400, 560, 700, 800].map((x) => (
          <g key={x}>
            <rect x={x} y={1280} width={26} height={150} fill="url(#lpPost)" stroke="#120a06" strokeWidth={3} />
            <rect x={x} y={1432} width={26} height={110} fill="#0c1426" opacity={0.6} />
          </g>
        ))}
        <path d="M290 1300 L420 1400 M420 1300 L290 1400 M570 1300 L710 1400 M710 1300 L570 1400" stroke="#2a1a10" strokeWidth={10} />
        {/* dinding papan dengan serat kayu */}
        <path d="M250 1010 L830 1010 L830 1290 L250 1290Z" fill="url(#lpPlank)" />
        <g clipPath="url(#lpWall)">
          {Array.from({ length: 11 }).map((_, i) => (
            <g key={i}>
              <rect x={250} y={1010 + i * 26} width={580} height={26} fill={i % 2 ? "#6a4630" : "#7a5238"} opacity={0.55} />
              <line x1={250} y1={1036 + i * 26} x2={830} y2={1036 + i * 26} stroke="#2e1c10" strokeWidth={3} />
              <line x1={250} y1={1012 + i * 26} x2={830} y2={1012 + i * 26} stroke="#a07a54" strokeWidth={1.5} opacity={0.6} />
            </g>
          ))}
          <rect x={250} y={1010} width={580} height={280} filter="url(#woodF)" opacity={0.18} />
          {/* bayangan atap di dinding */}
          <rect x={250} y={1010} width={580} height={60} fill="#120a06" opacity={0.55} filter="url(#b10)" />
          <rect x={250} y={1010} width={90} height={280} fill="#120a06" opacity={0.35} filter="url(#b20)" />
        </g>
        <path d="M250 1010 L830 1010 L830 1290 L250 1290Z" fill="none" stroke="#120a06" strokeWidth={5} />
        {/* lantai beranda + pagar */}
        <rect x={230} y={1280} width={620} height={22} fill="#4a2e1c" stroke="#120a06" strokeWidth={4} />
        {/* atap sirap ulin berlapis */}
        <path d="M200 1024 L540 800 L880 1024Z" fill="url(#lpRoof)" stroke="#120a06" strokeWidth={5} />
        <clipPath id="lpRoofC">
          <path d="M200 1024 L540 800 L880 1024Z" />
        </clipPath>
        <g clipPath="url(#lpRoofC)">
          {Array.from({ length: 9 }).map((_, r) => (
            <g key={r}>
              {Array.from({ length: 22 }).map((__, c) => (
                <rect key={c} x={200 + c * 32 + (r % 2) * 16} y={810 + r * 26} width={30} height={26} fill={rr(r * 22 + c) > 0.5 ? "#6a625a" : "#544c46"} stroke="#2a2420" strokeWidth={1.5} />
              ))}
              <line x1={200} y1={836 + r * 26} x2={880} y2={836 + r * 26} stroke="#1a1614" strokeWidth={3} />
            </g>
          ))}
          <path d="M540 800 L880 1024 L540 1024Z" fill="#000" opacity={0.25} />
          <path d="M540 800 L200 1024" stroke="#a8b8d8" strokeWidth={6} opacity={0.5} />
        </g>
        <path d="M520 812 L540 790 L560 812" stroke="#120a06" strokeWidth={8} fill="none" />
        {/* jendela menyala lampu dari dalam, tirai merah */}
        <rect x={330} y={1080} width={170} height={140} fill="url(#lpWin)" stroke="#120a06" strokeWidth={5} />
        <path d="M330 1080 L374 1080 C370 1130 372 1180 364 1220 L330 1220Z M500 1080 L456 1080 C460 1130 458 1180 466 1220 L500 1220Z" fill="#b83a2e" stroke="#4a1410" strokeWidth={3} />
        <path d="M344 1086 Q352 1150 346 1216 M486 1086 Q478 1150 484 1216" stroke="#7a2018" strokeWidth={4} fill="none" />
        <line x1={415} y1={1080} x2={415} y2={1220} stroke="#3a2414" strokeWidth={9} />
        <rect x={318} y={1218} width={194} height={16} fill="#4a2e1c" stroke="#120a06" strokeWidth={3} />
        {/* pintu & tangga */}
        <rect x={640} y={1090} width={120} height={190} fill="#2a1a10" stroke="#120a06" strokeWidth={5} />
        <rect x={652} y={1102} width={96} height={170} fill="#3e2818" />
        <circle cx={735} cy={1190} r={6} fill="#c8a050" />
        {[0, 1, 2, 3, 4].map((i) => (
          <rect key={i} x={650 - i * 16} y={1300 + i * 30} width={110} height={10} fill="#5a3a24" stroke="#120a06" strokeWidth={2.5} />
        ))}
        <path d="M650 1300 L586 1450 M760 1300 L696 1450" stroke="#3a2416" strokeWidth={9} />
        {/* jemuran kain */}
        <line x1={250} y1={1150} x2={160} y2={1180} stroke="#2a1a10" strokeWidth={3} />
        <path d="M190 1172 L230 1160 L236 1230 L196 1240Z" fill="#c8a040" stroke="#3a2a10" strokeWidth={2.5} />
      </g>
      {/* titian kayu & jukung (perahu Kalimantan) */}
      <path d="M560 1460 L620 1460 L600 1700 L520 1700Z" fill="#4a3020" stroke="#120a06" strokeWidth={4} />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <line key={i} x1={556 - i * 6} y1={1500 + i * 40} x2={616 - i * 4} y2={1500 + i * 40} stroke="#2a1a10" strokeWidth={4} />
      ))}
      <g transform="translate(760 1620) rotate(-4)">
        <path d="M-200 0 C-120 40 120 40 200 0 C190 30 140 60 0 64 C-140 60 -190 30 -200 0Z" fill="#5a3a24" stroke="#120a06" strokeWidth={4} />
        <path d="M-196 4 C-120 36 120 36 196 4" stroke="#a07a54" strokeWidth={4} fill="none" />
        <path d="M-180 70 C-100 90 100 90 180 70" stroke="#0a1224" strokeWidth={14} opacity={0.5} fill="none" />
        <line x1={-60} y1={10} x2={40} y2={-120} stroke="#3a2416" strokeWidth={8} />
      </g>
      <path d="M640 1620 Q600 1580 580 1560" stroke="#c8b890" strokeWidth={3} fill="none" />
      {/* latar depan: rumput, daun pisang gelap di tepi */}
      <path d="M0 1760 Q200 1700 420 1760 Q620 1820 800 1760 Q960 1710 1080 1750 L1080 1920 L0 1920Z" fill="#0c1610" />
      {Array.from({ length: 60 }).map((_, i) => {
        const x = rr(i + 900) * 1080;
        const h = 40 + rr(i + 950) * 90;
        return <path key={i} d={`M${x} 1920 Q${x + (rr(i) - 0.5) * 30} ${1840 - h * 0.5} ${x + (rr(i + 7) - 0.5) * 60} ${1800 - h}`} stroke={i % 3 ? "#16261a" : "#22382a"} strokeWidth={6} fill="none" strokeLinecap="round" />;
      })}
      <BananaLeaf x={-40} y={1640} r={-30} s={1.4} c1="#14261a" c2="#2a4632" />
      <BananaLeaf x={-60} y={1500} r={-8} s={1.2} c1="#102018" c2="#24402c" />
      <BananaLeaf x={1120} y={1700} r={196} s={1.2} c1="#14261a" c2="#2a4632" />
      <BananaLeaf x={1110} y={1760} r={185} s={1.1} c1="#102018" c2="#24402c" />
      {/* kunang-kunang */}
      {Array.from({ length: 12 }).map((_, i) => (
        <circle key={i} cx={100 + rr(i + 500) * 880 + Math.sin(t / 20 + i) * 14} cy={1300 + rr(i + 520) * 420 + Math.cos(t / 25 + i) * 10} r={3.5} fill="#e8f0a0" opacity={0.5 + 0.4 * Math.sin(t / 8 + i)} />
      ))}
    </g>
);
