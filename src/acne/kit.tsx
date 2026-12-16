// Kit video jerawat: gaya kartu bertinta cakey/hair, palet koral + mint (menenangkan), ilustrasi wajah berjerawat & irisan pori
import React from "react";
import data from "../acne.json";
import { Face2, K, ip, rnd } from "../cakey/kit";

export * from "../cakey/kit";
export const EV = data.ev as Record<string, number>;
export const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;

export const A = {
  coral: "#FF6B6B",
  coral2: "#FFD3D0",
  red: "#E8344E",
  mint: "#3FD0B0",
  mint2: "#CFF7EC",
  pus: "#FFF3C4",
  sebum: "#F3C64A",
  scar: "#B7655F",
};

/** satu jerawat: stage 0 = benjolan merah kecil, 1 = meradang + kepala putih. pulse untuk denyut */
export const Pimple: React.FC<{ x: number; y: number; r?: number; head?: number; glow?: number; t: number; seed?: number }> = ({
  x, y, r = 22, head = 1, glow = 1, t, seed = 0,
}) => {
  const pulse = 1 + 0.07 * Math.sin(t * 6 + seed);
  return (
    <g transform={`translate(${x} ${y}) scale(${pulse})`}>
      <circle r={r * 2.1} fill={A.red} opacity={0.18 * glow} />
      <circle r={r * 1.5} fill={A.coral} opacity={0.35 * glow} />
      <circle r={r} fill="#F2706F" stroke="#C7384C" strokeWidth={3} />
      <ellipse cx={-r * 0.3} cy={-r * 0.35} rx={r * 0.3} ry={r * 0.2} fill="#fff" opacity={0.5} />
      {head > 0 ? <circle r={r * 0.42 * head} fill={A.pus} stroke="#E4C46A" strokeWidth={2} /> : null}
    </g>
  );
};

/** wajah (pusat 0,0 skala 1, sama dengan Face2) + jerawat. n: jumlah jerawat kecil yang tampil, big: ukuran jerawat besar */
export const AcneFace: React.FC<{ t: number; big?: number; bigHead?: number; small?: number; scar?: number; redness?: number; calm?: number }> = ({
  t, big = 1, bigHead = 1, small = 1, scar = 0, redness = 1, calm = 0,
}) => {
  const spots: [number, number, number][] = [[-96, 30, 11], [-70, 96, 9], [110, -40, 10], [84, 112, 11], [-40, -90, 8], [18, 150, 9], [-130, -40, 8]];
  return (
    <g>
      <Face2 t={t} look={{ spots: redness, dewy: calm }} />
      {spots.map(([x, y, r], i) => {
        const p = ip(small, [i / 9, i / 9 + 0.3], [0, 1], (v) => 1 - (1 - v) ** 3);
        if (p <= 0) return null;
        return <Pimple key={i} x={x} y={y} r={r * p} head={i % 2 ? 0 : 1} glow={0.6 * (1 - calm)} t={t} seed={i} />;
      })}
      {big > 0 ? <Pimple x={78} y={44} r={30 * big} head={bigHead} glow={1 - calm} t={t} seed={9} /> : null}
      {scar > 0 ? (
        <g opacity={scar}>
          <circle cx={78} cy={44} r={34} fill={A.scar} opacity={0.5} />
          <circle cx={78} cy={44} r={22} fill="#9B4B49" opacity={0.55} />
          {[[-96, 30], [84, 112]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={14} fill={A.scar} opacity={0.45} />
          ))}
        </g>
      ) : null}
    </g>
  );
};

/** potongan kulit: permukaan di y=0, pori di tengah. plug 0-1: sumbatan minyak+sel mati, inflame 0-1: radang, push: tekanan jari */
export const SkinSlice: React.FC<{ t: number; w?: number; plug?: number; inflame?: number; push?: number; bact?: number; id: string; oilAll?: number; rr?: number }> = ({
  t, w = 600, plug = 1, inflame = 0, push = 0, bact = 0, id, oilAll = 0, rr = 26,
}) => {
  const cx = 0;
  return (
    <g>
      <clipPath id={`ss${id}`}>
        <rect x={-w / 2} y={-250} width={w} height={500} rx={rr} />
      </clipPath>
      <g clipPath={`url(#ss${id})`}>
        <rect x={-w / 2} y={-250} width={w} height={500} fill="#EFFAFD" />
        <path d={`M${-w / 2} 0 ${Array.from({ length: 13 }, (_, i) => `L${-w / 2 + (i / 12) * w} ${Math.sin(i * 1.3) * 4}`).join(" ")} L${w / 2} 250 L${-w / 2} 250 Z`} fill="url(#kepi)" />
        {inflame > 0 ? <ellipse cx={cx} cy={90} rx={170 + inflame * 80} ry={110 + inflame * 60} fill={A.red} opacity={0.28 * inflame} /> : null}
        {/* kelenjar minyak */}
        <ellipse cx={cx - 120} cy={120} rx={46} ry={34} fill={A.sebum} stroke="#C9A02F" strokeWidth={3} opacity={0.9} />
        <ellipse cx={cx + 120} cy={120} rx={46} ry={34} fill={A.sebum} stroke="#C9A02F" strokeWidth={3} opacity={0.9} />
        {/* saluran pori */}
        <path d={`M${cx - 36} -4 L${cx - 30} 70 Q${cx - 60} 110 ${cx - 120} 110 M${cx + 36} -4 L${cx + 30} 70 Q${cx + 60} 110 ${cx + 120} 110`} fill="none" stroke="#C97B72" strokeWidth={5} />
        <path d={`M${cx - 36} -4 L${cx - 30} 90 L${cx + 30} 90 L${cx + 36} -4 Z`} fill="#F7C7BC" opacity={0.7} />
        {/* sumbatan: minyak + sel kulit mati */}
        {plug > 0 ? (
          <g transform={`translate(0 ${push * 40})`}>
            <path d={`M${cx - 34} ${70 - 74 * plug} L${cx - 30} 84 L${cx + 30} 84 L${cx + 34} ${70 - 74 * plug} Z`} fill={A.sebum} opacity={0.95} stroke="#C9A02F" strokeWidth={3} />
            {Array.from({ length: 6 }, (_, i) => (
              <path key={i} transform={`translate(${cx - 20 + (i % 3) * 20} ${-6 + Math.floor(i / 3) * 26 + (1 - plug) * 40}) rotate(${i * 50})`} d="M-9 -4 L3 -8 L10 1 L-2 6 Z" fill="#F7F3EE" stroke="#B9A79E" strokeWidth={2} opacity={plug} />
            ))}
          </g>
        ) : null}
        {/* bakteri */}
        {bact > 0
          ? Array.from({ length: 8 }, (_, i) => {
              const a = (t * 0.7 + i / 8) * Math.PI * 2;
              return <ellipse key={i} cx={cx + Math.cos(a) * (40 + (i % 3) * 14)} cy={60 + Math.sin(a * 1.3) * 26} rx={9} ry={5} fill="#6E4FD6" opacity={bact} transform={`rotate(${a * 40} ${cx} 60)`} />;
            })
          : null}
        {/* benjolan di permukaan */}
        {inflame > 0 ? (
          <g>
            <path d={`M${cx - 78} 2 Q${cx} ${-70 * inflame - 10} ${cx + 78} 2 Z`} fill="#F2706F" stroke="#C7384C" strokeWidth={4} />
            <ellipse cx={cx - 20} cy={-18 * inflame} rx={14} ry={8} fill="#fff" opacity={0.5} />
            <circle cx={cx} cy={-36 * inflame} r={14 * inflame} fill={A.pus} />
          </g>
        ) : null}
        {oilAll > 0
          ? [-220, -140, 140, 220].map((x, i) => <ellipse key={i} cx={x} cy={-4} rx={30 * oilAll} ry={8} fill={A.sebum} opacity={0.8} />)
          : null}
      </g>
      <rect x={-w / 2} y={-250} width={w} height={500} rx={rr} fill="none" stroke={K.ink} strokeWidth={5} />
    </g>
  );
};

/** tangan sederhana: dua jari menjepit dari kiri dan kanan. gap = jarak antar ujung jari (0 = menyentuh) */
export const Pinch: React.FC<{ gap: number; skin?: string }> = ({ gap, skin = "#F4BFA3" }) => (
  <g>
    {[-1, 1].map((s) => (
      <g key={s} transform={`translate(${s * (gap / 2 + 36)} 0) rotate(${s * -24})`}>
        <rect x={-34} y={-20} width={68} height={300} rx={34} fill={K.ink} transform="translate(5 7)" />
        <rect x={-34} y={-20} width={68} height={300} rx={34} fill={skin} stroke={K.ink} strokeWidth={5} />
        <path d="M-20 -6 Q0 -22 20 -6 L20 12 L-20 12 Z" fill="#FFD2C2" stroke={K.ink} strokeWidth={3} />
        <rect x={-12} y={70} width={10} height={170} rx={5} fill="#fff" opacity={0.35} />
      </g>
    ))}
  </g>
);

/** jari menunjuk ke bawah (menyentuh muka) */
export const Finger: React.FC<{ skin?: string }> = ({ skin = "#F4BFA3" }) => (
  <g>
    <rect x={-32} y={-300} width={64} height={310} rx={32} fill={K.ink} transform="translate(5 7)" />
    <rect x={-32} y={-300} width={64} height={310} rx={32} fill={skin} stroke={K.ink} strokeWidth={5} />
    <path d="M-18 -6 Q0 12 18 -6 L18 -20 L-18 -20 Z" fill="#FFD2C2" stroke={K.ink} strokeWidth={3} />
    <rect x={-10} y={-260} width={10} height={200} rx={5} fill="#fff" opacity={0.35} />
  </g>
);

/** wajah-simbol datar (bukan 3D) untuk strip kecil */
export const Mini: React.FC<{ r?: number }> = ({ r = 40 }) => (
  <g>
    <circle r={r} fill="#FFDCC6" stroke={K.ink} strokeWidth={4} />
    <circle cx={-r * 0.35} cy={-r * 0.1} r={r * 0.08} fill={K.ink} />
    <circle cx={r * 0.35} cy={-r * 0.1} r={r * 0.08} fill={K.ink} />
    <path d={`M${-r * 0.3} ${r * 0.3} Q0 ${r * 0.55} ${r * 0.3} ${r * 0.3}`} fill="none" stroke={K.ink} strokeWidth={3} strokeLinecap="round" />
  </g>
);

export { rnd };
