import React from "react";
import { random } from "remotion";
import { C, FONT } from "./ui";
import { clamp01, ease, outBack } from "./util";

const card: React.CSSProperties = {
  background: "#fff",
  borderRadius: 36,
  boxShadow: "0 14px 0 rgba(120,60,80,0.12), 0 22px 44px rgba(120,60,80,0.18)",
  fontFamily: FONT,
  color: C.ink,
};

// ---------------------------------------------------------------- ikon produk
export const IconCleanser: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <svg width={110 * s} height={150 * s} viewBox="0 0 110 150">
    <rect x={44} y={6} width={22} height={26} rx={4} fill="#8AC9C0" />
    <path d="M 66,14 L 92,14 L 92,22 L 66,22 Z" fill="#8AC9C0" />
    <rect x={38} y={30} width={34} height={14} rx={4} fill="#6FB8AE" />
    <rect x={18} y={44} width={74} height={100} rx={26} fill="#CDEFE8" stroke="#6FB8AE" strokeWidth={5} />
    <rect x={30} y={78} width={50} height={34} rx={10} fill="#fff" />
    <circle cx={44} cy={95} r={6} fill="#9FD6CF" />
    <circle cx={60} cy={92} r={4} fill="#9FD6CF" />
    <path d="M 30,58 Q 34,52 42,52" stroke="#fff" strokeWidth={5} fill="none" strokeLinecap="round" />
  </svg>
);

export const IconJar: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <svg width={140 * s} height={120 * s} viewBox="0 0 140 120">
    <rect x={18} y={14} width={104} height={32} rx={12} fill="#F48FA9" />
    <rect x={12} y={42} width={116} height={70} rx={24} fill="#FFE3EA" stroke="#F48FA9" strokeWidth={5} />
    <path d="M 70,62 C 78,72 80,78 80,84 A 10,10 0 0 1 60,84 C 60,78 62,72 70,62 Z" fill="#7CC6EC" />
    <path d="M 26,56 Q 30,50 40,50" stroke="#fff" strokeWidth={5} fill="none" strokeLinecap="round" />
  </svg>
);

export const IconSunscreen: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <svg width={90 * s} height={160 * s} viewBox="0 0 90 160">
    <rect x={26} y={128} width={38} height={26} rx={6} fill="#F2A33A" />
    <path d="M 14,16 L 76,16 L 68,130 L 22,130 Z" fill="#FFE7A8" stroke="#F2A33A" strokeWidth={5} strokeLinejoin="round" />
    <rect x={10} y={6} width={70} height={14} rx={4} fill="#F2A33A" />
    <circle cx={45} cy={62} r={15} fill="#FFB52E" />
    {Array.from({ length: 8 }).map((_, i) => (
      <line key={i} x1={45} y1={62} x2={45 + Math.cos((i * Math.PI) / 4) * 26} y2={62 + Math.sin((i * Math.PI) / 4) * 26} stroke="#FFB52E" strokeWidth={4} strokeLinecap="round" />
    ))}
    <text x={45} y={110} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={20} fill="#B9701A">
      SPF
    </text>
  </svg>
);

export const IconMask: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <svg width={120 * s} height={140 * s} viewBox="0 0 120 140">
    <path d="M 60,8 C 100,8 112,40 112,70 C 112,108 88,132 60,132 C 32,132 8,108 8,70 C 8,40 20,8 60,8 Z" fill="#EAF7FF" stroke="#8CCBEA" strokeWidth={5} />
    <ellipse cx={38} cy={58} rx={15} ry={9} fill="#BFE0F2" />
    <ellipse cx={82} cy={58} rx={15} ry={9} fill="#BFE0F2" />
    <ellipse cx={60} cy={102} rx={18} ry={9} fill="#BFE0F2" />
    <path d="M 56,70 Q 60,84 64,70" stroke="#BFE0F2" strokeWidth={5} fill="none" />
  </svg>
);

export const Drop: React.FC<{ s?: number; color?: string }> = ({ s = 1, color = "#5DB8F0" }) => (
  <svg width={50 * s} height={64 * s} viewBox="0 0 50 64">
    <path d="M 25,2 C 38,20 46,32 46,42 A 21,21 0 0 1 4,42 C 4,32 12,20 25,2 Z" fill={color} />
    <ellipse cx={17} cy={40} rx={5} ry={8} fill="#fff" opacity={0.7} />
  </svg>
);

export const Check: React.FC<{ p: number; size?: number; color?: string }> = ({ p, size = 70, color = C.mint }) => (
  <div
    style={{
      width: size,
      height: size,
      borderRadius: size / 2,
      background: color,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      transform: `scale(${p})`,
      boxShadow: "inset 0 -5px 0 rgba(0,0,0,0.15)",
      flex: "none",
    }}
  >
    <svg width={size * 0.6} height={size * 0.6} viewBox="0 0 40 40">
      <path d="M 8,21 L 17,30 L 33,11" stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={40} strokeDashoffset={40 * (1 - clamp01(p))} />
    </svg>
  </div>
);

// ---------------------------------------------------------------- kalender
export const Calendar: React.FC<{ t: number; start: number; p: number }> = ({ t, start, p }) => {
  if (p <= 0.001) return null;
  const days = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"];
  return (
    <div style={{ position: "absolute", left: 90, top: 300, width: 820, transform: `scale(${p})`, transformOrigin: "center top" }}>
      <div style={{ ...card, padding: "26px 30px 34px" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 16, fontWeight: 900, fontSize: 44, marginBottom: 20 }}>
          <span style={{ background: C.sky, color: "#fff", borderRadius: 18, padding: "4px 18px", fontSize: 36 }}>Rutin</span>
          Cuci muka tiap hari
        </div>
        <div style={{ display: "flex", justifyContent: "space-between" }}>
          {days.map((d, i) => {
            const c = outBack(clamp01((t - start - i * 0.24) / 0.3));
            return (
              <div key={d} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
                <div style={{ fontWeight: 800, fontSize: 30, color: "#9B7B88" }}>{d}</div>
                <div style={{ width: 92, height: 92, borderRadius: 26, background: "#F4EEF6", display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <Check p={c} size={70} color={C.sky} />
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};

// ---------------------------------------------------------------- kartu tersangka
export const SuspectCard: React.FC<{
  x: number;
  y: number;
  w: number;
  n: number;
  flip: number; // 0 = siluet "?", 1 = terungkap
  title: string;
  icon: React.ReactNode;
  p: number;
  active?: boolean;
}> = ({ x, y, w, n, flip, title, icon, p, active }) => {
  if (p <= 0.001) return null;
  const h = w * 1.25;
  const showFront = flip > 0.5;
  const sx = Math.abs(Math.cos(flip * Math.PI));
  return (
    <div style={{ position: "absolute", left: x, top: y, width: w, height: h, transform: `translateY(${(1 - p) * 300}px) scale(${Math.min(1, p)})`, opacity: Math.min(1, p * 2) }}>
      <div
        style={{
          ...card,
          width: "100%",
          height: "100%",
          borderRadius: w * 0.12,
          transform: `scaleX(${Math.max(0.02, sx)})`,
          background: showFront ? "#fff" : "#3B3450",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          position: "relative",
          boxShadow: active ? `0 0 0 ${w * 0.03}px ${C.yellow}, 0 22px 44px rgba(120,60,80,0.25)` : card.boxShadow,
        }}
      >
        <div
          style={{
            position: "absolute",
            top: w * 0.05,
            left: w * 0.05,
            width: w * 0.2,
            height: w * 0.2,
            borderRadius: w * 0.1,
            background: C.pink,
            color: "#fff",
            fontWeight: 900,
            fontSize: w * 0.13,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          {n}
        </div>
        {showFront ? (
          <>
            <div style={{ transform: `scale(${w / 300})` }}>{icon}</div>
            <div style={{ fontWeight: 900, fontSize: w * 0.12, textAlign: "center", lineHeight: 1.05, marginTop: w * 0.05, padding: "0 6%" }}>{title}</div>
          </>
        ) : (
          <svg width={w * 0.6} height={w * 0.8} viewBox="0 0 120 160">
            <circle cx={60} cy={48} r={34} fill="#5B5375" />
            <path d="M 6,160 C 6,110 30,92 60,92 C 90,92 114,110 114,160 Z" fill="#5B5375" />
            <text x={60} y={64} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={50} fill="#FFC531">
              ?
            </text>
          </svg>
        )}
      </div>
    </div>
  );
};

// ikon kecil untuk kartu
export const IconCells: React.FC = () => (
  <svg width={190} height={120} viewBox="0 0 190 120">
    <rect x={10} y={70} width={170} height={44} rx={10} fill="#F6C6AA" />
    {[
      [20, 52, -8],
      [58, 46, 6],
      [96, 54, -4],
      [134, 44, 9],
      [40, 30, 12],
      [86, 26, -10],
      [124, 22, 4],
    ].map(([x, y, r], i) => (
      <rect key={i} x={x} y={y} width={44} height={24} rx={9} fill={i % 2 ? "#D9C2B3" : "#CBB2A2"} stroke="#B0978A" strokeWidth={3} transform={`rotate(${r} ${x + 22} ${y + 12})`} />
    ))}
  </svg>
);

export const IconSun: React.FC<{ s?: number; spin?: number }> = ({ s = 1, spin = 0 }) => (
  <svg width={160 * s} height={160 * s} viewBox="0 0 160 160">
    <g transform={`rotate(${spin} 80 80)`}>
      {Array.from({ length: 12 }).map((_, i) => {
        const a = (i * Math.PI) / 6;
        return <line key={i} x1={80 + Math.cos(a) * 52} y1={80 + Math.sin(a) * 52} x2={80 + Math.cos(a) * 74} y2={80 + Math.sin(a) * 74} stroke="#FFB21E" strokeWidth={9} strokeLinecap="round" />;
      })}
    </g>
    <circle cx={80} cy={80} r={44} fill="#FFC93B" />
    <circle cx={80} cy={80} r={34} fill="#FFD866" />
    <path d="M 64,86 Q 80,100 96,86" stroke="#C97B12" strokeWidth={5} fill="none" strokeLinecap="round" />
    <circle cx={66} cy={72} r={5} fill="#C97B12" />
    <circle cx={94} cy={72} r={5} fill="#C97B12" />
  </svg>
);

export const IconDehydr: React.FC = () => (
  <svg width={170} height={130} viewBox="0 0 170 130">
    <path d="M 60,8 C 80,36 92,52 92,70 A 32,32 0 0 1 28,70 C 28,52 40,36 60,8 Z" fill="#CFE9F7" stroke="#5DB8F0" strokeWidth={5} />
    <path d="M 28,74 L 92,74 A 32,32 0 0 1 28,74 Z" fill="#5DB8F0" />
    <path d="M 118,40 C 128,54 134,62 134,72 A 16,16 0 0 1 102,72 C 102,62 108,54 118,40 Z" fill="#FFD866" stroke="#E8A21A" strokeWidth={4} />
    <path d="M 40,110 l 14,-10 l 10,12 l 14,-12 l 12,10" stroke="#C99A80" strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

// ---------------------------------------------------------------- penampang kulit 2.5D
export const SkinSlab: React.FC<{ t: number; cellsT: number; raysT: number; p: number }> = ({ t, cellsT, raysT, p }) => {
  if (p <= 0.001) return null;
  const W = 760;
  const ox = 70;
  const oy = 560;
  const depth = 90; // tebal sisi atas (kesan 3D ringan)
  const topY = oy;
  // sel kulit mati menumpuk
  const cells = Array.from({ length: 16 }).map((_, i) => {
    const row = i < 9 ? 0 : 1;
    const col = row === 0 ? i : i - 9;
    const x = ox + 40 + col * (row === 0 ? 78 : 92) + (row ? 40 : 0);
    const y = topY + 6 - row * 26 + random(`cy${i}`) * 10;
    const r = (random(`cr${i}`) - 0.5) * 22;
    const appear = outBack(clamp01((t - cellsT - i * 0.06) / 0.35));
    return { x, y, r, appear, i };
  });
  const rays = [0, 1, 2];
  return (
    <svg width={1080} height={1100} style={{ position: "absolute", left: 0, top: 0, opacity: Math.min(1, p * 1.5), transform: `translateY(${(1 - Math.min(1, p)) * 80}px)` }}>
      <defs>
        <linearGradient id="dermis" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#F7C9AE" />
          <stop offset="1" stopColor="#E9A88B" />
        </linearGradient>
      </defs>
      {/* sisi atas miring */}
      <path d={`M ${ox},${topY} L ${ox + W},${topY} L ${ox + W - 60},${topY - depth} L ${ox + 60},${topY - depth} Z`} fill="#FBD9C6" />
      {/* sisi depan: lapisan */}
      <rect x={ox} y={topY} width={W} height={60} fill="#F9D2BC" />
      <rect x={ox} y={topY + 60} width={W} height={130} fill="url(#dermis)" />
      <rect x={ox} y={topY + 190} width={W} height={150} fill="#F4E3C6" />
      {Array.from({ length: 9 }).map((_, i) => (
        <circle key={i} cx={ox + 50 + i * 85} cy={topY + 270 + (i % 2) * 20} r={30} fill="#FFF1D8" stroke="#EDD5AE" strokeWidth={3} />
      ))}
      <path d={`M ${ox + 120},${topY + 70} q 30,60 0,120 M ${ox + 420},${topY + 70} q -30,60 0,120 M ${ox + 640},${topY + 70} q 30,60 0,120`} stroke="#E07C78" strokeWidth={6} fill="none" opacity={0.6} />
      <text x={ox + W - 20} y={topY + 44} textAnchor="end" fontFamily={FONT} fontWeight={800} fontSize={30} fill="#B07A62">
        Epidermis
      </text>
      <text x={ox + W - 20} y={topY + 140} textAnchor="end" fontFamily={FONT} fontWeight={800} fontSize={30} fill="#A7614B">
        Dermis
      </text>
      {/* sel kulit mati */}
      {cells.map((c) => (
        <g key={c.i} transform={`translate(${c.x + 34},${c.y - 4 - (1 - c.appear) * 120}) rotate(${c.r}) scale(${Math.max(0, c.appear)})`}>
          <rect x={-36} y={-14} width={72} height={28} rx={11} fill={c.i % 2 ? "#D8C3B4" : "#C9B1A1"} stroke="#A99183" strokeWidth={3} />
          <path d="M -20,-2 l 10,4 M 8,-4 l 12,3" stroke="#A99183" strokeWidth={2.5} />
        </g>
      ))}
      {/* sinar cahaya: datang lalu terpantul acak */}
      {rays.map((i) => {
        const k = clamp01((t - raysT - i * 0.18) / 0.5);
        const k2 = clamp01((t - raysT - i * 0.18 - 0.5) / 0.6);
        const x0 = ox + 140 + i * 230;
        const sy = topY - 200;
        const hitY = topY - 30;
        const ang = [-150, -70, -120][i];
        const len = 170 * ease(k2);
        const ex = x0 + Math.cos((ang * Math.PI) / 180) * len;
        const ey = hitY + Math.sin((ang * Math.PI) / 180) * len;
        return (
          <g key={i} opacity={k > 0 ? 1 : 0}>
            <line x1={x0 - 90} y1={sy} x2={x0 - 90 + 90 * ease(k)} y2={sy + (hitY - sy) * ease(k)} stroke="#FFC531" strokeWidth={12} strokeLinecap="round" />
            {k2 > 0 && <line x1={x0} y1={hitY} x2={ex} y2={ey} stroke="#FFC531" strokeWidth={10} strokeLinecap="round" strokeDasharray="4 18" opacity={0.9} />}
            {k2 > 0 && <circle cx={x0} cy={hitY} r={14 + 16 * (1 - k2)} fill="#FFE27A" opacity={1 - k2 * 0.6} />}
          </g>
        );
      })}
    </svg>
  );
};

// ---------------------------------------------------------------- tabung ukur (gauge)
export const Gauge: React.FC<{ x: number; y: number; level: number; color: string; label: string; icon: React.ReactNode; p: number; warn?: number }> = ({ x, y, level, color, label, icon, p, warn = 0 }) => {
  if (p <= 0.001) return null;
  const H = 300;
  return (
    <div style={{ position: "absolute", left: x, top: y, width: 200, transform: `scale(${p})`, transformOrigin: "center bottom", fontFamily: FONT, textAlign: "center" }}>
      <div style={{ display: "flex", justifyContent: "center", marginBottom: 8 }}>{icon}</div>
      <div style={{ position: "relative", margin: "0 auto", width: 120, height: H, borderRadius: 60, background: "#fff", boxShadow: `0 0 0 8px #fff, 0 14px 30px rgba(120,60,80,0.2), 0 0 0 ${8 + warn * 10}px rgba(232,67,75,${warn * 0.5})`, overflow: "hidden" }}>
        <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: `${level * 100}%`, background: color, borderRadius: "0 0 60px 60px" }}>
          <div style={{ position: "absolute", top: -10, left: 0, right: 0, height: 20, borderRadius: 10, background: "rgba(255,255,255,0.45)" }} />
        </div>
        {[0.25, 0.5, 0.75].map((m) => (
          <div key={m} style={{ position: "absolute", left: 0, width: 34, bottom: `${m * 100}%`, height: 5, background: "rgba(60,30,40,0.18)" }} />
        ))}
      </div>
      <div style={{ marginTop: 16, fontWeight: 900, fontSize: 44, color: C.ink }}>{label}</div>
    </div>
  );
};

// ---------------------------------------------------------------- produk: sachet masker (generik)
export const MaskSachet: React.FC<{ shine: number; tilt: number }> = ({ shine, tilt }) => (
  <svg width={460} height={620} viewBox="0 0 460 620" style={{ transform: `perspective(1200px) rotateY(${tilt}deg)`, filter: "drop-shadow(0 30px 40px rgba(90,40,70,0.3))" }}>
    <defs>
      <linearGradient id="sachet" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#BFE6FF" />
        <stop offset="0.55" stopColor="#7FC8F2" />
        <stop offset="1" stopColor="#5AA9E0" />
      </linearGradient>
      <clipPath id="sachetClip">
        <path d="M 30,20 L 430,20 L 440,600 L 20,600 Z" />
      </clipPath>
    </defs>
    <path d="M 30,20 L 430,20 L 440,600 L 20,600 Z" fill="url(#sachet)" />
    <path d="M 30,20 L 430,20 L 431,56 L 29,56 Z" fill="#fff" opacity={0.35} />
    {Array.from({ length: 20 }).map((_, i) => (
      <line key={i} x1={36 + i * 20} y1={22} x2={36 + i * 20} y2={52} stroke="#fff" strokeWidth={3} opacity={0.5} />
    ))}
    <g transform="translate(230,250)">
      <circle r={120} fill="#fff" opacity={0.25} />
      <path d="M 0,-110 C 60,-110 88,-60 88,-6 C 88,60 50,104 0,104 C -50,104 -88,60 -88,-6 C -88,-60 -60,-110 0,-110 Z" fill="#fff" />
      <ellipse cx={-34} cy={-26} rx={20} ry={12} fill="#BFE6FF" />
      <ellipse cx={34} cy={-26} rx={20} ry={12} fill="#BFE6FF" />
      <ellipse cx={0} cy={50} rx={24} ry={12} fill="#BFE6FF" />
      <path d="M 120,-80 C 132,-62 138,-52 138,-42 A 18,18 0 0 1 102,-42 C 102,-52 108,-62 120,-80 Z" fill="#fff" />
    </g>
    <text x={230} y={448} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={58} fill="#fff">
      HYDRATING
    </text>
    <text x={230} y={506} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={40} fill="#EAF7FF">
      Face Sheet Mask
    </text>
    <rect x={130} y={530} width={200} height={40} rx={20} fill="#fff" opacity={0.9} />
    <text x={230} y={559} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={24} fill="#3D8FCB">
      MELEMBAPKAN
    </text>
    <g clipPath="url(#sachetClip)">
      <rect x={-200 + shine * 900} y={-50} width={90} height={760} fill="#fff" opacity={0.35} transform={`rotate(20 ${-155 + shine * 900} 300)`} />
    </g>
  </svg>
);

export const Sparkles: React.FC<{ t: number; t0: number; x: number; y: number; spread?: number }> = ({ t, t0, x, y, spread = 360 }) => {
  const k = (t - t0) / 1.1;
  if (k < 0 || k > 1) return null;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", left: 0, top: 0, pointerEvents: "none" }}>
      {Array.from({ length: 14 }).map((_, i) => {
        const a = random(`sa${i}`) * Math.PI * 2;
        const r = spread * (0.4 + random(`sr${i}`) * 0.6) * ease(k);
        const s = (1 - k) * (10 + random(`ss${i}`) * 14);
        const cx = x + Math.cos(a) * r;
        const cy = y + Math.sin(a) * r * 0.7;
        const col = [C.yellow, C.pink, C.mint, C.sky][i % 4];
        return <path key={i} d={`M ${cx},${cy - s * 2} L ${cx + s * 0.6},${cy - s * 0.6} L ${cx + s * 2},${cy} L ${cx + s * 0.6},${cy + s * 0.6} L ${cx},${cy + s * 2} L ${cx - s * 0.6},${cy + s * 0.6} L ${cx - s * 2},${cy} L ${cx - s * 0.6},${cy - s * 0.6} Z`} fill={col} />;
      })}
    </svg>
  );
};
