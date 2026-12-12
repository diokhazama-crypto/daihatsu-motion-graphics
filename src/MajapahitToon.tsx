import React from "react";
import {
  AbsoluteFill,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  Easing,
} from "remotion";

/**
 * Kartun 2D Majapahit - digambar 100% dengan SVG + kode (tanpa AI video).
 * 1080x1920, 30 fps. Kamera push-in pelan, cahaya berkabut, grain film.
 */

const INK = "#1b1020";
const SKIN = "#e9a77d";
const SKIN_SHADE = "#c9805f";
const HAIR = "#0d0a18";
const RED = "#b3202c";
const RED_DARK = "#7d1220";
const GOLD = "#e8b64a";
const BRICK = "#b4503c";
const BRICK_DARK = "#7b2f33";

const sw = (n: number) => ({ stroke: INK, strokeWidth: n, strokeLinejoin: "round" as const });

/* ---------- Gapura candi bentar (belah dua, bata merah bertingkat) ---------- */
const GapuraHalf: React.FC<{ flip?: boolean }> = ({ flip }) => {
  // titik tangga dari bawah ke atas, sisi luar -> dalam
  const steps = [
    [0, 1000, 330, 1000],
    [0, 940, 320, 940],
    [10, 880, 300, 880],
    [20, 800, 280, 800],
    [30, 720, 260, 720],
    [40, 650, 235, 650],
    [55, 590, 215, 590],
    [70, 540, 195, 540],
    [85, 495, 175, 495],
    [100, 460, 155, 460],
  ];
  return (
    <g transform={flip ? "translate(1080,0) scale(-1,1)" : undefined}>
      {steps.map(([x1, y, x2], i) => {
        const next = steps[i + 1];
        const top = next ? next[1] : 430;
        return (
          <g key={i}>
            <rect x={x1} y={top} width={x2 - x1} height={y - top} fill={i % 2 ? BRICK : "#c2604a"} {...sw(4)} />
            <rect x={x1} y={top} width={x2 - x1} height={10} fill="#e08566" opacity={0.7} />
            {/* garis bata */}
            {Array.from({ length: Math.floor((y - top) / 26) }).map((_, r) => (
              <line key={r} x1={x1} x2={x2} y1={top + 26 * (r + 1)} y2={top + 26 * (r + 1)} stroke={BRICK_DARK} strokeWidth={2} opacity={0.5} />
            ))}
          </g>
        );
      })}
      {/* ukiran kala di tengah */}
      <circle cx={210} cy={560} r={26} fill={BRICK_DARK} {...sw(3)} />
      <circle cx={210} cy={560} r={10} fill={GOLD} opacity={0.8} />
    </g>
  );
};

/* ---------- Karakter penjaga karikatur ---------- */
const Guard: React.FC<{ x: number; y: number; s: number; flip?: boolean; color: string }> = ({ x, y, s, flip, color }) => (
  <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
    {/* tombak */}
    <line x1={95} y1={-60} x2={95} y2={420} stroke={INK} strokeWidth={9} />
    <polygon points="95,-130 82,-50 108,-50" fill="#d9d9e8" {...sw(5)} />
    <rect x={-70} y={120} width={150} height={300} rx={40} fill={color} {...sw(6)} />
    {/* kepala */}
    <ellipse cx={5} cy={20} rx={78} ry={92} fill={SKIN} {...sw(6)} />
    {/* ikat kepala */}
    <path d="M-72 -20 Q5 -90 82 -20 L82 -2 Q5 -62 -72 -2 Z" fill={RED_DARK} {...sw(5)} />
    <circle cx={5} cy={-62} r={16} fill={GOLD} {...sw(4)} />
    {/* alis tebal */}
    <path d="M-45 10 L-8 22" stroke={INK} strokeWidth={11} strokeLinecap="round" />
    <path d="M55 10 L18 22" stroke={INK} strokeWidth={11} strokeLinecap="round" />
    <circle cx={-25} cy={34} r={9} fill="#fff" {...sw(4)} />
    <circle cx={35} cy={34} r={9} fill="#fff" {...sw(4)} />
    <circle cx={-22} cy={36} r={4} fill={INK} />
    <circle cx={38} cy={36} r={4} fill={INK} />
    {/* hidung besar */}
    <path d="M5 30 Q-22 82 8 90 Q38 86 14 30" fill={SKIN_SHADE} {...sw(5)} />
    {/* kumis */}
    <path d="M-62 100 Q-20 74 5 104 Q30 74 72 100 Q30 120 5 110 Q-20 120 -62 100Z" fill={INK} />
  </g>
);

/* ---------- Tokoh utama ---------- */
const Princess: React.FC<{ frame: number }> = ({ frame }) => {
  const turn = interpolate(frame, [35, 85], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.inOut(Easing.cubic),
  });
  const faceDx = turn * 22; // fitur wajah bergeser saat menoleh
  const pupilDx = -6 + turn * 15;
  const breathe = Math.sin(frame / 14) * 4;
  const sway = Math.sin(frame / 18) * 10;
  // kedip
  const bf = frame % 90;
  const blink = bf > 84 ? Math.abs(bf - 87) / 3 : 1; // 0..1 tinggi mata
  const eyeH = 20 * Math.min(1, Math.max(0.08, blink));

  return (
    <g transform={`translate(0,${breathe})`}>
      {/* rambut belakang, panjang bergoyang */}
      <path
        d={`M400 760 C380 600 700 600 690 760 C720 1000 ${735 + sway} 1300 ${700 + sway} 1700
            L ${420 + sway} 1700 C ${350 + sway} 1300 380 1000 400 760Z`}
        fill={HAIR}
        {...sw(6)}
      />
      {/* leher */}
      <path d="M485 1000 L485 1130 Q540 1170 595 1130 L595 1000Z" fill={SKIN_SHADE} {...sw(6)} />
      {/* bahu & dada */}
      <path d="M250 1260 Q300 1150 485 1125 Q540 1165 595 1125 Q780 1150 830 1260 L850 1400 L230 1400Z" fill={SKIN} {...sw(6)} />
      <path d="M440 1150 Q540 1200 640 1150" fill="none" stroke={SKIN_SHADE} strokeWidth={8} opacity={0.6} />
      {/* kemben batik */}
      <path d="M245 1300 Q540 1270 835 1300 L880 1920 L200 1920Z" fill={RED} {...sw(7)} />
      <path d="M245 1300 Q540 1270 835 1300 L845 1340 Q540 1310 235 1340Z" fill={RED_DARK} {...sw(5)} />
      <clipPath id="kemben">
        <path d="M245 1300 Q540 1270 835 1300 L880 1920 L200 1920Z" />
      </clipPath>
      <g clipPath="url(#kemben)">
        {Array.from({ length: 6 }).map((_, r) =>
          Array.from({ length: 6 }).map((__, c) => {
            const cx = 270 + c * 110 + (r % 2) * 55;
            const cy = 1380 + r * 95;
            return (
              <g key={`${r}-${c}`} transform={`translate(${cx},${cy})`}>
                <circle r={22} fill="none" stroke={GOLD} strokeWidth={5} />
                <circle r={7} fill={GOLD} />
                <path d="M-40 0 Q-28 -30 0 -32 M40 0 Q28 30 0 32" fill="none" stroke={GOLD} strokeWidth={4} />
              </g>
            );
          })
        )}
      </g>
      {/* sabuk emas */}
      <path d="M215 1650 Q540 1620 865 1650 L870 1730 Q540 1700 210 1730Z" fill={GOLD} {...sw(6)} />
      <circle cx={540} cy={1675} r={36} fill="#f6d27a" {...sw(5)} />
      <circle cx={540} cy={1675} r={14} fill={RED_DARK} />

      {/* telinga + anting */}
      <ellipse cx={402} cy={900} rx={22} ry={34} fill={SKIN_SHADE} {...sw(5)} />
      <ellipse cx={678} cy={900} rx={22} ry={34} fill={SKIN_SHADE} {...sw(5)} />
      <circle cx={402} cy={950} r={20} fill={GOLD} {...sw(4)} />
      <circle cx={678} cy={950} r={20} fill={GOLD} {...sw(4)} />

      {/* wajah */}
      <path d="M415 820 Q415 1060 540 1085 Q665 1060 665 820 Q665 700 540 700 Q415 700 415 820Z" fill={SKIN} {...sw(6)} />
      <g transform={`translate(${faceDx},0)`}>
        {/* blush */}
        <ellipse cx={470} cy={965} rx={38} ry={18} fill="#e8736e" opacity={0.45} />
        <ellipse cx={610} cy={965} rx={38} ry={18} fill="#e8736e" opacity={0.45} />
        {/* alis */}
        <path d="M455 835 Q490 815 525 833" stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />
        <path d="M555 833 Q590 815 625 835" stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />
        {/* mata */}
        {[490, 590].map((cx, i) => (
          <g key={i}>
            <ellipse cx={cx} cy={885} rx={36} ry={eyeH} fill="#f8f1ea" {...sw(5)} />
            <clipPath id={`eye${i}`}>
              <ellipse cx={cx} cy={885} rx={36} ry={eyeH} />
            </clipPath>
            <g clipPath={`url(#eye${i})`}>
              <circle cx={cx + pupilDx} cy={888} r={19} fill="#2a1a14" />
              <circle cx={cx + pupilDx + 6} cy={880} r={5} fill="#fff" />
            </g>
            {/* kelopak berat ala referensi */}
            <path d={`M${cx - 42} 880 Q${cx} ${862 - (20 - eyeH) * -1} ${cx + 42} 880`} stroke={INK} strokeWidth={9} fill="none" strokeLinecap="round" />
            <path d={`M${cx + (i ? 36 : -36)} 885 l${i ? 14 : -14} -9`} stroke={INK} strokeWidth={6} strokeLinecap="round" />
          </g>
        ))}
        {/* hidung */}
        <path d="M540 905 Q528 955 545 960" stroke={SKIN_SHADE} strokeWidth={6} fill="none" strokeLinecap="round" />
        {/* bibir merah */}
        <path d="M498 1015 Q520 1000 540 1010 Q560 1000 582 1015 Q560 1048 540 1048 Q520 1048 498 1015Z" fill="#c4202f" {...sw(5)} />
        <path d="M508 1019 Q540 1030 572 1019" stroke="#ff8e86" strokeWidth={4} fill="none" opacity={0.7} />
      </g>

      {/* poni lurus */}
      <path
        d={`M400 830 C395 700 450 650 540 650 C630 650 685 700 680 830
            L ${668 + faceDx * 0.3} 800 L ${640} 770 L ${600} 800 L ${560} 765 L ${520} 800 L ${480} 770 L ${440} 805 L ${412} 790Z`}
        fill={HAIR}
        {...sw(6)}
      />
      <path d="M470 700 Q540 680 610 700" stroke="#3a3560" strokeWidth={7} fill="none" opacity={0.8} />
      {/* rambut samping depan */}
      <path d={`M400 800 C385 950 395 1150 ${415 + sway * 0.5} 1400 L 445 1330 Q 432 1380 415 1400 C 440 1150 440 950 430 810Z`} fill={HAIR} {...sw(5)} />
      <path d={`M680 800 C695 950 685 1150 ${665 + sway * 0.5} 1400 L 635 1330 Q 648 1380 665 1400 C 640 1150 640 950 650 810Z`} fill={HAIR} {...sw(5)} />
      {/* hiasan sanggul bunga emas di rambut */}
      <g transform="translate(640,720)">
        {[0, 72, 144, 216, 288].map((a) => (
          <ellipse key={a} rx={10} ry={22} cy={-20} fill={GOLD} {...sw(3)} transform={`rotate(${a})`} />
        ))}
        <circle r={9} fill={RED} {...sw(3)} />
      </g>
    </g>
  );
};

/* ---------- Adegan ---------- */
export const MajapahitToon: React.FC = () => {
  const frame = useCurrentFrame();

  // kamera: push-in pelan menuju wajah + sedikit geser
  const zoom = interpolate(frame, [0, 149], [1.0, 1.16]);
  const camX = interpolate(frame, [0, 149], [0, -22]);
  const camY = interpolate(frame, [0, 149], [0, 30]);

  const flame = (seed: number) => 1 + Math.sin(frame / 3 + seed) * 0.12 + Math.sin(frame / 1.7 + seed * 2) * 0.06;
  const rayOpacity = 0.28 + Math.sin(frame / 25) * 0.08;
  const mist1 = (frame * 1.2) % 1400;
  const mist2 = (frame * 0.7) % 1400;
  const fadeIn = interpolate(frame, [0, 12], [1, 0], { extrapolateRight: "clamp" });

  const grainX = (frame * 137) % 400;
  const grainY = (frame * 71) % 400;

  return (
    <AbsoluteFill style={{ backgroundColor: "#16122e" }}>
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#3b3a86" />
            <stop offset="0.55" stopColor="#6d62b0" />
            <stop offset="1" stopColor="#3a2250" />
          </linearGradient>
          <linearGradient id="ray" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#fff0c0" stopOpacity="0.9" />
            <stop offset="1" stopColor="#fff0c0" stopOpacity="0" />
          </linearGradient>
          <radialGradient id="door" cx="0.5" cy="0.5" r="0.6">
            <stop offset="0" stopColor="#fff6d0" />
            <stop offset="1" stopColor="#f0a060" />
          </radialGradient>
          <radialGradient id="vig" cx="0.5" cy="0.45" r="0.75">
            <stop offset="0.55" stopColor="#000" stopOpacity="0" />
            <stop offset="1" stopColor="#0a0414" stopOpacity="0.75" />
          </radialGradient>
          <linearGradient id="mist" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#c9c4f0" stopOpacity="0" />
            <stop offset="0.5" stopColor="#c9c4f0" stopOpacity="0.5" />
            <stop offset="1" stopColor="#c9c4f0" stopOpacity="0" />
          </linearGradient>
          <filter id="blurBG"><feGaussianBlur stdDeviation="5" /></filter>
          <filter id="blurFar"><feGaussianBlur stdDeviation="2.5" /></filter>
        </defs>

        <g transform={`translate(540 1000) scale(${zoom}) translate(${-540 + camX} ${-1000 + camY})`}>
          {/* langit / latar */}
          <rect x={-200} y={-200} width={1480} height={2400} fill="url(#sky)" />

          {/* pohon siluet jauh */}
          <g filter="url(#blurFar)" opacity={0.75}>
            {[60, 190, 330, 760, 880, 1010].map((x, i) => (
              <g key={x}>
                <rect x={x - 12} y={560} width={24} height={300} fill="#2a2150" />
                <ellipse cx={x} cy={540 - (i % 3) * 30} rx={120} ry={95} fill="#33407a" />
                <ellipse cx={x + 40} cy={480 - (i % 2) * 30} rx={90} ry={70} fill="#40508f" />
              </g>
            ))}
          </g>

          {/* gapura candi bentar */}
          <g filter="url(#blurBG)" transform="translate(0,150)">
            <rect x={330} y={460} width={420} height={560} fill="url(#door)" />
            <GapuraHalf />
            <GapuraHalf flip />
            {/* tangga menuju pintu */}
            {Array.from({ length: 7 }).map((_, i) => (
              <rect key={i} x={330 - i * 8} y={820 + i * 28} width={420 + i * 16} height={28} fill={i % 2 ? "#a3817f" : "#bd9a95"} stroke={INK} strokeWidth={3} />
            ))}
          </g>

          {/* penjaga karikatur (blur ringan, di belakang) */}
          <g filter="url(#blurFar)">
            <Guard x={210} y={1010} s={1.0} color="#6b2a4a" />
            <Guard x={870} y={1010} s={1.0} flip color="#2c4a6b" />
          </g>

          {/* tiang pendopo kiri & kanan + balok atap */}
          <g>
            <rect x={-50} y={-100} width={90} height={2200} fill="#8c1f2c" {...sw(6)} />
            <rect x={1040} y={-100} width={90} height={2200} fill="#8c1f2c" {...sw(6)} />
            {Array.from({ length: 12 }).map((_, i) => (
              <g key={i}>
                <path d={`M-10 ${100 + i * 150} q35 -30 70 0 q-35 30 -70 0Z`} fill={GOLD} opacity={0.75} />
                <path d={`M1010 ${100 + i * 150} q35 -30 70 0 q-35 30 -70 0Z`} fill={GOLD} opacity={0.75} />
              </g>
            ))}
            <rect x={-30} y={-80} width={1140} height={170} fill="#5b1424" {...sw(6)} />
            <path d="M-30 90 Q540 150 1110 90" stroke={GOLD} strokeWidth={10} fill="none" />
            {Array.from({ length: 14 }).map((_, i) => (
              <circle key={i} cx={30 + i * 80} cy={30 + Math.sin(i) * 6} r={14} fill={GOLD} opacity={0.8} />
            ))}
          </g>

          {/* pelita kiri-kanan */}
          {[
            { x: 140, seed: 0 },
            { x: 940, seed: 2 },
          ].map(({ x, seed }) => (
            <g key={x} transform={`translate(${x},1560)`}>
              <rect x={-8} y={0} width={16} height={360} fill="#4a2a18" {...sw(5)} />
              <path d="M-50 0 Q0 60 50 0 Z" fill={GOLD} {...sw(5)} />
              <g transform={`scale(${flame(seed)}) translate(0,0)`}>
                <ellipse cx={0} cy={-30} rx={55} ry={75} fill="#ffb84a" opacity={0.25} />
                <path d="M0 -75 Q28 -30 0 0 Q-28 -30 0 -75Z" fill="#ff9a2e" {...sw(4)} />
                <path d="M0 -50 Q12 -26 0 -6 Q-12 -26 0 -50Z" fill="#fff1a0" />
              </g>
            </g>
          ))}

          {/* sinar cahaya dari atas */}
          <g opacity={rayOpacity} style={{ mixBlendMode: "screen" }}>
            <polygon points="150,0 330,0 600,1700 260,1700" fill="url(#ray)" />
            <polygon points="400,0 520,0 900,1700 640,1700" fill="url(#ray)" />
            <polygon points="720,0 800,0 1100,1500 940,1500" fill="url(#ray)" />
          </g>

          {/* kabut berjalan */}
          <g opacity={0.8}>
            <rect x={-1400 + mist1} y={1050} width={2800} height={260} fill="url(#mist)" />
            <rect x={-1400 + mist2 * 1.0} y={1450} width={2800} height={300} fill="url(#mist)" />
          </g>

          {/* tokoh utama */}
          <Princess frame={frame} />
        </g>

        <rect width={1080} height={1920} fill="url(#vig)" />
        <rect width={1080} height={1920} fill="#0b0618" opacity={fadeIn} />
      </svg>

      {/* grain film */}
      <AbsoluteFill style={{ opacity: 0.16, mixBlendMode: "overlay", overflow: "hidden" }}>
        <Img
          src={staticFile("grain.png")}
          style={{ position: "absolute", left: -grainX, top: -grainY, width: 2400, height: 2400, objectFit: "cover" }}
        />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
