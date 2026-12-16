// Rambut rontok — adegan: cara keramas (step tracker), tips pilih shampo, batas normal 50–100 helai, CTA polling
import React from "react";
import { AbsoluteFill } from "remotion";
import { Burst } from "../cakey2/scenesA";
import { Bottle, Card, E, EV, Face2, H, K, Pill, SANS, ST, Scalp, Stage2, Strand, Tick, Title2, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 6. CARA KERAMAS
export const Cara: React.FC<P> = ({ t }) => {
  const SX = 480, SY = 935;
  const foam = ip(t, [EV.fokus - 0.1, EV.fokus + 0.7], [0, 1]) * (1 - ip(t, [EV.bilas + 0.1, EV.bilas + 0.9], [0, 1]));
  const step = t < EV.dua2 - 0.1 ? 0 : t < EV.tiga2 - 0.1 ? 1 : 2;
  const fingOn = t > EV.pijat - 0.2 && t < EV.tiga2;
  const fx = SX + Math.sin((t - EV.pijat) * 5) * 120;
  const press = Math.abs(Math.sin((t - EV.pijat) * 10));
  const rinse = ip(t, [EV.bilas - 0.1, EV.bilas + 0.2, EV.kondisioner - 0.1, EV.kondisioner + 0.1], [0, 1, 1, 0]);
  const cond = ip(t, [EV.kondisioner, EV.kondisioner + 0.6], [0, 1], E.io);
  const card = spr(t, ST.cara + 0.05, 13, 150);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(${SX} ${SY + (1 - card) * 500}) scale(0.98)`} opacity={card}>
          <Scalp t={t} id="cara" w={660} foam={foam} />
          {/* kondisioner di ujung rambut */}
          {cond > 0 ? (
            <g opacity={cond}>
              <rect x={-330} y={-300} width={660} height={110} fill="#F6E7FF" opacity={0.55} />
              {Array.from({ length: 8 }, (_, i) => (
                <ellipse key={i} cx={-280 + i * 80} cy={-240 + Math.sin(t * 3 + i) * 6} rx={18} ry={8} fill="#fff" opacity={0.9} />
              ))}
            </g>
          ) : null}
        </g>
        {/* air bilas */}
        {rinse > 0
          ? Array.from({ length: 16 }, (_, i) => {
              const ph = (t * 1.8 + rnd(`rn${i}`)) % 1;
              return <line key={i} x1={170 + i * 40} y1={640 + ph * 360} x2={170 + i * 40} y2={680 + ph * 360} stroke="#5DB8F5" strokeWidth={6} strokeLinecap="round" opacity={rinse * Math.sin(ph * Math.PI)} />;
            })
          : null}
        {/* ujung jari memijat */}
        {fingOn ? (
          <g transform={`translate(${fx} ${SY - 60 + press * 18})`}>
            {[-46, 0, 46].map((x, k) => (
              <g key={k} transform={`translate(${x} ${k === 1 ? -12 : 0})`}>
                <rect x={-20} y={-260} width={40} height={250} rx={20} fill="#F4BFA3" stroke={K.ink} strokeWidth={5} />
                <ellipse cx={0} cy={-26} rx={12} ry={8} fill="#fff" opacity={0.5} />
              </g>
            ))}
            {[0, 1].map((r) => {
              const q = ((t * 3 + r * 0.5) % 1);
              return <ellipse key={r} cx={0} cy={0} rx={70 + q * 60} ry={14 + q * 10} fill="none" stroke={K.pink} strokeWidth={4} opacity={1 - q} />;
            })}
          </g>
        ) : null}
        {/* bukan kuku */}
        {(() => {
          const p = spr(t, EV.kuku - 0.1, 10, 220);
          const out = ip(t, [EV.tiga2 + 0.2, EV.tiga2 + 0.5], [1, 0]);
          if (p <= 0.01 || out <= 0) return null;
          return (
            <g transform={`translate(840 760) scale(${p * out}) rotate(8)`}>
              <circle r={78} fill={K.ink} transform="translate(0 7)" />
              <circle r={78} fill={K.white} stroke={K.ink} strokeWidth={5} />
              <rect x={-22} y={-50} width={44} height={90} rx={22} fill="#F4BFA3" stroke={K.ink} strokeWidth={4} />
              <path d="M-18 -42 Q0 -66 18 -42 L18 -26 L-18 -26 Z" fill="#FF9FB8" stroke={K.ink} strokeWidth={3} />
              <path d="M-50 -50 L50 50" stroke={K.red} strokeWidth={12} strokeLinecap="round" />
              <text y={110} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.red}>
                BUKAN KUKU
              </text>
            </g>
          );
        })()}
        <Pill t={t} t0={EV.fokus} x={480} y={1120} text="FOKUS DI KULIT KEPALA" bg={H.aqua} size={26} />
        <Pill t={t} t0={EV.kondisioner + 0.1} x={480} y={680} text="KONDISIONER: UJUNG SAJA" bg={K.purple} size={24} />
        {/* pelacak langkah */}
        {(() => {
          const L = ["1 KULIT KEPALA", "2 PIJAT", "3 BILAS"];
          const ws = L.map((l) => l.length * 24 * 0.74 + 40);
          const tot = ws.reduce((x, y) => x + y, 0) + 24 * 2;
          let x0 = 500 - tot / 2;
          return L.map((l) => {
            const x = x0 + ws[L.indexOf(l)] / 2;
            x0 += ws[L.indexOf(l)] + 24;
            return { x, l };
          });
        })().map((s, i) => {
          const on = i === step;
          const p = spr(t, ST.cara + 0.05 + i * 0.08, 12, 180);
          const w = s.l.length * 24 * 0.74 + 40;
          return (
            <g key={i} transform={`translate(${s.x} 1240) scale(${p * (on ? 1.06 : 0.94)})`}>
              <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={K.ink} transform="translate(0 5)" />
              <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={on ? H.aqua : K.white} stroke={K.ink} strokeWidth={4} />
              <text y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={on ? K.white : K.ink2}>
                {s.l}
              </text>
              {i < step ? (
                <g transform={`translate(${w / 2 - 6} -24)`}>
                  <circle r={16} fill={K.teal} stroke={K.ink} strokeWidth={3} />
                  <Tick p={1} size={18} />
                </g>
              ) : null}
            </g>
          );
        })}
      </Stage2>
      <Title2 t={t} t0={ST.cara - 0.1} kicker="CARA KERAMAS" color={H.aqua} hl={H.aqua2} lines={[["Fokus", "di"], [{ i: "kulit kepala" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. TIPS PILIH SESUAI KULIT KEPALA
const MiniScalp: React.FC<{ t: number; oil?: number; flakes?: number }> = ({ t, oil = 0, flakes = 0 }) => (
  <g>
    <rect x={-150} y={0} width={300} height={70} rx={14} fill="url(#kepi)" stroke={K.ink} strokeWidth={4} />
    {[-110, -55, 0, 55, 110].map((x, k) => (
      <path key={k} d={`M${x} 4 C${x + 12} -40 ${x - 12} -80 ${x + 6} -120`} fill="none" stroke={H.hair} strokeWidth={6} strokeLinecap="round" />
    ))}
    {oil > 0 ? [-90, -20, 50, 115].map((x, k) => <ellipse key={k} cx={x} cy={4} rx={26 * oil} ry={8} fill={H.oil} opacity={0.85} />) : null}
    {flakes > 0
      ? Array.from({ length: 8 }, (_, k) => {
          const ph = (t * 0.6 + k / 8) % 1;
          return <path key={k} transform={`translate(${-120 + k * 34} ${-2 - ph * 60}) rotate(${k * 40 + ph * 120}) scale(1.3)`} d="M-7 -3 L2 -6 L8 1 L-1 5 Z" fill={H.flake} stroke="#B9A79E" strokeWidth={1.5} opacity={flakes * (1 - ph)} />;
        })
      : null}
  </g>
);

export const Tips: React.FC<P> = ({ t }) => {
  const cards = [
    { x: 90, t0: EV.kalau_k, sol: EV.antiket, k: "BERKETOMBE", c: K.lilac, acc: K.purple },
    { x: 530, t0: EV.kalau_m, sol: EV.lebih_sering, k: "BERMINYAK", c: K.lemon, acc: K.orange },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {cards.map((c, i) => {
          const s = spr(t, c.t0, 12, 170);
          if (s <= 0.01) return null;
          const sol = spr(t, c.sol - 0.1, 11, 200);
          const act = t > c.t0 && (i === 1 || t < cards[1].t0) ? 1 : 0;
          return (
            <g key={i} transform={`translate(${c.x + 200} 900) scale(${s * (1 + act * 0.03)}) rotate(${(1 - s) * (i ? 12 : -12)}) translate(${-c.x - 200} -900)`}>
              <Card x={c.x} y={610} w={400} h={580} fill={c.c} />
              <rect x={c.x} y={610} width={400} height={580} rx={36} fill="none" stroke={K.ink} strokeWidth={act ? 6 : 4} />
              <rect x={c.x + 60} y={636} width={280} height={52} rx={26} fill={c.acc} stroke={K.ink} strokeWidth={4} />
              <text x={c.x + 200} y={672} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.white}>
                {c.k}
              </text>
              <g transform={`translate(${c.x + 200} 840)`}>
                <MiniScalp t={t} flakes={i === 0 ? 1 : 0} oil={i === 1 ? 1 : 0} />
              </g>
              <path d={`M${c.x + 200} 930 l0 40 m-16 -16 l16 18 l16 -18`} fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" opacity={sol} />
              <g transform={`translate(${c.x + 200} ${i === 0 ? 1050 : 1080}) scale(${sol})`}>
                {i === 0 ? (
                  <g transform="scale(0.42)">
                    <Bottle c={K.lilac} label="ANTI KETOMBE" cap={K.purple} />
                  </g>
                ) : (
                  <g>
                    {Array.from({ length: 7 }, (_, d) => (
                      <g key={d} transform={`translate(${-138 + d * 46} -10)`}>
                        <rect x={-19} y={-22} width={38} height={44} rx={8} fill={K.white} stroke={K.ink} strokeWidth={3} />
                        {d % 1 === 0 && ip(t, [c.sol + d * 0.07, c.sol + d * 0.07 + 0.2], [0, 1]) > 0.5 ? (
                          <g transform="translate(0 0)">
                            <circle r={13} fill={K.teal} />
                            <Tick p={1} size={14} />
                          </g>
                        ) : null}
                      </g>
                    ))}
                    <text y={56} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.ink}>
                      lebih sering = OK
                    </text>
                  </g>
                )}
              </g>
              {i === 0 ? (
                <text x={c.x + 200} y={1168} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.ink} opacity={sol}>
                  shampo anti ketombe
                </text>
              ) : null}
              <Burst t={t} t0={c.sol} x={c.x + 200} y={1060} c={c.acc} />
            </g>
          );
        })}
      </Stage2>
      <Title2 t={t} t0={ST.tips - 0.1} kicker="TIPS PILIH SHAMPO" color={K.purple} hl={K.lilac} lines={[["Sesuaikan", "sama"], [{ i: "kulit kepalamu" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. NORMALNYA 50–100 HELAI SEHARI
export const Normal: React.FC<P> = ({ t }) => {
  const g = spr(t, ST.normal + 0.05, 13, 150);
  const cnt = ip(t, [EV.angka - 0.2, EV.angka + 0.9, EV.kalau_l, EV.botak + 0.2], [0, 100, 100, 140], E.io);
  const X0 = 110, X1 = 910, Y = 940;
  const px = (v: number) => X0 + (v / 150) * (X1 - X0);
  const warn = ip(t, [EV.kalau_l, EV.kalau_l + 0.3], [0, 1]);
  const zone = ip(t, [EV.angka + 0.3, EV.angka + 0.8], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${(1 - g) * 300})`} opacity={g}>
          <Card x={70} y={620} w={880} h={560} accent={K.teal} />
          {/* tumpukan helai */}
          {Array.from({ length: 28 }, (_, i) => {
            const show = cnt / 140 > i / 28;
            if (!show) return null;
            const x = 160 + rnd(`nx${i}`) * 700;
            const y = 760 + rnd(`ny${i}`) * 60;
            return (
              <g key={i} transform={`translate(${x} ${y}) rotate(${-60 + rnd(`nr${i}`) * 120}) scale(0.45)`}>
                <Strand len={150} curl={26} w={5} c={i % 3 ? H.hair : H.hair2} />
              </g>
            );
          })}
          {/* skala */}
          <rect x={X0} y={Y - 26} width={X1 - X0} height={52} rx={26} fill="#EEF4F6" stroke={K.ink} strokeWidth={4} />
          <rect x={px(50)} y={Y - 26} width={(px(100) - px(50)) * zone} height={52} fill={K.mint} opacity={0.95} />
          <rect x={px(100)} y={Y - 26} width={(X1 - px(100)) * warn} height={52} rx={0} fill="#FFC9D3" />
          <rect x={X0} y={Y - 26} width={X1 - X0} height={52} rx={26} fill="none" stroke={K.ink} strokeWidth={4} />
          {[0, 50, 100, 150].map((v) => (
            <g key={v}>
              <line x1={px(v)} y1={Y + 30} x2={px(v)} y2={Y + 46} stroke={K.ink} strokeWidth={4} />
              <text x={px(v)} y={Y + 78} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={26} fill={K.ink2}>
                {v}
              </text>
            </g>
          ))}
          <text x={(px(50) + px(100)) / 2} y={Y + 10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={K.teal} opacity={zone}>
            NORMAL
          </text>
          <text x={(px(100) + X1) / 2} y={Y + 10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.red} opacity={warn}>
            WASPADA
          </text>
          {/* penunjuk */}
          <g transform={`translate(${px(cnt)} ${Y - 40})`}>
            <path d="M0 0 L-16 -26 L16 -26 Z" fill={cnt > 100 ? K.red : K.ink} />
            <rect x={-74} y={-84} width={148} height={58} rx={18} fill={cnt > 100 ? K.red : K.ink} />
            <text y={-44} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={K.white}>
              {Math.round(cnt)}
            </text>
          </g>
          <text x={510} y={1090} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} fill={K.ink}>
            helai rontok per hari
          </text>
          <text x={510} y={1150} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={20} fill={K.ink2}>
            sumber: American Academy of Dermatology
          </text>
        </g>
        {/* ke dokter */}
        {(() => {
          const p = spr(t, EV.dokter - 0.1, 10, 210);
          if (p <= 0.01) return null;
          return (
            <g transform={`translate(800 700) scale(${p}) rotate(${(1 - p) * 20 + Math.sin(t * 3) * 3})`}>
              <circle r={70} fill={K.ink} transform="translate(0 7)" />
              <circle r={70} fill={K.white} stroke={K.ink} strokeWidth={5} />
              <path d="M-30 -36 L-30 0 Q-30 26 0 26 Q30 26 30 0 L30 -36" fill="none" stroke={K.ink} strokeWidth={7} strokeLinecap="round" />
              <path d="M0 26 L0 40 Q0 54 18 54" fill="none" stroke={K.ink} strokeWidth={7} strokeLinecap="round" />
              <circle cx={26} cy={52} r={10} fill={K.teal} stroke={K.ink} strokeWidth={4} />
              <rect x={-8} y={-62} width={16} height={36} rx={4} fill={K.red} />
              <rect x={-18} y={-52} width={36} height={16} rx={4} fill={K.red} />
            </g>
          );
        })()}
        <Pill t={t} t0={EV.botak} x={330} y={1235} text="LEBIH / MUNCUL BOTAK?" bg={K.red} size={26} />
        <Pill t={t} t0={EV.dokter} x={780} y={1235} text="KE DOKTER KULIT" bg={K.teal} size={24} rot={3} />
      </Stage2>
      <Title2 t={t} t0={ST.normal - 0.1} kicker="NORMALNYA" color={K.teal} hl={K.mint} lines={[["Rontok", "itu"], [{ i: "wajar" }, "kok"]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 9. CTA: tim keramas tiap hari vs dua hari sekali
export const Cta: React.FC<P> = ({ t }) => {
  const a = spr(t, EV.sekarang + 0.3, 12, 160);
  const b = spr(t, EV.sekarang + 0.45, 12, 160);
  const ha = spr(t, EV.tiap, 7, 260);
  const hb = spr(t, EV.dua_hari, 7, 260);
  const vs = spr(t, EV.atau - 0.05, 8, 260);
  const cards = [
    { x: 90, s: a, h: ha, bg: H.aqua2, c: H.aqua, l1: "TIM", l2: ["TIAP HARI"], band: H.aqua, foam: 1 },
    { x: 530, s: b, h: hb, bg: K.lilac, c: K.purple, l1: "TIM", l2: ["2 HARI", "SEKALI"], band: K.purple, foam: 0 },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {cards.map((c, i) => {
          if (c.s <= 0.01) return null;
          const bump = 1 + 0.06 * Math.sin(Math.min(1, c.h) * Math.PI);
          return (
            <g key={i} transform={`translate(${c.x + 200} 870) scale(${c.s * bump}) rotate(${(1 - c.s) * (i ? 14 : -14)}) translate(${-c.x - 200} -870)`}>
              <Card x={c.x} y={600} w={400} h={540} fill={c.bg} />
              <rect x={c.x} y={600} width={400} height={540} rx={36} fill="none" stroke={K.ink} strokeWidth={5} />
              <g transform={`translate(${c.x + 200} 800) scale(0.42)`}>
                <Face2 t={t + i} look={{ dewy: 1, band: c.band }} />
                {c.foam
                  ? Array.from({ length: 9 }, (_, k) => {
                      const ang = Math.PI * (1.1 + (k / 8) * 0.8);
                      const r = 26 + (k % 3) * 10;
                      return (
                        <g key={k}>
                          <circle cx={Math.cos(ang) * 230} cy={-40 + Math.sin(ang) * 260 + Math.sin(t * 3 + k) * 5} r={r} fill={H.foam} stroke="#9ADCEB" strokeWidth={5} />
                        </g>
                      );
                    })
                  : null}
              </g>
              {!c.foam ? (
                <g transform={`translate(${c.x + 320} 700)`}>
                  <rect x={-40} y={-36} width={80} height={76} rx={12} fill={K.white} stroke={K.ink} strokeWidth={4} />
                  <rect x={-40} y={-36} width={80} height={22} rx={10} fill={K.purple} stroke={K.ink} strokeWidth={4} />
                  <text y={30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.ink}>
                    2x
                  </text>
                </g>
              ) : null}
              <text x={c.x + 200} y={985} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} fill={K.ink2}>
                {c.l1}
              </text>
              {c.l2.map((l, j) => (
                <text key={j} x={c.x + 200} y={1035 + j * 48} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={c.l2.length > 1 ? 46 : 50} fill={c.c} stroke={K.ink} strokeWidth={2}>
                  {l}
                </text>
              ))}
              {c.h > 0.01 ? <Burst t={t} t0={i ? EV.dua_hari : EV.tiap} x={c.x + 200} y={700} c={c.c} /> : null}
            </g>
          );
        })}
        {vs > 0.01 ? (
          <g transform={`translate(510 880) scale(${vs}) rotate(${(1 - vs) * 90 - 8})`}>
            <path d="M-30 -110 L40 -110 L10 -20 L60 -20 L-40 120 L-10 20 L-60 20 Z" fill={K.yellow} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" transform="scale(0.9)" />
            <circle r={66} fill={K.ink} />
            <circle r={58} fill={K.yellow} />
            <text y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={58} fill={K.ink} fontStyle="italic">
              VS
            </text>
          </g>
        ) : null}
        {(() => {
          const pb = spr(t, EV.atau + 0.25, 12, 170);
          if (pb <= 0.01) return null;
          const sh = 0.5 + 0.09 * Math.sin((t - EV.atau) * 2.4) + 0.04 * Math.sin((t - EV.atau) * 5.3);
          const L = 90, W = 840, mid = L + W * sh;
          return (
            <g transform={`translate(0 ${(1 - pb) * 80})`} opacity={pb}>
              <rect x={L} y={1158} width={W} height={34} rx={17} fill={K.ink} transform="translate(0 5)" />
              <clipPath id="hpollc">
                <rect x={L} y={1158} width={W} height={34} rx={17} />
              </clipPath>
              <g clipPath="url(#hpollc)">
                <rect x={L} y={1158} width={mid - L} height={34} fill={H.aqua} />
                <rect x={mid} y={1158} width={L + W - mid} height={34} fill={K.purple} />
                <rect x={L + ((t * 0.6) % 1.3) * 1000 - 100} y={1158} width={40} height={34} fill="#fff" opacity={0.35} transform="skewX(-20)" />
              </g>
              <rect x={L} y={1158} width={W} height={34} rx={17} fill="none" stroke={K.ink} strokeWidth={4} />
              <circle cx={mid} cy={1175} r={22 + Math.sin(t * 8) * 2} fill={K.yellow} stroke={K.ink} strokeWidth={4} />
              <text x={mid} y={1183} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fontStyle="italic" fill={K.ink}>
                VS
              </text>
            </g>
          );
        })()}
        {(() => {
          const cb = spr(t, EV.tulis + 0.15, 9, 220);
          if (cb <= 0.01) return null;
          const pulse = 1 + 0.1 * Math.max(0, Math.sin(t * 7));
          return (
            <g transform={`translate(845 1250) scale(${cb * pulse}) rotate(${Math.sin(t * 5) * 6})`}>
              <circle r={42 + (t * 60) % 30} fill="none" stroke={K.pink} strokeWidth={4} opacity={1 - ((t * 60) % 30) / 30} />
              <path d="M-34 -26 Q-34 -38 -22 -38 L22 -38 Q34 -38 34 -26 L34 8 Q34 20 22 20 L-4 20 L-20 36 L-16 20 L-22 20 Q-34 20 -34 8 Z" fill={K.white} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
              {[-14, 0, 14].map((x, i) => (
                <circle key={x} cx={x} cy={-9 - Math.max(0, Math.sin(t * 9 - i * 0.8)) * 5} r={5} fill={K.pink} />
              ))}
            </g>
          );
        })()}
        <Burst t={t} t0={EV.tulis} x={510} y={880} n={14} r={260} c={K.yellow} />
        <Burst t={t} t0={EV.tulis + 0.1} x={510} y={880} n={10} r={160} c={H.aqua} />
        <Pill
          t={t}
          t0={EV.tulis}
          x={480}
          y={1250}
          text="KOMEN & SIMPAN VIDEO INI"
          bg={K.yellow}
          fg={K.ink}
          size={28}
          icon={<path d="M-12 -16 L12 -16 L12 18 L0 9 L-12 18 Z" fill={K.ink} />}
        />
      </Stage2>
      <Title2 t={t} t0={ST.cta - 0.1} kicker="JUJUR YA" color={H.aqua} hl={H.aqua2} lines={[["Kamu", "tim", "yang"], [{ i: "mana?" }]]} />
    </AbsoluteFill>
  );
};
