import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Shot1, Shot3 } from "./MajapahitCinematic";
import { Bust2, Expr2, V2Defs } from "./PutriV2";

/**
 * "Putri yang Hilang" - horor Majapahit 20 detik (1080x1920, 30 fps, 600 frame).
 *  A   0-135  gapura Trowulan malam purnama          "Trowulan, tahun 1350."
 *  B 135-285  putri di lorong gelap, gelisah          "Setiap malam purnama, satu putri istana menghilang."
 *  C 285-435  patih di balik tirai manik              "Malam ini, sang patih memanggil Putri Sekar ke pendopo."
 *  D 435-555  lampu padam, hantu muncul               "Tapi yang menunggunya... bukan manusia."
 *  E 555-600  BERSAMBUNG...
 */

const C = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

/* ------------------------------------------------------------------ */
/* Subtitle kata per kata                                               */
/* ------------------------------------------------------------------ */
const LINES: { text: string; start: number; dur: number; red?: string[] }[] = [
  { text: "Trowulan, tahun 1350.", start: 15, dur: 113 },
  { text: "Setiap malam purnama, satu putri istana menghilang.", start: 142, dur: 142, red: ["menghilang."] },
  { text: "Malam ini, sang patih memanggil Putri Sekar ke pendopo.", start: 296, dur: 122, red: ["patih"] },
  { text: "Tapi yang menunggunya...", start: 442, dur: 54 },
  { text: "bukan manusia.", start: 501, dur: 50, red: ["bukan", "manusia."] },
];

const Subtitles: React.FC = () => {
  const f = useCurrentFrame();
  const line = LINES.find((l) => f >= l.start && f < l.start + l.dur + 14);
  if (!line) return null;
  const words = line.text.split(" ");
  const out = interpolate(f, [line.start + line.dur + 4, line.start + line.dur + 14], [1, 0], C);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 380, opacity: out }}>
      <div style={{ width: 900, textAlign: "center", lineHeight: 1.25 }}>
        {words.map((w, i) => {
          const t0 = line.start + (line.dur * 0.88 * i) / words.length;
          const op = interpolate(f, [t0, t0 + 5], [0, 1], C);
          const y = interpolate(f, [t0, t0 + 6], [14, 0], C);
          const red = line.red?.includes(w);
          return (
            <span
              key={i}
              style={{
                display: "inline-block",
                marginRight: 16,
                opacity: op,
                transform: `translateY(${y}px)`,
                fontFamily: "Playfair Display",
                fontWeight: 700,
                fontSize: 58,
                color: red ? "#ff3626" : "#f4ece4",
                textShadow: red ? "0 0 24px rgba(255,30,20,.7), 0 4px 10px #000" : "0 4px 14px #000, 0 0 2px #000",
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
/* A - gapura malam purnama                                             */
/* ------------------------------------------------------------------ */
const SceneA: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ filter: "brightness(0.45) saturate(0.5) hue-rotate(-25deg) contrast(1.2)" }}>
        <Shot1 />
      </AbsoluteFill>
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <radialGradient id="moonGlow" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#dfe8f0" stopOpacity="0.55" />
            <stop offset="1" stopColor="#dfe8f0" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="fogA" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#9fb0c0" stopOpacity="0" />
            <stop offset="0.5" stopColor="#9fb0c0" stopOpacity="0.35" />
            <stop offset="1" stopColor="#9fb0c0" stopOpacity="0" />
          </linearGradient>
          <filter id="cloudBlur"><feGaussianBlur stdDeviation="10" /></filter>
        </defs>
        <rect width={1080} height={1920} fill="#0c1a3a" opacity={0.45} style={{ mixBlendMode: "multiply" }} />
        {/* bulan purnama tertutup awan tipis */}
        <circle cx={760} cy={560} r={320} fill="url(#moonGlow)" />
        <circle cx={760} cy={560} r={92} fill="#eef2f0" />
        <circle cx={730} cy={540} r={18} fill="#c8d0d0" opacity={0.6} />
        <circle cx={790} cy={590} r={12} fill="#c8d0d0" opacity={0.5} />
        <g filter="url(#cloudBlur)" opacity={0.85}>
          <ellipse cx={640 + f * 1.1} cy={600} rx={200} ry={26} fill="#2a3448" />
          <ellipse cx={900 - f * 0.7} cy={520} rx={160} ry={20} fill="#2a3448" />
        </g>
        {/* kabut */}
        <rect x={-1100 + ((f * 2) % 1100)} y={1300} width={3300} height={360} fill="url(#fogA)" />
        <rect x={-((f * 1.2) % 1100)} y={1550} width={3300} height={320} fill="url(#fogA)" />
        {/* gagak di depan bulan */}
        {[0, 1, 2].map((i) => {
          const x = 560 + f * (4 + i) - i * 120;
          const y = 470 + i * 60 + Math.sin(f / 6 + i) * 10;
          const fl = Math.sin(f / 2.5 + i * 2);
          return <path key={i} d={`M${x - 26} ${y} Q${x - 12} ${y - 18 * fl} ${x} ${y} Q${x + 12} ${y - 18 * fl} ${x + 26} ${y}`} stroke="#050608" strokeWidth={6} fill="none" />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
/* Lorong gelap + putri (B: gelisah, D: jumpscare)                       */
/* ------------------------------------------------------------------ */
const Corridor: React.FC<{ f: number; light: number; red: number }> = ({ f, light, red }) => (
  <g>
    <defs>
      <linearGradient id="corr" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#05080b" />
        <stop offset="0.5" stopColor="#0d1519" />
        <stop offset="1" stopColor="#040506" />
      </linearGradient>
      <radialGradient id="lampG" cx="0.5" cy="0.5" r="0.5">
        <stop offset="0" stopColor={red ? "#ff6a40" : "#ffe6a8"} stopOpacity="1" />
        <stop offset="0.25" stopColor={red ? "#d02010" : "#ffa850"} stopOpacity="0.6" />
        <stop offset="1" stopColor="#ff7a30" stopOpacity="0" />
      </radialGradient>
      <radialGradient id="farDoor" cx="0.5" cy="0.5" r="0.5">
        <stop offset="0" stopColor="#5a7a9a" stopOpacity="0.5" />
        <stop offset="1" stopColor="#5a7a9a" stopOpacity="0" />
      </radialGradient>
      <filter id="cblur"><feGaussianBlur stdDeviation="12" /></filter>
    </defs>
    <rect x={-200} y={-200} width={1480} height={2400} fill="url(#corr)" />
    <g filter="url(#cblur)">
      <ellipse cx={500} cy={780} rx={160} ry={260} fill="url(#farDoor)" />
      {[0, 1, 2, 3, 4].map((k) => {
        const s = 1 / (k + 1);
        const w = 150 * s;
        const xl = 500 - 560 * s;
        const xr = 500 + 560 * s - w;
        const top = 780 - 1000 * s;
        const h = 2000 * s;
        return (
          <g key={k}>
            <rect x={xl} y={top} width={w} height={h} fill="#120c0a" />
            <rect x={xr} y={top} width={w} height={h} fill="#160e0b" />
            <rect x={xr} y={top} width={w * 0.15} height={h} fill="#c86a30" opacity={0.25 * light} />
          </g>
        );
      })}
    </g>
    {/* lampu minyak di dinding kanan */}
    <g transform="translate(930,1080)">
      <circle r={260 * light} fill="url(#lampG)" opacity={light} />
      <path d="M-30 40 Q0 70 30 40 Z" fill="#3a2410" />
      <path d="M0 -30 Q14 0 0 30 Q-14 0 0 -30Z" fill={red ? "#ff5030" : "#ffd27a"} opacity={light} />
    </g>
  </g>
);

const Ghost: React.FC<{ op: number; lean: number; f: number }> = ({ op, lean, f }) => (
  <g opacity={op} transform={`translate(835 610) scale(${1.75 * lean}) translate(-790 -525)`}>
    <defs>
      <filter id="ghostEdge"><feGaussianBlur stdDeviation="3" /></filter>
      <filter id="eyeGlow"><feGaussianBlur stdDeviation="7" /></filter>
    </defs>
    <g filter="url(#ghostEdge)">
      <path d="M686 430 C696 320 884 312 904 430 C924 560 954 860 984 1250 C1004 1550 1024 1800 1034 2000 L556 2000 C596 1750 626 1350 646 1000 C661 780 676 560 686 430Z" fill="#020102" />
      <ellipse cx={790} cy={525} rx={56} ry={78} fill="#7a827c" opacity={0.75} />
      <path d="M730 440 C740 520 742 620 728 720 L700 720 C706 600 710 500 730 440Z M850 440 C842 520 840 620 856 720 L884 720 C876 600 872 500 850 440Z" fill="#020102" />
      <ellipse cx={790} cy={588} rx={11} ry={18} fill="#000" opacity={0.8} />
    </g>
    {[0, 1, 2, 3, 4, 5].map((i) => (
      <path key={i} d={`M${700 + i * 36} 470 C${690 + i * 38} 900 ${680 + i * 40 + Math.sin(f / 10 + i) * 8} 1400 ${670 + i * 44} 1950`} stroke="#141016" strokeWidth={3} fill="none" opacity={0.7} />
    ))}
    <g>
      <ellipse cx={768} cy={510} rx={16} ry={9} fill="#ff1a0a" filter="url(#eyeGlow)" opacity={0.9 + Math.sin(f / 3) * 0.1} />
      <ellipse cx={814} cy={513} rx={16} ry={9} fill="#ff1a0a" filter="url(#eyeGlow)" opacity={0.9 + Math.sin(f / 3) * 0.1} />
      <ellipse cx={768} cy={510} rx={8} ry={4} fill="#ffb090" />
      <ellipse cx={814} cy={513} rx={8} ry={4} fill="#ffb090" />
    </g>
  </g>
);

/** Jari-jari pucat hantu yang muncul dari balik bahu putri. */
const GhostHand: React.FC<{ t: number }> = ({ t }) => (
  <g opacity={t} transform={`translate(800 1135) scale(1.5) translate(-800 -1135) translate(0 ${(1 - t) * 40})`}>
    {[0, 1, 2, 3].map((i) => {
      const x = 760 + i * 22;
      const len = 90 + (i === 1 || i === 2 ? 22 : 0);
      return (
        <g key={i}>
          <path d={`M${x - 9} 1135 C${x - 12} ${1135 + len * 0.5} ${x - 8} ${1135 + len * 0.9} ${x} ${1135 + len} C${x + 8} ${1135 + len * 0.9} ${x + 10} ${1135 + len * 0.5} ${x + 9} 1135Z`} fill="#8e9890" stroke="#2a2e2a" strokeWidth={2} />
          <path d={`M${x - 6} ${1135 + len - 18} Q${x} ${1135 + len + 14} ${x + 6} ${1135 + len - 18}Z`} fill="#140808" />
          <path d={`M${x - 6} ${1135 + len * 0.45} q6 4 12 0`} stroke="#4a524a" strokeWidth={1.5} fill="none" />
        </g>
      );
    })}
  </g>
);

const PutriScene: React.FC<{ mode: "nervous" | "scare" }> = ({ mode }) => {
  const f = useCurrentFrame();
  const scare = mode === "scare";
  // cahaya lampu: berkedip; pada adegan D padam di f48, menyala merah redup di f60
  let light = 0.85 + Math.sin(f / 3.1) * 0.06 + Math.sin(f / 1.7) * 0.04;
  let red = 0;
  if (scare) {
    if (f < 48) light *= rnd(Math.floor(f / 2)) > 0.18 + f / 120 ? 1 : 0.35;
    else if (f < 60) light = interpolate(f, [48, 51], [0.6, 0.02], C);
    else {
      light = 0.5 + rnd(Math.floor(f / 2) + 99) * 0.25;
      red = 1;
    }
  }
  const zoom = scare ? interpolate(f, [0, 120], [1.34, 1.46]) : interpolate(f, [0, 150], [1.24, 1.34], { easing: Easing.out(Easing.quad) });
  const reveal = scare ? interpolate(f, [58, 64], [0, 1], C) : 0;
  const shake = scare && f >= 60 && f < 84 ? (rnd(f) - 0.5) * 26 * (1 - (f - 60) / 24) : 0;
  let e: Expr2;
  if (!scare) {
    const look = interpolate(f, [35, 55, 105, 125], [0, 1, 1, 0], { ...C, easing: ease });
    let open = 0.9;
    if (f >= 88 && f <= 95) open *= Math.abs(f - 91.5) / 3.5;
    e = { open, dx: -20 * look, dy: 3, browL: 7, browR: 7, mouth: "neutral" };
  } else if (f < 60) {
    e = { open: 0.92, dx: 0, dy: 0, browL: 8, browR: 8, mouth: "neutral" };
  } else {
    e = { open: 1, dx: -8, dy: -2, browL: 18, browR: 18, mouth: "open" };
  }
  const tilt = (scare ? 0 : interpolate(f, [0, 150], [-2, 1])) + Math.sin(f * 1.3) * 0.3;
  const sway = Math.sin(f / 20) * 8;
  const earA = Math.sin(f / 11) * 7;
  const dark = scare && f >= 50 && f < 60 ? 0.93 : 0;
  const flash = scare && f >= 112 ? interpolate(f, [112, 114, 120], [0, 0.9, 1], C) : 0;

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <V2Defs />
        <defs>
          <linearGradient id="fadeDown" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#fff" />
            <stop offset="1" stopColor="#000" />
          </linearGradient>
          <radialGradient id="pool" cx="0.6" cy="0.42" r="0.6">
            <stop offset="0" stopColor="#000" stopOpacity="0" />
            <stop offset="0.55" stopColor="#000" stopOpacity="0.35" />
            <stop offset="1" stopColor="#000" stopOpacity="0.85" />
          </radialGradient>
          <radialGradient id="warmR" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor={red ? "#ff3010" : "#ff9a40"} stopOpacity="0.35" />
            <stop offset="1" stopColor="#ff9a40" stopOpacity="0" />
          </radialGradient>
        </defs>
        <g transform={`translate(${shake} ${shake * 0.6})`}>
          <g transform={`translate(540 900) scale(${1 + (zoom - 1) * 0.3}) translate(-540 -900)`}>
            <Corridor f={f} light={light} red={red} />
          </g>
          <g transform={`translate(540 960) scale(${zoom}) translate(-540 -880)`}>
            {scare && <Ghost op={reveal} lean={interpolate(f, [60, 120], [1, 1.18], C)} f={f} />}
            <g transform={`rotate(${tilt} 540 1150)`}>
              <Bust2 e={e} id={mode} full sway={sway} earA={earA} />
              {scare && <GhostHand t={interpolate(f, [80, 94], [0, 1], C)} />}
            </g>
          </g>
        </g>
        {/* grading horor: biru-hijau dingin, cahaya lampu dari kanan */}
        <rect width={1080} height={1920} fill="#1a3a4a" opacity={0.42} style={{ mixBlendMode: "multiply" }} />
        <ellipse cx={980} cy={900} rx={560} ry={900} fill="url(#warmR)" opacity={light} style={{ mixBlendMode: "screen" }} />
        {red > 0 && <rect width={1080} height={1920} fill="#8a0a0a" opacity={0.25} style={{ mixBlendMode: "multiply" }} />}
        <rect width={1080} height={1920} fill="url(#pool)" />
        <rect width={1080} height={1920} fill="#000" opacity={(1 - light) * 0.55} />
        <rect width={1080} height={1920} fill="#02040a" opacity={dark} />
        <rect width={1080} height={1920} fill={f < 116 ? "#fff" : "#000"} opacity={flash} />
      </svg>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
/* C - patih dalam gelap                                                */
/* ------------------------------------------------------------------ */
const SceneC: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 150], [1.08, 1.0]);
  const eyeY = 1000 + (920 - 1000) * zoom;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ filter: "brightness(0.5) contrast(1.3) saturate(0.7)" }}>
        <Shot3 />
      </AbsoluteFill>
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id="strip" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#ffb070" stopOpacity="0" />
            <stop offset="0.5" stopColor="#ffb070" stopOpacity="0.55" />
            <stop offset="1" stopColor="#ffb070" stopOpacity="0" />
          </linearGradient>
          <linearGradient id="topDark" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#000" stopOpacity="0.75" />
            <stop offset="0.4" stopColor="#000" stopOpacity="0.1" />
            <stop offset="0.55" stopColor="#000" stopOpacity="0.1" />
            <stop offset="1" stopColor="#000" stopOpacity="0.85" />
          </linearGradient>
        </defs>
        <rect width={1080} height={1920} fill="#5a0a10" opacity={0.35} style={{ mixBlendMode: "multiply" }} />
        <rect width={1080} height={1920} fill="url(#topDark)" />
        {/* cahaya horor menyorot tepat di mata */}
        <rect x={0} y={eyeY - 90} width={1080} height={180} fill="url(#strip)" style={{ mixBlendMode: "screen" }} />
      </svg>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
/* E - bersambung                                                       */
/* ------------------------------------------------------------------ */
const SceneE: React.FC = () => {
  const f = useCurrentFrame();
  const op = interpolate(f, [4, 14], [0, 1], C) * (rnd(f) > 0.12 ? 1 : 0.4);
  return (
    <AbsoluteFill style={{ background: "#000", alignItems: "center", justifyContent: "center" }}>
      <div style={{ textAlign: "center", opacity: op }}>
        <div style={{ fontFamily: "Playfair Display", fontWeight: 700, fontSize: 76, letterSpacing: 10, color: "#c0140e", textShadow: "0 0 30px rgba(255,20,10,.6)" }}>
          BERSAMBUNG...
        </div>
        <div style={{ fontFamily: "Playfair Display", fontStyle: "italic", fontSize: 36, color: "#a89080", marginTop: 24 }}>
          Putri yang Hilang · Bagian 1
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
export const MajapahitHoror: React.FC = () => {
  const f = useCurrentFrame();
  const flicker = rnd(f * 3) * 0.07;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Audio src={staticFile("horor/horor_mix.wav")} />
      <Sequence from={0} durationInFrames={135}>
        <SceneA />
      </Sequence>
      <Sequence from={135} durationInFrames={150}>
        <PutriScene mode="nervous" />
      </Sequence>
      <Sequence from={285} durationInFrames={150}>
        <SceneC />
      </Sequence>
      <Sequence from={435} durationInFrames={120}>
        <PutriScene mode="scare" />
      </Sequence>
      <Sequence from={555} durationInFrames={45}>
        <SceneE />
      </Sequence>
      <Subtitles />
      {/* grain, kedip film, vignette */}
      <AbsoluteFill style={{ opacity: 0.16, mixBlendMode: "overlay", overflow: "hidden" }}>
        <Img src={staticFile("grain.png")} style={{ position: "absolute", left: -((f * 137) % 400), top: -((f * 71) % 400), width: 2400, height: 2400, objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "#000", opacity: flicker }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 42%, transparent 45%, rgba(0,0,0,.8) 100%)" }} />
    </AbsoluteFill>
  );
};
