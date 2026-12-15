// Kit tema "sinematik cahaya matahari" untuk video "Udah Pakai Sunscreen, Kok Tetap Kusam & Flek?"
// Sengaja beda dari video eksfoliasi (kaca gelap) & cakey (stiker cerah): tipografi editorial serif,
// callout bergaya majalah, diagram berlapis, palet langit/matahari.
import "@fontsource/fraunces/700.css";
import "@fontsource/fraunces/900.css";
import "@fontsource/fraunces/700-italic.css";
import "@fontsource/fraunces/900-italic.css";
import "@fontsource/plus-jakarta-sans/500.css";
import "@fontsource/plus-jakarta-sans/700.css";
import "@fontsource/plus-jakarta-sans/800.css";
import React from "react";
import data from "../sun.json";
import { E, ip, rnd, spr } from "../edu/kit";

export { E, ip, rnd, spr };
export const EV = data.ev as Record<string, number>;
export const SANS = "'Plus Jakarta Sans', Arial, sans-serif";
export const SERIF = "Fraunces, Georgia, serif";

export const S = {
  night: "#15203B",
  night2: "#24345C",
  ink2: "#55627F",
  paper: "#FFF8EE",
  white: "#FFFFFF",
  sun: "#FFB627",
  sun2: "#FF7A1A",
  coral: "#FF5A5F",
  sky: "#7CC6FE",
  sky2: "#D5EEFF",
  uva: "#8A6BFF",
  uvb: "#FF8A2A",
  teal: "#16C2A0",
  mint: "#CFF7EA",
  cloud: "#E3E9F2",
  storm: "#7D8AA3",
  red: "#F2384A",
  skin1: "#F8D4BA",
  skin2: "#E7AA86",
  tan: "#CF8F6A",
  spot: "#8E5B3F",
  hair: "#2E1F1A",
};

export const SunDefs: React.FC = () => (
  <defs>
    <radialGradient id="sCore" cx="40%" cy="35%" r="70%">
      <stop offset="0" stopColor="#FFF4C2" />
      <stop offset="0.5" stopColor={S.sun} />
      <stop offset="1" stopColor={S.sun2} />
    </radialGradient>
    <radialGradient id="sGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stopColor="#FFD86B" stopOpacity="0.75" />
      <stop offset="0.45" stopColor="#FFB627" stopOpacity="0.25" />
      <stop offset="1" stopColor="#FFB627" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="sSkin" cx="45%" cy="35%" r="75%">
      <stop offset="0" stopColor="#FFE6D4" />
      <stop offset="0.65" stopColor={S.skin1} />
      <stop offset="1" stopColor={S.skin2} />
    </radialGradient>
    <linearGradient id="sTube" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor="#FFFFFF" />
      <stop offset="0.55" stopColor="#FFF6EA" />
      <stop offset="1" stopColor="#F1DFC8" />
    </linearGradient>
    <linearGradient id="sGlass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#E9F6FF" stopOpacity="0.55" />
      <stop offset="0.5" stopColor="#BFE3FF" stopOpacity="0.25" />
      <stop offset="1" stopColor="#E9F6FF" stopOpacity="0.5" />
    </linearGradient>
    <linearGradient id="sEpi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFD9C4" />
      <stop offset="1" stopColor="#F3B39A" />
    </linearGradient>
    <linearGradient id="sDerm" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#F7C2B4" />
      <stop offset="1" stopColor="#E99A8E" />
    </linearGradient>
    <linearGradient id="sShield" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#7DF0D6" stopOpacity="0.85" />
      <stop offset="1" stopColor="#16C2A0" stopOpacity="0.35" />
    </linearGradient>
    <filter id="sShadow" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="18" stdDeviation="18" floodColor="#15203B" floodOpacity="0.18" />
    </filter>
    <filter id="sBlur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="14" />
    </filter>
  </defs>
);

export const Stage3: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
    <SunDefs />
    {children}
  </svg>
);

// ------------------------------------------------------------------ tipografi editorial
export type Seg = string | { i: string };
/** kicker bernomor + garis, headline serif; kata {i} miring bergradasi matahari, tiap kata naik dari mask */
export const Title3: React.FC<{
  t: number; t0: number; kicker: string; lines: Seg[][]; dark?: boolean; size?: number; top?: number; accent?: string;
}> = ({ t, t0, kicker, lines, dark = false, size = 92, top = 290, accent }) => {
  const fg = dark ? S.paper : S.night;
  const kp = ip(t, [t0, t0 + 0.5], [0, 1]);
  let k = 0;
  return (
    <div style={{ position: "absolute", left: 76, right: 150, top }}>
      <div style={{ display: "flex", alignItems: "center", gap: 18, opacity: kp, transform: `translateX(${(1 - kp) * -30}px)` }}>
        <div style={{ width: 70 * kp, height: 4, background: accent ?? S.sun2, borderRadius: 2 }} />
        <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 26, letterSpacing: 7, color: accent ?? (dark ? S.sun : S.sun2) }}>{kicker}</div>
      </div>
      <div style={{ marginTop: 16 }}>
        {lines.map((ln, li) => (
          <div key={li} style={{ display: "flex", flexWrap: "wrap", gap: `0 ${size * 0.24}px`, lineHeight: 1.06 }}>
            {ln.map((sg, si) => {
              const it = typeof sg !== "string";
              const txt = typeof sg === "string" ? sg : sg.i;
              return txt.split(" ").map((wd0, wi) => {
                const wd = wd0.replace(/_/g, "\u00A0");
                const d = t0 + 0.12 + k++ * 0.07;
                const p = ip(t, [d, d + 0.55], [0, 1], E.out5);
                return (
                  <span key={`${si}-${wi}`} style={{ display: "inline-block", overflow: "hidden", paddingBottom: size * 0.12, marginBottom: -size * 0.12 }}>
                    <span
                      style={{
                        display: "inline-block", fontFamily: SERIF, fontWeight: it ? 700 : 900, fontStyle: it ? "italic" : "normal",
                        fontSize: size, letterSpacing: it ? 0 : -1.5, color: fg, transform: `translateY(${(1 - p) * 110}%) rotate(${(1 - p) * 6}deg)`,
                        ...(it
                          ? {
                              backgroundImage: `linear-gradient(100deg, ${S.sun} 0%, ${S.sun2} 55%, ${S.coral} 100%)`,
                              WebkitBackgroundClip: "text", backgroundClip: "text", color: "transparent",
                            }
                          : {}),
                      }}
                    >
                      {wd}
                    </span>
                  </span>
                );
              });
            })}
          </div>
        ))}
      </div>
    </div>
  );
};

/** callout majalah: titik berdenyut -> garis siku -> label bernomor */
export const Callout: React.FC<{
  t: number; t0: number; x: number; y: number; lx: number; ly: number; n?: string; text: string; color?: string; dark?: boolean; size?: number;
}> = ({ t, t0, x, y, lx, ly, n, text, color = S.sun2, dark = false, size = 30 }) => {
  if (t < t0) return null;
  const a = ip(t, [t0, t0 + 0.25], [0, 1]);
  const b = ip(t, [t0 + 0.15, t0 + 0.5], [0, 1]);
  const c = spr(t, t0 + 0.3, 12, 200);
  const mx = lx;
  const my = y;
  const len1 = Math.abs(mx - x);
  const len2 = Math.abs(ly - my);
  const pulse = ((t - t0) * 1.2) % 1;
  const w = text.length * size * 0.66 + size * 1.2 + (n ? size * 1.5 : 0);
  const h = size * 1.85;
  const left = lx < x;
  const bx = left ? lx - w + size * 0.6 : lx - size * 0.6;
  return (
    <g>
      <circle cx={x} cy={y} r={10 + pulse * 26} fill="none" stroke={color} strokeWidth={3} opacity={(1 - pulse) * a} />
      <circle cx={x} cy={y} r={9 * a} fill={color} stroke={S.white} strokeWidth={3} />
      <path
        d={`M${x} ${y} L${mx} ${my} L${lx} ${ly}`}
        fill="none" stroke={color} strokeWidth={3.5}
        strokeDasharray={len1 + len2} strokeDashoffset={(len1 + len2) * (1 - b)}
      />
      <g transform={`translate(${bx + (left ? w : 0)} ${ly}) scale(${c}) translate(${left ? -w : 0} 0)`} opacity={Math.min(1, c * 2)}>
        <rect x={0} y={-h / 2} width={w} height={h} rx={h / 2} fill={dark ? S.paper : S.night} filter="url(#sShadow)" />
        {n ? (
          <>
            <circle cx={h / 2} cy={0} r={h / 2 - 7} fill={color} />
            <text x={h / 2} y={size * 0.34} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size * 0.8} fill={S.white}>
              {n}
            </text>
          </>
        ) : null}
        <text x={(n ? h : 0) + (w - (n ? h : 0)) / 2} y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size} letterSpacing={2} fill={dark ? S.night : S.paper}>
          {text}
        </text>
      </g>
    </g>
  );
};

/** tag sederhana (pil) dengan pegas */
export const Tag: React.FC<{ t: number; t0: number; x: number; y: number; text: string; bg?: string; fg?: string; size?: number; icon?: React.ReactNode }> = ({
  t, t0, x, y, text, bg = S.night, fg = S.paper, size = 28, icon,
}) => {
  const s = spr(t, t0, 12, 200);
  if (s <= 0.001) return null;
  const w = text.length * size * 0.66 + size * 1.4 + (icon ? size * 1.4 : 0);
  const h = size * 1.8;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} filter="url(#sShadow)" />
      {icon ? <g transform={`translate(${-w / 2 + size * 1.1} 0)`}>{icon}</g> : null}
      <text x={icon ? size * 0.7 : 0} y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size} letterSpacing={1.5} fill={fg}>
        {text}
      </text>
    </g>
  );
};

/** ikon centang / silang di lingkaran */
export const Mark: React.FC<{ ok: boolean; r?: number; p?: number }> = ({ ok, r = 22, p = 1 }) => (
  <g>
    <circle r={r} fill={ok ? S.teal : S.red} />
    {ok ? (
      <path d={`M${-r * 0.45} 0 L${-r * 0.1} ${r * 0.35} L${r * 0.5} ${-r * 0.35}`} fill="none" stroke={S.white} strokeWidth={r * 0.22} strokeLinecap="round" strokeLinejoin="round"
        strokeDasharray={r * 2} strokeDashoffset={r * 2 * (1 - p)} />
    ) : (
      <path d={`M${-r * 0.38} ${-r * 0.38} L${r * 0.38} ${r * 0.38} M${r * 0.38} ${-r * 0.38} L${-r * 0.38} ${r * 0.38}`} stroke={S.white} strokeWidth={r * 0.22} strokeLinecap="round" />
    )}
  </g>
);

// ------------------------------------------------------------------ ilustrasi
/** matahari: glow + sinar berputar + inti bergradasi */
export const Sun: React.FC<{ t: number; r?: number; rays?: number; glow?: number }> = ({ t, r = 70, rays = 14, glow = 1 }) => (
  <g>
    <circle r={r * 3.2} fill="url(#sGlow)" opacity={glow * (0.85 + 0.15 * Math.sin(t * 3))} />
    <g transform={`rotate(${t * 12})`}>
      {Array.from({ length: rays }, (_, i) => {
        const l = r * (1.35 + (i % 2 ? 0.18 : 0.42) + 0.06 * Math.sin(t * 4 + i));
        return (
          <path key={i} transform={`rotate(${(i / rays) * 360})`} d={`M${-r * 0.13} ${-r * 1.08} L0 ${-l} L${r * 0.13} ${-r * 1.08} Z`} fill={i % 2 ? S.sun : S.sun2} opacity={0.9} />
        );
      })}
    </g>
    <circle r={r} fill="url(#sCore)" />
    <circle r={r * 0.62} cx={-r * 0.18} cy={-r * 0.2} fill="#FFF6CF" opacity={0.35} />
  </g>
);

export const Cloud: React.FC<{ s?: number; fill?: string; o?: number }> = ({ s = 1, fill = S.cloud, o = 1 }) => (
  <g transform={`scale(${s})`} opacity={o}>
    <ellipse cx={0} cy={22} rx={150} ry={42} fill={fill} />
    <circle cx={-70} cy={4} r={52} fill={fill} />
    <circle cx={-6} cy={-26} r={70} fill={fill} />
    <circle cx={74} cy={2} r={54} fill={fill} />
    <ellipse cx={-10} cy={-40} rx={46} ry={20} fill="#fff" opacity={0.5} />
  </g>
);

/** path sinusoidal dari (x1,y1) ke (x2,y2) */
export const wavePath = (x1: number, y1: number, x2: number, y2: number, amp: number, wl: number, phase = 0, upTo = 1) => {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const L = Math.hypot(dx, dy);
  const ux = dx / L, uy = dy / L;
  const nx = -uy, ny = ux;
  const steps = Math.max(8, Math.round((L * upTo) / 6));
  let d = "";
  for (let i = 0; i <= steps; i++) {
    const s = (i / steps) * L * upTo;
    const o = Math.sin((s / wl) * Math.PI * 2 + phase) * amp;
    const x = x1 + ux * s + nx * o;
    const y = y1 + uy * s + ny * o;
    d += `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`;
  }
  return d;
};

/** sinar UV bergelombang yang "melesat" (p = 0..1 panjang tergambar) */
export const Ray: React.FC<{
  t: number; x1: number; y1: number; x2: number; y2: number; p: number; color: string; amp?: number; wl?: number; w?: number; o?: number;
}> = ({ t, x1, y1, x2, y2, p, color, amp = 14, wl = 60, w = 6, o = 1 }) => {
  if (p <= 0.001) return null;
  const d = wavePath(x1, y1, x2, y2, amp, wl, -t * 9, p);
  return (
    <g opacity={o}>
      <path d={d} fill="none" stroke={color} strokeWidth={w * 3} opacity={0.18} strokeLinecap="round" />
      <path d={d} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" />
    </g>
  );
};

/** tube sunscreen generik (bukan kemasan merek apa pun) */
export const Tube: React.FC<{ s?: number; squeeze?: number; label?: string; spf?: string }> = ({ s = 1, squeeze = 0, label = "SUNSCREEN", spf = "SPF 50" }) => (
  <g transform={`scale(${s})`}>
    <path
      d={`M-70 -150 L70 -150 Q${76 - squeeze * 18} 60 ${46 - squeeze * 8} 150 L-${46 - squeeze * 8} 150 Q-${76 - squeeze * 18} 60 -70 -150 Z`}
      fill="url(#sTube)" stroke={S.night} strokeWidth={5} strokeLinejoin="round"
    />
    <rect x={-74} y={-170} width={148} height={30} rx={8} fill={S.night} />
    <rect x={-30} y={150} width={60} height={46} rx={10} fill={S.sun2} stroke={S.night} strokeWidth={5} />
    <rect x={-52} y={-110} width={104} height={8} rx={4} fill={S.sun} />
    <text x={0} y={-50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={19} letterSpacing={2} fill={S.night}>
      {label}
    </text>
    <text x={0} y={10} textAnchor="middle" fontFamily={SERIF} fontWeight={900} fontSize={40} fill={S.sun2}>
      {spf}
    </text>
    <text x={0} y={46} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={14} letterSpacing={1.5} fill={S.ink2}>
      BROAD SPECTRUM
    </text>
    <circle cx={0} cy={92} r={18} fill="none" stroke={S.sun} strokeWidth={5} />
    <path d="M-40 -140 Q-52 40 -32 140" fill="none" stroke="#fff" strokeWidth={9} opacity={0.8} strokeLinecap="round" />
  </g>
);

/** wajah ilustrasi (bingkai lingkaran) dengan keadaan kulit */
export const FaceS: React.FC<{
  t: number; r?: number; dull?: number; patch?: number; spots?: number; glow?: number; shield?: number; id: string;
}> = ({ t, r = 280, dull = 0, patch = 0, spots = 0, glow = 0, shield = 0, id }) => {
  const k = r / 280;
  const blink = (t % 3.4) > 3.25 ? 0.15 : 1;
  const SP: [number, number, number][] = [
    [-92, -6, 9], [-118, 26, 6], [-70, 30, 7], [96, -2, 8], [118, 30, 6], [74, 40, 5], [-30, -96, 6], [40, -110, 5], [-104, 60, 5], [12, 70, 4],
  ];
  return (
    <g transform={`scale(${k})`}>
      <clipPath id={`fc-${id}`}>
        <circle r={280} />
      </clipPath>
      <circle r={280} fill={S.sky2} />
      <g clipPath={`url(#fc-${id})`}>
        <circle r={280} fill="url(#sGlow)" opacity={0.6} />
        {/* bahu & leher */}
        <path d="M-260 300 Q-250 170 -90 150 L90 150 Q250 170 260 300 Z" fill={S.coral} />
        <path d="M-58 90 L-58 175 Q0 205 58 175 L58 90 Z" fill={S.skin2} />
        {/* rambut belakang */}
        <path d="M-175 -10 Q-200 -190 0 -205 Q200 -190 175 -10 L170 150 Q120 170 100 120 L-100 120 Q-120 170 -170 150 Z" fill={S.hair} />
        {/* wajah */}
        <ellipse cx={0} cy={-10} rx={135} ry={165} fill="url(#sSkin)" />
        <ellipse cx={-138} cy={0} rx={18} ry={30} fill={S.skin2} />
        <ellipse cx={138} cy={0} rx={18} ry={30} fill={S.skin2} />
        {/* belang: area hidung-pipi lebih gelap */}
        <path d="M-118 -20 Q-60 -42 0 -36 Q60 -42 118 -20 Q120 40 80 60 Q40 30 0 34 Q-40 30 -80 60 Q-120 40 -118 -20 Z" fill={S.tan} opacity={patch * 0.55} />
        {/* kusam: lapisan abu */}
        <ellipse cx={0} cy={-10} rx={135} ry={165} fill="#9C8F88" opacity={dull * 0.42} style={{ mixBlendMode: "multiply" }} />
        {/* flek */}
        {SP.map(([x, y, rr], i) => {
          const a = Math.max(0, Math.min(1, spots * SP.length - i));
          return a > 0 ? <ellipse key={i} cx={x} cy={y} rx={rr * a} ry={rr * 0.8 * a} fill={S.spot} opacity={0.75} /> : null;
        })}
        {/* fitur */}
        <path d="M-92 -62 Q-62 -78 -34 -64" fill="none" stroke={S.hair} strokeWidth={9} strokeLinecap="round" />
        <path d="M92 -62 Q62 -78 34 -64" fill="none" stroke={S.hair} strokeWidth={9} strokeLinecap="round" />
        <g transform={`translate(-62 -24) scale(1 ${blink})`}>
          <ellipse rx={22} ry={13} fill="#fff" />
          <circle r={10} fill={S.night} />
          <circle cx={4} cy={-4} r={3.5} fill="#fff" />
        </g>
        <g transform={`translate(62 -24) scale(1 ${blink})`}>
          <ellipse rx={22} ry={13} fill="#fff" />
          <circle r={10} fill={S.night} />
          <circle cx={4} cy={-4} r={3.5} fill="#fff" />
        </g>
        <path d="M-6 -6 Q-14 34 4 40" fill="none" stroke={S.skin2} strokeWidth={6} strokeLinecap="round" />
        <path d="M-40 80 Q0 104 40 80 Q0 92 -40 80 Z" fill={S.coral} stroke={S.coral} strokeWidth={6} strokeLinejoin="round" />
        <ellipse cx={-88} cy={42} rx={26} ry={14} fill={S.coral} opacity={0.22} />
        <ellipse cx={88} cy={42} rx={26} ry={14} fill={S.coral} opacity={0.22} />
        {/* poni */}
        <path d="M-140 -60 Q-120 -190 20 -178 Q150 -170 142 -50 Q100 -130 -10 -128 Q-90 -126 -140 -60 Z" fill={S.hair} />
        {/* kilau sehat */}
        {glow > 0 ? (
          <g opacity={glow}>
            <ellipse cx={-70} cy={-40} rx={40} ry={18} fill="#fff" opacity={0.45} transform="rotate(-20 -70 -40)" />
            <ellipse cx={4} cy={18} rx={8} ry={20} fill="#fff" opacity={0.5} />
          </g>
        ) : null}
        {/* perisai */}
        {shield > 0 ? (
          <ellipse cx={0} cy={-10} rx={150 + 8 * Math.sin(t * 3)} ry={182} fill="url(#sShield)" opacity={shield * 0.35} stroke={S.teal} strokeWidth={6} strokeDasharray="18 12" strokeDashoffset={-t * 40} />
        ) : null}
      </g>
      <circle r={280} fill="none" stroke={S.night} strokeWidth={6} />
    </g>
  );
};

/** kaca pembesar */
export const Magnifier: React.FC<{ r?: number; children?: React.ReactNode; id: string }> = ({ r = 90, children, id }) => (
  <g>
    <clipPath id={`mg-${id}`}>
      <circle r={r} />
    </clipPath>
    <circle r={r} fill="#fff" />
    <g clipPath={`url(#mg-${id})`}>{children}</g>
    <circle r={r} fill="url(#sGlass)" />
    <circle r={r} fill="none" stroke={S.night} strokeWidth={12} />
    <path d={`M${r * 0.72} ${r * 0.72} L${r * 1.45} ${r * 1.45}`} stroke={S.night} strokeWidth={26} strokeLinecap="round" />
    <path d={`M${-r * 0.55} ${-r * 0.3} Q${-r * 0.45} ${-r * 0.6} ${-r * 0.2} ${-r * 0.62}`} fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" />
  </g>
);

export const Foot: React.FC<{ t: number; t0: number; text: string; dark?: boolean; y?: number }> = ({ t, t0, text, dark, y = 1250 }) => (
  <text x={540} y={y} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={22} fill={dark ? S.paper : S.ink2} opacity={ip(t, [t0, t0 + 0.4], [0, 0.85])}>
    {text}
  </text>
);
