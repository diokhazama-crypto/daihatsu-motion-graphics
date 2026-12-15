// Adegan 1-6: hook, keliru, mitos, salah, uva, efek
import React from "react";
import { Callout, Cloud, E, EV, FaceS, Mark, Ray, S, SANS, SERIF, Stage3, Sun, Tag, Title3, Tube, ip, rnd, spr } from "./kit";

type P = { t: number };

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const enter = spr(t, 0.05, 14, 120);
  const tubeIn = spr(t, EV.sunscreen - 0.25, 12, 150);
  const squeeze = ip(t, [EV.sunscreen, EV.sunscreen + 0.25, EV.sunscreen + 0.6], [0, 1, 0]);
  const blob = ip(t, [EV.sunscreen + 0.15, EV.sunscreen + 0.55], [0, 1], E.in);
  const glow = ip(t, [EV.sunscreen + 0.5, EV.sunscreen + 1.0], [0, 1]) * ip(t, [EV.kusam - 0.3, EV.kusam + 0.3], [1, 0]);
  const rays = ip(t, [EV.tapi - 0.1, EV.tapi + 0.6], [0, 1], E.io);
  const dull = ip(t, [EV.kusam - 0.1, EV.kusam + 0.6], [0, 1]);
  const patch = ip(t, [EV.belang - 0.1, EV.belang + 0.5], [0, 1]);
  const spots = ip(t, [EV.muncul, EV.flek + 0.7], [0, 1], E.io);
  const cam = 1 + ip(t, [0, 6.3], [0, 0.06], E.io);
  return (
    <>
      <Title3 t={t} t0={0.05} kicker="SKIN CHECK" lines={[["Udah pakai", { i: "sunscreen," }], ["kok tetap", { i: "kusam?" }]]} />
      <Stage3>
        <g transform={`translate(540 925) scale(${cam * (0.7 + 0.3 * enter)})`} opacity={Math.min(1, enter * 2)}>
          <g transform="translate(300 -150)">
            <Sun t={t} r={60} />
          </g>
          {[0, 1, 2].map((i) => (
            <Ray key={i} t={t + i * 0.3} x1={250 - i * 10} y1={-110 + i * 40} x2={20 - i * 40} y2={-60 + i * 60} p={rays} color={i === 1 ? S.uvb : S.uva} amp={10} wl={46} w={5} o={0.9} />
          ))}
          <FaceS t={t} id="hook" r={262} dull={dull} patch={patch} spots={spots} glow={glow} />
          {/* krim mendarat di pipi */}
          {blob > 0 && blob < 1 ? <circle cx={90 + (1 - blob) * 200} cy={40 - Math.sin(blob * Math.PI) * 120} r={14} fill="#fff" stroke={S.night} strokeWidth={3} /> : null}
          {blob >= 1 ? <ellipse cx={90} cy={40} rx={22 * (1 - glow * 0.6)} ry={10} fill="#fff" opacity={1 - glow} /> : null}
        </g>
        {tubeIn > 0.001 ? (
          <g transform={`translate(${880 + (1 - tubeIn) * 300} 1080) rotate(${-128 + (1 - tubeIn) * 30})`} opacity={ip(t, [EV.kusam - 0.4, EV.kusam], [1, 0])}>
            <Tube s={0.62} squeeze={squeeze} />
          </g>
        ) : null}
        <Callout t={t} t0={EV.kusam} x={450} y={800} lx={232} ly={800} n="1" text="KUSAM" color={S.storm} size={28} />
        <Callout t={t} t0={EV.belang} x={640} y={905} lx={720} ly={1222} n="2" text="BELANG" color={S.tan} size={28} />
        <Callout t={t} t0={EV.flek} x={470} y={915} lx={300} ly={1222} n="3" text="FLEK" color={S.spot} size={28} />
      </Stage3>
    </>
  );
};

// ================================================================== 2. KELIRU
const ROWS: [string, string][] = [
  ["KAPAN DIPAKAI?", "cuma pas panas?"],
  ["BERAPA BANYAK?", "asal oles tipis?"],
  ["DIULANG?", "sekali buat seharian?"],
];
export const Keliru: React.FC<P> = ({ t }) => {
  const t0 = EV.jangan - 0.15;
  const scan = ip(t, [EV.cara, EV.keliru + 0.2], [0, 1], E.io);
  return (
    <>
      <Title3 t={t} t0={t0} kicker="JANGAN-JANGAN…" lines={[[{ i: "Cara pakainya" }], ["yang keliru?"]]} />
      <Stage3>
        {ROWS.map(([a, b], i) => {
          const y = 690 + i * 175;
          const s = spr(t, t0 + 0.3 + i * 0.16, 14, 150);
          const bad = t > EV.keliru + i * 0.14;
          const bp = spr(t, EV.keliru + i * 0.14, 9, 220);
          return (
            <g key={i} transform={`translate(${(1 - s) * 400} 0)`} opacity={Math.min(1, s * 1.5)}>
              <rect x={90} y={y} width={830} height={140} rx={30} fill={S.white} filter="url(#sShadow)" />
              <rect x={90} y={y} width={14} height={140} rx={7} fill={bad ? S.red : S.sun} />
              <text x={140} y={y + 60} fontFamily={SANS} fontWeight={800} fontSize={34} letterSpacing={2} fill={S.night}>
                {a}
              </text>
              <text x={140} y={y + 106} fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={34} fill={S.ink2}>
                {b}
              </text>
              <g transform={`translate(845 ${y + 70})`}>
                {bad ? (
                  <g transform={`scale(${bp}) rotate(${(1 - bp) * -90})`}>
                    <Mark ok={false} r={34} />
                  </g>
                ) : (
                  <g>
                    <circle r={34} fill={S.sky2} />
                    <text y={14} textAnchor="middle" fontFamily={SERIF} fontWeight={900} fontSize={42} fill={S.night}>
                      ?
                    </text>
                  </g>
                )}
              </g>
            </g>
          );
        })}
        {/* garis pindai */}
        {scan > 0 && scan < 1 ? (
          <g opacity={Math.sin(scan * Math.PI)}>
            <rect x={70} y={660 + scan * 540} width={870} height={6} rx={3} fill={S.sun2} />
            <rect x={70} y={630 + scan * 540} width={870} height={36} fill={S.sun} opacity={0.18} />
          </g>
        ) : null}
      </Stage3>
    </>
  );
};

// ================================================================== 3. MITOS
const Room: React.FC<{ t: number }> = ({ t }) => (
  <g>
    <rect x={-190} y={-190} width={380} height={380} rx={26} fill="#FCEBD7" />
    <rect x={-190} y={110} width={380} height={80} fill="#E8C8A6" />
    {/* jendela */}
    <rect x={-120} y={-150} width={170} height={190} rx={10} fill={S.sky} stroke={S.night} strokeWidth={6} />
    <g transform="translate(-35 -55)">
      <circle r={42} fill="url(#sCore)" />
    </g>
    <path d="M-35 -150 V40 M-120 -55 H50" stroke={S.night} strokeWidth={6} />
    <rect x={-120} y={-150} width={170} height={190} rx={10} fill="url(#sGlass)" />
    {/* sofa */}
    <rect x={-40} y={60} width={210} height={70} rx={22} fill={S.coral} />
    <rect x={-50} y={20} width={50} height={110} rx={20} fill="#E2474C" />
    <rect x={130} y={20} width={50} height={110} rx={20} fill="#E2474C" />
    {/* tanaman */}
    <rect x={100} y={-40} width={44} height={50} rx={8} fill={S.night2} />
    <path d={`M122 -40 Q${100 + Math.sin(t * 2) * 4} -110 80 -120 M122 -40 Q130 -120 ${160 + Math.sin(t * 2 + 1) * 4} -130`} stroke={S.teal} strokeWidth={10} fill="none" strokeLinecap="round" />
  </g>
);
const Overcast: React.FC<{ t: number; c: number }> = ({ t, c }) => (
  <g>
    <rect x={-190} y={-190} width={380} height={380} rx={26} fill={`rgb(${180 - c * 40}, ${205 - c * 40}, ${232 - c * 40})`} />
    <g transform={`translate(${40 - c * 30} -60)`}>
      <Sun t={t} r={52} glow={1 - c * 0.6} />
    </g>
    <g transform={`translate(${-260 + c * 230} -40)`}>
      <Cloud s={0.9} fill="#EEF2F7" />
    </g>
    <g transform={`translate(${280 - c * 220} 40)`}>
      <Cloud s={0.75} fill="#D5DCE7" />
    </g>
    <rect x={-190} y={120} width={380} height={70} fill="#8FA7A0" />
  </g>
);
export const Mitos: React.FC<P> = ({ t }) => {
  const t0 = EV.banyak - 0.2;
  const a = spr(t, EV.banyak + 0.2, 14, 140);
  const b = spr(t, EV.cuaca - 0.25, 14, 140);
  const c = ip(t, [EV.cuaca, EV.mendung + 0.6], [0, 1], E.io);
  return (
    <>
      <Title3 t={t} t0={t0} kicker="MITOS" lines={[["Di dalam ruangan"], ["atau", { i: "mendung?" }]]} />
      <Stage3>
        <g transform={`translate(300 ${930 + (1 - a) * 300}) rotate(${(1 - a) * -10 - 2})`} opacity={Math.min(1, a * 2)}>
          <g filter="url(#sShadow)">
            <Room t={t} />
          </g>
          <text x={0} y={250} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} letterSpacing={3} fill={S.night}>
            DI DALAM RUANGAN
          </text>
        </g>
        <g transform={`translate(780 ${930 + (1 - b) * 300}) rotate(${(1 - b) * 10 + 2})`} opacity={Math.min(1, b * 2)}>
          <g filter="url(#sShadow)">
            <clipPath id="ovc">
              <rect x={-190} y={-190} width={380} height={380} rx={26} />
            </clipPath>
            <g clipPath="url(#ovc)">
              <Overcast t={t} c={c} />
            </g>
          </g>
          <text x={0} y={250} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} letterSpacing={3} fill={S.night}>
            CUACA MENDUNG
          </text>
        </g>
        {/* gelembung "nggak perlu" */}
        {[300, 780].map((x, i) => {
          const s = spr(t, EV.nggak2 + i * 0.12, 11, 200);
          return s > 0.001 ? (
            <g key={i} transform={`translate(${x} 700) scale(${s})`}>
              <rect x={-170} y={-44} width={340} height={88} rx={44} fill={S.white} filter="url(#sShadow)" />
              <path d="M-20 40 L0 70 L20 40 Z" fill={S.white} />
              <text x={0} y={12} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={34} fill={S.night}>
                “nggak perlu, ah”
              </text>
            </g>
          ) : null;
        })}
      </Stage3>
    </>
  );
};

// ================================================================== 4. SALAH
export const Salah: React.FC<P> = ({ t }) => {
  const t0 = EV.salah - 0.04;
  const p = spr(t, t0, 9, 260);
  const crack = ip(t, [t0 + 0.02, t0 + 0.25], [0, 1], E.out5);
  const shake = Math.max(0, 1 - (t - t0) / 0.4) * Math.sin((t - t0) * 90) * 16;
  const letters = "Salah!".split("");
  return (
    <div style={{ position: "absolute", inset: 0, transform: `translate(${shake}px, ${shake * 0.4}px)` }}>
      <Stage3>
        <rect width={1080} height={1920} fill={S.red} />
        <circle cx={540} cy={880} r={300 + crack * 700} fill="none" stroke="#fff" strokeWidth={40 * (1 - crack)} opacity={0.4} />
        {/* retakan kaca */}
        {Array.from({ length: 11 }, (_, i) => {
          const ang = (i / 11) * Math.PI * 2 + rnd(`ck${i}`) * 0.4;
          const L = (380 + rnd(`cl${i}`) * 520) * crack;
          const mx = 540 + Math.cos(ang + 0.15) * L * 0.5;
          const my = 880 + Math.sin(ang + 0.15) * L * 0.5;
          return (
            <path key={i} d={`M540 880 L${mx} ${my} L${540 + Math.cos(ang) * L} ${880 + Math.sin(ang) * L}`} fill="none" stroke="#fff" strokeWidth={4} opacity={0.55} />
          );
        })}
        <text x={540} y={1180} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={34} letterSpacing={8} fill="#fff" opacity={ip(t, [t0 + 0.2, t0 + 0.5], [0, 0.9])}>
          SINAR UV TETAP MASUK
        </text>
      </Stage3>
      <div style={{ position: "absolute", left: 0, right: 0, top: 690, textAlign: "center", whiteSpace: "nowrap" }}>
        {letters.map((ch, i) => {
          const q = spr(t, t0 + i * 0.035, 10, 240);
          return (
            <span
              key={i}
              style={{
                display: "inline-block", fontFamily: SERIF, fontStyle: "italic", fontWeight: 900, fontSize: 250, color: "#fff",
                transform: `translateY(${(1 - q) * 160}px) scale(${0.6 + 0.4 * q}) rotate(${(1 - q) * 20}deg)`, opacity: Math.min(1, q * 2),
                textShadow: "0 18px 0 rgba(120,10,25,0.35)",
              }}
            >
              {ch}
            </span>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 620, height: 8, display: "flex", justifyContent: "center" }}>
        <div style={{ width: 600 * p, height: 8, borderRadius: 4, background: "#fff", opacity: 0.85 }} />
      </div>
    </div>
  );
};

// ================================================================== 5. UVA (diagram lapisan)
export const Uva: React.FC<P> = ({ t }) => {
  const t0 = EV.sinar - 0.15;
  const sunIn = spr(t, t0 + 0.05, 14, 120);
  const pA = ip(t, [EV.uva, EV.uva + 1.4], [0, 1], E.io);
  const cloud = spr(t, EV.awan - 0.35, 14, 130);
  const glass = spr(t, EV.kaca - 0.3, 14, 130);
  const pass1 = ip(t, [EV.awan, EV.awan + 0.6], [0, 1], E.io);
  const pass2 = ip(t, [EV.kaca, EV.kaca + 0.7], [0, 1], E.io);
  // posisi lapisan
  const YC = 820, YG = 975, YS = 1110;
  const lanes = [250, 450, 650, 850];
  return (
    <>
      <Title3 t={t} t0={t0} dark kicker="FAKTA" lines={[["UVA tembus"], [{ i: "awan & kaca" }]]} />
      <Stage3>
        {/* matahari */}
        <g transform={`translate(${880} ${640 - (1 - sunIn) * 200})`} opacity={sunIn}>
          <Sun t={t} r={60} />
        </g>
        {/* legenda */}
        <Tag t={t} t0={EV.uva - 0.1} x={200} y={655} text="UVA" bg={S.uva} size={26} />
        <Tag t={t} t0={EV.uva + 0.1} x={380} y={655} text="UVB" bg={S.uvb} size={26} />
        {/* sinar UVA: tembus semua lapisan */}
        {lanes.map((x, i) => {
          const top = 700;
          const yEnd = top + (YC - top) * pA + (YG - YC) * pass1 + (YS + 60 - YG) * pass2;
          return (
            <Ray key={`a${i}`} t={t + i * 0.2} x1={x} y1={top} x2={x} y2={Math.max(top + 1, yEnd)} p={1} color={S.uva} amp={13} wl={70} w={6} />
          );
        })}
        {/* sinar UVB: berhenti di kaca */}
        {lanes.slice(0, 3).map((x, i) => {
          const top = 700;
          const xx = x + 100;
          const yEnd = top + (YC - top) * pA + (YG - 26 - YC) * pass1;
          return (
            <Ray key={`b${i}`} t={t + i * 0.25} x1={xx} y1={top} x2={xx} y2={Math.max(top + 1, yEnd)} p={1} color={S.uvb} amp={7} wl={28} w={5} o={glass > 0.5 ? 1 - pass2 * 0.5 : 1} />
          );
        })}
        {/* awan */}
        <g opacity={Math.min(1, cloud * 1.5)} transform={`translate(${(1 - cloud) * -500} 0)`}>
          {[160, 470, 780].map((x, i) => (
            <g key={i} transform={`translate(${x + Math.sin(t + i) * 10} ${YC})`}>
              <Cloud s={0.95} fill="#DCE3EE" o={0.88} />
            </g>
          ))}
        </g>
        <Tag t={t} t0={EV.awan + 0.35} x={690} y={YC - 112} text="TEMBUS" bg={S.uva} size={24} />
        {/* kaca jendela */}
        <g opacity={glass} transform={`translate(0 ${(1 - glass) * 60})`}>
          <rect x={60} y={YG - 26} width={900} height={52} rx={10} fill="url(#sGlass)" stroke="#CFE8FF" strokeWidth={4} />
          {[0, 1, 2, 3, 4].map((i) => (
            <path key={i} d={`M${120 + i * 190} ${YG + 18} L${160 + i * 190} ${YG - 18}`} stroke="#fff" strokeWidth={5} opacity={0.7} />
          ))}
          <text x={80} y={YG - 40} fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={3} fill={S.sky2}>
            KACA JENDELA
          </text>
        </g>
        <Tag t={t} t0={EV.kaca + 0.55} x={720} y={YG + 72} text="UVB banyak tertahan" bg={S.uvb} size={22} />
        {/* kulit */}
        <g transform={`translate(0 ${YS})`} opacity={ip(t, [t0 + 0.2, t0 + 0.7], [0, 1])}>
          <rect x={60} y={0} width={900} height={50} rx={14} fill="url(#sEpi)" />
          <rect x={60} y={50} width={900} height={70} fill="url(#sDerm)" />
          <rect x={60} y={0} width={900} height={120} rx={14} fill="none" stroke="#fff" strokeOpacity={0.5} strokeWidth={3} />
          <text x={80} y={-12} fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={3} fill={S.skin1}>
            KULIT
          </text>
        </g>
        {/* kilau di titik masuk kulit */}
        {lanes.map((x, i) =>
          pass2 > 0.9 ? <circle key={i} cx={x} cy={YS + 70} r={16 + 6 * Math.sin(t * 8 + i)} fill={S.uva} opacity={0.45} /> : null,
        )}
      </Stage3>
    </>
  );
};

// ================================================================== 6. EFEK (penampang kulit, zoom)
export const Efek: React.FC<P> = ({ t }) => {
  const t0 = EV.sinar2 - 0.15;
  const zoom = ip(t, [t0, t0 + 1.2], [1.25, 1], E.out);
  const rays = ip(t, [EV.berperan - 0.2, EV.berperan + 0.6], [0, 1], E.io);
  const brk = ip(t, [EV.penuaan, EV.penuaan + 0.6], [0, 1]);
  const mel = ip(t, [EV.flek2 - 0.2, EV.flek2 + 0.6], [0, 1], E.io);
  const dull = ip(t, [EV.kusam2, EV.kusam2 + 0.5], [0, 1]);
  const X0 = 90, X1 = 990, Y0 = 640, YE = 760, YD = 1040;
  return (
    <>
      <Title3 t={t} t0={t0} dark kicker="EFEKNYA" lines={[["Bikin", { i: "kusam & flek" }]]} size={88} />
      <Stage3>
        <g transform={`translate(540 860) scale(${zoom}) translate(-540 -860)`}>
          <clipPath id="skc">
            <rect x={X0} y={Y0} width={X1 - X0} height={YD - Y0} rx={34} />
          </clipPath>
          <g clipPath="url(#skc)">
            <rect x={X0} y={Y0} width={X1 - X0} height={YD - Y0} fill="url(#sDerm)" />
            {/* epidermis bergelombang */}
            <path
              d={`M${X0} ${Y0} H${X1} V${YE} ${Array.from({ length: 10 }, (_, i) => `Q${X1 - i * 90 - 45} ${YE + (i % 2 ? -26 : 26)} ${X1 - (i + 1) * 90} ${YE}`).join(" ")} Z`}
              fill="url(#sEpi)"
            />
            <rect x={X0} y={Y0} width={X1 - X0} height={22} fill="#9C8F88" opacity={dull * 0.6} />
            {/* kolagen */}
            {Array.from({ length: 7 }, (_, i) => {
              const y = YE + 70 + i * 34;
              const segs = 6;
              return Array.from({ length: segs }, (_, j) => {
                const xs = X0 + 30 + j * 150;
                const gap = brk * (rnd(`kg${i}${j}`) > 0.45 ? 1 : 0.2);
                const drop = gap * (rnd(`kd${i}${j}`) - 0.5) * 30;
                return (
                  <path
                    key={`${i}-${j}`}
                    d={`M${xs + gap * 18} ${y + drop} q35 -18 70 0 t70 0`}
                    transform={`translate(0 ${drop}) rotate(${gap * (rnd(`kr${i}${j}`) - 0.5) * 30} ${xs + 70} ${y})`}
                    fill="none" stroke={brk > 0.5 ? "#E7B1A0" : "#FFE2D6"} strokeWidth={9} strokeLinecap="round" opacity={0.9 - gap * 0.35}
                  />
                );
              });
            })}
            {/* melanin naik jadi flek */}
            {Array.from({ length: 9 }, (_, i) => {
              const x = X0 + 70 + i * 100 + rnd(`mx${i}`) * 30;
              const y = YE + 30 - mel * (60 + rnd(`my${i}`) * 30);
              const r = 8 + mel * (6 + rnd(`mr${i}`) * 12);
              return <circle key={i} cx={x} cy={Math.max(Y0 + 18, y)} r={r} fill={S.spot} opacity={0.35 + mel * 0.5} />;
            })}
            {/* sinar UVA menembus sampai dermis */}
            {[200, 420, 640, 860].map((x, i) => (
              <Ray key={i} t={t + i * 0.2} x1={x} y1={Y0 - 10} x2={x} y2={YD - 30} p={rays} color={S.uva} amp={12} wl={70} w={6} />
            ))}
          </g>
          <rect x={X0} y={Y0} width={X1 - X0} height={YD - Y0} rx={34} fill="none" stroke="#fff" strokeOpacity={0.6} strokeWidth={4} />
          <text x={X0 + 24} y={Y0 + 52} fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={3} fill={S.night} opacity={0.7}>
            EPIDERMIS
          </text>
          <text x={X0 + 24} y={YD - 24} fontFamily={SANS} fontWeight={800} fontSize={22} letterSpacing={3} fill={S.night} opacity={0.7}>
            DERMIS · KOLAGEN
          </text>
        </g>
        {/* tiga kartu efek */}
        {[
          ["PENUAAN", "DINI", EV.penuaan, S.uva],
          ["FLEK", "HITAM", EV.flek2, S.spot],
          ["KULIT", "KUSAM", EV.kusam2, S.storm],
        ].map(([a, b, tt, col], i) => {
          const s = spr(t, (tt as number) + 0.1, 12, 170);
          const x = 90 + i * 305;
          return s > 0.001 ? (
            <g key={i} transform={`translate(${x + 140} 1160) scale(${s}) translate(${-140} 0)`} opacity={Math.min(1, s * 2)}>
              <rect x={0} y={-70} width={280} height={140} rx={28} fill={S.paper} />
              <rect x={0} y={-70} width={280} height={12} rx={6} fill={col as string} />
              <text x={140} y={-8} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} letterSpacing={2} fill={S.night}>
                {a}
              </text>
              <text x={140} y={40} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={900} fontSize={38} fill={col as string}>
                {b}
              </text>
            </g>
          ) : null;
        })}
      </Stage3>
    </>
  );
};
