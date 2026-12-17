// "Sebulan Pakai Sabun Gluta Kok Nggak Putih?" — adegan. Ciri khas video ini: perjalanan MERKURI (tetes perak) dari krim ilegal
// menembus kulit ke aliran darah lalu ke ginjal; matahari vs perisai sunscreen; target "cerah merata" vs "ganti warna".
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../gluta.json";
import { Card, E, K, Pill, SANS, SERIF, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "../cakey/kit";
import { Arm, Burst, CommentSticker, CauseCards, LockStrip, Poll, SKIN, SalahScene, ToneScale, Tracker, win } from "../body/common";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
export const GL = { aqua: "#26BFD0", aqua2: "#D3F5FA", pink: "#FF6FA8", pink2: "#FFE0EE", hg: "#AEB8C4", hg2: "#E9EEF3", blood: "#E2475E" };

// ------------------------------------------------------------------ properti
/** sabun batang generik + busa */
export const Soap: React.FC<{ s?: number; t: number; foam?: number }> = ({ s = 1, t, foam = 1 }) => (
  <g transform={`scale(${s})`}>
    <rect x={-110} y={-62} width={220} height={124} rx={46} fill={K.ink} transform="translate(0 8)" />
    <rect x={-110} y={-62} width={220} height={124} rx={46} fill={GL.pink} stroke={K.ink} strokeWidth={6} />
    <rect x={-84} y={-40} width={168} height={80} rx={30} fill="#FF9CC4" />
    <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff" letterSpacing={2}>
      GLUTA
    </text>
    {Array.from({ length: 7 }, (_, i) => {
      const ph = (t * 0.7 + i / 7) % 1;
      return (
        <circle key={i} cx={-90 + i * 30 + Math.sin(t * 3 + i) * 8} cy={-70 - ph * 90} r={(9 + (i % 3) * 5) * (0.6 + ph * 0.5)} fill="#fff" stroke={GL.aqua} strokeWidth={3} opacity={foam * (1 - ph)} />
      );
    })}
  </g>
);
/** toples krim generik (tanpa label resmi) */
const Jar: React.FC<{ s?: number; label?: string; c?: string; lid?: number }> = ({ s = 1, label = "PUTIH!", c = "#FFF4D6", lid = 0 }) => (
  <g transform={`scale(${s})`}>
    <g transform={`translate(${-lid * 60} ${-lid * 70}) rotate(${-lid * 28})`}>
      <rect x={-92} y={-92} width={184} height={46} rx={14} fill="#F2C94C" stroke={K.ink} strokeWidth={6} />
    </g>
    <rect x={-100} y={-52} width={200} height={130} rx={26} fill={c} stroke={K.ink} strokeWidth={6} />
    <text y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.red}>
      {label}
    </text>
    {[[-60, -30], [64, 44]].map(([x, y], i) => (
      <g key={i} transform={`translate(${x} ${y})`}>
        <Spark s={0.6} c={K.yellow} />
      </g>
    ))}
  </g>
);
/** botol lotion pump generik */
export const Lotion: React.FC<{ s?: number; c?: string; press?: number }> = ({ s = 1, c = GL.aqua, press = 0 }) => (
  <g transform={`scale(${s})`}>
    <g transform={`translate(0 ${press * 16})`}>
      <path d="M-14 -150 L-14 -190 L50 -190 L50 -176 L6 -176 L6 -150 Z" fill="#F4F5F9" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-24} y={-150} width={48} height={30} rx={8} fill="#F4F5F9" stroke={K.ink} strokeWidth={5} />
    </g>
    <rect x={-66} y={-122} width={132} height={230} rx={34} fill={c} stroke={K.ink} strokeWidth={6} />
    <rect x={-46} y={-60} width={92} height={90} rx={16} fill="#fff" opacity={0.9} />
    <path d="M-20 -24 Q0 -50 20 -24 Q20 4 0 6 Q-20 4 -20 -24 Z" fill={c} opacity={0.7} />
    <rect x={-50} y={-110} width={12} height={200} rx={6} fill="#fff" opacity={0.35} />
  </g>
);
const Sun: React.FC<{ t: number; s?: number }> = ({ t, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <g transform={`rotate(${t * 30})`}>
      {Array.from({ length: 12 }, (_, i) => (
        <path key={i} d="M0 -66 L10 -92 L-10 -92 Z" fill={K.orange} transform={`rotate(${i * 30})`} />
      ))}
    </g>
    <circle r={56} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
    <circle cx={-18} cy={-8} r={5} fill={K.ink} />
    <circle cx={18} cy={-8} r={5} fill={K.ink} />
    <path d="M-16 14 Q0 26 16 14" fill="none" stroke={K.ink} strokeWidth={5} strokeLinecap="round" />
  </g>
);
/** ginjal */
const Kidney: React.FC<{ hurt: number; t: number }> = ({ hurt, t }) => {
  const mix = (k: number) => `rgb(${Math.round(245 - 20 * k)},${Math.round(160 - 110 * k)},${Math.round(170 - 110 * k)})`;
  const pulse = 1 + hurt * 0.05 * Math.sin(t * 14);
  return (
    <g transform={`scale(${pulse})`}>
      <path d="M10 -100 C 90 -110, 120 -20, 100 40 C 80 110, 0 120, -20 80 C -30 50, 10 30, 0 0 C -10 -30, -40 -40, -30 -70 C -20 -100, -10 -98, 10 -100 Z" fill={mix(hurt)} stroke={K.ink} strokeWidth={6} />
      <path d="M-4 -2 Q-40 0 -70 10" fill="none" stroke={K.ink} strokeWidth={14} strokeLinecap="round" />
      <path d="M-4 -2 Q-40 0 -70 10" fill="none" stroke={GL.blood} strokeWidth={8} strokeLinecap="round" />
      <path d="M40 -60 Q70 -20 60 30" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.4} />
    </g>
  );
};
/** tetes merkuri (perak mengilap) */
const Hg: React.FC<{ x: number; y: number; r: number; o?: number }> = ({ x, y, r, o = 1 }) => (
  <g transform={`translate(${x} ${y})`} opacity={o}>
    <circle r={r} fill={GL.hg} stroke={K.ink} strokeWidth={Math.max(1.5, r * 0.18)} />
    <circle cx={-r * 0.3} cy={-r * 0.3} r={r * 0.35} fill="#fff" opacity={0.85} />
  </g>
);

// ================================================================== 1. HOOK: 30 hari dicentang, warna kulit tetap sama
export const Hook: React.FC<P> = ({ t }) => {
  const jit = Math.sin(t * 17) * 0.015;
  const q = spr(t, EV.putih - 0.1, 8, 220);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* kalender 30 hari */}
        <g transform="translate(250 840) rotate(-4)">
          <Card x={-170} y={-200} w={340} h={380} r={30} fill={K.white} />
          <rect x={-170} y={-200} width={340} height={380} rx={30} fill="none" stroke={K.ink} strokeWidth={5} />
          <rect x={-170} y={-200} width={340} height={80} rx={30} fill={GL.pink} />
          <rect x={-170} y={-150} width={340} height={30} fill={GL.pink} />
          <text y={-146} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
            30 HARI
          </text>
          {Array.from({ length: 30 }, (_, i) => {
            const c = i % 6, r = Math.floor(i / 6);
            const x = -140 + c * 48, y = -100 + r * 54;
            const on = i < 22 + Math.floor(ip(t, [0, EV.putih], [0, 8]));
            return (
              <g key={i} transform={`translate(${x} ${y})`}>
                <rect width={40} height={44} rx={10} fill={on ? GL.pink2 : "#F4F1F6"} />
                {on ? <path d="M9 22 L17 31 L32 13" fill="none" stroke={GL.pink} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /> : null}
              </g>
            );
          })}
        </g>
        {/* lengan + sabun */}
        <g transform="translate(610 880) rotate(-6)">
          <Arm tone={0.58} id="ghk" w={300} sheen={0.3} />
        </g>
        <g transform={`translate(${620 + Math.sin(t * 6) * 60} ${840 + Math.cos(t * 6) * 10}) rotate(${-8 + Math.sin(t * 6) * 6}) scale(0.62)`}>
          <Soap t={t} />
        </g>
        {/* tanda tanya bergoyang */}
        <g transform={`translate(840 680) rotate(${Math.sin(t * 5) * 12}) scale(${1 + q * 0.2})`}>
          <circle r={52} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
          <text y={22} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={70} fill={K.ink}>
            ?
          </text>
        </g>
        {/* meter warna macet */}
        <g transform="translate(470 1050)">
          <ToneScale x={0} y={0} v={0.55 + jit} w={330} />
          <text x={-20} y={34} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink2}>
            warna:
          </text>
          <Pill t={t} t0={EV.putih} x={455} y={24} text="TETAP" bg={K.red} rot={4} size={24} />
        </g>
        <LockStrip
          t={t}
          hot={ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.1], [0, 1])}
          color={GL.aqua}
          title="3 ALASAN"
          sub={["tonton sampai no. 3", "no. 3 jarang dibilang"]}
          teaser={
            <text y={10} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={30} fill={K.red}>
              shh
            </text>
          }
        />
        <CommentSticker t={t} t0={EV.ketiga + 0.35} x={600} y={1058} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={GL.pink} rot={-3} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-2} size={0.9} kicker="SEBULAN PAKAI SABUN GLUTA" color={GL.pink} hl={GL.pink2} lines={[["Kok", "nggak"], [{ i: "putih-putih?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. CARI PEMUTIH NENDANG: HP menggulir iklan "instan", toples melompat keluar
export const Cari: React.FC<P> = ({ t }) => {
  const scroll = ip(t, [ST.cari, EV.pemutih], [0, 1], E.io);
  const pop = spr(t, EV.pemutih + 0.1, 10, 200);
  const boom = spr(t, EV.nendang, 8, 260);
  const ads = ["PUTIH 3 HARI!", "INSTAN!!", "GLOWING KILAT", "PUTIH 3 HARI!"];
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform="translate(400 900)">
          <rect x={-170} y={-300} width={340} height={600} rx={50} fill={K.ink} />
          <rect x={-154} y={-282} width={308} height={564} rx={38} fill="#FFF6FA" />
          <clipPath id="glphone">
            <rect x={-154} y={-282} width={308} height={564} rx={38} />
          </clipPath>
          <g clipPath="url(#glphone)">
            <g transform={`translate(0 ${-scroll * 420})`}>
              {ads.map((a, i) => (
                <g key={i} transform={`translate(0 ${-200 + i * 210})`}>
                  <rect x={-130} y={-90} width={260} height={180} rx={24} fill={i % 2 ? GL.aqua2 : GL.pink2} stroke={K.ink} strokeWidth={3} />
                  <text y={-30} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.red}>
                    {a}
                  </text>
                  <rect x={-44} y={0} width={88} height={64} rx={16} fill="#FFF4D6" stroke={K.ink} strokeWidth={3} />
                  {[[-90, -60], [96, 40]].map(([x, y], k) => (
                    <g key={k} transform={`translate(${x} ${y}) rotate(${t * 90})`}>
                      <Spark s={0.7} c={K.yellow} />
                    </g>
                  ))}
                </g>
              ))}
            </g>
          </g>
          <rect x={-40} y={-272} width={80} height={14} rx={7} fill={K.ink} />
        </g>
        {/* jari menggulir */}
        <g transform={`translate(${470} ${980 - ((t * 1.8) % 1) * 160})`} opacity={1 - pop}>
          <ellipse rx={34} ry={44} fill={SKIN.base} stroke={K.ink} strokeWidth={5} />
        </g>
        {/* toples melompat keluar */}
        {pop > 0.01 ? (
          <g transform={`translate(${400 + pop * 300} ${900 - pop * 150}) rotate(${pop * 12}) scale(${0.5 + pop * 0.7})`}>
            <Jar s={1} label="PUTIH!" />
          </g>
        ) : null}
        {boom > 0.01 ? (
          <g transform={`translate(720 1010) scale(${boom}) rotate(-6)`}>
            <path d="M-20 -80 L30 -80 L8 -16 L44 -16 L-30 90 L-8 18 L-44 18 Z" fill={K.yellow} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
          </g>
        ) : null}
        <Burst t={t} t0={EV.pemutih + 0.15} x={700} y={750} n={10} r={170} c={K.yellow} />
        <Pill t={t} t0={EV.nendang} x={760} y={1150} text="LEBIH NENDANG!" bg={K.red} rot={-4} size={28} />
        <CommentSticker t={t} t0={ST.cari + 0.45} t1={ST.salah} x={300} y={1250} text="Kamu pernah juga?" word="PERNAH" color={GL.pink} rot={-2} />
      </Stage2>
      <Title2 t={t} t0={ST.cari - 0.05} kicker="TERUS..." color={K.orange} lines={[["Cari", "pemutih"], [{ i: "lebih nendang?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="awas pemutih ilegal!" bg={["#C9F3F8", GL.aqua]} ray={["#8EE2EC", "#B2EDF4"]} dot={K.pink} />
  </AbsoluteFill>
);

// ================================================================== 4. AKIBAT: merkuri menembus kulit → darah → ginjal
export const Akibat: React.FC<P> = ({ t }) => {
  const JX = 230, JY = 690;
  const lid = ip(t, [EV.produk - 0.1, EV.produk + 0.3], [0, 1], E.out);
  const ileg = spr(t, EV.ilegal, 8, 260);
  const tile = spr(t, EV.merkuri - 0.05, 10, 220);
  const skinHit = ip(t, [EV.kulit - 0.1, EV.kulit + 0.3], [0, 1]);
  const kid = ip(t, [EV.ginjal - 0.1, EV.ginjal + 0.6], [0, 1]);
  const flowOn = ip(t, [EV.bahaya - 0.2, EV.bahaya + 0.3], [0, 1]);
  const SY = 840; // permukaan kulit
  // jalur pembuluh: dari bawah kulit menuju ginjal
  const path = (u: number): [number, number] => {
    // kurva: (180,990) -> (520,1040) -> (700,960)
    const a: [number, number] = [150, 985], b: [number, number] = [470, 1060], c: [number, number] = [690, 960];
    const x = (1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * b[0] + u * u * c[0];
    const y = (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * b[1] + u * u * c[1];
    return [x, y];
  };
  return (
    <AbsoluteFill>
      <Stage2>
        {/* penampang kulit */}
        <clipPath id="glsk">
          <rect x={90} y={SY} width={640} height={250} rx={30} />
        </clipPath>
        <g clipPath="url(#glsk)">
          <rect x={90} y={SY} width={640} height={90} fill={SKIN.light} />
          <rect x={90} y={SY + 90} width={640} height={160} fill="#F6B6A4" />
          <path d={`M90 ${SY + 90} ${Array.from({ length: 7 }, (_, i) => `Q${90 + i * 92 + 46} ${SY + 110} ${90 + (i + 1) * 92} ${SY + 90}`).join(" ")}`} fill="none" stroke={SKIN.line} strokeWidth={4} />
          {/* bercak abu saat "kulit" */}
          {Array.from({ length: 6 }, (_, i) => (
            <ellipse key={i} cx={140 + i * 100} cy={SY + 30 + (i % 2) * 20} rx={34} ry={14} fill="#8C8F9A" opacity={skinHit * 0.45} />
          ))}
        </g>
        <path d={`M150 985 Q470 1060 690 960`} fill="none" stroke={K.ink} strokeWidth={36} strokeLinecap="round" />
        <path d={`M150 985 Q470 1060 690 960`} fill="none" stroke={GL.blood} strokeWidth={26} strokeLinecap="round" />
        <path d={`M150 985 Q470 1060 690 960`} fill="none" stroke="#FF8A9A" strokeWidth={8} strokeLinecap="round" strokeDasharray="20 26" strokeDashoffset={-t * 120} />
        <rect x={90} y={SY} width={640} height={250} rx={30} fill="none" stroke={K.ink} strokeWidth={5} />
        <text x={110} y={SY + 236} fontFamily={SANS} fontWeight={800} fontSize={20} fill={K.ink2}>
          kulit
        </text>
        {/* toples ilegal di atas kulit */}
        <g transform={`translate(${JX} ${JY}) rotate(${12 + lid * 10})`}>
          <Jar s={0.8} label="PUTIH!" lid={lid} />
        </g>
        {ileg > 0.01 ? (
          <g transform={`translate(${JX + 10} ${JY + 10}) rotate(-14) scale(${ileg})`}>
            <rect x={-110} y={-30} width={220} height={60} rx={10} fill="none" stroke={K.red} strokeWidth={7} />
            <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill={K.red} letterSpacing={4}>
              ILEGAL
            </text>
          </g>
        ) : null}
        {/* tetes merkuri jatuh dari toples, menembus kulit, masuk darah, menuju ginjal */}
        {Array.from({ length: 14 }, (_, i) => {
          const st = EV.produk + 0.4 + i * 0.22;
          const a = t - st;
          if (a < 0) return null;
          const T1 = 0.5, T2 = 0.6, T3 = 1.4;
          const x0 = JX + 30 + (rnd(`hx${i}`) - 0.5) * 80;
          let x = x0, y = JY + 70, r = 13 + rnd(`hr${i}`) * 6, o = 1;
          if (a < T1) {
            y = JY + 70 + (SY - JY - 70) * (a / T1) ** 2;
          } else if (a < T1 + T2) {
            const u = (a - T1) / T2;
            const [px, py] = path(0);
            x = x0 + (px + 40 - x0) * u;
            y = SY + (py - SY) * u;
            r *= 1 - u * 0.3;
          } else if (flowOn > 0 && a < T1 + T2 + T3) {
            const u = (a - T1 - T2) / T3;
            [x, y] = path(Math.min(1, 0.06 + u));
            r *= 0.7;
          } else if (a >= T1 + T2 + T3) {
            [x, y] = path(1);
            o = 0;
          } else {
            const [px, py] = path(0.06);
            x = px; y = py; r *= 0.7;
          }
          return <Hg key={i} x={x} y={y} r={r} o={o} />;
        })}
        {/* ginjal */}
        <g transform="translate(800 920)">
          <circle r={130} fill={K.white} opacity={0.7} />
          <Kidney hurt={kid} t={t} />
          {kid > 0.5
            ? [0, 1, 2].map((k) => {
                const ph = (t * 1.5 + k / 3) % 1;
                return <circle key={k} r={110 + ph * 60} fill="none" stroke={K.red} strokeWidth={5} opacity={(1 - ph) * kid} />;
              })
            : null}
        </g>
        {/* ubin unsur Hg */}
        {tile > 0.01 ? (
          <g transform={`translate(620 690) rotate(${6 - tile * 6}) scale(${tile})`}>
            <rect x={-80} y={-90} width={160} height={180} rx={20} fill={K.ink} transform="translate(0 8)" />
            <rect x={-80} y={-90} width={160} height={180} rx={20} fill={GL.hg2} stroke={K.ink} strokeWidth={5} />
            <text x={-60} y={-56} fontFamily={SANS} fontWeight={800} fontSize={22} fill={K.ink2}>
              80
            </text>
            <text y={26} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={80} fill={K.ink}>
              Hg
            </text>
            <text y={66} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill={K.ink2}>
              merkuri
            </text>
          </g>
        ) : null}
        <Pill t={t} t0={EV.kulit} x={300} y={1150} text="KULIT" bg="#6B7280" rot={-4} size={28} />
        <Pill t={t} t0={EV.ginjal} x={800} y={1110} text="GINJAL" bg={K.red} rot={4} size={28} />
      </Stage2>
      <Title2 t={t} t0={ST.akibat - 0.05} kicker="BAHAYA!" color={K.red} hl={K.pink2} lines={[["Bisa", "ngandung"], [{ i: "merkuri" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. SEBAB
const causeArt = (i: number, a: number, t: number) => {
  if (i === 0) {
    // stopwatch berputar cepat + air bilas menyapu busa
    const cyc = (t * 0.6) % 1;
    const wash = ip(cyc, [0.35, 0.8], [0, 1]);
    return (
      <g>
        <rect x={-120} y={20} width={240} height={60} fill={SKIN.base} />
        {Array.from({ length: 6 }, (_, k) => (
          <circle key={k} cx={-80 + k * 30} cy={14} r={12} fill="#fff" stroke={GL.aqua} strokeWidth={3} opacity={1 - ip(wash, [k / 8, k / 8 + 0.3], [0, 1])} />
        ))}
        {Array.from({ length: 7 }, (_, k) => {
          const ph = (t * 3 + k / 7) % 1;
          return <path key={k} d="M0 -6 Q4 0 0 4 Q-4 0 0 -6 Z" fill={GL.aqua} transform={`translate(${-100 + wash * 200 + (k - 3) * 10} ${-60 + ph * 70}) scale(2)`} opacity={wash > 0 && wash < 1 ? 1 : 0} />;
        })}
        <g transform="translate(60 -36)">
          <circle r={30} fill="#fff" stroke={K.ink} strokeWidth={4} />
          <rect x={-6} y={-42} width={12} height={10} fill={K.ink} />
          <path d={`M0 0 L${Math.sin(t * 8) * 22} ${-Math.cos(t * 8) * 22}`} stroke={K.red} strokeWidth={4} strokeLinecap="round" />
        </g>
      </g>
    );
  }
  if (i === 1) {
    // sinar matahari → kulit menggelap (siklus)
    const cyc = (t * 0.5) % 1;
    const tone = 0.3 + ip(cyc, [0.2, 0.7], [0, 0.45]);
    return (
      <g>
        <g transform="translate(-70 -40)">
          <Sun t={t} s={0.4} />
        </g>
        {[0, 1, 2].map((k) => {
          const ph = (t * 1.6 + k / 3) % 1;
          return <path key={k} d={`M${-40 + k * 18} ${-20 + ph * 50} l20 20`} stroke={K.orange} strokeWidth={5} strokeLinecap="round" opacity={1 - ph} />;
        })}
        <path d="M-120 30 Q0 10 120 30 L120 90 L-120 90 Z" fill={`rgb(${Math.round(247 - 90 * tone)},${Math.round(210 - 100 * tone)},${Math.round(182 - 90 * tone)})`} stroke={K.ink} strokeWidth={4} />
      </g>
    );
  }
  // DNA berputar + swatch tetap
  return (
    <g>
      {Array.from({ length: 9 }, (_, k) => {
        const y = -60 + k * 15;
        const ph = t * 3 + k * 0.7;
        const x1 = Math.sin(ph) * 30, x2 = -x1;
        return (
          <g key={k} transform="translate(-40 0)">
            <line x1={x1} y1={y} x2={x2} y2={y} stroke={K.ink2} strokeWidth={3} />
            <circle cx={x1} cy={y} r={6} fill={GL.pink} />
            <circle cx={x2} cy={y} r={6} fill={GL.aqua} />
          </g>
        );
      })}
      <g transform="translate(55 0)">
        <rect x={-34} y={-44} width={68} height={88} rx={14} fill="#C99272" stroke={K.ink} strokeWidth={4} />
        <path d="M-14 -4 L-4 6 L14 -12" fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
      </g>
    </g>
  );
};

export const Sebab: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <CauseCards
        t={t}
        end={ST.cara}
        st={ST.sebab}
        id="gl"
        color={GL.aqua}
        hot="JARANG DIBILANG!"
        art={causeArt}
        items={[
          { t0: EV.open1, a: "Cuma nempel sebentar", b: "langsung dibilas air", c: GL.aqua2 },
          { t0: EV.open2, a: "Nggak pakai sunscreen", b: "kena matahari, gelap lagi", c: "#FFF1C9" },
          { t0: EV.open3, a: "Warna asli = bawaan", b: "sabun nggak bisa ganti", c: GL.pink2 },
        ]}
      />
    </Stage2>
    <Title2 t={t} t0={ST.sebab - 0.05} kicker="ALASANNYA" color={GL.aqua} hl={GL.aqua2} lines={[["3", "alasan"], [{ i: "nggak putih" }]]} />
  </AbsoluteFill>
);

// ================================================================== 6. CARA
export const Cara: React.FC<P> = ({ t }) => {
  const b1 = EV.habis - 0.1, b2 = EV.siang - 0.1, b3 = EV.target - 0.1;
  const step = t < b1 ? 0 : t < b2 ? 1 : t < b3 ? 2 : 3;
  const w0 = win(t, ST.cara, b1 + 0.05), w1 = win(t, b1, b2 + 0.05), w2 = win(t, b2, b3 + 0.05), w3 = win(t, b3, 99);
  // 1. cek izin
  const turn = ip(t, [ST.cara + 0.1, EV.bpom - 0.1], [0, 1], E.io);
  const scan = ip(t, [EV.bpom - 0.2, EV.bpom + 0.4], [0, 1], E.io);
  const ok = spr(t, EV.bpom + 0.35, 9, 240);
  // 2. habis mandi → lotion
  const showerOff = ip(t, [EV.habis + 0.3, EV.habis + 0.6], [0, 1]);
  const pumpA = Math.max(0, Math.sin(Math.max(0, t - EV.lotion) * 9)) * ip(t, [EV.lotion, EV.lotion + 0.2], [0, 1]) * (1 - ip(t, [EV.lotion + 0.8, EV.lotion + 1], [0, 1]));
  const spread = ip(t, [EV.lotion + 0.2, EV.lotion + 0.9], [0, 1], E.io);
  // 3. sunscreen
  const cover = ip(t, [EV.sunscreen2 - 0.1, EV.sunscreen2 + 0.6], [0, 1], E.io);
  // 4. target
  const even = ip(t, [EV.merata - 0.1, EV.merata + 0.6], [0, 1], E.io);
  const xB = spr(t, EV.warna2, 9, 240);
  const okA = spr(t, EV.merata + 0.2, 9, 240);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* 1. CEK BPOM */}
        {w0 > 0.01 ? (
          <g opacity={w0}>
            <g transform={`translate(400 900) scale(${1 - turn * 0.1 + 0.1}, 1.1)`}>
              <g transform={`scale(${Math.abs(Math.cos(turn * Math.PI)) * 0.98 + 0.02} 1)`}>
                {turn < 0.5 ? (
                  <Jar s={1.9} label="CERAH" c="#FFFFFF" />
                ) : (
                  <g transform="scale(1.9)">
                    <rect x={-100} y={-52} width={200} height={130} rx={26} fill="#fff" stroke={K.ink} strokeWidth={6} />
                    {[0, 1, 2, 3].map((k) => (
                      <rect key={k} x={-76} y={-30 + k * 22} width={k === 3 ? 90 : 150} height={10} rx={5} fill="#D9D4E0" />
                    ))}
                    <rect x={-80} y={50} width={160} height={20} rx={6} fill={GL.aqua2} />
                    <text y={65} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={15} fill={K.ink}>
                      ADA NO. IZIN BPOM
                    </text>
                  </g>
                )}
              </g>
            </g>
            {/* kaca pembesar memindai */}
            <g transform={`translate(${250 + scan * 280} ${990 + Math.sin(scan * 6) * 10})`} opacity={ip(t, [EV.bpom - 0.3, EV.bpom - 0.1], [0, 1])}>
              <circle r={60} fill="#fff" opacity={0.3} stroke={K.ink} strokeWidth={8} />
              <path d="M42 42 L90 90" stroke={K.ink} strokeWidth={18} strokeLinecap="round" />
            </g>
            {ok > 0.01 ? (
              <g transform={`translate(760 760) scale(${ok}) rotate(-8)`}>
                <circle r={96} fill={K.teal} stroke={K.ink} strokeWidth={6} />
                <circle r={78} fill="none" stroke="#fff" strokeWidth={4} strokeDasharray="8 6" />
                <text y={-10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill="#fff">
                  TERDAFTAR
                </text>
                <text y={28} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
                  BPOM
                </text>
              </g>
            ) : null}
            <text x={510} y={1195} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
              cek nomor izinnya di situs resmi BPOM
            </text>
          </g>
        ) : null}
        {/* 2. HABIS MANDI → LOTION */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            {/* pancuran */}
            <g transform="translate(250 680)">
              <path d="M0 -20 L0 -60 L-120 -60" fill="none" stroke={K.ink} strokeWidth={18} strokeLinecap="round" />
              <path d="M0 -20 L0 -60 L-120 -60" fill="none" stroke="#C9CED8" strokeWidth={10} strokeLinecap="round" />
              <path d="M-40 -20 L40 -20 L60 20 L-60 20 Z" fill="#C9CED8" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
              {Array.from({ length: 10 }, (_, k) => {
                const ph = (t * 2.5 + k / 10) % 1;
                return <path key={k} d="M0 -6 Q4 0 0 4 Q-4 0 0 -6 Z" fill={GL.aqua} transform={`translate(${-45 + (k % 5) * 22} ${40 + ph * 200}) scale(2.2)`} opacity={(1 - showerOff) * (1 - ph)} />;
              })}
              {showerOff > 0.5 ? (
                <text y={110} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink2}>
                  kulit masih lembap
                </text>
              ) : null}
            </g>
            <g transform="translate(420 1010)">
              <Arm tone={0.5 - spread * 0.06} sheen={spread} id="glcara" w={500} />
              {Array.from({ length: 5 }, (_, k) => (
                <path key={k} d={`M${-220 + k * 100} -70 q10 -22 0 -44`} fill="none" stroke={GL.aqua} strokeWidth={6} strokeLinecap="round" opacity={(1 - spread) * showerOff * 0.6} />
              ))}
              <ellipse cx={-60} cy={-50} rx={30 + spread * 200} ry={12 + spread * 20} fill="#fff" opacity={(ip(t, [EV.lotion + 0.1, EV.lotion + 0.3], [0, 1]) * (1 - spread * 0.7)) * 0.9} />
            </g>
            <g transform={`translate(760 760) rotate(-12)`} opacity={ip(t, [EV.lotion - 0.4, EV.lotion - 0.1], [0, 1])}>
              <Lotion s={1} c={GL.aqua} press={pumpA} />
            </g>
            <Pill t={t} t0={EV.lotion + 0.3} x={690} y={1150} text="LOTION PENCERAH" bg={GL.aqua} rot={-3} size={26} />
          </g>
        ) : null}
        {/* 3. SUNSCREEN SIANG */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <g transform="translate(760 700)">
              <Sun t={t} s={1.1} />
            </g>
            <clipPath id="glcov">
              <rect x={150} y={850} width={cover * 720} height={300} />
            </clipPath>
            <g transform="translate(420 1000)">
              <Arm tone={0.45} id="glss" w={500} />
            </g>
            <g clipPath="url(#glcov)">
              <path d="M150 920 Q430 900 690 945 L690 1055 Q430 1100 150 1080 Z" fill="#FFFFFF" opacity={0.45} />
              <path d="M150 920 Q430 900 690 945" fill="none" stroke={GL.aqua} strokeWidth={8} strokeDasharray="20 10" />
            </g>
            {Array.from({ length: 6 }, (_, k) => {
              const ph = (t * 1.4 + k / 6) % 1;
              const x0 = 700 - k * 30, y0 = 760;
              const tx = 220 + k * 85, ty = 930;
              const x = x0 + (tx - x0) * Math.min(1, ph * 1.6);
              const y = y0 + (ty - y0) * Math.min(1, ph * 1.6);
              const covered = (tx - 150) / 720 < cover;
              const back = Math.max(0, ph * 1.6 - 1);
              return (
                <g key={k} opacity={1 - ph}>
                  <line x1={x0} y1={y0} x2={x} y2={y} stroke={K.orange} strokeWidth={6} strokeLinecap="round" strokeDasharray="14 10" />
                  {covered && back > 0 ? <line x1={tx} y1={ty} x2={tx - back * 80} y2={ty - back * 120} stroke={K.orange} strokeWidth={6} strokeLinecap="round" /> : null}
                  {!covered && back > 0 ? <circle cx={tx} cy={ty + 30} r={10 + back * 10} fill={SKIN.dark} opacity={0.5} /> : null}
                </g>
              );
            })}
            <g transform="translate(260 720)">
              <circle r={70} fill="#fff" stroke={K.ink} strokeWidth={5} />
              <path d="M0 0 L0 -48 M0 0 L30 12" stroke={K.ink} strokeWidth={7} strokeLinecap="round" />
              <text y={110} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.ink}>
                SIANG
              </text>
            </g>
            <Pill t={t} t0={EV.sunscreen2 + 0.3} x={520} y={1160} text="SUNSCREEN BADAN" bg={K.orange} rot={-3} size={26} />
          </g>
        ) : null}
        {/* 4. TARGET: cerah merata, bukan ganti warna */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            {[0, 1].map((k) => {
              const y = k ? 1010 : 760;
              const s = spr(t, b3 + 0.05 + k * 0.4, 12, 170);
              return (
                <g key={k} transform={`translate(0 ${(1 - s) * 60})`} opacity={s}>
                  <Card x={90} y={y - 110} w={840} h={220} r={30} fill={K.white} />
                  <rect x={90} y={y - 110} width={840} height={220} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
                  <g transform={`translate(270 ${y}) scale(0.95)`}>
                    {k === 0 ? (
                      <Arm tone={0.5} uneven={1 - even} id="gltA" w={280} seed="gt" />
                    ) : (
                      <Arm tone={0.5 - xB * 0.5} id="gltB" w={280} />
                    )}
                  </g>
                  <text x={590} y={y - 10} fontFamily={SANS} fontWeight={900} fontSize={32} fill={k ? K.red : K.teal}>
                    {k ? "GANTI WARNA" : "CERAH MERATA"}
                  </text>
                  <text x={590} y={y + 32} fontFamily={SANS} fontWeight={600} fontSize={22} fill={K.ink2}>
                    {k ? "nggak realistis" : "noda samar, warna rata"}
                  </text>
                  <g transform={`translate(880 ${y - 70})`}>
                    {k ? (
                      <g transform={`scale(${xB})`}>
                        <circle r={30} fill={K.red} stroke={K.ink} strokeWidth={4} />
                        <path d="M-11 -11 L11 11 M11 -11 L-11 11" stroke="#fff" strokeWidth={7} strokeLinecap="round" />
                      </g>
                    ) : (
                      <g transform={`scale(${okA})`}>
                        <circle r={30} fill={K.teal} stroke={K.ink} strokeWidth={4} />
                        <Tick p={okA} size={26} />
                      </g>
                    )}
                  </g>
                </g>
              );
            })}
          </g>
        ) : null}
        <Tracker t={t} t0={ST.cara} labels={["CEK BPOM", "LOTION", "SUNSCREEN", "TARGET"]} step={step} color={GL.aqua} />
      </Stage2>
      <Title2 t={t} t0={ST.cara - 0.05} kicker="SOLUSINYA" color={K.teal} hl={K.mint} lines={[["Biar", "kulit"], [{ i: "cerah merata" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. STOP: gejala muncul satu-satu → rambu STOP jatuh
export const Stop: React.FC<P> = ({ t }) => {
  const sym = [
    { t0: EV.perih, l: "PERIH", c: K.orange },
    { t0: EV.merah, l: "MERAH", c: K.red },
    { t0: EV.gatal, l: "GATAL", c: K.purple },
  ];
  const sign = spr(t, EV.stop - 0.1, 9, 200, 1);
  const red = ip(t, [EV.merah - 0.1, EV.merah + 0.4], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform="translate(270 960) rotate(-62)">
          <Arm tone={0.4} id="glstop" w={380} />
        </g>
        <ellipse cx={300} cy={880} rx={90} ry={70} fill={K.red} opacity={red * 0.35 * (0.8 + 0.2 * Math.sin(t * 8))} />
        {/* perih: kilat */}
        {[0, 1].map((k) => {
          const p = spr(t, EV.perih + k * 0.1, 9, 260);
          return (
            <g key={k} transform={`translate(${230 + k * 140} ${800 + k * 30}) scale(${p * 0.6}) rotate(${k * 20})`}>
              <path d="M-10 -50 L20 -50 L4 -10 L26 -10 L-16 56 L-4 10 L-26 10 Z" fill={K.yellow} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
            </g>
          );
        })}
        {/* gatal: garis garukan */}
        {[0, 1, 2].map((k) => {
          const p = ip(t, [EV.gatal + k * 0.08, EV.gatal + 0.25 + k * 0.08], [0, 1]);
          return <path key={k} d={`M${250 + k * 26} 930 l${40 * p} ${-50 * p}`} stroke={K.purple} strokeWidth={7} strokeLinecap="round" />;
        })}
        {sym.map((s, i) => {
          const p = spr(t, s.t0 - 0.05, 10, 220);
          return (
            <g key={i} transform={`translate(${(1 - p) * 400} 0)`} opacity={Math.min(1, p * 2)}>
              <g transform={`translate(720 ${640 + i * 96}) rotate(${(i - 1) * 3})`}>
                <rect x={-150} y={-40} width={300} height={80} rx={40} fill={K.ink} transform="translate(0 6)" />
                <rect x={-150} y={-40} width={300} height={80} rx={40} fill={s.c} stroke={K.ink} strokeWidth={5} />
                <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill="#fff">
                  {s.l}?
                </text>
              </g>
            </g>
          );
        })}
        {sign > 0.01 ? (
          <g transform={`translate(700 ${1110 - (1 - sign) * 700}) rotate(${(1 - sign) * -30 + Math.sin(t * 3) * 2})`}>
            <rect x={-10} y={60} width={20} height={120} fill="#9AA3B5" stroke={K.ink} strokeWidth={4} />
            <path d="M-50 -120 L50 -120 L120 -50 L120 50 L50 120 L-50 120 L-120 50 L-120 -50 Z" fill={K.red} stroke={K.ink} strokeWidth={8} transform="scale(0.8)" />
            <path d="M-50 -120 L50 -120 L120 -50 L120 50 L50 120 L-50 120 L-120 50 L-120 -50 Z" fill="none" stroke="#fff" strokeWidth={6} transform="scale(0.7)" />
            <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={54} fill="#fff">
              STOP
            </text>
          </g>
        ) : null}
        <Burst t={t} t0={EV.stop + 0.05} x={700} y={1110} n={12} r={190} c={K.yellow} />
      </Stage2>
      <Title2 t={t} t0={ST.stop - 0.05} kicker="TAPI KALAU..." color={K.red} hl={K.pink2} lines={[["Kulit", "perih?"], [{ i: "stop pakai!" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA
export const Cta: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Poll
        t={t}
        kamu={EV.kamu_tim}
        atau={EV.atau}
        komen={EV.komen}
        color={GL.aqua}
        a={{ name: "SABUN", c: GL.pink, bg: GL.pink2, t0: EV.sabun2, art: (tt) => <g transform={`translate(0 30) rotate(${Math.sin(tt * 3) * 8})`}><Soap t={tt} s={0.8} /></g> }}
        b={{ name: "LOTION", c: GL.aqua, bg: GL.aqua2, t0: EV.lotion2, art: (tt) => <g transform={`translate(0 20) rotate(${Math.sin(tt * 3 + 1) * 6})`}><Lotion s={0.8} press={Math.max(0, Math.sin(tt * 4))} /></g> }}
      />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU?" color={GL.pink} hl={GL.pink2} lines={[["Tim", { i: "sabun" }], ["atau", { i: "lotion?" }]]} />
  </AbsoluteFill>
);
