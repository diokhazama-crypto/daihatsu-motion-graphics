// Rambut rontok — adegan: hook (sikat penuh rambut + 3 slot terkunci sejak frame 0), ganti-ganti shampo, SALAH!, analogi tanaman, 3 penyebab
import React from "react";
import { AbsoluteFill } from "remotion";
import { Burst } from "../cakey2/scenesA";
import { Bottle, Brush, Card, E, EV, H, K, Pill, Plant, SANS, SERIF, ST, Scalp, Spark, Stage2, Strand, Title2, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const punch = Math.max(0, 1 - t / 0.35);
  const shake = punch * Math.sin(t * 80) * 14;
  const BX = 470, BY = 905;
  const no3 = ip(t, [EV.nomor, EV.nomor + 0.4], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={BX} cy={BY} r={300} fill={K.white} opacity={0.6} />
        <circle cx={BX} cy={BY} r={300} fill="none" stroke={H.aqua} strokeWidth={4} strokeDasharray="2 18" strokeLinecap="round" transform={`rotate(${t * 15} ${BX} ${BY})`} />
        <g transform={`translate(${BX + shake} ${BY - 30}) rotate(-20) scale(${0.7 * (1 + punch * 0.12)})`}>
          <Brush t={t} hair={1} />
        </g>
        {/* helai rontok berjatuhan terus */}
        {Array.from({ length: 14 }, (_, i) => {
          const sp = 0.35 + rnd(`hs${i}`) * 0.3;
          const ph = (t * sp + rnd(`hp${i}`)) % 1;
          const x = 200 + rnd(`hx${i}`) * 560 + Math.sin(ph * 5 + i) * 30;
          const y = 640 + ph * 620;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${ph * 220 * (i % 2 ? 1 : -1) + i * 40}) scale(0.55)`} opacity={Math.min(1, (1 - ph) * 3, ph * 8)}>
              <Strand len={150} curl={30} w={5} bulb />
            </g>
          );
        })}
        <Pill t={t} t0={EV.segenggam} x={775} y={720} text="SEGENGGAM!" bg={K.red} rot={6} size={30} />
        <Pill t={t} t0={EV.keramas} x={780} y={850} text="TIAP KERAMAS" bg={H.aqua} rot={-5} size={26} />
        <Burst t={t} t0={EV.segenggam} x={775} y={720} c={K.yellow} />
        <LockStrip t={t} no3={no3} />
      </Stage2>
      <Title2 t={t} t0={-2} size={0.86} kicker="KAMU JUGA?" color={H.aqua} hl={H.aqua2} lines={[["Rambut", "rontok"], [{ i: "segenggam?" }]]} />
    </AbsoluteFill>
  );
};

/** strip "3 penyebab" terkunci sejak frame 0; slot 3 disorot saat "nomor tiga paling sering nggak disadari" */
const LockStrip: React.FC<{ t: number; no3: number }> = ({ t, no3 }) => {
  const s = spr(t, -0.3, 13, 190);
  const Y = 1130;
  return (
    <g transform={`translate(0 ${(1 - s) * 160})`} opacity={Math.min(1, s * 2)}>
      <Card x={70} y={Y} w={880} h={120} r={30} fill={K.white} />
      <rect x={70} y={Y} width={880} height={120} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
      <clipPath id="hlockc">
        <rect x={70} y={Y} width={880} height={120} rx={30} />
      </clipPath>
      <g clipPath="url(#hlockc)">
        <rect x={220 + ((t * 0.7) % 1.4) * 1100} y={Y - 40} width={70} height={200} fill="#fff" opacity={0.55} transform="skewX(-20)" />
      </g>
      <text x={100} y={Y + 52} fontFamily={SANS} fontWeight={900} fontSize={28} letterSpacing={1} fill={H.aqua}>
        3 PENYEBAB
      </text>
      <text x={100} y={Y + 88} fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
        {no3 > 0.5 ? "no. 3 sering nggak disadari" : "tonton sampai no. 3"}
      </text>
      {[0, 1, 2].map((i) => {
        const x = 520 + i * 150;
        const p = spr(t, -0.2 + i * 0.09, 10, 240);
        const pulse = (Math.sin(t * 4.2 - i * 0.9) + 1) / 2;
        const hot = i === 2 ? no3 : 0;
        const wob = Math.sin(t * 5 + i * 1.3) * 4 + hot * Math.sin(t * 22) * 5;
        const col = hot > 0.5 ? K.red : H.aqua;
        return (
          <g key={i} transform={`translate(${x} ${Y + 60}) scale(${p * (1 + pulse * 0.04 + hot * 0.14)}) rotate(${wob})`}>
            <rect x={-70} y={-46} width={140} height={92} rx={28} fill="none" stroke={col} strokeWidth={10} opacity={0.12 + pulse * 0.28 + hot * 0.3} />
            <rect x={-62} y={-38} width={124} height={76} rx={22} fill={hot > 0.5 ? "#FFE3E8" : "#E9FBFD"} stroke={col} strokeWidth={4} strokeDasharray="10 7" />
            <text x={-24} y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={col}>
              {i + 1}
            </text>
            <text x={24} y={16} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={46} fill={col}>
              ?
            </text>
          </g>
        );
      })}
    </g>
  );
};

// ================================================================== 2. GANTI-GANTI SHAMPO
export const Ganti: React.FC<P> = ({ t }) => {
  const bots = [
    { c: H.aqua2, l: "SHAMPO A", cap: H.aqua },
    { c: K.pink2, l: "SHAMPO B", cap: K.pink },
    { c: K.lemon, l: "SHAMPO C", cap: K.yellow },
  ];
  const cnt = bots.filter((_, k) => t > EV.ganti - 0.1 + k * 0.28).length;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={500} cy={930} r={280} fill={K.white} opacity={0.6} />
        {bots.map((b, k) => {
          const t0 = EV.ganti - 0.1 + k * 0.28;
          const inP = spr(t, t0, 12, 260);
          const out = k < 2 ? ip(t, [t0 + 0.28, t0 + 0.42], [0, 1], E.in) : 0;
          if (inP <= 0.001 || out >= 1) return null;
          const x = 500 + (1 - inP) * 700 - out * 800;
          return (
            <g key={k} transform={`translate(${x} 930) rotate(${(1 - inP) * 30 - out * 30}) scale(1.15)`}>
              <Bottle c={b.c} label={b.l} cap={b.cap} />
            </g>
          );
        })}
        {/* panah putar */}
        <g transform={`translate(500 930) rotate(${t * 300})`} opacity={0.5}>
          <path d="M-300 0 A300 300 0 0 1 0 -300" fill="none" stroke={K.ink} strokeWidth={6} strokeDasharray="14 12" />
          <path d="M0 -300 L-24 -318 L-20 -286 Z" fill={K.ink} />
        </g>
        <g transform="translate(830 1120)" opacity={cnt ? 1 : 0}>
          <circle r={70} fill={K.ink} transform="translate(0 7)" />
          <circle r={70} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
          <text y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill={K.ink}>
            x{cnt}
          </text>
        </g>
      </Stage2>
      <Title2 t={t} t0={ST.ganti - 0.05} kicker="TERUS..." color={K.orange} lines={[["Ganti-ganti"], [{ i: "shampo?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH! (komik, dengan RGB split + kilat)
export const Salah: React.FC<P> = ({ t }) => {
  const t0 = EV.salah - 0.02;
  const a = Math.max(0, t - t0);
  const s = spr(t, t0, 9, 320, 1);
  const shake = Math.exp(-a * 7);
  const dx = Math.sin(a * 80) * 20 * shake;
  const dy = Math.cos(a * 66) * 12 * shake;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 46%, ${K.yellow}, ${K.orange} 70%)` }} />
      <Stage2>
        <g transform={`translate(540 880) rotate(${t * 25})`}>
          {Array.from({ length: 20 }, (_, i) => (
            <path key={i} d="M0 0 L-140 -1400 L140 -1400 Z" fill={i % 2 ? "#FFB020" : "#FFD25E"} transform={`rotate(${i * 18})`} />
          ))}
        </g>
        {Array.from({ length: 14 }, (_, r) =>
          Array.from({ length: 9 }, (_, c) => {
            const x = 60 + c * 120 + (r % 2) * 60;
            const y = 300 + r * 100;
            const d = Math.hypot(x - 540, y - 880) / 900;
            return <circle key={`${r}-${c}`} cx={x} cy={y} r={Math.max(0, 22 * d - 4)} fill={K.pink} opacity={0.35} />;
          }),
        )}
        <g transform={`translate(${540 + dx} ${880 + dy}) rotate(-7) scale(${2.3 - 1.3 * s})`}>
          <path d="M-430 -170 L-330 -200 L-250 -150 L-120 -210 L0 -160 L140 -215 L260 -150 L380 -200 L440 -110 L410 0 L450 110 L360 190 L230 150 L90 215 L-40 160 L-190 210 L-300 150 L-420 190 L-440 70 L-400 -30 Z" fill={K.white} stroke={K.ink} strokeWidth={12} strokeLinejoin="round" />
          {([["#FF2D6F", 1], ["#19D3FF", -1]] as [string, number][]).map(([c, d], k) => {
            const off = (16 * Math.exp(-a * 5) + 2.5) * d;
            return (
              <text key={k} x={off} y={70 - off * 0.3} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={190} fill={c} stroke={c} strokeWidth={10} letterSpacing={2} opacity={0.8}>
                SALAH!
              </text>
            );
          })}
          <text y={70} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={190} fill={K.pink} stroke={K.ink} strokeWidth={10} paintOrder="stroke" letterSpacing={2}>
            SALAH!
          </text>
        </g>
        {[[-1, 160, 520], [1, 900, 560], [-1, 170, 1240], [1, 880, 1230]].map(([dir, x, y], i) => {
          const p = spr(t, t0 + 0.12 + i * 0.06, 8, 240);
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${dir * 15 + p * 10}) scale(${p})`}>
              <circle r={56} fill={K.red} stroke={K.ink} strokeWidth={6} />
              <path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke={K.white} strokeWidth={12} strokeLinecap="round" />
            </g>
          );
        })}
        {/* sub-teks */}
        {(() => {
          const p = spr(t, t0 + 0.5, 11, 200);
          return (
            <g transform={`translate(540 1130) scale(${p}) rotate(-3)`} opacity={Math.min(1, p * 2)}>
              <rect x={-330} y={-44} width={660} height={88} rx={44} fill={K.ink} />
              <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={K.white}>
                masalahnya bukan di shampo
              </text>
            </g>
          );
        })()}
      </Stage2>
      <AbsoluteFill style={{ background: "#fff", opacity: ip(t, [t0, t0 + 0.03, t0 + 0.16], [0, 0.75, 0]) }} />
    </AbsoluteFill>
  );
};

// ================================================================== 4. ANALOGI: rambut = tanaman, tanah = kulit kepala
export const Analogi: React.FC<P> = ({ t }) => {
  const plant = spr(t, ST.analogi + 0.1, 12, 160);
  const crack = ip(t, [EV.bermasalah - 0.1, EV.bermasalah + 0.6], [0, 1]);
  const wilt = 0.55 + 0.45 * ip(t, [EV.bermasalah, EV.layu + 0.2], [0, 1], E.io);
  const bagIn = spr(t, EV.pupuk - 0.45, 12, 180);
  const bagOut = ip(t, [EV.tanahnya2 - 0.3, EV.tanahnya2 + 0.1], [0, 1], E.in);
  const pours = [0, 1, 2].map((k) => EV.pupuk + k * 0.3);
  const pourN = pours.filter((p) => t > p).length;
  const tilt = pours.reduce((m, p) => Math.max(m, Math.sin(Math.max(0, Math.min(1, (t - p + 0.05) / 0.3)) * Math.PI)), 0);
  const sc = spr(t, EV.tanahnya2 + 0.1, 12, 170);
  const arrow = ip(t, [EV.kulit0 - 0.2, EV.kulit0 + 0.3], [0, 1], E.io);
  const PX = 290, PY = 1010;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={PX} cy={PY - 90} r={250} fill={K.white} opacity={0.6} />
        <g transform={`translate(${PX} ${PY + (1 - plant) * 500}) scale(0.95)`}>
          <Plant t={t} wilt={wilt} crack={crack} />
        </g>
        {/* kantong pupuk */}
        {bagIn > 0.01 && bagOut < 1 ? (
          <g transform={`translate(${720 + (1 - bagIn) * 500 + bagOut * 600} 720) rotate(${-20 - tilt * 45}) scale(0.9)`}>
            <path d="M-90 -120 L90 -120 L110 130 L-110 130 Z" fill={K.ink} transform="translate(8 10)" />
            <path d="M-90 -120 L90 -120 L110 130 L-110 130 Z" fill="#9BD98B" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
            <path d="M-90 -120 Q0 -150 90 -120" fill="none" stroke={K.ink} strokeWidth={6} />
            <rect x={-64} y={-40} width={128} height={90} rx={14} fill={K.white} stroke={K.ink} strokeWidth={4} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.ink}>
              PUPUK
            </text>
          </g>
        ) : null}
        {/* butiran pupuk jatuh */}
        {pours.map((p, k) =>
          Array.from({ length: 7 }, (_, j) => {
            const a = ip(t, [p + j * 0.03, p + j * 0.03 + 0.5], [0, 1], E.in);
            if (a <= 0 || a >= 1) return null;
            const x = 640 + (PX + 30 - 640) * a + (j - 3) * 8;
            const y = 640 + (PY - 30 - 640) * a - Math.sin(a * Math.PI) * 120;
            return <circle key={`${k}-${j}`} cx={x} cy={y} r={7} fill="#4E8A3B" stroke={K.ink} strokeWidth={2} />;
          }),
        )}
        {pourN > 0 && bagOut < 1 ? (
          <g transform={`translate(${830 + bagOut * 400} 900)`}>
            <circle r={58} fill={K.ink} transform="translate(0 6)" />
            <circle r={58} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
            <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={42} fill={K.ink}>
              x{pourN}
            </text>
          </g>
        ) : null}
        <Pill t={t} t0={EV.layu} x={PX} y={1255} text="TETAP LAYU" bg={K.red} size={28} rot={-3} />
        {/* panel kulit kepala */}
        {sc > 0.01 ? (
          <g transform={`translate(760 ${960 + (1 - sc) * 400}) scale(${0.52 * sc})`} opacity={Math.min(1, sc * 2)}>
            <Scalp t={t} id="an" w={520} weak={0.6} fall={ip(t, [EV.kepala0, EV.kepala0 + 1.4], [0, 1])} />
          </g>
        ) : null}
        {arrow > 0 ? (
          <g opacity={arrow}>
            <path d={`M${PX + 120} ${PY - 40} Q560 ${PY + 80} ${560 + 70 * arrow} ${PY + 40}`} fill="none" stroke={K.ink} strokeWidth={7} strokeDasharray="16 12" strokeLinecap="round" />
            <path d={`M${630} ${PY + 40} l-26 -18 l4 34 z`} fill={K.ink} />
          </g>
        ) : null}
        <Pill t={t} t0={EV.tanahnya2 + 0.3} x={PX} y={PY + 150} text="TANAH" bg={K.orange} size={26} />
        <Pill t={t} t0={EV.kulit0} x={760} y={1150} text="= KULIT KEPALA" bg={H.aqua} size={28} rot={3} />
        <Burst t={t} t0={EV.kulit0} x={760} y={1150} c={H.aqua} />
        <text x={930} y={1220} textAnchor="end" fontFamily={SANS} fontWeight={500} fontSize={18} fill={K.ink2} opacity={plant * 0.85}>
          *ilustrasi/konsep
        </text>
      </Stage2>
      <Title2 t={t} t0={ST.analogi - 0.1} kicker="IBARATNYA" color={K.teal} hl={K.mint} lines={[["Rambut", "itu"], [{ i: "kayak tanaman" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. 3 PENYEBAB (slot terkunci -> terbuka)
const CauseArt: React.FC<{ i: number; a: number; t: number }> = ({ i, a, t }) => {
  if (i === 0)
    return (
      <g>
        <path d="M-40 -40 A42 42 0 1 0 6 18 A34 34 0 1 1 -40 -40 Z" fill={K.yellow} stroke={K.ink} strokeWidth={3} transform="translate(-40 6)" />
        {[0, 1, 2].map((k) => {
          const ph = (t * 0.8 + k / 3) % 1;
          return (
            <text key={k} x={-10 + k * 14 + ph * 10} y={-10 - ph * 40} fontFamily={SANS} fontWeight={900} fontSize={18 + k * 4} fill={K.ink} opacity={Math.sin(ph * Math.PI)}>
              z
            </text>
          );
        })}
        {/* kalender 2-3 bulan */}
        <g transform={`translate(55 15) scale(${ip(a, [0.15, 0.5], [0, 1], E.back)})`}>
          <rect x={-38} y={-34} width={76} height={72} rx={10} fill={K.white} stroke={K.ink} strokeWidth={3} />
          <rect x={-38} y={-34} width={76} height={20} rx={8} fill={K.red} stroke={K.ink} strokeWidth={3} />
          <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.ink}>
            2–3
          </text>
          <text y={32} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={13} fill={K.ink2}>
            BULAN
          </text>
        </g>
      </g>
    );
  if (i === 1)
    return (
      <g>
        <ellipse cx={0} cy={20} rx={92} ry={30} fill={K.white} stroke={K.ink} strokeWidth={3} />
        <ellipse cx={0} cy={16} rx={70} ry={20} fill="#F3F3F3" />
        <g transform={`translate(-30 6) scale(${ip(a, [0.05, 0.3], [0, 1], E.back)})`}>
          <ellipse rx={30} ry={22} fill={K.white} stroke={K.ink} strokeWidth={3} />
          <circle r={11} fill={K.yellow} />
        </g>
        <g transform={`translate(32 4) scale(${ip(a, [0.2, 0.45], [0, 1], E.back)}) rotate(-20)`}>
          <path d="M0 -26 Q26 -6 0 24 Q-26 -6 0 -26 Z" fill="#3FAF5F" stroke={K.ink} strokeWidth={3} />
          <path d="M0 -20 L0 18" stroke="#1E7A3B" strokeWidth={2} />
        </g>
        <g transform={`translate(60 -40) scale(${ip(a, [0.4, 0.65], [0, 1], E.back)})`}>
          <circle r={22} fill={K.red} stroke={K.ink} strokeWidth={3} />
          <text y={7} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={18} fill={K.white}>
            Fe
          </text>
        </g>
      </g>
    );
  return (
    <g>
      <rect x={-100} y={10} width={200} height={60} rx={10} fill="url(#kepi)" />
      {[-70, -35, 0, 35, 70].map((x, k) => (
        <path key={k} d={`M${x} 14 C${x + 8} -20 ${x - 8} -40 ${x + 4} -60`} fill="none" stroke={H.hair} strokeWidth={4} strokeLinecap="round" />
      ))}
      {[-55, 15, 60].map((x, k) => (
        <ellipse key={k} cx={x} cy={12} rx={18 * ip(a, [0.1 + k * 0.08, 0.35 + k * 0.08], [0, 1])} ry={6} fill={H.oil} opacity={0.85} />
      ))}
      {Array.from({ length: 6 }, (_, k) => {
        const ph = (t * 0.6 + k / 6) % 1;
        return <path key={k} transform={`translate(${-80 + k * 32} ${4 - ph * 40}) rotate(${k * 50 + ph * 90})`} d="M-7 -3 L2 -6 L8 1 L-1 5 Z" fill={H.flake} stroke="#B9A79E" strokeWidth={1.5} opacity={ip(a, [0.4, 0.6], [0, 1]) * (1 - ph)} />;
      })}
    </g>
  );
};

export const Sebab: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.open1, a: "Stres & kurang tidur", b: "rontok bisa muncul 2–3 bulan kemudian", c: K.lilac },
    { t0: EV.open2, a: "Kurang zat besi & protein", b: "dari makanan sehari-hari", c: K.mint },
    { t0: EV.open3, a: "Minyak & ketombe", b: "makin parah kalau shampo cuma di batang", c: K.lemon },
  ];
  const on = items.map((it) => ip(t, [it.t0 - 0.1, it.t0 + 0.4], [0, 1], E.io));
  const w = on.map((v, i) => v - (on[i + 1] ?? 0));
  const fz = w.reduce((x, y) => x + y, 0);
  const cy = fz > 0.001 ? w.reduce((acc, v, i) => acc + v * (600 + i * 210 + 95), 0) / fz : 905;
  const zs = 1 + 0.05 * fz;
  const lo = 585 - cy - (600 - cy) * zs;
  const hi = 1228 - cy - (1210 - cy) * zs;
  const ty = Math.min(hi, Math.max(lo, (905 - cy) * 0.45 * fz));
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${ty}) translate(510 ${cy}) scale(${zs}) translate(-510 ${-cy})`}>
          {items.map((it, i) => {
            const y = 600 + i * 210;
            const dim = Math.max(0, fz - w[i]);
            const pop = spr(t, ST.sebab - 0.1 + i * 0.1, 12, 170);
            const fl = ip(t, [it.t0 - 0.12, it.t0 + 0.18], [0, 1], E.io);
            const sy = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
            const shown = fl >= 0.5;
            const a = Math.max(0, (t - it.t0) / 1.4);
            const act = shown && t < (items[i + 1]?.t0 ?? 99) - 0.2 ? 1 : 0;
            if (pop <= 0.001) return null;
            return (
              <g key={i} opacity={1 - dim * 0.5} transform={`translate(510 ${y + 95}) scale(${pop * (1 + act * 0.02)}, ${pop * Math.max(0.02, sy)}) translate(-510 ${-(y + 95)})`}>
                <Card x={90} y={y} w={840} h={190} r={32} fill={shown ? K.white : "#E9FBFD"} />
                {shown ? (
                  <>
                    <rect x={90} y={y} width={840} height={190} rx={32} fill="none" stroke={K.ink} strokeWidth={act ? 5 : 0} />
                    <rect x={115} y={y + 22} width={220} height={146} rx={24} fill={it.c} />
                    <g transform={`translate(225 ${y + 95})`}>
                      <CauseArt i={i} a={a} t={t} />
                    </g>
                    <circle cx={115} cy={y + 22} r={30} fill={K.ink} />
                    <text x={115} y={y + 34} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.white}>
                      {i + 1}
                    </text>
                    <text x={365} y={y + 88} fontFamily={SANS} fontWeight={900} fontSize={38} fill={K.ink}>
                      {it.a}
                    </text>
                    <text x={365} y={y + 130} fontFamily={SANS} fontWeight={600} fontSize={24} fill={K.ink2}>
                      {it.b}
                    </text>
                    <clipPath id={`hsebc${i}`}>
                      <rect x={90} y={y} width={840} height={190} rx={32} />
                    </clipPath>
                    <g clipPath={`url(#hsebc${i})`}>
                      <g transform={`translate(${ip(t, [it.t0 + 0.12, it.t0 + 0.7], [-300, 1150], E.io)} ${y}) skewX(-22)`}>
                        <rect x={0} y={-20} width={90} height={240} fill="#fff" opacity={0.6} />
                        <rect x={110} y={-20} width={26} height={240} fill="#fff" opacity={0.45} />
                      </g>
                    </g>
                  </>
                ) : (
                  <>
                    <circle cx={170} cy={y + 95} r={44} fill={K.white} stroke={H.aqua} strokeWidth={5} strokeDasharray="10 8" />
                    <text x={170} y={y + 112} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={H.aqua}>
                      {i + 1}
                    </text>
                    <rect x={250} y={y + 70} width={420} height={26} rx={13} fill={H.aqua2} />
                    <rect x={250} y={y + 110} width={280} height={18} rx={9} fill={H.aqua2} opacity={0.7} />
                    <text x={850} y={y + 115} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={64} fill={H.aqua}>
                      ?
                    </text>
                  </>
                )}
              </g>
            );
          })}
          {items.map((it, i) => (
            <React.Fragment key={i}>
              <Burst t={t} t0={it.t0 + 0.15} x={115} y={600 + i * 210 + 22} n={i === 2 ? 12 : 8} r={i === 2 ? 130 : 90} c={i === 2 ? K.yellow : H.aqua} />
              {i === 2 ? <Burst t={t} t0={it.t0 + 0.25} x={850} y={600 + i * 210 + 95} n={10} r={120} c={K.yellow} /> : null}
            </React.Fragment>
          ))}
          {/* label "sering nggak disadari" di kartu 3 */}
          {(() => {
            const p = spr(t, EV.open3 + 0.5, 10, 200);
            if (p <= 0.01) return null;
            return (
              <g transform={`translate(690 1010) scale(${p}) rotate(4)`}>
                <rect x={-195} y={-24} width={390} height={48} rx={24} fill={K.red} stroke={K.ink} strokeWidth={4} />
                <text y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.white}>
                  SERING NGGAK DISADARI
                </text>
              </g>
            );
          })()}
        </g>
      </Stage2>
      <Title2 t={t} t0={ST.sebab - 0.2} kicker="3 PENYEBAB RONTOK" color={H.aqua} hl={H.aqua2} lines={[["Kenapa", "bisa"], [{ i: "rontok?" }]]} />
    </AbsoluteFill>
  );
};

export { Spark };
