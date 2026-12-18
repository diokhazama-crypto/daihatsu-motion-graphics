// Props video "Mata Panda Nggak Hilang": semua generik tanpa merek, bentuk mulus; gerak lewat transform (squash, putar, partikel, kilau).
import React from "react";
import { K, SANS, SERIF, Spark, rnd } from "../cakey/kit";

const INK = "#2B1D3A";
const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const shade = (c: string, p: number) => {
  const to = p < 0 ? [30, 16, 40] : [255, 255, 255];
  const q = Math.abs(p);
  return "#" + hex(c).map((v, i) => Math.round(v + (to[i] - v) * q).toString(16).padStart(2, "0")).join("");
};
export const mix = (a: string, b: string, p: number) => {
  const A = hex(a), B = hex(b);
  const q = Math.max(0, Math.min(1, p));
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * q).toString(16).padStart(2, "0")).join("");
};
export const PD = {
  lav: "#8E7CF0", lav2: "#E7E1FF", night: "#4B3F8F", peach: "#FFB38A", sun: "#FFC93C", mint: "#5CC8A8", sky: "#BFE3FF",
  brown: "#8A5640", blue: "#6763C9", pink: "#FF6F9F", cream: "#FFF6E8",
};

// ------------------------------------------------------------------ weker dua lonceng (logam mengilap, palu bergetar)
export const AlarmClock: React.FC<{ t: number; ring: number; hour?: number; c?: string }> = ({ t, ring, hour = 8, c = "#FF7FA6" }) => {
  const sh = Math.sin(t * 70) * 6 * ring;
  const ham = Math.sin(t * 90) * 22 * ring;
  return (
    <g transform={`rotate(${sh})`}>
      <defs>
        <radialGradient id="acbody" cx="35%" cy="30%" r="75%">
          <stop offset="0" stopColor={shade(c, 0.5)} />
          <stop offset="0.6" stopColor={c} />
          <stop offset="1" stopColor={shade(c, -0.3)} />
        </radialGradient>
        <radialGradient id="acbell" cx="35%" cy="30%" r="80%">
          <stop offset="0" stopColor="#FFFFFF" />
          <stop offset="0.45" stopColor="#E3E6F0" />
          <stop offset="1" stopColor="#9097B0" />
        </radialGradient>
      </defs>
      {/* kaki */}
      {[-1, 1].map((s) => (
        <path key={s} d={`M${s * 56} 96 L${s * 82} 138`} stroke={INK} strokeWidth={14} strokeLinecap="round" />
      ))}
      {[-1, 1].map((s) => (
        <path key={`f${s}`} d={`M${s * 56} 96 L${s * 82} 138`} stroke="#B9BED0" strokeWidth={7} strokeLinecap="round" />
      ))}
      {/* lonceng + palu */}
      {[-1, 1].map((s) => (
        <g key={`b${s}`} transform={`translate(${s * 62} -104) rotate(${s * 28})`}>
          <path d="M-44 14 Q-44 -38 0 -38 Q44 -38 44 14 Z" fill="url(#acbell)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-28 -8 Q-24 -26 -6 -30" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.9} />
          <rect x={-6} y={-50} width={12} height={14} rx={4} fill="#9097B0" stroke={INK} strokeWidth={4} />
        </g>
      ))}
      <g transform={`translate(0 -128) rotate(${ham})`}>
        <rect x={-4} y={-30} width={8} height={30} rx={4} fill="#9097B0" stroke={INK} strokeWidth={3} />
        <circle cy={-32} r={10} fill="#C9CEDD" stroke={INK} strokeWidth={4} />
      </g>
      {/* badan */}
      <circle r={110} fill="url(#acbody)" stroke={INK} strokeWidth={7} />
      <circle r={86} fill="#FFFDF8" stroke={INK} strokeWidth={5} />
      <circle r={86} fill="none" stroke="#000" strokeWidth={10} opacity={0.05} />
      {Array.from({ length: 12 }, (_, i) => (
        <rect key={i} x={-3} y={-76} width={6} height={i % 3 ? 9 : 16} rx={3} fill={INK} transform={`rotate(${i * 30})`} />
      ))}
      {[12, 3, 6, 9].map((n, i) => (
        <text key={n} x={Math.sin((i * Math.PI) / 2) * 52} y={-Math.cos((i * Math.PI) / 2) * 52 + 9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
          {n}
        </text>
      ))}
      <rect x={-5} y={-46} width={10} height={50} rx={5} fill={INK} transform={`rotate(${hour * 30})`} />
      <rect x={-3.5} y={-64} width={7} height={68} rx={3.5} fill={INK} transform="rotate(0)" />
      <rect x={-1.5} y={-70} width={3} height={78} rx={1.5} fill={K.red} transform={`rotate(${(t * 360) % 360})`} />
      <circle r={9} fill={K.red} stroke={INK} strokeWidth={3} />
      {/* kaca + kilau */}
      <path d="M-62 -40 Q-50 -66 -22 -76" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.85} />
      <path d="M-70 -14 Q-68 -24 -64 -30" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.7} />
      <path d="M70 40 Q60 70 30 84" fill="none" stroke="#000" strokeWidth={8} strokeLinecap="round" opacity={0.08} />
      {/* garis getar */}
      {ring > 0.05
        ? [-1, 1].map((s) => (
            <g key={`r${s}`} opacity={ring} transform={`translate(${s * 150} -110)`}>
              <path d={`M0 -20 Q${s * 14} 0 0 20`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
              <path d={`M${s * 18} -32 Q${s * 38} 0 ${s * 18} 32`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
            </g>
          ))
        : null}
    </g>
  );
};

// ------------------------------------------------------------------ bantal empuk (jahitan, lekukan, bayangan)
export const Pillow: React.FC<{ sq?: number; c?: string }> = ({ sq = 0, c = "#FFFFFF" }) => (
  <g transform={`scale(${1 + sq * 0.12} ${1 - sq * 0.18})`}>
    <defs>
      <radialGradient id="pilg" cx="40%" cy="30%" r="80%">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="0.7" stopColor={c} />
        <stop offset="1" stopColor={shade(c, -0.16)} />
      </radialGradient>
    </defs>
    <ellipse cy={70} rx={190} ry={22} fill={INK} opacity={0.12} />
    <path d="M-190 -40 Q-200 -80 -150 -78 Q0 -96 150 -78 Q200 -80 190 -40 Q206 0 190 40 Q200 80 150 78 Q0 96 -150 78 Q-200 80 -190 40 Q-206 0 -190 -40 Z" fill="url(#pilg)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-166 -54 Q0 -70 166 -54 M-166 54 Q0 70 166 54" fill="none" stroke={INK} strokeWidth={3} strokeDasharray="8 8" opacity={0.25} />
    <path d="M-120 -40 Q-60 -56 20 -54" fill="none" stroke="#fff" strokeWidth={12} strokeLinecap="round" opacity={0.9} />
    <path d="M-40 20 Q0 34 60 20" fill="none" stroke={shade(c, -0.25)} strokeWidth={5} strokeLinecap="round" opacity={0.5} />
  </g>
);

/** selimut bermotif bulan + lipatan */
export const Blanket: React.FC<{ w: number; c: string; t: number }> = ({ w, c, t }) => {
  const br = Math.sin(t * 2.2) * 4;
  return (
    <g>
      <defs>
        <linearGradient id="blkg" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(c, 0.25)} />
          <stop offset="1" stopColor={shade(c, -0.1)} />
        </linearGradient>
        <clipPath id="blkc">
          <path d={`M0 ${-60 - br} Q${w * 0.35} ${-110 - br} ${w * 0.7} ${-70 - br} Q${w * 0.9} ${-50 - br} ${w} -30 L${w} 220 L0 220 Z`} />
        </clipPath>
      </defs>
      <path d={`M0 ${-60 - br} Q${w * 0.35} ${-110 - br} ${w * 0.7} ${-70 - br} Q${w * 0.9} ${-50 - br} ${w} -30 L${w} 220 L0 220 Z`} fill="url(#blkg)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <g clipPath="url(#blkc)">
        {Array.from({ length: 14 }, (_, i) => {
          const x = (i % 7) * (w / 6.5) + (i > 6 ? w / 13 : 0);
          const y = i > 6 ? 90 : 10;
          return i % 2 ? (
            <path key={i} transform={`translate(${x} ${y})`} d="M0 -13 L4 -4 L13 0 L4 4 L0 13 L-4 4 L-13 0 L-4 -4 Z" fill="#FFF3C4" opacity={0.9} />
          ) : (
            <path key={i} transform={`translate(${x} ${y})`} d="M5 -14 A14 14 0 1 0 14 7 A10 10 0 1 1 5 -14 Z" fill="#FFF3C4" opacity={0.9} />
          );
        })}
        <path d={`M-10 ${-40 - br} Q${w * 0.35} ${-88 - br} ${w * 0.7} ${-48 - br} Q${w * 0.9} ${-28 - br} ${w + 10} -8`} fill="none" stroke="#fff" strokeWidth={22} opacity={0.85} />
        <path d={`M${w * 0.3} 40 Q${w * 0.45} 70 ${w * 0.62} 50`} fill="none" stroke={shade(c, -0.3)} strokeWidth={5} strokeLinecap="round" opacity={0.5} />
      </g>
    </g>
  );
};

/** huruf Z melayang (tebal, outline) */
export const Zzz: React.FC<{ t: number; t0: number; x: number; y: number; n?: number; c?: string }> = ({ t, t0, x, y, n = 3, c = PD.lav }) => (
  <g>
    {Array.from({ length: n }, (_, i) => {
      const ph = (t - t0 - i * 0.45) / 1.35;
      if (ph < 0) return null;
      const f = ph % 1;
      const s = (0.5 + f * 0.8) * (i % 2 ? 0.8 : 1);
      return (
        <g key={i} transform={`translate(${x + f * 90 + Math.sin(f * 6) * 14} ${y - f * 170}) rotate(${-15 + f * 25}) scale(${s})`} opacity={Math.min(1, (1 - f) * 2.5)}>
          <text textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={70} fill={c} stroke={INK} strokeWidth={5} paintOrder="stroke">
            Z
          </text>
        </g>
      );
    })}
  </g>
);

// ------------------------------------------------------------------ jendela malam -> pagi (langit, bulan, matahari, bintang)
export const Window: React.FC<{ t: number; day: number; w?: number; h?: number }> = ({ t, day, w = 230, h = 250 }) => {
  const sky = mix("#3C3480", "#9ED8FF", day);
  const sky2 = mix("#6D5FC4", "#E9F7FF", day);
  const a = day * Math.PI;
  return (
    <g>
      <defs>
        <linearGradient id="wsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={sky} />
          <stop offset="1" stopColor={sky2} />
        </linearGradient>
        <clipPath id="wclip">
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} />
        </clipPath>
      </defs>
      <rect x={-w / 2 - 16} y={-h / 2 - 16} width={w + 32} height={h + 32} rx={34} fill="#FFFFFF" stroke={INK} strokeWidth={6} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="url(#wsky)" />
      <g clipPath="url(#wclip)">
        {Array.from({ length: 9 }, (_, i) => (
          <g key={i} transform={`translate(${(rnd(`ws${i}`) - 0.5) * w} ${(rnd(`wy${i}`) - 0.6) * h}) scale(${0.4 + 0.3 * Math.sin(t * 5 + i)})`} opacity={1 - day}>
            <Spark c="#FFF3C4" />
          </g>
        ))}
        {/* bulan turun, matahari naik (lintasan busur) */}
        <g transform={`translate(${-Math.cos(a) * 60 - 10} ${-40 + Math.sin(a) * 150})`} opacity={1 - day * 0.8}>
          <path d="M8 -36 A38 38 0 1 0 38 18 A28 28 0 1 1 8 -36 Z" fill="#FFF0A6" stroke={INK} strokeWidth={4} />
        </g>
        <g transform={`translate(${Math.cos(a) * 50 + 20} ${120 - Math.sin(a) * 190})`}>
          <g transform={`rotate(${t * 40})`}>
            {Array.from({ length: 8 }, (_, i) => (
              <rect key={i} x={-5} y={-62} width={10} height={20} rx={5} fill={K.yellow} transform={`rotate(${i * 45})`} />
            ))}
          </g>
          <circle r={36} fill={K.yellow} stroke={INK} strokeWidth={4} />
          <circle cx={-10} cy={-10} r={10} fill="#fff" opacity={0.6} />
        </g>
        <path d={`M${-w / 2} ${h / 2 - 34} Q${-w / 4} ${h / 2 - 60} 0 ${h / 2 - 40} Q${w / 4} ${h / 2 - 66} ${w / 2} ${h / 2 - 44} L${w / 2} ${h / 2} L${-w / 2} ${h / 2} Z`} fill={mix("#2F2A66", "#8FD3A8", day)} />
      </g>
      <path d={`M0 ${-h / 2} L0 ${h / 2} M${-w / 2} 0 L${w / 2} 0`} stroke="#FFFFFF" strokeWidth={12} />
      <path d={`M0 ${-h / 2} L0 ${h / 2} M${-w / 2} 0 L${w / 2} 0`} stroke={INK} strokeWidth={3} opacity={0.3} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="none" stroke={INK} strokeWidth={5} />
      <path d={`M${-w / 2 + 20} ${-h / 2 + 50} L${-w / 2 + 60} ${-h / 2 + 14}`} stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.5} />
    </g>
  );
};

// ------------------------------------------------------------------ jam dinding (jarum berputar), bingkai kayu
export const WallClock: React.FC<{ t: number; spin: number }> = ({ t, spin }) => (
  <g>
    <defs>
      <radialGradient id="wcf" cx="40%" cy="35%" r="70%">
        <stop offset="0" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#F1ECFF" />
      </radialGradient>
    </defs>
    <circle r={96} fill={PD.lav} stroke={INK} strokeWidth={7} />
    <circle r={96} fill="none" stroke="#fff" strokeWidth={4} opacity={0.4} strokeDasharray="60 400" transform="rotate(200)" />
    <circle r={78} fill="url(#wcf)" stroke={INK} strokeWidth={4} />
    {Array.from({ length: 12 }, (_, i) => (
      <rect key={i} x={-3} y={-70} width={6} height={i % 3 ? 8 : 15} rx={3} fill={INK} transform={`rotate(${i * 30})`} />
    ))}
    <rect x={-5} y={-40} width={10} height={46} rx={5} fill={INK} transform={`rotate(${240 + spin * 30 * 4})`} />
    <rect x={-3.5} y={-60} width={7} height={66} rx={3.5} fill={PD.pink} transform={`rotate(${spin * 360 * 4 + Math.sin(t * 3) * 1.5})`} />
    <circle r={9} fill={INK} />
    {/* blur gerak saat berputar cepat */}
    {spin > 0.02 && spin < 0.98 ? <circle r={58} fill="none" stroke={PD.pink} strokeWidth={10} opacity={0.18} strokeDasharray="40 330" transform={`rotate(${spin * 1440 - 50})`} /> : null}
    <path d="M-56 -30 Q-46 -54 -20 -62" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.9} />
  </g>
);

// ------------------------------------------------------------------ mug kopi (uap naik, kilap keramik)
export const Mug: React.FC<{ t: number; c?: string }> = ({ t, c = "#FFFFFF" }) => (
  <g>
    {[0, 1, 2].map((i) => {
      const f = (t * 0.7 + i / 3) % 1;
      return (
        <circle key={i} cx={-16 + i * 16 + Math.sin(f * 7 + i) * 8} cy={-60 - f * 90} r={8 + f * 12} fill="#fff" opacity={(1 - f) * 0.7} stroke={INK} strokeWidth={2} strokeOpacity={(1 - f) * 0.4} />
      );
    })}
    <path d="M40 -26 Q78 -26 76 6 Q74 34 38 32" fill="none" stroke={INK} strokeWidth={16} strokeLinecap="round" />
    <path d="M40 -26 Q78 -26 76 6 Q74 34 38 32" fill="none" stroke={c} strokeWidth={8} strokeLinecap="round" />
    <path d="M-46 -48 L46 -48 L40 46 Q0 58 -40 46 Z" fill={c} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <ellipse cy={-48} rx={46} ry={11} fill="#6B3F2A" stroke={INK} strokeWidth={5} />
    <ellipse cx={-10} cy={-50} rx={16} ry={4} fill="#A9724F" opacity={0.8} />
    <path d="M-32 -30 L-28 34" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.7} />
    <path d="M-14 4 C-24 -8 -34 4 -14 20 C6 4 -4 -8 -14 4 Z" fill={PD.pink} opacity={0.8} />
  </g>
);

// ------------------------------------------------------------------ meteran setengah lingkaran
export const Gauge: React.FC<{ v: number; t: number; label: string }> = ({ v, t, label }) => {
  const ang = -90 + 180 * v + Math.sin(t * 30) * 2 * v;
  const segs = ["#7FD6A8", "#FFD36E", "#FFA06B", "#FF5C7A"];
  return (
    <g>
      <path d="M-170 0 A170 170 0 0 1 170 0 L170 40 Q170 60 150 60 L-150 60 Q-170 60 -170 40 Z" fill="#fff" stroke={INK} strokeWidth={6} />
      {segs.map((c, i) => {
        const a0 = Math.PI + (i * Math.PI) / 4, a1 = Math.PI + ((i + 1) * Math.PI) / 4;
        const R = 140, r = 96;
        return (
          <path key={i} d={`M${Math.cos(a0) * R} ${Math.sin(a0) * R} A${R} ${R} 0 0 1 ${Math.cos(a1) * R} ${Math.sin(a1) * R} L${Math.cos(a1) * r} ${Math.sin(a1) * r} A${r} ${r} 0 0 0 ${Math.cos(a0) * r} ${Math.sin(a0) * r} Z`} fill={c} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        );
      })}
      <g transform={`rotate(${ang})`}>
        <path d="M-10 0 L0 -128 L10 0 Z" fill={INK} />
      </g>
      <circle r={18} fill={INK} />
      <circle r={7} fill="#fff" />
      <text y={46} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK} letterSpacing={1}>
        {label}
      </text>
    </g>
  );
};

// ------------------------------------------------------------------ kepingan puzzle (tonjolan bulat, mulus)
export const PUZZ = "M-70 -70 L-16 -70 C-16 -96 16 -96 16 -70 L70 -70 L70 -16 C96 -16 96 16 70 16 L70 70 L16 70 C16 44 -16 44 -16 70 L-70 70 Z";
export const Puzzle: React.FC<{ c: string; children?: React.ReactNode; locked?: boolean }> = ({ c, children, locked }) => (
  <g>
    <path d={PUZZ} fill={INK} transform="translate(0 8)" />
    <path d={PUZZ} fill={locked ? "#FFFFFF" : c} stroke={INK} strokeWidth={6} strokeLinejoin="round" strokeDasharray={locked ? "14 10" : undefined} />
    {!locked ? <path d="M-56 -50 L-56 30" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.45} /> : null}
    {children}
  </g>
);

// ------------------------------------------------------------------ cermin tangan (kaca dengan kilau menyapu)
export const HandMirror: React.FC<{ t: number; children?: React.ReactNode }> = ({ t, children }) => (
  <g>
    <rect x={-14} y={70} width={28} height={130} rx={14} fill="#F2A7C3" stroke={INK} strokeWidth={6} />
    <path d="M-4 84 L-4 186" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.5} />
    <ellipse rx={98} ry={108} fill="#F2A7C3" stroke={INK} strokeWidth={7} />
    <clipPath id="hmc">
      <ellipse rx={80} ry={90} />
    </clipPath>
    <ellipse rx={80} ry={90} fill="#E8F4FF" />
    <g clipPath="url(#hmc)">
      {children}
      <rect x={-200 + ((t * 0.5) % 1.4) * 330} y={-120} width={36} height={240} fill="#fff" opacity={0.55} transform="rotate(25)" />
    </g>
    <ellipse rx={80} ry={90} fill="none" stroke={INK} strokeWidth={4} />
    {[0, 60, 120, 180, 240, 300].map((a) => (
      <circle key={a} cx={Math.cos((a * Math.PI) / 180) * 98} cy={Math.sin((a * Math.PI) / 180) * 108} r={6} fill="#fff" stroke={INK} strokeWidth={2.5} />
    ))}
  </g>
);

/** kaca pembesar: lensa tembus + kilau */
export const Magnifier: React.FC<{ r?: number; children?: React.ReactNode; id: string }> = ({ r = 110, children, id }) => (
  <g>
    <g transform={`rotate(45) translate(0 ${r + 10})`}>
      <rect x={-20} y={0} width={40} height={140} rx={20} fill="#5C4A86" stroke={INK} strokeWidth={6} />
      <rect x={-24} y={-6} width={48} height={28} rx={10} fill="#C9CEDD" stroke={INK} strokeWidth={5} />
      <path d="M-6 30 L-6 126" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.4} />
    </g>
    <clipPath id={`mg${id}`}>
      <circle r={r} />
    </clipPath>
    <circle r={r} fill="#fff" />
    <g clipPath={`url(#mg${id})`}>{children}</g>
    <circle r={r} fill="#CFE9FF" opacity={0.12} />
    <path d={`M${-r * 0.62} ${-r * 0.3} A${r * 0.7} ${r * 0.7} 0 0 1 ${-r * 0.2} ${-r * 0.66}`} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.85} />
    <circle r={r} fill="none" stroke="#C9CEDD" strokeWidth={14} />
    <circle r={r + 7} fill="none" stroke={INK} strokeWidth={5} />
    <circle r={r - 7} fill="none" stroke={INK} strokeWidth={3} opacity={0.5} />
  </g>
);

// ------------------------------------------------------------------ kompres gel dingin (kantong biru bening, butir gel, embun beku)
export const IcePack: React.FC<{ t: number; sq?: number }> = ({ t, sq = 0 }) => (
  <g transform={`scale(${1 + sq * 0.1} ${1 - sq * 0.1})`}>
    <defs>
      <linearGradient id="ipg" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#D8F1FF" />
        <stop offset="0.5" stopColor="#7FCBF5" />
        <stop offset="1" stopColor="#4A9DE0" />
      </linearGradient>
      <clipPath id="ipc">
        <rect x={-92} y={-56} width={184} height={112} rx={40} />
      </clipPath>
    </defs>
    <rect x={-104} y={-66} width={208} height={132} rx={48} fill="#EAF7FF" stroke={INK} strokeWidth={6} opacity={0.9} />
    <rect x={-92} y={-56} width={184} height={112} rx={40} fill="url(#ipg)" stroke={INK} strokeWidth={3} strokeOpacity={0.4} />
    <g clipPath="url(#ipc)">
      {Array.from({ length: 14 }, (_, i) => {
        const x = -80 + rnd(`ipx${i}`) * 160 + Math.sin(t * 2 + i) * 4;
        const y = -46 + rnd(`ipy${i}`) * 92 + Math.cos(t * 1.6 + i) * 3;
        return <circle key={i} cx={x} cy={y} r={4 + rnd(`ipr${i}`) * 7} fill="#fff" opacity={0.55} />;
      })}
      <rect x={-140 + ((t * 0.5) % 1.2) * 300} y={-80} width={30} height={170} fill="#fff" opacity={0.5} transform="rotate(25)" />
    </g>
    <path d="M-80 -40 Q-40 -52 10 -48" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.9} />
    <path d="M-104 0 L-120 0 M104 0 L120 0" stroke={INK} strokeWidth={6} strokeLinecap="round" opacity={0.0} />
    {/* kristal es kecil di sudut */}
    {[[70, -40], [-70, 36], [40, 40]].map(([x, y], i) => (
      <g key={i} transform={`translate(${x} ${y}) rotate(${t * 30 + i * 40}) scale(${0.5 + 0.15 * Math.sin(t * 5 + i)})`}>
        <path d="M0 -14 L0 14 M-12 -7 L12 7 M-12 7 L12 -7" stroke="#fff" strokeWidth={4} strokeLinecap="round" />
      </g>
    ))}
  </g>
);

/** uap dingin + kristal salju yang melayang dari titik (0,0) */
export const ColdMist: React.FC<{ t: number; on: number; n?: number }> = ({ t, on, n = 10 }) => (
  <g opacity={on}>
    {Array.from({ length: n }, (_, i) => {
      const f = (t * 0.55 + i / n) % 1;
      const x = (rnd(`cmx${i}`) - 0.5) * 220 + Math.sin(f * 5 + i) * 20;
      const y = -f * 160 + (rnd(`cmy${i}`) - 0.5) * 40;
      return i % 3 === 0 ? (
        <g key={i} transform={`translate(${x} ${y}) rotate(${f * 200}) scale(${0.6 + f * 0.6})`} opacity={(1 - f) * 0.95}>
          <path d="M0 -12 L0 12 M-10 -6 L10 6 M-10 6 L10 -6" stroke="#fff" strokeWidth={4} strokeLinecap="round" />
          <path d="M0 -12 L0 12 M-10 -6 L10 6 M-10 6 L10 -6" stroke="#7FCBF5" strokeWidth={1.5} strokeLinecap="round" />
        </g>
      ) : (
        <circle key={i} cx={x} cy={y} r={10 + f * 22} fill="#fff" opacity={(1 - f) * 0.55} />
      );
    })}
  </g>
);

// ------------------------------------------------------------------ tube sunscreen generik (tutup flip, label, kilap)
export const SunTube: React.FC<{ sq?: number; t: number }> = ({ sq = 0, t }) => (
  <g>
    <defs>
      <linearGradient id="stg" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#FFE9A8" />
        <stop offset="0.35" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#FFD36E" />
      </linearGradient>
    </defs>
    <g transform={`scale(${1 + sq * 0.14} ${1 - sq * 0.08})`}>
      {/* tutup flip di bawah (tube berdiri terbalik) */}
      <rect x={-30} y={96} width={60} height={42} rx={12} fill="#FF8A3D" stroke={INK} strokeWidth={5} />
      <rect x={-30} y={96} width={60} height={12} rx={6} fill="#fff" opacity={0.35} />
      <path d="M-44 -120 L44 -120 L40 96 Q0 108 -40 96 Z" fill="url(#stg)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <rect x={-46} y={-134} width={92} height={20} rx={6} fill="#FFD36E" stroke={INK} strokeWidth={5} />
      {[-30, -15, 0, 15, 30].map((x) => (
        <path key={x} d={`M${x} -132 L${x} -116`} stroke={INK} strokeWidth={2.5} opacity={0.4} />
      ))}
      {/* label generik: matahari + garis */}
      <g transform="translate(0 -40)">
        <circle r={22} fill="#FFC93C" stroke={INK} strokeWidth={4} />
        <g transform={`rotate(${t * 30})`}>
          {Array.from({ length: 8 }, (_, i) => (
            <rect key={i} x={-3} y={-36} width={6} height={9} rx={3} fill="#FF8A3D" transform={`rotate(${i * 45})`} />
          ))}
        </g>
      </g>
      <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={21} fill={INK} letterSpacing={1}>
        SUN
      </text>
      <text y={44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={17} fill={INK} opacity={0.75} letterSpacing={1}>
        CREAM
      </text>
      <rect x={-26} y={58} width={52} height={7} rx={3.5} fill="#FF8A3D" opacity={0.7} />
      <path d="M-30 -108 L-27 84" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.85} />
    </g>
  </g>
);

// ------------------------------------------------------------------ panda chibi (bulu, pipi, bambu, kilau mata)
export const Panda: React.FC<{ t: number; wave?: number; s?: number; blink?: number; happy?: number }> = ({ t, wave = 0, s = 1, blink = 1, happy = 0 }) => {
  const W = "#FFFFFF", B = "#2E2838";
  const br = Math.sin(t * 3) * 0.02;
  return (
    <g transform={`scale(${s * (1 + br)} ${s * (1 - br)})`}>
      <defs>
        <radialGradient id="pdw" cx="40%" cy="30%" r="75%">
          <stop offset="0" stopColor="#FFFFFF" />
          <stop offset="1" stopColor="#E6E2EE" />
        </radialGradient>
        <radialGradient id="pdb" cx="40%" cy="30%" r="75%">
          <stop offset="0" stopColor="#5A526A" />
          <stop offset="1" stopColor={B} />
        </radialGradient>
      </defs>
      <ellipse cy={210} rx={150} ry={20} fill={INK} opacity={0.12} />
      {/* kaki */}
      {[-1, 1].map((k) => (
        <g key={k} transform={`translate(${k * 78} 178)`}>
          <ellipse rx={50} ry={36} fill="url(#pdb)" stroke={INK} strokeWidth={6} />
          <ellipse cy={4} rx={22} ry={16} fill="#F4A9C0" />
          {[-16, 0, 16].map((x) => (
            <circle key={x} cx={x} cy={-18} r={6} fill="#F4A9C0" />
          ))}
        </g>
      ))}
      {/* badan */}
      <ellipse cy={110} rx={140} ry={112} fill="url(#pdw)" stroke={INK} strokeWidth={6} />
      <ellipse cx={0} cy={140} rx={70} ry={50} fill="#fff" opacity={0.8} />
      {/* lengan kiri: pegang bambu */}
      <g transform="translate(-120 90) rotate(-10)">
        <rect x={-12} y={-110} width={24} height={210} rx={12} fill="#7BC043" stroke={INK} strokeWidth={5} />
        {[-60, 0, 50].map((y) => (
          <rect key={y} x={-15} y={y} width={30} height={9} rx={4} fill="#5C9E2E" stroke={INK} strokeWidth={3} />
        ))}
        <path d="M10 -90 Q50 -120 70 -96 Q44 -84 10 -80 Z" fill="#8FD158" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        <ellipse cx={0} cy={10} rx={38} ry={44} fill="url(#pdb)" stroke={INK} strokeWidth={6} />
      </g>
      {/* lengan kanan melambai */}
      <g transform={`translate(118 70) rotate(${-40 - wave * (30 + Math.sin(t * 14) * 25)})`}>
        <ellipse cx={0} cy={-46} rx={38} ry={58} fill="url(#pdb)" stroke={INK} strokeWidth={6} />
        <ellipse cx={0} cy={-80} rx={18} ry={14} fill="#F4A9C0" />
      </g>
      {/* kepala */}
      {[-1, 1].map((k) => (
        <g key={`e${k}`} transform={`translate(${k * 96} -170)`}>
          <circle r={46} fill="url(#pdb)" stroke={INK} strokeWidth={6} />
          <circle r={20} fill="#6E6480" />
        </g>
      ))}
      <ellipse cy={-80} rx={150} ry={128} fill="url(#pdw)" stroke={INK} strokeWidth={6} />
      <path d="M-100 -160 Q-40 -196 30 -190" fill="none" stroke="#fff" strokeWidth={12} strokeLinecap="round" opacity={0.9} />
      {/* bercak mata (bentuk tetes miring) */}
      {[-1, 1].map((k) => (
        <g key={`p${k}`} transform={`translate(${k * 56} -86) rotate(${k * -28})`}>
          <ellipse rx={40} ry={52} fill="url(#pdb)" />
          {happy > 0.5 ? (
            <path d="M-18 6 Q0 -16 18 6" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" transform={`rotate(${k * 28})`} />
          ) : (
            <g transform={`rotate(${k * 28}) scale(1 ${blink})`}>
              <circle r={18} fill="#fff" />
              <circle cx={2} cy={2} r={12} fill="#120C18" />
              <circle cx={-4} cy={-5} r={5} fill="#fff" />
            </g>
          )}
        </g>
      ))}
      {/* moncong */}
      <ellipse cy={-24} rx={52} ry={38} fill="#fff" stroke={INK} strokeWidth={4} opacity={0.9} />
      <path d="M-14 -38 Q0 -46 14 -38 Q10 -24 0 -22 Q-10 -24 -14 -38 Z" fill={B} />
      <path d="M0 -22 L0 -12 M-16 -10 Q-8 0 0 -12 Q8 0 16 -10" fill="none" stroke={INK} strokeWidth={4.5} strokeLinecap="round" />
      {[-1, 1].map((k) => (
        <ellipse key={`c${k}`} cx={k * 98} cy={-30} rx={24} ry={14} fill="#FF8FB0" opacity={0.6} />
      ))}
    </g>
  );
};

// ------------------------------------------------------------------ mata close-up (kartu jenis + polling): kelopak, bulu mata, lingkaran gelap
export const EyeZoom: React.FC<{ under: number; c: string; t: number; id: string; skin?: string; blinkOff?: number }> = ({ under, c, t, id, skin = "#F8D3BD", blinkOff = 0 }) => {
  const bl = Math.abs(Math.sin(t * 0.8 + blinkOff)) > 0.985 ? 0.12 : 1;
  return (
    <g>
      <defs>
        <radialGradient id={`ezs${id}`} cx="45%" cy="40%" r="70%">
          <stop offset="0" stopColor={shade(skin, 0.3)} />
          <stop offset="1" stopColor={shade(skin, -0.08)} />
        </radialGradient>
        <radialGradient id={`ezu${id}`} cx="50%" cy="35%" r="60%">
          <stop offset="0" stopColor={c} stopOpacity="0.95" />
          <stop offset="0.65" stopColor={c} stopOpacity="0.5" />
          <stop offset="1" stopColor={c} stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect x={-240} y={-200} width={480} height={400} fill={`url(#ezs${id})`} />
      <ellipse cy={44} rx={150} ry={74} fill={`url(#ezu${id})`} opacity={under} />
      <path d="M-120 30 Q0 112 120 30 Q0 78 -120 30 Z" fill={c} opacity={0.5 * under} />
      {/* alis */}
      <path d="M-120 -110 Q0 -150 120 -112" fill="none" stroke="#5A3A30" strokeWidth={16} strokeLinecap="round" />
      {/* mata */}
      <g transform={`scale(1 ${bl})`}>
        <path d="M-120 0 Q0 -86 120 0 Q0 64 -120 0 Z" fill="#fff" stroke={INK} strokeWidth={6} />
        <clipPath id={`ezc${id}`}>
          <path d="M-120 0 Q0 -86 120 0 Q0 64 -120 0 Z" />
        </clipPath>
        <g clipPath={`url(#ezc${id})`}>
          <circle cx={6} cy={-4} r={46} fill="#5A3A2E" />
          <circle cx={6} cy={-4} r={22} fill="#160C12" />
          <circle cx={-10} cy={-20} r={12} fill="#fff" />
          <path d="M-120 -40 Q0 -70 120 -40 L120 -22 Q0 -60 -120 -22 Z" fill={INK} opacity={0.18} />
        </g>
        <path d="M-124 2 Q0 -92 124 2" fill="none" stroke={INK} strokeWidth={10} strokeLinecap="round" />
        {[-80, -40, 0, 40, 80].map((x, i) => (
          <path key={x} d={`M${x} ${-40 - (2 - Math.abs(i - 2)) * 6} l${x * 0.08} -26`} stroke={INK} strokeWidth={6} strokeLinecap="round" />
        ))}
      </g>
      <path d="M-104 30 Q0 74 104 30" fill="none" stroke={shade(skin, -0.3)} strokeWidth={4} strokeLinecap="round" opacity={0.5} />
    </g>
  );
};

export { INK };
export const Label: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number; size?: number; fg?: string }> = ({ x, y, text, bg, s, rot = 0, size = 28, fg = "#fff" }) => {
  if (s <= 0.01) return null;
  const w = text.length * size * 0.72 + 46;
  const h = size * 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2 + 6} width={w} height={h} rx={h / 2} fill={INK} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} stroke={INK} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};
export const Note: React.FC<{ x?: number; y?: number; text?: string }> = ({ x = 930, y = 1222, text = "*ilustrasi" }) => (
  <text x={x} y={y} textAnchor="end" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
    {text}
  </text>
);
export const Q: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = PD.lav }) => (
  <g transform={`scale(${s})`}>
    <circle r={32} fill="#fff" stroke={INK} strokeWidth={5} />
    <text y={16} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={46} fill={c}>
      ?
    </text>
  </g>
);
