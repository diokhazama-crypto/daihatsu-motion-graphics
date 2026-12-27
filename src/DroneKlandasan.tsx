import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/800.css";
import React, { useEffect, useState } from "react";
import { AbsoluteFill, Audio, Easing, Img, OffthreadVideo, continueRender, delayRender, interpolate, staticFile, useCurrentFrame } from "remotion";
import data from "./drone.json";

// Drone POV 9:16. Gambar 3D dari drone/scene.py, teks & posisi penunjuk dari drone/make_overlay.py
const W = 1080, H = 1920, RED = "#E0162B";
const F = "Montserrat, Arial, sans-serif";
const SH = "0 2px 6px rgba(0,0,0,.65), 0 4px 26px rgba(0,0,0,.55)";
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = Easing.out(Easing.cubic);
const U = data.fps / 30;   // semua jadwal animasi ditulis dalam satuan 1/30 detik
const useWaktu = () => useCurrentFrame() / U;
type Stop = { title: string; body: string; f0: number; f1: number; track: number[][] };

const Callout: React.FC<{ s: Stop }> = ({ s }) => {
  const f = useWaktu() - s.f0, n = s.f1 - s.f0;
  if (f < 0 || f > n) return null;
  const o = interpolate(f, [n - 12, n], [1, 0], cl);
  const dot = interpolate(f, [0, 9], [0, 1], { ...cl, easing: Easing.out(Easing.back(2)) });
  const line = interpolate(f, [5, 20], [0, 1], { ...cl, easing: out });
  const txt = interpolate(f, [14, 28], [0, 1], { ...cl, easing: out });
  const bar = interpolate(f, [20, 36], [0, 1], { ...cl, easing: out });
  const [x, y] = [s.track[Math.round(f * U)][0] * W, s.track[Math.round(f * U)][1] * H];
  const bx = 84, by = 270, ex = bx, ey = by + 262;      // garis bawah teks, lalu turun ke titik
  const L = Math.abs(x - ex) + Math.abs(y - ey);
  const near = interpolate(y - ey, [18, 70], [0, 1], cl);   // titik naik mendekati teks -> penunjuk hilang, teks tetap
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <div style={{ position: "absolute", left: -260, top: by - 170, width: 1500, height: 620, opacity: txt * 0.6, background: "radial-gradient(closest-side, rgba(10,14,24,.85), rgba(10,14,24,0))" }} />
      <svg width={W} height={H} style={{ position: "absolute", opacity: near, filter: "drop-shadow(0 1px 4px rgba(0,0,0,.6))" }}>
        <polyline points={`${x},${y} ${x},${ey} ${ex},${ey}`} fill="none" stroke="#fff" strokeWidth={3.5} strokeDasharray={L} strokeDashoffset={L * (1 - line)} />
        <circle cx={x} cy={y} r={15 * dot} fill="#fff" /><circle cx={x} cy={y} r={9 * dot} fill={RED} />
        <circle cx={x} cy={y} r={15 + ((f * 0.9) % 36)} fill="none" stroke="#fff" strokeWidth={2} opacity={dot * (1 - ((f * 0.9) % 36) / 36) * 0.7} />
      </svg>
      <div style={{ position: "absolute", left: bx, top: by, width: 912, opacity: txt, transform: `translateY(${(1 - txt) * 16}px)`, fontFamily: F, color: "#fff", textShadow: SH }}>
        <div style={{ fontWeight: 800, fontSize: 64, lineHeight: 1.1, letterSpacing: 0.3 }}>{s.title}</div>
        <div style={{ width: 92 * bar, height: 7, background: RED, margin: "15px 0 16px" }} />
        <div style={{ fontWeight: 500, fontSize: 38, lineHeight: 1.32 }}>{s.body}</div>
      </div>
    </AbsoluteFill>
  );
};

const Title: React.FC<{ f0: number; f1?: number; title: string; sub: string; top: number; size?: number }> = ({ f0, f1, title, sub, top, size = 104 }) => {
  const f = useWaktu() - f0;
  if (f < 0) return null;
  const a = interpolate(f, [0, 18], [0, 1], { ...cl, easing: out }), b = interpolate(f, [12, 30], [0, 1], { ...cl, easing: out });
  const o = f1 ? interpolate(f, [f1 - f0 - 14, f1 - f0], [1, 0], cl) : 1;
  return (
    <div style={{ position: "absolute", top, width: W, textAlign: "center", opacity: o, fontFamily: F, color: "#fff", textShadow: SH }}>
      <div style={{ fontWeight: 800, fontSize: size, lineHeight: 1.06, whiteSpace: "pre-line", letterSpacing: -1 + (1 - a) * 10, opacity: a }}>{title}</div>
      <div style={{ width: 120 * b, height: 8, background: RED, margin: "14px auto 18px" }} />
      <div style={{ fontWeight: 500, fontSize: 44, opacity: b }}>{sub}</div>
    </div>
  );
};

// Kilau matahari di kaca, bodi mobil, dan tepi gedung (posisi dari camera.py: KILAU)
type Kilat = { f0: number; f1: number; k: number; track: number[][] };
const Kilau: React.FC<{ s: Kilat }> = ({ s }) => {
  const f = useWaktu() - s.f0, n = s.f1 - s.f0;
  if (f < 0 || f > n) return null;
  const a = Math.sin((Math.PI * f) / n) ** 2, [x, y] = [s.track[Math.round(f * U)][0] * W, s.track[Math.round(f * U)][1] * H], r = 230 * s.k * (0.6 + 0.4 * a);
  const ray = (w: number, h: number, rot: number, o: number) => <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, opacity: o, transform: `rotate(${rot}deg)`, background: "radial-gradient(closest-side, rgba(255,244,222,1), rgba(255,206,140,.35) 40%, rgba(255,190,120,0))" }} />;
  return (
    <AbsoluteFill style={{ opacity: a, mixBlendMode: "screen" }}>
      {ray(r * 2, r * 2, 0, 0.42)}{ray(r * 5.2, 7, 0, 0.8)}{ray(r * 1.9, 8, 62 + f * 0.25, 0.85)}{ray(r * 1.9, 8, -58 + f * 0.25, 0.85)}{ray(46 * s.k, 46 * s.k, 0, 1)}
    </AbsoluteFill>
  );
};

// Watermark akun TikTok, kiri atas (di bawah bilah atas aplikasi, jauh dari tombol kanan & caption bawah)
const WATERMARK = "Dio Daihatsu";
const NOTE = "M34 4h9c.8 6.4 4.6 10.4 11 11v9c-4.3-1-7.6-1.3-11-4v20c0 11-8 18-17.5 18S9 50.5 9 41.5 17 25 27.5 25.5V35c-5-.8-9 2-9 6.5S22 49 26 49s8-3 8-9z";
const Watermark: React.FC = () => (
  <div style={{ position: "absolute", left: 84, top: 150, display: "flex", alignItems: "center", gap: 14, opacity: 0.92, fontFamily: F, color: "#fff", textShadow: SH, filter: "drop-shadow(0 2px 6px rgba(0,0,0,.45))" }}>
    <svg width={56} height={60} viewBox="0 0 60 62"><path d={NOTE} fill="#25F4EE" transform="translate(-2.5 -2)" /><path d={NOTE} fill="#FE2C55" transform="translate(2.5 2)" /><path d={NOTE} fill="#fff" /></svg>
    <div><div style={{ fontWeight: 500, fontSize: 22, lineHeight: 1 }}>TikTok</div><div style={{ fontWeight: 800, fontSize: 36, lineHeight: 1.15 }}>{WATERMARK}</div></div>
  </div>
);

export const DroneKlandasan: React.FC = () => {
  const f = useWaktu();
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => { Promise.all([document.fonts.load(`800 40px Montserrat`), document.fonts.load(`500 40px Montserrat`)]).then(() => continueRender(h)); }, [h]);
  const black = interpolate(f, [0, 6, data.durationInFrames / U - 22, data.durationInFrames / U - 2], [1, 0, 0, 1], cl);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <OffthreadVideo src={staticFile("drone/base.mp4")} muted />
      <Audio src={staticFile("drone/audio.wav")} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,0,.14) 100%)" }} />
      {(data.kilau as Kilat[]).map((s) => <Kilau key={s.f0} s={s} />)}
      <Title {...data.hook} top={330} size={82} />
      <Title {...data.intro} top={330} />
      {(data.stops as Stop[]).map((s) => <Callout key={s.title} s={s} />)}
      <Title {...data.outro} top={290} />
      <Watermark />
      <AbsoluteFill style={{ background: "#000", opacity: black }} />
    </AbsoluteFill>
  );
};

// Gambar sampul TikTok: judul besar di tengah (aman dari potongan 3:4 di halaman profil)
export const SampulKlandasan: React.FC = () => (
  <AbsoluteFill style={{ background: "#000", fontFamily: F, color: "#fff", textAlign: "center" }}>
    <Img src={staticFile("drone/sampul.png")} style={{ width: W, height: H, objectFit: "cover", transform: "scale(1.22)", transformOrigin: "50% 0%" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,10,28,.30) 0%, rgba(8,10,28,.62) 32%, rgba(8,10,28,0) 58%)" }} />
    <div style={{ position: "absolute", top: 330, width: W, textShadow: SH }}>
      <div style={{ display: "inline-block", background: RED, borderRadius: 14, padding: "12px 34px", fontWeight: 800, fontSize: 46, textShadow: "none" }}>SHOWROOM BALIKPAPAN</div>
      <div style={{ fontWeight: 800, fontSize: 196, lineHeight: 0.98, letterSpacing: -5, marginTop: 22 }}>4 LANTAI</div>
      <div style={{ fontWeight: 800, fontSize: 58, lineHeight: 1.12, marginTop: 14, whiteSpace: "nowrap" }}>ASTRA DAIHATSU KLANDASAN</div>
    </div>
    <div style={{ textAlign: "left" }}><Watermark /></div>
  </AbsoluteFill>
);

// Thumbnail: teks di y 290-700 supaya tetap utuh saat grid profil memotong ke 3:4 (y 240-1680)
export type ThumbProps = { img: string; pill: string; l1: string; l2: string; s1: number; s2: number; sub: string };
export const ThumbKlandasan: React.FC<ThumbProps> = ({ img, pill, l1, l2, s1, s2, sub }) => (
  <AbsoluteFill style={{ background: "#000", fontFamily: F, color: "#fff", textAlign: "center" }}>
    <Img src={staticFile(img)} style={{ width: W, height: H, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(8,10,28,.55) 0%, rgba(8,10,28,.74) 26%, rgba(8,10,28,.45) 34%, rgba(8,10,28,0) 41%)" }} />
    <div style={{ position: "absolute", top: 268, width: W, textShadow: SH, fontWeight: 800, whiteSpace: "nowrap" }}>
      <div style={{ display: "inline-block", background: RED, borderRadius: 14, padding: "9px 30px", fontSize: 42, textShadow: "none" }}>{pill}</div>
      <div style={{ fontSize: s1, lineHeight: 1, letterSpacing: -3, marginTop: 16 }}>{l1}</div>
      <div style={{ fontSize: s2, lineHeight: 1, letterSpacing: -4, color: "#FFD21F" }}>{l2}</div>
      <div style={{ fontSize: 46, marginTop: 14 }}>{sub}</div>
    </div>
    <div style={{ textAlign: "left" }}><Watermark /></div>
  </AbsoluteFill>
);
