// Adegan 8-14: digosok?, JANGAN (lingkaran setan), 3 kebiasaan aman, niacinamide, kapan ke dokter, setiap kulit beda, ajakan komentar
import React from "react";
import { AbsoluteFill } from "remotion";
import {
  C, Check, Chip, E, EV, Glass, P, Pop, HEAD, SANS, Stage, Stamp, Title, ToneBar, Underarm, ip, spr,
} from "./kit";
import { Bottle, Drop, Razor, Shirt } from "./scenes1";

// ================================================================== 8. DIGOSOK SAMPAI BERSIH?
export const Gosok: React.FC<P> = ({ t }) => {
  const inP = spr(t, EV.terus, 15, 110);
  const rub = ip(t, [EV.digosok - 0.1, EV.digosok + 0.15], [0, 1]);
  const sx = Math.sin(t * 16) * 70 * rub;
  const sy = Math.cos(t * 16) * 18 * rub;
  const q = spr(t, EV.bersih, 9, 200);
  return (
    <AbsoluteFill>
      <Stage>
        <g opacity={inP} transform={`translate(420 ${1010 + (1 - inP) * 140}) scale(0.85)`}>
          <Underarm t={t} dark={0.85} red={rub * 0.5} />
        </g>
        {rub > 0 ? (
          <g transform={`translate(${470 + sx} ${960 + sy}) rotate(-15)`}>
            <ellipse rx={120} ry={70} fill="#F7D58B" stroke={C.ink} strokeWidth={6} />
            {Array.from({ length: 12 }, (_, i) => (
              <circle key={i} cx={-80 + (i % 6) * 32} cy={i < 6 ? -18 : 18} r={9} fill="#D9A94E" />
            ))}
          </g>
        ) : null}
        {rub > 0
          ? [0, 1, 2].map((i) => (
              <path
                key={i}
                d={`M${300 + i * 20} ${860 + i * 40} q-40 20 0 40`}
                stroke={C.cream}
                strokeWidth={7}
                fill="none"
                strokeLinecap="round"
                opacity={0.5 + 0.5 * Math.sin(t * 20 + i)}
              />
            ))
          : null}
        {q > 0.01 ? (
          <g transform={`translate(830 760) scale(${q})`}>
            <circle r={90} fill={C.gold} stroke={C.ink} strokeWidth={6} />
            <text y={50} textAnchor="middle" fontFamily={HEAD} fontWeight={800} fontSize={150} fill={C.ink}>
              ?
            </text>
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={EV.terus} kicker="SALAH KAPRAH" color={C.rose} lines={[["Digosok"], [{ i: "sampai bersih?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 9. JANGAN! lingkaran setan
export const Jangan: React.FC<P> = ({ t }) => {
  const shake = t - EV.jangan < 0.3 ? Math.sin(t * 90) * 14 * (1 - (t - EV.jangan) / 0.3) : 0;
  const CX = 540, CY = 1010, R = 215;
  const nodes = [
    { a: -90, text: "GOSOK KERAS", t0: EV.menggosok, c: C.peach },
    { a: 0, text: "LUKA MIKRO", t0: EV.keras + 0.3, c: C.rose },
    { a: 90, text: "IRITASI", t0: EV.memperburuk, c: C.red },
    { a: 180, text: "MELANIN NAIK", t0: EV.iritasi3, c: "#A77560" },
  ];
  const loop = ip(t, [EV.iritasi3 + 0.3, EV.iritasi3 + 1.0], [0, 1]);
  const rot = t * 40 * loop;
  return (
    <AbsoluteFill style={{ transform: `translateX(${shake}px)` }}>
      <Stage>
        <rect width={1080} height={1920} fill={C.red} opacity={ip(t, [EV.jangan, EV.jangan + 0.25], [0.35, 0])} />
        <g transform="translate(0 0) scale(1)">
          <Stamp t={t} t0={EV.jangan} text="JANGAN!" y={560} />
        </g>
        {/* busur penghubung */}
        {nodes.map((n, i) => {
          const p = ip(t, [n.t0 + 0.2, n.t0 + 0.7], [0, 1]);
          if (p <= 0) return null;
          const a0 = ((n.a + 18) * Math.PI) / 180;
          const a1 = ((n.a + 18 + 54 * p) * Math.PI) / 180;
          const ax = CX + Math.cos(a1) * R, ay = CY + Math.sin(a1) * R;
          const head = a1 + Math.PI / 2;
          return (
            <g key={i}>
              <path
                d={`M${CX + Math.cos(a0) * R} ${CY + Math.sin(a0) * R} A${R} ${R} 0 0 1 ${ax} ${ay}`}
                fill="none"
                stroke={C.cream}
                strokeWidth={8}
                strokeLinecap="round"
                opacity={0.7}
              />
              <path
                d="M0 -16 L22 0 L0 16 Z"
                fill={C.cream}
                transform={`translate(${ax} ${ay}) rotate(${(head * 180) / Math.PI})`}
                opacity={p}
              />
            </g>
          );
        })}
        <g transform={`rotate(${rot} ${CX} ${CY})`} opacity={loop}>
          <circle cx={CX} cy={CY} r={R + 70} fill="none" stroke={C.red} strokeWidth={3} strokeDasharray="10 16" />
        </g>
        <g transform={`translate(${CX} ${CY})`} opacity={loop}>
          <text y={-6} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.cream}>
            MAKIN
          </text>
          <text y={40} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.cream}>
            GELAP
          </text>
        </g>
        {nodes.map((n) => {
          const a = (n.a * Math.PI) / 180;
          return (
            <Chip key={n.text} t={t} t0={n.t0} x={CX + Math.cos(a) * R} y={CY + Math.sin(a) * R} text={n.text} color={n.c} fg={n.c === C.peach ? C.ink : C.paper} size={28} />
          );
        })}
      </Stage>
    </AbsoluteFill>
  );
};

// ================================================================== 10. 3 KEBIASAAN AMAN
export const Mulai: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.pakaian2, icon: <Shirt />, h: "Pakaian nyaman", s: "longgar & menyerap keringat" },
    { t0: EV.mencukur2, icon: <Razor />, h: "Cukur lembut", s: "pakai gel, searah tumbuh bulu" },
    { t0: EV.menjaga, icon: <Drop />, h: "Jaga kelembapan", s: "pelembap ringan tanpa pewangi" },
  ];
  const done = [EV.nyaman, EV.lembut, EV.kelembapan];
  return (
    <AbsoluteFill>
      <Stage>
        {items.map((it, i) => {
          const p = spr(t, it.t0 - 0.15, 15, 140);
          if (p <= 0.001) return null;
          const ck = ip(t, [done[i], done[i] + 0.3], [0, 1]);
          const y = 590 + i * 220;
          return (
            <g key={i} transform={`translate(${(1 - p) * 300} ${y})`} opacity={Math.min(1, p * 1.5)}>
              <Glass x={80} y={0} w={860} h={190} r={40} stroke={ck > 0.5 ? `${C.mint}aa` : undefined} />
              <circle cx={185} cy={95} r={72} fill={C.bg} />
              <g transform="translate(185 100) scale(0.72)">{it.icon}</g>
              <text x={290} y={88} fontFamily={SANS} fontWeight={900} fontSize={46} fill={C.cream}>
                {it.h}
              </text>
              <text x={290} y={136} fontFamily={SANS} fontWeight={600} fontSize={28} fill={C.cream} opacity={0.7}>
                {it.s}
              </text>
              <g transform="translate(870 95)">
                <circle r={36} fill={C.mint} opacity={ck} />
                <Check p={ck} size={36} />
              </g>
            </g>
          );
        })}
      </Stage>
      <Title t={t} t0={EV.mulailah} kicker="MULAI DARI SINI" color={C.mint} lines={[["3", "kebiasaan"], [{ i: "yang aman" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 11. NIACINAMIDE
const Tube: React.FC = () => (
  <g>
    <path d="M-80 -190 L80 -190 L64 150 L-64 150 Z" fill={C.paper} stroke={C.ink} strokeWidth={6} strokeLinejoin="round" />
    <rect x={-44} y={150} width={88} height={56} rx={10} fill={C.gold} stroke={C.ink} strokeWidth={6} />
    <rect x={-80} y={-196} width={160} height={22} rx={6} fill={C.lav} stroke={C.ink} strokeWidth={5} />
    <rect x={-56} y={-110} width={112} height={8} rx={4} fill={C.lav} />
    <text y={-50} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={C.ink}>
      UNDERARM
    </text>
    <text y={-20} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={16} fill={C.ink} opacity={0.7}>
      BRIGHTENING
    </text>
    <rect x={-50} y={10} width={100} height={36} rx={18} fill={C.mint} />
    <text y={35} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={17} fill={C.ink}>
      B3
    </text>
  </g>
);
export const Niacin: React.FC<P> = ({ t }) => {
  const block = ip(t, [EV.membantu, EV.membantu + 0.35], [0, 1], E.back);
  const dia = spr(t, EV.perawatan, 15, 130);
  const tone = ip(t, [EV.meratakan, EV.meratakan + 1.2], [0.72, 0.4], E.io);
  const MX = 600, SX = 900, Y = 830;
  return (
    <AbsoluteFill>
      <Stage>
        <Pop t={t} t0={EV.kamu + 0.25} x={250} y={880} rot={-14}>
          <g transform={`rotate(${Math.sin(t * 1.5) * 4})`}>
            <Tube />
          </g>
        </Pop>
        {/* mekanisme: melanosit -> sel kulit, dihambat niacinamide */}
        {dia > 0.01 ? (
          <g opacity={dia} transform={`translate(0 ${(1 - dia) * 60})`}>
            <Glass x={455} y={640} w={560} h={380} r={40} />
            <text x={735} y={692} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={3} fill={C.ink}>
              CARA KERJANYA
            </text>
            <g transform={`translate(${MX} ${Y})`}>
              <ellipse rx={56} ry={40} fill="#8C5640" />
              <circle cx={-6} cy={-4} r={15} fill="#4A2A1E" />
              <text y={92} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={24} fill={C.cream}>
                melanosit
              </text>
            </g>
            <g transform={`translate(${SX} ${Y})`}>
              <ellipse rx={60} ry={46} fill="#FFD2BC" stroke="#E5A48C" strokeWidth={4} />
              <circle cx={6} cy={2} r={13} fill="#D9788A" />
              <text y={92} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={24} fill={C.cream}>
                sel kulit
              </text>
            </g>
            <line x1={MX + 62} y1={Y} x2={SX - 70} y2={Y} stroke={C.cream} strokeWidth={5} strokeDasharray="10 10" opacity={0.6} />
            {Array.from({ length: 5 }, (_, k) => {
              const ph = (t * 0.8 + k / 5) % 1;
              const lim = block > 0.5 ? 0.45 : 1;
              const pp = Math.min(ph, lim);
              const stuck = block > 0.5 && ph > lim;
              return (
                <circle
                  key={k}
                  cx={MX + 62 + pp * (SX - MX - 132)}
                  cy={Y + (stuck ? Math.sin(k * 3) * 22 : 0)}
                  r={9}
                  fill="#5A3324"
                  opacity={stuck ? 0.35 : 1}
                />
              );
            })}
            {block > 0.01 ? (
              <g transform={`translate(${(MX + SX) / 2 + 20} ${Y}) scale(${block})`}>
                <rect x={-12} y={-70} width={24} height={140} rx={12} fill={C.mint} />
                <circle r={40} fill={C.mint} />
                <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={C.ink}>
                  B3
                </text>
              </g>
            ) : null}
            <text x={735} y={990} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={24} fill={C.ink} opacity={block}>
              perpindahan pigmen dihambat
            </text>
          </g>
        ) : null}
        <Chip t={t} t0={EV.niacinamide} x={735} y={590} text="NIACINAMIDE · VIT B3" color={C.mint} size={28} />
        {t > EV.meratakan - 0.3 ? (
          <g opacity={ip(t, [EV.meratakan - 0.3, EV.meratakan], [0, 1])}>
            <ToneBar x={300} y={1200} w={560} v={tone} label="TAMPILAN WARNA LEBIH MERATA" />
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={EV.kamu} kicker="BISA DIBANTU" color={C.lav} lines={[["Perawatan"], [{ i: "+ niacinamide" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 12. KAPAN KE DOKTER
const Doctor: React.FC = () => (
  <g>
    <circle r={110} fill={C.paper} stroke={C.ink} strokeWidth={6} />
    <path d="M-50 -60 L-50 0 Q-50 50 0 50 Q50 50 50 0 L50 -60" fill="none" stroke={C.ink} strokeWidth={12} strokeLinecap="round" />
    <line x1={0} y1={50} x2={0} y2={78} stroke={C.ink} strokeWidth={12} />
    <circle cx={0} cy={86} r={18} fill={C.rose} stroke={C.ink} strokeWidth={8} />
    <circle cx={-50} cy={-66} r={10} fill={C.ink} />
    <circle cx={50} cy={-66} r={10} fill={C.ink} />
  </g>
);
export const Dokter: React.FC<P> = ({ t }) => {
  const cards = [
    { t0: EV.tiba - 0.1, x: 300, h1: "Tiba-tiba", h2: "menggelap", hl: EV.menggelap, kind: 0 },
    { t0: EV.menebal - 0.3, x: 780, h1: "Menebal /", h2: "seperti beludru", hl: EV.menebal, kind: 1 },
  ];
  const dok = spr(t, EV.dokter - 0.15, 10, 170);
  return (
    <AbsoluteFill>
      <Stage>
        {cards.map((c, i) => {
          const glow = ip(t, [c.hl, c.hl + 0.3], [0, 1]);
          return (
            <Pop key={i} t={t} t0={c.t0} x={c.x} y={790} rot={i ? 10 : -10}>
              <Glass x={-210} y={-200} w={420} h={400} r={40} stroke={glow > 0.5 ? `${C.gold}cc` : undefined} />
              <g transform="translate(0 -60)">
                <circle r={78} fill="#F6C7A8" />
                {c.kind === 0 ? (
                  <circle r={78} fill="#6B4334" opacity={ip(t, [c.hl, c.hl + 0.5], [0.05, 0.75])} />
                ) : (
                  [0, 1, 2].map((k) => (
                    <path
                      key={k}
                      d={`M-62 ${-24 + k * 24} q15 -14 31 0 t31 0 t31 0 t31 0`}
                      fill="none"
                      stroke="#6B4334"
                      strokeWidth={8 * glow}
                      strokeLinecap="round"
                    />
                  ))
                )}
                <g transform="translate(60 -58)" opacity={glow}>
                  <circle r={26} fill={C.gold} />
                  <text y={11} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={C.ink}>
                    !
                  </text>
                </g>
              </g>
              <text y={90} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.cream}>
                {c.h1}
              </text>
              <text y={138} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.red}>
                {c.h2}
              </text>
            </Pop>
          );
        })}
        <g opacity={ip(t, [EV.sebaiknya, EV.sebaiknya + 0.3], [0, 1])} transform="translate(540 1030)">
          <path d="M0 -30 L0 20 M-22 -2 L0 22 L22 -2" stroke={C.cream} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        </g>
        {dok > 0.01 ? (
          <g transform={`translate(330 1170) scale(${dok * 0.8})`}>
            <Doctor />
          </g>
        ) : null}
        <g opacity={ip(t, [EV.dokter, EV.dokter + 0.3], [0, 1])}>
          <text x={450} y={1160} fontFamily={SANS} fontWeight={900} fontSize={44} fill={C.cream}>
            Periksa ke
          </text>
          <text x={450} y={1212} fontFamily={SANS} fontWeight={900} fontSize={44} fill={C.red}>
            dokter kulit
          </text>
        </g>
      </Stage>
      <Title t={t} t0={EV.namun} kicker="WASPADA" color={C.gold} lines={[["Kapan", "harus"], [{ i: "ke dokter?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 13. SETIAP KULIT BERBEDA
export const Ingat: React.FC<P> = ({ t }) => {
  const tones = ["#F8D9C4", "#EBC0A0", "#D9A27C", "#B9805C", "#8E5C3E", "#5E3B28"];
  const heart = spr(t, EV.penting - 0.1, 10, 170);
  return (
    <AbsoluteFill>
      <Stage>
        {tones.map((c, i) => {
          const x = 240 + (i % 3) * 300;
          const y = 720 + Math.floor(i / 3) * 290;
          const ck = ip(t, [EV.berbeda + i * 0.06, EV.berbeda + i * 0.06 + 0.3], [0, 1]);
          return (
            <Pop key={i} t={t} t0={EV.ingat + 0.35 + i * 0.12} x={x} y={y + Math.sin(t * 2 + i) * 6}>
              <circle r={110} fill={C.ink} cx={6} cy={8} />
              <circle r={95} fill={c} stroke={C.ink} strokeWidth={5} />
              <ellipse cx={-28} cy={-34} rx={28} ry={16} fill="#fff" opacity={0.25} />
              <g transform="translate(72 72)" opacity={ck}>
                <circle r={30} fill={C.mint} />
                <Check p={ck} size={30} />
              </g>
            </Pop>
          );
        })}
        {heart > 0.01 ? (
          <g transform={`translate(540 1240) scale(${heart})`}>
            <rect x={-300} y={-52} width={600} height={104} rx={52} fill={C.mint} />
            <path d="M-235 -4 C-235 -30 -200 -36 -190 -14 C-180 -36 -145 -30 -145 -4 C-145 20 -190 40 -190 40 C-190 40 -235 20 -235 -4 Z" fill={C.rose} />
            <text x={40} y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={42} fill={C.ink}>
              SEHAT &gt; CERAH
            </text>
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={EV.ingat} kicker="INGAT" color={C.mint} lines={[["Setiap", "kulit"], [{ i: "itu berbeda" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 14. AJAKAN KOMENTAR
const Leaf: React.FC = () => (
  <g>
    <path d="M-50 50 C-60 -30 0 -70 60 -60 C60 0 20 60 -50 50 Z" fill={C.mint} stroke={C.ink} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-50 50 Q0 0 40 -40" fill="none" stroke={C.ink} strokeWidth={5} strokeLinecap="round" />
  </g>
);
export const Cta: React.FC<P> = ({ t }) => {
  const opts = [
    { t0: EV.cukur, text: "Tim cukur", icon: <Razor /> },
    { t0: EV.waxing, text: "Tim waxing", icon: <Bottle color={C.gold} /> },
    { t0: EV.dibiarin, text: "Tim dibiarin aja", icon: <Leaf /> },
  ];
  const save = spr(t, EV.dibiarin + 0.9, 11, 170);
  return (
    <AbsoluteFill>
      <Stage>
        {opts.map((o, i) => {
          const p = spr(t, o.t0 - 0.1, 14, 160);
          if (p <= 0.001) return null;
          const pulse = 1 + 0.03 * Math.sin(t * 6 + i * 2);
          const y = 600 + i * 210;
          return (
            <g key={i} transform={`translate(${540 + (1 - p) * 500} ${y + 90}) scale(${pulse})`} opacity={Math.min(1, p * 1.5)}>
              <Glass x={-430} y={-90} w={860} h={180} r={90} />
              <circle cx={-340} cy={0} r={62} fill={C.bg} />
              <g transform="translate(-340 6) scale(0.6)">{o.icon}</g>
              <text x={-250} y={16} fontFamily={SANS} fontWeight={900} fontSize={50} fill={C.cream}>
                {o.text}
              </text>
              <circle cx={350} cy={0} r={30} fill="none" stroke={C.cream} strokeWidth={5} />
            </g>
          );
        })}
        {save > 0.01 ? (
          <g transform={`translate(540 1250) scale(${save})`}>
            <rect x={-320} y={-48} width={640} height={96} rx={48} fill={C.rose} />
            <text y={15} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.ink}>
              JAWAB DI KOMENTAR
            </text>
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={EV.nah} kicker="GILIRAN KAMU" color={C.rose} lines={[["Kamu", "tim"], [{ i: "yang mana?" }]]} />
    </AbsoluteFill>
  );
};
