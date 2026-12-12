import React from "react";

/**
 * Putri V2 - desain "animasi mahal":
 *  - cahaya 3 lapis (dasar / bayangan / bayangan terdalam) + rim light hangat dari kanan atas
 *  - garis berwarna & tebal-tipis (tebal di sisi bayangan)
 *  - rambut berkelompok + pita kilau ala anime + helai lepas
 *  - kain batik dengan lipatan, motif emas metalik
 *  - mata 3 pantulan, bibir mengilap, perhiasan berkilau
 * Koordinat "kepala": pusat x=540, mata y=746, dagu y=994.
 */

export const P = {
  skin: "#eaa983",
  sh1: "#cc7c66",
  sh2: "#a24f58",
  hi: "#ffdcbc",
  rim: "#ffe2a6",
  lineSkin: "#6e2e24",
  lineHair: "#1c0e1a",
  lineCloth: "#3a0c10",
  hair: "#1a1016",
  hairMid: "#2e1c26",
  hairLine: "#0b060a",
  red: "#8e2020",
  gold: "#e3a43a",
};

export type Expr2 = {
  open: number;
  dx: number;
  dy: number;
  browL: number;
  browR: number;
  mouth: "smile" | "neutral" | "open" | "smirk";
  smile?: number;
  hand?: boolean;
};

export const EXPR2: Record<string, Expr2> = {
  senyum: { open: 0.66, dx: 0, dy: 2, browL: 0, browR: 0, mouth: "smile", smile: 1 },
  netral: { open: 0.8, dx: 0, dy: 0, browL: -2, browR: -2, mouth: "neutral" },
  terkejut: { open: 1.0, dx: 0, dy: 0, browL: 16, browR: 16, mouth: "open" },
  berpikir: { open: 0.74, dx: 13, dy: -9, browL: -4, browR: 12, mouth: "smirk", hand: true },
};

export const FACE2 =
  "M372 690 C368 590 445 515 540 515 C635 515 712 590 708 690 C706 785 690 858 655 912 C622 962 582 990 540 994 C498 990 458 962 425 912 C390 858 374 785 372 690Z";

/* ------------------------------------------------------------------ */
export const V2Defs: React.FC = () => (
  <defs>
    <clipPath id="v2shadowSide">
      <path d="M-800 -800 L525 -800 L470 4000 L-800 4000Z M-800 1010 L2000 1010 L2000 1060 L-800 1060Z" />
    </clipPath>
    <linearGradient id="v2white" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#e8d4cc" />
      <stop offset="0.45" stopColor="#fbf3ec" />
      <stop offset="1" stopColor="#fff9f4" />
    </linearGradient>
    <radialGradient id="v2iris" cx="0.5" cy="0.62" r="0.62">
      <stop offset="0" stopColor="#d8964e" />
      <stop offset="0.45" stopColor="#8a4a1e" />
      <stop offset="1" stopColor="#3a1608" />
    </radialGradient>
    <linearGradient id="v2gold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#fff2b8" />
      <stop offset="0.3" stopColor="#f2c14e" />
      <stop offset="0.65" stopColor="#b8741c" />
      <stop offset="1" stopColor="#f6d27a" />
    </linearGradient>
    <linearGradient id="v2lipU" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#8a1c30" />
      <stop offset="1" stopColor="#b02c3c" />
    </linearGradient>
    <linearGradient id="v2lipL" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#b8303e" />
      <stop offset="0.5" stopColor="#d24a54" />
      <stop offset="1" stopColor="#a8283a" />
    </linearGradient>
    <radialGradient id="v2blush" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#ee6a5e" stopOpacity="0.5" />
      <stop offset="1" stopColor="#ee6a5e" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="v2sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#8a6068" stopOpacity="0" />
      <stop offset="0.25" stopColor="#8a6068" stopOpacity="0.9" />
      <stop offset="0.6" stopColor="#b08890" stopOpacity="1" />
      <stop offset="1" stopColor="#8a6068" stopOpacity="0" />
    </linearGradient>
    <linearGradient id="v2kemben" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#5a1010" />
      <stop offset="0.4" stopColor="#8e2020" />
      <stop offset="0.8" stopColor="#a82e24" />
      <stop offset="1" stopColor="#7a1818" />
    </linearGradient>
    <filter id="v2s3" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="3" /></filter>
    <filter id="v2s8" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="8" /></filter>
    <filter id="v2s18" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="18" /></filter>
  </defs>
);

/** Garis tebal-tipis: tipis di sisi terang, tebal di sisi bayangan (kiri & bawah). */
const VLine: React.FC<{ d: string; c: string; w?: number; W?: number }> = ({ d, c, w = 2.8, W = 6.5 }) => (
  <g>
    <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" />
    <path d={d} fill="none" stroke={c} strokeWidth={W} strokeLinejoin="round" strokeLinecap="round" clipPath="url(#v2shadowSide)" />
  </g>
);

/* ------------------------------------------------------------------ */
/* Mata                                                                 */
/* ------------------------------------------------------------------ */
export const Eye2: React.FC<{ x: number; y: number; flip?: boolean; o: number; dx: number; dy: number; id: string }> = ({ x, y, flip, o: open, dx, dy, id }) => {
  const o = Math.max(0.05, open);
  const shape = `M-48 6 C-34 ${-34 * o} 20 ${-38 * o} 48 -2 C30 20 -24 24 -48 6Z`;
  const cx = (flip ? -dx : dx) - 2;
  const cy = dy + 3;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -1 : 1},1)`}>
      <path d={shape} fill="url(#v2white)" />
      <clipPath id={id}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#${id})`}>
        <circle cx={cx} cy={cy} r={27} fill="url(#v2iris)" />
        {Array.from({ length: 18 }).map((_, i) => {
          const a = (i / 18) * Math.PI * 2;
          return <line key={i} x1={cx + Math.cos(a) * 13} y1={cy + Math.sin(a) * 13} x2={cx + Math.cos(a) * 25} y2={cy + Math.sin(a) * 25} stroke="#2a1206" strokeWidth={1.4} opacity={0.35} />;
        })}
        <circle cx={cx} cy={cy} r={27} fill="none" stroke="#22100a" strokeWidth={3} />
        <circle cx={cx} cy={cy} r={12} fill="#120604" />
        <ellipse cx={cx} cy={cy + 14} rx={15} ry={7} fill="#f0b070" opacity={0.45} />
        <path d={`M-62 ${-38 * o - 4} C-20 ${-28 * o + 8} 20 ${-32 * o + 8} 62 ${-12 * o + 2}`} stroke="#6a2a30" strokeWidth={20} fill="none" opacity={0.42} />
        <circle cx={cx + 8} cy={cy - 9} r={7.5} fill="#fff" />
        <circle cx={cx - 10} cy={cy + 11} r={3.2} fill="#fff" opacity={0.85} />
        <circle cx={cx + 15} cy={cy + 3} r={2} fill="#fff" opacity={0.7} />
      </g>
      {/* bulu mata atas: tebal di luar, runcing di dalam */}
      <path
        d={`M-50 8 C-34 ${-34 * o} 20 ${-38 * o} 48 -2 L70 -17 L52 6 C40 ${-26 * o + 5} 18 ${-32 * o + 7} -10 ${-31 * o + 6} C-26 ${-28 * o + 6} -40 ${-14 * o + 6} -50 8Z`}
        fill="#1e0c0c"
      />
      <path d={`M34 ${-26 * o} l9 -11 M22 ${-32 * o} l5 -11 M46 ${-12 * o} l12 -8`} stroke="#1e0c0c" strokeWidth={2.6} strokeLinecap="round" />
      <path d={`M-34 ${-24 - 16 * o} Q2 ${-42 - 16 * o} 40 ${-20 - 8 * o}`} fill="none" stroke={P.lineSkin} strokeWidth={2.6} strokeLinecap="round" opacity={0.75} />
      <path d="M-40 14 C-14 24 20 20 44 4" fill="none" stroke="#7a3a2a" strokeWidth={2.2} strokeLinecap="round" />
      <path d="M30 14 C38 10 44 6 48 0" fill="none" stroke="#3a1410" strokeWidth={3} strokeLinecap="round" />
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Mulut                                                                */
/* ------------------------------------------------------------------ */
const Mouth2: React.FC<{ m: Expr2["mouth"]; s: number }> = ({ m, s }) => {
  if (m === "open")
    return (
      <g>
        <ellipse cx={540} cy={900} rx={30} ry={35} fill="url(#v2lipL)" stroke={P.lineSkin} strokeWidth={2.6} />
        <ellipse cx={540} cy={903} rx={18} ry={24} fill="#4a0e14" />
        <path d="M526 884 Q540 880 554 884 L552 891 Q540 888 528 891Z" fill="#fff4ec" />
        <ellipse cx={540} cy={917} rx={11} ry={6} fill="#c85a5a" />
        <ellipse cx={556} cy={926} rx={7} ry={3} fill="#ffd0c8" opacity={0.8} />
      </g>
    );
  const narrow = m === "neutral" ? 8 : m === "smirk" ? 14 : 0;
  const cL = 490 + narrow;
  const cR = 590 - (m === "smirk" ? 6 : narrow);
  const up = s * 5;
  const upR = m === "smirk" ? 9 : up;
  const cy = 886;
  const upper = `M${cL} ${cy - up} C506 873 526 870 540 877 C554 870 574 873 ${cR} ${cy - upR} C566 ${cy + 5} 514 ${cy + 5} ${cL} ${cy - up}Z`;
  const lower = `M${cL} ${cy - up} C514 ${cy + 6} 566 ${cy + 6} ${cR} ${cy - upR} C580 914 558 922 540 922 C522 922 500 914 ${cL} ${cy - up}Z`;
  return (
    <g>
      <path d={lower} fill="url(#v2lipL)" stroke={P.lineSkin} strokeWidth={2.2} />
      <path d={upper} fill="url(#v2lipU)" stroke={P.lineSkin} strokeWidth={2.2} />
      <path d={`M${cL} ${cy - up} C514 ${cy + 6} 566 ${cy + 6} ${cR} ${cy - upR}`} stroke="#4a0c18" strokeWidth={3.2} fill="none" strokeLinecap="round" />
      <ellipse cx={552} cy={905} rx={15} ry={5} fill="#ffc4bc" opacity={0.85} />
      <circle cx={528} cy={909} r={2.6} fill="#fff" opacity={0.85} />
      <ellipse cx={550} cy={877} rx={7} ry={2} fill="#ffb0a8" opacity={0.55} />
      {(m === "smile" || m === "smirk") && (
        <path
          d={`M${cL - 5} ${cy - up - 4} Q${cL - 2} ${cy - up + 3} ${cL + 4} ${cy - up + 2} M${cR + 5} ${cy - upR - 4} Q${cR + 2} ${cy - upR + 3} ${cR - 4} ${cy - upR + 2}`}
          stroke={P.lineSkin}
          strokeWidth={2.4}
          fill="none"
          strokeLinecap="round"
        />
      )}
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Anting bunga emas metalik                                            */
/* ------------------------------------------------------------------ */
export const Earring2: React.FC<{ x: number; y: number; a: number; shade?: boolean }> = ({ x, y, a, shade }) => (
  <g transform={`translate(${x},${y}) rotate(${a})`}>
    <line x1={0} y1={0} x2={0} y2={12} stroke="#c8902a" strokeWidth={3} />
    <g transform="translate(0,29)">
      {[0, 60, 120, 180, 240, 300].map((r) => (
        <circle key={r} cx={Math.cos((r * Math.PI) / 180) * 13} cy={Math.sin((r * Math.PI) / 180) * 13} r={10} fill="url(#v2gold)" stroke="#6a3a0c" strokeWidth={2} />
      ))}
      <circle r={8} fill="#ffe08a" stroke="#6a3a0c" strokeWidth={2} />
      <circle r={3} fill="#b8701a" />
      <circle cx={8} cy={-14} r={3.2} fill="#fffbe0" />
      <circle cx={-12} cy={6} r={1.8} fill="#fffbe0" opacity={0.8} />
      {shade && <circle r={26} fill="#3a1010" opacity={0.25} />}
    </g>
  </g>
);

/* ------------------------------------------------------------------ */
/* Rambut                                                               */
/* ------------------------------------------------------------------ */
const frontHairD = (() => {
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

/** Pita kilau zig-zag mengikuti lengkung kepala. */
const sheenD = (() => {
  const n = 18;
  const top: string[] = [];
  const bot: string[] = [];
  for (let i = 0; i <= n; i++) {
    const x = 398 + (i * 284) / n;
    const t = (x - 540) / 150;
    const yT = 478 + 62 * t * t;
    top.push(`${x.toFixed(1)} ${yT.toFixed(1)}`);
    const len = [34, 16, 26, 12, 38, 18, 22, 14, 30][i % 9];
    bot.unshift(`${(x + (i % 2 ? 3 : -2)).toFixed(1)} ${(yT + len).toFixed(1)}`);
  }
  return `M${top.join(" L")} L${bot.join(" L")}Z`;
})();

export const HairBack2: React.FC<{ bottom: number; sway?: number; id: string }> = ({ bottom, sway = 0, id }) => {
  const d = `M330 700 C300 520 410 410 540 410 C670 410 780 520 750 700 C772 950 ${792 + sway * 0.6} ${bottom * 0.55 + 400} ${780 + sway} ${bottom} L${300 + sway} ${bottom} C${288 + sway * 0.6} ${bottom * 0.55 + 400} 308 950 330 700Z`;
  return (
    <g>
      <path d={d} fill={P.hair} />
      <clipPath id={`hb${id}`}>
        <path d={d} />
      </clipPath>
      <g clipPath={`url(#hb${id})`}>
        {/* kelompok helai: nada tengah & celah gelap */}
        {[330, 372, 418, 662, 708, 750].map((x, i) => (
          <path key={i} d={`M${x} 720 C${x + (i < 3 ? -16 : 16)} 1000 ${x + (i < 3 ? -20 : 20) + sway * 0.5} ${bottom * 0.6} ${x + (i < 3 ? -24 : 24) + sway} ${bottom}`} stroke={i % 2 ? P.hairMid : P.hairLine} strokeWidth={i % 2 ? 22 : 4} fill="none" opacity={0.9} />
        ))}
        <path d={d} transform="translate(-10,4)" fill="none" stroke={P.rim} strokeWidth={10} opacity={0.3} filter="url(#v2s3)" />
      </g>
      <VLine d={d} c={P.lineHair} w={3} W={6} />
      {/* sanggul + tusuk konde emas */}
      <ellipse cx={540} cy={416} rx={118} ry={44} fill={P.hair} />
      <path d="M440 418 Q490 390 540 408 Q590 390 640 418 M466 436 Q540 414 614 436" stroke={P.hairMid} strokeWidth={6} fill="none" />
      <path d="M470 398 Q540 376 610 398" stroke="url(#v2sheen)" strokeWidth={9} fill="none" strokeLinecap="round" />
      <ellipse cx={540} cy={416} rx={118} ry={44} fill="none" stroke={P.lineHair} strokeWidth={3} />
      <line x1={606} y1={410} x2={676} y2={370} stroke="url(#v2gold)" strokeWidth={7} strokeLinecap="round" />
      <g transform="translate(680,366)">
        {[0, 72, 144, 216, 288].map((r) => (
          <ellipse key={r} transform={`rotate(${r}) translate(0,-12)`} rx={7} ry={12} fill="url(#v2gold)" stroke="#6a3a0c" strokeWidth={1.8} />
        ))}
        <circle r={6} fill="#c22838" stroke="#6a3a0c" strokeWidth={1.5} />
        <circle cx={6} cy={-16} r={2.4} fill="#fffbe0" />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Kepala depan                                                         */
/* ------------------------------------------------------------------ */
export const HeadFront2: React.FC<{ e: Expr2; id: string; earA?: number }> = ({ e, id, earA = 0 }) => {
  const s = e.smile ?? 0;
  return (
    <g>
      {/* telinga */}
      {[
        { x: 376, f: 1 },
        { x: 704, f: -1 },
      ].map(({ x, f }) => (
        <g key={x}>
          <ellipse cx={x} cy={770} rx={20} ry={34} fill={P.skin} />
          <ellipse cx={x + f * 3} cy={772} rx={10} ry={22} fill={P.sh1} opacity={0.8} />
          <ellipse cx={x} cy={800} rx={10} ry={7} fill="#ee7a6a" opacity={0.45} />
          {f === 1 && <ellipse cx={x} cy={770} rx={20} ry={34} fill={P.sh2} opacity={0.3} />}
          <ellipse cx={x} cy={770} rx={20} ry={34} fill="none" stroke={P.lineSkin} strokeWidth={f === 1 ? 5 : 2.8} />
        </g>
      ))}

      {/* wajah: dasar + bayangan + bayangan terdalam + rim light */}
      <path d={FACE2} fill={P.skin} />
      <clipPath id={`f2${id}`}>
        <path d={FACE2} />
      </clipPath>
      <g clipPath={`url(#f2${id})`}>
        <ellipse cx={600} cy={700} rx={150} ry={190} fill={P.hi} opacity={0.55} filter="url(#v2s18)" />
        <path d="M352 600 L478 600 C446 680 436 770 456 848 C474 908 502 956 548 1010 L352 1010Z" fill={P.sh1} opacity={0.72} filter="url(#v2s3)" />
        <path d="M352 640 L728 640 L728 682 Q640 706 540 700 Q440 706 352 686Z" fill={P.sh2} opacity={0.5} filter="url(#v2s3)" />
        <ellipse cx={468} cy={716} rx={50} ry={18} fill={P.sh1} opacity={0.4} filter="url(#v2s8)" />
        <ellipse cx={612} cy={716} rx={50} ry={18} fill={P.sh1} opacity={0.3} filter="url(#v2s8)" />
        <path d="M536 760 C524 800 518 830 526 848 C534 853 542 849 541 841 C536 820 538 790 543 762Z" fill={P.sh1} opacity={0.9} />
        <path d="M480 930 Q540 970 600 930 Q570 1000 540 1000 Q510 1000 480 930Z" fill={P.sh1} opacity={0.35} filter="url(#v2s8)" />
        <ellipse cx={612} cy={796} rx={42} ry={17} fill={P.hi} opacity={0.6} filter="url(#v2s8)" />
        <ellipse cx={556} cy={958} rx={18} ry={9} fill={P.hi} opacity={0.6} filter="url(#v2s8)" />
        <path d={FACE2} transform="translate(-7,1)" fill="none" stroke={P.rim} strokeWidth={7} opacity={0.75} />
      </g>
      <VLine d={FACE2} c={P.lineSkin} w={2.8} W={6} />

      {/* blush pipi, hidung */}
      <ellipse cx={455} cy={822} rx={46} ry={22} fill="url(#v2blush)" />
      <ellipse cx={625} cy={822} rx={46} ry={22} fill="url(#v2blush)" />
      <ellipse cx={542} cy={836} rx={16} ry={9} fill="url(#v2blush)" />

      {/* alis */}
      <g transform={`translate(0 ${-e.browL})`}>
        <path d="M418 694 Q455 662 510 680 Q462 678 420 700Z" fill="#2a1414" />
        <path d="M430 686 Q462 668 500 677" stroke="#4a2a24" strokeWidth={2} fill="none" />
      </g>
      <g transform={`translate(0 ${-e.browR})`}>
        <path d="M662 694 Q625 662 570 680 Q618 678 660 700Z" fill="#2a1414" />
      </g>

      <Eye2 x={468} y={746} flip o={e.open} dx={e.dx} dy={e.dy} id={`eL${id}`} />
      <Eye2 x={612} y={746} o={e.open} dx={e.dx} dy={e.dy} id={`eR${id}`} />

      {/* hidung */}
      <path d="M520 847 Q530 854 538 849 M542 849 Q550 854 560 847" stroke={P.lineSkin} strokeWidth={2.8} fill="none" strokeLinecap="round" />
      <ellipse cx={548} cy={830} rx={9} ry={5} fill="#fff0e0" opacity={0.95} />
      <path d="M550 770 Q556 800 552 818" stroke={P.hi} strokeWidth={3} fill="none" opacity={0.8} strokeLinecap="round" />

      <Mouth2 m={e.mouth} s={s} />

      {/* rambut depan */}
      <path d={frontHairD} fill={P.hair} />
      <clipPath id={`fh${id}`}>
        <path d={frontHairD} />
      </clipPath>
      <g clipPath={`url(#fh${id})`}>
        {/* kelompok helai */}
        {Array.from({ length: 11 }).map((_, i) => {
          const x1 = 698 - i * 30.8;
          const sx = 540 + (x1 - 540) * 0.35;
          return (
            <g key={i}>
              <path d={`M${sx} 440 Q${x1 + (x1 - 540) * 0.12} 560 ${x1 - 15} 676`} stroke={P.hairMid} strokeWidth={13} fill="none" opacity={i % 2 ? 0.9 : 0.5} />
              <path d={`M${sx + 4} 470 Q${x1 + (x1 - 540) * 0.1} 580 ${x1} 652`} stroke={P.hairLine} strokeWidth={3} fill="none" opacity={0.85} />
            </g>
          );
        })}
        <path d={sheenD} fill="url(#v2sheen)" opacity={0.7} filter="url(#v2s3)" />
        <path d="M470 494 Q540 468 610 494" stroke="#d8b0b0" strokeWidth={4} fill="none" opacity={0.7} strokeLinecap="round" />
        {/* bayangan sisi kiri rambut + rim kanan */}
        <path d="M330 400 L470 400 C430 520 420 600 430 700 L330 800Z" fill="#000" opacity={0.25} filter="url(#v2s8)" />
        <path d={frontHairD} transform="translate(-8,3)" fill="none" stroke={P.rim} strokeWidth={9} opacity={0.4} filter="url(#v2s3)" />
      </g>
      <VLine d={frontHairD} c={P.lineHair} w={2.8} W={6} />
      {/* helai lepas */}
      <path d="M520 424 C500 400 470 396 452 410 M566 424 C584 404 610 402 626 414 M362 690 Q348 740 366 790 M718 690 Q732 740 714 790" stroke={P.lineHair} strokeWidth={2.2} fill="none" strokeLinecap="round" />

      <Earring2 x={374} y={802} a={earA} shade />
      <Earring2 x={706} y={802} a={-earA * 0.8} />
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Motif batik emas                                                     */
/* ------------------------------------------------------------------ */
export const BatikFlower2: React.FC<{ x: number; y: number; s: number; r: number }> = ({ x, y, s, r }) => (
  <g transform={`translate(${x},${y}) scale(${s}) rotate(${r})`}>
    <path d="M-70 60 C-46 0 -14 80 10 24 C26 -16 52 14 70 -46" stroke="#d8962e" strokeWidth={5} fill="none" />
    <path d="M-40 40 q-14 -16 -2 -28 q10 14 2 28Z M30 -8 q16 -10 24 4 q-14 8 -24 -4Z M0 50 q-4 18 12 22 q2 -14 -12 -22Z" fill="#e0a238" />
    {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => (
      <ellipse key={a} transform={`rotate(${a}) translate(0,-15)`} rx={7} ry={13} fill="url(#v2gold)" stroke="#8a4a10" strokeWidth={1.4} />
    ))}
    <circle r={7} fill={P.red} stroke="#f0b040" strokeWidth={2} />
    <circle cx={6} cy={-22} r={2.2} fill="#fff6d0" opacity={0.9} />
  </g>
);

/* ------------------------------------------------------------------ */
/* Bust: leher, bahu, lengan atas, kemben (full=true) atau terpotong    */
/* ------------------------------------------------------------------ */
const SHOULDERS =
  "M190 1980 C170 1700 170 1320 260 1200 C300 1165 340 1148 380 1138 C430 1122 455 1100 462 1075 Q540 1112 618 1075 C625 1100 650 1122 700 1138 C740 1148 780 1165 820 1200 C910 1320 910 1700 890 1980Z";
const KEMBEN = "M268 1330 C410 1298 670 1298 812 1330 L830 1980 L250 1980Z";
const NECK = "M472 930 C470 990 466 1040 456 1112 L624 1112 C614 1040 610 990 608 930Z";

export const Bust2: React.FC<{ e: Expr2; id: string; full?: boolean; sway?: number; earA?: number; breathe?: number }> = ({ e, id, full, sway = 0, earA = 0 }) => {
  const body = (
    <g>
      <HairBack2 bottom={full ? 1900 : 1300} sway={sway} id={id} />
      {/* bahu & lengan */}
      <path d={SHOULDERS} fill={P.skin} />
      <clipPath id={`sh${id}`}>
        <path d={SHOULDERS} />
      </clipPath>
      <g clipPath={`url(#sh${id})`}>
        <ellipse cx={640} cy={1200} rx={220} ry={90} fill={P.hi} opacity={0.6} filter="url(#v2s18)" />
        <path d="M150 1180 C230 1180 300 1200 330 1260 C300 1400 290 1700 300 2000 L150 2000Z" fill={P.sh1} opacity={0.7} filter="url(#v2s3)" />
        <path d="M268 1320 L300 1320 L290 2000 L250 2000Z" fill={P.sh2} opacity={0.55} filter="url(#v2s8)" />
        <path d="M812 1320 L790 1320 L800 2000 L830 2000Z" fill={P.sh1} opacity={0.5} filter="url(#v2s8)" />
        <path d="M380 1140 Q540 1220 700 1140 L700 1200 Q540 1260 380 1200Z" fill={P.sh1} opacity={0.25} filter="url(#v2s8)" />
        <path d={SHOULDERS} transform="translate(-8,2)" fill="none" stroke={P.rim} strokeWidth={8} opacity={0.7} />
      </g>
      <VLine d="M190 1980 C170 1700 170 1320 260 1200 C300 1165 340 1148 380 1138 C430 1122 455 1100 462 1075" c={P.lineSkin} w={2.8} W={6} />
      <VLine d="M618 1075 C625 1100 650 1122 700 1138 C740 1148 780 1165 820 1200 C910 1320 910 1700 890 1980" c={P.lineSkin} w={2.8} W={6} />
      {/* leher + bayangan dagu */}
      <g>
      <path d={NECK} fill={P.skin} />
      <clipPath id={`nk${id}`}>
        <path d={NECK} />
      </clipPath>
      <g clipPath={`url(#nk${id})`}>
        <path d="M440 900 L640 900 L640 1000 Q540 1068 440 1006Z" fill={P.sh1} opacity={0.85} filter="url(#v2s3)" />
        <path d="M440 900 L640 900 L640 960 Q540 1010 440 960Z" fill={P.sh2} opacity={0.5} filter="url(#v2s3)" />
        <path d="M440 900 L500 900 L490 1080 Q470 1100 440 1100Z" fill={P.sh1} opacity={0.45} filter="url(#v2s8)" />
        <path d="M608 930 C610 990 614 1040 620 1100" transform="translate(-6,0)" stroke={P.rim} strokeWidth={6} fill="none" opacity={0.7} />
      </g>
      </g>
      <path d="M472 930 C470 990 466 1040 460 1088" fill="none" stroke={P.lineSkin} strokeWidth={5} strokeLinecap="round" />
      <path d="M608 930 C610 990 614 1040 620 1088" fill="none" stroke={P.lineSkin} strokeWidth={2.8} strokeLinecap="round" />
      <path d="M494 1000 L514 1084 M586 1000 L566 1084" stroke={P.sh1} strokeWidth={3.5} fill="none" opacity={0.8} />
      {/* tulang selangka + sorot */}
      <path d="M505 1110 Q445 1118 385 1142 M575 1110 Q635 1118 695 1142" stroke={P.lineSkin} strokeWidth={2.4} fill="none" strokeLinecap="round" opacity={0.7} />
      <path d="M500 1104 Q455 1112 415 1130 M580 1104 Q625 1112 665 1130" stroke={P.hi} strokeWidth={7} fill="none" strokeLinecap="round" opacity={0.45} filter="url(#v2s3)" />
      {full && (
        <g>
          {/* kemben */}
          <path d={KEMBEN} fill="url(#v2kemben)" />
          <clipPath id={`kb${id}`}>
            <path d={KEMBEN} />
          </clipPath>
          <g clipPath={`url(#kb${id})`}>
            {Array.from({ length: 5 }).map((_, r) =>
              Array.from({ length: 5 }).map((__, c) => {
                const cx = 230 + c * 160 + (r % 2) * 80;
                const cy = 1390 + r * 140;
                // motif ikut melengkung di dada: sedikit menyempit ke tepi
                const bend = Math.sin(((cx - 540) / 600) * Math.PI) * 18;
                return <BatikFlower2 key={`${r}-${c}`} x={cx - bend} y={cy + Math.abs(cx - 540) * 0.06} s={1.45 * (1 - Math.abs(cx - 540) / 2200)} r={((r * 37 + c * 23) % 40) - 20} />;
              })
            )}
            {/* lipatan kain: bayangan & sorot */}
            {[330, 470, 610, 740].map((x, i) => (
              <g key={i}>
                <path d={`M${x} 1345 Q${x + (i % 2 ? 26 : -26)} 1620 ${x + (i % 2 ? -10 : 18)} 1980`} stroke="#2a0404" strokeWidth={22} fill="none" opacity={0.35} filter="url(#v2s8)" />
                <path d={`M${x + 22} 1345 Q${x + 22 + (i % 2 ? 26 : -26)} 1620 ${x + 22 + (i % 2 ? -10 : 18)} 1980`} stroke="#ff9a7a" strokeWidth={8} fill="none" opacity={0.18} filter="url(#v2s8)" />
              </g>
            ))}
            <path d="M240 1300 L400 1300 L380 2000 L240 2000Z" fill="#200208" opacity={0.35} filter="url(#v2s8)" />
            <path d="M268 1300 Q540 1360 812 1300 L812 1360 Q540 1410 268 1360Z" fill="#200208" opacity={0.35} filter="url(#v2s8)" />
            <path d={KEMBEN} transform="translate(-8,0)" fill="none" stroke="#ffb07a" strokeWidth={6} opacity={0.45} />
          </g>
          <VLine d={KEMBEN} c={P.lineCloth} w={3} W={6} />
          <path d="M268 1330 C410 1298 670 1298 812 1330" stroke="url(#v2gold)" strokeWidth={9} fill="none" />
          <path d="M268 1336 C410 1304 670 1304 812 1336" stroke="#5a2a08" strokeWidth={2} fill="none" />
        </g>
      )}
    </g>
  );
  return (
    <g>
      {full ? (
        body
      ) : (
        <g>
          <mask id={`m2${id}`}>
            <rect x={0} y={300} width={1080} height={1000} fill="url(#fadeDown)" />
          </mask>
          <g mask={`url(#m2${id})`}>{body}</g>
        </g>
      )}
      <HeadFront2 e={e} id={id} earA={earA} />
      {e.hand && (
        <g transform="translate(556 950) scale(1.35) translate(-556 -950)">
          <path d="M600 1230 C602 1180 610 1120 626 1060 L690 1080 C676 1130 670 1190 672 1230Z" fill={P.skin} stroke={P.lineSkin} strokeWidth={3.5} />
          <path d="M604 1230 C606 1180 612 1130 626 1072 L644 1078 C632 1130 628 1180 628 1230Z" fill={P.sh1} opacity={0.6} />
          <path d="M600 1060 C590 1030 600 1000 630 995 C665 990 700 1010 704 1045 C708 1080 690 1100 660 1104 C630 1108 606 1092 600 1060Z" fill={P.skin} stroke={P.lineSkin} strokeWidth={3.5} />
          <path d="M612 1002 C600 985 580 975 562 968 C548 963 545 950 556 946 C576 940 610 955 632 990" fill={P.skin} stroke={P.lineSkin} strokeWidth={3} />
          <ellipse cx={556} cy={952} rx={7} ry={5} fill="#f8c8b8" stroke={P.lineSkin} strokeWidth={1.2} />
          <path d="M622 1040 Q650 1036 680 1046 M618 1066 Q648 1064 676 1074" stroke={P.sh1} strokeWidth={3} fill="none" strokeLinecap="round" />
          <ellipse cx={670} cy={1020} rx={20} ry={12} fill={P.hi} opacity={0.6} />
        </g>
      )}
    </g>
  );
};
