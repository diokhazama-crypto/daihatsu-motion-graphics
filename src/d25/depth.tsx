// Mesin 2.5D: lapisan ilustrasi punya kedalaman z, difoto kamera perspektif + depth of field.
import React, { createContext, useContext } from "react";
import { AbsoluteFill } from "remotion";
import { E, SANS, ip, rnd, spr } from "../cakey/kit";
import { mix } from "../sari/Sari";
import raw from "../d25.json";

export { E, SANS, ip, rnd, spr, mix };
export const EV = raw.ev as Record<string, number>;
export const ST = Object.fromEntries(raw.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const C = { ink: "#2B1626", pink: "#F0437F", plum: "#3A1F45", cream: "#FFF4EE", gold: "#F6B84B" };

export type Cam = { x: number; y: number; z: number; f?: number; ap?: number; roll?: number };
const F = 1200;
const Ctx = createContext<Cam>({ x: 0, y: 0, z: 0 });
export const useCam = () => useContext(Ctx);
/** proyeksi titik dunia (0,0 = tengah komposisi 540,860) */
export const proj = (c: Cam, x: number, y: number, z: number) => {
  const d = Math.max(60, F + z - c.z);
  const s = F / d;
  const blur = Math.min(26, ((c.ap ?? 14) * Math.abs(d - (F + (c.f ?? 0) - c.z))) / d);
  return { X: 540 + (x - c.x) * s, Y: 860 + (y - c.y) * s, s, blur, d };
};
export const World: React.FC<{ cam: Cam; children: React.ReactNode }> = ({ cam, children }) => (
  <Ctx.Provider value={cam}>
    <AbsoluteFill style={{ transform: cam.roll ? `rotate(${cam.roll}deg)` : undefined, overflow: "visible" }}>{children}</AbsoluteFill>
  </Ctx.Provider>
);
/** satu lapisan pada kedalaman z (+ = jauh, - = dekat kamera) */
export const L: React.FC<{ z: number; x?: number; y?: number; s?: number; rot?: number; o?: number; sharp?: boolean; blend?: React.CSSProperties["mixBlendMode"]; children: React.ReactNode }> = ({
  z, x = 0, y = 0, s = 1, rot = 0, o = 1, sharp, blend, children,
}) => {
  const p = proj(useCam(), x, y, z);
  if (o <= 0.004 || p.d <= 61) return null;
  const b = sharp ? 0 : p.blur;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, overflow: "visible", opacity: o, mixBlendMode: blend, filter: b > 0.6 ? `blur(${b.toFixed(2)}px)` : undefined }}>
      <g transform={`translate(${p.X.toFixed(2)} ${p.Y.toFixed(2)}) rotate(${rot}) scale(${(p.s * s).toFixed(4)})`}>{children}</g>
    </svg>
  );
};
export const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
/** halus dari a ke b */
export const ez = (t: number, a: number, b: number, v0 = 0, v1 = 1) => ip(t, [a, b], [v0, v1], E.io);

/** bokeh / debu cahaya melayang di berbagai kedalaman */
export const Motes: React.FC<{ t: number; n?: number; c?: string; seed?: string; near?: number; far?: number; up?: number }> = ({ t, n = 26, c = "#FFFFFF", seed = "m", near = -520, far = 700, up = 22 }) => {
  const cam = useCam();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
      <defs>
        <radialGradient id={`mo${seed}`}>
          <stop offset="0" stopColor={c} stopOpacity="1" /><stop offset="0.55" stopColor={c} stopOpacity="0.55" /><stop offset="1" stopColor={c} stopOpacity="0" />
        </radialGradient>
      </defs>
      {Array.from({ length: n }, (_, i) => {
        const z = near + rnd(`${seed}z${i}`) * (far - near);
        const y = ((rnd(`${seed}y${i}`) * 2400 - t * up * (0.6 + rnd(`${seed}v${i}`)) + 24000) % 2400) - 1200;
        const x = (rnd(`${seed}x${i}`) - 0.5) * 1700 + Math.sin(t * 0.7 + i) * 30;
        const p = proj(cam, x, y, z);
        const r = (3 + rnd(`${seed}r${i}`) * 5) * p.s + p.blur * 1.2;
        return <circle key={i} cx={p.X} cy={p.Y} r={r} fill={`url(#mo${seed})`} opacity={(0.75 / (1 + p.blur * 0.09)) * (0.6 + 0.4 * Math.sin(t * 2 + i * 2))} />;
      })}
    </svg>
  );
};

/** tirai lembut atas & bawah supaya judul / caption terbaca */
export const Fade: React.FC<{ c?: string; top?: number; bot?: number }> = ({ c = "255,244,240", top = 0.94, bot = 0.96 }) => (
  <>
    <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(${c},${top}) 0px, rgba(${c},${top * 0.86}) 330px, rgba(${c},0) 620px)` }} />
    <AbsoluteFill style={{ background: `linear-gradient(0deg, rgba(${c},${bot}) 0px, rgba(${c},${bot}) 480px, rgba(${c},${bot * 0.8}) 610px, rgba(${c},0) 800px)` }} />
  </>
);

/** label melayang berbayang, tebal (punya sisi) */
export const Chip: React.FC<{ x: number; y: number; text: string; s: number; bg?: string; fg?: string; rot?: number; size?: number; line?: [number, number] }> = ({
  x, y, text, s, bg = C.plum, fg = "#fff", rot = 0, size = 34, line,
}) => {
  if (s <= 0.01) return null;
  const w = text.length * size * 0.7 + size * 1.7, h = size * 1.9;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
      {line ? (
        <g opacity={cl(s * 1.4 - 0.4)}>
          <line x1={x} y1={y} x2={x + (line[0] - x) * cl(s)} y2={y + (line[1] - y) * cl(s)} stroke="#fff" strokeWidth={5} strokeLinecap="round" />
          <circle cx={line[0]} cy={line[1]} r={9 * cl(s)} fill="#fff" stroke={bg} strokeWidth={4} />
        </g>
      ) : null}
      <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
        <rect x={-w / 2} y={-h / 2 + 16} width={w} height={h} rx={h / 2} fill="#5B2440" opacity={0.16} />
        <rect x={-w / 2} y={-h / 2 + 7} width={w} height={h} rx={h / 2} fill={mix(bg, "#1A0A18", 0.45)} />
        <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} />
        <rect x={-w / 2 + 12} y={-h / 2 + 5} width={w - 24} height={h * 0.34} rx={h * 0.17} fill="#fff" opacity={0.16} />
        <text textAnchor="middle" y={size * 0.36} fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={0.5}>{text}</text>
      </g>
    </svg>
  );
};

/** kartu 3 slot (gaya acuan: putih bergaris tinta). open = waktu tiap slot terbalik terbuka */
export const Slots: React.FC<{ t: number; t0?: number; hot?: number; open?: number[]; title?: string; sub?: string; names?: string[][] }> = ({ t, t0 = -9, hot = -1, open: op = [999, 999, 999], title = "3 PENYEBAB", sub = "Kenapa gelap?", names }) => {
  const p = spr(t, t0, 14, 150);
  const N = names ?? [["Oksidasi", "nggak selalu"], ["Minyak", "kulit"], ["Cahaya", "berubah"]];
  return (
    <div style={{ position: "absolute", left: 60, width: 880, top: 1118, height: 150, transform: `translateY(${(1 - p) * 90}px)`, opacity: cl(p * 1.4), boxSizing: "border-box", borderRadius: 36, background: "#fff", border: `5px solid ${C.plum}`, boxShadow: "0 9px 0 rgba(240,67,127,.35), 0 30px 46px rgba(110,30,70,.2)", display: "flex", alignItems: "center", padding: "0 20px", gap: 14, perspective: 900 }}>
      <div style={{ width: 222, textAlign: "center", fontFamily: SANS, fontWeight: 900, color: C.pink, fontSize: 31, lineHeight: 1.05 }}>
        {title}<div style={{ color: C.plum, fontSize: 21, marginTop: 6, fontWeight: 700 }}>{sub}</div>
      </div>
      {N.map(([n, d], i) => {
        const o = ip(t, [op[i], op[i] + 0.5], [0, 1], E.back);
        const on = o > 0.5;
        const pulse = hot === i && !on ? 1 + 0.045 * Math.sin(t * 9) : 1;
        return (
          <div key={n} style={{ flex: 1, height: 100, boxSizing: "border-box", transform: `rotateX(${on ? (1 - o) * -180 : o * 180}deg) scale(${pulse * (1 + 0.14 * Math.sin(cl(o) * Math.PI))})`, borderRadius: 22, border: on ? "none" : `4px dashed ${C.pink}`, background: on ? C.pink : "#FFE9F1", boxShadow: on ? "0 7px 0 #A81C4E" : "none", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", fontFamily: SANS, fontWeight: 900, fontSize: on ? 31 : 42, color: on ? "#fff" : C.pink, lineHeight: 1.05 }}>
            {on ? <>{n}<span style={{ fontSize: 20, fontWeight: 700 }}>{d}</span></> : <span>{i + 1}&nbsp;&nbsp;?</span>}
          </div>
        );
      })}
    </div>
  );
};
/** latar krem acuan + ornamen kecil yang melayang di beberapa kedalaman */
export const Cream: React.FC<{ t: number; seed?: string }> = ({ t, seed = "c" }) => (
  <>
    {Array.from({ length: 22 }, (_, i) => {
      const z = -420 + rnd(`${seed}a${i}`) * 1500;
      const y = ((rnd(`${seed}b${i}`) * 2600 - t * 26 + 26000) % 2600) - 1300;
      const x = (rnd(`${seed}d${i}`) - 0.5) * (1000 + z * 0.9);
      return (
        <L key={i} z={z} x={x} y={y} rot={t * 24 * (i % 2 ? 1 : -1) + i * 40} o={0.5}>
          {i % 4 === 0 ? <path d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5 Z" fill="#F48FB1" /> : i % 4 === 1 ? <circle r={13} fill="none" stroke="#F2A5C0" strokeWidth={5} /> : i % 4 === 2 ? <path d="M-13 -13 L13 13 M13 -13 L-13 13" stroke="#F2A5C0" strokeWidth={6} strokeLinecap="round" /> : <circle r={9} fill="#F48FB1" />}
        </L>
      );
    })}
  </>
);
export const Halo: React.FC<{ t: number; r?: number; z?: number; y?: number }> = ({ t, r = 330, z = 260, y = 0 }) => (
  <L z={z} y={y} sharp><circle r={r * 1.16} fill="none" stroke="#EFA3BC" strokeWidth={5} strokeDasharray="5 17" strokeLinecap="round" transform={`rotate(${t * 9})`} /></L>
);
/** stiker ajakan komen (gaya acuan) */
export const Ask: React.FC<{ t: number; t0: number; t1: number; y: number; text: string; word: string }> = ({ t, t0, t1, y, text, word }) => {
  const s = spr(t, t0, 12, 180) * (1 - ez(t, t1 - 0.2, t1));
  if (s < 0.01) return null;
  return (
    <div style={{ position: "absolute", left: 0, width: 1000, top: y, display: "flex", justifyContent: "center", transform: `scale(${s})` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 24, background: "#fff", border: `5px solid ${C.plum}`, borderRadius: 60, padding: "17px 40px 17px 28px", fontFamily: SANS, fontWeight: 800, fontSize: 36, color: C.plum, boxShadow: "0 8px 0 rgba(58,31,69,.18), 0 24px 34px rgba(110,30,70,.2)" }}>
        <span style={{ display: "flex", gap: 7 }}>{[0, 1, 2].map((i) => <i key={i} style={{ width: 12, height: 12, borderRadius: 6, background: C.pink, transform: `translateY(${Math.sin(t * 9 - i) * 5}px)` }} />)}</span>
        <span>{text} <b style={{ color: C.pink, fontWeight: 900 }}>{word}</b></span>
      </div>
    </div>
  );
};
export const Note: React.FC<{ c?: string }> = ({ c = "#7A4A60" }) => (
  <div style={{ position: "absolute", right: 150, top: 1276, fontFamily: SANS, fontWeight: 700, fontSize: 22, color: c }}>*ilustrasi</div>
);
