import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { V2Defs } from "./PutriV2";
import { BabyHead, Defs as DesignDefs, HMood, HusbandBust, KMood, KuyangDetail, LatarPembukaArt, Swaddle } from "./KuyangDesign";
import { BedroomHD, HallwayHD, InteriorDefs, IPhone16Pro, LivingRoomHD } from "./KuyangInterior";
import { ArmHD, BabyHeld, Hand, Ibu, IbuDefs, IbuExpr, IbuHairBack, IbuHead, IbuPonytail, IbuRunSide, IbuTorso, KuyangSide } from "./KuyangIbu";

/**
 * "Kuyang" - horor Kalimantan, 56 detik (1080x1920, 30 fps).
 * Narasi dari audio pengguna (public/kuyang/narasi.wav), latar suara dari scripts/make_kuyang_audio.py.
 * Gaya: gambar jelas dan terang, tanpa efek cahaya tambahan.
 */

const C = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);
const W = 1080;
const H = 1920;
const LINE = "#2a1810";
const ink = (w: number) => ({ stroke: LINE, strokeWidth: w, strokeLinejoin: "round" as const, strokeLinecap: "round" as const });
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

/* ------------------------------------------------------------------ */
/* Subtitle: waktu tiap kata diambil dari transkripsi audio              */
/* ------------------------------------------------------------------ */
const WORDS: [string, number][][] = [
  [["Kalau", 0], ["kamu", 5], ["tinggal", 17], ["di", 28], ["Kalimantan,", 32], ["jangan", 67], ["pernah", 79], ["membuka", 90], ["jendela", 100], ["ketika", 114], ["mendengar", 124], ["suara", 136], ["bayi", 145], ["menangis", 154], ["tengah", 166], ["malam.", 174]],
  [["Malam", 211], ["itu,", 233], ["seorang", 255], ["ibu", 272], ["muda", 280], ["di", 294], ["Tanah", 299], ["Grogot", 307], ["sedang", 317], ["menidurkan", 325], ["bayinya.", 340]],
  [["Tiba-tiba,", 382], ["terdengar", 418], ["suara", 432], ["tangisan", 439], ["dari", 452], ["luar", 460], ["rumah.", 467]],
  [["Anehnya,", 512], ["suara", 549], ["itu", 557], ["semakin", 562], ["mendekat.", 571]],
  [["Saat", 616], ["mengintip", 629], ["dari", 643], ["balik", 649], ["tirai,", 657], ["tubuhnya", 690], ["langsung", 704], ["membeku.", 712]],
  [["Sebuah", 751], ["kepala", 763], ["perempuan", 775], ["berambut", 791], ["panjang,", 804], ["melayang", 830], ["tepat", 847], ["di", 868], ["depan", 872], ["jendela.", 878]],
  [["Dengan", 916], ["panik,", 936], ["ia", 956], ["menggendong", 961], ["bayinya", 974], ["dan", 986], ["berlari", 991], ["ke", 1004], ["kamar.", 1007]],
  [["Namun,", 1033], ["tiba-tiba", 1064], ["suaminya", 1076], ["menelepon.", 1090]],
  [["“Jangan", 1131], ["buka", 1144], ["pintu", 1151], ["kamar,", 1156], ["aku", 1174], ["masih", 1178], ["di", 1183], ["jalan.”", 1187]],
  [["Seketika,", 1229], ["terdengar", 1268], ["suara", 1281], ["dari", 1295], ["belakang", 1303], ["tubuhnya.", 1312]],
  [["“Sayang,", 1373], ["kamu", 1417], ["bicara", 1424], ["sama", 1433], ["siapa?”", 1439]],
  [["Padahal,", 1488], ["sejak", 1518], ["tadi,", 1528], ["suaminya", 1538], ["sedang", 1550], ["duduk", 1556], ["di", 1566], ["dalam", 1570], ["kamar.", 1575]],
  [["“...aku", 1590], ["masih", 1604], ["di", 1619], ["jalan...”", 1630]],
];
const RED = ["“...aku", "jalan...”", "menangis", "kepala", "melayang", "belakang", "duduk", "“Jangan", "“Sayang,"];

const Subtitles: React.FC = () => {
  const f = useCurrentFrame();
  const idx = WORDS.findIndex((l, i) => {
    const end = i + 1 < WORDS.length ? WORDS[i + 1][0][1] - 4 : 1665;
    return f >= l[0][1] - 2 && f < end;
  });
  if (idx < 0) return null;
  const line = WORDS[idx];
  const quote = line[0][0].startsWith("“");
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 190 }}>
      <div style={{ width: 940, textAlign: "center", lineHeight: 1.22 }}>
        {line.map(([w, t], i) => {
          const op = interpolate(f, [t - 2, t + 3], [0, 1], C);
          const y = interpolate(f, [t - 2, t + 5], [12, 0], C);
          const red = RED.some((r) => w.startsWith(r)) || line[0][0] === "“...aku";
          return (
            <span
              key={i}
              style={{
                display: "inline-block",
                marginRight: 14,
                opacity: op,
                transform: `translateY(${y}px)`,
                fontFamily: "Playfair Display",
                fontWeight: 700,
                fontStyle: quote ? "italic" : "normal",
                fontSize: 60,
                color: red ? "#ff4a3a" : "#ffffff",
                WebkitTextStroke: "2px #140806",
                paintOrder: "stroke",
                textShadow: "0 5px 0 #140806",
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/** Ayunan bayi khas Kalimantan: kain sarung digantung pegas dari plafon. Koordinat sama dengan Ibu. */
const AYUN_X = 1130;
const AYUN_TOP = -700;
const Ayunan: React.FC<{ a: number; baby?: boolean; cry?: boolean; t: number }> = ({ a, baby = true, cry, t }) => {
  const spring = Array.from({ length: 12 })
    .map((_, i) => `${i % 2 ? AYUN_X + 22 : AYUN_X - 22} ${380 + i * 14}`)
    .join(" L");
  return (
    <g transform={`rotate(${a} ${AYUN_X} ${AYUN_TOP})`}>
      <line x1={AYUN_X} y1={AYUN_TOP} x2={AYUN_X} y2={380} stroke="#3a2a1c" strokeWidth={8} />
      <path d={`M${AYUN_X} 380 L${spring} L${AYUN_X} 560`} stroke="#8a8e96" strokeWidth={7} fill="none" strokeLinejoin="round" />
      <path d={`M${AYUN_X} 560 L${AYUN_X - 140} 1000 M${AYUN_X} 560 L${AYUN_X + 140} 1000`} stroke="#3a2a1c" strokeWidth={7} />
      {baby && (
        <g transform={`translate(${AYUN_X} 1078) rotate(${Math.sin(t / 25) * 3}) scale(0.36) translate(-540 -700)`}>
          <BabyHead m={cry ? "nangis" : "tidur"} id={cry ? "aybc" : "ayb"} />
        </g>
      )}
      <path d={`M${AYUN_X - 150} 1000 C${AYUN_X - 190} 1200 ${AYUN_X - 150} 1450 ${AYUN_X} 1500 C${AYUN_X + 150} 1450 ${AYUN_X + 190} 1200 ${AYUN_X + 150} 1000 Q${AYUN_X} 1110 ${AYUN_X - 150} 1000Z`} fill="#7a3a8a" {...ink(5)} />
      {/* motif sarung kotak-kotak */}
      <clipPath id="ayunClip">
        <path d={`M${AYUN_X - 150} 1000 C${AYUN_X - 190} 1200 ${AYUN_X - 150} 1450 ${AYUN_X} 1500 C${AYUN_X + 150} 1450 ${AYUN_X + 190} 1200 ${AYUN_X + 150} 1000 Q${AYUN_X} 1110 ${AYUN_X - 150} 1000Z`} />
      </clipPath>
      <g clipPath="url(#ayunClip)">
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <g key={i}>
            <rect x={AYUN_X - 220} y={1040 + i * 80} width={440} height={22} fill="#e0b040" opacity={0.8} />
            <rect x={AYUN_X - 200 + i * 80} y={980} width={18} height={560} fill="#4a1e5a" opacity={0.6} />
          </g>
        ))}
      </g>
      <path d={`M${AYUN_X - 150} 1000 Q${AYUN_X} 1110 ${AYUN_X + 150} 1000`} fill="none" {...ink(5)} />
      <rect x={AYUN_X - 170} y={988} width={340} height={24} rx={10} fill="#6a4426" {...ink(4)} />
    </g>
  );
};

/** Ujung kiri palang kayu ayunan setelah diputar (tempat tangan ibu menggenggam). */
const ayunHand = (a: number) => {
  const r = (a * Math.PI) / 180;
  const x = -158;
  const y = 1000 - AYUN_TOP;
  return { x: AYUN_X + x * Math.cos(r) - y * Math.sin(r), y: AYUN_TOP + x * Math.sin(r) + y * Math.cos(r) };
};

const Frame: React.FC<{ children: React.ReactNode; bg?: string }> = ({ children, bg = "#000" }) => (
  <AbsoluteFill style={{ background: bg }}>
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <V2Defs />
      <DesignDefs />
      <InteriorDefs />
      <IbuDefs />
      {children}
    </svg>
  </AbsoluteFill>
);

/** Kamera: zoom ke titik (x,y) dengan skala s. */
const cam = (s: number, x = 540, y = 960, dx = 0, dy = 0) => `translate(${540 + dx} ${960 + dy}) scale(${s}) translate(${-x} ${-y})`;

/** Tiang kayu di depan kamera (kedalaman). */
const Pillar: React.FC<{ x: number; w?: number }> = ({ x, w = 110 }) => (
  <g>
    <rect x={x} y={-50} width={w} height={2020} fill="url(#iPost)" {...ink(6)} />
    <rect x={x} y={-50} width={w} height={2020} filter="url(#iwood)" opacity={0.5} />
  </g>
);

/** Kemiringan kepala patah-patah. */
const jerk = (f: number, amp = 14, step = 10) => {
  const k = Math.floor(f / step);
  const a0 = (rnd(k - 1) - 0.5) * 2 * amp;
  const a1 = (rnd(k) - 0.5) * 2 * amp;
  const l = f % step;
  return l < 2 ? a0 + ((a1 - a0) * l) / 2 : a1;
};


/** Pemandangan luar jendela malam. */
const NightOutside: React.FC = () => (
  <g>
    <rect width={W} height={H} fill="#1f2e50" />
    <circle cx={880} cy={360} r={70} fill="#e8ecd8" />
    <path d="M-50 1500 Q100 1300 220 1420 Q340 1260 470 1400 Q600 1280 740 1420 Q880 1300 1130 1440 L1130 1950 L-50 1950Z" fill="#132034" />
  </g>
);

/** Bingkai jendela + tirai tepi + dinding bawah (sill) di depan kamera. */
const WindowFrameFG: React.FC<{ sill?: number }> = ({ sill = 1720 }) => (
  <g>
    <rect x={0} y={sill} width={W} height={H - sill} fill="#7a5238" />
    <rect x={-20} y={sill - 30} width={W + 40} height={50} fill="#5a3a24" {...ink(5)} />
    <rect x={0} y={0} width={W} height={H} fill="none" stroke="#4a2e1c" strokeWidth={90} />
    <path d="M0 0 L190 0 C170 600 200 1300 160 1720 L0 1720Z M1080 0 L890 0 C910 600 880 1300 920 1720 L1080 1720Z" fill="#c84a3a" {...ink(6)} />
    <path d="M70 0 Q90 860 60 1720 M130 0 Q110 860 120 1720 M1010 0 Q990 860 1020 1720 M950 0 Q970 860 960 1720" stroke="#9c3226" strokeWidth={10} fill="none" />
  </g>
);

/** Tetes darah mengalir di kaca. */
const BloodDrip: React.FC<{ x: number; y0: number; len: number }> = ({ x, y0, len }) =>
  len <= 0 ? null : (
    <g>
      <path d={`M${x - 6} ${y0} Q${x - 4} ${y0 + len * 0.5} ${x} ${y0 + len} Q${x + 4} ${y0 + len * 0.5} ${x + 6} ${y0}Z`} fill="#8e1a2a" />
      <ellipse cx={x} cy={y0 + len} rx={10} ry={13} fill="#8e1a2a" />
      <ellipse cx={x - 3} cy={y0 + len - 4} rx={3} ry={4} fill="#d0606a" />
    </g>
  );


/** Garis kelebat untuk transisi whip pan. */
const Streaks: React.FC<{ o: number }> = ({ o }) =>
  o <= 0 ? null : (
    <g opacity={o}>
      <rect width={W} height={H} fill="#000" opacity={0.25} />
      {Array.from({ length: 26 }).map((_, i) => (
        <rect key={i} x={rnd(i) * 900 - 300} y={rnd(i + 40) * H} width={500 + rnd(i + 7) * 700} height={4 + rnd(i + 3) * 14} fill={i % 3 ? "#f4e8d8" : "#2a1810"} opacity={0.6} />
      ))}
    </g>
  );


/** 13. Judul. */
const STitle: React.FC = () => {
  const f = useCurrentFrame();
  const op = interpolate(f, [2, 14], [0, 1], C);
  const s = interpolate(f, [0, 90], [1.08, 1]);
  return (
    <AbsoluteFill style={{ background: "#0e0a0c", alignItems: "center", justifyContent: "center" }}>
      <div style={{ textAlign: "center", opacity: op, transform: `scale(${s})` }}>
        <div style={{ fontFamily: "Playfair Display", fontWeight: 700, fontSize: 170, letterSpacing: 16, color: "#e8302a" }}>KUYANG</div>
        <div style={{ fontFamily: "Playfair Display", fontStyle: "italic", fontSize: 44, color: "#d8c8b8", marginTop: 10 }}>Cerita rakyat Kalimantan</div>
        <div style={{ fontFamily: "Playfair Display", fontStyle: "italic", fontSize: 36, color: "#a89888", marginTop: 40 }}>Jangan buka jendelamu malam ini.</div>
      </div>
    </AbsoluteFill>
  );
};


/* ================================================================== */
/* ADEGAN v3: memakai desain HD (ibu, bayi, suami, kuyang, interior)    */
/* ================================================================== */

/** Bayangan jatuh lembut karakter setengah badan ke dinding (menyatu dengan latar). */
const IbuShadow: React.FC<{ dx?: number; dy?: number; o?: number }> = ({ dx = 46, dy = 26, o = 0.2 }) => (
  <g transform={`translate(${dx} ${dy})`} opacity={o}>
    <path d="M340 760 C316 556 418 404 540 402 C662 404 764 556 740 760 C730 860 690 960 620 1010 L640 1120 C760 1150 830 1190 860 1260 C930 1400 930 1700 920 2140 L160 2140 C150 1700 150 1400 220 1260 C250 1190 320 1150 440 1120 L460 1010 C390 960 350 860 340 760Z" fill="#1a0c06" filter="url(#ib20)" />
  </g>
);

/** Langit malam luar jendela: gradasi, bintang, bulan, pepohonan berlapis. */
const NightHD: React.FC<{ t?: number }> = ({ t = 0 }) => (
  <g>
    <defs>
      <linearGradient id="nhSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#141e40" />
        <stop offset="0.6" stopColor="#2c3e72" />
        <stop offset="1" stopColor="#4a5c90" />
      </linearGradient>
      <radialGradient id="nhMoon" cx="0.4" cy="0.4" r="0.6">
        <stop offset="0" stopColor="#fffbe8" />
        <stop offset="1" stopColor="#d8d4b8" />
      </radialGradient>
    </defs>
    <rect x={-200} y={-200} width={1480} height={2400} fill="url(#nhSky)" />
    {Array.from({ length: 50 }).map((_, i) => (
      <circle key={i} cx={rnd(i + 3) * 1080} cy={rnd(i + 70) * 1100} r={rnd(i + 9) * 2.6 + 1} fill="#fff" opacity={0.45 + 0.4 * Math.sin(t / 9 + i)} />
    ))}
    <circle cx={860} cy={360} r={74} fill="url(#nhMoon)" />
    <circle cx={836} cy={340} r={13} fill="#cfcbb0" />
    <circle cx={884} cy={384} r={9} fill="#cfcbb0" />
    <path d="M-60 1300 Q60 1120 180 1240 Q300 1080 430 1220 Q560 1100 700 1230 Q840 1110 1140 1260 L1140 2000 L-60 2000Z" fill="#22345a" />
    <path d="M-60 1460 Q100 1300 220 1420 Q340 1260 470 1400 Q600 1280 740 1420 Q880 1300 1140 1440 L1140 2000 L-60 2000Z" fill="#16243e" />
    {[120, 380, 640, 900].map((x, i) => (
      <path key={i} d={`M${x} 1500 L${x + 10} 1260 M${x + 10} 1270 q-80 -10 -120 30 M${x + 10} 1270 q70 -30 120 0 M${x + 10} 1270 q-30 -60 -90 -70 M${x + 10} 1270 q40 -70 100 -60`} stroke="#0e182c" strokeWidth={i % 2 ? 10 : 14} fill="none" strokeLinecap="round" />
    ))}
  </g>
);

/** 1. Rumah panggung di tepi sungai (latar pembuka HD), kamera mendekat ke rumah. */
const S1HouseV3: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 200], [1.0, 1.7], { easing: ease });
  const y = interpolate(f, [0, 200], [960, 1120], { easing: ease });
  const x = interpolate(f, [0, 200], [540, 470], { easing: ease });
  return (
    <Frame bg="#0a1228">
      <g transform={cam(s, x, y)}>
        <LatarPembukaArt t={f} />
      </g>
    </Frame>
  );
};

/** 2-3. Ibu mengayun ayunan bayi (tangan menggenggam bibir ayunan), lalu menoleh ke jendela. */
const SMomV3: React.FC<{ part: 2 | 3 }> = ({ part }) => {
  const f = useCurrentFrame();
  const t = f + (part === 3 ? 165 : 0);
  let e: IbuExpr;
  let s: number;
  let amp: number;
  let turn = 0;
  if (part === 2) {
    const blink = f % 70 > 64;
    e = { open: blink ? 0.08 : 0.5, dx: 16, dy: 12, browL: 2, browR: 2, mouth: "smile", smile: 0.8 };
    s = interpolate(f, [0, 165], [0.78, 0.84]);
    amp = 7;
    turn = 0.15;
  } else {
    const look = interpolate(f, [12, 26], [0, 1], { ...C, easing: ease });
    turn = 0.15 - look * 0.6;
    e = { open: 0.5 + look * 0.45, dx: 16 - 40 * look, dy: 12 - look * 12, browL: 2 + look * 9, browR: 2 + look * 9, mouth: look > 0.5 ? "neutral" : "smile", smile: 0.8 * (1 - look) };
    s = interpolate(f, [0, 145], [0.84, 1.0], { easing: ease });
    amp = 7 * interpolate(f, [8, 40], [1, 0], C);
  }
  const a = Math.sin(t / 22) * amp;
  return (
    <Frame>
      <g transform={cam(1.05 + (s - 0.78) * 0.4, 540, 900)}>
        <LivingRoomHD wind={part === 3 ? Math.sin(f / 7) * 0.35 : 0} />
      </g>
      <g transform={`translate(${part === 3 ? interpolate(f, [0, 145], [0, 60], { easing: ease }) : 0} 0) ${cam(s, 540, 1150, -190, 240)}`}>
        <IbuShadow />
        <Ayunan a={a} t={t} />
        <Ibu e={e} id={`m${part}`} t={t} pose="reach" hand={ayunHand(a)} sway={a} turn={turn} />
      </g>
      <Pillar x={-40} />
    </Frame>
  );
};

/** 4. Jendela: tirai bergoyang, kuyang melintas cepat di luar (tampak samping). */
const S4WindowV3: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 100], [1.5, 2.1], { easing: ease });
  const wind = Math.sin(f / 5) * 0.6 * interpolate(f, [0, 100], [0.4, 1]);
  const hx = interpolate(f, [46, 78], [-120, 760], C);
  const fly = (
    <g transform={`translate(${hx - 190} 380) scale(0.33)`}>
      <KuyangSide t={f} id="s4" />
    </g>
  );
  return (
    <Frame>
      <g transform={cam(s, 270, 660)}>
        <LivingRoomHD wind={wind} outside={fly} />
      </g>
      {[0, 1, 2].map((i) => {
        const t0 = 8 + i * 28;
        const op = interpolate(f, [t0, t0 + 6, t0 + 22, t0 + 30], [0, 1, 1, 0], C);
        const sc = 0.8 + i * 0.35 + (f - t0) * 0.004;
        return (
          <text key={i} x={540 + (i - 1) * 180} y={1250 + i * 110} textAnchor="middle" opacity={op} transform={`rotate(${(i - 1) * 8} 540 1250)`} fontFamily="Playfair Display" fontStyle="italic" fontWeight={700} fontSize={70 * sc} fill="#fff" stroke="#140806" strokeWidth={6} paintOrder="stroke">
            oek... oek...
          </text>
        );
      })}
    </Frame>
  );
};

/** 5. Mengintip dari balik tirai (tangan menjepit tepi tirai), membeku, lalu tersentak. */
const S5PeekV3: React.FC = () => {
  const f = useCurrentFrame();
  const open = interpolate(f, [0, 30], [0, 1], { ...C, easing: ease });
  const freeze = f > 74;
  const flinch = interpolate(f, [76, 84], [0, 1], { ...C, easing: Easing.out(Easing.back(2)) });
  const shake = freeze ? (rnd(f) - 0.5) * 6 : 0;
  const e: IbuExpr = freeze ? { open: 1.05, dx: -6, dy: 0, browL: 17, browR: 17, mouth: "open" } : { open: 0.88, dx: -16, dy: 0, browL: 6, browR: 6, mouth: "neutral" };
  const cx = 1080 - open * 380;
  const curtain = (d: string) => (
    <g>
      <path d={d} fill="url(#iCurtain)" {...ink(6)} />
    </g>
  );
  return (
    <Frame bg="#b38a58">
      <rect x={-100} y={-100} width={1300} height={2200} fill="url(#iAnyam)" />
      <g transform={`translate(${shake} 0)`}>
        <g transform={cam(1.75 - flinch * 0.18, 560, 800, 120 + flinch * 40, -60 + flinch * 20)}>
          <IbuShadow dx={-60} o={0.25} />
          <IbuHairBack turn={-0.2} />
          <IbuTorso id="peek" />
          <IbuPonytail turn={-0.2} />
          <IbuHead e={e} id="peek" turn={-0.2 + flinch * 0.1} />
        </g>
        {curtain(`M-100 -100 L${cx - 360} -100 C${cx - 380} 600 ${cx - 330} 1300 ${cx - 370} 2100 L-100 2100Z`)}
        {/* tangan menggenggam tepi tirai kanan (jari di balik tirai) */}
        <g>
          <path d={`M${cx - 120} ${1560 - flinch * 40} L${cx - 420} ${2000}`} stroke="#6a2c22" strokeWidth={128} strokeLinecap="round" />
          <path d={`M${cx - 120} ${1560 - flinch * 40} L${cx - 420} ${2000}`} stroke="#eeb08a" strokeWidth={118} strokeLinecap="round" />
          <Hand pose="grip" side="R" x={cx - 120} y={1560 - flinch * 40} rot={70} s={1.7} />
        </g>
        {curtain(`M${cx} -100 L1300 -100 L1300 2100 L${cx + 20} 2100 C${cx - 20} 1300 ${cx + 30} 600 ${cx} -100Z`)}
        {[0, 1, 2, 3].map((i) => (
          <g key={i}>
            <path d={`M${cx - 420 - i * 120} -100 Q${cx - 440 - i * 120} 900 ${cx - 430 - i * 120} 2100 M${cx + 80 + i * 110} -100 Q${cx + 60 + i * 110} 900 ${cx + 90 + i * 110} 2100`} stroke="#6a1a14" strokeWidth={12} fill="none" opacity={0.55} />
            <path d={`M${cx - 404 - i * 120} -100 Q${cx - 424 - i * 120} 900 ${cx - 414 - i * 120} 2100 M${cx + 96 + i * 110} -100 Q${cx + 76 + i * 110} 900 ${cx + 106 + i * 110} 2100`} stroke="#f08070" strokeWidth={4} fill="none" opacity={0.45} />
          </g>
        ))}

      </g>
    </Frame>
  );
};

/** 6. Kuyang muncul bertahap: darah menetes di kaca, mata naik dari bawah, kepala patah-patah. */
const S6RevealV3: React.FC = () => {
  const f = useCurrentFrame();
  const rise = interpolate(f, [14, 72], [1250, 0], { ...C, easing: Easing.out(Easing.cubic) });
  const s = interpolate(f, [0, 165], [0.95, 1.18]);
  const bob = f > 72 ? Math.sin((f - 72) / 16) * 18 : 0;
  const tilt = f > 80 ? jerk(f) : 0;
  const grin = interpolate(f, [90, 120], [0.1, 1], C);
  const m: KMood = { grin, open: grin * 0.35, stare: interpolate(f, [60, 80], [0, 1], C), brow: grin * 6 };
  return (
    <Frame bg="#141e40">
      <NightHD t={f} />
      <g transform={`${cam(s, 540, 860, 0, rise + bob)} rotate(${tilt} 540 760)`}>
        <KuyangDetail m={m} id="k6" sway={Math.sin(f / 14) * 14} />
      </g>
      <BloodDrip x={720} y0={90} len={interpolate(f, [0, 60], [0, 520], C)} />
      <BloodDrip x={300} y0={90} len={interpolate(f, [100, 165], [0, 380], C)} />
      <WindowFrameFG />
    </Frame>
  );
};

/** 7a. Kedua tangan ibu meraih bayi dari ayunan lalu mengangkatnya. */
const S7GrabV3: React.FC = () => {
  const f = useCurrentFrame();
  const reach = interpolate(f, [0, 10], [0, 1], { ...C, easing: Easing.out(Easing.cubic) });
  const lift = interpolate(f, [16, 38], [0, 1], { ...C, easing: Easing.in(Easing.cubic) });
  const taken = f >= 16;
  const a = taken ? Math.sin((f - 16) / 3) * 14 * (1 - lift * 0.5) : 0;
  const up = -1100 * lift;
  const hl = { x: interpolate(reach, [0, 1], [AYUN_X - 420, AYUN_X - 170]), y: interpolate(reach, [0, 1], [1500, 1110]) + up };
  const hr = { x: interpolate(reach, [0, 1], [AYUN_X + 420, AYUN_X + 170]), y: interpolate(reach, [0, 1], [1500, 1110]) + up };
  return (
    <Frame>
      <g transform={cam(1.25, AYUN_X, 1100)}>
        <LivingRoomHD />
        <Ayunan a={a} baby={!taken} cry t={f + 900} />
        {taken && <BabyHeld x={AYUN_X} y={1110 + up} rot={-90} s={0.4} mood="nangis" id="grab" />}
        <ArmHD sx={AYUN_X - 520} sy={1960 + up * 0.7} hx={hl.x} hy={hl.y} bend={1} L1={420} L2={400} pose={taken ? "cradle" : "open"} side="L" handRot={taken ? 20 : 0} hs={1.2} th={1.45} />
        <ArmHD sx={AYUN_X + 520} sy={1960 + up * 0.7} hx={hr.x} hy={hr.y} bend={-1} L1={420} L2={400} pose={taken ? "cradle" : "open"} side="R" handRot={taken ? -20 : 0} hs={1.2} th={1.45} />
      </g>
      {lift > 0.2 && (
        <g stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.8}>
          <path d="M300 1500 l0 120 M420 1560 l0 160 M660 1560 l0 160 M780 1500 l0 120" />
        </g>
      )}
    </Frame>
  );
};

/** Dinding samping lorong untuk tracking shot: papan, tiang, pintu bertirai, bingkai. ox = geser dunia. */
const HallSide: React.FC<{ ox: number }> = ({ ox }) => {
  const seg = 760;
  const first = Math.floor(ox / seg) - 1;
  return (
    <g>
      <defs>
        <linearGradient id="hsWall" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#6a4630" />
          <stop offset="0.6" stopColor="#8a6040" />
          <stop offset="1" stopColor="#5a3a24" />
        </linearGradient>
        <linearGradient id="hsFloor" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#4a2e1c" />
          <stop offset="1" stopColor="#6e4a30" />
        </linearGradient>
      </defs>
      <rect x={-100} y={-100} width={1300} height={1800} fill="url(#hsWall)" />
      <rect x={-100} y={-100} width={1300} height={300} fill="#2a1a10" />
      <g transform={`translate(${-ox} 0)`}>
        {Array.from({ length: 5 }).map((_, k) => {
          const i = first + k;
          const x0 = i * seg;
          return (
            <g key={i}>
              {/* papan vertikal */}
              {Array.from({ length: 8 }).map((__, j) => (
                <line key={j} x1={x0 + j * 95} y1={200} x2={x0 + j * 95} y2={1600} stroke="#4a2e1c" strokeWidth={4} opacity={0.7} />
              ))}
              <rect x={x0} y={200} width={seg} height={1400} filter="url(#iwood)" opacity={0.55} />
              {/* tiang */}
              <rect x={x0 - 45} y={160} width={90} height={1460} fill="url(#iPost)" {...ink(5)} />
              {/* balok atas */}
              <rect x={x0 - 60} y={170} width={seg + 120} height={46} fill="url(#iBeam)" {...ink(4)} />
              {i % 2 === 0 ? (
                <g>
                  {/* pintu bertirai */}
                  <rect x={x0 + 220} y={520} width={330} height={1080} fill="#2a1a10" {...ink(5)} />
                  <path d={`M${x0 + 210} 500 L${x0 + 560} 500 L${x0 + 560} 1300 C${x0 + 470} 1340 ${x0 + 300} 1340 ${x0 + 210} 1300Z`} fill="url(#iCurtain)" {...ink(4)} />
                  {[0.2, 0.4, 0.6, 0.8].map((q) => (
                    <path key={q} d={`M${x0 + 210 + 350 * q} 510 Q${x0 + 200 + 350 * q} 900 ${x0 + 210 + 350 * q} 1310`} stroke="#6a1a14" strokeWidth={8} fill="none" opacity={0.5} />
                  ))}
                  <rect x={x0 + 200} y={486} width={370} height={20} rx={10} fill="#4a2e1c" {...ink(3)} />
                </g>
              ) : (
                <g>
                  {/* bingkai foto & kalender */}
                  <rect x={x0 + 240} y={640} width={200} height={250} fill="#c9a24a" {...ink(4)} />
                  <rect x={x0 + 262} y={662} width={156} height={206} fill="#9ab8c8" />
                  <circle cx={x0 + 340} cy={740} r={34} fill="#e8b890" />
                  <path d={`M${x0 + 280} 868 Q${x0 + 340} 790 ${x0 + 400} 868`} fill="#3a4a6a" />
                  <rect x={x0 + 500} y={700} width={150} height={190} fill="#f4efe2" {...ink(3)} />
                  <rect x={x0 + 500} y={700} width={150} height={44} fill="#c83a32" />
                  {Array.from({ length: 12 }).map((__, j) => (
                    <rect key={j} x={x0 + 512 + (j % 4) * 34} y={758 + Math.floor(j / 4) * 40} width={22} height={26} fill="#d8cfbc" />
                  ))}
                </g>
              )}
            </g>
          );
        })}
      </g>
      {/* lantai papan */}
      <rect x={-100} y={1600} width={1300} height={400} fill="url(#hsFloor)" />
      <rect x={-100} y={1590} width={1300} height={24} fill="#3a2414" />
      <g transform={`translate(${-(ox * 1.3) % 240} 0)`}>
        {Array.from({ length: 8 }).map((_, j) => (
          <line key={j} x1={j * 240 - 120} y1={1614} x2={j * 240 - 260} y2={1920} stroke="#3a2414" strokeWidth={4} />
        ))}
      </g>
      {[1680, 1760, 1850].map((y) => (
        <line key={y} x1={-100} y1={y} x2={1200} y2={y} stroke="#3a2414" strokeWidth={3} opacity={0.7} />
      ))}
    </g>
  );
};

/** 7b. Lari: (a) dari depan di lorong HD, (b) tracking shot dari samping badan penuh. */
const S7RunV3: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 26) {
    const bounce = Math.abs(Math.sin(f / 4)) * -34;
    const e: IbuExpr = { open: 1, dx: 6, dy: 0, browL: 16, browR: 14, mouth: "open" };
    return (
      <Frame bg="#3a2414">
        <HallwayHD p={f * 0.09} />
        <g transform={`${cam(interpolate(f, [0, 26], [0.86, 1.0]), 540, 1150, Math.sin(f / 6) * 20, 300 + bounce)} rotate(${Math.sin(f / 4) * 4} 540 1400)`}>
          <Ibu e={e} id="run" t={f} pose="baby" baby="nangis" sway={Math.sin(f / 4) * 40} />
        </g>
      </Frame>
    );
  }
  const g = f - 26;
  const p = g * 0.42;
  return (
    <Frame bg="#3a2414">
      <HallSide ox={g * 34} />
      {/* bayangan kontak di lantai */}
      <ellipse cx={500} cy={1688} rx={210 - Math.abs(Math.sin(p)) * 40} ry={22} fill="#1e120a" opacity={0.35} filter="url(#ib8)" />
      <g transform="translate(500 1700) scale(0.62) translate(-600 -2780)">
        <IbuRunSide p={p} id="side" />
      </g>
      {(() => {
        const x = 1300 - ((g * 70) % 2200);
        return <Pillar x={x} w={170} />;
      })()}
    </Frame>
  );
};

/** 7c. Pintu kamar dibanting, tangan menggeser grendel. */
const S7DoorV3: React.FC = () => {
  const f = useCurrentFrame();
  const w = interpolate(f, [0, 5], [0.12, 1], { ...C, easing: Easing.in(Easing.quad) });
  const shake = f >= 5 && f < 11 ? (rnd(f) - 0.5) * 30 : 0;
  const bolt = interpolate(f, [10, 16], [0, 1], { ...C, easing: ease });
  const xR = 330 + 420 * w;
  const sk = (1 - w) * 70;
  return (
    <Frame>
      <g transform={`translate(${shake} ${shake * 0.4})`}>
        <g transform={cam(1.0)}>
          <BedroomHD bed={false} window={false} />
          <rect x={300} y={470} width={480} height={1060} fill="#1e120a" {...ink(6)} />
          <defs>
            <linearGradient id="doorG" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor="#6a4428" />
              <stop offset="0.5" stopColor="#9a6a42" />
              <stop offset="1" stopColor="#7a5032" />
            </linearGradient>
          </defs>
          <path d={`M330 500 L${xR} ${500 + sk} L${xR} ${1500 - sk} L330 1500Z`} fill="url(#doorG)" {...ink(6)} />
          <path d={`M330 500 L${xR} ${500 + sk} L${xR} ${1500 - sk} L330 1500Z`} filter="url(#iwood)" opacity={0.6} />
          <path d={`M${330 + (xR - 330) * 0.15} ${560 + sk * 0.3} L${330 + (xR - 330) * 0.85} ${560 + sk * 0.8} L${330 + (xR - 330) * 0.85} ${960} L${330 + (xR - 330) * 0.15} 960Z M${330 + (xR - 330) * 0.15} 1040 L${330 + (xR - 330) * 0.85} 1040 L${330 + (xR - 330) * 0.85} ${1440 - sk * 0.8} L${330 + (xR - 330) * 0.15} ${1440 - sk * 0.3}Z`} fill="none" stroke="#4a2e18" strokeWidth={8} />
          {w >= 1 ? (
            <g>
              <rect x={640} y={990} width={110} height={30} rx={6} fill="#b8b8c0" {...ink(4)} />
              <rect x={700 + bolt * 70} y={998} width={80} height={14} rx={7} fill="#e0e0e8" {...ink(3)} />
              <rect x={770} y={980} width={30} height={50} fill="#9898a0" {...ink(3)} />
              <ArmHD sx={1060} sy={1640} hx={720 + bolt * 70} hy={1080} bend={-1} L1={360} L2={340} pose="grip" side="R" handRot={0} hs={1.05} th={1.25} />
            </g>
          ) : (
            <ArmHD sx={xR + 380} sy={1500} hx={xR + 40} hy={1080} bend={-1} L1={360} L2={340} pose="open" side="R" handRot={-30} hs={1.05} th={1.25} />
          )}
        </g>
      </g>
    </Frame>
  );
};

/** Tangan kiri memegang ponsel: telapak di bawah ponsel, ibu jari di tepi kiri, jari di tepi kanan. */
const PhoneGripBack: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-380 1100 C-370 820 -320 620 -236 480 L-20 480 C0 640 -30 860 -60 1100Z" fill="#eeb08a" stroke="#6a2c22" strokeWidth={5} />
    <path d="M-300 1100 C-290 820 -250 640 -200 540" stroke="#d4876c" strokeWidth={40} fill="none" opacity={0.5} />
  </g>
);
const PhoneGrip: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[0, 1, 2].map((i) => (
      <g key={i}>
        <rect x={210} y={80 + i * 92} width={70} height={64} rx={30} fill="#eeb08a" stroke="#6a2c22" strokeWidth={4} />
        <ellipse cx={226} cy={112 + i * 92} rx={12} ry={16} fill="#f8d2c4" stroke="#c07a6a" strokeWidth={1.5} />
        <rect x={240} y={86 + i * 92} width={36} height={18} rx={9} fill="#ffd2b0" opacity={0.6} />
      </g>
    ))}
    <g transform="rotate(-8 -236 300)">
      <rect x={-272} y={190} width={72} height={190} rx={36} fill="#eeb08a" stroke="#6a2c22" strokeWidth={4} />
      <rect x={-262} y={200} width={20} height={150} rx={10} fill="#d4876c" opacity={0.5} />
      <ellipse cx={-236} cy={222} rx={18} ry={22} fill="#f8d2c4" stroke="#c07a6a" strokeWidth={1.5} />
    </g>
  </g>
);

/** Lengan bawah + tangan menunjuk dari kanan bawah; ujung telunjuk tepat di (tx,ty). */
const PointArm: React.FC<{ tx: number; ty: number; rot: number; s: number }> = ({ tx, ty, rot, s }) => {
  const r = (rot * Math.PI) / 180;
  const lx = 31 * s;
  const ly = -176 * s;
  const wx = tx - (lx * Math.cos(r) - ly * Math.sin(r));
  const wy = ty - (lx * Math.sin(r) + ly * Math.cos(r));
  const ex = wx + 420;
  const ey = wy + 820;
  return (
    <g>
      <path d={`M${wx} ${wy} L${ex} ${ey}`} stroke="#6a2c22" strokeWidth={150} strokeLinecap="round" />
      <path d={`M${wx} ${wy} L${ex} ${ey}`} stroke="#eeb08a" strokeWidth={140} strokeLinecap="round" />
      <path d={`M${wx - 30} ${wy + 20} L${ex - 30} ${ey}`} stroke="#d4876c" strokeWidth={40} strokeLinecap="round" opacity={0.5} />
      <Hand pose="point" side="R" x={wx} y={wy} rot={rot} s={s} />
    </g>
  );
};

/** 8. Ponsel bergetar, lalu jari menggeser tombol jawab. */
const S8RingV3: React.FC = () => {
  const f = useCurrentFrame();
  const ringing = f < 62;
  const buzz = ringing && Math.floor(f / 10) % 2 === 0 ? (rnd(f) - 0.5) * 18 : 0;
  const tIn = interpolate(f, [50, 64], [0, 1], { ...C, easing: Easing.out(Easing.cubic) });
  const swipe = interpolate(f, [68, 80], [0, 1], { ...C, easing: ease });
  const answered = f >= 84;
  const sc = interpolate(f, [0, 90], [1.0, 1.08]);
  const kx = 540 - 139 + 278 * swipe;
  const ky = 960 + 371;
  return (
    <Frame bg="#3a2a20">
      <g filter="url(#ib8)">
        <g transform={cam(1.6, 640, 900)}>
          <BedroomHD />
        </g>
      </g>
      <g transform={`translate(${buzz} 0) ${cam(sc, 540, 1000, 0, 40)}`}>
        <PhoneGripBack x={540} y={960} s={1} />
        <IPhone16Pro screen={answered ? "call" : "ring"} t={f} secs={0} swipe={swipe} />
        <PhoneGrip x={540} y={960} s={1} />
        {tIn > 0 && !answered && <PointArm tx={kx + (1 - tIn) * 420} ty={ky + (1 - tIn) * 600} rot={-24} s={1.9} />}
      </g>
      {buzz !== 0 && (
        <g stroke="#fff" strokeWidth={8} strokeLinecap="round">
          <path d="M210 700 l-50 -20 M200 800 l-60 0 M210 900 l-50 20 M870 700 l50 -20 M880 800 l60 0 M870 900 l50 20" />
        </g>
      )}
    </Frame>
  );
};

/** 9. Ibu mengangkat telepon. 10. Close up, menoleh ke belakang -> whip pan. */
const SCallV3: React.FC<{ part: 9 | 10 }> = ({ part }) => {
  const f = useCurrentFrame();
  let e: IbuExpr;
  let s: number;
  let turn = 0;
  if (part === 9) {
    const blink = f % 60 > 55;
    const talking = f > 30 && f % 40 < 18;
    e = { open: blink ? 0.1 : 0.86, dx: -10, dy: 4, browL: 8, browR: 8, mouth: "neutral", talk: talking ? Math.abs(Math.sin(f / 2.4)) * 0.8 : 0 };
    s = interpolate(f, [0, 105], [0.88, 0.98]);
  } else {
    const w = interpolate(f, [40, 90], [0, 1], { ...C, easing: ease });
    turn = interpolate(f, [96, 124], [0, 0.6], { ...C, easing: ease });
    e = { open: 0.86 + w * 0.2, dx: 26 * w, dy: 0, browL: 8 + w * 10, browR: 8 + w * 10, mouth: w > 0.6 ? "open" : "neutral" };
    s = interpolate(f, [0, 140], [1.35, 1.7], { easing: ease });
  }
  const tremble = part === 10 && f > 60 ? (rnd(f) - 0.5) * 5 : 0;
  const whip = part === 10 ? interpolate(f, [126, 140], [0, 1], { ...C, easing: Easing.in(Easing.cubic) }) : 0;
  return (
    <Frame>
      <g transform={`translate(${-whip * 1500} 0)`}>
        <g transform={cam(1.2, 540, 960)}>
          <BedroomHD />
        </g>
        <g transform={`${cam(s, 540, part === 9 ? 1150 : 800, tremble + turn * 60, part === 9 ? 230 : 0)}`}>
          <IbuShadow />
          <Ibu e={e} id={`c${part}`} t={f} pose="phone" turn={turn} baby="tidur" />
        </g>
      </g>
      <Streaks o={whip} />
    </Frame>
  );
};

/** 11. Suami duduk di tepi kasur (whip pan masuk), kelambu di depan kamera. */
const S11HusbandV3: React.FC = () => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [0, 12], [1, 0], { ...C, easing: Easing.out(Easing.cubic) });
  const speaking = (f > 8 && f < 38) || (f > 52 && f < 82);
  const m: HMood = f > 92 ? "janggal" : speaking ? (Math.floor(f / 4) % 2 ? "bicara" : "senyum") : "senyum";
  const s = interpolate(f, [0, 115], [0.85, 1.0]);
  const tilt = interpolate(f, [80, 110], [0, -6], { ...C, easing: ease });
  return (
    <Frame>
      <g transform={`translate(${inn * 1500} 0)`}>
        <g transform={cam(1.1, 540, 960)}>
          <BedroomHD />
        </g>
        <g transform={`${cam(s, 540, 1100, 0, 200)} rotate(${tilt} 540 1000)`}>
          <g transform="translate(46 26)" opacity={0.2}>
            <path d="M340 760 C330 560 420 420 540 420 C660 420 750 560 740 760 C730 860 690 960 630 1010 L650 1140 C760 1160 840 1200 880 1260 C940 1400 940 1600 930 1800 L150 1800 C140 1600 140 1400 200 1260 C240 1200 320 1160 430 1140 L450 1010 C390 960 350 860 340 760Z" fill="#1a0c06" filter="url(#ib20)" />
          </g>
          <HusbandBust m={m} id={`hb${m}`} />
        </g>
        <path d={`M-20 -20 L300 -20 C${280 + Math.sin(f / 20) * 10} 600 ${330 + Math.sin(f / 17) * 14} 1300 260 1940 L-20 1940Z`} fill="#ffffff" opacity={0.22} stroke="#ffffff" strokeOpacity={0.7} strokeWidth={4} />
        <path d="M80 -20 Q100 960 60 1940 M180 -20 Q200 960 170 1940" stroke="#ffffff" strokeOpacity={0.45} strokeWidth={6} fill="none" />
      </g>
      <Streaks o={inn} />
    </Frame>
  );
};

/** 12a. Panggilan masih tersambung, ponsel di tangan yang gemetar. */
const S12PhoneV3: React.FC = () => {
  const f = useCurrentFrame();
  const shake = (rnd(f) - 0.5) * 8;
  return (
    <Frame bg="#3a2a20">
      <g filter="url(#ib8)">
        <g transform={cam(1.6, 640, 900)}>
          <BedroomHD />
        </g>
      </g>
      <g transform={`translate(${shake} ${shake * 0.5}) ${cam(interpolate(f, [0, 50], [1.0, 1.2]), 540, 900)}`}>
        <PhoneGripBack x={540} y={960} s={1} />
        <IPhone16Pro screen="call" t={f} secs={31 + Math.floor(f / 30)} />
        <PhoneGrip x={540} y={960} s={1} />
      </g>
    </Frame>
  );
};

/** 12b. Kuyang menempel di kaca jendela, berbisik meniru suami. */
const S12GlassV3: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 135], [1.35, 1.7]);
  const talk = f > 60 && f < 128 ? Math.abs(Math.sin(f / 2.4)) : 0;
  const fog = 0.25 + Math.sin(f / 9) * 0.1;
  const m: KMood = { grin: talk ? 0.45 : 1, open: talk ? 0.15 + talk * 0.45 : 0.3, stare: 1, brow: 4 };
  return (
    <Frame bg="#141e40">
      <NightHD t={f} />
      <g transform={`${cam(s, 540, 820, 0, Math.sin(f / 18) * 10)} rotate(${f > 20 ? jerk(f, 9, 14) : 0} 540 760)`}>
        <KuyangDetail m={m} id="k12" sway={Math.sin(f / 14) * 10} />
      </g>
      <ellipse cx={540} cy={1180} rx={230} ry={120} fill="#e8eef4" opacity={fog} filter="url(#ib20)" />
      <BloodDrip x={380} y0={300} len={interpolate(f, [0, 110], [120, 420])} />
      <BloodDrip x={760} y0={200} len={interpolate(f, [0, 110], [260, 560])} />
      <WindowFrameFG />
    </Frame>
  );
};

/* ------------------------------------------------------------------ */
const CUTS: [number, number, React.ReactNode][] = [
  [0, 200, <S1HouseV3 key="1" />],
  [200, 365, <SMomV3 key="2" part={2} />],
  [365, 510, <SMomV3 key="3" part={3} />],
  [510, 610, <S4WindowV3 key="4" />],
  [610, 745, <S5PeekV3 key="5" />],
  [745, 910, <S6RevealV3 key="6" />],
  [910, 950, <S7GrabV3 key="7a" />],
  [950, 1008, <S7RunV3 key="7b" />],
  [1008, 1030, <S7DoorV3 key="7c" />],
  [1030, 1120, <S8RingV3 key="8" />],
  [1120, 1225, <SCallV3 key="9" part={9} />],
  [1225, 1365, <SCallV3 key="10" part={10} />],
  [1365, 1480, <S11HusbandV3 key="11" />],
  [1480, 1530, <S12PhoneV3 key="12" />],
  [1530, 1665, <S12GlassV3 key="12b" />],
  [1665, 1755, <STitle key="13" />],
];

export const KUYANG_FRAMES = 1755;

export const Kuyang: React.FC = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Audio src={staticFile("kuyang/kuyang_mix.wav")} />
    {CUTS.map(([a, b, el], i) => (
      <Sequence key={i} from={a} durationInFrames={b - a}>
        {el}
      </Sequence>
    ))}
    <Subtitles />
  </AbsoluteFill>
);
