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
  outfit?: "blouse" | "coat" | "blazer" | "hoodie" | "sport" | "apron" | "scrub" | "barista" | "batik" | "cardigan" | "pajama" | "tee";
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
  pattern?: string; // motif kecil di baju (piyama/kaos)
  sunhat?: string; // topi jerami lebar, warna pita
  eyemask?: string; // penutup mata tidur di dahi
};

/** ekspresi opsional (video bibir dst.): semua bentuk tetap, gerak hanya lewat transform/opacity */
export type Ex = {
  eyes?: "open" | "happy" | "shock" | "closed" | "side" | "half" | "teary" | "spiral";
  look?: [number, number];
  brow?: "normal" | "up" | "angry" | "worry";
  mouth?: "smile" | "open" | "grin" | "lick" | "pout" | "frown" | "o" | "flat" | "wavy" | "laugh" | "smirk";
  lips?: number; // bibir kering/pecah 0-1
  gloss?: number; // bibir mengilap (lip balm) 0-1
  blush?: number; // rona malu 0-1
  tongue?: number; // posisi lidah saat menjilat (-1..1)
  t?: number; // waktu (untuk angin, kedip)
  wind?: number; // kekuatan angin 0-1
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

const BROW: Record<string, string> = {
  normal: "M-28 -84 Q2 -98 30 -86",
  up: "M-28 -96 Q2 -114 30 -100",
  angry: "M-28 -96 Q4 -88 30 -72",
  worry: "M-28 -76 Q0 -92 30 -100",
};
const Eye: React.FC<{ x: number; side: number; id: string; iris: string; wink?: boolean; ex?: Ex; skin?: string }> = ({ x, side, id, iris, wink, ex, skin = "#F8D8C2" }) => {
  const mode = ex?.eyes ?? "open";
  const brow = BROW[ex?.brow ?? "normal"];
  const bc = "#4A3036";
  const blink = ex?.t !== undefined && mode !== "closed" && mode !== "happy" ? (Math.abs(Math.sin(ex.t * 0.85 + x * 0.001)) > 0.992 ? 0.12 : 1) : 1;
  if (ex && (mode === "happy" || mode === "closed" || mode === "spiral" || blink < 0.5))
    return (
      <g transform={`translate(${x} 30)`}>
        {mode === "spiral" ? (
          <g fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" transform={`rotate(${(ex.t ?? 0) * 240 * side})`}>
            <path d="M0 0 m-4 0 a4 4 0 1 1 8 0 a10 10 0 1 1 -18 0 a16 16 0 1 1 30 0 a22 22 0 1 1 -42 2" />
          </g>
        ) : mode === "happy" ? (
          <path d="M-30 10 Q0 -26 30 10" fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
        ) : (
          <path d="M-32 0 Q0 20 32 0" fill="none" stroke={INK} strokeWidth={8} strokeLinecap="round" />
        )}
        {mode !== "spiral" ? <path d="M24 0 L38 -10 M28 6 L42 2" stroke={INK} strokeWidth={5} strokeLinecap="round" transform={`scale(${side} 1)`} /> : null}
        <path d={brow} fill="none" stroke={bc} strokeWidth={7} strokeLinecap="round" transform={`translate(0 -2) scale(${side} 1)`} />
      </g>
    );
  if (ex && mode !== "open") {
    const [lx, ly] = ex.look ?? (mode === "side" ? [side < 0 ? -12 : -12, 4] : [0, 0]);
    const shock = mode === "shock";
    const half = mode === "half";
    const cid = `ec${id}${side}x`;
    return (
      <g transform={`translate(${x} 28)`}>
        <defs>
          <clipPath id={cid}>
            <ellipse rx={33} ry={41} />
          </clipPath>
        </defs>
        <ellipse rx={33} ry={41} fill="#fff" />
        <g clipPath={`url(#${cid})`}>
          {shock ? (
            <g transform={`translate(${lx} ${ly})`}>
              <circle r={13} fill={`url(#ig${id})`} />
              <circle r={6} fill="#170C1C" />
              <circle cx={-4} cy={-5} r={3.5} fill="#fff" />
            </g>
          ) : (
            <g transform={`translate(${lx} ${ly})`}>
              <ellipse cy={5} rx={27} ry={34} fill={`url(#ig${id})`} />
              <ellipse cy={7} rx={12} ry={16} fill="#170C1C" />
              <circle cx={-11} cy={-12} r={10.5} fill="#fff" />
              <circle cx={11} cy={15} r={4.5} fill="#fff" />
            </g>
          )}
          {half ? <rect x={-40} y={-50} width={80} height={44} fill={shade(skin, -0.06)} /> : null}
          {mode === "teary" ? <path d="M-30 22 Q0 34 30 22 L30 44 L-30 44 Z" fill="#BFE6FF" opacity={0.85} /> : null}
        </g>
        {half ? (
          <path transform={`scale(${side} 1)`} d="M-37 -6 Q0 -16 36 -6 L46 -12 L42 2 Q0 -6 -35 2 Z" fill={INK} />
        ) : (
          <path transform={`scale(${side} 1)`} d={shock ? "M-37 -26 Q0 -62 36 -28 L47 -37 L42 -20 Q0 -50 -35 -18 Z" : "M-37 -20 Q0 -56 36 -22 L47 -31 L42 -14 Q0 -44 -35 -12 Z"} fill={INK} />
        )}
        {mode === "teary" ? <circle cx={-12} cy={-8} r={7} fill="#fff" /> : null}
        <path transform={`translate(0 ${shock ? -8 : 0}) scale(${side} 1)`} d={brow} fill="none" stroke={bc} strokeWidth={6} strokeLinecap="round" />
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
  const [lx, ly] = ex?.look ?? [0, 0];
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
        <g transform={`translate(${lx} ${ly})`}>
          <ellipse cy={5} rx={27} ry={34} fill={`url(#ig${id})`} />
          <ellipse cy={7} rx={12} ry={16} fill="#170C1C" />
          <path d="M-20 22 Q0 40 20 22 Q0 32 -20 22 Z" fill={shade(iris, 0.6)} opacity={0.7} />
        </g>
      </g>
      <g transform={`translate(${lx * 0.6} ${ly * 0.6})`}>
        <circle cx={-11} cy={-12} r={10.5} fill="#fff" />
        <circle cx={11} cy={15} r={4.5} fill="#fff" />
        <circle cx={14} cy={-14} r={2.8} fill="#fff" opacity={0.9} />
      </g>
      <path transform={`scale(${side} 1)`} d="M-37 -20 Q0 -56 36 -22 L47 -31 L42 -14 Q0 -44 -35 -12 Z" fill={INK} />
      <path d="M-18 40 Q0 46 18 40" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.25} strokeLinecap="round" />
      <path transform={`scale(${side} 1)`} d={brow} fill="none" stroke="#4A3036" strokeWidth={6} strokeLinecap="round" />
    </g>
  );
};

const MouthX: React.FC<{ m: string; tongue: number }> = ({ m, tongue }) => {
  const lip = "#C93A5E";
  if (m === "lick")
    return (
      <g>
        <path d="M-26 104 Q0 98 26 104 Q22 132 0 134 Q-22 132 -26 104 Z" fill="#8E2440" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
        <g transform={`translate(${tongue * 16} ${-2 - Math.abs(tongue) * 4}) rotate(${tongue * 24} 0 112)`}>
          <path d="M-14 112 Q-16 90 0 88 Q16 90 14 112 Z" fill="#FF7E9C" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          <path d="M0 92 L0 106" stroke="#D9486C" strokeWidth={3} strokeLinecap="round" />
          <ellipse cx={-5} cy={95} rx={3} ry={5} fill="#fff" opacity={0.6} />
        </g>
      </g>
    );
  if (m === "pout")
    return (
      <g>
        <path d="M-14 112 Q-16 100 -4 102 Q0 98 4 102 Q16 100 14 112 Q12 124 0 124 Q-12 124 -14 112 Z" fill={lip} stroke={INK} strokeWidth={4.5} strokeLinejoin="round" />
        <path d="M-10 112 Q0 116 10 112" fill="none" stroke={INK} strokeWidth={3} strokeLinecap="round" />
        <ellipse cx={-4} cy={118} rx={4} ry={2.5} fill="#fff" opacity={0.6} />
      </g>
    );
  if (m === "frown") return <path d="M-22 122 Q0 102 22 122" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  if (m === "flat") return <path d="M-18 114 Q0 116 18 112" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  if (m === "wavy") return <path d="M-26 114 Q-19 104 -13 114 T0 114 T13 114 T26 114" fill="none" stroke={INK} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />;
  if (m === "smirk") return <path d="M-20 112 Q4 122 24 102" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  if (m === "o")
    return (
      <g>
        <ellipse cy={118} rx={15} ry={19} fill="#8E2440" stroke={INK} strokeWidth={4.5} />
        <ellipse cy={128} rx={8} ry={6} fill="#FF8FB0" />
      </g>
    );
  // laugh
  return (
    <g>
      <path d="M-34 100 Q0 94 34 100 Q30 150 0 152 Q-30 150 -34 100 Z" fill="#8E2440" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-28 102 Q0 98 28 102 L26 111 Q0 108 -26 111 Z" fill="#fff" />
      <path d="M-18 142 Q0 124 18 142 Q0 152 -18 142 Z" fill="#FF7E9C" />
    </g>
  );
};

export const Chibi2: React.FC<{ l: Look2; skinR?: string; sad?: number; ex?: Ex }> = ({ l, skinR, sad = 0, ex }) => {
  const wt = ex?.t ?? 0;
  const wk = ex?.wind ?? 0;
  const gust = wk * (Math.sin(wt * 2.3) * 0.6 + Math.sin(wt * 5.1 + 1) * 0.25 + 0.5);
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
      {hs === "hijab" ? (
        <path d="M-158 40 C-170 -128 -86 -190 0 -190 C86 -190 170 -128 158 40 C156 124 132 176 186 234 L206 300 L-206 300 L-186 234 C-132 176 -156 124 -158 40 Z" fill={`url(#tp${id}h)`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      ) : (
        <>
          <g transform={`rotate(${gust * 3.5} 0 -150) skewX(${gust * -3})`}>
            <path d={BACK[hs]} fill={`url(#hr${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          </g>
          {wk > 0 && (hs === "long" || hs === "mid" || hs === "wavy")
            ? [[-1, 0], [1, 1.3], [1, 2.6]].map(([sd, ph], i) => (
                <g key={i} transform={`translate(${sd * 150} ${-20 + i * 30}) rotate(${(sd < 0 ? 20 : 0) + gust * (18 + i * 6) * Math.sin(wt * 3 + ph) + gust * 14})`}>
                  <path d={`M0 0 C${sd * 30} 40 ${sd * 10} 90 ${sd * 46} 140 C${sd * 20} 110 ${sd * -6} 60 0 0 Z`} fill={`url(#hr${id})`} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
                </g>
              ))
            : null}
          {hs === "pony" ? (
            <g transform={`rotate(${gust * (8 + Math.sin(wt * 4.2) * 4)} 96 -150)`}>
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
      <path d="M-36 128 L-36 196 L36 196 L36 128 Z" fill={sk} stroke={INK} strokeWidth={5} />
      <path d="M-36 150 Q0 172 36 150 L36 128 L-36 128 Z" fill={shade(skin, -0.3)} opacity={0.35} />
      {(() => {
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
            {of === "pajama" ? (
              <>
                {(l.pattern ? [[-150, 290], [-96, 250], [120, 260], [160, 306], [-40, 310], [70, 312]] : []).map(([x, y], i) => (
                  <path key={i} transform={`translate(${x} ${y}) scale(0.7)`} d="M0 -14 L4 -4 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4 Z" fill={l.pattern} opacity={0.9} />
                ))}
                <path d="M-44 192 L0 232 L-26 268 L-90 214 Z M44 192 L0 232 L26 268 L90 214 Z" fill={shade(l.top, 0.55)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-88 216 L-26 266 M88 216 L26 266" stroke={l.pattern ?? "#fff"} strokeWidth={5} strokeLinecap="round" />
                {[262, 300].map((y) => (
                  <circle key={y} cx={0} cy={y} r={7} fill="#fff" stroke={INK} strokeWidth={3} />
                ))}
                <rect x={60} y={276} width={56} height={44} rx={8} fill={shade(l.top, 0.3)} stroke={INK} strokeWidth={4} />
              </>
            ) : null}
            {of === "tee" ? (
              <>
                <path d="M-40 192 Q0 224 40 192" fill="none" stroke={shade(l.top, -0.25)} strokeWidth={9} strokeLinecap="round" />
                <path d="M0 296 C-22 272 -44 290 0 322 C44 290 22 272 0 296 Z" fill={l.pattern ?? "#fff"} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
                <path d="M-150 250 Q-140 280 -146 320 M150 250 Q140 280 146 320" stroke={shade(l.top, -0.2)} strokeWidth={5} fill="none" opacity={0.6} />
              </>
            ) : null}
            {of === "cardigan" ? (
              <>
                <g transform={`rotate(${gust * -5} -40 196)`}>
                  <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-52 330 L-30 214 Z" fill={l.pattern ?? "#F7B6CE"} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                </g>
                <g transform={`rotate(${gust * 6} 40 196)`}>
                  <path d="M36 190 Q150 200 198 266 L212 330 L52 330 L30 214 Z" fill={l.pattern ?? "#F7B6CE"} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                </g>
                <path d="M-36 190 Q-150 200 -198 266 L-212 330 L-52 330 L-30 214 Z M36 190 Q150 200 198 266 L212 330 L52 330 L30 214 Z" fill="none" stroke="none" />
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
      <Eye x={-56} side={-1} id={id} iris={iris} wink={l.wink} ex={ex} skin={skin} />
      <Eye x={56} side={1} id={id} iris={iris} ex={ex} skin={skin} />
      {ex?.blush ? (
        <g opacity={ex.blush}>
          <ellipse cx={-86} cy={84} rx={46} ry={26} fill="#FF6F99" opacity={0.45} />
          <ellipse cx={86} cy={84} rx={46} ry={26} fill="#FF6F99" opacity={0.45} />
          {[-1, 1].map((sd) => (
            <path key={sd} d={`M${sd * 110} 70 l-8 16 M${sd * 94} 70 l-8 16 M${sd * 78} 70 l-8 16`} stroke="#E0456E" strokeWidth={4} strokeLinecap="round" />
          ))}
        </g>
      ) : null}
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
      {ex?.mouth && !["smile", "open", "grin"].includes(ex.mouth) ? (
        <MouthX m={ex.mouth} tongue={ex.tongue ?? 0} />
      ) : (ex?.mouth ?? l.mouth) === "open" ? (
        <g>
          <path d="M-30 102 Q0 98 30 102 Q28 144 0 144 Q-28 144 -30 102 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-24 104 Q0 102 24 104 L22 112 Q0 110 -22 112 Z" fill="#fff" />
          <path d="M-16 136 Q0 122 16 136 Q0 144 -16 136 Z" fill="#FF8FB0" />
        </g>
      ) : (ex?.mouth ?? l.mouth) === "grin" ? (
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
      {ex?.lips && !["flat", "wavy", "frown", "smirk", "lick", "laugh"].includes(ex.mouth ?? "") ? (
        <g opacity={Math.min(1, ex.lips)} fill="none" stroke="#7A1E35" strokeWidth={2.4} strokeLinecap="round">
          <path d="M-14 106 L-12 114 M-4 104 L-5 112 M8 105 L9 112 M-10 118 L-8 126 M2 119 L1 127 M12 117 L13 124" />
          <path d="M-18 104 l-6 -5 l5 -2 M16 125 l7 3 l-4 4" stroke="#F4D7CF" strokeWidth={3} />
        </g>
      ) : null}
      {ex?.gloss ? (
        <g opacity={ex.gloss}>
          <ellipse cx={-6} cy={120} rx={9} ry={3.5} fill="#fff" opacity={0.85} />
          <ellipse cx={10} cy={106} rx={5} ry={2.2} fill="#fff" opacity={0.7} />
        </g>
      ) : null}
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
      {l.eyemask ? (
        <g transform="translate(0 -96) rotate(-4)">
          <path d="M-120 -6 Q-60 -40 0 -16 Q60 -40 120 -6 Q110 34 60 34 Q20 34 0 16 Q-20 34 -60 34 Q-110 34 -120 -6 Z" fill={l.eyemask} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-90 6 Q-60 20 -30 6 M30 6 Q60 20 90 6" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
          <path d="M-84 -4 Q-60 -20 -30 -12" fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.5} />
        </g>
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
      {l.sunhat ? (
        <g transform={`translate(0 -118) rotate(${-6 + gust * 4})`}>
          <ellipse cx={0} cy={6} rx={262} ry={58} fill="#E9C77E" stroke={INK} strokeWidth={6} />
          <ellipse cx={0} cy={2} rx={236} ry={44} fill="none" stroke="#C9A158" strokeWidth={3} strokeDasharray="10 8" />
          <path d="M-126 0 C-130 -100 -60 -132 0 -132 C60 -132 130 -100 126 0 Q0 22 -126 0 Z" fill="#F2D896" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-124 -14 Q0 8 124 -14 L122 -44 Q0 -24 -122 -44 Z" fill={l.sunhat} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <g transform={`translate(110 -24) rotate(${gust * 20})`}>
            <path d="M0 0 C30 10 50 40 44 74 L30 70 C34 44 20 20 0 8 Z" fill={l.sunhat} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          </g>
          <path d="M-90 -100 Q-40 -122 10 -120" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.45} />
          <path d="M-70 -60 L-60 -110 M-30 -60 L-24 -124 M10 -60 L10 -128 M50 -60 L46 -120 M88 -62 L80 -104" stroke="#C9A158" strokeWidth={3} opacity={0.7} />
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
