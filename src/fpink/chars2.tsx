// 5 calon karakter — kualitas setara chibi di video (gradasi kulit, bayangan poni, mata berlapis, kilau rambut).
import React, { useEffect, useState } from "react";
import { AbsoluteFill, continueRender, delayRender } from "remotion";
import { K, SANS, SERIF } from "../cakey/kit";

const INK = "#2B1D3A";
const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
const shade = (c: string, p: number) => {
  const to = p < 0 ? [40, 20, 30] : [255, 255, 255];
  const q = Math.abs(p);
  return "#" + hex(c).map((v, i) => Math.round(v + (to[i] - v) * q).toString(16).padStart(2, "0")).join("");
};

export type Look2 = {
  id: string;
  skin?: string;
  hair?: string;
  iris?: string;
  hairStyle: "long" | "wavy" | "bob" | "bun" | "short" | "hijab";
  hijab?: string;
  top: string;
  coat?: boolean;
  glasses?: boolean;
  freckles?: boolean;
  mouth?: "smile" | "open" | "grin";
  wink?: boolean;
  earring?: "pearl" | "star" | "none";
};

const FACE = "M-136 0 C-136 -104 -80 -152 0 -152 C80 -152 136 -104 136 0 C136 94 74 164 0 164 C-74 164 -136 94 -136 0 Z";

const BACK: Record<string, string> = {
  long: "M-160 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 160 -40 L178 250 Q120 292 70 262 L-70 262 Q-120 292 -178 250 Z",
  wavy: "M-158 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 158 -40 C172 40 150 90 176 150 C202 214 164 262 122 252 C100 282 70 272 60 252 L-60 252 C-70 272 -100 282 -122 252 C-164 262 -202 214 -176 150 C-150 90 -172 40 -158 -40 Z",
  bob: "M-162 -30 C-184 -196 184 -196 162 -30 L170 132 Q130 160 96 138 L-96 138 Q-130 160 -170 132 Z",
  bun: "M-152 -20 C-172 -184 172 -184 152 -20 L150 50 Q138 70 124 50 L-124 50 Q-138 70 -150 50 Z",
  short: "M-156 -20 C-176 -190 176 -190 156 -20 C166 30 150 80 140 96 Q120 80 124 40 L-124 40 Q-120 80 -140 96 C-150 80 -166 30 -156 -20 Z",
};
const BANGS: Record<string, string> = {
  long: "M-146 -10 C-150 -150 -40 -176 20 -168 C100 -160 156 -100 146 -6 C120 -60 90 -96 52 -112 C40 -80 0 -58 -40 -52 C-20 -78 -14 -100 -14 -112 C-60 -96 -110 -60 -146 -10 Z",
  wavy: "M-146 -6 C-158 -196 -30 -206 0 -168 C30 -206 158 -196 146 -6 C122 -72 64 -110 10 -124 Q0 -104 -10 -124 C-64 -110 -122 -72 -146 -6 Z",
  bob: "M-144 -14 C-156 -210 156 -210 144 -14 L144 -30 Q100 -24 70 -34 Q36 -24 0 -34 Q-36 -24 -70 -34 Q-100 -24 -144 -30 Z",
  bun: "M-146 -8 C-156 -196 156 -196 146 -8 C134 -50 108 -70 88 -76 Q80 -50 60 -48 Q52 -80 28 -86 Q16 -56 -8 -54 Q-18 -88 -44 -88 Q-54 -56 -78 -54 Q-86 -80 -104 -74 C-124 -64 -138 -40 -146 -8 Z",
  short: "M-148 -4 C-156 -160 -10 -184 60 -160 C130 -136 160 -80 148 0 C126 -50 96 -86 60 -102 C20 -72 -40 -66 -90 -60 C-60 -80 -46 -100 -40 -116 C-90 -96 -126 -60 -148 -4 Z",
};

const Eye: React.FC<{ x: number; side: number; id: string; iris: string; wink?: boolean }> = ({ x, side, id, iris, wink }) => {
  if (wink)
    return (
      <g transform={`translate(${x} 30)`}>
        <path d="M-32 6 Q0 -26 32 6" fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
        <path d="M24 0 L38 -10 M28 6 L42 2" stroke={INK} strokeWidth={5} strokeLinecap="round" transform={`scale(${side} 1)`} />
        <path d="M-28 -46 Q0 -60 30 -50" fill="none" stroke="#4A3036" strokeWidth={7} strokeLinecap="round" transform={`scale(${side} 1)`} />
      </g>
    );
  const cid = `ec${id}${side}`;
  return (
    <g transform={`translate(${x} 28)`}>
      <defs>
        <clipPath id={cid}>
          <ellipse rx={33} ry={41} />
        </clipPath>
        <linearGradient id={`ig${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(iris, -0.75)} />
          <stop offset="0.55" stopColor={iris} />
          <stop offset="1" stopColor={shade(iris, 0.45)} />
        </linearGradient>
      </defs>
      <ellipse rx={33} ry={41} fill="#fff" />
      <g clipPath={`url(#${cid})`}>
        <ellipse cy={-30} rx={40} ry={18} fill="#E9DCEF" opacity={0.8} />
        <ellipse cy={5} rx={27} ry={34} fill={`url(#ig${id})`} />
        <ellipse cy={7} rx={12} ry={16} fill="#170C1C" />
        <path d="M-20 22 Q0 40 20 22 Q0 32 -20 22 Z" fill={shade(iris, 0.6)} opacity={0.7} />
      </g>
      <circle cx={-11} cy={-12} r={10.5} fill="#fff" />
      <circle cx={11} cy={15} r={4.5} fill="#fff" />
      <circle cx={14} cy={-14} r={2.8} fill="#fff" opacity={0.9} />
      <path transform={`scale(${side} 1)`} d="M-40 -10 Q-8 -54 34 -26 L50 -38 L42 -20 L50 -14 L38 -14 Q14 -34 -36 -4 Z" fill={INK} />
      <path transform={`scale(${side} 1)`} d="M-30 -40 Q0 -60 34 -42" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.35} strokeLinecap="round" />
      <path d="M-24 38 Q0 48 24 38" fill="none" stroke={INK} strokeWidth={3} opacity={0.5} strokeLinecap="round" />
      <path transform={`scale(${side} 1)`} d="M-30 -70 Q0 -84 32 -70" fill="none" stroke="#4A3036" strokeWidth={7} strokeLinecap="round" />
    </g>
  );
};

export const Chibi2: React.FC<{ l: Look2 }> = ({ l }) => {
  const skin = l.skin ?? "#F8D8C2";
  const hair = l.hair ?? "#3B2A2E";
  const iris = l.iris ?? "#8A5A7E";
  const id = l.id;
  const hs = l.hairStyle;
  const sk = shade(skin, -0.14);
  return (
    <g>
      <defs>
        <radialGradient id={`sk${id}`} cx="48%" cy="38%" r="70%">
          <stop offset="0" stopColor={shade(skin, 0.35)} />
          <stop offset="0.65" stopColor={skin} />
          <stop offset="1" stopColor={sk} />
        </radialGradient>
        <linearGradient id={`hr${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(hair, 0.18)} />
          <stop offset="1" stopColor={shade(hair, -0.35)} />
        </linearGradient>
        <linearGradient id={`tp${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(l.top, 0.25)} />
          <stop offset="1" stopColor={shade(l.top, -0.12)} />
        </linearGradient>
        <radialGradient id={`bl${id}`}>
          <stop offset="0" stopColor="#FF6F99" stopOpacity="0.55" />
          <stop offset="1" stopColor="#FF6F99" stopOpacity="0" />
        </radialGradient>
        <clipPath id={`fc${id}`}>
          <path d={FACE} />
        </clipPath>
        <clipPath id={`hc${id}`}>
          <path d={hs === "hijab" ? "M0 0" : BANGS[hs]} />
        </clipPath>
      </defs>
      {/* rambut belakang / hijab belakang */}
      {hs === "hijab" ? (
        <path d="M-158 40 C-170 -128 -86 -190 0 -190 C86 -190 170 -128 158 40 C156 124 132 176 186 234 L206 300 L-206 300 L-186 234 C-132 176 -156 124 -158 40 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      ) : (
        <>
          <path d={BACK[hs]} fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          {hs === "bun" ? (
            <g>
              <circle cy={-206} r={58} fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} />
              <path d="M-36 -226 Q-10 -250 26 -240" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.3} />
              <path d="M-50 -170 Q0 -150 50 -170" fill="none" stroke={K.pink} strokeWidth={14} strokeLinecap="round" />
            </g>
          ) : null}
        </>
      )}
      {hs === "hijab" ? (
        <defs>
          <linearGradient id={`tp${id}h`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={shade(l.hijab!, 0.2)} />
            <stop offset="1" stopColor={shade(l.hijab!, -0.15)} />
          </linearGradient>
        </defs>
      ) : null}
      {/* leher + badan */}
      <path d="M-36 128 L-36 196 L36 196 L36 128 Z" fill={sk} stroke={INK} strokeWidth={5} />
      <path d="M-36 150 Q0 172 36 150 L36 128 L-36 128 Z" fill={shade(skin, -0.3)} opacity={0.35} />
      {hs === "hijab" ? (
        <path d="M-70 160 Q0 210 70 160 L84 300 L-84 300 Z" fill={shade(l.hijab!, -0.08)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      ) : (
        <>
          <path d="M-36 190 Q-150 200 -198 266 L-212 330 L212 330 L198 266 Q150 200 36 190 Q0 214 -36 190 Z" fill={`url(#tp${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          {l.coat ? (
            <>
              <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-46 330 L-20 220 Z M36 190 Q150 200 198 266 L212 330 L46 330 L20 220 Z" fill="#FFFFFF" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
              <path d="M-20 220 L-60 250 L-36 190 M20 220 L60 250 L36 190" fill="#F2F2F8" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
              <rect x={-150} y={272} width={56} height={10} rx={5} fill={K.pink} />
            </>
          ) : (
            <path d="M-44 192 L0 228 L-30 262 L-84 212 Z M44 192 L0 228 L30 262 L84 212 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          )}
          <path d="M-130 250 Q-120 290 -126 330 M130 250 Q120 290 126 330" fill="none" stroke={INK} strokeWidth={3} opacity={0.25} />
        </>
      )}
      {/* telinga */}
      {hs !== "hijab"
        ? [-1, 1].map((s) => (
            <g key={s}>
              <ellipse cx={s * 134} cy={24} rx={18} ry={26} fill={sk} stroke={INK} strokeWidth={5} />
              <path d={`M${s * 132} 14 Q${s * 142} 24 ${s * 132} 36`} fill="none" stroke={shade(skin, -0.35)} strokeWidth={4} strokeLinecap="round" />
            </g>
          ))
        : null}
      {/* wajah */}
      <path d={FACE} fill={`url(#sk${id})`} />
      <g clipPath={`url(#fc${id})`}>
        {/* bayangan poni di dahi */}
        {hs !== "hijab" ? <path d={BANGS[hs]} fill={shade(skin, -0.3)} opacity={0.35} transform="translate(4 16)" /> : <path d="M-150 -20 C-110 -60 110 -60 150 -20 L150 -60 L-150 -60 Z" fill={shade(skin, -0.3)} opacity={0.3} transform="translate(0 30)" />}
        <ellipse cy={150} rx={120} ry={40} fill={shade(skin, -0.25)} opacity={0.15} />
      </g>
      <path d={FACE} fill="none" stroke={INK} strokeWidth={6} />
      {/* blush */}
      <ellipse cx={-86} cy={80} rx={36} ry={22} fill={`url(#bl${id})`} />
      <ellipse cx={86} cy={80} rx={36} ry={22} fill={`url(#bl${id})`} />
      {[-1, 1].map((s) => (
        <path key={s} d={`M${s * 96} 74 l-6 10 M${s * 84} 74 l-6 10`} stroke="#FF6F99" strokeWidth={3} strokeLinecap="round" opacity={0.6} />
      ))}
      {l.freckles ? [[-78, 58], [-66, 66], [-90, 68], [74, 60], [88, 68], [66, 70]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={3.5} fill="#B5683F" opacity={0.7} />) : null}
      <Eye x={-56} side={-1} id={id} iris={iris} wink={l.wink} />
      <Eye x={56} side={1} id={id} iris={iris} />
      {l.glasses ? (
        <g fill="none" stroke={INK} strokeWidth={6}>
          <circle cx={-56} cy={30} r={52} fill="#fff" fillOpacity={0.12} />
          <circle cx={56} cy={30} r={52} fill="#fff" fillOpacity={0.12} />
          <path d="M-6 26 Q0 18 6 26" />
          <path d="M-108 22 L-134 14 M108 22 L134 14" />
          <path d="M-86 0 L-70 -14" stroke="#fff" strokeWidth={6} opacity={0.7} />
        </g>
      ) : null}
      {/* hidung */}
      <path d="M-2 72 Q6 82 -1 86" fill="none" stroke={shade(skin, -0.45)} strokeWidth={4} strokeLinecap="round" />
      <ellipse cx={4} cy={66} rx={4} ry={8} fill="#fff" opacity={0.5} />
      {/* mulut */}
      {l.mouth === "open" ? (
        <g>
          <path d="M-30 102 Q0 98 30 102 Q28 144 0 144 Q-28 144 -30 102 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-24 104 Q0 102 24 104 L22 112 Q0 110 -22 112 Z" fill="#fff" />
          <path d="M-16 136 Q0 122 16 136 Q0 144 -16 136 Z" fill="#FF8FB0" />
        </g>
      ) : l.mouth === "grin" ? (
        <g>
          <path d="M-30 104 Q0 132 30 104 Q0 114 -30 104 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-22 108 Q0 114 22 108 L18 114 Q0 118 -18 114 Z" fill="#fff" />
        </g>
      ) : (
        <g>
          <path d="M-24 106 Q0 126 24 106 Q0 116 -24 106 Z" fill="#E8446E" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
          <path d="M-8 112 Q0 116 8 112" fill="none" stroke="#fff" strokeWidth={3} strokeLinecap="round" opacity={0.6} />
        </g>
      )}
      {/* poni / hijab depan */}
      {hs === "hijab" ? (
        <g>
          <path d="M-118 10 C-122 -124 122 -124 118 10 C92 -62 -92 -62 -118 10 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-86 -66 Q0 -106 86 -66" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.45} />
          <path d="M-150 80 Q-140 160 -96 196 M150 80 Q140 160 96 196" fill="none" stroke={INK} strokeWidth={3} opacity={0.25} />
          <g transform="translate(96 176)">
            <circle r={15} fill={K.yellow} stroke={INK} strokeWidth={4} />
            <circle r={6} fill="#fff" />
          </g>
        </g>
      ) : (
        <g>
          <path d={BANGS[hs]} fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <g clipPath={`url(#hc${id})`}>
            <path d="M-96 -112 Q-50 -136 -6 -142" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.2} />
            <path d="M24 -142 Q60 -138 86 -120" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" opacity={0.16} />
            <path d="M-60 -130 Q-80 -80 -110 -40 M20 -146 Q10 -100 -20 -66 M80 -130 Q100 -90 116 -50" fill="none" stroke={INK} strokeWidth={3} opacity={0.35} strokeLinecap="round" />
          </g>
          {hs === "long" || hs === "wavy" ? (
            <path d="M-160 30 Q-172 130 -152 230 M160 30 Q172 130 152 230" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.18} />
          ) : null}
        </g>
      )}
      {/* anting */}
      {hs !== "hijab" && l.earring !== "none"
        ? [-1, 1].map((s) =>
            l.earring === "star" ? (
              <path key={s} transform={`translate(${s * 140} 66) scale(1.1)`} d="M0 -20 L6 -6 L20 -6 L9 3 L13 18 L0 9 L-13 18 L-9 3 L-20 -6 L-6 -6 Z" fill={K.yellow} stroke={INK} strokeWidth={3} />
            ) : (
              <g key={s}>
                <circle cx={s * 138} cy={60} r={10} fill="#fff" stroke={INK} strokeWidth={3} />
                <circle cx={s * 135} cy={57} r={3} fill="#fff" />
              </g>
            ),
          )
        : null}
    </g>
  );
};

export const LOOKS: [string, string, string, Look2, string][] = [
  ["1. NARA", "Hijab pashmina · lembut", "relate ke penonton berhijab", { id: "na", hairStyle: "hijab", hijab: "#F49BBE", top: "#F49BBE", iris: "#7A4E3A" }, "#FFE3EE"],
  ["2. KIKI", "Cepol · ceria & kocak", "ekspresi lebar buat reaksi", { id: "ki", hairStyle: "bun", hair: "#B5562F", top: "#FFC93C", iris: "#8A4E2A", mouth: "open", earring: "none" }, "#FFF3D1"],
  ["3. DINDA", "Rambut gelombang · elegan", "kesan beauty premium", { id: "di", hairStyle: "wavy", hair: "#2E1E24", top: "#7FD6C0", iris: "#5A3A5E", mouth: "smile" }, "#DDF6EF"],
  ["4. KAK AYU", "Kacamata + jas · ahli kulit", "cocok buat konten edukasi", { id: "ay", hairStyle: "short", hair: "#4A2C22", top: "#CDB8FF", coat: true, glasses: true, iris: "#6A4A3A", mouth: "grin" }, "#F1EAFF"],
  ["5. SASA", "Bob poni rata · Gen-Z", "energik, audiens muda", { id: "sa", hairStyle: "bob", hair: "#2D1B4E", top: "#FF8FB5", iris: "#4E3A8A", freckles: true, wink: true, earring: "star", mouth: "grin" }, "#E9E4FF"],
];

export const CharPick2: React.FC = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([document.fonts.load("900 60px Montserrat"), document.fonts.load("800 60px Montserrat"), document.fonts.load("italic 700 60px 'Playfair Display'")]).then(() => continueRender(h));
  }, [h]);
  const pos = [[290, 560], [790, 560], [290, 1130], [790, 1130], [540, 1700]];
  return (
    <AbsoluteFill style={{ background: "linear-gradient(165deg,#FFE4EE,#FFF7FA)" }}>
      <svg width={1080} height={2100} viewBox="0 0 1080 2100">
        <defs>
          <filter id="cshadow" x="-30%" y="-30%" width="160%" height="170%">
            <feDropShadow dx="0" dy="14" stdDeviation="14" floodColor="#6B3A5A" floodOpacity="0.22" />
          </filter>
        </defs>
        <text x={540} y={120} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={60} fill={INK}>
          Pilih karakter
        </text>
        <text x={540} y={190} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={56} fill={K.pink}>
          versi Claude
        </text>
        {LOOKS.map(([name, style, note, look, bg], i) => {
          const [x, y] = pos[i];
          return (
            <g key={name} transform={`translate(${x} ${y})`}>
              <rect x={-235} y={-300} width={470} height={540} rx={36} fill={INK} transform="translate(0 10)" />
              <rect x={-235} y={-300} width={470} height={540} rx={36} fill={bg} stroke={INK} strokeWidth={5} />
              <circle cx={0} cy={-110} r={170} fill="#fff" opacity={0.6} />
              <clipPath id={`cp2${i}`}>
                <rect x={-235} y={-300} width={470} height={400} rx={36} />
              </clipPath>
              <g clipPath={`url(#cp2${i})`}>
                <g transform="translate(0 -96) scale(0.7)" filter="url(#cshadow)">
                  <Chibi2 l={look} />
                </g>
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
