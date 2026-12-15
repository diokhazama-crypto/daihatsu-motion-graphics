// Video edukasi TikTok: "Ketiak gelap" (9:16, 30 fps)
// Timeline & caption: src/ketiak.json (scripts/build_ketiak.py). Audio: public/ketiak_audio.wav (scripts/make_edu_audio.py)
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  continueRender,
  delayRender,
  interpolateColors,
  staticFile,
  useCurrentFrame,
} from "remotion";
import data from "./ketiak.json";
import { C, E, FPS, Fact, HEAD, SANS, ip, spr } from "./ketiak/kit";
import { Cukur, Gesekan, Kebiasaan, Melanin, Mitos, Produk, Salah } from "./ketiak/scenes1";
import { Cta, Dokter, Gosok, Ingat, Jangan, Mulai, Niacin } from "./ketiak/scenes2";

type Scene = { id: string; s: number; e: number; in: string };
type Cap = { s: number; e: number; w: { w: string; s: number; x: number }[] };
const scenes = data.scenes as Scene[];
const caps = data.captions as Cap[];

const SCENE: Record<string, React.FC<{ t: number }>> = {
  mitos: Mitos, salah: Salah, kebiasaan: Kebiasaan, gesekan: Gesekan, cukur: Cukur, produk: Produk, melanin: Melanin,
  gosok: Gosok, jangan: Jangan, mulai: Mulai, niacin: Niacin, dokter: Dokter, ingat: Ingat, cta: Cta,
};

// warna kertas per adegan (flat, tanpa gradien). Hentakan SALAH/JANGAN = merah muda
const MOOD: Record<string, string> = {
  mitos: "#F4EEE6", salah: "#F8D5CC", kebiasaan: "#F4EEE6", gesekan: "#ECE8F7", cukur: "#E3F1EC", produk: "#F8E9DD",
  melanin: "#F6EBD8", gosok: "#F4EEE6", jangan: "#F8D5CC", mulai: "#E3F1EC", niacin: "#ECE8F7", dokter: "#F6EBD8",
  ingat: "#E3F1EC", cta: "#F8E4EA",
};

const CHAPTERS = data.chapters as [string, number][];

// inti edukasi per bagian (detik mulai, selesai, label, teks)
const FACTS: [number, number, string, string, string][] = [
  [EV0("besar") + 0.3, EV0("pertama") - 0.1, "FAKTA", "Warna gelap ada di dalam lapisan kulit (pigmen), bukan kotoran di permukaan. Sabun tidak bisa menghapusnya.", C.mint],
  [EV0("gesekan") + 0.6, EV0("kedua") - 0.15, "KENAPA?", "Gesekan terus-menerus bikin kulit iritasi ringan berulang kali.", C.lav],
  [EV0("iritasi") + 0.4, EV0("ketiga") - 0.15, "KENAPA?", "Cukur yang kasar meninggalkan luka mikro & radang kecil di kulit.", C.mint],
  [EV0("kondisi"), EV0("ketika") - 0.15, "KENAPA?", "Kulit ketiak tipis, sering berkeringat & tertekuk, jadi lebih mudah iritasi.", C.peach],
  [EV0("melanin") + 0.3, EV0("terus") - 0.15, "ISTILAHNYA", "Hiperpigmentasi pasca-inflamasi: kulit membela diri dengan menambah pigmen.", C.gold],
  [EV0("keras") + 0.2, EV0("mulailah") - 0.15, "TIPS", "Cukup bersihkan dengan sabun lembut, tepuk-tepuk kering, tanpa menggosok.", C.mint],
  [EV0("niacinamide") + 0.5, EV0("namun") - 0.15, "CATATAN", "Hasilnya bertahap. Pakai rutin, umumnya baru terlihat setelah 4-8 minggu.", C.lav],
  [EV0("menebal") + 0.4, EV0("ingat") - 0.15, "KENAPA?", "Gelap + menebal bisa jadi tanda kondisi lain (mis. acanthosis nigricans) yang perlu diperiksa.", C.gold],
  [EV0("berbeda") + 0.2, EV0("nah") - 0.15, "FAKTA", "Ketiak sedikit lebih gelap dari kulit lain itu wajar, karena lipatan & gesekan alami.", C.mint],
];
function EV0(k: string) {
  return (data.ev as Record<string, number>)[k];
}

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("500 60px Montserrat"),
      document.fonts.load("700 60px Montserrat"),
      document.fonts.load("800 60px Montserrat"),
      document.fonts.load("900 60px Montserrat"),
      document.fonts.load("700 60px 'Bricolage Grotesque'"),
      document.fonts.load("800 60px 'Bricolage Grotesque'"),
    ]).then(() => continueRender(h));
  }, [h]);
};

// ------------------------------------------------------------------ latar: kertas + titik halftone
const Background: React.FC<{ t: number }> = ({ t }) => {
  const keys: number[] = [];
  const cols: string[] = [];
  scenes.forEach((s, i) => {
    const a = i === 0 ? 0 : s.s - 0.12;
    keys.push(a, a + 0.24);
    cols.push(MOOD[scenes[Math.max(0, i - 1)].id], MOOD[s.id]);
  });
  const c = interpolateColors(t, keys, cols);
  return (
    <AbsoluteFill style={{ background: c }}>
      <AbsoluteFill
        style={{
          backgroundImage: "radial-gradient(rgba(28,25,23,0.13) 2px, transparent 2.5px)",
          backgroundSize: "34px 34px",
          backgroundPosition: `0 ${-t * 10}px`,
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
      <div style={{ position: "absolute", left: X0, top: 150, fontFamily: SANS, fontWeight: 800, fontSize: 24, letterSpacing: 4, color: C.ink, opacity: 0.8 }}>
        SKINCARE 101 · KETIAK GELAP
      </div>
      <div
        style={{
          position: "absolute", right: 1080 - X1, top: 146, fontFamily: SANS, fontWeight: 900, fontSize: 26, letterSpacing: 3,
          color: C.ink, background: C.peach, border: `3px solid ${C.ink}`, borderRadius: 20, padding: "3px 14px",
          transform: `translateY(${(1 - chg) * -14}px) scale(${0.8 + chg * 0.2})`, opacity: chg,
        }}
      >
        {String(cur + 1).padStart(2, "0")} {CHAPTERS[cur][0]}
      </div>
      {CHAPTERS.map(([, s], i) => {
        const e = i + 1 < CHAPTERS.length ? CHAPTERS[i + 1][1] : data.end;
        const p = Math.max(0, Math.min(1, (t - s) / (e - s)));
        return (
          <div key={i} style={{ position: "absolute", left: X0 + i * (sw + G), top: 200, width: sw, height: 8, borderRadius: 4, background: "rgba(28,25,23,0.12)", overflow: "hidden" }}>
            <div style={{ width: `${p * 100}%`, height: "100%", background: i === cur ? C.red : C.ink, borderRadius: 4 }} />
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
        const hl = w.x ? C.gold : C.mint;
        return (
          <span
            key={i}
            style={{
              position: "relative", display: "inline-block", fontFamily: HEAD, fontWeight: 800, fontSize: 68, lineHeight: 1.25,
              color: on && p > 0.3 ? C.ink : w.x && said ? C.red : C.ink,
              opacity: said ? 1 : 0.3,
              transform: `scale(${said ? 0.88 + 0.12 * p + (on ? 0.04 : 0) : 0.92})`,
              padding: "0 12px",
              WebkitTextStroke: on && p > 0.3 ? undefined : `12px ${C.paper}`,
              paintOrder: "stroke fill",
            }}
          >
            {on ? (
              <span
                style={{
                  position: "absolute", inset: "6px 0 4px 0", borderRadius: 14, background: hl, zIndex: -1, border: `4px solid ${C.ink}`,
                  transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 3), boxShadow: `5px 6px 0 ${C.ink}`,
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

// ------------------------------------------------------------------ utama
export const EduKetiak: React.FC = () => {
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
      <Hud t={t} />
      <Captions t={t} hide={curId === "salah" && t < data.ev.ternyata} />
      {FACTS.map(([a, b, l, x, c], i) => (t >= a - 0.1 && t <= b ? <Fact key={i} t={t} t0={a} t1={b} label={l} text={x} color={c} /> : null))}
      <Audio src={staticFile("ketiak_audio.wav")} />
    </AbsoluteFill>
  );
};
