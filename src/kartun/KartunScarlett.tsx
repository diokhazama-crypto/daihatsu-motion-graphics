import React from "react";
import { AbsoluteFill, Audio, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ArmPose, Cewek, Cowok, Eyes, Mouth, O } from "./Karakter";
import { Botol, Defs, Kantor, Kursi, Lotion, Meja, MejaRias, Panggung, SemakBunga } from "./Latar";
import {
  Badge,
  Bubble,
  Caption,
  CaptionArea,
  Debu,
  FONT,
  Hearts,
  JejakWangi,
  JudulBesar,
  Kamera,
  kedip,
  Kelopak,
  PapanSalah,
  PINK,
  XF,
} from "./KartunDemo";
import data from "./scarlett.json";

// Video penuh "Kok Baru Ngeh" + VO. Storyboard & caption ada di scarlett.json (detik).
const FPS = 30;
const fr = (sec: number) => Math.round(sec * FPS);

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Shot = Record<string, any>;
type PoseRow = [number, string, string, string];

// Pilih pose terakhir yang sudah lewat (waktu absolut, 0 = dari awal shot)
const pick = <T extends any[]>(rows: T[], absFrame: number): T => {
  let cur = rows[0];
  for (const r of rows) if (fr(r[0]) <= absFrame) cur = r;
  return cur;
};

const STAR = "M0 -1 C0.1 -0.1 0.1 -0.1 1 0 C0.1 0.1 0.1 0.1 0 1 C-0.1 0.1 -0.1 0.1 -1 0 C-0.1 -0.1 -0.1 -0.1 0 -1 Z";

// Kilau kecil berkedip di satu titik
const Kilau: React.FC<{ x: number; y: number; n?: number; r?: number }> = ({ x, y, n = 6, r = 70 }) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: n }).map((_, i) => {
        const a = (i / n) * Math.PI * 2 + f / 40;
        const k = Math.abs(Math.sin(f / 7 + i * 1.7));
        return <path key={i} d={STAR} transform={`translate(${x + Math.cos(a) * r} ${y + Math.sin(a) * r * 0.6}) scale(${6 + k * 12})`} fill={i % 2 ? "#fff" : "#ffe28a"} />;
      })}
    </svg>
  );
};

// Semprotan parfum: kabut + butiran
const Semprot: React.FC<{ x: number; y: number; starts: number[] }> = ({ x, y, starts }) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <radialGradient id="kabut">
          <stop offset="0" stopColor="#ffd1e3" stopOpacity={0.8} />
          <stop offset="1" stopColor="#ffd1e3" stopOpacity={0} />
        </radialGradient>
      </defs>
      {starts.map((st) => {
        const t = f - st;
        if (t < 0 || t > 30) return null;
        const p = t / 30;
        return (
          <g key={st} opacity={1 - p}>
            <ellipse cx={x - 60 - p * 120} cy={y - 10 - p * 30} rx={50 + p * 90} ry={30 + p * 50} fill="url(#kabut)" />
            {Array.from({ length: 16 }).map((_, i) => {
              const a = Math.PI + (i / 15 - 0.5) * 0.9;
              const d = p * (140 + (i % 4) * 40);
              return <circle key={i} cx={x + Math.cos(a) * d} cy={y + Math.sin(a) * d - p * 20} r={3 + (i % 3) * 2} fill={i % 2 ? "#fff" : "#ffb3cf"} />;
            })}
          </g>
        );
      })}
    </svg>
  );
};

// ---------------- PANGGUNG (1 botol) ----------------
const PanggungShot: React.FC<{ s: Shot; dur: number; fade: number }> = ({ s, dur, fade }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const naik = spring({ frame: f - 2, fps, config: { damping: 14, stiffness: 110 } });
  return (
    <Kamera dur={dur} from={1} to={1.06} origin="50% 50%" fade={fade}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Panggung f={f} />
        <g transform={`translate(540 ${1180 + (1 - naik) * 700 + Math.sin(f / 14) * 10}) scale(1.35)`}>
          <Botol f={f} label={s.label} sub={s.sub} uid="p" />
        </g>
        <SemakBunga f={f} />
      </svg>
      <Kelopak />
      <JudulBesar text={s.title} sub={s.titleSub} top={s.titleSub ? 170 : 230} />
      <Debu />
    </Kamera>
  );
};

// ---------------- PANGGUNG 3 JENIS ----------------
const JENIS: [string, string, number, number, [string, string]][] = [
  ["COLOGNE", "PARFUM", 250, 0.62, ["#e6f7f0", "#b8e6d4"]],
  ["EAU DE PARFUM", "PARFUM", 540, 0.76, ["#ffd7c9", "#f7a99a"]],
  ["PARFUM", "PARFUM", 830, 0.9, ["#ffc2b4", "#ef7f8f"]],
];
const JenisShot: React.FC<{ s: Shot; start: number; dur: number; fade: number }> = ({ s, start, dur, fade }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <Kamera dur={dur} from={1} to={1.04} origin="50% 55%" fade={fade}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Panggung f={f} />
        {JENIS.map(([label, sub, x, sc, liq], i) => {
          const masuk = spring({ frame: f - 4 - i * 5, fps, config: { damping: 13, stiffness: 120 } });
          const pf = f - (fr(s.pulses[i]) - start);
          const pulse = pf >= 0 ? 1 + 0.14 * Math.sin(Math.min(Math.PI, (pf / 14) * Math.PI)) : 1;
          const k = sc * pulse;
          const top = 1185 - 430 * sc - 40;
          return (
            <g key={label}>
              <g transform={`translate(${x} ${1185 + (1 - masuk) * 800 + Math.sin(f / 14 + i) * 6}) scale(${k})`}>
                <Botol f={f + i * 7} label={label} sub={sub} uid={`j${i}`} liquid={liq} />
              </g>
              <text x={x} y={top} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={38} fill="#fff" stroke={O} strokeWidth={1.5} opacity={masuk}>
                {label}
              </text>
            </g>
          );
        })}
        <SemakBunga f={f} />
      </svg>
      <Kelopak />
      <div style={{ position: "absolute", top: 230, width: "100%", textAlign: "center", fontFamily: FONT, fontWeight: 800, fontSize: 96, color: "#fff", WebkitTextStroke: `3px ${O}`, textShadow: "0 6px 0 rgba(90,40,120,0.45)" }}>
        KENALI JENISNYA
      </div>
      <Debu />
    </Kamera>
  );
};

// ---------------- KANTOR ----------------
const BUBBLE_POS: Record<string, [number, number]> = { cewek: [240, 370], cowok: [810, 460] };
const KantorShot: React.FC<{ s: Shot; start: number; dur: number; fade: number }> = ({ s, start, dur, fade }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const abs = start + f;
  const masuk = s.enter ? spring({ frame: f, fps, config: { damping: 16, stiffness: 90 } }) : 1;
  const walk = s.enter && f < 24 ? Math.abs(Math.sin(f / 3)) * -14 : 0;
  const [, arm, eyesW, mouthW] = pick(s.cewek as PoseRow[], abs);
  const [, eyesM, mouthM, blushM] = pick(s.cowok as [number, string, string, number][], abs);
  const sniff = arm === "sniff";
  const trailFrom: [number, number] = sniff ? [300, 700] : arm === "fist" ? [360, 680] : [350, 860];
  const rel = (sec: number) => fr(sec) - start;
  return (
    <Kamera dur={dur} origin="60% 45%" fade={fade}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <Kantor f={f} />
        <Kursi />
        <g transform={`translate(600 ${480 + Math.sin(f / 14) * 3}) rotate(${mouthM === "grin" ? -4 + Math.sin(f / 18) * 2 : 0} 200 300)`}>
          <Cowok eyes={eyesM === "open" && kedip(f, 30) ? "closed" : (eyesM as Eyes)} mouth={mouthM as Mouth} blush={blushM} />
        </g>
        <Meja />
        <g transform={`translate(${-430 + masuk * 470} ${430 + walk + Math.sin(f / 12) * 4})`}>
          <Cewek arm={arm as ArmPose} eyes={eyesW === "auto" ? (kedip(f) ? "closed" : "open") : (eyesW as Eyes)} mouth={mouthW as Mouth} blush={sniff ? 0.75 : 0.6} />
        </g>
      </svg>
      {s.trail !== undefined && <JejakWangi from={trailFrom} to={[788, 760]} start={Math.max(0, rel(s.trail))} amp={45} />}
      {s.hearts !== undefined && <Hearts x={800} y={600} starts={[0, 12, 24, 36, 48, 60, 72, 84, 96, 108].map((d) => rel(s.hearts) + d)} />}
      {(s.bubbles as [number, string, string][]).map(([t, text, who]) => (
        <Sequence key={text + t} from={rel(t)}>
          <Bubble x={BUBBLE_POS[who][0]} y={BUBBLE_POS[who][1]} text={text} color={who === "cowok" ? PINK : O} tail={who === "cewek" ? "right" : "left"} />
        </Sequence>
      ))}
      <Debu />
    </Kamera>
  );
};

// ---------------- MEJA RIAS ----------------
const RiasShot: React.FC<{ s: Shot; start: number; dur: number; fade: number }> = ({ s, start, dur, fade }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const abs = start + f;
  const rel = (sec: number) => fr(sec) - start;
  const [, arm, eyes, mouth0] = pick(s.pose as PoseRow[], abs);
  const talking = s.talk && abs >= fr(s.talk[0]) && abs < fr(s.talk[1]);
  const mouth = talking ? (Math.floor(f / 4) % 2 ? "o" : "smile") : mouth0;
  const salahF = s.salah ? rel(s.salah[0]) : 99999;
  const pop = f >= salahF ? 1 + Math.exp(-(f - salahF) / 5) * 0.06 * Math.cos((f - salahF) / 2) : 1;
  const lot = s.lotion !== undefined ? spring({ frame: f - rel(s.lotion), fps, config: { damping: 11, stiffness: 140 } }) : 0;
  const bubbleHide = s.salah ? salahF - 4 : 9999;
  return (
    <Kamera dur={dur} from={1.02} to={1.07} origin="50% 35%" fade={fade}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <MejaRias f={f} />
        <g transform={`translate(330 ${400 + Math.sin(f / 12) * 4})`}>
          <g transform={`translate(200 990) scale(${1.05 * pop}) translate(-200 -990)`}>
            <Cewek
              arm={arm as ArmPose}
              eyes={eyes === "auto" ? (kedip(f, 50) ? "closed" : "open") : (eyes as Eyes)}
              mouth={mouth as Mouth}
              blush={arm === "sniff" ? 0.75 : 0.6}
            />
          </g>
        </g>
        {s.lotion !== undefined && (
          <g transform={`translate(190 ${1440 + (1 - lot) * 500}) scale(${0.9 * lot + 0.001})`}>
            <Lotion />
          </g>
        )}
      </svg>
      {s.trail !== undefined && <JejakWangi from={[560, 690]} to={[840, 500]} start={Math.max(0, rel(s.trail))} amp={30} />}
      {s.spray && <Semprot x={700} y={548} starts={(s.spray as number[]).map(rel)} />}
      {arm === "chest" && <Kilau x={540} y={870} />}
      {s.bubble && (
        <Sequence from={Math.max(0, rel(s.bubble[0]))}>
          <Bubble x={540} y={300} text={s.bubble[1]} hideAt={bubbleHide - Math.max(0, rel(s.bubble[0]))} />
        </Sequence>
      )}
      {s.salah && (
        <Sequence from={salahF}>
          <PapanSalah text={s.salah[1]} />
        </Sequence>
      )}
      <Debu />
    </Kamera>
  );
};

// ---------------- CLOSE-UP COWOK ----------------
const CloseShot: React.FC<{ s: Shot; start: number; dur: number; fade: number }> = ({ s, start, dur, fade }) => {
  const f = useCurrentFrame();
  const rel = (sec: number) => fr(sec) - start;
  const mouth: Mouth = f < 10 ? "o" : "grin";
  const eyes: Eyes = f > 50 && f < 64 ? "happy" : kedip(f, 20) ? "closed" : "wide";
  return (
    <Kamera dur={dur} from={1} to={1.07} origin="50% 42%" fade={fade}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <Defs />
        <g transform="translate(540 860) scale(1.75) translate(-800 -770)">
          <Kantor f={f} />
          <Kursi />
          <g transform={`translate(600 ${480 + Math.sin(f / 14) * 3}) rotate(${Math.sin(f / 18) * 3} 200 300)`}>
            <Cowok eyes={eyes} mouth={mouth} blush={0.9} />
          </g>
          <Meja layar={s.layar} />
        </g>
      </svg>
      <JejakWangi from={[-40, 1010]} to={[530, 830]} start={0} amp={55} />
      <Hearts x={560} y={470} starts={[0, 12, 24, 36, 48, 60, 72, 84].map((d) => rel(s.hearts) + d)} />
      <Sequence from={rel(s.bubble[0])}>
        <Bubble x={560} y={330} text={s.bubble[1]} color={PINK} />
      </Sequence>
      <Debu />
    </Kamera>
  );
};

// ---------------- KOMPOSISI ----------------
export const SCARLETT_FRAMES = fr(data.durasi);

export const KartunScarlett: React.FC = () => {
  const shots = data.shots as Shot[];
  return (
    <AbsoluteFill style={{ background: "#1c1a3a" }}>
      {shots.map((s, i) => {
        const start = fr(s.t);
        const next = i + 1 < shots.length ? fr(shots[i + 1].t) : SCARLETT_FRAMES;
        const dur = next - start;
        const prev = shots[i - 1];
        // crossfade hanya kalau ganti lokasi; lokasi sama = potong langsung
        const fade = i === 0 || (prev && prev.type === s.type) ? 0 : XF;
        const nextFade = i + 1 < shots.length && shots[i + 1].type !== s.type ? XF : 0;
        const props = { s, start, dur, fade };
        return (
          <Sequence key={i} from={start} durationInFrames={dur + nextFade}>
            {s.type === "panggung" && <PanggungShot s={s} dur={dur} fade={fade} />}
            {s.type === "jenis" && <JenisShot {...props} />}
            {s.type === "kantor" && <KantorShot {...props} />}
            {s.type === "rias" && <RiasShot {...props} />}
            {s.type === "close" && <CloseShot {...props} />}
          </Sequence>
        );
      })}
      <CaptionArea />
      {(data.captions as (string | number)[][]).map(([a, b, l1, l2, l3], i) => (
        <Sequence key={i} from={fr(a as number)} durationInFrames={fr(b as number) - fr(a as number)}>
          <Caption a={l1 as string} b={l2 as string} c={l3 as string | undefined} dur={i === data.captions.length - 1 ? 9999 : fr(b as number) - fr(a as number)} />
        </Sequence>
      ))}
      <Badge />
      <Audio src={staticFile("scarlett_audio.wav")} />
    </AbsoluteFill>
  );
};
