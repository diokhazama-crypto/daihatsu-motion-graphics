import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/400-italic.css";
import "@fontsource/playfair-display/600-italic.css";
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Easing,
  continueRender,
  delayRender,
  interpolate,
  random,
  spring,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// ====== Skrip 1: "Kenapa ngantuk habis makan siang?" (45 dtk, 9:16, 30 fps) ======
const SANS = "Montserrat, Arial, sans-serif";
const SERIF = "'Playfair Display', Georgia, serif";
const ACC = "#FF7A1A";
const NAVY = "#1B1F3B";
const BG = "#FFF7F0";
const GREY = "#B9B4C2";
const GREEN = "#2BBE7B";
const RED = "#E5384F";
const FPS = 30;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const sec = (s: number) => Math.round(s * FPS);

const CHAPTERS = [
  { t0: 0, t1: 3.5, tag: "01 MASALAH", pill: "JAM 1 SIANG", l1: "Ngantuk berat", l2: "habis makan?" },
  { t0: 3.5, t1: 9, tag: "02 KEBIASAAN", pill: "KEBIASAAN", l1: "Makan siang", l2: "porsi jumbo?" },
  { t0: 9, t1: 19, tag: "03 PENYEBAB", pill: "KATANYA...", l1: "Karena kenyang?", l2: "ternyata bukan." },
  { t0: 19, t1: 26, tag: "04 ANALOGI", pill: "BAYANGKAN", l1: "Roller coaster", l2: "gula darah" },
  { t0: 26, t1: 39, tag: "05 SOLUSI", pill: "LANGKAH", l1: "3 langkah", l2: "anti ngantuk" },
  { t0: 39, t1: 45, tag: "06 KAMU?", pill: "KAMU?", l1: "Tim es teh", l2: "atau tim air putih?" },
];

// Subtitle: [mulai, selesai, teks, kata yang di-highlight (indeks)]
const SUBS: [number, number, string][] = [
  [0.2, 3.4, "Jam satu siang, mata tinggal lima watt?"],
  [3.7, 8.9, "Nasi porsi besar plus es teh manis, kan?"],
  [9.2, 13.4, "Katanya karena kenyang. Tapi nggak selalu!"],
  [13.6, 18.9, "Gula cepat naik tinggi, lalu jatuh tajam."],
  [19.2, 25.9, "Bayangkan roller coaster: naik cepat, jatuhnya bikin lemas."],
  [26.2, 30.2, "Satu: kurangi nasi putih, tambah sayur dan protein."],
  [30.5, 34.6, "Dua: ganti es teh manis dengan air putih."],
  [34.9, 38.9, "Tiga: jalan kaki sepuluh menit."],
  [39.2, 42.6, "Kamu tim es teh atau tim air putih?"],
  [42.8, 45, "Jam satu siang, mata tinggal..."],
];

const useFonts = () => {
  const [h] = useState(() => delayRender("fonts"));
  useEffect(() => {
    Promise.all([
      document.fonts.load("700 60px Montserrat"),
      document.fonts.load("800 60px Montserrat"),
      document.fonts.load("italic 600 60px 'Playfair Display'"),
    ]).then(() => continueRender(h));
  }, [h]);
};

const pop = (frame: number, start: number, fps = FPS) =>
  spring({ frame: frame - start, fps, config: { damping: 11, stiffness: 160, mass: 0.7 } });
const prog = (frame: number, a: number, b: number, ease = Easing.out(Easing.cubic)) =>
  interpolate(frame, [a, b], [0, 1], { ...clamp, easing: ease });

// ------------------------------------------------------------ karakter Dina
type Mood = "normal" | "sleepy" | "panic" | "happy" | "tired";
const Dina: React.FC<{ x: number; y: number; s?: number; mood: Mood; frame: number; walk?: boolean; head?: number }> = ({
  x, y, s = 1, mood, frame, walk, head = 0,
}) => {
  const bob = Math.sin(frame / 8) * 4;
  const blink = frame % 90 > 84;
  const openEye = mood === "sleepy" ? 0.35 : mood === "tired" ? 0.15 : blink ? 0.08 : 1;
  const eyeH = 22 * openEye;
  const step = walk ? Math.sin(frame / 3) : 0;
  return (
    <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
      {/* badan */}
      <g transform={`translate(0 ${walk ? Math.abs(step) * -6 : 0})`}>
        <path d="M-110 250 Q-110 150 -60 140 L60 140 Q110 150 110 250 L110 300 L-110 300Z" fill="#BFD7FF" />
        <path d="M-30 140 L0 190 L30 140" fill="#fff" />
        {/* lengan */}
        <rect x={-130} y={170} width={34} height={110} rx={17} fill="#BFD7FF" transform={`rotate(${walk ? step * 25 : 6} -113 170)`} />
        <rect x={96} y={170} width={34} height={110} rx={17} fill="#BFD7FF" transform={`rotate(${walk ? -step * 25 : -6} 113 170)`} />
        {walk && (
          <>
            <rect x={-60} y={290} width={42} height={90} rx={18} fill={NAVY} transform={`rotate(${step * 22} -39 290)`} />
            <rect x={18} y={290} width={42} height={90} rx={18} fill={NAVY} transform={`rotate(${-step * 22} 39 290)`} />
          </>
        )}
      </g>
      {/* kepala (bisa miring) */}
      <g transform={`rotate(${head} 0 130)`}>
        <rect x={-150} y={-70} width={60} height={250} rx={30} fill="#3B2A2F" />
        <rect x={90} y={-70} width={60} height={250} rx={30} fill="#3B2A2F" />
        <ellipse cx={0} cy={50} rx={105} ry={115} fill="#FFD9BF" />
        <path d="M-108 30 Q-100 -90 0 -90 Q100 -90 108 30 Q60 -20 0 -10 Q-60 -20 -108 30Z" fill="#3B2A2F" />
        {/* mata */}
        {[-42, 42].map((ex) => (
          <g key={ex}>
            <ellipse cx={ex} cy={55} rx={mood === "panic" ? 20 : 16} ry={mood === "panic" ? 28 : Math.max(2, eyeH * 0.9)} fill="#2A1B20" />
            {openEye > 0.3 && <circle cx={ex + 5} cy={mood === "panic" ? 46 : 48} r={5} fill="#fff" />}
          </g>
        ))}
        {/* alis */}
        <path d={mood === "panic" ? "M-66 12 Q-42 -8 -20 10" : "M-62 22 Q-42 12 -22 22"} stroke="#3B2A2F" strokeWidth={6} fill="none" strokeLinecap="round" />
        <path d={mood === "panic" ? "M66 12 Q42 -8 20 10" : "M62 22 Q42 12 22 22"} stroke="#3B2A2F" strokeWidth={6} fill="none" strokeLinecap="round" />
        {/* pipi */}
        <ellipse cx={-70} cy={92} rx={20} ry={11} fill="#FF9FB2" opacity={0.7} />
        <ellipse cx={70} cy={92} rx={20} ry={11} fill="#FF9FB2" opacity={0.7} />
        {/* mulut */}
        {mood === "happy" && <path d="M-26 112 Q0 140 26 112Z" fill="#C2334D" />}
        {mood === "normal" && <path d="M-20 116 Q0 130 20 116" stroke="#C2334D" strokeWidth={6} fill="none" strokeLinecap="round" />}
        {mood === "sleepy" && <ellipse cx={0} cy={120} rx={14} ry={10 + Math.sin(frame / 10) * 4} fill="#C2334D" />}
        {mood === "tired" && <path d="M-22 126 Q0 112 22 126" stroke="#C2334D" strokeWidth={6} fill="none" strokeLinecap="round" />}
        {mood === "panic" && <ellipse cx={0} cy={122} rx={18} ry={22} fill="#C2334D" />}
        {mood === "panic" && <path d="M120 10 q10 25 0 40 q-12 -20 0 -40Z" fill="#8FD3FF" transform={`translate(0 ${(frame % 20) * 2})`} />}
      </g>
    </g>
  );
};

// ------------------------------------------------------------ komponen kecil
const Pill: React.FC<{ text: string; bg?: string; fg?: string; x: number; y: number; sc?: number; size?: number }> = ({
  text, bg = ACC, fg = "#fff", x, y, sc = 1, size = 30,
}) => {
  const w = text.length * size * 0.72 + 56;
  return (
    <g transform={`translate(${x} ${y}) scale(${sc})`}>
      <rect x={-w / 2} y={-size} width={w} height={size * 2} rx={size} fill={bg} />
      <text textAnchor="middle" y={size * 0.36} fontFamily={SANS} fontWeight={800} fontSize={size} fill={fg}>{text}</text>
    </g>
  );
};

const EnergyBar: React.FC<{ x: number; y: number; v: number; w?: number }> = ({ x, y, v, w = 300 }) => {
  const col = v > 55 ? GREEN : v > 30 ? "#FFB000" : RED;
  return (
    <g transform={`translate(${x} ${y})`}>
      <text fontFamily={SANS} fontWeight={800} fontSize={24} fill={NAVY} y={-14}>ENERGI {Math.round(v)}%</text>
      <rect width={w} height={34} rx={17} fill="#fff" stroke={NAVY} strokeWidth={4} />
      <rect x={4} y={4} width={Math.max(0, (w - 8) * v / 100)} height={26} rx={13} fill={col} />
    </g>
  );
};

const Clock: React.FC<{ x: number; y: number; t: number; r?: number }> = ({ x, y, t, r = 70 }) => (
  <g transform={`translate(${x} ${y})`}>
    <circle r={r} fill="#fff" stroke={NAVY} strokeWidth={8} />
    {[...Array(12)].map((_, i) => (
      <line key={i} y1={-r + 12} y2={-r + 22} stroke={NAVY} strokeWidth={4} transform={`rotate(${i * 30})`} />
    ))}
    <line y2={-r + 28} stroke={NAVY} strokeWidth={8} strokeLinecap="round" transform={`rotate(${t * 30})`} />
    <line y2={-r + 12} stroke={ACC} strokeWidth={5} strokeLinecap="round" transform={`rotate(${t * 360})`} />
    <circle r={7} fill={NAVY} />
  </g>
);

const Zzz: React.FC<{ x: number; y: number; frame: number }> = ({ x, y, frame }) => (
  <g>
    {[0, 1, 2].map((i) => {
      const p = ((frame + i * 20) % 60) / 60;
      return (
        <text key={i} x={x + p * 60} y={y - p * 150} fontFamily={SANS} fontWeight={800} fontSize={44 + i * 14} fill={NAVY} opacity={1 - p}>Z</text>
      );
    })}
  </g>
);

// ------------------------------------------------------------ adegan
const SceneMasalah: React.FC<{ f: number }> = ({ f }) => {
  const clockT = interpolate(f, [0, 100], [12, 13.1], clamp);
  const e = interpolate(f, [25, 85], [100, 15], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const split = prog(f, 0, 14);
  const shake = f > 85 ? Math.sin(f * 2.4) * 4 : 0;
  return (
    <g>
      <clipPath id="L"><rect x={0} y={0} width={540} height={1000} /></clipPath>
      <clipPath id="R"><rect x={540} y={0} width={540} height={1000} /></clipPath>
      <rect x={0} y={0} width={540 * split} height={1000} fill="#E9FFF3" />
      <rect x={1080 - 540 * split} y={0} width={540 * split} height={1000} fill="#EDEBFF" />
      <g clipPath="url(#L)"><Dina x={270} y={310} s={1.55} mood="happy" frame={f} /></g>
      <g clipPath="url(#R)" transform={`translate(${shake} 0)`}>
        <Dina x={810} y={340} s={1.55} mood={f > 50 ? "tired" : "sleepy"} frame={f} head={interpolate(f, [30, 90], [0, 16], clamp)} />
        <Zzz x={880} y={260} frame={f} />
      </g>
      <line x1={540} y1={0} x2={540} y2={1000} stroke={NAVY} strokeWidth={6} strokeDasharray="14 12" />
      <Pill text="PAGI" bg={NAVY} x={270} y={80} sc={pop(f, 6)} size={26} />
      <Pill text="JAM 1 SIANG" x={810} y={80} sc={pop(f, 12)} size={26} />
      <EnergyBar x={120} y={900} v={100} />
      <EnergyBar x={660} y={900} v={e} />
      <Clock x={980} y={170} t={clockT} r={62} />
    </g>
  );
};

const SceneKebiasaan: React.FC<{ f: number }> = ({ f }) => {
  const items: [string, number][] = [["nasi", 6], ["ayam", 28], ["sambal", 50], ["teh", 72]];
  return (
    <g>
      {/* piring */}
      <g transform={`translate(540 640) scale(${pop(f, 0)})`}>
        <ellipse cx={0} cy={60} rx={400} ry={150} fill="#E8ECFF" />
        <ellipse cx={0} cy={40} rx={340} ry={120} fill="#fff" stroke={NAVY} strokeWidth={6} />
      </g>
      {/* nasi menggunung */}
      <g transform={`translate(430 520) scale(${pop(f, items[0][1])})`} style={{ transformOrigin: "center" }}>
        <path d="M-150 120 Q-130 -60 0 -80 Q130 -60 150 120Z" fill="#fff" stroke={NAVY} strokeWidth={6} />
        {[...Array(18)].map((_, i) => (
          <ellipse key={i} cx={-90 + random("r" + i) * 180} cy={-20 + random("q" + i) * 120} rx={11} ry={5} fill="#EDEAF5" transform={`rotate(${random("a" + i) * 180} 0 0)`} />
        ))}
      </g>
      {/* ayam */}
      <g transform={`translate(660 580) scale(${pop(f, items[1][1])})`}>
        <ellipse rx={95} ry={60} fill="#D98B3A" stroke={NAVY} strokeWidth={6} />
        <rect x={80} y={-14} width={70} height={26} rx={13} fill="#F7E9D0" stroke={NAVY} strokeWidth={5} />
      </g>
      {/* sambal */}
      <g transform={`translate(560 660) scale(${pop(f, items[2][1])})`}>
        <circle r={42} fill={RED} stroke={NAVY} strokeWidth={5} />
        <circle cx={-10} cy={-10} r={10} fill="#FF8C9C" />
      </g>
      {/* es teh */}
      <g transform={`translate(850 ${440 + (1 - pop(f, items[3][1])) * -200}) rotate(${(1 - pop(f, items[3][1])) * 20})`} opacity={prog(f, items[3][1], items[3][1] + 4)}>
        <path d="M-60 -120 L60 -120 L48 130 L-48 130Z" fill="#E0892B" fillOpacity={0.85} stroke={NAVY} strokeWidth={6} />
        <rect x={-34} y={-70} width={34} height={34} rx={6} fill="#fff" opacity={0.7} transform={`rotate(${Math.sin(f / 9) * 8})`} />
        <rect x={6} y={-30} width={30} height={30} rx={6} fill="#fff" opacity={0.7} transform={`rotate(${-Math.sin(f / 7) * 8})`} />
        <rect x={20} y={-170} width={10} height={80} fill={RED} transform="rotate(14)" />
        <text y={96} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill="#fff">MANIS</text>
      </g>
      {/* kotak chat */}
      <g transform={`translate(540 960) scale(${pop(f, 95)})`}>
        <rect x={-380} y={-48} width={760} height={96} rx={48} fill="#fff" stroke={NAVY} strokeWidth={5} />
        {[0, 1, 2].map((i) => (
          <circle key={i} cx={-330 + i * 22} cy={0} r={7} fill={ACC} opacity={0.4 + 0.6 * Math.abs(Math.sin(f / 6 - i))} />
        ))}
        <text x={20} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={32} fill={NAVY}>Kamu juga? Ketik PERNAH</text>
      </g>
    </g>
  );
};

const GlucoseGraph: React.FC<{ f: number; x: number; y: number; w: number; h: number }> = ({ f, x, y, w, h }) => {
  const pts = [[0, 0.75], [0.12, 0.72], [0.3, 0.2], [0.45, 0.1], [0.6, 0.55], [0.8, 0.9], [1, 0.95]];
  const d = pts.map(([px, py], i) => `${i ? "L" : "M"}${x + px * w} ${y + py * h}`).join(" ");
  const len = 1500;
  const p = prog(f, 40, 150, Easing.inOut(Easing.quad));
  const tipIdx = p * (pts.length - 1);
  const i0 = Math.min(pts.length - 2, Math.floor(tipIdx));
  const fr = tipIdx - i0;
  const tx = x + (pts[i0][0] + (pts[i0 + 1][0] - pts[i0][0]) * fr) * w;
  const ty = y + (pts[i0][1] + (pts[i0 + 1][1] - pts[i0][1]) * fr) * h;
  return (
    <g>
      <rect x={x - 20} y={y - 30} width={w + 40} height={h + 60} rx={30} fill="#fff" stroke={NAVY} strokeWidth={5} />
      <text x={x} y={y - 4} fontFamily={SANS} fontWeight={800} fontSize={24} fill={GREY}>GULA DARAH</text>
      <path d={d} fill="none" stroke={ACC} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      <circle cx={tx} cy={ty} r={14} fill={ACC} stroke="#fff" strokeWidth={5} />
      {f > 105 && (
        <g transform={`translate(${x + 0.45 * w} ${y + 0.05 * h}) scale(${pop(f, 105)})`}>
          <rect x={-60} y={-36} width={120} height={46} rx={23} fill={RED} />
          <text textAnchor="middle" y={-4} fontFamily={SANS} fontWeight={800} fontSize={26} fill="#fff">DROP!</text>
        </g>
      )}
    </g>
  );
};

const ScenePenyebab: React.FC<{ f: number }> = ({ f }) => {
  // f: 0..300 (10 dtk)
  const mitos = f < 105;
  const strike = prog(f, 40, 56);
  const zoom = prog(f, 100, 126, Easing.inOut(Easing.cubic));
  return (
    <g>
      {mitos && (
        <g opacity={1 - prog(f, 92, 104)}>
          <g transform={`translate(540 360) scale(${pop(f, 0)})`}>
            <ellipse rx={220} ry={190} fill="#FFE2C9" stroke={NAVY} strokeWidth={6} />
            <Pill text="KENYANG?" bg={NAVY} x={0} y={0} size={44} />
            <line x1={-180} y1={0} x2={-180 + 360 * strike} y2={0} stroke={RED} strokeWidth={14} strokeLinecap="round" transform="rotate(-12)" />
          </g>
          {f > 62 && (
            <g transform={`translate(540 760) rotate(-8) scale(${pop(f, 62)})`}>
              <rect x={-260} y={-70} width={520} height={140} rx={24} fill="#fff" stroke={RED} strokeWidth={10} />
              <text textAnchor="middle" y={20} fontFamily={SANS} fontWeight={800} fontSize={74} fill={RED}>NGGAK SELALU!</text>
            </g>
          )}
        </g>
      )}
      {f >= 100 && (
        <g opacity={zoom}>
          <clipPath id="lens"><circle cx={540} cy={340} r={300} /></clipPath>
          <circle cx={540} cy={340} r={310} fill="#FFE9F0" stroke={NAVY} strokeWidth={8} />
          <g clipPath="url(#lens)">
            <rect x={240} y={40} width={600} height={600} fill="#FFC9D6" />
            {/* dinding usus + pembuluh */}
            <path d="M240 470 Q540 380 840 470 L840 640 L240 640Z" fill="#E75C86" />
            <path d="M240 520 Q540 430 840 520" stroke="#fff" strokeWidth={14} fill="none" opacity={0.5} />
            {[...Array(22)].map((_, i) => {
              const sp = 0.7 + random("v" + i) * 0.6;
              const t = ((f - 110) * sp * 0.012 + random("w" + i)) % 1;
              const px = 280 + random("x" + i) * 520;
              const py = 80 + t * 400;
              return <circle key={i} cx={px} cy={py} r={14 + random("z" + i) * 8} fill="#FFD23F" stroke="#E0A800" strokeWidth={3} />;
            })}
          </g>
          <Pill text="NASI + GULA CEPAT" bg={NAVY} x={540} y={720} sc={pop(f, 120)} size={30} />
          {f > 130 && <Pill text="SALAH SATU FAKTOR" x={540} y={800} sc={pop(f, 130)} size={26} />}
          {f > 130 && <GlucoseGraph f={f - 130} x={170} y={900} w={740} h={260} />}
        </g>
      )}
    </g>
  );
};

// titik roller coaster
const RC = (u: number): [number, number] => {
  const x = 90 + u * 900;
  const y = 740 - 330 * Math.exp(-Math.pow((u - 0.42) / 0.16, 2)) * 1 + 220 * Math.exp(-Math.pow((u - 0.62) / 0.1, 2)) * 0 + (u > 0.55 ? 110 * (1 - Math.exp(-(u - 0.55) * 7)) : 0);
  return [x, y];
};
const SceneAnalogi: React.FC<{ f: number }> = ({ f }) => {
  const draw = prog(f, 0, 55, Easing.inOut(Easing.cubic));
  const N = 80;
  const pts = [...Array(N + 1)].map((_, i) => RC(i / N));
  const d = pts.map(([x, y], i) => `${i ? "L" : "M"}${x} ${y}`).join(" ");
  // gerbong: naik pelan (u 0..0.42) lalu jatuh cepat
  const ride = f < 60 ? 0 : f < 130 ? interpolate(f, [60, 130], [0, 0.42], clamp) : interpolate(f, [130, 165], [0.42, 0.78], { ...clamp, easing: Easing.in(Easing.cubic) });
  const [cx, cy] = RC(ride);
  const [nx, ny] = RC(Math.min(1, ride + 0.01));
  const ang = (Math.atan2(ny - cy, nx - cx) * 180) / Math.PI;
  const mood: Mood = f < 130 ? "normal" : f < 150 ? "panic" : "tired";
  return (
    <g>
      <g opacity={draw}>
        {[...Array(12)].map((_, i) => {
          const [px, py] = RC(i / 11 * 0.9);
          return <line key={i} x1={px} y1={py} x2={px} y2={1000} stroke="#D9D2E6" strokeWidth={10} />;
        })}
      </g>
      <path d={d} fill="none" stroke={NAVY} strokeWidth={16} strokeLinecap="round" strokeDasharray={1600} strokeDashoffset={1600 * (1 - draw)} />
      <path d={d} fill="none" stroke={ACC} strokeWidth={6} strokeLinecap="round" strokeDasharray={1600} strokeDashoffset={1600 * (1 - draw)} />
      {f > 58 && (
        <g transform={`translate(${cx} ${cy - 10}) rotate(${ang})`}>
          <rect x={-70} y={-50} width={140} height={50} rx={14} fill={RED} stroke={NAVY} strokeWidth={6} />
          <g transform="translate(0 -52) scale(0.32)"><Dina x={0} y={0} mood={mood} frame={f} /></g>
        </g>
      )}
      {f > 60 && f < 130 && (
        <text x={540} y={420} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={40} fill={GREEN} opacity={0.5 + 0.5 * Math.sin(f / 3)}>tek... tek... tek...</text>
      )}
      {f > 130 && (
        <g transform={`translate(780 520) scale(${pop(f, 130)})`}>
          <rect x={-120} y={-44} width={240} height={88} rx={44} fill={RED} />
          <text textAnchor="middle" y={14} fontFamily={SANS} fontWeight={800} fontSize={44} fill="#fff">AAAAA!</text>
        </g>
      )}
      <Pill text="NAIK CEPAT" bg={GREEN} x={300} y={900} sc={pop(f, 70)} size={28} />
      <Pill text="JATUH LEMAS" bg={RED} x={790} y={1000} sc={pop(f, 150)} size={28} />
    </g>
  );
};

const SceneSolusi: React.FC<{ f: number }> = ({ f }) => {
  // f: 0..390 ; langkah tiap 130 frame
  const step = Math.min(2, Math.floor(f / 130));
  const lf = f - step * 130;
  const labels = ["Porsi pas", "Minum air", "Jalan 10 mnt"];
  const energy = interpolate(f, [270, 380], [18, 82], clamp);
  return (
    <g>
      {/* kotak 3 langkah */}
      <g transform="translate(540 60)">
        <rect x={-420} y={-50} width={840} height={110} rx={26} fill="#fff" stroke={NAVY} strokeWidth={5} />
        <text x={-395} y={-14} fontFamily={SANS} fontWeight={800} fontSize={20} fill={NAVY}>3 LANGKAH</text>
        <text x={-395} y={14} fontFamily={SANS} fontWeight={500} fontSize={18} fill={GREY}>anti ngantuk</text>
        {[0, 1, 2].map((i) => {
          const done = step >= i;
          return (
            <g key={i} transform={`translate(${-130 + i * 250} 5) scale(${done ? pop(f, i * 130) : 1})`}>
              <rect x={-110} y={-36} width={220} height={72} rx={18} fill={done ? ACC : "none"} stroke={ACC} strokeWidth={4} strokeDasharray={done ? "0" : "10 8"} />
              <text textAnchor="middle" y={10} fontFamily={SANS} fontWeight={800} fontSize={26} fill={done ? "#fff" : ACC}>{done ? labels[i] : `${i + 1} ?`}</text>
            </g>
          );
        })}
      </g>
      {step === 0 && (
        <g transform={`translate(540 560) scale(${pop(lf, 0)})`}>
          <circle r={290} fill="#fff" stroke={NAVY} strokeWidth={8} />
          {/* pie 1/2 sayur, 1/4 protein, 1/4 nasi */}
          {[
            { a0: 0, a1: 180, c: GREEN, t: "SAYUR", tx: 0, ty: -120 },
            { a0: 180, a1: 270, c: "#D98B3A", t: "PROTEIN", tx: -130, ty: 130 },
            { a0: 270, a1: 360, c: "#EDEAF5", t: "NASI", tx: 130, ty: 130 },
          ].map((s, i) => {
            const p = prog(lf, 8 + i * 14, 30 + i * 14);
            const end = s.a0 + (s.a1 - s.a0) * p;
            const rad = (a: number) => ((a - 90) * Math.PI) / 180;
            const pa = [Math.cos(rad(s.a0)) * 270, Math.sin(rad(s.a0)) * 270];
            const pb = [Math.cos(rad(end)) * 270, Math.sin(rad(end)) * 270];
            return (
              <g key={i}>
                <path d={`M0 0 L${pa[0]} ${pa[1]} A270 270 0 ${end - s.a0 > 180 ? 1 : 0} 1 ${pb[0]} ${pb[1]}Z`} fill={s.c} stroke={NAVY} strokeWidth={5} />
                <text x={s.tx} y={s.ty} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={34} fill={NAVY} opacity={p > 0.9 ? 1 : 0}>{s.t}</text>
              </g>
            );
          })}
        </g>
      )}
      {step === 1 && (
        <g>
          <g transform={`translate(${340 - prog(lf, 30, 60) * 600} 560)`} opacity={1 - prog(lf, 30, 60)}>
            <path d="M-80 -170 L80 -170 L64 170 L-64 170Z" fill="#E0892B" stroke={NAVY} strokeWidth={8} />
            <line x1={0} y1={-250} x2={26} y2={-160} stroke={RED} strokeWidth={14} />
          </g>
          <g transform={`translate(540 ${560 + (1 - pop(lf, 40)) * 500}) scale(${1})`}>
            <rect x={-70} y={-200} width={140} height={400} rx={46} fill="#BFE6FF" stroke={NAVY} strokeWidth={8} />
            <rect x={-30} y={-250} width={60} height={56} rx={10} fill={NAVY} />
            <rect x={-70} y={-60} width={140} height={110} fill="#fff" opacity={0.8} />
            <text textAnchor="middle" y={4} fontFamily={SANS} fontWeight={800} fontSize={30} fill={NAVY}>AIR</text>
            <text textAnchor="middle" y={38} fontFamily={SANS} fontWeight={800} fontSize={30} fill={NAVY}>PUTIH</text>
            {[...Array(7)].map((_, i) => {
              const p = ((lf * 1.5 + i * 23) % 120) / 120;
              return <circle key={i} cx={-40 + random("b" + i) * 80} cy={150 - p * 300} r={6 + random("c" + i) * 6} fill="#fff" opacity={1 - p} />;
            })}
          </g>
          {lf > 70 && <Pill text="TANPA GULA TAMBAHAN" bg={GREEN} x={540} y={900} sc={pop(lf, 70)} size={30} />}
        </g>
      )}
      {step === 2 && (
        <g>
          <rect x={60} y={900} width={960} height={14} rx={7} fill={NAVY} />
          {[...Array(6)].map((_, i) => (
            <rect key={i} x={((i * 220 - lf * 7) % 1320 + 1320) % 1320 - 120} y={920} width={80} height={10} rx={5} fill="#D9D2E6" />
          ))}
          <g transform="translate(0 -40)"><Dina x={540} y={560} s={1.5} mood="happy" frame={lf * 1.2} walk /></g>
          <EnergyBar x={90} y={270} v={energy} w={420} />
          <Clock x={900} y={270} t={interpolate(lf, [0, 110], [0, 10 / 60 * 12 / 12 * 2], clamp)} r={64} />
          <Pill text="10 MENIT SAJA" bg={NAVY} x={540} y={1060} sc={pop(lf, 10)} size={32} />
        </g>
      )}
    </g>
  );
};

const SceneKamu: React.FC<{ f: number }> = ({ f }) => {
  const conf = [...Array(46)].map((_, i) => {
    const t = Math.max(0, f - 60 - random("t" + i) * 20) / 90;
    const x = 540 + (random("x" + i) - 0.5) * 1000 * Math.min(1, t * 1.4);
    const y = 700 + t * 700 - Math.sin(Math.min(1, t) * Math.PI) * 500 * random("y" + i);
    return { x, y, r: t * 540 * (random("rot" + i) - 0.5), c: [ACC, GREEN, "#6C5CE7", "#FFD23F", RED][i % 5], t };
  });
  const vs = pop(f, 40);
  return (
    <g>
      {[0, 1].map((i) => {
        const sl = (1 - pop(f, 6 + i * 8)) * (i ? 700 : -700);
        const col = i ? "#2D9CFF" : ACC;
        return (
          <g key={i} transform={`translate(${i ? 790 : 290} ${520 + sl * 0}) translate(${sl} 0)`}>
            <rect x={-230} y={-250} width={460} height={620} rx={40} fill="#fff" stroke={col} strokeWidth={10} />
            <circle cx={-170} cy={-210} r={34} fill={col} />
            <text x={-170} y={-197} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={40} fill="#fff">{i + 1}</text>
            {i === 0 ? (
              <g transform="translate(0 20)">
                <path d="M-70 -120 L70 -120 L56 150 L-56 150Z" fill="#E0892B" stroke={NAVY} strokeWidth={8} />
                <rect x={-40} y={-80} width={36} height={36} rx={6} fill="#fff" opacity={0.7} transform={`rotate(${Math.sin(f / 8) * 9})`} />
                <line x1={0} y1={-200} x2={26} y2={-110} stroke={RED} strokeWidth={12} />
              </g>
            ) : (
              <g transform="translate(0 20)">
                <rect x={-60} y={-150} width={120} height={310} rx={40} fill="#BFE6FF" stroke={NAVY} strokeWidth={8} />
                <rect x={-26} y={-196} width={52} height={46} rx={8} fill={NAVY} />
              </g>
            )}
            <rect x={-200} y={230} width={400} height={96} rx={30} fill={col} />
            <text y={290} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={34} fill="#fff">{i ? "TIM AIR PUTIH" : "TIM ES TEH"}</text>
          </g>
        );
      })}
      <g transform={`translate(540 520) scale(${vs}) rotate(${f * 4})`}>
        <circle r={62} fill={NAVY} stroke="#FFD23F" strokeWidth={8} />
        <g transform={`rotate(${-f * 4})`}><text textAnchor="middle" y={14} fontFamily={SANS} fontWeight={800} fontSize={44} fill="#fff">VS</text></g>
      </g>
      <g transform={`translate(540 980) scale(${pop(f, 55)})`}>
        <rect x={-380} y={-50} width={760} height={100} rx={50} fill={ACC} />
        <text textAnchor="middle" y={14} fontFamily={SANS} fontWeight={800} fontSize={42} fill="#fff">Ketik 1 atau 2 di komen</text>
      </g>
      {conf.map((c, i) => c.t > 0 && <rect key={i} x={c.x} y={c.y} width={16} height={26} fill={c.c} transform={`rotate(${c.r} ${c.x} ${c.y})`} opacity={1 - Math.max(0, c.t - 0.8) * 5} />)}
    </g>
  );
};

// ------------------------------------------------------------ rangka utama
const Subtitle: React.FC<{ t: number }> = ({ t }) => {
  const cur = SUBS.find(([a, b]) => t >= a && t < b);
  if (!cur) return null;
  const [a, b, text] = cur;
  const words = text.split(" ");
  const per = (b - a - 0.15) / words.length;
  const idx = Math.min(words.length - 1, Math.floor((t - a) / per));
  const lines: string[][] = [[], []];
  let len = 0;
  words.forEach((w) => {
    if (len > 17 && lines[1].length === 0) lines[1].push(w);
    else if (lines[1].length) lines[1].push(w);
    else { lines[0].push(w); len += w.length + 1; }
    if (lines[1].length) len = 99;
  });
  let k = 0;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 1500, textAlign: "center", fontFamily: SANS, fontWeight: 800, fontSize: 66, lineHeight: 1.35 }}>
      {lines.filter((l) => l.length).map((l, li) => (
        <div key={li}>
          {l.map((w) => {
            const me = k++;
            const active = me === idx;
            return (
              <span key={me} style={{
                display: "inline-block", margin: "0 8px", padding: "0 14px", borderRadius: 16,
                background: active ? NAVY : "transparent", color: active ? "#fff" : me < idx ? NAVY : GREY,
                transform: active ? "scale(1.08) rotate(-1.5deg)" : "none",
              }}>{w}</span>
            );
          })}
        </div>
      ))}
    </div>
  );
};

export const Explainer: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = frame / FPS;
  const ci = CHAPTERS.findIndex((c) => t >= c.t0 && t < c.t1);
  const chap = CHAPTERS[ci < 0 ? 5 : ci];
  const cf = frame - sec(chap.t0);
  const idx = ci < 0 ? 5 : ci;
  const loopFade = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0.0], clamp);

  const titleIn = pop(cf, 2);
  const sweepX = interpolate(cf, [0, 16], [-1300, 1500], clamp);
  const stage = (() => {
    switch (idx) {
      case 0: return <SceneMasalah f={cf} />;
      case 1: return <SceneKebiasaan f={cf} />;
      case 2: return <ScenePenyebab f={cf} />;
      case 3: return <SceneAnalogi f={cf} />;
      case 4: return <SceneSolusi f={cf} />;
      default: return <SceneKamu f={cf} />;
    }
  })();
  const kamera = 1 + Math.sin(frame / 60) * 0.006; // gerak kamera halus (bukan getar)

  return (
    <AbsoluteFill style={{ background: BG }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute" }}>
        {/* pola titik */}
        {[...Array(30)].map((_, i) => (
          <circle key={i} cx={random("dx" + i) * 1080} cy={random("dy" + i) * 1920} r={3 + random("dr" + i) * 4} fill="#FFD6B8" opacity={0.7} />
        ))}
        {/* header */}
        <text x={60} y={96} fontFamily={SANS} fontWeight={800} fontSize={26} fill={NAVY}>SAINS SEHARI-HARI</text>
        <text x={400} y={96} fontFamily={SANS} fontWeight={800} fontSize={26} fill={ACC}>· TUBUH</text>
        <g transform="translate(880 88)">
          <rect x={-150} y={-30} width={210} height={56} rx={28} fill={NAVY} />
          <text x={-45} y={8} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill="#fff">{chap.tag}</text>
        </g>
        {/* progress 6 segmen */}
        {CHAPTERS.map((c, i) => {
          const fill = i < idx ? 1 : i === idx ? (t - c.t0) / (c.t1 - c.t0) : 0;
          return (
            <g key={i}>
              <rect x={60 + i * 160} y={130} width={150} height={10} rx={5} fill="#EADFD6" />
              <rect x={60 + i * 160} y={130} width={150 * fill} height={10} rx={5} fill={i % 2 ? NAVY : ACC} />
            </g>
          );
        })}
        {/* judul */}
        <g transform={`translate(60 262) scale(${titleIn})`} style={{ transformOrigin: "60px 262px" }}>
          <Pill text={chap.pill} x={0} y={-60} size={22} />
          <text x={0} y={0} fontFamily={SANS} fontWeight={800} fontSize={74} fill={NAVY} dominantBaseline="middle" transform="translate(0 20)">
            {chap.l1}
          </text>
          <text x={0} y={0} fontFamily={SERIF} fontStyle="italic" fontWeight={600} fontSize={74} fill={ACC} transform="translate(0 100)">
            {chap.l2}
          </text>
        </g>
        {/* panggung */}
        <g transform={`translate(0 400) translate(540 500) scale(${kamera}) translate(-540 -500)`}>
          {stage}
        </g>
        {/* catatan */}
        <text x={1020} y={1470} textAnchor="end" fontFamily={SANS} fontWeight={500} fontSize={20} fill={GREY}>*ilustrasi</text>
        {/* sapuan diagonal antar bab */}
        {cf < 18 && ci > 0 && (
          <g transform={`translate(${sweepX} 0) skewX(-18)`}>
            <rect x={0} y={0} width={220} height={1920} fill={NAVY} />
            <rect x={220} y={0} width={90} height={1920} fill={ACC} />
            <rect x={310} y={0} width={50} height={1920} fill="#FFD23F" />
          </g>
        )}
      </svg>
      <Subtitle t={t} />
      <AbsoluteFill style={{ background: BG, opacity: 1 - loopFade }} />
    </AbsoluteFill>
  );
};
