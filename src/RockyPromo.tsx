import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/900.css";
import "@fontsource/montserrat/900-italic.css";
import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/900.css";
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence,
  continueRender, delayRender, interpolate, staticFile, useCurrentFrame,
} from "remotion";
import data from "./rocky.json";

// Rocky 20 dtk, 60 fps, 120 BPM (1 ketukan = 0,5 dtk, drop di detik 4).
export const FPS = 60;
export const ROCKY_FRAMES = 20 * FPS;
const s2f = (s: number) => Math.round(s * FPS);

type Shot = { id: string; at: number; dur: number; tail: number; matte?: boolean; same?: string; in: string; wb: number[] };
const shots = data.shots as Shot[];
const TR: Record<string, number> = { none: 0, sweep: 28, silhouette: 18, whip: 20, zoom: 24 };

const SANS = "Montserrat, Arial, sans-serif";
const SERIF = "'Playfair Display', Georgia, serif";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const io = Easing.inOut(Easing.cubic);
const outQ = Easing.out(Easing.poly(4));
const ip = (f: number, a: number, b: number, x = 0, y = 1, easing = io) =>
  interpolate(f, [a, b], [x, y], { ...clamp, easing });
const fill: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover" };

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all(
      ["500 60px Montserrat", "700 60px Montserrat", "900 60px Montserrat", "italic 900 60px Montserrat",
        "700 60px 'Playfair Display'", "900 60px 'Playfair Display'"].map((x) => document.fonts.load(x)),
    ).then(() => continueRender(h));
  }, [h]);
};

// samakan warna putih mobil antar klip (gain merah & biru), lalu grading halus yang sama untuk semua
const WhiteBalance: React.FC = () => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    {shots.filter((s) => !s.same).map((s) => (
      <filter key={s.id} id={`wb-${s.id}`} colorInterpolationFilters="sRGB" x="0" y="0" width="100%" height="100%">
        <feColorMatrix values={`${s.wb[0]} 0 0 0 0  0 1 0 0 0  0 0 ${s.wb[1]} 0 0  0 0 0 1 0`} />
      </filter>
    ))}
  </svg>
);
const grade = (id: string, extra?: React.CSSProperties["filter"]) => `url(#wb-${id}) contrast(1.07) saturate(1.05) ${extra ?? ""}`;

const Vid: React.FC<{ id: string; style?: React.CSSProperties }> = ({ id, style }) => (
  <OffthreadVideo src={staticFile(`rocky/${id}.mp4`)} muted style={{ ...fill, ...style, filter: grade(id, style?.filter) }} />
);
const Fg: React.FC<{ s: Shot; style?: React.CSSProperties }> = ({ s, style }) => {
  const f = Math.min(useCurrentFrame(), s2f(s.dur + s.tail) - 1);
  return <Img src={staticFile(`rocky/fg_${s.same ?? s.id}/${String(Math.max(0, f)).padStart(4, "0")}.webp`)} style={{ ...fill, position: "absolute", ...style, filter: grade(s.same ?? s.id, style?.filter) }} />;
};

// ---------------------------------------------------------------- teks
// Judul: huruf terbuka dari kiri mengikuti garis cahaya, lalu kilau lewat sekali lagi.
const SweepText: React.FC<{ text: string; start: number; len?: number; style: React.CSSProperties; color?: string }> = ({ text, start, len = 34, style, color = "linear-gradient(#fff 55%, #cfd6e4)" }) => {
  const f = useCurrentFrame() - start;
  const p = ip(f, 0, len, -15, 115);
  const g = ip(f, len + 10, len + 55, -30, 130);
  const mask = `linear-gradient(100deg, #000 ${p - 12}%, transparent ${p + 6}%)`;
  const base: React.CSSProperties = { ...style, whiteSpace: "nowrap", padding: "0.12em 0.16em", backgroundClip: "text", WebkitBackgroundClip: "text", color: "transparent" };
  const edge = ip(f, 0, 8) * ip(f, len - 6, len + 8, 1, 0);
  return (
    <div style={{ position: "relative", filter: "drop-shadow(0 6px 22px rgba(0,0,0,.42))" }}>
      <div style={{ ...base, backgroundImage: color, maskImage: mask, WebkitMaskImage: mask }}>{text}</div>
      <div style={{ ...base, position: "absolute", inset: 0, backgroundImage: `linear-gradient(105deg, transparent ${g - 14}%, rgba(255,246,214,.98) ${g}%, transparent ${g + 14}%)` }}>{text}</div>
      <div style={{ position: "absolute", top: "-15%", bottom: "-15%", left: `${p}%`, width: 120, marginLeft: -60, opacity: edge, transform: "skewX(-10deg)", mixBlendMode: "screen", background: "radial-gradient(closest-side, rgba(255,240,195,.95), rgba(255,190,90,.35) 55%, transparent)" }} />
    </div>
  );
};

const Out: React.FC<{ d: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ d, children, style }) => {
  const f = useCurrentFrame();
  const o = ip(f, d - 18, d - 2, 1, 0);
  return <AbsoluteFill style={{ opacity: o, filter: o < 1 ? `blur(${(1 - o) * 14}px)` : undefined, transform: `translateY(${(1 - o) * -26}px)`, alignItems: "center", ...style }}>{children}</AbsoluteFill>;
};

// gaya 1: dua baris sans tebal, baris kedua miring dan menumpuk
const Bold: React.FC<{ d: number; a: string; b: string; top?: number; size?: number }> = ({ d, a, b, top = 250, size = 168 }) => (
  <Out d={d} style={{ paddingTop: top }}>
    <SweepText text={a} start={6} style={{ fontFamily: SANS, fontWeight: 900, fontSize: size, lineHeight: 1, letterSpacing: "-0.045em" }} />
    <div style={{ marginTop: -size * 0.36 }}>
      <SweepText text={b} start={16} style={{ fontFamily: SANS, fontWeight: 900, fontStyle: "italic", fontSize: size * 0.62, lineHeight: 1, letterSpacing: "-0.04em" }} />
    </div>
  </Out>
);

const GOLD = "linear-gradient(180deg, #fff3b8 8%, #ffd84a 45%, #e9a913 78%, #ffe27a)";
const Rise: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ at, children, style }) => {
  const p = ip(useCurrentFrame(), at, at + 30, 0, 1, outQ);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * 34}px)`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined, ...style }}>{children}</div>;
};
// gaya 3: serif putih + serif emas
const Gold: React.FC<{ d: number; a: string; b: string; top?: number; size?: number }> = ({ d, a, b, top = 260, size = 140 }) => (
  <Out d={d} style={{ paddingTop: top }}>
    <Rise at={6} style={{ fontFamily: SERIF, fontWeight: 700, fontSize: 62, color: "#fff", textShadow: "0 4px 22px rgba(0,0,0,.55)" }}>{a}</Rise>
    <div style={{ marginTop: -12 }}>
      <SweepText text={b} start={14} color={GOLD} style={{ fontFamily: SERIF, fontWeight: 900, fontSize: size, lineHeight: 1.05, letterSpacing: "-0.02em" }} />
    </div>
  </Out>
);

// gaya 2: kartu info berlapis (tebal), turbin berputar, kilap lewat, mobil keluar dari kartu
const Turbine: React.FC<{ rot: number }> = ({ rot }) => (
  <svg viewBox="-100 -100 200 200" width={190} height={190} style={{ filter: "drop-shadow(0 10px 10px rgba(0,0,0,.4))" }}>
    <defs>
      <linearGradient id="met" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff" /><stop offset=".5" stopColor="#9fb3c8" /><stop offset="1" stopColor="#eef4fa" /></linearGradient>
      <radialGradient id="well"><stop offset="0" stopColor="#0b2036" /><stop offset="1" stopColor="#173f63" /></radialGradient>
    </defs>
    <circle r={96} fill="url(#met)" /><circle r={84} fill="url(#well)" />
    <g transform={`rotate(${rot})`}>
      {Array.from({ length: 11 }, (_, k) => <path key={k} transform={`rotate(${(k * 360) / 11})`} d="M0,-18 C10,-38 10,-60 34,-74 C22,-84 6,-82 -4,-76 C-6,-56 -4,-38 -8,-16 Z" fill="url(#met)" stroke="#47627c" strokeWidth={1.5} />)}
      <circle r={24} fill="url(#met)" stroke="#47627c" strokeWidth={2} /><circle r={9} fill="#47627c" />
    </g>
  </svg>
);
const Card: React.FC<{ d: number }> = ({ d }) => {
  const f = useCurrentFrame();
  const p = ip(f, 8, 46, 0, 1, Easing.out(Easing.back(1.25)));
  const car = ip(f, 20, 62, 0, 1, outQ);
  const n = ip(f, 20, 78, 0, 97.9, outQ);
  const g = ip(f, 60, 112, -30, 130);
  const ry = (1 - p) * -40 - 13 + 24 * (f / d);
  return (
    <Out d={d} style={{ perspective: 1500 }}>
      <div style={{ position: "absolute", top: 1300, left: 90, width: 900, height: 340, opacity: ip(f, 8, 22), transform: `rotateX(${(1 - p) * 60 + 7}deg) rotateY(${ry}deg) scale(${0.7 + 0.3 * p})`, transformStyle: "preserve-3d" }}>
        <div style={{ position: "absolute", inset: "30px 10px -50px", borderRadius: 60, background: "rgba(0,0,0,.55)", filter: "blur(36px)", transform: "translateZ(-70px)" }} />
        {Array.from({ length: 14 }, (_, k) => <div key={k} style={{ position: "absolute", inset: 0, borderRadius: 54, background: k > 11 ? "#eaf3fb" : "#8fa9c0", transform: `translateZ(${-42 + k * 3}px)` }} />)}
        <div style={{ position: "absolute", inset: 0, borderRadius: 54, border: "6px solid #fff", background: "linear-gradient(120deg, #0a2d4f, #165f97 58%, #2f93d6)", overflow: "hidden" }}>
          <div style={{ position: "absolute", inset: "0 0 52%", background: "linear-gradient(rgba(255,255,255,.26), rgba(255,255,255,.03))" }} />
          <div style={{ position: "absolute", inset: 0, background: `linear-gradient(110deg, transparent ${g - 12}%, rgba(255,255,255,.6) ${g}%, transparent ${g + 12}%)` }} />
        </div>
        <div style={{ position: "absolute", left: 372, top: 42, color: "#fff", fontFamily: SANS, transform: "translateZ(34px)", textShadow: "0 8px 14px rgba(0,0,0,.35)" }}>
          <div style={{ fontWeight: 700, fontSize: 36, whiteSpace: "nowrap" }}>Mesin 1.0L Turbo</div>
          <div style={{ fontWeight: 900, fontSize: 116, letterSpacing: "-0.04em", lineHeight: 1.15, fontVariantNumeric: "tabular-nums", whiteSpace: "nowrap" }}>
            {n.toFixed(1).replace(".", ",")}<span style={{ fontSize: 54, marginLeft: 10, letterSpacing: 0 }}>PS</span>
          </div>
          <div style={{ fontWeight: 500, fontSize: 32 }}>Transmisi CVT</div>
        </div>
        <div style={{ position: "absolute", right: -34, top: -84, transform: `translateZ(60px) scale(${ip(f, 26, 56, 0, 1, Easing.out(Easing.back(1.6)))})` }}><Turbine rot={f * 5 + f * f * 0.045} /></div>
        <div style={{ position: "absolute", left: -58, top: -128, width: 450, height: 440, overflow: "hidden", opacity: car, transform: `translateZ(75px) translateX(${(1 - car) * -160}px)`, filter: "drop-shadow(0 22px 16px rgba(0,0,0,.5))" }}>
          <Img src={staticFile("rocky/fg_hero/0100.webp")} style={{ position: "absolute", width: 450, left: 0, top: -326 }} />
        </div>
      </div>
    </Out>
  );
};

// layar speedometer terangkat dari dasbor: tampilan 1-4 berganti
const Screen: React.FC<{ d: number }> = ({ d }) => {
  const f = useCurrentFrame();
  const p = ip(f, 0, 34, 0, 1, Easing.out(Easing.back(1.15)));
  const o = ip(f, 0, 12) * ip(f, d - 16, d - 2, 1, 0);
  return (
    <AbsoluteFill style={{ perspective: 1500, opacity: o }}>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 40% at 50% 50%, rgba(0,0,0,.7), transparent)" }} />
      <div style={{ position: "absolute", left: 80, top: 690, width: 920, transform: `translateY(${(1 - p) * 190}px) rotateX(${(1 - p) * -50 + 4}deg) rotateY(${7 - 14 * (f / d)}deg) scale(${0.45 + 0.55 * p})` }}>
        <div style={{ borderRadius: 44, overflow: "hidden", border: "5px solid rgba(190,220,255,.95)", boxShadow: "0 0 70px rgba(90,160,255,.55), 0 50px 80px rgba(0,0,0,.6)", height: 519 }}>
          <OffthreadVideo src={staticFile("rocky/screen.mp4")} muted style={fill} />
        </div>
        <div style={{ marginTop: 30, textAlign: "center", fontFamily: SANS, fontWeight: 700, fontSize: 50, color: "#fff", textShadow: "0 4px 22px #000" }}>4 pilihan tampilan</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- isi tiap adegan
const Flare: React.FC<{ x: number; y: number; at: number; size?: number }> = ({ x, y, at, size = 620 }) => {
  const f = useCurrentFrame() - at;
  const o = ip(f, 0, 12, 0.35, 1, outQ) * ip(f, 40, 110, 1, 0.12);
  return (
    <div style={{ position: "absolute", left: x, top: y, opacity: f < 0 ? 0 : o, mixBlendMode: "screen" }}>
      <div style={{ position: "absolute", left: -size / 2, top: -size / 2, width: size, height: size, background: "radial-gradient(closest-side, rgba(255,255,255,.95), rgba(190,220,255,.4) 18%, rgba(120,170,255,.12) 45%, transparent)" }} />
      <div style={{ position: "absolute", left: -size, top: -5, width: size * 2, height: 10, background: "radial-gradient(closest-side, rgba(230,242,255,.95), transparent)" }} />
    </div>
  );
};

const TopShade: React.FC<{ o?: number }> = ({ o = 1 }) => (
  <AbsoluteFill style={{ opacity: o, background: "linear-gradient(to bottom, rgba(12,26,58,.72), rgba(12,26,58,.42) 22%, transparent 46%, transparent 78%, rgba(0,0,0,.35))" }} />
);

const Hero: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const d = s2f(s.dur);
  // ruangan gelap -> lampu depan menyala -> sapuan cahaya membuka warna asli
  const p = ip(f, 60, 122, -30, 130);
  const mask = `linear-gradient(105deg, #000 ${p - 22}%, transparent ${p + 4}%)`;
  const z = 1 + 0.05 * (f / d);
  const title = (
    <div style={{ position: "absolute", top: 648, width: "100%", display: "flex", justifyContent: "center" }}>
      <SweepText text="ROCKY" start={76} len={40} style={{ fontFamily: SANS, fontWeight: 900, fontSize: 272, lineHeight: 1, letterSpacing: "-0.06em" }} />
    </div>
  );
  return (
    <AbsoluteFill style={{ transform: `scale(${z})` }}>
      <Vid id={s.same ?? s.id} style={{ filter: "brightness(.44) saturate(.55) contrast(1.15)" }} />
      <AbsoluteFill style={{ maskImage: mask, WebkitMaskImage: mask }}><Vid id={s.same ?? s.id} /></AbsoluteFill>
      <TopShade o={ip(f, 60, 110, 0, 0.85)} />
      <div style={{ opacity: ip(f, d - 16, d, 1, 0) }}>
        <div style={{ position: "absolute", top: 560, width: "100%", textAlign: "center" }}>
          <Rise at={98} style={{ fontFamily: SERIF, fontWeight: 700, fontSize: 66, color: "#fff", textShadow: "0 4px 20px rgba(0,0,0,.5)" }}>Daihatsu New</Rise>
        </div>
        {title}
      </div>
      <Fg s={s} style={{ filter: "brightness(.44) saturate(.55) contrast(1.15)", opacity: 1 }} />
      <AbsoluteFill style={{ maskImage: mask, WebkitMaskImage: mask }}><Fg s={s} /></AbsoluteFill>
      <AbsoluteFill style={{ mixBlendMode: "screen", opacity: ip(f, 60, 72) * ip(f, 106, 124, 1, 0), background: `linear-gradient(105deg, transparent ${p - 24}%, rgba(255,225,160,.55) ${p - 6}%, rgba(255,255,255,.85) ${p}%, transparent ${p + 9}%)` }} />
      <div style={{ position: "absolute", top: 400, width: "100%", textAlign: "center", color: "#fff", opacity: ip(f, 58, 78, 1, 0), filter: f > 58 ? `blur(${ip(f, 58, 78) * 16}px)` : undefined, transform: `scale(${1 + 0.0006 * f})`, textShadow: "0 6px 30px rgba(0,0,0,.6)" }}>
        <div style={{ fontFamily: SERIF, fontWeight: 700, fontSize: 82 }}>Kecil-kecil</div>
        <div style={{ fontFamily: SANS, fontWeight: 900, fontStyle: "italic", fontSize: 196, letterSpacing: "-0.05em", lineHeight: 1.05, transform: `scale(${1 + 0.12 * ip(f, 0, 16, 1, 0, outQ)})` }}>TURBO!</div>
      </div>
      <Flare x={590} y={1205} at={0} />
      <Flare x={150} y={1200} at={5} size={360} />
    </AbsoluteFill>
  );
};

const End: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const dark = ip(f, 10, 60);
  const cta = { color: "#fff", fontFamily: SANS, textShadow: "0 4px 24px rgba(0,0,0,.6)" } as const;
  const g = ip(f, 120, 175, -40, 140);
  return (
    <>
      <Vid id={s.same ?? s.id} style={{ filter: `brightness(${1 - 0.68 * dark}) saturate(${1 - 0.4 * dark}) blur(${dark * 7}px)`, transform: `translateY(${-130 * dark}px)` }} />
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 250 }}>
        <Rise at={18} style={{ ...cta, fontWeight: 700, fontSize: 44, letterSpacing: 8 }}>DAIHATSU</Rise>
        <SweepText text="ROCKY" start={22} style={{ fontFamily: SANS, fontWeight: 900, fontSize: 250, lineHeight: 1, letterSpacing: "-0.06em" }} />
        <div style={{ marginTop: -46 }}>
          <SweepText text="1.0 R Turbo CVT" start={36} color={GOLD} style={{ fontFamily: SERIF, fontWeight: 900, fontSize: 92, lineHeight: 1.1 }} />
        </div>
      </AbsoluteFill>
      <Fg s={s} style={{ transform: `translateY(${-130 * dark}px)` }} />
      <AbsoluteFill style={{ background: "linear-gradient(to top, #000 8%, rgba(0,0,0,.75) 16%, transparent 36%)", opacity: Math.min(1, dark * 5) }} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-end", paddingBottom: 250 }}>
        <Rise at={56} style={{ ...cta, fontWeight: 500, fontSize: 38, marginBottom: 20 }}>Info harga & test drive</Rise>
        <Rise at={66}>
          <div style={{ position: "relative", overflow: "hidden", borderRadius: 80, padding: "26px 56px", background: "linear-gradient(120deg,#ffe27a,#f2b51c)", color: "#1a1405", fontFamily: SANS, fontWeight: 900, fontSize: 60, letterSpacing: "-0.01em", boxShadow: "0 18px 50px rgba(0,0,0,.45)" }}>
            0822-5699-6949
            <div style={{ position: "absolute", inset: 0, background: `linear-gradient(105deg, transparent ${g - 14}%, rgba(255,255,255,.9) ${g}%, transparent ${g + 14}%)` }} />
          </div>
        </Rise>
        <Rise at={76} style={{ ...cta, fontWeight: 700, fontSize: 36, marginTop: 20 }}>WhatsApp Dio Daihatsu</Rise>
      </AbsoluteFill>
    </>
  );
};

const Body: React.FC<{ s: Shot }> = ({ s }) => {
  if (s.id === "hero") return <Hero s={s} />;
  if (s.id === "end") return <End s={s} />;
  return <><Vid id={s.same ?? s.id} /><TopShade /></>;
};

// ---------------------------------------------------------------- transisi (tanpa getaran)
const ShotLayer: React.FC<{ s: Shot; i: number }> = ({ s, i }) => {
  const f = useCurrentFrame();
  const n = TR[s.in];
  const next = shots[i + 1];
  const d = s2f(s.dur);
  const nn = next ? TR[next.in] : 0;
  let x = 0, scale = 1, blur = 0, bx = 0, opacity = 1;
  let mask: string | undefined;
  let over: React.ReactNode = null;
  const p = n ? ip(f, 0, n) : 1;
  const mid = Math.sin(Math.PI * p);
  if (s.in === "whip") { x = (1 - p) * 100; bx = mid * 55; }
  if (s.in === "zoom") { blur = (1 - p) * 16; if (p < 1) mask = `radial-gradient(circle at 50% 50%, #000 ${p * 130 - 30}%, transparent ${p * 130}%)`; }
  if (s.in === "sweep" && p < 1) {
    const q = -25 + p * 150;
    mask = `linear-gradient(105deg, #000 ${q - 16}%, transparent ${q + 4}%)`;
  }
  if (s.in === "silhouette") over = <AbsoluteFill style={{ background: "#fff", opacity: ip(f, 0, 26, 1, 0, outQ) }} />;
  // keluar
  if (next && f >= d) {
    const e = ip(f, d, d + nn);
    if (next.in === "whip") { x = -e * 100; bx = Math.sin(Math.PI * e) * 55; }
    if (next.in === "zoom") { scale *= 1 + e * 0.7; blur = e * 18; }
  }
  // siluet putih: mobil dulu, lalu seluruh layar, tepat sebelum potongan
  const sil = next?.in === "silhouette";
  const w = sil ? ip(f, d - 30, d - 14) : 0;
  const all = sil ? ip(f, d - 14, d) : 0;
  const drift = 1 + 0.045 * (f / d);
  const id = `mb${i}`;
  const filter = bx > 0.5 ? `url(#${id})` : blur > 0.2 ? `blur(${blur}px)` : undefined;
  const q = -25 + p * 150;
  return (
    <>
      {bx > 0.5 && <svg width={0} height={0} style={{ position: "absolute" }}><filter id={id} x="-20%" width="140%" y="0" height="100%"><feGaussianBlur stdDeviation={`${bx} 0`} edgeMode="duplicate" /></filter></svg>}
      <AbsoluteFill style={{ opacity, overflow: "hidden", maskImage: mask, WebkitMaskImage: mask, transform: x ? `translateX(${x}%)` : undefined, filter }}>
        <AbsoluteFill style={{ transform: `scale(${scale * (s.id === "hero" ? 1 : drift)})` }}>
          <Body s={s} />
          {w > 0 && s.matte && <div style={{ position: "absolute", inset: 0, opacity: w, transform: s.id === "hero" ? `scale(${1 + 0.05 * (f / d)})` : undefined }}><Fg s={s} style={{ filter: "brightness(0) invert(1) drop-shadow(0 0 40px #fff)" }} /></div>}
        </AbsoluteFill>
        {all > 0 && <AbsoluteFill style={{ background: "#fff", opacity: all }} />}
        {over}
      </AbsoluteFill>
      {s.in === "sweep" && p < 1 && (
        <AbsoluteFill style={{ mixBlendMode: "screen", background: `linear-gradient(105deg, transparent ${q - 26}%, rgba(255,214,140,.6) ${q - 8}%, #fff ${q - 2}%, transparent ${q + 8}%)` }} />
      )}
    </>
  );
};

// teks di atas gambar: [mulai, selesai, isi]
const TEXTS: [number, number, (d: number) => React.ReactNode][] = [
  [4, 6, (d) => <Bold d={d} a="LED" b="HEADLAMP" size={210} />],
  [6, 8, (d) => <Gold d={d} a="Desain depan" b="Tegas & Gagah" size={128} />],
  [8, 10, (d) => <Bold d={d} a="VELG 17”" b="POLISHED" size={186} />],
  [10.1, 12.5, (d) => <Card d={d} />],
  [12.5, 14, (d) => <Bold d={d} a="KABIN" b="SPORTY" size={200} />],
  [14, 16, (d) => <Gold d={d} a="Layar speedometer" b="Full Digital" size={156} />],
  [14.4, 16, (d) => <Screen d={d} />],
];

export const RockyPromo: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <WhiteBalance />
      {shots.map((s, i) => {
        const next = shots[i + 1];
        const len = s2f(s.dur) + (next ? TR[next.in] : 0);
        return <Sequence key={s.id} from={s2f(s.at)} durationInFrames={len} premountFor={0}><ShotLayer s={s} i={i} /></Sequence>;
      })}
      {TEXTS.map(([a, b, el], k) => (
        <Sequence key={k} from={s2f(a)} durationInFrames={s2f(b - a) + 4}>{el(s2f(b - a) + 4)}</Sequence>
      ))}
      <Audio src={staticFile("rocky/mix.wav")} />
    </AbsoluteFill>
  );
};
