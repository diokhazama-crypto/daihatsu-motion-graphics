import "@fontsource/anton/400.css";
import "@fontsource/montserrat/400.css";
import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/600.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/900.css";
import "@fontsource/playfair-display/400-italic.css";
import "@fontsource/playfair-display/600-italic.css";
import React, { createContext, useContext, useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  OffthreadVideo,
  Sequence,
  continueRender,
  delayRender,
  interpolate,
  random,
  staticFile,
  useCurrentFrame,
} from "remotion";
import type { Bg, Cta, DioConfig, Mode, Scene, Text, Transition } from "./types";

// ================================================================== tema DIO
export const DIO = {
  red: "#E50019",
  redDeep: "#8A000F",
  yellow: "#FFD21F",
  wa: "#25D366",
  head: "Anton, Impact, sans-serif",
  sans: "Montserrat, Arial, sans-serif",
  serif: "'Playfair Display', Georgia, serif",
};
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const outExpo = Easing.out(Easing.exp);
const outQuint = Easing.out(Easing.poly(5));
const outBack = Easing.out(Easing.back(1.15));
const smooth = Easing.bezier(0.65, 0, 0.35, 1);
const glide = Easing.bezier(0.76, 0, 0.24, 1);

// panjang transisi dalam frame @30fps (disesuaikan otomatis ke fps lain)
const TR_LEN: Record<Transition, number> = { cut: 0, flash: 0, zoom: 10, whip: 9, dissolve: 14, slide: 16, black: 20 };
const AUTO: Record<Mode, Transition[]> = {
  jedag: ["zoom", "whip", "flash"],
  elegan: ["dissolve", "slide"],
};

// ================================================================== waktu (ketukan -> frame)
export type Timing = {
  starts: number[]; // frame mulai tiap adegan
  durs: number[];
  ins: Transition[];
  ovs: number[]; // panjang transisi masuk (frame)
  ctaStart: number;
  ctaDur: number;
  total: number;
  beat: number; // panjang 1 ketukan (frame)
  k: number; // fps / 30
};

export const dioTiming = (c: DioConfig): Timing => {
  const fr = (b: number) => Math.round((c.t0 + (b * 60) / c.bpm) * c.fps);
  const k = c.fps / 30;
  let b = 0;
  const starts: number[] = [];
  const ins: Transition[] = [];
  c.scenes.forEach((s, i) => {
    starts.push(i === 0 ? 0 : fr(b));
    ins.push(s.in ?? (i === 0 ? "cut" : AUTO[c.mode][(i - 1) % AUTO[c.mode].length]));
    b += s.beats;
  });
  const ctaStart = fr(b);
  const total = fr(b + c.cta.beats);
  const bounds = [...starts, ctaStart];
  return {
    starts,
    durs: starts.map((s, i) => bounds[i + 1] - s),
    ins,
    ovs: ins.map((t, i) => (i === 0 ? 0 : Math.round(TR_LEN[t] * k))),
    ctaStart,
    ctaDur: total - ctaStart,
    total,
    beat: ((60 / c.bpm) * c.fps),
    k,
  };
};

export const dioDuration = (c: DioConfig) => dioTiming(c).total;

type Ctx = { cfg: DioConfig; tm: Timing; mode: Mode };
const DioCtx = createContext<Ctx>(null as unknown as Ctx);
const useDio = () => useContext(DioCtx);

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all(
      [
        "400 60px Anton",
        "400 60px Montserrat",
        "500 60px Montserrat",
        "600 60px Montserrat",
        "700 60px Montserrat",
        "900 60px Montserrat",
        "italic 400 60px 'Playfair Display'",
        "italic 600 60px 'Playfair Display'",
      ].map((f) => document.fonts.load(f)),
    ).then(() => continueRender(h));
  }, [h]);
};

// ================================================================== latar
const GhostWord: React.FC<{ text: string; color: string; speed: number }> = ({ text, color, speed }) => {
  const g = useCurrentFrame();
  return (
    <div
      style={{
        position: "absolute",
        top: 700,
        left: 0,
        whiteSpace: "nowrap",
        fontFamily: DIO.head,
        fontSize: 520,
        lineHeight: 1,
        color: "transparent",
        WebkitTextStroke: `3px ${color}`,
        transform: `translateX(${-120 - g * speed}px)`,
        letterSpacing: 10,
      }}
    >
      {`${text} ${text} ${text}`}
    </div>
  );
};

const MotionBg: React.FC<{ look: "studio" | "red" | "night" }> = ({ look }) => {
  const g = useCurrentFrame();
  const { cfg, mode, tm } = useDio();
  const fast = mode === "jedag" ? 1 : 0.35;
  const t = g / tm.k; // waktu dalam satuan 30fps
  const model = cfg.brand.model;

  if (look === "red") {
    return (
      <AbsoluteFill style={{ background: `linear-gradient(160deg, ${DIO.red}, ${DIO.redDeep})`, overflow: "hidden" }}>
        <AbsoluteFill
          style={{
            background: "repeating-linear-gradient(-55deg, rgba(255,255,255,0.07) 0 60px, transparent 60px 160px)",
            backgroundPosition: `${t * 6 * fast}px 0`,
          }}
        />
        <GhostWord text={model} color="rgba(0,0,0,0.18)" speed={3 * fast / tm.k} />
        <AbsoluteFill style={{ background: "radial-gradient(ellipse 80% 60% at 50% 40%, rgba(255,255,255,0.18), transparent 70%)" }} />
      </AbsoluteFill>
    );
  }

  if (look === "night") {
    // gelap lembut + bokeh lampu kota (cocok untuk elegan)
    const dots = Array.from({ length: 18 }, (_, i) => {
      const x = random(`bx${i}`) * 1080;
      const y = random(`by${i}`) * 1920;
      const r = 40 + random(`br${i}`) * 120;
      const warm = random(`bc${i}`) > 0.45;
      const drift = (t * (0.3 + random(`bs${i}`) * 0.6) * fast * 2) % 2200;
      return (
        <div
          key={i}
          style={{
            position: "absolute",
            left: ((x + drift) % 1300) - 110,
            top: y,
            width: r,
            height: r,
            borderRadius: "50%",
            background: warm ? "rgba(255,150,60,0.22)" : "rgba(229,0,25,0.20)",
            filter: "blur(18px)",
          }}
        />
      );
    });
    return (
      <AbsoluteFill style={{ background: "linear-gradient(180deg, #0c0d12, #1a0b0e 60%, #07070a)", overflow: "hidden" }}>
        {dots}
        <GhostWord text={model} color="rgba(255,255,255,0.05)" speed={1.2 * fast / tm.k} />
      </AbsoluteFill>
    );
  }

  // studio: lantai grid bergerak + sorot merah
  const sweep = ((t * 4 * fast) % 260) - 80;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse 90% 55% at 50% 30%, #3a0008, #0b0b0d 65%, #050505)", overflow: "hidden" }}>
      <GhostWord text={model} color="rgba(255,255,255,0.07)" speed={2 * fast / tm.k} />
      <div
        style={{
          position: "absolute",
          left: -800,
          right: -800,
          top: 1180,
          height: 1400,
          transformOrigin: "50% 0%",
          transform: "perspective(700px) rotateX(68deg)",
          backgroundImage:
            "linear-gradient(rgba(229,0,25,0.55) 3px, transparent 3px), linear-gradient(90deg, rgba(229,0,25,0.35) 3px, transparent 3px)",
          backgroundSize: "120px 120px",
          backgroundPosition: `0 ${t * 8 * fast}px`,
          maskImage: "linear-gradient(to bottom, transparent, black 30%, black)",
          WebkitMaskImage: "linear-gradient(to bottom, transparent, black 30%, black)",
        }}
      />
      <AbsoluteFill
        style={{
          background: `linear-gradient(105deg, transparent ${sweep}%, rgba(255,255,255,0.10) ${sweep + 8}%, transparent ${sweep + 16}%)`,
        }}
      />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1170, height: 4, background: DIO.red, boxShadow: `0 0 40px 8px ${DIO.red}` }} />
    </AbsoluteFill>
  );
};

const Background: React.FC<{ bg: Bg; dur: number }> = ({ bg, dur }) => {
  const g = useCurrentFrame();
  const { mode, cfg } = useDio();
  // gerak kamera pelan: jedag dorong masuk, elegan tarik mundur
  const sc = mode === "jedag" ? interpolate(g, [0, dur], [1, 1.07], clamp) : interpolate(g, [0, dur], [1.08, 1], clamp);
  if (bg.type === "motion") return <MotionBg look={bg.look ?? (mode === "jedag" ? "studio" : "night")} />;
  const dim = bg.dim ?? 0;
  const media =
    bg.type === "clip" ? (
      <OffthreadVideo
        src={staticFile(bg.src)}
        startFrom={Math.round((bg.t ?? 0) * cfg.fps)}
        playbackRate={bg.rate ?? 1}
        muted
        style={{ width: "100%", height: "100%", objectFit: "cover" }}
      />
    ) : (
      <Img src={staticFile(bg.src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    );
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${sc})` }}>{media}</AbsoluteFill>
      {dim > 0 && <AbsoluteFill style={{ background: `rgba(0,0,0,${dim})` }} />}
    </AbsoluteFill>
  );
};

// ================================================================== adegan + transisi
const SceneLayer: React.FC<{ s: Scene; i: number }> = ({ s, i }) => {
  const local = useCurrentFrame();
  const { tm, mode } = useDio();
  const ov = tm.ovs[i];
  const d = tm.durs[i];
  const tin = tm.ins[i];
  const last = i + 1 >= tm.ins.length;
  const ctaIn: Transition = mode === "jedag" ? "zoom" : "black";
  const nextIn: Transition = last ? ctaIn : tm.ins[i + 1];
  const ovN = last ? Math.round(TR_LEN[ctaIn] * tm.k) : tm.ovs[i + 1];
  const f = local - ov; // 0 = titik potong (tepat di ketukan)
  const dir = i % 2 === 0 ? 1 : -1;

  let opacity = 1;
  let tx = 0;
  let scale = 1;
  let blur = 0;

  // ---- masuk
  if (i === 0) {
    opacity = interpolate(f, [0, 12 * tm.k], [0, 1], { ...clamp, easing: smooth });
  } else if (ov > 0) {
    const p = interpolate(f, [-ov, 0], [0, 1], { ...clamp, easing: tin === "whip" ? glide : smooth });
    if (tin === "dissolve") opacity = p;
    if (tin === "slide") {
      opacity = p;
      tx = (1 - p) * 7 * dir;
    }
    if (tin === "zoom") {
      opacity = p;
      scale = 1.25 - 0.25 * p;
      blur = (1 - p) * 10;
    }
    if (tin === "whip") {
      tx = (1 - p) * 100 * dir;
      blur = Math.sin(p * Math.PI) * 26;
    }
    if (tin === "black") opacity = interpolate(f, [-ov / 2, 0], [0, 1], { ...clamp, easing: smooth });
  }

  // ---- keluar (mengikuti transisi adegan berikutnya)
  if (nextIn && ovN > 0) {
    const e = interpolate(f, [d - ovN, d], [0, 1], { ...clamp, easing: nextIn === "whip" ? glide : smooth });
    if (nextIn === "slide") tx += -e * 5 * dir;
    if (nextIn === "zoom") {
      scale *= 1 + 0.35 * e;
      blur += e * 12;
    }
    if (nextIn === "whip") {
      tx += -e * 100 * -dir; // adegan berikut datang dari arah berlawanan
      blur += Math.sin(e * Math.PI) * 26;
    }
    if (nextIn === "black") opacity *= 1 - interpolate(f, [d - ovN, d - ovN / 2], [0, 1], clamp);
  }

  return (
    <AbsoluteFill style={{ opacity, transform: `translateX(${tx}%) scale(${scale})`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined }}>
      <Sequence from={0} layout="none">
        <Background bg={s.bg} dur={d + ov + ovN} />
      </Sequence>
      {s.text && (
        <Sequence from={ov} layout="none">
          <TextLayer t={s.text} d={d - ovN} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};

// ================================================================== efek global
const Flash: React.FC = () => {
  const g = useCurrentFrame();
  const { tm, mode } = useDio();
  let a = 0;
  tm.starts.forEach((s, i) => {
    if (tm.ins[i] === "flash" && g >= s - 3 && g < s + 16 * tm.k) {
      a = Math.max(a, interpolate(g - s, [-3, 0, 14 * tm.k], [0, mode === "jedag" ? 0.55 : 0.25, 0], { ...clamp, easing: smooth }));
    }
  });
  return <AbsoluteFill style={{ background: "#fff", opacity: a, pointerEvents: "none" }} />;
};

const LightLeak: React.FC = () => {
  const g = useCurrentFrame();
  const { cfg, tm } = useDio();
  let el: React.ReactNode = null;
  cfg.scenes.forEach((s, i) => {
    if (!s.leak) return;
    const l = (g - tm.starts[i]) / tm.k;
    if (l >= 0 && l < 26) {
      const x = interpolate(l, [0, 26], [-40, 140]);
      const o = interpolate(l, [0, 4, 18, 26], [0, 0.85, 0.5, 0]);
      el = (
        <AbsoluteFill
          style={{
            mixBlendMode: "screen",
            opacity: o,
            background: `radial-gradient(ellipse 55% 80% at ${x}% 40%, rgba(255,120,30,0.95), rgba(229,0,25,0.55) 40%, transparent 70%)`,
          }}
        />
      );
    }
  });
  return <>{el}</>;
};

const Grade: React.FC = () => {
  const { mode } = useDio();
  if (mode === "jedag") {
    return (
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 85% 70% at 50% 45%, transparent 55%, rgba(0,0,0,0.55) 100%), linear-gradient(to bottom, rgba(0,0,0,0.35), transparent 18%, transparent 70%, rgba(0,0,0,0.45))",
        }}
      />
    );
  }
  return (
    <>
      <AbsoluteFill style={{ background: "linear-gradient(160deg, rgba(255,170,90,0.10), rgba(0,0,0,0) 45%, rgba(20,70,110,0.16))", mixBlendMode: "soft-light" }} />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse 90% 75% at 50% 45%, transparent 50%, rgba(0,0,0,0.5) 100%), linear-gradient(to bottom, rgba(0,0,0,0.30), transparent 22%, transparent 55%, rgba(0,0,0,0.62))",
        }}
      />
    </>
  );
};

const Grain: React.FC = () => {
  const g = useCurrentFrame();
  return (
    <AbsoluteFill
      style={{
        backgroundImage: `url(${staticFile("grain.png")})`,
        backgroundPosition: `${Math.floor(random(`gx${g}`) * 512)}px ${Math.floor(random(`gy${g}`) * 512)}px`,
        opacity: 0.07,
        mixBlendMode: "overlay",
      }}
    />
  );
};

// label merek kecil di kiri atas (di bawah area UI TikTok)
const BrandTag: React.FC = () => {
  const g = useCurrentFrame();
  const { cfg, tm, mode } = useDio();
  const from = tm.starts[1] ?? 0;
  if (g < from || g >= tm.ctaStart) return null;
  const inA = interpolate(g - from, [6, 18].map((x) => x * tm.k), [0, 1], { ...clamp, easing: outExpo });
  const outA = interpolate(g, [tm.ctaStart - 8 * tm.k, tm.ctaStart], [1, 0], clamp);
  const jedag = mode === "jedag";
  return (
    <div
      style={{
        position: "absolute",
        top: 250,
        left: 60,
        display: "flex",
        opacity: inA * outA * (jedag ? 1 : 0.9),
        transform: `translateX(${(1 - inA) * -60}px)`,
        fontFamily: DIO.sans,
        fontWeight: jedag ? 900 : 600,
        fontSize: jedag ? 34 : 26,
        letterSpacing: jedag ? 3 : 8,
        boxShadow: jedag ? "0 6px 24px rgba(0,0,0,0.35)" : "none",
      }}
    >
      <div style={{ background: DIO.red, color: "#fff", padding: jedag ? "10px 18px" : "8px 16px" }}>{cfg.brand.make}</div>
      <div
        style={{
          background: jedag ? "#fff" : "rgba(0,0,0,0.25)",
          color: jedag ? "#111" : "#fff",
          padding: jedag ? "10px 18px" : "8px 16px",
          border: jedag ? "none" : "1px solid rgba(255,255,255,0.5)",
        }}
      >
        {cfg.brand.model}
      </div>
    </div>
  );
};

// ================================================================== teks
const shadowJ = "0 10px 0 rgba(0,0,0,0.35), 0 0 40px rgba(0,0,0,0.55)";
const shadowE = "0 4px 30px rgba(0,0,0,0.45)";

// teks muncul dari balik garis (mask reveal)
const Reveal: React.FC<{ p: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ p, children, style }) => (
  <div style={{ overflow: "hidden", padding: "0 12px", ...style }}>
    <div style={{ transform: `translateY(${(1 - p) * 110}%)`, opacity: Math.min(1, p * 1.6) }}>{children}</div>
  </div>
);

const Words: React.FC<{ text: string; start: number; style: React.CSSProperties }> = ({ text, start, style }) => {
  const f = useCurrentFrame();
  const { tm } = useDio();
  return (
    <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: "0 0.28em", ...style }}>
      {text.split(" ").map((w, k) => {
        const s = (start + k * 4) * tm.k;
        const p = interpolate(f, [s, s + 16 * tm.k], [0, 1], { ...clamp, easing: outQuint });
        return (
          <span key={k} style={{ display: "inline-block", opacity: p, transform: `translateY(${(1 - p) * 26}px)`, filter: `blur(${(1 - p) * 6}px)` }}>
            {w}
          </span>
        );
      })}
    </div>
  );
};

const TextLayer: React.FC<{ t: Text; d: number }> = ({ t, d }) => {
  const { mode } = useDio();
  return mode === "jedag" ? <TextJedag t={t} d={d} /> : <TextElegan t={t} d={d} />;
};

// ---------------------------------------------------------------- teks mode jedag
const TextJedag: React.FC<{ t: Text; d: number }> = ({ t, d }) => {
  const f = useCurrentFrame();
  const { tm } = useDio();
  const K = tm.k;
  const at = (s: number, len = 9) => interpolate(f, [s * K, (s + len) * K], [0, 1], { ...clamp, easing: outExpo });
  const out = interpolate(f, [d - 7 * K, d], [1, 0], { ...clamp, easing: smooth });

  if (t.style === "kicker") {
    const hl = t.hl ?? 1;
    return (
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out, top: -120 }}>
        {t.lines.map((ln, i) => (
          <div key={i} style={{ overflow: "hidden", padding: "0 10px" }}>
            <div
              style={{
                fontFamily: DIO.head,
                fontSize: 132,
                lineHeight: 1.08,
                color: i === hl ? "#111" : "#fff",
                background: i === hl ? DIO.yellow : "transparent",
                padding: i === hl ? "0 26px" : 0,
                transform: `translateY(${(1 - at(i * 7)) * 110}%)`,
                textShadow: i === hl ? "none" : shadowJ,
                letterSpacing: 2,
              }}
            >
              {ln}
            </div>
          </div>
        ))}
      </AbsoluteFill>
    );
  }

  if (t.style === "title") {
    const sc = interpolate(f, [0, 14 * K], [1.3, 1], { ...clamp, easing: outExpo });
    const size = t.main.length > 8 ? 190 : 230;
    return (
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out, top: -80 }}>
        {t.top && (
          <div style={{ fontFamily: DIO.sans, fontWeight: 900, fontSize: 44, letterSpacing: 14, color: "#fff", opacity: at(2), marginBottom: 6, textShadow: shadowJ }}>
            {t.top}
          </div>
        )}
        <div
          style={{
            fontFamily: DIO.head,
            fontSize: size,
            lineHeight: 1,
            color: "#fff",
            whiteSpace: "nowrap",
            letterSpacing: interpolate(f, [0, 30 * K], [6, 12], clamp),
            transform: `scale(${sc})`,
            opacity: at(0, 4),
            textShadow: shadowJ,
          }}
        >
          {t.main}
        </div>
        <div style={{ width: 520 * at(4, 16), height: 12, background: DIO.red, marginTop: 22 }} />
        {t.sub && (
          <div
            style={{
              fontFamily: DIO.sans,
              fontWeight: 900,
              fontSize: 52,
              letterSpacing: 6,
              color: "#111",
              background: "#fff",
              padding: "8px 26px",
              marginTop: 26,
              opacity: at(8),
              transform: `translateY(${(1 - at(8)) * 30}px)`,
            }}
          >
            {t.sub}
          </div>
        )}
      </AbsoluteFill>
    );
  }

  if (t.style === "word") {
    const gap = Math.min(tm.beat / K, (d / K) / (t.lines.length + 1));
    return (
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out, top: -60 }}>
        {t.lines.map((ln, i) => {
          const p = interpolate(f, [i * gap * K, (i * gap + 8) * K], [0, 1], { ...clamp, easing: outBack });
          const second = i % 2 === 1;
          return (
            <div
              key={i}
              style={{
                fontFamily: DIO.head,
                fontSize: Math.min(210, Math.floor(1000 / (ln.length * 0.5))),
                lineHeight: 1.05,
                color: second ? "#111" : "#fff",
                background: second ? DIO.yellow : "transparent",
                padding: second ? "0 28px" : 0,
                letterSpacing: 4,
                whiteSpace: "nowrap",
                textShadow: second ? "none" : shadowJ,
                opacity: Math.min(1, p * 2),
                transform: `scale(${1.6 - 0.6 * p})`,
              }}
            >
              {ln}
            </div>
          );
        })}
      </AbsoluteFill>
    );
  }

  if (t.style === "chip") {
    const gap = Math.max(6, (d / K - 12) / t.items.length);
    return (
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out, top: -40 }}>
        <div style={{ overflow: "hidden", marginBottom: 30 }}>
          <div
            style={{
              fontFamily: DIO.sans,
              fontWeight: 900,
              fontSize: 46,
              letterSpacing: 10,
              color: "#fff",
              background: DIO.red,
              padding: "12px 34px",
              transform: `translateY(${(1 - at(0)) * 120}%)`,
            }}
          >
            {t.head}
          </div>
        </div>
        {t.items.map((it, i) => {
          const p = interpolate(f, [(4 + i * gap) * K, (4 + i * gap + 10) * K], [0, 1], { ...clamp, easing: outBack });
          return (
            <div
              key={i}
              style={{
                fontFamily: DIO.head,
                fontSize: 104,
                lineHeight: 1.1,
                color: "#111",
                background: "#fff",
                padding: "2px 34px",
                margin: "10px 0",
                letterSpacing: 3,
                opacity: Math.min(1, p * 2),
                transform: `translateX(${(1 - p) * (i % 2 ? 80 : -80)}px) scale(${0.7 + 0.3 * p}) rotate(${(i % 2 ? 1.5 : -1.5) * p}deg)`,
                boxShadow: "0 10px 0 rgba(0,0,0,0.35)",
              }}
            >
              {it}
            </div>
          );
        })}
      </AbsoluteFill>
    );
  }

  if (t.style === "lower") {
    return (
      <AbsoluteFill style={{ justifyContent: "flex-end", paddingLeft: 70, paddingBottom: 520, opacity: out }}>
        <div style={{ overflow: "hidden", alignSelf: "flex-start" }}>
          <div
            style={{
              fontFamily: DIO.sans,
              fontWeight: 900,
              fontSize: 38,
              letterSpacing: 8,
              color: "#fff",
              background: DIO.red,
              padding: "10px 24px",
              transform: `translateY(${(1 - at(0)) * 120}%)`,
            }}
          >
            {t.cat}
          </div>
        </div>
        <Reveal p={at(4, 12)} style={{ padding: 0, marginTop: 10 }}>
          <div style={{ fontFamily: DIO.head, fontSize: 124, lineHeight: 1.05, color: "#fff", letterSpacing: 2, textShadow: shadowJ }}>{t.main.toUpperCase()}</div>
        </Reveal>
        {t.sub && (
          <div style={{ fontFamily: DIO.sans, fontWeight: 800, fontSize: 46, color: DIO.yellow, marginTop: 8, opacity: at(10), textShadow: shadowJ }}>{t.sub}</div>
        )}
      </AbsoluteFill>
    );
  }

  // statement
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", opacity: out, top: -80 }}>
      <Reveal p={at(0, 12)}>
        <div style={{ fontFamily: DIO.head, fontSize: 120, color: "#fff", letterSpacing: 2, textShadow: shadowJ, lineHeight: 1.1 }}>{t.a.toUpperCase()}</div>
      </Reveal>
      <div
        style={{
          fontFamily: DIO.head,
          fontSize: 150,
          color: "#111",
          background: DIO.yellow,
          padding: "0 30px",
          lineHeight: 1.1,
          letterSpacing: 3,
          marginTop: 12,
          transform: `scale(${interpolate(f, [8 * K, 20 * K], [0.6, 1], { ...clamp, easing: outBack })})`,
          opacity: at(8, 6),
        }}
      >
        {t.b.toUpperCase()}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- teks mode elegan
const TextElegan: React.FC<{ t: Text; d: number }> = ({ t, d }) => {
  const f = useCurrentFrame();
  const { tm } = useDio();
  const K = tm.k;
  const at = (s: number, len = 22) => interpolate(f, [s * K, (s + len) * K], [0, 1], { ...clamp, easing: outQuint });
  const out = interpolate(f, [d - 14 * K, d], [1, 0], { ...clamp, easing: smooth });
  const rise = (p: number) => ({ opacity: p, transform: `translateY(${(1 - p) * 22}px)` });

  if (t.style === "kicker" || t.style === "statement") {
    const a = t.style === "kicker" ? t.lines[0] : t.a;
    const b = t.style === "kicker" ? t.lines.slice(1).join(" ") : t.b;
    return (
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 640, opacity: out, textShadow: shadowE }}>
        <Words text={a} start={0} style={{ fontFamily: DIO.serif, fontStyle: "italic", fontWeight: 400, fontSize: 80, color: "#fff" }} />
        <Words
          text={b}
          start={14}
          style={{
            fontFamily: DIO.sans,
            fontWeight: t.style === "statement" ? 700 : 600,
            fontSize: t.style === "statement" ? 96 : 56,
            color: "#fff",
            maxWidth: 920,
            textAlign: "center",
            lineHeight: 1.25,
            marginTop: 14,
          }}
        />
      </AbsoluteFill>
    );
  }

  if (t.style === "title" || t.style === "word") {
    const main = t.style === "title" ? t.main : t.lines.join(" ");
    const ls = interpolate(f, [0, d], [26, 14]);
    return (
      <AbsoluteFill style={{ alignItems: "center", paddingTop: 520, opacity: out, textShadow: shadowE }}>
        {t.style === "title" && t.top && (
          <div style={{ fontFamily: DIO.sans, fontWeight: 500, fontSize: 36, letterSpacing: 18, color: "#fff", marginLeft: 18, opacity: at(0, 24) }}>{t.top}</div>
        )}
        <Reveal p={at(6, 24)} style={{ marginTop: 6 }}>
          <div style={{ fontFamily: DIO.sans, fontWeight: 700, fontSize: main.length > 9 ? 104 : 132, letterSpacing: ls, marginLeft: ls, color: "#fff", lineHeight: 1.15, whiteSpace: "nowrap" }}>
            {main}
          </div>
        </Reveal>
        <div style={{ width: 260 * at(16, 26), height: 4, background: DIO.red, margin: "22px 0 26px" }} />
        {t.style === "title" && t.sub && (
          <div style={{ fontFamily: DIO.serif, fontStyle: "italic", fontSize: 52, color: "#fff", ...rise(at(22, 24)) }}>{t.sub}</div>
        )}
      </AbsoluteFill>
    );
  }

  if (t.style === "chip") {
    const gap = Math.max(8, (d / K - 30) / t.items.length);
    return (
      <AbsoluteFill style={{ justifyContent: "center", paddingLeft: 110, opacity: out, textShadow: shadowE }}>
        <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 32, letterSpacing: 14, color: "#fff", ...rise(at(0)) }}>{t.head}</div>
        <div style={{ width: 180 * at(6, 26), height: 3, background: DIO.red, margin: "20px 0 34px" }} />
        {t.items.map((it, i) => {
          const p = at(10 + i * gap, 24);
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: 26, margin: "14px 0", opacity: p, transform: `translateX(${(1 - p) * -40}px)` }}>
              <div style={{ width: 14, height: 14, background: DIO.red, transform: "rotate(45deg)" }} />
              <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 64, color: "#fff" }}>{it}</div>
            </div>
          );
        })}
      </AbsoluteFill>
    );
  }

  // lower third
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", paddingLeft: 90, paddingBottom: 540, opacity: out, textShadow: shadowE }}>
      <div style={{ display: "flex", alignItems: "stretch", gap: 28 }}>
        <div style={{ width: 6, background: DIO.red, transform: `scaleY(${at(0, 20)})`, transformOrigin: "top" }} />
        <div>
          <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 28, letterSpacing: 10, color: "#fff", opacity: at(4) * 0.9 }}>{t.cat}</div>
          <Reveal p={at(8, 24)} style={{ padding: 0, marginTop: 8 }}>
            <div style={{ fontFamily: DIO.sans, fontWeight: 700, fontSize: 76, color: "#fff", lineHeight: 1.15 }}>{t.main}</div>
          </Reveal>
          {t.sub && <div style={{ fontFamily: DIO.serif, fontStyle: "italic", fontSize: 46, color: "rgba(255,255,255,0.9)", marginTop: 6, ...rise(at(16)) }}>{t.sub}</div>}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ================================================================== penutup (CTA)
const WaIcon: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <path d="M50 8a42 42 0 0 0-36 63.6L8 92l21-5.6A42 42 0 1 0 50 8z" fill="#fff" />
    <path
      d="M36 30c-2 0-5 2-5 7 0 6 5 13 11 19s13 11 19 11c5 0 7-3 7-5v-4c0-1-1-2-2-2l-8-3c-1 0-2 0-3 1l-3 3c-5-2-10-7-12-12l3-3c1-1 1-2 1-3l-3-8c0-1-1-2-2-2z"
      fill={DIO.wa}
    />
  </svg>
);

const CtaJedag: React.FC<{ c: Cta; d: number }> = ({ c, d }) => {
  const f = useCurrentFrame();
  const { tm } = useDio();
  const K = tm.k;
  const step = (i: number) => interpolate(f, [i * tm.beat * 0.5, i * tm.beat * 0.5 + 9 * K], [0, 1], { ...clamp, easing: outExpo });
  const pop = (i: number) => interpolate(f, [i * tm.beat * 0.5, i * tm.beat * 0.5 + 12 * K], [0.6, 1], { ...clamp, easing: outBack });
  const glow = 0.5 + 0.5 * Math.sin(f / (5 * K));
  const endFade = interpolate(f, [d - 20 * K, d], [1, 0], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 320, opacity: endFade }}>
      <div style={{ overflow: "hidden" }}>
        <div style={{ fontFamily: DIO.sans, fontWeight: 900, fontSize: 44, letterSpacing: 8, color: "#fff", background: DIO.red, padding: "12px 34px", transform: `translateY(${(1 - step(0)) * 120}%)` }}>
          {c.head}
        </div>
      </div>
      <div style={{ fontFamily: DIO.head, fontSize: 190, lineHeight: 1, marginTop: 40, color: "#fff", textShadow: shadowJ, transform: `scale(${pop(1)})`, opacity: step(1), letterSpacing: 6 }}>
        {c.promo[0]}
      </div>
      {c.promo.slice(1).map((p, i) => (
        <div key={i} style={{ fontFamily: DIO.head, fontSize: 90, lineHeight: 1.1, color: "#111", background: DIO.yellow, padding: "4px 28px", marginTop: 18, transform: `scale(${pop(2 + i)})`, opacity: step(2 + i), letterSpacing: 3 }}>
          {p}
        </div>
      ))}
      <div style={{ width: 760 * step(3), height: 6, background: "rgba(255,255,255,0.85)", margin: "60px 0 40px" }} />
      <div style={{ fontFamily: DIO.sans, fontWeight: 800, fontSize: 42, color: "#ddd", letterSpacing: 10, opacity: step(4) }}>HUBUNGI</div>
      <div style={{ fontFamily: DIO.head, fontSize: 150, color: "#fff", textShadow: shadowJ, letterSpacing: 6, opacity: step(4), transform: `translateY(${(1 - step(4)) * 40}px)` }}>{c.name}</div>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 22,
          marginTop: 26,
          background: DIO.wa,
          borderRadius: 999,
          padding: "20px 46px 20px 26px",
          transform: `scale(${pop(5)})`,
          opacity: step(5),
          boxShadow: `0 0 ${30 + 40 * glow}px rgba(37,211,102,${0.45 + 0.4 * glow})`,
        }}
      >
        <WaIcon size={86} />
        <div style={{ fontFamily: DIO.sans, fontWeight: 900, fontSize: 70, color: "#fff", letterSpacing: 2 }}>{c.phone}</div>
      </div>
      {c.note && <div style={{ fontFamily: DIO.sans, fontWeight: 800, fontSize: 44, color: "#fff", marginTop: 34, opacity: step(6), letterSpacing: 2 }}>{c.note}</div>}
      {c.fine && <div style={{ fontFamily: DIO.sans, fontWeight: 500, fontSize: 24, color: "rgba(255,255,255,0.6)", marginTop: 30, opacity: step(7) }}>{c.fine}</div>}
    </AbsoluteFill>
  );
};

const CtaElegan: React.FC<{ c: Cta; d: number }> = ({ c, d }) => {
  const f = useCurrentFrame();
  const { tm } = useDio();
  const K = tm.k;
  const at = (s: number, len = 22) => interpolate(f, [s * K, (s + len) * K], [0, 1], { ...clamp, easing: outQuint });
  const rise = (p: number) => ({ opacity: p, transform: `translateY(${(1 - p) * 22}px)` });
  const fadeOut = interpolate(f, [d - 22 * K, d], [1, 0], { ...clamp, easing: smooth });
  const [b1, ...rest] = c.brand.split(" ");
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 360, opacity: fadeOut, textShadow: shadowE }}>
      <div style={{ fontFamily: DIO.sans, fontWeight: 500, fontSize: 34, letterSpacing: 18, color: "#fff", marginLeft: 18, ...rise(at(10, 24)) }}>{b1}</div>
      <Reveal p={at(14, 26)} style={{ marginTop: 4 }}>
        <div style={{ fontFamily: DIO.sans, fontWeight: 700, fontSize: 136, letterSpacing: 16, color: "#fff", marginLeft: 16, lineHeight: 1.1 }}>{rest.join(" ")}</div>
      </Reveal>
      {c.tag && <div style={{ fontFamily: DIO.serif, fontStyle: "italic", fontSize: 54, color: "#fff", marginTop: 6, ...rise(at(24, 24)) }}>{c.tag}</div>}
      <div style={{ width: 700 * at(32, 30), height: 2, background: "rgba(255,255,255,0.55)", margin: "56px 0 44px" }} />
      <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 30, letterSpacing: 4, color: "#fff", background: DIO.red, padding: "10px 24px", ...rise(at(40)) }}>{c.head}</div>
      <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 46, color: "#fff", marginTop: 22, ...rise(at(46)) }}>{c.promo.join("  ·  ")}</div>
      <div style={{ fontFamily: DIO.sans, fontWeight: 500, fontSize: 28, letterSpacing: 6, color: "rgba(255,255,255,0.75)", marginTop: 70, ...rise(at(56)) }}>INFORMASI & PEMESANAN</div>
      <div style={{ fontFamily: DIO.sans, fontWeight: 700, fontSize: 84, letterSpacing: 6, color: "#fff", marginTop: 8, ...rise(at(60)) }}>{c.name}</div>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 20,
          marginTop: 24,
          padding: "16px 40px 16px 22px",
          border: "2px solid rgba(255,255,255,0.85)",
          borderRadius: 999,
          background: "rgba(0,0,0,0.25)",
          ...rise(at(66)),
        }}
      >
        <WaIcon size={64} />
        <div style={{ fontFamily: DIO.sans, fontWeight: 600, fontSize: 56, letterSpacing: 3, color: "#fff" }}>{c.phone}</div>
      </div>
      {c.fine && <div style={{ fontFamily: DIO.sans, fontWeight: 500, fontSize: 24, color: "rgba(255,255,255,0.6)", marginTop: 40, ...rise(at(74, 20)) }}>{c.fine}</div>}
    </AbsoluteFill>
  );
};

const CtaLayer: React.FC = () => {
  const local = useCurrentFrame();
  const { cfg, tm, mode } = useDio();
  const ov = Math.round(TR_LEN[mode === "jedag" ? "zoom" : "black"] * tm.k);
  const fadeIn = interpolate(local, [0, ov], [0, 1], { ...clamp, easing: smooth });
  const bg: Bg = cfg.cta.bg ?? { type: "motion", look: mode === "jedag" ? "red" : "night" };
  return (
    <AbsoluteFill style={{ opacity: fadeIn }}>
      <Background bg={bg} dur={tm.ctaDur + ov} />
      <AbsoluteFill style={{ background: "rgba(0,0,0,0.35)" }} />
      <Sequence from={ov} layout="none">
        {mode === "jedag" ? <CtaJedag c={cfg.cta} d={tm.ctaDur} /> : <CtaElegan c={cfg.cta} d={tm.ctaDur} />}
      </Sequence>
    </AbsoluteFill>
  );
};

// ================================================================== komposisi utama
export const DioStyle: React.FC<DioConfig> = (cfg) => {
  useFonts();
  const tm = dioTiming(cfg);
  const mode = cfg.mode;
  const ctaOv = Math.round(TR_LEN[mode === "jedag" ? "zoom" : "black"] * tm.k);
  return (
    <DioCtx.Provider value={{ cfg, tm, mode }}>
      <AbsoluteFill style={{ background: "#000" }}>
        {cfg.scenes.map((s, i) => {
          const from = tm.starts[i] - tm.ovs[i];
          const nextOv = i + 1 < tm.ovs.length ? tm.ovs[i + 1] : ctaOv;
          return (
            <Sequence key={i} from={from} durationInFrames={tm.ovs[i] + tm.durs[i] + nextOv}>
              <SceneLayer s={s} i={i} />
            </Sequence>
          );
        })}
        <Sequence from={tm.ctaStart - ctaOv} durationInFrames={tm.ctaDur + ctaOv}>
          <CtaLayer />
        </Sequence>
        <Grade />
        {mode === "elegan" && <Grain />}
        <LightLeak />
        <Flash />
        <BrandTag />
        {cfg.music && <Audio src={staticFile(cfg.music)} />}
      </AbsoluteFill>
    </DioCtx.Provider>
  );
};
