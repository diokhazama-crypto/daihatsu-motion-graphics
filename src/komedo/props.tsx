// Props detail video "Komedo Hidung Balik Lagi" — semua generik tanpa merek, bentuk statis (gerak lewat transform saja).
import React from "react";
import { K, SANS, SERIF, Spark, ip, rnd, spr } from "../cakey/kit";

export const KM = {
  teal: "#0FAF9F", deep: "#0A7F76", mint: "#CFF6EC", mint2: "#E8FBF6", aqua: "#BFEAFB", sky: "#EAF8FF",
  coral: "#FF6F61", pink: "#FF6F91", yellow: "#FFD66B", oil: "#F7C948", oil2: "#E39B17", red: "#FF4D5E",
  skin: "#F8D8C2", skin2: "#EDB99A", skin3: "#D9967A",
};
const INK = K.ink;
const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const mix = (a: string, b: string, p: number) => {
  const A = hex(a), B = hex(b);
  const q = Math.max(0, Math.min(1, p));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * q).toString(16).padStart(2, "0")).join("");
};

// ------------------------------------------------------------------ label pil
export const Tag: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number; size?: number; fg?: string }> = ({ x, y, text, bg, s, rot = 0, size = 28, fg = "#fff" }) => {
  if (s <= 0.01) return null;
  const w = text.length * size * 0.74 + 50;
  const h = size * 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={INK} transform="translate(0 6)" />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} stroke={INK} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};

// ------------------------------------------------------------------ latar kamar mandi: ubin + wastafel
export const Tiles: React.FC<{ t: number; y0?: number; y1?: number; c?: string }> = ({ y0 = 560, y1 = 1260, c = "#fff" }) => (
  <g opacity={0.55}>
    {Array.from({ length: 9 }, (_, i) => (
      <line key={`v${i}`} x1={i * 135} y1={y0} x2={i * 135} y2={y1} stroke={c} strokeWidth={5} />
    ))}
    {Array.from({ length: Math.ceil((y1 - y0) / 135) + 1 }, (_, i) => (
      <line key={`h${i}`} x1={0} y1={y0 + i * 135} x2={1080} y2={y0 + i * 135} stroke={c} strokeWidth={5} />
    ))}
  </g>
);

export const Counter: React.FC<{ y: number; t: number }> = ({ y, t }) => (
  <g>
    <rect x={40} y={y + 18} width={1000} height={70} fill="#9FDCCF" />
    <rect x={40} y={y} width={1000} height={34} rx={14} fill="#fff" stroke={INK} strokeWidth={5} />
    <rect x={60} y={y + 6} width={600} height={7} rx={3.5} fill={KM.aqua} opacity={0.8} />
    {/* keran */}
    <g transform={`translate(880 ${y})`}>
      <rect x={-14} y={-70} width={28} height={70} rx={10} fill="#DDE7EE" stroke={INK} strokeWidth={4} />
      <path d="M-14 -62 Q-60 -66 -64 -34" fill="none" stroke={INK} strokeWidth={24} strokeLinecap="round" />
      <path d="M-14 -62 Q-60 -66 -64 -34" fill="none" stroke="#DDE7EE" strokeWidth={16} strokeLinecap="round" />
      <rect x={-8} y={-64} width={6} height={50} rx={3} fill="#fff" opacity={0.8} />
      <circle cy={-82} r={14} fill={KM.teal} stroke={INK} strokeWidth={4} />
      <circle cx={-64} cy={-10 + ((t * 120) % 40)} r={5} fill={KM.aqua} stroke={INK} strokeWidth={2} opacity={((t * 3) % 1) < 0.7 ? 1 : 0} />
    </g>
    {/* gelas sikat gigi */}
    <g transform={`translate(120 ${y})`}>
      <path d="M-26 -78 L26 -78 L20 0 L-20 0 Z" fill={KM.pink} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      <rect x={-16} y={-70} width={7} height={60} rx={3.5} fill="#fff" opacity={0.5} />
      <g transform="rotate(-14)">
        <rect x={-6} y={-150} width={12} height={90} rx={6} fill={KM.teal} stroke={INK} strokeWidth={3} />
        <rect x={-9} y={-160} width={18} height={22} rx={5} fill="#fff" stroke={INK} strokeWidth={3} />
      </g>
    </g>
  </g>
);

// ------------------------------------------------------------------ lensa pembesar + hidung close-up
const NOSE = "M-58 -230 C-52 -120 -64 -40 -108 30 C-150 92 -136 160 -78 160 C-52 188 -20 196 0 196 C20 196 52 188 78 160 C136 160 150 92 108 30 C64 -40 52 -120 58 -230 Z";
export const LENS_DOTS: [number, number, number][] = [
  [-30, 40, 7], [18, 30, 8], [44, 70, 7], [-56, 84, 6], [0, 82, 9], [-20, 120, 7], [30, 118, 7], [62, 108, 6], [-70, 120, 5],
  [-8, -10, 6], [24, -30, 5], [-40, 0, 5], [78, 80, 5], [-90, 70, 5], [10, 150, 6], [-38, 150, 5],
];
export const NoseLens: React.FC<{
  t: number; id: string; r?: number; vis: (i: number) => number; pinch?: number; red?: number; handle?: number; glare?: number;
}> = ({ t, id, r = 180, vis, pinch = 0, red = 0, handle = 135, glare = 1 }) => {
  const k = r / 180;
  const fd = 260 - 190 * Math.min(1, pinch * 1.6) - 26 * Math.max(0, pinch - 0.6) / 0.4;
  const press = Math.max(0, pinch - 0.6) / 0.4;
  return (
    <g>
      <defs>
        <radialGradient id={`${id}sk`} cx="45%" cy="40%" r="75%">
          <stop offset="0" stopColor="#FFE9DC" />
          <stop offset="0.6" stopColor={KM.skin} />
          <stop offset="1" stopColor={KM.skin2} />
        </radialGradient>
        <radialGradient id={`${id}ns`} cx="40%" cy="55%" r="70%">
          <stop offset="0" stopColor="#FFF1E8" />
          <stop offset="0.55" stopColor="#FBD9C4" />
          <stop offset="1" stopColor={KM.skin2} />
        </radialGradient>
        <clipPath id={`${id}c`}>
          <circle r={r} />
        </clipPath>
      </defs>
      {/* gagang */}
      <g transform={`rotate(${handle})`}>
        <rect x={r - 6} y={-24} width={150 * k} height={48} rx={22} fill={INK} transform="translate(0 6)" />
        <rect x={r - 6} y={-24} width={150 * k} height={48} rx={22} fill={KM.teal} stroke={INK} strokeWidth={5} />
        <rect x={r + 10} y={-16} width={120 * k} height={10} rx={5} fill="#fff" opacity={0.35} />
        <rect x={r - 14} y={-30} width={30} height={60} rx={10} fill="#DDE7EE" stroke={INK} strokeWidth={5} />
      </g>
      <circle r={r + 6} fill={INK} transform="translate(0 8)" />
      <g clipPath={`url(#${id}c)`}>
        <rect x={-r} y={-r} width={r * 2} height={r * 2} fill={`url(#${id}sk)`} />
        <g transform={`scale(${k})`}>
          {/* pipi kiri-kanan + pori halus */}
          {Array.from({ length: 30 }, (_, i) => (
            <circle key={i} cx={-170 + rnd(`lp${i}`) * 340} cy={-170 + rnd(`lq${i}`) * 340} r={1.6 + rnd(`lr${i}`) * 1.5} fill={KM.skin3} opacity={0.35} />
          ))}
          <path d={NOSE} fill={`url(#${id}ns)`} stroke={KM.skin3} strokeWidth={4} />
          <path d="M-66 150 C-70 120 -40 110 -24 132 C-30 150 -50 160 -66 150 Z M66 150 C70 120 40 110 24 132 C30 150 50 160 66 150 Z" fill="#B77562" opacity={0.75} />
          <ellipse cx={-14} cy={40} rx={30} ry={46} fill="#fff" opacity={0.35} transform="rotate(-12)" />
          <ellipse cx={-26} cy={-120} rx={10} ry={60} fill="#fff" opacity={0.25} />
          {red > 0 ? <path d={NOSE} fill="#FF5A6E" opacity={0.35 * red} /> : null}
          {LENS_DOTS.map(([x, y, rr], i) => {
            const v = vis(i);
            if (v <= 0.01) return null;
            return (
              <g key={i} transform={`translate(${x} ${y}) scale(${v})`}>
                <circle r={rr + 3} fill="#C99080" opacity={0.6} />
                <circle r={rr} fill="#2E2424" />
                <circle cx={-rr * 0.35} cy={-rr * 0.35} r={rr * 0.28} fill="#fff" opacity={0.45} />
              </g>
            );
          })}
          {/* dua jari memencet */}
          {pinch > 0.01
            ? [-1, 1].map((s) => (
                <g key={s} transform={`translate(${s * fd} ${110 + (1 - Math.min(1, pinch * 1.6)) * 80}) rotate(${s * -62}) scale(${1 + press * 0.08} ${1 - press * 0.1})`}>
                  <rect x={-34} y={-30} width={68} height={260} rx={34} fill="#F6CDB2" stroke={INK} strokeWidth={6} />
                  <rect x={-22} y={-18} width={44} height={50} rx={18} fill="#FFE6EC" stroke={INK} strokeWidth={4} />
                  <rect x={-14} y={-10} width={8} height={30} rx={4} fill="#fff" opacity={0.8} />
                  <path d="M-30 90 Q0 100 30 90 M-30 150 Q0 160 30 150" fill="none" stroke={INK} strokeWidth={3} opacity={0.35} />
                </g>
              ))
            : null}
        </g>
      </g>
      {/* kaca: kilau */}
      <path d={`M${-r * 0.75} ${-r * 0.2} A${r * 0.8} ${r * 0.8} 0 0 1 ${-r * 0.1} ${-r * 0.78}`} fill="none" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.6 * glare} />
      <circle cx={-r * 0.5} cy={-r * 0.62} r={8} fill="#fff" opacity={0.8 * glare} />
      <circle r={r} fill="none" stroke={INK} strokeWidth={10} />
      <circle r={r - 9} fill="none" stroke="#fff" strokeWidth={4} opacity={0.6} />
      <g transform={`rotate(${t * 40})`} opacity={0.0}>
        <Spark />
      </g>
    </g>
  );
};

// ------------------------------------------------------------------ pore strip (bentuk kupu-kupu), sisi belakang penuh titik
const STRIP = "M-120 -26 C-122 -64 -78 -70 -40 -48 Q0 -28 40 -48 C78 -70 122 -64 120 -26 L120 26 C122 64 78 70 40 48 Q0 28 -40 48 C-78 70 -122 64 -120 26 Z";
export const PoreStrip: React.FC<{ back?: number; id: string; dirt?: number }> = ({ back = 0, id, dirt = 1 }) => (
  <g>
    <defs>
      <linearGradient id={`${id}st`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="1" stopColor={back > 0.5 ? "#E9DCCB" : "#E4EEF4"} />
      </linearGradient>
      <clipPath id={`${id}sc`}>
        <path d={STRIP} />
      </clipPath>
    </defs>
    <path d={STRIP} fill={INK} transform="translate(0 6)" opacity={0.9} />
    <path d={STRIP} fill={`url(#${id}st)`} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <g clipPath={`url(#${id}sc)`}>
      {Array.from({ length: 7 }, (_, r) =>
        Array.from({ length: 13 }, (_, c) => (
          <circle key={`${r}-${c}`} cx={-114 + c * 19 + (r % 2) * 9} cy={-54 + r * 18} r={2.4} fill={back > 0.5 ? "#D6C2A8" : "#C9D8E2"} />
        )),
      )}
      {back > 0.5
        ? Array.from({ length: 26 }, (_, i) => (
            <g key={i} transform={`translate(${-60 + rnd(`sd${i}`) * 120} ${-28 + rnd(`se${i}`) * 56})`}>
              <rect x={-2.2} y={-7 * dirt} width={4.4} height={9 * dirt} rx={2} fill="#3A2A22" />
              <circle cy={-7 * dirt} r={2.6} fill="#1E1614" />
            </g>
          ))
        : (
          <path d="M-96 -30 Q-60 -46 -30 -30" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.9} />
        )}
    </g>
    <path d="M-40 -38 Q0 -20 40 -38 M-40 38 Q0 20 40 38" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.25} />
  </g>
);

// ------------------------------------------------------------------ kalender mingguan
const DAYS = ["SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN"];
export const Calendar: React.FC<{ w: number; mark: (i: number) => React.ReactNode; title: string; hl?: (i: number) => number; color?: string }> = ({ w, mark, title, hl, color = KM.teal }) => {
  const cw = (w - 40) / 7;
  return (
    <g>
      <rect x={0} y={0} width={w} height={170} rx={26} fill={INK} transform="translate(0 8)" />
      <rect x={0} y={0} width={w} height={170} rx={26} fill="#fff" stroke={INK} strokeWidth={5} />
      <path d={`M0 52 L${w} 52 L${w} 26 Q${w} 0 ${w - 26} 0 L26 0 Q0 0 0 26 Z`} fill={color} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      {[0.2, 0.4, 0.6, 0.8].map((f) => (
        <g key={f} transform={`translate(${w * f} 0)`}>
          <rect x={-7} y={-20} width={14} height={36} rx={7} fill="#DDE7EE" stroke={INK} strokeWidth={4} />
        </g>
      ))}
      <text x={w / 2} y={38} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill="#fff" letterSpacing={2}>
        {title}
      </text>
      {DAYS.map((d, i) => {
        const x = 20 + i * cw + cw / 2;
        const h = hl ? hl(i) : 0;
        return (
          <g key={d} transform={`translate(${x} 0)`}>
            <rect x={-cw / 2 + 4} y={62} width={cw - 8} height={96} rx={14} fill={h > 0 ? mix("#F3F7F9", KM.mint, h) : "#F3F7F9"} stroke={h > 0.5 ? color : "#DDE7EE"} strokeWidth={3} />
            <text y={86} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={17} fill={K.ink2}>
              {d}
            </text>
            <g transform="translate(0 124)">{mark(i)}</g>
          </g>
        );
      })}
    </g>
  );
};

// ------------------------------------------------------------------ ikon dua jari mencet (untuk kalender, larangan, polling)
export const PinchIcon: React.FC<{ s?: number; p?: number; skin?: string }> = ({ s = 1, p = 0, skin = "#F6CDB2" }) => (
  <g transform={`scale(${s})`}>
    <path d="M-30 30 Q0 -40 30 30 Z" fill={KM.skin} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    <circle cy={14} r={4} fill="#2E2424" />
    {[-1, 1].map((d) => (
      <g key={d} transform={`translate(${d * (40 - p * 12)} 6) rotate(${d * -55})`}>
        <rect x={-12} y={-14} width={24} height={64} rx={12} fill={skin} stroke={INK} strokeWidth={4} />
        <rect x={-7} y={-9} width={14} height={16} rx={6} fill="#FFE6EC" />
      </g>
    ))}
  </g>
);

export const Ban: React.FC<{ r: number }> = ({ r }) => (
  <g>
    <circle r={r} fill="none" stroke={INK} strokeWidth={r * 0.3} />
    <circle r={r} fill="none" stroke={KM.red} strokeWidth={r * 0.22} />
    <path d={`M${-r * 0.7} ${-r * 0.7} L${r * 0.7} ${r * 0.7}`} stroke={INK} strokeWidth={r * 0.3} strokeLinecap="round" />
    <path d={`M${-r * 0.7} ${-r * 0.7} L${r * 0.7} ${r * 0.7}`} stroke={KM.red} strokeWidth={r * 0.2} strokeLinecap="round" />
  </g>
);

export const Shield: React.FC<{ p: number }> = ({ p }) => (
  <g>
    <path d="M0 -110 L90 -76 Q92 30 0 110 Q-92 30 -90 -76 Z" fill={INK} transform="translate(0 8)" />
    <path d="M0 -110 L90 -76 Q92 30 0 110 Q-92 30 -90 -76 Z" fill={KM.teal} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M0 -88 L70 -62 Q70 22 0 86 Z" fill="#fff" opacity={0.18} />
    <path d="M-40 0 L-10 30 L44 -30" fill="none" stroke="#fff" strokeWidth={18} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={140} strokeDashoffset={140 * (1 - p)} />
  </g>
);

// ------------------------------------------------------------------ botol toner BHA generik (kaca bening, cairan amber, label)
const BOT = "M-30 -150 L30 -150 L30 -118 Q30 -104 46 -96 Q80 -80 80 -40 L80 130 Q80 160 50 160 L-50 160 Q-80 160 -80 130 L-80 -40 Q-80 -80 -46 -96 Q-30 -104 -30 -118 Z";
export const TonerBottle: React.FC<{ t: number; id: string; tilt?: number; shine: number }> = ({ t, id, tilt = 0, shine }) => (
  <g>
    <defs>
      <linearGradient id={`${id}lq`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#FFE9BD" />
        <stop offset="1" stopColor="#F3B95E" />
      </linearGradient>
      <linearGradient id={`${id}gl`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#fff" stopOpacity="0.55" />
        <stop offset="0.25" stopColor="#fff" stopOpacity="0.1" />
        <stop offset="0.8" stopColor="#fff" stopOpacity="0.05" />
        <stop offset="1" stopColor="#B9E3F5" stopOpacity="0.5" />
      </linearGradient>
      <clipPath id={`${id}bc`}>
        <path d={BOT} />
      </clipPath>
    </defs>
    <ellipse cy={170} rx={90} ry={16} fill={INK} opacity={0.15} />
    <path d={BOT} fill="#F4FBFF" />
    <g clipPath={`url(#${id}bc)`}>
      {/* permukaan cairan tetap datar saat botol miring */}
      <g transform={`rotate(${-tilt} 0 0)`}>
        <rect x={-200} y={-20 + Math.sin(t * 5) * 3 * (tilt ? 1 : 0.3)} width={400} height={400} fill={`url(#${id}lq)`} />
        <path d={`M-200 ${-20 + Math.sin(t * 5) * 3} L200 ${-20 + Math.sin(t * 5) * 3}`} stroke="#fff" strokeWidth={5} opacity={0.7} />
        {[0, 1, 2, 3, 4].map((i) => {
          const y = 140 - (((t * 40 + i * 37) % 150));
          return <circle key={i} cx={-40 + i * 20} cy={y} r={3 + (i % 2) * 2} fill="#fff" opacity={0.55} />;
        })}
      </g>
      <rect x={-80} y={-160} width={160} height={330} fill={`url(#${id}gl)`} />
      {/* label */}
      <rect x={-62} y={10} width={124} height={118} rx={14} fill="#fff" stroke={INK} strokeWidth={3} />
      <rect x={-62} y={10} width={124} height={26} rx={10} fill={KM.teal} />
      <text y={30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={12} fill="#fff" letterSpacing={1}>
        EXFOLIATING
      </text>
      <text y={84} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={44} fill={INK}>
        BHA
      </text>
      <text y={110} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={22} fill={KM.deep}>
        toner
      </text>
      {/* kilau melintas */}
      <g transform={`translate(${-200 + shine * 420} 0) skewX(-20)`}>
        <rect x={0} y={-170} width={40} height={360} fill="#fff" opacity={0.7} />
        <rect x={52} y={-170} width={12} height={360} fill="#fff" opacity={0.5} />
      </g>
      <rect x={-66} y={-70} width={14} height={200} rx={7} fill="#fff" opacity={0.6} />
    </g>
    <path d={BOT} fill="none" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    {/* tutup pipet */}
    <rect x={-36} y={-200} width={72} height={58} rx={12} fill={KM.deep} stroke={INK} strokeWidth={5} />
    {[-24, -12, 0, 12, 24].map((x) => (
      <path key={x} d={`M${x} -194 L${x} -148`} stroke="#fff" strokeWidth={3} opacity={0.3} />
    ))}
    <rect x={-30} y={-196} width={10} height={48} rx={5} fill="#fff" opacity={0.35} />
  </g>
);

export const DROP = "M0 -24 C10 -9 18 2 18 11 C18 22 10 29 0 29 C-10 29 -18 22 -18 11 C-18 2 -10 -9 0 -24 Z";

export const CottonPad: React.FC<{ wet: number }> = ({ wet }) => (
  <g>
    <ellipse cy={10} rx={96} ry={30} fill={INK} opacity={0.12} />
    <ellipse rx={92} ry={36} fill="#fff" stroke={INK} strokeWidth={5} />
    <ellipse cy={-4} rx={78} ry={26} fill="none" stroke="#E3ECF2" strokeWidth={4} strokeDasharray="5 7" />
    {Array.from({ length: 12 }, (_, i) => (
      <circle key={i} cx={-60 + (i % 6) * 24} cy={i < 6 ? -10 : 8} r={2.5} fill="#DDE7EE" />
    ))}
    <ellipse cx={4} cy={-2} rx={56 * wet} ry={20 * wet} fill="#F3C77A" opacity={0.6} />
  </g>
);

// ------------------------------------------------------------------ jar pelembap generik (tutup bisa diputar/diangkat, krim berpuncak)
export const Jar: React.FC<{ id: string; open: number; scoop?: number; shine: number }> = ({ id, open, scoop = 0, shine }) => (
  <g>
    <defs>
      <linearGradient id={`${id}jb`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E2F7F2" />
        <stop offset="0.35" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#BFE7DD" />
      </linearGradient>
      <linearGradient id={`${id}jl`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#2BC4B3" />
        <stop offset="1" stopColor={KM.deep} />
      </linearGradient>
      <clipPath id={`${id}jc`}>
        <rect x={-120} y={-40} width={240} height={150} rx={34} />
      </clipPath>
    </defs>
    <ellipse cy={118} rx={130} ry={18} fill={INK} opacity={0.15} />
    <rect x={-120} y={-40} width={240} height={150} rx={34} fill={`url(#${id}jb)`} stroke={INK} strokeWidth={6} />
    <g clipPath={`url(#${id}jc)`}>
      <rect x={-120} y={8} width={240} height={62} fill="#fff" />
      <path d="M-120 8 L120 8 M-120 70 L120 70" stroke={INK} strokeWidth={3} opacity={0.4} />
      <text y={46} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={19} fill={KM.deep} letterSpacing={1}>
        MOISTURIZER
      </text>
      <path d="M-96 30 Q-86 18 -76 30 Q-86 42 -96 30 Z M76 30 Q86 18 96 30 Q86 42 76 30 Z" fill={KM.teal} />
      <g transform={`translate(${-180 + shine * 400} 0) skewX(-20)`}>
        <rect x={0} y={-60} width={30} height={200} fill="#fff" opacity={0.7} />
      </g>
      <rect x={-104} y={-30} width={14} height={124} rx={7} fill="#fff" opacity={0.7} />
    </g>
    {/* bukaan: krim */}
    {open > 0.25 ? (
      <g>
        <ellipse cy={-40} rx={112} ry={22} fill="#F2FBF8" stroke={INK} strokeWidth={5} />
        <path d={scoop > 0.5 ? "M-80 -42 Q-40 -54 -10 -46 Q20 -60 40 -44 Q70 -50 84 -40 Q40 -32 -80 -42 Z" : "M-80 -40 Q-40 -50 -14 -48 Q4 -92 22 -48 Q60 -50 84 -40 Q40 -30 -80 -40 Z"} fill="#fff" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        <path d="M-50 -46 Q-20 -54 0 -52" fill="none" stroke={KM.aqua} strokeWidth={4} strokeLinecap="round" />
      </g>
    ) : null}
    {/* tutup */}
    <g transform={`translate(${-open * 40} ${-open * 175 + Math.sin(open * Math.PI) * -30}) rotate(${-open * 24 + Math.sin(open * Math.PI * 3) * 8 * (1 - open)})`}>
      <rect x={-128} y={-96} width={256} height={60} rx={20} fill={`url(#${id}jl)`} stroke={INK} strokeWidth={6} />
      {Array.from({ length: 15 }, (_, i) => (
        <path key={i} d={`M${-112 + i * 16} -88 L${-112 + i * 16} -44`} stroke="#fff" strokeWidth={3} opacity={0.22} />
      ))}
      <rect x={-112} y={-90} width={180} height={10} rx={5} fill="#fff" opacity={0.35} />
    </g>
  </g>
);

// ------------------------------------------------------------------ meter minyak vertikal
export const OilMeter: React.FC<{ v: number; t: number; label: string; id: string; h?: number }> = ({ v, t, label, id, h = 300 }) => {
  const col = v > 0.66 ? KM.red : v > 0.4 ? KM.oil2 : KM.teal;
  const fh = (h - 20) * Math.max(0.03, Math.min(1, v));
  return (
    <g>
      <defs>
        <clipPath id={`${id}mc`}>
          <rect x={-30} y={-h / 2} width={60} height={h} rx={30} />
        </clipPath>
      </defs>
      <rect x={-38} y={-h / 2 - 8} width={76} height={h + 16} rx={38} fill={INK} transform="translate(0 6)" />
      <rect x={-38} y={-h / 2 - 8} width={76} height={h + 16} rx={38} fill="#fff" stroke={INK} strokeWidth={5} />
      <g clipPath={`url(#${id}mc)`}>
        <rect x={-30} y={h / 2 - 10 - fh} width={60} height={fh + 10} fill={col} />
        <path d={`M-30 ${h / 2 - 10 - fh} q15 ${-6} 30 0 t30 0`} fill={col} transform={`translate(${-((t * 40) % 30)} 0)`} />
        {[0, 1, 2].map((i) => {
          const y = h / 2 - ((t * 60 + i * 50) % Math.max(20, fh));
          return <circle key={i} cx={-12 + i * 12} cy={y} r={4} fill="#fff" opacity={0.6} />;
        })}
        <rect x={-22} y={-h / 2} width={10} height={h} rx={5} fill="#fff" opacity={0.45} />
      </g>
      {[0.25, 0.5, 0.75].map((f) => (
        <path key={f} d={`M30 ${h / 2 - f * h} L44 ${h / 2 - f * h}`} stroke={INK} strokeWidth={4} strokeLinecap="round" />
      ))}
      <g transform={`translate(0 ${-h / 2 - 44})`}>
        <path d={DROP} fill={KM.oil} stroke={INK} strokeWidth={4} transform="scale(1.1)" />
        <ellipse cx={-5} cy={6} rx={4} ry={7} fill="#fff" opacity={0.7} />
      </g>
      <text y={h / 2 + 46} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={INK}>
        {label}
      </text>
    </g>
  );
};

// ------------------------------------------------------------------ penampang kulit + saluran minyak (sedotan)
export const CrossSection: React.FC<{ t: number; id: string; oil: number; dot: number; blob?: number }> = ({ t, id, oil, dot, blob = 0 }) => {
  const W = 540, H = 500;
  const tubeTop = -170, tubeBot = 150, tw = 64;
  const lvl = tubeBot - (tubeBot - tubeTop) * Math.max(0, Math.min(1, oil));
  return (
    <g>
      <defs>
        <clipPath id={`${id}cc`}>
          <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={34} />
        </clipPath>
        <linearGradient id={`${id}de`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#FAD3C2" />
          <stop offset="1" stopColor="#EFA9A0" />
        </linearGradient>
        <linearGradient id={`${id}oi`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={KM.oil2} />
          <stop offset="0.4" stopColor={KM.oil} />
          <stop offset="1" stopColor="#E9A92A" />
        </linearGradient>
        <clipPath id={`${id}tc`}>
          <rect x={-tw / 2 + 8} y={tubeTop} width={tw - 16} height={tubeBot - tubeTop + 40} rx={20} />
        </clipPath>
      </defs>
      <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={34} fill={INK} transform="translate(0 10)" />
      <g clipPath={`url(#${id}cc)`}>
        <rect x={-W / 2} y={-H / 2} width={W} height={H} fill="#E9F8FF" />
        {/* dermis */}
        <rect x={-W / 2} y={-140} width={W} height={400} fill={`url(#${id}de)`} />
        {[0, 1, 2, 3, 4].map((i) => (
          <path key={i} d={`M${-W / 2} ${-40 + i * 50} C-140 ${-70 + i * 50} -60 ${-10 + i * 50} 0 ${-40 + i * 50} S140 ${-70 + i * 50} ${W / 2} ${-40 + i * 50}`} fill="none" stroke="#E79A90" strokeWidth={4} opacity={0.5} />
        ))}
        {/* epidermis */}
        <path d={`M${-W / 2} -170 Q-130 -186 -40 -172 L40 -172 Q130 -186 ${W / 2} -170 L${W / 2} -136 L${-W / 2} -136 Z`} fill="#FCE1D2" stroke={INK} strokeWidth={4} />
        <path d={`M${-W / 2} -140 L${W / 2} -140`} stroke="#E9B6A0" strokeWidth={4} />
        {/* kelenjar minyak (gugus bulat) */}
        {[[-62, 150, 34], [-90, 112, 26], [62, 150, 34], [92, 112, 26], [0, 182, 30]].map(([x, y, r], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r={r} fill="#FBE2A0" stroke={INK} strokeWidth={4} />
            <circle cx={x - r * 0.3} cy={y - r * 0.3} r={r * 0.3} fill="#fff" opacity={0.6} />
          </g>
        ))}
        {/* dinding saluran */}
        <rect x={-tw / 2} y={tubeTop - 6} width={tw} height={tubeBot - tubeTop + 50} rx={28} fill="#F3B9A8" stroke={INK} strokeWidth={5} />
        <rect x={-tw / 2 + 8} y={tubeTop} width={tw - 16} height={tubeBot - tubeTop + 40} rx={20} fill="#FFF5EE" />
        <g clipPath={`url(#${id}tc)`}>
          <rect x={-tw / 2} y={lvl} width={tw} height={tubeBot - lvl + 60} fill={`url(#${id}oi)`} />
          <ellipse cx={0} cy={lvl} rx={tw / 2 - 8} ry={5} fill="#FFE9A8" />
          {[0, 1, 2].map((i) => {
            const y = tubeBot + 30 - ((t * 70 + i * 60) % Math.max(10, tubeBot + 30 - lvl));
            return <circle key={i} cx={-8 + i * 8} cy={y} r={3.5} fill="#fff" opacity={0.7} />;
          })}
          <rect x={-tw / 2 + 12} y={tubeTop} width={6} height={tubeBot - tubeTop + 40} rx={3} fill="#fff" opacity={0.6} />
        </g>
        {/* titik gelap di mulut saluran */}
        <ellipse cx={0} cy={tubeTop + 2} rx={(tw / 2 - 8) * dot} ry={8 * dot} fill="#3A2A22" />
      </g>
      {/* gumpalan minyak keluar */}
      {blob > 0 && blob < 1 ? (
        <g transform={`translate(${blob * 60} ${tubeTop - 30 - blob * 160}) scale(${1 - blob * 0.4})`} opacity={1 - blob}>
          <path d={DROP} fill={KM.oil} stroke={INK} strokeWidth={4} transform="rotate(180) scale(1.3)" />
        </g>
      ) : null}
      <rect x={-W / 2} y={-H / 2} width={W} height={H} rx={34} fill="none" stroke={INK} strokeWidth={6} />
    </g>
  );
};

/** sedotan bergaris (statis), panjang h */
export const Straw: React.FC<{ id: string; h?: number }> = ({ id, h = 340 }) => (
  <g>
    <defs>
      <clipPath id={`${id}sw`}>
        <path d={`M-20 ${-h / 2 + 60} L-20 ${h / 2} Q0 ${h / 2 + 8} 20 ${h / 2} L20 ${-h / 2 + 60} L60 ${-h / 2} L34 ${-h / 2 - 16} Z`} />
      </clipPath>
    </defs>
    <path d={`M-20 ${-h / 2 + 60} L-20 ${h / 2} Q0 ${h / 2 + 8} 20 ${h / 2} L20 ${-h / 2 + 60} L60 ${-h / 2} L34 ${-h / 2 - 16} Z`} fill="#fff" />
    <g clipPath={`url(#${id}sw)`}>
      {Array.from({ length: 14 }, (_, i) => (
        <rect key={i} x={-60} y={-h / 2 - 40 + i * 34} width={160} height={14} fill={KM.teal} transform={`rotate(-24 0 ${-h / 2 - 40 + i * 34})`} />
      ))}
      <rect x={-14} y={-h / 2} width={8} height={h} fill="#fff" opacity={0.6} />
    </g>
    <path d={`M-20 ${-h / 2 + 60} L-20 ${h / 2} Q0 ${h / 2 + 8} 20 ${h / 2} L20 ${-h / 2 + 60} L60 ${-h / 2} L34 ${-h / 2 - 16} Z`} fill="none" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
  </g>
);

// ------------------------------------------------------------------ maskot hidung pakai helm proyek
export const NoseMascot: React.FC<{ t: number; t0: number; id: string; swing: number }> = ({ t, t0, id, swing }) => {
  const a = Math.max(0, t - t0);
  const sq = Math.sin(a * 16) * 0.12 * Math.exp(-a * 4);
  const hop = Math.abs(Math.sin(t * 5)) * 14;
  const hat = spr(t, t0 + 0.25, 9, 260);
  const blink = Math.abs(Math.sin(t * 1.1)) > 0.985 ? 0.15 : 1;
  return (
    <g transform={`translate(0 ${-hop}) scale(${1 + sq} ${1 - sq})`}>
      <defs>
        <radialGradient id={`${id}nm`} cx="40%" cy="40%" r="70%">
          <stop offset="0" stopColor="#FFEFE4" />
          <stop offset="0.6" stopColor="#F9D2BA" />
          <stop offset="1" stopColor={KM.skin2} />
        </radialGradient>
      </defs>
      <ellipse cy={230 + hop} rx={110 - hop * 2} ry={16} fill={INK} opacity={0.15} />
      {/* kaki */}
      {[-1, 1].map((s) => (
        <g key={s}>
          <path d={`M${s * 40} 150 L${s * 46} 200`} stroke={INK} strokeWidth={26} strokeLinecap="round" />
          <path d={`M${s * 40} 150 L${s * 46} 200`} stroke="#F6C8AE" strokeWidth={16} strokeLinecap="round" />
          <ellipse cx={s * 54} cy={208} rx={30} ry={16} fill={KM.coral} stroke={INK} strokeWidth={5} />
        </g>
      ))}
      {/* tangan kiri melambai, kanan pegang kunci pas */}
      <path d="M-100 40 Q-150 20 -160 -20" fill="none" stroke={INK} strokeWidth={26} strokeLinecap="round" />
      <path d="M-100 40 Q-150 20 -160 -20" fill="none" stroke="#F6C8AE" strokeWidth={16} strokeLinecap="round" />
      <circle cx={-162} cy={-28} r={20} fill="#F6C8AE" stroke={INK} strokeWidth={5} />
      <g transform={`translate(110 40) rotate(${-30 + swing * 50})`}>
        <path d="M0 0 L60 -10" stroke={INK} strokeWidth={26} strokeLinecap="round" />
        <path d="M0 0 L60 -10" stroke="#F6C8AE" strokeWidth={16} strokeLinecap="round" />
        <g transform="translate(66 -12) rotate(-80)">
          <rect x={-9} y={-10} width={18} height={110} rx={8} fill="#B8C4CE" stroke={INK} strokeWidth={4} />
          <path d="M-26 100 Q-30 140 0 146 Q30 140 26 100 L12 100 L12 122 L-12 122 L-12 100 Z" fill="#B8C4CE" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          <rect x={-5} y={0} width={4} height={90} fill="#fff" opacity={0.6} />
        </g>
        <circle cx={62} cy={-10} r={20} fill="#F6C8AE" stroke={INK} strokeWidth={5} />
      </g>
      {/* badan hidung */}
      <path d="M-40 -150 C-36 -80 -50 -30 -96 20 C-136 66 -120 150 -60 150 L60 150 C120 150 136 66 96 20 C50 -30 36 -80 40 -150 Q0 -170 -40 -150 Z" fill={`url(#${id}nm)`} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <path d="M-60 120 C-62 98 -36 92 -24 110 C-30 126 -46 130 -60 120 Z M60 120 C62 98 36 92 24 110 C30 126 46 130 60 120 Z" fill="#B77562" />
      <ellipse cx={-30} cy={20} rx={22} ry={40} fill="#fff" opacity={0.4} transform="rotate(-15)" />
      {/* titik filamen kecil */}
      {[[-20, 70], [14, 62], [30, 90], [-40, 92], [0, 96]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={3.2} fill="#5A4038" opacity={0.6} />
      ))}
      {/* wajah */}
      {[-1, 1].map((s) => (
        <g key={s} transform={`translate(${s * 34} -14)`}>
          <ellipse rx={11} ry={15 * blink} fill={INK} />
          <circle cx={-3} cy={-5} r={4} fill="#fff" opacity={blink > 0.5 ? 1 : 0} />
          <ellipse cx={s * 12} cy={28} rx={16} ry={9} fill="#FF6F99" opacity={0.45} />
        </g>
      ))}
      <path d="M-18 34 Q0 52 18 34" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
      {/* keringat kerja */}
      <path transform={`translate(70 ${-90 + ((t * 30) % 16)}) scale(0.8)`} d={DROP} fill="#BFE6FF" stroke={INK} strokeWidth={4} />
      {/* helm proyek */}
      <g transform={`translate(0 ${-150 - (1 - hat) * 300}) rotate(${(1 - hat) * -30})`} opacity={Math.min(1, hat * 3)}>
        <path d="M-120 0 Q-120 -110 0 -116 Q120 -110 120 0 Z" fill={KM.yellow} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        <path d="M-150 0 L150 0 Q150 22 120 22 L-120 22 Q-150 22 -150 0 Z" fill="#F2B632" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
        <path d="M-24 -112 L-24 -6 Q0 2 24 -6 L24 -112" fill="#F2B632" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
        <path d="M-90 -40 Q-80 -86 -40 -100" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.6} />
        <rect x={-60} y={-60} width={30} height={14} rx={7} fill={KM.coral} />
      </g>
    </g>
  );
};

/** papan rambu kerja bergaris kuning-hitam */
export const WorkSign: React.FC<{ text: string; id: string; t: number }> = ({ text, id, t }) => {
  const w = text.length * 38 + 90;
  return (
    <g>
      <defs>
        <clipPath id={`${id}ws`}>
          <rect x={-w / 2} y={-62} width={w} height={124} rx={24} />
        </clipPath>
      </defs>
      <rect x={-w / 2} y={-62} width={w} height={124} rx={24} fill={INK} transform="translate(0 8)" />
      <rect x={-w / 2} y={-62} width={w} height={124} rx={24} fill={KM.yellow} stroke={INK} strokeWidth={6} />
      <g clipPath={`url(#${id}ws)`}>
        {Array.from({ length: Math.ceil(w / 40) + 4 }, (_, i) => (
          <g key={i}>
            <rect x={-w / 2 - 80 + i * 40 + ((t * 40) % 40)} y={-62} width={20} height={22} fill={INK} transform="skewX(-30)" />
            <rect x={-w / 2 - 80 + i * 40 + ((t * 40) % 40)} y={40} width={20} height={22} fill={INK} transform="skewX(-30)" />
          </g>
        ))}
      </g>
      <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={58} fill={INK} letterSpacing={2}>
        {text}
      </text>
    </g>
  );
};

/** panah putar (loop) */
export const LoopArrow: React.FC<{ r: number; rot: number; c?: string }> = ({ r, rot, c = KM.teal }) => (
  <g transform={`rotate(${rot})`}>
    <path d={`M${r} 0 A${r} ${r} 0 1 1 0 ${-r}`} fill="none" stroke={INK} strokeWidth={18} strokeLinecap="round" />
    <path d={`M${r} 0 A${r} ${r} 0 1 1 0 ${-r}`} fill="none" stroke={c} strokeWidth={10} strokeLinecap="round" />
    <path d={`M${-4} ${-r - 22} L${26} ${-r} L${-4} ${-r + 22} Z`} fill={c} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
  </g>
);

export { ip, spr };
