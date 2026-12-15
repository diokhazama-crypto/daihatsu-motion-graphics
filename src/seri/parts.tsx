import React from "react";
import { OUT } from "./Toon";

export const MONT = "Montserrat, Arial, sans-serif";

/** Label miring ala serial: "NYESEL BELI?!", "TERNYATA..." */
export const Label: React.FC<{
  p: number;
  x?: number;
  y: number;
  bg: string;
  color?: string;
  rot?: number;
  size?: number;
  children: React.ReactNode;
}> = ({ p, x = 540, y, bg, color = "#fff", rot = -4, size = 60, children }) => {
  if (p <= 0.001) return null;
  return (
    <div style={{ position: "absolute", left: 0, top: y, width: 1080, display: "flex", justifyContent: "center", transform: `translateX(${x - 540}px)` }}>
      <div
        style={{
          transform: `scale(${p}) rotate(${rot}deg)`,
          opacity: Math.min(1, p * 1.6),
          background: bg,
          color,
          border: `6px solid ${OUT}`,
          borderRadius: 18,
          padding: "10px 30px 14px",
          fontFamily: MONT,
          fontWeight: 900,
          fontSize: size,
          letterSpacing: 1,
          whiteSpace: "nowrap",
          boxShadow: `0 10px 0 ${OUT}33, 0 16px 30px rgba(0,0,0,0.25)`,
          WebkitTextStroke: color === "#fff" ? `3px ${OUT}` : undefined,
          paintOrder: "stroke fill",
        }}
      >
        {children}
      </div>
    </div>
  );
};

/** Kartu putih bergaris tebal */
export const Card: React.FC<{ p: number; x: number; y: number; w: number; children: React.ReactNode; origin?: string; pad?: string }> = ({ p, x, y, w, children, origin = "center top", pad = "28px 30px" }) => {
  if (p <= 0.001) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        width: w,
        transform: `scale(${p})`,
        transformOrigin: origin,
        opacity: Math.min(1, p * 1.6),
        background: "linear-gradient(160deg,#FFFFFF 0%,#FFF3F7 100%)",
        border: `6px solid ${OUT}`,
        borderRadius: 30,
        overflow: "hidden",
        padding: pad,
        boxSizing: "border-box",
        boxShadow: "inset 0 0 0 3px #F2D58A, 0 14px 0 rgba(42,29,23,0.22), 0 30px 60px rgba(160,60,100,0.35)",
        fontFamily: MONT,
        color: OUT,
      }}
    >
      {children}
    </div>
  );
};

/** Tombol pilihan (kuis / polling) */
export const Choice: React.FC<{ p: number; bg: string; label: string; children: React.ReactNode; state?: "idle" | "on" | "right"; size?: number }> = ({ p, bg, label, children, state = "idle", size = 44 }) => (
  <div
    style={{
      transform: `scale(${p * (state === "on" ? 1.05 : 1)})`,
      opacity: Math.min(1, p * 1.6),
      display: "flex",
      alignItems: "center",
      gap: 18,
      background: bg,
      border: `5px solid ${OUT}`,
      borderRadius: 22,
      padding: "16px 22px",
      color: "#fff",
      fontFamily: MONT,
      fontWeight: 900,
      fontSize: size,
      boxShadow: state === "on" ? `0 0 0 8px #FFE27A, 0 8px 0 rgba(42,29,23,0.3)` : state === "right" ? `0 0 0 8px #3FB993, 0 8px 0 rgba(42,29,23,0.3)` : "0 8px 0 rgba(42,29,23,0.3)",
      position: "relative",
    }}
  >
    <div
      style={{
        width: 64,
        height: 64,
        borderRadius: 32,
        background: "#fff",
        color: bg,
        border: `4px solid ${OUT}`,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        fontSize: 38,
        flex: "none",
      }}
    >
      {label}
    </div>
    <div style={{ WebkitTextStroke: `2px ${OUT}`, paintOrder: "stroke fill", lineHeight: 1.1 }}>{children}</div>
    {state === "right" && (
      <div style={{ position: "absolute", right: -26, top: -26, width: 72, height: 72, borderRadius: 36, background: "#3FB993", border: `5px solid ${OUT}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <svg width={40} height={40} viewBox="0 0 40 40">
          <path d="M 8,21 L 17,30 L 33,11" stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
      </div>
    )}
  </div>
);

/** Awan pikiran */
export const Cloud: React.FC<{ p: number; x: number; y: number; w: number; h: number; tailX: number; tailY: number; children: React.ReactNode }> = ({ p, x, y, w, h, tailX, tailY, children }) => {
  if (p <= 0.001) return null;
  const bumps = 9;
  let d = "";
  for (let i = 0; i < bumps; i++) {
    const a0 = (i / bumps) * Math.PI * 2;
    const a1 = ((i + 1) / bumps) * Math.PI * 2;
    const am = (a0 + a1) / 2;
    const p0 = [w / 2 + Math.cos(a0) * w * 0.44, h / 2 + Math.sin(a0) * h * 0.4];
    const p1 = [w / 2 + Math.cos(a1) * w * 0.44, h / 2 + Math.sin(a1) * h * 0.4];
    const c = [w / 2 + Math.cos(am) * w * 0.56, h / 2 + Math.sin(am) * h * 0.56];
    d += `${i === 0 ? `M ${p0[0]},${p0[1]}` : ""} Q ${c[0]},${c[1]} ${p1[0]},${p1[1]} `;
  }
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h, transform: `scale(${p})`, transformOrigin: `${tailX - x}px ${tailY - y}px`, opacity: Math.min(1, p * 1.6) }}>
      <svg width={w + 400} height={h + 400} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <circle cx={tailX - x} cy={tailY - y} r={12} fill="#fff" stroke={OUT} strokeWidth={5} />
        <circle cx={(tailX - x) * 0.7 + w * 0.15} cy={(tailY - y) * 0.6 + h * 0.35} r={20} fill="#fff" stroke={OUT} strokeWidth={5} />
        <path d={d + "Z"} fill="#fff" stroke={OUT} strokeWidth={6} strokeLinejoin="round" />
      </svg>
      <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: MONT, color: OUT }}>{children}</div>
    </div>
  );
};

export const Badge: React.FC<{ text: string }> = ({ text }) => (
  <div
    style={{
      position: "absolute",
      left: 40,
      top: 196,
      display: "flex",
      alignItems: "center",
      gap: 12,
      background: "rgba(30,24,30,0.55)",
      borderRadius: 999,
      padding: "10px 24px 10px 16px",
      fontFamily: MONT,
      fontWeight: 800,
      fontSize: 26,
      color: "#fff",
    }}
  >
    <div style={{ width: 22, height: 22, borderRadius: 11, background: "#E8434B" }} />
    {text}
  </div>
);
