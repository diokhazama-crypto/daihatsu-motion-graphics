// Kit tema CERAH untuk video "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?"
import React from "react";
import data from "../cakey.json";
import { E, SANS, SERIF, ip, rnd, spr } from "../edu/kit";

export { E, SANS, SERIF, ip, rnd, spr };
export const EV = data.ev as Record<string, number>;

export const K = {
  cream: "#FFF7EF",
  ink: "#2B1D3A",
  ink2: "#6A5A7B",
  pink: "#FF4F8B",
  pink2: "#FFC4D8",
  orange: "#FF8A3D",
  yellow: "#FFC93C",
  lemon: "#FFF0A6",
  blue: "#3D7BFF",
  sky: "#BEDFFF",
  teal: "#13B5A3",
  mint: "#BDF2E2",
  purple: "#8B5CF6",
  lilac: "#E5D9FF",
  white: "#FFFFFF",
  red: "#FF3B5C",
  skin1: "#FFDCC6",
  skin2: "#F1AE8C",
  found: "#E8B590",
  hair: "#5A3826",
};

export const Defs2: React.FC = () => (
  <defs>
    <radialGradient id="kskin" cx="45%" cy="36%" r="72%">
      <stop offset="0" stopColor="#FFEBDD" />
      <stop offset="0.6" stopColor={K.skin1} />
      <stop offset="1" stopColor={K.skin2} />
    </radialGradient>
    <linearGradient id="kfound" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#F2C6A2" />
      <stop offset="1" stopColor="#DDA57F" />
    </linearGradient>
    <radialGradient id="kglass" cx="32%" cy="28%" r="75%">
      <stop offset="0" stopColor="#fff" stopOpacity="0.95" />
      <stop offset="0.3" stopColor="#fff" stopOpacity="0.3" />
      <stop offset="1" stopColor="#fff" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="kepi" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#FFD5C2" />
      <stop offset="1" stopColor="#F6A99A" />
    </linearGradient>
    <filter id="kshadow" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="16" stdDeviation="16" floodColor="#6B3A5A" floodOpacity="0.18" />
    </filter>
    <filter id="ksoft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="16" />
    </filter>
  </defs>
);

export const Stage2: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
    <Defs2 />
    {children}
  </svg>
);

/** kartu putih dengan bayangan lembut + strip warna */
export const Card: React.FC<{ x: number; y: number; w: number; h: number; r?: number; accent?: string; fill?: string }> = ({
  x, y, w, h, r = 36, accent, fill = K.white,
}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} rx={r} fill={fill} filter="url(#kshadow)" />
    {accent ? (
      <>
        <clipPath id={`cc${x}-${y}-${w}`}>
          <rect x={x} y={y} width={w} height={h} rx={r} />
        </clipPath>
        <rect x={x} y={y} width={w} height={12} fill={accent} clipPath={`url(#cc${x}-${y}-${w})`} />
      </>
    ) : null}
  </g>
);

/** pil label dengan pegas */
export const Pill: React.FC<{
  t: number; t0: number; x: number; y: number; text: string; bg?: string; fg?: string; size?: number; icon?: React.ReactNode; rot?: number;
}> = ({ t, t0, x, y, text, bg = K.pink, fg = K.white, size = 32, icon, rot = 0 }) => {
  const s = spr(t, t0, 10, 190);
  if (s <= 0.001) return null;
  const w = text.length * size * 0.74 + size * 1.5 + (icon ? size * 1.5 : 0);
  const h = size * 1.9;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot + (1 - s) * -12}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2 + 7} width={w} height={h} rx={h / 2} fill={K.ink} opacity={0.9} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} stroke={K.ink} strokeWidth={4} />
      {icon ? <g transform={`translate(${-w / 2 + size * 1.25} 0)`}>{icon}</g> : null}
      <text x={icon ? size * 0.75 : 0} y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};

/** Judul cerah: kicker pil + headline (kata italic diberi stabilo) */
export type Seg = string | { i: string };
export const Title2: React.FC<{ t: number; t0: number; kicker: string; lines: Seg[][]; color?: string; hl?: string; size?: number; top?: number }> = ({
  t, t0, kicker, lines, color = K.pink, hl = K.lemon, size = 1, top = 280,
}) => {
  let k = 0;
  const kp = spr(t, t0, 12, 180);
  return (
    <div style={{ position: "absolute", left: 72, right: 140, top }}>
      <div
        style={{
          display: "inline-block", fontFamily: SANS, fontWeight: 900, fontSize: 26, letterSpacing: 4, color: K.white,
          background: color, padding: "8px 20px", borderRadius: 30, border: `4px solid ${K.ink}`, boxShadow: `0 6px 0 ${K.ink}`,
          transform: `scale(${kp}) rotate(${(1 - kp) * -10}deg)`, transformOrigin: "left center",
        }}
      >
        {kicker}
      </div>
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", flexWrap: "wrap", gap: "0 18px", marginTop: li === 0 ? 14 : -6 }}>
          {ln.map((sg, si) => {
            const it = typeof sg !== "string";
            const txt = typeof sg === "string" ? sg : sg.i;
            return txt.split(" ").map((w, wi) => {
              const d = t0 + 0.12 + k++ * 0.06;
              const p = ip(t, [d, d + 0.45], [0, 1], E.out5);
              const hp = ip(t, [d + 0.25, d + 0.6], [0, 1], E.io);
              return (
                <span key={`${si}-${wi}`} style={{ position: "relative", overflow: "hidden", display: "inline-block", paddingBottom: 8 }}>
                  {it ? (
                    <span
                      style={{
                        position: "absolute", left: -6, right: -6, bottom: 14, height: "38%", background: hl, borderRadius: 10,
                        transform: `scaleX(${hp})`, transformOrigin: "left", zIndex: 0,
                      }}
                    />
                  ) : null}
                  <span
                    style={{
                      position: "relative", display: "inline-block",
                      transform: `translateY(${(1 - p) * 110}%) rotate(${(1 - p) * 8}deg)`,
                      fontFamily: it ? SERIF : SANS, fontStyle: it ? "italic" : "normal", fontWeight: it ? 700 : 900,
                      fontSize: (it ? 92 : 82) * size, lineHeight: 1.08, letterSpacing: it ? 0 : -1.5,
                      color: it ? color : K.ink,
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

/** bintang 4 sudut */
export const Spark: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = K.yellow }) => (
  <path transform={`scale(${s})`} d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill={c} />
);

/** centang */
export const Tick: React.FC<{ p: number; size?: number; color?: string }> = ({ p, size = 36, color = K.white }) => (
  <path
    d={`M${-size * 0.5} 0 L${-size * 0.12} ${size * 0.38} L${size * 0.55} ${-size * 0.4}`}
    fill="none" stroke={color} strokeWidth={size * 0.2} strokeLinecap="round" strokeLinejoin="round"
    strokeDasharray={size * 2} strokeDashoffset={size * 2 * (1 - p)}
  />
);

/** Wajah dengan berbagai kondisi makeup (pusat 0,0; tinggi ~620 pada skala 1) */
export type Look = {
  crack?: number; clump?: number; mask?: number; layer?: number; dots?: number; blend?: number;
  spots?: number; even?: number; glam?: number; dewy?: number; band?: string;
};
const DOTS = [[0, -150], [-105, 40], [105, 40], [0, 60], [0, 170]];
export const Face2: React.FC<{ t: number; look?: Look }> = ({ t, look = {} }) => {
  const { crack = 0, clump = 0, mask = 0, layer = 0, dots = 0, blend = 0, spots = 0, even = 0, glam = 0, dewy = 0, band = K.pink } = look;
  const br = Math.sin(t * 2.2) * 3;
  const cracks = [
    "M-120 -150 L-90 -128 L-100 -100 L-70 -84",
    "M60 -170 L80 -140 L66 -118 L96 -96",
    "M-150 40 L-120 60 L-128 90 L-96 104",
    "M140 30 L118 62 L132 88 L104 110",
    "M-60 120 L-40 132 L-48 152",
    "M50 118 L66 136 L58 156",
  ];
  const blobs = [[-62, 70, 16], [62, 70, 16], [-36, 100, 10], [40, 104, 11], [-10, -100, 12], [30, -120, 9], [-120, 10, 12], [120, 0, 13], [0, 196, 10]];
  return (
    <g transform={`translate(0 ${br})`}>
      <ellipse cx={0} cy={-30} rx={240} ry={275} fill={K.hair} />
      <path d="M-70 200 L-82 330 Q0 362 82 330 L70 200 Z" fill={K.skin2} />
      <ellipse cx={0} cy={0} rx={192} ry={242} fill="url(#kskin)" />
      {/* noda kemerahan / warna tidak rata */}
      <g opacity={spots * (1 - even)}>
        <ellipse cx={-52} cy={70} rx={34} ry={22} fill="#F08A86" opacity={0.55} />
        <ellipse cx={58} cy={84} rx={30} ry={18} fill="#F08A86" opacity={0.5} />
        <ellipse cx={-118} cy={-20} rx={18} ry={14} fill="#C98466" opacity={0.6} />
        <ellipse cx={20} cy={190} rx={24} ry={14} fill="#E58A80" opacity={0.5} />
        <circle cx={110} cy={-60} r={9} fill="#B97A5E" opacity={0.6} />
      </g>
      {/* blush */}
      <ellipse cx={-108} cy={60} rx={50} ry={26} fill={K.pink} opacity={0.22 + glam * 0.15} />
      <ellipse cx={108} cy={60} rx={50} ry={26} fill={K.pink} opacity={0.22 + glam * 0.15} />
      {/* lapisan foundation tebal */}
      {layer > 0 ? <ellipse cx={0} cy={0} rx={193} ry={243} fill="url(#kfound)" opacity={Math.min(0.92, layer)} /> : null}
      {/* tint merata */}
      {even > 0 ? <ellipse cx={0} cy={0} rx={192} ry={242} fill="#FFD9C4" opacity={even * 0.35} /> : null}
      {/* titik-titik produk + diratakan */}
      {DOTS.map(([x, y], i) => {
        const p = ip(dots, [i * 0.15, i * 0.15 + 0.4], [0, 1], E.back);
        if (p <= 0) return null;
        const r = 13 * p + blend * 62;
        return <circle key={i} cx={x} cy={y} r={r} fill={K.found} opacity={(1 - blend) * 0.95 + blend * 0.18} />;
      })}
      {/* gumpalan */}
      {blobs.map(([x, y, r], i) => {
        const p = ip(clump, [i * 0.06, i * 0.06 + 0.4], [0, 1], E.back);
        return p > 0 ? (
          <g key={i} transform={`translate(${x} ${y}) scale(${p})`}>
            <path d={`M${-r} 0 Q${-r} ${-r} 0 ${-r} Q${r * 1.2} ${-r * 0.8} ${r} 0 Q${r * 0.8} ${r} 0 ${r * 0.9} Q${-r * 1.1} ${r} ${-r} 0 Z`} fill="#D9A07B" stroke="#B9805E" strokeWidth={2} />
            <circle cx={-r * 0.3} cy={-r * 0.35} r={r * 0.25} fill="#fff" opacity={0.4} />
          </g>
        ) : null;
      })}
      {/* retak */}
      {cracks.map((d, i) => {
        const p = ip(crack, [i * 0.08, i * 0.08 + 0.45], [0, 1]);
        return p > 0 ? <path key={i} d={d} fill="none" stroke="#8C5A44" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={140} strokeDashoffset={140 * (1 - p)} /> : null;
      })}
      {/* kilau dewy */}
      <ellipse cx={-70} cy={-95} rx={62} ry={30} fill="#fff" opacity={0.18 + dewy * 0.35} />
      <ellipse cx={100} cy={24} rx={26} ry={13} fill="#fff" opacity={0.15 + dewy * 0.4} />
      <ellipse cx={0} cy={60} rx={8} ry={20} fill="#fff" opacity={dewy * 0.5} />
      {/* mata */}
      {[-1, 1].map((s) => (
        <g key={s} transform={`translate(${s * 72} -20)`}>
          <path d="M-36 0 Q0 22 36 0" fill="none" stroke={K.ink} strokeWidth={7} strokeLinecap="round" />
          {[-24, -8, 8, 24].map((x) => (
            <line key={x} x1={x} y1={9} x2={x * 1.15} y2={22 + glam * 8} stroke={K.ink} strokeWidth={4 + glam * 1.5} strokeLinecap="round" />
          ))}
          {glam > 0 ? <path d={`M${s * 30} -2 L${s * 58} -18`} stroke={K.ink} strokeWidth={7} strokeLinecap="round" opacity={glam} /> : null}
          {glam > 0 ? <path d="M-34 -6 Q0 -30 34 -6" fill={K.purple} opacity={0.35 * glam} /> : null}
          <path d="M-40 -52 Q0 -70 40 -54" fill="none" stroke="#6A4330" strokeWidth={9} strokeLinecap="round" />
        </g>
      ))}
      <path d="M-6 30 Q-18 80 4 88" fill="none" stroke="#D48C76" strokeWidth={6} strokeLinecap="round" />
      <path d="M-46 140 Q0 172 46 140 Q0 152 -46 140 Z" fill={glam ? "#E0325E" : "#E5737C"} stroke={glam ? "#B31E47" : "#C85F69"} strokeWidth={4} strokeLinejoin="round" />
      {/* poni + bando */}
      <path d="M-202 -60 Q-182 -252 0 -264 Q182 -252 202 -60 Q150 -192 0 -202 Q-150 -192 -202 -60 Z" fill={K.hair} />
      <path d="M-206 -112 Q0 -242 206 -112" fill="none" stroke={band} strokeWidth={34} strokeLinecap="round" />
      <path d="M-206 -112 Q0 -242 206 -112" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.4} />
      {/* topeng */}
      {mask > 0 ? (
        <g transform={`translate(0 ${(1 - mask) * -420}) rotate(${(1 - mask) * -20})`} opacity={Math.min(1, mask * 1.6)}>
          <path d="M-178 -150 Q0 -260 178 -150 Q200 60 120 190 Q0 280 -120 190 Q-200 60 -178 -150 Z" fill="#F4E6DA" stroke="#CDB8A6" strokeWidth={6} />
          <ellipse cx={-72} cy={-22} rx={44} ry={24} fill={K.ink} opacity={0.85} />
          <ellipse cx={72} cy={-22} rx={44} ry={24} fill={K.ink} opacity={0.85} />
          <path d="M-46 150 Q0 172 46 150" fill="none" stroke="#B39B88" strokeWidth={6} strokeLinecap="round" />
          <ellipse cx={-90} cy={-120} rx={50} ry={20} fill="#fff" opacity={0.6} />
        </g>
      ) : null}
    </g>
  );
};
