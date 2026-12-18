// Barang generik detail (tanpa merek) untuk video Sari: tube, jar, botol tetes, kalender, dokter, lup, matahari, dll.
// Semua berpusat di (0,0). Gerak hidup lewat transform dari pemanggil (squash, rotate, scale).
import React from "react";
import { K, SANS, SERIF } from "../cakey/kit";
import { shade } from "./Sari";

const INK = "#2B1D3A";
const st = { stroke: INK, strokeWidth: 5, strokeLinejoin: "round" as const };

let uid = 0;
const useId = (p: string) => React.useMemo(() => `${p}${uid++}`, [p]);

/** tube krim; squeeze 0-1 memipihkan badan, label = teks kecil di label */
export const Tube: React.FC<{ c?: string; cap?: string; label?: string; squeeze?: number; s?: number; tag?: string }> = ({
  c = "#FFB8C9", cap = "#FFFFFF", label = "CREAM", squeeze = 0, s = 1, tag,
}) => {
  const id = useId("tube");
  const w = 62 * (1 - squeeze * 0.25);
  return (
    <g transform={`scale(${s})`}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={shade(c, -0.18)} />
          <stop offset="0.35" stopColor={shade(c, 0.35)} />
          <stop offset="0.6" stopColor={c} />
          <stop offset="1" stopColor={shade(c, -0.22)} />
        </linearGradient>
      </defs>
      <ellipse cy={150} rx={70} ry={12} fill={INK} opacity={0.12} />
      {/* ujung lipat bergerigi */}
      <path d={`M${-w - 6} -128 L${w + 6} -128 L${w + 6} -112 L${-w - 6} -112 Z`} fill={shade(c, -0.1)} {...st} />
      {Array.from({ length: 9 }, (_, i) => (
        <path key={i} d={`M${-w - 6 + i * ((2 * w + 12) / 9)} -128 L${-w - 6 + (i + 0.5) * ((2 * w + 12) / 9)} -136 L${-w - 6 + (i + 1) * ((2 * w + 12) / 9)} -128`} fill={shade(c, -0.1)} stroke={INK} strokeWidth={3} />
      ))}
      <path d={`M${-w} -112 L${w} -112 Q${w + 4} 20 ${30} 100 L-30 100 Q${-w - 4} 20 ${-w} -112 Z`} fill={`url(#${id})`} {...st} />
      <path d={`M${-w + 14} -100 Q${-w + 10} 0 -18 86`} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.45} />
      {/* label */}
      <rect x={-w + 12} y={-62} width={2 * w - 24} height={70} rx={12} fill="#fff" opacity={0.92} stroke={INK} strokeWidth={3} />
      <text y={-30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={17} fill={shade(c, -0.55)} letterSpacing={1}>
        {label}
      </text>
      <rect x={-26} y={-18} width={52} height={6} rx={3} fill={shade(c, -0.2)} />
      <rect x={-18} y={-6} width={36} height={5} rx={2.5} fill={shade(c, -0.1)} />
      {/* leher + tutup */}
      <rect x={-26} y={98} width={52} height={14} rx={4} fill={shade(c, -0.15)} {...st} />
      <path d="M-34 110 L34 110 L30 150 Q0 158 -30 150 Z" fill={cap} {...st} />
      {[-18, -6, 6, 18].map((x) => (
        <path key={x} d={`M${x} 116 L${x} 146`} stroke={INK} strokeWidth={2.5} opacity={0.3} />
      ))}
      {tag ? (
        <g transform="translate(0 -170) rotate(-6)">
          <rect x={-70} y={-24} width={140} height={48} rx={24} fill={K.red} stroke={INK} strokeWidth={4} />
          <text y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill="#fff">
            {tag}
          </text>
        </g>
      ) : null}
    </g>
  );
};

/** jar pelembap; open 0-1 = tutup terangkat, krim berpusar terlihat */
export const Jar: React.FC<{ c?: string; lid?: string; open?: number; s?: number; label?: string }> = ({ c = "#BFE8FF", lid = "#FFFFFF", open = 0, s = 1, label = "MOIST" }) => {
  const id = useId("jar");
  return (
    <g transform={`scale(${s})`}>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={shade(c, -0.2)} />
          <stop offset="0.3" stopColor={shade(c, 0.4)} />
          <stop offset="1" stopColor={shade(c, -0.25)} />
        </linearGradient>
      </defs>
      <ellipse cy={78} rx={100} ry={14} fill={INK} opacity={0.12} />
      <path d="M-92 -20 L92 -20 L86 60 Q0 82 -86 60 Z" fill={`url(#${id})`} {...st} />
      <path d="M-76 -8 L-72 54" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.5} />
      <rect x={-56} y={4} width={112} height={40} rx={10} fill="#fff" opacity={0.9} stroke={INK} strokeWidth={3} />
      <text y={31} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={18} fill={shade(c, -0.6)} letterSpacing={1}>
        {label}
      </text>
      {/* krim di dalam */}
      <ellipse cy={-20} rx={92} ry={18} fill="#FFFDF8" {...st} />
      {open > 0.05 ? (
        <g opacity={Math.min(1, open * 2)}>
          <path d="M-50 -22 Q-20 -40 10 -24 Q30 -14 40 -28" fill="none" stroke="#E9E2D6" strokeWidth={6} strokeLinecap="round" />
          <path d="M-10 -20 Q0 -46 16 -30" fill="#FFFDF8" stroke="#E9E2D6" strokeWidth={4} />
        </g>
      ) : null}
      <g transform={`translate(${open * 120} ${-open * 110}) rotate(${open * 28})`}>
        <path d="M-98 -60 L98 -60 L98 -24 Q0 -10 -98 -24 Z" fill={lid} {...st} />
        <ellipse cy={-60} rx={98} ry={16} fill={shade(lid, 0.2)} {...st} />
        {Array.from({ length: 15 }, (_, i) => (
          <path key={i} d={`M${-88 + i * 12.6} -50 L${-88 + i * 12.6} -24`} stroke={INK} strokeWidth={2} opacity={0.18} />
        ))}
      </g>
    </g>
  );
};

/** botol serum tetes; level 0-1, drip = fase tetesan 0-1 */
export const Dropper: React.FC<{ c?: string; glass?: string; level?: number; drip?: number; s?: number; label?: string }> = ({
  c = "#FFD36B", glass = "#E9F6FF", level = 0.7, drip = -1, s = 1, label = "SERUM",
}) => {
  const id = useId("drp");
  const top = 60 - 120 * level;
  return (
    <g transform={`scale(${s})`}>
      <defs>
        <clipPath id={id}>
          <path d="M-52 -40 Q-52 -60 -32 -60 L32 -60 Q52 -60 52 -40 L52 70 Q52 90 32 90 L-32 90 Q-52 90 -52 70 Z" />
        </clipPath>
      </defs>
      <ellipse cy={96} rx={66} ry={10} fill={INK} opacity={0.12} />
      <path d="M-52 -40 Q-52 -60 -32 -60 L32 -60 Q52 -60 52 -40 L52 70 Q52 90 32 90 L-32 90 Q-52 90 -52 70 Z" fill={glass} {...st} />
      <g clipPath={`url(#${id})`}>
        <rect x={-60} y={top + 30} width={120} height={200} fill={c} opacity={0.85} />
        <ellipse cy={top + 30} rx={60} ry={8} fill={shade(c, 0.35)} />
      </g>
      <path d="M-40 -46 L-40 74" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.6} />
      <rect x={-38} y={4} width={76} height={50} rx={10} fill="#fff" stroke={INK} strokeWidth={3} />
      <text y={26} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={14} fill={INK} letterSpacing={1}>
        {label}
      </text>
      <rect x={-22} y={34} width={44} height={5} rx={2.5} fill={c} />
      {/* leher + pipet */}
      <rect x={-30} y={-84} width={60} height={26} rx={6} fill="#3B3346" {...st} />
      <path d="M-22 -86 L-22 -120 Q-22 -150 0 -150 Q22 -150 22 -120 L22 -86 Z" fill="#2B2236" {...st} />
      <path d="M-12 -132 Q-10 -142 -2 -144" stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={0.5} fill="none" />
      {drip >= 0 && drip <= 1 ? (
        <path
          transform={`translate(0 ${110 + drip * 80}) scale(${0.6 + Math.sin(drip * Math.PI) * 0.5})`}
          d="M0 -18 C8 -6 14 2 14 9 C14 17 7 22 0 22 C-7 22 -14 17 -14 9 C-14 2 -8 -6 0 -18 Z"
          fill={c} stroke={INK} strokeWidth={3}
          opacity={1 - Math.max(0, drip - 0.85) * 6}
        />
      ) : null}
    </g>
  );
};

/** kalender meja; n kotak dicentang (0..days), title di header */
export const Calendar: React.FC<{ title?: string; n?: number; days?: number; c?: string; s?: number; big?: string }> = ({ title = "HARI", n = 0, days = 14, c = K.red, s = 1, big }) => (
  <g transform={`scale(${s})`}>
    <rect x={-120} y={-100} width={240} height={220} rx={20} fill={INK} transform="translate(0 7)" />
    <rect x={-120} y={-100} width={240} height={220} rx={20} fill="#fff" {...st} />
    <path d="M-120 -80 Q-120 -100 -100 -100 L100 -100 Q120 -100 120 -80 L120 -46 L-120 -46 Z" fill={c} {...st} />
    <text y={-62} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill="#fff" letterSpacing={2}>
      {title}
    </text>
    {[-70, -24, 24, 70].map((x) => (
      <g key={x}>
        <rect x={x - 7} y={-118} width={14} height={34} rx={7} fill="#D9DEE8" {...st} strokeWidth={3.5} />
      </g>
    ))}
    {big ? (
      <text y={70} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={84} fill={INK}>
        {big}
      </text>
    ) : (
      Array.from({ length: days }, (_, i) => {
        const x = -96 + (i % 7) * 32, y = -28 + Math.floor(i / 7) * 44;
        const on = i < n;
        return (
          <g key={i} transform={`translate(${x} ${y})`}>
            <rect x={0} y={0} width={26} height={34} rx={6} fill={on ? shade(c, 0.75) : "#F4F1F7"} />
            {on ? <path d="M5 18 L11 25 L22 9" fill="none" stroke={c} strokeWidth={4.5} strokeLinecap="round" strokeLinejoin="round" /> : null}
          </g>
        );
      })
    )}
  </g>
);

/** ikon dokter kulit: lingkaran + salib + stetoskop */
export const DoctorBadge: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = K.teal }) => (
  <g transform={`scale(${s})`}>
    <circle r={96} fill={INK} transform="translate(0 7)" />
    <circle r={96} fill="#fff" {...st} />
    <circle r={78} fill={shade(c, 0.75)} />
    <path d="M-20 -56 L20 -56 L20 -20 L56 -20 L56 20 L20 20 L20 56 L-20 56 L-20 20 L-56 20 L-56 -20 L-20 -20 Z" fill={c} {...st} />
    <path d="M-72 30 Q-90 90 -30 96 Q30 96 40 60" fill="none" stroke="#5A6378" strokeWidth={9} strokeLinecap="round" />
    <circle cx={44} cy={58} r={15} fill="#D9DEE8" {...st} strokeWidth={4} />
  </g>
);

/** tanda larangan (lingkaran merah + garis miring) di atas children */
export const NoSign: React.FC<{ s?: number; p?: number; children?: React.ReactNode }> = ({ s = 1, p = 1, children }) => (
  <g transform={`scale(${s})`}>
    <circle r={90} fill="#fff" {...st} />
    {children}
    <circle r={84} fill="none" stroke={K.red} strokeWidth={16} />
    <path d={`M-60 -60 L${-60 + 120 * p} ${-60 + 120 * p}`} stroke={K.red} strokeWidth={16} strokeLinecap="round" />
  </g>
);

/** siluet ibu hamil sederhana (ikon) */
export const PregIcon: React.FC<{ c?: string }> = ({ c = "#FF8FB0" }) => (
  <g>
    <circle cx={-6} cy={-46} r={18} fill={c} stroke={INK} strokeWidth={4} />
    <path d="M-22 -24 Q-8 -30 6 -24 Q14 -12 10 6 Q38 12 34 36 Q30 54 6 54 L-4 70 L-16 70 L-12 50 Q-28 40 -28 10 Q-30 -12 -22 -24 Z" fill={c} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
  </g>
);

/** kaca pembesar; children digambar di dalam lensa (sudah diperbesar oleh pemanggil) */
export const Magnifier: React.FC<{ r?: number; children?: React.ReactNode; id: string }> = ({ r = 120, children, id }) => (
  <g>
    <path d={`M${r * 0.7} ${r * 0.7} L${r * 1.45} ${r * 1.45}`} stroke={INK} strokeWidth={38} strokeLinecap="round" />
    <path d={`M${r * 0.72} ${r * 0.72} L${r * 1.42} ${r * 1.42}`} stroke="#8B5A3C" strokeWidth={26} strokeLinecap="round" />
    <clipPath id={id}>
      <circle r={r} />
    </clipPath>
    <circle r={r} fill="#fff" />
    <g clipPath={`url(#${id})`}>{children}</g>
    <circle r={r} fill="none" stroke="#D9DEE8" strokeWidth={18} />
    <circle r={r + 9} fill="none" stroke={INK} strokeWidth={5} />
    <circle r={r - 9} fill="none" stroke={INK} strokeWidth={3} />
    <path d={`M${-r * 0.6} ${-r * 0.3} A${r * 0.68} ${r * 0.68} 0 0 1 ${-r * 0.2} ${-r * 0.62}`} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.8} />
  </g>
);

/** matahari bersinar (rot = rotasi sinar) */
export const Sun: React.FC<{ s?: number; rot?: number; face?: boolean }> = ({ s = 1, rot = 0, face = true }) => (
  <g transform={`scale(${s})`}>
    <g transform={`rotate(${rot})`}>
      {Array.from({ length: 12 }, (_, i) => (
        <path key={i} d="M-12 -86 L0 -124 L12 -86 Z" fill={K.orange} stroke={INK} strokeWidth={4} strokeLinejoin="round" transform={`rotate(${i * 30})`} />
      ))}
    </g>
    <circle r={78} fill={K.yellow} {...st} />
    <circle cx={-24} cy={-26} r={20} fill="#fff" opacity={0.45} />
    {face ? (
      <g>
        <circle cx={-26} cy={-4} r={7} fill={INK} />
        <circle cx={26} cy={-4} r={7} fill={INK} />
        <path d="M-20 22 Q0 38 20 22" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      </g>
    ) : null}
  </g>
);

/** bintang kilau 4 sudut */
export const Glint: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = "#fff" }) => (
  <path transform={`scale(${s})`} d="M0 -26 Q4 -4 26 0 Q4 4 0 26 Q-4 4 -26 0 Q-4 -4 0 -26 Z" fill={c} stroke={INK} strokeWidth={2.5} />
);

/** kotak keterangan kecil "*ilustrasi" */
export const Note: React.FC<{ x: number; y: number; text?: string }> = ({ x, y, text = "*ilustrasi" }) => (
  <text x={x} y={y} fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={24} fill="#6A5A7B" opacity={0.85}>
    {text}
  </text>
);
