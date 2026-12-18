// 5 calon karakter baru (pengganti chibi gaya GPT). Semua digambar di pusat 0,0; kepala ±120, bahu sampai y≈270.
import React, { useEffect, useState } from "react";
import { AbsoluteFill, continueRender, delayRender } from "remotion";
import { K, SANS, SERIF } from "../cakey/kit";

const INK = K.ink;
const SK = "#F6D2B8";

/** 1. NARA — hijab pashmina, editorial lembut */
export const Nara: React.FC<{ skin?: string }> = ({ skin = SK }) => (
  <g>
    <path d="M-150 40 C-162 -120 -82 -178 0 -178 C82 -178 162 -120 150 40 C148 120 126 170 176 228 L196 272 L-196 272 L-176 228 C-126 170 -148 120 -150 40 Z" fill="#F7A8C4" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-60 150 Q0 196 60 150 L70 272 L-70 272 Z" fill="#F38DB3" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <ellipse cy={12} rx={100} ry={122} fill={skin} stroke={INK} strokeWidth={6} />
    <path d="M-114 0 C-114 -118 114 -118 114 0 C86 -64 -86 -64 -114 0 Z" fill="#F7A8C4" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-80 -60 Q0 -96 80 -60" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.6} />
    {[-1, 1].map((s) => (
      <g key={s} transform={`translate(${s * 40} 22)`}>
        <ellipse rx={10} ry={14} fill={INK} />
        <circle cx={-3} cy={-5} r={3.5} fill="#fff" />
        <path d={`M${-16 * s} -12 Q0 -22 ${16 * s} -16`} fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" transform={`scale(${s} 1)`} />
        <path d="M-16 -36 Q0 -44 16 -38" fill="none" stroke="#5B3A35" strokeWidth={5} strokeLinecap="round" />
      </g>
    ))}
    <ellipse cx={-62} cy={66} rx={20} ry={11} fill={K.pink} opacity={0.3} />
    <ellipse cx={62} cy={66} rx={20} ry={11} fill={K.pink} opacity={0.3} />
    <path d="M0 50 Q5 62 -2 66" fill="none" stroke={INK} strokeWidth={3.5} strokeLinecap="round" opacity={0.5} />
    <path d="M-20 88 Q0 104 20 88" fill="none" stroke="#D9436E" strokeWidth={6} strokeLinecap="round" />
    <g transform="translate(86 150)">
      <circle r={14} fill={K.yellow} stroke={INK} strokeWidth={4} />
      <circle r={5} fill="#fff" />
    </g>
  </g>
);

/** 2. KIKI — maskot bulat lucu, cepol, outline tebal */
export const Kiki: React.FC<{ skin?: string }> = ({ skin = SK }) => (
  <g>
    <path d="M-120 272 Q-120 170 0 170 Q120 170 120 272 Z" fill={K.yellow} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
    <path d="M-120 230 Q-160 200 -150 160" fill="none" stroke={INK} strokeWidth={30} strokeLinecap="round" />
    <path d="M-120 230 Q-160 200 -150 160" fill="none" stroke={skin} strokeWidth={16} strokeLinecap="round" />
    <circle cx={0} cy={-176} r={46} fill="#C8643B" stroke={INK} strokeWidth={8} />
    <rect x={-140} y={-140} width={280} height={290} rx={120} fill={skin} stroke={INK} strokeWidth={8} />
    <path d="M-140 -10 C-150 -150 150 -150 140 -10 C110 -70 60 -60 40 -96 C20 -60 -40 -50 -80 -80 C-100 -50 -120 -40 -140 -10 Z" fill="#C8643B" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
    <ellipse cx={-48} cy={30} rx={14} ry={22} fill={INK} />
    <ellipse cx={48} cy={30} rx={14} ry={22} fill={INK} />
    <circle cx={-52} cy={22} r={5} fill="#fff" />
    <circle cx={44} cy={22} r={5} fill="#fff" />
    <ellipse cx={-88} cy={76} rx={22} ry={13} fill={K.pink} opacity={0.4} />
    <ellipse cx={88} cy={76} rx={22} ry={13} fill={K.pink} opacity={0.4} />
    <path d="M-34 74 Q0 74 34 74 Q30 118 0 118 Q-30 118 -34 74 Z" fill="#E8446E" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-16 104 Q0 94 16 104" fill="#FF9AB6" />
  </g>
);

/** 3. DINDA — ilustrasi fashion proporsional, rambut panjang bergelombang */
export const Dinda: React.FC<{ skin?: string }> = ({ skin = SK }) => (
  <g>
    <path d="M-120 -40 C-150 -170 150 -170 120 -40 C150 40 120 120 150 200 C120 240 70 230 60 200 L-60 200 C-70 230 -120 240 -150 200 C-120 120 -150 40 -120 -40 Z" fill="#2E1E24" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-30 120 L-30 180 Q-130 190 -170 272 L170 272 Q130 190 30 180 L30 120 Z" fill={skin} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-40 176 Q0 196 40 176 L46 214 Q0 232 -46 214 Z M-170 272 Q-130 200 -46 206 Q0 226 46 206 Q130 200 170 272 Z" fill="#7FD6C0" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-88 0 C-92 -90 -50 -124 0 -124 C50 -124 92 -90 88 0 C88 80 46 134 0 134 C-46 134 -88 80 -88 0 Z" fill={skin} stroke={INK} strokeWidth={5} />
    <path d="M-96 10 C-110 -120 20 -150 70 -110 C100 -80 100 -40 92 0 C80 -50 50 -80 10 -90 C-20 -60 -60 -40 -96 10 Z" fill="#2E1E24" />
    {[-1, 1].map((s) => (
      <g key={s} transform={`translate(${s * 36} 16) scale(${s} 1)`}>
        <path d="M-20 0 Q0 -14 20 -2 Q0 8 -20 0 Z" fill="#fff" stroke={INK} strokeWidth={3} />
        <circle cx={2} cy={-2} r={7} fill="#3A2530" />
        <circle cx={0} cy={-4} r={2} fill="#fff" />
        <path d="M-22 -2 Q0 -18 24 -4 L30 -10" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
        <path d="M-20 -26 Q2 -34 24 -24" fill="none" stroke="#2E1E24" strokeWidth={5} strokeLinecap="round" />
      </g>
    ))}
    <path d="M2 30 L-6 58 Q0 62 8 58" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" opacity={0.6} />
    <path d="M-22 84 Q-10 76 0 80 Q10 76 22 84 Q10 98 0 98 Q-10 98 -22 84 Z" fill="#D64A6A" stroke={INK} strokeWidth={3} />
    <ellipse cx={-54} cy={56} rx={16} ry={9} fill={K.pink} opacity={0.25} />
    <ellipse cx={54} cy={56} rx={16} ry={9} fill={K.pink} opacity={0.25} />
    <circle cx={-90} cy={44} r={8} fill={K.yellow} stroke={INK} strokeWidth={3} />
  </g>
);

/** 4. MOMO — maskot botol foundation */
export const Momo: React.FC<{ liquid?: string }> = ({ liquid = "#E9B58E" }) => (
  <g>
    <path d="M-100 40 Q-160 10 -170 -40" fill="none" stroke={INK} strokeWidth={20} strokeLinecap="round" />
    <path d="M100 40 Q160 60 170 110" fill="none" stroke={INK} strokeWidth={20} strokeLinecap="round" />
    <circle cx={-172} cy={-48} r={18} fill="#fff" stroke={INK} strokeWidth={6} />
    <circle cx={172} cy={118} r={18} fill="#fff" stroke={INK} strokeWidth={6} />
    <rect x={-60} y={250} width={40} height={24} rx={10} fill={INK} />
    <rect x={20} y={250} width={40} height={24} rx={10} fill={INK} />
    <rect x={-44} y={-210} width={88} height={70} rx={14} fill={INK} />
    <rect x={-30} y={-200} width={14} height={50} rx={7} fill="#fff" opacity={0.3} />
    <rect x={-110} y={-150} width={220} height={400} rx={56} fill="#fff" stroke={INK} strokeWidth={8} />
    <rect x={-94} y={-40} width={188} height={274} rx={44} fill={liquid} />
    <rect x={-84} y={-130} width={22} height={340} rx={11} fill="#fff" opacity={0.55} />
    <ellipse cx={-40} cy={40} rx={12} ry={18} fill={INK} />
    <ellipse cx={40} cy={40} rx={12} ry={18} fill={INK} />
    <circle cx={-44} cy={33} r={5} fill="#fff" />
    <circle cx={36} cy={33} r={5} fill="#fff" />
    <ellipse cx={-70} cy={84} rx={18} ry={10} fill={K.pink} opacity={0.45} />
    <ellipse cx={70} cy={84} rx={18} ry={10} fill={K.pink} opacity={0.45} />
    <path d="M-22 80 Q0 104 22 80" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    <rect x={-56} y={150} width={112} height={44} rx={22} fill="#fff" stroke={INK} strokeWidth={4} />
    <text y={182} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.pink}>
      MOMO
    </text>
  </g>
);

/** 5. SASA — Gen-Z bob poni rata, freckles, anting bintang, mengedip */
export const Sasa: React.FC<{ skin?: string }> = ({ skin = SK }) => (
  <g>
    <path d="M-150 -30 C-160 -170 160 -170 150 -30 L156 130 Q100 150 80 120 L-80 120 Q-100 150 -156 130 Z" fill="#2D1B4E" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
    <path d="M-34 130 L-34 176 Q-140 186 -180 272 L180 272 Q140 186 34 176 L34 130 Z" fill={K.yellow} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
    <path d="M-34 130 L-34 176 Q0 198 34 176 L34 130 Z" fill={skin} stroke={INK} strokeWidth={6} />
    <path d="M-60 186 L-50 272 M60 186 L50 272" stroke={INK} strokeWidth={6} />
    <ellipse cy={20} rx={112} ry={122} fill={skin} stroke={INK} strokeWidth={7} />
    <path d="M-126 -10 C-130 -150 130 -150 126 -10 L126 -30 L-126 -30 Z" fill="#2D1B4E" />
    <path d="M-120 -30 L120 -30" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    <path d="M-80 -100 Q-20 -130 40 -118" fill="none" stroke="#5B3F8A" strokeWidth={10} strokeLinecap="round" />
    <path d="M-62 26 Q-44 6 -26 26" fill="none" stroke={INK} strokeWidth={7} strokeLinecap="round" />
    <ellipse cx={44} cy={22} rx={14} ry={20} fill={INK} />
    <circle cx={40} cy={14} r={5} fill="#fff" />
    {[[-66, 54], [-52, 62], [-74, 66], [60, 56], [74, 64], [52, 66]].map(([x, y], i) => (
      <circle key={i} cx={x} cy={y} r={3.5} fill="#B5683F" opacity={0.8} />
    ))}
    <path d="M-26 92 Q0 112 26 92" fill="#E8446E" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <path d="M-8 100 Q0 116 8 100" fill="#FF8FB0" />
    {[-1, 1].map((s) => (
      <path key={s} transform={`translate(${s * 120} 70) scale(1.1)`} d="M0 -20 L6 -6 L20 -6 L9 3 L13 18 L0 9 L-13 18 L-9 3 L-20 -6 L-6 -6 Z" fill={K.yellow} stroke={INK} strokeWidth={3} />
    ))}
  </g>
);

const LIST: [string, string, string, React.ReactNode, string][] = [
  ["1. NARA", "Hijab pashmina · lembut", "relate ke penonton berhijab", <Nara key="n" />, "#FFE3EE"],
  ["2. KIKI", "Maskot bulat · kocak", "ekspresi lebar, lucu buat reaksi", <Kiki key="k" />, "#FFF3D1"],
  ["3. DINDA", "Fashion flat · elegan", "kesan beauty premium", <Dinda key="d" />, "#DDF6EF"],
  ["4. MOMO", "Maskot botol · unik", "beda dari akun lain, gampang diingat", <Momo key="m" />, "#F6EAFF"],
  ["5. SASA", "Gen-Z bob · berani", "energik, cocok audiens muda", <Sasa key="s" />, "#E9E4FF"],
];

export const CharPick: React.FC = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([document.fonts.load("900 60px Montserrat"), document.fonts.load("700 60px Montserrat"), document.fonts.load("italic 700 60px 'Playfair Display'")]).then(() => continueRender(h));
  }, [h]);
  const pos = [[290, 560], [790, 560], [290, 1130], [790, 1130], [540, 1700]];
  return (
    <AbsoluteFill style={{ background: "linear-gradient(165deg,#FFE4EE,#FFF7FA)" }}>
      <svg width={1080} height={2100} viewBox="0 0 1080 2100">
        <text x={540} y={120} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={60} fill={INK}>
          Pilih karakter
        </text>
        <text x={540} y={190} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={56} fill={K.pink}>
          versi Claude
        </text>
        {LIST.map(([name, style, note, art, bg], i) => {
          const [x, y] = pos[i];
          return (
            <g key={name} transform={`translate(${x} ${y})`}>
              <rect x={-235} y={-300} width={470} height={540} rx={36} fill={INK} transform="translate(0 10)" />
              <rect x={-235} y={-300} width={470} height={540} rx={36} fill={bg} stroke={INK} strokeWidth={5} />
              <clipPath id={`cp${i}`}>
                <rect x={-235} y={-300} width={470} height={400} rx={36} />
              </clipPath>
              <g clipPath={`url(#cp${i})`}>
                <g transform="translate(0 -110) scale(0.78)">{art}</g>
              </g>
              <rect x={-235} y={100} width={470} height={140} fill="#fff" />
              <path d="M-235 100 L235 100" stroke={INK} strokeWidth={5} />
              <rect x={-235} y={-300} width={470} height={540} rx={36} fill="none" stroke={INK} strokeWidth={5} />
              <text x={-205} y={150} fontFamily={SANS} fontWeight={900} fontSize={38} fill={K.pink}>
                {name}
              </text>
              <text x={-205} y={188} fontFamily={SANS} fontWeight={800} fontSize={24} fill={INK}>
                {style}
              </text>
              <text x={-205} y={220} fontFamily={SANS} fontWeight={600} fontSize={21} fill={K.ink2}>
                {note}
              </text>
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};
