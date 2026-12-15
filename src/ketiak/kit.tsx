// Perangkat video edukasi ketiak gelap. Gaya: flat editorial di atas kertas terang
// (warna solid, garis tinta tegas, bayangan keras, tanpa glow/bokeh/kaca).
import "@fontsource/bricolage-grotesque/700.css";
import "@fontsource/bricolage-grotesque/800.css";
import React from "react";
import data from "../ketiak.json";
import { Defs, E, Pop, SANS, ip, spr } from "../edu/kit";
import type { Seg } from "../edu/kit";

export { Check, Defs, E, Hex, Molecule, Pop, SANS, ip, rnd, spr } from "../edu/kit";
export const EV = data.ev as Record<string, number>;
export const FPS = data.fps;
export const HEAD = "'Bricolage Grotesque', Montserrat, sans-serif";

export const C = {
  paper: "#FFFFFF",
  bg: "#F4EEE6",
  ink: "#1C1917",
  cream: "#1C1917", // teks utama (dulu krem di latar gelap)
  peach: "#FFA978",
  rose: "#F2708F",
  mint: "#35B89E",
  lav: "#9A87EC",
  gold: "#F5B93E",
  red: "#E2412F",
  blue: "#4A7BE0",
  skin1: "#FFDCC8",
  skin2: "#F0AF92",
  dead: "#C9BFB8",
};

export type P = { t: number };

export const Stage: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
    <Defs />
    <defs>
      <linearGradient id="kulit" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#F6C7A8" />
        <stop offset="1" stopColor="#DE9E7D" />
      </linearGradient>
      <radialGradient id="patch" cx="50%" cy="50%" r="50%">
        <stop offset="0" stopColor="#6B4334" stopOpacity="0.95" />
        <stop offset="0.6" stopColor="#7A4E3C" stopOpacity="0.6" />
        <stop offset="1" stopColor="#8A5A45" stopOpacity="0" />
      </radialGradient>
    </defs>
    {children}
  </svg>
);

/** Kartu solid: putih, garis tinta, bayangan keras */
export const Glass: React.FC<{ x: number; y: number; w: number; h: number; r?: number; o?: number; stroke?: string; fill?: string }> = ({
  x, y, w, h, r = 28, o = 1, stroke, fill = C.paper,
}) => (
  <g opacity={o}>
    <rect x={x + 8} y={y + 10} width={w} height={h} rx={r} fill={C.ink} />
    <rect x={x} y={y} width={w} height={h} rx={r} fill={fill} stroke={C.ink} strokeWidth={5} />
    {stroke ? <rect x={x + 10} y={y + 10} width={w - 20} height={h - 20} rx={r - 8} fill="none" stroke={stroke} strokeWidth={6} /> : null}
  </g>
);

/** label pil gaya stiker */
export const Chip: React.FC<{
  t: number; t0: number; x: number; y: number; text: string; color?: string; fg?: string; size?: number;
}> = ({ t, t0, x, y, text, color = C.peach, fg = C.ink, size = 34 }) => {
  const w = text.length * size * 0.72 + size * 1.5;
  const h = size * 1.85;
  return (
    <Pop t={t} t0={t0} x={x} y={y} rot={-8}>
      <rect x={-w / 2 + 6} y={-h / 2 + 7} width={w} height={h} rx={h / 2} fill={C.ink} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={color} stroke={C.ink} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </Pop>
  );
};

/** Judul: label tinta + headline tebal; baris aksen diberi blok stabilo yang tersapu masuk */
export const Title: React.FC<{ t: number; t0: number; kicker: string; lines: Seg[][]; color?: string; top?: number }> = ({
  t, t0, kicker, lines, color = C.peach, top = 280,
}) => {
  let k = 0;
  const kp = spr(t, t0, 14, 180);
  return (
    <div style={{ position: "absolute", left: 72, right: 150, top }}>
      <div
        style={{
          display: "inline-block", fontFamily: SANS, fontWeight: 800, fontSize: 26, letterSpacing: 4, color: C.paper,
          background: C.ink, padding: "8px 16px", borderRadius: 8,
          transform: `scale(${0.6 + 0.4 * kp}) rotate(${(1 - kp) * -6}deg)`, transformOrigin: "left center", opacity: Math.min(1, kp * 2),
        }}
      >
        {kicker}
      </div>
      {lines.map((ln, li) => (
        <div key={li} style={{ display: "flex", flexWrap: "wrap", gap: "0 18px", marginTop: li === 0 ? 18 : 4 }}>
          {ln.map((sg, si) => {
            const hl = typeof sg !== "string";
            const txt = typeof sg === "string" ? sg : sg.i;
            if (hl) {
              const d = t0 + 0.12 + k++ * 0.06;
              const sw = ip(t, [d, d + 0.45], [0, 1], E.out5);
              const tp = ip(t, [d + 0.1, d + 0.5], [0, 1], E.out5);
              return (
                <span key={si} style={{ position: "relative", display: "inline-block", padding: "0 14px" }}>
                  <span
                    style={{
                      position: "absolute", left: 0, top: 14, bottom: -4, width: `${sw * 100}%`, background: color,
                      borderRadius: 10, border: `4px solid ${C.ink}`, boxShadow: `6px 7px 0 ${C.ink}`,
                    }}
                  />
                  <span
                    style={{
                      position: "relative", display: "inline-block", fontFamily: HEAD, fontWeight: 800, fontSize: 86,
                      lineHeight: 1.12, letterSpacing: -1.5, color: C.ink, opacity: tp, transform: `translateY(${(1 - tp) * 20}px)`,
                    }}
                  >
                    {txt}
                  </span>
                </span>
              );
            }
            return txt.split(" ").map((w, wi) => {
              const d = t0 + 0.12 + k++ * 0.06;
              const p = ip(t, [d, d + 0.5], [0, 1], E.out5);
              return (
                <span key={`${si}-${wi}`} style={{ overflow: "hidden", display: "inline-block", paddingBottom: 6 }}>
                  <span
                    style={{
                      display: "inline-block", transform: `translateY(${(1 - p) * 105}%)`, fontFamily: HEAD, fontWeight: 800,
                      fontSize: 86, lineHeight: 1.08, letterSpacing: -1.5, color: C.ink,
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

/** Kotak inti edukasi di bawah caption */
export const Fact: React.FC<{ t: number; t0: number; t1: number; label?: string; text: string; color?: string }> = ({
  t, t0, t1, label = "FAKTA", text, color = C.mint,
}) => {
  const p = spr(t, t0, 15, 150);
  const o = ip(t, [t1 - 0.25, t1], [1, 0]);
  if (p <= 0.001 || o <= 0) return null;
  return (
    <div
      style={{
        position: "absolute", left: 72, right: 150, top: 1478, display: "flex", alignItems: "flex-start", gap: 18,
        padding: "18px 24px", borderRadius: 20, background: C.paper, border: `4px solid ${C.ink}`, boxShadow: `8px 10px 0 ${C.ink}`,
        opacity: Math.min(1, p * 1.4) * o, transform: `translateY(${(1 - p) * 40}px)`,
      }}
    >
      <div
        style={{
          flex: "none", fontFamily: SANS, fontWeight: 900, fontSize: 22, letterSpacing: 3, color: C.ink,
          background: color, border: `3px solid ${C.ink}`, borderRadius: 10, padding: "5px 11px", marginTop: 2,
        }}
      >
        {label}
      </div>
      <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 29, lineHeight: 1.28, color: C.ink }}>{text}</div>
    </div>
  );
};

/** Ketiak ilustrasi (lengan terangkat). dark 0..1 = bercak gelap, red = kemerahan. pusat ketiak (0,0) */
export const Underarm: React.FC<{ t: number; dark?: number; red?: number; hair?: number; bumps?: number }> = ({
  t, dark = 0, red = 0, hair = 0, bumps = 0,
}) => {
  const b = Math.sin(t * 2) * 3;
  return (
    <g transform={`translate(0 ${b})`}>
      {/* lengan atas terangkat */}
      <path d="M-40 -60 C-60 -260 -40 -420 20 -520 L150 -500 C120 -380 120 -220 140 -40 Z" fill="url(#kulit)" />
      {/* badan / sisi dada */}
      <path d="M-40 -60 C-90 40 -120 200 -110 420 L230 420 C220 240 200 80 140 -40 Z" fill="url(#kulit)" />
      <path d="M-40 -60 C-90 40 -120 200 -110 420 L-60 420 C-70 230 -40 60 -10 -20 Z" fill="#C98466" opacity={0.35} />
      {/* lipatan */}
      <path d="M-30 -40 Q50 20 135 -35" fill="none" stroke="#B9765C" strokeWidth={6} strokeLinecap="round" opacity={0.6} />
      <path d="M-10 0 Q50 50 110 5" fill="none" stroke="#B9765C" strokeWidth={4} strokeLinecap="round" opacity={0.35} />
      {/* bercak gelap */}
      <ellipse cx={50} cy={-10} rx={120} ry={95} fill="url(#patch)" opacity={dark} />
      {/* kemerahan */}
      <ellipse cx={50} cy={-5} rx={110} ry={85} fill={C.red} opacity={red * 0.35} filter="url(#soft)" />
      {/* bulu */}
      {hair > 0
        ? Array.from({ length: 22 }, (_, i) => {
            const x = -20 + (i % 11) * 13 + (i > 10 ? 6 : 0);
            const y = -40 + (i > 10 ? 40 : 0) + Math.sin(i * 1.7) * 14;
            return (
              <line key={i} x1={x} y1={y} x2={x + 6} y2={y - 18 * hair} stroke="#3B2433" strokeWidth={3} strokeLinecap="round" />
            );
          })
        : null}
      {/* bintik iritasi */}
      {Array.from({ length: 9 }, (_, i) => {
        const p = ip(bumps, [i / 12, i / 12 + 0.3], [0, 1], E.back);
        return p > 0 ? (
          <circle key={i} cx={-10 + ((i * 37) % 130)} cy={-50 + ((i * 53) % 90)} r={7 * p} fill="#E2585E" opacity={0.8} />
        ) : null;
      })}
    </g>
  );
};

/** Indikator nada warna kulit: bilah gradien + penanda */
export const ToneBar: React.FC<{ x: number; y: number; w: number; v: number; label?: string }> = ({ x, y, w, v, label }) => (
  <g transform={`translate(${x} ${y})`}>
    <defs>
      <linearGradient id="tone" x1="0" x2="1">
        <stop offset="0" stopColor="#F8D3BD" />
        <stop offset="0.5" stopColor="#C68A6A" />
        <stop offset="1" stopColor="#5C3A2C" />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={w} height={26} rx={13} fill="url(#tone)" stroke={C.ink} strokeWidth={4} />
    <g transform={`translate(${v * w} 13)`}>
      <circle r={24} fill={C.paper} stroke={C.ink} strokeWidth={4} />
      <circle r={15} fill={v < 0.5 ? "#E8B497" : "#7A4E3C"} />
    </g>
    {label ? (
      <text x={0} y={-22} fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={3} fill={C.ink}>
        {label}
      </text>
    ) : null}
  </g>
);

/** stempel besar (SALAH / JANGAN) */
export const Stamp: React.FC<{ t: number; t0: number; text: string; x?: number; y?: number; rot?: number }> = ({
  t, t0, text, x = 540, y = 880, rot = -8,
}) => {
  if (t < t0) return null;
  const a = t - t0;
  const s = a < 0.12 ? 2.4 - (a / 0.12) * 1.4 : 1 + Math.sin((a - 0.12) * 30) * 0.03 * Math.exp(-(a - 0.12) * 8);
  const w = text.length * 92 + 110;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, a / 0.06)}>
      <rect x={-w / 2} y={-95} width={w} height={190} rx={26} fill="none" stroke={C.red} strokeWidth={16} />
      <rect x={-w / 2 + 18} y={-77} width={w - 36} height={154} rx={14} fill={C.red} opacity={0.12} />
      <text y={48} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={140} fill={C.red} letterSpacing={6}>
        {text}
      </text>
    </g>
  );
};

/** ikon X tergambar */
export const Cross: React.FC<{ p: number; size?: number; color?: string }> = ({ p, size = 40, color = C.red }) => {
  const L = size * 1.42;
  const a = Math.min(1, p * 2);
  const b = Math.max(0, p * 2 - 1);
  return (
    <g stroke={color} strokeWidth={size * 0.22} strokeLinecap="round">
      <line x1={-size / 2} y1={-size / 2} x2={size / 2} y2={size / 2} strokeDasharray={L} strokeDashoffset={L * (1 - a)} />
      <line x1={size / 2} y1={-size / 2} x2={-size / 2} y2={size / 2} strokeDasharray={L} strokeDashoffset={L * (1 - b)} />
    </g>
  );
};

/** Penampang kulit sederhana: lapisan sel epidermis + basal dengan melanosit */
export const Section: React.FC<{ t: number; x: number; y: number; w: number; pig: number; glow?: number; emit?: number }> = ({
  t, x, y, w, pig, glow = 0, emit = 0,
}) => {
  const rows = 4;
  const ch = 62;
  const cw = 92;
  const cells: React.ReactNode[] = [];
  for (let r = 0; r < rows; r++) {
    const off = r % 2 ? cw / 2 : 0;
    for (let i = -1; i < w / cw + 1; i++) {
      const cx = x + i * cw + off + cw / 2;
      if (cx < x - 10 || cx > x + w + 10) continue;
      const cy = y + (r + 0.5) * ch;
      // pigmen menumpuk lebih banyak di lapisan bawah
      const pd = pig * (0.55 + r * 0.15);
      cells.push(
        <g key={`${r}-${i}`}>
          <ellipse cx={cx} cy={cy} rx={cw * 0.46} ry={ch * 0.42} fill="#FFD2BC" stroke="#E5A48C" strokeWidth={3} />
          <ellipse cx={cx} cy={cy} rx={cw * 0.46} ry={ch * 0.42} fill="#6B4030" opacity={pd * 0.55} />
          {Array.from({ length: 4 }, (_, k) => (
            <circle
              key={k}
              cx={cx - 18 + k * 12}
              cy={cy - 6 + ((k * 7) % 12)}
              r={5 * Math.min(1, pd * 1.6)}
              fill="#5A3324"
            />
          ))}
        </g>,
      );
    }
  }
  const by = y + rows * ch;
  const mel = [0.17, 0.5, 0.83].map((f) => x + w * f);
  return (
    <g>
      <clipPath id="secclip">
        <rect x={x} y={y - 40} width={w} height={rows * ch + 260} rx={30} />
      </clipPath>
      <g clipPath="url(#secclip)">
        <rect x={x} y={y - 40} width={w} height={rows * ch + 260} fill="#F7B9A4" />
        <rect x={x} y={by + 50} width={w} height={220} fill="url(#derm)" />
        {cells}
        {/* lapisan basal */}
        <rect x={x} y={by} width={w} height={50} fill="#F0A792" />
        {mel.map((mx, i) => (
          <g key={i} transform={`translate(${mx} ${by + 25})`}>
            <circle r={60 * glow} fill={C.gold} opacity={0.35 * glow} filter="url(#soft)" />
            {[0, 1, 2, 3, 4].map((k) => {
              const a = -Math.PI * (0.1 + k * 0.2) + Math.sin(t * 2 + k + i) * 0.08;
              return (
                <path
                  key={k}
                  d={`M0 0 Q${Math.cos(a) * 30} ${Math.sin(a) * 30 - 8} ${Math.cos(a) * 62} ${Math.sin(a) * 62}`}
                  stroke="#7A4A36"
                  strokeWidth={9}
                  fill="none"
                  strokeLinecap="round"
                />
              );
            })}
            <ellipse rx={30} ry={20} fill="#8C5640" />
            <circle cx={-4} cy={-2} r={9} fill="#4A2A1E" />
            {/* butir melanin naik ke sel di atas */}
            {emit > 0
              ? Array.from({ length: 7 }, (_, k) => {
                  const ph = ((t * 0.9 + k / 7 + i * 0.3) % 1) * emit;
                  const dx = Math.sin(k * 2.1 + i) * 70 * ph;
                  return <circle key={k} cx={dx} cy={-ph * 240} r={7} fill="#5A3324" opacity={emit * (1 - ph * 0.6)} />;
                })
              : null}
          </g>
        ))}
      </g>
      <rect x={x} y={y - 40} width={w} height={rows * ch + 260} rx={30} fill="none" stroke={C.ink} strokeWidth={5} />
    </g>
  );
};

export const Label: React.FC<{ t: number; t0: number; x: number; y: number; tx: number; ty: number; text: string; color?: string }> = ({
  t, t0, x, y, tx, ty, text, color = C.cream,
}) => {
  const p = ip(t, [t0, t0 + 0.4], [0, 1]);
  if (p <= 0) return null;
  const right = tx > x;
  return (
    <g opacity={p}>
      <circle cx={x} cy={y} r={9} fill={color} />
      <line x1={x} y1={y} x2={x + (tx - x) * p} y2={y + (ty - y) * p} stroke={color} strokeWidth={3} />
      <text
        x={tx + (right ? 12 : -12)}
        y={ty + 10}
        textAnchor={right ? "start" : "end"}
        fontFamily={SANS}
        fontWeight={800}
        fontSize={30}
        fill={color}
      >
        {text}
      </text>
    </g>
  );
};
