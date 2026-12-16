// Versi INFOGRAFIS (sudut tajam, kertas+grid, callout) dari AcneFix — timeline sama (src/acne.json). Alur cakey v2 (hook frame 0, SALAH! ±7,6 dtk, kartu terkunci, polling), 60 fps, ±39 dtk
// Timeline: src/acne.json (scripts/build_acne.py). Audio: public/acne_audio.wav (make_edu_audio.py src/acne.json)
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import data from "./acne.json";
import { E, K, ip, spr } from "./cakey/kit";
import { I, MONO, HEAD, Paper } from "./acne2/kit";
import { Akibat, Hook, Pencet, Salah, Sebab } from "./acne2/scenesA";
import { Cara, Cta, Dokter } from "./acne2/scenesB";

type Scene = { id: string; s: number; e: number; in: string };
type Cap = { s: number; e: number; w: { w: string; s: number; x: number }[] };
const scenes = data.scenes as Scene[];
const caps = data.captions as Cap[];

const SCENE: Record<string, React.FC<{ t: number }>> = {
  hook: Hook, pencet: Pencet, salah: Salah, akibat: Akibat, sebab: Sebab,
  cara: Cara, dokter: Dokter, cta: Cta,
};

const CHAPTERS: [string, string][] = [
  ["MASALAH", "hook"],
  ["KEBIASAAN", "pencet"],
  ["AKIBAT", "akibat"],
  ["PENYEBAB", "sebab"],
  ["SOLUSI", "cara"],
  ["DOKTER", "dokter"],
  ["KAMU?", "cta"],
];
const CH = CHAPTERS.map(([n, id]) => [n, scenes.find((s) => s.id === id)!.s] as [string, number]);

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all(
      ["500", "700", "900"].map((w) => document.fonts.load(`${w} 60px Montserrat`)).concat([
        document.fonts.load("italic 700 60px 'Playfair Display'"), document.fonts.load("700 20px 'IBM Plex Mono'"), document.fonts.load("500 20px 'IBM Plex Mono'"),
      ]),
    ).then(() => continueRender(h));
  }, [h]);
};

const PAGE: Record<string, number> = { hook: 1, pencet: 2, salah: 3, akibat: 4, sebab: 5, cara: 6, dokter: 7, cta: 8 };
const TINT: Record<string, string> = { hook: I.coral, pencet: I.yel, salah: I.yel, akibat: I.coral, sebab: I.yel, cara: I.teal, dokter: I.coral, cta: I.yel };
const SceneBg: React.FC<{ id: string; t: number }> = ({ id, t }) => <Paper t={t} tint={TINT[id]} n={PAGE[id]} />;

// ------------------------------------------------------------------ transisi mewah
const PRE = 0.32;
const POST = 0.28;
const LEAD: Record<string, [string, string]> = {
  iris: [I.red, I.ink],
  stripes: [I.yel, I.ink],
  liquid: [I.teal, I.ink],
};

const clipFor = (type: string, q: number, _t: number) => {
  if (type === "iris") {
    // tirai vertikal (blinds) membuka
    const n = 8, w = 1080 / n;
    let d = "";
    for (let i = 0; i < n; i++) {
      const c = i * w + w / 2, hw = (w / 2) * Math.min(1, q * 1.15);
      d += `M${c - hw} 0 L${c + hw} 0 L${c + hw} 1920 L${c - hw} 1920 Z `;
    }
    return `path('${d}')`;
  }
  if (type === "stripes") {
    const e = -500 + q * 2100;
    return `polygon(0 0, ${e + 500}px 0, ${e}px 1920px, 0 1920px)`;
  }
  const e = 1080 + 500 - q * 1700;
  return `polygon(${e}px 0, 1080px 0, 1080px 1920px, ${e - 500}px 1920px)`;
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
      <AbsoluteFill style={{ background: I.paper, clipPath: clipFor(sc.in, q(0.12), t) }} />
      <AbsoluteFill style={{ clipPath: clipFor(sc.in, q(0.16), t) }}>{body}</AbsoluteFill>
    </AbsoluteFill>
  );
};
const Easing5 = E.io;

/** garis pindai koral di setiap titik transisi */
const ScanLine: React.FC<{ t: number }> = ({ t }) => {
  const sc = scenes.find((s, i) => i > 0 && Math.abs(t - s.s) < 0.5);
  if (!sc) return null;
  const a = (t - sc.s + 0.15) / 0.6;
  if (a < 0 || a > 1) return null;
  const y = a * 1920;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <rect x={0} y={y - 40} width={1080} height={40} fill={I.coral} opacity={0.18 * (1 - a)} />
      <rect x={0} y={y - 4} width={1080} height={8} fill={I.coral} opacity={1 - a} />
    </svg>
  );
};

// ------------------------------------------------------------------ HUD
const Hud: React.FC<{ t: number }> = ({ t }) => {
  let cur = 0;
  CH.forEach(([, s], i) => {
    if (t >= s) cur = i;
  });
  const X0 = 72, X1 = 1008, G = 6;
  const sw = (X1 - X0 - G * (CH.length - 1)) / CH.length;
  const chg = cur === 0 ? 1 : spr(t, CH[cur][1], 12, 200);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: X0, top: 150, fontFamily: MONO, fontWeight: 700, fontSize: 22, letterSpacing: 2, color: I.ink }}>
        KULIT 101 / <span style={{ color: I.red }}>ANTI JERAWAT</span>
      </div>
      <div
        style={{
          position: "absolute", right: 1080 - X1, top: 140, fontFamily: MONO, fontWeight: 700, fontSize: 22, letterSpacing: 2, color: "#fff",
          background: I.ink, padding: "5px 14px", transform: `translateX(${(1 - chg) * 40}px)`, opacity: Math.min(1, chg * 2), boxShadow: `5px 5px 0 ${I.red}`,
        }}
      >
        {String(cur + 1).padStart(2, "0")} {CH[cur][0]}
      </div>
      {CH.map(([, s], i) => {
        const e = i + 1 < CH.length ? CH[i + 1][1] : data.end;
        const p = Math.max(0, Math.min(1, (t - s) / (e - s)));
        return (
          <div key={i} style={{ position: "absolute", left: X0 + i * (sw + G), top: 198, width: sw, height: 12, background: "rgba(20,33,61,0.12)", border: `2px solid ${I.ink}`, boxSizing: "border-box", overflow: "hidden" }}>
            <div style={{ width: `${p * 100}%`, height: "100%", background: i === cur ? I.red : I.ink }} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ caption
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
        gap: "4px 10px", opacity: outP * Math.min(1, inP * 1.5), transform: `translateY(${(1 - inP) * 34}px)`,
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
              position: "relative", display: "inline-block", fontFamily: HEAD, fontWeight: 900, fontSize: 64, lineHeight: 1.25, padding: "0 10px",
              color: lit ? (w.x ? "#fff" : I.ink) : w.x && said ? I.red : I.ink, opacity: said ? 1 : 0.4,
            }}
          >
            {on ? (
              <span
                style={{
                  position: "absolute", inset: "8px 0 6px 0", background: w.x ? I.red : I.yel, zIndex: -1,
                  border: `4px solid ${I.ink}`, boxShadow: `6px 6px 0 ${I.ink}`, transform: `scaleX(${0.6 + 0.4 * p})`, opacity: Math.min(1, p * 3),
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
  [EVX.jorok, 0.04, 9],
  [EVX.pencet, 0.045, 10],
  [EVX.salah - 0.02, 0.05, 0],
  [EVX.meradang, 0.02, 6],
  [EVX.open1, 0.015, 4],
  [EVX.open2, 0.02, 5],
  [EVX.open3, 0.045, 11],
  [EVX.dokter, 0.02, 5],
  [EVX.komen, 0.04, 9],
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
  const end = ip(t, [EVX.komen, EVX.komen + 0.05, EVX.komen + 0.35], [0, 0.6, 0]);
  return end > 0 ? <AbsoluteFill style={{ background: "#fff", opacity: end }} /> : null;
};

const Grain: React.FC = () => {
  const { fps } = useVideoConfig();
  const g = Math.floor((useCurrentFrame() * 30) / fps); // butiran tetap 30x/dtk
  return (
    <AbsoluteFill
      style={{
        backgroundImage: `url(${staticFile("grain.png")})`,
        backgroundPosition: `${Math.floor(random(`agx${g}`) * 512)}px ${Math.floor(random(`agy${g}`) * 512)}px`,
        opacity: 0.035, mixBlendMode: "soft-light",
      }}
    />
  );
};

export const AcneInfo: React.FC = () => {
  useFonts();
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const curId = [...scenes].reverse().find((s) => t >= s.s)?.id;
  return (
    <AbsoluteFill style={{ background: I.paper, overflow: "hidden" }}>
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
      <ScanLine t={t} />
      <Vignette t={t} />
      <Hud t={t} />
      <Captions t={t} hide={curId === "salah"} />
      <Grain />
      <Audio src={staticFile("acne_audio.wav")} />
    </AbsoluteFill>
  );
};
