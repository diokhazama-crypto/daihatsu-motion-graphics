import "@fontsource/barlow-condensed/700.css";
import "@fontsource/barlow-condensed/800.css";
import React from "react";
import { AbsoluteFill, Audio, Easing, staticFile, interpolate, Sequence, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Cewek, Cowok, O, ArmPose, Eyes, Mouth } from "./Karakter";
import { Botol, Defs, Kantor, Kursi, Meja, MejaRias, Panggung, SemakBunga } from "./Latar";

export const FONT = "'Barlow Condensed', sans-serif";
export const YELLOW = "#ffd54f";
export const PINK = "#e8336e";

// Kedip mata alami: tiap ~2,7 dtk, 4 frame
export const kedip = (f: number, offset = 0) => (f + offset) % 82 < 4;

export const useSpring = (start: number, cfg = { damping: 12, stiffness: 160 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - start, fps, config: cfg });
};

// ===================== OVERLAY =====================
export const Badge: React.FC = () => (
  <div
    style={{
      position: "absolute",
      left: 40,
      top: 60,
      background: "#221f42",
      color: "#fff",
      fontFamily: FONT,
      fontWeight: 700,
      fontSize: 30,
      padding: "8px 26px 8px 20px",
      borderRadius: 40,
      display: "flex",
      alignItems: "center",
      gap: 14,
      letterSpacing: 0.5,
    }}
  >
    <span style={{ width: 14, height: 14, borderRadius: 7, background: YELLOW, display: "inline-block" }} />
    KOK BARU NGEH
  </div>
);

export const CaptionArea: React.FC = () => (
  <div
    style={{
      position: "absolute",
      left: 0,
      right: 0,
      bottom: 0,
      height: 560,
      background: "linear-gradient(to bottom, rgba(34,31,70,0) 0%, rgba(34,31,70,0.92) 32%, #1c1a3a 60%)",
    }}
  />
);

export const Caption: React.FC<{ a: string; b: string; c?: string; dur: number }> = ({ a, b, c, dur }) => {
  const f = useCurrentFrame();
  const s1 = useSpring(0);
  const s2 = useSpring(5);
  const out = interpolate(f, [dur - 6, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const line = (txt: string, s: number, color: string, size: number) => (
    <div
      style={{
        fontFamily: FONT,
        fontWeight: 800,
        fontSize: size,
        color,
        lineHeight: 1.08,
        textTransform: "uppercase",
        transform: `translateY(${(1 - s) * 40}px) scale(${0.8 + s * 0.2})`,
        opacity: Math.min(1, s * 1.5),
        textShadow: "0 4px 0 rgba(0,0,0,0.25)",
      }}
    >
      {txt}
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 1560, textAlign: "center", opacity: out }}>
      {line(a, s1, "#fff", a.length > 22 ? 68 : 80)}
      {line(b, s2, YELLOW, b.length > 22 ? 72 : 88)}
      {c && <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 40, color: "#fff", marginTop: 16, opacity: s2 }}>{c}</div>}
    </div>
  );
};

export const Bubble: React.FC<{ x: number; y: number; text: string; color?: string; hideAt?: number; tail?: "left" | "right" }> = ({
  x,
  y,
  text,
  color = O,
  hideAt = 9999,
  tail = "left",
}) => {
  const f = useCurrentFrame();
  const s = useSpring(0, { damping: 9, stiffness: 200 });
  const hide = interpolate(f, [hideAt, hideAt + 6], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const bob = Math.sin(f / 10) * 4;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y + bob,
        transform: `translate(-50%, -50%) scale(${s * hide})`,
        transformOrigin: tail === "left" ? "30% 120%" : "70% 120%",
      }}
    >
      <div
        style={{
          background: "#fff",
          border: `6px solid ${O}`,
          borderRadius: 34,
          padding: "16px 40px",
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 50,
          color,
          whiteSpace: "nowrap",
          boxShadow: "0 8px 0 rgba(43,33,64,0.15)",
        }}
      >
        {text}
      </div>
      <svg width={60} height={44} style={{ position: "absolute", left: tail === "left" ? "28%" : "62%", top: "100%", marginTop: -7 }}>
        <path d="M4 0 L30 40 L44 0" fill="#fff" stroke={O} strokeWidth={6} strokeLinejoin="round" />
        <rect x={8} y={0} width={32} height={8} fill="#fff" />
      </svg>
    </div>
  );
};

const HEART = "M50 88 C20 65 4 48 4 30 C4 15 16 5 29 5 C39 5 46 11 50 19 C54 11 61 5 71 5 C84 5 96 15 96 30 C96 48 80 65 50 88 Z";

export const Hearts: React.FC<{ x: number; y: number; starts: number[] }> = ({ x, y, starts }) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      {starts.map((st, i) => {
        const t = f - st;
        if (t < 0 || t > 60) return null;
        const p = t / 60;
        const sc = interpolate(t, [0, 8], [0, 1], { extrapolateRight: "clamp" }) * (i % 2 ? 0.45 : 0.6);
        const hx = x + (i % 3 - 1) * 70 + Math.sin(t / 7 + i) * 18;
        const hy = y - p * 220;
        return (
          <g key={i} transform={`translate(${hx} ${hy}) scale(${sc}) translate(-50 -50)`} opacity={1 - p * p}>
            <path d={HEART} fill="#ff3d6e" stroke={O} strokeWidth={8} />
            <ellipse cx={30} cy={28} rx={10} ry={7} fill="#fff" opacity={0.7} />
          </g>
        );
      })}
    </svg>
  );
};

const STAR = "M0 -1 C0.1 -0.1 0.1 -0.1 1 0 C0.1 0.1 0.1 0.1 0 1 C-0.1 0.1 -0.1 0.1 -1 0 C-0.1 -0.1 -0.1 -0.1 0 -1 Z";

// Jejak aroma: kurva bergelombang dengan gradasi + kilauan yang mengalir
export const JejakWangi: React.FC<{ from: [number, number]; to: [number, number]; start: number; amp?: number }> = ({ from, to, start, amp = 40 }) => {
  const f = useCurrentFrame();
  const t = f - start;
  if (t < 0) return null;
  const reveal = interpolate(t, [0, 24], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  const [x0, y0] = from;
  const [x1, y1] = to;
  const dx = x1 - x0;
  const dy = y1 - y0;
  const len = Math.hypot(dx, dy);
  const nx = -dy / len;
  const ny = dx / len;
  const pt = (u: number, ph: number, a: number) => {
    const off = Math.sin(u * Math.PI * 2.2 + ph) * a * Math.sin(u * Math.PI);
    return [x0 + dx * u + nx * off, y0 + dy * u + ny * off];
  };
  const strand = (ph: number, a: number) =>
    Array.from({ length: 50 }, (_, i) => {
      const [x, y] = pt((i / 49) * reveal, ph, a);
      return `${i ? "L" : "M"}${x.toFixed(1)} ${y.toFixed(1)}`;
    }).join(" ");
  const ph = -t / 7;
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id={`wg${start}`} gradientUnits="userSpaceOnUse" x1={x0} y1={y0} x2={x1} y2={y1}>
          <stop offset="0" stopColor="#ff9ec4" stopOpacity={0.2} />
          <stop offset="0.5" stopColor="#ffd1e3" />
          <stop offset="1" stopColor="#ffe28a" />
        </linearGradient>
        <filter id="glow">
          <feGaussianBlur stdDeviation="6" />
        </filter>
      </defs>
      <path d={strand(ph, amp)} stroke="#fff" strokeWidth={22} fill="none" opacity={0.6} filter="url(#glow)" strokeLinecap="round" />
      <path d={strand(ph, amp)} stroke={`url(#wg${start})`} strokeWidth={9} fill="none" strokeLinecap="round" />
      <path d={strand(ph + 1.4, amp * 0.7)} stroke="#ff8fb8" strokeWidth={5} fill="none" strokeLinecap="round" opacity={0.85} />
      <path d={strand(ph + 2.6, amp * 0.5)} stroke="#ffe9a8" strokeWidth={4} fill="none" strokeLinecap="round" />
      {Array.from({ length: 9 }).map((_, i) => {
        const u = ((t / 50 + i / 9) % 1) * reveal;
        const [x, y] = pt(u, ph + i, amp * 0.8);
        const s = (8 + (i % 3) * 5) * (0.6 + 0.4 * Math.sin(t / 3 + i * 2));
        return <path key={i} d={STAR} transform={`translate(${x} ${y}) scale(${s})`} fill={i % 2 ? "#fff" : "#ffe28a"} />;
      })}
    </svg>
  );
};

// Kilauan yang melayang pelan di seluruh layar
export const Debu: React.FC<{ color?: string }> = ({ color = "#fff" }) => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: 22 }).map((_, i) => {
        const x = (i * 211) % 1080;
        const y = ((i * 337 + 1500 - f * (0.6 + (i % 4) * 0.25)) % 1500 + 1500) % 1500;
        const s = 5 + (i % 3) * 3;
        return <path key={i} d={STAR} transform={`translate(${x} ${y}) scale(${s * (0.5 + 0.5 * Math.abs(Math.sin(f / 9 + i)))})`} fill={color} opacity={0.75} />;
      })}
    </svg>
  );
};

export const XF = 10; // panjang crossfade antar adegan

// Gerakan kamera pelan (zoom pelan, tanpa getar)
export const Kamera: React.FC<{ dur: number; from?: number; to?: number; origin: string; fade?: number; children: React.ReactNode }> = ({ dur, from = 1, to = 1.05, origin, fade = XF, children }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, dur], [from, to], { extrapolateRight: "clamp", easing: Easing.inOut(Easing.sin) });
  const fadeIn = fade > 0 ? interpolate(f, [0, fade], [0, 1], { extrapolateRight: "clamp" }) : 1;
  return (
    <AbsoluteFill style={{ opacity: fadeIn, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${s})`, transformOrigin: origin }}>{children}</AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, rgba(0,0,0,0) 55%, rgba(30,20,60,0.28) 100%)" }} />
    </AbsoluteFill>
  );
};

// ===================== ADEGAN 1: KANTOR =====================
const ADEGAN1 = 175;
const Adegan1: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const masuk = spring({ frame: f, fps, config: { damping: 16, stiffness: 90 } });
  const walk = f < 24 ? Math.abs(Math.sin(f / 3)) * -14 : 0;
  const napas = Math.sin(f / 12) * 4;

  const cowokMouth: Mouth = f < 64 ? "flat" : f < 78 ? "o" : "grin";
  const cowokEyes: Eyes = kedip(f, 30) && f < 64 ? "closed" : "open";
  const cowokBlush = interpolate(f, [64, 85], [0.2, 0.85], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const cowokTilt = interpolate(f, [70, 90], [0, -6], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill>
      <Kamera dur={ADEGAN1} origin="60% 45%">
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <Defs />
          <Kantor f={f} />
          <Kursi />
          <g transform={`translate(600 ${480 + Math.sin(f / 14) * 3}) rotate(${cowokTilt} 200 300)`}>
            <Cowok eyes={cowokEyes} mouth={cowokMouth} blush={cowokBlush} />
          </g>
          <Meja />
          <g transform={`translate(${-430 + masuk * 470} ${430 + walk + napas}) `}>
            <g transform={`translate(0 ${-napas}) scale(1 ${1 + Math.sin(f / 12) * 0.006})`}>
              <Cewek arm="down" eyes={kedip(f) ? "closed" : "open"} mouth={f < 70 ? "smile" : "grin"} />
            </g>
          </g>
        </svg>
        <JejakWangi from={[350, 860]} to={[788, 760]} start={50} amp={45} />
        <Hearts x={800} y={600} starts={[82, 94, 106, 118, 130, 142]} />
        <Sequence from={74}>
          <Bubble x={800} y={460} text="Wangi banget!" color={PINK} tail="left" />
        </Sequence>
        <Debu />
      </Kamera>
    </AbsoluteFill>
  );
};

// ===================== ADEGAN 2: MEJA RIAS =====================
const ADEGAN2 = 165;
const SALAH_AT = 98;

export const PapanSalah: React.FC<{ text?: string }> = ({ text = "SALAH!" }) => {
  const f = useCurrentFrame();
  const s = useSpring(0, { damping: 8, stiffness: 140 });
  const wob = Math.sin(f / 6) * 2 * Math.exp(-f / 30);
  return (
    <div
      style={{
        position: "absolute",
        left: 540,
        top: 300,
        transform: `translate(-50%, ${-50 - (1 - s) * 400}%) rotate(${-5 + wob}deg) scale(${0.6 + s * 0.4})`,
      }}
    >
      <div
        style={{
          background: "linear-gradient(#f24a82, #d81b60)",
          border: `7px solid ${O}`,
          borderRadius: 22,
          padding: "6px 64px 10px",
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: text.length > 7 ? 116 : 150,
          whiteSpace: "nowrap",
          color: "#fff",
          letterSpacing: 2,
          boxShadow: "0 12px 0 rgba(43,33,64,0.25)",
          textShadow: "0 5px 0 rgba(0,0,0,0.2)",
        }}
      >
        {text}
      </div>
    </div>
  );
};

const Adegan2: React.FC = () => {
  const f = useCurrentFrame();
  const napas = Math.sin(f / 12) * 4;
  const salah = f >= SALAH_AT;
  const arm: ArmPose = salah ? "fist" : f < 30 ? "down" : "sniff";
  const eyes: Eyes = salah ? (kedip(f, 40) ? "closed" : "open") : f < 30 ? (kedip(f, 50) ? "closed" : "open") : "closed";
  const mouth: Mouth = salah ? "grin" : f < 30 ? "frown" : "flat";
  const pop = salah ? 1 + Math.exp(-(f - SALAH_AT) / 5) * 0.06 * Math.cos((f - SALAH_AT) / 2) : 1;

  return (
    <AbsoluteFill>
      <Kamera dur={ADEGAN2} from={1.02} to={1.08} origin="50% 35%">
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <Defs />
          <MejaRias f={f} />
          <g transform={`translate(330 ${400 + napas})`}>
            <g transform={`translate(200 990) scale(${1.05 * pop}) translate(-200 -990)`}>
              <Cewek arm={arm} eyes={eyes} mouth={mouth} blush={f >= 30 && !salah ? 0.75 : 0.55} />
            </g>
          </g>
        </svg>
        {!salah && <JejakWangi from={[560, 690]} to={[820, 520]} start={38} amp={30} />}
        <Sequence from={6}>
          <Bubble x={540} y={300} text="Wangi aku, kan?" hideAt={SALAH_AT - 10} tail="left" />
        </Sequence>
        <Sequence from={SALAH_AT}>
          <PapanSalah />
        </Sequence>
        <Debu />
      </Kamera>
    </AbsoluteFill>
  );
};

// ===================== ADEGAN 0: PANGGUNG PARFUM =====================
export const Kelopak: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      {Array.from({ length: 26 }).map((_, i) => {
        const sp = 2 + (i % 5) * 0.6;
        const y = ((i * 233 + f * sp) % 1600) - 100;
        const x = ((i * 157) % 1080) + Math.sin(f / 20 + i) * 40;
        const r = f * (2 + (i % 3)) + i * 40;
        const sc = 0.7 + (i % 4) * 0.25;
        return (
          <g key={i} transform={`translate(${x} ${y}) rotate(${r}) scale(${sc} ${sc * Math.abs(Math.cos(f / 12 + i))})`} opacity={0.85}>
            <path d="M0 -14 C12 -10 12 10 0 14 C-12 10 -12 -10 0 -14 Z" fill={i % 2 ? "#ffc4dc" : "#ffe1ee"} />
          </g>
        );
      })}
    </svg>
  );
};

export const JudulBesar: React.FC<{ text: string; top: number; sub?: string }> = ({ text, top, sub }) => {
  const s = useSpring(8, { damping: 9, stiffness: 150 });
  return (
    <div
      style={{
        position: "absolute",
        top,
        left: 0,
        right: 0,
        textAlign: "center",
        fontFamily: FONT,
        fontWeight: 800,
        fontSize: 130,
        color: "#fff",
        letterSpacing: 2,
        transform: `scale(${s})`,
        textShadow: "0 6px 0 rgba(90,40,120,0.45), 0 0 40px rgba(255,255,255,0.6)",
        WebkitTextStroke: `3px ${O}`,
      }}
    >
      {text}
      {sub && (
        <div style={{ fontSize: 42, letterSpacing: 3, marginTop: -14, WebkitTextStroke: `1.5px ${O}`, textShadow: "0 3px 0 rgba(90,40,120,0.45)" }}>{sub}</div>
      )}
    </div>
  );
};

const ADEGAN0 = 105;
const Adegan0: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const naik = spring({ frame: f - 2, fps, config: { damping: 14, stiffness: 110 } });
  const melayang = Math.sin(f / 14) * 10;
  return (
    <AbsoluteFill>
      <Kamera dur={ADEGAN0} from={1} to={1.06} origin="50% 50%">
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <Defs />
          <Panggung f={f} />
          <g transform={`translate(540 ${1180 + (1 - naik) * 700 + melayang}) scale(1.35)`}>
            <Botol f={f} label="PARFUM" sub="EAU DE PARFUM" />
          </g>
          <SemakBunga f={f} />
        </svg>
        <Kelopak />
        <JudulBesar text="SEJUTA?!" top={230} />
        <Debu />
      </Kamera>
    </AbsoluteFill>
  );
};

// ===================== ADEGAN 3: CLOSE-UP COWOK =====================
const ADEGAN3 = 120;
const Adegan3: React.FC = () => {
  const f = useCurrentFrame();
  const mouth: Mouth = f < 16 ? "o" : "grin";
  const eyes: Eyes = f > 60 && f < 76 ? "happy" : kedip(f, 20) ? "closed" : "wide";
  return (
    <AbsoluteFill>
      <Kamera dur={ADEGAN3} from={1} to={1.07} origin="50% 42%">
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
          <Defs />
          <g transform="translate(540 860) scale(1.75) translate(-800 -770)">
            <Kantor f={f} />
            <Kursi />
            <g transform={`translate(600 ${480 + Math.sin(f / 14) * 3}) rotate(${Math.sin(f / 18) * 3} 200 300)`}>
              <Cowok eyes={eyes} mouth={mouth} blush={0.9} />
            </g>
            <Meja />
          </g>
        </svg>
        <JejakWangi from={[-40, 1010]} to={[530, 830]} start={0} amp={55} />
        <Hearts x={560} y={470} starts={[18, 30, 42, 54, 66, 78, 90]} />
        <Sequence from={14}>
          <Bubble x={560} y={330} text="Masih wangi, kok!" color={PINK} />
        </Sequence>
        <Debu />
      </Kamera>
    </AbsoluteFill>
  );
};

// ===================== KOMPOSISI =====================
// Waktu mulai tiap adegan (frame, 30 fps). Dipakai juga oleh scripts/make_kartun_audio.py
export const T = {
  s0: 0,
  s1: ADEGAN0,
  s2: ADEGAN0 + ADEGAN1,
  s3: ADEGAN0 + ADEGAN1 + ADEGAN2,
};
export const KARTUN_FRAMES = T.s3 + ADEGAN3;

const CAPTIONS: [number, number, string, string][] = [
  [T.s0, T.s1, "Parfum sejuta", "kok bisa?!"],
  [T.s1, T.s1 + 86, "Lagi nggak", "pakai parfum?"],
  [T.s1 + 86, T.s2, "Ada yang pakai", "aroma andalanmu..."],
  [T.s2, T.s2 + SALAH_AT, "Langsung kepikiran,", "“Kok kayak...”"],
  [T.s2 + SALAH_AT, T.s3, "Eh, tunggu...", "Salah!"],
  [T.s3, KARTUN_FRAMES, "Hidung bisa terbiasa", "dengan aroma"],
];

export const KartunDemo: React.FC = () => (
  <AbsoluteFill style={{ background: "#1c1a3a" }}>
    <Sequence durationInFrames={ADEGAN0 + XF}>
      <Adegan0 />
    </Sequence>
    <Sequence from={T.s1} durationInFrames={ADEGAN1 + XF}>
      <Adegan1 />
    </Sequence>
    <Sequence from={T.s2} durationInFrames={ADEGAN2 + XF}>
      <Adegan2 />
    </Sequence>
    <Sequence from={T.s3} durationInFrames={ADEGAN3}>
      <Adegan3 />
    </Sequence>
    <CaptionArea />
    {CAPTIONS.map(([a, b, l1, l2]) => (
      <Sequence key={a} from={a} durationInFrames={b - a}>
        <Caption a={l1} b={l2} dur={b === KARTUN_FRAMES ? 9999 : b - a} />
      </Sequence>
    ))}
    <Badge />
    <Audio src={staticFile("kartun_audio.wav")} />
  </AbsoluteFill>
);
