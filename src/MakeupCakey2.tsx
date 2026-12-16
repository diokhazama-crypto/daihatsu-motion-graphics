// Versi 2 "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?" — dibuat ulang dari data TikTok Studio (hook kuat, ±42 dtk)
// Timeline: src/cakey2.json (scripts/build_cakey2.py). Audio: public/cakey2_audio.wav (make_edu_audio.py src/cakey2.json)
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import data from "./cakey2.json";
import { E, K, SANS, Spark, ip, rnd, spr } from "./cakey/kit";
import { Found, Hook, Salah, Sebab } from "./cakey2/scenesA";
import { Cara, Cta, Lembap, Produk, Tint } from "./cakey2/scenesB";

type Scene = { id: string; s: number; e: number; in: string };
type Cap = { s: number; e: number; w: { w: string; s: number; x: number }[] };
const scenes = data.scenes as Scene[];
const caps = data.captions as Cap[];

const SCENE: Record<string, React.FC<{ t: number }>> = {
  hook: Hook, found: Found, salah: Salah, sebab: Sebab,
  lembap: Lembap, tint: Tint, produk: Produk, cara: Cara, cta: Cta,
};

// [atas, bawah, warna doodle]
const MOOD: Record<string, [string, string, string]> = {
  hook: ["#FFE6EF", "#FFF4E6", K.pink],
  found: ["#FFF0DD", "#FFE2D2", K.orange],
  salah: ["#FFE07A", "#FF9F45", K.pink],
  banyak: ["#E2F0FF", "#F3F8FF", K.blue],
  sebab: ["#FFE3EE", "#FFF3F8", K.pink],
  analogi: ["#DDF8F1", "#F0FCF8", K.teal],
  lembap: ["#DFF5FF", "#EFFFF9", K.teal],
  tint: ["#EEE6FF", "#FFF0F7", K.purple],
  produk: ["#FFE6F0", "#FFF7E8", K.pink],
  cara: ["#FFF1D6", "#FFE7EC", K.orange],
  kopi: ["#E3FAF2", "#FFF2E3", K.teal],
  cta: ["#FFE1EE", "#E7F9F3", K.pink],
};

const CHAPTERS: [string, string][] = [
  ["MASALAH", "hook"],
  ["KESALAHAN", "found"],
  ["PENYEBAB", "sebab"],
  ["SOLUSI", "lembap"],
  ["CARA PAKAI", "cara"],
  ["KAMU?", "cta"],
];
const CH = CHAPTERS.map(([n, id]) => [n, scenes.find((s) => s.id === id)!.s] as [string, number]);

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all(
      ["500", "600", "700", "800", "900"].map((w) => document.fonts.load(`${w} 60px Montserrat`)).concat([
        document.fonts.load("italic 700 60px 'Playfair Display'"),
      ]),
    ).then(() => continueRender(h));
  }, [h]);
};

// ------------------------------------------------------------------ latar per adegan (opak)
const DOODLE = ["spark", "ring", "plus", "dot", "squig"];
const SceneBg: React.FC<{ id: string; t: number }> = ({ id, t }) => {
  const [a, b, c] = MOOD[id];
  return (
    <AbsoluteFill style={{ background: `linear-gradient(165deg, ${a}, ${b})` }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${30 + Math.sin(t * 0.4) * 15}% 30%, rgba(255,255,255,0.8), transparent 45%)` }} />
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 16 }, (_, i) => {
          const kind = DOODLE[i % DOODLE.length];
          const x = rnd(`dx${i}`) * 1080;
          const y = ((rnd(`dy${i}`) * 2100 - t * (14 + rnd(`dv${i}`) * 20)) % 2100 + 2100) % 2100 - 90;
          const r = t * (20 + rnd(`dr${i}`) * 40) * (i % 2 ? 1 : -1);
          const s = 0.7 + rnd(`ds${i}`) * 0.9;
          const o = 0.22 + rnd(`do${i}`) * 0.2;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`} opacity={o}>
              {kind === "spark" ? <Spark s={1.1} c={c} /> : null}
              {kind === "ring" ? <circle r={18} fill="none" stroke={c} strokeWidth={6} /> : null}
              {kind === "plus" ? <path d="M-16 0 H16 M0 -16 V16" stroke={c} strokeWidth={7} strokeLinecap="round" /> : null}
              {kind === "dot" ? <circle r={10} fill={c} /> : null}
              {kind === "squig" ? <path d="M-30 0 q7.5 -14 15 0 t15 0 t15 0 t15 0" fill="none" stroke={c} strokeWidth={6} strokeLinecap="round" /> : null}
            </g>
          );
        })}
      </svg>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ transisi mewah
const PRE = 0.32;
const POST = 0.28;
const LEAD: Record<string, [string, string]> = {
  iris: [K.yellow, K.pink],
  stripes: [K.blue, K.yellow],
  liquid: [K.mint, K.teal],
};

const clipFor = (type: string, q: number, t: number) => {
  if (type === "iris") return `circle(${q * 1250}px at 540px 900px)`;
  if (type === "stripes") {
    const e = -500 + q * 2100;
    return `polygon(0 0, ${e + 500}px 0, ${e}px 1920px, 0 1920px)`;
  }
  // liquid: tepi atas bergelombang naik dari bawah
  const y0 = 2080 - q * 2300;
  let d = `M0 1920 L0 ${y0.toFixed(0)}`;
  for (let i = 0; i <= 12; i++) {
    const x = i * 90;
    d += ` L${x} ${(y0 + Math.sin(i * 0.9 + t * 9) * 45 * Math.sin(q * Math.PI)).toFixed(0)}`;
  }
  d += " L1080 1920 Z";
  return `path('${d}')`;
};

const SceneWrap: React.FC<{ sc: Scene; next?: Scene; t: number; children: React.ReactNode }> = ({ sc, next, t, children }) => {
  const hard = sc.in === "cut" || sc.in === "none";
  const nIn = next?.in;
  const nHard = !next || nIn === "cut";
  if (t < (hard ? sc.s : sc.s - PRE)) return null;
  if (t > (nHard ? sc.e : sc.e + POST)) return null;

  const masked = sc.in in LEAD;
  const q = (d: number) => ip(t, [sc.s - PRE + d, sc.s + POST - 0.1 + d], [0, 1], Easing5);
  let style: React.CSSProperties = {};
  let tf = "";
  let blur = 0;
  let op = 1;
  // masuk
  if (sc.in === "zoom") {
    const p = ip(t, [sc.s - PRE, sc.s + POST], [0, 1], E.io);
    tf += ` scale(${1.35 - 0.35 * p})`;
    blur += (1 - p) * 14;
    op *= p;
  } else if (sc.in === "slide") {
    const p = ip(t, [sc.s - PRE, sc.s + POST], [0, 1], E.back);
    tf += ` translateX(${(1 - p) * 1080}px) rotate(${(1 - p) * 6}deg)`;
    blur += Math.max(0, 1 - p) * 10;
  } else if (sc.in === "flip") {
    const p = ip(t, [sc.s, sc.s + POST], [0, 1], E.out);
    if (t < sc.s) return null;
    tf += ` perspective(1800px) rotateY(${(1 - p) * 90}deg)`;
  }
  // keluar (mengikuti transisi adegan berikut)
  if (next && !nHard) {
    if (nIn === "zoom") {
      const p = ip(t, [sc.e - PRE, sc.e + POST], [0, 1], E.io);
      tf += ` scale(${1 + 0.25 * p})`;
      op *= 1 - p;
      blur += p * 14;
    } else if (nIn === "slide") {
      const p = ip(t, [sc.e - PRE, sc.e + POST], [0, 1], E.io);
      tf += ` translateX(${-p * 500}px) scale(${1 - 0.1 * p})`;
      style.filter = `brightness(${1 - 0.25 * p})`;
    } else if (nIn === "flip") {
      const p = ip(t, [sc.e - PRE, sc.e], [0, 1], E.in);
      if (t > sc.e) return null;
      tf += ` perspective(1800px) rotateY(${-p * 90}deg)`;
    } else if (nIn && nIn in LEAD) {
      const p = ip(t, [sc.e - PRE, sc.e + POST], [0, 1], E.io);
      tf += ` scale(${1 - 0.08 * p})`;
    }
  }
  if (blur > 0.3) style.filter = `${style.filter ?? ""} blur(${blur}px)`;
  const body = (
    <AbsoluteFill style={{ ...style, transform: tf || undefined, opacity: op }}>
      <SceneBg id={sc.id} t={t} />
      {children}
    </AbsoluteFill>
  );
  if (!masked || t > sc.s + POST + 0.2) return body;
  const [c1, c2] = LEAD[sc.in];
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: c1, clipPath: clipFor(sc.in, q(0), t) }} />
      <AbsoluteFill style={{ background: c2, clipPath: clipFor(sc.in, q(0.07), t) }} />
      <AbsoluteFill style={{ background: K.white, clipPath: clipFor(sc.in, q(0.12), t) }} />
      <AbsoluteFill style={{ clipPath: clipFor(sc.in, q(0.16), t) }}>{body}</AbsoluteFill>
    </AbsoluteFill>
  );
};
const Easing5 = E.io;

/** kilau bintang di setiap titik transisi */
const TransSparkle: React.FC<{ t: number }> = ({ t }) => {
  const sc = scenes.find((s, i) => i > 0 && s.in !== "cut" && Math.abs(t - s.s) < 0.55);
  if (!sc) return null;
  const a = (t - sc.s + 0.2) / 0.75;
  if (a < 0 || a > 1) return null;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: 12 }, (_, i) => {
        const ang = (i / 12) * Math.PI * 2 + rnd(`ts${sc.id}${i}`);
        const d = 120 + a * (500 + rnd(`tv${i}`) * 300);
        return (
          <g key={i} transform={`translate(${540 + Math.cos(ang) * d} ${900 + Math.sin(ang) * d}) rotate(${a * 180}) scale(${(1 - a) * 1.3})`}>
            <Spark c={i % 3 === 0 ? K.white : i % 3 === 1 ? K.yellow : K.pink} />
          </g>
        );
      })}
    </svg>
  );
};

// ------------------------------------------------------------------ HUD
const Hud: React.FC<{ t: number }> = ({ t }) => {
  let cur = 0;
  CH.forEach(([, s], i) => {
    if (t >= s) cur = i;
  });
  const X0 = 72, X1 = 1008, G = 8;
  const sw = (X1 - X0 - G * (CH.length - 1)) / CH.length;
  const chg = cur === 0 ? 1 : spr(t, CH[cur][1], 12, 200);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: X0, top: 150, fontFamily: SANS, fontWeight: 900, fontSize: 24, letterSpacing: 3, color: K.ink }}>
        MAKEUP 101 · <span style={{ color: K.pink }}>ANTI CAKEY</span>
      </div>
      <div
        style={{
          position: "absolute", right: 1080 - X1, top: 142, fontFamily: SANS, fontWeight: 900, fontSize: 24, letterSpacing: 2, color: K.white,
          background: K.ink, borderRadius: 20, padding: "5px 16px", transform: `scale(${0.7 + chg * 0.3}) rotate(${(1 - chg) * 8}deg)`,
        }}
      >
        {String(cur + 1).padStart(2, "0")} {CH[cur][0]}
      </div>
      {CH.map(([, s], i) => {
        const e = i + 1 < CH.length ? CH[i + 1][1] : data.end;
        const p = Math.max(0, Math.min(1, (t - s) / (e - s)));
        return (
          <div key={i} style={{ position: "absolute", left: X0 + i * (sw + G), top: 198, width: sw, height: 10, borderRadius: 5, background: "rgba(43,29,58,0.12)", overflow: "hidden" }}>
            <div style={{ width: `${p * 100}%`, height: "100%", background: i === cur ? K.pink : K.ink, borderRadius: 5 }} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ caption
const OUT = "3px 3px 0 #fff, -3px 3px 0 #fff, 3px -3px 0 #fff, -3px -3px 0 #fff, 0 4px 0 #fff, 0 -4px 0 #fff, 4px 0 0 #fff, -4px 0 0 #fff, 0 10px 20px rgba(107,58,90,0.25)";
const Captions: React.FC<{ t: number; hide: boolean }> = ({ t, hide }) => {
  const cap = caps.find((c) => t >= c.s - 0.08 && t < c.e);
  if (!cap || hide) return null;
  const inP = spr(t, cap.s - 0.08, 13, 220);
  const outP = ip(t, [cap.e - 0.08, cap.e], [1, 0]);
  let ai = -1;
  cap.w.forEach((w, i) => {
    if (t >= w.s - 0.04) ai = i;
  });
  return (
    <div
      style={{
        position: "absolute", left: 50, right: 130, top: 1310, display: "flex", flexWrap: "wrap", justifyContent: "center",
        gap: "4px 12px", opacity: outP * Math.min(1, inP * 1.5), transform: `translateY(${(1 - inP) * 34}px) scale(${0.9 + 0.1 * inP})`,
      }}
    >
      {cap.w.map((w, i) => {
        const on = i === ai;
        const said = i <= ai;
        const p = spr(t, w.s - 0.04, 11, 260);
        const lit = on && p > 0.3;
        return (
          <span
            key={i}
            style={{
              position: "relative", display: "inline-block", fontFamily: SANS, fontWeight: 900, fontSize: 64, lineHeight: 1.25, padding: "0 12px",
              color: lit ? K.white : w.x && said ? K.pink : K.ink, opacity: said ? 1 : 0.45,
              transform: `scale(${said ? 0.88 + 0.12 * p + (on ? 0.05 : 0) : 0.92}) rotate(${on ? -2 : 0}deg)`,
              textShadow: lit ? "none" : OUT,
            }}
          >
            {on ? (
              <span
                style={{
                  position: "absolute", inset: "6px 0 4px 0", borderRadius: 18, background: w.x ? K.pink : K.ink, zIndex: -1,
                  border: `4px solid ${K.ink}`, boxShadow: `0 6px 0 ${K.ink}`, transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 3),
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

// ------------------------------------------------------------------ kamera: punch zoom + guncangan di momen kunci
const EVX = data.ev as Record<string, number>;
const HITS: [number, number, number][] = [
  [0, 0.07, 12],
  [EVX.retak, 0.025, 7],
  [EVX.topeng, 0.06, 14],
  [EVX.salah - 0.03, 0.05, 0],
  [EVX.open1, 0.015, 4],
  [EVX.open2, 0.02, 5],
  [EVX.open3, 0.045, 11],
  [EVX.coverage2 + 0.35, 0.04, 9],
];
const cam = (t: number) => {
  let z = 1, dx = 0, dy = 0, rot = 0;
  for (const [t0, amp, sh] of HITS) {
    const a = t - t0;
    if (a < 0 || a > 0.7) continue;
    const k = Math.exp(-a * 8);
    z += amp * k;
    dx += Math.sin(a * 72) * sh * k;
    dy += Math.cos(a * 57) * sh * 0.6 * k;
    rot += Math.sin(a * 40) * sh * 0.04 * k;
  }
  return `translate(${dx}px, ${dy}px) scale(${z}) rotate(${rot}deg)`;
};

const Vignette: React.FC<{ t: number }> = ({ t }) => {
  const end = ip(t, [EVX.coverage2 + 0.35, EVX.coverage2 + 0.4, EVX.coverage2 + 0.7], [0, 0.6, 0]);
  return (
    <>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 58%, rgba(107,58,90,0.16) 100%)" }} />
      {end > 0 ? <AbsoluteFill style={{ background: "#fff", opacity: end }} /> : null}
    </>
  );
};

const Grain: React.FC = () => {
  const { fps } = useVideoConfig();
  const g = Math.floor((useCurrentFrame() * 30) / fps); // butiran tetap 30x/dtk
  return (
    <AbsoluteFill
      style={{
        backgroundImage: `url(${staticFile("grain.png")})`,
        backgroundPosition: `${Math.floor(random(`cgx${g}`) * 512)}px ${Math.floor(random(`cgy${g}`) * 512)}px`,
        opacity: 0.05, mixBlendMode: "soft-light",
      }}
    />
  );
};

export const MakeupCakey2: React.FC = () => {
  useFonts();
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const curId = [...scenes].reverse().find((s) => t >= s.s)?.id;
  return (
    <AbsoluteFill style={{ background: K.cream, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: cam(t) }}>
        {scenes.map((sc, i) => {
          const S = SCENE[sc.id];
          return (
            <SceneWrap key={sc.id} sc={sc} next={scenes[i + 1]} t={t}>
              <S t={t} />
            </SceneWrap>
          );
        })}
      </AbsoluteFill>
      <TransSparkle t={t} />
      <Vignette t={t} />
      <Hud t={t} />
      <Captions t={t} hide={curId === "salah"} />
      <Grain />
      <Audio src={staticFile("cakey2_audio.wav")} />
    </AbsoluteFill>
  );
};
