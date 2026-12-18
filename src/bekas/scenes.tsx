// "BEKAS JERAWAT NGGAK HILANG-HILANG" — adegan. Sari: satu baju (knit mustard) sepanjang video.
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../bekas.json";
import { E, K, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Hand, Sari, Tag, mix, shade } from "../sari/Sari";
import { Calendar, Dropper, Glint, Magnifier, NoSign, Note, Sun, Tube } from "../sari/props";
import { StepHead, StepStrip, span } from "../sari/flow";

type P = { t: number };
/** satu baju utama untuk seluruh video */
const OUTFIT = { outfit: "knit", top: "#F2B544" } as const;
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export const BK = { cocoa: "#8A5A3C", dark: "#5A3A2A", red: "#E5566B", amber: "#F2B544", teal: "#1FA9A0", cream: "#FFF6EA", sky: "#7EC8F2" };
const INK = K.ink;
const SKIN = "#F3CDB3";
const bob = (t: number, k = 1) => Math.sin(t * 2.2 * k) * 5;

// ------------------------------------------------------------------ noda bekas jerawat (bulat mulus, tepi lembut)
type Spot = { x: number; y: number; r: number; k: "brown" | "red" };
const SPOTS: Spot[] = [
  { x: -120, y: -60, r: 22, k: "brown" }, { x: -40, y: -96, r: 16, k: "brown" }, { x: 60, y: -70, r: 24, k: "red" },
  { x: 130, y: 10, r: 18, k: "red" }, { x: -100, y: 40, r: 20, k: "red" }, { x: 10, y: 20, r: 26, k: "brown" },
  { x: 90, y: 90, r: 16, k: "brown" }, { x: -30, y: 110, r: 18, k: "red" },
];
const SpotG: React.FC<{ sp: Spot; dark?: number; fade?: number; skin?: string; grow?: number }> = ({ sp, dark = 0, fade = 0, skin = SKIN, grow = 1 }) => {
  const base = sp.k === "brown" ? mix(BK.cocoa, BK.dark, dark) : mix(BK.red, "#B8324A", dark * 0.6);
  const c = mix(base, skin, fade * 0.85);
  if (grow <= 0.01) return null;
  return (
    <g transform={`translate(${sp.x} ${sp.y}) scale(${grow})`}>
      <circle r={sp.r * 1.5} fill={c} opacity={0.22} />
      <circle r={sp.r} fill={c} opacity={0.85} />
      <circle cx={-sp.r * 0.3} cy={-sp.r * 0.3} r={sp.r * 0.3} fill="#fff" opacity={0.12} />
    </g>
  );
};

/** panel pipi close-up */
const Cheek: React.FC<{ id: string; w?: number; h?: number; children?: React.ReactNode; skin?: string }> = ({ id, w = 420, h = 380, children, skin = SKIN }) => (
  <g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={48} fill={INK} transform="translate(0 9)" />
    <clipPath id={id}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={48} />
    </clipPath>
    <defs>
      <radialGradient id={`${id}g`} cx="40%" cy="35%" r="80%">
        <stop offset="0" stopColor={shade(skin, 0.25)} />
        <stop offset="1" stopColor={shade(skin, -0.06)} />
      </radialGradient>
    </defs>
    <g clipPath={`url(#${id})`}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} fill={`url(#${id}g)`} />
      {/* pori halus */}
      {Array.from({ length: 30 }, (_, i) => (
        <circle key={i} cx={-w / 2 + rnd(id + i) * w} cy={-h / 2 + rnd(id + "y" + i) * h} r={2} fill={shade(skin, -0.18)} opacity={0.5} />
      ))}
      {/* garis rambut di pojok */}
      <path d={`M${-w / 2} ${-h / 2 + 60} Q${-w / 2 + 70} ${-h / 2 + 20} ${-w / 2 + 160} ${-h / 2 - 10} L${-w / 2} ${-h / 2 - 10} Z`} fill="#3A2A30" />
      <ellipse cx={w / 2 - 70} cy={h / 2 - 60} rx={60} ry={36} fill="#FF9DB0" opacity={0.3} />
      {children}
    </g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={48} fill="none" stroke={INK} strokeWidth={6} />
  </g>
);

const Pimple: React.FC<{ x: number; y: number; s?: number; squash?: number }> = ({ x, y, s = 1, squash = 0 }) =>
  s <= 0.01 ? null : (
    <g transform={`translate(${x} ${y}) scale(${s * (1 + squash * 0.35)} ${s * (1 - squash * 0.4)})`}>
      <circle r={34} fill="#F08A96" opacity={0.35} />
      <circle r={20} fill="#EE6A7C" stroke={shade("#EE6A7C", -0.3)} strokeWidth={3} />
      <circle cy={-4} r={8} fill="#FFF3D6" />
      <circle cx={-6} cy={-9} r={4} fill="#fff" />
    </g>
  );

const Title: React.FC<{ t: number; t0: number; kicker: string; a: string; b: string; c?: string }> = ({ t, t0, kicker, a, b, c = BK.cocoa }) => (
  <Title2 t={t} t0={t0} kicker={kicker} lines={[[a], [{ i: b }]]} color={c} hl="#FFE7A3" />
);

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const healed = ip(t, [EV.sembuh - 0.05, EV.sembuh + 0.4], [0, 1], E.io);
  const days = Math.floor(ip(t, [EV.bekas0, EV.hilang0 + 0.8], [10, 90]));
  const exp = t < EV.tapi ? "happy" : t < EV.ada ? "sad" : t < EV.ketiga ? "think" : "sneaky";
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(690 ${860 + bob(t)}) scale(${spr(t, -1, 11, 200)})`}>
          <Cheek id="hkc">
            {SPOTS.map((sp, i) => <SpotG key={i} sp={sp} />)}
            {/* jerawat aktif mengempis jadi bekas */}
            <Pimple x={60} y={-70} s={1 - healed} />
          </Cheek>
          {/* kaca pembesar menyorot noda */}
          <g transform={`translate(${150 + Math.sin(t * 1.4) * 14} ${120 + Math.cos(t * 1.2) * 10}) scale(0.5)`}>
            <Magnifier id="hkm" r={100}>
              <rect x={-110} y={-110} width={220} height={220} fill={SKIN} />
              <SpotG sp={{ x: 0, y: 0, r: 46, k: "brown" }} />
            </Magnifier>
          </g>
          <Tag x={-60} y={225} text="UDAH SEMBUH, BEKASNYA?" bg={BK.cocoa} s={spr(t, EV.bekas0 - 0.05, 9, 260)} rot={-3} size={24} />
        </g>
        <g transform={`translate(905 625) rotate(6) scale(${spr(t, -0.8, 10, 200) * 0.55})`}>
          <Calendar title="BEKAS" big={`${days} HR`} c={BK.cocoa} />
        </g>
        <clipPath id="bkh">
          <rect x={0} y={560} width={1080} height={560} />
        </clipPath>
        <g clipPath="url(#bkh)">
          <g transform={`translate(240 ${890 + bob(t)}) scale(0.78) rotate(${Math.sin(t * 1.6) * 2})`}>
            <Sari t={t} o={OUTFIT} exp={exp} pose={t < EV.ada ? "cheeks" : "point"} />
            {SPOTS.slice(0, 3).map((sp, i) => <SpotG key={i} sp={{ ...sp, x: 70 + i * 22, y: 30 + (i % 2) * 18, r: 6 }} />)}
          </g>
        </g>
        <Burst t={t} t0={EV.hilang0} x={690} y={700} c={BK.amber} n={9} r={130} />
        <LockStrip t={t} hot={hot} color={BK.cocoa} title="3 CARA" sub={["biar bekas cepat pudar", "no. 3 paling sering di-skip"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={560} y={1078} text="Tebak cara no. 3?" word="" line2="tulis tebakanmu di komen" color={BK.cocoa} tail="down" />
      </Stage2>
      <Title t={t} t0={-1} kicker="JERAWATNYA UDAH SEMBUH" a="Bekasnya kok" b="nggak hilang?" />
    </AbsoluteFill>
  );
};

// ================================================================== 2. PENCET
export const Pencet: React.FC<P> = ({ t }) => {
  const s0 = ST.pencet;
  const sq = Math.max(0, Math.sin(Math.max(0, t - EV.pencet0) * 9)) * ip(t, [EV.pencet0 - 0.1, EV.pencet0, EV.kempes, EV.kempes + 0.1], [0, 1, 1, 0]);
  const pop = ip(t, [EV.kempes - 0.05, EV.kempes + 0.25], [0, 1]);
  const close = ip(t, [EV.pencet0 - 0.4, EV.pencet0], [1, 0], E.out);
  const exp = t < EV.kempes ? "pain" : t < EV.pernah - 0.05 ? "shock" : "shy";
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(620 ${860 + bob(t)}) scale(${spr(t, s0 + 0.05, 10, 220)})`}>
          <Cheek id="pcc" w={460} h={400}>
            {SPOTS.slice(4).map((sp, i) => <SpotG key={i} sp={sp} />)}
            <Pimple x={0} y={-10} s={1.4 * (1 - pop)} squash={sq} />
            {pop > 0 ? <SpotG sp={{ x: 0, y: -10, r: 30, k: "red" }} grow={pop} /> : null}
          </Cheek>
          {/* dua jari menjepit dari kiri-kanan */}
          {[-1, 1].map((sg) => (
            <g key={sg} transform={`translate(${sg * (70 + close * 120 - sq * 18)} ${-10}) rotate(${sg * 90}) scale(1.4)`}>
              <Hand kind="point" flip={sg < 0} />
            </g>
          ))}
          {/* garis tekanan */}
          {sq > 0.3 ? [0, 1, 2, 3].map((k) => <path key={k} d={`M${Math.cos(k * 1.57 + 0.78) * 60} ${-10 + Math.sin(k * 1.57 + 0.78) * 60} l${Math.cos(k * 1.57 + 0.78) * 22} ${Math.sin(k * 1.57 + 0.78) * 22}`} stroke={K.red} strokeWidth={6} strokeLinecap="round" />) : null}
          <Tag x={0} y={-235} text="BIAR CEPAT KEMPES" bg={BK.red} s={spr(t, EV.kempes - 0.1, 9, 260)} rot={-3} size={26} />
        </g>
        <g transform={`translate(200 ${930 + bob(t)}) scale(0.7) rotate(${Math.sin(t * 1.7) * 3})`}>
          <Sari t={t} o={OUTFIT} exp={exp} pose={t < EV.pernah - 0.05 ? "cheeks" : "mouth"} />
        </g>
        <Burst t={t} t0={EV.kempes} x={620} y={850} c={BK.red} n={10} r={120} />
        <CommentSticker t={t} t0={EV.pernah - 0.05} x={560} y={1220} text="Kamu pernah juga?" word="PERNAH" color={BK.cocoa} rot={2} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KEBIASAAN" a="Jerawat" b="langsung dipencet" />
    </AbsoluteFill>
  );
};

export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bekasnya malah makin gelap!" bg={["#FFF1DE", "#E3A867"]} ray={["#F7D2A4", "#FBE6C8"]} dot={BK.cocoa} />
  </AbsoluteFill>
);

// ================================================================== 4. MAKIN GELAP
export const Gelap: React.FC<P> = ({ t }) => {
  const s0 = ST.gelap;
  const dark = ip(t, [EV.gelap0 - 0.1, EV.gelap0 + 0.5], [0, 1], E.io);
  const clock = ip(t, [EV.lama - 0.1, EN.gelap], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* sebelum vs sesudah dipencet */}
        {[0, 1].map((k) => (
          <g key={k} transform={`translate(${290 + k * 500} ${860 + bob(t, 1 + k * 0.2)}) scale(${spr(t, s0 + 0.05 + k * 0.15, 10, 220) * 0.8})`}>
            <Cheek id={`gl${k}`} w={380} h={360}>
              <SpotG sp={{ x: 0, y: 0, r: 60, k: "brown" }} dark={k ? dark : 0} />
              {k ? <SpotG sp={{ x: 0, y: 0, r: 60 + dark * 20, k: "brown" }} dark={dark} grow={dark} /> : null}
            </Cheek>
            <Tag x={0} y={-210} text={k ? "DIPENCET" : "DIBIARKAN"} bg={k ? BK.red : BK.teal} s={1} size={26} />
          </g>
        ))}
        <g transform="translate(540 860)" opacity={ip(t, [s0 + 0.3, s0 + 0.6], [0, 1])}>
          <path d="M-40 0 L30 0" stroke={INK} strokeWidth={10} strokeLinecap="round" />
          <path d="M14 -18 L36 0 L14 18" fill="none" stroke={INK} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
        </g>
        {/* jam: lama hilang */}
        <g transform={`translate(790 ${1080 + bob(t)}) scale(${spr(t, EV.lama - 0.15, 9, 240) * 0.7})`}>
          <circle r={70} fill="#fff" stroke={INK} strokeWidth={6} />
          <path d={`M0 0 L${Math.sin(clock * 30) * 44} ${-Math.cos(clock * 30) * 44}`} stroke={INK} strokeWidth={7} strokeLinecap="round" />
          <path d={`M0 0 L${Math.sin(clock * 2.5) * 28} ${-Math.cos(clock * 2.5) * 28}`} stroke={BK.red} strokeWidth={9} strokeLinecap="round" />
          <circle r={9} fill={INK} />
          <text x={100} y={12} fontFamily={SANS} fontWeight={900} fontSize={34} fill={INK}>
            LAMA
          </text>
        </g>
        <g transform={`translate(200 ${1090 + bob(t)}) scale(0.42)`}>
          <Sari t={t} o={OUTFIT} exp={t < EV.gelap0 ? "shock" : "cry"} pose="facepalm" />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="AKIBATNYA" a="Bekasnya" b="makin gelap" />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: 2 JENIS
export const Ternyata: React.FC<P> = ({ t }) => {
  const s0 = ST.ternyata;
  const pa = spr(t, EV.cokelat - 0.15, 10, 220);
  const pb = spr(t, EV.merah - 0.15, 10, 220);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 640) scale(${spr(t, EV.dua0 - 0.1, 9, 260)})`}>
          <rect x={-130} y={-34} width={260} height={68} rx={34} fill={INK} transform="translate(0 5)" />
          <rect x={-130} y={-34} width={260} height={68} rx={34} fill="#fff" stroke={INK} strokeWidth={5} />
          <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={INK}>
            ADA 2 JENIS
          </text>
        </g>
        {/* COKELAT: pigmen (butir melanin) */}
        <g transform={`translate(290 ${890 + bob(t)}) scale(${pa}) rotate(${(1 - pa) * -10})`} opacity={ip(t, [EV.merah, EV.merah + 0.3], [1, 0.6])}>
          <rect x={-200} y={-200} width={400} height={400} rx={36} fill={INK} transform="translate(0 8)" />
          <rect x={-200} y={-200} width={400} height={400} rx={36} fill="#FFF4E8" stroke={INK} strokeWidth={5} />
          <text y={-150} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={BK.cocoa}>
            COKELAT
          </text>
          {/* potongan kulit + butir pigmen */}
          <rect x={-160} y={-110} width={320} height={60} rx={14} fill={SKIN} stroke={INK} strokeWidth={4} />
          <rect x={-160} y={-50} width={320} height={110} rx={14} fill="#F6C1B4" stroke={INK} strokeWidth={4} />
          {Array.from({ length: 16 }, (_, i) => (
            <circle key={i} cx={-130 + (i % 8) * 37} cy={-90 + Math.floor(i / 8) * 26 + Math.sin(t * 3 + i) * 3} r={9} fill={BK.dark} opacity={spr(t, EV.pigmen - 0.1 + i * 0.03, 9, 260)} />
          ))}
          <text y={110} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={38} fill={INK}>
            sisa pigmen
          </text>
          <text y={160} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill={BK.cocoa}>
            di lapisan kulit
          </text>
        </g>
        {/* MERAH: pembuluh darah kecil */}
        <g transform={`translate(790 ${890 + bob(t, 1.2)}) scale(${pb}) rotate(${(1 - pb) * 10})`}>
          <rect x={-200} y={-200} width={400} height={400} rx={36} fill={INK} transform="translate(0 8)" />
          <rect x={-200} y={-200} width={400} height={400} rx={36} fill="#FFF0F2" stroke={INK} strokeWidth={5} />
          <text y={-150} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={BK.red}>
            MERAH
          </text>
          <rect x={-160} y={-110} width={320} height={60} rx={14} fill={SKIN} stroke={INK} strokeWidth={4} />
          <rect x={-160} y={-50} width={320} height={110} rx={14} fill="#F6C1B4" stroke={INK} strokeWidth={4} />
          {/* pembuluh bercabang mulus */}
          <path d="M-150 30 Q-80 -10 -20 20 Q40 50 150 0 M-20 20 Q0 -30 30 -60 M60 30 Q90 -20 120 -70" fill="none" stroke={BK.red} strokeWidth={10} strokeLinecap="round" strokeDasharray={`${600 * ip(t, [EV.darah - 0.3, EV.darah + 0.5], [0, 1])} 800`} />
          {/* radang: denyut hangat */}
          <circle cx={0} cy={-80} r={40 + 6 * Math.sin(t * 6)} fill={BK.red} opacity={0.25 * ip(t, [EV.radang - 0.1, EV.radang + 0.2], [0, 1])} />
          <text y={110} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={36} fill={INK}>
            sisa peradangan
          </text>
          <text y={160} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill={BK.red}>
            di pembuluh darah kecil
          </text>
        </g>
        <Tag x={540} y={1130} text="KENALI DULU WARNANYA" bg={BK.teal} s={spr(t, EV.kenali - 0.1, 9, 260)} size={28} />
        <Note x={790} y={1250} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERNYATA" a="Bekas jerawat" b="ada 2 jenis" />
    </AbsoluteFill>
  );
};

// ================================================================== 6. 3 CARA
export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah, e = EN.langkah;
  const o = [EV.satu, EV.dua, EV.tiga];
  const w1 = span(t, s0 + 0.1, o[1] - 0.1), w2 = span(t, o[1] - 0.05, o[2] - 0.1), w3 = span(t, o[2] - 0.05, e + 0.5);
  const fade = ip(t, [EV.memudarkan - 0.1, EV.noda + 0.6], [0, 0.85], E.io);
  const drop = (k: number) => ip(t, [EV.niacin + k * 0.5, EV.niacin + k * 0.5 + 0.45], [0, 1], E.in);
  const shield = spr(t, EV.hari - 0.1, 9, 240);
  const sunDark = ip(t, [EV.matahari, EV.gelap1 + 0.3], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <StepHead t={t} t0={EV.satu + 0.05} n={1} text="JANGAN PENCET & DIKOREK" color={BK.red} />
            <g transform={`translate(620 ${870 + bob(t)}) scale(0.9)`}>
              <Cheek id="l1c">
                {SPOTS.map((sp, i) => <SpotG key={i} sp={sp} />)}
                <Pimple x={0} y={0} s={1.2} />
              </Cheek>
              <g transform={`translate(0 0) scale(${spr(t, EV.jangan1 - 0.1, 9, 260) * 1.2})`}>
                <NoSign p={ip(t, [EV.jangan1, EV.jangan1 + 0.4], [0, 1])} s={1}>
                  <g transform="rotate(-30) scale(1.2)">
                    <Hand kind="pinch" />
                  </g>
                </NoSign>
              </g>
              <Tag x={0} y={230} text="TAHAN TANGANMU!" bg={BK.red} s={spr(t, EV.dikorek - 0.05, 9, 260)} size={26} rot={-2} />
            </g>
            <g transform={`translate(200 ${980 + bob(t)}) scale(0.5)`}>
              <Sari t={t} o={OUTFIT} exp={t < EV.dikorek ? "angry" : "proud"} pose={t < EV.dikorek ? "stop" : "cross"} />
            </g>
          </g>
        ) : null}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <StepHead t={t} t0={EV.dua + 0.05} n={2} text="NIACINAMIDE / AZELAIC ACID" color={BK.teal} />
            <g transform={`translate(640 ${880 + bob(t)}) scale(0.92)`}>
              <Cheek id="l2c">
                {SPOTS.map((sp, i) => <SpotG key={i} sp={sp} fade={fade} />)}
                {/* tetes serum mendarat → riak */}
                {[[-60, -40], [60, 20]].map(([x, y], k) => {
                  const d = drop(k);
                  return (
                    <g key={k}>
                      {d > 0 && d < 1 ? (
                        <g transform={`translate(${x} ${y - 200 + d * 200}) scale(${1 - d * 0.2} ${1 + d * 0.3})`}>
                          <path d="M0 -20 Q14 0 12 10 Q10 22 0 22 Q-10 22 -12 10 Q-14 0 0 -20 Z" fill="#E6F6FF" stroke="#7EC8F2" strokeWidth={3} />
                          <circle cx={-4} cy={8} r={3.5} fill="#fff" />
                        </g>
                      ) : null}
                      {d >= 1 ? <circle cx={x} cy={y} r={20 + (t - EV.niacin - k * 0.5 - 0.45) * 120} fill="none" stroke="#fff" strokeWidth={4} opacity={Math.max(0, 0.8 - (t - EV.niacin - k * 0.5 - 0.45) * 1.6)} /> : null}
                    </g>
                  );
                })}
                {Array.from({ length: 6 }, (_, i) => (
                  <g key={i} transform={`translate(${-150 + i * 60} ${-120 + (i % 2) * 220}) scale(${fade * (0.6 + 0.4 * Math.sin(t * 6 + i))})`}>
                    <Glint s={0.8} />
                  </g>
                ))}
              </Cheek>
            </g>
            <g transform={`translate(300 ${720 + bob(t, 1.3)}) rotate(-12) scale(${spr(t, EV.niacin - 0.2, 9, 240) * 0.62})`}>
              <Dropper c="#BFE8FF" label="NIACIN." level={0.7 - fade * 0.3} drip={drop(0)} />
            </g>
            <g transform={`translate(890 ${700 + bob(t, 1.1)}) rotate(10) scale(${spr(t, EV.azelaic - 0.15, 9, 240) * 0.5})`}>
              <Tube c="#FFE3C2" cap={BK.amber} label="AZELAIC" />
            </g>
            <Tag x={640} y={1080} text="BANTU MEMUDARKAN NODA" bg={BK.teal} s={spr(t, EV.memudarkan, 9, 260)} size={24} />
            <g transform={`translate(190 ${1040 + bob(t)}) scale(0.42)`}>
              <Sari t={t} o={OUTFIT} exp={t < EV.memudarkan ? "neutral" : "relief"} pose={t < EV.memudarkan ? "chin" : "thumb"} />
            </g>
          </g>
        ) : null}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <StepHead t={t} t0={EV.tiga + 0.05} n={3} text="WAJIB SUNSCREEN TIAP HARI" color={BK.amber} />
            {/* matahari kiri atas, sinar menembak pipi */}
            <g transform={`translate(240 ${760 + bob(t, 0.8)}) scale(${spr(t, EV.sinar - 0.2, 9, 240) * 0.8})`}>
              <Sun rot={t * 20} />
            </g>
            {Array.from({ length: 4 }, (_, i) => {
              const a = ((t * 1.4 + i * 0.25) % 1);
              const blocked = shield > 0.5 && t < EV.sinar;
              const sx = 320, sy = 800, ex = 640, ey = 860 + (i - 1.5) * 50;
              const stop = shield > 0.5 && !(t > EV.matahari && t < EV.gelap1 + 0.5) ? 0.62 : 1;
              if (t < EV.sinar - 0.1 || a > stop) return null;
              void blocked;
              return <path key={i} d={`M${sx + (ex - sx) * a} ${sy + (ey - sy) * a} l${(ex - sx) * 0.12} ${(ey - sy) * 0.12}`} stroke={BK.amber} strokeWidth={10} strokeLinecap="round" />;
            })}
            <g transform={`translate(720 ${880 + bob(t)}) scale(0.82)`}>
              <Cheek id="l3c">
                {SPOTS.map((sp, i) => <SpotG key={i} sp={sp} dark={sp.k === "brown" ? sunDark * 0.9 : 0} />)}
              </Cheek>
              {/* perisai sunscreen */}
              <g transform={`translate(-250 0) scale(${shield})`} opacity={t > EV.matahari && t < EV.gelap1 + 0.5 ? 0.35 : 1}>
                <path d="M0 -110 L80 -80 L76 10 Q70 80 0 116 Q-70 80 -76 10 L-80 -80 Z" fill={BK.sky} stroke={INK} strokeWidth={6} opacity={0.9} />
                <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
                  SPF
                </text>
              </g>
              <Tag x={0} y={225} text="BEKAS COKELAT MAKIN GELAP" bg={BK.cocoa} s={spr(t, EV.gelap1 - 0.2, 9, 260)} size={22} rot={-2} />
            </g>
            <g transform={`translate(910 ${1040 + bob(t, 1.2)}) rotate(14) scale(${spr(t, EV.sunscreen - 0.15, 9, 240) * 0.45})`}>
              <Tube c="#FFF0B8" cap={BK.sky} label="SPF 30+" squeeze={ip(t, [EV.sunscreen, EV.sunscreen + 0.3, EV.sunscreen + 0.6], [0, 0.6, 0])} />
            </g>
          </g>
        ) : null}
        <StepStrip t={t} t0={s0} opens={o} labels={["NO PENCET", "SERUM", "SUNSCREEN"]} color={BK.cocoa} title="3 CARA" end={e} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="LAKUKAN INI" a="Biar bekas" b="cepat pudar" />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PUNCH: jerawat pergi, bekas jangan jadi kenangan
export const Punch: React.FC<P> = ({ t }) => {
  const s0 = ST.punch;
  const walk = ip(t, [EV.pergi - 0.1, EV.bekas3 + 0.4], [0, 1], E.in);
  const frame = spr(t, EV.ditinggal - 0.1, 9, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* jerawat lucu bawa koper, pergi */}
        <g transform={`translate(${380 + walk * 520} ${860 - Math.abs(Math.sin(t * 9)) * 18 * (walk > 0 && walk < 1 ? 1 : 0)}) scale(${spr(t, s0 + 0.05, 9, 240) * 1.6})`}>
          <path d="M-14 40 L-18 66 M14 40 L18 66" stroke={INK} strokeWidth={6} strokeLinecap="round" />
          <circle r={46} fill="#EE6A7C" stroke={INK} strokeWidth={5} />
          <circle cy={-14} r={16} fill="#FFF3D6" />
          <circle cx={-14} cy={6} r={5} fill={INK} />
          <circle cx={14} cy={6} r={5} fill={INK} />
          <path d="M-8 22 Q0 28 8 22" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" />
          <g transform="translate(58 20)">
            <rect x={-22} y={-26} width={44} height={56} rx={8} fill={BK.sky} stroke={INK} strokeWidth={4} />
            <path d="M-10 -26 L-10 -36 L10 -36 L10 -26" fill="none" stroke={INK} strokeWidth={4} />
          </g>
          <path d="M-50 -40 q-8 -8 -16 -4" fill="none" stroke={INK} strokeWidth={4} strokeLinecap="round" opacity={walk > 0 ? 1 : 0} />
        </g>
        <Tag x={720} y={700} text="BYE!" bg="#EE6A7C" s={spr(t, EV.pergi, 9, 260)} rot={6} />
        {/* bekas dipajang dalam bingkai foto */}
        <g transform={`translate(360 ${930 + bob(t)}) rotate(${-5 + Math.sin(t * 2) * 2}) scale(${frame})`}>
          <rect x={-130} y={-150} width={260} height={300} rx={14} fill={INK} transform="translate(0 8)" />
          <rect x={-130} y={-150} width={260} height={300} rx={14} fill="#C98B4E" stroke={INK} strokeWidth={6} />
          <rect x={-104} y={-124} width={208} height={220} rx={8} fill={SKIN} stroke={INK} strokeWidth={4} />
          <SpotG sp={{ x: 0, y: -14, r: 40, k: "brown" }} />
          <path d="M-60 -100 L-40 -100 M-60 -100 L-60 -80" stroke="#fff" strokeWidth={4} opacity={0.6} />
          <text y={132} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={28} fill="#FFF3D6">
            kenangan
          </text>
          {/* tanda X: jangan */}
          <g opacity={ip(t, [EV.kenangan + 0.2, EV.kenangan + 0.5], [0, 1])}>
            <path d="M-110 -130 L110 110 M110 -130 L-110 110" stroke={K.red} strokeWidth={14} strokeLinecap="round" />
          </g>
        </g>
        <g transform={`translate(800 ${1040 + bob(t)}) scale(0.5)`}>
          <Sari t={t} o={OUTFIT} exp={t < EV.ditinggal ? "wink" : "laugh"} pose={t < EV.ditinggal ? "wave" : "pointL"} />
        </g>
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="INGAT" a="Jangan jadi" b="kenang-kenangan" />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA
export const Cta: React.FC<P> = ({ t }) => {
  const s0 = ST.cta;
  return (
    <AbsoluteFill>
      <Stage2>
        <Poll
          t={t}
          kamu={EV.kamu}
          atau={EV.atau}
          komen={EV.komen}
          color={BK.cocoa}
          a={{ name: "HITAM", c: BK.dark, bg: "#F4E6DA", t0: EV.tim1, art: () => <g transform="translate(0 20) scale(0.55)"><Cheek id="cpa" w={300} h={280}>{SPOTS.filter((s) => s.k === "brown").map((sp, i) => <SpotG key={i} sp={sp} dark={0.6} />)}</Cheek></g> }}
          b={{ name: "MERAH", c: BK.red, bg: "#FFE6EA", t0: EV.tim2, art: () => <g transform="translate(0 20) scale(0.55)"><Cheek id="cpb" w={300} h={280}>{SPOTS.filter((s) => s.k === "red").map((sp, i) => <SpotG key={i} sp={sp} />)}</Cheek></g> }}
        />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KAMU TIM MANA?" a="Bekas jerawatmu" b="hitam atau merah?" />
    </AbsoluteFill>
  );
};
