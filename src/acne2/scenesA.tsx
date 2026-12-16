// Jerawat v2 (gaya infografis) — hook, dipencet, SALAH!, akibat (penampang kulit berlabel + garis waktu), 3 penyebab
import React from "react";
import { AbsoluteFill } from "remotion";
import { CauseArt } from "../acne/scenesA";
import { A, AcneFace, Brackets, Callout, E, EV, Finger, HEAD, I, Lock, MONO, Measure, Pinch, SCard, ST, SkinSlice, Stage2, Tag, TitleI, ip, spr } from "./kit";

type P = { t: number };

const Spark4: React.FC<{ x: number; y: number; t: number; t0: number; c?: string; n?: number; r?: number }> = ({ x, y, t, t0, c = I.red, n = 10, r = 120 }) => {
  const a = t - t0;
  if (a < 0 || a > 0.7) return null;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const ang = (i / n) * Math.PI * 2 + 0.3;
        const d = r * 0.4 + (a / 0.7) * r;
        return <rect key={i} x={x + Math.cos(ang) * d - 6} y={y + Math.sin(ang) * d - 6} width={12} height={12} fill={i % 2 ? c : I.yel} stroke={I.ink} strokeWidth={2} opacity={1 - a / 0.7} transform={`rotate(${a * 300} ${x + Math.cos(ang) * d} ${y + Math.sin(ang) * d})`} />;
      })}
    </g>
  );
};

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const punch = Math.max(0, 1 - t / 0.35);
  const shake = punch * Math.sin(t * 80) * 14;
  const FX = 520, FY = 915, FS = 0.68;
  const px = FX + 78 * FS, py = FY + 44 * FS;
  const no3 = ip(t, [EV.ketiga, EV.ketiga + 0.4], [0, 1], E.io);
  const slash = ip(t, [EV.jorok - 0.05, EV.jorok + 0.2], [0, 1], E.out);
  const br = ip(t, [-0.5, 0.2], [0.3, 1], E.out);
  const sweep = (t * 0.8) % 1;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(${FX + shake} ${FY}) scale(${FS * (1 + punch * 0.12)})`}>
          <AcneFace t={t} />
        </g>
        <Brackets x={290} y={690} w={460} h={440} p={br} c={I.ink} />
        {/* garis pindai di dalam bingkai */}
        <g opacity={0.5}>
          <rect x={290} y={690 + sweep * 440 - 3} width={460} height={6} fill={I.red} />
        </g>
        {/* bidik di jerawat besar */}
        <g transform={`translate(${px} ${py}) rotate(${t * 45})`}>
          <rect x={-46} y={-46} width={92} height={92} fill="none" stroke={I.red} strokeWidth={5} strokeDasharray="22 14" />
        </g>
        <Callout t={t} t0={-0.4} from={[px + 34, py - 34]} to={[690, 770]} text="JERAWAT" sub="meradang" color={I.red} n="!" dur={0.35} />
        {/* jorok? -> dicoret -> bukan */}
        <Tag t={t} t0={EV.bukan - 0.2} x={185} y={760} text="KAMU JOROK?" bg="#8C93A6" size={22} rot={-4} />
        {slash > 0 ? <line x1={60} y1={782} x2={60 + 250 * slash} y2={738} stroke={I.red} strokeWidth={9} /> : null}
        <Tag t={t} t0={EV.jorok + 0.05} x={160} y={880} text="BUKAN." bg={I.teal} size={40} rot={3} />
        <Spark4 x={160} y={880} t={t} t0={EV.jorok + 0.05} c={I.teal} n={8} r={110} />
        {/* strip 3 penyebab */}
        <LockStrip t={t} no3={no3} />
      </Stage2>
      <TitleI t={t} t0={-2} no="00" kicker="TENANG DULU" size={0.9} lines={[["Jerawat", "balik"], [{ i: "lagi?" }]]} />
    </AbsoluteFill>
  );
};

const LockStrip: React.FC<{ t: number; no3: number }> = ({ t, no3 }) => {
  const s = spr(t, -0.3, 13, 190);
  const Y = 1138;
  return (
    <g transform={`translate(0 ${(1 - s) * 160})`} opacity={Math.min(1, s * 2)}>
      <SCard x={70} y={Y} w={880} h={112} />
      <clipPath id="a2lock">
        <rect x={70} y={Y} width={880} height={112} />
      </clipPath>
      <g clipPath="url(#a2lock)">
        <rect x={220 + ((t * 0.7) % 1.4) * 1100} y={Y - 40} width={60} height={200} fill="#fff" opacity={0.7} transform="skewX(-20)" />
      </g>
      <text x={96} y={Y + 46} fontFamily={MONO} fontWeight={700} fontSize={28} fill={I.red}>
        3 PENYEBAB
      </text>
      <text x={96} y={Y + 84} fontFamily={MONO} fontWeight={500} fontSize={20} fill={I.ink2}>
        {no3 > 0.5 ? "no. 3 bikin kaget" : "tonton sampai no. 3"}
      </text>
      {[0, 1, 2].map((i) => {
        const x = 480 + i * 150;
        const p = spr(t, -0.2 + i * 0.09, 10, 240);
        const pulse = (Math.sin(t * 4.2 - i * 0.9) + 1) / 2;
        const hot = i === 2 ? no3 : 0;
        const col = hot > 0.5 ? I.red : I.ink;
        const jit = hot * Math.sin(t * 24) * 4;
        return (
          <g key={i} transform={`translate(${x + jit} ${Y + 56}) scale(${p * (1 + hot * 0.12)})`}>
            <rect x={-60} y={-36} width={120} height={72} fill={hot > 0.5 ? "#FFE3E8" : "#fff"} stroke={col} strokeWidth={4} strokeDasharray="12 8" />
            <rect x={-68} y={-44} width={136} height={88} fill="none" stroke={col} strokeWidth={3} opacity={0.15 + pulse * 0.3 + hot * 0.3} />
            <text x={-24} y={12} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={36} fill={col}>
              {i + 1}
            </text>
            <g transform="translate(26 -4)">
              <Lock c={col} s={0.55} />
            </g>
          </g>
        );
      })}
    </g>
  );
};

// ================================================================== 2. LANGSUNG DIPENCET
export const Pencet: React.FC<P> = ({ t }) => {
  const FX = 540, FY = 930, FS = 0.98;
  const px = FX + 78 * FS, py = FY + 44 * FS;
  const squeeze = ip(t, [EV.terus - 0.05, EV.pencet - 0.05], [260, 46], E.in);
  const after = ip(t, [EV.pencet - 0.05, EV.pencet + 0.5], [0, 1], E.out);
  const lift = ip(t, [EV.pencet + 0.25, EV.pencet + 0.7], [0, 1], E.io);
  const gap = squeeze + lift * 160;
  const enter = spr(t, EV.terus - 0.15, 12, 150);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(${FX} ${FY}) scale(${FS})`}>
          <AcneFace t={t} big={1 - after * 0.35} bigHead={1 - after} />
        </g>
        <Brackets x={250} y={640} w={580} h={600} p={ip(t, [ST.pencet, ST.pencet + 0.3], [0.4, 1], E.out)} />
        {after > 0 ? (
          <g transform={`translate(${px} ${py})`}>
            <rect x={-(40 + after * 100)} y={-(40 + after * 100)} width={(40 + after * 100) * 2} height={(40 + after * 100) * 2} fill={A.red} opacity={0.2} />
            <rect x={-(24 + after * 50)} y={-(24 + after * 50)} width={(24 + after * 50) * 2} height={(24 + after * 50) * 2} fill={A.red} opacity={0.3} />
          </g>
        ) : null}
        <g transform={`translate(${px} ${py + 8 + (1 - enter) * 420})`}>
          <Pinch gap={gap} />
        </g>
        <Spark4 x={px} y={py} t={t} t0={EV.pencet + 0.02} c={I.red} n={10} r={130} />
        <Tag t={t} t0={EV.pencet - 0.1} x={235} y={700} text="DIPENCET!" bg={I.red} size={30} rot={-5} />
        <Callout t={t} t0={EV.pencet + 0.1} from={[px + 30, py + 30]} to={[840, 1160]} text="RADANG ↑" sub="risiko bekas ↑" color={I.red} side="l" dur={0.4} />
      </Stage2>
      <TitleI t={t} t0={ST.pencet - 0.05} no="01" kicker="KEBIASAAN" color={I.coral} lines={[["Langsung"], [{ i: "dipencet?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH! (stempel peringatan)
export const Salah: React.FC<P> = ({ t }) => {
  const t0 = EV.salah - 0.02;
  const a = Math.max(0, t - t0);
  const s = spr(t, t0, 9, 320, 1);
  const shake = Math.exp(-a * 7);
  const dx = Math.sin(a * 80) * 20 * shake;
  const dy = Math.cos(a * 66) * 12 * shake;
  const tape = (y: number, dir: number) => (
    <g transform={`translate(0 ${y})`}>
      <clipPath id={`tape${y}`}>
        <rect x={0} y={0} width={1080} height={96} />
      </clipPath>
      <g clipPath={`url(#tape${y})`}>
        <rect width={1080} height={96} fill={I.yel} />
        {Array.from({ length: 22 }, (_, i) => (
          <path key={i} d={`M${i * 90 - 120 + ((t * 90 * dir) % 90)} 96 L${i * 90 - 30 + ((t * 90 * dir) % 90)} 0 L${i * 90 + 15 + ((t * 90 * dir) % 90)} 0 L${i * 90 - 75 + ((t * 90 * dir) % 90)} 96 Z`} fill={I.ink} />
        ))}
      </g>
      <rect width={1080} height={96} fill="none" stroke={I.ink} strokeWidth={5} />
    </g>
  );
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "#FFF3F0" }} />
      <Stage2>
        {Array.from({ length: 20 }, (_, i) => (
          <line key={i} x1={0} y1={i * 100 + 20} x2={1080} y2={i * 100 + 20} stroke={I.coral} strokeWidth={2} opacity={0.35} />
        ))}
        {tape(560, 1)}
        {tape(1260, -1)}
        <g transform={`translate(${540 + dx} ${900 + dy}) rotate(-6) scale(${2.2 - 1.2 * s})`}>
          <rect x={-420 + 14} y={-170 + 14} width={840} height={340} fill={I.ink} />
          <rect x={-420} y={-170} width={840} height={340} fill="#fff" stroke={I.red} strokeWidth={14} />
          <rect x={-398} y={-148} width={796} height={296} fill="none" stroke={I.red} strokeWidth={4} />
          {([["#FF2D6F", 1], ["#19D3FF", -1]] as [string, number][]).map(([c, d], k) => {
            const off = (16 * Math.exp(-a * 5) + 2.5) * d;
            return (
              <text key={k} x={off} y={64 - off * 0.3} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={220} fill={c} opacity={0.8}>
                SALAH!
              </text>
            );
          })}
          <text y={64} textAnchor="middle" fontFamily={HEAD} fontWeight={900} fontSize={220} fill={I.red}>
            SALAH!
          </text>
        </g>
        {(() => {
          const p = spr(t, t0 + 0.45, 11, 200);
          return (
            <g transform={`translate(540 1150) scale(${p})`} opacity={Math.min(1, p * 2)}>
              <rect x={-280 + 8} y={-34 + 8} width={560} height={68} fill={I.ink} />
              <rect x={-280} y={-34} width={560} height={68} fill={I.red} stroke={I.ink} strokeWidth={4} />
              <text y={11} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={32} fill="#fff">
                JANGAN DIPENCET!
              </text>
            </g>
          );
        })()}
      </Stage2>
      <AbsoluteFill style={{ background: "#fff", opacity: ip(t, [t0, t0 + 0.03, t0 + 0.16], [0, 0.75, 0]) }} />
    </AbsoluteFill>
  );
};

// ================================================================== 4. AKIBAT: penampang kulit berlabel + garis waktu
export const Akibat: React.FC<P> = ({ t }) => {
  const card = spr(t, ST.akibat + 0.05, 13, 150);
  const press = ip(t, [EV.dipencet - 0.1, EV.dipencet + 0.35], [0, 1], E.io);
  const infl = ip(t, [EV.dipencet + 0.1, EV.meradang + 0.7], [0, 1], E.io);
  const CX = 540, CY = 850, S = 0.92;
  const at = (sx: number, sy: number): [number, number] => [CX + sx * S, CY + sy * S];
  // garis waktu
  const TY = 1190, X0 = 150, X1 = 930;
  const prog = ip(t, [EV.dipencet, EV.bekas + 0.4], [0, 1]);
  const nodes = [
    { x: X0, l: "DIPENCET", t0: EV.dipencet },
    { x: (X0 + X1) / 2, l: "RADANG ↑", t0: EV.meradang },
    { x: X1, l: "BEKAS", t0: EV.bekas },
  ];
  const scar = ip(t, [EV.bekas - 0.05, EV.bekas + 0.5], [0, 1], E.out);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${(1 - card) * 500})`} opacity={card}>
          <g transform={`translate(${CX + 8} ${CY + 8}) scale(${S})`}>
            <rect x={-300} y={-250} width={600} height={500} fill={I.ink} />
          </g>
          <g transform={`translate(${CX} ${CY}) scale(${S})`}>
            <SkinSlice t={t} id="a2ak" w={600} rr={0} plug={1} inflame={infl} push={press} bact={infl} />
            {press > 0 && press < 1.01 ? (
              <g transform={`translate(0 ${-190 + press * 120})`}>
                <path d="M0 -90 L0 20 M-30 -14 L0 26 L30 -14" fill="none" stroke={I.red} strokeWidth={14} strokeLinecap="square" strokeLinejoin="miter" />
              </g>
            ) : null}
          </g>
          <text x={CX - 300 * S + 14} y={CY - 250 * S + 30} fontFamily={MONO} fontWeight={700} fontSize={18} fill={I.ink2}>
            FIG. 1 — PENAMPANG KULIT
          </text>
        </g>
        <Callout t={t} t0={ST.akibat + 0.35} from={at(-120, 118)} to={[60, 1050]} text="KELENJAR" sub="minyak" side="r" n="A" dur={0.4} />
        <Callout t={t} t0={EV.dipencet + 0.05} from={at(10, 40)} to={[780, 700]} text="SUMBATAN" sub="sebum + sel mati" side="r" n="B" color={I.ink} dur={0.4} />
        <Callout t={t} t0={EV.meradang} from={at(150, 90)} to={[800, 960]} text="RADANG" sub="makin meradang" side="r" n="C" color={I.red} dur={0.4} />
        {/* garis waktu */}
        <g opacity={card}>
          <line x1={X0} y1={TY} x2={X1} y2={TY} stroke={I.ink2} strokeWidth={5} strokeDasharray="4 10" />
          <line x1={X0} y1={TY} x2={X0 + (X1 - X0) * prog} y2={TY} stroke={I.red} strokeWidth={8} />
          {nodes.map((n, i) => {
            const on = spr(t, n.t0, 11, 200);
            return (
              <g key={i} transform={`translate(${n.x} ${TY})`}>
                <rect x={-20} y={-20} width={40} height={40} fill={t > n.t0 ? I.red : I.white} stroke={I.ink} strokeWidth={4} transform={`rotate(45) scale(${0.6 + 0.4 * on})`} />
                <text y={-34} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={22} fill={t > n.t0 ? I.red : I.ink2}>
                  {n.l}
                </text>
              </g>
            );
          })}
        </g>
        {/* petak kulit: bekas */}
        {(() => {
          const p = spr(t, EV.bekas - 0.1, 11, 170);
          if (p <= 0.01) return null;
          return (
            <g transform={`translate(${X1 - 190} 1100) scale(${p})`}>
              <rect x={4} y={4} width={120} height={80} fill={I.ink} />
              <rect width={120} height={80} fill="#FFDCC6" stroke={I.ink} strokeWidth={3} />
              <circle cx={50} cy={38} r={22} fill={A.scar} opacity={0.5 * scar} />
              <circle cx={50} cy={38} r={12} fill="#9B4B49" opacity={0.65 * scar} />
              <circle cx={92} cy={56} r={8} fill={A.scar} opacity={0.5 * scar} />
            </g>
          );
        })()}
      </Stage2>
      <TitleI t={t} t0={ST.akibat - 0.1} no="02" kicker="AKIBATNYA" lines={[["Makin"], [{ i: "meradang" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. 3 PENYEBAB (data cards, terkunci -> terbuka)
export const Sebab: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.open1, a: "Pori mampet", b: "minyak + sel kulit mati numpuk", c: "#FFF3B8" },
    { t0: EV.open2, a: "Tangan di wajah", b: "kebanyakan nempel di muka", c: "#E4DCFF" },
    { t0: EV.open3, a: "Cuci muka kekencengan", b: "kulit malah makin berminyak", c: "#CFF7EC" },
  ];
  const on = items.map((it) => ip(t, [it.t0 - 0.1, it.t0 + 0.4], [0, 1], E.io));
  const w = on.map((v, i) => v - (on[i + 1] ?? 0));
  const fz = w.reduce((x, y) => x + y, 0);
  const cy = fz > 0.001 ? w.reduce((acc, v, i) => acc + v * (610 + i * 210 + 95), 0) / fz : 905;
  const zs = 1 + 0.05 * fz;
  const lo = 585 - cy - (610 - cy) * zs;
  const hi = 1228 - cy - (1220 - cy) * zs;
  const ty = Math.min(hi, Math.max(lo, (905 - cy) * 0.45 * fz));
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${ty}) translate(510 ${cy}) scale(${zs}) translate(-510 ${-cy})`}>
          {items.map((it, i) => {
            const y = 610 + i * 210;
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
                <SCard x={90} y={y} w={840} h={190} fill={shown ? I.white : "#EDE8DA"} sh={act ? 12 : 8} sw={act ? 5 : 3} />
                {shown ? (
                  <>
                    <rect x={118} y={y + 24} width={218} height={142} fill={it.c} stroke={I.ink} strokeWidth={3} />
                    <g transform={`translate(227 ${y + 95})`}>
                      <CauseArt i={i} a={a} t={t} />
                    </g>
                    <rect x={90} y={y} width={56} height={56} fill={I.ink} />
                    <text x={118} y={y + 40} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={34} fill="#fff">
                      {i + 1}
                    </text>
                    <text x={366} y={y + 92} fontFamily={HEAD} fontWeight={900} fontSize={i === 2 ? 33 : 40} fill={I.ink}>
                      {it.a}
                    </text>
                    <text x={366} y={y + 134} fontFamily={MONO} fontWeight={500} fontSize={21} fill={I.ink2}>
                      {it.b}
                    </text>
                    <clipPath id={`a2sebc${i}`}>
                      <rect x={90} y={y} width={840} height={190} />
                    </clipPath>
                    <g clipPath={`url(#a2sebc${i})`}>
                      <g transform={`translate(${ip(t, [it.t0 + 0.12, it.t0 + 0.7], [-300, 1150], E.io)} ${y}) skewX(-22)`}>
                        <rect x={0} y={-20} width={70} height={240} fill="#fff" opacity={0.7} />
                        <rect x={90} y={-20} width={18} height={240} fill="#fff" opacity={0.5} />
                      </g>
                    </g>
                  </>
                ) : (
                  <>
                    <rect x={90} y={y} width={56} height={56} fill={I.ink2} />
                    <text x={118} y={y + 40} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={34} fill="#fff">
                      {i + 1}
                    </text>
                    {Array.from({ length: 4 }, (_, k) => (
                      <rect key={k} x={200 + k * 120} y={y + 40} width={100} height={110} fill="none" stroke={I.gridM} strokeWidth={3} strokeDasharray="10 8" />
                    ))}
                    <rect x={200} y={y + 64} width={380} height={22} fill={I.gridM} />
                    <rect x={200} y={y + 104} width={250} height={16} fill={I.grid} />
                    <g transform={`translate(830 ${y + 98})`}>
                      <Lock c={I.ink2} s={1.5} />
                    </g>
                    <text x={830} y={y + 160} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={17} fill={I.ink2} letterSpacing={2}>
                      TERKUNCI
                    </text>
                  </>
                )}
              </g>
            );
          })}
          {items.map((it, i) => (
            <Spark4 key={i} x={118} y={610 + i * 210 + 28} t={t} t0={it.t0 + 0.15} c={i === 2 ? I.yel : I.coral} n={i === 2 ? 12 : 8} r={i === 2 ? 130 : 90} />
          ))}
          {(() => {
            const p = spr(t, EV.open3 + 0.5, 10, 200);
            if (p <= 0.01) return null;
            return (
              <g transform={`translate(790 1030) scale(${p}) rotate(3)`}>
                <rect x={-104} y={-24} width={208} height={48} fill={I.ink} transform="translate(5 5)" />
                <rect x={-104} y={-24} width={208} height={48} fill={I.red} stroke={I.ink} strokeWidth={3} />
                <text y={8} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={22} fill="#fff">
                  BIKIN KAGET!
                </text>
              </g>
            );
          })()}
        </g>
      </Stage2>
      <TitleI t={t} t0={ST.sebab - 0.2} no="03" kicker="3 PENYEBAB" lines={[["Kenapa", "balik"], [{ i: "lagi?" }]]} />
    </AbsoluteFill>
  );
};

export { Measure, Finger };
