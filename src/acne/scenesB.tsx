// Jerawat — adegan: cara (step tracker 3 langkah), kapan ke dokter, CTA polling "tim pencet vs tim sabar"
import React from "react";
import { AbsoluteFill } from "remotion";
import { Burst } from "../cakey2/scenesA";
import { A, AcneFace, Card, E, EV, Face2, K, Pill, Pimple, SANS, ST, SkinSlice, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 6. CARA (tiap langkah dijelaskan dengan aksi yang bergerak)
export const Cara: React.FC<P> = ({ t }) => {
  const step = t < EV.pakai - 0.15 ? 0 : t < EV.ringan - 0.15 ? 1 : 2;
  const win = (a: number, b: number) => ip(t, [a, a + 0.25], [0, 1]) * (1 - ip(t, [b - 0.2, b], [0, 1]));
  const w0 = win(ST.cara, EV.pakai - 0.05);
  const w1 = win(EV.pakai - 0.15, EV.ringan - 0.05);
  const w2 = win(EV.ringan - 0.15, 99);
  const in0 = spr(t, ST.cara + 0.05, 13, 150);
  const in1 = spr(t, EV.pakai - 0.15, 13, 150);
  const in2 = spr(t, EV.ringan - 0.15, 13, 150);
  // --- langkah 1: cuci muka lembut (putaran tangan melambat saat "pelan")
  const FX = 480, FY = 900;
  const v0 = 0.9, v1 = 0.32;
  const angAt = (tt: number) => {
    const a = Math.max(0, Math.min(tt, EV.pelan) - EV.cuci2) * v0;
    const b = Math.max(0, tt - EV.pelan) * v1;
    return (a + b) * Math.PI * 2;
  };
  const foam = ip(t, [EV.cuci2, EV.cuci2 + 0.8], [0, 1]);
  const calm = ip(t, [EV.pelan, EV.pelan + 0.8], [0, 1], E.io);
  const sunmoon = spr(t, EV.dua_kali, 10, 200);
  const night = ip(t, [EV.dua_kali + 0.35, EV.dua_kali + 1.0], [0, 1], E.io);
  // --- langkah 2
  const lid = ip(t, [EV.pelembap + 0.2, EV.pelembap + 0.55], [0, 1], E.out);
  const shield = spr(t, EV.sunscreen + 0.05, 11, 160);
  // --- langkah 3: penampang pori — salicylic melarutkan sumbatan, benzoyl membasmi bakteri
  const unclog = ip(t, [EV.salicylic + 0.2, EV.salicylic + 1.1], [0, 1], E.io);
  const kill = ip(t, [EV.benzoyl + 0.15, EV.benzoyl + 0.9], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* LANGKAH 1 */}
        {w0 > 0.01 ? (
          <g opacity={w0} transform={`translate(0 ${(1 - in0) * 400})`}>
            <circle cx={FX} cy={FY} r={290} fill={K.white} opacity={0.6} />
            <g transform={`translate(${FX} ${FY}) scale(0.8)`}>
              <AcneFace t={t} big={0.7 - 0.2 * calm} small={0.8} redness={1 - 0.4 * calm} />
              {/* busa: gelembung muncul, membesar, pecah */}
              {Array.from({ length: 14 }, (_, i) => {
                const ang = (i / 14) * Math.PI * 2 + 0.2;
                const ph = (t * 0.7 + rnd(`fb${i}`)) % 1;
                const rr = (14 + (i % 3) * 8) * foam * Math.sin(ph * Math.PI * 0.92);
                const cx = Math.cos(ang) * (100 + (i % 2) * 44);
                const cy = Math.sin(ang) * (122 + (i % 2) * 40);
                return (
                  <g key={i}>
                    <circle cx={cx} cy={cy} r={Math.max(0, rr)} fill="#F4FBFF" stroke="#9ADCEB" strokeWidth={4} />
                    <circle cx={cx - rr * 0.3} cy={cy - rr * 0.3} r={Math.max(0, rr * 0.25)} fill="#fff" />
                    {ph > 0.9 ? <circle cx={cx} cy={cy} r={20 + (ph - 0.9) * 300} fill="none" stroke="#9ADCEB" strokeWidth={3} opacity={(1 - ph) * 10 * foam} /> : null}
                  </g>
                );
              })}
            </g>
            {/* percikan air */}
            {Array.from({ length: 9 }, (_, i) => {
              const t0 = EV.cuci2 - 0.35 + i * 0.05;
              const p = ip(t, [t0, t0 + 0.35], [0, 1], E.in);
              const sp = ip(t, [t0 + 0.35, t0 + 0.75], [0, 1], E.out);
              if (p <= 0 || sp >= 1) return null;
              const x = FX - 170 + i * 42;
              const yEnd = FY - 120 + Math.abs(i - 4) * 18;
              return p < 1 ? (
                <path key={i} transform={`translate(${x} ${600 + (yEnd - 600) * p})`} d="M0 -18 Q11 0 11 6 A11 11 0 0 1 -11 6 Q-11 0 0 -18 Z" fill="#8FD8F0" stroke={K.ink} strokeWidth={3} />
              ) : (
                <g key={i} transform={`translate(${x} ${yEnd})`} opacity={1 - sp}>
                  {[-1, 0, 1].map((d) => (
                    <circle key={d} cx={d * 22 * sp} cy={-16 * sp + Math.abs(d) * 10 * sp} r={5} fill="#8FD8F0" />
                  ))}
                  <ellipse rx={10 + sp * 26} ry={4 + sp * 6} fill="none" stroke="#8FD8F0" strokeWidth={3} />
                </g>
              );
            })}
            {/* dua tangan memutar, jejak gerak */}
            {[0, Math.PI].map((o, h) =>
              [4, 3, 2, 1, 0].map((k) => {
                const ang = angAt(t - k * 0.05) + o;
                return (
                  <g key={`${h}-${k}`} transform={`translate(${FX + Math.cos(ang) * 110} ${FY + 20 + Math.sin(ang) * 130})`} opacity={foam * (k === 0 ? 1 : 0.14 * (1 - calm * 0.7))}>
                    <circle r={34} fill="#F4BFA3" stroke={K.ink} strokeWidth={k === 0 ? 5 : 0} />
                    {k === 0 ? <circle cx={-8} cy={-10} r={8} fill="#fff" opacity={0.5} /> : null}
                  </g>
                );
              }),
            )}
            <g transform={`translate(${FX} ${FY})`} opacity={foam * (0.4 + 0.5 * calm)}>
              <circle r={196} fill="none" stroke={A.mint} strokeWidth={6 + 4 * calm} strokeDasharray="22 14" transform={`rotate(${(angAt(t) * 180) / Math.PI / 3})`} />
            </g>
            {/* 2x sehari: siang -> malam */}
            {sunmoon > 0.01 ? (
              <g transform={`translate(810 760) scale(${sunmoon})`}>
                <circle r={76} fill={K.ink} transform="translate(0 7)" />
                <clipPath id="sunmoonc">
                  <circle r={76} />
                </clipPath>
                <g clipPath="url(#sunmoonc)">
                  <circle r={76} fill="#FFF6CC" />
                  <circle r={76} fill="#3B2F6B" opacity={night} />
                  {[[-40, -30], [30, -44], [44, 6], [-20, -52]].map(([x, y], k) => (
                    <circle key={k} cx={x} cy={y} r={2.5} fill="#fff" opacity={night * (0.5 + 0.5 * Math.sin(t * 6 + k))} />
                  ))}
                  <g transform={`translate(${-8 - night * 60} ${-8 + night * 70})`}>
                    <circle r={24} fill={K.yellow} stroke={K.ink} strokeWidth={3} />
                    {Array.from({ length: 8 }, (_, k) => {
                      const a = (k * Math.PI) / 4 + t * 1.5;
                      return <line key={k} x1={Math.cos(a) * 30} y1={Math.sin(a) * 30} x2={Math.cos(a) * 40} y2={Math.sin(a) * 40} stroke={K.ink} strokeWidth={4} strokeLinecap="round" />;
                    })}
                  </g>
                  <g transform={`translate(${70 - night * 66} ${70 - night * 78})`}>
                    <path d="M-6 -24 A24 24 0 1 0 14 18 A19 19 0 1 1 -6 -24 Z" fill="#CBB8FF" stroke={K.ink} strokeWidth={3} />
                  </g>
                </g>
                <circle r={76} fill="none" stroke={K.ink} strokeWidth={5} />
                <g transform="translate(0 100)">
                  <rect x={-74} y={-22} width={148} height={40} rx={20} fill={K.ink} />
                  <text y={8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.white}>
                    {night > 0.5 ? "2x" : "1x"} SEHARI
                  </text>
                </g>
              </g>
            ) : null}
            <Pill t={t} t0={EV.pelan} x={760} y={1040} text="PELAN AJA" bg={A.mint} fg={K.ink} size={28} rot={3} />
            <Pill t={t} t0={EV.cuci2} x={300} y={640} text="CUCI MUKA" bg={A.coral} size={28} rot={-4} />
          </g>
        ) : null}
        {/* LANGKAH 2 */}
        {w1 > 0.01 ? (
          <g opacity={w1} transform={`translate(0 ${(1 - in1) * 400})`}>
            <circle cx={540} cy={900} r={290} fill={K.white} opacity={0.6} />
            {/* pelembap: tutup terbuka, krim keluar, tetes air naik */}
            {(() => {
              const p = spr(t, EV.pelembap - 0.1, 11, 170);
              return (
                <g transform={`translate(360 ${900 + (1 - p) * 500}) scale(${p * 1.05})`}>
                  {lid > 0.4
                    ? Array.from({ length: 6 }, (_, k) => {
                        const ph = (t * 0.8 + k / 6) % 1;
                        return (
                          <path
                            key={k}
                            transform={`translate(${-60 + (k % 3) * 60 + Math.sin(t * 3 + k) * 10} ${-60 - ph * 200}) scale(${0.9 - ph * 0.3})`}
                            d="M0 -14 Q9 0 9 5 A9 9 0 0 1 -9 5 Q-9 0 0 -14 Z"
                            fill={A.mint}
                            stroke={K.ink}
                            strokeWidth={2.5}
                            opacity={Math.sin(ph * Math.PI)}
                          />
                        );
                      })
                    : null}
                  <rect x={-110} y={-20} width={220} height={150} rx={30} fill={K.ink} transform="translate(8 10)" />
                  <rect x={-110} y={-20} width={220} height={150} rx={30} fill="#FFE7F0" stroke={K.ink} strokeWidth={6} />
                  <rect x={-70} y={20} width={140} height={70} rx={14} fill={K.white} stroke={K.ink} strokeWidth={4} />
                  <text y={64} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink}>
                    PELEMBAP
                  </text>
                  <rect x={-96} y={-10} width={16} height={120} rx={8} fill="#fff" opacity={0.5} />
                  {/* krim */}
                  <g transform={`translate(0 -20) scale(${ip(lid, [0.3, 1], [0, 1], E.back)})`}>
                    <path d="M-80 0 Q-80 -40 -30 -44 Q-40 -70 0 -76 Q36 -72 28 -46 Q80 -40 80 0 Z" fill="#FFFFFF" stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
                    <path d="M-40 -20 Q0 -36 40 -20" fill="none" stroke={A.mint} strokeWidth={5} strokeLinecap="round" />
                  </g>
                  {/* tutup terangkat */}
                  <g transform={`translate(${-lid * 70} ${-lid * 170}) rotate(${-lid * 28})`}>
                    <rect x={-120} y={-80} width={240} height={70} rx={22} fill={K.white} stroke={K.ink} strokeWidth={6} />
                  </g>
                </g>
              );
            })()}
            {/* sunscreen + perisai yang memantulkan sinar matahari */}
            {(() => {
              const p = spr(t, EV.sunscreen - 0.3, 11, 170);
              const CX = 720, CY = 890, R = 205;
              const SX = 860, SY = 640;
              return (
                <g>
                  {shield > 0.01 ? (
                    <g>
                      <g transform={`translate(${SX} ${SY}) scale(${shield})`}>
                        {Array.from({ length: 10 }, (_, k) => {
                          const a = (k * Math.PI) / 5 + t * 0.8;
                          return <line key={k} x1={Math.cos(a) * 44} y1={Math.sin(a) * 44} x2={Math.cos(a) * 60} y2={Math.sin(a) * 60} stroke={K.orange} strokeWidth={6} strokeLinecap="round" />;
                        })}
                        <circle r={36} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
                      </g>
                      <circle cx={CX} cy={CY} r={R * shield} fill={A.mint} opacity={0.12} />
                      <circle cx={CX} cy={CY} r={R * shield} fill="none" stroke={A.mint} strokeWidth={8} strokeDasharray="30 12" transform={`rotate(${t * 20} ${CX} ${CY})`} />
                      {/* sinar */}
                      {Array.from({ length: 5 }, (_, k) => {
                        const tx = CX - 120 + k * 60, ty = CY - 40;
                        let dx = tx - SX, dy = ty - SY;
                        const L = Math.hypot(dx, dy);
                        dx /= L;
                        dy /= L;
                        // titik tabrak pada lingkaran perisai
                        const ox = SX - CX, oy = SY - CY;
                        const b = ox * dx + oy * dy;
                        const c = ox * ox + oy * oy - R * R;
                        const disc = b * b - c;
                        if (disc < 0) return null;
                        const L1 = -b - Math.sqrt(disc);
                        const hx = SX + dx * L1, hy = SY + dy * L1;
                        const nx = (hx - CX) / R, ny = (hy - CY) / R;
                        const dot = dx * nx + dy * ny;
                        const rx = dx - 2 * dot * nx, ry = dy - 2 * dot * ny;
                        const at = (u: number): [number, number] => (u <= L1 ? [SX + dx * u, SY + dy * u] : [hx + rx * (u - L1), hy + ry * (u - L1)]);
                        const ph = (t * 1.1 + k / 5) % 1;
                        const u = ph * (L1 + 170);
                        const [x1, y1] = at(Math.max(0, u - 50));
                        const [x2, y2] = at(u);
                        const hit = Math.max(0, 1 - Math.abs(u - L1) / 30);
                        return (
                          <g key={k} opacity={shield}>
                            {u > L1 && u - 50 < L1 ? (
                              <polyline points={`${x1},${y1} ${hx},${hy} ${x2},${y2}`} fill="none" stroke={K.orange} strokeWidth={7} strokeLinecap="round" />
                            ) : (
                              <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={K.orange} strokeWidth={7} strokeLinecap="round" />
                            )}
                            {hit > 0 ? <circle cx={hx} cy={hy} r={8 + hit * 14} fill="#fff" stroke={A.mint} strokeWidth={4} opacity={hit} /> : null}
                          </g>
                        );
                      })}
                    </g>
                  ) : null}
                  <g transform={`translate(${CX} ${880 + (1 - p) * 500}) rotate(${10 + Math.sin(t * 2) * 2}) scale(${p})`}>
                    <path d="M-70 -150 L70 -150 L58 130 L-58 130 Z" fill={K.ink} transform="translate(8 10)" />
                    <path d="M-70 -150 L70 -150 L58 130 L-58 130 Z" fill="#FFF0A6" stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
                    <rect x={-74} y={-168} width={148} height={22} rx={6} fill={K.white} stroke={K.ink} strokeWidth={5} />
                    <rect x={-34} y={130} width={68} height={60} rx={12} fill={K.orange} stroke={K.ink} strokeWidth={6} />
                    <circle cy={-20} r={42} fill={K.yellow} stroke={K.ink} strokeWidth={4} />
                    <text y={-8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink}>
                      SPF
                    </text>
                    <rect x={-52} y={-130} width={14} height={240} rx={7} fill="#fff" opacity={0.55} />
                  </g>
                </g>
              );
            })()}
            <Pill t={t} t0={EV.sunscreen} x={540} y={1170} text="JANGAN SKIP!" bg={A.coral} size={28} rot={-2} />
          </g>
        ) : null}
        {/* LANGKAH 3 */}
        {w2 > 0.01 ? (
          <g opacity={w2} transform={`translate(0 ${(1 - in2) * 400})`}>
            <g transform="translate(540 790) scale(0.62)">
              <SkinSlice t={t} id="cara3" plug={1 - unclog} inflame={1 - 0.85 * kill} bact={1 - kill} />
              <g clipPath="url(#sscara3)">
                {/* partikel salicylic menyusup ke pori */}
                {Array.from({ length: 8 }, (_, k) => {
                  const ph = (t * 1.2 + k / 8) % 1;
                  const vis = ip(t, [EV.salicylic, EV.salicylic + 0.2], [0, 1]) * (1 - ip(t, [EV.salicylic + 1.4, EV.salicylic + 1.8], [0, 1]));
                  const x0 = -200 + k * 57;
                  const x = x0 + (0 - x0) * ph;
                  const y = -230 + ph * 280;
                  return <path key={k} transform={`translate(${x} ${y}) rotate(${t * 90 + k * 30})`} d="M-12 -7 L0 -14 L12 -7 L12 7 L0 14 L-12 7 Z" fill={A.mint} stroke={K.ink} strokeWidth={3} opacity={vis * Math.sin(ph * Math.PI)} />;
                })}
                {/* partikel benzoyl menyerbu bakteri */}
                {Array.from({ length: 10 }, (_, k) => {
                  const ang = (k / 10) * Math.PI * 2;
                  const ph = (t * 1.4 + k / 10) % 1;
                  const vis = ip(t, [EV.benzoyl - 0.05, EV.benzoyl + 0.15], [0, 1]) * (1 - ip(t, [EV.benzoyl + 1.2, EV.benzoyl + 1.6], [0, 1]));
                  const r = 260 - ph * 210;
                  return <rect key={k} x={-8} y={-8} width={16} height={16} fill="#8B5CF6" stroke={K.ink} strokeWidth={3} transform={`translate(${Math.cos(ang) * r} ${60 + Math.sin(ang) * r * 0.6}) rotate(45)`} opacity={vis * Math.sin(ph * Math.PI)} />;
                })}
              </g>
            </g>
            {/* bakteri pecah */}
            {Array.from({ length: 6 }, (_, k) => (
              <Burst key={k} t={t} t0={EV.benzoyl + 0.2 + k * 0.1} x={540 + Math.cos(k * 1.1) * 40} y={830 + Math.sin(k * 1.7) * 18} n={6} r={44} c="#8B5CF6" />
            ))}
            {/* garis penghubung kartu bahan -> pori */}
            {[
              { t0: EV.salicylic, x: 290, c: A.mint },
              { t0: EV.benzoyl, x: 760, c: "#8B5CF6" },
            ].map((c, i) => {
              const p = ip(t, [c.t0 + 0.05, c.t0 + 0.4], [0, 1], E.out);
              if (p <= 0) return null;
              return (
                <path
                  key={i}
                  d={`M${c.x} 1005 Q${(c.x + 540) / 2} 960 ${540 + (i ? 70 : -70)} 935`}
                  fill="none"
                  stroke={c.c}
                  strokeWidth={6}
                  strokeDasharray="14 10"
                  strokeDashoffset={-t * 60}
                  pathLength={undefined}
                  opacity={p}
                />
              );
            })}
            <Pill t={t} t0={EV.salicylic + 0.9} x={205} y={760} text="PORI TERBUKA" bg={A.mint} fg={K.ink} size={22} rot={-4} />
            <Pill t={t} t0={EV.benzoyl + 0.8} x={850} y={760} text="BAKTERI ↓" bg="#8B5CF6" size={22} rot={4} />
            {[
              { t0: EV.salicylic, x: 290, l1: "SALICYLIC", l2: "ACID", sub: "bantu buka pori", c: A.mint },
              { t0: EV.benzoyl, x: 760, l1: "BENZOYL", l2: "PEROXIDE", sub: "lawan bakteri jerawat", c: "#8B5CF6" },
            ].map((c, i) => {
              const p = spr(t, c.t0 - 0.1, 11, 190);
              if (p <= 0.01) return null;
              return (
                <g key={i} transform={`translate(${c.x} ${1090 + (1 - p) * 300}) scale(${p}) rotate(${(1 - p) * (i ? 10 : -10)})`}>
                  <rect x={-190} y={-84} width={380} height={168} rx={34} fill={K.ink} transform="translate(0 8)" />
                  <rect x={-190} y={-84} width={380} height={168} rx={34} fill={K.white} stroke={K.ink} strokeWidth={5} />
                  <rect x={-190} y={-84} width={380} height={22} rx={11} fill={c.c} />
                  <path d="M-130 -16 l22 -14 l22 14 l0 26 l-22 14 l-22 -14 z" fill="none" stroke={c.c} strokeWidth={6} strokeLinejoin="round" transform={`rotate(${t * 40} -108 -3)`} />
                  <text x={-46} y={-8} fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.ink}>
                    {c.l1}
                  </text>
                  <text x={-46} y={30} fontFamily={SANS} fontWeight={900} fontSize={32} fill={c.c}>
                    {c.l2}
                  </text>
                  <text x={0} y={66} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={20} fill={K.ink2}>
                    {c.sub}
                  </text>
                </g>
              );
            })}
            <text x={540} y={1206} textAnchor="middle" fontFamily={SANS} fontWeight={600} fontSize={22} fill={K.ink2} opacity={w2}>
              *untuk jerawat ringan · ilustrasi
            </text>
          </g>
        ) : null}
        {/* pelacak langkah */}
        {(() => {
          const L = ["1 CUCI LEMBUT", "2 LEMBAP+SPF", "3 JERAWAT RINGAN"];
          const ws = L.map((l) => l.length * 22 * 0.74 + 34);
          const tot = ws.reduce((x, y) => x + y, 0) + 16 * 2;
          let x0 = 500 - tot / 2 + 20;
          return L.map((l, i) => {
            const x = x0 + ws[i] / 2;
            x0 += ws[i] + 16;
            const on = i === step;
            const p = spr(t, ST.cara + 0.05 + i * 0.08, 12, 180);
            const w = ws[i];
            return (
              <g key={i} transform={`translate(${x} 1248) scale(${p * (on ? 1.06 : 0.94)})`}>
                <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={K.ink} transform="translate(0 5)" />
                <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={on ? A.coral : K.white} stroke={K.ink} strokeWidth={4} />
                <text y={8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={on ? K.white : K.ink2}>
                  {l}
                </text>
                {i < step ? (
                  <g transform={`translate(${w / 2 - 6} -24)`}>
                    <circle r={16} fill={K.teal} stroke={K.ink} strokeWidth={3} />
                    <Tick p={1} size={18} />
                  </g>
                ) : null}
              </g>
            );
          });
        })()}
      </Stage2>
      <Title2 t={t} t0={ST.cara - 0.1} kicker="SOLUSINYA" color={A.mint} hl={A.mint2} lines={[["Rawat"], [{ i: "pelan-pelan" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. KAPAN KE DOKTER
export const Dokter: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.gede, l: "Jerawat GEDE", c: K.lemon },
    { t0: EV.nyeri, l: "Terasa NYERI", c: A.coral2 },
    { t0: EV.bekas2, l: "Bikin BEKAS", c: K.lilac },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {items.map((it, i) => {
          const s = spr(t, it.t0 - 0.05, 12, 190);
          if (s <= 0.01) return null;
          const y = 600 + i * 140;
          return (
            <g key={i} transform={`translate(${(1 - s) * (i % 2 ? 500 : -500)} 0)`} opacity={Math.min(1, s * 2)}>
              <Card x={90} y={y} w={780} h={126} r={30} fill={K.white} />
              <rect x={90} y={y} width={780} height={126} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
              <rect x={110} y={y + 18} width={90} height={90} rx={22} fill={it.c} />
              <g transform={`translate(155 ${y + 63})`}>
                {i === 0 ? <Pimple x={0} y={0} r={26} t={t} /> : null}
                {i === 1 ? (
                  <g>
                    <path d="M4 -34 L-14 6 L4 6 L-8 36 L20 -8 L2 -8 Z" fill={K.yellow} stroke={K.ink} strokeWidth={3} strokeLinejoin="round" />
                  </g>
                ) : null}
                {i === 2 ? (
                  <g>
                    <circle r={28} fill="#FFDCC6" stroke={K.ink} strokeWidth={3} />
                    <circle cx={6} cy={-2} r={12} fill={A.scar} opacity={0.8} />
                  </g>
                ) : null}
              </g>
              <text x={230} y={y + 78} fontFamily={SANS} fontWeight={900} fontSize={44} fill={K.ink}>
                {it.l}
              </text>
              <g transform={`translate(820 ${y + 63})`}>
                <circle r={26} fill={K.red} stroke={K.ink} strokeWidth={4} />
                <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={K.white}>
                  !
                </text>
              </g>
              <Burst t={t} t0={it.t0 + 0.05} x={155} y={y + 63} n={6} r={60} c={A.coral} />
            </g>
          );
        })}
        {(() => {
          const p = spr(t, EV.dokter - 0.15, 10, 210);
          if (p <= 0.01) return null;
          return (
            <g transform={`translate(540 1140) scale(${p}) rotate(${(1 - p) * 20 + Math.sin(t * 3) * 3})`}>
              <circle r={96} fill={K.ink} transform="translate(0 8)" />
              <circle r={96} fill={K.white} stroke={K.ink} strokeWidth={6} />
              <path d="M-42 -50 L-42 0 Q-42 36 0 36 Q42 36 42 0 L42 -50" fill="none" stroke={K.ink} strokeWidth={9} strokeLinecap="round" />
              <path d="M0 36 L0 56 Q0 74 24 74" fill="none" stroke={K.ink} strokeWidth={9} strokeLinecap="round" />
              <circle cx={34} cy={72} r={14} fill={A.mint} stroke={K.ink} strokeWidth={5} />
              <rect x={-11} y={-86} width={22} height={50} rx={5} fill={K.red} />
              <rect x={-25} y={-72} width={50} height={22} rx={5} fill={K.red} />
            </g>
          );
        })()}
        <Pill t={t} t0={EV.dokter} x={540} y={1262} text="KE DOKTER KULIT" bg={A.mint} fg={K.ink} size={30} />
        <Burst t={t} t0={EV.dokter} x={540} y={1130} n={10} r={160} c={A.mint} />
      </Stage2>
      <Title2 t={t} t0={ST.dokter - 0.1} kicker="WASPADA" color={K.red} hl={A.coral2} lines={[["Kalau"], [{ i: "begini..." }]]} />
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
    { x: 90, s: a, h: ha, bg: A.coral2, c: A.red, l2: ["PENCET"], calm: 0 },
    { x: 530, s: b, h: hb, bg: A.mint2, c: "#0E9F84", l2: ["SABAR"], calm: 1 },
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
                <AcneFace t={t + i} big={c.calm ? 0 : 1} small={c.calm ? 0.2 : 1} calm={c.calm} redness={c.calm ? 0.15 : 1} />
              </g>
              <text x={c.x + 200} y={985} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} fill={K.ink2}>
                TIM
              </text>
              <text x={c.x + 200} y={1045} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} fill={c.c} stroke={K.ink} strokeWidth={2}>
                {c.l2[0]}
              </text>
              {c.h > 0.01 ? <Burst t={t} t0={i ? EV.sabar - 0.1 : EV.pencet2} x={c.x + 200} y={700} c={c.c} /> : null}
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
              <clipPath id="apollc">
                <rect x={L} y={1158} width={W} height={34} rx={17} />
              </clipPath>
              <g clipPath="url(#apollc)">
                <rect x={L} y={1158} width={mid - L} height={34} fill={A.red} />
                <rect x={mid} y={1158} width={L + W - mid} height={34} fill={A.mint} />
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
          const cb = spr(t, EV.komen + 0.15, 9, 220);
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
        <Burst t={t} t0={EV.komen} x={510} y={880} n={14} r={260} c={K.yellow} />
        <Burst t={t} t0={EV.komen + 0.1} x={510} y={880} n={10} r={160} c={A.mint} />
        <Pill
          t={t}
          t0={EV.komen}
          x={480}
          y={1250}
          text="KOMEN & SIMPAN VIDEO INI"
          bg={K.yellow}
          fg={K.ink}
          size={28}
          icon={<path d="M-12 -16 L12 -16 L12 18 L0 9 L-12 18 Z" fill={K.ink} />}
        />
      </Stage2>
      <Title2 t={t} t0={ST.cta - 0.1} kicker="JUJUR YA" color={A.coral} hl={A.coral2} lines={[["Kamu", "tim", "yang"], [{ i: "mana?" }]]} />
    </AbsoluteFill>
  );
};

export { Face2, rnd };
