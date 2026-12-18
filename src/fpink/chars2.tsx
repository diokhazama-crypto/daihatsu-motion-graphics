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
  outfit?: "blouse" | "coat" | "blazer" | "hoodie" | "sport" | "apron" | "scrub" | "barista" | "batik" | "cardigan" | "pajama";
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
  mouth?: Mouth;
  wink?: boolean;
  earring?: "pearl" | "star" | "none";
};

export type Mouth = "smile" | "open" | "grin" | "o" | "frown" | "pout" | "yawn" | "laugh" | "flat" | "wavy" | "cat";
export type EyeMode = "open" | "closed" | "happy" | "wide" | "half" | "sleep";
export type Brow = "n" | "up" | "angry" | "sad";
/** ekspresi: alis, mata, arah lirik (lx, ly), mulut, blush (0-2), keringat, marah, air mata, garis malu */
export type Expr = {
  brow?: Brow; eye?: EyeMode; lx?: number; ly?: number; mouth?: Mouth; blush?: number;
  sweat?: boolean; anger?: boolean; tear?: boolean; shy?: boolean; tilt?: number;
};
const BROW: Record<Brow, string> = {
  n: "M-28 -84 Q2 -98 30 -86",
  up: "M-28 -98 Q2 -116 30 -100",
  angry: "M-30 -74 Q0 -86 30 -98",
  sad: "M-30 -98 Q0 -94 30 -80",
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

const Eye: React.FC<{ x: number; side: number; id: string; iris: string; wink?: boolean; mode?: EyeMode; brow?: Brow; lx?: number; ly?: number; blink?: number }> = ({
  x, side, id, iris, wink, mode = "open", brow = "n", lx = 0, ly = 0, blink = 1,
}) => {
  const browEl = <path transform={`scale(${side} 1)`} d={BROW[brow]} fill="none" stroke="#4A3036" strokeWidth={6} strokeLinecap="round" />;
  if (mode === "closed" || mode === "sleep" || mode === "happy" || (mode !== "wide" && blink < 0.25)) {
    const d = mode === "happy" ? "M-30 16 Q0 -20 30 16" : mode === "sleep" ? "M-30 10 Q0 26 30 10" : "M-31 6 Q0 30 31 6";
    return (
      <g transform={`translate(${x} 28)`}>
        <path d={d} fill="none" stroke={INK} strokeWidth={8} strokeLinecap="round" />
        {mode !== "happy" ? <path d="M26 12 L38 22 M14 20 L20 32" transform={`scale(${side} 1)`} stroke={INK} strokeWidth={4.5} strokeLinecap="round" /> : null}
        {browEl}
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
  const wide = mode === "wide";
  const ir = wide ? 0.66 : 1;
  return (
    <g transform={`translate(${x} 28)`}>
    <g transform={`scale(${wide ? 1.08 : 1} ${(wide ? 1.1 : 1) * Math.max(0.1, blink)})`}>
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
        <g transform={`translate(${lx} ${ly}) scale(${ir})`}>
          <ellipse cy={5} rx={27} ry={34} fill={`url(#ig${id})`} />
          <ellipse cy={7} rx={12} ry={16} fill="#170C1C" />
          <path d="M-20 22 Q0 40 20 22 Q0 32 -20 22 Z" fill={shade(iris, 0.6)} opacity={0.7} />
        </g>
        {mode === "half" ? (
          <g>
            <rect x={-40} y={-50} width={80} height={44} fill="url(#lid)" />
            <path d="M-36 -6 Q0 2 36 -6" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />
          </g>
        ) : null}
      </g>
      <g transform={`translate(${lx * ir} ${ly * ir + (mode === "half" ? 14 : 0)}) scale(${ir})`}>
        <circle cx={-11} cy={-12} r={10.5} fill="#fff" />
        <circle cx={11} cy={15} r={4.5} fill="#fff" />
        <circle cx={14} cy={-14} r={2.8} fill="#fff" opacity={0.9} />
      </g>
      {mode === "half" ? null : <path transform={`scale(${side} 1)`} d="M-37 -20 Q0 -56 36 -22 L47 -31 L42 -14 Q0 -44 -35 -12 Z" fill={INK} />}
      {mode === "half" ? <path transform={`scale(${side} 1)`} d="M30 -4 L44 -10 L38 4 Z" fill={INK} /> : null}
      <path d="M-18 40 Q0 46 18 40" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.25} strokeLinecap="round" />
    </g>
      <g transform={`translate(0 ${wide ? -6 : 0})`}>{browEl}</g>
    </g>
  );
};

/** ex = ekspresi; under = intensitas lingkaran gelap bawah mata (0-1) warna underC; puff = kantung bengkak (0-1); blink 0-1 */
export const Chibi2: React.FC<{ l: Look2; skinR?: string; sad?: number; ex?: Expr; under?: number; underC?: string; puff?: number; blink?: number }> = ({
  l, skinR, sad = 0, ex = {}, under = 0, underC = "#7A4A5E", puff = 0, blink = 1,
}) => {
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
        <linearGradient id="lid" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(skin, -0.12)} />
          <stop offset="1" stopColor={skin} />
        </linearGradient>
        <radialGradient id={`uc${id}`} cx="50%" cy="40%" r="55%">
          <stop offset="0" stopColor={underC} stopOpacity="0.95" />
          <stop offset="0.6" stopColor={underC} stopOpacity="0.55" />
          <stop offset="1" stopColor={underC} stopOpacity="0" />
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
                <clipPath id={`pj${id}`}>
                  <path d="M-36 190 Q-150 200 -198 266 L-212 330 L212 330 L198 266 Q150 200 36 190 Q0 214 -36 190 Z" />
                </clipPath>
                <g clipPath={`url(#pj${id})`}>
                  {[[-170, 300], [-120, 250], [-70, 312], [90, 296], [140, 250], [180, 310], [-150, 226], [160, 224]].map(([x, y], i) =>
                    i % 2 ? (
                      <path key={i} transform={`translate(${x} ${y}) scale(0.8)`} d="M0 -12 L3.5 -3.5 L12 0 L3.5 3.5 L0 12 L-3.5 3.5 L-12 0 L-3.5 -3.5 Z" fill="#FFF3C4" />
                    ) : (
                      <path key={i} transform={`translate(${x} ${y})`} d="M4 -12 A12 12 0 1 0 12 6 A9 9 0 1 1 4 -12 Z" fill="#FFF3C4" />
                    ),
                  )}
                  <path d="M-212 322 L212 322" stroke="#fff" strokeWidth={8} opacity={0.7} />
                </g>
                <path d="M-44 192 L0 236 L-28 268 L-86 214 Z M44 192 L0 236 L28 268 L86 214 Z" fill={shade(l.top, 0.35)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                <path d="M-40 200 L-4 236 M40 200 L4 236" stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={0.9} />
                {[270, 306].map((y) => (
                  <circle key={y} cx={0} cy={y} r={7} fill="#fff" stroke={INK} strokeWidth={3} />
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
      <g opacity={Math.min(1, ex.blush ?? 1)}>
        <ellipse cx={-86} cy={84} rx={36} ry={22} fill={`url(#bl${id})`} transform={`scale(${1 + Math.max(0, (ex.blush ?? 1) - 1) * 0.4})`} style={{ transformOrigin: "-86px 84px" }} />
        <ellipse cx={86} cy={84} rx={36} ry={22} fill={`url(#bl${id})`} transform={`scale(${1 + Math.max(0, (ex.blush ?? 1) - 1) * 0.4})`} style={{ transformOrigin: "86px 84px" }} />
        {[-1, 1].map((s) => (
          <path key={s} d={ex.shy ? `M${s * 104} 72 l-8 14 M${s * 90} 72 l-8 14 M${s * 76} 72 l-8 14` : `M${s * 96} 78 l-6 10 M${s * 84} 78 l-6 10`} stroke="#FF6F99" strokeWidth={ex.shy ? 4 : 3} strokeLinecap="round" opacity={ex.shy ? 0.9 : 0.6} />
        ))}
      </g>
      {under > 0.01
        ? [-1, 1].map((s) => (
            <g key={s} opacity={Math.min(1, under)}>
              <ellipse cx={s * 56} cy={66} rx={48} ry={30} fill={`url(#uc${id})`} />
              <path d={`M${s * 56 - 34} 62 Q${s * 56} 92 ${s * 56 + 34} 62 Q${s * 56} 80 ${s * 56 - 34} 62 Z`} fill={underC} opacity={0.55} />
            </g>
          ))
        : null}
      {puff > 0.01
        ? [-1, 1].map((s) => (
            <g key={s} transform={`translate(${s * 56} 78) scale(${0.5 + puff * 0.5} ${puff})`}>
              <path d="M-38 -6 Q0 30 38 -6" fill="none" stroke={shade(skin, -0.35)} strokeWidth={4} strokeLinecap="round" opacity={0.8} />
              <ellipse cy={6} rx={30} ry={12} fill="#fff" opacity={0.25} />
            </g>
          ))
        : null}
      {l.freckles ? [[-78, 58], [-66, 66], [-90, 68], [74, 60], [88, 68], [66, 70]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={3.5} fill="#B5683F" opacity={0.7} />) : null}
      <Eye x={-56} side={-1} id={id} iris={iris} wink={l.wink} mode={ex.eye} brow={ex.brow} lx={ex.lx} ly={ex.ly} blink={blink} />
      <Eye x={56} side={1} id={id} iris={iris} mode={ex.eye} brow={ex.brow} lx={ex.lx} ly={ex.ly} blink={blink} />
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
      {(() => {
        const m = ex.mouth ?? l.mouth;
        if (m === "o") return <g><ellipse cy={116} rx={15} ry={19} fill="#B8324F" stroke={INK} strokeWidth={5} /><ellipse cy={126} rx={8} ry={5} fill="#FF8FB0" /></g>;
        if (m === "frown") return <path d="M-24 120 Q0 100 24 120" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
        if (m === "pout") return <g><path d="M-16 114 Q-8 104 0 112 Q8 104 16 114 Q0 124 -16 114 Z" fill="#D9536F" stroke={INK} strokeWidth={4.5} strokeLinejoin="round" /></g>;
        if (m === "flat") return <path d="M-20 112 L20 112" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
        if (m === "wavy") return <path d="M-26 114 Q-17 104 -9 114 Q0 124 9 114 Q17 104 26 114" fill="none" stroke={INK} strokeWidth={5.5} strokeLinecap="round" strokeLinejoin="round" />;
        if (m === "cat") return <path d="M-24 106 Q-12 122 0 108 Q12 122 24 106" fill="none" stroke={INK} strokeWidth={5.5} strokeLinecap="round" strokeLinejoin="round" />;
        if (m === "yawn")
          return (
            <g>
              <ellipse cy={124} rx={28} ry={36} fill="#8E2440" stroke={INK} strokeWidth={5} />
              <path d="M-20 104 Q0 96 20 104 L18 110 Q0 104 -18 110 Z" fill="#fff" />
              <ellipse cy={146} rx={17} ry={10} fill="#FF8FB0" />
            </g>
          );
        if (m === "laugh")
          return (
            <g>
              <path d="M-38 100 Q0 106 38 100 Q34 152 0 152 Q-34 152 -38 100 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
              <path d="M-31 103 Q0 108 31 103 L29 113 Q0 117 -29 113 Z" fill="#fff" />
              <path d="M-20 142 Q0 124 20 142 Q0 152 -20 142 Z" fill="#FF8FB0" />
            </g>
          );
        return null;
      })()}
      {["o", "frown", "pout", "flat", "wavy", "cat", "yawn", "laugh"].includes((ex.mouth ?? l.mouth) as string) ? null : (ex.mouth ?? l.mouth) === "open" ? (
        <g>
          <path d="M-30 102 Q0 98 30 102 Q28 144 0 144 Q-28 144 -30 102 Z" fill="#B8324F" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-24 104 Q0 102 24 104 L22 112 Q0 110 -22 112 Z" fill="#fff" />
          <path d="M-16 136 Q0 122 16 136 Q0 144 -16 136 Z" fill="#FF8FB0" />
        </g>
      ) : (ex.mouth ?? l.mouth) === "grin" ? (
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
      {ex.sweat ? (
        <g transform="translate(150 -70) rotate(12)">
          <path d="M0 -34 C14 -12 24 2 24 16 C24 32 12 42 0 42 C-12 42 -24 32 -24 16 C-24 2 -14 -12 0 -34 Z" fill="#BFE6FF" stroke={INK} strokeWidth={4} />
          <ellipse cx={-8} cy={14} rx={5} ry={9} fill="#fff" opacity={0.8} />
        </g>
      ) : null}
      {ex.anger ? (
        <g transform="translate(-120 -150) rotate(-10)">
          {[0, 90, 180, 270].map((a) => (
            <path key={a} transform={`rotate(${a})`} d="M6 -26 Q8 -8 26 -6" fill="none" stroke="#FF3B5C" strokeWidth={8} strokeLinecap="round" />
          ))}
        </g>
      ) : null}
      {ex.tear
        ? [-1, 1].map((s) => (
            <path key={s} transform={`translate(${s * 84} 60) scale(0.7)`} d="M0 -18 C8 -6 14 2 14 9 C14 17 7 22 0 22 C-7 22 -14 17 -14 9 C-14 2 -8 -6 0 -18 Z" fill="#BFE6FF" stroke={INK} strokeWidth={3} />
          ))
        : null}
    </g>
  );
};

// ------------------------------------------------------------------ lengan + tangan berpose (gerak lewat rotate, bentuk tetap mulus)
export type HandPose = "open" | "fist" | "point" | "grip" | "cover" | "thumb";
export const Hand2: React.FC<{ pose: HandPose; skin?: string }> = ({ pose, skin = "#F8D8C2" }) => {
  const sk = shade(skin, -0.1);
  const line = shade(skin, -0.4);
  if (pose === "open")
    return (
      <g>
        {[-21, -7, 7, 21].map((x, i) => (
          <rect key={x} x={x - 8} y={30} width={16} height={[50, 58, 56, 46][i]} rx={8} fill={sk} stroke={INK} strokeWidth={4.5} />
        ))}
        <rect x={-40} y={6} width={16} height={46} rx={8} fill={sk} stroke={INK} strokeWidth={4.5} transform="rotate(32 -32 20)" />
        <ellipse cy={30} rx={31} ry={30} fill={skin} stroke={INK} strokeWidth={5} />
        <path d="M-12 26 Q0 40 14 30" fill="none" stroke={line} strokeWidth={3} strokeLinecap="round" opacity={0.6} />
      </g>
    );
  if (pose === "cover")
    return (
      <g>
        <path d="M-30 4 Q-34 50 -26 84 Q-14 100 0 100 Q14 100 24 86 Q34 52 30 4 Q0 -6 -30 4 Z" fill={skin} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
        <path d="M-10 54 L-10 92 M6 54 L6 94" stroke={line} strokeWidth={3} strokeLinecap="round" opacity={0.55} />
        <rect x={-46} y={8} width={16} height={44} rx={8} fill={sk} stroke={INK} strokeWidth={4.5} transform="rotate(28 -38 20)" />
      </g>
    );
  const fist = (
    <g>
      <rect x={-29} y={4} width={58} height={56} rx={24} fill={skin} stroke={INK} strokeWidth={5} />
      <path d="M-14 50 L-14 58 M0 50 L0 59 M14 50 L14 58" stroke={line} strokeWidth={3} strokeLinecap="round" opacity={0.6} />
    </g>
  );
  return (
    <g>
      {pose === "point" ? <rect x={6} y={30} width={17} height={74} rx={8.5} fill={sk} stroke={INK} strokeWidth={4.5} /> : null}
      {pose === "thumb" ? <rect x={-44} y={-30} width={18} height={56} rx={9} fill={sk} stroke={INK} strokeWidth={4.5} /> : null}
      {fist}
      {pose !== "thumb" ? <path d="M-28 22 Q-6 30 4 22" fill="none" stroke={INK} strokeWidth={4.5} strokeLinecap="round" /> : null}
      {pose === "point" ? <ellipse cx={14.5} cy={96} rx={5} ry={4} fill="#fff" opacity={0.5} /> : null}
    </g>
  );
};

/** IK 2 ruas: titik pergelangan (tx,ty) di koordinat Chibi2 -> sudut bahu & siku (lihat Arm2) */
export const SHOULDER = { x: 150, y: 236 };
export const ik = (side: number, tx: number, ty: number, l1 = 112, l2 = 100, up = false) => {
  const lx = (tx - side * SHOULDER.x) * side;
  const ly = ty - SHOULDER.y;
  const d = Math.max(Math.abs(l1 - l2) + 1, Math.min(l1 + l2 - 0.5, Math.hypot(lx, ly)));
  const th = (Math.atan2(-lx, ly) * 180) / Math.PI;
  const al = (Math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)) * 180) / Math.PI;
  const be = (Math.acos((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)) * 180) / Math.PI;
  return up ? { a1: th + al, a2: -(180 - be) } : { a1: th - al, a2: 180 - be };
};
/** lengan: side 1 = kanan layar. a1 = sudut bahu (0 = lurus ke bawah, + = ke arah tengah badan), a2 = tekukan siku, hr = putar tangan */
export const Arm2: React.FC<{
  side: 1 | -1; a1: number; a2: number; hr?: number; sleeve: string; cuff?: string; skin?: string; pose?: HandPose; l1?: number; l2?: number;
  children?: React.ReactNode; over?: React.ReactNode;
}> = ({ side, a1, a2, hr = 0, sleeve, cuff, skin = "#F8D8C2", pose = "open", l1 = 112, l2 = 100, children, over }) => {
  const hi = shade(sleeve, 0.3);
  return (
    <g transform={`translate(${side * SHOULDER.x} ${SHOULDER.y}) scale(${side} 1)`}>
      <g transform={`rotate(${a1})`}>
        <rect x={-31} y={-26} width={62} height={l1 + 44} rx={31} fill={sleeve} stroke={INK} strokeWidth={5} />
        <path d={`M14 -6 L14 ${l1 - 6}`} stroke={hi} strokeWidth={7} strokeLinecap="round" opacity={0.6} />
        <g transform={`translate(0 ${l1}) rotate(${a2})`}>
          <rect x={-28} y={-26} width={56} height={l2 + 26} rx={28} fill={sleeve} stroke={INK} strokeWidth={5} />
          <path d={`M12 0 L12 ${l2 - 22}`} stroke={hi} strokeWidth={6} strokeLinecap="round" opacity={0.5} />
          <rect x={-29} y={l2 - 20} width={58} height={22} rx={10} fill={cuff ?? shade(sleeve, -0.12)} stroke={INK} strokeWidth={4.5} />
          <g transform={`translate(0 ${l2 - 2}) rotate(${hr}) scale(1.25)`}>
            {children}
            <Hand2 pose={pose} skin={skin} />
            {over}
          </g>
        </g>
      </g>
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
