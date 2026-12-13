import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill } from "remotion";
import { Expr2, P } from "./PutriV2";
import { BabyHead, BabyMood, Swaddle } from "./KuyangDesign";

/**
 * Ibu versi HD untuk "Kuyang": kepala bisa menoleh (depan / 3/4 / samping), daster bergradasi
 * dengan lipatan, lengan dua ruas + tangan berpose, tampak samping berlari, dan kuyang tampak samping.
 * Koordinat kepala sama dengan PutriV2: pusat x=540, mata y=746, dagu y=994.
 */

export const IB = {
  skin: "#eeb08a",
  skinLt: "#ffd2b0",
  sh1: "#d4876c",
  sh2: "#a85a58",
  hi: "#fff0e0",
  line: "#6a2c22",
  hair: "#1a1016",
  hairMid: "#3a2830",
  hairHi: "#7a6a80",
  dress: "#2f8a84",
  dressLt: "#52b4a8",
  dressSh: "#17504e",
  dressLine: "#0c2e2c",
  tie: "#c8343a",
};
const ln = (w: number, c = IB.line) => ({ stroke: c, strokeWidth: w, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });

/** Definisi gradasi & filter ibu (pasang sekali per SVG). */
export const IbuDefs: React.FC = () => (
  <defs>
    <filter id="ib_b3" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="3" /></filter>
    <filter id="ib_b6" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="6" /></filter>
    <filter id="ib_b12" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="12" /></filter>
    <filter id="ib_b24" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="24" /></filter>
    <radialGradient id="ib_face" cx="0.62" cy="0.55" r="0.8">
      <stop offset="0" stopColor="#f8c4a0" />
      <stop offset="0.6" stopColor={IB.skin} />
      <stop offset="1" stopColor={IB.sh1} />
    </radialGradient>
    <linearGradient id="ib_neck" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor={IB.sh1} />
      <stop offset="0.5" stopColor={IB.skin} />
      <stop offset="1" stopColor="#f6c09c" />
    </linearGradient>
    <linearGradient id="ib_hair" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#3a2830" />
      <stop offset="0.5" stopColor={IB.hair} />
      <stop offset="1" stopColor="#0a0608" />
    </linearGradient>
    <linearGradient id="ib_dress" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor={IB.dressSh} />
      <stop offset="0.35" stopColor={IB.dress} />
      <stop offset="0.75" stopColor={IB.dressLt} />
      <stop offset="1" stopColor={IB.dress} />
    </linearGradient>
    <linearGradient id="ib_dressV" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor={IB.dressLt} />
      <stop offset="1" stopColor={IB.dressSh} />
    </linearGradient>
    <radialGradient id="ib_iris" cx="0.5" cy="0.65" r="0.6">
      <stop offset="0" stopColor="#c08040" />
      <stop offset="0.5" stopColor="#6a3618" />
      <stop offset="1" stopColor="#1e0c06" />
    </radialGradient>
    <linearGradient id="ib_white" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#e2cfc6" />
      <stop offset="0.5" stopColor="#fbf3ec" />
      <stop offset="1" stopColor="#fff8f2" />
    </linearGradient>
    <radialGradient id="ib_blush" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#f07a6a" stopOpacity="0.55" />
      <stop offset="1" stopColor="#f07a6a" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="ib_lip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#b8505a" />
      <stop offset="1" stopColor="#d87a74" />
    </linearGradient>
    <pattern id="ib_flower" width={120} height={120} patternUnits="userSpaceOnUse" patternTransform="rotate(-12)">
      {[
        [30, 34, 0],
        [92, 90, 36],
      ].map(([x, y, r]) => (
        <g key={x} transform={`translate(${x} ${y}) rotate(${r})`}>
          {[0, 72, 144, 216, 288].map((a) => (
            <ellipse key={a} transform={`rotate(${a}) translate(0 -10)`} rx={7} ry={10} fill="#f6f2e2" stroke="#c8c0a4" strokeWidth={1} />
          ))}
          <circle r={5.5} fill="#f2b632" stroke="#b07a10" strokeWidth={1} />
          <path d="M12 10 q14 6 24 -4" stroke="#6ab88a" strokeWidth={4} fill="none" strokeLinecap="round" />
          <ellipse cx={24} cy={14} rx={7} ry={3.5} fill="#7cc49a" transform="rotate(-20 24 14)" />
        </g>
      ))}
      <circle cx={70} cy={20} r={3} fill="#f6f2e2" opacity={0.8} />
      <circle cx={10} cy={96} r={3} fill="#f6f2e2" opacity={0.8} />
    </pattern>
    <pattern id="ib_lace" width={22} height={14} patternUnits="userSpaceOnUse">
      <rect width={22} height={14} fill="#f4efe2" />
      <circle cx={11} cy={6} r={4} fill="none" stroke="#c8bfa8" strokeWidth={1.6} />
    </pattern>
  </defs>
);

/* ================================================================== */
/* KEPALA (bisa menoleh: turn -1..1, 0 = depan, ±0.5 = 3/4)              */
/* ================================================================== */
const faceD = (t: number) => {
  // digambar untuk menoleh ke kanan (sisi kanan menjauh), lalu dicerminkan bila t < 0
  const a = Math.abs(t);
  const X = (x: number) => (t >= 0 ? x : 1080 - x);
  const P = (x: number, y: number) => `${X(x)} ${y}`;
  const L = 372 - 8 * a;
  const top = 540 + 34 * a;
  const ft = 708 - 66 * a; // pelipis jauh
  const cb = 708 - 44 * a; // tulang pipi jauh
  const jx = 658 - 70 * a; // rahang jauh
  const chin = 540 + 92 * a;
  const jn = 422 - 6 * a; // rahang dekat
  return [
    `M${P(L, 690)} C${P(L - 4, 590)} ${P(top - 95, 515)} ${P(top, 515)} C${P(top + 92 - 20 * a, 515)} ${P(ft + 4, 590)} ${P(ft, 660)}`,
    `C${P(ft - 2, 690)} ${P(ft - 10 * a, 712)} ${P(ft - 8 * a, 730)} C${P(ft + 14 * a, 754)} ${P(cb + 2, 774)} ${P(cb, 800)}`,
    `C${P(cb - 4, 846)} ${P(jx + 22, 884)} ${P(jx, 912)} C${P(jx - (jx - chin) * 0.45, 962)} ${P(chin + 38, 994)} ${P(chin, 994)}`,
    `C${P(chin - 46 - 20 * a, 994)} ${P(jn + (chin - jn) * 0.42, 966 - 6 * a)} ${P(jn, 912 - 14 * a)} C${P(L + 16 - 4 * a, 858)} ${P(L + 2, 785)} ${P(L, 690)}Z`,
  ].join(" ");
};

export type IbuExpr = Expr2 & { talk?: number; tear?: boolean };

/** Mata ibu: kelopak tebal, sayap bulu mata, iris bergradasi, 2 pantulan. w = lebar relatif (3/4). */
const IbuEye: React.FC<{ x: number; y: number; flip?: boolean; o: number; dx: number; dy: number; w?: number; id: string }> = ({ x, y, flip, o: open, dx, dy, w = 1, id }) => {
  const o = Math.max(0.06, open);
  const shape = `M-44 6 C-30 ${-30 * o} 22 ${-34 * o} 44 -2 C28 18 -22 22 -44 6Z`;
  const cx = (flip ? -dx : dx) - 2;
  const cy = dy + 4;
  return (
    <g transform={`translate(${x} ${y}) scale(${(flip ? -1 : 1) * w} 1)`}>
      <path d={shape} fill="url(#ib_white)" />
      <clipPath id={id}>
        <path d={shape} />
      </clipPath>
      <g clipPath={`url(#${id})`}>
        <circle cx={cx} cy={cy} r={24} fill="url(#ib_iris)" />
        <circle cx={cx} cy={cy} r={24} fill="none" stroke="#1a0a04" strokeWidth={2.6} />
        <circle cx={cx} cy={cy} r={10.5} fill="#0e0604" />
        <ellipse cx={cx} cy={cy + 13} rx={13} ry={6} fill="#e8a868" opacity={0.45} />
        <path d={`M-56 ${-34 * o - 4} C-20 ${-24 * o + 8} 20 ${-28 * o + 8} 56 ${-10 * o + 2}`} stroke="#6a3030" strokeWidth={18} fill="none" opacity={0.35} />
        <circle cx={cx + 8} cy={cy - 8} r={6.5} fill="#fff" />
        <circle cx={cx - 9} cy={cy + 9} r={2.8} fill="#fff" opacity={0.85} />
      </g>
      {/* kelopak atas tebal + sayap */}
      <path d={`M-46 8 C-30 ${-30 * o} 22 ${-34 * o} 44 -2 L60 -12 L48 4 C36 ${-22 * o + 5} 16 ${-28 * o + 7} -8 ${-27 * o + 6} C-24 ${-24 * o + 6} -36 ${-12 * o + 6} -46 8Z`} fill="#1e0c0c" />
      {/* lipatan kelopak */}
      <path d={`M-34 ${-22 - 12 * o} Q2 ${-38 - 12 * o} 38 ${-18 - 6 * o}`} fill="none" stroke={IB.line} strokeWidth={2.4} strokeLinecap="round" opacity={0.7} />
      {/* bulu mata bawah halus */}
      <path d="M-36 12 C-12 22 18 18 40 4" fill="none" stroke="#7a3a2a" strokeWidth={2} strokeLinecap="round" />
    </g>
  );
};

const IbuMouth: React.FC<{ e: IbuExpr; cx: number; w: number }> = ({ e, cx, w }) => {
  const talk = e.talk ?? 0;
  if (e.mouth === "open" || talk > 0.05) {
    const ry = e.mouth === "open" ? 30 : 6 + talk * 20;
    const rx = (e.mouth === "open" ? 26 : 30) * w;
    return (
      <g>
        <ellipse cx={cx} cy={900} rx={rx + 6} ry={ry + 6} fill="url(#ib_lip)" />
        <ellipse cx={cx} cy={900} rx={rx} ry={ry} fill="#4a1220" />
        <path d={`M${cx - rx * 0.7} ${900 - ry * 0.75} Q${cx} ${900 - ry - 2} ${cx + rx * 0.7} ${900 - ry * 0.75} L${cx + rx * 0.6} ${900 - ry * 0.45} Q${cx} ${900 - ry * 0.62} ${cx - rx * 0.6} ${900 - ry * 0.45}Z`} fill="#fbf2ea" />
        <ellipse cx={cx} cy={900 + ry * 0.55} rx={rx * 0.6} ry={ry * 0.3} fill="#c8505e" />
        <ellipse cx={cx} cy={900} rx={rx + 6} ry={ry + 6} fill="none" {...ln(2.4)} />
      </g>
    );
  }
  const s = e.mouth === "smile" ? e.smile ?? 1 : e.mouth === "smirk" ? 0.4 : 0;
  const hw = 44 * w;
  const yC = 890 - s * 9;
  const l = cx - hw;
  const r = cx + hw;
  return (
    <g>
      <path d={`M${l} ${yC} C${cx - hw * 0.6} 878 ${cx - 12} 876 ${cx} 882 C${cx + 12} 876 ${cx + hw * 0.6} 878 ${r} ${yC} Q${cx} ${897 + s * 4} ${l} ${yC}Z`} fill="#a84a54" />
      <path d={`M${l} ${yC} Q${cx} ${897 + s * 4} ${r} ${yC} C${cx + hw * 0.7} ${914 + s * 2} ${cx - hw * 0.7} ${914 + s * 2} ${l} ${yC}Z`} fill="url(#ib_lip)" />
      <path d={`M${l} ${yC} Q${cx} ${897 + s * 4} ${r} ${yC}`} stroke="#4a1220" strokeWidth={3} fill="none" strokeLinecap="round" />
      <ellipse cx={cx + 8} cy={904} rx={11 * w} ry={3.5} fill="#ffd0c8" opacity={0.8} />
      <path d={`M${l - 4} ${yC - 2} q-4 4 -2 8 M${r + 4} ${yC - 2} q4 4 2 8`} stroke={IB.sh1} strokeWidth={2.4} fill="none" opacity={s > 0.3 ? 0.9 : 0} />
    </g>
  );
};

/** Rambut belakang (di belakang kepala/leher). */
export const IbuHairBack: React.FC<{ turn?: number }> = ({ turn = 0 }) => (
  <g transform={`translate(${turn * -60} 0) translate(540 0) scale(${1 + Math.abs(turn) * 0.08} 1) translate(-540 0)`}>
    <path d="M340 760 C316 556 418 404 540 402 C662 404 764 556 740 760 C734 802 720 832 704 848 L376 848 C360 832 346 802 340 760Z" fill="url(#ib_hair)" {...ln(4, "#0a0408")} />
  </g>
);

/** Kuncir yang jatuh di depan bahu kiri layar. sway = ayunan ke samping. */
export const IbuPonytail: React.FC<{ sway?: number; turn?: number }> = ({ sway = 0, turn = 0 }) => {
  const s = sway;
  const ox = turn * -30;
  const d = `M${388 + ox} 812 C340 900 ${306 + s * 0.5} 1050 ${300 + s} 1250 C${296 + s} 1330 ${318 + s} 1394 ${348 + s} 1436 C${352 + s} 1380 ${368 + s} 1262 ${400 + s * 0.4} 1100 C414 1000 ${428 + ox} 900 ${440 + ox} 846Z`;
  return (
    <g>
      <path d={d} fill="url(#ib_hair)" {...ln(4, "#0a0408")} />
      <path d={`M402 900 C372 1000 ${348 + s * 0.6} 1120 ${332 + s} 1300 M422 930 C398 1040 ${382 + s * 0.6} 1160 ${362 + s} 1370`} stroke={IB.hairMid} strokeWidth={6} fill="none" strokeLinecap="round" />
      <path d={`M392 960 C370 1060 ${352 + s * 0.6} 1150 ${344 + s} 1240`} stroke={IB.hairHi} strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.55} />
      {/* ikat rambut merah, bergradasi */}
      <path d={`M${376 + ox} 880 Q${408 + ox} 900 ${440 + ox} 884 L${434 + ox} 914 Q${404 + ox} 928 ${372 + ox} 910Z`} fill={IB.tie} {...ln(3, "#4a0a0e")} />
      <path d={`M${382 + ox} 890 Q${408 + ox} 902 ${432 + ox} 892`} stroke="#f07070" strokeWidth={3} fill="none" />
    </g>
  );
};

export const IbuHead: React.FC<{ e: IbuExpr; id: string; turn?: number }> = ({ e, id, turn = 0 }) => {
  const t = turn;
  const fd = faceD(t);
  const ex1 = 468 + t * 62 + Math.max(0, -t) * 22;
  const ex2 = 612 + t * 62 - Math.max(0, t) * 22;
  const w1 = 1 - Math.max(0, -t) * 0.3;
  const w2 = 1 - Math.max(0, t) * 0.3;
  const nx = 540 + t * 104;
  const mx = 540 + t * 84;
  const part = 540 + t * 70;
  return (
    <g>
      {/* telinga (yang jauh tertutup wajah saat menoleh) */}
      {[
        { x: 378 - t * 12 + Math.max(0, -t) * 56, f: 1, vis: t > -0.3 },
        { x: 702 - t * 12 - Math.max(0, t) * 56, f: -1, vis: t < 0.3 },
      ].map(({ x, f, vis }) =>
        vis ? (
          <g key={x}>
            <ellipse cx={x} cy={772} rx={20} ry={34} fill={IB.skin} {...ln(3.4)} />
            <ellipse cx={x + f * 3} cy={774} rx={9} ry={20} fill={IB.sh1} opacity={0.8} />
            <circle cx={x} cy={808} r={5} fill="#f0c050" stroke="#7a4a10" strokeWidth={1.5} />
            <circle cx={x - 1.5} cy={806.5} r={1.6} fill="#fff" />
          </g>
        ) : null
      )}
      <path d={fd} fill="url(#ib_face)" />
      <clipPath id={`ibf${id}`}>
        <path d={fd} />
      </clipPath>
      <g clipPath={`url(#ibf${id})`}>
        {/* bayangan lembut: sisi kiri, bawah rambut, dagu */}
        <path d={`M300 560 L${430 + t * 30} 560 C${410 + t * 30} 680 ${414 + t * 30} 800 ${450 + t * 40} 880 C${480 + t * 40} 940 ${520 + t * 40} 970 ${560 + t * 40} 1010 L300 1010Z`} fill={IB.sh1} opacity={0.5} filter="url(#ib_b12)" />
        <path d={`M${330 + t * 30} 520 Q${540 + t * 40} 470 ${750 + t * 30} 520 L${700 + t * 30} 600 Q${540 + t * 40} 545 ${380 + t * 30} 600Z`} fill={IB.sh1} opacity={0.4} filter="url(#ib_b12)" />
        <ellipse cx={mx} cy={990} rx={130} ry={30} fill={IB.sh2} opacity={0.35} filter="url(#ib_b12)" />
        <ellipse cx={640 + t * 40} cy={830} rx={50} ry={30} fill={IB.hi} opacity={0.4} filter="url(#ib_b12)" />
        {/* sisi hidung saat menoleh */}
        {Math.abs(t) > 0.15 && <path d={`M${nx - t * 6} 760 C${nx + t * 18} 800 ${nx + t * 30} 836 ${nx + t * 22} 850`} stroke={IB.sh1} strokeWidth={10} fill="none" opacity={0.6} filter="url(#ib_b3)" />}
      </g>
      <path d={fd} fill="none" {...ln(4.2)} />
      <g clipPath={`url(#ibf${id})`}>
        <ellipse cx={ex1 - 8} cy={828} rx={44 * w1} ry={20} fill="url(#ib_blush)" />
        <ellipse cx={ex2 + 8} cy={828} rx={44 * w2} ry={20} fill="url(#ib_blush)" />
      </g>
      {/* alis */}
      <path d={`M${ex1 - 44 * w1} ${694 - e.browL} Q${ex1 - 6 * w1} ${672 - e.browL} ${ex1 + 38 * w1} ${684 - e.browL * 0.6}`} stroke="#2a1614" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d={`M${ex2 + 44 * w2} ${694 - e.browR} Q${ex2 + 6 * w2} ${672 - e.browR} ${ex2 - 38 * w2} ${684 - e.browR * 0.6}`} stroke="#2a1614" strokeWidth={7} fill="none" strokeLinecap="round" />
      <IbuEye x={ex1} y={748} flip o={e.open} dx={e.dx} dy={e.dy} w={w1} id={`ibe${id}L`} />
      <IbuEye x={ex2} y={748} o={e.open} dx={e.dx} dy={e.dy} w={w2} id={`ibe${id}R`} />
      {/* kantung mata lelah, halus */}
      <path d={`M${ex1 - 30 * w1} 788 Q${ex1} 798 ${ex1 + 30 * w1} 788 M${ex2 - 30 * w2} 788 Q${ex2} 798 ${ex2 + 30 * w2} 788`} stroke={IB.sh1} strokeWidth={2.6} fill="none" strokeLinecap="round" opacity={0.6} />
      {/* hidung */}
      <path d={`M${nx - 4} 770 C${nx - 10 + t * 14} 808 ${nx - 16 + t * 20} 832 ${nx - 6 + t * 16} 846`} stroke={IB.sh1} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.7} />
      <path d={`M${nx - 20} 846 Q${nx - 10} 856 ${nx - 2} 850 M${nx + 2} 850 Q${nx + 10} 856 ${nx + 20} 846`} {...ln(2.8)} fill="none" />
      <ellipse cx={nx + 4} cy={834} rx={7} ry={5} fill={IB.hi} opacity={0.7} />
      {Math.abs(t) > 0.15 && (
        <g opacity={Math.min(1, (Math.abs(t) - 0.15) * 4)}>
          {/* batang & ujung hidung menonjol saat menoleh */}
          <path d={`M${nx - t * 34} 768 C${nx - t * 10} 800 ${nx + t * 22} 830 ${nx + t * 30} 846 C${nx + t * 26} 856 ${nx + t * 6} 858 ${nx - t * 8} 852`} {...ln(3)} fill="none" />
          <path d={`M${nx - t * 34} 776 C${nx - t * 18} 806 ${nx} 830 ${nx + t * 8} 844`} stroke={IB.sh1} strokeWidth={8} fill="none" opacity={0.5} filter="url(#ib_b3)" />
        </g>
      )}
      <IbuMouth e={e} cx={mx} w={1 - Math.abs(t) * 0.25} />
      {e.tear && (
        <g>
          <path d={`M${ex1 - 30} 776 C${ex1 - 40} 820 ${ex1 - 30} 850 ${ex1 - 36} 880`} stroke="#bfe6ff" strokeWidth={7} fill="none" strokeLinecap="round" opacity={0.85} />
          <ellipse cx={ex1 - 36} cy={884} rx={6} ry={9} fill="#d8f0ff" stroke="#7ab0d0" strokeWidth={1.5} />
        </g>
      )}
      {/* poni belah tengah dengan kilau */}
      {[-1, 1].map((sd) => {
        const far = t !== 0 && Math.sign(t) === sd;
        const kk = far ? 1 - 0.8 * Math.abs(t) : 1 + 0.15 * Math.abs(t);
        return (
          <g key={sd} transform={`translate(${part} 0) scale(${-sd * kk} 1) translate(-540 0)`}>
            <path d="M540 428 C478 426 406 466 376 540 C352 600 352 690 364 778 C376 706 392 646 422 600 C454 554 500 520 540 468Z" fill="url(#ib_hair)" {...ln(3.4, "#0a0408")} />
            <path d="M530 448 C480 470 430 520 404 590 M520 466 C470 500 430 560 410 640" stroke={IB.hairMid} strokeWidth={5} fill="none" strokeLinecap="round" />
            <path d="M500 452 C460 470 424 506 404 552" stroke={IB.hairHi} strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.55} />
            <path d="M498 462 C470 478 446 500 430 524" stroke="#b8aac0" strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.6} />
          </g>
        );
      })}
      <path d={`M${part - 84} 446 Q${part} 420 ${part + 84} 446`} stroke="#5a4a52" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.7} />
      {/* helai lepas */}
      <path d={`M${418 + t * 30} 600 C${400 + t * 30} 660 ${410 + t * 30} 720 ${396 + t * 30} 780 M${664 + t * 30} 600 C${684 + t * 30} 660 ${672 + t * 30} 720 ${690 + t * 30} 780`} stroke="#0a0408" strokeWidth={2.2} fill="none" strokeLinecap="round" />
    </g>
  );
};

/* ================================================================== */
/* BADAN: leher menyatu, daster bergradasi + lipatan + renda leher       */
/* ================================================================== */
export const NECK = "M472 930 C470 990 466 1040 456 1090 C446 1122 420 1136 390 1142 L690 1142 C660 1136 634 1122 624 1090 C614 1040 610 990 608 930Z";
const NECK_LINE = "M472 930 C470 990 466 1040 456 1090 C446 1122 420 1136 390 1142 M608 930 C610 990 614 1040 624 1090 C634 1122 660 1136 690 1142";
const BODY = "M180 2140 C165 1700 168 1330 255 1205 C300 1165 345 1148 395 1136 Q540 1110 685 1136 C735 1148 780 1165 825 1205 C912 1330 915 1700 900 2140Z";
export const DASTER = "M180 2140 C165 1700 168 1330 255 1205 C300 1165 345 1148 395 1136 Q540 1262 685 1136 C735 1148 780 1165 825 1205 C912 1330 915 1700 900 2140Z";
export const SHOULDER_L = { x: 286, y: 1250 };
export const SHOULDER_R = { x: 794, y: 1250 };

export const IbuTorso: React.FC<{ id: string }> = ({ id }) => (
  <g>
    <path d={BODY} fill={IB.skin} />
    <path d={NECK} fill="url(#ib_neck)" />
    <clipPath id={`ibn${id}`}>
      <path d={`${NECK} ${BODY}`} />
    </clipPath>
    <g clipPath={`url(#ibn${id})`}>
      <path d="M440 900 L640 900 L640 1000 Q540 1070 440 1006Z" fill={IB.sh1} opacity={0.8} filter="url(#ib_b6)" />
      <path d="M430 900 L494 900 L484 1100 Q450 1130 400 1140 L380 1150 L380 900Z" fill={IB.sh2} opacity={0.3} filter="url(#ib_b12)" />
      <ellipse cx={540} cy={1172} rx={150} ry={40} fill={IB.sh1} opacity={0.5} filter="url(#ib_b12)" />
      <ellipse cx={640} cy={1176} rx={110} ry={34} fill={IB.hi} opacity={0.5} filter="url(#ib_b12)" />
    </g>
    <path d={NECK_LINE} fill="none" {...ln(4)} />
    <path d="M494 1006 L512 1086 M586 1006 L568 1086" stroke={IB.sh1} strokeWidth={3} fill="none" opacity={0.6} />
    <path d="M508 1162 Q452 1168 404 1180 M572 1162 Q628 1168 676 1180" stroke={IB.line} strokeWidth={2.4} fill="none" strokeLinecap="round" opacity={0.5} />
    {/* daster */}
    <path d={DASTER} fill="url(#ib_dress)" />
    <clipPath id={`ibd${id}`}>
      <path d={DASTER} />
    </clipPath>
    <g clipPath={`url(#ibd${id})`}>
      <rect x={100} y={1100} width={900} height={1100} fill="url(#ib_flower)" opacity={0.95} />
      {/* volume: sisi kiri gelap, kanan terang, bawah dada */}
      <path d="M150 1150 C250 1190 300 1320 310 1520 L300 2200 L150 2200Z" fill={IB.dressSh} opacity={0.55} filter="url(#ib_b24)" />
      <ellipse cx={680} cy={1420} rx={140} ry={220} fill={IB.dressLt} opacity={0.35} filter="url(#ib_b24)" />
      <path d="M300 1640 Q540 1700 780 1640" stroke={IB.dressSh} strokeWidth={40} fill="none" opacity={0.4} filter="url(#ib_b12)" />
      {/* lipatan kain */}
      {[
        "M430 1700 Q452 1900 424 2140",
        "M650 1700 Q636 1900 668 2140",
        "M540 1760 Q548 1940 536 2140",
        "M360 1300 Q390 1380 380 1460",
        "M720 1300 Q690 1380 700 1460",
      ].map((d, i) => (
        <g key={i}>
          <path d={d} stroke={IB.dressSh} strokeWidth={16} fill="none" opacity={0.45} filter="url(#ib_b6)" />
          <path d={d} transform="translate(10 0)" stroke={IB.dressLt} strokeWidth={5} fill="none" opacity={0.45} filter="url(#ib_b3)" />
        </g>
      ))}
    </g>
    {/* renda leher */}
    <path d="M395 1136 Q540 1262 685 1136" stroke="url(#ib_lace)" strokeWidth={22} fill="none" />
    <path d="M388 1126 Q540 1252 692 1126" stroke={IB.dressLine} strokeWidth={2.4} fill="none" />
    <path d="M400 1148 Q540 1274 680 1148" stroke="#b8b098" strokeWidth={2} fill="none" />
    <path d={DASTER} fill="none" {...ln(4.5, IB.dressLine)} />
  </g>
);

/* ================================================================== */
/* TANGAN & LENGAN                                                      */
/* ================================================================== */
export type HandPose = "open" | "relax" | "grip" | "pinch" | "point" | "cradle" | "hold";
type Pt = { x: number; y: number };

/** Jari: polyline 3 ruas dari pangkal, sudut 0 = ke atas, curl ditambahkan tiap sendi. */
const fingerPts = (x: number, y: number, a0: number, len: number, curl: [number, number, number]) => {
  const segs = [0.46, 0.3, 0.24];
  const pts: Pt[] = [{ x, y }];
  let a = a0;
  segs.forEach((s, i) => {
    a += curl[i];
    const r = (a * Math.PI) / 180;
    const p = pts[pts.length - 1];
    pts.push({ x: p.x + Math.sin(r) * len * s, y: p.y - Math.cos(r) * len * s });
  });
  return { pts, a };
};

const Finger: React.FC<{ x: number; y: number; a: number; len: number; w: number; curl: [number, number, number]; nail?: boolean }> = ({ x, y, a, len, w, curl, nail = true }) => {
  const { pts, a: aEnd } = fingerPts(x, y, a, len, curl);
  const d = `M${pts.map((p) => `${p.x} ${p.y}`).join(" L")}`;
  const tip = pts[3];
  const r = (aEnd * Math.PI) / 180;
  return (
    <g>
      <path d={d} stroke={IB.line} strokeWidth={w + 6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={IB.skin} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} transform={`translate(${-w * 0.22} 0)`} stroke={IB.sh1} strokeWidth={w * 0.3} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.55} />
      <path d={d} transform={`translate(${w * 0.2} ${-1})`} stroke={IB.skinLt} strokeWidth={w * 0.22} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={0.7} />
      {/* lipatan sendi */}
      {[1, 2].map((i) => {
        const p = pts[i];
        return <circle key={i} cx={p.x} cy={p.y} r={w * 0.08} fill={IB.sh1} opacity={0.8} />;
      })}
      {nail && <ellipse cx={tip.x - Math.sin(r) * w * 0.12} cy={tip.y + Math.cos(r) * w * 0.12} rx={w * 0.3} ry={w * 0.38} transform={`rotate(${aEnd} ${tip.x - Math.sin(r) * w * 0.12} ${tip.y + Math.cos(r) * w * 0.12})`} fill="#f8d2c4" stroke="#c07a6a" strokeWidth={1.5} />}
    </g>
  );
};

/** Jari terlipat dilihat dari depan (kepalan): kapsul pendek + garis lipat. */
const FoldedFinger: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => (
  <g>
    <rect x={x - w / 2} y={y - h} width={w} height={h} rx={w / 2} fill={IB.skin} {...ln(3)} />
    <rect x={x - w / 2 + 3} y={y - h + 4} width={w * 0.35} height={h - 10} rx={w * 0.17} fill={IB.sh1} opacity={0.5} />
    <ellipse cx={x + w * 0.12} cy={y - h + w * 0.42} rx={w * 0.22} ry={w * 0.16} fill={IB.skinLt} opacity={0.8} />
    <path d={`M${x - w * 0.38} ${y - h * 0.45} Q${x} ${y - h * 0.38} ${x + w * 0.38} ${y - h * 0.45}`} stroke={IB.sh1} strokeWidth={2.2} fill="none" />
  </g>
);

/**
 * Tangan. Pergelangan di (0,0) lokal, jari mengarah ke atas (-y). side "R": ibu jari di +x.
 * Dipasang dengan x,y,rot (derajat), s (skala).
 */
export const Hand: React.FC<{ pose: HandPose; side?: "L" | "R"; x?: number; y?: number; rot?: number; s?: number }> = ({ pose, side = "R", x = 0, y = 0, rot = 0, s = 1 }) => {
  const palm = "M-32 6 C-40 -14 -48 -50 -46 -86 Q-44 -100 -24 -102 Q8 -106 32 -100 Q48 -96 48 -82 C50 -60 54 -40 50 -28 C46 -12 36 0 32 6Z";
  const bases: [number, number, number, number, number][] = [
    // x, y, len, w, spread
    [31, -92, 80, 23, 6],
    [10, -98, 88, 24, 1],
    [-12, -95, 82, 23, -4],
    [-33, -86, 64, 20, -10],
  ];
  const thumbBase = { x: 40, y: -30 };
  const PalmShape = (
    <g>
      <path d={palm} fill={IB.skin} {...ln(3.5)} />
      <path d="M-34 -10 C-40 -40 -40 -70 -36 -88" stroke={IB.sh1} strokeWidth={14} fill="none" opacity={0.45} filter="url(#ib_b3)" />
      <ellipse cx={18} cy={-56} rx={20} ry={26} fill={IB.skinLt} opacity={0.5} filter="url(#ib_b3)" />
      <path d="M48 -40 C40 -24 34 -8 30 4" stroke={IB.sh1} strokeWidth={3} fill="none" opacity={0.7} />
      <path d="M-30 -40 Q0 -56 30 -62 M-20 -20 Q10 -30 34 -46" stroke={IB.sh1} strokeWidth={2.2} fill="none" opacity={0.6} />
    </g>
  );
  let body: React.ReactNode;
  if (pose === "open" || pose === "relax" || pose === "cradle") {
    const c: [number, number, number] = pose === "open" ? [2, 3, 3] : pose === "relax" ? [10, 16, 14] : [6, 22, 24];
    body = (
      <g>
        {bases.map(([bx, by, l, w, sp], i) => (
          <Finger key={i} x={bx} y={by} a={sp * (pose === "open" ? 1.6 : 1)} len={l} w={w} curl={c} />
        ))}
        {PalmShape}
        <Finger x={thumbBase.x} y={thumbBase.y} a={pose === "open" ? 58 : 40} len={70} w={27} curl={[4, -10, -10]} />
      </g>
    );
  } else if (pose === "grip" || pose === "hold") {
    body = (
      <g>
        {PalmShape}
        {bases.map(([bx, by, l, w], i) => (
          <FoldedFinger key={i} x={bx - 1} y={by + 50} w={w + 1} h={l * 0.62} />
        ))}
        <Finger x={thumbBase.x} y={thumbBase.y} a={pose === "grip" ? -52 : -20} len={66} w={27} curl={[-6, -10, -8]} />
      </g>
    );
  } else if (pose === "pinch") {
    body = (
      <g>
        {PalmShape}
        {bases.slice(1).map(([bx, by, l, w], i) => (
          <FoldedFinger key={i} x={bx - 1} y={by + 50} w={w + 1} h={l * 0.62} />
        ))}
        <Finger x={31} y={-92} a={14} len={80} w={23} curl={[10, 28, 22]} />
        <Finger x={thumbBase.x} y={thumbBase.y} a={26} len={70} w={27} curl={[0, -8, -12]} />
      </g>
    );
  } else {
    body = (
      <g>
        {PalmShape}
        {bases.slice(1).map(([bx, by, l, w], i) => (
          <FoldedFinger key={i} x={bx - 1} y={by + 50} w={w + 1} h={l * 0.62} />
        ))}
        <Finger x={31} y={-92} a={4} len={84} w={23} curl={[0, 2, 2]} />
        <Finger x={thumbBase.x} y={thumbBase.y} a={-30} len={62} w={27} curl={[-6, -8, -6]} />
      </g>
    );
  }
  return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${(side === "L" ? -1 : 1) * s} ${s})`}>{body}</g>;
};

/** Bentuk ruas lengan meruncing dengan sedikit tonjolan otot. */
const limb = (x0: number, y0: number, x1: number, y1: number, w0: number, w1: number, bulge: number) => {
  const a = Math.atan2(y1 - y0, x1 - x0);
  const nx = -Math.sin(a);
  const ny = Math.cos(a);
  const mx = (x0 + x1) / 2;
  const my = (y0 + y1) / 2;
  const wm = ((w0 + w1) / 2) * bulge;
  const P = (x: number, y: number, w: number, sg: number) => `${x + nx * (w / 2) * sg} ${y + ny * (w / 2) * sg}`;
  return `M${P(x0, y0, w0, 1)} Q${P(mx, my, wm * 1.02, 1)} ${P(x1, y1, w1, 1)} L${P(x1, y1, w1, -1)} Q${P(mx, my, wm, -1)} ${P(x0, y0, w0, -1)}Z`;
};

/** Lengan dua ruas (IK) dari bahu ke pergelangan, dengan lengan baju pendek. bend = arah siku. */
export const ArmHD: React.FC<{
  sx: number; sy: number; hx: number; hy: number; bend?: 1 | -1; L1?: number; L2?: number; pose?: HandPose; side?: "L" | "R"; handRot?: number; sleeve?: boolean; hs?: number; th?: number; handAbs?: number;
}> = ({ sx, sy, hx, hy, bend = 1, L1 = 300, L2 = 280, pose = "relax", side = "R", handRot = 0, sleeve = true, hs = 1, th = 1, handAbs }) => {
  const dx = hx - sx;
  const dy = hy - sy;
  const d = Math.min(Math.hypot(dx, dy), L1 + L2 - 2);
  const base = Math.atan2(dy, dx);
  const cosA = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d);
  const A = Math.acos(Math.max(-1, Math.min(1, cosA)));
  const ex = sx + Math.cos(base + bend * A) * L1;
  const ey = sy + Math.sin(base + bend * A) * L1;
  const fa = Math.atan2(hy - ey, hx - ex);
  const wx = ex + Math.cos(fa) * Math.min(L2, Math.hypot(hx - ex, hy - ey));
  const wy = ey + Math.sin(fa) * Math.min(L2, Math.hypot(hx - ex, hy - ey));
  const up = `M${sx} ${sy} L${ex} ${ey}`;
  const fo = `M${ex} ${ey} L${wx} ${wy}`;
  const nU = { x: -Math.sin(Math.atan2(ey - sy, ex - sx)), y: Math.cos(Math.atan2(ey - sy, ex - sx)) };
  const nF = { x: -Math.sin(fa), y: Math.cos(fa) };
  const slx = sx + (ex - sx) * 0.42;
  const sly = sy + (ey - sy) * 0.42;
  const handAngle = handAbs ?? (fa * 180) / Math.PI + 90 + handRot;
  return (
    <g>
      <path d={limb(sx, sy, ex, ey, 92 * th, 74 * th, 1.1)} fill="none" stroke={IB.line} strokeWidth={8} strokeLinejoin="round" />
      <path d={limb(ex, ey, wx, wy, 72 * th, 54 * th, 1.12)} fill="none" stroke={IB.line} strokeWidth={8} strokeLinejoin="round" />
      <circle cx={ex} cy={ey} r={37 * th + 4} fill={IB.line} />
      <path d={limb(sx, sy, ex, ey, 92 * th, 74 * th, 1.1)} fill={IB.skin} />
      <path d={limb(ex, ey, wx, wy, 72 * th, 54 * th, 1.12)} fill={IB.skin} />
      <circle cx={ex} cy={ey} r={37 * th} fill={IB.skin} />
      <path d={up} transform={`translate(${nU.x * 20} ${nU.y * 20})`} stroke={IB.sh1} strokeWidth={24} strokeLinecap="round" fill="none" opacity={0.5} filter="url(#ib_b6)" />
      <path d={fo} transform={`translate(${nF.x * 13} ${nF.y * 13})`} stroke={IB.sh1} strokeWidth={16} strokeLinecap="round" fill="none" opacity={0.5} filter="url(#ib_b6)" />
      <path d={fo} transform={`translate(${-nF.x * 12} ${-nF.y * 12})`} stroke={IB.skinLt} strokeWidth={9} strokeLinecap="round" fill="none" opacity={0.6} filter="url(#ib_b3)" />
      {/* lipatan siku */}
      <path d={`M${ex + nF.x * 10 - Math.cos(fa) * 8} ${ey + nF.y * 10 - Math.sin(fa) * 8} q${Math.cos(fa) * 10} ${Math.sin(fa) * 10} ${nF.x * 14} ${nF.y * 14}`} stroke={IB.sh1} strokeWidth={3} fill="none" strokeLinecap="round" />
      {sleeve && (
        <g>
          <path d={`M${sx} ${sy} L${slx} ${sly}`} stroke={IB.dressLine} strokeWidth={126} strokeLinecap="round" fill="none" />
          <path d={`M${sx} ${sy} L${slx} ${sly}`} stroke={IB.dress} strokeWidth={118} strokeLinecap="round" fill="none" />
          <path d={`M${sx} ${sy} L${slx} ${sly}`} stroke="url(#ib_flower)" strokeWidth={118} strokeLinecap="round" fill="none" opacity={0.9} />
          <path d={`M${sx} ${sy} L${slx} ${sly}`} transform={`translate(${nU.x * 30} ${nU.y * 30})`} stroke={IB.dressSh} strokeWidth={40} strokeLinecap="round" fill="none" opacity={0.5} filter="url(#ib_b6)" />
          <path d={`M${slx - nU.x * 56} ${sly - nU.y * 56} Q${slx + (ex - sx) * 0.04} ${sly + (ey - sy) * 0.06} ${slx + nU.x * 56} ${sly + nU.y * 56}`} stroke={IB.dressLine} strokeWidth={4} fill="none" />
        </g>
      )}
      <Hand pose={pose} side={side} x={wx} y={wy} rot={handAngle} s={hs} />
      {/* sambungan pergelangan: menutup garis antara lengan bawah & telapak */}
      <path d={`M${wx - Math.cos(fa) * 34} ${wy - Math.sin(fa) * 34} L${wx + Math.cos(fa) * 4} ${wy + Math.sin(fa) * 4}`} stroke={IB.skin} strokeWidth={Math.min(60 * th, 56 * hs)} strokeLinecap="round" />
      <path d={`M${wx - Math.cos(fa) * 30 + nF.x * 10} ${wy - Math.sin(fa) * 30 + nF.y * 10} L${wx + nF.x * 10} ${wy + nF.y * 10}`} stroke={IB.sh1} strokeWidth={12} strokeLinecap="round" opacity={0.35} />
    </g>
  );
};

/* ================================================================== */
/* BAYI dalam gendongan (memakai desain bayi HD)                         */
/* ================================================================== */
export const BabyHeld: React.FC<{ x: number; y: number; rot?: number; s?: number; mood?: BabyMood; id: string }> = ({ x, y, rot = -70, s = 0.42, mood = "tidur", id }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s}) translate(-540 -900)`}>
    <Swaddle id={`bh${id}`}>
      <BabyHead m={mood} id={`bh${id}`} />
    </Swaddle>
  </g>
);

/* ================================================================== */
/* IBU setengah badan dengan pose                                       */
/* ================================================================== */
export type IbuPose = "baby" | "phone" | "reach" | "none" | "hold2";
export const Ibu: React.FC<{
  e: IbuExpr; id: string; t?: number; pose?: IbuPose; turn?: number; sway?: number; baby?: BabyMood; hand?: Pt;
}> = ({ e, id, t = 0, pose = "baby", turn = 0, sway = 0, baby = "tidur", hand }) => {
  const L = SHOULDER_L;
  const R = SHOULDER_R;
  return (
    <g>
      <IbuHairBack turn={turn} />
      <IbuTorso id={id} />
      {/* lengan belakang (kiri layar) */}
      {pose === "none" || pose === "reach" ? <ArmHD sx={L.x} sy={L.y} hx={250} hy={1900} bend={-1} pose="relax" side="L" /> : null}
      {pose === "baby" || pose === "phone" || pose === "hold2" ? <ArmHD sx={L.x} sy={L.y} hx={660} hy={1800} bend={1} L1={320} L2={330} pose="cradle" side="L" handRot={-30} /> : null}
      <IbuPonytail sway={sway} turn={turn} />
      {(pose === "baby" || pose === "phone" || pose === "hold2") && <BabyHeld x={560} y={1640} rot={-78 + Math.sin(t / 30) * 2} s={0.52} mood={baby} id={id} />}
      {pose === "baby" && <ArmHD sx={R.x} sy={R.y} hx={700} hy={1720} bend={-1} L1={320} L2={320} pose="cradle" side="R" handRot={-20} />}
      {pose === "none" && <ArmHD sx={R.x} sy={R.y} hx={830} hy={1900} bend={1} pose="relax" side="R" />}
      {pose === "reach" && hand && <ArmHD sx={R.x} sy={R.y} hx={hand.x - 6} hy={hand.y + 58} bend={1} L1={300} L2={290} pose="grip" side="R" handAbs={-8} />}
      <IbuHead e={e} id={id} turn={turn} />
      {pose === "phone" && (
        <g>
          <ArmHD sx={R.x} sy={R.y} hx={752 + turn * 10} hy={975} bend={1} L1={300} L2={300} pose="grip" side="R" handAbs={-12} sleeve />
          <g transform={`translate(${716 + turn * 10} 806) rotate(10)`}>
            <rect x={-38} y={-96} width={76} height={168} rx={17} fill="#b8a48a" stroke="#3a2e22" strokeWidth={4} />
            <rect x={-32} y={-90} width={64} height={156} rx={13} fill="#1a1a20" />
            <rect x={-24} y={-80} width={30} height={34} rx={8} fill="#2a2a30" />
            <circle cx={-15} cy={-70} r={6} fill="#3a3a44" stroke="#77778a" strokeWidth={1.5} />
            <circle cx={-3} cy={-56} r={6} fill="#3a3a44" stroke="#77778a" strokeWidth={1.5} />
          </g>
          {/* jari membungkus sisi ponsel */}
          {[0, 1, 2].map((i) => (
            <rect key={i} x={742 + turn * 10 + i * 3} y={786 + i * 34} width={54} height={30} rx={15} fill={IB.skin} stroke={IB.line} strokeWidth={3} transform={`rotate(10 ${716 + turn * 10} 806)`} />
          ))}
        </g>
      )}
    </g>
  );
};

/* ================================================================== */
/* TAMPAK SAMPING: kepala profil & badan penuh berlari                    */
/* ================================================================== */
const PROFILE =
  "M560 520 C640 520 694 566 706 640 C712 680 706 716 712 744 C722 786 742 818 748 840 C752 856 738 864 722 866 C724 878 730 888 726 898 C736 906 736 920 724 928 C728 950 720 972 704 984 C680 1000 640 1002 604 988 C566 972 536 936 516 900 C470 900 420 860 400 800 C380 730 390 620 450 566 C484 536 520 520 560 520Z";

export const IbuProfile: React.FC<{ e: IbuExpr; id: string; flow?: number }> = ({ e, id, flow = 0 }) => {
  const o = Math.max(0.08, e.open);
  return (
    <g>
      {/* kuncir mengalir ke belakang */}
      <path d={`M410 700 C360 740 ${300 - flow * 60} ${820 + flow * 10} ${220 - flow * 120} ${880 - flow * 30} C${180 - flow * 140} ${910 - flow * 40} ${150 - flow * 160} ${960 + Math.sin(flow * 3) * 30} ${120 - flow * 200} ${1040 + Math.sin(flow * 3) * 40} C${200 - flow * 120} ${1000 - flow * 10} ${290 - flow * 60} ${930} 400 860Z`} fill="url(#ib_hair)" {...ln(4, "#0a0408")} />
      <path d={`M400 760 C330 800 ${260 - flow * 80} 860 ${180 - flow * 150} ${930 - flow * 20}`} stroke={IB.hairHi} strokeWidth={5} fill="none" opacity={0.5} strokeLinecap="round" />
      {/* tengkorak belakang tertutup rambut (bulat penuh) */}
      <path d="M560 500 C460 496 380 560 366 660 C354 740 380 820 430 870 C470 900 520 900 560 880 L600 560Z" fill="url(#ib_hair)" {...ln(4, "#0a0408")} />
      <path d={PROFILE} fill="url(#ib_face)" />
      <clipPath id={`ibp${id}`}>
        <path d={PROFILE} />
      </clipPath>
      <g clipPath={`url(#ibp${id})`}>
        <path d="M380 560 L560 560 C540 700 560 860 620 1000 L380 1000Z" fill={IB.sh1} opacity={0.5} filter="url(#ib_b12)" />
        <ellipse cx={650} cy={980} rx={90} ry={26} fill={IB.sh2} opacity={0.35} filter="url(#ib_b12)" />
        <ellipse cx={670} cy={640} rx={40} ry={60} fill={IB.hi} opacity={0.5} filter="url(#ib_b12)" />
      </g>
      <path d={PROFILE} fill="none" {...ln(4.2)} />
      <ellipse cx={640} cy={830} rx={40} ry={20} fill="url(#ib_blush)" />
      {/* telinga */}
      <ellipse cx={520} cy={780} rx={24} ry={38} fill={IB.skin} {...ln(3.4)} />
      <path d="M514 760 q14 10 6 34" stroke={IB.sh1} strokeWidth={5} fill="none" strokeLinecap="round" />
      <circle cx={522} cy={818} r={5} fill="#f0c050" stroke="#7a4a10" strokeWidth={1.5} />
      {/* mata profil */}
      <g transform="translate(668 750)">
        <path d={`M-22 2 C-12 ${-20 * o} 14 ${-22 * o} 24 -2 C14 10 -6 12 -22 2Z`} fill="url(#ib_white)" />
        <ellipse cx={10} cy={0} rx={9} ry={14 * Math.min(1, o + 0.2)} fill="url(#ib_iris)" />
        <circle cx={13} cy={-4} r={3} fill="#fff" />
        <path d={`M-24 4 C-12 ${-20 * o} 14 ${-24 * o} 28 -6 L34 -12`} stroke="#1e0c0c" strokeWidth={6} fill="none" strokeLinecap="round" />
      </g>
      <path d={`M636 ${700 - e.browL} Q666 ${688 - e.browL} 696 ${698 - e.browL * 0.5}`} stroke="#2a1614" strokeWidth={7} fill="none" strokeLinecap="round" />
      {/* mulut profil */}
      {e.mouth === "open" ? <path d="M716 900 L698 904 L714 918Z" fill="#4a1220" {...ln(2.4)} /> : <path d="M720 898 L702 900" {...ln(3, "#4a1220")} />}
      {/* rambut atas profil */}
      <path d="M372 760 C360 660 380 580 452 540 C500 512 560 504 620 516 C668 528 700 560 712 610 C690 590 650 580 620 590 C600 620 580 650 560 700 C540 740 524 756 500 756 C480 790 470 840 440 868 C400 850 378 810 372 760Z" fill="url(#ib_hair)" {...ln(3.4, "#0a0408")} />
      <path d="M470 560 C540 530 620 534 680 570" stroke={IB.hairHi} strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.55} />
      <path d="M398 742 Q392 780 410 812" stroke={IB.tie} strokeWidth={18} strokeLinecap="round" />
    </g>
  );
};

/** Kaki berlari (paha-betis-telapak). p = fase. */
const Leg: React.FC<{ hx: number; hy: number; p: number; near: boolean }> = ({ hx, hy, p, near }) => {
  const hip = Math.sin(p) * 42;
  const knee = 18 + Math.max(0, Math.cos(p)) * 70;
  const r1 = (hip * Math.PI) / 180;
  const kx = hx + Math.sin(r1) * 400;
  const ky = hy + Math.cos(r1) * 400;
  const r2 = ((hip - knee) * Math.PI) / 180;
  const ax = kx + Math.sin(r2) * 380;
  const ay = ky + Math.cos(r2) * 380;
  const fr = r2 + Math.PI / 2 - 0.15;
  const tx = ax + Math.sin(fr) * 120;
  const ty = ay + Math.cos(fr) * 120;
  const skin = near ? IB.skin : IB.sh1;
  return (
    <g>
      <path d={`M${hx} ${hy} L${kx} ${ky} L${ax} ${ay}`} stroke={IB.line} strokeWidth={104} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={`M${hx} ${hy} L${kx} ${ky}`} stroke={skin} strokeWidth={96} fill="none" strokeLinecap="round" />
      <path d={`M${kx} ${ky} L${ax} ${ay}`} stroke={skin} strokeWidth={74} fill="none" strokeLinecap="round" />
      <path d={`M${kx} ${ky} L${ax} ${ay}`} transform="translate(-14 0)" stroke={IB.sh1} strokeWidth={20} fill="none" strokeLinecap="round" opacity={0.5} />
      {/* telapak + sandal jepit */}
      <path d={`M${ax} ${ay} L${tx} ${ty}`} stroke={IB.line} strokeWidth={62} strokeLinecap="round" />
      <path d={`M${ax} ${ay} L${tx} ${ty}`} stroke={skin} strokeWidth={54} strokeLinecap="round" />
      <path d={`M${ax - Math.sin(fr) * 30 + Math.cos(fr) * 30} ${ay - Math.cos(fr) * 30 - Math.sin(fr) * 30} L${tx + Math.sin(fr) * 20 + Math.cos(fr) * 30} ${ty + Math.cos(fr) * 20 - Math.sin(fr) * 30}`} stroke="#2a5aa0" strokeWidth={16} strokeLinecap="round" />
    </g>
  );
};

/** Ibu tampak samping, badan penuh, berlari sambil mendekap bayi tegak di dada. p = fase lari. */
export const IbuRunSide: React.FC<{ p: number; id: string; e?: IbuExpr }> = ({ p, id, e = { open: 1, dx: 0, dy: 0, browL: 14, browR: 14, mouth: "open" } }) => {
  const bob = Math.abs(Math.sin(p)) * -30;
  const hem = Math.sin(p * 2) * 24;
  const daster = `M560 1110 C640 1100 700 1130 716 1190 C744 1290 750 1420 736 1540 C728 1640 736 1740 752 1840 C780 1990 ${816 + hem} 2140 ${846 + hem} 2290 C${730 + hem} ${2330 + hem * 0.5} ${560} 2340 ${400 - hem} ${2290 - hem * 0.5} C${420 - hem} 2140 444 1990 456 1840 C462 1700 446 1520 452 1360 C458 1220 490 1120 560 1110Z`;
  return (
    <g transform={`translate(0 ${bob}) rotate(7 560 1900)`}>
      <Leg hx={610} hy={2000} p={p + Math.PI} near={false} />
      <path d="M540 900 L676 900 L706 1150 L500 1150Z" fill="url(#ib_neck)" {...ln(4)} />
      {/* lengan jauh: telapak di punggung bayi */}
      <ArmHD sx={600} sy={1230} hx={850} hy={1400} bend={1} L1={280} L2={280} pose="cradle" side="R" handRot={-40} sleeve />
      <Leg hx={570} hy={2000} p={p} near />
      <path d={daster} fill="url(#ib_dress)" />
      <clipPath id={`ibrs${id}`}>
        <path d={daster} />
      </clipPath>
      <g clipPath={`url(#ibrs${id})`}>
        <rect x={300} y={1100} width={700} height={1300} fill="url(#ib_flower)" />
        <path d="M380 1100 L520 1100 C500 1500 480 1900 460 2400 L380 2400Z" fill={IB.dressSh} opacity={0.5} filter="url(#ib_b24)" />
        <path d={`M570 1880 Q${640 + hem} 2100 ${700 + hem} 2320`} stroke={IB.dressSh} strokeWidth={18} fill="none" opacity={0.5} filter="url(#ib_b6)" />
      </g>
      <path d={daster} fill="none" {...ln(4.5, IB.dressLine)} />
      {/* bayi tegak didekap di dada */}
      <BabyHeld x={810} y={1470} rot={12} s={0.5} mood="nangis" id={`rs${id}`} />
      {/* lengan dekat: menopang bokong bayi */}
      <ArmHD sx={620} sy={1250} hx={880} hy={1640} bend={1} L1={300} L2={300} pose="cradle" side="L" handRot={-115} sleeve />
      <g transform="translate(590 975) scale(1.24) translate(-560 -940)">
        <IbuProfile e={e} id={id} flow={0.6 + Math.sin(p * 2) * 0.2} />
      </g>
    </g>
  );
};

/* ================================================================== */
/* KUYANG tampak samping (terbang ke kanan, organ terseret ke belakang)  */
/* ================================================================== */
export const KuyangSide: React.FC<{ t: number; id: string; grin?: number }> = ({ t, id, grin = 0.8 }) => {
  const w = Math.sin(t / 8) * 20;
  const guts = [
    [600, 980, "#b83a4c", 28],
    [580, 990, "#c8505e", 24],
    [620, 990, "#9e2a3a", 20],
  ] as [number, number, string, number][];
  const face = "M560 520 C650 520 706 580 714 660 C718 700 712 726 720 756 C732 796 754 826 756 846 C758 860 742 866 726 868 C730 884 732 900 724 912 C734 922 730 940 716 946 C716 972 700 994 670 1000 C630 1006 590 994 560 970 C520 940 470 900 440 840 C400 760 410 620 470 566 C500 538 530 520 560 520Z";
  return (
    <g>
      <defs>
        <radialGradient id={`kss${id}`} cx="0.65" cy="0.4" r="0.75">
          <stop offset="0" stopColor="#e6ede8" />
          <stop offset="0.55" stopColor="#b9c6c3" />
          <stop offset="1" stopColor="#7e8f92" />
        </radialGradient>
        <linearGradient id={`ksh${id}`} x1="1" y1="0" x2="0" y2="0">
          <stop offset="0" stopColor="#221a28" />
          <stop offset="1" stopColor="#040205" />
        </linearGradient>
      </defs>
      {/* rambut panjang terseret ke belakang, bergelombang */}
      {Array.from({ length: 14 }).map((_, i) => {
        const y0 = 560 + i * 26;
        const len = 760 + ((i * 37) % 5) * 70;
        const wv = Math.sin(t / 5 + i * 0.9) * 46;
        const wv2 = Math.cos(t / 4 + i * 1.3) * 36;
        const th = 18 + (i % 4) * 8;
        const ex = 560 - len;
        const ey = y0 + 140 + i * 6 + wv;
        return (
          <g key={i}>
            <path d={`M${540 - i * 5} ${y0 - th} C${380} ${y0 - th + wv2} ${250} ${y0 + 60 - wv} ${ex} ${ey} C${250} ${y0 + 90 - wv + th} ${380} ${y0 + th + wv2} ${520 - i * 4} ${y0 + th + 20}Z`} fill={`url(#ksh${id})`} stroke="#020103" strokeWidth={2} />
            {i % 3 === 0 && <path d={`M${500 - i * 5} ${y0} C${380} ${y0 + wv2} ${260} ${y0 + 66 - wv} ${ex + 120} ${ey - 10}`} stroke="#6a7088" strokeWidth={2} fill="none" opacity={0.5} strokeDasharray="60 40" />}
          </g>
        );
      })}
      {/* organ terseret */}
      {guts.map(([x, y, c, gw], i) => {
        const d = `M${x} ${y} C${x - 120} ${y + 120 + w} ${x - 300} ${y + 160 - w} ${x - 480 - i * 60} ${y + 260 + w * 1.5}`;
        return (
          <g key={i}>
            <path d={d} stroke="#2a0a10" strokeWidth={gw + 10} fill="none" strokeLinecap="round" />
            <path d={d} stroke={c} strokeWidth={gw} fill="none" strokeLinecap="round" />
            <path d={d} transform="translate(-4 -3)" stroke="#ffc4cc" strokeWidth={4} fill="none" strokeLinecap="round" strokeDasharray="26 22" opacity={0.85} />
          </g>
        );
      })}
      <path d="M560 1000 C520 1040 500 1100 520 1150 C560 1180 620 1150 640 1100 C650 1060 630 1020 600 1000Z" fill="#a8182a" stroke="#2a0408" strokeWidth={4} />
      <ellipse cx={560} cy={1060} rx={12} ry={7} fill="#fff" opacity={0.7} />
      <path d={face} fill={`url(#kss${id})`} />
      <clipPath id={`ksf${id}`}>
        <path d={face} />
      </clipPath>
      <g clipPath={`url(#ksf${id})`}>
        <path d="M400 560 L560 560 C540 720 560 860 640 1010 L400 1010Z" fill="#7e8f92" opacity={0.6} filter="url(#ib_b12)" />
        <path d="M620 640 C640 700 650 760 640 800 M600 700 C590 760 600 820 620 860" stroke="#4e6a86" strokeWidth={2.5} fill="none" opacity={0.7} />
        <ellipse cx={680} cy={790} rx={50} ry={36} fill="#3a3040" opacity={0.6} filter="url(#ib_b6)" />
      </g>
      <path d={face} fill="none" stroke="#1a1a24" strokeWidth={4} strokeLinejoin="round" />
      {/* mata merah melotot */}
      <g transform="translate(686 760)">
        <path d="M-24 2 C-12 -22 16 -24 26 -2 C14 12 -8 14 -24 2Z" fill="#f2ead6" stroke="#1a0a0a" strokeWidth={3} />
        <circle cx={10} cy={-2} r={10} fill="#d01414" />
        <circle cx={12} cy={-2} r={4} fill="#1a0202" />
        <circle cx={14} cy={-6} r={2.5} fill="#fff" />
        <path d="M-30 -24 L30 -14" stroke="#100c14" strokeWidth={8} strokeLinecap="round" />
      </g>
      {/* seringai profil */}
      <path d={`M724 ${904 - grin * 10} L${640 - grin * 20} ${900 - grin * 24} L${660 - grin * 10} ${926} L722 924Z`} fill="#3a0a10" stroke="#1a0a0a" strokeWidth={3} />
      {Array.from({ length: 5 }).map((_, i) => (
        <path key={i} d={`M${716 - i * 14} ${908 - grin * 8} l-5 10 l-5 -10`} fill="#f2e8cc" stroke="#6a5a40" strokeWidth={1} />
      ))}
      {/* rambut atas */}
      <path d="M440 840 C400 740 410 620 470 566 C520 520 600 508 660 530 C700 548 720 580 724 620 C690 600 650 596 620 610 C600 660 590 720 560 760 C520 800 480 820 440 840Z" fill={`url(#ksh${id})`} stroke="#020103" strokeWidth={3} />
      {/* tetes darah */}
      {[0, 1, 2].map((i) => {
        const y = 1160 + ((t * 6 + i * 90) % 300);
        return <ellipse key={i} cx={560 - i * 30} cy={y} rx={6} ry={10} fill="#8e1a2a" opacity={1 - ((t * 6 + i * 90) % 300) / 300} />;
      })}
    </g>
  );
};

/* ================================================================== */
/* LEMBAR DESAIN                                                        */
/* ================================================================== */
const SheetFrame: React.FC<{ title: string; sub: string; accent: string; children: React.ReactNode }> = ({ title, sub, accent, children }) => (
  <AbsoluteFill>
  <svg viewBox="0 0 2400 1600" width={2400} height={1600} style={{ position: "absolute", inset: 0 }}>
    <IbuDefs />
    <defs>
      <filter id="b2" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="2" /></filter>
      <filter id="b5" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="5" /></filter>
      <filter id="b10" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="10" /></filter>
      <filter id="b20" filterUnits="userSpaceOnUse" x={-4000} y={-4000} width={12000} height={12000}><feGaussianBlur stdDeviation="20" /></filter>
      <radialGradient id="isBg" cx="0.3" cy="0.45" r="0.9">
        <stop offset="0" stopColor="#3a4644" />
        <stop offset="1" stopColor="#0e1414" />
      </radialGradient>
    </defs>
    <rect width={2400} height={1600} fill="url(#isBg)" />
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
const Lb: React.FC<{ x: number; y: number; t: string }> = ({ x, y, t }) => (
  <text x={x} y={y} textAnchor="middle" fontFamily="Playfair Display" fontStyle="italic" fontSize={28} fill="#f0e4d4">
    {t}
  </text>
);
const Box: React.FC<{ x: number; y: number; s: number; y0: number; y1: number; id: string; children: React.ReactNode; x0?: number; x1?: number }> = ({ x, y, s, y0, y1, id, children, x0 = 200, x1 = 880 }) => (
  <g>
    <clipPath id={`box${id}`}>
      <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} rx={30} />
    </clipPath>
    <g transform={`translate(${x} ${y}) scale(${s}) translate(${-(x0 + x1) / 2} ${-(y0 + y1) / 2})`}>
      <rect x={x0} y={y0} width={x1 - x0} height={y1 - y0} rx={30} fill="#ffffff" opacity={0.04} />
      <g clipPath={`url(#box${id})`}>{children}</g>
    </g>
  </g>
);

const EX: Record<string, IbuExpr> = {
  senyum: { open: 0.5, dx: 4, dy: 10, browL: 2, browR: 2, mouth: "smile", smile: 0.9 },
  lelah: { open: 0.62, dx: 0, dy: 4, browL: -2, browR: -2, mouth: "neutral" },
  waspada: { open: 0.95, dx: -22, dy: 0, browL: 9, browR: 9, mouth: "neutral" },
  takut: { open: 1.05, dx: 0, dy: 0, browL: 17, browR: 17, mouth: "open" },
  telepon: { open: 0.85, dx: -8, dy: 4, browL: 6, browR: 6, mouth: "neutral", talk: 0.5 },
  menangis: { open: 0.55, dx: 0, dy: 8, browL: 14, browR: 14, mouth: "open", tear: true },
};

export const IbuSheet: React.FC = () => (
  <SheetFrame title="IBU" sub="Desain karakter HD · daster bunga, kuncir berpita merah, ibu muda yang kurang tidur" accent="#7ad6c8">
    <g transform="translate(540 190) scale(0.76) translate(-540 -400)">
      <Ibu e={EX.lelah} id="main" pose="baby" baby="tidur" />
    </g>
    <Lb x={540} y={1560} t="Tampak depan · menggendong bayi" />
    {(
      [
        ["senyum", "Senyum (mengayun)", 1260, 430, 0],
        ["waspada", "Waspada · 3/4", 1720, 430, -0.5],
        ["takut", "Ketakutan", 2180, 430, 0],
        ["telepon", "Bicara di telepon", 1260, 1010, 0.3],
        ["lelah", "Lelah", 1720, 1010, 0],
        ["menangis", "Menangis", 2180, 1010, 0],
      ] as [string, string, number, number, number][]
    ).map(([k, l, x, y, tn]) => (
      <g key={k}>
        <Box x={x} y={y} s={0.66} y0={390} y1={1150} id={`ix${k}`}>
          <IbuHairBack turn={tn} />
          <IbuTorso id={`ix${k}`} />
          <IbuPonytail turn={tn} />
          <IbuHead e={EX[k]} id={`ix${k}`} turn={tn} />
        </Box>
        <Lb x={x} y={y + 300} t={l} />
      </g>
    ))}
    <g transform="translate(1110 1390)">
      {(
        [
          ["#eeb08a", "Kulit"],
          ["#d4876c", "Bayangan"],
          ["#1a1016", "Rambut"],
          ["#2f8a84", "Daster"],
          ["#52b4a8", "Daster terang"],
          ["#c8343a", "Ikat rambut"],
          ["#f4efe2", "Renda"],
        ] as [string, string][]
      ).map(([c, n], i) => (
        <g key={c} transform={`translate(${i * 175} 0)`}>
          <rect width={120} height={90} rx={14} fill={c} stroke="#f0e4d4" strokeOpacity={0.35} strokeWidth={2} />
          <text x={60} y={124} textAnchor="middle" fontFamily="Playfair Display" fontSize={20} fill="#e8d8c4">
            {n}
          </text>
        </g>
      ))}
    </g>
  </SheetFrame>
);

export const TanganSheet: React.FC = () => (
  <SheetFrame title="TANGAN" sub="Lembar pose tangan · dipakai di setiap aksi penting" accent="#f2c46a">
    {(
      [
        ["grip", "Menggenggam (ayunan, grendel)", 0],
        ["pinch", "Menjepit (menyibak tirai)", 0],
        ["open", "Terbuka (meraih bayi)", 0],
        ["cradle", "Menopang (menggendong)", 0],
        ["hold", "Memegang ponsel", 0],
        ["point", "Menunjuk / menggeser layar", 0],
        ["relax", "Santai", 0],
      ] as [HandPose, string, number][]
    ).map(([p, l], i) => {
      const x = 260 + (i % 4) * 560;
      const y = 560 + Math.floor(i / 4) * 640;
      return (
        <g key={p}>
          <circle cx={x} cy={y - 110} r={230} fill="#ffffff" opacity={0.04} />
          <Hand pose={p} side="R" x={x - 90} y={y + 20} s={1.9} />
          <Hand pose={p} side="L" x={x + 150} y={y + 10} s={1.0} rot={-10} />
          <Lb x={x} y={y + 120} t={l} />
        </g>
      );
    })}
    <g>
      <circle cx={1940} cy={1090} r={230} fill="#ffffff" opacity={0.04} />
      <g transform="translate(1940 1110) scale(0.62) translate(-700 -1180)">
        <ArmHD sx={560} sy={1480} hx={760} hy={1000} bend={1} pose="grip" side="R" handRot={0} th={1.2} hs={1.25} />
        <rect x={620} y={850} width={300} height={34} rx={10} fill="#6a4426" stroke="#1e120a" strokeWidth={4} />
      </g>
      <Lb x={1940} y={1450} t="Lengan dua ruas + lengan daster" />
    </g>
  </SheetFrame>
);

export const TampakSampingSheet: React.FC = () => (
  <SheetFrame title="TAMPAK SAMPING & 3/4" sub="Ibu menoleh · siklus lari badan penuh · kuyang terbang menyamping" accent="#ff8a6a">
    {[0, -0.5, 0.5].map((tn, i) => (
      <g key={i}>
        <Box x={220 + i * 330} y={480} s={0.42} y0={380} y1={1160} id={`turn${i}`}>
          <IbuHairBack turn={tn} />
          <IbuTorso id={`turn${i}`} />
          <IbuPonytail turn={tn} />
          <IbuHead e={{ ...EX.lelah, dx: tn * 30 }} id={`turn${i}`} turn={tn} />
        </Box>
        <Lb x={220 + i * 330} y={720} t={["Depan", "3/4 kanan", "3/4 kiri"][i]} />
      </g>
    ))}
    <Box x={1210} y={480} s={0.42} y0={380} y1={1160} id="prof" x0={300} x1={900}>
      <path d="M560 930 L640 930 L660 1160 L540 1160Z" fill="url(#ib_neck)" stroke={IB.line} strokeWidth={4} />
      <path d="M440 1140 C500 1110 640 1110 720 1150 L760 1160 L420 1160Z" fill="url(#ib_dress)" />
      <IbuProfile e={EX.takut} id="prof" flow={0.3} />
    </Box>
    <Lb x={1210} y={720} t="Samping" />
    {[0, 1.2, 2.4, 3.6].map((p, i) => (
      <g key={i} transform={`translate(${170 + i * 300} 1010) scale(0.22) translate(-600 -1700)`}>
        <IbuRunSide p={p} id={`run${i}`} />
      </g>
    ))}
    <Lb x={620} y={1560} t="Siklus lari · mendekap bayi" />
    <g transform="translate(1900 900) scale(0.62) translate(-460 -900)">
      <KuyangSide t={8} id="side" />
    </g>
    <Lb x={1880} y={1560} t="Kuyang tampak samping · terbang" />
  </SheetFrame>
);
