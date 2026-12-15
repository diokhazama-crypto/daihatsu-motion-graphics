// Adegan 8-16: solusi AHA/BHA/PHA, cara kerja masing-masing, produk, pemula, 3 langkah, lantai, CTA
import React from "react";
import { AbsoluteFill } from "remotion";
import { C, Check, Chip, E, EV, Face, Glass, Molecule, Pop, SANS, SERIF, Title, ip, rnd, spr } from "./kit";
import { Stage } from "./scenes1";

type P = { t: number };
const ACID = [
  { k: "AHA", name: ["Alpha", "Hydroxy Acid"], c: C.peach },
  { k: "BHA", name: ["Beta", "Hydroxy Acid"], c: C.mint },
  { k: "PHA", name: ["Poly", "Hydroxy Acid"], c: C.lav },
];

/** bola kaca berisi nama asam */
const Orb: React.FC<{ t: number; i: number; r: number; label?: boolean }> = ({ t, i, r, label = true }) => {
  const a = ACID[i];
  return (
    <g>
      <circle r={r * 1.35} fill={a.c} opacity={0.16} />
      <circle r={r} fill={a.c} opacity={0.92} />
      <g opacity={0.35}>
        <Molecule r={r * 0.42} color="#fff" rot={t * 40 + i * 30} />
      </g>
      <circle r={r} fill="url(#glass)" />
      <ellipse cx={-r * 0.35} cy={-r * 0.45} rx={r * 0.3} ry={r * 0.16} fill="#fff" opacity={0.55} transform={`rotate(-30 ${-r * 0.35} ${-r * 0.45})`} />
      {label ? (
        <text y={r * 0.2} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={r * 0.55} fill={C.ink}>
          {a.k}
        </text>
      ) : null}
    </g>
  );
};

// ================================================================== 8. SOLUSI
export const Solusi: React.FC<P> = ({ t }) => {
  const ts = [EV.aha, EV.bha, EV.pha];
  const slot = ip(t, [EV.solusi + 0.3, EV.solusi + 0.8], [0, 1]);
  const link = ip(t, [EV.pha + 0.3, EV.pha + 0.9], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage>
        {/* garis penghubung */}
        <path d="M240 830 Q380 700 520 830 Q660 960 800 830" fill="none" stroke={C.cream} strokeOpacity={0.35} strokeWidth={4} strokeDasharray="10 12" strokeDashoffset={-t * 40} opacity={link} />
        {[240, 520, 800].map((x, i) => {
          const s = spr(t, ts[i], 9, 200);
          const bob = Math.sin(t * 2.2 + i * 1.3) * 10 * s;
          const ring = t - ts[i];
          return (
            <g key={i}>
              <circle cx={x} cy={830} r={104} fill="none" stroke={C.cream} strokeOpacity={0.35 * slot * (1 - Math.min(1, s))} strokeWidth={4} strokeDasharray="12 12" transform={`rotate(${t * 30} ${x} 830)`} />
              {ring > 0 && ring < 0.8 ? <circle cx={x} cy={830} r={104 + ring * 220} fill="none" stroke={ACID[i].c} strokeWidth={8 * (1 - ring / 0.8)} opacity={1 - ring / 0.8} /> : null}
              {s > 0.01 ? (
                <g transform={`translate(${x} ${830 + bob}) scale(${s})`}>
                  <Orb t={t} i={i} r={96} />
                </g>
              ) : null}
              <g opacity={ip(t, [ts[i] + 0.15, ts[i] + 0.5], [0, 1])} transform={`translate(${x} ${1000})`}>
                <text textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={ACID[i].c}>
                  {ACID[i].name[0]}
                </text>
                <text y={36} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={24} fill={C.cream} opacity={0.8}>
                  {ACID[i].name[1]}
                </text>
              </g>
            </g>
          );
        })}
        <Chip t={t} t0={EV.pha + 0.45} x={520} y={1150} text="ASAM EKSFOLIAN, BUKAN BUTIRAN" color={C.cream} size={26} />
      </Stage>
      <Title t={t} t0={EV.solusi - 0.1} kicker="SALAH SATU CARANYA" color={C.mint} lines={[["Coba"], [{ i: "eksfoliasi kimia" }]]} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ permukaan kulit dengan serpihan
const SkinBlock: React.FC<{ x: number; y: number; w: number; h: number; surf: number; glow?: number }> = ({ x, y, w, h, surf, glow = 0 }) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="#1F1829" />
    <rect x={x} y={surf} width={w} height={y + h - surf} fill="url(#epi)" />
    <g transform={`translate(0 ${surf + 6})`}>
      {Array.from({ length: 2 }, (_, r) =>
        Array.from({ length: 15 }, (_, i) => (
          <ellipse key={`${r}-${i}`} cx={x + i * 64 + (r ? 32 : 0)} cy={40 + r * 80} rx={29} ry={34} fill="#FFC9B5" stroke="#E79A8C" strokeWidth={3} />
        )),
      )}
    </g>
    <rect x={x} y={surf - 4} width={w} height={10} fill="#fff" opacity={glow * 0.8} />
    <rect x={x} y={surf - 30} width={w} height={60} fill={C.cream} opacity={glow * 0.25} filter="url(#soft)" />
  </g>
);

// ================================================================== 9. AHA
export const Aha: React.FC<P> = ({ t }) => {
  const X = 90, Y = 600, W = 840, H = 560, SURF = 880;
  const box = spr(t, 34.2, 16, 120);
  const glue = 1 - ip(t, [EV.angkat, EV.angkat + 0.4], [0, 1]);
  const fresh = ip(t, [EV.angkat + 0.6, EV.angkat + 1.4], [0, 1]);
  const flakes = Array.from({ length: 12 }, (_, k) => ({
    x: X + 50 + k * 66 + (rnd(`ax${k}`) - 0.5) * 16,
    w: 80 + rnd(`aw${k}`) * 30,
    r: (rnd(`ar${k}`) - 0.5) * 10,
    lift: EV.angkat + 0.25 + Math.floor(rnd(`al${k}`) * 5) * 0.16,
  }));
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - box) * 100})`} opacity={box}>
          <rect x={X} y={Y + 10} width={W} height={H} rx={40} fill="#000" opacity={0.3} filter="url(#soft)" />
          <clipPath id="ahaclip">
            <rect x={X} y={Y} width={W} height={H} rx={40} />
          </clipPath>
          <g clipPath="url(#ahaclip)">
            <SkinBlock x={X} y={Y} w={W} h={H} surf={SURF} glow={fresh} />
            {flakes.map((f, k) => {
              const age = t - f.lift;
              const dy = age > 0 ? -(age * 160 + age * age * 420) : 0;
              const rot = f.r + (age > 0 ? age * 70 * (k % 2 ? 1 : -1) : 0);
              const o = age > 0 ? Math.max(0, 1 - age * 0.9) : 1;
              return (
                <g key={k} transform={`translate(${f.x} ${SURF - 12 + dy}) rotate(${rot})`} opacity={o}>
                  <rect x={-f.w / 2} y={-10} width={f.w} height={20} rx={10} fill={C.dead} stroke="#8E847F" strokeWidth={2.5} />
                  {[-0.3, 0.1, 0.4].map((g, j) => (
                    <circle key={j} cx={f.w * g} cy={11} r={6} fill={C.gold} opacity={glue} />
                  ))}
                </g>
              );
            })}
            {/* molekul AHA turun */}
            {Array.from({ length: 11 }, (_, k) => {
              const d = EV.aha2 + k * 0.07;
              const p = ip(t, [d, d + 0.6], [0, 1], E.out5);
              if (p <= 0) return null;
              const x = X + 70 + k * 72;
              const y = Y + 30 + p * (SURF - 60 - Y - 30) + Math.sin(t * 3 + k) * 6;
              const o = 1 - ip(t, [EV.angkat + 0.1, EV.angkat + 0.6], [0, 1]);
              return (
                <g key={k} transform={`translate(${x} ${y}) scale(${0.6 + p * 0.4})`} opacity={o}>
                  <Molecule r={18} color={C.peach} rot={t * 90 + k * 20} />
                </g>
              );
            })}
            {/* kilau kulit segar */}
            {fresh > 0
              ? Array.from({ length: 7 }, (_, i) => {
                  const a = (t * 1.4 + i / 7) % 1;
                  return (
                    <path key={i} transform={`translate(${X + 80 + i * 115} ${SURF - 30 - a * 40}) scale(${Math.sin(a * Math.PI) * fresh})`} d="M0 -16 L4 -4 L16 0 L4 4 L0 16 L-4 4 L-16 0 L-4 -4 Z" fill={C.cream} />
                  );
                })
              : null}
          </g>
          <rect x={X} y={Y} width={W} height={H} rx={40} fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
          <Chip t={t} t0={EV.aha2 + 0.3} x={X + 150} y={Y + 60} text="LARUT AIR" color={C.peach} size={26} />
          <Chip t={t} t0={EV.angkat + 0.1} x={X + W - 200} y={Y + 60} text="PEREKAT LARUT" color={C.gold} size={24} />
        </g>
        <Chip t={t} t0={EV.angkat + 0.8} x={520} y={1225} text="KULIT LEBIH CERAH & HALUS" color={C.cream} size={28} />
      </Stage>
      <Title t={t} t0={34.2} kicker="AHA · ALPHA HYDROXY ACID" color={C.peach} lines={[["Angkat", "sel", "mati"], ["di", { i: "permukaan" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 10. BHA
export const Bha: React.FC<P> = ({ t }) => {
  const X = 90, Y = 600, W = 840, H = 560, SURF = 700, PX = 520;
  const box = spr(t, 37.15, 16, 140);
  const out = ip(t, [EV.pori - 0.1, EV.pori + 0.5], [0, 1], E.in);
  const clean = ip(t, [EV.pori + 0.35, EV.pori + 0.8], [0, 1]);
  const pore = `M${PX - 95} ${SURF} C${PX - 70} ${SURF + 40} ${PX - 70} ${SURF + 120} ${PX - 66} ${SURF + 260} Q${PX} ${SURF + 380} ${PX + 66} ${SURF + 260} C${PX + 70} ${SURF + 120} ${PX + 70} ${SURF + 40} ${PX + 95} ${SURF} Z`;
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - box) * 100})`} opacity={box}>
          <rect x={X} y={Y + 10} width={W} height={H} rx={40} fill="#000" opacity={0.3} filter="url(#soft)" />
          <clipPath id="bhaclip">
            <rect x={X} y={Y} width={W} height={H} rx={40} />
          </clipPath>
          <clipPath id="poreclip">
            <path d={pore} />
          </clipPath>
          <g clipPath="url(#bhaclip)">
            <SkinBlock x={X} y={Y} w={W} h={H} surf={SURF} glow={clean * 0.6} />
            <path d={pore} fill="#7A3E4E" stroke="#C26D7E" strokeWidth={8} />
            {/* sumbatan sebum */}
            <g clipPath="url(#poreclip)">
              <g transform={`translate(0 ${-out * 420})`} opacity={1 - ip(t, [EV.pori + 0.1, EV.pori + 0.45], [0, 1])}>
                <rect x={PX - 80} y={SURF + 30} width={160} height={330} fill="#F4D17C" />
                {Array.from({ length: 8 }, (_, i) => (
                  <circle key={i} cx={PX - 40 + (i % 3) * 40} cy={SURF + 80 + i * 32} r={10} fill="#FFF0B8" opacity={0.6} />
                ))}
                <ellipse cx={PX} cy={SURF + 30} rx={82} ry={34} fill="#3E3134" />
              </g>
              {/* pori bersih */}
              <rect x={PX - 90} y={SURF} width={180} height={380} fill="#FFB7A8" opacity={clean * 0.55} />
            </g>
            {/* tetesan sebum terangkat keluar */}
            {out > 0.3
              ? Array.from({ length: 10 }, (_, i) => {
                  const a = t - (EV.pori + 0.05);
                  const ang = -Math.PI / 2 + (rnd(`da${i}`) - 0.5) * 1.8;
                  const sp = 300 + rnd(`dv${i}`) * 260;
                  return (
                    <circle key={i} cx={PX + Math.cos(ang) * sp * a} cy={SURF - 20 + Math.sin(ang) * sp * a + 500 * a * a} r={14 * Math.max(0, 1 - a)} fill="#F4D17C" opacity={Math.max(0, 1 - a * 1.2)} />
                  );
                })
              : null}
            {/* molekul BHA masuk pori */}
            {Array.from({ length: 8 }, (_, k) => {
              const d = EV.bha2 + k * 0.09;
              const p = ip(t, [d, d + 0.75], [0, 1], E.io);
              if (p <= 0) return null;
              const sx = X + 120 + k * 90;
              const ex = PX - 30 + (k % 3) * 30;
              const ey = SURF + 90 + k * 28;
              const x = sx + (ex - sx) * p;
              const y = Y + 40 + (ey - Y - 40) * p - Math.sin(p * Math.PI) * 60;
              const o = 1 - ip(t, [EV.pori + 0.1, EV.pori + 0.5], [0, 1]);
              return (
                <g key={k} transform={`translate(${x} ${y}) scale(${0.8 - p * 0.15})`} opacity={o}>
                  <Molecule r={16} color={C.mint} rot={t * 120 + k * 33} />
                </g>
              );
            })}
            {clean > 0 ? (
              <g transform={`translate(${PX} ${SURF - 10}) scale(${spr(t, EV.pori + 0.45, 8, 220)})`}>
                <path d="M0 -40 L10 -10 L40 0 L10 10 L0 40 L-10 10 L-40 0 L-10 -10 Z" fill={C.cream} />
              </g>
            ) : null}
          </g>
          <rect x={X} y={Y} width={W} height={H} rx={40} fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
          <Chip t={t} t0={EV.bha2 + 0.2} x={X + 170} y={Y + 50} text="LARUT MINYAK" color={C.mint} size={26} />
          <Pop t={t} t0={EV.bha2 + 0.5} x={X + W - 150} y={SURF + 200}>
            <text textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} fill={C.cream} opacity={1 - out}>
              SEBUM
            </text>
            <text textAnchor="middle" y={30} fontFamily={SANS} fontWeight={800} fontSize={24} fill={C.cream} opacity={1 - out}>
              MENYUMBAT
            </text>
            <line x1={-80} y1={0} x2={-170} y2={0} stroke={C.cream} strokeWidth={3} opacity={1 - out} />
          </Pop>
        </g>
        <Chip t={t} t0={EV.pori + 0.5} x={520} y={1225} text="PORI LEBIH BERSIH" color={C.cream} size={28} />
      </Stage>
      <Title t={t} t0={37.15} kicker="BHA · BETA HYDROXY ACID" color={C.mint} lines={[["Bersihkan", "sampai"], ["ke", { i: "pori-pori" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 11. PHA
export const Pha: React.FC<P> = ({ t }) => {
  const a = spr(t, EV.pha2, 11, 160);
  const b = spr(t, EV.pha2 + 0.3, 11, 160);
  const wave = ip(t, [EV.pha_eks - 0.1, EV.pha_eks + 1.3], [0, 1], E.io);
  const X = 90, Y = 960, W = 840, H = 220, SURF = 1060;
  return (
    <AbsoluteFill>
      <Stage>
        <Glass x={90} y={590} w={840} h={340} />
        <g transform={`translate(290 735) scale(${a})`}>
          <Molecule r={26} color={C.peach} rot={t * 60} />
        </g>
        <g transform={`translate(680 735) scale(${b})`}>
          <Molecule r={58} color={C.lav} rot={t * 30} big />
        </g>
        <g opacity={ip(t, [EV.pha2 + 0.2, EV.pha2 + 0.6], [0, 1])}>
          <text x={290} y={870} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={C.peach}>
            AHA
          </text>
          <text x={290} y={902} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={22} fill={C.cream} opacity={0.7}>
            molekul kecil
          </text>
        </g>
        <g opacity={ip(t, [EV.pha2 + 0.5, EV.pha2 + 0.9], [0, 1])}>
          <text x={680} y={870} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={30} fill={C.lav}>
            PHA
          </text>
          <text x={680} y={902} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={22} fill={C.cream} opacity={0.7}>
            molekul lebih besar
          </text>
          <path d="M400 735 L540 735 M520 718 L540 735 L520 752" fill="none" stroke={C.cream} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" opacity={0.6} />
        </g>
        {/* permukaan + gelombang lembut */}
        <clipPath id="phaclip">
          <rect x={X} y={Y} width={W} height={H} rx={34} />
        </clipPath>
        <g clipPath="url(#phaclip)" opacity={ip(t, [EV.pha2 + 0.6, EV.pha2 + 1.0], [0, 1])}>
          <rect x={X} y={Y} width={W} height={H} fill="#1F1829" />
          <rect x={X} y={SURF} width={W} height={H} fill="url(#epi)" />
          {Array.from({ length: 10 }, (_, k) => {
            const fx = X + 60 + k * 82;
            const passed = ip(wave * (W + 200) + X - 100, [fx - 40, fx + 80], [0, 1]);
            return (
              <g key={k} transform={`translate(${fx} ${SURF - 10 - passed * 40}) rotate(${passed * 20})`} opacity={1 - passed}>
                <rect x={-34} y={-9} width={68} height={18} rx={9} fill={C.dead} />
              </g>
            );
          })}
          <rect x={X - 200 + wave * (W + 200)} y={Y} width={160} height={H} fill={C.lav} opacity={0.35 * Math.sin(wave * Math.PI)} filter="url(#soft)" />
          {/* bulu (lembut) */}
          <g transform={`translate(${X - 60 + wave * (W + 120)} ${SURF - 60 + Math.sin(t * 4) * 10}) rotate(${-30 + Math.sin(t * 3) * 10})`} opacity={Math.sin(wave * Math.PI)}>
            <path d="M0 50 Q-6 0 0 -50 Q30 -20 20 30 Q10 45 0 50 Z" fill={C.cream} />
            <path d="M0 55 L0 -45" stroke={C.lav} strokeWidth={3} />
          </g>
        </g>
        <rect x={X} y={Y} width={W} height={H} rx={34} fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={2} opacity={ip(t, [EV.pha2 + 0.6, EV.pha2 + 1.0], [0, 1])} />
        <Chip t={t} t0={EV.pha_eks + 0.3} x={520} y={1240} text="LEBIH RAMAH KULIT SENSITIF" color={C.lav} size={26} />
      </Stage>
      <Title t={t} t0={39.35} kicker="PHA · POLY HYDROXY ACID" color={C.lav} lines={[["Eksfoliasi", "yang"], [{ i: "lebih lembut" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 12. PRODUK (ilustrasi botol generik)
const Bottle: React.FC<{ t: number; glint: number }> = ({ t, glint }) => {
  const body = "M-120 -110 Q-120 -150 -80 -160 L-46 -168 L-46 -200 L46 -200 L46 -168 L80 -160 Q120 -150 120 -110 L120 190 Q120 230 80 230 L-80 230 Q-120 230 -120 190 Z";
  return (
    <g>
      <clipPath id="bottleclip">
        <path d={body} />
      </clipPath>
      <ellipse cx={0} cy={240} rx={150} ry={22} fill="#000" opacity={0.35} />
      <path d={body} fill="#F7E7DA" opacity={0.18} />
      <g clipPath="url(#bottleclip)">
        <linearGradient id="liquid" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#FFC2A6" />
          <stop offset="1" stopColor="#E9788F" />
        </linearGradient>
        <path d={`M-130 ${-60 + Math.sin(t * 2) * 5} Q-60 ${-75 + Math.sin(t * 2.4) * 6} 0 ${-60} T130 ${-62 + Math.sin(t * 2.1) * 5} L130 240 L-130 240 Z`} fill="url(#liquid)" opacity={0.9} />
        {Array.from({ length: 6 }, (_, i) => {
          const a = (t * 0.25 + i / 6) % 1;
          return <circle key={i} cx={-70 + i * 28} cy={210 - a * 250} r={4 + (i % 3)} fill="#fff" opacity={0.5 * Math.sin(a * Math.PI)} />;
        })}
        <rect x={-140 + glint * 420} y={-260} width={50} height={560} fill="#fff" opacity={0.55} transform={`rotate(20 ${-115 + glint * 420} 0)`} />
      </g>
      <path d={body} fill="url(#glass)" />
      <path d={body} fill="none" stroke="#fff" strokeOpacity={0.5} strokeWidth={4} />
      <rect x={-96} y={-120} width={14} height={300} rx={7} fill="#fff" opacity={0.35} />
      {/* label generik */}
      <rect x={-92} y={-10} width={184} height={150} rx={14} fill={C.cream} />
      <text y={40} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={C.ink}>
        AHA · BHA
      </text>
      <text y={80} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={30} fill={C.ink}>
        PHA
      </text>
      <rect x={-50} y={100} width={100} height={6} rx={3} fill={C.rose} />
      {/* pipet */}
      <rect x={-56} y={-232} width={112} height={40} rx={10} fill="#E3C27F" />
      <rect x={-56} y={-232} width={112} height={12} rx={6} fill="#fff" opacity={0.35} />
      <path d="M-40 -232 Q-46 -330 0 -336 Q46 -330 40 -232 Z" fill="#2A2030" />
      <ellipse cx={-14} cy={-292} rx={8} ry={22} fill="#fff" opacity={0.25} />
    </g>
  );
};

export const Produk: React.FC<P> = ({ t }) => {
  const rise = spr(t, EV.kandungan - 0.05, 14, 100);
  const glint = ip(t, [EV.peeling, EV.peeling + 0.7], [0, 1], E.io);
  const nameP = (d: number) => ip(t, [EV.the - 0.1 + d, EV.the + 0.4 + d], [0, 1], E.out5);
  const orbs = [0, 1, 2].map((i) => {
    const ang = t * 1.6 + (i * Math.PI * 2) / 3;
    const z = Math.sin(ang);
    return { i, x: 520 + Math.cos(ang) * 270, y: 1135 + z * 50 - 140, z, s: 0.75 + z * 0.2 };
  });
  const orbIn = ip(t, [EV.kandungan + 0.2, EV.kandungan + 0.8], [0, 1]);
  const drawOrb = (o: (typeof orbs)[number]) => (
    <g key={o.i} transform={`translate(${o.x} ${o.y}) scale(${o.s * orbIn})`} opacity={orbIn}>
      <Orb t={t} i={o.i} r={44} />
    </g>
  );
  return (
    <AbsoluteFill>
      <Stage>
        {/* panggung */}
        <ellipse cx={520} cy={1160} rx={250} ry={44} fill="#3A2A1E" opacity={rise} />
        <ellipse cx={520} cy={1150} rx={250} ry={44} fill="#F6D9B4" opacity={0.25 * rise} />
        {[0, 1, 2].map((k) => {
          const a = ((t * 0.6 + k / 3) % 1);
          return <ellipse key={k} cx={520} cy={1150} rx={250 + a * 200} ry={44 + a * 36} fill="none" stroke={C.gold} strokeWidth={3} opacity={(1 - a) * 0.6 * rise} />;
        })}
        <circle cx={520} cy={900} r={300} fill={C.gold} opacity={0.12 * rise} filter="url(#soft)" />
        {orbs.filter((o) => o.z < 0).map(drawOrb)}
        <g transform={`translate(520 ${910 + (1 - rise) * 700}) rotate(${Math.sin(t * 1.3) * 2}) scale(${0.95})`}>
          <Bottle t={t} glint={glint} />
        </g>
        {orbs.filter((o) => o.z >= 0).map(drawOrb)}
        {/* kilau */}
        {glint > 0 && glint < 1 ? (
          <path transform={`translate(${600} ${760}) scale(${Math.sin(glint * Math.PI) * 1.4}) rotate(${glint * 90})`} d="M0 -40 L8 -8 L40 0 L8 8 L0 40 L-8 8 L-40 0 L-8 -8 Z" fill="#fff" />
        ) : null}
        <text x={520} y={1262} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={20} fill={C.cream} opacity={0.55 * rise}>
          *ilustrasi kandungan, bukan kemasan asli
        </text>
      </Stage>
      <div style={{ position: "absolute", left: 72, right: 150, top: 290 }}>
        <div
          style={{
            fontFamily: SANS, fontWeight: 800, fontSize: 28, letterSpacing: 6, color: C.gold,
            opacity: ip(t, [42.5, 42.9], [0, 1]),
          }}
        >
          KANDUNGAN INI ADA DI
        </div>
        <div style={{ overflow: "hidden", marginTop: 10 }}>
          <div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 700, fontSize: 86, color: C.gold, transform: `translateY(${(1 - nameP(0)) * 110}%)` }}>
            The Originote
          </div>
        </div>
        <div style={{ overflow: "hidden" }}>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 64, letterSpacing: -1, color: C.cream, transform: `translateY(${(1 - nameP(0.15)) * 110}%)` }}>
            B5 Peeling Solution
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ================================================================== 13. PEMULA: 1x SEMINGGU
export const Pemula: React.FC<P> = ({ t }) => {
  const days = ["SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN"];
  const card = spr(t, EV.pemula, 15, 130);
  const HL = 5; // Sabtu
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - card) * 120})`} opacity={card}>
          <Glass x={110} y={610} w={800} h={560} />
          {days.map((d, c) => (
            <text key={d} x={148 + c * 108 + 48} y={680} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={22} fill={c === HL ? C.peach : C.cream} opacity={c === HL ? 1 : 0.6}>
              {d}
            </text>
          ))}
          {Array.from({ length: 4 }, (_, r) =>
            days.map((_, c) => {
              const x = 148 + c * 108;
              const y = 705 + r * 112;
              const p = ip(t, [EV.pemula + 0.15 + (r * 7 + c) * 0.012, EV.pemula + 0.45 + (r * 7 + c) * 0.012], [0, 1], E.out5);
              const on = c === HL ? spr(t, EV.seminggu + r * 0.12, 9, 220) : 0;
              return (
                <g key={`${r}-${c}`} opacity={p} transform={`translate(${x + 48} ${y + 48}) scale(${0.7 + p * 0.3})`}>
                  <rect x={-48} y={-48} width={96} height={96} rx={20} fill={c === HL ? C.peach : "#fff"} opacity={c === HL ? 0.15 + on * 0.85 : 0.07} />
                  {c !== HL ? <circle r={5} fill={C.cream} opacity={0.3} /> : null}
                  {on > 0.01 ? (
                    <g transform={`scale(${on})`}>
                      <path d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7 Z" fill={C.ink} />
                    </g>
                  ) : null}
                </g>
              );
            }),
          )}
          {/* cincin sorot */}
          {(() => {
            const a = t - EV.seminggu;
            if (a < 0 || a > 1) return null;
            return <rect x={148 + HL * 108 - 6 - a * 30} y={700 - a * 30} width={108 + a * 60} height={446 + a * 60} rx={26} fill="none" stroke={C.peach} strokeWidth={6 * (1 - a)} opacity={1 - a} />;
          })()}
        </g>
        <Chip t={t} t0={EV.seminggu + 0.35} x={520} y={1235} text="HARI LAIN: ISTIRAHATKAN KULIT" color={C.cream} size={24} />
      </Stage>
      <Title t={t} t0={EV.pemula - 0.1} kicker="UNTUK PEMULA" color={C.peach} lines={[["Mulai"], [{ i: "1x seminggu" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 14. 3 LANGKAH
export const Langkah: React.FC<P> = ({ t }) => {
  const steps = [
    { t0: EV.ikuti, a: "Ikuti petunjuk", b: "pemakaian di kemasan", c: C.peach },
    { t0: EV.pelembap, a: "Pakai pelembap", b: "setelahnya", c: C.mint },
    { t0: EV.sunscreen, a: "Sunscreen", b: "keesokan harinya", c: C.gold },
  ];
  const day = ip(t, [EV.keesokan, EV.keesokan + 0.8], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage>
        {steps.map((s, i) => {
          const y = 595 + i * 200;
          const p = spr(t, s.t0 - 0.12, 15, 150);
          const ck = ip(t, [s.t0 + 0.05, s.t0 + 0.4], [0, 1]);
          if (p <= 0.001) return null;
          return (
            <g key={i} transform={`translate(${(1 - p) * 700} ${y})`} opacity={Math.min(1, p * 1.5)}>
              <Glass x={90} y={0} w={820} h={170} r={34} stroke={ck > 0.5 ? s.c : "rgba(255,255,255,0.22)"} />
              <circle cx={160} cy={85} r={42} fill={s.c} />
              <text x={160} y={101} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={44} fill={C.ink}>
                {i + 1}
              </text>
              <g transform="translate(270 85)">
                {i === 0 ? (
                  <g>
                    <rect x={-30} y={-40} width={60} height={80} rx={8} fill={C.cream} />
                    {[0, 1, 2, 3].map((k) => (
                      <rect key={k} x={-18} y={-24 + k * 15} width={k === 3 ? 22 : 36} height={6} rx={3} fill={C.peach} />
                    ))}
                  </g>
                ) : null}
                {i === 1 ? (
                  <g>
                    <rect x={-40} y={-10} width={80} height={46} rx={12} fill={C.mint} />
                    <rect x={-44} y={-26} width={88} height={20} rx={8} fill={C.cream} />
                    {(() => {
                      const a = ip(t, [s.t0 + 0.1, s.t0 + 0.5], [0, 1], E.in);
                      return <path transform={`translate(0 ${-80 + a * 50}) scale(${1 - a * 0.4})`} d="M0 -18 Q12 0 12 8 A12 12 0 0 1 -12 8 Q-12 0 0 -18 Z" fill="#E6FFF9" opacity={1 - ip(t, [s.t0 + 0.45, s.t0 + 0.6], [0, 1])} />;
                    })()}
                  </g>
                ) : null}
                {i === 2 ? (
                  <g>
                    <g transform={`translate(0 ${day * 50})`} opacity={1 - day}>
                      <path d="M10 -32 A34 34 0 1 0 30 18 A26 26 0 1 1 10 -32 Z" fill={C.lav} />
                    </g>
                    <g transform={`translate(0 ${(1 - day) * 50}) rotate(${t * 40})`} opacity={day}>
                      {Array.from({ length: 8 }, (_, k) => (
                        <line key={k} x1={0} y1={-36} x2={0} y2={-48} stroke={C.gold} strokeWidth={6} strokeLinecap="round" transform={`rotate(${k * 45})`} />
                      ))}
                      <circle r={26} fill={C.gold} />
                    </g>
                    <text y={70} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={16} fill={C.cream} opacity={day}>
                      SPF
                    </text>
                  </g>
                ) : null}
              </g>
              <text x={350} y={78} fontFamily={SANS} fontWeight={800} fontSize={40} fill={C.cream}>
                {s.a}
              </text>
              <text x={350} y={120} fontFamily={SANS} fontWeight={500} fontSize={28} fill={C.cream} opacity={0.75}>
                {s.b}
              </text>
              <g transform="translate(838 85)">
                <circle r={34} fill={ck > 0 ? s.c : "none"} opacity={ck} />
                <Check p={ck} size={34} />
              </g>
            </g>
          );
        })}
      </Stage>
      <Title t={t} t0={EV.ikuti - 0.15} kicker="CARA PAKAI" color={C.mint} lines={[["Biar", "tetap"], [{ i: "aman" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 15. WAJAH ≠ LANTAI
export const Lantai: React.FC<P> = ({ t }) => {
  const l = spr(t, 55.15, 15, 130);
  const r = spr(t, 55.3, 15, 130);
  const ne = spr(t, EV.bukan - 0.04, 5, 260, 0.8);
  const g0 = EV.gosok2;
  const scr = ip(t, [g0 - 0.15, g0 + 0.1], [0, 1]);
  const bx = 765 + Math.sin((t - g0) * Math.PI * 2 * 2.4) * 70;
  return (
    <AbsoluteFill>
      <Stage>
        <g opacity={l} transform={`translate(${(1 - l) * -200} 0)`}>
          <Glass x={90} y={600} w={360} h={480} />
          <g transform="translate(270 820) scale(0.5)">
            <Face t={t} band={C.mint} />
          </g>
          <text x={270} y={1045} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.cream}>
            WAJAH
          </text>
        </g>
        <g opacity={r} transform={`translate(${(1 - r) * 200} 0)`}>
          <Glass x={590} y={600} w={340} h={480} />
          <clipPath id="tileclip">
            <rect x={615} y={630} width={290} height={350} rx={20} />
          </clipPath>
          <g clipPath="url(#tileclip)">
            {Array.from({ length: 5 }, (_, rr) =>
              Array.from({ length: 4 }, (_, cc) => (
                <rect key={`${rr}-${cc}`} x={615 + cc * 74} y={630 + rr * 74} width={70} height={70} rx={4} fill={(rr + cc) % 2 ? "#CFE7EE" : "#E6F3F6"} />
              )),
            )}
            {/* busa */}
            {scr > 0
              ? Array.from({ length: 16 }, (_, i) => {
                  const born = g0 + i * 0.06;
                  const p = ip(t, [born, born + 0.3], [0, 1], E.back);
                  return <circle key={i} cx={680 + rnd(`fo${i}`) * 170} cy={760 + rnd(`fp${i}`) * 150} r={(10 + rnd(`fr${i}`) * 14) * p} fill="#fff" stroke="#BFE3EA" strokeWidth={2} opacity={0.95} />;
                })
              : null}
          </g>
          {/* sikat lantai */}
          <g transform={`translate(${bx} ${870 - (1 - scr) * 300}) rotate(${-15 + Math.sin(t * 20) * 4})`} opacity={scr}>
            <rect x={-12} y={-150} width={24} height={130} rx={10} fill="#C98A5B" />
            <rect x={-70} y={-28} width={140} height={34} rx={12} fill="#3C7FD1" />
            {Array.from({ length: 12 }, (_, k) => (
              <line key={k} x1={-62 + k * 11.3} y1={6} x2={-62 + k * 11.3} y2={30} stroke="#F5E6C8" strokeWidth={5} strokeLinecap="round" />
            ))}
          </g>
          <text x={760} y={1045} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.cream}>
            LANTAI
          </text>
        </g>
        {ne > 0.01 ? (
          <g transform={`translate(520 840) scale(${ne}) rotate(${(1 - ne) * -30})`}>
            <circle r={78} fill={C.ink} stroke={C.gold} strokeWidth={6} />
            <rect x={-40} y={-22} width={80} height={12} rx={6} fill={C.gold} />
            <rect x={-40} y={10} width={80} height={12} rx={6} fill={C.gold} />
            <rect x={-6} y={-48} width={12} height={96} rx={6} fill={C.gold} transform="rotate(30)" />
          </g>
        ) : null}
        <Chip t={t} t0={g0 + 0.45} x={520} y={1180} text="JANGAN DIGOSOK TIAP HARI" color={C.rose} size={30} />
      </Stage>
      <Title t={t} t0={55.1} kicker="INGAT!" color={C.rose} lines={[["Wajah", "itu"], [{ i: "bukan lantai" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 16. CTA
export const Cta: React.FC<P> = ({ t }) => {
  const opts = [
    { k: "A", txt: "Udah rutin dong", t0: EV.nah, c: C.mint },
    { k: "B", txt: "Baru tahu manfaatnya", t0: EV.nah + 0.15, c: C.peach },
  ];
  const hi = t < EV.atau ? 0 : 1;
  const save = spr(t, EV.tahu + 0.4, 9, 200);
  const arrow = ip(t, [EV.atau + 0.3, EV.atau + 0.9], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage>
        {opts.map((o, i) => {
          const p = spr(t, o.t0, 11, 180);
          if (p <= 0.001) return null;
          const on = i === hi && t > EV.nah + 0.6 ? 0.5 + 0.5 * Math.sin(t * 6) : 0;
          return (
            <g key={o.k} transform={`translate(${520} ${700 + i * 170}) scale(${p}) translate(-400 -65)`} opacity={Math.min(1, p * 2)}>
              <rect x={-8} y={-8} width={816} height={146} rx={73} fill={o.c} opacity={0.25 * on} />
              <Glass x={0} y={0} w={800} h={130} r={65} stroke={o.c} />
              <circle cx={70} cy={65} r={42} fill={o.c} />
              <text x={70} y={82} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={C.ink}>
                {o.k}
              </text>
              <text x={140} y={80} fontFamily={SANS} fontWeight={800} fontSize={42} fill={C.cream}>
                {o.txt}
              </text>
            </g>
          );
        })}
        {/* ajakan komentar */}
        <g opacity={arrow}>
          <text x={110} y={1050} fontFamily={SANS} fontWeight={800} fontSize={32} fill={C.cream}>
            Jawab A / B di komentar
          </text>
          <path d="M560 1040 Q700 1040 760 1090" fill="none" stroke={C.gold} strokeWidth={6} strokeLinecap="round" strokeDasharray={260} strokeDashoffset={260 * (1 - arrow)} />
          <path d="M740 1094 L762 1092 L758 1070" fill="none" stroke={C.gold} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" opacity={arrow > 0.9 ? 1 : 0} />
        </g>
        {save > 0.01 ? (
          <g transform={`translate(520 1190) scale(${save})`}>
            <rect x={-370} y={-52} width={740} height={104} rx={52} fill={C.gold} />
            <g transform={`translate(-310 0) rotate(${Math.sin((t - EV.tahu) * 8) * 10 * Math.exp(-(t - EV.tahu) * 2)})`}>
              <path d="M-18 -26 L18 -26 L18 28 L0 14 L-18 28 Z" fill={C.ink} />
            </g>
            <text x={-270} y={13} fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.ink}>
              SIMPAN & KIRIM KE BESTIE
            </text>
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={59.45} kicker="KAMU YANG MANA?" color={C.rose} lines={[["Rutin", "eksfoliasi"], ["atau", { i: "baru tahu?" }]]} />
    </AbsoluteFill>
  );
};
