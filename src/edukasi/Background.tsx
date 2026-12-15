import React from "react";

// Latar 2.5D: beberapa lapis datar yang bergeser beda kecepatan (parallax) + blur kedalaman.
// camX/camY = posisi kamera (px), zoom = dorongan kamera pelan.

const Layer: React.FC<{ depth: number; camX: number; camY: number; blur?: number; children: React.ReactNode }> = ({ depth, camX, camY, blur = 0, children }) => (
  <g transform={`translate(${-camX * depth},${-camY * depth})`} style={blur ? { filter: `blur(${blur}px)` } : undefined}>
    {children}
  </g>
);

export const Room: React.FC<{ camX: number; camY: number; tint: number; sun: number }> = ({ camX, camY, tint, sun }) => (
  <g>
    {/* dinding */}
    <defs>
      <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#FCEFE6" />
        <stop offset="1" stopColor="#F6DCCF" />
      </linearGradient>
      <linearGradient id="light" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#FFF6D8" stopOpacity={0.85} />
        <stop offset="1" stopColor="#FFF6D8" stopOpacity={0} />
      </linearGradient>
      <radialGradient id="vig" cx="0.5" cy="0.45" r="0.75">
        <stop offset="0.6" stopColor="#000" stopOpacity={0} />
        <stop offset="1" stopColor="#5B2A35" stopOpacity={0.22} />
      </radialGradient>
    </defs>
    <Layer depth={0.15} camX={camX} camY={camY} blur={2}>
      <rect x={-200} y={-200} width={1480} height={2320} fill="url(#wall)" />
      {/* ubin dinding kamar mandi */}
      <g opacity={0.5} stroke="#EBCBBB" strokeWidth={3}>
        {Array.from({ length: 16 }).map((_, i) => (
          <line key={`h${i}`} x1={-200} x2={1300} y1={1020 + i * 90} y2={1020 + i * 90} />
        ))}
        {Array.from({ length: 18 }).map((_, i) => (
          <line key={`v${i}`} y1={1020} y2={2200} x1={-200 + i * 90} x2={-200 + i * 90} />
        ))}
      </g>
      <rect x={-200} y={1000} width={1480} height={22} fill="#F0CDBD" />
      {/* jendela + cahaya */}
      <g transform="translate(760,260)">
        <rect x={0} y={0} width={360} height={470} rx={180} fill="#CFEAF2" stroke="#fff" strokeWidth={22} />
        <path d="M 180,0 L 180,470 M 0,250 L 360,250" stroke="#fff" strokeWidth={14} />
        <circle cx={250} cy={130} r={60} fill="#FFF3C4" opacity={0.9} />
      </g>
    </Layer>
    <polygon points="760,300 1120,300 600,1900 -100,1900" fill="url(#light)" opacity={0.35 + sun * 0.4} />
    <Layer depth={0.4} camX={camX} camY={camY} blur={1.2}>
      {/* cermin bulat */}
      <g transform="translate(150,420)">
        <circle r={190} fill="#F7D9C7" />
        <circle r={168} fill="#DDEFF4" />
        <path d="M -90,-80 L -20,-150 M -110,-20 L 10,-140" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.7} />
      </g>
      {/* rak + botol */}
      <g transform="translate(640,870)">
        <rect x={0} y={0} width={420} height={22} rx={8} fill="#E6B9A2" />
        <rect x={30} y={-120} width={58} height={120} rx={14} fill="#9FD6CF" />
        <rect x={44} y={-150} width={30} height={34} rx={6} fill="#6FB8AE" />
        <rect x={120} y={-90} width={80} height={90} rx={18} fill="#F7B6C3" />
        <rect x={228} y={-150} width={46} height={150} rx={20} fill="#FFE1A8" />
        <rect x={300} y={-70} width={90} height={70} rx={30} fill="#C9C1F0" />
      </g>
    </Layer>
    {/* tanaman depan (blur, kesan dekat kamera) */}
    <Layer depth={1.25} camX={camX} camY={camY} blur={7}>
      <g transform="translate(-40,1500)" opacity={0.95}>
        {[-40, -10, 20, 50].map((a, i) => (
          <ellipse key={i} cx={0} cy={-150} rx={45} ry={150} fill={i % 2 ? "#7DBF9A" : "#5FA882"} transform={`rotate(${a})`} />
        ))}
      </g>
    </Layer>
    <rect x={0} y={0} width={1080} height={1920} fill="#E7A9B8" opacity={tint * 0.25} />
    <rect x={0} y={0} width={1080} height={1920} fill="url(#vig)" />
  </g>
);

// Latar "papan edukasi": gradien lembut + bulatan bokeh + titik grid
export const Board: React.FC<{ camX: number; camY: number; hue: "pink" | "mint" | "sky" | "sun" }> = ({ camX, camY, hue }) => {
  const pal = {
    pink: ["#FFE9EF", "#FBD3DE", "#F6A9BD"],
    mint: ["#E8F8F2", "#CDEFE3", "#8FD3BB"],
    sky: ["#E9F4FF", "#CFE5FB", "#93C3EE"],
    sun: ["#FFF6E2", "#FFE6B5", "#F9C870"],
  }[hue];
  return (
    <g>
      <defs>
        <linearGradient id={`bd-${hue}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={pal[0]} />
          <stop offset="1" stopColor={pal[1]} />
        </linearGradient>
        <pattern id={`dots-${hue}`} width={46} height={46} patternUnits="userSpaceOnUse">
          <circle cx={23} cy={23} r={3} fill={pal[2]} opacity={0.35} />
        </pattern>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill={`url(#bd-${hue})`} />
      <Layer depth={0.2} camX={camX} camY={camY}>
        <rect x={-200} y={-200} width={1480} height={2320} fill={`url(#dots-${hue})`} />
      </Layer>
      <Layer depth={0.5} camX={camX} camY={camY} blur={18}>
        <circle cx={140} cy={380} r={170} fill={pal[2]} opacity={0.45} />
        <circle cx={980} cy={900} r={220} fill="#fff" opacity={0.6} />
        <circle cx={900} cy={250} r={110} fill={pal[2]} opacity={0.35} />
        <circle cx={120} cy={1350} r={200} fill="#fff" opacity={0.5} />
      </Layer>
    </g>
  );
};
