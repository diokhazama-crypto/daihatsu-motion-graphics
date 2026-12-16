// Jerawat v2 (infografis) — cara (tracker 3 langkah), dokter (checklist), CTA polling
import React from "react";
import { AbsoluteFill } from "remotion";
import { A, AcneFace, Brackets, Callout, E, EV, HEAD, I, MONO, Pimple, SCard, ST, Stage2, Tag, TitleI, ip, spr } from "./kit";

type P = { t: number };

const Pop: React.FC<{ x: number; y: number; t: number; t0: number; c?: string; n?: number; r?: number }> = ({ x, y, t, t0, c = I.red, n = 10, r = 120 }) => {
  const a = t - t0;
  if (a < 0 || a > 0.7) return null;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const ang = (i / n) * Math.PI * 2 + 0.3;
        const d = r * 0.4 + (a / 0.7) * r;
        return <rect key={i} x={x + Math.cos(ang) * d - 6} y={y + Math.sin(ang) * d - 6} width={12} height={12} fill={i % 2 ? c : I.yel} stroke={I.ink} strokeWidth={2} opacity={1 - a / 0.7} />;
      })}
    </g>
  );
};

// ================================================================== 6. CARA
export const Cara: React.FC<P> = ({ t }) => {
  const step = t < EV.pakai - 0.15 ? 0 : t < EV.ringan - 0.15 ? 1 : 2;
  const win = (a: number, b: number) => ip(t, [a, a + 0.25], [0, 1]) * (1 - ip(t, [b - 0.2, b], [0, 1]));
  const w0 = win(ST.cara, EV.pakai - 0.05);
  const w1 = win(EV.pakai - 0.15, EV.ringan - 0.05);
  const w2 = win(EV.ringan - 0.15, 99);
  const in0 = spr(t, ST.cara + 0.05, 13, 150);
  const in1 = spr(t, EV.pakai - 0.15, 13, 150);
  const in2 = spr(t, EV.ringan - 0.15, 13, 150);
  const FX = 480, FY = 900;
  const circ = (t - EV.cuci2) * Math.PI * 2 * 0.8;
  const foam = ip(t, [EV.cuci2, EV.cuci2 + 0.8], [0, 1]);
  const dua = spr(t, EV.dua_kali, 10, 200);
  const shrink = ip(t, [EV.salicylic + 0.3, EV.benzoyl + 1.2], [1, 0.25], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* LANGKAH 1 */}
        {w0 > 0.01 ? (
          <g opacity={w0} transform={`translate(0 ${(1 - in0) * 400})`}>
            <SCard x={FX - 270} y={FY - 270} w={540} h={560} head="LANGKAH 1 / CUCI MUKA" />
            <g transform={`translate(${FX} ${FY + 18}) scale(0.72)`}>
              <AcneFace t={t} big={0.7} small={0.8} />
              {Array.from({ length: 12 }, (_, i) => {
                const ang = (i / 12) * Math.PI * 2;
                const rr = 20 + (i % 3) * 8;
                const sc = foam * (0.7 + 0.3 * Math.sin(t * 4 + i));
                const cx = Math.cos(ang) * (100 + (i % 2) * 40);
                const cy = Math.sin(ang) * (120 + (i % 2) * 40);
                return <rect key={i} x={cx - rr * sc} y={cy - rr * sc} width={rr * 2 * sc} height={rr * 2 * sc} fill="#F4FBFF" stroke="#7CC9DB" strokeWidth={4} transform={`rotate(${i * 20} ${cx} ${cy})`} />;
              })}
            </g>
            <g transform={`translate(${FX + Math.cos(circ) * 100} ${FY + 30 + Math.sin(circ) * 120})`} opacity={foam}>
              <rect x={-30} y={-30} width={60} height={60} fill="#F4BFA3" stroke={I.ink} strokeWidth={5} transform="rotate(20)" />
            </g>
            <g transform={`translate(${FX} ${FY + 18})`} opacity={foam * 0.7}>
              <rect x={-190} y={-210} width={380} height={420} fill="none" stroke={I.teal} strokeWidth={5} strokeDasharray="22 14" />
            </g>
            {dua > 0.01 ? (
              <g transform={`translate(770 700) scale(${dua})`}>
                <rect x={6} y={6} width={190} height={118} fill={I.ink} />
                <rect width={190} height={118} fill={I.yel} stroke={I.ink} strokeWidth={4} />
                <text x={95} y={62} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={54} fill={I.ink}>
                  2x
                </text>
                <text x={95} y={98} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={24} fill={I.ink}>
                  SEHARI
                </text>
              </g>
            ) : null}
            <Tag t={t} t0={EV.pelan} x={730} y={1060} text="PELAN AJA" bg={I.teal} size={28} rot={3} />
          </g>
        ) : null}
        {/* LANGKAH 2 */}
        {w1 > 0.01 ? (
          <g opacity={w1} transform={`translate(0 ${(1 - in1) * 400})`}>
            <SCard x={120} y={640} w={840} h={560} head="LANGKAH 2 / LEMBAP + SPF" />
            {(() => {
              const p = spr(t, EV.pelembap - 0.1, 11, 170);
              return (
                <g transform={`translate(340 ${930 + (1 - p) * 500}) scale(${p})`}>
                  <rect x={-100 + 8} y={-10 + 8} width={200} height={150} fill={I.ink} />
                  <rect x={-100} y={-10} width={200} height={150} fill="#FFE7F0" stroke={I.ink} strokeWidth={5} />
                  <rect x={-110} y={-70} width={220} height={60} fill={I.white} stroke={I.ink} strokeWidth={5} />
                  <rect x={-66} y={30} width={132} height={64} fill={I.white} stroke={I.ink} strokeWidth={3} />
                  <text y={72} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={20} fill={I.ink}>
                    PELEMBAP
                  </text>
                </g>
              );
            })()}
            {(() => {
              const p = spr(t, EV.sunscreen - 0.3, 11, 170);
              return (
                <g transform={`translate(700 ${920 + (1 - p) * 500}) rotate(8) scale(${p})`}>
                  <path d="M-62 -130 L62 -130 L52 110 L-52 110 Z" fill={I.ink} transform="translate(8 8)" />
                  <path d="M-62 -130 L62 -130 L52 110 L-52 110 Z" fill="#FFF0A6" stroke={I.ink} strokeWidth={5} strokeLinejoin="miter" />
                  <rect x={-66} y={-148} width={132} height={20} fill={I.white} stroke={I.ink} strokeWidth={4} />
                  <rect x={-30} y={110} width={60} height={50} fill={I.coral} stroke={I.ink} strokeWidth={5} />
                  <rect x={-34} y={-40} width={68} height={52} fill={I.yel} stroke={I.ink} strokeWidth={3} />
                  <text y={-4} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={30} fill={I.ink}>
                    SPF
                  </text>
                </g>
              );
            })()}
            <Tag t={t} t0={EV.sunscreen} x={540} y={1160} text="JANGAN SKIP!" bg={I.red} size={28} rot={-2} />
          </g>
        ) : null}
        {/* LANGKAH 3 */}
        {w2 > 0.01 ? (
          <g opacity={w2} transform={`translate(0 ${(1 - in2) * 400})`}>
            <SCard x={140} y={620} w={800} h={290} head="LANGKAH 3 / JERAWAT RINGAN" />
            <g transform="translate(540 790)">
              <Brackets x={-110} y={-100} w={220} h={190} c={I.red} len={36} sw={5} />
              <Pimple x={0} y={0} r={60 * shrink + 8} head={shrink} glow={shrink} t={t} />
            </g>
            <Callout t={t} t0={EV.salicylic + 0.4} from={[600, 760]} to={[720, 700]} text="MENGECIL" color={I.teal} dur={0.3} />
            {[
              { t0: EV.salicylic, x: 330, l1: "SALICYLIC", l2: "ACID", c: I.teal },
              { t0: EV.benzoyl, x: 770, l1: "BENZOYL", l2: "PEROXIDE", c: "#7C4DDB" },
            ].map((c, i) => {
              const p = spr(t, c.t0 - 0.1, 11, 190);
              if (p <= 0.01) return null;
              return (
                <g key={i} transform={`translate(${c.x} ${1050 + (1 - p) * 300}) scale(${p})`}>
                  <rect x={-196 + 8} y={-80 + 8} width={392} height={160} fill={I.ink} />
                  <rect x={-196} y={-80} width={392} height={160} fill={I.white} stroke={I.ink} strokeWidth={4} />
                  <rect x={-196} y={-80} width={392} height={24} fill={c.c} stroke={I.ink} strokeWidth={4} />
                  <text x={-170} y={-4} fontFamily={HEAD} fontWeight={900} fontSize={42} fill={I.ink}>
                    {c.l1}
                  </text>
                  <text x={-170} y={46} fontFamily={HEAD} fontWeight={900} fontSize={42} fill={c.c}>
                    {c.l2}
                  </text>
                </g>
              );
            })}
            <text x={540} y={1206} textAnchor="middle" fontFamily={MONO} fontWeight={500} fontSize={21} fill={I.ink2}>
              *untuk jerawat ringan · ilustrasi
            </text>
          </g>
        ) : null}
        {/* tracker langkah: 3 segmen persegi */}
        {(() => {
          const L = ["1 CUCI LEMBUT", "2 LEMBAP+SPF", "3 JERAWAT RINGAN"];
          const ws = [270, 290, 340];
          const G = 10;
          let x0 = 60;
          return L.map((l, i) => {
            const w = ws[i];
            const x = x0;
            x0 += w + G;
            const on = i === step;
            const p = spr(t, ST.cara + 0.05 + i * 0.08, 12, 180);
            return (
              <g key={i} transform={`translate(${x} 1236) scale(${p})`}>
                <rect x={5} y={5} width={w} height={50} fill={I.ink} />
                <polygon points={`0,0 ${w - 16},0 ${w},25 ${w - 16},50 0,50 ${i ? 16 : 0},25`} fill={on ? I.red : i < step ? I.teal : I.white} stroke={I.ink} strokeWidth={3.5} />
                <text x={w / 2 - 2} y={33} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={19} fill={on || i < step ? "#fff" : I.ink2}>
                  {i < step ? "✓ " : ""}
                  {l}
                </text>
              </g>
            );
          });
        })()}
      </Stage2>
      <TitleI t={t} t0={ST.cara - 0.1} no="04" kicker="SOLUSINYA" color={I.teal} lines={[["Rawat"], [{ i: "pelan-pelan" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. KAPAN KE DOKTER (checklist)
export const Dokter: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.gede, l: "Jerawat GEDE", c: "#FFF3B8" },
    { t0: EV.nyeri, l: "Terasa NYERI", c: "#FFD3D0" },
    { t0: EV.bekas2, l: "Bikin BEKAS", c: "#E4DCFF" },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        <text x={90} y={590} fontFamily={MONO} fontWeight={700} fontSize={22} fill={I.ink2}>
          CEKLIS · SEGERA PERIKSA JIKA:
        </text>
        {items.map((it, i) => {
          const s = spr(t, it.t0 - 0.05, 12, 190);
          if (s <= 0.01) return null;
          const y = 610 + i * 138;
          const tick = ip(t, [it.t0, it.t0 + 0.3], [0, 1], E.out);
          return (
            <g key={i} transform={`translate(${(1 - s) * (i % 2 ? 500 : -500)} 0)`} opacity={Math.min(1, s * 2)}>
              <SCard x={90} y={y} w={780} h={118} />
              <rect x={90} y={y} width={26} height={118} fill={it.c} stroke={I.ink} strokeWidth={3} />
              <rect x={140} y={y + 29} width={60} height={60} fill={I.white} stroke={I.ink} strokeWidth={5} />
              <path d={`M150 ${y + 60} L168 ${y + 78} L194 ${y + 40}`} fill="none" stroke={I.red} strokeWidth={9} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - tick} />
              <text x={230} y={y + 76} fontFamily={HEAD} fontWeight={900} fontSize={44} fill={I.ink}>
                {it.l}
              </text>
              <g transform={`translate(800 ${y + 59})`}>
                <rect x={-26} y={-26} width={52} height={52} fill={I.red} stroke={I.ink} strokeWidth={4} transform="rotate(45) scale(.8)" />
                <text y={11} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={30} fill="#fff">
                  !
                </text>
              </g>
              <Pop x={170} y={y + 59} t={t} t0={it.t0 + 0.05} n={6} r={70} c={I.coral} />
            </g>
          );
        })}
        {(() => {
          const p = spr(t, EV.dokter - 0.15, 10, 210);
          if (p <= 0.01) return null;
          return (
            <g transform={`translate(540 1130) scale(${p}) rotate(${(1 - p) * 10})`}>
              <rect x={-330 + 9} y={-64 + 9} width={660} height={128} fill={I.ink} />
              <rect x={-330} y={-64} width={660} height={128} fill={I.teal} stroke={I.ink} strokeWidth={5} />
              <rect x={-330} y={-64} width={128} height={128} fill={I.white} stroke={I.ink} strokeWidth={5} />
              <rect x={-282} y={-44} width={32} height={88} fill={I.red} />
              <rect x={-310} y={-16} width={88} height={32} fill={I.red} />
              <text x={-170} y={-4} fontFamily={MONO} fontWeight={700} fontSize={24} fill="#fff" opacity={0.85}>
                SEBAIKNYA
              </text>
              <text x={-170} y={40} fontFamily={HEAD} fontWeight={900} fontSize={46} fill="#fff">
                KE DOKTER KULIT
              </text>
            </g>
          );
        })()}
        <Pop x={540} y={1130} t={t} t0={EV.dokter} n={12} r={190} c={I.teal} />
      </Stage2>
      <TitleI t={t} t0={ST.dokter - 0.1} no="05" kicker="WASPADA" color={I.red} lines={[["Kalau"], [{ i: "begini..." }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA: tim pencet vs tim sabar
export const Cta: React.FC<P> = ({ t }) => {
  const a = spr(t, EV.kamu_tim + 0.3, 12, 160);
  const b = spr(t, EV.kamu_tim + 0.45, 12, 160);
  const ha = spr(t, EV.pencet2, 7, 260);
  const hb = spr(t, EV.sabar - 0.1, 7, 260);
  const vs = spr(t, EV.atau - 0.05, 8, 260);
  const cards = [
    { x: 80, s: a, h: ha, bg: "#FFE3E0", c: I.red, l: "A", name: "PENCET", calm: 0, t0: EV.pencet2 },
    { x: 540, s: b, h: hb, bg: "#D5F5EC", c: I.teal, l: "B", name: "SABAR", calm: 1, t0: EV.sabar - 0.1 },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {cards.map((c, i) => {
          if (c.s <= 0.01) return null;
          const bump = 1 + 0.05 * Math.sin(Math.min(1, c.h) * Math.PI);
          return (
            <g key={i} transform={`translate(${c.x + 210} 870) scale(${c.s * bump}) translate(${-c.x - 210} -870)`}>
              <SCard x={c.x} y={600} w={420} h={540} fill={c.bg} sw={c.h > 0.3 ? 6 : 3} />
              <rect x={c.x} y={600} width={90} height={90} fill={c.c} stroke={I.ink} strokeWidth={4} />
              <text x={c.x + 45} y={666} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={60} fill="#fff">
                {c.l}
              </text>
              <g transform={`translate(${c.x + 210} 820) scale(0.42)`}>
                <AcneFace t={t + i} big={c.calm ? 0 : 1} small={c.calm ? 0.2 : 1} calm={c.calm} redness={c.calm ? 0.15 : 1} />
              </g>
              <text x={c.x + 210} y={980} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={26} fill={I.ink2}>
                TIM
              </text>
              <text x={c.x + 210} y={1068} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={66} fill={c.c} stroke={I.ink} strokeWidth={2}>
                {c.name}
              </text>
              {c.h > 0.01 ? <Pop x={c.x + 210} y={700} t={t} t0={c.t0} c={c.c} n={10} r={150} /> : null}
            </g>
          );
        })}
        {vs > 0.01 ? (
          <g transform={`translate(510 870) scale(${vs}) rotate(${(1 - vs) * 90})`}>
            <rect x={-62} y={-62} width={124} height={124} fill={I.ink} transform="rotate(45) translate(7 7)" />
            <rect x={-62} y={-62} width={124} height={124} fill={I.yel} stroke={I.ink} strokeWidth={5} transform="rotate(45)" />
            <text y={20} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={56} fill={I.ink}>
              VS
            </text>
          </g>
        ) : null}
        {(() => {
          const pb = spr(t, EV.atau + 0.25, 12, 170);
          if (pb <= 0.01) return null;
          const sh = 0.5 + 0.09 * Math.sin((t - EV.atau) * 2.4) + 0.04 * Math.sin((t - EV.atau) * 5.3);
          const L = 80, W = 860, mid = L + W * sh;
          return (
            <g transform={`translate(0 ${(1 - pb) * 80})`} opacity={pb}>
              <rect x={L + 6} y={1170} width={W} height={36} fill={I.ink} />
              <rect x={L} y={1164} width={mid - L} height={36} fill={I.red} stroke={I.ink} strokeWidth={4} />
              <rect x={mid} y={1164} width={L + W - mid} height={36} fill={I.teal} stroke={I.ink} strokeWidth={4} />
              {Array.from({ length: 21 }, (_, k) => (
                <line key={k} x1={L + (W / 20) * k} y1={1164} x2={L + (W / 20) * k} y2={1164 + (k % 5 === 0 ? 14 : 8)} stroke={I.ink} strokeWidth={2} />
              ))}
              <rect x={mid - 8} y={1150} width={16} height={64} fill={I.yel} stroke={I.ink} strokeWidth={4} />
            </g>
          );
        })()}
        {(() => {
          const cb = spr(t, EV.komen + 0.15, 9, 220);
          if (cb <= 0.01) return null;
          const pulse = 1 + 0.1 * Math.max(0, Math.sin(t * 7));
          return (
            <g transform={`translate(860 1262) scale(${cb * pulse})`}>
              <rect x={-38 + 5} y={-32 + 5} width={76} height={56} fill={I.ink} />
              <path d="M-38 -32 H38 V24 H-6 L-24 42 V24 H-38 Z" fill={I.white} stroke={I.ink} strokeWidth={5} strokeLinejoin="miter" />
              {[-16, 0, 16].map((x, i) => (
                <rect key={x} x={x - 5} y={-8 - Math.max(0, Math.sin(t * 9 - i * 0.8)) * 5} width={10} height={10} fill={I.red} />
              ))}
            </g>
          );
        })()}
        <Pop x={510} y={880} t={t} t0={EV.komen} n={14} r={270} c={I.yel} />
        <Pop x={510} y={880} t={t} t0={EV.komen + 0.1} n={10} r={170} c={I.teal} />
        <Tag t={t} t0={EV.komen} x={460} y={1262} text="KOMEN & SIMPAN VIDEO INI" bg={I.yel} fg={I.ink} size={24} />
      </Stage2>
      <TitleI t={t} t0={ST.cta - 0.1} no="06" kicker="JUJUR YA" color={I.coral} lines={[["Kamu", "tim", "yang"], [{ i: "mana?" }]]} />
    </AbsoluteFill>
  );
};

export { A };
