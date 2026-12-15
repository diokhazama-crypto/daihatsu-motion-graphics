// Adegan 7-13: sedikit, payung, takaran, label, reapply, ingat, cta
import React from "react";
import { E, EV, FaceS, Foot, Magnifier, Mark, Ray, S, SANS, SERIF, Stage3, Sun, Tag, Title3, Tube, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 7. TERLALU SEDIKIT
export const Sedikit: React.FC<P> = ({ t }) => {
  const t0 = EV.masalah - 0.2;
  const big = spr(t, t0 + 0.1, 12, 120);
  const pea = spr(t, EV.jumlahnya + 0.1, 10, 200);
  const ghost = ip(t, [EV.sedikit, EV.sedikit + 0.5], [0, 1]);
  const partB = spr(t, EV.perlindungannya - 0.3, 14, 140);
  const bar1 = ip(t, [EV.perlindungannya, EV.perlindungannya + 0.6], [0, 1], E.io);
  const bar2 = ip(t, [EV.jauh - 0.1, EV.jauh + 0.9], [0, 1], E.io);
  const drop = ip(t, [EV.spf, EV.spf + 0.4], [0, 1]);
  const thin = ip(t, [EV.dioles, EV.tipis + 0.5], [0, 1], E.io);
  return (
    <>
      <Title3 t={t} t0={t0} kicker="MASALAH #2" lines={[["Dioles", { i: "terlalu_tipis" }]]} />
      <Stage3>
        {/* angka 2 raksasa samar */}
        <text x={1010} y={1060} textAnchor="end" fontFamily={SERIF} fontWeight={900} fontSize={620} fill={S.sun} opacity={0.12 * big} transform={`translate(${(1 - big) * 200} 0)`}>
          2
        </text>
        {/* A: takaran dipakai vs dibutuhkan */}
        <g opacity={1 - partB * 0.0}>
          <g transform="translate(300 790)">
            <circle r={150} fill={S.white} filter="url(#sShadow)" />
            <circle r={150} fill="none" stroke={S.sun} strokeWidth={4} strokeDasharray="10 10" />
            <circle r={18 * pea} fill={S.paper} stroke={S.night} strokeWidth={4} />
            <text y={205} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={2} fill={S.night}>
              YANG DIPAKAI
            </text>
          </g>
          <g transform="translate(720 790)" opacity={ghost}>
            <circle r={150} fill={S.white} filter="url(#sShadow)" />
            <g transform={`scale(${0.6 + 0.4 * ghost})`}>
              <path d="M-90 30 Q-100 -40 -40 -60 Q0 -110 50 -60 Q110 -40 90 30 Q60 70 0 64 Q-60 70 -90 30 Z" fill={S.paper} stroke={S.night} strokeWidth={4} />
              <path d="M-40 -20 Q-10 -40 30 -24" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" />
            </g>
            <text y={205} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={2} fill={S.teal}>
              YANG DIBUTUHKAN
            </text>
          </g>
          <text x={510} y={805} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={60} fill={S.sun2} opacity={ghost}>
            vs
          </text>
        </g>
        {/* B: lapisan tipis bolong + meter perlindungan */}
        {partB > 0.001 ? (
          <g transform={`translate(0 ${(1 - partB) * 300})`} opacity={Math.min(1, partB * 2)}>
            <rect x={80} y={1040} width={920} height={210} rx={34} fill={S.white} filter="url(#sShadow)" />
            <text x={120} y={1100} fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={2} fill={S.ink2}>
              SPF DI KEMASAN
            </text>
            <rect x={420} y={1078} width={540} height={30} rx={15} fill={S.sky2} />
            <rect x={420} y={1078} width={540 * bar1} height={30} rx={15} fill={S.sun} />
            <text x={940} y={1101} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={22} fill={S.night} opacity={bar1}>
              100%
            </text>
            <text x={120} y={1180} fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={2} fill={S.ink2}>
              KALAU DIOLES TIPIS
            </text>
            <rect x={420} y={1158} width={540} height={30} rx={15} fill={S.sky2} />
            <rect x={420} y={1158} width={540 * bar2 * (1 - drop * 0.55)} height={30} rx={15} fill={S.red} />
            <g opacity={drop} transform={`translate(${420 + 540 * 0.45 + 20} 1173)`}>
              <text x={0} y={9} fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={30} fill={S.red}>
                jauh lebih rendah
              </text>
            </g>
            <Foot t={t} t0={EV.spf} y={1232} text="*ilustrasi konsep, bukan angka hasil uji" />
          </g>
        ) : null}
        {/* sinar lolos lewat lapisan tipis (selingan antara A & B) */}
        {thin > 0 && partB < 0.5 ? (
          <g opacity={1 - partB * 2}>
            <rect x={120} y={1060} width={840} height={16} rx={8} fill={S.paper} stroke={S.night} strokeWidth={3} strokeDasharray={`${60 * thin + 10} ${50 - 30 * thin}`} />
            {[200, 420, 640, 860].map((x, i) => (
              <Ray key={i} t={t + i * 0.2} x1={x} y1={1015} x2={x} y2={1200} p={ip(t, [EV.tipis + i * 0.1, EV.tipis + 0.6 + i * 0.1], [0, 1])} color={S.uva} amp={10} wl={50} w={5} />
            ))}
            <text x={540} y={1240} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} letterSpacing={3} fill={S.uva} opacity={thin}>
              LAPISAN TIPIS = ADA CELAH
            </text>
          </g>
        ) : null}
      </Stage3>
    </>
  );
};

// ================================================================== 8. PAYUNG BOLONG
const HOLES: [number, number][] = [[-120, -40], [-30, -95], [70, -60], [150, -10], [10, -20]];
export const Payung: React.FC<P> = ({ t }) => {
  const t0 = EV.bayangkan - 0.15;
  const open = spr(t, EV.payung - 0.3, 11, 140);
  const holes = HOLES.map((_, i) => spr(t, EV.bolong + i * 0.08, 10, 220));
  const rain = ip(t, [EV.kelihatannya - 0.3, EV.kelihatannya + 0.3], [0, 1]);
  const leak = ip(t, [EV.padahal - 0.1, EV.padahal + 0.3], [0, 1]);
  const flip = spr(t, EV.padahal, 11, 200);
  const CX = 540, CY = 820;
  const drops = Array.from({ length: 70 }, (_, i) => {
    const x = rnd(`rx${i}`) * 1080;
    const sp = 1300 + rnd(`rs${i}`) * 500;
    const y = ((rnd(`ry${i}`) * 1000 + t * sp) % 1000) + 560;
    return { x, y };
  });
  return (
    <>
      <Title3 t={t} t0={t0} kicker="ANALOGI" lines={[["Payung", { i: "bolong-bolong" }]]} />
      <Stage3>
        {/* hujan di luar payung */}
        <g opacity={rain}>
          {drops.map((d, i) => {
            const under = Math.abs(d.x - CX) < 270 && d.y > CY - 140;
            if (under) return null;
            return <path key={i} d={`M${d.x} ${d.y} l-6 30`} stroke={S.sky} strokeWidth={5} strokeLinecap="round" opacity={0.7} />;
          })}
        </g>
        {/* orang */}
        <g transform={`translate(${CX} 1080)`}>
          <circle cx={0} cy={-100} r={46} fill={S.skin1} stroke={S.night} strokeWidth={5} />
          <path d="M-46 -112 Q-40 -160 0 -156 Q42 -160 46 -112 Q20 -128 -46 -112 Z" fill={S.hair} />
          <path d="M-70 120 L-60 -30 Q0 -60 60 -30 L70 120 Z" fill={S.night2} stroke={S.night} strokeWidth={5} />
          <path d="M40 -20 L90 -170" stroke={S.skin1} strokeWidth={22} strokeLinecap="round" />
          {/* ekspresi */}
          <circle cx={-16} cy={-104} r={5} fill={S.night} />
          <circle cx={16} cy={-104} r={5} fill={S.night} />
          <path d={leak > 0.5 ? "M-14 -78 Q0 -88 14 -78" : "M-14 -84 Q0 -72 14 -84"} fill="none" stroke={S.night} strokeWidth={4} strokeLinecap="round" />
        </g>
        {/* payung */}
        <g transform={`translate(${CX} ${CY}) scale(${0.4 + 0.6 * open}, ${open})`} opacity={Math.min(1, open * 2)}>
          <path d="M90 -60 L90 260" stroke={S.night} strokeWidth={10} transform="translate(-90 0)" />
          <path d="M0 260 q0 34 -30 34 q-24 0 -24 -24" fill="none" stroke={S.night} strokeWidth={10} strokeLinecap="round" />
          <mask id="umb">
            <rect x={-300} y={-200} width={600} height={400} fill="#fff" />
            {HOLES.map(([x, y], i) => (
              <circle key={i} cx={x} cy={y} r={26 * holes[i]} fill="#000" />
            ))}
          </mask>
          <g mask="url(#umb)">
            <path d="M-270 40 Q-260 -170 0 -180 Q260 -170 270 40 Q225 10 180 40 Q135 10 90 40 Q45 10 0 40 Q-45 10 -90 40 Q-135 10 -180 40 Q-225 10 -270 40 Z" fill={S.coral} stroke={S.night} strokeWidth={8} strokeLinejoin="round" />
            <path d="M0 -180 Q-60 -80 -90 40 M0 -180 Q60 -80 90 40 M0 -180 Q-170 -100 -180 40 M0 -180 Q170 -100 180 40" fill="none" stroke="#C9363B" strokeWidth={6} />
          </g>
          {HOLES.map(([x, y], i) => (holes[i] > 0.01 ? <circle key={i} cx={x} cy={y} r={26 * holes[i]} fill="none" stroke={S.night} strokeWidth={6} /> : null))}
        </g>
        {/* tetesan bocor lewat lubang */}
        {leak > 0
          ? HOLES.map(([hx, hy], i) =>
              [0, 1, 2].map((k) => {
                const ph = ((t * 1.6 + k / 3 + i * 0.17) % 1);
                const y = CY + hy + ph * (1080 - 100 - CY - hy);
                return <path key={`${i}-${k}`} d={`M${CX + hx * 0.6} ${y} l-3 26`} stroke={S.uva} strokeWidth={6} strokeLinecap="round" opacity={leak * (1 - ph * 0.3)} />;
              }),
            )
          : null}
        {/* label pemetaan */}
        <Tag t={t} t0={EV.payung + 0.3} x={230} y={640} text="= sunscreen tipis" bg={S.coral} size={24} />
        <Tag t={t} t0={EV.kelihatannya - 0.1} x={850} y={1010} text="= sinar UV" bg={S.uva} size={24} />
        {/* status */}
        {t > EV.terlindungi - 0.05 ? (
          <g transform={`translate(${CX} 1225) scale(1 ${Math.abs(Math.cos(flip * Math.PI))})`}>
            {flip < 0.5 ? (
              <g>
                <rect x={-260} y={-40} width={520} height={80} rx={40} fill={S.teal} />
                <text y={11} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill="#fff">
                  ✓ KELIHATANNYA AMAN
                </text>
              </g>
            ) : (
              <g>
                <rect x={-260} y={-40} width={520} height={80} rx={40} fill={S.red} />
                <text y={11} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill="#fff">
                  ✕ TETAP KENA
                </text>
              </g>
            )}
          </g>
        ) : null}
      </Stage3>
    </>
  );
};

// ================================================================== 9. TAKARAN DUA JARI
export const Takaran: React.FC<P> = ({ t }) => {
  const t0 = EV.nah - 0.15;
  const hand = spr(t, t0 + 0.15, 13, 130);
  const tube = spr(t, EV.gunakan - 0.2, 12, 160);
  const line1 = ip(t, [EV.sepanjang - 0.2, EV.dua + 0.2], [0, 1], E.io);
  const line2 = ip(t, [EV.dua, EV.jari + 0.3], [0, 1], E.io);
  const ruler = ip(t, [EV.sepanjang - 0.3, EV.sepanjang + 0.2], [0, 1]);
  const face = spr(t, EV.wajah - 0.2, 13, 150);
  const fFill = ip(t, [EV.wajah, EV.wajah + 0.5], [0, 1]);
  const nFill = ip(t, [EV.leher, EV.leher + 0.4], [0, 1]);
  const HX = 330, HY = 1110;
  // jari: dari pangkal (y) ke ujung
  const F = [
    { x: HX - 46, len: 380 },
    { x: HX + 46, len: 410 },
  ];
  return (
    <>
      <Title3 t={t} t0={t0} kicker="SOLUSI 1 · TAKARAN" lines={[["Kira-kira", { i: "dua_jari" }]]} />
      <Stage3>
        {/* tangan */}
        <g transform={`translate(0 ${(1 - hand) * 500})`}>
          <path d={`M${HX - 120} ${HY + 120} L${HX - 110} ${HY - 40} Q${HX} ${HY - 90} ${HX + 110} ${HY - 40} L${HX + 120} ${HY + 120} Z`} fill={S.skin1} stroke={S.night} strokeWidth={6} />
          {/* jari tertekuk */}
          <path d={`M${HX + 100} ${HY - 30} q70 -20 70 40 q-10 40 -60 30`} fill={S.skin1} stroke={S.night} strokeWidth={6} />
          {F.map((f, i) => (
            <g key={i}>
              <rect x={f.x - 44} y={HY - f.len} width={88} height={f.len} rx={44} fill={S.skin1} stroke={S.night} strokeWidth={6} />
              <path d={`M${f.x - 26} ${HY - f.len * 0.42} q26 10 52 0 M${f.x - 22} ${HY - f.len * 0.7} q22 8 44 0`} fill="none" stroke={S.skin2} strokeWidth={5} strokeLinecap="round" />
              <ellipse cx={f.x} cy={HY - f.len + 34} rx={26} ry={22} fill="#FFE9DC" stroke={S.skin2} strokeWidth={4} />
              {/* garis krim */}
              <rect x={f.x - 22} y={HY - f.len + 30} width={44} height={(f.len - 70) * (i ? line2 : line1)} rx={22} fill="#fff" stroke={S.night} strokeWidth={4} />
              <ellipse cx={f.x - 6} cy={HY - f.len + 50} rx={6} ry={14} fill={S.sky2} opacity={(i ? line2 : line1) > 0.1 ? 0.9 : 0} />
            </g>
          ))}
          {/* nomor jari */}
          {[EV.dua, EV.jari].map((tt, i) => {
            const s = spr(t, tt, 10, 220);
            return s > 0.001 ? (
              <g key={i} transform={`translate(${F[i].x} ${HY - F[i].len - 50}) scale(${s})`}>
                <circle r={34} fill={S.sun2} />
                <text y={13} textAnchor="middle" fontFamily={SERIF} fontWeight={900} fontSize={38} fill="#fff">
                  {i + 1}
                </text>
              </g>
            ) : null;
          })}
          {/* penggaris */}
          <g opacity={ruler} transform={`translate(${HX - 150} 0)`}>
            <rect x={-26} y={HY - 440} width={40} height={400} rx={8} fill={S.sun} stroke={S.night} strokeWidth={4} />
            {Array.from({ length: 21 }, (_, i) => (
              <path key={i} d={`M-26 ${HY - 60 - i * 18} h${i % 5 === 0 ? 22 : 12}`} stroke={S.night} strokeWidth={3} />
            ))}
          </g>
        </g>
        {/* tube menekan */}
        {tube > 0.001 ? (
          <g transform={`translate(${HX + 230 + (1 - tube) * 300} ${HY - 520}) rotate(140)`} opacity={ip(t, [EV.wajah - 0.3, EV.wajah], [1, 0])}>
            <Tube s={0.5} squeeze={Math.max(line1, line2) > 0 && Math.max(line1, line2) < 1 ? 1 : 0} />
          </g>
        ) : null}
        {/* wajah + leher */}
        {face > 0.001 ? (
          <g transform={`translate(790 880) scale(${face * 0.55})`}>
            <FaceS t={t} id="tk" r={280} shield={fFill} glow={fFill} />
            <rect x={-70} y={160} width={140} height={110} fill="url(#sShield)" opacity={nFill * 0.5} />
          </g>
        ) : null}
        <Tag t={t} t0={EV.wajah} x={790} y={1080} text="WAJAH" bg={S.teal} size={26} />
        <Tag t={t} t0={EV.leher} x={790} y={1150} text="+ LEHER" bg={S.teal} size={26} />
        <Foot t={t} t0={EV.sepanjang} text="*patokan praktis yang populer, bukan ukuran resmi" />
      </Stage3>
    </>
  );
};

// ================================================================== 10. CEK LABEL
export const Label: React.FC<P> = ({ t }) => {
  const t0 = EV.pilih - 0.3;
  const tube = spr(t, t0 + 0.1, 13, 130);
  const mx = ip(t, [EV.broad - 0.4, EV.broad, EV.spf2 - 0.2, EV.spf2 + 0.2], [380, 578, 578, 505], E.io);
  const my = ip(t, [EV.broad - 0.4, EV.broad, EV.spf2 - 0.2, EV.spf2 + 0.2], [700, 770, 770, 770], E.io);
  const mag = spr(t, EV.berlabel - 0.1, 12, 170);
  const r1 = spr(t, EV.broad, 12, 170);
  const r2 = spr(t, EV.spf2, 12, 170);
  const ck1 = ip(t, [EV.broad + 0.2, EV.broad + 0.5], [0, 1]);
  const ck2 = ip(t, [EV.tigapuluh, EV.tigapuluh + 0.3], [0, 1]);
  const gauge = ip(t, [EV.spf2, EV.tigapuluh + 0.2], [0, 1], E.io);
  return (
    <>
      <Title3 t={t} t0={t0} kicker="SOLUSI 2 · PILIH" lines={[["Cek", { i: "labelnya" }]]} />
      <Stage3>
        {/* tube berbaring */}
        <g transform={`translate(${520 + (1 - tube) * 600} 770) rotate(-90)`}>
          <Tube s={1.15} />
        </g>
        {mag > 0.001 ? (
          <g transform={`translate(${mx} ${my}) scale(${mag})`}>
            <Magnifier id="lb" r={86}>
              <g transform={`scale(1.7) translate(${-(mx - 520) / 1} ${-(my - 770) / 1}) rotate(-90)`}>
                <Tube s={1.15} />
              </g>
            </Magnifier>
          </g>
        ) : null}
        {/* checklist */}
        {[
          [r1, ck1, "BROAD SPECTRUM", "melindungi dari UVA + UVB", 960],
          [r2, ck2, "SPF MINIMAL 30", "untuk pemakaian harian", 1120],
        ].map(([s, ck, a, b, y], i) =>
          (s as number) > 0.001 ? (
            <g key={i} transform={`translate(${(1 - (s as number)) * -400} 0)`} opacity={Math.min(1, (s as number) * 2)}>
              <rect x={90} y={(y as number) - 66} width={860} height={132} rx={30} fill={S.white} filter="url(#sShadow)" />
              <g transform={`translate(160 ${y})`}>
                <Mark ok r={36} p={ck as number} />
              </g>
              <text x={225} y={(y as number) - 8} fontFamily={SANS} fontWeight={800} fontSize={36} letterSpacing={2} fill={S.night}>
                {a}
              </text>
              <text x={225} y={(y as number) + 38} fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={30} fill={S.ink2}>
                {b}
              </text>
              {i === 0 ? (
                <g transform={`translate(760 ${y})`}>
                  <rect x={-90} y={-14} width={80} height={28} rx={14} fill={S.uvb} opacity={ck as number} />
                  <rect x={0} y={-14} width={80} height={28} rx={14} fill={S.uva} opacity={ck as number} />
                  <text x={-50} y={44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={18} fill={S.uvb}>
                    UVB
                  </text>
                  <text x={40} y={44} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={18} fill={S.uva}>
                    UVA
                  </text>
                </g>
              ) : (
                <g transform={`translate(760 ${y})`}>
                  <rect x={-90} y={-12} width={170} height={24} rx={12} fill={S.sky2} />
                  <rect x={-90} y={-12} width={170 * gauge} height={24} rx={12} fill={S.teal} />
                  <path d="M-34 -24 V24" stroke={S.night} strokeWidth={4} />
                  <text x={-34} y={50} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={20} fill={S.night}>
                    30
                  </text>
                </g>
              )}
            </g>
          ) : null,
        )}
      </Stage3>
    </>
  );
};

// ================================================================== 11. REAPPLY 2 JAM
const Ico: React.FC<{ k: string; t: number }> = ({ k, t }) => {
  if (k === "sun") return <g transform="scale(0.42)"><Sun t={t} r={60} glow={0.4} /></g>;
  if (k === "sweat")
    return (
      <g>
        <path d="M0 -40 Q30 0 30 18 A30 30 0 0 1 -30 18 Q-30 0 0 -40 Z" fill={S.sky} stroke={S.night} strokeWidth={5} />
        <ellipse cx={-10} cy={10} rx={6} ry={10} fill="#fff" />
      </g>
    );
  if (k === "wash")
    return (
      <g>
        <circle r={32} fill={S.skin1} stroke={S.night} strokeWidth={5} />
        {[-24, 0, 24].map((x, i) => (
          <circle key={i} cx={x + Math.sin(t * 6 + i) * 3} cy={-38 - ((t * 60 + i * 12) % 20)} r={7} fill={S.sky} />
        ))}
        <path d="M-12 8 Q0 16 12 8" fill="none" stroke={S.night} strokeWidth={4} strokeLinecap="round" />
      </g>
    );
  return (
    <g>
      <path d="M-30 -36 H10 Q30 -36 30 -16 V-6" fill="none" stroke={S.storm} strokeWidth={12} strokeLinecap="round" />
      {[0, 1, 2].map((i) => (
        <circle key={i} cx={30} cy={8 + ((t * 80 + i * 14) % 42)} r={6} fill={S.sky} />
      ))}
      <path d="M-34 40 Q0 20 34 40" fill="none" stroke={S.skin2} strokeWidth={12} strokeLinecap="round" />
    </g>
  );
};
export const Reapply: React.FC<P> = ({ t }) => {
  const t0 = EV.kalau3 - 0.2;
  const dial = spr(t, t0 + 0.1, 13, 120);
  const sweep = ip(t, [EV.ulangi, EV.jam + 0.2], [0, 1], E.io);
  const done = spr(t, EV.jam, 10, 200);
  const CX = 540, CY = 900, R = 190;
  const ICONS: [string, string, number, number, number][] = [
    ["sun", "DI LUAR", EV.luar, 190, 700],
    ["sweat", "BERKERINGAT", EV.keringat, 890, 700],
    ["wash", "CUCI MUKA", EV.cuci, 190, 1110],
    ["tap", "WUDU", EV.wudu, 890, 1110],
  ];
  const ang = sweep * 120; // 2 jam = 60° per jam pada jam 12 jam -> 2 jam = 60°; tampilkan 120 menit sebagai sektor 1/6
  const sector = (deg: number) => {
    const a = ((deg - 90) * Math.PI) / 180;
    const large = deg > 180 ? 1 : 0;
    return `M${CX} ${CY} L${CX} ${CY - R + 14} A${R - 14} ${R - 14} 0 ${large} 1 ${CX + Math.cos(a) * (R - 14)} ${CY + Math.sin(a) * (R - 14)} Z`;
  };
  return (
    <>
      <Title3 t={t} t0={t0} kicker="SOLUSI 3 · ULANGI" lines={[["Reapply tiap", { i: "2_jam" }]]} />
      <Stage3>
        <g transform={`translate(${CX} ${CY}) scale(${dial}) translate(${-CX} ${-CY})`} opacity={Math.min(1, dial * 2)}>
          <circle cx={CX} cy={CY} r={R + 26} fill={S.white} filter="url(#sShadow)" />
          <circle cx={CX} cy={CY} r={R} fill={S.paper} stroke={S.night} strokeWidth={8} />
          {sweep > 0 ? <path d={sector(ang * 0.5)} fill={S.sun} opacity={0.55} /> : null}
          {Array.from({ length: 12 }, (_, i) => {
            const a = (i / 12) * Math.PI * 2;
            return <path key={i} d={`M${CX + Math.sin(a) * (R - 18)} ${CY - Math.cos(a) * (R - 18)} L${CX + Math.sin(a) * (R - (i % 3 ? 34 : 48))} ${CY - Math.cos(a) * (R - (i % 3 ? 34 : 48))}`} stroke={S.night} strokeWidth={i % 3 ? 4 : 8} strokeLinecap="round" />;
          })}
          {/* jarum jam (bergerak 2 jam = 60°) */}
          <path d={`M${CX} ${CY} L${CX + Math.sin((ang * 0.5 * Math.PI) / 180) * 110} ${CY - Math.cos((ang * 0.5 * Math.PI) / 180) * 110}`} stroke={S.night} strokeWidth={12} strokeLinecap="round" />
          <path d={`M${CX} ${CY} L${CX + Math.sin(((ang * 6 + t * 30) * Math.PI) / 180) * 150} ${CY - Math.cos(((ang * 6 + t * 30) * Math.PI) / 180) * 150}`} stroke={S.sun2} strokeWidth={7} strokeLinecap="round" />
          <circle cx={CX} cy={CY} r={14} fill={S.night} />
          {/* panah putar */}
          <g transform={`translate(${CX} ${CY}) rotate(${t * 40})`} opacity={done}>
            <path d={`M0 ${-(R + 52)} A${R + 52} ${R + 52} 0 0 1 ${(R + 52) * 0.87} ${-(R + 52) * 0.5}`} fill="none" stroke={S.teal} strokeWidth={10} strokeLinecap="round" />
            <path d={`M${(R + 52) * 0.87} ${-(R + 52) * 0.5} l-30 -4 l20 -26 Z`} fill={S.teal} />
          </g>
        </g>
        {done > 0.001 ? (
          <g transform={`translate(${CX} ${CY + R + 68}) scale(${done})`}>
            <rect x={-110} y={-36} width={220} height={72} rx={36} fill={S.night} />
            <text y={14} textAnchor="middle" fontFamily={SERIF} fontWeight={900} fontSize={40} fill={S.sun}>
              2 JAM
            </text>
          </g>
        ) : null}
        {ICONS.map(([k, lbl, tt, x, y], i) => {
          const s = spr(t, tt - 0.05, 11, 190);
          return s > 0.001 ? (
            <g key={i} transform={`translate(${x} ${y}) scale(${s})`}>
              <circle r={78} fill={S.white} filter="url(#sShadow)" />
              <Ico k={k} t={t} />
              <rect x={-95} y={92} width={190} height={46} rx={23} fill={S.night} />
              <text y={124} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={1.5} fill={S.paper}>
                {lbl}
              </text>
            </g>
          ) : null;
        })}
      </Stage3>
    </>
  );
};

// ================================================================== 12. INGAT: BUKAN CUMA KE PANTAI
const Place: React.FC<{ k: string; t: number }> = ({ k, t }) => {
  if (k === "kampus")
    return (
      <g>
        <rect x={-100} y={-40} width={200} height={110} fill="#F4E3CF" stroke={S.night} strokeWidth={5} />
        <path d="M-120 -40 L0 -110 L120 -40 Z" fill={S.coral} stroke={S.night} strokeWidth={5} strokeLinejoin="round" />
        {[-60, -20, 20, 60].map((x) => (
          <rect key={x} x={x - 9} y={-20} width={18} height={90} fill="#E2CBB0" />
        ))}
        <path d="M0 -110 V-160" stroke={S.night} strokeWidth={5} />
        <path d={`M0 -160 L${40 + Math.sin(t * 6) * 5} -148 L0 -136 Z`} fill={S.sun2} />
      </g>
    );
  if (k === "kantor")
    return (
      <g>
        <rect x={-110} y={-110} width={110} height={110} rx={8} fill={S.sky} stroke={S.night} strokeWidth={5} />
        <path d="M-55 -110 V0 M-110 -55 H0" stroke={S.night} strokeWidth={4} />
        <circle cx={-80} cy={-80} r={16} fill={S.sun} />
        <rect x={20} y={-70} width={100} height={70} rx={8} fill={S.night} />
        <rect x={60} y={0} width={20} height={20} fill={S.night} />
        <rect x={-120} y={20} width={250} height={16} rx={6} fill={S.tan} />
        <path d="M-110 36 V80 M120 36 V80" stroke={S.tan} strokeWidth={10} />
      </g>
    );
  if (k === "rebahan")
    return (
      <g>
        <rect x={-120} y={-120} width={120} height={120} rx={8} fill={S.sky} stroke={S.night} strokeWidth={5} />
        <circle cx={-60} cy={-60} r={22} fill="url(#sCore)" />
        <path d="M-60 -120 V0 M-120 -60 H0" stroke={S.night} strokeWidth={4} />
        {[0, 1, 2].map((i) => (
          <path key={i} d={`M${-20 + i * 30} ${-20 + i * 10} L${50 + i * 30} ${50 + i * 10}`} stroke={S.sun} strokeWidth={6} strokeLinecap="round" opacity={0.5 + 0.3 * Math.sin(t * 5 + i)} />
        ))}
        <rect x={-100} y={30} width={230} height={50} rx={20} fill={S.coral} />
        <circle cx={-70} cy={22} r={22} fill={S.skin1} stroke={S.night} strokeWidth={4} />
        <rect x={-50} y={10} width={150} height={30} rx={15} fill={S.night2} />
      </g>
    );
  // pantai
  return (
    <g>
      <rect x={-200} y={-120} width={400} height={240} fill={S.sky2} />
      <rect x={-200} y={30} width={400} height={50} fill={S.sky} />
      <rect x={-200} y={70} width={400} height={50} fill="#F6DDB0" />
      <g transform="translate(110 -60)">
        <Sun t={t} r={34} glow={0.5} />
      </g>
      <path d="M-80 100 L-80 -20" stroke={S.night} strokeWidth={6} />
      <path d="M-170 -10 Q-80 -110 10 -10 Z" fill={S.coral} stroke={S.night} strokeWidth={5} />
    </g>
  );
};
export const Ingat: React.FC<P> = ({ t }) => {
  const t0 = EV.ingat - 0.15;
  const beach = spr(t, t0 + 0.15, 13, 130);
  const strike = ip(t, [EV.pantai + 0.1, EV.pantai + 0.5], [0, 1], E.io);
  const shrink = ip(t, [EV.kulitmu - 0.2, EV.kulitmu + 0.5], [0, 1], E.io);
  const PL: [string, string, number][] = [
    ["kampus", "KE KAMPUS", EV.kampus],
    ["kantor", "KE KANTOR", EV.kantor],
    ["rebahan", "DEKAT JENDELA", EV.rebahan],
  ];
  const shield = ip(t, [EV.jendela2, EV.jendela2 + 0.5], [0, 1]);
  return (
    <>
      <Title3 t={t} t0={t0} kicker="INGAT" lines={[["Bukan cuma", { i: "ke_pantai" }]]} />
      <Stage3>
        <g transform={`translate(540 ${ip(shrink, [0, 1], [900, 722])}) scale(${(0.6 + 0.4 * beach) * (1 - shrink * 0.48)}) rotate(${-3 + (1 - beach) * -10})`} opacity={Math.min(1, beach * 2)}>
          <rect x={-230} y={-150} width={460} height={300} rx={18} fill={S.white} filter="url(#sShadow)" />
          <clipPath id="bch">
            <rect x={-210} y={-130} width={420} height={240} rx={10} />
          </clipPath>
          <g clipPath="url(#bch)">
            <Place k="pantai" t={t} />
          </g>
          <text x={0} y={140} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={26} fill={S.ink2}>
            cuma pas ke pantai?
          </text>
          <path d="M-240 0 L240 0" stroke={S.red} strokeWidth={16} strokeLinecap="round" strokeDasharray={480} strokeDashoffset={480 * (1 - strike)} />
        </g>
        {PL.map(([k, lbl, tt], i) => {
          const s = spr(t, tt - 0.15, 12, 160);
          const x = 70 + i * 280;
          return s > 0.001 ? (
            <g key={k} transform={`translate(${x + 130} ${1010 + (1 - s) * 240}) rotate(${(i - 1) * 3 * s})`} opacity={Math.min(1, s * 2)}>
              <rect x={-130} y={-160} width={260} height={320} rx={28} fill={S.white} filter="url(#sShadow)" />
              <g transform="translate(0 -40) scale(0.8)">
                <Place k={k} t={t} />
              </g>
              <text y={118} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={1.5} fill={S.night}>
                {lbl}
              </text>
              {shield > 0 ? (
                <g transform={`translate(96 -130) scale(${spr(t, EV.jendela2 + i * 0.1, 10, 220)})`}>
                  <path d="M0 -34 L30 -22 V4 Q30 28 0 40 Q-30 28 -30 4 V-22 Z" fill={S.teal} stroke="#fff" strokeWidth={5} />
                  <path d="M-12 2 L-3 12 L14 -8" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
                </g>
              ) : null}
            </g>
          ) : null;
        })}
        <Tag t={t} t0={EV.kulitmu + 0.2} x={540} y={1222} text="KULITMU BUTUH PERLINDUNGAN" bg={S.teal} size={26} />
      </Stage3>
    </>
  );
};

// ================================================================== 13. CTA
export const Cta: React.FC<P> = ({ t }) => {
  const t0 = EV.sekarang - 0.2;
  const a = spr(t, EV.reapply - 0.3, 12, 150);
  const b = spr(t, EV.oles - 0.3, 12, 150);
  const vs = spr(t, EV.atau, 9, 240);
  const cm = spr(t, EV.seharian + 0.4, 12, 170);
  const CARD = (x: number, s: number, col: string, top: string, main: string, icon: React.ReactNode, rot: number) =>
    s > 0.001 ? (
      <g transform={`translate(${x} 900) rotate(${rot * s}) scale(${s})`} opacity={Math.min(1, s * 2)}>
        <rect x={-200} y={-250} width={400} height={500} rx={40} fill={S.white} filter="url(#sShadow)" />
        <rect x={-200} y={-250} width={400} height={170} rx={40} fill={col} />
        <rect x={-200} y={-120} width={400} height={40} fill={col} />
        <g transform="translate(0 -165)">{icon}</g>
        <text y={20} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} letterSpacing={4} fill={S.ink2}>
          {top}
        </text>
        {main.split(" ").map((w, i, arr) => (
          <text key={i} y={95 + i * 66 - (arr.length - 2) * 20} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={60} fill={S.night}>
            {w}
          </text>
        ))}
      </g>
    ) : null;
  return (
    <>
      <Title3 t={t} t0={t0} kicker="KAMU YANG MANA?" lines={[["Tim mana", { i: "kamu?" }]]} />
      <Stage3>
        {CARD(
          290, a, S.teal, "TIM", "rajin reapply",
          <g>
            <circle r={52} fill="#fff" opacity={0.25} />
            <g transform={`rotate(${t * 90})`}>
              <path d="M0 -34 A34 34 0 1 1 -32 12" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" />
              <path d="M-32 12 l-14 -18 l24 -2 Z" fill="#fff" />
            </g>
          </g>,
          -4,
        )}
        {CARD(
          790, b, S.sun2, "TIM", "sekali oles",
          <g transform="rotate(-30) scale(0.32)">
            <Tube s={1} />
          </g>,
          4,
        )}
        {vs > 0.001 ? (
          <g transform={`translate(540 900) scale(${vs}) rotate(${(1 - vs) * 90})`}>
            <circle r={70} fill={S.night} stroke="#fff" strokeWidth={8} />
            <text y={20} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={60} fill={S.sun}>
              vs
            </text>
          </g>
        ) : null}
        {cm > 0.001 ? (
          <g transform={`translate(540 1225) scale(${cm})`}>
            <rect x={-330} y={-44} width={660} height={88} rx={44} fill={S.night} />
            <path d="M-270 -14 h44 a10 10 0 0 1 10 10 v22 a10 10 0 0 1 -10 10 h-24 l-14 12 v-12 h-6 a10 10 0 0 1 -10 -10 v-22 a10 10 0 0 1 10 -10 Z" fill={S.sun} />
            <text x={30} y={12} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={32} letterSpacing={1} fill={S.paper}>
              Jawab di komentar ya!
            </text>
          </g>
        ) : null}
      </Stage3>
    </>
  );
};
