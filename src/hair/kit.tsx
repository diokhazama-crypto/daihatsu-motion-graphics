// Kit video "rambut rontok": memakai gaya kartu bertinta dari video cakey (yang terbukti ramai), palet segar aqua-lilac
import React from "react";
import data from "../hair.json";
import { K, ip, rnd } from "../cakey/kit";

export * from "../cakey/kit";
export const EV = data.ev as Record<string, number>;
export const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;

export const H = {
  hair: "#4A2E22",
  hair2: "#7A4A34",
  aqua: "#2EC4D6",
  aqua2: "#BFF3F8",
  foam: "#F4FBFF",
  oil: "#F3C64A",
  flake: "#F7F3EE",
};

/** sehelai rambut melengkung, akar (bulb) di (0,0), tumbuh ke atas sepanjang len */
export const Strand: React.FC<{ len?: number; curl?: number; w?: number; c?: string; bulb?: boolean; p?: number }> = ({
  len = 160, curl = 30, w = 4, c = H.hair, bulb = true, p = 1,
}) => {
  const d = `M0 0 C${curl} ${-len * 0.33} ${-curl} ${-len * 0.66} ${curl * 0.4} ${-len}`;
  return (
    <g>
      <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeDasharray={len * 1.3} strokeDashoffset={len * 1.3 * (1 - p)} />
      {bulb ? <ellipse cx={0} cy={2} rx={w * 1.3} ry={w * 1.9} fill="#E9D3C2" stroke={c} strokeWidth={2} /> : null}
    </g>
  );
};

/** sikat rambut (paddle) penuh rambut rontok; pusat di tengah kepala sikat */
export const Brush: React.FC<{ t: number; hair?: number }> = ({ t, hair = 1 }) => (
  <g>
    <rect x={-40} y={150} width={80} height={330} rx={40} fill={K.ink} transform="translate(8 10)" />
    <rect x={-40} y={150} width={80} height={330} rx={40} fill={K.purple} stroke={K.ink} strokeWidth={6} />
    <rect x={-22} y={180} width={14} height={260} rx={7} fill="#fff" opacity={0.35} />
    <ellipse cx={0} cy={0} rx={190} ry={230} fill={K.ink} transform="translate(10 12)" />
    <ellipse cx={0} cy={0} rx={190} ry={230} fill={K.lilac} stroke={K.ink} strokeWidth={7} />
    <ellipse cx={0} cy={0} rx={160} ry={198} fill="#3A2A4A" />
    {Array.from({ length: 9 }, (_, r) =>
      Array.from({ length: 7 }, (_, c) => {
        const x = -120 + c * 40 + (r % 2) * 20;
        const y = -160 + r * 40;
        if ((x / 160) ** 2 + (y / 198) ** 2 > 0.85) return null;
        return (
          <g key={`${r}-${c}`}>
            <circle cx={x} cy={y} r={7} fill={K.white} />
            <circle cx={x - 2} cy={y - 2} r={2.5} fill="#fff" opacity={0.9} />
          </g>
        );
      }),
    )}
    {/* gumpalan rambut kusut */}
    {Array.from({ length: 26 }, (_, i) => {
      const a = rnd(`br${i}`) * Math.PI * 2;
      const rr = 30 + rnd(`bq${i}`) * 140;
      const x0 = Math.cos(a) * rr * 0.8;
      const y0 = Math.sin(a) * rr;
      const sw = Math.sin(t * 1.6 + i) * 6;
      const L = 120 + rnd(`bl${i}`) * 160;
      const ang = rnd(`ba${i}`) * Math.PI * 2;
      const x1 = x0 + Math.cos(ang) * L;
      const y1 = y0 + Math.sin(ang) * L;
      const p = ip(hair, [i / 30, i / 30 + 0.3], [0, 1]);
      if (p <= 0) return null;
      return (
        <path
          key={i}
          d={`M${x0} ${y0} Q${(x0 + x1) / 2 + 60 * Math.sin(i) + sw} ${(y0 + y1) / 2 + 60 * Math.cos(i * 1.7)} ${x1} ${y1}`}
          fill="none" stroke={i % 3 ? H.hair : H.hair2} strokeWidth={i % 4 ? 6 : 8} strokeLinecap="round"
          strokeDasharray={600} strokeDashoffset={600 * (1 - p)} opacity={0.95}
        />
      );
    })}
  </g>
);

/** botol shampo generik */
export const Bottle: React.FC<{ c: string; label: string; cap?: string }> = ({ c, label, cap = K.ink }) => (
  <g>
    <path d="M-70 -120 Q-80 -150 -40 -160 L40 -160 Q80 -150 70 -120 L78 170 Q78 200 48 200 L-48 200 Q-78 200 -78 170 Z" fill={K.ink} transform="translate(8 10)" />
    <path d="M-70 -120 Q-80 -150 -40 -160 L40 -160 Q80 -150 70 -120 L78 170 Q78 200 48 200 L-48 200 Q-78 200 -78 170 Z" fill={c} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
    <rect x={-34} y={-215} width={68} height={60} rx={14} fill={cap} stroke={K.ink} strokeWidth={6} />
    <rect x={-50} y={-40} width={100} height={130} rx={16} fill={K.white} stroke={K.ink} strokeWidth={4} />
    <text y={20} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={label.length > 10 ? 13 : label.length > 6 ? 15 : 22} fill={K.ink}>
      {label}
    </text>
    <rect x={-28} y={40} width={56} height={6} rx={3} fill={c} />
    <rect x={-56} y={-120} width={16} height={270} rx={8} fill="#fff" opacity={0.45} />
  </g>
);

/**
 * Potongan kulit kepala: batang rambut di atas, permukaan kulit, folikel di bawah. Pusat permukaan di (0,0), lebar w.
 * oil: kilap minyak, flakes: ketombe, foam: busa shampo, fall: helai yang lepas, weak: rambut tipis/layu
 */
export const Scalp: React.FC<{ t: number; w?: number; oil?: number; flakes?: number; foam?: number; fall?: number; weak?: number; id: string }> = ({
  t, w = 620, oil = 0, flakes = 0, foam = 0, fall = 0, weak = 0, id,
}) => {
  const n = 9;
  return (
    <g>
      <clipPath id={`sc${id}`}>
        <rect x={-w / 2} y={-330} width={w} height={560} rx={26} />
      </clipPath>
      <g clipPath={`url(#sc${id})`}>
        <rect x={-w / 2} y={-330} width={w} height={560} fill="#EFFAFD" />
        {/* lapisan kulit */}
        <path d={`M${-w / 2} 0 ${Array.from({ length: 13 }, (_, i) => `L${-w / 2 + (i / 12) * w} ${Math.sin(i * 1.3) * 5}`).join(" ")} L${w / 2} 230 L${-w / 2} 230 Z`} fill="url(#kepi)" />
        <rect x={-w / 2} y={80} width={w} height={150} fill="#F2A08F" opacity={0.45} />
        {Array.from({ length: n }, (_, i) => {
          const x = -w / 2 + (i + 0.5) * (w / n);
          const falling = i % 3 === 1 ? fall : 0;
          const L = (170 + rnd(`sl${id}${i}`) * 60) * (1 - weak * 0.35);
          const dy = falling > 0 ? falling * falling * 260 : 0;
          const dx = falling > 0 ? Math.sin(falling * 5 + i) * 30 : 0;
          return (
            <g key={i}>
              {/* folikel */}
              <path d={`M${x - 16} 4 Q${x - 18} 70 ${x} 96 Q${x + 18} 70 ${x + 16} 4`} fill="#E58C7B" opacity={0.55} />
              <g transform={`translate(${x + dx} ${80 - dy}) rotate(${falling * 40 * (i % 2 ? 1 : -1)})`} opacity={falling > 0 ? 1 - falling * 0.5 : 1}>
                <Strand len={L + 80} curl={(12 + weak * 18) * (i % 2 ? 1 : -1) + Math.sin(t * 1.4 + i) * 4} w={5 - weak * 1.5} c={weak > 0.5 ? H.hair2 : H.hair} />
              </g>
            </g>
          );
        })}
        {/* minyak */}
        {oil > 0
          ? Array.from({ length: 7 }, (_, i) => {
              const x = -w / 2 + 40 + i * ((w - 80) / 6);
              return (
                <g key={i} opacity={oil}>
                  <ellipse cx={x} cy={-6} rx={30} ry={9} fill={H.oil} opacity={0.75} />
                  <ellipse cx={x - 8} cy={-9} rx={8} ry={3} fill="#fff" opacity={0.8} />
                </g>
              );
            })
          : null}
        {/* ketombe */}
        {flakes > 0
          ? Array.from({ length: 14 }, (_, i) => {
              const x = -w / 2 + 25 + rnd(`fk${id}${i}`) * (w - 50);
              const lift = i % 3 === 0 ? ((t * 0.5 + rnd(`fl${i}`)) % 1) * 120 : 0;
              const s = ip(flakes, [i / 20, i / 20 + 0.3], [0, 1]);
              return (
                <g key={i} transform={`translate(${x} ${-10 - lift}) rotate(${i * 37 + lift}) scale(${s})`} opacity={lift ? 1 - lift / 120 : 1}>
                  <path d="M-11 -4 L2 -8 L12 1 L-1 7 Z" fill={H.flake} stroke="#B9A79E" strokeWidth={2} />
                </g>
              );
            })
          : null}
        {/* busa */}
        {foam > 0
          ? Array.from({ length: 16 }, (_, i) => {
              const x = -w / 2 + 20 + (i / 15) * (w - 40);
              const y = -18 - (i % 3) * 22 + Math.sin(t * 3 + i) * 3;
              const r = (18 + (i % 4) * 7) * ip(foam, [i / 22, i / 22 + 0.35], [0, 1], (v) => 1 - (1 - v) ** 3);
              return (
                <g key={i}>
                  <circle cx={x} cy={y} r={r} fill={H.foam} stroke="#9ADCEB" strokeWidth={3} />
                  <circle cx={x - r * 0.3} cy={y - r * 0.3} r={r * 0.25} fill="#fff" />
                </g>
              );
            })
          : null}
      </g>
      <rect x={-w / 2} y={-330} width={w} height={560} rx={26} fill="none" stroke={K.ink} strokeWidth={5} />
    </g>
  );
};

/** pot tanaman; wilt 0 = segar, 1 = layu; crack = tanah retak */
export const Plant: React.FC<{ t: number; wilt: number; crack: number; label?: number }> = ({ t, wilt, crack }) => {
  const sway = Math.sin(t * 1.5) * 3 * (1 - wilt);
  const leaf = (side: number, y: number, s: number) => {
    const droop = wilt * 70 * side;
    return (
      <g transform={`translate(0 ${y}) rotate(${side * -35 + droop}) scale(${s})`}>
        <path d="M0 0 Q50 -40 120 -10 Q60 30 0 0 Z" transform={side < 0 ? "scale(-1 1)" : undefined} fill={wilt > 0.5 ? "#B6B85A" : "#4CC27A"} stroke={K.ink} strokeWidth={4} />
      </g>
    );
  };
  return (
    <g>
      <g transform={`rotate(${sway + wilt * 14})`}>
        <path d={`M0 0 Q${wilt * 30} -120 ${wilt * 70} ${-220 + wilt * 60}`} fill="none" stroke={wilt > 0.5 ? "#8E9A3E" : "#2FA45E"} strokeWidth={10} strokeLinecap="round" />
        <g transform={`translate(${wilt * 70} ${-220 + wilt * 60}) rotate(${wilt * 110})`}>
          <circle r={26} fill={wilt > 0.5 ? "#D9B44A" : K.yellow} stroke={K.ink} strokeWidth={4} />
          {Array.from({ length: 6 }, (_, i) => (
            <ellipse key={i} cx={0} cy={-40} rx={14} ry={24} fill={wilt > 0.5 ? "#D7A6B0" : K.pink} stroke={K.ink} strokeWidth={3} transform={`rotate(${i * 60})`} />
          ))}
          <circle r={18} fill={K.yellow} stroke={K.ink} strokeWidth={3} />
        </g>
        {leaf(1, -70, 0.9)}
        {leaf(-1, -120, 0.8)}
        {leaf(1, -160, 0.6)}
      </g>
      {/* pot */}
      <path d="M-150 0 L150 0 L120 200 L-120 200 Z" fill={K.ink} transform="translate(8 10)" />
      <path d="M-150 0 L150 0 L120 200 L-120 200 Z" fill={K.orange} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <rect x={-165} y={-20} width={330} height={50} rx={12} fill="#FF9F5C" stroke={K.ink} strokeWidth={6} />
      <ellipse cx={0} cy={-18} rx={150} ry={18} fill="#7A5236" stroke={K.ink} strokeWidth={4} />
      {[["M-110 -20 L-80 -12 L-60 -24 L-30 -14", 0], ["M20 -24 L50 -14 L70 -22 L100 -12", 0.3], ["M-40 -10 L-10 -22 L10 -12", 0.6]].map(([d, o], i) => (
        <path key={i} d={d as string} fill="none" stroke="#3A2416" strokeWidth={4} strokeLinecap="round" strokeDasharray={140} strokeDashoffset={140 * (1 - ip(crack, [o as number, (o as number) + 0.4], [0, 1]))} />
      ))}
    </g>
  );
};
