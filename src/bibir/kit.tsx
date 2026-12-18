// Kit video "Bibir Kering Makin Pecah-Pecah": bibir close-up detail, karakter (Chibi2 + lengan berpose), props generik, latar berangin.
// Semua bentuk tetap; gerak hidup hanya lewat transform (translate/rotate/scale), opacity, dash, partikel.
import React from "react";
import { K, SANS, SERIF, Spark, ip, rnd } from "../cakey/kit";
import { Chibi2, Ex, Look2 } from "../fpink/chars2";

export const INK = "#2B1D3A";
export const BB = {
  coral: "#FF6B5B", coral2: "#FFD5CC", peach: "#FFB38A", peach2: "#FFEADF", cream: "#FFF7F0", lip: "#E2566F", lipD: "#A92F4B",
  dry: "#E29A9C", dryD: "#BC5E6E", mint: "#5FC9AE", mint2: "#DCF5EC", sky: "#CFE8FF", navy: "#2F3B73", navy2: "#4B5BA3", gold: "#FFC93C",
  blue: "#5AB8F0", blue2: "#D7EEFF", skin: "#F9D9C4", skinD: "#E9B79C",
};

const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const mix = (a: string, b: string, p: number) => {
  const A = hex(a), B = hex(b);
  const q = Math.max(0, Math.min(1, p));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * q).toString(16).padStart(2, "0")).join("");
};
const cl = (x: number) => Math.max(0, Math.min(1, x));

// ================================================================== latar luar ruangan berangin (bukit, awan, daun terbang, garis angin)
export const Outdoor: React.FC<{ t: number; wind?: number; hill?: string; hill2?: string; leaf?: string; clouds?: boolean }> = ({
  t, wind = 1, hill = "#FFD9C2", hill2 = "#FFE9DC", leaf = BB.coral, clouds = true,
}) => (
  <g>
    {clouds
      ? [[160, 640, 1.0, 0], [820, 600, 0.8, 1], [520, 700, 0.6, 2]].map(([x, y, s, i]) => {
          const xx = ((x + t * (18 + i * 8) * wind) % 1300) - 110;
          return (
            <g key={i} transform={`translate(${xx} ${y + Math.sin(t * 0.8 + i) * 6}) scale(${s})`} opacity={0.75}>
              <path d="M-90 20 Q-100 -14 -64 -18 Q-56 -52 -16 -48 Q8 -74 42 -52 Q84 -56 86 -18 Q112 -10 104 20 Z" fill="#fff" />
              <path d="M-70 14 L90 14" stroke="#F5E6EE" strokeWidth={6} strokeLinecap="round" />
            </g>
          );
        })
      : null}
    <path d="M-20 1170 Q200 1060 430 1120 Q640 1170 820 1090 Q960 1040 1100 1100 L1100 1320 L-20 1320 Z" fill={hill2} />
    <path d="M-20 1215 Q260 1130 540 1190 Q800 1240 1100 1160 L1100 1320 L-20 1320 Z" fill={hill} />
    {/* rumput bergoyang (rotate di pangkal) */}
    {Array.from({ length: 9 }, (_, i) => {
      const x = 60 + i * 118 + rnd(`gx${i}`) * 30;
      const y = 1222 - Math.sin(i * 1.3) * 18;
      return (
        <g key={i} transform={`translate(${x} ${y}) rotate(${Math.sin(t * 3 + i) * 6 * wind + 8 * wind})`}>
          <path d="M0 0 Q-4 -24 -12 -40 Q2 -26 4 0 Z M6 0 Q8 -30 20 -46 Q12 -24 12 0 Z" fill={mix(hill, "#7BC59A", 0.6)} />
        </g>
      );
    })}
    {/* garis angin */}
    {wind > 0
      ? Array.from({ length: 5 }, (_, i) => {
          const y = 660 + i * 120 + rnd(`wy${i}`) * 50;
          const ph = (t * (0.55 + rnd(`wv${i}`) * 0.3) + rnd(`wp${i}`)) % 1;
          const x = -260 + ph * 1600;
          return (
            <g key={i} transform={`translate(${x} ${y})`} opacity={Math.sin(ph * Math.PI) * 0.7 * wind}>
              <path d="M0 0 Q60 -10 120 0 T240 0" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" />
              <path d="M40 22 Q90 14 150 22" fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={0.7} />
            </g>
          );
        })
      : null}
    {/* daun terbang */}
    {wind > 0
      ? Array.from({ length: 6 }, (_, i) => {
          const ph = (t * (0.32 + rnd(`lv${i}`) * 0.2) + rnd(`lp${i}`)) % 1;
          const x = -80 + ph * 1240;
          const y = 640 + rnd(`ly${i}`) * 560 + Math.sin(ph * 9 + i) * 40;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${ph * 720 + i * 50}) scale(${0.7 + rnd(`ls${i}`) * 0.5}, ${0.7 + Math.sin(t * 6 + i) * 0.25})`} opacity={0.85 * wind}>
              <path d="M-16 0 Q0 -14 18 0 Q0 14 -16 0 Z" fill={i % 2 ? leaf : "#8FCF8A"} stroke={INK} strokeWidth={2.5} />
              <path d="M-12 0 L14 0" stroke={INK} strokeWidth={1.6} opacity={0.5} />
            </g>
          );
        })
      : null}
  </g>
);

// ================================================================== tangan & lengan (dua segmen kaku, IK sederhana)
export type HandPose = "open" | "fist" | "point" | "pinch" | "flat" | "peace" | "thumb";
export const Hand: React.FC<{ pose: HandPose; skin?: string }> = ({ pose, skin = BB.skin }) => {
  const st = { fill: skin, stroke: INK, strokeWidth: 4.5, strokeLinejoin: "round" as const };
  const fingers = (ys: number[], len: number) => ys.map((y, i) => <rect key={i} x={28} y={y - 6} width={len - i * 3} height={12} rx={6} {...st} />);
  return (
    <g>
      {pose === "open" ? (
        <g>
          {[-17, -5, 7, 19].map((y, i) => (
            <rect key={i} x={26} y={y - 6} width={36 - Math.abs(i - 1.3) * 4} height={12} rx={6} transform={`rotate(${(i - 1.5) * 10} 26 ${y})`} {...st} />
          ))}
          <rect x={-2} y={-22} width={44} height={46} rx={18} {...st} />
          <rect x={10} y={-34} width={30} height={13} rx={6.5} transform="rotate(-40 10 -28)" {...st} />
        </g>
      ) : null}
      {pose === "flat" ? (
        <g>
          <rect x={-2} y={-21} width={78} height={42} rx={19} {...st} />
          <path d="M44 -9 L72 -9 M44 2 L74 2 M44 12 L70 12" stroke={INK} strokeWidth={2.5} opacity={0.35} strokeLinecap="round" />
          <rect x={8} y={-32} width={28} height={13} rx={6.5} transform="rotate(-25 8 -26)" {...st} />
        </g>
      ) : null}
      {pose === "fist" || pose === "point" || pose === "peace" || pose === "thumb" ? (
        <g>
          {pose === "point" ? <rect x={30} y={-20} width={44} height={13} rx={6.5} {...st} /> : null}
          {pose === "peace" ? (
            <g>
              <rect x={30} y={-21} width={42} height={13} rx={6.5} transform="rotate(-14 30 -15)" {...st} />
              <rect x={30} y={-8} width={40} height={13} rx={6.5} transform="rotate(10 30 -2)" {...st} />
            </g>
          ) : null}
          {pose === "thumb" ? <rect x={6} y={-52} width={14} height={36} rx={7} {...st} /> : null}
          <rect x={-2} y={-22} width={48} height={46} rx={20} {...st} />
          <path d="M30 -10 L44 -10 M30 2 L45 2 M30 13 L43 13" stroke={INK} strokeWidth={2.5} opacity={0.35} strokeLinecap="round" />
          {pose !== "thumb" ? <rect x={8} y={-28} width={30} height={13} rx={6.5} transform="rotate(12 8 -22)" {...st} /> : null}
        </g>
      ) : null}
      {pose === "pinch" ? (
        <g>
          <rect x={22} y={-22} width={40} height={12} rx={6} transform="rotate(22 22 -16)" {...st} />
          <rect x={-2} y={-22} width={44} height={46} rx={18} {...st} />
          <path d="M30 4 L44 4 M30 14 L42 14" stroke={INK} strokeWidth={2.5} opacity={0.35} strokeLinecap="round" />
          <rect x={16} y={4} width={40} height={13} rx={6.5} transform="rotate(-30 16 10)" {...st} />
        </g>
      ) : null}
    </g>
  );
};
export type ArmP = { to: [number, number]; pose?: HandPose; bend?: 1 | -1; hr?: number; hold?: React.ReactNode; holdBack?: boolean };
const L1 = 118, L2 = 108;
export const ArmIK: React.FC<{ s: [number, number]; a: ArmP; sleeve: string; skin: string }> = ({ s, a, sleeve, skin }) => {
  const [sx, sy] = s;
  let dx = a.to[0] - sx, dy = a.to[1] - sy;
  let d = Math.hypot(dx, dy);
  const dm = L1 + L2 - 2;
  if (d > dm) {
    dx *= dm / d; dy *= dm / d; d = dm;
  }
  d = Math.max(d, Math.abs(L1 - L2) + 6);
  const base = Math.atan2(dy, dx);
  const c = Math.max(-1, Math.min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)));
  const ea = base + (a.bend ?? 1) * Math.acos(c);
  const ex = sx + Math.cos(ea) * L1, ey = sy + Math.sin(ea) * L1;
  const hx = sx + dx, hy = sy + dy;
  const fa = (Math.atan2(hy - ey, hx - ex) * 180) / Math.PI;
  const dark = mix(sleeve, "#2B1D3A", 0.18);
  return (
    <g>
      {a.hold && a.holdBack ? <g transform={`translate(${hx} ${hy}) rotate(${fa + (a.hr ?? 0)})`}>{a.hold}</g> : null}
      <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} fill="none" stroke={INK} strokeWidth={62} strokeLinecap="round" strokeLinejoin="round" />
      <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} fill="none" stroke={sleeve} strokeWidth={50} strokeLinecap="round" strokeLinejoin="round" />
      <path d={`M${sx} ${sy} L${ex} ${ey}`} fill="none" stroke={dark} strokeWidth={10} strokeLinecap="round" opacity={0.35} transform="translate(4 8)" />
      <g transform={`translate(${hx} ${hy}) rotate(${fa})`}>
        <rect x={-30} y={-28} width={20} height={56} rx={9} fill={mix(sleeve, "#ffffff", 0.35)} stroke={INK} strokeWidth={4.5} />
        <g transform={`rotate(${a.hr ?? 0})`}>
          <Hand pose={a.pose ?? "open"} skin={skin} />
        </g>
      </g>
      {a.hold && !a.holdBack ? <g transform={`translate(${hx} ${hy}) rotate(${fa + (a.hr ?? 0)})`}>{a.hold}</g> : null}
    </g>
  );
};

/** karakter utama: Chibi2 + lengan IK + angin. Koordinat lokal chibi (wajah di 0,0; mulut ±(0,115); bahu ±150,236). */
export const Girl: React.FC<{ l: Look2; ex: Ex; L?: ArmP; R?: ArmP; sleeve?: string; behind?: boolean }> = ({ l, ex, L, R, sleeve, behind }) => {
  const sk = l.skin ?? BB.skin;
  const sv = sleeve ?? (l.outfit === "cardigan" ? l.pattern ?? "#F7B6CE" : l.outfit === "blazer" ? "#2F3A66" : l.top);
  const arms = (
    <>
      {L ? <ArmIK s={[-148, 238]} a={L} sleeve={sv} skin={sk} /> : null}
      {R ? <ArmIK s={[148, 238]} a={{ bend: -1, ...R }} sleeve={sv} skin={sk} /> : null}
    </>
  );
  return (
    <g>
      {behind ? arms : null}
      <Chibi2 l={l} ex={ex} />
      {behind ? null : arms}
    </g>
  );
};

// ================================================================== BIBIR close-up (lebar ±260, garis mulut di y≈18)
const UP = "M-260 12 C-205 -8 -135 -70 -62 -78 C-32 -82 -12 -62 0 -54 C12 -62 32 -82 62 -78 C135 -70 205 -8 260 12 C180 20 80 14 0 22 C-80 14 -180 20 -260 12 Z";
const LO = "M-260 12 C-180 20 -80 14 0 22 C80 14 180 20 260 12 C224 70 132 122 0 126 C-132 122 -224 70 -260 12 Z";
const LINE = "M-260 12 C-180 20 -80 14 0 22 C80 14 180 20 260 12";
const CR_LO = [-196, -140, -84, -30, 26, 82, 136, 190];
const CR_UP = [-170, -110, -46, 46, 112, 168];
const loThick = (x: number) => 104 * (1 - (x / 262) ** 2);
const upTop = (x: number) => {
  const ax = Math.abs(x);
  return ax < 62 ? -54 - (ax / 62) * 24 : -78 + ((ax - 62) / 198) ** 1.4 * 88;
};
export type LipsP = {
  t: number; id: string; dry?: number; crack?: number; widen?: number; lick?: number; wet?: number; gloss?: number; blood?: number;
  irr?: number; flake?: number; peel?: number; shield?: number; frame?: boolean; open?: number;
};
export const BigLips: React.FC<LipsP> = ({ t, id, dry = 0, crack = 0, widen = 0, lick = -1, wet = 0, gloss = 0, blood = 0, irr = 0, flake = 0, peel = 0, open = 0 }) => {
  const c1 = mix(BB.lip, BB.dry, dry);
  const c2 = mix(BB.lipD, BB.dryD, dry);
  const licking = lick > 0 && lick < 1;
  const tx = -300 + cl(lick) * 600;
  const mo = Math.max(open, licking ? Math.sin(lick * Math.PI) * 0.8 : 0);
  return (
    <g>
      <defs>
        <linearGradient id={`${id}u`} x1="0" y1="-80" x2="0" y2="22" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor={mix(c1, "#ffffff", 0.12)} />
          <stop offset="1" stopColor={c2} />
        </linearGradient>
        <linearGradient id={`${id}l`} x1="0" y1="22" x2="0" y2="126" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor={c2} />
          <stop offset="0.45" stopColor={c1} />
          <stop offset="1" stopColor={mix(c2, c1, 0.4)} />
        </linearGradient>
        <clipPath id={`${id}cu`}>
          <path d={UP} />
        </clipPath>
        <clipPath id={`${id}cl`}>
          <path d={LO} />
        </clipPath>
        <clipPath id={`${id}wet`}>
          <rect x={-300} y={-120} width={licking ? Math.max(0, tx + 300) : 600} height={300} />
        </clipPath>
      </defs>
      {/* iritasi di kulit sekitar */}
      {irr > 0 ? <ellipse cx={0} cy={22} rx={300} ry={150} fill="#FF7A8A" opacity={irr * 0.22} /> : null}
      {/* rongga mulut terbuka sedikit */}
      {mo > 0.02 ? <ellipse cx={0} cy={18} rx={200} ry={26 * mo} fill="#5A1326" /> : null}
      <g transform={`translate(0 ${-mo * 10})`}>
        <path d={UP} fill={`url(#${id}u)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
        <g clipPath={`url(#${id}cu)`}>
          {/* garis vertikal halus khas bibir */}
          {[-200, -150, -100, -60, -20, 20, 60, 100, 150, 200].map((x) => (
            <path key={x} d={`M${x} 16 Q${x + 4} -20 ${x * 1.04} -80`} stroke={c2} strokeWidth={3} opacity={0.25 + dry * 0.25} fill="none" />
          ))}
          <ellipse cx={-80} cy={-46} rx={60} ry={10} fill="#fff" opacity={0.22 * (1 - dry) + gloss * 0.5} transform="rotate(-10 -80 -46)" />
          <ellipse cx={90} cy={-44} rx={46} ry={8} fill="#fff" opacity={0.16 * (1 - dry) + gloss * 0.45} transform="rotate(10 90 -44)" />
        </g>
      </g>
      <g transform={`translate(0 ${mo * 12})`}>
        <path d={LO} fill={`url(#${id}l)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
        <g clipPath={`url(#${id}cl)`}>
          {[-210, -160, -110, -60, -20, 20, 60, 110, 160, 210].map((x) => (
            <path key={x} d={`M${x} 22 Q${x + 4} 70 ${x * 0.96} 126`} stroke={c2} strokeWidth={3} opacity={0.22 + dry * 0.25} fill="none" />
          ))}
          <ellipse cx={-40} cy={74} rx={110} ry={20} fill="#fff" opacity={0.18 * (1 - dry) + gloss * 0.55} />
          <ellipse cx={70} cy={90} rx={30} ry={8} fill="#fff" opacity={gloss * 0.7} />
        </g>
      </g>
      {!mo ? <path d={LINE} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" /> : null}
      {/* retakan rapi (terbuka lewat dash, melebar lewat strokeWidth) */}
      {crack > 0 ? (
        <g strokeLinecap="round" strokeLinejoin="round" fill="none">
          {CR_LO.map((x, i) => {
            const h = loThick(x) * (0.55 + rnd(`cl${i}`) * 0.3);
            const y0 = 22 - (Math.abs(x) / 260) ** 2 * 8 + 4 + mo * 12;
            const d = `M${x} ${y0} L${x + 5} ${y0 + h * 0.3} L${x - 3} ${y0 + h * 0.62} L${x + 2} ${y0 + h}`;
            const p = cl((crack - i * 0.05) * 1.6);
            return (
              <g key={i}>
                <path d={d} stroke={mix("#7A1E35", "#6B3A3A", dry)} strokeWidth={4 + widen * 7} strokeDasharray={260} strokeDashoffset={260 * (1 - p)} />
                {widen > 0.05 ? <path d={d} stroke="#4E0F22" strokeWidth={1.5 + widen * 3} strokeDasharray={260} strokeDashoffset={260 * (1 - p)} /> : null}
              </g>
            );
          })}
          {CR_UP.map((x, i) => {
            const y0 = 14 - mo * 10;
            const h = (y0 - upTop(x)) * (0.5 + rnd(`cu${i}`) * 0.3);
            const d = `M${x} ${y0} L${x - 4} ${y0 - h * 0.35} L${x + 3} ${y0 - h * 0.7} L${x - 1} ${y0 - h}`;
            const p = cl((crack - 0.15 - i * 0.05) * 1.6);
            return <path key={i} d={d} stroke={mix("#7A1E35", "#6B3A3A", dry)} strokeWidth={3.5 + widen * 5} strokeDasharray={200} strokeDashoffset={200 * (1 - p)} />;
          })}
        </g>
      ) : null}
      {/* serpihan kulit kering (terangkat di satu sisi) */}
      {flake > 0
        ? [[-150, 34, -1], [-60, 100, 1], [40, 30, 1], [120, 90, -1], [200, 40, -1], [-200, 50, 1], [-110, -30, 1], [130, -36, -1]].map(([x, y, sd], i) => {
            const lift = flake * (10 + rnd(`fl${i}`) * 20) + Math.sin(t * 3 + i) * 2 * flake;
            return (
              <g key={i} transform={`translate(${x} ${y + (y > 20 ? mo * 12 : -mo * 10)}) rotate(${sd * lift}) scale(${0.8 + rnd(`fs${i}`) * 0.5})`} opacity={cl(flake * 2)}>
                <path d="M0 0 L18 -6 L30 2 L22 12 L6 10 Z" fill="#F7DED7" stroke="#B9817E" strokeWidth={2.5} strokeLinejoin="round" />
                <path d="M4 3 L20 2" stroke="#fff" strokeWidth={2} opacity={0.8} strokeLinecap="round" />
              </g>
            );
          })
        : null}
      {/* kulit dikupas: potongan menempel di jari, terangkat dari bibir bawah */}
      {peel > 0 ? (
        <g transform={`translate(${36 + peel * 90} ${70 - peel * 150}) rotate(${-peel * 50})`}>
          <path d="M-30 -8 L24 -14 L36 4 L10 16 L-26 10 Z" fill="#F7DED7" stroke="#B9817E" strokeWidth={3} strokeLinejoin="round" />
          <path d="M-20 0 L20 -4" stroke="#fff" strokeWidth={3} opacity={0.8} strokeLinecap="round" />
        </g>
      ) : null}
      {peel > 0.2 ? <path d="M10 62 L60 58 L66 76 L20 82 Z" fill="#F06A80" stroke="#B23552" strokeWidth={3} strokeLinejoin="round" opacity={cl((peel - 0.2) * 3)} /> : null}
      {/* air liur: lapisan basah mengikuti lidah */}
      {wet > 0 ? (
        <g clipPath={`url(#${id}wet)`} opacity={wet}>
          <path d={UP} fill="#CDEBFF" opacity={0.35} />
          <path d={LO} fill="#CDEBFF" opacity={0.35} />
          <ellipse cx={-60} cy={-40} rx={80} ry={9} fill="#fff" opacity={0.8} />
          <ellipse cx={-30} cy={70} rx={140} ry={16} fill="#fff" opacity={0.75} />
          <ellipse cx={120} cy={60} rx={40} ry={9} fill="#fff" opacity={0.7} />
          {[[-180, 40], [-90, 96], [30, 104], [150, 80], [200, -10]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={5 + (i % 2) * 3} fill="#fff" opacity={0.85} />
          ))}
        </g>
      ) : null}
      {/* lip balm tebal mengilap */}
      {gloss > 0 ? (
        <g opacity={gloss}>
          <path d={LO} fill="#FFF3F5" opacity={0.18} />
          <path d="M-190 50 Q-40 92 130 60" fill="none" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.75} />
          <path d="M-120 -40 Q-80 -58 -40 -52" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.7} />
          <g transform={`translate(${-140 + ((t * 0.5) % 1) * 300} 60) rotate(${t * 90})`}>
            <Spark s={0.9 + Math.sin(t * 7) * 0.2} c="#fff" />
          </g>
        </g>
      ) : null}
      {/* iritasi: bintik merah lembut */}
      {irr > 0
        ? [[-170, 50], [-100, 90], [-20, 60], [70, 96], [150, 56], [-130, -30], [100, -34], [200, 20]].map(([x, y], i) => (
            <g key={i} transform={`translate(${x} ${y}) scale(${cl(irr * 2 - i * 0.1) * (1 + Math.sin(t * 5 + i) * 0.06)})`}>
              <circle r={14} fill="#FF3B5C" opacity={0.35} />
              <circle r={7} fill="#E0213F" opacity={0.6} />
            </g>
          ))
        : null}
      {/* tetes darah kecil (lucu, tidak seram) */}
      {blood > 0 ? (
        <g>
          <path d="M-90 46 L-84 66 L-92 84" fill="none" stroke="#C8102E" strokeWidth={5} strokeLinecap="round" opacity={cl(blood * 3)} />
          {(() => {
            const fall = cl((blood - 0.25) / 0.75);
            const y = 86 + fall * 70;
            const sq = 1 + Math.sin(fall * Math.PI) * 0.25;
            return (
              <g transform={`translate(-90 ${y}) scale(${cl(blood * 3) / sq * 0.9}, ${cl(blood * 3) * sq * 0.9})`}>
                <path d="M0 -20 C9 -7 15 2 15 10 C15 19 8 24 0 24 C-8 24 -15 19 -15 10 C-15 2 -9 -7 0 -20 Z" fill="#E3203F" stroke={INK} strokeWidth={3.5} />
                <ellipse cx={-5} cy={6} rx={3.5} ry={6} fill="#fff" opacity={0.8} />
              </g>
            );
          })()}
        </g>
      ) : null}
      {/* lidah menjilat */}
      {licking ? (
        <g transform={`translate(${tx} ${48 + Math.sin(lick * Math.PI * 2) * 6}) rotate(${-20 + lick * 40})`}>
          <path d="M-80 -30 C-20 -40 34 -38 58 -20 C80 -4 78 24 56 36 C32 50 -24 44 -80 34 Z" fill="#FF7E9C" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-60 -24 C-10 -30 30 -28 50 -14 C62 -4 64 8 60 16 C40 -6 0 -14 -60 -10 Z" fill="#FFA3B8" opacity={0.8} />
          <path d="M-56 4 Q-6 8 36 4" fill="none" stroke="#D9486C" strokeWidth={5} strokeLinecap="round" />
          <ellipse cx={22} cy={-20} rx={18} ry={6} fill="#fff" opacity={0.6} />
          <circle cx={56} cy={18} r={5} fill="#fff" opacity={0.7} />
        </g>
      ) : null}
    </g>
  );
};

/** kulit wajah di sekitar bibir (hidung bawah, philtrum, dagu) untuk close-up */
export const LipSkin: React.FC<{ w: number; h: number; id: string; skin?: string }> = ({ w, h, id, skin = BB.skin }) => (
  <g>
    <defs>
      <radialGradient id={`${id}sk`} cx="50%" cy="45%" r="70%">
        <stop offset="0" stopColor={mix(skin, "#ffffff", 0.3)} />
        <stop offset="0.7" stopColor={skin} />
        <stop offset="1" stopColor={mix(skin, "#C98B67", 0.45)} />
      </radialGradient>
    </defs>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} fill={`url(#${id}sk)`} />
    <path d={`M-90 ${-h / 2} Q-70 ${-h / 2 + 70} -40 ${-h / 2 + 86} Q0 ${-h / 2 + 100} 40 ${-h / 2 + 86} Q70 ${-h / 2 + 70} 90 ${-h / 2}`} fill={mix(skin, "#C98B67", 0.25)} />
    <ellipse cx={-34} cy={-h / 2 + 62} rx={18} ry={10} fill={mix(skin, "#6B3A3A", 0.45)} />
    <ellipse cx={34} cy={-h / 2 + 62} rx={18} ry={10} fill={mix(skin, "#6B3A3A", 0.45)} />
    <path d={`M-22 ${-h / 2 + 100} Q0 ${-h / 2 + 150} -16 ${-h / 2 + 182} M22 ${-h / 2 + 100} Q0 ${-h / 2 + 150} 16 ${-h / 2 + 182}`} fill="none" stroke={mix(skin, "#B9805E", 0.4)} strokeWidth={5} strokeLinecap="round" opacity={0.6} />
    <path d={`M-170 ${h / 2 - 40} Q0 ${h / 2 - 90} 170 ${h / 2 - 40}`} fill="none" stroke={mix(skin, "#B9805E", 0.5)} strokeWidth={6} strokeLinecap="round" opacity={0.5} />
    <ellipse cx={-230} cy={0} rx={70} ry={40} fill="#FF6F99" opacity={0.16} />
    <ellipse cx={230} cy={0} rx={70} ry={40} fill="#FF6F99" opacity={0.16} />
  </g>
);

// ================================================================== props generik (tanpa merek)
/** pot lip balm kaleng: lid = 0 tertutup .. 1 terbuka (tutup terbang ke atas-kanan) */
export const BalmPot: React.FC<{ t: number; lid: number; s?: number; scoop?: number }> = ({ t, lid, s = 1, scoop = 0 }) => (
  <g transform={`scale(${s})`}>
    <defs>
      <linearGradient id="bpmetal" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#C9C3D6" />
        <stop offset="0.25" stopColor="#FFFFFF" />
        <stop offset="0.55" stopColor="#DAD5E6" />
        <stop offset="0.85" stopColor="#A9A2BC" />
        <stop offset="1" stopColor="#D8D3E3" />
      </linearGradient>
      <radialGradient id="bpbalm" cx="40%" cy="35%" r="70%">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="0.6" stopColor="#FFE9DE" />
        <stop offset="1" stopColor="#F6C9B6" />
      </radialGradient>
    </defs>
    <ellipse cx={0} cy={118} rx={190} ry={26} fill={INK} opacity={0.14} />
    {/* badan kaleng */}
    <path d="M-170 0 L-170 90 Q0 140 170 90 L170 0 Z" fill="url(#bpmetal)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    {/* label melingkar */}
    <path d="M-170 22 Q0 70 170 22 L170 72 Q0 120 -170 72 Z" fill={BB.coral} stroke={INK} strokeWidth={4} />
    <text x={0} y={78} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff" letterSpacing={3}>
      LIP BALM
    </text>
    <path d="M-150 30 Q0 74 150 30" fill="none" stroke="#fff" strokeWidth={2.5} opacity={0.6} strokeDasharray="6 6" />
    <ellipse cx={0} cy={0} rx={170} ry={44} fill="#EDEAF4" stroke={INK} strokeWidth={6} />
    <ellipse cx={0} cy={4} rx={150} ry={34} fill="url(#bpbalm)" stroke={mix("#F6C9B6", INK, 0.3)} strokeWidth={3} />
    {/* isi balm: kilap + bekas colek */}
    <path d="M-90 -2 Q-30 -22 40 -8" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.9} />
    {scoop > 0 ? <ellipse cx={40} cy={8} rx={40 * scoop} ry={12 * scoop} fill="#F3BFAA" opacity={0.8} /> : null}
    <g transform={`translate(${-60 + ((t * 0.4) % 1) * 140} -4) rotate(${t * 80})`}>
      <Spark s={0.7} c="#fff" />
    </g>
    {/* tutup */}
    <g transform={`translate(${lid * 210} ${-lid * 230}) rotate(${lid * 32})`}>
      <path d="M-178 -6 L-178 -44 Q0 -82 178 -44 L178 -6 Q0 34 -178 -6 Z" fill="url(#bpmetal)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <ellipse cx={0} cy={-44} rx={178} ry={40} fill="#F3F0F8" stroke={INK} strokeWidth={6} />
      <ellipse cx={0} cy={-46} rx={120} ry={24} fill={BB.coral2} stroke={INK} strokeWidth={4} />
      <path d="M0 -58 C-10 -70 -28 -60 0 -38 C28 -60 10 -70 0 -58 Z" fill={BB.coral} />
      <path d="M-140 -52 Q-80 -74 -20 -76" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" opacity={0.8} />
    </g>
  </g>
);

/** lip balm stik dengan label SPF. cap 0..1 (tutup lepas ke atas), up 0..1 (stik diputar naik) */
export const BalmStick: React.FC<{ t: number; cap: number; up: number; glow?: number; s?: number }> = ({ t, cap, up, glow = 0, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <defs>
      <linearGradient id="bsbody" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#FFC7B8" />
        <stop offset="0.3" stopColor="#FFFFFF" />
        <stop offset="0.65" stopColor="#FFD9CF" />
        <stop offset="1" stopColor="#F2A493" />
      </linearGradient>
    </defs>
    <ellipse cx={0} cy={190} rx={70} ry={14} fill={INK} opacity={0.15} />
    {/* stik balm */}
    <g transform={`translate(0 ${-up * 46})`}>
      <path d="M-34 -40 L-34 -120 Q-34 -150 0 -158 Q34 -150 34 -120 L34 -40 Z" fill="#FFB0A4" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-20 -60 L-20 -128 Q-18 -142 -6 -146" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" opacity={0.7} />
    </g>
    <rect x={-46} y={-60} width={92} height={36} rx={8} fill="#F4F1F8" stroke={INK} strokeWidth={5} />
    <rect x={-52} y={-30} width={104} height={210} rx={22} fill="url(#bsbody)" stroke={INK} strokeWidth={6} />
    {/* ulir putar (garis bergerak saat diputar) */}
    {[0, 1, 2].map((i) => (
      <path key={i} d={`M-52 ${150 + ((i * 10 + up * 30) % 30)} L52 ${146 + ((i * 10 + up * 30) % 30)}`} stroke={INK} strokeWidth={2.5} opacity={0.25} />
    ))}
    <rect x={-52} y={20} width={104} height={96} fill={BB.coral} stroke={INK} strokeWidth={4} />
    <text x={0} y={70} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={42} fill="#fff" stroke={INK} strokeWidth={1.5}>
      SPF
    </text>
    <text x={0} y={100} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={16} fill="#fff" letterSpacing={1.5}>
      LIP BALM
    </text>
    {glow > 0 ? <rect x={-60} y={12} width={120} height={112} rx={14} fill="none" stroke={BB.gold} strokeWidth={8} opacity={glow * (0.6 + 0.4 * Math.sin(t * 9))} /> : null}
    <path d="M-36 -20 L-36 170" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.6} />
    {/* tutup */}
    <g transform={`translate(${cap * 120} ${-cap * 170}) rotate(${cap * 40})`}>
      <rect x={-54} y={-150} width={108} height={130} rx={24} fill="url(#bsbody)" stroke={INK} strokeWidth={6} />
      <rect x={-54} y={-46} width={108} height={14} fill={BB.coral} stroke={INK} strokeWidth={3} />
      <path d="M-34 -132 L-34 -60" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.6} />
    </g>
  </g>
);

/** es krim imut (wajah, lelehan, taburan); mood: happy / sweat */
export const IceCream: React.FC<{ t: number; s?: number; sweat?: boolean }> = ({ t, s = 1, sweat }) => (
  <g transform={`scale(${s})`}>
    <defs>
      <clipPath id="iccone">
        <path d="M-70 10 L70 10 L0 210 Z" />
      </clipPath>
      <radialGradient id="icscoop" cx="38%" cy="32%" r="75%">
        <stop offset="0" stopColor="#FFE3EC" />
        <stop offset="0.6" stopColor="#FFA8C2" />
        <stop offset="1" stopColor="#F27FA2" />
      </radialGradient>
    </defs>
    <path d="M-70 10 L70 10 L0 210 Z" fill="#F2B866" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <g clipPath="url(#iccone)" stroke="#C98A3A" strokeWidth={5}>
      {[-120, -80, -40, 0, 40, 80].map((x) => (
        <path key={x} d={`M${x} 0 L${x + 140} 220 M${x + 140} 0 L${x} 220`} />
      ))}
    </g>
    <path d="M-80 14 Q-96 -40 -60 -70 Q-30 -112 20 -104 Q74 -100 86 -50 Q100 -6 80 14 Q60 34 40 18 Q20 40 0 20 Q-20 42 -40 18 Q-62 36 -80 14 Z" fill="url(#icscoop)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    {/* lelehan: tetes bergerak turun (transform) */}
    {[[-52, 24], [56, 24]].map(([x, y], i) => {
      const ph = (t * 0.6 + i * 0.5) % 1;
      return (
        <g key={i} transform={`translate(${x} ${y + ph * 40}) scale(${1 - ph * 0.4})`} opacity={1 - ph}>
          <path d="M0 -10 C6 -2 10 4 10 9 C10 15 5 18 0 18 C-5 18 -10 15 -10 9 C-10 4 -6 -2 0 -10 Z" fill="#FFA8C2" stroke={INK} strokeWidth={3} />
        </g>
      );
    })}
    {[[-40, -70, 20, K.yellow], [10, -88, -30, K.teal], [50, -60, 50, K.purple], [-60, -30, -10, "#fff"], [30, -36, 70, K.blue]].map(([x, y, r, c], i) => (
      <rect key={i} x={(x as number) - 9} y={(y as number) - 4} width={18} height={8} rx={4} fill={c as string} transform={`rotate(${r} ${x} ${y})`} />
    ))}
    <circle cx={10} cy={-118} r={18} fill="#FF3B5C" stroke={INK} strokeWidth={5} />
    <path d="M14 -134 Q24 -160 44 -166" fill="none" stroke="#5A9A4A" strokeWidth={5} strokeLinecap="round" />
    <circle cx={4} cy={-124} r={5} fill="#fff" opacity={0.8} />
    {/* wajah */}
    <g transform="translate(4 -30)">
      <ellipse cx={-26} cy={0} rx={7} ry={Math.abs(Math.sin(t * 0.9)) > 0.985 ? 1 : 9} fill={INK} />
      <ellipse cx={26} cy={0} rx={7} ry={Math.abs(Math.sin(t * 0.9)) > 0.985 ? 1 : 9} fill={INK} />
      <circle cx={-28} cy={-3} r={2.5} fill="#fff" />
      <circle cx={24} cy={-3} r={2.5} fill="#fff" />
      <ellipse cx={-42} cy={16} rx={10} ry={6} fill="#FF5C8A" opacity={0.6} />
      <ellipse cx={42} cy={16} rx={10} ry={6} fill="#FF5C8A" opacity={0.6} />
      <path d="M-10 14 Q0 24 10 14" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
    </g>
    {sweat ? (
      <path transform="translate(70 -70) scale(0.9)" d="M0 -18 C8 -6 14 2 14 9 C14 17 7 22 0 22 C-7 22 -14 17 -14 9 C-14 2 -8 -6 0 -18 Z" fill="#BFE6FF" stroke={INK} strokeWidth={3} />
    ) : null}
    <path d="M-60 -50 Q-50 -80 -20 -90" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.7} />
  </g>
);

/** enzim imut: bulat ungu dengan mulut pac-man (dua setengah lingkaran berputar) */
export const Enzyme: React.FC<{ t: number; s?: number; c?: string; chomp?: number }> = ({ t, s = 1, c = "#9C6BFF", chomp = 1 }) => {
  const a = (Math.max(0, Math.sin(t * 14)) * 28 + 4) * chomp;
  return (
    <g transform={`scale(${s})`}>
      <g transform={`rotate(${-a})`}>
        <path d="M-40 0 A40 40 0 0 1 40 0 Z" fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
        <path d="M18 -2 L24 -12 L30 -2 Z" fill="#fff" stroke={INK} strokeWidth={2} />
        <ellipse cx={-8} cy={-20} rx={7} ry={9} fill="#fff" stroke={INK} strokeWidth={2.5} />
        <circle cx={-6} cy={-19} r={4} fill={INK} />
        <path d="M-26 -26 Q-20 -36 -8 -34" fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={0.5} />
        <path d="M-18 -36 L-8 -30" stroke={INK} strokeWidth={4} strokeLinecap="round" />
      </g>
      <g transform={`rotate(${a})`}>
        <path d="M-40 0 A40 40 0 0 0 40 0 Z" fill={mix(c, INK, 0.12)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
        <path d="M18 2 L24 12 L30 2 Z" fill="#fff" stroke={INK} strokeWidth={2} />
      </g>
      <ellipse cx={-22} cy={14} rx={7} ry={4} fill="#FF8FB0" opacity={0.7} />
    </g>
  );
};

/** tetes air biru dengan kilap */
export const Drop: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = BB.blue }) => (
  <g transform={`scale(${s})`}>
    <path d="M0 -26 C11 -10 19 2 19 12 C19 24 10 30 0 30 C-10 30 -19 24 -19 12 C-19 2 -11 -10 0 -26 Z" fill={c} stroke={INK} strokeWidth={4} />
    <ellipse cx={-6} cy={8} rx={4} ry={8} fill="#fff" opacity={0.85} />
  </g>
);

/** gumpalan uap (bentuk tetap, naik + memudar lewat transform) */
export const Steam: React.FC<{ p: number; x: number; y: number; s?: number; drop?: boolean; seed: number }> = ({ p, x, y, s = 1, drop, seed }) => {
  if (p <= 0 || p >= 1) return null;
  const yy = y - p * 300;
  const xx = x + Math.sin(p * 5 + seed) * 30;
  return (
    <g transform={`translate(${xx} ${yy}) scale(${s * (0.6 + p * 0.7)}) rotate(${Math.sin(p * 3 + seed) * 12})`} opacity={Math.sin(p * Math.PI) * 0.95}>
      <path d="M-10 40 C-40 20 -10 0 -24 -20 C-36 -38 -6 -56 4 -44" fill="none" stroke="#fff" strokeWidth={16} strokeLinecap="round" />
      <path d="M-10 40 C-40 20 -10 0 -24 -20 C-36 -38 -6 -56 4 -44" fill="none" stroke={BB.blue2} strokeWidth={6} strokeLinecap="round" />
      {drop ? (
        <g transform="translate(18 -60)">
          <Drop s={0.75} />
        </g>
      ) : null}
    </g>
  );
};

/** tanda larangan (lingkaran merah + garis miring), skala p */
export const NoSign: React.FC<{ p: number; r?: number }> = ({ p, r = 80 }) =>
  p > 0.01 ? (
    <g transform={`scale(${p}) rotate(${(1 - p) * -40})`}>
      <circle r={r} fill="none" stroke={INK} strokeWidth={r * 0.28} />
      <circle r={r} fill="none" stroke={K.red} strokeWidth={r * 0.2} />
      <path d={`M${-r * 0.7} ${-r * 0.7} L${r * 0.7} ${r * 0.7}`} stroke={INK} strokeWidth={r * 0.28} strokeLinecap="round" />
      <path d={`M${-r * 0.7} ${-r * 0.7} L${r * 0.7} ${r * 0.7}`} stroke={K.red} strokeWidth={r * 0.2} strokeLinecap="round" />
    </g>
  ) : null;

/** matahari berwajah dengan sinar berputar */
export const Sun: React.FC<{ t: number; s?: number; mood?: "smile" | "hot" }> = ({ t, s = 1, mood = "smile" }) => (
  <g transform={`scale(${s})`}>
    <g transform={`rotate(${t * 30})`}>
      {Array.from({ length: 12 }, (_, i) => (
        <path key={i} d="M-14 -100 L0 -140 L14 -100 Z" fill={i % 2 ? BB.gold : "#FF9F43"} stroke={INK} strokeWidth={4} strokeLinejoin="round" transform={`rotate(${i * 30})`} />
      ))}
    </g>
    <circle r={110 + Math.sin(t * 4) * 4} fill="#FFE28A" opacity={0.45} />
    <circle r={88} fill={BB.gold} stroke={INK} strokeWidth={6} />
    <ellipse cx={-30} cy={-34} rx={22} ry={12} fill="#fff" opacity={0.5} transform="rotate(-30 -30 -34)" />
    <ellipse cx={-28} cy={-4} rx={7} ry={10} fill={INK} />
    <ellipse cx={28} cy={-4} rx={7} ry={10} fill={INK} />
    <ellipse cx={-46} cy={22} rx={12} ry={7} fill="#FF7A59" opacity={0.6} />
    <ellipse cx={46} cy={22} rx={12} ry={7} fill="#FF7A59" opacity={0.6} />
    {mood === "hot" ? (
      <path d="M-20 26 Q0 46 20 26 Q0 34 -20 26 Z" fill="#B8324F" stroke={INK} strokeWidth={4} />
    ) : (
      <path d="M-18 24 Q0 40 18 24" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" />
    )}
  </g>
);

/** bulan sabit + bintang berkelip */
export const Moon: React.FC<{ t: number; s?: number }> = ({ t, s = 1 }) => (
  <g transform={`scale(${s}) rotate(${Math.sin(t * 1.2) * 6})`}>
    <circle r={84} fill="#FFF3B0" opacity={0.25} />
    <path d="M30 -64 A70 70 0 1 0 30 64 A54 54 0 1 1 30 -64 Z" fill="#FFE8A3" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <circle cx={-26} cy={-10} r={8} fill="#F2CF6E" />
    <circle cx={-14} cy={30} r={5} fill="#F2CF6E" />
    <path d="M-30 6 Q-22 14 -12 8" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
  </g>
);

/** Zzz naik */
export const Zzz: React.FC<{ t: number; x: number; y: number; c?: string }> = ({ t, x, y, c = "#fff" }) => (
  <g>
    {[0, 1, 2].map((i) => {
      const p = (t * 0.6 + i / 3) % 1;
      return (
        <text key={i} x={x + p * 60 + i * 10} y={y - p * 120} fontFamily={SANS} fontWeight={900} fontSize={30 + i * 10} fill={c} stroke={INK} strokeWidth={2} opacity={Math.sin(p * Math.PI)} transform={`rotate(-12 ${x} ${y})`}>
          Z
        </text>
      );
    })}
  </g>
);

/** label pil kecil dengan bayangan (gaya fpink) */
export const Tag: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number; size?: number; fg?: string }> = ({ x, y, text, bg, s, rot = 0, size = 28, fg = "#fff" }) => {
  if (s <= 0.01) return null;
  const w = text.length * size * 0.72 + 46;
  const h = size * 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot + (1 - s) * -14}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={INK} transform="translate(0 5)" />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} stroke={INK} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};

/** catatan kecil "*ilustrasi" */
export const Note: React.FC<{ x?: number; y?: number; text?: string }> = ({ x = 930, y = 1226, text = "*ilustrasi" }) => (
  <text x={x} y={y} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
    {text}
  </text>
);

/** bingkai kamera close-up: sudut viewfinder + REC berkedip */
export const Viewfinder: React.FC<{ t: number; x: number; y: number; w: number; h: number; label?: string }> = ({ t, x, y, w, h, label = "ZOOM 4x" }) => (
  <g stroke="#fff" strokeWidth={7} strokeLinecap="round" fill="none">
    {[[x + 26, y + 26, 1, 1], [x + w - 26, y + 26, -1, 1], [x + 26, y + h - 26, 1, -1], [x + w - 26, y + h - 26, -1, -1]].map(([cx, cy, sx, sy], i) => (
      <path key={i} d={`M${cx} ${cy + sy * 44} L${cx} ${cy} L${cx + sx * 44} ${cy}`} />
    ))}
    <circle cx={x + 64} cy={y + 64} r={10} fill={K.red} stroke="none" opacity={Math.sin(t * 6) > 0 ? 1 : 0.25} />
    <text x={x + 84} y={y + 74} fill="#fff" stroke="none" fontFamily={SANS} fontWeight={900} fontSize={26} letterSpacing={2}>
      REC
    </text>
    <text x={x + w - 50} y={y + 74} fill="#fff" stroke="none" textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={2}>
      {label}
    </text>
  </g>
);

export { SERIF };
