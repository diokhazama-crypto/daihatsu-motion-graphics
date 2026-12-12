import React from "react";
import { AbsoluteFill, Audio, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Bust2, V2Defs, Expr2 } from "./PutriV2";

/**
 * Video 5 detik (1080x1920, 30 fps): close-up putri di pendopo berlampu minyak.
 * Kamera push-in, putri melirik ke kamera, berkedip, tersenyum; rambut & anting bergoyang.
 */

const C = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

export const PutriShot: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = interpolate(f, [0, 150], [1.22, 1.36], { easing: Easing.out(Easing.quad) });
  const look = interpolate(f, [30, 66], [0, 1], { ...C, easing: ease });
  const smile = interpolate(f, [72, 104], [0, 1], { ...C, easing: ease });
  let open = 0.7 + look * 0.1 - smile * 0.06;
  const b = f - 112;
  if (b >= 0 && b <= 7) open *= Math.abs(b - 3.5) / 3.5;
  const e: Expr2 = {
    open,
    dx: -13 + look * 13,
    dy: 6 - look * 6,
    browL: look * 2,
    browR: look * 2,
    mouth: "smile",
    smile,
  };
  const tilt = interpolate(f, [0, 150], [-3, 1.5], { easing: ease });
  const breathe = Math.sin(f / 16) * 4;
  const sway = Math.sin(f / 22) * 10;
  const earA = Math.sin(f / 11) * 8 + Math.sin(f / 5) * 2;
  const flick = 1 + Math.sin(f / 3.1) * 0.05 + Math.sin(f / 1.7) * 0.03;
  const fade = interpolate(f, [0, 10, 138, 150], [1, 0, 0, 1], C);

  return (
    <AbsoluteFill style={{ background: "#120806" }}>
      <Audio src={staticFile("majapahit_music.wav")} volume={(fr) => interpolate(fr, [0, 8, 125, 150], [0, 1, 1, 0], C)} />
      <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        <V2Defs />
        <defs>
          <linearGradient id="bgW" x1="0" y1="0" x2="0.4" y2="1">
            <stop offset="0" stopColor="#1a0c08" />
            <stop offset="0.5" stopColor="#4a2210" />
            <stop offset="1" stopColor="#6a3214" />
          </linearGradient>
          <radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#fff0c0" stopOpacity="1" />
            <stop offset="0.3" stopColor="#ffb860" stopOpacity="0.7" />
            <stop offset="1" stopColor="#ff7a30" stopOpacity="0" />
          </radialGradient>
          <radialGradient id="bok2" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ffd890" stopOpacity="0.9" />
            <stop offset="0.75" stopColor="#ffa050" stopOpacity="0.45" />
            <stop offset="1" stopColor="#ff7a30" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="shaft" x1="1" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#ffe0a0" stopOpacity="0.45" />
            <stop offset="1" stopColor="#ffe0a0" stopOpacity="0" />
          </linearGradient>
          <linearGradient id="fadeDown" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#fff" />
            <stop offset="1" stopColor="#000" />
          </linearGradient>
          <radialGradient id="warmSpill" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#ff9a40" stopOpacity="0.22" />
            <stop offset="1" stopColor="#ff9a40" stopOpacity="0" />
          </radialGradient>
          <filter id="shaftBlur"><feGaussianBlur stdDeviation="40" /></filter>
          <filter id="bgBlur"><feGaussianBlur stdDeviation="16" /></filter>
          <filter id="fgBlur"><feGaussianBlur stdDeviation="30" /></filter>
        </defs>

        {/* ---- latar: dinding pendopo berukir, kabur (kedalaman) ---- */}
        <g transform={`translate(540 900) scale(${1 + (zoom - 1) * 0.35}) translate(-540 -900)`}>
          <rect x={-100} y={-100} width={1280} height={2200} fill="url(#bgW)" />
          <g filter="url(#bgBlur)">
            {/* panel ukiran */}
            {[180, 540, 900].map((x) => (
              <g key={x}>
                <rect x={x - 120} y={250} width={240} height={900} rx={20} fill="#5a2c14" />
                <rect x={x - 90} y={290} width={180} height={820} rx={14} fill="#3a1a0c" />
                {Array.from({ length: 6 }).map((_, k) => (
                  <circle key={k} cx={x} cy={360 + k * 130} r={38} fill="#7a4220" opacity={0.7} />
                ))}
              </g>
            ))}
            {/* tiang */}
            <rect x={-30} y={-100} width={170} height={2200} fill="#2a1008" />
            <rect x={950} y={-100} width={170} height={2200} fill="#341409" />
            <rect x={1000} y={-100} width={30} height={2200} fill="#a8582a" opacity={0.5} />
            <rect x={-100} y={1300} width={1280} height={800} fill="#2a1208" />
          </g>
          {/* lampu minyak (bokeh) */}
          <g style={{ mixBlendMode: "screen" }}>
            {[
              [860, 300, 170],
              [210, 520, 120],
              [930, 1050, 110],
            ].map(([x, y, r], i) => (
              <circle key={i} cx={x} cy={y} r={r * flick} fill="url(#lamp)" />
            ))}
            {Array.from({ length: 14 }).map((_, i) => {
              const r = 26 + rnd(i) * 60;
              const x = rnd(i + 20) * 1080 + Math.sin(f / 40 + i) * 10;
              const y = 150 + rnd(i + 40) * 1200 - f * 0.12 * (1 + rnd(i));
              return <circle key={i} cx={x} cy={y} r={r} fill="url(#bok2)" opacity={0.25 + 0.25 * Math.abs(Math.sin(f / 13 + i))} />;
            })}
          </g>
          {/* berkas cahaya dari kanan atas */}
          <polygon points="1080,0 1080,260 300,1500 80,1500 760,0" fill="url(#shaft)" opacity={0.55 + Math.sin(f / 20) * 0.08} filter="url(#shaftBlur)" style={{ mixBlendMode: "screen" }} />
        </g>

        {/* ---- tokoh ---- */}
        <g transform={`translate(540 960) scale(${zoom}) translate(-540 -880)`}>
          <g transform={`translate(0 ${breathe}) rotate(${tilt} 540 1150)`}>
            <Bust2 e={e} id="shot" full sway={sway} earA={earA} />
          </g>
        </g>

        {/* pantulan cahaya hangat ke sisi kanan tokoh */}
        <ellipse cx={1000} cy={480} rx={520} ry={800} fill="url(#warmSpill)" opacity={flick} style={{ mixBlendMode: "screen" }} />
        {/* isi dingin dari kiri (kontras warna) */}
        <rect x={0} y={0} width={1080} height={1920} fill="url(#coolL)" />
        <linearGradient id="coolL" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#3a2a7a" stopOpacity="0.28" />
          <stop offset="0.45" stopColor="#3a2a7a" stopOpacity="0" />
        </linearGradient>

        {/* ---- latar depan kabur (kedalaman) ---- */}
        <g filter="url(#fgBlur)" transform={`translate(${-f * 0.6} 0)`}>
          <path d="M-100 1500 Q120 1420 220 1700 Q260 1900 200 2100 L-100 2100Z" fill="#0a0403" opacity={0.85} />
        </g>
        {/* debu / bara */}
        {Array.from({ length: 30 }).map((_, i) => {
          const x = rnd(i + 3) * 1080 + Math.sin(f / 20 + i) * 20;
          const y = ((rnd(i + 7) * 1920 - f * (1 + rnd(i) * 1.6)) % 1920 + 1920) % 1920;
          return <circle key={i} cx={x} cy={y} r={1.6 + rnd(i + 11) * 3} fill="#ffd28a" opacity={0.45 + 0.4 * Math.sin(f / 6 + i)} />;
        })}

        <rect width={1080} height={1920} fill="#000" opacity={fade} />
      </svg>

      {/* tekstur gouache (noise frekuensi rendah) + kertas + grain + vignette */}
      <AbsoluteFill style={{ mixBlendMode: "soft-light", opacity: 0.35 }}>
        <svg width={1080} height={1920}>
          <filter id="gouache">
            <feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves={4} seed={9} />
            <feColorMatrix type="saturate" values="0" />
          </filter>
          <rect width={1080} height={1920} filter="url(#gouache)" />
        </svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.16 }}>
        <svg width={1080} height={1920}>
          <filter id="paper2">
            <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={3} seed={4} />
            <feColorMatrix type="saturate" values="0" />
          </filter>
          <rect width={1080} height={1920} filter="url(#paper2)" />
        </svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ opacity: 0.12, mixBlendMode: "overlay", overflow: "hidden" }}>
        <Img src={staticFile("grain.png")} style={{ position: "absolute", left: -((f * 137) % 400), top: -((f * 71) % 400), width: 2400, height: 2400, objectFit: "cover" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 52% 40%, transparent 50%, rgba(10,4,2,.65) 100%)" }} />
    </AbsoluteFill>
  );
};
