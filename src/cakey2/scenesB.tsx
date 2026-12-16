// Versi 2 — adegan: lembap, skin tint, produk, cara pakai, CTA (es kopi dibuang demi durasi)
import React from "react";
import { AbsoluteFill } from "remotion";
import { Card, E, EV, Face2, K, Pill, SANS, SERIF, ST, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "./kit";
import { Burst } from "./scenesA";

type P = { t: number };

// ================================================================== 7. KULIT LEMBAP DULU
export const Lembap: React.FC<P> = ({ t }) => {
  const card = spr(t, ST.lembap - 0.1, 14, 130);
  const m = ip(t, [EV.pastikan + 0.3, EV.cukup + 0.2], [0, 1], E.io);
  const lvl = ip(t, [EV.pastikan, EV.cukup + 0.3], [0.2, 1], E.io);
  const X = 90, Y = 600, W = 640, H = 540, SURF = 860;
  let surf = `M${X} ${Y + H} L${X} ${SURF}`;
  for (let i = 0; i <= 32; i++) {
    const x = X + (i / 32) * W;
    const jag = (i % 2 ? -1 : 1) * (10 + rnd(`lj${i}`) * 14) * (1 - m) + Math.sin(i * 0.6 + t) * 3 * m;
    surf += ` L${x.toFixed(1)} ${(SURF + jag).toFixed(1)}`;
  }
  surf += ` L${X + W} ${Y + H} Z`;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${(1 - card) * 200})`} opacity={card}>
          <Card x={X} y={Y} w={W} h={H} accent={K.teal} />
          <clipPath id="lemc">
            <rect x={X + 16} y={Y + 24} width={W - 32} height={H - 40} rx={24} />
          </clipPath>
          <g clipPath="url(#lemc)">
            <rect x={X} y={Y} width={W} height={H} fill="#EAFBF6" />
            <path d={surf} fill="url(#kepi)" />
            {/* sel kulit menggembung terhidrasi */}
            {Array.from({ length: 2 }, (_, r) =>
              Array.from({ length: 10 }, (_, i) => {
                const cx = X + 40 + i * 64 + (r ? 32 : 0);
                const cy = SURF + 70 + r * 90;
                const rr = 22 + m * 8;
                return (
                  <g key={`${r}-${i}`}>
                    <ellipse cx={cx} cy={cy} rx={rr} ry={rr * 1.1} fill="#FFC9B5" stroke="#E79A8C" strokeWidth={3} />
                    <circle cx={cx} cy={cy} r={9 * m} fill="#7CC8FF" opacity={0.8} />
                  </g>
                );
              }),
            )}
            {/* serpihan kering */}
            {Array.from({ length: 9 }, (_, i) => (
              <g key={i} transform={`translate(${X + 50 + i * 68} ${SURF - 14 - m * 30}) rotate(${(i % 2 ? 1 : -1) * 18})`} opacity={1 - m}>
                <rect x={-20} y={-5} width={40} height={10} rx={5} fill="#F1E9E4" stroke="#B9A79E" strokeWidth={2} />
              </g>
            ))}
            {/* tetes pelembap */}
            {Array.from({ length: 5 }, (_, k) => {
              const a = ip(t, [EV.pastikan + k * 0.13, EV.pastikan + k * 0.13 + 0.5], [0, 1], E.in);
              if (a <= 0 || a >= 1) return null;
              return (
                <path key={k} transform={`translate(${X + 110 + k * 110} ${Y + 50 + a * (SURF - Y - 60)})`} d="M0 -26 Q16 -2 16 8 A16 16 0 0 1 -16 8 Q-16 -2 0 -26 Z" fill="#7CC8FF" stroke={K.ink} strokeWidth={3} />
              );
            })}
            {/* cipratan + riak saat tetes mendarat */}
            {Array.from({ length: 5 }, (_, k) => {
              const b = t - (EV.pastikan + k * 0.13 + 0.5);
              if (b < 0 || b > 0.8) return null;
              const cx = X + 110 + k * 110;
              const q = b / 0.8;
              return (
                <g key={k}>
                  {[0, 1].map((r) => {
                    const rq = Math.max(0, q - r * 0.18);
                    return <ellipse key={r} cx={cx} cy={SURF + 4} rx={12 + rq * 70} ry={4 + rq * 16} fill="none" stroke="#5DB8F5" strokeWidth={4 - r} opacity={(1 - rq) * 0.9} />;
                  })}
                  {Array.from({ length: 6 }, (_, j) => {
                    const ang = -Math.PI * (0.15 + 0.7 * (j / 5));
                    const v = 150 + rnd(`spl${k}${j}`) * 90;
                    const x = cx + Math.cos(ang) * v * b;
                    const y = SURF - 6 + Math.sin(ang) * v * b + 520 * b * b;
                    return <circle key={j} cx={x} cy={y} r={6 - q * 3} fill="#7CC8FF" stroke={K.ink} strokeWidth={2} opacity={1 - q} />;
                  })}
                </g>
              );
            })}
            {m > 0.6
              ? Array.from({ length: 6 }, (_, i) => {
                  const a = (t * 1.2 + i / 6) % 1;
                  return (
                    <g key={i} transform={`translate(${X + 70 + i * 100} ${SURF - 40 - a * 50})`} opacity={Math.sin(a * Math.PI) * (m - 0.6) * 2.5}>
                      <Spark s={0.7} c={K.teal} />
                    </g>
                  );
                })
              : null}
          </g>
          <Pill t={t} t0={EV.sebelum ?? EV.nah + 0.8} x={X + 175} y={Y + 70} text="KULIT KERING" bg={K.orange} size={24} />
          <Pill t={t} t0={EV.kelembapan} x={X + W - 160} y={Y + 70} text="TERHIDRASI" bg={K.teal} size={24} />
        </g>
        {/* meter hidrasi */}
        {(() => {
          const s = spr(t, ST.lembap + 0.05, 13, 150);
          return (
            <g transform={`translate(0 ${(1 - s) * 300})`} opacity={s}>
              <rect x={770} y={612} width={140} height={530} rx={70} fill={K.ink} />
              <rect x={770} y={600} width={140} height={530} rx={70} fill={K.white} stroke={K.ink} strokeWidth={5} />
              <clipPath id="meterc">
                <rect x={786} y={616} width={108} height={498} rx={54} />
              </clipPath>
              <g clipPath="url(#meterc)">
                <rect x={786} y={616 + 498 * (1 - lvl)} width={108} height={498} fill="#7CC8FF" />
                <path d={`M786 ${616 + 498 * (1 - lvl)} q27 ${-12 + Math.sin(t * 5) * 6} 54 0 t54 0 v20 h-108 z`} fill="#B9E3FF" />
                {Array.from({ length: 5 }, (_, i) => {
                  const a = (t * 0.8 + i / 5) % 1;
                  return <circle key={i} cx={810 + i * 16} cy={1100 - a * 400 * lvl} r={5} fill="#fff" opacity={0.7 * Math.sin(a * Math.PI)} />;
                })}
              </g>
              <text x={840} y={1185} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill={K.ink}>
                {Math.round(lvl * 100)}%
              </text>
              <text x={840} y={1215} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={18} fill={K.ink2}>
                LEMBAP
              </text>
            </g>
          );
        })()}
        <Pill t={t} t0={EV.cukup + 0.25} x={410} y={1205} text="SIAP MAKEUP!" bg={K.teal} size={30} />
        <Burst t={t} t0={EV.cukup + 0.25} x={410} y={1205} c={K.teal} />
      </Stage2>
      <Title2 t={t} t0={ST.lembap - 0.15} kicker="SEBELUM MAKEUP" color={K.teal} hl={K.mint} lines={[["Pastikan", "kulit"], [{ i: "cukup lembap" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. SKIN TINT vs FULL COVERAGE
const Checker: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => (
  <g>
    <rect x={x} y={y} width={w} height={h} rx={20} fill={K.skin1} />
    {[[0.25, 0.35, 22], [0.7, 0.3, 16], [0.45, 0.7, 26], [0.8, 0.75, 14], [0.15, 0.75, 12]].map(([fx, fy, r], i) => (
      <circle key={i} cx={x + fx * w} cy={y + fy * h} r={r} fill={i % 2 ? "#C98466" : "#F08A86"} opacity={0.75} />
    ))}
  </g>
);

export const Tint: React.FC<P> = ({ t }) => {
  const a = spr(t, EV.kalau + 0.1, 12, 160);
  const b = spr(t, EV.skin - 0.1, 12, 160);
  const bar = spr(t, EV.kalau + 0.5, 13, 150);
  const mk = ip(t, [EV.ringan, EV.ringan + 0.9], [0, 1], E.io);
  const ticks = [
    { x: 210, l: "Skin tint" },
    { x: 400, l: "BB / CC" },
    { x: 610, l: "Foundation" },
    { x: 810, l: "Full cover" },
  ];
  const mx = 810 - mk * 600;
  const blob = "M-120 -40 Q-130 -110 -40 -105 Q30 -135 90 -90 Q150 -50 120 20 Q140 90 60 100 Q-20 130 -80 90 Q-150 60 -120 -40 Z";
  return (
    <AbsoluteFill>
      <Stage2>
        {[0, 1].map((i) => {
          const s = i ? b : a;
          if (s <= 0.001) return null;
          const x = i ? 530 : 90;
          return (
            <g key={i} transform={`translate(${x + 200} 770) scale(${s}) rotate(${(1 - s) * (i ? 10 : -10)}) translate(${-x - 200} -770)`}>
              <Card x={x} y={600} w={400} h={360} accent={i ? K.purple : K.orange} />
              <Checker x={x + 30} y={630} w={340} h={230} />
              <g transform={`translate(${x + 200} 745)`}>
                <path d={blob} fill={i ? "#F2C6A6" : "#E2A983"} opacity={i ? 0.45 : 0.97} stroke={K.ink} strokeWidth={i ? 0 : 3} />
                {i ? (
                  <g transform={`translate(${Math.sin(t * 2) * 10} ${-40 + Math.cos(t * 2.4) * 8}) rotate(${-30 + Math.sin(t * 3) * 10})`}>
                    <path d="M0 40 Q-6 0 0 -40 Q26 -16 18 24 Q10 36 0 40 Z" fill={K.white} stroke={K.ink} strokeWidth={3} />
                    <path d="M0 46 L0 -34" stroke={K.purple} strokeWidth={3} />
                  </g>
                ) : null}
              </g>
              <text x={x + 200} y={905} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.ink}>
                {i ? "SKIN TINT" : "FULL COVERAGE"}
              </text>
              <text x={x + 200} y={940} textAnchor="middle" fontFamily={SANS} fontWeight={600} fontSize={22} fill={K.ink2}>
                {i ? "tipis, kulit asli tetap terlihat" : "menutup rapat, lebih berat"}
              </text>
            </g>
          );
        })}
        <g transform={`translate(0 ${(1 - bar) * 260})`} opacity={bar}>
          <Card x={90} y={995} w={840} h={215} accent={K.yellow} />
          <text x={140} y={1192} fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.teal}>
            ← RINGAN
          </text>
          <text x={880} y={1192} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.red}>
            BERAT →
          </text>
          <defs>
            <linearGradient id="covg" x1="0" x2="1">
              <stop offset="0" stopColor="#FFE9DA" />
              <stop offset="1" stopColor="#C98A62" />
            </linearGradient>
          </defs>
          <rect x={140} y={1075} width={740} height={30} rx={15} fill="url(#covg)" stroke={K.ink} strokeWidth={4} />
          {ticks.map((k, i) => (
            <g key={i}>
              <circle cx={k.x} cy={1090} r={7} fill={K.ink} />
              <text x={k.x} y={1145} textAnchor="middle" fontFamily={SANS} fontWeight={i === 0 ? 900 : 700} fontSize={22} fill={i === 0 && mk > 0.9 ? K.purple : K.ink}>
                {k.l}
              </text>
            </g>
          ))}
          <g transform={`translate(${mx} 1060)`}>
            <path d="M-20 -30 L20 -30 L0 -4 Z" fill={K.purple} stroke={K.ink} strokeWidth={3} />
          </g>
        </g>
      </Stage2>
      <Title2 t={t} t0={ST.tint} kicker="MAU LEBIH RINGAN?" color={K.purple} hl={K.lilac} lines={[["Coba"], [{ i: "skin tint" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 9. PRODUK (ilustrasi tube generik)
const Tube: React.FC = () => (
  <g>
    <path d="M-80 -200 L80 -200 L66 170 L-66 170 Z" fill={K.ink} transform="translate(8 10)" />
    <path d="M-80 -200 L80 -200 L66 170 L-66 170 Z" fill="#FFD8E6" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-80 -200 L80 -200 L77 -130 L-77 -130 Z" fill={K.pink2} />
    <rect x={-84} y={-218} width={168} height={22} rx={6} fill={K.white} stroke={K.ink} strokeWidth={5} />
    {Array.from({ length: 8 }, (_, i) => (
      <line key={i} x1={-70 + i * 20} y1={-214} x2={-70 + i * 20} y2={-202} stroke={K.ink} strokeWidth={2} />
    ))}
    <rect x={-40} y={170} width={80} height={70} rx={14} fill={K.purple} stroke={K.ink} strokeWidth={6} />
    <rect x={-52} y={-60} width={104} height={150} rx={14} fill={K.white} stroke={K.ink} strokeWidth={3} />
    <text y={-8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.ink}>
      SKIN
    </text>
    <text y={24} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.ink}>
      TINT
    </text>
    <rect x={-30} y={44} width={60} height={6} rx={3} fill={K.pink} />
    <rect x={-58} y={-180} width={18} height={300} rx={9} fill="#fff" opacity={0.6} />
  </g>
);

export const Produk: React.FC<P> = ({ t }) => {
  const up = spr(t, EV.contohnya + 0.05, 12, 120);
  const demo = spr(t, EV.produk - 0.3, 13, 140);
  const sw = ip(t, [EV.meratakan, EV.meratakan + 1.0], [0, 1], E.io);
  const nm = (d: number) => ip(t, [EV.skintific - 0.15 + d, EV.skintific + 0.3 + d], [0, 1], E.out5);
  const SX = 570, SY = 640, SW = 330, SH = 300;
  const edge = SX + sw * SW;
  return (
    <AbsoluteFill>
      <Stage2>
        <defs>
          <radialGradient id="bokeh">
            <stop offset="0" stopColor="#fff" stopOpacity={0.9} />
            <stop offset="0.6" stopColor="#fff" stopOpacity={0.35} />
            <stop offset="1" stopColor="#fff" stopOpacity={0} />
          </radialGradient>
        </defs>
        {Array.from({ length: 12 }, (_, i) => {
          const bx = 60 + rnd(`bkx${i}`) * 900;
          const by = 620 + rnd(`bky${i}`) * 620 + Math.sin(t * 0.8 + i) * 18;
          const br = 30 + rnd(`bkr${i}`) * 60;
          return <circle key={i} cx={bx} cy={by} r={br} fill="url(#bokeh)" opacity={(0.25 + 0.25 * Math.sin(t * 1.3 + i * 2)) * up} />;
        })}
        <circle cx={300} cy={850} r={230 * up} fill={K.white} opacity={0.75} />
        {[0, 1, 2].map((k) => {
          const a = (t * 0.5 + k / 3) % 1;
          return <circle key={k} cx={300} cy={850} r={230 + a * 120} fill="none" stroke={K.pink} strokeWidth={4} opacity={(1 - a) * up * 0.6} />;
        })}
        {(() => {
          const spin = ip(t, [EV.contohnya, EV.contohnya + 1.0], [1, 0], E.out);
          const sx = Math.max(0.06, Math.abs(Math.cos(spin * Math.PI * 2))) * (1 + 0.04 * Math.sin(t * 1.7));
          const sh = ((t - EV.contohnya - 0.8) % 2.4 + 2.4) % 2.4;
          return (
            <g transform={`translate(300 ${850 + (1 - up) * 700 + Math.sin(t * 2) * 10}) rotate(${-12 + Math.sin(t * 1.5) * 3}) scale(${0.95 * sx}, 0.95)`}>
              <Tube />
              <clipPath id="tubec">
                <path d="M-80 -200 L80 -200 L66 170 L-66 170 Z" />
              </clipPath>
              <g clipPath="url(#tubec)">
                <g transform={`translate(${-260 + sh * 340} 0) skewX(-24)`}>
                  <rect x={0} y={-260} width={60} height={520} fill="#fff" opacity={0.7} />
                  <rect x={76} y={-260} width={18} height={520} fill="#fff" opacity={0.5} />
                </g>
              </g>
            </g>
          );
        })()}
        {Array.from({ length: 5 }, (_, i) => {
          const a = (t * 0.7 + i / 5) % 1;
          return (
            <g key={i} transform={`translate(${170 + i * 65} ${1040 - a * 380})`} opacity={Math.sin(a * Math.PI) * up}>
              <Spark s={0.6} c={i % 2 ? K.yellow : K.pink} />
            </g>
          );
        })}
        {/* demo meratakan warna */}
        <g transform={`translate(0 ${(1 - demo) * 300})`} opacity={demo}>
          <Card x={540} y={610} w={390} h={420} accent={K.pink} />
          <clipPath id="swc">
            <rect x={SX} y={SY} width={SW} height={SH} rx={20} />
          </clipPath>
          <g clipPath="url(#swc)">
            <Checker x={SX} y={SY} w={SW} h={SH} />
            <rect x={SX} y={SY} width={edge - SX} height={SH} fill="#F6CDB2" opacity={0.82} />
            <rect x={edge - 8} y={SY} width={16} height={SH} fill={K.white} opacity={sw > 0 && sw < 1 ? 0.9 : 0} />
          </g>
          <text x={SX + 20} y={SY + SH + 45} fontFamily={SANS} fontWeight={800} fontSize={22} fill={K.ink2}>
            SEBELUM
          </text>
          <text x={SX + SW - 20} y={SY + SH + 45} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.pink} opacity={sw}>
            LEBIH RATA
          </text>
        </g>
        <Pill t={t} t0={EV.produk} x={300} y={1120} text="PRODUK COMPLEXION" bg={K.purple} size={24} />
        <Pill t={t} t0={EV.ringan2} x={300} y={1200} text="TEKSTUR RINGAN" bg={K.teal} size={24} />
        <Pill t={t} t0={EV.warna} x={735} y={1095} text="WARNA KULIT RATA" bg={K.pink} size={22} />
        <text x={735} y={1180} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={18} fill={K.ink2} opacity={demo * 0.85}>
          *ilustrasi, bukan kemasan asli
        </text>
      </Stage2>
      <div style={{ position: "absolute", left: 72, right: 140, top: 280 }}>
        <div
          style={{
            display: "inline-block", fontFamily: SANS, fontWeight: 900, fontSize: 26, letterSpacing: 4, color: K.white, background: K.pink,
            padding: "8px 20px", borderRadius: 30, border: `4px solid ${K.ink}`, boxShadow: `0 6px 0 ${K.ink}`,
            transform: `scale(${spr(t, ST.produk, 12, 180)})`, transformOrigin: "left center",
          }}
        >
          CONTOHNYA
        </div>
        <div style={{ overflow: "hidden", marginTop: 8 }}>
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 700, fontSize: 88, color: K.pink, transform: `translateY(${(1 - nm(0)) * 110}%)` }}>
            Skintific
          </div>
        </div>
        <div style={{ overflow: "hidden" }}>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 50, lineHeight: 1.1, color: K.ink, transform: `translateY(${(1 - nm(0.15)) * 110}%)` }}>
            Daily Filter Perfect Skin Tint
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ================================================================== 10. CARA PAKAI
export const Cara: React.FC<P> = ({ t }) => {
  const FX = 470, FY = 930, FS = 0.74;
  const dots = ip(t, [EV.sedikit + 0.35, EV.sedikit + 1.0], [0, 1]);
  const blend = ip(t, [EV.ratakan + 0.1, EV.perlahan + 0.7], [0, 1], E.io);
  const fix = ip(t, [EV.coverage, EV.coverage + 0.5], [0, 1]);
  const step = t < EV.ratakan - 0.1 ? 0 : t < EV.tambahkan - 0.1 ? 1 : 2;
  let press = 0;
  const pa = t - EV.sedikit;
  if (pa > 0 && pa < 0.3) press = Math.sin((pa / 0.3) * Math.PI);
  const spOn = t > EV.ratakan - 0.1 && t < EV.perlahan + 0.8;
  const spt = (t - EV.ratakan) * Math.PI * 2 * 0.75;
  const spx = FX + Math.cos(spt) * 90 * FS;
  const spy = FY + Math.sin(spt) * 120 * FS + 30;
  const targets = [[-52, 70], [20, 190]];
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={FX} cy={FY} r={300} fill={K.white} opacity={0.6} />
        <g transform={`translate(${FX} ${FY}) scale(${FS})`}>
          <Face2 t={t} look={{ spots: 1 - fix * 0.5, dots, blend, even: blend * 0.55 + fix * 0.4 }} />
        </g>
        {/* botol kecil */}
        <g transform={`translate(820 ${700}) rotate(-15) scale(0.62)`} opacity={ip(t, [ST.cara, ST.cara + 0.3], [0, 1])}>
          <g transform="translate(0 0)">
            <rect x={-60} y={-50} width={120} height={180} rx={30} fill="#FFD8E6" stroke={K.ink} strokeWidth={6} />
            <rect x={-20} y={-86} width={40} height={38} rx={8} fill={K.white} stroke={K.ink} strokeWidth={5} />
            <g transform={`translate(0 ${press * 20})`}>
              <rect x={-40} y={-128} width={70} height={30} rx={10} fill={K.ink} />
              <rect x={-80} y={-122} width={44} height={14} rx={7} fill={K.ink} />
            </g>
          </g>
        </g>
        {(() => {
          const a = ip(t, [EV.sedikit + 0.05, EV.sedikit + 0.35], [0, 1], E.in);
          if (a <= 0 || a >= 1) return null;
          return <ellipse cx={760 + (FX - 760) * a} cy={640 + (FY - 640) * a - Math.sin(a * Math.PI) * 120} rx={14} ry={11} fill="#F2C6A6" stroke={K.ink} strokeWidth={3} />;
        })()}
        <Pill t={t} t0={EV.sedikit + 0.2} x={800} y={850} text="1 TETES" bg={K.yellow} fg={K.ink} size={24} />
        {/* jejak blend spons */}
        {spOn
          ? Array.from({ length: 16 }, (_, k) => {
              const tk = t - k * 0.035;
              if (tk < EV.ratakan - 0.1) return null;
              const a2 = (tk - EV.ratakan) * Math.PI * 2 * 0.75;
              return <circle key={k} cx={FX + Math.cos(a2) * 90 * FS} cy={FY + Math.sin(a2) * 120 * FS + 30} r={34 - k} fill="#F6CDB2" opacity={0.4 * (1 - k / 16)} />;
            })
          : null}
        {Array.from({ length: 6 }, (_, k) => {
          const b = t - (EV.ratakan + 0.1 + k * 0.22);
          if (b < 0 || b > 0.35) return null;
          const a2 = (EV.ratakan + 0.1 + k * 0.22 - EV.ratakan) * Math.PI * 2 * 0.75;
          const q = b / 0.35;
          return <circle key={`q${k}`} cx={FX + Math.cos(a2) * 90 * FS} cy={FY + Math.sin(a2) * 120 * FS + 30} r={40 + q * 50} fill="none" stroke={K.pink} strokeWidth={5 * (1 - q)} opacity={1 - q} />;
        })}
        {/* sponge */}
        {spOn ? (
          <g transform={`translate(${spx} ${spy}) rotate(${Math.sin(spt * 2) * 15}) scale(${1 - 0.12 * Math.abs(Math.sin(spt * 4))}, ${1 + 0.1 * Math.abs(Math.sin(spt * 4))})`}>
            <path d="M0 -70 Q50 -20 40 30 Q30 70 0 70 Q-30 70 -40 30 Q-50 -20 0 -70 Z" fill="#FF7AA8" stroke={K.ink} strokeWidth={5} />
            <ellipse cx={-12} cy={-20} rx={8} ry={16} fill="#fff" opacity={0.5} />
          </g>
        ) : null}
        {/* area target coverage ekstra */}
        {targets.map(([x, y], i) => {
          const s = spr(t, EV.bagian + i * 0.15, 10, 200);
          if (s <= 0.01) return null;
          const cx = FX + x * FS, cy = FY + y * FS;
          return (
            <g key={i} transform={`translate(${cx} ${cy}) scale(${s})`}>
              <circle r={38 + Math.sin(t * 6) * 3} fill="none" stroke={K.pink} strokeWidth={5} strokeDasharray="10 7" transform={`rotate(${t * 60})`} />
              <line x1={-52} y1={0} x2={-40} y2={0} stroke={K.pink} strokeWidth={5} />
              <line x1={40} y1={0} x2={52} y2={0} stroke={K.pink} strokeWidth={5} />
              {fix > 0 ? <circle r={20 * fix} fill="#F6CDB2" opacity={0.9} /> : null}
            </g>
          );
        })}
        <Pill t={t} t0={EV.coverage + 0.1} x={800} y={1010} text="CUKUP DI SINI" bg={K.pink} size={24} />
        {/* pelacak langkah */}
        {[
          { x: 165, l: "1 SEDIKIT" },
          { x: 400, l: "2 RATAKAN" },
          { x: 735, l: "3 TAMBAH DI AREA" },
        ].map((s, i) => {
          const on = i === step;
          const p = spr(t, ST.cara + 0.05 + i * 0.08, 12, 180);
          const w = s.l.length * 24 * 0.74 + 40;
          return (
            <g key={i} transform={`translate(${s.x} 1225) scale(${p * (on ? 1.06 : 0.94)})`}>
              <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={K.ink} transform="translate(0 5)" />
              <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={on ? K.orange : K.white} stroke={K.ink} strokeWidth={4} />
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
      <Title2 t={t} t0={ST.cara - 0.1} kicker="CARA PAKAI" color={K.orange} lines={[["Sedikit", "dulu,"], [{ i: "baru tambah" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 12. CTA: tim natural vs tim full coverage
export const Cta: React.FC<P> = ({ t }) => {
  const a = spr(t, EV.sekarang + 0.3, 12, 160);
  const b = spr(t, EV.sekarang + 0.45, 12, 160);
  const ha = spr(t, EV.natural, 7, 260);
  const hb = spr(t, EV.full, 7, 260);
  const vs = spr(t, EV.atau - 0.05, 8, 260);
  const cards = [
    { x: 90, s: a, h: ha, bg: K.mint, c: K.teal, l1: "TIM", l2: ["NATURAL"], look: { dewy: 1 }, band: K.teal },
    { x: 530, s: b, h: hb, bg: K.pink2, c: K.pink, l1: "TIM", l2: ["FULL", "COVERAGE"], look: { glam: 1, even: 1 }, band: K.pink },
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
              <g transform={`translate(${c.x + 200} 790) scale(0.42)`}>
                <Face2 t={t + i} look={{ ...c.look, band: c.band }} />
              </g>
              <text x={c.x + 200} y={985} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} fill={K.ink2}>
                {c.l1}
              </text>
              {c.l2.map((l, j) => (
                <text key={j} x={c.x + 200} y={1035 + j * 48} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={c.l2.length > 1 ? 44 : 52} fill={c.c} stroke={K.ink} strokeWidth={2}>
                  {l}
                </text>
              ))}
              {c.h > 0.01 ? <Burst t={t} t0={i ? EV.full : EV.natural} x={c.x + 200} y={700} c={c.c} /> : null}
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
        {/* polling: dua tim saling dorong (tanpa angka, hanya ilustrasi) */}
        {(() => {
          const pb = spr(t, EV.atau + 0.25, 12, 170);
          if (pb <= 0.01) return null;
          const sh = 0.5 + 0.09 * Math.sin((t - EV.atau) * 2.4) + 0.04 * Math.sin((t - EV.atau) * 5.3);
          const L = 90, W = 840, mid = L + W * sh;
          return (
            <g transform={`translate(0 ${(1 - pb) * 80})`} opacity={pb}>
              <rect x={L} y={1158} width={W} height={34} rx={17} fill={K.ink} transform="translate(0 5)" />
              <clipPath id="pollc">
                <rect x={L} y={1158} width={W} height={34} rx={17} />
              </clipPath>
              <g clipPath="url(#pollc)">
                <rect x={L} y={1158} width={mid - L} height={34} fill={K.teal} />
                <rect x={mid} y={1158} width={L + W - mid} height={34} fill={K.pink} />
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
          const cb = spr(t, EV.coverage2 + 0.5, 9, 220);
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
        <Burst t={t} t0={EV.coverage2 + 0.35} x={510} y={880} n={14} r={260} c={K.yellow} />
        <Burst t={t} t0={EV.coverage2 + 0.45} x={510} y={880} n={10} r={160} c={K.teal} />
        <Pill
          t={t}
          t0={EV.coverage2 + 0.35}
          x={480}
          y={1250}
          text="KOMEN & SIMPAN VIDEO INI"
          bg={K.yellow}
          fg={K.ink}
          size={28}
          icon={<path d="M-12 -16 L12 -16 L12 18 L0 9 L-12 18 Z" fill={K.ink} />}
        />
      </Stage2>
      <Title2 t={t} t0={ST.cta - 0.1} kicker="AKU PENASARAN" color={K.pink} lines={[["Kamu", "tim", "yang"], [{ i: "mana?" }]]} />
    </AbsoluteFill>
  );
};
