// Video edukasi TikTok: "Eksfoliasi yang benar" (9:16, 60 fps)
// Timeline & caption: src/edu.json (scripts/build_edu.py). Audio: public/edu_audio.wav (scripts/make_edu_audio.py)
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  continueRender,
  delayRender,
  interpolateColors,
  random,
  staticFile,
  useCurrentFrame,
} from "remotion";
import data from "./edu.json";
import { C, E, FPS, SANS, ip, rnd, spr } from "./edu/kit";
import { Barrier, Dead, Hook, Lupa, Renew, Salah, Scrub } from "./edu/scenes1";
import { Aha, Bha, Cta, Langkah, Lantai, Pemula, Pha, Produk, Solusi } from "./edu/scenes2";

type Scene = { id: string; s: number; e: number; in: string };
type Cap = { s: number; e: number; w: { w: string; s: number; x: number }[] };
const scenes = data.scenes as Scene[];
const caps = data.captions as Cap[];

const SCENE: Record<string, React.FC<{ t: number }>> = {
  hook: Hook, lupa: Lupa, renew: Renew, dead: Dead, scrub: Scrub, salah: Salah, barrier: Barrier,
  solusi: Solusi, aha: Aha, bha: Bha, pha: Pha, produk: Produk, pemula: Pemula, langkah: Langkah,
  lantai: Lantai, cta: Cta,
};

// warna suasana per adegan: [atas, bawah, cahaya]
const MOOD: Record<string, [string, string, string]> = {
  hook: ["#2A1626", "#140C18", "#FF9A7A"],
  lupa: ["#231A35", "#120D1C", "#F7D58B"],
  renew: ["#2A1A36", "#130E1E", "#FF7E95"],
  dead: ["#24212B", "#121016", "#9A92A6"],
  scrub: ["#2C1828", "#140C16", "#FF7E95"],
  salah: ["#4A0B16", "#1A0308", "#FF3B4E"],
  barrier: ["#34121D", "#16080D", "#FF5A6E"],
  solusi: ["#10272C", "#081316", "#7FE3CF"],
  aha: ["#30201E", "#150E0E", "#FFB49A"],
  bha: ["#10292B", "#081415", "#7FE3CF"],
  pha: ["#211C3C", "#0E0C1C", "#B9A7FF"],
  produk: ["#33261A", "#140E09", "#F7D58B"],
  pemula: ["#2A1D2E", "#120D16", "#FFB49A"],
  langkah: ["#14262F", "#091216", "#7FE3CF"],
  lantai: ["#28192F", "#110B16", "#FF7E95"],
  cta: ["#341A33", "#150A15", "#FF7E95"],
};

const CHAPTERS: [string, number][] = [
  ["MASALAH", 0],
  ["KESALAHAN", scenes.find((s) => s.id === "scrub")!.s],
  ["SOLUSI", scenes.find((s) => s.id === "solusi")!.s],
  ["CARA PAKAI", scenes.find((s) => s.id === "pemula")!.s],
  ["KAMU?", scenes.find((s) => s.id === "cta")!.s],
];

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("500 60px Montserrat"),
      document.fonts.load("700 60px Montserrat"),
      document.fonts.load("800 60px Montserrat"),
      document.fonts.load("900 60px Montserrat"),
      document.fonts.load("italic 600 60px 'Playfair Display'"),
      document.fonts.load("italic 700 60px 'Playfair Display'"),
    ]).then(() => continueRender(h));
  }, [h]);
};

// ------------------------------------------------------------------ latar
const Background: React.FC<{ t: number }> = ({ t }) => {
  const keys: number[] = [];
  const top: string[] = [];
  const bot: string[] = [];
  const glo: string[] = [];
  scenes.forEach((s, i) => {
    const a = i === 0 ? 0 : s.s - 0.15;
    keys.push(a, a + 0.45);
    const m = MOOD[s.id];
    const prev = MOOD[scenes[Math.max(0, i - 1)].id];
    top.push(prev[0], m[0]);
    bot.push(prev[1], m[1]);
    glo.push(prev[2], m[2]);
  });
  const c1 = interpolateColors(t, keys, top);
  const c2 = interpolateColors(t, keys, bot);
  const g = interpolateColors(t, keys, glo);
  const bx = 50 + Math.sin(t * 0.35) * 25;
  const by = 40 + Math.cos(t * 0.27) * 12;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `linear-gradient(170deg, ${c1}, ${c2})` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${bx}% ${by}%, ${g}33, transparent 55%)` }} />
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${100 - bx}% ${85 - by / 3}%, ${g}22, transparent 45%)` }} />
      {/* bokeh */}
      {Array.from({ length: 20 }, (_, i) => {
        const r = 12 + rnd(`bkr${i}`) * 46;
        const x = rnd(`bkx${i}`) * 1080 + Math.sin(t * 0.3 + i) * 30;
        const y = ((rnd(`bky${i}`) * 2200 - t * (12 + rnd(`bks${i}`) * 25)) % 2200 + 2200) % 2200 - 140;
        const o = 0.08 + rnd(`bko${i}`) * 0.16;
        return (
          <div
            key={i}
            style={{
              position: "absolute", left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: "50%",
              background: `radial-gradient(circle, ${g}, transparent 70%)`, opacity: o,
            }}
          />
        );
      })}
      {/* garis grid halus ala explainer */}
      <AbsoluteFill
        style={{
          backgroundImage:
            "linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px)",
          backgroundSize: "60px 60px",
          backgroundPosition: `0 ${-t * 6}px`,
          maskImage: "radial-gradient(circle at 50% 45%, black, transparent 75%)",
          WebkitMaskImage: "radial-gradient(circle at 50% 45%, black, transparent 75%)",
        }}
      />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ transisi antar adegan
const OV = 0.22;
const SceneWrap: React.FC<{ sc: Scene; next?: Scene; t: number; children: React.ReactNode }> = ({ sc, next, t, children }) => {
  const hard = sc.in === "cut" || sc.in === "none";
  const nHard = !next || next.in === "cut";
  if (t < (hard ? sc.s : sc.s - OV)) return null;
  if (t > (nHard ? sc.e : sc.e + OV)) return null;
  const pi = hard ? 1 : ip(t, [sc.s - OV, sc.s + OV], [0, 1], E.io);
  const po = next && !nHard ? ip(t, [sc.e - OV, sc.e + OV], [0, 1], E.io) : 0;
  let tx = 0, sc_ = 1, op = 1, blur = 0, clip: string | undefined, bright = 1;
  switch (sc.in) {
    case "zoom": sc_ *= 1.25 - 0.25 * pi; op *= pi; blur += (1 - pi) * 16; break;
    case "push": tx += (1 - pi) * 1080; break;
    case "whip": tx += (1 - pi) * 1080; blur += Math.sin(pi * Math.PI) * 18; break;
    case "wipe": clip = `circle(${pi * 1350}px at 520px 860px)`; break;
  }
  switch (next?.in) {
    case "zoom": sc_ *= 1 + 0.35 * po; op *= 1 - po; blur += po * 16; break;
    case "push": tx -= po * 1080; break;
    case "whip": tx -= po * 1080; blur += Math.sin(po * Math.PI) * 18; break;
    case "wipe": sc_ *= 1 - 0.06 * po; bright = 1 - 0.5 * po; break;
  }
  return (
    <AbsoluteFill
      style={{
        transform: `translateX(${tx}px) scale(${sc_})`,
        opacity: op,
        filter: blur > 0.3 || bright < 1 ? `blur(${blur}px) brightness(${bright})` : undefined,
        clipPath: clip,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

const LightLeak: React.FC<{ t: number }> = ({ t }) => {
  let o = 0;
  let x = 50;
  scenes.forEach((s, i) => {
    if (i === 0 || s.in === "cut") return;
    const a = Math.abs(t - s.s);
    if (a < 0.35) {
      o = Math.max(o, (1 - a / 0.35) ** 2 * 0.32);
      x = i % 2 ? 20 + (t - s.s + 0.35) * 90 : 80 - (t - s.s + 0.35) * 90;
    }
  });
  if (o <= 0.005) return null;
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(ellipse 60% 45% at ${x}% 40%, rgba(255,214,190,1), rgba(255,140,120,0.4) 40%, transparent 70%)`,
        opacity: o,
        mixBlendMode: "screen",
      }}
    />
  );
};

// ------------------------------------------------------------------ HUD bab (progress)
const Hud: React.FC<{ t: number }> = ({ t }) => {
  const inP = ip(t, [0.1, 0.6], [0, 1]);
  let cur = 0;
  CHAPTERS.forEach(([, s], i) => {
    if (t >= s) cur = i;
  });
  const X0 = 72, X1 = 1008, G = 10;
  const sw = (X1 - X0 - G * (CHAPTERS.length - 1)) / CHAPTERS.length;
  const chg = spr(t, CHAPTERS[cur][1], 14, 180);
  return (
    <AbsoluteFill style={{ opacity: inP }}>
      <div style={{ position: "absolute", left: X0, top: 150, fontFamily: SANS, fontWeight: 800, fontSize: 24, letterSpacing: 4, color: C.cream, opacity: 0.75 }}>
        SKINCARE 101 · EKSFOLIASI
      </div>
      <div
        style={{
          position: "absolute", right: 1080 - X1, top: 146, fontFamily: SANS, fontWeight: 900, fontSize: 26, letterSpacing: 3,
          color: C.ink, background: C.peach, borderRadius: 20, padding: "4px 16px",
          transform: `translateY(${(1 - chg) * -14}px) scale(${0.8 + chg * 0.2})`, opacity: chg,
        }}
      >
        {String(cur + 1).padStart(2, "0")} {CHAPTERS[cur][0]}
      </div>
      {CHAPTERS.map(([, s], i) => {
        const e = i + 1 < CHAPTERS.length ? CHAPTERS[i + 1][1] : data.end;
        const p = Math.max(0, Math.min(1, (t - s) / (e - s)));
        return (
          <div key={i} style={{ position: "absolute", left: X0 + i * (sw + G), top: 200, width: sw, height: 8, borderRadius: 4, background: "rgba(255,255,255,0.18)", overflow: "hidden" }}>
            <div style={{ width: `${p * 100}%`, height: "100%", background: i === cur ? C.peach : C.cream, borderRadius: 4 }} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ caption karaoke
const Captions: React.FC<{ t: number; hide: boolean }> = ({ t, hide }) => {
  const cap = caps.find((c) => t >= c.s - 0.08 && t < c.e);
  if (!cap || hide) return null;
  const inP = spr(t, cap.s - 0.08, 15, 220);
  const outP = ip(t, [cap.e - 0.08, cap.e], [1, 0]);
  let ai = -1;
  cap.w.forEach((w, i) => {
    if (t >= w.s - 0.04) ai = i;
  });
  return (
    <div
      style={{
        position: "absolute", left: 60, right: 140, top: 1310, display: "flex", flexWrap: "wrap", justifyContent: "center",
        gap: "4px 14px", opacity: outP * Math.min(1, inP * 1.5), transform: `translateY(${(1 - inP) * 34}px)`,
      }}
    >
      {cap.w.map((w, i) => {
        const on = i === ai;
        const said = i <= ai;
        const p = spr(t, w.s - 0.04, 12, 280);
        const hl = w.x ? C.gold : C.peach;
        return (
          <span
            key={i}
            style={{
              position: "relative", display: "inline-block", fontFamily: SANS, fontWeight: 900, fontSize: 66, lineHeight: 1.25,
              color: on && p > 0.3 ? C.ink : w.x && said ? C.gold : C.cream,
              opacity: said ? 1 : 0.5,
              transform: `scale(${said ? 0.88 + 0.12 * p + (on ? 0.04 : 0) : 0.92})`,
              padding: "0 12px",
              textShadow: on && p > 0.3 ? "none" : "0 4px 0 rgba(0,0,0,0.35), 0 0 28px rgba(0,0,0,0.55)",
            }}
          >
            {on ? (
              <span
                style={{
                  position: "absolute", inset: "6px 0 4px 0", borderRadius: 18, background: hl, zIndex: -1,
                  transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 3), boxShadow: `0 10px 30px ${hl}66`,
                }}
              />
            ) : null}
            {w.w}
          </span>
        );
      })}
    </div>
  );
};

const Grain: React.FC = () => {
  const g = useCurrentFrame();
  const x = Math.floor(random(`gx${Math.floor(g / 2)}`) * 512);
  const y = Math.floor(random(`gy${Math.floor(g / 2)}`) * 512);
  return (
    <AbsoluteFill
      style={{ backgroundImage: `url(${staticFile("grain.png")})`, backgroundPosition: `${x}px ${y}px`, opacity: 0.06, mixBlendMode: "overlay" }}
    />
  );
};

// ------------------------------------------------------------------ utama
export const EduEksfoliasi: React.FC = () => {
  useFonts();
  const t = useCurrentFrame() / FPS;
  const curId = [...scenes].reverse().find((s) => t >= s.s)?.id;
  return (
    <AbsoluteFill style={{ background: C.ink, overflow: "hidden" }}>
      <Background t={t} />
      {scenes.map((sc, i) => {
        const S = SCENE[sc.id];
        return (
          <SceneWrap key={sc.id} sc={sc} next={scenes[i + 1]} t={t}>
            <S t={t} />
          </SceneWrap>
        );
      })}
      <LightLeak t={t} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,0.45))" }} />
      <Hud t={t} />
      <Captions t={t} hide={curId === "salah"} />
      <Grain />
      <Audio src={staticFile("edu_audio.wav")} />
    </AbsoluteFill>
  );
};
