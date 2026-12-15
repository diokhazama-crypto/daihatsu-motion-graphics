import React from "react";

export const FONT = "Nunito, 'Arial Rounded MT Bold', Arial, sans-serif";
export const C = {
  ink: "#3B2330",
  pink: "#EE6F92",
  pinkDk: "#C9466D",
  mint: "#3FB993",
  red: "#E8434B",
  yellow: "#FFC531",
  sky: "#3D9BE9",
  white: "#FFFFFF",
  cream: "#FFF8F1",
};

const abs = (x: number, y: number): React.CSSProperties => ({ position: "absolute", left: x, top: y });

/** Bubble chat: pop-in dari ekornya. p = progres pop (0..1+). */
export const Bubble: React.FC<{
  x: number;
  y: number;
  w: number;
  p: number;
  children: React.ReactNode;
  label?: string;
  labelColor?: string;
  bg?: string;
  color?: string;
  tail?: "left" | "right" | "down-left" | "down-right" | "none";
  size?: number;
  state?: "idle" | "selected" | "correct" | "wrong";
  glow?: number;
  center?: boolean;
}> = ({ x, y, w, p, children, label, labelColor = C.pink, bg = C.white, color = C.ink, tail = "left", size = 46, state = "idle", glow = 0, center }) => {
  if (p <= 0.001) return null;
  const origin = tail === "right" || tail === "down-right" ? "right bottom" : tail === "none" ? "center" : "left bottom";
  const ring = state === "correct" ? C.mint : state === "wrong" ? C.red : state === "selected" ? C.sky : "transparent";
  return (
    <div style={{ ...abs(x, y), width: w, transform: `scale(${p})`, transformOrigin: origin, opacity: Math.min(1, p * 1.5) }}>
      <div
        style={{
          position: "relative",
          background: bg,
          borderRadius: 38,
          padding: label ? "26px 30px 26px 104px" : "26px 34px",
          boxShadow: `0 14px 0 rgba(120,60,80,0.13), 0 18px 40px rgba(120,60,80,${0.16 + glow * 0.3}), 0 0 0 7px ${ring}`,
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: size,
          lineHeight: 1.18,
          color,
          textAlign: center ? "center" : "left",
        }}
      >
        {label && (
          <div
            style={{
              position: "absolute",
              left: 22,
              top: "50%",
              transform: "translateY(-50%)",
              width: 66,
              height: 66,
              borderRadius: 33,
              background: labelColor,
              color: "#fff",
              fontWeight: 900,
              fontSize: 40,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              boxShadow: "inset 0 -5px 0 rgba(0,0,0,0.15)",
            }}
          >
            {label}
          </div>
        )}
        {children}
        {tail !== "none" && (
          <svg
            width={60}
            height={48}
            style={{
              position: "absolute",
              bottom: -38,
              left: tail === "left" || tail === "down-left" ? 50 : undefined,
              right: tail === "right" || tail === "down-right" ? 50 : undefined,
              transform: tail === "right" || tail === "down-right" ? "scaleX(-1)" : undefined,
            }}
          >
            <path d="M 0,0 L 50,0 Q 22,14 8,46 Q 12,18 0,0 Z" fill={bg} />
          </svg>
        )}
        {(state === "correct" || state === "wrong") && (
          <div
            style={{
              position: "absolute",
              right: -22,
              top: -22,
              width: 74,
              height: 74,
              borderRadius: 37,
              background: state === "correct" ? C.mint : C.red,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              boxShadow: "0 6px 14px rgba(0,0,0,0.2)",
              border: "5px solid #fff",
            }}
          >
            <svg width={40} height={40} viewBox="0 0 40 40">
              {state === "correct" ? (
                <path d="M 8,21 L 17,30 L 33,11" stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              ) : (
                <path d="M 10,10 L 30,30 M 30,10 L 10,30" stroke="#fff" strokeWidth={7} strokeLinecap="round" />
              )}
            </svg>
          </div>
        )}
      </div>
    </div>
  );
};

/** Pikiran (thought bubble) */
export const Thought: React.FC<{ x: number; y: number; w: number; p: number; children: React.ReactNode }> = ({ x, y, w, p, children }) => {
  if (p <= 0.001) return null;
  return (
    <div style={{ ...abs(x, y), width: w, transform: `scale(${p})`, transformOrigin: "30% 120%", opacity: Math.min(1, p * 1.5) }}>
      <div
        style={{
          background: "#fff",
          borderRadius: 999,
          padding: "34px 40px",
          textAlign: "center",
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: 48,
          color: C.ink,
          boxShadow: "0 14px 0 rgba(120,60,80,0.12), 0 18px 40px rgba(120,60,80,0.16)",
        }}
      >
        {children}
      </div>
      <div style={{ position: "absolute", left: "26%", bottom: -46, width: 40, height: 40, borderRadius: 20, background: "#fff", boxShadow: "0 8px 18px rgba(120,60,80,0.15)" }} />
      <div style={{ position: "absolute", left: "21%", bottom: -84, width: 24, height: 24, borderRadius: 12, background: "#fff", boxShadow: "0 8px 18px rgba(120,60,80,0.15)" }} />
    </div>
  );
};

/** Label judul pil di atas */
export const Pill: React.FC<{ x: number; y: number; p: number; bg: string; children: React.ReactNode; size?: number; rot?: number; color?: string }> = ({
  x,
  y,
  p,
  bg,
  children,
  size = 52,
  rot = 0,
  color = "#fff",
}) => {
  if (p <= 0.001) return null;
  return (
    <div style={{ ...abs(0, y), width: 1080, display: "flex", justifyContent: "center", transform: `translateX(${x - 540}px)` }}>
      <div
        style={{
          transform: `scale(${p}) rotate(${rot}deg)`,
          opacity: Math.min(1, p * 1.5),
          background: bg,
          color,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: size,
          padding: "16px 38px 20px",
          borderRadius: 999,
          letterSpacing: 1,
          boxShadow: "inset 0 -7px 0 rgba(0,0,0,0.14), 0 12px 26px rgba(80,30,50,0.22)",
          whiteSpace: "nowrap",
        }}
      >
        {children}
      </div>
    </div>
  );
};

/** Kursor tangan yang mengetuk (interaktif) */
export const TapHand: React.FC<{ x: number; y: number; press: number; ripple: number; opacity: number }> = ({ x, y, press, ripple, opacity }) => {
  if (opacity <= 0.01) return null;
  return (
    <div style={{ ...abs(x - 30, y - 10), opacity, pointerEvents: "none" }}>
      {ripple > 0 && ripple < 1 && (
        <div
          style={{
            position: "absolute",
            left: 30 - 70 * ripple - 10,
            top: 10 - 70 * ripple - 10,
            width: 140 * ripple + 20,
            height: 140 * ripple + 20,
            borderRadius: "50%",
            border: `${8 * (1 - ripple)}px solid rgba(255,255,255,${1 - ripple})`,
            boxShadow: `0 0 0 ${4 * (1 - ripple)}px rgba(61,155,233,${0.6 * (1 - ripple)})`,
          }}
        />
      )}
      <svg width={120} height={150} viewBox="0 0 120 150" style={{ transform: `scale(${1 - press * 0.12})`, transformOrigin: "30px 10px", filter: "drop-shadow(0 8px 10px rgba(0,0,0,0.25))" }}>
        <path
          d="M 22,8 C 22,0 38,0 38,8 L 38,60 L 44,58 C 46,50 60,50 60,60 L 64,62 C 66,54 80,54 80,64 L 84,68 C 86,60 100,62 100,72 L 100,110 C 100,132 84,146 62,146 L 52,146 C 36,146 26,138 18,124 L 4,96 C 0,88 10,80 18,86 L 22,92 Z"
          fill="#fff"
          stroke={C.ink}
          strokeWidth={6}
          strokeLinejoin="round"
        />
      </svg>
    </div>
  );
};

/** Stempel besar (SALAH!, FAKTA!) */
export const Stamp: React.FC<{ p: number; text: string; color: string; x?: number; y?: number; rot?: number; size?: number }> = ({ p, text, color, x = 540, y = 600, rot = -8, size = 150 }) => {
  if (p <= 0.001) return null;
  const s = 2.2 - 1.2 * Math.min(1, p);
  return (
    <div style={{ ...abs(0, y - size * 0.75), width: 1080, display: "flex", justifyContent: "center", transform: `translateX(${x - 540}px)` }}>
      <div
        style={{
          transform: `scale(${s}) rotate(${rot}deg)`,
          opacity: Math.min(1, p * 2),
          border: `14px solid ${color}`,
          borderRadius: 34,
          padding: "6px 46px 14px",
          color,
          background: "rgba(255,255,255,0.92)",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: size,
          letterSpacing: 4,
          boxShadow: "0 20px 50px rgba(0,0,0,0.18)",
        }}
      >
        {text}
      </div>
    </div>
  );
};

export const CartButton: React.FC<{ x: number; y: number; p: number; pulse: number; text?: string }> = ({ x, y, p, pulse, text = "Cek keranjang kuning" }) => {
  if (p <= 0.001) return null;
  return (
    <div style={{ ...abs(0, y), width: 1080, display: "flex", justifyContent: "center", transform: `translateX(${x - 540}px)` }}>
      <div
        style={{
          transform: `scale(${p * (1 + pulse * 0.05)})`,
          display: "flex",
          alignItems: "center",
          gap: 18,
          background: "linear-gradient(180deg,#FFD84D,#FFB800)",
          color: "#4A2A00",
          padding: "18px 40px 22px 26px",
          borderRadius: 999,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 46,
          boxShadow: `inset 0 -7px 0 rgba(150,80,0,0.25), 0 14px 30px rgba(200,120,0,0.35), 0 0 0 ${pulse * 14}px rgba(255,200,40,${0.35 * (1 - pulse)})`,
          whiteSpace: "nowrap",
        }}
      >
        <svg width={64} height={56} viewBox="0 0 64 56">
          <path d="M 4,6 L 13,6 L 20,36 L 52,36 L 58,14 L 16,14" stroke="#4A2A00" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          <circle cx={24} cy={47} r={5.5} fill="#4A2A00" />
          <circle cx={48} cy={47} r={5.5} fill="#4A2A00" />
        </svg>
        {text}
      </div>
    </div>
  );
};
