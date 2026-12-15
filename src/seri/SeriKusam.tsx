import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/montserrat/900.css";
import "@fontsource/nunito/800.css";
import "@fontsource/nunito/900.css";
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Img, Sequence, continueRender, delayRender, staticFile, useCurrentFrame } from "remotion";
import mouthData from "../edukasi_mouth.json";
import captions from "../edukasi_captions.json";
import { Check, Drop, Gauge, IconCleanser, IconJar, IconMask, IconSunscreen, MaskSachet, SkinSlab, Sparkles } from "../edukasi/props";
import { CartButton, TapHand } from "../edukasi/ui";
import { FPS, clamp01, ease, kf, lerp, outBack, pop, ramp, win } from "../edukasi/util";
import { DehydSkin, MicroSkin, UVSkin } from "./Premium";
import { Card, Choice, Cloud, Label, MONT } from "./parts";
import { F, Face, Hand, OUT, SkinFx, Toon } from "./Toon";
import { Bedroom } from "./World";

export const SERI_FRAMES = 1800;

// ============================================================ tokoh & posisi dunia
const TS = 1.25; // skala tokoh
const SINTA = { x: 340, y: 1280 };
const RINA = { x: 750, y: 1280 };
const HEAD_DY = -448 * TS; // pusat kepala relatif lantai

// ============================================================ kamera: [detik, cx, cy, zoom, lama gerak (0 = potong)]
type Cam = [number, number, number, number, number];
const CS = (t: number, d = 0): Cam => [t, 520, 720, 1.5, d]; // dua tokoh, condong ke Sinta
const CR = (t: number, d = 0): Cam => [t, 570, 720, 1.5, d]; // dua tokoh, condong ke Rina
const W = (t: number, d = 0.5, z = 1, cy = 900): Cam => [t, 540, cy, z, d]; // shot lebar
const TWO = (t: number, d = 0): Cam => [t, 545, 720, 1.5, d]; // dua tokoh, tetap dekat (tidak zoom out jauh)
const CAM: Cam[] = [
  CS(0),
  CR(2.54),
  CS(3.84),
  TWO(8.16, 0.4),
  CS(13.4),
  CR(14.6),
  CS(16.54),
  [20.7, 545, 720, 1.5, 0.5], // Sinta + jendela (matahari)
  CS(22.9, 0.4),
  CR(24.82),
  CS(27.18),
  CS(29.34),
  TWO(32.58, 0.3),
  CR(34.62),
  TWO(36.22, 0.4),
  CS(45.1),
  TWO(46.7, 0.4),
  CS(48.28, 0.4),
  CR(50.92),
  TWO(54.6, 0.5),
];
const camAt = (t: number) => {
  let i = 0;
  while (i + 1 < CAM.length && CAM[i + 1][0] <= t) i++;
  const cur = CAM[i];
  const prev = CAM[Math.max(0, i - 1)];
  const k = cur[4] <= 0 || i === 0 ? 1 : ease(clamp01((t - cur[0]) / cur[4]));
  // dorongan kecil sesudah potong supaya hidup
  const punch = cur[4] <= 0 && i > 0 ? 1 + 0.04 * (1 - ease(clamp01((t - cur[0]) / 0.35))) : 1;
  const drift = 1 + 0.012 * Math.sin(t * 0.6);
  return {
    cx: lerp(prev[1], cur[1], k),
    cy: lerp(prev[2], cur[2], k),
    z: lerp(prev[3], cur[3], k) * punch * drift,
  };
};

// ============================================================ wajah
const FP: Record<string, Partial<Face>> = {
  smile: { mouth: "smile" },
  sad: { worry: 1, mouth: "frown", lookY: 0.3 },
  shocked: { brow: 1, eye: 1.2, pupil: 0.6, mouth: "o" },
  serious: { brow: -1, mouth: "flat", eye: 0.95 },
  confused: { worry: 0.7, brow: 0.3, mouth: "frown", lookY: -1, lookX: 0.4, tilt: 6 },
  explain: { brow: 0.35, mouth: "smile" },
  happy: { happyEyes: true, mouth: "grin", brow: 0.4 },
  curious: { brow: 0.6, mouth: "smile", lookY: -0.6, lookX: 0.6, tilt: -4 },
  squint: { eye: 0.45, worry: 0.6, mouth: "frown", brow: -0.4 },
  lookR: { mouth: "smile", lookX: 1, brow: 0.2 },
  lookL: { mouth: "smile", lookX: -1, brow: 0.2 },
};
const SINTA_F: [number, string][] = [
  [0, "sad"],
  [2.6, "shocked"],
  [3.84, "lookR"],
  [5.94, "confused"],
  [8.16, "curious"],
  [13.4, "shocked"],
  [14.6, "lookR"],
  [16.54, "sad"],
  [20.7, "squint"],
  [23.6, "shocked"],
  [24.82, "lookR"],
  [27.18, "shocked"],
  [28.4, "sad"],
  [29.34, "confused"],
  [32.58, "curious"],
  [34.62, "happy"],
  [36.22, "lookR"],
  [45.1, "sad"],
  [46.7, "shocked"],
  [47.3, "happy"],
  [49.6, "shocked"],
  [50.15, "happy"],
  [50.9, "lookR"],
  [54.6, "happy"],
  [56.0, "curious"],
  [58.6, "happy"],
];
const RINA_F: [number, string][] = [
  [0, "lookL"],
  [2.54, "serious"],
  [3.84, "explain"],
  [8.16, "curious"],
  [13.4, "explain"],
  [24.82, "curious"],
  [26.0, "explain"],
  [32.58, "curious"],
  [34.62, "happy"],
  [36.22, "explain"],
  [46.7, "happy"],
  [48.0, "explain"],
  [50.92, "serious"],
  [52.4, "explain"],
  [54.6, "happy"],
  [56.0, "explain"],
];
const faceAt = (t: number, keys: [number, string][]): Face => {
  let i = 0;
  while (i + 1 < keys.length && keys[i + 1][0] <= t) i++;
  const cur = { ...F.neutral, ...FP[keys[i][1]] } as Face;
  const prev = { ...F.neutral, ...FP[keys[Math.max(0, i - 1)][1]] } as Face;
  const k = i === 0 ? 1 : ease(clamp01((t - keys[i][0]) / 0.2));
  const num = (a: number, b: number) => lerp(a, b, k);
  return {
    brow: num(prev.brow, cur.brow),
    worry: num(prev.worry, cur.worry),
    eye: num(prev.eye, cur.eye),
    pupil: num(prev.pupil, cur.pupil),
    lookX: num(prev.lookX, cur.lookX),
    lookY: num(prev.lookY, cur.lookY),
    tilt: num(prev.tilt, cur.tilt),
    mouth: k > 0.5 ? cur.mouth : prev.mouth,
    happyEyes: k > 0.5 ? cur.happyEyes : prev.happyEyes,
  };
};

// kondisi kulit Sinta
const FX: [number, Partial<SkinFx>][] = [
  [0, { dull: 0.85 }],
  [16.5, { dull: 1 }],
  [20.6, { dull: 0.8 }],
  [23.6, { dull: 0.8, spots: 1 }],
  [27.0, { dull: 0.6, spots: 0.4, oily: 1 }],
  [32.5, { dull: 0.35 }],
  [45.0, { dull: 0.5, dry: 1 }],
  [48.3, { dull: 0.1, mask: 1, dry: 0.3 }],
  [49.6, { dull: 0, mask: 0, dry: 0, glow: 0.2 }],
  [50.9, { glow: 1 }],
];
const fxAt = (t: number): SkinFx => {
  let i = 0;
  while (i + 1 < FX.length && FX[i + 1][0] <= t) i++;
  const z = { dull: 0, spots: 0, oily: 0, dry: 0, mask: 0, glow: 0 };
  const cur = { ...z, ...FX[i][1] };
  const prev = { ...z, ...FX[Math.max(0, i - 1)][1] };
  const k = i === 0 ? 1 : ease(clamp01((t - FX[i][0]) / 0.5));
  const o = { ...cur };
  (Object.keys(cur) as (keyof SkinFx)[]).forEach((key) => (o[key] = lerp(prev[key], cur[key], k)));
  if (t >= 49.6) o.mask = 0; // masker langsung terlepas (animasi lepas digambar terpisah)
  if (t >= 49.6 && t < 50.9) o.glow = ease(ramp(t, 49.7, 50.3));
  return o;
};

// tangan: [detik, lx, ly, rx, ry]
type HK = [number, number, number, number, number];
const DOWN: [number, number, number, number] = [-92, -190, 92, -190];
const SINTA_H: HK[] = [
  [0, -78, -420, 78, -420], // pegang pipi
  [2.4, -78, -420, 78, -420],
  [2.8, ...DOWN],
  [5.9, ...DOWN],
  [6.2, -92, -190, 34, -385], // tangan di dagu
  [8.0, -92, -190, 34, -385],
  [8.4, ...DOWN],
  [13.2, ...DOWN],
  [13.5, -150, -330, 150, -330], // kaget
  [14.4, -150, -330, 150, -330],
  [14.8, ...DOWN],
  [20.6, ...DOWN],
  [21.0, -92, -190, 60, -560], // menghalangi silau
  [23.4, -92, -190, 60, -560],
  [23.7, -78, -420, 78, -420],
  [24.6, -78, -420, 78, -420],
  [25.0, ...DOWN],
  [27.1, ...DOWN],
  [27.4, -78, -420, 78, -420],
  [28.6, -78, -420, 78, -420],
  [29.0, ...DOWN],
  [34.5, ...DOWN],
  [34.8, -150, -500, 150, -500], // senang
  [35.9, -150, -500, 150, -500],
  [36.3, ...DOWN],
  [45.0, ...DOWN],
  [45.3, -78, -420, 78, -420],
  [46.5, -78, -420, 78, -420],
  [46.9, ...DOWN],
  [48.3, ...DOWN],
  [48.6, -70, -330, 70, -330],
  [49.3, -70, -330, 70, -330],
  [49.65, -78, -430, 78, -430], // angkat masker
  [50.2, -70, -400, 70, -400],
  [50.5, -78, -420, 78, -420], // sentuh pipi yang glowing
  [50.85, -78, -420, 78, -420],
  [51.2, ...DOWN],
  [58.6, ...DOWN],
  [59.0, -92, -190, 150, -520], // melambai
];
const RINA_H: HK[] = [
  [0, ...DOWN],
  [2.5, ...DOWN],
  [2.7, -92, -190, 110, -520], // telunjuk "salah"
  [3.7, -92, -190, 110, -520],
  [4.0, -170, -300, 92, -190], // menunjuk ke Sinta
  [5.8, -170, -300, 92, -190],
  [6.1, ...DOWN],
  [13.3, ...DOWN],
  [13.6, -170, -320, 150, -320], // menjelaskan
  [16.2, -170, -320, 150, -320],
  [16.6, ...DOWN],
  [24.7, ...DOWN],
  [24.9, -92, -190, 110, -520],
  [26.6, -92, -190, 110, -520],
  [26.9, ...DOWN],
  [29.3, ...DOWN],
  [29.6, -170, -300, 92, -190],
  [32.4, -170, -300, 92, -190],
  [32.7, ...DOWN],
  [34.5, ...DOWN],
  [34.7, -60, -360, 80, -360], // ketawa
  [36.0, -60, -360, 80, -360],
  [36.4, -180, -360, 92, -190], // presentasi ke rak
  [44.6, -180, -360, 92, -190],
  [45.0, ...DOWN],
  [46.6, ...DOWN],
  [46.9, -190, -300, 92, -190], // menyodorkan masker
  [48.2, -190, -300, 92, -190],
  [48.5, ...DOWN],
  [50.9, ...DOWN],
  [51.1, -92, -190, 110, -520], // telunjuk "ingat"
  [54.2, -92, -190, 110, -520],
  [54.5, ...DOWN],
  [55.6, ...DOWN],
  [55.9, -170, -320, 92, -190],
  [58.8, -170, -320, 92, -190],
  [59.0, -92, -190, 150, -520],
];
const handsAt = (t: number, keys: HK[]): [Hand, Hand] => {
  let i = 0;
  while (i + 1 < keys.length && keys[i + 1][0] <= t) i++;
  const a = keys[i];
  const b = keys[Math.min(keys.length - 1, i + 1)];
  const k = a === b ? 1 : ease(clamp01((t - a[0]) / Math.max(0.01, b[0] - a[0])));
  return [
    { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k) },
    { x: lerp(a[3], b[3], k), y: lerp(a[4], b[4], k) },
  ];
};
const wag = (t: number, frame: number, ranges: [number, number][]) => (ranges.some(([a, b]) => t > a && t < b) ? Math.sin(frame * 0.6) * 26 : 0);

// ============================================================ efek suara
const SFX: [number, string, number][] = [
  [0.1, "pop", 0.5],
  [2.54, "buzz", 0.45],
  [2.54, "whoosh", 0.3],
  [3.84, "whoosh", 0.3],
  ...Array.from({ length: 7 }, (_, i) => [4.1 + i * 0.22, "tap", 0.3] as [number, string, number]),
  [5.94, "pop", 0.45],
  [8.16, "pop", 0.5],
  [9.24, "pop", 0.4],
  [10.0, "tap", 0.5],
  [10.52, "pop", 0.4],
  [11.9, "tap", 0.5],
  [13.4, "whoosh", 0.4],
  [14.58, "pop", 0.4],
  [16.54, "whoosh", 0.35],
  [17.32, "pop", 0.3],
  [18.74, "sparkle", 0.25],
  [20.7, "whoosh", 0.35],
  [23.6, "pop", 0.45],
  [24.82, "ding", 0.4],
  [27.18, "whoosh", 0.35],
  [29.4, "pop", 0.35],
  [30.5, "buzz", 0.2],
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
  [54.6, "whoosh", 0.35],
  [55.82, "pop", 0.45],
  [56.6, "tap", 0.5],
  [57.76, "pop", 0.45],
  [58.5, "tap", 0.5],
  [59.0, "sparkle", 0.3],
];

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      ...[700, 800, 900].map((w) => document.fonts.load(`${w} 60px Montserrat`)),
      ...[800, 900].map((w) => document.fonts.load(`${w} 60px Nunito`)),
    ]).then(() => continueRender(h));
  }, [h]);
};

// ============================================================ subtitle (gaya serial: kapital, putih + kuning)
const KEY = /^(kusam|salah|kelembapan|tersangka|sel|mati|matahari|pigmentasi|fakta|dehidrasi|berminyak|dua-duanya|lembut|sunscreen|pelembap|masker|melembapkan|kering|bersih|cerah|ingat)/i;
type Chunk = { s: number; e: number; words: { w: string; s: number; e: number }[] };
const CHUNKS = (captions as { chunks: Chunk[] }).chunks;
const Captions: React.FC<{ t: number }> = ({ t }) => {
  const idx = CHUNKS.findIndex((c, i) => t >= c.s - 0.05 && t < (CHUNKS[i + 1]?.s ?? 99) - 0.05 && t < c.e + 0.6);
  if (idx < 0) return null;
  const c = CHUNKS[idx];
  const p = outBack(clamp01((t - c.s + 0.05) / 0.16));
  return (
    <div style={{ position: "absolute", left: 50, width: 860, top: 1330, display: "flex", justifyContent: "center" }}>
      <div style={{ transform: `scale(${0.8 + 0.2 * p})`, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 22px", fontFamily: MONT, fontWeight: 900, fontSize: 76, lineHeight: 1.1, textTransform: "uppercase" }}>
        {c.words.map((w, i) => {
          const on = t >= w.s - 0.03;
          const key = KEY.test(w.w.replace(/[^\p{L}-]/gu, ""));
          return (
            <span
              key={i}
              style={{
                color: on ? (key ? "#FFD233" : "#fff") : "rgba(255,255,255,0.45)",
                WebkitTextStroke: `14px ${on ? OUT : "rgba(42,29,23,0.45)"}`,
                paintOrder: "stroke fill",
                textShadow: on ? "0 8px 0 rgba(0,0,0,0.35)" : "none",
                display: "inline-block",
                transform: on && t < w.e + 0.05 ? "translateY(-6px) scale(1.06)" : "none",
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
export const SeriKusam: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const mouthArr = (mouthData as { mouth: number[] }).mouth;
  const m = mouthArr[Math.min(frame, mouthArr.length - 1)] ?? 0;
  const sintaTalks = t < 2.5;
  const cam = camAt(t);
  const camT = `translate(540 960) scale(${cam.z}) translate(${-cam.cx} ${-cam.cy})`;
  const bgBlur = 1.2 + (cam.z - 1) * 6.5;
  const sunUp = win(t, 20.6, 24.8, 0.6);

  const [sl, sr] = handsAt(t, SINTA_H);
  const [rl, rr] = handsAt(t, RINA_H);
  const rinaWag = wag(t, frame, [
    [2.7, 3.7],
    [24.9, 26.4],
    [51.1, 54.0],
  ]);
  const sintaWave = t > 59 ? Math.sin(frame * 0.5) * 30 : 0;
  rr.x += rinaWag;
  sr.x += sintaWave;
  if (t > 59) rr.x += Math.sin(frame * 0.5 + 1) * 30;

  // posisi layar kepala Sinta (untuk efek & UV)
  const toScreen = (wx: number, wy: number) => ({ x: 540 + (wx - cam.cx) * cam.z, y: 960 + (wy - cam.cy) * cam.z });
  const sHead = toScreen(SINTA.x, SINTA.y + HEAD_DY + 8);

  const holdSachet =
    t > 46.8 && t < 48.4 ? (
      <g transform="translate(-60,-90) scale(0.32)">
        <foreignObject x={0} y={0} width={480} height={640}>
          <MaskSachet shine={0} tilt={0} />
        </foreignObject>
      </g>
    ) : undefined;

  const dark = win(t, 55.2, 61, 0.5);

  // tangan ketuk
  const tap = (() => {
    const pts: [number, number, number][] = [
      [10.0, 760, 600],
      [11.9, 760, 760],
      [56.6, 800, 640],
      [58.5, 800, 770],
    ];
    const vis = win(t, 9.5, 12.6, 0.3) + win(t, 56.0, 59.4, 0.3);
    let x = 920;
    let y = 1200;
    pts.forEach(([tp, px, py], i) => {
      const st = tp - 0.5;
      if (t >= st) {
        const prev = pts[i - 1];
        const same = prev && tp - prev[0] < 3;
        const k = ease(clamp01((t - st) / 0.42));
        x = lerp(same ? prev[1] : 920, px, k);
        y = lerp(same ? prev[2] : 1200, py, k);
      }
    });
    const near = pts.reduce((a, b) => (Math.abs(t - b[0]) < Math.abs(t - a[0]) ? b : a));
    const d = t - near[0];
    return { x, y, press: d > -0.08 && d < 0.12 ? 1 : 0, ripple: d >= 0 && d < 0.5 ? d / 0.5 : 0, vis };
  })();

  return (
    <AbsoluteFill style={{ background: "#7FB8E6", overflow: "hidden" }}>
      <Audio src={staticFile("edukasi_vo.wav")} />
      <Audio src={staticFile("bgm.wav")} volume={0.1} />
      {SFX.map(([s, n, v], i) => (
        <Sequence key={i} from={Math.round(s * FPS)} durationInFrames={30}>
          <Audio src={staticFile(`sfx/${n}.wav`)} volume={v} />
        </Sequence>
      ))}

      {/* ---------------- dunia (kamera) */}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <g transform={camT}>
          <Bedroom blur={bgBlur} t={t} sunUp={sunUp} />
          <Toon
            who="sinta"
            x={SINTA.x}
            y={SINTA.y}
            s={TS}
            frame={frame}
            face={faceAt(t, SINTA_F)}
            talk={sintaTalks ? m : 0}
            fx={fxAt(t)}
            lHand={sl}
            rHand={sr}
            bob={t > 34.62 && t < 36 ? Math.abs(Math.sin(frame * 0.4)) * 14 : 0}
          />
          <Toon who="rina" x={RINA.x} y={RINA.y} s={TS} frame={frame} face={faceAt(t, RINA_F)} talk={sintaTalks ? 0 : m} lHand={rl} rHand={rr} holdR={undefined} bob={t > 34.62 && t < 36 ? Math.abs(Math.sin(frame * 0.45 + 1)) * 10 : 0} />
          {t > 49.58 && t < 50.35 && (() => {
            const k = ease(ramp(t, 49.6, 50.3));
            return (
              <g transform={`translate(${SINTA.x - k * 70},${SINTA.y + HEAD_DY + 8 - k * 300}) rotate(${-k * 55}) scale(${TS})`} opacity={1 - ramp(t, 50.05, 50.33)}>
                <path d="M 0,-92 C 52,-92 80,-52 80,-6 C 80,52 46,92 0,92 C -46,92 -80,52 -80,-6 C -80,-52 -52,-92 0,-92 Z" fill="#F2FAFF" stroke={OUT} strokeWidth={5} />
                <ellipse cx={-30} cy={-14} rx={19} ry={12} fill="#BFE0F2" stroke={OUT} strokeWidth={3} />
                <ellipse cx={30} cy={-14} rx={19} ry={12} fill="#BFE0F2" stroke={OUT} strokeWidth={3} />
                <ellipse cx={0} cy={50} rx={22} ry={11} fill="#BFE0F2" stroke={OUT} strokeWidth={3} />
                <path d="M -50,-60 Q -20,-76 10,-66" stroke="#CFE3F0" strokeWidth={4} fill="none" />
              </g>
            );
          })()}
          {holdSachet && <g transform={`translate(${RINA.x + rl.x * TS},${RINA.y + rl.y * TS})`}>{holdSachet}</g>}

          {/* keringat */}
          {(t > 2.6 && t < 3.8) || (t > 23.6 && t < 24.8) || (t > 27.2 && t < 29.3) ? (
            <g transform={`translate(${SINTA.x + 115},${SINTA.y + HEAD_DY - 50 + ((frame * 2) % 30)})`}>
              <path d="M 0,-26 C 14,-6 18,4 18,12 A 18,18 0 0 1 -18,12 C -18,4 -14,-6 0,-26 Z" fill="#8FD3FF" stroke={OUT} strokeWidth={4} />
            </g>
          ) : null}
          {/* ??? */}
          {t > 6.0 && t < 8.1 && (
            <g transform={`translate(${SINTA.x},${SINTA.y + HEAD_DY - 175})`}>
              {[-50, 0, 50].map((dx, i) => (
                <text
                  key={i}
                  x={dx}
                  y={-Math.abs(Math.sin(frame * 0.25 + i)) * 14}
                  textAnchor="middle"
                  fontFamily={MONT}
                  fontWeight={900}
                  fontSize={72 * outBack(clamp01((t - 6.0 - i * 0.12) / 0.3))}
                  fill="#FFD233"
                  stroke={OUT}
                  strokeWidth={5}
                  paintOrder="stroke"
                >
                  ?
                </text>
              ))}
            </g>
          )}
          {/* HAHA */}
          {t > 34.7 && t < 36.1 && (
            <g transform={`translate(${RINA.x + 60},${RINA.y + HEAD_DY - 175}) rotate(-10)`}>
              <text x={-40} y={0} fontFamily={MONT} fontWeight={900} fontSize={70 * outBack(clamp01((t - 34.7) / 0.3))} fill="#FFD233" stroke={OUT} strokeWidth={5} paintOrder="stroke">
                HA
              </text>
              <text x={40} y={-50} fontFamily={MONT} fontWeight={900} fontSize={70 * outBack(clamp01((t - 34.9) / 0.3))} fill="#FFD233" stroke={OUT} strokeWidth={5} paintOrder="stroke">
                HA
              </text>
            </g>
          )}
        </g>

        {/* sinar UV dari matahari ke wajah Sinta (ruang layar) */}
        {t > 21.4 && t < 24.7 && (
          <g opacity={win(t, 21.4, 24.7, 0.3)}>
            {Array.from({ length: 4 }).map((_, i) => {
              const sun = toScreen(210, 360);
              const k = ((t - 21.4 - i * 0.3) % 1.2) / 1.2;
              if (t < 21.4 + i * 0.3) return null;
              const x1 = sHead.x - 30;
              const y1 = sHead.y;
              const px = lerp(sun.x, x1, k);
              const py = lerp(sun.y, y1, k);
              const ang = Math.atan2(y1 - sun.y, x1 - sun.x);
              const pts = Array.from({ length: 10 }, (_, j) => {
                const u = j * 20;
                const off = Math.sin(j * 1.6 + t * 12) * 12;
                return `${px - Math.cos(ang) * u - Math.sin(ang) * off},${py - Math.sin(ang) * u + Math.cos(ang) * off}`;
              }).join(" ");
              return (
                <g key={i}>
                  <polyline points={pts} stroke={OUT} strokeWidth={18} fill="none" strokeLinecap="round" strokeLinejoin="round" />
                  <polyline points={pts} stroke="#B678F0" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />
                </g>
              );
            })}
          </g>
        )}
      </svg>

      {/* vignette + grain (sinematik) */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(20,10,20,0.35) 100%)" }} />
      <AbsoluteFill style={{ opacity: 0.08, mixBlendMode: "overlay" }}>
        <Img src={staticFile("grain.png")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      {dark > 0 && <AbsoluteFill style={{ background: `rgba(16,12,18,${0.82 * dark})` }} />}

      {/* ---------------- overlay */}
      <AbsoluteFill>

        {/* hook */}
        <Label p={pop(frame, 0.08, 10) * (1 - ramp(t, 2.4, 2.55))} y={300} bg="#E8434B" size={78} rot={-6}>
          WAJAH KUSAM?!
        </Label>
        <Label p={t > 2.4 ? pop(frame, 2.54, 9) * (1 - ramp(t, 3.7, 3.84)) : 0} y={330} bg="#fff" color="#E8434B" size={110} rot={-8}>
          SALAH!
        </Label>

        {/* rutin cuci muka (awan pikiran Sinta) */}
        <Cloud p={t > 3.8 && t < 8.2 ? pop(frame, 3.95) * (1 - ramp(t, 7.9, 8.15)) : 0} x={90} y={250} w={820} h={480} tailX={sHead.x + 40} tailY={sHead.y - 130}>
          <div style={{ textAlign: "center" }}>
            <div style={{ fontWeight: 900, fontSize: 40, marginBottom: 10 }}>CUCI MUKA TIAP HARI</div>
            <div style={{ display: "flex", gap: 10, justifyContent: "center" }}>
              {["S", "S", "R", "K", "J", "S", "M"].map((d, i) => (
                <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
                  <div style={{ fontWeight: 800, fontSize: 26 }}>{d}</div>
                  <div style={{ width: 58, height: 58, borderRadius: 14, border: `4px solid ${OUT}`, background: "#EAF4FF", display: "flex", alignItems: "center", justifyContent: "center" }}>
                    <Check p={outBack(clamp01((t - 4.1 - i * 0.22) / 0.3))} size={44} color="#3D9BE9" />
                  </div>
                </div>
              ))}
            </div>
            <div style={{ marginTop: 10, fontWeight: 900, fontSize: 36, color: "#E8434B", opacity: ramp(t, 5.94, 6.2) }}>KOK MASIH KUSAM?</div>
          </div>
        </Cloud>

        {/* kuis */}
        {(() => {
          const v1 = t > 8 && t < 13.5;
          const v2 = t > 32.4 && t < 36.3;
          if (!v1 && !v2) return null;
          const p = v1 ? pop(frame, T(8.16)) * (1 - ramp(t, 13.1, 13.4)) : pop(frame, T(32.58)) * (1 - ramp(t, 35.95, 36.2));
          const pa = v1 ? pop(frame, T(9.24)) : 1;
          const pb = v1 ? pop(frame, T(10.52)) : 1;
          const right = t > 34.62;
          return (
            <Card p={p} x={110} y={330} w={860}>
              <div style={{ textAlign: "center", fontWeight: 900, fontSize: 40, marginBottom: 6 }}>{v1 ? "Udah rajin cuci muka, tapi tetap kusam." : "JAWABANNYA..."}</div>
              <div style={{ textAlign: "center", fontWeight: 900, fontSize: 56, color: "#E8434B", marginBottom: 22 }}>{v1 ? "KENAPA YA?" : right ? "BISA DUA-DUANYA!" : "A ATAU B?"}</div>
              <div style={{ display: "flex", flexDirection: "column", gap: 24 }}>
                <Choice p={pa} bg="#3D7FE0" label="A" state={right ? "right" : t > 10 && t < 11.9 ? "on" : "idle"}>
                  KULIT KURANG BERSIH
                </Choice>
                <Choice p={pb} bg="#E8434B" label="B" state={right ? "right" : t > 11.9 && t < 13.4 ? "on" : "idle"}>
                  KULIT KEHILANGAN KELEMBAPAN
                </Choice>
              </div>
            </Card>
          );
        })()}
        <Sparkles t={t} t0={34.62} x={540} y={560} />

        {/* tersangka */}
        <Label p={t > 13.2 && t < 16.6 ? pop(frame, 13.4) * (1 - ramp(t, 14.4, 14.6)) : 0} y={300} bg="#FFD233" color={OUT} size={64}>
          TERNYATA...
        </Label>
        {t > 14.4 && t < 16.6 && (
          <div style={{ position: "absolute", inset: 0, opacity: 1 - ramp(t, 16.3, 16.55) }}>
            <Label p={pop(frame, 14.58)} y={290} bg={OUT} size={54} rot={-2}>
              ADA 3 TERSANGKA UTAMA
            </Label>
            {[0, 1, 2].map((i) => {
              const p = pop(frame, 14.9 + i * 0.15, 12);
              return (
                <div
                  key={i}
                  style={{
                    position: "absolute",
                    left: 105 + i * 300,
                    top: 430,
                    width: 270,
                    height: 330,
                    transform: `translateY(${(1 - Math.min(1, p)) * 200}px) rotate(${(i - 1) * 4}deg) scale(${Math.min(1, p)})`,
                    background: "#3B3450",
                    border: `6px solid ${OUT}`,
                    borderRadius: 24,
                    boxShadow: "0 12px 0 rgba(0,0,0,0.25)",
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                  }}
                >
                  <div style={{ position: "absolute", top: 12, left: 12, width: 54, height: 54, borderRadius: 27, background: "#E8434B", border: `4px solid ${OUT}`, color: "#fff", fontFamily: MONT, fontWeight: 900, fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center" }}>{i + 1}</div>
                  <svg width={170} height={220} viewBox="0 0 120 160">
                    <circle cx={60} cy={48} r={34} fill="#5B5375" />
                    <path d="M 6,160 C 6,110 30,92 60,92 C 90,92 114,110 114,160 Z" fill="#5B5375" />
                    <text x={60} y={64} textAnchor="middle" fontFamily={MONT} fontWeight={900} fontSize={50} fill="#FFD233">
                      ?
                    </text>
                  </svg>
                </div>
              );
            })}
          </div>
        )}

        {/* #1 sel kulit mati */}
        <Label p={t > 16.4 && t < 20.8 ? pop(frame, 16.54) * (1 - ramp(t, 20.5, 20.7)) : 0} y={260} bg="#FFD233" color={OUT} size={44} rot={-3}>
          TERSANGKA #1: SEL KULIT MATI
        </Label>
        {t > 16.8 && t < 20.8 && (
          <Card p={pop(frame, 16.9) * (1 - ramp(t, 20.5, 20.7))} x={80} y={360} w={920} pad="0">
            <MicroSkin t={t} />
          </Card>
        )}

        {/* #2 sinar matahari */}
        <Label p={t > 20.6 && t < 24.8 ? pop(frame, 20.7) * (1 - ramp(t, 24.6, 24.8)) : 0} y={260} bg="#FFD233" color={OUT} size={44} rot={-3}>
          TERSANGKA #2: SINAR MATAHARI
        </Label>
        <Label p={t > 23.5 && t < 24.8 ? pop(frame, 23.7) * (1 - ramp(t, 24.6, 24.8)) : 0} y={420} x={540} bg="#9B59D9" size={50} rot={4}>
          MUNCUL NODA GELAP!
        </Label>

        {t > 21.7 && t < 24.7 && (
          <Card p={pop(frame, 21.8) * (1 - ramp(t, 24.4, 24.65))} x={80} y={330} w={920} pad="0">
            <UVSkin t={t} />
          </Card>
        )}

        {/* fakta + #3 dehidrasi */}
        <Label p={t > 24.7 && t < 27.2 ? pop(frame, 24.82, 9) * (1 - ramp(t, 26.95, 27.15)) : 0} y={300} bg="#FFD233" color={OUT} size={96} rot={-6}>
          FAKTA!
        </Label>
        <Label p={t > 25.3 && t < 27.2 ? pop(frame, 25.44) * (1 - ramp(t, 26.95, 27.15)) : 0} y={470} bg={OUT} size={44} rot={2}>
          yang jarang diketahui
        </Label>
        <Label p={t > 27.1 && t < 29.4 ? pop(frame, 27.18) * (1 - ramp(t, 29.2, 29.4)) : 0} y={260} bg="#FFD233" color={OUT} size={44} rot={-3}>
          TERSANGKA #3: DEHIDRASI
        </Label>
        <Label p={t > 27.6 && t < 29.4 ? pop(frame, 27.8) * (1 - ramp(t, 29.2, 29.4)) : 0} y={400} bg="#3D9BE9" size={50} rot={3}>
          BERMINYAK TAPI KURANG AIR
        </Label>
        {t > 29.3 && t < 32.6 && (
          <Card p={pop(frame, 29.4) * (1 - ramp(t, 32.3, 32.55))} x={80} y={330} w={920} pad="0">
            <DehydSkin t={t} />
          </Card>
        )}
        <Label p={t > 30.4 && t < 32.6 ? pop(frame, 30.5) * (1 - ramp(t, 32.3, 32.55)) : 0} y={880} bg="#E8434B" size={52} rot={-3}>
          BERMINYAK ≠ LEMBAP
        </Label>

        {/* yang dibutuhkan */}
        <Label p={t > 36.1 && t < 45 ? pop(frame, 36.22) * (1 - ramp(t, 44.75, 45.0)) : 0} y={270} bg="#3FB993" size={52} rot={-3}>
          YANG KAMU BUTUHKAN
        </Label>
        {t > 36.4 && t < 45 && (
          <Card p={pop(frame, 36.6) * (1 - ramp(t, 44.75, 45.0))} x={90} y={390} w={900} pad="20px 24px">
            {[
              { t0: 38.92, icon: <IconCleanser s={0.7} />, a: "PEMBERSIH LEMBUT", b: "bersih tanpa bikin kering" },
              { t0: 40.64, icon: <IconJar s={0.7} />, a: "PELEMBAP", b: "jaga kelembapan kulit" },
              { t0: 42.74, icon: <IconSunscreen s={0.62} />, a: "SUNSCREEN", b: "lindungi dari sinar UV" },
            ].map((it, i) => {
              const p = pop(frame, it.t0);
              return (
                <div key={i} style={{ display: "flex", alignItems: "center", gap: 18, height: 130, borderBottom: i < 2 ? `4px dashed ${OUT}33` : "none", opacity: t > it.t0 - 0.05 ? 1 : 0.25 }}>
                  <div style={{ width: 120, display: "flex", justifyContent: "center", transform: `scale(${t > it.t0 ? Math.min(1.1, p) : 0.8})` }}>{it.icon}</div>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontWeight: 900, fontSize: 44 }}>{t > it.t0 - 0.05 ? it.a : "???"}</div>
                    <div style={{ fontWeight: 700, fontSize: 30, color: "#7C6470" }}>{t > it.t0 - 0.05 ? it.b : ""}</div>
                  </div>
                  <Check p={pop(frame, it.t0 + 0.5)} size={70} color="#E5A92B" />
                </div>
              );
            })}
          </Card>
        )}

        {/* masker */}
        <Cloud p={t > 45 && t < 46.8 ? pop(frame, 45.15) * (1 - ramp(t, 46.5, 46.75)) : 0} x={180} y={300} w={720} h={330} tailX={sHead.x} tailY={sHead.y - 170}>
          <div style={{ textAlign: "center", fontWeight: 900, fontSize: 56 }}>
            KULIT TERASA
            <br />
            <span style={{ color: "#C9764E" }}>KERING?</span>
          </div>
        </Cloud>
        {t > 46.6 && t < 48.4 && (
          <div style={{ position: "absolute", left: 300, top: 260, transform: `scale(${0.85 * Math.min(1, pop(frame, 46.75, 12))}) rotate(${Math.sin(t * 2) * 3}deg)`, transformOrigin: "center top", opacity: 1 - ramp(t, 48.1, 48.35) }}>
            <MaskSachet shine={ramp(t, 47.0, 47.9)} tilt={Math.sin(t * 1.3) * 10} />
          </div>
        )}
        <Label p={t > 47.5 && t < 48.4 ? pop(frame, 47.72) * (1 - ramp(t, 48.1, 48.35)) : 0} y={880} bg="#3D9BE9" size={46} rot={-3}>
          KANDUNGAN MELEMBAPKAN
        </Label>
        {t > 48.2 && t < 51.0 && (
          <Card p={pop(frame, 48.4) * (1 - ramp(t, 50.75, 50.95))} x={140} y={300} w={800} pad="22px 30px">
            <div style={{ display: "flex", alignItems: "center", gap: 12, fontWeight: 900, fontSize: 40 }}>
              <Drop s={0.7} /> KELEMBAPAN KULIT <span style={{ marginLeft: "auto", color: "#2B7FC4" }}>{Math.round(kf(t, [[48.5, 15], [50.2, 92]]))}%</span>
            </div>
            <div style={{ marginTop: 12, height: 44, borderRadius: 22, border: `5px solid ${OUT}`, background: "#EEF6FB", overflow: "hidden" }}>
              <div style={{ width: `${kf(t, [[48.5, 15], [50.2, 92]])}%`, height: "100%", background: "linear-gradient(90deg,#8ED3FF,#3D9BE9)" }} />
            </div>
            <div style={{ marginTop: 12, fontWeight: 800, fontSize: 32, color: "#3FB993", opacity: ramp(t, 49.74, 50.0) }}>+ perawatan tambahan untuk kulit kering</div>
          </Card>
        )}
        <CartButton x={540} y={1180} p={t > 48.8 && t < 51 ? pop(frame, 48.9) * (1 - ramp(t, 50.75, 50.95)) : 0} pulse={(t * 1.3) % 1} />

        <Label p={t > 49.95 && t < 50.85 ? pop(frame, 50.0, 9) * (1 - ramp(t, 50.6, 50.85)) : 0} y={470} bg="#FFD233" color={OUT} size={80} rot={-5}>
          LANGSUNG GLOWING!
        </Label>

        {/* tapi ingat */}
        <Label p={t > 50.8 && t < 52 ? pop(frame, 50.92, 9) * (1 - ramp(t, 51.6, 51.8)) : 0} y={330} bg="#E8434B" size={92} rot={-6}>
          TAPI INGAT!
        </Label>
        {t > 51.6 && t < 54.7 && (
          <Card p={pop(frame, 51.7) * (1 - ramp(t, 54.35, 54.6))} x={70} y={290} w={940} pad="22px 20px">
            <div style={{ display: "flex", alignItems: "center", justifyContent: "space-around" }}>
              {[
                { p: pop(frame, 51.8), icon: <IconMask s={0.95} />, l: "MASKER" },
                { p: pop(frame, 52.15), sym: "≠", c: "#E8434B" },
                { p: pop(frame, 52.64), icon: <IconJar s={0.9} />, l: "PELEMBAP" },
                { p: pop(frame, 53.05), sym: "+", c: OUT },
                { p: pop(frame, 53.22), icon: <IconSunscreen s={0.75} />, l: "SUNSCREEN" },
              ].map((it, i) => (
                <div key={i} style={{ transform: `scale(${it.p})`, display: "flex", flexDirection: "column", alignItems: "center" }}>
                  {it.sym ? (
                    <div style={{ fontSize: 110, fontWeight: 900, color: it.c, lineHeight: 1 }}>{it.sym}</div>
                  ) : (
                    <>
                      <div style={{ height: 140, display: "flex", alignItems: "center" }}>{it.icon}</div>
                      <div style={{ fontWeight: 900, fontSize: 32 }}>{it.l}</div>
                    </>
                  )}
                </div>
              ))}
            </div>
            <div style={{ textAlign: "center", fontWeight: 900, fontSize: 36, marginTop: 10, color: "#E8434B", opacity: ramp(t, 53.6, 53.9) }}>BUKAN PENGGANTI, YA!</div>
          </Card>
        )}

        {/* polling penutup (kartu gelap ala serial) */}
        {t > 55.2 && (
          <div style={{ position: "absolute", left: 0, top: 0, width: 1080, opacity: Math.min(1, dark * 1.4) }}>
            <Card p={pop(frame, 55.3)} x={120} y={420} w={840} pad="34px 34px 38px">
              <div style={{ textAlign: "center", fontWeight: 900, fontSize: 50 }}>KAMU TIM MANA?</div>
              <div style={{ textAlign: "center", fontWeight: 800, fontSize: 32, color: "#7C6470", marginBottom: 26 }}>Wajah kusam dan...</div>
              <div style={{ display: "flex", flexDirection: "column", gap: 26 }}>
                <Choice p={pop(frame, 55.82)} bg="#3D7FE0" label="A" size={44} state={t > 56.6 && t < 58.5 ? "on" : "idle"}>
                  KUSAM + BERMINYAK
                </Choice>
                <Choice p={pop(frame, 57.76)} bg="#E8434B" label="B" size={44} state={t > 58.5 ? "on" : "idle"}>
                  KUSAM + KERING
                </Choice>
              </div>
            </Card>
            <div style={{ position: "absolute", top: 1010, width: 1080, textAlign: "center", fontFamily: MONT, fontWeight: 900, fontSize: 44, color: "#fff", opacity: ramp(t, 58.0, 58.3) }}>
              Tulis jawabanmu di komentar!
            </div>
            <CartButton x={540} y={1090} p={pop(frame, 58.6)} pulse={(t * 1.3) % 1} />
            <div style={{ position: "absolute", top: 1230, width: 1080, display: "flex", justifyContent: "center", opacity: ramp(t, 59.0, 59.3) }}>
              <div style={{ background: "#FFD233", border: `5px solid ${OUT}`, borderRadius: 999, padding: "8px 28px", fontFamily: MONT, fontWeight: 900, fontSize: 34, color: OUT }}>FOLLOW UNTUK TIPS LAINNYA ▶</div>
            </div>
          </div>
        )}
        <Sparkles t={t} t0={59.0} x={540} y={700} spread={420} />

        <TapHand x={tap.x} y={tap.y} press={tap.press} ripple={tap.ripple} opacity={Math.min(1, tap.vis)} />

        {t < 55.3 && <Captions t={t} />}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const T = (s: number) => s;
