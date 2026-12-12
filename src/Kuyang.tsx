import "@fontsource/playfair-display/700.css";
import "@fontsource/playfair-display/400-italic.css";
import React from "react";
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Expr2, Eye2, FACE2, P, V2Defs } from "./PutriV2";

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

/* ------------------------------------------------------------------ */
/* Karakter: Ibu (daster bunga)                                          */
/* ------------------------------------------------------------------ */
const SKIN_SH = "#cc7c66";
const DRESS = "#2f8a84";
const DRESS_SH = "#1f6662";
const HAIR = "#1e1416";
const HAIR_MID = "#3a2a2e";

/* ------------------------------------------------------------------ */
/* Karakter: Ibu (desain sendiri: belah tengah, kuncir di bahu, tanpa perhiasan mencolok) */
/* ------------------------------------------------------------------ */
const MomHairBack: React.FC = () => (
  <g>
    <path d="M344 760 C320 560 420 412 540 410 C660 412 760 560 736 760 C730 800 716 830 700 846 L380 846 C364 830 350 800 344 760Z" fill={HAIR} stroke={P.lineHair} strokeWidth={4} />
  </g>
);

/** Kuncir rambut yang jatuh ke depan di atas bahu kiri layar. */
const MomPonytail: React.FC<{ sway: number }> = ({ sway }) => {
  const d = `M388 812 C340 900 ${306 + sway * 0.5} 1050 ${300 + sway} 1250 C${296 + sway} 1330 ${318 + sway} 1390 ${344 + sway} 1430 C${352 + sway} 1380 ${366 + sway} 1260 ${398 + sway * 0.4} 1100 C412 1000 424 900 436 846Z`;
  return (
    <g>
      <path d={d} fill={HAIR} stroke={P.lineHair} strokeWidth={4} />
      <path d={`M400 900 C370 1000 ${346 + sway * 0.6} 1120 ${330 + sway} 1300 M420 930 C396 1040 ${380 + sway * 0.6} 1160 ${360 + sway} 1360`} stroke={HAIR_MID} strokeWidth={6} fill="none" strokeLinecap="round" />
      {/* ikat rambut merah */}
      <path d="M376 880 Q408 900 438 884 L432 912 Q404 926 372 908Z" fill="#c8343a" stroke={P.lineHair} strokeWidth={3} />
    </g>
  );
};

const MomMouth: React.FC<{ e: Expr2 }> = ({ e }) => {
  const LIP = "#c46a62";
  if (e.mouth === "open")
    return (
      <g>
        <ellipse cx={540} cy={902} rx={26} ry={32} fill="#5a1a22" stroke={LIP} strokeWidth={8} />
        <path d="M524 882 Q540 878 556 882 L554 890 Q540 887 526 890Z" fill="#fbf2ea" />
        <ellipse cx={540} cy={902} rx={27} ry={33} fill="none" stroke={P.lineSkin} strokeWidth={2.4} />
      </g>
    );
  const s = e.mouth === "smile" ? e.smile ?? 1 : 0;
  const yC = 888 - s * 9;
  return (
    <g>
      <path d={`M494 ${yC} C510 878 528 876 540 882 C552 876 570 878 586 ${yC} Q540 ${896 + s * 4} 494 ${yC}Z`} fill="#a8505a" stroke={P.lineSkin} strokeWidth={2.2} />
      <path d={`M494 ${yC} Q540 ${896 + s * 4} 586 ${yC} C574 ${912 + s * 2} 506 ${912 + s * 2} 494 ${yC}Z`} fill={LIP} stroke={P.lineSkin} strokeWidth={2.2} />
      <path d={`M494 ${yC} Q540 ${896 + s * 4} 586 ${yC}`} stroke="#5a1a22" strokeWidth={3} fill="none" strokeLinecap="round" />
      <ellipse cx={548} cy={902} rx={10} ry={3.5} fill="#f0b0a8" opacity={0.8} />
    </g>
  );
};

const MomHead: React.FC<{ e: Expr2; id: string }> = ({ e, id }) => (
  <g>
    {[
      { x: 376, f: 1 },
      { x: 704, f: -1 },
    ].map(({ x, f }) => (
      <g key={x}>
        <ellipse cx={x} cy={770} rx={20} ry={34} fill={P.skin} stroke={P.lineSkin} strokeWidth={3.5} />
        <ellipse cx={x + f * 3} cy={772} rx={9} ry={20} fill={P.sh1} opacity={0.8} />
        <circle cx={x} cy={806} r={5} fill="#e3b04a" stroke="#7a4a10" strokeWidth={1.5} />
      </g>
    ))}
    <path d={FACE2} fill={P.skin} />
    <clipPath id={`mf${id}`}>
      <path d={FACE2} />
    </clipPath>
    <g clipPath={`url(#mf${id})`}>
      <path d="M352 720 L446 720 C440 790 448 842 464 878 C484 924 508 962 548 1010 L352 1010Z" fill={P.sh1} opacity={0.45} />
      <path d="M536 760 C524 800 518 830 526 848 C534 853 542 849 541 841 C536 820 538 790 543 762Z" fill={P.sh1} opacity={0.8} />
    </g>
    <path d={FACE2} fill="none" stroke={P.lineSkin} strokeWidth={4.5} />
    <ellipse cx={455} cy={826} rx={40} ry={18} fill="url(#v2blush)" opacity={0.7} />
    <ellipse cx={625} cy={826} rx={40} ry={18} fill="url(#v2blush)" opacity={0.7} />
    {/* alis tipis alami */}
    <path d={`M424 ${694 - e.browL} Q462 ${672 - e.browL} 506 ${684 - e.browL * 0.6}`} stroke="#2a1a16" strokeWidth={7} fill="none" strokeLinecap="round" />
    <path d={`M656 ${694 - e.browR} Q618 ${672 - e.browR} 574 ${684 - e.browR * 0.6}`} stroke="#2a1a16" strokeWidth={7} fill="none" strokeLinecap="round" />
    <Eye2 x={468} y={746} flip o={e.open} dx={e.dx} dy={e.dy} id={`me${id}L`} />
    <Eye2 x={612} y={746} o={e.open} dx={e.dx} dy={e.dy} id={`me${id}R`} />
    {/* kantung mata: ibu kurang tidur */}
    <path d="M432 786 Q468 800 504 786 M576 786 Q612 800 648 786" stroke={P.sh1} strokeWidth={3} fill="none" strokeLinecap="round" opacity={0.8} />
    <path d="M520 847 Q530 854 538 849 M542 849 Q550 854 560 847" stroke={P.lineSkin} strokeWidth={2.8} fill="none" strokeLinecap="round" />
    <MomMouth e={e} />
    {/* poni belah tengah */}
    {[false, true].map((m) => (
      <g key={String(m)} transform={m ? "translate(1080 0) scale(-1 1)" : undefined}>
        <path d="M540 430 C480 428 408 468 378 540 C354 600 354 690 366 776 C378 704 392 644 422 600 C454 554 500 520 540 470Z" fill={HAIR} stroke={P.lineHair} strokeWidth={3.5} />
        <path d="M530 448 C480 470 430 520 404 590 M520 466 C470 500 430 560 410 640" stroke={HAIR_MID} strokeWidth={5} fill="none" strokeLinecap="round" />
      </g>
    ))}
    <path d="M454 446 Q540 420 626 446" stroke="#4a3a40" strokeWidth={9} fill="none" strokeLinecap="round" />
    {/* helai lepas */}
    <path d="M418 600 C400 660 410 720 396 780 M664 600 C684 660 672 720 690 780 M540 432 C560 410 590 404 606 418" stroke={P.lineHair} strokeWidth={2.4} fill="none" strokeLinecap="round" />
  </g>
);

const NECK = "M472 930 C470 990 466 1040 456 1090 C446 1122 420 1136 390 1142 L690 1142 C660 1136 634 1122 624 1090 C614 1040 610 990 608 930Z";
const NECK_LINE = "M472 930 C470 990 466 1040 456 1090 C446 1122 420 1136 390 1142 M608 930 C610 990 614 1040 624 1090 C634 1122 660 1136 690 1142";
const BODY = "M180 2100 C165 1700 168 1330 255 1205 C300 1165 345 1148 395 1136 Q540 1110 685 1136 C735 1148 780 1165 825 1205 C912 1330 915 1700 900 2100Z";
const DASTER = "M180 2100 C165 1700 168 1330 255 1205 C300 1165 345 1148 395 1136 Q540 1270 685 1136 C735 1148 780 1165 825 1205 C912 1330 915 1700 900 2100Z";

/** Leher menyatu ke bahu & dada: garis leher bersambung ke bahu, bayangan dagu, tulang selangka. */
const MomNeck: React.FC<{ id: string }> = ({ id }) => (
  <g>
    <path d={BODY} fill={P.skin} />
    <path d={NECK} fill={P.skin} />
    <clipPath id={`bd${id}`}>
      <path d={BODY} />
    </clipPath>
    <g clipPath={`url(#bd${id})`}>
      <path d="M440 900 L640 900 L640 1000 Q540 1070 440 1006Z" fill={SKIN_SH} opacity={0.75} filter="url(#v2s3)" />
      <path d="M430 900 L492 900 L482 1100 Q450 1130 400 1140 L380 1150 L380 900Z" fill={SKIN_SH} opacity={0.4} filter="url(#v2s8)" />
      <ellipse cx={540} cy={1170} rx={150} ry={46} fill={SKIN_SH} opacity={0.45} filter="url(#v2s8)" />
      <ellipse cx={640} cy={1180} rx={120} ry={40} fill={P.hi} opacity={0.45} filter="url(#v2s8)" />
    </g>
    <path d={NECK_LINE} fill="none" stroke={P.lineSkin} strokeWidth={4} strokeLinecap="round" />
    <path d="M494 1004 L512 1086 M586 1004 L568 1086" stroke={SKIN_SH} strokeWidth={3} fill="none" opacity={0.7} />
    <path d="M508 1160 Q452 1166 404 1178 M572 1160 Q628 1166 676 1178" stroke={P.lineSkin} strokeWidth={2.4} fill="none" strokeLinecap="round" opacity={0.6} />
  </g>
);

/** Motif bunga kecil putih-kuning pada daster. */
const DressPrint: React.FC<{ id: string; d: string }> = ({ id, d }) => (
  <g>
    <clipPath id={`dp${id}`}>
      <path d={d} />
    </clipPath>
    <g clipPath={`url(#dp${id})`}>
      {Array.from({ length: 8 }).map((_, r) =>
        Array.from({ length: 7 }).map((__, c) => {
          const x = 150 + c * 120 + (r % 2) * 60;
          const y = 1180 + r * 120;
          return (
            <g key={`${r}${c}`} transform={`translate(${x} ${y}) rotate(${(r * 31 + c * 17) % 60})`}>
              {[0, 72, 144, 216, 288].map((a) => (
                <ellipse key={a} transform={`rotate(${a}) translate(0 -11)`} rx={7} ry={11} fill="#f4f1e4" />
              ))}
              <circle r={6} fill="#f2b632" />
              <path d="M14 14 q16 6 26 -6" stroke="#7cc49a" strokeWidth={5} fill="none" strokeLinecap="round" />
            </g>
          );
        })
      )}
      {/* lipatan & sisi bayangan */}
      <path d="M150 1150 C240 1180 290 1300 300 1500 L300 2200 L150 2200Z" fill={DRESS_SH} opacity={0.55} />
      <path d="M430 1500 Q450 1800 420 2100 M660 1500 Q640 1800 670 2100" stroke={DRESS_SH} strokeWidth={10} fill="none" opacity={0.6} />
    </g>
    <path d={d} fill="none" {...ink(5)} />
  </g>
);

const Baby: React.FC<{ t: number; cry?: boolean }> = ({ t, cry }) => (
  <g>
    {/* bedong batik kuning */}
    <path d="M250 1420 C260 1330 380 1290 470 1330 C600 1390 760 1480 790 1560 C810 1630 740 1680 660 1670 C520 1650 330 1580 270 1520 C250 1490 248 1450 250 1420Z" fill="#f2d48c" {...ink(5)} />
    <path d="M300 1500 Q480 1520 700 1640 M330 1440 Q520 1460 760 1580" stroke="#d6a84e" strokeWidth={6} fill="none" />
    {[[420, 1520], [560, 1560], [680, 1600], [520, 1460], [650, 1520]].map(([x, y], i) => (
      <g key={i} transform={`translate(${x} ${y})`}>
        <circle r={13} fill="none" stroke="#b5662a" strokeWidth={4} />
        <circle r={4} fill="#b5662a" />
      </g>
    ))}
    {/* tudung bedong */}
    <path d="M232 1400 C220 1300 300 1236 380 1250 C450 1262 480 1330 470 1390 Z" fill="#f6e2ac" {...ink(5)} />
    {/* wajah bayi */}
    <g transform={`rotate(${Math.sin(t / 30) * 2} 350 1390)`}>
      <ellipse cx={350} cy={1388} rx={78} ry={70} fill={P.skin} {...ink(4.5)} />
      <ellipse cx={318} cy={1410} rx={20} ry={11} fill="#f08a7a" opacity={0.55} />
      <ellipse cx={388} cy={1410} rx={20} ry={11} fill="#f08a7a" opacity={0.55} />
      {cry ? (
        <g>
          <path d="M310 1374 l22 8 M394 1374 l-22 8" {...ink(4.5)} />
          <ellipse cx={352} cy={1420} rx={16} ry={12} fill="#7a2030" {...ink(3)} />
        </g>
      ) : (
        <g>
          <path d="M306 1380 Q320 1392 334 1380 M368 1380 Q382 1392 396 1380" fill="none" {...ink(4)} />
          <path d="M344 1420 Q352 1426 360 1420" fill="none" {...ink(3.5)} />
        </g>
      )}
      <path d="M348 1396 q4 5 8 0" fill="none" stroke={SKIN_SH} strokeWidth={3} strokeLinecap="round" />
    </g>
  </g>
);

/** Lengan kapsul dari bahu (x0,y0) ke tangan (x1,y1). */
const Arm: React.FC<{ x0: number; y0: number; x1: number; y1: number; sleeve?: boolean }> = ({ x0, y0, x1, y1, sleeve }) => {
  const mx = (x0 + x1) / 2;
  const my = (y0 + y1) / 2 + 40;
  const d = `M${x0} ${y0} Q${mx} ${my} ${x1} ${y1}`;
  return (
    <g>
      <path d={d} stroke={LINE} strokeWidth={96} fill="none" strokeLinecap="round" />
      <path d={d} stroke={P.skin} strokeWidth={86} fill="none" strokeLinecap="round" />
      {sleeve && <circle cx={x0} cy={y0} r={62} fill={DRESS} {...ink(5)} />}
      <ellipse cx={x1} cy={y1} rx={52} ry={44} fill={P.skin} {...ink(4.5)} />
      <path d={`M${x1 + 10} ${y1 - 24} q22 6 30 24 M${x1 + 6} ${y1} q22 6 30 24`} stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" />
    </g>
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
        <g transform={`translate(${AYUN_X - 350} ${1070 - 1388}) rotate(${Math.sin(t / 25) * 3} 350 1388)`}>
          <ellipse cx={350} cy={1388} rx={66} ry={60} fill={P.skin} {...ink(4.5)} />
          {cry ? (
            <g>
              <path d="M316 1376 l20 8 M386 1376 l-20 8" {...ink(4.5)} />
              <ellipse cx={351} cy={1414} rx={15} ry={12} fill="#7a2030" {...ink(3)} />
            </g>
          ) : (
            <path d="M314 1382 Q326 1392 338 1382 M362 1382 Q374 1392 386 1382 M344 1414 Q351 1419 358 1414" fill="none" {...ink(3.5)} />
          )}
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

/** Titik tepi kiri ayunan setelah diputar (tempat tangan ibu). */
const ayunHand = (a: number) => {
  const r = (a * Math.PI) / 180;
  const x = AYUN_X - 175 - AYUN_X;
  const y = 1250 - AYUN_TOP;
  return { x: AYUN_X + x * Math.cos(r) - y * Math.sin(r), y: AYUN_TOP + x * Math.sin(r) + y * Math.cos(r) };
};

/**
 * Ibu setengah badan. Koordinat kepala: pusat x=540, mata y=746.
 * pose: "baby" menggendong bayi | "phone" + telepon di telinga | "reach" tangan kanan layar mengayun | "none".
 */
const Mom: React.FC<{ e: Expr2; id: string; t: number; pose?: "baby" | "phone" | "none" | "reach"; sway?: number; cry?: boolean; hand?: { x: number; y: number } }> = ({ e, id, t, pose = "baby", sway = 0, cry, hand }) => (
  <g>
    <MomHairBack />
    <MomNeck id={id} />
    <path d={DASTER} fill={DRESS} />
    <DressPrint id={id} d={DASTER} />
    <path d="M255 1205 C190 1300 175 1420 182 1480 L300 1490 C300 1400 310 1320 330 1260Z" fill={DRESS} {...ink(5)} />
    {pose !== "reach" && <path d="M825 1205 C890 1300 905 1420 898 1480 L780 1490 C780 1400 770 1320 750 1260Z" fill={DRESS} {...ink(5)} />}
    <MomPonytail sway={sway} />
    {(pose === "baby" || pose === "phone") && <Baby t={t} cry={cry} />}
    {(pose === "none" || pose === "reach") && (
      <path d="M184 1478 C180 1600 200 1800 220 2100 L330 2100 C320 1820 300 1640 298 1488Z" fill={P.skin} {...ink(5)} />
    )}
    {pose === "none" && <path d="M896 1478 C900 1600 880 1800 860 2100 L750 2100 C760 1820 780 1640 782 1488Z" fill={P.skin} {...ink(5)} />}
    {pose === "reach" && hand && <Arm x0={830} y0={1290} x1={hand.x} y1={hand.y} sleeve />}
    {(pose === "baby" || pose === "phone") && (
      <g>
        <path d="M184 1478 C176 1580 210 1660 300 1690 C380 1712 470 1700 540 1676 L530 1606 C470 1626 400 1634 340 1616 C300 1600 296 1540 298 1488Z" fill={P.skin} {...ink(5)} />
        <path d="M520 1604 C560 1590 600 1600 610 1630 C618 1660 590 1684 540 1680Z" fill={P.skin} {...ink(4)} />
        <path d="M548 1612 q20 4 36 18 M544 1640 q20 4 34 18" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    )}
    {pose === "baby" && (
      <g>
        <path d="M896 1478 C910 1580 880 1650 800 1690 C730 1722 660 1720 600 1700 L612 1632 C670 1648 730 1640 770 1610 C790 1590 784 1540 782 1488Z" fill={P.skin} {...ink(5)} />
        <path d="M620 1630 C580 1620 548 1640 552 1670 C556 1696 590 1708 616 1700Z" fill={P.skin} {...ink(4)} />
        <path d="M580 1640 q-14 10 -16 26 M600 1636 q-14 12 -14 30" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    )}
    <MomHead e={e} id={id} />
    {pose === "phone" && (
      <g>
        <path d="M898 1480 C930 1340 900 1120 820 980 L740 1010 C800 1130 810 1300 782 1488Z" fill={P.skin} {...ink(5)} />
        <rect x={690} y={690} width={74} height={150} rx={14} fill="#1c1c22" {...ink(4)} transform="rotate(14 727 765)" />
        <path d="M720 900 C700 860 700 820 726 800 C760 776 812 800 826 850 C840 900 820 960 780 990 C750 1010 730 960 720 900Z" fill={P.skin} {...ink(4.5)} />
        <path d="M736 830 q30 -6 60 10 M732 862 q32 -4 62 12 M736 894 q28 -2 54 14" stroke={SKIN_SH} strokeWidth={3} fill="none" strokeLinecap="round" />
      </g>
    )}
  </g>
);

/* ------------------------------------------------------------------ */
/* Karakter: Kuyang (kulit pucat kebiruan, rambut basah kusut, organ bergelantungan) */
/* ------------------------------------------------------------------ */
const KSKIN = "#c3cdc9";
const KSH = "#8c9b9c";
const KuyangHead: React.FC<{ t: number; grin?: number; stare?: number; talk?: number }> = ({ t, grin = 0.4, stare = 0, talk = 0 }) => {
  const sw = Math.sin(t / 14) * 14;
  const sw2 = Math.sin(t / 11 + 1) * 18;
  const hair = `M330 690 C290 500 410 380 540 380 C670 380 790 500 750 690 C790 860 ${830 + sw} 1050 ${860 + sw * 1.5} 1260 L${820 + sw} 1220 L${812 + sw * 1.4} 1330 L${770 + sw} 1210 L${740 + sw * 1.2} 1290 L${712 + sw} 1170 C680 1080 640 1040 600 1010 L480 1010 C440 1040 400 1080 ${368 - sw} 1170 L${340 - sw * 1.2} 1290 L${310 - sw} 1210 L${268 - sw * 1.4} 1330 L${260 - sw} 1220 L${220 - sw * 1.5} 1260 C${250 - sw} 1050 290 860 330 690Z`;
  const gut = (x0: number, a: number, len: number) => `M${x0} 1040 C${x0 + a + sw2 * 0.4} ${1040 + len * 0.3} ${x0 - a + sw2 * 0.8} ${1040 + len * 0.6} ${x0 + a * 0.5 + sw2} ${1040 + len}`;
  const guts: [number, number, number, number, string][] = [
    [500, 40, 330, 30, "#b8344a"],
    [560, -50, 400, 28, "#c94a5c"],
    [530, 60, 470, 22, "#a02838"],
    [590, 30, 300, 20, "#d06070"],
  ];
  const half = 70 + grin * 40;
  const lift = 8 + grin * 22;
  const open = 14 + grin * 26 + talk * 20;
  const top = `M${540 - half} ${900 - lift} Q540 ${905 - lift * 0.2} ${540 + half} ${900 - lift}`;
  const mouth = `${top} Q540 ${910 + open} ${540 - half} ${900 - lift}Z`;
  return (
    <g>
      {guts.map(([x, a, l, w, c], i) => (
        <g key={i}>
          <path d={gut(x, a, l)} stroke={LINE} strokeWidth={w + 9} fill="none" strokeLinecap="round" />
          <path d={gut(x, a, l)} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" />
          <path d={gut(x, a, l)} transform="translate(-5 0)" stroke="#f0a0a8" strokeWidth={4} fill="none" strokeLinecap="round" strokeDasharray="20 30" />
        </g>
      ))}
      <g transform={`translate(${sw2 * 0.25} 0)`}>
        <path d="M450 1030 C420 1080 430 1160 480 1170 C520 1176 535 1120 530 1060Z" fill="#d06878" {...ink(4)} />
        <path d="M630 1030 C660 1080 650 1160 600 1170 C560 1176 545 1120 550 1060Z" fill="#d06878" {...ink(4)} />
        <path d="M540 1060 C510 1030 470 1060 490 1100 C505 1130 540 1150 540 1170 C540 1150 575 1130 590 1100 C610 1060 570 1030 540 1060Z" fill="#8e1a2a" {...ink(4)} />
        <path d="M520 1072 q-12 10 -6 24" stroke="#e07080" strokeWidth={4} fill="none" strokeLinecap="round" />
      </g>
      {[0, 1].map((k) => {
        const p = ((t + k * 23) % 46) / 46;
        return <ellipse key={k} cx={500 + k * 70 + sw2 * 0.6} cy={1300 + p * 300 + k * 60} rx={7} ry={11} fill="#8e1a2a" opacity={1 - p} />;
      })}
      {/* rambut belakang basah, ujung menggumpal runcing */}
      <path d={hair} fill="#0e0a0e" />
      {[340, 380, 420, 660, 700, 740].map((x, i) => (
        <path key={i} d={`M${x} 760 C${x + (i < 3 ? -30 : 30)} 950 ${x + (i < 3 ? -50 : 50) + sw} 1100 ${x + (i < 3 ? -70 : 70) + sw * 1.4} 1250`} stroke={i % 2 ? "#3a3440" : "#26202a"} strokeWidth={i % 2 ? 5 : 9} fill="none" />
      ))}
      <path d={hair} fill="none" stroke="#050305" strokeWidth={4} />
      <path d="M470 960 C470 990 472 1010 480 1030 L500 1020 L520 1040 L545 1022 L570 1042 L590 1020 L604 1030 C610 1010 612 990 610 960Z" fill={KSKIN} {...ink(4)} />
      <path d="M484 1026 L500 1020 L520 1040 L545 1022 L570 1042 L590 1020 L598 1026" stroke="#8e1a2a" strokeWidth={7} fill="none" />
      <path d={FACE2} fill={KSKIN} />
      <clipPath id="kface">
        <path d={FACE2} />
      </clipPath>
      <g clipPath="url(#kface)">
        <path d="M352 600 L470 600 C440 690 436 780 456 850 C476 912 506 958 550 1010 L352 1010Z" fill={KSH} opacity={0.75} />
        <path d="M430 880 Q470 930 520 960 L440 960Z M650 880 Q610 930 560 960 L640 960Z" fill={KSH} opacity={0.6} />
        {/* urat kebiruan di pelipis & dahi */}
        <path d="M400 620 q20 20 10 50 q-10 20 6 44 M690 610 q-24 24 -12 54 q8 20 -6 40 M560 560 q-10 24 6 40" stroke="#5e7488" strokeWidth={3} fill="none" opacity={0.8} />
      </g>
      <path d={FACE2} fill="none" {...ink(5)} />
      {[468, 612].map((x, i) => (
        <g key={x}>
          <ellipse cx={x} cy={752} rx={68} ry={46} fill="#4e4652" opacity={0.75} />
          <path d={`M${x - 46} 752 C${x - 30} ${722 - stare * 6} ${x + 30} ${722 - stare * 6} ${x + 46} 752 C${x + 30} 778 ${x - 30} 778 ${x - 46} 752Z`} fill="#efe9dc" {...ink(4)} />
          <circle cx={x + (i ? -4 : 4)} cy={752} r={15 - stare * 3} fill="#c4141c" stroke="#500406" strokeWidth={3} />
          <circle cx={x + (i ? -4 : 4)} cy={752} r={5} fill="#100204" />
          <path d={`M${x - 40} 754 l14 -4 M${x + 40} 756 l-14 -6 M${x - 36} 762 l12 0`} stroke="#c4141c" strokeWidth={2} />
        </g>
      ))}
      <path d="M404 690 L512 716 L508 728 L402 704Z M676 690 L568 716 L572 728 L678 704Z" fill="#1a1012" />
      <path d="M528 850 Q540 862 552 850" fill="none" {...ink(3.5)} />
      <path d="M546 780 Q552 820 546 840" stroke={KSH} strokeWidth={4} fill="none" />
      <path d={mouth} fill="#2a0610" stroke="#3a1a24" strokeWidth={6} />
      <clipPath id="kmouth">
        <path d={mouth} />
      </clipPath>
      <g clipPath="url(#kmouth)">
        {Array.from({ length: 10 }).map((_, i) => {
          const x = 540 - half + ((i + 0.5) * 2 * half) / 10;
          return <path key={i} d={`M${x - 9} 860 L${x + 9} 860 L${x} 905Z`} fill="#e8e0c8" stroke="#6a5a4a" strokeWidth={1.5} />;
        })}
      </g>
      <path d={mouth} fill="none" {...ink(3.5)} />
      {/* rambut depan basah, helai kusut menyilang wajah */}
      <path d={`M540 400 C470 400 400 440 370 520 C340 600 350 720 330 860 C320 960 ${300 - sw * 0.5} 1060 ${290 - sw} 1120 L360 1060 C380 980 400 880 410 760 C420 640 460 520 540 440 C620 520 660 640 670 760 C680 880 700 980 720 1060 L${790 + sw} 1120 C${780 + sw * 0.5} 1060 760 960 750 860 C730 720 740 600 710 520 C680 440 610 400 540 400Z`} fill="#0e0a0e" stroke="#050305" strokeWidth={3} />
      <path d={`M512 430 C486 520 470 640 452 720 C444 760 440 800 ${428 + sw * 0.2} 860 M574 430 C600 540 618 640 640 740 C650 790 660 860 ${676 + sw * 0.2} 930 M530 440 C520 520 512 600 500 660`} stroke="#0e0a0e" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d="M540 410 C480 470 440 560 420 680 M540 410 C600 470 640 560 660 680" stroke="#3a3440" strokeWidth={4} fill="none" />
    </g>
  );
};

/* ------------------------------------------------------------------ */
/* Karakter: Suami                                                       */
/* ------------------------------------------------------------------ */
const MSKIN = "#c98a63";
const MSH = "#a86a4c";
const MFACE = "M384 690 C380 588 452 520 540 520 C628 520 700 588 696 690 C696 790 690 860 664 916 C636 968 592 994 540 996 C488 994 444 968 416 916 C390 860 384 790 384 690Z";
const Husband: React.FC<{ talk: number; smile: number; blink: boolean }> = ({ talk, smile, blink }) => (
  <g>
    {/* kaos abu & sarung kotak-kotak, duduk */}
    <path d="M150 2200 C150 1700 160 1320 260 1210 C320 1160 400 1140 460 1110 Q540 1150 620 1110 C680 1140 760 1160 820 1210 C920 1320 930 1700 930 2200Z" fill="#6c7480" {...ink(5)} />
    <path d="M460 1110 Q540 1180 620 1110" fill="none" stroke="#4a505a" strokeWidth={10} />
    <path d="M160 1500 C200 1520 250 1600 260 1760 L260 2200 L150 2200Z" fill="#555c66" />
    <path d="M472 930 C470 990 466 1040 460 1112 Q540 1150 620 1112 C614 1040 610 990 608 930Z" fill={MSKIN} />
    <path d="M466 960 Q540 1050 614 960 L614 1010 Q540 1070 466 1010Z" fill={MSH} />
    <path d="M472 930 C470 990 466 1040 460 1112 M608 930 C610 990 614 1040 620 1112" fill="none" {...ink(4)} />
    {/* telinga */}
    {[386, 694].map((x) => (
      <g key={x}>
        <ellipse cx={x} cy={770} rx={22} ry={36} fill={MSKIN} {...ink(4)} />
        <ellipse cx={x} cy={772} rx={10} ry={20} fill={MSH} />
      </g>
    ))}
    <path d={MFACE} fill={MSKIN} />
    <clipPath id="mface">
      <path d={MFACE} />
    </clipPath>
    <g clipPath="url(#mface)">
      <path d="M360 600 L476 600 C450 690 444 780 462 850 C480 912 508 958 550 1010 L360 1010Z" fill={MSH} opacity={0.6} />
      {/* bayangan janggut tipis */}
      <path d="M440 900 Q540 1010 640 900 Q640 1000 540 1000 Q440 1000 440 900Z" fill="#7a5a4a" opacity={0.35} />
    </g>
    <path d={MFACE} fill="none" {...ink(5)} />
    {/* rambut pendek */}
    <path d="M378 700 C360 560 430 470 540 466 C660 462 726 550 704 700 C694 650 680 610 650 590 C600 600 520 600 470 584 C430 610 400 650 378 700Z" fill="#17100e" {...ink(4)} />
    <path d="M470 584 C500 560 560 552 610 570 M520 500 Q560 520 600 520" stroke="#3a2a26" strokeWidth={5} fill="none" />
    {/* alis tebal */}
    <path d="M414 690 Q460 668 512 684 L510 700 Q460 690 416 704Z M666 690 Q620 668 568 684 L570 700 Q620 690 664 704Z" fill="#17100e" />
    {/* mata */}
    {[468, 612].map((x) => (
      <g key={x}>
        {blink ? (
          <path d={`M${x - 36} 752 Q${x} 766 ${x + 36} 752`} fill="none" {...ink(4.5)} />
        ) : (
          <g>
            <path d={`M${x - 38} 754 C${x - 20} 728 ${x + 20} 728 ${x + 38} 752 C${x + 20} 770 ${x - 20} 770 ${x - 38} 754Z`} fill="#fbf6ee" {...ink(4)} />
            <circle cx={x} cy={752} r={15} fill="#2a1408" />
            <circle cx={x + 5} cy={746} r={4.5} fill="#fff" />
          </g>
        )}
      </g>
    ))}
    {/* hidung */}
    <path d="M540 770 Q548 820 556 846 Q540 860 520 850 M512 846 Q524 858 540 856" fill="none" stroke={MSH} strokeWidth={4} strokeLinecap="round" />
    <path d="M512 848 Q540 866 568 848" fill="none" {...ink(3.5)} />
    {/* mulut: senyum + bicara */}
    <path d={`M${488 - smile * 6} ${900 - smile * 10} Q540 ${922 + smile * 6} ${592 + smile * 6} ${900 - smile * 10} Q540 ${922 + smile * 6 + talk * 30} ${488 - smile * 6} ${900 - smile * 10}Z`} fill="#5a1a1e" {...ink(4)} />
    {talk < 0.15 && <path d={`M${492} ${902 - smile * 9} Q540 ${920 + smile * 5} ${588} ${902 - smile * 9}`} stroke="#f4ece0" strokeWidth={5} fill="none" />}
  </g>
);

/* ------------------------------------------------------------------ */
/* Latar                                                                 */
/* ------------------------------------------------------------------ */
/** Kamar tidur: dinding papan, kalender, foto pernikahan, bohlam. */
const Bedroom: React.FC<{ bed?: boolean }> = ({ bed }) => (
  <g>
    <rect x={-400} y={-400} width={1880} height={2800} fill="#8c6246" />
    {Array.from({ length: 22 }).map((_, i) => (
      <g key={i}>
        <line x1={-400 + i * 90} y1={-400} x2={-400 + i * 90} y2={2400} stroke="#5e3e2a" strokeWidth={5} />
        <line x1={-370 + i * 90} y1={(i * 260) % 900} x2={-370 + i * 90} y2={((i * 260) % 900) + 120} stroke="#7a5238" strokeWidth={3} />
      </g>
    ))}
    <rect x={800} y={420} width={170} height={230} fill="#f4efe4" {...ink(4)} />
    <rect x={800} y={420} width={170} height={60} fill="#c83a32" {...ink(4)} />
    {Array.from({ length: 12 }).map((_, i) => (
      <rect key={i} x={815 + (i % 4) * 38} y={500 + Math.floor(i / 4) * 44} width={26} height={30} fill="#d8d0c0" />
    ))}
    <rect x={640} y={300} width={130} height={160} fill="#c9a24a" {...ink(4)} />
    <rect x={656} y={316} width={98} height={128} fill="#9ab8c8" />
    <circle cx={688} cy={370} r={18} fill={P.skin} />
    <circle cx={724} cy={372} r={18} fill={MSKIN} />
    <path d="M664 444 Q688 400 712 444 M700 444 Q724 400 748 444" fill="#f4efe4" />
    <line x1={540} y1={-400} x2={540} y2={120} stroke="#222" strokeWidth={4} />
    <circle cx={540} cy={150} r={30} fill="#fff4c4" {...ink(4)} />
    {bed && (
      <g>
        <rect x={-300} y={1300} width={1680} height={900} fill="#e8e0cc" {...ink(5)} />
        <path d="M-300 1300 Q540 1240 1380 1300" stroke="#c8bca0" strokeWidth={10} fill="none" />
        <rect x={-300} y={1420} width={1680} height={60} fill="#5a8ac0" />
      </g>
    )}
  </g>
);

/** Jendela bertirai (dipakai di ruang tengah). outside = isi di balik kaca. */
const Window: React.FC<{ wind: number; outside?: React.ReactNode }> = ({ wind, outside }) => (
  <g>
    <clipPath id="winClip">
      <rect x={60} y={380} width={420} height={560} />
    </clipPath>
    <rect x={60} y={380} width={420} height={560} fill="#1d2a48" />
    <g clipPath="url(#winClip)">
      <circle cx={380} cy={480} r={34} fill="#e8ecd8" />
      <path d="M60 860 Q140 760 210 840 Q280 740 360 830 Q420 770 480 840 L480 940 L60 940Z" fill="#101a2c" />
      {outside}
    </g>
    <rect x={60} y={380} width={420} height={560} fill="none" stroke="#4a2e1c" strokeWidth={26} />
    <line x1={270} y1={380} x2={270} y2={940} stroke="#4a2e1c" strokeWidth={18} />
    <rect x={30} y={930} width={480} height={36} fill="#5a3a24" {...ink(4)} />
    <path d={`M40 360 L200 360 C${190 + wind * 30} 600 ${210 + wind * 50} 800 ${190 + wind * 60} 960 L40 960Z`} fill="#c84a3a" {...ink(4)} />
    <path d={`M500 360 L340 360 C${350 + wind * 20} 600 ${330 + wind * 40} 800 ${350 + wind * 50} 960 L500 960Z`} fill="#c84a3a" {...ink(4)} />
    {[80, 130, 170, 380, 420, 460].map((x, i) => (
      <path key={i} d={`M${x} 370 Q${x + (i < 3 ? 1 : -1) * 10 + wind * 20} 660 ${x + wind * 40} 950`} stroke="#9c3226" strokeWidth={6} fill="none" />
    ))}
    <rect x={20} y={340} width={500} height={24} rx={10} fill="#3a2414" />
  </g>
);

/** Ruang tengah: dinding anyaman bambu, jendela, jam dinding menunjuk tengah malam, tikar. */
const LivingRoom: React.FC<{ wind?: number; outside?: React.ReactNode }> = ({ wind = 0, outside }) => (
  <g>
    <defs>
      <pattern id="anyam" width={60} height={60} patternUnits="userSpaceOnUse">
        <rect width={60} height={60} fill="#b38a58" />
        <rect x={2} y={4} width={26} height={22} fill="#c89e68" />
        <rect x={32} y={34} width={26} height={22} fill="#c89e68" />
        <rect x={34} y={2} width={22} height={26} fill="#a07a4a" />
        <rect x={4} y={32} width={22} height={26} fill="#a07a4a" />
      </pattern>
    </defs>
    <rect x={-400} y={-400} width={2600} height={2800} fill="url(#anyam)" />
    {/* balok kayu */}
    <rect x={-400} y={250} width={2600} height={40} fill="#5a3a24" {...ink(4)} />
    <rect x={-400} y={1500} width={2600} height={900} fill="#6a4a30" />
    {Array.from({ length: 17 }).map((_, i) => (
      <line key={i} x1={-400 + i * 160} y1={1500} x2={-400 + i * 160} y2={2400} stroke="#d8b878" strokeWidth={8} opacity={0.6} />
    ))}
    <rect x={-400} y={1490} width={2600} height={20} fill="#4a2e1c" />
    <Window wind={wind} outside={outside} />
    {/* jam dinding 12:00 */}
    <g transform="translate(800 520)">
      <circle r={86} fill="#f6f0e0" {...ink(6)} />
      {Array.from({ length: 12 }).map((_, i) => (
        <line key={i} x1={0} y1={-70} x2={0} y2={-60} stroke={LINE} strokeWidth={5} transform={`rotate(${i * 30})`} />
      ))}
      <line x1={0} y1={0} x2={0} y2={-46} stroke={LINE} strokeWidth={9} strokeLinecap="round" />
      <line x1={0} y1={0} x2={0} y2={-64} stroke={LINE} strokeWidth={5} strokeLinecap="round" transform="rotate(4)" />
      <circle r={7} fill="#c83a32" />
    </g>
    {/* rak dengan termos & radio */}
    <rect x={680} y={760} width={300} height={18} fill="#5a3a24" {...ink(3)} />
    <rect x={700} y={660} width={60} height={100} rx={12} fill="#3a7ac0" {...ink(4)} />
    <rect x={790} y={690} width={150} height={70} rx={8} fill="#7a4a2a" {...ink(4)} />
    <circle cx={830} cy={725} r={20} fill="#d8c8a8" {...ink(3)} />
  </g>
);

const Frame: React.FC<{ children: React.ReactNode; bg?: string }> = ({ children, bg = "#000" }) => (
  <AbsoluteFill style={{ background: bg }}>
    <svg viewBox={`0 0 ${W} ${H}`} width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <V2Defs />
      {children}
    </svg>
  </AbsoluteFill>
);

/** Kamera: zoom ke titik (x,y) dengan skala s. */
const cam = (s: number, x = 540, y = 960, dx = 0, dy = 0) => `translate(${540 + dx} ${960 + dy}) scale(${s}) translate(${-x} ${-y})`;

/** Tiang kayu di depan kamera (kedalaman). */
const Pillar: React.FC<{ x: number; w?: number }> = ({ x, w = 110 }) => (
  <g>
    <rect x={x} y={-50} width={w} height={2020} fill="#3e2616" {...ink(6)} />
    <rect x={x + w * 0.62} y={-50} width={w * 0.18} height={2020} fill="#5a3a24" />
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

/** 2-3. Ibu mengayun ayunan bayi, lalu terhenti & menoleh ke jendela. */
const SMom: React.FC<{ part: 2 | 3 }> = ({ part }) => {
  const f = useCurrentFrame();
  const t = f + (part === 3 ? 165 : 0);
  let e: Expr2;
  let s: number;
  let amp: number;
  if (part === 2) {
    const blink = f % 70 > 64;
    e = { open: blink ? 0.08 : 0.45, dx: 14, dy: 12, browL: 2, browR: 2, mouth: "smile", smile: 0.8 };
    s = interpolate(f, [0, 165], [0.78, 0.84]);
    amp = 7;
  } else {
    const look = interpolate(f, [12, 24], [0, 1], { ...C, easing: ease });
    e = { open: 0.45 + look * 0.5, dx: 14 - 40 * look, dy: 12 - look * 12, browL: 2 + look * 9, browR: 2 + look * 9, mouth: look > 0.5 ? "neutral" : "smile", smile: 0.8 * (1 - look) };
    s = interpolate(f, [0, 145], [0.84, 1.0], { easing: ease });
    amp = 7 * interpolate(f, [8, 40], [1, 0], C);
  }
  const a = Math.sin(t / 22) * amp;
  return (
    <Frame>
      <g transform={cam(1.05 + (s - 0.78) * 0.4, 540, 900)}>
        <LivingRoom wind={part === 3 ? Math.sin(f / 7) * 0.35 : 0} />
      </g>
      <g transform={`translate(${part === 3 ? interpolate(f, [0, 145], [0, 60], { easing: ease }) : 0} 0) ${cam(s, 540, 1150, -190, 240)}`}>
        <Ayunan a={a} t={t} />
        <Mom e={e} id={`m${part}`} t={t} pose="reach" hand={ayunHand(a)} sway={a} />
      </g>
      <Pillar x={-40} />
    </Frame>
  );
};

/** 4. Jendela: tirai bergoyang, sekelebat rambut panjang lewat di celah tirai. */
const S4Window: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 100], [1.5, 2.1], { easing: ease });
  const wind = Math.sin(f / 5) * 0.6 * interpolate(f, [0, 100], [0.4, 1]);
  const hx = interpolate(f, [48, 84], [-80, 560], C);
  const hair = (
    <g transform={`translate(${hx} 0)`}>
      <path d="M-60 360 C-70 560 -40 760 -80 960 L80 960 C50 760 70 560 60 360Z" fill="#060408" />
      {[-40, -10, 20, 50].map((x, i) => (
        <path key={i} d={`M${x} 380 C${x - 10} 600 ${x + 14} 800 ${x - 20 + Math.sin(f / 4 + i) * 10} 980`} stroke="#1e1824" strokeWidth={5} fill="none" />
      ))}
    </g>
  );
  return (
    <Frame>
      <g transform={cam(s, 270, 660)}>
        <LivingRoom wind={wind} outside={hair} />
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

/** 5. Mengintip dari balik tirai, membeku, lalu tersentak mundur. */
const S5Peek: React.FC = () => {
  const f = useCurrentFrame();
  const open = interpolate(f, [0, 30], [0, 1], { ...C, easing: ease });
  const freeze = f > 74;
  const flinch = interpolate(f, [76, 84], [0, 1], { ...C, easing: Easing.out(Easing.back(2)) });
  const shake = freeze ? (rnd(f) - 0.5) * 6 : 0;
  const e: Expr2 = freeze ? { open: 1.04, dx: -6, dy: 0, browL: 17, browR: 17, mouth: "open" } : { open: 0.85, dx: -14, dy: 0, browL: 6, browR: 6, mouth: "neutral" };
  const cx = 1080 - open * 380;
  return (
    <Frame bg="#b38a58">
      <rect width={W} height={H} fill="url(#anyamP)" />
      <defs>
        <pattern id="anyamP" width={60} height={60} patternUnits="userSpaceOnUse">
          <rect width={60} height={60} fill="#b38a58" />
          <rect x={2} y={4} width={26} height={22} fill="#c89e68" />
          <rect x={32} y={34} width={26} height={22} fill="#c89e68" />
        </pattern>
      </defs>
      <g transform={`translate(${shake} 0)`}>
        <g transform={cam(1.75 - flinch * 0.18, 560, 800, 120 + flinch * 40, -60 + flinch * 20)}>
          <MomHairBack />
          <MomNeck id="peek" />
          <path d={DASTER} fill={DRESS} />
          <MomHead e={e} id="peek" />
        </g>
        <path d={`M-100 -100 L${cx - 360} -100 C${cx - 380} 600 ${cx - 330} 1300 ${cx - 370} 2100 L-100 2100Z`} fill="#c84a3a" {...ink(6)} />
        <path d={`M${cx} -100 L1300 -100 L1300 2100 L${cx + 20} 2100 C${cx - 20} 1300 ${cx + 30} 600 ${cx} -100Z`} fill="#c84a3a" {...ink(6)} />
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M${cx - 420 - i * 120} -100 Q${cx - 440 - i * 120} 900 ${cx - 430 - i * 120} 2100 M${cx + 80 + i * 110} -100 Q${cx + 60 + i * 110} 900 ${cx + 90 + i * 110} 2100`} stroke="#9c3226" strokeWidth={10} fill="none" />
        ))}
        {[0, 1, 2, 3].map((i) => (
          <g key={i}>
            <path d={`M${cx - 30} ${1240 + i * 50} C${cx - 10} ${1226 + i * 50} ${cx + 40} ${1226 + i * 50} ${cx + 56} ${1244 + i * 50} C${cx + 60} ${1262 + i * 50} ${cx + 40} ${1272 + i * 50} ${cx - 30} ${1280 + i * 50}Z`} fill={P.skin} {...ink(4)} />
            <ellipse cx={cx + 42} cy={1250 + i * 50} rx={10} ry={8} fill="#f6c7b0" stroke="#b86a58" strokeWidth={2} />
          </g>
        ))}
        <path d={`M${cx - 30} 1236 C${cx - 90} 1260 ${cx - 110} 1360 ${cx - 90} 1440 L${cx - 30} 1430Z`} fill={P.skin} {...ink(4)} />
      </g>
    </Frame>
  );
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

/** 6. Kuyang muncul bertahap: darah menetes di kaca, mata naik dari bawah, lalu kepala patah-patah. */
const S6Reveal: React.FC = () => {
  const f = useCurrentFrame();
  const rise = interpolate(f, [14, 72], [1250, 0], { ...C, easing: Easing.out(Easing.cubic) });
  const s = interpolate(f, [0, 165], [0.95, 1.18]);
  const bob = f > 72 ? Math.sin((f - 72) / 16) * 18 : 0;
  const tilt = f > 80 ? jerk(f) : 0;
  const grin = interpolate(f, [90, 120], [0.2, 1], C);
  return (
    <Frame bg="#1f2e50">
      <NightOutside />
      <g transform={`${cam(s, 540, 860, 0, rise + bob)} rotate(${tilt} 540 760)`}>
        <KuyangHead t={f} grin={grin} stare={interpolate(f, [60, 80], [0, 1], C)} />
      </g>
      <BloodDrip x={720} y0={90} len={interpolate(f, [0, 60], [0, 520], C)} />
      <BloodDrip x={300} y0={90} len={interpolate(f, [100, 165], [0, 380], C)} />
      <WindowFrameFG />
    </Frame>
  );
};

/** 7a. Ibu meraih bayi dari ayunan. */
const S7Grab: React.FC = () => {
  const f = useCurrentFrame();
  const reach = interpolate(f, [0, 10], [0, 1], { ...C, easing: Easing.out(Easing.cubic) });
  const lift = interpolate(f, [16, 38], [0, 1], { ...C, easing: Easing.in(Easing.cubic) });
  const taken = f >= 16;
  const a = taken ? Math.sin((f - 16) / 3) * 14 * (1 - lift * 0.5) : 0;
  const up = -1100 * lift;
  const hl = { x: interpolate(reach, [0, 1], [AYUN_X - 300, AYUN_X - 140]), y: interpolate(reach, [0, 1], [500, 1090]) + up };
  const hr = { x: interpolate(reach, [0, 1], [AYUN_X + 300, AYUN_X + 140]), y: interpolate(reach, [0, 1], [500, 1090]) + up };
  return (
    <Frame>
      <g transform={cam(1.25, AYUN_X, 1100)}>
        <LivingRoom />
        <Ayunan a={a} baby={!taken} cry t={f + 900} />
        {taken && (
          <g transform={`translate(0 ${up})`}>
            <ellipse cx={AYUN_X} cy={1110} rx={190} ry={120} fill="#f2d48c" {...ink(5)} />
            <path d={`M${AYUN_X - 170} 1140 Q${AYUN_X} 1180 ${AYUN_X + 170} 1130`} stroke="#d6a84e" strokeWidth={6} fill="none" />
            <ellipse cx={AYUN_X} cy={1070} rx={66} ry={60} fill={P.skin} {...ink(4.5)} />
            <path d={`M${AYUN_X - 34} 1058 l20 8 M${AYUN_X + 36} 1058 l-20 8`} {...ink(4.5)} />
            <ellipse cx={AYUN_X + 1} cy={1096} rx={15} ry={12} fill="#7a2030" {...ink(3)} />
          </g>
        )}
        <Arm x0={hl.x - 150} y0={hl.y - 380} x1={hl.x} y1={hl.y} sleeve />
        <Arm x0={hr.x + 150} y0={hr.y - 380} x1={hr.x} y1={hr.y} sleeve />
      </g>
      {lift > 0.2 && (
        <g stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.8}>
          <path d="M300 1500 l0 120 M420 1560 l0 160 M660 1560 l0 160 M780 1500 l0 120" />
        </g>
      )}
    </Frame>
  );
};

/** 7b. Berlari menggendong bayi di lorong, tiang berkelebat di depan kamera. */
const S7Run: React.FC = () => {
  const f = useCurrentFrame();
  const bounce = Math.abs(Math.sin(f / 4)) * -34;
  const e: Expr2 = { open: 1, dx: 6, dy: 0, browL: 16, browR: 14, mouth: "open" };
  return (
    <Frame bg="#6e4c36">
      <rect width={W} height={H} fill="#7a5238" />
      {/* lantai papan & plafon menuju titik hilang */}
      <path d="M0 1920 L400 1040 L680 1040 L1080 1920Z" fill="#5a3a24" />
      <path d="M0 0 L400 560 L680 560 L1080 0Z" fill="#4a2e1c" />
      {Array.from({ length: 7 }).map((_, i) => (
        <line key={i} x1={400 + i * 46.6} y1={1040} x2={i * 180} y2={1920} stroke="#3a2414" strokeWidth={4} />
      ))}
      <rect x={400} y={560} width={280} height={480} fill="#2a1a10" {...ink(5)} />
      {Array.from({ length: 6 }).map((_, i) => {
        const p = (f * 0.03 + i / 6) % 1;
        const k = 0.35 + p * p * 3;
        const xl = 540 - 540 * k;
        const xr = 540 + 540 * k;
        return (
          <g key={i} opacity={Math.min(1, (1 - p) * 4)}>
            <rect x={xl - 60 * k} y={800 - 500 * k} width={120 * k} height={900 * k} fill="#4a2e1c" {...ink(3)} />
            <rect x={xr - 60 * k} y={800 - 500 * k} width={120 * k} height={900 * k} fill="#4a2e1c" {...ink(3)} />
            {i % 2 === 0 && <rect x={xl + 80 * k} y={700 - 300 * k} width={90 * k} height={110 * k} fill="#c9a24a" {...ink(3)} />}
            <line x1={0} y1={800 + 500 * k} x2={W} y2={800 + 500 * k} stroke="#3a2414" strokeWidth={6 * k} />
          </g>
        );
      })}
      <g transform={`${cam(0.95, 540, 1150, Math.sin(f / 6) * 20, 260 + bounce)} rotate(${Math.sin(f / 4) * 4} 540 1400)`}>
        <Mom e={e} id="run" t={f} sway={Math.sin(f / 4) * 40} cry />
      </g>
      {[0, 1].map((i) => {
        const p = (f * 0.045 + i * 0.5) % 1;
        const x = i ? 540 + 300 + p * p * 1100 : 540 - 300 - p * p * 1100 - 160 * (1 + p * 3);
        return <Pillar key={i} x={x} w={160 * (1 + p * 3)} />;
      })}
    </Frame>
  );
};

/** 7c. Pintu kamar dibanting dan dikunci grendel. */
const S7Door: React.FC = () => {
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
          <Bedroom />
          <rect x={300} y={470} width={480} height={1060} fill="#2a1a10" {...ink(6)} />
          <path d={`M330 500 L${xR} ${500 + sk} L${xR} ${1500 - sk} L330 1500Z`} fill="#8a5a36" {...ink(6)} />
          <path d={`M${330 + (xR - 330) * 0.15} ${560 + sk * 0.3} L${330 + (xR - 330) * 0.85} ${560 + sk * 0.8} L${330 + (xR - 330) * 0.85} ${960} L${330 + (xR - 330) * 0.15} 960Z M${330 + (xR - 330) * 0.15} 1040 L${330 + (xR - 330) * 0.85} 1040 L${330 + (xR - 330) * 0.85} ${1440 - sk * 0.8} L${330 + (xR - 330) * 0.15} ${1440 - sk * 0.3}Z`} fill="none" stroke="#5a3a20" strokeWidth={8} />
          {w >= 1 && (
            <g>
              {/* grendel */}
              <rect x={640} y={990} width={110} height={30} rx={6} fill="#b8b8c0" {...ink(4)} />
              <rect x={700 + bolt * 70} y={998} width={80} height={14} rx={7} fill="#d8d8e0" {...ink(3)} />
              <rect x={770} y={980} width={30} height={50} fill="#9898a0" {...ink(3)} />
              <Arm x0={1000} y0={1500} x1={700 + bolt * 70} y1={1000} />
            </g>
          )}
          {w < 1 && <Arm x0={xR + 300} y0={1400} x1={xR + 20} y1={1000} />}
        </g>
      </g>
    </Frame>
  );
};

/** 1. Rumah panggung di tepi sungai, malam purnama. */
const S1House: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 200], [1, 1.5], { easing: ease });
  const winOn = 1;
  return (
    <Frame bg="#2e4272">
      <g transform={cam(s, 610, 1010)}>
        <defs>
          <linearGradient id="sky1" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#1e2c56" />
            <stop offset="1" stopColor="#4a6296" />
          </linearGradient>
        </defs>
        <rect x={-200} y={-200} width={1480} height={1600} fill="url(#sky1)" />
        {Array.from({ length: 40 }).map((_, i) => (
          <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 50) * 700} r={rnd(i + 9) * 3 + 1} fill="#fff" opacity={0.5 + 0.5 * Math.sin(f / 10 + i)} />
        ))}
        <circle cx={820} cy={330} r={96} fill="#f2f0dc" />
        <circle cx={790} cy={310} r={16} fill="#d8d6c0" />
        <circle cx={850} cy={360} r={11} fill="#d8d6c0" />
        {/* hutan */}
        <path d="M-200 1050 Q-100 820 0 900 Q80 760 180 880 Q260 740 360 860 L360 1300 L-200 1300Z" fill="#1c3040" />
        <path d="M760 860 Q860 720 940 840 Q1020 740 1100 860 Q1180 780 1280 900 L1280 1300 L760 1300Z" fill="#1c3040" />
        {/* pohon pisang */}
        {[[120, 1060], [960, 1040]].map(([x, y], i) => (
          <g key={i}>
            <rect x={x - 12} y={y - 260} width={24} height={300} fill="#2a4a3a" {...ink(4)} />
            {[-60, -20, 20, 60].map((a, k) => (
              <path key={k} d={`M${x} ${y - 250} q${a * 2.2} ${-60 + Math.abs(a)} ${a * 3.4 + Math.sin(f / 20 + k) * 8} ${40 + Math.abs(a) * 0.6}`} stroke="#355e44" strokeWidth={34} fill="none" strokeLinecap="round" />
            ))}
          </g>
        ))}
        {/* sungai */}
        <rect x={-200} y={1240} width={1480} height={400} fill="#26406a" />
        {Array.from({ length: 10 }).map((_, i) => (
          <line key={i} x1={((i * 173 + f * 2) % 1400) - 200} y1={1270 + (i % 5) * 60} x2={((i * 173 + f * 2) % 1400) - 120} y2={1270 + (i % 5) * 60} stroke="#6a86b8" strokeWidth={5} strokeLinecap="round" />
        ))}
        <ellipse cx={820} cy={1330} rx={70} ry={10} fill="#e8e6cc" opacity={0.5} />
        {/* rumah panggung */}
        <g>
          {[380, 480, 640, 800].map((x) => (
            <rect key={x} x={x} y={1080} width={22} height={200} fill="#4a3020" {...ink(4)} />
          ))}
          <path d="M340 1090 L860 1090 L860 820 L340 820Z" fill="#7a5236" {...ink(5)} />
          {Array.from({ length: 9 }).map((_, i) => (
            <line key={i} x1={340} y1={850 + i * 28} x2={860} y2={850 + i * 28} stroke="#5a3a24" strokeWidth={3} />
          ))}
          <path d="M300 830 L600 640 L900 830Z" fill="#5a4a46" {...ink(5)} />
          {Array.from({ length: 8 }).map((_, i) => (
            <line key={i} x1={340 + i * 72} y1={830} x2={600} y2={650} stroke="#3e3230" strokeWidth={3} />
          ))}
          {/* jendela menyala lampu kamar */}
          <rect x={430} y={890} width={150} height={130} fill="#f6d67a" opacity={winOn} {...ink(5)} />
          <path d="M430 890 L470 890 C468 940 470 990 464 1020 L430 1020Z M580 890 L540 890 C542 940 540 990 546 1020 L580 1020Z" fill="#c84a3a" {...ink(3)} />
          <line x1={505} y1={890} x2={505} y2={1020} stroke="#4a2e1c" strokeWidth={8} />
          <rect x={660} y={900} width={110} height={190} fill="#3a2414" {...ink(5)} />
          {/* tangga */}
          {[0, 1, 2, 3, 4].map((i) => (
            <line key={i} x1={680 - i * 14} y1={1110 + i * 36} x2={760 - i * 14} y2={1110 + i * 36} stroke="#4a3020" strokeWidth={10} />
          ))}
        </g>
      </g>
    </Frame>
  );
};

/** Layar ponsel. mode "ring" panggilan masuk, "call" tersambung. swipe 0..1 = tombol hijau digeser ke atas. */
const Phone: React.FC<{ mode: "ring" | "call"; t: number; secs?: number; swipe?: number }> = ({ mode, t, secs = 0, swipe = 0 }) => (
  <g>
    <path d="M220 1920 C230 1640 270 1420 320 1300 L330 1260 L360 1460 L720 1460 L760 1080 L840 1100 C860 1400 850 1660 860 1920Z" fill={P.skin} {...ink(5)} />
    <path d="M300 1700 Q420 1660 540 1700 M560 1700 Q680 1660 800 1700" stroke={SKIN_SH} strokeWidth={4} fill="none" />
    <rect x={300} y={500} width={480} height={960} rx={60} fill="#16161c" {...ink(6)} />
    <rect x={324} y={540} width={432} height={880} rx={40} fill={mode === "ring" ? "#28406a" : "#1e2a3c"} />
    <text x={540} y={640} textAnchor="middle" fontFamily="sans-serif" fontSize={30} fill="#c8d4ec">
      {mode === "ring" ? "Panggilan masuk" : `00:${String(secs).padStart(2, "0")}`}
    </text>
    <circle cx={540} cy={800} r={100} fill="#c9a24a" />
    <circle cx={540} cy={780} r={44} fill={MSKIN} />
    <path d="M466 880 Q540 820 614 880" fill="#6c7480" />
    <text x={540} y={970} textAnchor="middle" fontFamily="sans-serif" fontWeight={700} fontSize={56} fill="#fff">
      Suami ❤
    </text>
    {mode === "ring" ? (
      <g>
        <circle cx={430} cy={1300} r={56} fill="#e04444" />
        <path d="M410 1300 q20 -16 40 0" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />
        {swipe > 0 && <rect x={622} y={1300 - swipe * 260} width={56} height={swipe * 260} rx={28} fill="#3ac46a" opacity={0.35} />}
        <circle cx={650} cy={1300 - swipe * 260} r={56 + (swipe ? 0 : Math.abs(Math.sin(t / 4)) * 8)} fill="#3ac46a" />
        <path d={`M630 ${1300 - swipe * 260} q20 -16 40 0`} stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />
        <text x={650} y={1400} textAnchor="middle" fontFamily="sans-serif" fontSize={24} fill="#c8d4ec">
          geser ke atas
        </text>
      </g>
    ) : (
      <g>
        {Array.from({ length: 9 }).map((_, i) => {
          const h = 16 + Math.abs(Math.sin(t / 3 + i)) * 50;
          return <rect key={i} x={430 + i * 26} y={1100 - h / 2} width={14} height={h} rx={7} fill="#7ab8ff" />;
        })}
        <circle cx={540} cy={1300} r={56} fill="#e04444" />
        <path d="M520 1300 q20 -16 40 0" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />
      </g>
    )}
    <path d="M300 1250 C270 1200 262 1140 286 1110 C304 1092 326 1104 334 1130 L346 1260Z" fill={P.skin} {...ink(4.5)} />
    <ellipse cx={300} cy={1124} rx={14} ry={11} fill="#f6c7b0" stroke="#b86a58" strokeWidth={2} />
    {[0, 1, 2].map((i) => (
      <g key={i}>
        <path d={`M790 ${1080 + i * 76} C760 ${1070 + i * 76} 736 ${1080 + i * 76} 734 ${1104 + i * 76} C732 ${1128 + i * 76} 760 ${1136 + i * 76} 800 ${1130 + i * 76}Z`} fill={P.skin} {...ink(4)} />
        <ellipse cx={748} cy={1104 + i * 76} rx={10} ry={12} fill="#f6c7b0" stroke="#b86a58" strokeWidth={2} />
      </g>
    ))}
  </g>
);

/** Jempol kanan yang menggeser tombol. */
const Thumb: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g>
    <path d={`M${x + 380} 2050 Q${x + 160} ${y + 300} ${x} ${y}`} stroke={LINE} strokeWidth={92} fill="none" strokeLinecap="round" />
    <path d={`M${x + 380} 2050 Q${x + 160} ${y + 300} ${x} ${y}`} stroke={P.skin} strokeWidth={82} fill="none" strokeLinecap="round" />
    <ellipse cx={x + 8} cy={y + 14} rx={22} ry={28} fill="#f6c7b0" stroke="#b86a58" strokeWidth={3} transform={`rotate(-30 ${x + 8} ${y + 14})`} />
  </g>
);

/** 8. Ponsel bergetar, lalu jempol menggeser tombol jawab. */
const S8Ring: React.FC = () => {
  const f = useCurrentFrame();
  const ringing = f < 62;
  const buzz = ringing && Math.floor(f / 10) % 2 === 0 ? (rnd(f) - 0.5) * 18 : 0;
  const tIn = interpolate(f, [52, 66], [0, 1], { ...C, easing: Easing.out(Easing.cubic) });
  const swipe = interpolate(f, [70, 80], [0, 1], { ...C, easing: ease });
  const answered = f >= 84;
  const sc = interpolate(f, [0, 90], [0.95, 1.05]);
  return (
    <Frame bg="#55667f">
      <rect width={W} height={H} fill="#55667f" />
      <path d="M0 1500 Q540 1400 1080 1500 L1080 1920 L0 1920Z" fill="#c8b48a" />
      <g transform={`translate(${buzz} 0) ${cam(sc, 540, 1000, 0, 60)}`}>
        <Phone mode={answered ? "call" : "ring"} t={f} secs={0} swipe={swipe} />
        {tIn > 0 && !answered && <Thumb x={650 + (1 - tIn) * 400} y={1300 - swipe * 260 + (1 - tIn) * 500} />}
      </g>
      {buzz !== 0 && (
        <g stroke="#fff" strokeWidth={8} strokeLinecap="round">
          <path d="M240 700 l-50 -20 M230 800 l-60 0 M240 900 l-50 20 M840 700 l50 -20 M850 800 l60 0 M840 900 l50 20" />
        </g>
      )}
    </Frame>
  );
};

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

/** 9. Ibu mengangkat telepon. 10. Close up, ada suara di belakangnya -> whip pan ke belakang. */
const SCall: React.FC<{ part: 9 | 10 }> = ({ part }) => {
  const f = useCurrentFrame();
  let e: Expr2;
  let s: number;
  if (part === 9) {
    const blink = f % 60 > 55;
    e = { open: blink ? 0.1 : 0.86, dx: -10, dy: 4, browL: 8, browR: 8, mouth: f % 40 < 14 && f > 30 ? "open" : "neutral" };
    s = interpolate(f, [0, 105], [0.88, 0.98]);
  } else {
    const w = interpolate(f, [40, 90], [0, 1], { ...C, easing: ease });
    e = { open: 0.86 + w * 0.2, dx: 26 * w, dy: 0, browL: 8 + w * 10, browR: 8 + w * 10, mouth: w > 0.6 ? "open" : "neutral" };
    s = interpolate(f, [0, 140], [1.35, 1.7], { easing: ease });
  }
  const tremble = part === 10 && f > 60 ? (rnd(f) - 0.5) * 5 : 0;
  const whip = part === 10 ? interpolate(f, [126, 140], [0, 1], { ...C, easing: Easing.in(Easing.cubic) }) : 0;
  const turn = part === 10 ? interpolate(f, [96, 124], [0, 1], { ...C, easing: ease }) : 0;
  return (
    <Frame>
      <g transform={`translate(${-whip * 1500} 0)`}>
        <g transform={cam(1.2, 540, 960)}>
          <Bedroom />
        </g>
        <g transform={`${cam(s, 540, part === 9 ? 1150 : 800, tremble + turn * 70, part === 9 ? 230 : 0)} rotate(${turn * 8} 540 1000)`}>
          <Mom e={e} id={`c${part}`} t={f} pose="phone" />
        </g>
      </g>
      <Streaks o={whip} />
    </Frame>
  );
};

/** 11. Suami duduk di tepi kasur (masuk dengan whip pan), kelambu di depan kamera. */
const S11Husband: React.FC = () => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [0, 12], [1, 0], { ...C, easing: Easing.out(Easing.cubic) });
  const speaking = (f > 8 && f < 38) || (f > 52 && f < 82);
  const talk = speaking ? Math.abs(Math.sin(f / 2.6)) * 0.9 : 0;
  const s = interpolate(f, [0, 115], [0.85, 1.0]);
  const tilt = interpolate(f, [80, 110], [0, -6], { ...C, easing: ease });
  return (
    <Frame>
      <defs>
        <pattern id="net" width={16} height={16} patternUnits="userSpaceOnUse">
          <rect width={16} height={16} fill="#ffffff" opacity={0.18} />
          <path d="M0 0 L16 0 M0 0 L0 16" stroke="#ffffff" strokeWidth={1.5} opacity={0.5} />
        </pattern>
      </defs>
      <g transform={`translate(${inn * 1500} 0)`}>
        <g transform={cam(1.1, 540, 960)}>
          <Bedroom bed />
        </g>
        <g transform={`${cam(s, 540, 1100, 0, 200)} rotate(${tilt} 540 1000)`}>
          <Husband talk={talk} smile={0.8} blink={f > 96 && f < 101} />
        </g>
        {/* kelambu */}
        <path d={`M-20 -20 L300 -20 C${280 + Math.sin(f / 20) * 10} 600 ${330 + Math.sin(f / 17) * 14} 1300 260 1940 L-20 1940Z`} fill="url(#net)" stroke="#ffffff" strokeOpacity={0.7} strokeWidth={4} />
        <path d="M80 -20 Q100 960 60 1940 M180 -20 Q200 960 170 1940" stroke="#ffffff" strokeOpacity={0.45} strokeWidth={6} fill="none" />
      </g>
      <Streaks o={inn} />
    </Frame>
  );
};

/** 12a. Panggilan masih tersambung. */
const S12Phone: React.FC = () => {
  const f = useCurrentFrame();
  const shake = (rnd(f) - 0.5) * 8;
  return (
    <Frame bg="#55667f">
      <rect width={W} height={H} fill="#55667f" />
      <g transform={`translate(${shake} ${shake * 0.5}) ${cam(interpolate(f, [0, 50], [1.0, 1.2]), 540, 900, 0, 0)}`}>
        <Phone mode="call" t={f} secs={31 + Math.floor(f / 30)} />
      </g>
    </Frame>
  );
};

/** 12b. Kuyang menempel di kaca jendela, berbisik meniru suami. */
const S12Glass: React.FC = () => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 135], [1.35, 1.7]);
  const talk = f > 60 && f < 128 ? Math.abs(Math.sin(f / 2.4)) : 0;
  const fog = 0.25 + Math.sin(f / 9) * 0.1;
  return (
    <Frame bg="#1f2e50">
      <NightOutside />
      <g transform={`${cam(s, 540, 820, 0, Math.sin(f / 18) * 10)} rotate(${f > 20 ? jerk(f, 9, 14) : 0} 540 760)`}>
        <KuyangHead t={f} grin={talk ? 0.7 : 1} stare={1} talk={talk} />
      </g>
      {/* embun napas & noda darah di kaca */}
      <ellipse cx={540} cy={1180} rx={230} ry={120} fill="#e8eef4" opacity={fog} />
      <BloodDrip x={380} y0={300} len={interpolate(f, [0, 110], [120, 420])} />
      <BloodDrip x={760} y0={200} len={interpolate(f, [0, 110], [260, 560])} />
      <WindowFrameFG />
    </Frame>
  );
};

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

/* ------------------------------------------------------------------ */
const CUTS: [number, number, React.ReactNode][] = [
  [0, 200, <S1House key="1" />],
  [200, 365, <SMom key="2" part={2} />],
  [365, 510, <SMom key="3" part={3} />],
  [510, 610, <S4Window key="4" />],
  [610, 745, <S5Peek key="5" />],
  [745, 910, <S6Reveal key="6" />],
  [910, 950, <S7Grab key="7a" />],
  [950, 1008, <S7Run key="7b" />],
  [1008, 1030, <S7Door key="7c" />],
  [1030, 1120, <S8Ring key="8" />],
  [1120, 1225, <SCall key="9" part={9} />],
  [1225, 1365, <SCall key="10" part={10} />],
  [1365, 1480, <S11Husband key="11" />],
  [1480, 1530, <S12Phone key="12" />],
  [1530, 1665, <S12Glass key="12b" />],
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
