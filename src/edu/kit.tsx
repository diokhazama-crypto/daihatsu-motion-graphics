// Perangkat bersama video edukasi: waktu, easing, warna, tipografi, wajah ilustrasi.
import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/montserrat/900.css";
import "@fontsource/playfair-display/600-italic.css";
import "@fontsource/playfair-display/700-italic.css";
import React from "react";
import { Easing, interpolate, random, spring } from "remotion";
import data from "../edu.json";

export const FPS = data.fps;
export const EV = data.ev as Record<string, number>;
export const SANS = "Montserrat, Arial, sans-serif";
export const SERIF = "'Playfair Display', Georgia, serif";

export const C = {
  ink: "#140F1C",
  ink2: "#231A31",
  cream: "#FFF5EE",
  peach: "#FFB49A",
  rose: "#FF7E95",
  mint: "#7FE3CF",
  lav: "#B9A7FF",
  gold: "#F7D58B",
  red: "#FF3B4E",
  skin1: "#FFDCC8",
  skin2: "#F0AF92",
  dead: "#C9BFB8",
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const E = {
  out: Easing.out(Easing.cubic),
  out5: Easing.out(Easing.poly(5)),
  io: Easing.inOut(Easing.cubic),
  in: Easing.in(Easing.cubic),
  back: Easing.out(Easing.back(1.7)),
};

/** interpolasi waktu (detik) dengan clamp */
export const ip = (t: number, a: number[], b: number[], ease = E.out) =>
  interpolate(t, a, b, { ...clamp, easing: ease });

/** pegas mulai di t0 (detik) */
export const spr = (t: number, t0: number, damping = 12, stiffness = 140, mass = 0.7) =>
  t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config: { damping, stiffness, mass } });

export const rnd = (k: string | number) => random(`edu-${k}`);

/** grup SVG yang "pop" (skala pegas + fade) */
export const Pop: React.FC<{
  t: number; t0: number; x?: number; y?: number; rot?: number; damping?: number; children: React.ReactNode;
}> = ({ t, t0, x = 0, y = 0, rot = 0, damping = 11, children }) => {
  const s = spr(t, t0, damping, 170);
  if (s <= 0.001) return null;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot * (1 - s)}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      {children}
    </g>
  );
};

/** label pil */
export const Chip: React.FC<{
  t: number; t0: number; x: number; y: number; text: string; color?: string; fg?: string; size?: number; icon?: React.ReactNode;
}> = ({ t, t0, x, y, text, color = C.peach, fg = C.ink, size = 34, icon }) => {
  const w = text.length * size * 0.74 + size * 1.5 + (icon ? size * 1.5 : 0);
  const h = size * 1.9;
  return (
    <Pop t={t} t0={t0} x={x} y={y} rot={-8}>
      <rect x={-w / 2 + 4} y={-h / 2 + 8} width={w} height={h} rx={h / 2} fill="#000" opacity={0.3} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={color} />
      {icon ? <g transform={`translate(${-w / 2 + size * 1.25} 0)`}>{icon}</g> : null}
      <text
        x={icon ? size * 0.75 : 0}
        y={size * 0.36}
        textAnchor="middle"
        fontFamily={SANS}
        fontWeight={800}
        fontSize={size}
        fill={fg}
        letterSpacing={1}
      >
        {text}
      </text>
    </Pop>
  );
};

/** Judul adegan: kicker + headline, kata masuk dari balik masker satu per satu */
export type Seg = string | { i: string };
export const Title: React.FC<{ t: number; t0: number; kicker: string; lines: Seg[][]; color?: string; top?: number }> = ({
  t, t0, kicker, lines, color = C.peach, top = 290,
}) => {
  let k = 0;
  const kp = ip(t, [t0, t0 + 0.35], [0, 1]);
  return (
    <div style={{ position: "absolute", left: 72, right: 150, top }}>
      <div
        style={{
          display: "inline-flex", alignItems: "center", gap: 14,
          fontFamily: SANS, fontWeight: 800, fontSize: 28, letterSpacing: 6, color,
          opacity: kp, transform: `translateX(${(1 - kp) * -30}px)`,
        }}
      >
        <span style={{ width: 46 * kp, height: 4, background: color, borderRadius: 2, display: "inline-block" }} />
        {kicker}
      </div>
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", flexWrap: "wrap", gap: "0 20px", marginTop: li === 0 ? 14 : -4 }}>
          {ln.map((sg, si) => {
            const it = typeof sg !== "string";
            const txt = typeof sg === "string" ? sg : sg.i;
            return txt.split(" ").map((w, wi) => {
              const d = t0 + 0.12 + k++ * 0.06;
              const p = ip(t, [d, d + 0.5], [0, 1], E.out5);
              return (
                <span key={`${si}-${wi}`} style={{ overflow: "hidden", display: "inline-block", paddingBottom: 8 }}>
                  <span
                    style={{
                      display: "inline-block",
                      transform: `translateY(${(1 - p) * 105}%) rotate(${(1 - p) * 6}deg)`,
                      fontFamily: it ? SERIF : SANS,
                      fontStyle: it ? "italic" : "normal",
                      fontWeight: it ? 700 : 900,
                      fontSize: it ? 92 : 84,
                      lineHeight: 1.08,
                      letterSpacing: it ? 0 : -1.5,
                      color: it ? color : C.cream,
                      textShadow: "0 6px 30px rgba(0,0,0,0.35)",
                    }}
                  >
                    {w}
                  </span>
                </span>
              );
            });
          })}
        </div>
      ))}
    </div>
  );
};

/** Defs SVG bersama: gradien kulit, kaca, glow */
export const Defs: React.FC = () => (
  <defs>
    <radialGradient id="skin" cx="45%" cy="38%" r="70%">
      <stop offset="0" stopColor="#FFE6D6" />
      <stop offset="0.6" stopColor={C.skin1} />
      <stop offset="1" stopColor={C.skin2} />
    </radialGradient>
    <linearGradient id="epi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFD3BF" />
      <stop offset="1" stopColor="#F4A99A" />
    </linearGradient>
    <linearGradient id="derm" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#F49AA0" />
      <stop offset="1" stopColor="#C9667A" />
    </linearGradient>
    <radialGradient id="glass" cx="35%" cy="30%" r="75%">
      <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
      <stop offset="0.25" stopColor="#fff" stopOpacity="0.25" />
      <stop offset="1" stopColor="#fff" stopOpacity="0.05" />
    </radialGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stopColor="#fff" stopOpacity="0.9" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#ffffff" stopOpacity="0.16" />
      <stop offset="1" stopColor="#ffffff" stopOpacity="0.05" />
    </linearGradient>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="14" />
    </filter>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="18" stdDeviation="18" floodColor="#000" floodOpacity="0.35" />
    </filter>
  </defs>
);

/** Kartu kaca (glassmorphism) */
export const Glass: React.FC<{ x: number; y: number; w: number; h: number; r?: number; o?: number; stroke?: string }> = ({
  x, y, w, h, r = 36, o = 1, stroke = "rgba(255,255,255,0.22)",
}) => (
  <g opacity={o}>
    <rect x={x} y={y + 14} width={w} height={h} rx={r} fill="#000" opacity={0.22} filter="url(#soft)" />
    <rect x={x} y={y} width={w} height={h} rx={r} fill="url(#card)" stroke={stroke} strokeWidth={2} />
    <rect x={x + 2} y={y + 2} width={w - 4} height={h * 0.4} rx={r - 2} fill="#fff" opacity={0.04} />
  </g>
);

/** Heksagon molekul */
export const Hex: React.FC<{ r: number; color: string; rot?: number; sw?: number; fill?: string }> = ({
  r, color, rot = 0, sw = 5, fill = "none",
}) => {
  const pts = Array.from({ length: 6 }, (_, i) => {
    const a = (Math.PI / 3) * i + (rot * Math.PI) / 180;
    return `${(Math.cos(a) * r).toFixed(1)},${(Math.sin(a) * r).toFixed(1)}`;
  }).join(" ");
  return <polygon points={pts} fill={fill} stroke={color} strokeWidth={sw} strokeLinejoin="round" />;
};

/** Molekul kecil: heksagon + atom */
export const Molecule: React.FC<{ r: number; color: string; rot: number; big?: boolean }> = ({ r, color, rot, big }) => (
  <g>
    <circle r={r * 1.7} fill={color} opacity={0.18} />
    <Hex r={r} color={color} rot={rot} sw={r * 0.16} fill={`${color}33`} />
    {big ? <g transform={`translate(${r * 1.6} ${-r * 0.4})`}><Hex r={r * 0.8} color={color} rot={rot + 30} sw={r * 0.14} /></g> : null}
    {[0, 2, 4].map((i) => {
      const a = (Math.PI / 3) * i + (rot * Math.PI) / 180;
      return (
        <g key={i}>
          <line x1={Math.cos(a) * r} y1={Math.sin(a) * r} x2={Math.cos(a) * r * 1.6} y2={Math.sin(a) * r * 1.6} stroke={color} strokeWidth={r * 0.12} />
          <circle cx={Math.cos(a) * r * 1.65} cy={Math.sin(a) * r * 1.65} r={r * 0.22} fill={i === 0 ? "#fff" : color} />
        </g>
      );
    })}
  </g>
);

/** Wajah ilustrasi (pusat 0,0, tinggi ~600 pada skala 1) */
export const Face: React.FC<{ dull?: number; texture?: number; red?: number; band?: string; t: number }> = ({
  dull = 0, texture = 0, red = 0, band = C.rose, t,
}) => {
  const breathe = Math.sin(t * 2.2) * 3;
  const bumps = Array.from({ length: 34 }, (_, i) => {
    const a = rnd(`ba${i}`) * Math.PI * 2;
    const rr = Math.sqrt(rnd(`br${i}`));
    return { x: Math.cos(a) * rr * 150, y: Math.sin(a) * rr * 170 + 10, r: 4 + rnd(`bs${i}`) * 6, d: rnd(`bd${i}`) };
  }).filter((b) => !(Math.abs(b.y + 15) < 30 && Math.abs(Math.abs(b.x) - 70) < 50));
  return (
    <g transform={`translate(0 ${breathe})`}>
      {/* rambut belakang */}
      <ellipse cx={0} cy={-30} rx={235} ry={270} fill="#3B2433" />
      {/* leher */}
      <path d="M-70 200 L-80 330 Q0 360 80 330 L70 200 Z" fill={C.skin2} />
      <g style={{ filter: `saturate(${1 - dull * 0.75}) brightness(${1 - dull * 0.22}) contrast(${1 - dull * 0.15})` }}>
        <ellipse cx={0} cy={0} rx={190} ry={240} fill="url(#skin)" />
        {/* kilau sehat */}
        <ellipse cx={-60} cy={-90} rx={70} ry={40} fill="#fff" opacity={0.28 * (1 - dull)} />
        <ellipse cx={95} cy={30} rx={28} ry={16} fill="#fff" opacity={0.22 * (1 - dull)} />
        {/* blush */}
        <ellipse cx={-105} cy={60} rx={48} ry={26} fill={C.rose} opacity={0.3 + red * 0.45} />
        <ellipse cx={105} cy={60} rx={48} ry={26} fill={C.rose} opacity={0.3 + red * 0.45} />
        {red > 0 ? <ellipse cx={0} cy={40} rx={160} ry={130} fill={C.red} opacity={red * 0.22} filter="url(#soft)" /> : null}
        {/* tekstur */}
        {bumps.map((b, i) => {
          const p = ip(texture, [b.d * 0.6, b.d * 0.6 + 0.4], [0, 1]);
          return p > 0 ? (
            <g key={i} transform={`translate(${b.x} ${b.y}) scale(${p})`}>
              <circle r={b.r} fill="#C98F78" opacity={0.55} />
              <circle cx={-b.r * 0.3} cy={-b.r * 0.3} r={b.r * 0.35} fill="#fff" opacity={0.35} />
            </g>
          ) : null;
        })}
        {/* abu-abu kusam */}
        <ellipse cx={0} cy={0} rx={190} ry={240} fill="#7B7480" opacity={dull * 0.28} />
      </g>
      {/* mata tertutup + bulu mata */}
      {[-1, 1].map((s) => (
        <g key={s} transform={`translate(${s * 72} -20)`}>
          <path d="M-36 0 Q0 22 36 0" fill="none" stroke="#3B2433" strokeWidth={7} strokeLinecap="round" />
          {[-24, -8, 8, 24].map((x) => (
            <line key={x} x1={x} y1={9} x2={x * 1.15} y2={22} stroke="#3B2433" strokeWidth={4} strokeLinecap="round" />
          ))}
          <path d="M-40 -52 Q0 -70 40 -54" fill="none" stroke="#5A3A47" strokeWidth={9} strokeLinecap="round" />
        </g>
      ))}
      <path d="M-6 30 Q-18 80 4 88" fill="none" stroke="#D48C76" strokeWidth={6} strokeLinecap="round" />
      <path d="M-46 140 Q0 172 46 140 Q0 152 -46 140 Z" fill="#E0747C" stroke="#C85F69" strokeWidth={4} strokeLinejoin="round" />
      {/* poni + bando spa */}
      <path d="M-200 -60 Q-180 -250 0 -262 Q180 -250 200 -60 Q150 -190 0 -200 Q-150 -190 -200 -60 Z" fill="#3B2433" />
      <path d="M-205 -110 Q0 -240 205 -110" fill="none" stroke={band} strokeWidth={34} strokeLinecap="round" />
      <path d="M-205 -110 Q0 -240 205 -110" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.35} />
    </g>
  );
};

/** ikon centang yang tergambar */
export const Check: React.FC<{ p: number; size?: number; color?: string }> = ({ p, size = 40, color = C.ink }) => (
  <path
    d={`M${-size * 0.5} 0 L${-size * 0.12} ${size * 0.38} L${size * 0.55} ${-size * 0.4}`}
    fill="none"
    stroke={color}
    strokeWidth={size * 0.2}
    strokeLinecap="round"
    strokeLinejoin="round"
    strokeDasharray={size * 2}
    strokeDashoffset={size * 2 * (1 - p)}
  />
);
