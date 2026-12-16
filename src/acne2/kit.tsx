// Gaya INFOGRAFIS (bersudut tajam): kertas + grid, kartu bergaris tinta dengan bayangan keras, label mono, garis penunjuk (callout)
import "@fontsource/ibm-plex-mono/500.css";
import "@fontsource/ibm-plex-mono/700.css";
import React from "react";
import { A, E, EV, ST, ip, rnd, spr } from "../acne/kit";

export * from "../acne/kit";

export const I = {
  paper: "#F6F3EA",
  grid: "#E1DAC9",
  gridM: "#CFC6B0",
  ink: "#14213D",
  ink2: "#5B6478",
  red: "#E8344E",
  teal: "#0E9F84",
  yel: "#FFD84D",
  coral: "#FF6B6B",
  white: "#FFFFFF",
};
export const MONO = "'IBM Plex Mono', 'DejaVu Sans Mono', monospace";
export const HEAD = "Montserrat, Arial, sans-serif";
export const SERIF_I = "'Playfair Display', Georgia, serif";

/** latar kertas + grid milimeter + tanda registrasi di sudut */
export const Paper: React.FC<{ t: number; tint?: string; n?: number }> = ({ t, tint = "transparent", n = 1 }) => {
  const off = (t * 5) % 54;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <rect width={1080} height={1920} fill={I.paper} />
      <rect width={1080} height={1920} fill={tint} opacity={0.35} />
      {Array.from({ length: 21 }, (_, i) => (
        <line key={`v${i}`} x1={i * 54} y1={0} x2={i * 54} y2={1920} stroke={i % 5 === 0 ? I.gridM : I.grid} strokeWidth={i % 5 === 0 ? 1.6 : 1} />
      ))}
      {Array.from({ length: 38 }, (_, i) => (
        <line key={`h${i}`} x1={0} y1={i * 54 + off} x2={1080} y2={i * 54 + off} stroke={(i % 5 === 0) ? I.gridM : I.grid} strokeWidth={i % 5 === 0 ? 1.6 : 1} />
      ))}
      {[[24, 24, 1, 1], [1056, 24, -1, 1], [24, 1896, 1, -1], [1056, 1896, -1, -1]].map(([x, y, sx, sy], i) => (
        <path key={i} d={`M${x} ${(y as number) + 30 * (sy as number)} V${y} H${(x as number) + 30 * (sx as number)}`} fill="none" stroke={I.ink} strokeWidth={3} />
      ))}
      <text x={40} y={1884} fontFamily={MONO} fontWeight={500} fontSize={16} fill={I.ink2}>
        ANTI-JERAWAT · HAL. {String(n).padStart(2, "0")}
      </text>
    </svg>
  );
};

/** kartu bersudut + bayangan keras. head: strip judul kecil mono di atas */
export const SCard: React.FC<{ x: number; y: number; w: number; h: number; fill?: string; sh?: number; sw?: number; head?: string; headBg?: string }> = ({
  x, y, w, h, fill = I.white, sh = 8, sw = 3, head, headBg = I.ink,
}) => (
  <g>
    <rect x={x + sh} y={y + sh} width={w} height={h} fill={I.ink} />
    <rect x={x} y={y} width={w} height={h} fill={fill} stroke={I.ink} strokeWidth={sw} />
    {head ? (
      <g>
        <rect x={x} y={y} width={w} height={34} fill={headBg} stroke={I.ink} strokeWidth={sw} />
        <text x={x + 14} y={y + 24} fontFamily={MONO} fontWeight={700} fontSize={18} letterSpacing={1} fill="#fff">
          {head}
        </text>
      </g>
    ) : null}
  </g>
);

/** label persegi (menggantikan pil bulat) */
export const Tag: React.FC<{ t: number; t0: number; x: number; y: number; text: string; bg?: string; fg?: string; size?: number; rot?: number }> = ({
  t, t0, x, y, text, bg = I.ink, fg = "#fff", size = 26, rot = 0,
}) => {
  const s = spr(t, t0, 11, 210);
  if (s <= 0.001) return null;
  const w = text.length * size * 0.62 + size * 1.3;
  const h = size * 1.75;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s}, ${Math.min(1, s * 1.1)})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2 + 5} y={-h / 2 + 5} width={w} height={h} fill={I.ink} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} fill={bg} stroke={I.ink} strokeWidth={3} />
      <text y={size * 0.34} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} letterSpacing={0.5} fill={fg}>
        {text}
      </text>
    </g>
  );
};

/** garis penunjuk: titik bidik di (from) -> siku -> kotak label di (to). side: label di kanan/kiri titik akhir */
export const Callout: React.FC<{
  t: number; t0: number; from: [number, number]; to: [number, number]; text: string; sub?: string; color?: string; side?: "r" | "l"; n?: string; dur?: number;
}> = ({ t, t0, from, to, text, sub, color = I.ink, side = "r", n, dur = 0.45 }) => {
  const p = ip(t, [t0, t0 + dur], [0, 1], E.io);
  const q = ip(t, [t0 + dur * 0.7, t0 + dur * 1.3], [0, 1], E.out);
  if (p <= 0) return null;
  const [fx, fy] = from;
  const [tx, ty] = to;
  const elbowX = fx + (tx - fx) * 0.45;
  const d = `M${fx} ${fy} L${elbowX} ${ty} L${tx} ${ty}`;
  const size = 21;
  const lw = Math.max(text.length, (sub ?? "").length * 0.85) * size * 0.62 + 34 + (n ? 34 : 0);
  const lh = sub ? 70 : 46;
  const bx = side === "r" ? tx : tx - lw;
  const pulse = 1 + 0.18 * Math.sin(t * 7);
  return (
    <g>
      <path d={d} fill="none" stroke={color} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} strokeLinejoin="miter" />
      <g transform={`translate(${fx} ${fy}) rotate(45) scale(${pulse})`}>
        <rect x={-9} y={-9} width={18} height={18} fill={I.white} stroke={color} strokeWidth={4} />
      </g>
      <g opacity={q} transform={`translate(${bx} ${ty - lh / 2 + (1 - q) * 10})`}>
        <rect x={6} y={6} width={lw} height={lh} fill={I.ink} />
        <rect width={lw} height={lh} fill={I.white} stroke={color} strokeWidth={3.5} />
        {n ? (
          <g>
            <rect width={34} height={lh} fill={color} />
            <text x={17} y={lh / 2 + 8} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={22} fill="#fff">
              {n}
            </text>
          </g>
        ) : null}
        <text x={(n ? 34 : 0) + 16} y={sub ? 29 : 31} fontFamily={MONO} fontWeight={700} fontSize={size} fill={I.ink}>
          {text}
        </text>
        {sub ? (
          <text x={(n ? 34 : 0) + 16} y={54} fontFamily={MONO} fontWeight={500} fontSize={size * 0.85} fill={I.ink2}>
            {sub}
          </text>
        ) : null}
      </g>
    </g>
  );
};

/** bingkai bidik (viewfinder) 4 sudut */
export const Brackets: React.FC<{ x: number; y: number; w: number; h: number; p?: number; c?: string; len?: number; sw?: number }> = ({
  x, y, w, h, p = 1, c = I.ink, len = 54, sw = 6,
}) => {
  const L = len * p;
  const g = (1 - p) * 30;
  return (
    <g stroke={c} strokeWidth={sw} fill="none" strokeLinecap="square" opacity={Math.min(1, p * 2)}>
      <path d={`M${x - g} ${y - g + L} V${y - g} H${x - g + L}`} />
      <path d={`M${x + w + g - L} ${y - g} H${x + w + g} V${y - g + L}`} />
      <path d={`M${x - g} ${y + h + g - L} V${y + h + g} H${x - g + L}`} />
      <path d={`M${x + w + g - L} ${y + h + g} H${x + w + g} V${y + h + g - L}`} />
    </g>
  );
};

/** judul bersudut: kicker mono + headline (kata italic dapat stabilo kotak) */
export type Seg = string | { i: string };
export const TitleI: React.FC<{ t: number; t0: number; no: string; kicker: string; lines: Seg[][]; color?: string; size?: number; top?: number }> = ({
  t, t0, no, kicker, lines, color = I.red, size = 1, top = 280,
}) => {
  let k = 0;
  const kp = ip(t, [t0, t0 + 0.3], [0, 1], E.out5);
  return (
    <div style={{ position: "absolute", left: 72, right: 140, top }}>
      <div style={{ display: "inline-flex", transform: `translateX(${(1 - kp) * -60}px)`, opacity: kp, boxShadow: `6px 6px 0 ${I.ink}`, border: `3px solid ${I.ink}` }}>
        <div style={{ background: color, color: "#fff", fontFamily: MONO, fontWeight: 700, fontSize: 24, padding: "6px 14px" }}>{no}</div>
        <div style={{ background: I.white, color: I.ink, fontFamily: MONO, fontWeight: 700, fontSize: 24, padding: "6px 16px", letterSpacing: 2 }}>{kicker}</div>
      </div>
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", flexWrap: "wrap", gap: "0 18px", marginTop: li === 0 ? 18 : -4 }}>
          {ln.map((sg, si) => {
            const it = typeof sg !== "string";
            const txt = typeof sg === "string" ? sg : sg.i;
            return txt.split(" ").map((w, wi) => {
              const d = t0 + 0.1 + k++ * 0.06;
              const p = ip(t, [d, d + 0.4], [0, 1], E.out5);
              const hp = ip(t, [d + 0.2, d + 0.55], [0, 1], E.io);
              return (
                <span key={`${si}-${wi}`} style={{ position: "relative", overflow: "hidden", display: "inline-block", paddingBottom: 8 }}>
                  {it ? (
                    <span style={{ position: "absolute", left: -6, right: -6, bottom: 12, height: "42%", background: I.yel, transform: `scaleX(${hp})`, transformOrigin: "left", zIndex: 0 }} />
                  ) : null}
                  <span
                    style={{
                      position: "relative", display: "inline-block", transform: `translateY(${(1 - p) * 110}%)`,
                      fontFamily: it ? SERIF_I : HEAD, fontStyle: it ? "italic" : "normal", fontWeight: it ? 700 : 900,
                      fontSize: (it ? 92 : 82) * size, lineHeight: 1.08, letterSpacing: it ? 0 : -1.5, color: it ? color : I.ink,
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

/** garis ukur dengan ujung tegak dan teks */
export const Measure: React.FC<{ x1: number; x2: number; y: number; text: string; p?: number; c?: string }> = ({ x1, x2, y, text, p = 1, c = I.ink }) => {
  const xe = x1 + (x2 - x1) * p;
  return (
    <g opacity={Math.min(1, p * 3)}>
      <line x1={x1} y1={y} x2={xe} y2={y} stroke={c} strokeWidth={3} />
      <line x1={x1} y1={y - 12} x2={x1} y2={y + 12} stroke={c} strokeWidth={3} />
      <line x1={xe} y1={y - 12} x2={xe} y2={y + 12} stroke={c} strokeWidth={3} />
      <text x={(x1 + xe) / 2} y={y - 16} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={20} fill={c}>
        {text}
      </text>
    </g>
  );
};

/** gembok bersudut */
export const Lock: React.FC<{ c?: string; s?: number }> = ({ c = I.ink2, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d="M-16 -4 V-18 A16 16 0 0 1 16 -18 V-4" fill="none" stroke={c} strokeWidth={6} />
    <rect x={-24} y={-6} width={48} height={36} fill={c} />
    <rect x={-4} y={6} width={8} height={14} fill={I.paper} />
  </g>
);

export { A, E, EV, ST, ip, rnd, spr };
