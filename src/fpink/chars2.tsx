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
  hairStyle: "long" | "wavy" | "bob" | "bun" | "short" | "hijab" | "pony" | "mid";
  clip?: string;
  tote?: string;
  outfit?: "blouse" | "coat" | "blazer" | "hoodie" | "sport" | "apron" | "scrub" | "barista" | "batik" | "cardigan";
  steth?: boolean;
  idcard?: boolean;
  phones?: boolean;
  towel?: boolean;
  band?: string;
  brush?: boolean;
  prop?: "cup" | "book";
  scarf?: string;
  hat?: string;
  cap?: string;
  mic?: boolean;
  ring?: boolean;
  mask?: boolean;
  sweat?: boolean;
  hijab?: string;
  top: string;
  coat?: boolean;
  glasses?: boolean;
  freckles?: boolean;
  mouth?: "smile" | "open" | "grin";
  wink?: boolean;
  earring?: "pearl" | "star" | "none";
};

/** ekspresi opsional (video minum): mata, alis, mulut, kedip, arah lirik, retak kering, tetes air */
export type Ex = {
  eyes?: "open" | "happy" | "wide" | "squint" | "closed" | "side";
  brow?: "neutral" | "worried" | "angry" | "up" | "flat";
  mouth?: "smile" | "open" | "grin" | "o" | "frown" | "wavy" | "laugh" | "flat" | "teeth" | "drink";
  blink?: number;
  gx?: number;
  gy?: number;
  blush?: number;
  crack?: number;
  dull?: number;
  drops?: number;
  cream?: number;
  dewy?: number;
};
const BROW: Record<string, string> = {
  neutral: "M-28 -84 Q2 -98 30 -86",
  worried: "M-30 -100 Q0 -100 30 -80",
  angry: "M-30 -74 Q0 -88 30 -98",
  up: "M-28 -100 Q2 -114 30 -102",
  flat: "M-28 -86 L30 -88",
};

const FACE = "M-136 0 C-136 -104 -80 -152 0 -152 C80 -152 136 -104 136 0 C136 94 74 164 0 164 C-74 164 -136 94 -136 0 Z";

const BACK: Record<string, string> = {
  long: "M-160 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 160 -40 L178 250 Q120 292 70 262 L-70 262 Q-120 292 -178 250 Z",
  wavy: "M-158 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 158 -40 C172 40 150 90 176 150 C202 214 164 262 122 252 C100 282 70 272 60 252 L-60 252 C-70 272 -100 282 -122 252 C-164 262 -202 214 -176 150 C-150 90 -172 40 -158 -40 Z",
  bob: "M-162 -30 C-184 -196 184 -196 162 -30 L170 132 Q130 160 96 138 L-96 138 Q-130 160 -170 132 Z",
  bun: "M-152 -20 C-172 -184 172 -184 152 -20 L150 50 Q138 70 124 50 L-124 50 Q-138 70 -150 50 Z",
  mid: "M-158 -40 C-190 -190 -60 -215 0 -212 C60 -215 190 -190 158 -40 C166 40 156 110 192 156 Q170 192 128 170 Q110 184 94 162 L-94 162 Q-110 184 -128 170 Q-170 192 -192 156 C-156 110 -166 40 -158 -40 Z",
  pony: "M-152 -20 C-172 -184 172 -184 152 -20 L150 40 Q138 60 124 40 L-124 40 Q-138 60 -150 40 Z",
  short: "M-156 -20 C-176 -190 176 -190 156 -20 C166 30 150 80 140 96 Q120 80 124 40 L-124 40 Q-120 80 -140 96 C-150 80 -166 30 -156 -20 Z",
};
const BANGS: Record<string, string> = {
  mid: "M-148 -4 C-160 -196 -20 -210 50 -180 C120 -156 160 -96 148 0 C130 -50 104 -82 70 -98 C66 -70 50 -50 30 -40 C36 -66 34 -88 24 -104 C-20 -80 -80 -50 -148 -4 Z",
  pony: "M-146 -10 C-156 -190 -30 -200 30 -176 C100 -160 156 -100 146 -6 C120 -60 90 -96 52 -112 C40 -80 0 -58 -40 -52 C-20 -78 -14 -100 -14 -112 C-60 -96 -110 -60 -146 -10 Z",
  long: "M-146 -10 C-150 -150 -40 -176 20 -168 C100 -160 156 -100 146 -6 C120 -60 90 -96 52 -112 C40 -80 0 -58 -40 -52 C-20 -78 -14 -100 -14 -112 C-60 -96 -110 -60 -146 -10 Z",
  wavy: "M-146 -6 C-158 -196 -30 -206 0 -168 C30 -206 158 -196 146 -6 C122 -72 64 -110 10 -124 Q0 -104 -10 -124 C-64 -110 -122 -72 -146 -6 Z",
  bob: "M-144 -14 C-156 -210 156 -210 144 -14 L144 -30 Q100 -24 70 -34 Q36 -24 0 -34 Q-36 -24 -70 -34 Q-100 -24 -144 -30 Z",
  bun: "M-146 -6 C-158 -196 -30 -206 0 -168 C30 -206 158 -196 146 -6 C122 -72 64 -110 10 -124 Q0 -104 -10 -124 C-64 -110 -122 -72 -146 -6 Z",
  short: "M-148 -4 C-156 -160 -10 -184 60 -160 C130 -136 160 -80 148 0 C126 -50 96 -86 60 -102 C20 -72 -40 -66 -90 -60 C-60 -80 -46 -100 -40 -116 C-90 -96 -126 -60 -148 -4 Z",
};

const Eye: React.FC<{ x: number; side: number; id: string; iris: string; wink?: boolean; ex?: Ex }> = ({ x, side, id, iris, wink, ex }) => {
  const mode = ex?.eyes ?? "open";
  const browD = BROW[ex?.brow ?? "neutral"];
  if (ex && (mode === "happy" || mode === "closed" || (ex.blink ?? 0) > 0.85)) {
    const d = mode === "happy" ? "M-32 10 Q0 -26 32 10" : "M-32 0 Q0 26 32 0";
    return (
      <g transform={`translate(${x} 28)`}>
        <path d={d} fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
        <path d={mode === "happy" ? "M26 2 L40 -8" : "M28 6 L40 14 M18 14 L26 24"} stroke={INK} strokeWidth={5} strokeLinecap="round" transform={`scale(${side} 1)`} />
        <path transform={`scale(${side} 1)`} d={browD} fill="none" stroke="#4A3036" strokeWidth={6} strokeLinecap="round" />
      </g>
    );
  }
  if (ex) {
    const cid = `ec${id}${side}`;
    const wide = mode === "wide";
    const sq = mode === "squint" ? 0.55 : 1;
    const bl = Math.max(0.1, 1 - (ex.blink ?? 0)) * sq;
    const gx = (ex.gx ?? (mode === "side" ? 12 : 0)) * 1, gy = ex.gy ?? 0;
    const ir = wide ? 0.66 : 1;
    return (
      <g transform={`translate(${x} 28)`}>
        <defs>
          <clipPath id={cid}>
            <ellipse rx={wide ? 35 : 33} ry={(wide ? 45 : 41) * bl} cy={(1 - bl) * 14} />
          </clipPath>
          <linearGradient id={`ig${id}`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={shade(iris, -0.75)} />
            <stop offset="0.55" stopColor={iris} />
            <stop offset="1" stopColor={shade(iris, 0.45)} />
          </linearGradient>
        </defs>
        <ellipse rx={wide ? 35 : 33} ry={(wide ? 45 : 41) * bl} cy={(1 - bl) * 14} fill="#fff" />
        <g clipPath={`url(#${cid})`}>
          <ellipse cy={-30} rx={40} ry={18} fill="#E9DCEF" opacity={0.8} />
          <g transform={`translate(${gx} ${gy}) scale(${ir})`}>
            <ellipse cy={5} rx={27} ry={34} fill={`url(#ig${id})`} />
            <ellipse cy={7} rx={12} ry={16} fill="#170C1C" />
            <path d="M-20 22 Q0 40 20 22 Q0 32 -20 22 Z" fill={shade(iris, 0.6)} opacity={0.7} />
            <circle cx={-11} cy={-12} r={10.5} fill="#fff" />
            <circle cx={11} cy={15} r={4.5} fill="#fff" />
          </g>
        </g>
        {mode === "squint" ? (
          <path transform={`scale(${side} 1)`} d="M-38 2 Q0 -12 38 -2" fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
        ) : (
          <path transform={`translate(0 ${(1 - bl) * 26}) scale(${side} ${wide ? 1.1 : 1})`} d="M-37 -20 Q0 -56 36 -22 L47 -31 L42 -14 Q0 -44 -35 -12 Z" fill={INK} />
        )}
        <path transform={`scale(${side} 1)`} d={browD} fill="none" stroke="#4A3036" strokeWidth={6} strokeLinecap="round" />
      </g>
    );
  }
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
      <path transform={`scale(${side} 1)`} d="M-37 -20 Q0 -56 36 -22 L47 -31 L42 -14 Q0 -44 -35 -12 Z" fill={INK} />
      <path d="M-18 40 Q0 46 18 40" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.25} strokeLinecap="round" />
      <path transform={`scale(${side} 1)`} d="M-28 -84 Q2 -98 30 -86" fill="none" stroke="#4A3036" strokeWidth={6} strokeLinecap="round" />
    </g>
  );
};

const MOUTH: Record<string, React.ReactNode> = {
  smile: (
    <g>
      <path d="M-22 102 Q0 106 22 102 Q18 128 0 128 Q-18 128 -22 102 Z" fill="#C93A5E" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
      <path d="M-12 121 Q0 112 12 121 Q0 128 -12 121 Z" fill="#FF8FB0" />
    </g>
  ),
  open: (
    <g>
      <path d="M-30 102 Q0 98 30 102 Q28 144 0 144 Q-28 144 -30 102 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-24 104 Q0 102 24 104 L22 112 Q0 110 -22 112 Z" fill="#fff" />
      <path d="M-16 136 Q0 122 16 136 Q0 144 -16 136 Z" fill="#FF8FB0" />
    </g>
  ),
  grin: (
    <g>
      <path d="M-30 104 Q0 132 30 104 Q0 114 -30 104 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-22 108 Q0 114 22 108 L18 114 Q0 118 -18 114 Z" fill="#fff" />
    </g>
  ),
  o: (
    <g>
      <ellipse cy={116} rx={15} ry={19} fill="#B8324F" stroke={INK} strokeWidth={5} />
      <ellipse cy={124} rx={8} ry={6} fill="#FF8FB0" />
    </g>
  ),
  frown: <path d="M-24 120 Q0 100 24 120" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />,
  wavy: <path d="M-28 112 q7 -9 14 0 t14 0 t14 0 t14 0" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />,
  flat: <path d="M-18 112 L18 112" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />,
  laugh: (
    <g>
      <path d="M-40 98 Q0 94 40 98 Q36 160 0 160 Q-36 160 -40 98 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-33 101 Q0 98 33 101 L31 112 Q0 109 -31 112 Z" fill="#fff" />
      <path d="M-20 150 Q0 128 20 150 Q0 160 -20 150 Z" fill="#FF8FB0" />
    </g>
  ),
  teeth: (
    <g>
      <rect x={-30} y={100} width={60} height={26} rx={12} fill="#fff" stroke={INK} strokeWidth={5} />
      <path d="M-30 113 L30 113 M-12 100 L-12 126 M8 100 L8 126" stroke={INK} strokeWidth={3} opacity={0.6} />
    </g>
  ),
  drink: (
    <g>
      <ellipse cy={114} rx={11} ry={9} fill="#B8324F" stroke={INK} strokeWidth={4.5} />
      <ellipse cx={-36} cy={96} rx={18} ry={12} fill="#FF6F99" opacity={0.3} />
      <ellipse cx={36} cy={96} rx={18} ry={12} fill="#FF6F99" opacity={0.3} />
    </g>
  ),
};

/** retak kering di pipi: garis rapi yang "tergambar" (dash), bukan deformasi bentuk */
const CRACK_L = ["M-122 62 L-100 74 L-104 92 L-86 104", "M-100 74 L-76 70 L-64 84", "M-104 92 L-124 104", "M-86 104 L-72 120 L-80 132", "M-64 84 L-52 78"];
const Cracks: React.FC<{ p: number; skin: string }> = ({ p, skin }) => (
  <g>
    {[-1, 1].map((sg) => (
      <g key={sg} transform={`scale(${-sg} 1)`}>
        <ellipse cx={-90} cy={88} rx={44} ry={38} fill="#EFE2D8" opacity={0.75 * Math.min(1, p * 1.5)} />
        {CRACK_L.map((d, i) => {
          const q = Math.max(0, Math.min(1, p * 1.6 - i * 0.12));
          return (
            <g key={i}>
              <path d={d} fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" opacity={0.55} strokeDasharray={160} strokeDashoffset={160 * (1 - q)} transform="translate(1.5 2)" />
              <path d={d} fill="none" stroke="#7A3E2E" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={160} strokeDashoffset={160 * (1 - q)} />
            </g>
          );
        })}
        {[[-104, 104], [-70, 44], [-120, 70], [-60, 100]].map(([x, y], i) => (
          <path key={i} transform={`translate(${x} ${y}) rotate(${i * 40}) scale(${Math.max(0, p - 0.3 - i * 0.1) * 1.4})`} d="M-6 -4 L5 -6 L7 4 L-4 6 Z" fill="#fff" stroke="#C9A08A" strokeWidth={2} strokeLinejoin="round" />
        ))}
      </g>
    ))}
  </g>
);
const DROP_S = "M0 -14 C6 -5 11 1 11 7 C11 13 6 17 0 17 C-6 17 -11 13 -11 7 C-11 1 -6 -5 0 -14 Z";
const Drops: React.FC<{ p: number }> = ({ p }) => (
  <g>
    {[[-118, 118, 0.8], [-82, 148, 0.6], [116, 112, 0.85], [84, 150, 0.6], [-44, -88, 0.7], [52, -80, 0.6], [4, 160, 0.55]].map(([x, y, s], i) => {
      const q = Math.max(0, Math.min(1, p * 2 - i * 0.12));
      return (
        <g key={i} transform={`translate(${x} ${y}) scale(${s * q * 1.3})`}>
          <path d={DROP_S} fill="#CFEFFF" stroke={INK} strokeWidth={2.5} opacity={0.95} />
          <ellipse cx={-3} cy={4} rx={3} ry={5} fill="#fff" />
        </g>
      );
    })}
  </g>
);
const Cream: React.FC<{ p: number }> = ({ p }) => (
  <g>
    {[[-84, 76], [86, 74], [0, -70]].map(([x, y], i) => {
      const q = Math.max(0, Math.min(1, p * 2.2 - i * 0.5));
      const spread = Math.max(0, Math.min(1, p * 2.2 - i * 0.5 - 0.6));
      return (
        <g key={i} transform={`translate(${x} ${y})`}>
          <ellipse rx={36 * spread} ry={24 * spread} fill="#fff" opacity={0.35 * spread} />
          <g transform={`scale(${q * (1 - spread * 0.6)})`}>
            <ellipse rx={14} ry={10} fill="#fff" stroke="#E6D6DA" strokeWidth={2} />
            <path d="M-6 -4 Q0 -12 6 -4" fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" />
          </g>
        </g>
      );
    })}
  </g>
);
const Dewy: React.FC<{ p: number }> = ({ p }) => (
  <g opacity={p}>
    {[-1, 1].map((sg) => (
      <g key={sg}>
        <ellipse cx={sg * 82} cy={62} rx={20} ry={10} fill="#fff" opacity={0.7} transform={`rotate(${sg * -20} ${sg * 82} 62)`} />
        <path transform={`translate(${sg * 104} 36) scale(${0.5 + p * 0.4})`} d="M0 -20 L5 -5 L20 0 L5 5 L0 20 L-5 5 L-20 0 L-5 -5 Z" fill="#fff" />
      </g>
    ))}
    <ellipse cx={6} cy={-96} rx={30} ry={9} fill="#fff" opacity={0.5} />
  </g>
);

export const Chibi2: React.FC<{ l: Look2; skinR?: string; sad?: number; ex?: Ex; layer?: "all" | "back" | "front" }> = ({ l, skinR, sad = 0, ex, layer = "all" }) => {
  const showBack = layer !== "front";
  const showBody = layer === "all";
  const showFront = layer !== "back";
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
      {l.ring ? (
        <g>
          <circle cy={-10} r={250} fill="none" stroke="#fff" strokeWidth={34} opacity={0.95} />
          <circle cy={-10} r={250} fill="none" stroke={INK} strokeWidth={5} />
          <circle cy={-10} r={268} fill="none" stroke="#FFF3C4" strokeWidth={18} opacity={0.6} />
        </g>
      ) : null}
      {/* rambut belakang / hijab belakang */}
      {!showBack ? null : hs === "hijab" ? (
        <path d="M-158 40 C-170 -128 -86 -190 0 -190 C86 -190 170 -128 158 40 C156 124 132 176 186 234 L206 300 L-206 300 L-186 234 C-132 176 -156 124 -158 40 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      ) : (
        <>
          <path d={BACK[hs]} fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          {hs === "pony" ? (
            <g>
              <path d="M90 -150 C190 -170 236 -60 214 60 C204 120 170 170 150 190 C176 120 186 40 150 -40 C136 -80 110 -110 90 -150 Z" fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
              <path d="M160 -100 C196 -60 204 10 190 80" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" opacity={0.2} />
              <ellipse cx={104} cy={-146} rx={22} ry={16} fill={l.band ?? K.pink} stroke={INK} strokeWidth={5} transform="rotate(-30 104 -146)" />
            </g>
          ) : null}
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
      {showBody ? <path d="M-36 128 L-36 196 L36 196 L36 128 Z" fill={sk} stroke={INK} strokeWidth={5} /> : null}
      {showBody ? <path d="M-36 150 Q0 172 36 150 L36 128 L-36 128 Z" fill={shade(skin, -0.3)} opacity={0.35} /> : null}
      {showBody && (() => {
        const of = l.outfit ?? (l.coat ? "coat" : "blouse");
        const top = of === "sport" ? skin : undefined;
        return (
          <g>
            <path d="M-36 190 Q-150 200 -198 266 L-212 330 L212 330 L198 266 Q150 200 36 190 Q0 214 -36 190 Z" fill={top ?? `url(#tp${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
            {of === "coat" ? (
              <>
                <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-46 330 L-20 220 Z M36 190 Q150 200 198 266 L212 330 L46 330 L20 220 Z" fill="#FFFFFF" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                <path d="M-20 220 L-60 250 L-36 190 M20 220 L60 250 L36 190" fill="#F2F2F8" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <rect x={-150} y={272} width={56} height={10} rx={5} fill={K.pink} />
              </>
            ) : null}
            {of === "blazer" ? (
              <>
                <path d="M-30 196 L0 250 L30 196 Q0 214 -30 196 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-30 330 L-8 254 L-44 214 Z M36 190 Q150 200 198 266 L212 330 L30 330 L8 254 L44 214 Z" fill="#2F3A66" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                <path d="M-44 214 L-70 236 L-36 190 M44 214 L70 236 L36 190" fill="#3D4A80" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <circle cx={-20} cy={300} r={6} fill={K.yellow} stroke={INK} strokeWidth={2} />
              </>
            ) : null}
            {of === "hoodie" ? (
              <>
                <path d="M-100 196 Q0 270 100 196 Q110 214 96 226 Q0 290 -96 226 Q-110 214 -100 196 Z" fill={shade(l.top, -0.12)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-18 238 L-22 300 M18 238 L22 300" stroke="#fff" strokeWidth={5} strokeLinecap="round" />
                <circle cx={-22} cy={304} r={6} fill="#fff" stroke={INK} strokeWidth={2} />
                <circle cx={22} cy={304} r={6} fill="#fff" stroke={INK} strokeWidth={2} />
              </>
            ) : null}
            {of === "sport" ? (
              <>
                <path d="M-74 206 Q-60 250 -96 330 L96 330 Q60 250 74 206 Q0 250 -74 206 Z" fill={`url(#tp${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                <path d="M-74 206 L-60 196 M74 206 L60 196" stroke={INK} strokeWidth={5} />
                <path d="M-60 270 L60 270" stroke="#fff" strokeWidth={6} opacity={0.7} />
              </>
            ) : null}
            {of === "apron" ? (
              <>
                <path d="M-44 192 L0 228 L-30 262 L-84 212 Z M44 192 L0 228 L30 262 L84 212 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-80 250 L80 250 L92 330 L-92 330 Z" fill="#FFE1EC" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-80 250 L-40 196 M80 250 L40 196" stroke="#FFE1EC" strokeWidth={10} />
                <path d="M-80 250 L-40 196 M80 250 L40 196" stroke={INK} strokeWidth={2} opacity={0.5} />
                <rect x={-60} y={278} width={120} height={52} rx={10} fill="#FFC4D8" stroke={INK} strokeWidth={4} />
                {[-36, -12, 12, 36].map((x, i) => (
                  <g key={x}>
                    <rect x={x - 5} y={250} width={10} height={36} rx={4} fill={[K.ink, K.purple, "#C98654", K.pink][i]} />
                    <path d={`M${x - 7} 252 Q${x} 230 ${x + 7} 252 Z`} fill={["#F2C6A2", "#FFB3CE", "#E8B590", "#fff"][i]} stroke={INK} strokeWidth={2} />
                  </g>
                ))}
              </>
            ) : null}
            {of === "cardigan" ? (
              <>
                <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-52 330 L-30 214 Z M36 190 Q150 200 198 266 L212 330 L52 330 L30 214 Z" fill={l.tote ? "#F7B6CE" : "#F7B6CE"} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                <path d="M-30 214 L-52 330 M30 214 L52 330" stroke="#fff" strokeWidth={4} opacity={0.6} />
                {[250, 290].map((y) => (
                  <circle key={y} cx={-44} cy={y} r={6} fill="#fff" stroke={INK} strokeWidth={3} />
                ))}
                <path d="M-36 190 Q0 214 36 190" fill="none" stroke={INK} strokeWidth={5} />
              </>
            ) : null}
            {l.tote ? (
              <path d="M110 200 Q140 196 168 230 L150 330 L128 330 L146 236 Q130 220 104 222 Z" fill={l.tote} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            ) : null}
            {of === "scrub" ? (
              <>
                <path d="M-40 192 L0 252 L40 192" fill={skin} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-90 280 L-40 280 L-40 320 L-90 320 Z" fill={shade(l.top, -0.12)} stroke={INK} strokeWidth={4} />
                <path d="M-80 276 L-80 292 M-68 274 L-68 292" stroke={INK} strokeWidth={4} strokeLinecap="round" />
              </>
            ) : null}
            {of === "barista" ? (
              <>
                <path d="M-44 192 L0 228 L-30 262 L-84 212 Z M44 192 L0 228 L30 262 L84 212 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-84 246 L84 246 L96 330 L-96 330 Z" fill="#8B5A3C" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-84 246 L-44 196 M84 246 L44 196" stroke="#8B5A3C" strokeWidth={10} />
                <path d="M0 300 C-14 284 -30 296 0 318 C30 296 14 284 0 300 Z" fill="#FFD9A8" />
              </>
            ) : null}
            {of === "batik" ? (
              <>
                <path d="M-44 192 L0 228 L-30 262 L-84 212 Z M44 192 L0 228 L30 262 L84 212 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                {[[-150, 280], [-100, 300], [-60, 270], [70, 280], [120, 300], [160, 270], [-20, 310], [30, 300]].map(([x, y], i) => (
                  <g key={i} transform={`translate(${x} ${y})`}>
                    <circle r={13} fill="none" stroke={shade(l.top, -0.45)} strokeWidth={4} />
                    <circle r={4} fill={shade(l.top, -0.45)} />
                  </g>
                ))}
              </>
            ) : null}
            {l.scarf ? (
              <g>
                <path d="M-46 196 Q0 226 46 196 Q40 218 0 232 Q-40 218 -46 196 Z" fill={l.scarf} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M10 226 L52 270 L36 280 Z M0 226 L-20 280 L-4 286 Z" fill={l.scarf} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
                <circle cx={4} cy={228} r={10} fill={shade(l.scarf, -0.15)} stroke={INK} strokeWidth={4} />
              </g>
            ) : null}
            {l.mask ? (
              <path d="M-60 176 Q0 200 60 176 L56 214 Q0 236 -56 214 Z" fill="#CFEFFF" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
            ) : null}
            {of === "blouse" ? (
              <path d="M-44 192 L0 228 L-30 262 L-84 212 Z M44 192 L0 228 L30 262 L84 212 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            ) : null}
            {hs === "hijab" ? (
              <>
                <path d="M-150 70 C-158 170 -172 236 -156 292 Q0 336 156 292 C172 236 158 170 150 70 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-110 210 Q-40 262 30 300 M60 214 Q100 250 120 292" fill="none" stroke={INK} strokeWidth={3} opacity={0.22} strokeLinecap="round" />
                <path d="M-120 240 Q-100 280 -60 300" fill="none" stroke="#fff" strokeWidth={6} opacity={0.25} strokeLinecap="round" />
              </>
            ) : null}
            {l.steth ? (
              <g fill="none" strokeLinecap="round">
                <path d="M-58 200 Q-80 270 -30 300 Q10 316 40 290" stroke="#5A6378" strokeWidth={9} />
                <path d="M58 200 Q70 240 56 270" stroke="#5A6378" strokeWidth={9} />
                <circle cx={46} cy={290} r={17} fill="#D9DEE8" stroke={INK} strokeWidth={5} />
                <circle cx={46} cy={290} r={7} fill="#fff" />
              </g>
            ) : null}
            {l.idcard ? (
              <g>
                <path d="M-40 200 L-8 286 M40 200 L8 286" stroke="#3D7BFF" strokeWidth={7} strokeLinecap="round" />
                <rect x={-38} y={282} width={76} height={56} rx={8} fill="#fff" stroke={INK} strokeWidth={4} />
                <rect x={-38} y={282} width={76} height={14} rx={6} fill="#3D7BFF" />
                <circle cx={-16} cy={316} r={9} fill="#F2C6A2" />
                <path d="M2 310 L26 310 M2 322 L20 322" stroke={K.ink2} strokeWidth={4} strokeLinecap="round" />
              </g>
            ) : null}
            {l.phones ? (
              <g>
                <path d="M-112 204 Q0 284 112 204" fill="none" stroke={INK} strokeWidth={18} strokeLinecap="round" />
                <path d="M-112 204 Q0 284 112 204" fill="none" stroke="#4B4F6B" strokeWidth={10} strokeLinecap="round" />
                {[-1, 1].map((sg) => (
                  <ellipse key={sg} cx={sg * 116} cy={206} rx={26} ry={34} fill={K.pink} stroke={INK} strokeWidth={5} transform={`rotate(${sg * -20} ${sg * 116} 206)`} />
                ))}
              </g>
            ) : null}
            {l.towel ? (
              <path d="M-170 236 Q-120 196 -60 204 L-56 236 Q-110 236 -134 330 L-196 330 Q-196 270 -170 236 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            ) : null}
            <path d="M-130 250 Q-120 290 -126 330 M130 250 Q120 290 126 330" fill="none" stroke={INK} strokeWidth={3} opacity={0.2} />
          </g>
        );
      })()}
      {showFront ? (<>
      {/* telinga */}
      {hs !== "hijab"
        ? [-1, 1].map((s) => (
            <g key={s}>
              <ellipse cx={s * 134} cy={24} rx={18} ry={26} fill={s > 0 && skinR ? skinR : sk} stroke={INK} strokeWidth={5} />
              <path d={`M${s * 132} 14 Q${s * 142} 24 ${s * 132} 36`} fill="none" stroke={shade(skin, -0.35)} strokeWidth={4} strokeLinecap="round" />
            </g>
          ))
        : null}
      {/* wajah */}
      <path d={FACE} fill={`url(#sk${id})`} />
      {skinR ? (
        <>
          <clipPath id={`rh${id}`}>
            <rect x={0} y={-300} width={300} height={700} />
          </clipPath>
          <path d={FACE} fill={skinR} clipPath={`url(#rh${id})`} />
          <path d={FACE} fill={`url(#sk${id})`} opacity={0.25} clipPath={`url(#rh${id})`} />
        </>
      ) : null}
      <g clipPath={`url(#fc${id})`}>
        {/* bayangan poni di dahi */}
        {hs !== "hijab" ? <path d={BANGS[hs]} fill={shade(skin, -0.3)} opacity={0.22} transform="translate(4 14)" /> : <path d="M-150 30 C-130 -84 -70 -116 0 -116 C70 -116 130 -84 150 30 L150 -200 L-150 -200 Z" fill={shade(skin, -0.3)} opacity={0.28} transform="translate(0 16)" />}
      </g>
      <path d={FACE} fill="none" stroke={INK} strokeWidth={6} />
      {/* blush */}
      <ellipse cx={-86} cy={80} rx={36} ry={22} fill={`url(#bl${id})`} />
      <ellipse cx={86} cy={80} rx={36} ry={22} fill={`url(#bl${id})`} />
      {[-1, 1].map((s) => (
        <path key={s} d={`M${s * 96} 74 l-6 10 M${s * 84} 74 l-6 10`} stroke="#FF6F99" strokeWidth={3} strokeLinecap="round" opacity={0.6} />
      ))}
      {l.freckles ? [[-78, 58], [-66, 66], [-90, 68], [74, 60], [88, 68], [66, 70]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={3.5} fill="#B5683F" opacity={0.7} />) : null}
      {ex?.dull ? <path d={FACE} fill="#9A8F86" opacity={ex.dull * 0.3} /> : null}
      {ex?.crack ? <Cracks p={ex.crack} skin={skin} /> : null}
      {ex?.dewy ? <Dewy p={ex.dewy} /> : null}
      {ex?.cream ? <Cream p={ex.cream} /> : null}
      {ex?.blush ? [-1, 1].map((sg) => <ellipse key={sg} cx={sg * 84} cy={82} rx={40} ry={24} fill="#FF6F99" opacity={ex.blush! * 0.45} />) : null}
      <Eye x={-56} side={-1} id={id} iris={iris} wink={l.wink} ex={ex} />
      <Eye x={56} side={1} id={id} iris={iris} ex={ex} />
      {ex?.drops ? <Drops p={ex.drops} /> : null}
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
      {ex?.mouth ? MOUTH[ex.mouth] : l.mouth === "open" ? (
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
          <path d="M-22 102 Q0 106 22 102 Q18 128 0 128 Q-18 128 -22 102 Z" fill="#C93A5E" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
          <path d="M-12 121 Q0 112 12 121 Q0 128 -12 121 Z" fill="#FF8FB0" />
          
        </g>
      )}
      {/* poni / hijab depan */}
      {hs === "hijab" ? (
        <g>
          <path fillRule="evenodd" d="M-172 150 C-184 -128 -92 -206 0 -206 C92 -206 184 -128 172 150 C150 182 118 200 0 204 C-118 200 -150 182 -172 150 Z M-128 20 C-128 -80 -68 -116 0 -116 C68 -116 128 -80 128 20 C128 112 72 168 0 168 C-72 168 -128 112 -128 20 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-96 -168 Q0 -200 96 -168" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.35} />
          <path d="M-150 -60 Q-160 40 -148 140 M150 -60 Q160 40 148 140" fill="none" stroke={INK} strokeWidth={3} opacity={0.2} strokeLinecap="round" />
          <g transform="translate(118 160)">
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
      {l.band && hs !== "hijab" ? (
        <path d={hs === "pony" ? "M-140 -54 Q0 -120 140 -54" : "M-142 -70 Q0 -150 142 -70"} fill="none" stroke={l.band} strokeWidth={18} strokeLinecap="round" />
      ) : null}
      {l.clip && hs !== "hijab" ? (
        <g transform="translate(-104 -78) rotate(-30)">
          <rect x={-30} y={-9} width={60} height={18} rx={9} fill={l.clip} stroke={INK} strokeWidth={4} />
          <circle cx={-14} cy={0} r={4} fill="#fff" />
          <circle cx={2} cy={0} r={4} fill="#fff" />
          <circle cx={18} cy={0} r={4} fill="#fff" />
        </g>
      ) : null}
      {l.hat ? (
        <g transform="translate(-74 -134) rotate(-20) scale(0.8)">
          <path d="M-62 0 L-54 -46 Q0 -60 54 -46 L62 0 Q0 14 -62 0 Z" fill={l.hat} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-60 -8 Q0 6 60 -8" fill="none" stroke={K.yellow} strokeWidth={6} />
        </g>
      ) : null}
      {l.cap ? (
        <g>
          <path d="M-142 -40 C-150 -190 150 -190 142 -40 Q0 -76 -142 -40 Z" fill={l.cap} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-142 -40 Q-60 -64 40 -56 Q150 -40 200 -10 Q120 -34 -142 -40 Z" fill={shade(l.cap, -0.2)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <circle cy={-118} r={22} fill="#FFD9A8" stroke={INK} strokeWidth={4} />
        </g>
      ) : null}
      {l.mic ? (
        <g fill="none" strokeLinecap="round">
          <path d="M-150 -40 Q-170 60 -116 96" stroke={INK} strokeWidth={6} />
          <path d="M-116 96 Q-80 120 -46 112" stroke="#4B4F6B" strokeWidth={6} />
          <circle cx={-42} cy={110} r={10} fill={INK} />
          <ellipse cx={-146} cy={20} rx={16} ry={24} fill="#4B4F6B" stroke={INK} strokeWidth={4} />
        </g>
      ) : null}
      {l.prop ? (
        <g transform="translate(176 210)">
          {l.prop === "cup" ? (
            <g transform="translate(0 -60)">
              <path d="M-30 -44 L30 -44 L24 30 Q0 38 -24 30 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
              <path d="M-27 -20 L27 -20 L25 4 L-25 4 Z" fill="#8B5A3C" />
              <rect x={-36} y={-58} width={72} height={16} rx={6} fill="#8B5A3C" stroke={INK} strokeWidth={4} />
              <path d="M-8 -70 Q-16 -86 -6 -100 M8 -70 Q0 -86 10 -100" fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.8} />
            </g>
          ) : (
            <g transform="translate(-6 -50) rotate(-10)">
              <rect x={-46} y={-60} width={92} height={120} rx={8} fill="#3D7BFF" stroke={INK} strokeWidth={5} />
              <rect x={-40} y={-54} width={10} height={108} fill="#fff" opacity={0.4} />
              <rect x={-14} y={-30} width={46} height={10} rx={4} fill="#fff" />
              <rect x={-14} y={-12} width={34} height={8} rx={4} fill="#fff" opacity={0.8} />
            </g>
          )}
          <rect x={-30} y={-14} width={60} height={46} rx={20} fill={sk} stroke={INK} strokeWidth={5} />
          <path d="M-14 -12 L-14 30 M2 -12 L2 30 M16 -12 L16 28" stroke={INK} strokeWidth={3} opacity={0.45} />
        </g>
      ) : null}
      {l.sweat
        ? [[-118, -20], [124, 0], [-100, 40]].map(([x, y], i) => (
            <path key={i} transform={`translate(${x} ${y}) scale(${0.9 - i * 0.15})`} d="M0 -18 C8 -6 14 2 14 9 C14 17 7 22 0 22 C-7 22 -14 17 -14 9 C-14 2 -8 -6 0 -18 Z" fill="#BFE6FF" stroke={INK} strokeWidth={3} />
          ))
        : null}
      {l.brush ? (
        <g transform="translate(190 150) rotate(18)">
          <rect x={-9} y={-150} width={18} height={150} rx={8} fill={K.ink} />
          <rect x={-11} y={-164} width={22} height={22} rx={4} fill="#D9DEE8" stroke={INK} strokeWidth={3} />
          <path d="M-22 -164 Q-24 -220 0 -236 Q24 -220 22 -164 Z" fill="#FFB3CE" stroke={INK} strokeWidth={4} />
          <path d="M-8 -180 Q-10 -214 0 -224" stroke="#fff" strokeWidth={4} opacity={0.6} fill="none" />
          <rect x={-30} y={-14} width={60} height={46} rx={20} fill={sk} stroke={INK} strokeWidth={5} />
          <path d="M-14 -12 L-14 30 M2 -12 L2 30 M16 -12 L16 28" stroke={INK} strokeWidth={3} opacity={0.45} />
          <path d="M-30 4 Q-44 -6 -36 -22 Q-24 -26 -16 -10" fill={sk} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        </g>
      ) : null}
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
      </>) : null}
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

export const SARI: Look2 = { id: "sr", hairStyle: "pony", hair: "#2E1E24", top: "#FF6F61", outfit: "sport", band: "#FF6F61", towel: true, sweat: true, iris: "#5A3A2E", mouth: "grin", earring: "none" };
export const LOOKS2: [string, string, string, Look2, string][] = [
  ["6. dr. RINA", "Dokter kulit berhijab", "paling dipercaya buat edukasi", { id: "ri", hairStyle: "hijab", hijab: "#4FC3B0", top: "#CDEFE8", outfit: "coat", steth: true, iris: "#6A4A3A" }, "#DDF6EF"],
  ["7. MBAK LALA", "Makeup artist (MUA)", "pas buat tutorial & teknik", { id: "la", hairStyle: "wavy", hair: "#6B2B3A", top: "#2B1D3A", outfit: "apron", band: K.pink, brush: true, iris: "#7A3A4E", mouth: "grin" }, "#FFE3EE"],
  ["8. MIA", "Karyawan kantoran", "relate: makeup awet 9 jam", { id: "mi", hairStyle: "long", hair: "#1F1A22", top: "#fff", outfit: "blazer", idcard: true, iris: "#4E3A5E" }, "#E6ECFF"],
  ["9. NADIA", "Mahasiswi", "budget pelajar, gaya santai", { id: "nd", hairStyle: "bob", hair: "#6A4030", top: "#FFC93C", outfit: "hoodie", phones: true, iris: "#7A4E2A", mouth: "open", earring: "none" }, "#FFF3D1"],
  ["10. SARI", "Atlet / anak gym", "pas buat topik keringat & minyak", SARI, "#FFE8E2"],
];

export const HERO: Look2 = { id: "hero", hairStyle: "mid", hair: "#5A3326", iris: "#8A4E2A", top: "#FFF4E6", outfit: "cardigan", clip: "#FFC93C", tote: "#E9D7B8", earring: "pearl" };
export const HERO_H: Look2 = { ...HERO, id: "heroh", hairStyle: "hijab", hijab: "#93AE95" };
export const HeroPick: React.FC<{ hijab?: boolean }> = ({ hijab }) => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([document.fonts.load("900 60px Montserrat"), document.fonts.load("italic 700 60px 'Playfair Display'")]).then(() => continueRender(h));
  }, [h]);
  return (
    <AbsoluteFill style={{ background: "linear-gradient(165deg,#FFE4EE,#FFF7FA)" }}>
      <svg width={1080} height={1350} viewBox="0 0 1080 1350">
        <defs>
          <filter id="hshadow" x="-30%" y="-30%" width="160%" height="170%">
            <feDropShadow dx="0" dy="18" stdDeviation="18" floodColor="#6B3A5A" floodOpacity="0.22" />
          </filter>
        </defs>
        <circle cx={540} cy={620} r={420} fill="#fff" opacity={0.6} />
        <g transform="translate(540 620) scale(1.5)" filter="url(#hshadow)">
          <Chibi2 l={hijab ? HERO_H : HERO} />
        </g>
        <rect x={0} y={1120} width={1080} height={230} fill="#fff" />
        <text x={540} y={1210} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={64} fill={INK}>
          KARAKTER BARU
        </text>
        <text x={540} y={1280} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={46} fill={K.pink}>
          {hijab ? "versi hijab · pashmina sage + cardigan" : "cewek kerja / kuliah · cardigan + tote bag"}
        </text>
      </svg>
    </AbsoluteFill>
  );
};

export const HeroPickH: React.FC = () => <HeroPick hijab />;

export const LOOKS3: [string, string, string, Look2, string][] = [
  ["11. CITRA", "Pramugari", "GRWM kerja + makeup awet 12 jam", { id: "ci", hairStyle: "bun", hair: "#2A1E22", top: "#C8323C", outfit: "blazer", scarf: "#FFC93C", hat: "#C8323C", iris: "#5A3A2E", earring: "pearl" }, "#FFE5E5"],
  ["12. KAK BELLA", "Host live jualan", "makeup kuat di bawah ring light", { id: "be", hairStyle: "wavy", hair: "#5A3326", top: "#FF8FB5", ring: true, mic: true, iris: "#7A3A4E", mouth: "grin" }, "#FFEFF6"],
  ["13. SUSTER WULAN", "Perawat / nakes", "shift panjang, pakai masker", { id: "wu", hairStyle: "bun", hair: "#3B2A2E", top: "#5BC0EB", outfit: "scrub", mask: true, idcard: true, iris: "#5A3A2E", earring: "none" }, "#E3F4FF"],
  ["14. BU GURU NISA", "Guru berhijab", "natural, ramah, budget", { id: "ni", hairStyle: "hijab", hijab: "#D9A6C8", top: "#F3C96B", outfit: "batik", prop: "book", iris: "#6A4A3A" }, "#FFF3E0"],
  ["15. DEA", "Barista", "kerja dekat mesin panas & uap", { id: "de", hairStyle: "pony", hair: "#3A2620", top: "#fff", outfit: "barista", cap: "#2B1D3A", band: "#8B5A3C", prop: "cup", iris: "#6A4030", mouth: "grin", earring: "none" }, "#F4EBE3"],
];

export const CharPick3: React.FC = () => <Picker list={LOOKS2} />;
export const CharPick4: React.FC = () => <Picker list={LOOKS3} />;
export const CharPick2: React.FC = () => <Picker list={LOOKS} />;
const Picker: React.FC<{ list: typeof LOOKS }> = ({ list }) => {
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
        {list.map(([name, style, note, look, bg], i) => {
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
                <g transform="translate(0 -118) scale(0.6)" filter="url(#cshadow)">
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
