import "@fontsource/nunito/700.css";
import "@fontsource/nunito/800.css";
import "@fontsource/nunito/900.css";
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Sequence, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import mouthData from "../edukasi_mouth.json";
import captions from "../edukasi_captions.json";
import { Board, Room } from "./Background";
import { Arm, CLEAN, Character, Expr, HandMode, NEUTRAL, Skin } from "./Character";
import { Bubble, C, CartButton, FONT, Pill, Stamp, TapHand, Thought } from "./ui";
import {
  Calendar,
  Check,
  Drop,
  Gauge,
  IconCells,
  IconCleanser,
  IconDehydr,
  IconJar,
  IconMask,
  IconSun,
  IconSunscreen,
  MaskSachet,
  Sparkles,
  SkinSlab,
  SuspectCard,
} from "./props";
import { FPS, clamp01, ease, kf, lerp, outBack, pop, ramp, win } from "./util";

export const EDU_FRAMES = 1800;

// ============================================================ timeline (detik, dari voiceover)
const T = {
  hook: 0,
  salah: 2.54,
  rajin: 3.84,
  kenapa: 5.94,
  tebak: 8.16,
  optA: 9.24,
  optB: 10.52,
  ternyata: 13.4,
  tiga: 14.58,
  satu: 16.54,
  cells: 17.32,
  rays: 18.74,
  dua: 20.7,
  sinar: 21.42,
  pigmen: 23.6,
  nah: 24.82,
  fakta: 25.44,
  minyak: 27.18,
  jadi: 29.34,
  lembapKurang: 31.0,
  lalu: 32.58,
  dua2: 34.62,
  butuh: 36.22,
  need1: 38.92,
  need2: 40.64,
  need3: 42.74,
  kering: 45.1,
  masker: 46.7,
  melembapkan: 48.28,
  tambahan: 49.74,
  ingat: 50.92,
  bukan: 51.8,
  pelembap: 52.64,
  sunscreen: 53.22,
  jawab: 54.6,
  timA: 55.82,
  timB: 57.76,
};

// ============================================================ ekspresi, kulit, lengan
const P: Record<string, Partial<Expr>> = {
  neutral: {},
  talk: { smile: 0.45, brow: 0.15 },
  shocked: { brow: 1, eye: 1.25, o: 0.9, smile: -0.2 },
  firm: { brow: -0.4, smile: 0.1, eye: 0.95 },
  worried: { worry: 1, smile: -0.5, brow: 0.1, lookX: -0.3, tilt: -4 },
  thinking: { worry: 0.4, smile: -0.1, lookX: 0.6, lookY: -0.9, tilt: 5 },
  curious: { brow: 0.6, smile: 0.3, lookX: -0.4, lookY: -0.6, tilt: -3 },
  surprised: { brow: 0.9, eye: 1.15, smile: 0.4 },
  squint: { eye: 0.55, worry: 0.6, smile: -0.4, brow: -0.3 },
  happy: { smile: 1, brow: 0.4, eye: 0.75 },
  bright: { smile: 0.8, brow: 0.35, eye: 1.05 },
  lookLeft: { smile: 0.5, brow: 0.3, lookX: -0.9, lookY: -0.3, tilt: -3 },
};
const EXPR: [number, string][] = [
  [0, "worried"],
  [2.5, "shocked"],
  [3.1, "firm"],
  [3.84, "talk"],
  [5.9, "thinking"],
  [8.1, "curious"],
  [9.3, "thinking"],
  [12.4, "curious"],
  [13.35, "surprised"],
  [14.6, "firm"],
  [16.5, "worried"],
  [18.7, "talk"],
  [20.6, "squint"],
  [24.0, "worried"],
  [24.8, "surprised"],
  [26.4, "talk"],
  [27.2, "worried"],
  [29.3, "talk"],
  [32.5, "curious"],
  [34.6, "happy"],
  [36.1, "talk"],
  [38.8, "lookLeft"],
  [45.0, "worried"],
  [46.6, "bright"],
  [48.3, "happy"],
  [50.85, "firm"],
  [52.2, "talk"],
  [54.5, "bright"],
  [55.8, "lookLeft"],
  [57.7, "curious"],
  [59.0, "happy"],
];
const exprAt = (t: number): Expr => {
  let i = 0;
  while (i + 1 < EXPR.length && EXPR[i + 1][0] <= t) i++;
  const cur = { ...NEUTRAL, ...P[EXPR[i][1]] };
  const prev = { ...NEUTRAL, ...P[EXPR[Math.max(0, i - 1)][1]] };
  const k = ease(clamp01((t - EXPR[i][0]) / 0.28));
  const out = { ...cur };
  (Object.keys(cur) as (keyof Expr)[]).forEach((key) => (out[key] = lerp(prev[key], cur[key], i === 0 ? 1 : k)));
  return out;
};

const SKINK: [number, Partial<Skin>][] = [
  [0, { dull: 0.75, wet: 1 }],
  [2.4, { dull: 0.75, wet: 0 }],
  [13.3, { dull: 0.6 }],
  [16.5, { dull: 0.85 }],
  [20.6, { dull: 0.6 }],
  [23.5, { dull: 0.6, spots: 1 }],
  [26.8, { dull: 0.5, spots: 0.3 }],
  [27.4, { dull: 0.5, oily: 1, spots: 0.3 }],
  [32.4, { dull: 0.3 }],
  [36.0, { dull: 0.15, glow: 0.2 }],
  [45.0, { dull: 0.35, dry: 1 }],
  [48.2, { dull: 0.1, dry: 0.4, mask: 1 }],
  [50.85, { dull: 0, glow: 0.9 }],
  [54.4, { glow: 1 }],
];
const skinAt = (t: number): Skin => {
  let i = 0;
  while (i + 1 < SKINK.length && SKINK[i + 1][0] <= t) i++;
  const cur = { ...CLEAN, ...SKINK[i][1] };
  const prev = { ...CLEAN, ...SKINK[Math.max(0, i - 1)][1] };
  const k = ease(clamp01((t - SKINK[i][0]) / 0.6));
  const out = { ...cur };
  (Object.keys(cur) as (keyof Skin)[]).forEach((key) => (out[key] = lerp(prev[key], cur[key], i === 0 ? 1 : k)));
  return out;
};

type ArmKey = [number, number, number, HandMode, number?];
const DOWN_R: [number, number] = [300, 1000];
const DOWN_L: [number, number] = [-300, 1000];
const R_ARM: ArmKey[] = [
  [0, 128, -55, "open"],
  [2.3, 128, -55, "open"],
  [2.6, ...DOWN_R, "hidden"],
  [3.0, 250, -250, "point", 1],
  [3.8, 250, -250, "point", 0],
  [4.3, ...DOWN_R, "hidden"],
  [5.9, 70, -40, "hold"],
  [8.0, 70, -40, "hold"],
  [8.6, ...DOWN_R, "hidden"],
  [14.5, ...DOWN_R, "hidden"],
  [14.9, 240, -230, "point"],
  [16.3, ...DOWN_R, "hidden"],
  [20.7, ...DOWN_R, "hidden"],
  [21.2, 120, -300, "open"],
  [24.4, 120, -300, "open"],
  [24.9, ...DOWN_R, "hidden"],
  [29.3, ...DOWN_R, "hidden"],
  [29.8, 240, -200, "point"],
  [32.3, ...DOWN_R, "hidden"],
  [34.5, ...DOWN_R, "hidden"],
  [34.8, 260, -280, "point"],
  [36.0, ...DOWN_R, "hidden"],
  [51.0, ...DOWN_R, "hidden"],
  [51.4, 250, -250, "point", 1],
  [53.9, 250, -250, "point", 1],
  [54.4, ...DOWN_R, "hidden"],
  [58.9, ...DOWN_R, "hidden"],
  [59.3, 270, -260, "open", 1],
];
const L_ARM: ArmKey[] = [
  [0, -128, -55, "open"],
  [2.3, -128, -55, "open"],
  [2.6, ...DOWN_L, "hidden"],
  [38.6, ...DOWN_L, "hidden"],
  [39.0, -280, -150, "point"],
  [44.6, -280, -150, "point"],
  [45.0, ...DOWN_L, "hidden"],
  [55.6, ...DOWN_L, "hidden"],
  [56.0, -270, -200, "point"],
  [58.6, -270, -200, "point"],
  [59.0, ...DOWN_L, "hidden"],
];
const armAt = (t: number, keys: ArmKey[], frame: number, washing: boolean): Arm => {
  let i = 0;
  while (i + 1 < keys.length && keys[i + 1][0] <= t) i++;
  const a = keys[i];
  const b = keys[Math.min(keys.length - 1, i + 1)];
  const k = b === a ? 1 : ease(clamp01((t - a[0]) / Math.max(0.01, b[0] - a[0])));
  let x = lerp(a[1], b[1], k);
  let y = lerp(a[2], b[2], k);
  if (washing) {
    x += Math.sin(frame * 0.5) * 14;
    y += Math.cos(frame * 0.5) * 14;
  }
  const mode = b !== a && k > 0.5 && b[3] !== "hidden" ? b[3] : a[3] === "hidden" && b[3] !== "hidden" ? b[3] : a[3];
  return { x, y, mode, wag: lerp(a[4] ?? 0, b[4] ?? 0, k) };
};

// posisi tokoh di layar: [detik, x, y, skala]
const POS: [number, number, number, number][] = [
  [0, 540, 1680, 1.25],
  [16.0, 540, 1680, 1.25],
  [16.7, 800, 1760, 0.92],
  [20.3, 800, 1760, 0.92],
  [20.9, 720, 1740, 1.05],
  [24.4, 720, 1740, 1.05],
  [24.9, 790, 1760, 0.95],
  [32.2, 790, 1760, 0.95],
  [32.7, 540, 1680, 1.2],
  [36.0, 540, 1680, 1.2],
  [36.6, 830, 1760, 0.9],
  [44.6, 830, 1760, 0.9],
  [45.1, 760, 1720, 1.1],
  [50.7, 760, 1720, 1.1],
  [51.2, 540, 1680, 1.2],
];
const posAt = (t: number) => ({
  x: kf(t, POS.map((p) => [p[0], p[1]] as [number, number])),
  y: kf(t, POS.map((p) => [p[0], p[2]] as [number, number])),
  s: kf(t, POS.map((p) => [p[0], p[3]] as [number, number])),
});

// latar per adegan
type Bg = "room" | "pink" | "sky" | "sun" | "mint";
const BGS: [number, Bg][] = [
  [0, "room"],
  [8.0, "pink"],
  [13.3, "sky"],
  [24.7, "sun"],
  [32.45, "pink"],
  [36.1, "mint"],
  [44.9, "room"],
  [50.8, "pink"],
  [54.4, "room"],
];

// efek suara: [detik, nama, volume]
const SFX: [number, string, number][] = [
  [0.15, "pop", 0.5],
  [2.54, "buzz", 0.45],
  ...Array.from({ length: 7 }, (_, i) => [3.9 + i * 0.24, "tap", 0.35] as [number, string, number]),
  [5.94, "pop", 0.5],
  [8.16, "pop", 0.5],
  [9.24, "pop", 0.45],
  [10.0, "tap", 0.5],
  [10.52, "pop", 0.45],
  [11.9, "tap", 0.5],
  [13.4, "whoosh", 0.4],
  [14.58, "pop", 0.45],
  [14.9, "whoosh", 0.3],
  [16.54, "whoosh", 0.35],
  [17.32, "pop", 0.3],
  [18.74, "sparkle", 0.25],
  [20.7, "whoosh", 0.35],
  [23.6, "pop", 0.4],
  [24.82, "ding", 0.4],
  [27.18, "whoosh", 0.35],
  [29.4, "pop", 0.35],
  [30.6, "buzz", 0.2],
  [32.58, "pop", 0.45],
  [34.62, "ding", 0.45],
  [34.65, "sparkle", 0.35],
  [36.22, "pop", 0.45],
  [39.4, "ding", 0.25],
  [41.1, "ding", 0.25],
  [43.2, "ding", 0.25],
  [45.1, "pop", 0.4],
  [46.7, "whoosh", 0.4],
  [47.1, "sparkle", 0.3],
  [48.28, "pop", 0.4],
  [49.0, "tap", 0.4],
  [50.92, "buzz", 0.3],
  [51.8, "pop", 0.4],
  [52.64, "pop", 0.4],
  [53.22, "pop", 0.4],
  [54.6, "pop", 0.45],
  [55.82, "pop", 0.45],
  [56.6, "tap", 0.5],
  [57.76, "pop", 0.45],
  [58.5, "tap", 0.5],
  [59.0, "sparkle", 0.3],
];

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([700, 800, 900].map((w) => document.fonts.load(`${w} 60px Nunito`))).then(() => continueRender(h));
  }, [h]);
};

// ============================================================ subtitle per kata
const KEY = /^(kusam|salah|kelembapan|tersangka|sel|mati|matahari|pigmentasi|fakta|dehidrasi|berminyak|dua-duanya|lembut|sunscreen|pelembap|masker|melembapkan|kering|bersih)/i;
type Chunk = { s: number; e: number; words: { w: string; s: number; e: number }[] };
const CHUNKS = (captions as { chunks: Chunk[] }).chunks;
const Captions: React.FC<{ t: number }> = ({ t }) => {
  const idx = CHUNKS.findIndex((c, i) => t >= c.s - 0.05 && t < (CHUNKS[i + 1]?.s ?? 99) - 0.05 && t < c.e + 0.6);
  if (idx < 0) return null;
  const c = CHUNKS[idx];
  const p = outBack(clamp01((t - c.s + 0.05) / 0.18));
  return (
    <div style={{ position: "absolute", left: 60, width: 840, top: 1065, display: "flex", justifyContent: "center" }}>
      <div
        style={{
          transform: `scale(${0.85 + 0.15 * p})`,
          display: "flex",
          flexWrap: "wrap",
          justifyContent: "center",
          gap: "0 18px",
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 66,
          lineHeight: 1.15,
          textAlign: "center",
        }}
      >
        {c.words.map((w, i) => {
          const on = t >= w.s - 0.03;
          const now = on && t < w.e + 0.05;
          const key = KEY.test(w.w.replace(/[^\p{L}-]/gu, ""));
          return (
            <span
              key={i}
              style={{
                color: key ? (on ? C.yellow : "#fff") : "#fff",
                opacity: on ? 1 : 0.55,
                padding: "0 10px",
                borderRadius: 16,
                background: now ? (key ? "rgba(232,67,75,0.95)" : "rgba(238,111,146,0.95)") : "transparent",
                WebkitTextStroke: now ? "0px" : "12px #3B2330",
                paintOrder: "stroke fill",
                transform: now ? "translateY(-4px) scale(1.06)" : "none",
                display: "inline-block",
              }}
            >
              {w.w}
            </span>
          );
        })}
      </div>
    </div>
  );
};

// ============================================================ komposisi
export const EdukasiKusam: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const mouthArr = (mouthData as { mouth: number[] }).mouth;
  const mouth = mouthArr[Math.min(frame, mouthArr.length - 1)] ?? 0;

  // kamera 2.5D: geser pelan + dorong di awal adegan
  const camX = Math.sin(t * 0.35) * 26;
  const camY = Math.cos(t * 0.27) * 14;

  // latar (crossfade)
  let bi = 0;
  while (bi + 1 < BGS.length && BGS[bi + 1][0] <= t) bi++;
  const bgFade = bi === 0 ? 1 : ease(clamp01((t - BGS[bi][0]) / 0.45));
  const renderBg = (b: Bg) =>
    b === "room" ? <Room camX={camX} camY={camY} tint={0} sun={t > 44 ? 1 : 0.3} /> : <Board camX={camX} camY={camY} hue={b} />;

  const pos = posAt(t);
  const washing = t < 2.4;
  const ch = (
    <Character
      x={pos.x - camX * 0.5}
      y={pos.y - camY * 0.5}
      scale={pos.s}
      frame={frame}
      mouth={mouth}
      expr={exprAt(t)}
      skin={skinAt(t)}
      rArm={armAt(t, R_ARM, frame, washing)}
      lArm={armAt(t, L_ARM, frame, washing)}
    />
  );

  // ----- kartu tersangka (S5-S8)
  const cardsIn = (i: number) => pop(frame, T.tiga + 0.3 + i * 0.15, 13);
  const cardsShrink = ramp(t, 16.2, 16.8);
  const cardsOut = 1 - ramp(t, 32.2, 32.5);
  const cardDefs = [
    { title: "Sel kulit mati", icon: <IconCells />, flip: ramp(t, T.satu, T.satu + 0.45), active: t > T.satu && t < T.dua },
    { title: "Sinar matahari", icon: <IconSun s={0.85} spin={t * 20} />, flip: ramp(t, T.dua, T.dua + 0.45), active: t > T.dua && t < T.minyak },
    { title: "Dehidrasi", icon: <IconDehydr />, flip: ramp(t, T.minyak, T.minyak + 0.45), active: t > T.minyak },
  ];

  // ----- kuis A/B
  const quizA = t < 13.3 ? pop(frame, T.optA) : pop(frame, T.lalu + 0.1);
  const quizB = t < 13.3 ? pop(frame, T.optB) : pop(frame, T.lalu + 0.25);
  const quizVis = win(t, 8.0, 13.35, 0.3) + win(t, 32.45, 36.15, 0.3);

  // tangan ketuk (kuis + polling)
  const tap = (() => {
    const pts: [number, number, number][] = [
      // [detik tekan, x, y]
      [10.0, 760, 520],
      [11.9, 760, 790],
      [56.6, 400, 560],
      [58.5, 700, 810],
    ];
    const vis = win(t, 9.6, 12.6, 0.3) + win(t, 56.0, 59.5, 0.3);
    let x = 900;
    let y = 1100;
    for (let i = 0; i < pts.length; i++) {
      const [tp, px, py] = pts[i];
      const prev = pts[i - 1];
      const startT = tp - 0.55;
      if (t >= startT) {
        const k = ease(clamp01((t - startT) / 0.45));
        const fx = prev && t < 50 === tp < 50 ? prev[1] : 900;
        const fy = prev && t < 50 === tp < 50 ? prev[2] : 1100;
        x = lerp(fx, px, k);
        y = lerp(fy, py, k);
      }
    }
    const nearest = pts.reduce((m, p) => (Math.abs(t - p[0]) < Math.abs(t - m[0]) ? p : m), pts[0]);
    const d = t - nearest[0];
    const press = d > -0.08 && d < 0.12 ? 1 - Math.abs(d - 0.02) / 0.1 : 0;
    const ripple = d >= 0 && d < 0.5 ? d / 0.5 : 0;
    return { x, y, press: Math.max(0, press), ripple, vis };
  })();
  const selA = (t > 10.0 && t < 11.9) || (t > 56.6 && t < 58.5);
  const selB = (t > 11.9 && t < 13.4) || t > 58.5;
  const bothRight = t > T.dua2;

  // tetes kelembapan (produk)
  const moist = kf(t, [
    [T.melembapkan, 0.2],
    [50.2, 0.92],
  ]);

  return (
    <AbsoluteFill style={{ background: "#FCEFE6", overflow: "hidden" }}>
      <Audio src={staticFile("edukasi_vo.wav")} />
      {SFX.map(([s, name, v], i) => (
        <Sequence key={i} from={Math.round(s * FPS)} durationInFrames={30}>
          <Audio src={staticFile(`sfx/${name}.wav`)} volume={v} />
        </Sequence>
      ))}

      {/* ---------------- lapisan SVG: latar + tokoh */}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="softBlur" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation={30} />
          </filter>
        </defs>
        {bi > 0 && bgFade < 1 && renderBg(BGS[bi - 1][1])}
        <g opacity={bgFade}>{renderBg(BGS[bi][1])}</g>

        {/* matahari + sinar UV menuju wajah (S7) */}
        {t > T.dua && t < 24.9 && (
          <g opacity={win(t, T.dua, 24.9, 0.3)}>
            {Array.from({ length: 4 }).map((_, i) => {
              const k = ((t - T.sinar - i * 0.35) % 1.4) / 1.4;
              if (t < T.sinar + i * 0.35 || k < 0) return null;
              const x0 = 260;
              const y0 = 560;
              const x1 = pos.x - 40;
              const y1 = pos.y - 170 * pos.s - 60;
              const px = lerp(x0, x1, k);
              const py = lerp(y0, y1, k);
              const ang = Math.atan2(y1 - y0, x1 - x0);
              const wave = Array.from({ length: 10 }, (_, j) => {
                const u = j * 20;
                const off = Math.sin(j * 1.6 + t * 12) * 12;
                return `${px - Math.cos(ang) * u - Math.sin(ang) * off},${py - Math.sin(ang) * u + Math.cos(ang) * off}`;
              }).join(" ");
              return <polyline key={i} points={wave} stroke="#A55BEA" strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={1 - k * 0.3} />;
            })}
          </g>
        )}

        {ch}

        {/* kaca pembesar: noda pigmentasi di pipi */}
        {t > T.pigmen && t < 24.8 && (
          <g opacity={win(t, T.pigmen, 24.8, 0.25)}>
            {(() => {
              const z = 2.6;
              const cheekX = pos.x - camX * 0.5 + -66 * pos.s;
              const cheekY = pos.y - camY * 0.5 + -142 * pos.s;
              const cx = 300;
              const cy = 820;
              const r = 150 * outBack(clamp01((t - T.pigmen) / 0.35));
              return (
                <>
                  <line x1={cheekX} y1={cheekY} x2={cx} y2={cy} stroke="#fff" strokeWidth={8} strokeDasharray="4 14" strokeLinecap="round" />
                  <circle cx={cheekX} cy={cheekY} r={34} fill="none" stroke="#fff" strokeWidth={6} />
                  <clipPath id="zoomClip">
                    <circle cx={cx} cy={cy} r={Math.max(1, r)} />
                  </clipPath>
                  <circle cx={cx} cy={cy} r={r + 12} fill="#fff" />
                  <g clipPath="url(#zoomClip)">
                    <rect x={cx - r} y={cy - r} width={r * 2} height={r * 2} fill={C.cream} />
                    <g transform={`translate(${cx - cheekX * z},${cy - cheekY * z}) scale(${z})`}>{ch}</g>
                  </g>
                  <circle cx={cx} cy={cy} r={r + 12} fill="none" stroke={C.ink} strokeWidth={6} />
                </>
              );
            })()}
          </g>
        )}
      </svg>

      {/* ---------------- lapisan HTML: bubble, kartu, teks */}
      <AbsoluteFill>
        {/* S1-S2: mitos */}
        <Pill x={540} y={300} p={pop(frame, 0.05) * (1 - ramp(t, 3.5, 3.8))} bg={C.ink} size={44}>
          MITOS ATAU FAKTA?
        </Pill>
        <Bubble
          x={110}
          y={440}
          w={800}
          p={pop(frame, 0.15) * (1 - ramp(t, 3.5, 3.8))}
          tail="down-left"
          size={56}
          state={t > T.salah ? "wrong" : "idle"}
          center
        >
          Wajah kusam karena <span style={{ color: C.pinkDk }}>jarang cuci muka?</span>
        </Bubble>
        <Stamp p={pop(frame, T.salah, 9) * (1 - ramp(t, 3.55, 3.8))} text="SALAH!" color={C.red} y={790} />

        {/* S3: rutinitas */}
        <Calendar t={t} start={3.9} p={pop(frame, T.rajin - 0.1) * (1 - ramp(t, 7.8, 8.1))} />
        <Thought x={330} y={690} w={560} p={pop(frame, T.kenapa) * (1 - ramp(t, 7.8, 8.1))}>
          Tapi kok wajahku <span style={{ color: C.pinkDk }}>masih kusam?</span>
        </Thought>

        {/* S4 + S9: kuis */}
        <Pill x={540} y={290} p={t < 13.3 ? pop(frame, T.tebak) * (1 - ramp(t, 13.0, 13.35)) : 0} bg={C.pink}>
          COBA TEBAK!
        </Pill>
        <Pill x={540} y={290} p={t > 32 ? pop(frame, T.lalu) * (1 - ramp(t, 35.9, 36.15)) : 0} bg={C.pink}>
          JAWABANNYA...
        </Pill>
        {quizVis > 0.01 && (
          <div style={{ opacity: Math.min(1, quizVis) }}>
            <Bubble x={90} y={430} w={820} p={quizA} label="A" labelColor={C.sky} tail="none" size={52} state={bothRight ? "correct" : selA && t < 13.4 ? "selected" : "idle"}>
              Kulit kurang bersih
            </Bubble>
            <Bubble x={90} y={680} w={820} p={quizB} label="B" labelColor={C.pink} tail="none" size={52} state={bothRight ? "correct" : selB && t < 13.4 ? "selected" : "idle"}>
              Kulit kehilangan kelembapan
            </Bubble>
          </div>
        )}
        <Pill x={540} y={915} p={t < 13.3 ? pop(frame, 12.45) * (1 - ramp(t, 13.0, 13.35)) : 0} bg={C.yellow} color={C.ink} size={40}>
          Tebak dulu sebelum lanjut!
        </Pill>
        <Stamp p={t > 34 ? pop(frame, T.dua2, 9) * (1 - ramp(t, 35.9, 36.15)) : 0} text="BISA DUA-DUANYA!" color={C.mint} y={960} size={74} rot={-4} />
        <Sparkles t={t} t0={T.dua2} x={540} y={640} />

        {/* S5-S8: tersangka */}
        <Pill x={540} y={300} p={t > 13 && t < 16.6 ? pop(frame, T.ternyata) * (1 - ramp(t, 14.3, 14.55)) : 0} bg={C.sky} size={58}>
          TERNYATA...
        </Pill>
        <Pill x={540} y={300} p={t > 14 && t < 16.6 ? pop(frame, T.tiga) * (1 - ramp(t, 16.2, 16.5)) : 0} bg={C.ink} size={52}>
          3 TERSANGKA UTAMA
        </Pill>
        {t > 14.5 && t < 32.6 &&
          cardDefs.map((cd, i) => {
            const big = { x: 75 + i * 320, y: 450, w: 290 };
            const small = { x: 60 + i * 175, y: 270, w: 150 };
            const k = cardsShrink;
            return (
              <div key={i} style={{ opacity: cardsOut }}>
                <SuspectCard
                  x={lerp(big.x, small.x, k)}
                  y={lerp(big.y, small.y, k)}
                  w={lerp(big.w, small.w, k)}
                  n={i + 1}
                  flip={cd.flip}
                  title={cd.title}
                  icon={cd.icon}
                  p={cardsIn(i)}
                  active={cd.active}
                />
              </div>
            );
          })}
        {/* kaca pembesar menyapu kartu */}
        {t > 15.5 && t < 16.4 && (
          <div style={{ position: "absolute", left: lerp(40, 860, ease(ramp(t, 15.5, 16.3))), top: 560 + Math.sin(t * 9) * 30, opacity: win(t, 15.5, 16.4, 0.15) }}>
            <svg width={190} height={190} viewBox="0 0 190 190">
              <circle cx={78} cy={78} r={60} fill="rgba(200,235,255,0.5)" stroke={C.ink} strokeWidth={14} />
              <line x1={122} y1={122} x2={176} y2={176} stroke={C.ink} strokeWidth={22} strokeLinecap="round" />
            </svg>
          </div>
        )}

        {/* S6: sel kulit mati */}
        {t > 16.3 && t < 20.9 && (
          <div style={{ position: "absolute", inset: 0, opacity: win(t, 16.4, 20.85, 0.3) }}>
            <SkinSlab t={t} cellsT={T.cells} raysT={T.rays} p={ramp(t, 16.6, 17.0)} />
            <Bubble x={70} y={480} w={300} p={pop(frame, T.cells + 0.4)} tail="down-left" size={36} bg={C.ink} color="#fff">
              Sel kulit mati menumpuk
            </Bubble>
            <Pill x={470} y={935} p={pop(frame, 19.4)} bg={C.pink} size={40}>
              Permukaan kasar = tampak kusam
            </Pill>
          </div>
        )}

        {/* S7: sinar matahari */}
        {t > T.dua && t < 24.9 && (
          <div style={{ position: "absolute", inset: 0, opacity: win(t, T.dua, 24.85, 0.3) }}>
            <div style={{ position: "absolute", left: 150, top: 440, transform: `scale(${pop(frame, T.sinar - 0.3)})` }}>
              <IconSun s={1.4} spin={t * 30} />
            </div>
            <Bubble x={440} y={470} w={420} p={pop(frame, T.sinar + 0.5)} tail="down-left" size={38}>
              Sinar UV memicu <span style={{ color: "#9B59D9" }}>pigmentasi</span>
            </Bubble>
            <Pill x={300} y={985} p={pop(frame, T.pigmen + 0.3)} bg="#9B59D9" size={38}>
              Noda gelap
            </Pill>
          </div>
        )}

        {/* S8: fakta dehidrasi */}
        <Stamp p={t > 24 && t < 27 ? pop(frame, T.nah, 9) * (1 - ramp(t, 26.6, 26.9)) : 0} text="FAKTA!" color="#F2A33A" y={660} />
        <Pill x={540} y={470} p={t > 25 && t < 27.2 ? pop(frame, T.fakta) * (1 - ramp(t, 26.8, 27.1)) : 0} bg={C.ink} size={44}>
          yang jarang diketahui
        </Pill>
        {t > 27 && t < 32.6 && (
          <div style={{ position: "absolute", inset: 0, opacity: win(t, 27.1, 32.5, 0.3) }}>
            <Bubble x={70} y={470} w={560} p={pop(frame, T.minyak + 0.2)} tail="none" size={44}>
              Kulit <span style={{ color: "#E8A21A" }}>berminyak</span> pun bisa <span style={{ color: C.sky }}>dehidrasi</span>
            </Bubble>
            <Gauge x={80} y={590} level={kf(t, [[T.jadi, 0], [30.2, 0.88]])} color="linear-gradient(180deg,#FFD866,#F2B233)" label="Minyak" icon={<Drop s={0.8} color="#F2B233" />} p={pop(frame, T.jadi)} />
            <Gauge x={330} y={590} level={kf(t, [[T.jadi + 0.3, 0], [30.5, 0.22]])} color="linear-gradient(180deg,#8ED3FF,#3D9BE9)" label="Air" icon={<Drop s={0.8} />} p={pop(frame, T.jadi + 0.3)} warn={win(t, 30.5, 32.5, 0.2) * (0.5 + 0.5 * Math.sin(t * 10))} />
          </div>
        )}
        <Pill x={730} y={770} p={t > 30 && t < 32.6 ? pop(frame, 30.5) * (1 - ramp(t, 32.2, 32.5)) : 0} bg={C.red} size={40}>
          Berminyak ≠ Lembap
        </Pill>

        {/* S10: yang dibutuhkan */}
        <Pill x={540} y={290} p={t > 36 && t < 45 ? pop(frame, T.butuh) * (1 - ramp(t, 44.6, 44.95)) : 0} bg={C.mint} size={48}>
          YANG KAMU BUTUHKAN
        </Pill>
        {t > 36.3 && t < 45 &&
          [0, 1, 2].map((i) => (
            <div
              key={`slot${i}`}
              style={{
                position: "absolute",
                left: 70,
                top: 410 + i * 200,
                width: 640,
                height: 172,
                borderRadius: 34,
                border: "6px dashed rgba(63,185,147,0.55)",
                background: "rgba(255,255,255,0.35)",
                boxSizing: "border-box",
                opacity: Math.min(1, pop(frame, 36.5 + i * 0.15)) * (1 - ramp(t, 44.6, 44.95)),
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontFamily: FONT,
                fontWeight: 900,
                fontSize: 80,
                color: "rgba(63,185,147,0.6)",
              }}
            >
              ?
            </div>
          ))}
        {t > 38.5 && t < 45 &&
          [
            { t0: T.need1, icon: <IconCleanser s={0.85} />, a: "Pembersih wajah", b: "yang lembut" },
            { t0: T.need2, icon: <IconJar s={0.85} />, a: "Pelembap", b: "jaga kelembapan" },
            { t0: T.need3, icon: <IconSunscreen s={0.75} />, a: "Sunscreen", b: "lindungi dari UV" },
          ].map((it, i) => {
            const p = pop(frame, it.t0);
            if (p < 0.001) return null;
            return (
              <div
                key={i}
                style={{
                  position: "absolute",
                  left: 70,
                  top: 410 + i * 200,
                  width: 640,
                  height: 172,
                  opacity: (1 - ramp(t, 44.6, 44.95)) * Math.min(1, p * 2),
                  transform: `translateX(${(1 - Math.min(1, p)) * -300}px)`,
                  background: "#fff",
                  borderRadius: 34,
                  boxShadow: "0 12px 0 rgba(60,140,110,0.14), 0 18px 36px rgba(60,140,110,0.18)",
                  display: "flex",
                  alignItems: "center",
                  gap: 22,
                  padding: "0 26px",
                  fontFamily: FONT,
                  color: C.ink,
                }}
              >
                <div style={{ width: 130, display: "flex", justifyContent: "center" }}>{it.icon}</div>
                <div style={{ flex: 1 }}>
                  <div style={{ fontWeight: 900, fontSize: 48, lineHeight: 1.05 }}>{it.a}</div>
                  <div style={{ fontWeight: 700, fontSize: 34, color: "#7C6470" }}>{it.b}</div>
                </div>
                <Check p={pop(frame, it.t0 + 0.5)} size={74} />
              </div>
            );
          })}

        {/* S11: produk masker */}
        <Bubble x={90} y={300} w={480} p={t > 44 && t < 51 ? pop(frame, T.kering) * (1 - ramp(t, 46.4, 46.7)) : 0} tail="down-right" size={46}>
          Kulit terasa <span style={{ color: "#C9764E" }}>kering?</span>
        </Bubble>
        {t > 46.4 && t < 51.1 && (
          <div style={{ position: "absolute", inset: 0, opacity: 1 - ramp(t, 50.7, 51.05) }}>
            <div
              style={{
                position: "absolute",
                left: 60,
                top: 300,
                transform: `translateX(${(1 - Math.min(1, pop(frame, T.masker, 14))) * -600}px) translateY(${Math.sin(t * 2) * 10}px) scale(0.92)`,
                transformOrigin: "left top",
              }}
            >
              <MaskSachet shine={ramp(t, 47.0, 48.0)} tilt={Math.sin(t * 1.2) * 10 - 8} />
            </div>
            <Bubble x={520} y={330} w={400} p={pop(frame, 47.72)} tail="none" size={38} bg={C.sky} color="#fff">
              Kandungan melembapkan
            </Bubble>
            <Bubble x={560} y={500} w={360} p={pop(frame, T.tambahan)} tail="none" size={38} bg={C.mint} color="#fff">
              Perawatan tambahan
            </Bubble>
            {/* meter kelembapan */}
            <div style={{ position: "absolute", left: 90, top: 880, width: 440, opacity: Math.min(1, pop(frame, T.melembapkan)), fontFamily: FONT }}>
              <div style={{ fontWeight: 900, fontSize: 34, color: C.ink, marginBottom: 8, display: "flex", alignItems: "center", gap: 10 }}>
                <Drop s={0.55} /> Kelembapan
              </div>
              <div style={{ height: 34, borderRadius: 17, background: "#fff", boxShadow: "0 6px 14px rgba(0,0,0,0.12)", overflow: "hidden" }}>
                <div style={{ width: `${moist * 100}%`, height: "100%", borderRadius: 17, background: "linear-gradient(90deg,#8ED3FF,#3D9BE9)" }} />
              </div>
            </div>
          </div>
        )}
        <CartButton x={540} y={960} p={t > 48 && t < 51 ? pop(frame, 48.9) * (1 - ramp(t, 50.7, 51.0)) : 0} pulse={(t * 1.3) % 1} />

        {/* S12: tapi ingat */}
        <Stamp p={t > 50 && t < 52.2 ? pop(frame, T.ingat, 9) * (1 - ramp(t, 51.5, 51.75)) : 0} text="TAPI INGAT!" color={C.red} y={620} size={110} />
        {t > 51.6 && t < 54.6 && (
          <div style={{ position: "absolute", left: 60, top: 380, width: 900, opacity: 1 - ramp(t, 54.2, 54.5) }}>
            <div style={{ background: "#fff", borderRadius: 40, padding: "36px 20px 30px", boxShadow: "0 14px 0 rgba(120,60,80,0.12), 0 22px 44px rgba(120,60,80,0.18)", fontFamily: FONT, color: C.ink }}>
              <div style={{ display: "flex", alignItems: "center", justifyContent: "space-around" }}>
                {[
                  { p: pop(frame, T.bukan), icon: <IconMask s={1.1} />, l: "Masker" },
                  { p: pop(frame, T.bukan + 0.35), sym: "≠", c: C.red },
                  { p: pop(frame, T.pelembap), icon: <IconJar s={1} />, l: "Pelembap" },
                  { p: pop(frame, T.sunscreen - 0.15), sym: "+", c: C.ink },
                  { p: pop(frame, T.sunscreen), icon: <IconSunscreen s={0.85} />, l: "Sunscreen" },
                ].map((it, i) => (
                  <div key={i} style={{ transform: `scale(${it.p})`, display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
                    {it.sym ? (
                      <div style={{ fontSize: 120, fontWeight: 900, color: it.c, lineHeight: 1 }}>{it.sym}</div>
                    ) : (
                      <>
                        <div style={{ height: 160, display: "flex", alignItems: "center" }}>{it.icon}</div>
                        <div style={{ fontWeight: 900, fontSize: 38 }}>{it.l}</div>
                      </>
                    )}
                  </div>
                ))}
              </div>
              <div style={{ textAlign: "center", fontWeight: 800, fontSize: 36, marginTop: 18, color: "#7C6470", opacity: ramp(t, 53.6, 53.9) }}>
                Masker = tambahan, bukan pengganti
              </div>
            </div>
          </div>
        )}

        {/* S13: polling */}
        <Pill x={540} y={290} p={t > 54.4 ? pop(frame, T.jawab) : 0} bg={C.ink} size={52}>
          KAMU TIM MANA?
        </Pill>
        <Bubble x={70} y={430} w={600} p={t > 55 ? pop(frame, T.timA) : 0} label="A" labelColor="#F2B233" tail="down-left" size={48} state={t > 56.6 && t < 58.5 ? "selected" : "idle"}>
          Kusam + <span style={{ color: "#E8A21A" }}>Berminyak</span>
        </Bubble>
        <Bubble x={330} y={680} w={600} p={t > 57 ? pop(frame, T.timB) : 0} label="B" labelColor={C.sky} tail="down-right" size={48} state={t > 58.5 ? "selected" : "idle"}>
          Kusam + <span style={{ color: C.sky }}>Kering</span>
        </Bubble>
        <Pill x={540} y={900} p={t > 58.8 ? pop(frame, 58.9) : 0} bg={C.pink} size={42}>
          Jawab di komentar ya!
        </Pill>
        <Sparkles t={t} t0={59.0} x={540} y={700} spread={420} />

        <TapHand x={tap.x} y={tap.y} press={tap.press} ripple={tap.ripple} opacity={Math.min(1, tap.vis)} />

        <Captions t={t} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
