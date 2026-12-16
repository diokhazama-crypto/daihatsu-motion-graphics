// Jerawat — adegan: hook (wajah berjerawat + 3 slot terkunci sejak frame 0), dipencet, SALAH!, akibat (radang+bekas), 3 penyebab
import React from "react";
import { AbsoluteFill } from "remotion";
import { Burst } from "../cakey2/scenesA";
import { A, AcneFace, Card, E, EV, Finger, K, Mini, Pill, Pimple, Pinch, SANS, SERIF, ST, SkinSlice, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const punch = Math.max(0, 1 - t / 0.35);
  const shake = punch * Math.sin(t * 80) * 14;
  const FX = 520, FY = 915, FS = 0.68;
  const no3 = ip(t, [EV.ketiga, EV.ketiga + 0.4], [0, 1], E.io);
  const slash = ip(t, [EV.jorok - 0.05, EV.jorok + 0.2], [0, 1], E.out);
  const ring = (t * 0.9) % 1;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={FX} cy={FY} r={300} fill={K.white} opacity={0.6} />
        <circle cx={FX} cy={FY} r={300} fill="none" stroke={A.coral} strokeWidth={4} strokeDasharray="2 18" strokeLinecap="round" transform={`rotate(${t * 15} ${FX} ${FY})`} />
        <g transform={`translate(${FX + shake} ${FY}) scale(${FS * (1 + punch * 0.12)})`}>
          <AcneFace t={t} />
        </g>
        {/* radar di jerawat besar */}
        <g transform={`translate(${FX + 78 * FS} ${FY + 44 * FS})`}>
          <circle r={50 + ring * 60} fill="none" stroke={A.red} strokeWidth={5 * (1 - ring)} opacity={1 - ring} />
          <circle r={62} fill="none" stroke={A.red} strokeWidth={4} strokeDasharray="10 9" transform={`rotate(${-t * 90})`} />
        </g>
        <Pill t={t} t0={-0.6} x={810} y={720} text="MERADANG!" bg={A.red} rot={6} size={28} />
        {/* "jorok?" dicoret lalu "BUKAN!" */}
        <g transform="translate(240 760) rotate(-5)">
          <Pill t={t} t0={EV.bukan - 0.2} x={0} y={0} text="KAMU JOROK?" bg="#9A8FA6" size={26} />
          {slash > 0 ? <line x1={-200} y1={20} x2={-200 + 400 * slash} y2={-20} stroke={A.red} strokeWidth={10} strokeLinecap="round" /> : null}
        </g>
        <Pill t={t} t0={EV.jorok + 0.05} x={780} y={900} text="BUKAN!" bg={A.mint} fg={K.ink} size={36} rot={-4} />
        <Burst t={t} t0={EV.jorok + 0.05} x={780} y={900} c={A.mint} />
        <LockStrip t={t} no3={no3} />
      </Stage2>
      <Title2 t={t} t0={-2} size={0.9} kicker="TENANG DULU" color={A.coral} hl={A.coral2} lines={[["Jerawat", "balik"], [{ i: "lagi?" }]]} />
    </AbsoluteFill>
  );
};

/** strip "3 penyebab" terkunci sejak frame 0; slot 3 menyala saat "yang ketiga bikin kamu kaget" */
const LockStrip: React.FC<{ t: number; no3: number }> = ({ t, no3 }) => {
  const s = spr(t, -0.3, 13, 190);
  const Y = 1130;
  return (
    <g transform={`translate(0 ${(1 - s) * 160})`} opacity={Math.min(1, s * 2)}>
      <Card x={70} y={Y} w={880} h={120} r={30} fill={K.white} />
      <rect x={70} y={Y} width={880} height={120} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
      <clipPath id="alockc">
        <rect x={70} y={Y} width={880} height={120} rx={30} />
      </clipPath>
      <g clipPath="url(#alockc)">
        <rect x={220 + ((t * 0.7) % 1.4) * 1100} y={Y - 40} width={70} height={200} fill="#fff" opacity={0.55} transform="skewX(-20)" />
      </g>
      <text x={100} y={Y + 52} fontFamily={SANS} fontWeight={900} fontSize={28} letterSpacing={1} fill={A.coral}>
        3 PENYEBAB
      </text>
      <text x={100} y={Y + 88} fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
        {no3 > 0.5 ? "no. 3 bikin kaget" : "tonton sampai no. 3"}
      </text>
      {[0, 1, 2].map((i) => {
        const x = 520 + i * 150;
        const p = spr(t, -0.2 + i * 0.09, 10, 240);
        const pulse = (Math.sin(t * 4.2 - i * 0.9) + 1) / 2;
        const hot = i === 2 ? no3 : 0;
        const wob = Math.sin(t * 5 + i * 1.3) * 4 + hot * Math.sin(t * 22) * 5;
        const col = hot > 0.5 ? K.red : A.coral;
        return (
          <g key={i} transform={`translate(${x} ${Y + 60}) scale(${p * (1 + pulse * 0.04 + hot * 0.14)}) rotate(${wob})`}>
            <rect x={-70} y={-46} width={140} height={92} rx={28} fill="none" stroke={col} strokeWidth={10} opacity={0.12 + pulse * 0.28 + hot * 0.3} />
            <rect x={-62} y={-38} width={124} height={76} rx={22} fill={hot > 0.5 ? "#FFE3E8" : "#FFF1EF"} stroke={col} strokeWidth={4} strokeDasharray="10 7" />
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

// ================================================================== 2. LANGSUNG DIPENCET
export const Pencet: React.FC<P> = ({ t }) => {
  const FX = 540, FY = 930, FS = 0.98;
  const px = FX + 78 * FS, py = FY + 44 * FS;
  const squeeze = ip(t, [EV.terus - 0.05, EV.pencet - 0.05], [260, 46], E.in);
  const after = ip(t, [EV.pencet - 0.05, EV.pencet + 0.5], [0, 1], E.out);
  const lift = ip(t, [EV.pencet + 0.25, EV.pencet + 0.7], [0, 1], E.io);
  const gap = squeeze + lift * 160;
  const enter = spr(t, EV.terus - 0.15, 12, 150);
  const rad = after;
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={FX} cy={FY} r={310} fill={K.white} opacity={0.6} />
        <g transform={`translate(${FX} ${FY}) scale(${FS})`}>
          <AcneFace t={t} big={1 - after * 0.35} bigHead={1 - after} />
        </g>
        {/* radang menyebar setelah dipencet */}
        {after > 0 ? (
          <g transform={`translate(${px} ${py})`}>
            <circle r={40 + rad * 110} fill={A.red} opacity={0.22 * (1 - rad * 0.3)} />
            <circle r={30 + rad * 60} fill={A.red} opacity={0.3} />
          </g>
        ) : null}
        <g transform={`translate(${px} ${py + 8 + (1 - enter) * 420})`}>
          <Pinch gap={gap} />
        </g>
        <Burst t={t} t0={EV.pencet + 0.02} x={px} y={py} n={10} r={130} c={A.red} />
        <Pill t={t} t0={EV.pencet - 0.1} x={250} y={760} text="DIPENCET!" bg={A.red} rot={-6} size={32} />
      </Stage2>
      <Title2 t={t} t0={ST.pencet - 0.05} kicker="TERUS..." color={K.orange} lines={[["Langsung"], [{ i: "dipencet?" }]]} />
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
                jangan dipencet!
              </text>
            </g>
          );
        })()}
      </Stage2>
      <AbsoluteFill style={{ background: "#fff", opacity: ip(t, [t0, t0 + 0.03, t0 + 0.16], [0, 0.75, 0]) }} />
    </AbsoluteFill>
  );
};



// ================================================================== 4. AKIBAT: radang + bekas
export const Akibat: React.FC<P> = ({ t }) => {
  const card = spr(t, ST.akibat + 0.05, 13, 150);
  const press = ip(t, [EV.dipencet - 0.1, EV.dipencet + 0.35], [0, 1], E.io);
  const infl = ip(t, [EV.dipencet + 0.1, EV.meradang + 0.7], [0, 1], E.io);
  const scar = ip(t, [EV.bekas - 0.05, EV.bekas + 0.5], [0, 1], E.out);
  const meter = infl;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(540 ${810 + (1 - card) * 500}) scale(0.8)`} opacity={card}>
          <SkinSlice t={t} id="ak" plug={1} inflame={infl} push={press} bact={infl} />
          {/* tekanan dari atas */}
          {press > 0 && press < 1.01 ? (
            <g transform={`translate(0 ${-180 + press * 110})`}>
              <path d="M0 -90 L0 20 M-28 -14 L0 24 L28 -14" fill="none" stroke={A.red} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" />
            </g>
          ) : null}
        </g>
        {/* meter radang */}
        <g transform={`translate(0 ${(1 - card) * 300})`} opacity={card}>
          <rect x={870} y={612} width={90} height={440} rx={45} fill={K.ink} transform="translate(0 8)" />
          <rect x={870} y={604} width={90} height={440} rx={45} fill={K.white} stroke={K.ink} strokeWidth={5} />
          <clipPath id="radc">
            <rect x={880} y={614} width={70} height={420} rx={35} />
          </clipPath>
          <g clipPath="url(#radc)">
            <rect x={880} y={614 + 420 * (1 - meter)} width={70} height={420} fill={A.red} />
          </g>
          <text x={915} y={1085} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={A.red}>
            RADANG
          </text>
        </g>
        <Pill t={t} t0={EV.meradang} x={330} y={1040} text="MAKIN MERADANG" bg={A.red} size={26} rot={-3} />
        {/* bekas */}
        {(() => {
          const p = spr(t, EV.bekas - 0.1, 11, 170);
          if (p <= 0.01) return null;
          return (
            <g transform={`translate(240 1160) scale(${p})`}>
              <circle r={64} fill="#FFDCC6" stroke={K.ink} strokeWidth={5} />
              <circle cx={10} cy={-4} r={30} fill={A.scar} opacity={0.5 * scar} />
              <circle cx={10} cy={-4} r={18} fill="#9B4B49" opacity={0.6 * scar} />
              <circle cx={-28} cy={24} r={11} fill={A.scar} opacity={0.45 * scar} />
            </g>
          );
        })()}
        <Pill t={t} t0={EV.bekas} x={640} y={1160} text="BEKAS NGGAK MAU PERGI" bg={A.scar} size={24} rot={2} />
      </Stage2>
      <Title2 t={t} t0={ST.akibat - 0.1} kicker="AKIBATNYA" color={A.red} hl={A.coral2} lines={[["Makin"], [{ i: "meradang" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. 3 PENYEBAB (slot terkunci -> terbuka)
export const CauseArt: React.FC<{ i: number; a: number; t: number }> = ({ i, a, t }) => {
  if (i === 0)
    return (
      <g>
        <rect x={-95} y={14} width={190} height={56} rx={10} fill="url(#kepi)" />
        <path d="M-26 14 L-22 -34 L22 -34 L26 14 Z" fill={A.sebum} stroke="#C9A02F" strokeWidth={3} opacity={ip(a, [0.05, 0.3], [0, 1])} />
        {[[-62, 36], [58, 36], [-4, 40]].map(([x, y], k) => (
          <ellipse key={k} cx={x} cy={y} rx={22} ry={14} fill={A.sebum} stroke="#C9A02F" strokeWidth={3} opacity={0.9} />
        ))}
        {Array.from({ length: 5 }, (_, k) => {
          const p = ip(a, [0.2 + k * 0.07, 0.45 + k * 0.07], [0, 1], E.back);
          return <path key={k} transform={`translate(${-14 + (k % 3) * 14} ${-24 + Math.floor(k / 3) * 12 - (1 - p) * 40}) rotate(${k * 50}) scale(${p})`} d="M-6 -3 L2 -6 L7 1 L-1 5 Z" fill="#F7F3EE" stroke="#B9A79E" strokeWidth={2} />;
        })}
      </g>
    );
  if (i === 1)
    return (
      <g>
        <g transform="translate(34 14)">
          <Mini r={50} />
        </g>
        <g transform={`translate(${-52 + ip(a, [0.05, 0.45], [-40, 52], E.io)} ${-4 + ip(a, [0.05, 0.45], [-40, 0], E.io)}) rotate(-50) scale(0.2)`}>
          <Finger />
        </g>
        {Array.from({ length: 6 }, (_, k) => {
          const ph = (t * 0.7 + k / 6) % 1;
          return <ellipse key={k} cx={-24 + k * 20} cy={-20 - ph * 30 + (k % 2) * 36} rx={7} ry={4} fill="#6E4FD6" opacity={ip(a, [0.4, 0.6], [0, 1]) * Math.sin(ph * Math.PI)} transform={`rotate(${k * 40})`} />;
        })}
      </g>
    );
  const sp = (t * 220) % 360;
  return (
    <g>
      <g transform="translate(-24 14)">
        <Mini r={50} />
      </g>
      <g transform={`translate(-24 14) rotate(${sp})`} opacity={ip(a, [0.05, 0.25], [0, 1])}>
        <path d="M-70 0 A70 70 0 0 1 0 -70" fill="none" stroke={A.red} strokeWidth={9} strokeLinecap="round" />
        <path d="M0 -70 l-20 -12 l2 26 z" fill={A.red} />
      </g>
      {[0, 1, 2].map((k) => {
        const ph = (t * 0.8 + k / 3) % 1;
        return <path key={k} transform={`translate(${72 + k * 8} ${40 - ph * 70}) scale(${ip(a, [0.3 + k * 0.1, 0.5 + k * 0.1], [0, 1])})`} d="M0 -14 Q10 0 10 6 A10 10 0 0 1 -10 6 Q-10 0 0 -14 Z" fill={A.sebum} stroke="#C9A02F" strokeWidth={2} opacity={Math.sin(ph * Math.PI)} />;
      })}
    </g>
  );
};

export const Sebab: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.open1, a: "Pori mampet", b: "minyak + sel kulit mati numpuk", c: K.lemon },
    { t0: EV.open2, a: "Tangan di wajah", b: "kebanyakan nempel di muka", c: K.lilac },
    { t0: EV.open3, a: "Cuci muka kekencengan", b: "kulit malah makin berminyak", c: A.mint2 },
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
                <Card x={90} y={y} w={840} h={190} r={32} fill={shown ? K.white : "#FFF1EF"} />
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
                    <text x={365} y={y + 88} fontFamily={SANS} fontWeight={900} fontSize={i === 2 ? 34 : 40} fill={K.ink}>
                      {it.a}
                    </text>
                    <text x={365} y={y + 130} fontFamily={SANS} fontWeight={600} fontSize={25} fill={K.ink2}>
                      {it.b}
                    </text>
                    <clipPath id={`asebc${i}`}>
                      <rect x={90} y={y} width={840} height={190} rx={32} />
                    </clipPath>
                    <g clipPath={`url(#asebc${i})`}>
                      <g transform={`translate(${ip(t, [it.t0 + 0.12, it.t0 + 0.7], [-300, 1150], E.io)} ${y}) skewX(-22)`}>
                        <rect x={0} y={-20} width={90} height={240} fill="#fff" opacity={0.6} />
                        <rect x={110} y={-20} width={26} height={240} fill="#fff" opacity={0.45} />
                      </g>
                    </g>
                  </>
                ) : (
                  <>
                    <circle cx={170} cy={y + 95} r={44} fill={K.white} stroke={A.coral} strokeWidth={5} strokeDasharray="10 8" />
                    <text x={170} y={y + 112} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={A.coral}>
                      {i + 1}
                    </text>
                    <rect x={250} y={y + 70} width={420} height={26} rx={13} fill={A.coral2} />
                    <rect x={250} y={y + 110} width={280} height={18} rx={9} fill={A.coral2} opacity={0.7} />
                    <text x={850} y={y + 115} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={64} fill={A.coral}>
                      ?
                    </text>
                  </>
                )}
              </g>
            );
          })}
          {items.map((it, i) => (
            <React.Fragment key={i}>
              <Burst t={t} t0={it.t0 + 0.15} x={115} y={600 + i * 210 + 22} n={i === 2 ? 12 : 8} r={i === 2 ? 130 : 90} c={i === 2 ? K.yellow : A.coral} />
              {i === 2 ? <Burst t={t} t0={it.t0 + 0.25} x={850} y={600 + i * 210 + 95} n={10} r={120} c={K.yellow} /> : null}
            </React.Fragment>
          ))}
          {(() => {
            const p = spr(t, EV.open3 + 0.5, 10, 200);
            if (p <= 0.01) return null;
            return (
              <g transform={`translate(790 1018) scale(${p}) rotate(4)`}>
                <rect x={-110} y={-24} width={220} height={48} rx={24} fill={K.red} stroke={K.ink} strokeWidth={4} />
                <text y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.white}>
                  BIKIN KAGET!
                </text>
              </g>
            );
          })()}
        </g>
      </Stage2>
      <Title2 t={t} t0={ST.sebab - 0.2} kicker="3 PENYEBAB JERAWAT" color={A.coral} hl={A.coral2} lines={[["Kenapa", "balik"], [{ i: "lagi?" }]]} />
    </AbsoluteFill>
  );
};

export { Spark, Tick, Pimple, rnd };
