import "@fontsource/anton/400.css";
import "@fontsource/montserrat/300.css";
import "@fontsource/montserrat/600.css";
import "@fontsource/montserrat/800.css";
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  OffthreadVideo,
  Sequence,
  continueRender,
  delayRender,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
} from "remotion";
import data from "./ayla.json";

// Versi 4: gaya transisi dari 3 video referensi.
//  - flash putih di pergantian bagian (Porsche)
//  - whip, RGB glitch, warp, zoom blur, light burn (Ayla hitam)
//  - flash oranye, light leak ungu-cyan (Ayla merah)
//  - muncul dari hitam & gelap ke hitam di akhir
// Tiap transisi = efek "keluar" di akhir shot lama + efek "masuk" di awal shot baru,
// potongannya sendiri tepat di ketukan.

type Shot = { f: number; d: number; clip: string; in: string; rate: number; bw?: number; end?: number };
type Txt = { f: number; d: number; style: string; [k: string]: unknown };
const shots = data.shots as Shot[];
const texts = data.texts as unknown as Txt[];

const RED = "#E1001E";
const SANS = "Montserrat, Arial, sans-serif";
const DISPLAY = "Anton, Impact, sans-serif";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const outCubic = Easing.out(Easing.cubic);

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("400 60px Anton"),
      document.fonts.load("300 60px Montserrat"),
      document.fonts.load("600 60px Montserrat"),
      document.fonts.load("800 60px Montserrat"),
    ]).then(() => continueRender(h));
  }, [h]);
};

// Panjang efek (frame) di sisi keluar / masuk untuk tiap jenis transisi
const LEN: Record<string, [number, number]> = {
  fadein: [0, 40],
  flash: [3, 16],
  whip: [6, 7],
  whiprgb: [6, 9],
  rgb: [5, 9],
  zoom: [7, 8],
  warp: [8, 9],
  burn: [14, 12],
  colorflash: [10, 14],
  leak: [9, 12],
};

type Fx = {
  hb: number; // blur horizontal
  vb: number; // blur vertikal
  disp: number; // displacement (glitch / warp)
  dispKind: "slice" | "warp";
  rgb: number; // geser kanal warna
  scale: number;
  tx: number; // geser X (% lebar)
  rot: number;
  bright: number;
  sat: number;
  hue: number;
  overlays: React.ReactNode[];
};

const ease2 = (x: number) => x * x;

// p: 1 tepat di potongan, 0 di ujung efek
function applyFx(fx: Fx, kind: string, side: "in" | "out", p: number, frame: number, dir: number) {
  const q = ease2(p);
  const key = `${kind}-${side}`;
  switch (kind) {
    case "fadein":
      fx.overlays.push(<AbsoluteFill key={key} style={{ background: "#000", opacity: Easing.in(Easing.quad)(p) }} />);
      break;
    case "flash": {
      const o = side === "out" ? q : Math.pow(p, 1.6);
      fx.bright += 0.35 * p;
      fx.overlays.push(<AbsoluteFill key={key} style={{ background: "#fff", opacity: o }} />);
      break;
    }
    case "whip":
    case "whiprgb":
      fx.hb += 70 * q;
      fx.vb += 4 * q;
      fx.scale += 0.25 * q;
      fx.tx += (side === "out" ? -1 : 1) * dir * 9 * q;
      fx.rot += (side === "out" ? -1 : 1) * dir * 2 * q;
      if (kind === "whiprgb") {
        fx.rgb += 34 * q;
        fx.disp += 160 * q;
        fx.dispKind = "slice";
      }
      break;
    case "rgb":
      fx.rgb += 40 * q;
      fx.disp += 220 * q * (0.6 + 0.4 * random(`g${frame}`));
      fx.dispKind = "slice";
      fx.bright += 0.15 * q;
      fx.sat += 0.4 * q;
      fx.hb += 6 * q;
      break;
    case "zoom":
      fx.scale += (side === "out" ? 0.45 : 0.35) * q;
      fx.hb += 26 * q;
      fx.vb += 26 * q;
      fx.bright += 0.25 * q;
      fx.rgb += 12 * q;
      break;
    case "warp":
      fx.disp += 260 * q;
      fx.dispKind = "warp";
      fx.hb += 8 * q;
      fx.vb += 8 * q;
      fx.scale += 0.12 * q;
      break;
    case "burn": {
      // terbakar cahaya: makin terang kebiruan lalu putih
      fx.bright += (side === "out" ? 2.2 : 1.4) * q;
      fx.sat -= 0.5 * q;
      fx.hb += 4 * q;
      fx.vb += 4 * q;
      fx.overlays.push(
        <AbsoluteFill key={key + "b"} style={{ background: "#7fd0ff", mixBlendMode: "screen", opacity: 0.55 * p }} />,
        <AbsoluteFill key={key + "w"} style={{ background: "#fff", opacity: side === "out" ? Math.pow(p, 3) : Math.pow(p, 1.5) }} />,
      );
      break;
    }
    case "colorflash": {
      const w = side === "out" ? Math.max(0, (p - 0.65) / 0.35) : Math.max(0, (p - 0.6) / 0.4);
      fx.bright += 0.3 * p;
      fx.overlays.push(
        <AbsoluteFill key={key + "o"} style={{ background: "#ff7a10", mixBlendMode: "screen", opacity: 0.85 * Math.sqrt(p) }} />,
        <AbsoluteFill key={key + "w"} style={{ background: "#fff6e0", opacity: Math.pow(w, 1.3) }} />,
      );
      break;
    }
    case "leak": {
      // light leak ungu -> cyan -> magenta, berkedip
      const flick = 0.75 + 0.25 * random(`l${frame}`);
      const t = side === "out" ? 1 - p : 1 + (1 - p); // 0..2 sepanjang transisi
      const hue = interpolate(t, [0, 1, 2], [0, 70, 150], clamp);
      fx.bright += 0.5 * p * flick;
      fx.sat -= 0.3 * p;
      fx.overlays.push(
        <AbsoluteFill
          key={key}
          style={{
            background:
              "radial-gradient(120% 70% at 20% 30%, rgba(170,90,255,1), rgba(80,230,255,0.9) 45%, rgba(255,80,200,0.85) 80%)",
            filter: `hue-rotate(${hue}deg)`,
            mixBlendMode: "screen",
            opacity: Math.min(1, 1.1 * p * flick),
          }}
        />,
      );
      break;
    }
  }
}

const Filter: React.FC<{ id: string; fx: Fx; seed: number }> = ({ id, fx, seed }) => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <defs>
      <filter id={id} x="-5%" y="-5%" width="110%" height="110%" colorInterpolationFilters="sRGB">
        <feGaussianBlur in="SourceGraphic" stdDeviation={`${fx.hb.toFixed(2)} ${fx.vb.toFixed(2)}`} edgeMode="duplicate" result="bl" />
        {fx.disp > 0.5 ? (
          <>
            <feTurbulence
              type="fractalNoise"
              baseFrequency={fx.dispKind === "slice" ? "0.0001 0.035" : "0.004 0.009"}
              numOctaves={fx.dispKind === "slice" ? 1 : 2}
              seed={seed}
              result="n0"
            />
            <feColorMatrix
              in="n0"
              type="matrix"
              values={
                fx.dispKind === "slice"
                  ? "1 0 0 0 0  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 1"
                  : "1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0 1"
              }
              result="n"
            />
            <feDisplacementMap in="bl" in2="n" scale={fx.disp} xChannelSelector="R" yChannelSelector="G" result="d" />
          </>
        ) : (
          <feOffset in="bl" dx={0} dy={0} result="d" />
        )}
        {fx.rgb > 0.5 ? (
          <>
            <feColorMatrix in="d" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r" />
            <feOffset in="r" dx={fx.rgb} dy={0} result="r2" />
            <feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 0 0 0  0 0 0 1 0" result="g" />
            <feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 1 0 0  0 0 0 1 0" result="b" />
            <feOffset in="b" dx={-fx.rgb} dy={0} result="b2" />
            <feBlend in="r2" in2="g" mode="screen" result="rg" />
            <feBlend in="rg" in2="b2" mode="screen" />
          </>
        ) : null}
      </filter>
    </defs>
  </svg>
);

const ShotView: React.FC<{ s: Shot; i: number; next?: Shot }> = ({ s, i, next }) => {
  const f = useCurrentFrame(); // 0 = potongan masuk
  const dir = i % 2 === 0 ? 1 : -1;
  const fx: Fx = { hb: 0, vb: 0, disp: 0, dispKind: "slice", rgb: 0, scale: 1, tx: 0, rot: 0, bright: 1, sat: 1, hue: 0, overlays: [] };

  const [, inLen] = LEN[s.in] ?? [0, 0];
  if (inLen > 0 && f < inLen) applyFx(fx, s.in, "in", 1 - f / inLen, f + s.f, dir);
  if (next) {
    const [outLen] = LEN[next.in] ?? [0, 0];
    const left = s.d - f; // frame tersisa sampai potongan berikutnya
    if (outLen > 0 && left <= outLen) applyFx(fx, next.in, "out", 1 - (left - 1) / outLen, f + s.f, -dir);
  }

  // dorong pelan sepanjang shot supaya tidak diam
  const push = interpolate(f, [0, s.d], [1.0, 1.05], clamp);
  const grade = s.bw
    ? `saturate(${(0.55 * fx.sat).toFixed(3)}) contrast(1.12) brightness(${(0.98 * fx.bright).toFixed(3)})`
    : `saturate(${(1.12 * fx.sat).toFixed(3)}) contrast(1.06) brightness(${(1.02 * fx.bright).toFixed(3)}) sepia(0.06)`;
  const needSvg = fx.hb + fx.vb > 0.3 || fx.disp > 0.5 || fx.rgb > 0.5;
  const fid = `fx${i}`;
  const endBlur = s.end ? interpolate(f, [0, 40], [0, 14], clamp) : 0;
  const endDim = s.end ? interpolate(f, [0, 40], [0, 0.5], clamp) : 0;

  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      {needSvg ? <Filter id={fid} fx={fx} seed={(f + s.f) % 97} /> : null}
      <AbsoluteFill
        style={{
          transform: `translateX(${fx.tx}%) rotate(${fx.rot}deg) scale(${(fx.scale * push).toFixed(4)})`,
          filter: `${needSvg ? `url(#${fid}) ` : ""}${grade}${endBlur > 0 ? ` blur(${endBlur}px)` : ""}`,
        }}
      >
        <OffthreadVideo
          src={staticFile(`clips/${s.clip}.mp4`)}
          playbackRate={s.rate}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </AbsoluteFill>
      {/* vignette halus */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)" }} />
      {endDim > 0 ? <AbsoluteFill style={{ background: "#000", opacity: endDim }} /> : null}
      {fx.overlays}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ teks
const shadow = "0 4px 30px rgba(0,0,0,0.55), 0 2px 6px rgba(0,0,0,0.5)";

const inOut = (f: number, d: number, a = 12, b = 10) =>
  Math.min(interpolate(f, [0, a], [0, 1], { ...clamp, easing: outCubic }), interpolate(f, [d - b, d], [1, 0], clamp));

const Title: React.FC<{ t: Txt }> = ({ t }) => {
  const f = useCurrentFrame();
  const o = inOut(f, t.d, 14, 12);
  const rise = interpolate(f, [0, 18], [40, 0], { ...clamp, easing: outCubic });
  const sp = interpolate(f, [0, t.d], [40, 18], clamp);
  const exitBlur = interpolate(f, [t.d - 12, t.d], [0, 18], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center", top: 300, height: 700, opacity: o, filter: `blur(${exitBlur}px)` }}>
      <div style={{ transform: `translateY(${rise}px)`, textAlign: "center", color: "#fff", textShadow: shadow }}>
        <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 46, letterSpacing: sp * 0.6 }}>{t.top as string}</div>
        <div style={{ fontFamily: DISPLAY, fontSize: 300, lineHeight: 1, letterSpacing: sp, marginTop: 10 }}>{t.main as string}</div>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 22, marginTop: 18 }}>
          <div style={{ width: interpolate(f, [8, 30], [0, 90], clamp), height: 5, background: RED }} />
          <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 40, letterSpacing: 14 }}>{t.sub as string}</div>
          <div style={{ width: interpolate(f, [8, 30], [0, 90], clamp), height: 5, background: RED }} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Spec: React.FC<{ t: Txt }> = ({ t }) => {
  const f = useCurrentFrame();
  const o = inOut(f, t.d, 10, 10);
  const reveal = interpolate(f, [2, 18], [0, 100], { ...clamp, easing: outCubic });
  const reveal2 = interpolate(f, [8, 24], [0, 100], { ...clamp, easing: outCubic });
  const exitX = interpolate(f, [t.d - 10, t.d], [0, -60], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center", top: 330, opacity: o, transform: `translateX(${exitX}px)` }}>
      <div style={{ textAlign: "center", color: "#fff", textShadow: shadow }}>
        <div style={{ clipPath: `inset(0 ${100 - reveal}% 0 0)`, fontFamily: SANS, fontWeight: 800, fontSize: 92, letterSpacing: 2 }}>
          {t.a as string}
        </div>
        <div style={{ clipPath: `inset(0 0 0 ${100 - reveal2}%)`, fontFamily: SANS, fontWeight: 600, fontSize: 58, letterSpacing: 5, marginTop: 6 }}>
          {t.b as string}
        </div>
        <div style={{ margin: "22px auto 0", width: `${reveal * 2.2}px`, height: 5, background: RED }} />
      </div>
    </AbsoluteFill>
  );
};

const End: React.FC<{ t: Txt }> = ({ t }) => {
  const f = useCurrentFrame();
  const a = interpolate(f, [4, 22], [0, 1], { ...clamp, easing: outCubic });
  const b = interpolate(f, [14, 32], [0, 1], { ...clamp, easing: outCubic });
  const c = interpolate(f, [28, 44], [0, 1], { ...clamp, easing: outCubic });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", color: "#fff", textShadow: shadow }}>
      <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 52, letterSpacing: interpolate(a, [0, 1], [40, 18]), opacity: a }}>
        {t.top as string}
      </div>
      <div
        style={{
          fontFamily: DISPLAY,
          fontSize: 340,
          lineHeight: 1,
          marginTop: 8,
          opacity: b,
          transform: `scale(${interpolate(b, [0, 1], [1.25, 1])})`,
          filter: `blur(${interpolate(b, [0, 1], [16, 0])}px)`,
        }}
      >
        {t.main as string}
      </div>
      <div style={{ width: 120 * b, height: 6, background: RED, margin: "26px 0 34px" }} />
      <div
        style={{
          opacity: c,
          transform: `translateY(${interpolate(c, [0, 1], [30, 0])}px)`,
          fontFamily: SANS,
          fontWeight: 600,
          fontSize: 38,
          padding: "20px 38px",
          border: "3px solid rgba(255,255,255,0.9)",
          borderRadius: 60,
          textShadow: "none",
          background: "rgba(0,0,0,0.25)",
        }}
      >
        {t.cta as string}
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ root
export const AylaShowroom: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const total = data.durationInFrames;
  const fadeOut = interpolate(frame, [total - 30, total - 1], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {shots.map((s, i) => (
        <Sequence key={i} from={s.f} durationInFrames={s.d}>
          <ShotView s={s} i={i} next={shots[i + 1]} />
        </Sequence>
      ))}
      {texts.map((t, i) => (
        <Sequence key={`t${i}`} from={t.f} durationInFrames={t.d}>
          {t.style === "title" ? <Title t={t} /> : t.style === "spec" ? <Spec t={t} /> : <End t={t} />}
        </Sequence>
      ))}
      <AbsoluteFill style={{ background: "#000", opacity: fadeOut }} />
      <Audio src={staticFile(data.music)} />
    </AbsoluteFill>
  );
};
