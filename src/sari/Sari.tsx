// Sari: karakter utama video edukasi (dari chars2 SARI) + ekspresi siap pakai + pose tangan + baju per adegan.
// Koordinat sama dengan Chibi2: pusat wajah (0,0), wajah ±136, badan sampai y=330.
import React from "react";
import { K, SANS } from "../cakey/kit";
import { Chibi2, Look2, SARI } from "../fpink/chars2";

const INK = "#2B1D3A";
export const SKIN = "#F8D8C2";
const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const shade = (c: string, p: number) => {
  const to = p < 0 ? [40, 20, 30] : [255, 255, 255];
  const q = Math.abs(p);
  return "#" + hex(c).map((v, i) => Math.round(v + (to[i] - v) * q).toString(16).padStart(2, "0")).join("");
};
export const mix = (a: string, b: string, p: number) => {
  const A = hex(a), B = hex(b);
  const q = Math.max(0, Math.min(1, p));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * q).toString(16).padStart(2, "0")).join("");
};

export const EXP: Record<string, Partial<Look2>> = {
  neutral: { mouth: "smile" },
  happy: { eyes: "happy", mouth: "grin" },
  laugh: { eyes: "happy", mouth: "open", blushX: 0.6 },
  shock: { eyes: "shock", brows: "up", mouth: "o" },
  scream: { eyes: "shock", brows: "up", mouth: "open" },
  worry: { brows: "worry", mouth: "wavy" },
  sad: { brows: "worry", mouth: "frown" },
  cry: { eyes: "closed", brows: "worry", mouth: "open", tears: 1 },
  angry: { brows: "angry", mouth: "grit" },
  think: { eyes: "up", brows: "raise", mouth: "flat" },
  smug: { eyes: "half", brows: "raise", mouth: "smirk" },
  disgust: { eyes: "half", brows: "angry", mouth: "wavy" },
  shy: { eyes: "side", brows: "worry", mouth: "wavy", blushX: 1 },
  relief: { eyes: "closed", mouth: "smile", blushX: 0.4 },
  wink: { wink: true, mouth: "grin" },
  pain: { eyes: "cross", brows: "worry", mouth: "grit" },
  lick: { eyes: "half", brows: "normal", mouth: "lick" },
  proud: { eyes: "closed", brows: "up", mouth: "grin" },
  sneaky: { eyes: "side", brows: "raise", mouth: "smirk" },
};

// ------------------------------------------------------------------ tangan
type HandKind = "open" | "fist" | "point" | "thumb" | "pinch" | "peace";
export const Hand: React.FC<{ kind: HandKind; skin?: string; flip?: boolean; s?: number }> = ({ kind, skin = SKIN, flip, s = 1 }) => {
  const sk = shade(skin, -0.12);
  const st = { stroke: INK, strokeWidth: 5, strokeLinejoin: "round" as const };
  return (
    <g transform={`scale(${(flip ? -1 : 1) * s} ${s})`}>
      {kind === "open" ? (
        <g>
          {[-21, -7, 7, 21].map((x, i) => (
            <rect key={x} x={x - 7.5} y={-58 + Math.abs(i - 1.5) * 6} width={15} height={44} rx={7.5} fill={sk} {...st} />
          ))}
          <path d="M-30 -22 Q-30 -34 -18 -34 L18 -34 Q30 -34 30 -22 L30 10 Q30 34 0 34 Q-30 34 -30 10 Z" fill={sk} {...st} />
          <path d="M-28 -2 Q-52 -14 -50 -30 Q-44 -38 -34 -30 L-24 -16" fill={sk} {...st} />
          <path d="M-12 8 Q0 14 12 8" fill="none" stroke={INK} strokeWidth={3} opacity={0.35} strokeLinecap="round" />
        </g>
      ) : null}
      {kind !== "open" ? (
        <g>
          {kind === "point" || kind === "peace" ? <rect x={-30} y={-84} width={17} height={62} rx={8.5} fill={sk} {...st} /> : null}
          {kind === "peace" ? <rect x={-12} y={-80} width={17} height={58} rx={8.5} fill={sk} {...st} transform="rotate(16 -4 -22)" /> : null}
          {kind === "thumb" ? <rect x={-34} y={-70} width={19} height={52} rx={9.5} fill={sk} {...st} /> : null}
          <path d="M-30 -22 Q-30 -34 -18 -34 L18 -34 Q30 -34 30 -22 L30 14 Q30 32 10 32 L-10 32 Q-30 32 -30 14 Z" fill={sk} {...st} />
          {/* ruas jari yang menggenggam */}
          {(kind === "point" ? [0, 1, 2] : kind === "peace" ? [1, 2] : [0, 1, 2, 3]).map((k) => {
            const n = kind === "fist" || kind === "thumb" || kind === "pinch" ? 4 : 3;
            const x0 = kind === "point" ? -10 : kind === "peace" ? 4 : -28;
            const w = (28 - x0) / n;
            return <path key={k} d={`M${x0 + k * w} -20 Q${x0 + k * w + w / 2} -38 ${x0 + (k + 1) * w} -20`} fill={sk} stroke={INK} strokeWidth={4} strokeLinejoin="round" />;
          }).slice(0, kind === "point" ? 3 : kind === "peace" ? 2 : 4)}
          {/* ibu jari melintang di depan */}
          {kind !== "thumb" ? <path d="M-30 4 Q-20 -10 6 -8 Q14 -4 8 4 Q-6 6 -22 16" fill={sk} {...st} /> : null}
          {kind === "pinch" ? <circle cx={-30} cy={-34} r={10} fill={sk} {...st} /> : null}
        </g>
      ) : null}
    </g>
  );
};

export type HandSpec = { side: 1 | -1; x: number; y: number; kind: HandKind; rot?: number; s?: number; item?: React.ReactNode; flip?: boolean };
export const POSES: Record<string, HandSpec[]> = {
  none: [],
  point: [{ side: 1, x: 232, y: -10, kind: "point", rot: 28 }],
  pointR: [{ side: 1, x: 260, y: 120, kind: "point", rot: 75 }],
  pointL: [{ side: -1, x: -260, y: 120, kind: "point", rot: -75, flip: true }],
  mouth: [{ side: 1, x: 18, y: 132, kind: "open", rot: -14 }],
  chin: [{ side: 1, x: 56, y: 196, kind: "fist", rot: -10 }],
  cheeks: [{ side: -1, x: -150, y: 84, kind: "open", rot: 16, flip: true }, { side: 1, x: 150, y: 84, kind: "open", rot: -16 }],
  wave: [{ side: 1, x: 246, y: -70, kind: "open", rot: 16 }],
  thumb: [{ side: 1, x: 214, y: 196, kind: "thumb", rot: 0 }],
  stop: [{ side: 1, x: 170, y: 170, kind: "open", rot: 0, s: 1.35 }],
  shrug: [{ side: -1, x: -262, y: 236, kind: "open", rot: -72, flip: true }, { side: 1, x: 262, y: 236, kind: "open", rot: 72 }],
  facepalm: [{ side: 1, x: 40, y: -18, kind: "open", rot: -22, s: 1.1 }],
  nose: [{ side: 1, x: 26, y: 92, kind: "pinch", rot: -16 }],
  lip: [{ side: 1, x: 40, y: 150, kind: "point", rot: -62 }],
  fists: [{ side: -1, x: -206, y: 150, kind: "fist", rot: -8, flip: true }, { side: 1, x: 206, y: 150, kind: "fist", rot: 8 }],
  peace: [{ side: 1, x: 236, y: -20, kind: "peace", rot: 10 }],
  holdR: [{ side: 1, x: 214, y: 196, kind: "fist", rot: 0 }],
  holdL: [{ side: -1, x: -214, y: 196, kind: "fist", rot: 0, flip: true }],
  cross: [{ side: -1, x: 60, y: 236, kind: "fist", rot: 40, flip: true }, { side: 1, x: -60, y: 236, kind: "fist", rot: -40 }],
};

export const Arms: React.FC<{ hands: HandSpec[]; skin?: string; sleeve: string; t?: number }> = ({ hands, skin = SKIN, sleeve }) => (
  <g>
    {hands.map((h, i) => {
      const sx = h.side * 188, sy = 300;
      const r = ((h.rot ?? 0) * Math.PI) / 180;
      const sc = h.s ?? 1;
      const wx = h.x + Math.sin(r) * 36 * sc, wy = h.y + Math.cos(r) * 36 * sc;
      // siku: keluar ke samping-bawah supaya lengan menekuk alami
      const up = wy < sy - 120;
      const ex = h.side * Math.max(Math.abs(sx), Math.abs(wx)) + h.side * (up ? 30 : 46);
      const ey = up ? (sy + wy) / 2 + 30 : Math.max(wy, sy) - (Math.abs(wy - sy) < 80 ? 70 : 0) + 10;
      const d = `M${sx} ${sy} Q${ex} ${ey + 40} ${(ex + wx) / 2 + h.side * 10} ${(ey + wy) / 2} T${wx} ${wy}`;
      const cuff = `M${wx} ${wy} L${wx + (ex - wx) * 0.12} ${wy + (ey - wy) * 0.12}`;
      return (
        <g key={i}>
          <path d={d} fill="none" stroke={INK} strokeWidth={60} strokeLinecap="round" strokeLinejoin="round" />
          <path d={d} fill="none" stroke={sleeve} strokeWidth={49} strokeLinecap="round" strokeLinejoin="round" />
          <path d={d} fill="none" stroke={shade(sleeve, -0.18)} strokeWidth={16} strokeLinecap="round" opacity={0.35} transform={`translate(${h.side * 9} 8)`} />
          <path d={cuff} fill="none" stroke={INK} strokeWidth={56} strokeLinecap="round" />
          <path d={cuff} fill="none" stroke={shade(sleeve, -0.12)} strokeWidth={46} strokeLinecap="round" />
          <g transform={`translate(${h.x} ${h.y}) rotate(${h.rot ?? 0})`}>
            {h.item ? <g transform="translate(0 -30)">{h.item}</g> : null}
            <Hand kind={h.kind} skin={skin} flip={h.flip} s={h.s} />
          </g>
        </g>
      );
    })}
  </g>
);

/** Sari lengkap. o = override Look2 (outfit, top, print, ...), exp = preset ekspresi, pose = preset tangan */
export const Sari: React.FC<{
  t: number; o?: Partial<Look2>; exp?: keyof typeof EXP | string; pose?: keyof typeof POSES | string; hands?: HandSpec[];
  skinR?: string; sleeve?: string; item?: React.ReactNode; band?: string; id?: string;
}> = ({ t, o = {}, exp = "neutral", pose = "none", hands, skinR, sleeve, item, band, id = "sr" }) => {
  const e = EXP[exp] ?? {};
  const ph = (t + 0.7) % 3.4;
  const blink = (!e.eyes || e.eyes === "normal" || e.eyes === "side" || e.eyes === "up") && !e.wink && ph < 0.14 ? Math.sin((ph / 0.14) * Math.PI) : 0;
  const l: Look2 = { ...SARI, band, towel: false, sweat: false, mouth: "smile", id, ...o, ...e, blink };
  let hs = hands ?? POSES[pose] ?? [];
  if (item) hs = hs.map((h, i) => (i === hs.length - 1 ? { ...h, item } : h));
  return (
    <g>
      <Chibi2 l={l} skinR={skinR} />
      <Arms hands={hs} skin={l.skin} sleeve={sleeve ?? l.top} />
    </g>
  );
};

// ------------------------------------------------------------------ util teks kecil
export const Tag: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number; fg?: string; size?: number }> = ({ x, y, text, bg, s, rot = 0, fg = "#fff", size = 28 }) => {
  const w = text.length * size * 0.74 + 50;
  if (s <= 0.01) return null;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-size} width={w} height={size * 2} rx={size} fill={K.ink} transform="translate(0 5)" />
      <rect x={-w / 2} y={-size} width={w} height={size * 2} rx={size} fill={bg} stroke={K.ink} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};
