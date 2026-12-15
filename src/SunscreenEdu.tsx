// "Udah Pakai Sunscreen, Kok Tetap Kusam & Flek?" — edukasi TikTok, tema sinematik cahaya matahari, 30 fps
// Timeline: src/sun.json (scripts/build_sun.py). Audio: public/sun_audio.wav (make_edu_audio.py src/sun.json)
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, continueRender, delayRender, random, staticFile, useCurrentFrame } from "remotion";
import data from "./sun.json";
import { E, S, SANS, SERIF, Sun, SunDefs, ip, rnd, spr } from "./sun/kit";
import { Efek, Hook, Keliru, Mitos, Salah, Uva } from "./sun/scenesA";
import { Cta, Ingat, Label, Payung, Reapply, Sedikit, Takaran } from "./sun/scenesB";

type Scene = { id: string; s: number; e: number; in: string };
type Cap = { s: number; e: number; w: { w: string; s: number; x: number }[] };
const scenes = data.scenes as Scene[];
const caps = data.captions as Cap[];
const FPS = data.fps;

const SCENE: Record<string, React.FC<{ t: number }>> = {
  hook: Hook, keliru: Keliru, mitos: Mitos, salah: Salah, uva: Uva, efek: Efek, sedikit: Sedikit,
  payung: Payung, takaran: Takaran, label: Label, reapply: Reapply, ingat: Ingat, cta: Cta,
};

// langit per adegan: [atas, bawah, posisi matahari latar (x,y) | null, gelap?]
const SKY: Record<string, [string, string, [number, number] | null, boolean]> = {
  hook: ["#FFD9B8", "#FFF6EC", null, false],
  keliru: ["#FFF1DC", "#FFFAF3", [930, 1500], false],
  mitos: ["#DCEBFA", "#F6F1EA", null, false],
  salah: [S.red, S.red, null, false],
  uva: ["#0F1830", "#273766", null, true],
  efek: ["#1A1532", "#3A2448", null, true],
  sedikit: ["#FFF3E0", "#FFE6D6", [120, 1560], false],
  payung: ["#B9C6D8", "#E6ECF3", null, false],
  takaran: ["#FFF4DE", "#FFEBDD", [960, 560], false],
  label: ["#DDF0FF", "#FFF8EE", [140, 1500], false],
  reapply: ["#D7F6EC", "#F4FFFA", null, false],
  ingat: ["#FFE7C2", "#DDF0FF", [940, 1500], false],
  cta: ["#FFE0C7", "#FFD2D6", [540, 1640], false],
};

const CHAPTERS: [string, string][] = [
  ["MASALAH", "hook"],
  ["MITOS", "mitos"],
  ["FAKTA UV", "uva"],
  ["TERLALU TIPIS", "sedikit"],
  ["SOLUSI", "takaran"],
  ["INGAT", "ingat"],
];
const CH = CHAPTERS.map(([n, id]) => [n, scenes.find((s) => s.id === id)!.s] as [string, number]);

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("500 60px 'Plus Jakarta Sans'"),
      document.fonts.load("700 60px 'Plus Jakarta Sans'"),
      document.fonts.load("800 60px 'Plus Jakarta Sans'"),
      document.fonts.load("700 60px Fraunces"),
      document.fonts.load("900 60px Fraunces"),
      document.fonts.load("italic 700 60px Fraunces"),
      document.fonts.load("italic 900 60px Fraunces"),
    ]).then(() => continueRender(h));
  }, [h]);
};

// ------------------------------------------------------------------ latar langit (opak) + debu cahaya
const SceneBg: React.FC<{ id: string; t: number }> = ({ id, t }) => {
  const [a, b, sun, dark] = SKY[id];
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${a}, ${b})` }}>
      {sun ? (
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <SunDefs />
          <g transform={`translate(${sun[0]} ${sun[1] + Math.sin(t * 0.6) * 12})`} opacity={0.5}>
            <Sun t={t} r={110} glow={1.2} />
          </g>
        </svg>
      ) : null}
      {/* berkas cahaya diagonal */}
      <AbsoluteFill
        style={{
          background: `repeating-linear-gradient(115deg, transparent 0 140px, ${dark ? "rgba(138,107,255,0.06)" : "rgba(255,255,255,0.28)"} 140px 230px, transparent 230px 380px)`,
          transform: `translateX(${(t * 26) % 380}px)`, opacity: 0.8,
        }}
      />
      {/* partikel debu cahaya */}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: dark ? 40 : 22 }, (_, i) => {
          const x = (rnd(`px${i}`) * 1080 + Math.sin(t * 0.5 + i) * 30) % 1080;
          const y = ((rnd(`py${i}`) * 2000 - t * (10 + rnd(`pv${i}`) * 25)) % 2000 + 2000) % 2000 - 40;
          const r = 2 + rnd(`pr${i}`) * (dark ? 3 : 5);
          return <circle key={i} cx={x} cy={y} r={r} fill={dark ? "#C9B8FF" : "#FFFFFF"} opacity={(dark ? 0.35 : 0.55) * (0.5 + 0.5 * Math.sin(t * 2 + i))} />;
        })}
      </svg>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(21,32,59,0.16) 100%)" }} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ transisi bertema cahaya
// flare: berkas cahaya menyapu | blinds: tirai jendela | burst: bentuk matahari mengembang
// dive: kamera menembus ke depan | doors: layar terbelah membuka
const PRE = 0.34;
const POST = 0.3;

const starPoly = (q: number, t: number, cx = 540, cy = 900) => {
  const n = 16;
  const R = q * 2300;
  const pts: string[] = [];
  for (let i = 0; i < n * 2; i++) {
    const a = (i / (n * 2)) * Math.PI * 2 + t * 0.8;
    const r = i % 2 ? R * 0.72 : R;
    pts.push(`${(cx + Math.cos(a) * r).toFixed(0)}px ${(cy + Math.sin(a) * r).toFixed(0)}px`);
  }
  return `polygon(${pts.join(",")})`;
};
const blindsPath = (q: number) => {
  const N = 9;
  const H = 1920 / N;
  let d = "";
  for (let i = 0; i < N; i++) {
    const p = Math.max(0, Math.min(1, q * 1.6 - (i / N) * 0.6));
    const h = H * p;
    const y = i * H + (H - h) / 2;
    d += `M0 ${y.toFixed(1)} H1080 V${(y + h).toFixed(1)} H0 Z `;
  }
  return `path('${d}')`;
};

const SceneWrap: React.FC<{ sc: Scene; next?: Scene; t: number; children: React.ReactNode }> = ({ sc, next, t, children }) => {
  const hard = sc.in === "cut" || sc.in === "none";
  const nIn = next?.in;
  const nHard = !next || nIn === "cut";
  if (t < (hard ? sc.s : sc.s - PRE)) return null;
  if (t > (nHard ? sc.e : sc.e + POST)) return null;

  const pin = ip(t, [sc.s - PRE, sc.s + POST], [0, 1], E.io);
  let tf = "";
  let blur = 0;
  let op = 1;
  let clip: string | undefined;
  let z = 1;
  // masuk
  if (sc.in === "flare") clip = `polygon(0 0, ${(pin * 1700 - 300).toFixed(0)}px 0, ${(pin * 1700 - 620).toFixed(0)}px 1920px, 0 1920px)`;
  if (sc.in === "blinds" && pin < 1) clip = blindsPath(pin);
  if (sc.in === "burst" && pin < 1) clip = starPoly(pin, t);
  if (sc.in === "dive") {
    tf += ` scale(${0.75 + 0.25 * pin})`;
    blur += (1 - pin) * 16;
    op *= Math.min(1, pin * 1.6);
  }
  if (sc.in === "doors") tf += ` scale(${1.12 - 0.12 * pin})`;
  // keluar
  let doors = 0;
  if (next && !nHard) {
    const pout = ip(t, [sc.e - PRE, sc.e + POST], [0, 1], E.io);
    if (nIn === "dive") {
      tf += ` scale(${1 + 1.6 * pout})`;
      blur += pout * 18;
      op *= 1 - pout;
      z = 2;
    } else if (nIn === "doors") {
      doors = pout;
      z = 2;
    } else if (nIn === "burst" || nIn === "blinds") {
      tf += ` scale(${1 + 0.06 * pout})`;
      blur += pout * 4;
    } else if (nIn === "flare") {
      tf += ` translateX(${-pout * 120}px)`;
    }
  }
  const style: React.CSSProperties = { transform: tf || undefined, opacity: op, filter: blur > 0.3 ? `blur(${blur}px)` : undefined, zIndex: z };
  const body = (
    <>
      <SceneBg id={sc.id} t={t} />
      {children}
    </>
  );
  if (doors > 0) {
    const off = doors * 1000;
    return (
      <AbsoluteFill style={{ zIndex: 2 }}>
        <AbsoluteFill style={{ clipPath: "inset(0 0 50% 0)", transform: `translateY(${-off}px)`, filter: `brightness(${1 - doors * 0.2})` }}>{body}</AbsoluteFill>
        <AbsoluteFill style={{ clipPath: "inset(50% 0 0 0)", transform: `translateY(${off}px)`, filter: `brightness(${1 - doors * 0.2})` }}>{body}</AbsoluteFill>
        <AbsoluteFill style={{ top: 960 - 4 - off, height: 8, bottom: "auto", background: S.sun, opacity: 1 - doors }} />
        <AbsoluteFill style={{ top: 960 - 4 + off, height: 8, bottom: "auto", background: S.sun, opacity: 1 - doors }} />
      </AbsoluteFill>
    );
  }
  return <AbsoluteFill style={{ ...style, clipPath: clip }}>{body}</AbsoluteFill>;
};

/** lapisan cahaya di atas transisi */
const TransLight: React.FC<{ t: number }> = ({ t }) => {
  const sc = scenes.find((s, i) => i > 0 && Math.abs(t - s.s) < PRE + 0.3);
  if (!sc || sc.in === "cut") return null;
  const p = ip(t, [sc.s - PRE, sc.s + POST], [0, 1], E.io);
  if (sc.in === "flare") {
    const x = p * 1700 - 460;
    return (
      <AbsoluteFill style={{ pointerEvents: "none" }}>
        <div
          style={{
            position: "absolute", top: -200, left: x - 260, width: 520, height: 2400, transform: "rotate(9.5deg)",
            background: "linear-gradient(90deg, transparent, rgba(255,214,120,0.55) 35%, rgba(255,255,255,0.95) 50%, rgba(255,214,120,0.55) 65%, transparent)",
            filter: "blur(18px)", mixBlendMode: "screen", opacity: Math.sin(p * Math.PI),
          }}
        />
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, mixBlendMode: "screen" }}>
          {[0, 1, 2, 3].map((i) => {
            const k = [0.3, 0.55, 0.8, 1.2][i];
            const cx = x + (540 - x) * k * 0.6;
            const cy = 400 + i * 380;
            return <circle key={i} cx={cx} cy={cy} r={[60, 30, 90, 20][i]} fill={["#FFE7A3", "#FFB3C1", "#BDE3FF", "#FFFFFF"][i]} opacity={0.35 * Math.sin(p * Math.PI)} />;
          })}
        </svg>
      </AbsoluteFill>
    );
  }
  if (sc.in === "burst") {
    const o = Math.sin(p * Math.PI);
    return <AbsoluteFill style={{ background: `radial-gradient(circle at 540px 900px, rgba(255,214,120,${0.75 * o}), rgba(255,122,26,${0.25 * o}) 40%, transparent 70%)`, mixBlendMode: "screen" }} />;
  }
  if (sc.in === "dive") {
    const o = Math.sin(p * Math.PI);
    return <AbsoluteFill style={{ background: `radial-gradient(circle at 540px 900px, rgba(255,255,255,${0.85 * o}) 0%, rgba(255,240,210,${0.4 * o}) 45%, transparent 80%)` }} />;
  }
  if (sc.in === "blinds") {
    const o = Math.sin(p * Math.PI) * 0.5;
    return <AbsoluteFill style={{ background: `repeating-linear-gradient(180deg, rgba(255,240,200,${o}) 0 6px, transparent 6px ${1920 / 9}px)` }} />;
  }
  return null;
};

// ------------------------------------------------------------------ HUD: matahari berjalan di busur
const Hud: React.FC<{ t: number; dark: boolean }> = ({ t, dark }) => {
  let cur = 0;
  CH.forEach(([, s], i) => {
    if (t >= s) cur = i;
  });
  const fg = dark ? S.paper : S.night;
  const X0 = 76, X1 = 1004, Y = 214, SAG = 26;
  const pt = (u: number) => [X0 + (X1 - X0) * u, Y - Math.sin(u * Math.PI) * SAG] as const;
  const prog = Math.min(1, t / data.end);
  const [sx, sy] = pt(prog);
  const chg = spr(t, CH[cur][1], 12, 200);
  const path = Array.from({ length: 41 }, (_, i) => pt(i / 40)).map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join("");
  const done = Array.from({ length: 41 }, (_, i) => pt((i / 40) * prog)).map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`).join("");
  return (
    <AbsoluteFill style={{ opacity: ip(t, [0.1, 0.5], [0, 1]) }}>
      <div style={{ position: "absolute", left: X0, top: 136, fontFamily: SANS, fontWeight: 800, fontSize: 24, letterSpacing: 4, color: fg }}>
        SUNSCREEN <span style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 900, color: S.sun2, letterSpacing: 0 }}>101</span>
      </div>
      <div
        style={{
          position: "absolute", right: 1080 - X1, top: 132, fontFamily: SANS, fontWeight: 800, fontSize: 22, letterSpacing: 3, color: dark ? S.night : S.paper,
          background: dark ? S.sun : S.night, borderRadius: 18, padding: "6px 16px", transform: `translateY(${(1 - chg) * -12}px)`, opacity: 0.4 + 0.6 * chg,
        }}
      >
        {String(cur + 1).padStart(2, "0")} · {CH[cur][0]}
      </div>
      <svg width={1080} height={300} style={{ position: "absolute", left: 0, top: 0 }}>
        <SunDefs />
        <path d={path} fill="none" stroke={fg} strokeOpacity={0.18} strokeWidth={4} strokeDasharray="2 10" strokeLinecap="round" />
        <path d={done} fill="none" stroke={S.sun2} strokeWidth={5} strokeLinecap="round" />
        {CH.map(([, s], i) => {
          const [x, y] = pt(s / data.end);
          return <circle key={i} cx={x} cy={y} r={6} fill={t >= s ? S.sun2 : dark ? "#3A4A72" : "#E9DCCB"} stroke={dark ? S.night : S.paper} strokeWidth={3} />;
        })}
        <g transform={`translate(${sx} ${sy})`}>
          <Sun t={t} r={13} rays={10} glow={0.6} />
        </g>
      </svg>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ caption: kartu kaca gelap, garis bawah matahari
const Captions: React.FC<{ t: number; hide: boolean }> = ({ t, hide }) => {
  const cap = caps.find((c) => t >= c.s - 0.08 && t < c.e);
  if (!cap || hide) return null;
  const inP = spr(t, cap.s - 0.08, 14, 220);
  const outP = ip(t, [cap.e - 0.08, cap.e], [1, 0]);
  let ai = -1;
  cap.w.forEach((w, i) => {
    if (t >= w.s - 0.04) ai = i;
  });
  return (
    <div style={{ position: "absolute", left: 60, right: 150, top: 1318, display: "flex", justifyContent: "center", opacity: outP * Math.min(1, inP * 1.5) }}>
      <div
        style={{
          display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 16px", padding: "18px 30px 22px", borderRadius: 30,
          background: "rgba(21,32,59,0.82)", boxShadow: "0 20px 40px rgba(21,32,59,0.25)", border: "2px solid rgba(255,255,255,0.12)",
          transform: `translateY(${(1 - inP) * 30}px) scale(${0.94 + 0.06 * inP})`,
        }}
      >
        {cap.w.map((w, i) => {
          const on = i === ai;
          const said = i <= ai;
          const p = spr(t, w.s - 0.04, 12, 240);
          const under = on ? ip(t, [w.s - 0.04, w.s + 0.18], [0, 1]) : said ? 1 : 0;
          return (
            <span
              key={i}
              style={{
                position: "relative", display: "inline-block", fontFamily: w.x ? SERIF : SANS, fontStyle: w.x ? "italic" : "normal",
                fontWeight: w.x ? 900 : 800, fontSize: w.x ? 62 : 56, lineHeight: 1.22, color: w.x && said ? S.sun : S.paper,
                opacity: said ? 1 : 0.4, transform: `translateY(${on ? -4 * p : 0}px)`,
              }}
            >
              {w.w}
              <span
                style={{
                  position: "absolute", left: 0, bottom: 2, height: 6, borderRadius: 3, width: `${(on ? under : 0) * 100}%`,
                  background: `linear-gradient(90deg, ${S.sun}, ${S.sun2})`,
                }}
              />
            </span>
          );
        })}
      </div>
    </div>
  );
};

const Grain: React.FC = () => {
  const g = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        backgroundImage: `url(${staticFile("grain.png")})`,
        backgroundPosition: `${Math.floor(random(`sgx${g}`) * 512)}px ${Math.floor(random(`sgy${g}`) * 512)}px`,
        opacity: 0.06, mixBlendMode: "soft-light",
      }}
    />
  );
};

export const SunscreenEdu: React.FC = () => {
  useFonts();
  const t = useCurrentFrame() / FPS;
  const cur = [...scenes].reverse().find((s) => t >= s.s);
  const curId = cur?.id ?? "hook";
  return (
    <AbsoluteFill style={{ background: S.paper, overflow: "hidden" }}>
      {scenes.map((sc, i) => {
        const C = SCENE[sc.id];
        return (
          <SceneWrap key={sc.id} sc={sc} next={scenes[i + 1]} t={t}>
            <C t={t} />
          </SceneWrap>
        );
      })}
      <AbsoluteFill style={{ zIndex: 10 }}>
        <TransLight t={t} />
        {curId !== "salah" ? <Hud t={t} dark={SKY[curId][3]} /> : null}
        <Captions t={t} hide={curId === "salah"} />
        <Grain />
      </AbsoluteFill>
      <Audio src={staticFile("sun_audio.wav")} />
    </AbsoluteFill>
  );
};
