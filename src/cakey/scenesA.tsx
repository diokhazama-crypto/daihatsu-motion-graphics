// Adegan 1-6: hook, tambah foundation, SALAH!, grafik "lebih banyak ≠ lebih bagus", 3 penyebab, analogi cat
import React from "react";
import { AbsoluteFill } from "remotion";
import { Card, E, EV, Face2, K, Pill, SANS, SERIF, Spark, Stage2, Tick, Title2, ip, rnd, spr } from "./kit";

type P = { t: number };

/** ledakan bintang kecil */
export const Burst: React.FC<{ t: number; t0: number; x: number; y: number; n?: number; c?: string; r?: number }> = ({ t, t0, x, y, n = 8, c = K.yellow, r = 90 }) => {
  const a = t - t0;
  if (a < 0 || a > 0.8) return null;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const ang = (i / n) * Math.PI * 2 + 0.3;
        const d = r * 0.5 + a * r * 1.4;
        return (
          <g key={i} transform={`translate(${x + Math.cos(ang) * d} ${y + Math.sin(ang) * d}) rotate(${a * 200})`} opacity={1 - a / 0.8}>
            <Spark s={0.8 * (1 - a / 0.8) + 0.2} c={i % 2 ? c : K.pink} />
          </g>
        );
      })}
    </g>
  );
};

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const faceIn = spr(t, 0.1, 14, 100);
  const look = {
    crack: ip(t, [EV.retak - 0.05, EV.retak + 0.6], [0, 1]),
    clump: ip(t, [EV.gumpal, EV.gumpal + 0.6], [0, 1]),
    mask: spr(t, EV.topeng - 0.15, 12, 140),
    layer: ip(t, [EV.baru, EV.baru + 0.6], [0, 0.35]),
  };
  const clock = spr(t, EV.baru - 0.1, 12, 160);
  const spin = ip(t, [EV.jam - 0.2, EV.jam + 0.6], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        <circle cx={520} cy={960} r={330 * faceIn} fill={K.white} opacity={0.6} />
        <circle cx={520} cy={960} r={330} fill="none" stroke={K.pink} strokeWidth={4} strokeDasharray="2 18" strokeLinecap="round" opacity={faceIn} transform={`rotate(${t * 15} 520 960)`} />
        <g transform={`translate(520 ${985 + (1 - faceIn) * 200}) scale(${0.8 * faceIn})`}>
          <Face2 t={t} look={look} />
        </g>
        {/* jam: 2 jam berlalu */}
        {clock > 0.01 ? (
          <g transform={`translate(180 770) scale(${clock}) rotate(${(1 - clock) * -30})`}>
            <circle r={78} fill={K.ink} transform="translate(0 7)" />
            <circle r={78} fill={K.white} stroke={K.ink} strokeWidth={5} />
            {Array.from({ length: 12 }, (_, i) => (
              <line key={i} x1={0} y1={-62} x2={0} y2={i % 3 ? -54 : -48} stroke={K.ink} strokeWidth={i % 3 ? 3 : 6} strokeLinecap="round" transform={`rotate(${i * 30})`} />
            ))}
            <path d={`M0 0 L0 -58 A58 58 0 ${spin * 60 > 180 ? 1 : 0} 1 ${Math.sin((spin * 60 * Math.PI) / 180) * 58} ${-Math.cos((spin * 60 * Math.PI) / 180) * 58} Z`} fill={K.pink} opacity={0.25} />
            <line x1={0} y1={0} x2={0} y2={-36} stroke={K.ink} strokeWidth={8} strokeLinecap="round" transform={`rotate(${spin * 60})`} />
            <line x1={0} y1={0} x2={0} y2={-54} stroke={K.pink} strokeWidth={5} strokeLinecap="round" transform={`rotate(${spin * 720})`} />
            <circle r={7} fill={K.ink} />
          </g>
        ) : null}
        <Pill t={t} t0={EV.jam + 0.3} x={180} y={890} text="+2 JAM" bg={K.yellow} fg={K.ink} size={28} />
        <Pill t={t} t0={EV.retak} x={830} y={790} text="RETAK" bg={K.orange} rot={6} />
        <Pill t={t} t0={EV.gumpal} x={800} y={930} text="MENGGUMPAL" bg={K.purple} rot={-5} />
        <Pill t={t} t0={EV.topeng} x={520} y={1245} text="KAYAK PAKAI TOPENG" bg={K.pink} size={30} />
        <Burst t={t} t0={EV.retak} x={830} y={790} />
        <Burst t={t} t0={EV.gumpal} x={800} y={930} c={K.purple} />
        <Burst t={t} t0={EV.topeng} x={520} y={1245} />
      </Stage2>
      <Title2 t={t} t0={0.02} size={0.78} kicker="PERNAH NGGAK?" lines={[["Makeup", "orang", "lain"], [{ i: "mulus," }, "punyamu"], [{ i: "cakey?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. TAMBAH FOUNDATION
const PumpBottle: React.FC<{ press: number; c?: string; label?: string }> = ({ press, c = "#EBC09B", label = "FOUNDATION" }) => (
  <g>
    <rect x={-70} y={-60} width={140} height={210} rx={34} fill={K.ink} transform="translate(0 8)" />
    <rect x={-70} y={-60} width={140} height={210} rx={34} fill={c} stroke={K.ink} strokeWidth={5} />
    <rect x={-70} y={-60} width={140} height={210} rx={34} fill="url(#kglass)" />
    <rect x={-48} y={10} width={96} height={80} rx={12} fill={K.white} stroke={K.ink} strokeWidth={3} />
    <text y={46} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={label.length > 8 ? 13 : 18} fill={K.ink}>
      {label}
    </text>
    <rect x={-30} y={66} width={60} height={6} rx={3} fill={K.pink} />
    <rect x={-22} y={-96} width={44} height={40} rx={8} fill={K.white} stroke={K.ink} strokeWidth={4} />
    <g transform={`translate(0 ${press * 22})`}>
      <rect x={-8} y={-130} width={16} height={40} fill={K.ink} />
      <rect x={-46} y={-150} width={80} height={28} rx={10} fill={K.ink} />
      <rect x={-86} y={-146} width={46} height={14} rx={7} fill={K.ink} />
    </g>
  </g>
);

export const Found: React.FC<P> = ({ t }) => {
  const pumps = [0, 1, 2, 3].map((k) => EV.tambahin + k * 0.3);
  const count = pumps.filter((p) => t > p + 0.22).length;
  let press = 0;
  pumps.forEach((p) => {
    const a = t - p;
    if (a > 0 && a < 0.25) press = Math.max(press, Math.sin((a / 0.25) * Math.PI));
  });
  const layer = Math.min(0.85, count * 0.21);
  const bot = spr(t, 6.5, 13, 150);
  const meter = spr(t, 6.6, 13, 150);
  const targets = [[-80, -60], [90, 30], [-60, 120], [40, -140]];
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform="translate(420 960) scale(0.76)">
          <Face2 t={t} look={{ layer, clump: count >= 4 ? ip(t, [pumps[3] + 0.3, pumps[3] + 0.8], [0, 0.5]) : 0 }} />
        </g>
        {/* tetesan terbang dari pompa ke wajah */}
        {pumps.map((p, k) => {
          const a = ip(t, [p + 0.02, p + 0.24], [0, 1], E.in);
          if (a <= 0 || a >= 1) return null;
          const sx = 705, sy = 660;
          const ex = 420 + targets[k][0] * 0.76, ey = 960 + targets[k][1] * 0.76;
          const x = sx + (ex - sx) * a;
          const y = sy + (ey - sy) * a - Math.sin(a * Math.PI) * 140;
          return <ellipse key={k} cx={x} cy={y} rx={18} ry={14} fill="#E3A983" stroke={K.ink} strokeWidth={3} />;
        })}
        {pumps.map((p, k) => (
          <Burst key={k} t={t} t0={p + 0.24} x={420 + targets[k][0] * 0.76} y={960 + targets[k][1] * 0.76} n={6} c={K.orange} r={50} />
        ))}
        <g transform={`translate(800 ${745 + (1 - bot) * -300}) rotate(-18) scale(${bot * 0.92})`}>
          <PumpBottle press={press} />
        </g>
        {/* meter lapisan */}
        <g transform={`translate(0 ${(1 - meter) * 300})`} opacity={meter}>
          <Card x={720} y={880} w={200} h={320} r={30} accent={K.orange} />
          <text x={820} y={935} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.ink2}>
            LAPISAN
          </text>
          {[0, 1, 2, 3].map((k) => {
            const on = spr(t, pumps[k] + 0.22, 10, 220);
            const col = [K.mint, K.yellow, K.orange, K.red][k];
            return (
              <g key={k}>
                <rect x={750} y={1110 - k * 40} width={140} height={32} rx={10} fill="#F1E8EE" />
                <rect x={750} y={1110 - k * 40} width={140 * on} height={32} rx={10} fill={col} stroke={K.ink} strokeWidth={on > 0.05 ? 3 : 0} />
              </g>
            );
          })}
          <text x={820} y={1185} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={40} fill={count >= 3 ? K.red : K.ink}>
            x{count}
          </text>
        </g>
        <Pill t={t} t0={EV.mulus} x={420} y={1240} text="BIAR MULUS?" bg={K.yellow} fg={K.ink} size={30} />
      </Stage2>
      <Title2 t={t} t0={6.45} kicker="TERUS..." color={K.orange} lines={[["Tambah"], [{ i: "foundation" }, "lagi?"]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH! (gaya komik)
export const Salah: React.FC<P> = ({ t }) => {
  const t0 = EV.salah - 0.03;
  const a = Math.max(0, t - t0);
  const s = spr(t, t0, 8, 300, 1.1);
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
        {/* halftone */}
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
      </Stage2>
    </AbsoluteFill>
  );
};

// ================================================================== 4. GRAFIK: lebih banyak ≠ lebih bagus
const curveY = (x: number) => {
  const f = x < 0.4 ? 1 - ((x - 0.4) / 0.4) ** 2 : 1 - ((x - 0.4) / 0.6) ** 2;
  return 1110 - (0.08 + 0.82 * Math.max(0, f)) * 400;
};
export const Banyak: React.FC<P> = ({ t }) => {
  const card = spr(t, 10.3, 14, 130);
  const prog = ip(t, [EV.semakin + 0.1, EV.bagus + 0.1], [0, 1], E.io);
  const X0 = 170, XW = 700;
  let d = "";
  const N = 60;
  for (let i = 0; i <= N * prog; i++) {
    const x = i / N;
    d += `${i === 0 ? "M" : "L"}${(X0 + x * XW).toFixed(1)} ${curveY(x).toFixed(1)} `;
  }
  const mx = X0 + prog * XW;
  const my = curveY(prog);
  const col = prog < 0.55 ? K.teal : prog < 0.72 ? K.orange : K.red;
  const pas = ip(t, [EV.belum, EV.belum + 0.4], [0, 1]);
  const bad = ip(t, [EV.bagus - 0.05, EV.bagus + 0.35], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${(1 - card) * 200})`} opacity={card}>
          <Card x={90} y={610} w={840} h={620} accent={K.blue} />
          {/* zona */}
          <rect x={X0 + 0.22 * XW} y={680} width={0.36 * XW} height={430} rx={16} fill={K.mint} opacity={pas * 0.8} />
          <rect x={X0 + 0.72 * XW} y={680} width={0.28 * XW} height={430} rx={16} fill="#FFD3DC" opacity={bad} />
          <text x={X0 + 0.4 * XW} y={715} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.teal} opacity={pas}>
            TITIK PAS
          </text>
          <text x={X0 + 0.86 * XW} y={715} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill={K.red} opacity={bad}>
            CAKEY
          </text>
          {/* sumbu */}
          <line x1={X0} y1={1110} x2={X0 + XW + 10} y2={1110} stroke={K.ink} strokeWidth={5} strokeLinecap="round" />
          <line x1={X0} y1={1110} x2={X0} y2={680} stroke={K.ink} strokeWidth={5} strokeLinecap="round" />
          <path d={`M${X0 + XW} 1098 L${X0 + XW + 18} 1110 L${X0 + XW} 1122`} fill="none" stroke={K.ink} strokeWidth={5} strokeLinecap="round" />
          <path d={`M${X0 - 12} 692 L${X0} 674 L${X0 + 12} 692`} fill="none" stroke={K.ink} strokeWidth={5} strokeLinecap="round" />
          <text x={X0 + XW} y={1160} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={24} fill={K.ink2}>
            jumlah foundation →
          </text>
          <text transform={`translate(${X0 - 24} 900) rotate(-90)`} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={24} fill={K.ink2}>
            hasil makeup →
          </text>
          {/* tetes di sumbu x */}
          {[0, 1, 2, 3, 4].map((k) => {
            const p = spr(t, EV.banyak + k * 0.18, 10, 220);
            const n = k + 1;
            return (
              <g key={k} transform={`translate(${X0 + 70 + k * 140} 1135) scale(${p})`}>
                {Array.from({ length: n }, (_, j) => (
                  <ellipse key={j} cx={(j - (n - 1) / 2) * 13} cy={-2} rx={6} ry={8} fill={K.orange} />
                ))}
              </g>
            );
          })}
          <path d={d} fill="none" stroke={K.ink} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" opacity={0.15} transform="translate(0 6)" />
          <path d={d} fill="none" stroke={col} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
          {prog > 0 ? (
            <g transform={`translate(${mx} ${my})`}>
              <circle r={26} fill={K.white} stroke={K.ink} strokeWidth={5} />
              <circle r={14} fill={col} />
            </g>
          ) : null}
          <text x={905} y={1210} textAnchor="end" fontFamily={SANS} fontWeight={500} fontSize={18} fill={K.ink2} opacity={0.8}>
            *grafik konsep, bukan data
          </text>
        </g>
        <Burst t={t} t0={EV.bagus} x={X0 + 0.86 * XW} y={760} c={K.red} />
      </Stage2>
      <Title2 t={t} t0={10.3} kicker="FAKTANYA" color={K.blue} hl={K.sky} lines={[["Lebih", "banyak", "≠"], [{ i: "lebih bagus" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. 3 PENYEBAB
const CauseArt: React.FC<{ i: number; a: number; t: number }> = ({ i, a, t }) => {
  if (i === 0)
    return (
      <g>
        <rect x={-95} y={10} width={190} height={60} rx={10} fill="url(#kepi)" />
        {Array.from({ length: 6 }, (_, k) => {
          const curl = ip(a, [0.1 + k * 0.08, 0.5 + k * 0.08], [0, 1]);
          return (
            <g key={k} transform={`translate(${-80 + k * 32} 10) rotate(${-curl * 28 * (k % 2 ? 1 : -1)})`}>
              <rect x={-14} y={-6} width={28} height={8} rx={4} fill="#EDE3DE" stroke="#B9A79E" strokeWidth={2} />
            </g>
          );
        })}
        {[[-50, -24], [20, -28], [70, -22]].map(([x, y], k) => (
          <ellipse key={k} cx={x} cy={y + (1 - ip(a, [0.4 + k * 0.1, 0.7 + k * 0.1], [0, 1], E.out5)) * -60} rx={14} ry={11} fill="#E3A983" stroke={K.ink} strokeWidth={2.5} opacity={ip(a, [0.4 + k * 0.1, 0.5 + k * 0.1], [0, 1])} />
        ))}
      </g>
    );
  if (i === 1)
    return (
      <g>
        {[0, 1, 2, 3].map((k) => {
          const p = ip(a, [0.05 + k * 0.12, 0.25 + k * 0.12], [0, 1], E.back);
          return <rect key={k} x={-80} y={50 - k * 26 - (1 - p) * 30} width={160} height={22} rx={8} fill={["#F7D1B3", "#EDBA94", "#E0A47E", "#D18E69"][k]} stroke={K.ink} strokeWidth={2.5} opacity={p} />;
        })}
        <path d="M-20 -54 L-6 -30 L-24 -8 L-4 20" fill="none" stroke={K.red} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={120} strokeDashoffset={120 * (1 - ip(a, [0.65, 0.9], [0, 1]))} />
      </g>
    );
  return (
    <g>
      {[
        ["Cuci muka", true],
        ["Pelembap", false],
      ].map(([lbl, ok], k) => (
        <g key={k} transform={`translate(-90 ${-30 + k * 56})`}>
          <rect width={38} height={38} rx={10} fill={ok ? K.teal : K.red} stroke={K.ink} strokeWidth={3} />
          {ok ? (
            <g transform="translate(19 19)">
              <Tick p={ip(a, [0.1, 0.4], [0, 1])} size={24} />
            </g>
          ) : (
            <path d="M10 10 L28 28 M28 10 L10 28" stroke={K.white} strokeWidth={6} strokeLinecap="round" strokeDasharray={30} strokeDashoffset={30 * (1 - ip(a, [0.45, 0.75], [0, 1]))} />
          )}
          <text x={52} y={28} fontFamily={SANS} fontWeight={800} fontSize={24} fill={K.ink} textDecoration={ok ? undefined : "line-through"}>
            {lbl as string}
          </text>
        </g>
      ))}
    </g>
  );
};

export const Sebab: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.kering, a: "Kulit kering", b: "makeup nempel di kulit kering", c: K.sky },
    { t0: EV.tebal, a: "Produk terlalu tebal", b: "lapisan numpuk, gampang retak", c: K.pink2 },
    { t0: EV.tepat - 0.35, a: "Persiapan kurang", b: "contoh: lupa pakai pelembap", c: K.lemon },
  ];
  return (
    <AbsoluteFill>
      <Stage2>
        {items.map((it, i) => {
          const y = 600 + i * 210;
          const pop = spr(t, 14.55 + i * 0.12, 12, 170);
          const fl = ip(t, [it.t0 - 0.12, it.t0 + 0.18], [0, 1], E.io);
          const sy = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
          const shown = fl >= 0.5;
          const a = Math.max(0, (t - it.t0) / 1.2);
          const act = shown && t < (items[i + 1]?.t0 ?? 99) - 0.2 ? 1 : 0;
          if (pop <= 0.001) return null;
          return (
            <g key={i} transform={`translate(510 ${y + 95}) scale(${pop * (1 + act * 0.02)}, ${pop * Math.max(0.02, sy)}) translate(-510 ${-(y + 95)})`}>
              <Card x={90} y={y} w={840} h={190} r={32} fill={shown ? K.white : "#FBEFF5"} />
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
                  <text x={365} y={y + 88} fontFamily={SANS} fontWeight={900} fontSize={42} fill={K.ink}>
                    {it.a}
                  </text>
                  <text x={365} y={y + 132} fontFamily={SANS} fontWeight={600} fontSize={26} fill={K.ink2}>
                    {it.b}
                  </text>
                </>
              ) : (
                <>
                  <circle cx={170} cy={y + 95} r={44} fill={K.white} stroke={K.pink} strokeWidth={5} strokeDasharray="10 8" />
                  <text x={170} y={y + 112} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={K.pink}>
                    {i + 1}
                  </text>
                  <rect x={250} y={y + 70} width={420} height={26} rx={13} fill={K.pink2} opacity={0.7} />
                  <rect x={250} y={y + 110} width={280} height={18} rx={9} fill={K.pink2} opacity={0.5} />
                  <text x={850} y={y + 115} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={64} fill={K.pink}>
                    ?
                  </text>
                </>
              )}
            </g>
          );
        })}
      </Stage2>
      <Title2 t={t} t0={14.35} kicker="PENYEBAB CAKEY" color={K.pink} lines={[["Kenapa", "bisa"], [{ i: "cakey?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 6. ANALOGI: mengecat dinding kasar
const WALL = Array.from({ length: 23 }, (_, i) => ({ x: 120 + i * 36, y: 905 + (i % 2 ? -1 : 1) * (14 + rnd(`w${i}`) * 26) }));
const wallPath = WALL.map((p, i) => `${i ? "L" : "M"}${p.x} ${p.y.toFixed(1)}`).join(" ");
const Roller: React.FC<{ t: number; c: string }> = ({ t, c }) => (
  <g>
    <path d="M0 -40 L0 -130 L90 -170 L90 -260" fill="none" stroke={K.ink} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
    <rect x={76} y={-330} width={28} height={80} rx={12} fill={K.yellow} stroke={K.ink} strokeWidth={4} />
    <rect x={-60} y={-70} width={120} height={64} rx={30} fill={c} stroke={K.ink} strokeWidth={5} />
    {[0, 1, 2].map((k) => {
      const ph = ((t * 3 + k / 3) % 1) * 120 - 60;
      return <line key={k} x1={ph} y1={-64} x2={ph} y2={-12} stroke={K.white} strokeWidth={5} opacity={0.5} strokeLinecap="round" />;
    })}
  </g>
);

export const Analogi: React.FC<P> = ({ t }) => {
  const card = spr(t, 22.65, 14, 130);
  const p1 = ip(t, [EV.mengecat, EV.mengecat + 1.1], [0, 1], E.io);
  const p2 = ip(t, [EV.tebal2, EV.tebal2 + 1.2], [0, 1], E.io);
  const pass = t < EV.tebal2 - 0.1 ? p1 : p2;
  const active = (t > EV.mengecat - 0.2 && p1 < 1) || (t > EV.tebal2 - 0.2 && p2 < 1);
  const rx = 110 + pass * 820;
  const crack = ip(t, [EV.halus, EV.halus + 0.5], [0, 1]);
  const rough = Array.from({ length: 22 }, (_, i) => {
    const a = WALL[i], b = WALL[i + 1];
    return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
  });
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(0 ${(1 - card) * 200})`} opacity={card}>
          <Card x={90} y={600} w={840} h={470} accent={K.teal} />
          <clipPath id="wallc">
            <rect x={110} y={620} width={800} height={430} rx={24} />
          </clipPath>
          <g clipPath="url(#wallc)">
            <rect x={110} y={620} width={800} height={430} fill="#EAF6FF" />
            <path d={`${wallPath} L940 1060 L100 1060 Z`} fill="#BFB6C4" />
            {Array.from({ length: 30 }, (_, i) => (
              <circle key={i} cx={120 + rnd(`sp${i}`) * 790} cy={950 + rnd(`sq${i}`) * 90} r={3 + rnd(`sr${i}`) * 5} fill="#9E94A6" />
            ))}
            {/* cat lapis 1 & 2 mengikuti tonjolan */}
            <clipPath id="paint1">
              <rect x={100} y={600} width={Math.max(0, (t < EV.tebal2 - 0.1 ? rx : 930) - 100)} height={500} />
            </clipPath>
            <path d={wallPath} fill="none" stroke="#FF8FB3" strokeWidth={22} strokeLinejoin="round" clipPath="url(#paint1)" opacity={p1 > 0 ? 1 : 0} />
            <clipPath id="paint2">
              <rect x={100} y={600} width={Math.max(0, (p2 > 0 ? 110 + p2 * 820 : 0) - 100)} height={500} />
            </clipPath>
            <path d={wallPath} fill="none" stroke={K.pink} strokeWidth={46} strokeLinejoin="round" clipPath="url(#paint2)" transform="translate(0 -10)" />
            <path d={`${wallPath} L940 1060 L100 1060 Z`} fill="#BFB6C4" transform="translate(0 12)" />
            {/* retak di cat tebal */}
            {rough.filter((_, i) => i % 4 === 1).map((r, i) => (
              <path key={i} d={`M${r.x - 10} ${r.y - 38} l8 12 l-6 10 l10 12`} fill="none" stroke={K.ink} strokeWidth={4} strokeLinecap="round" strokeDasharray={50} strokeDashoffset={50 * (1 - crack)} />
            ))}
          </g>
          {active ? (
            <g transform={`translate(${rx} ${875 - (t < EV.tebal2 - 0.1 ? 0 : 14)})`}>
              <Roller t={t} c={t < EV.tebal2 - 0.1 ? "#FF8FB3" : K.pink} />
            </g>
          ) : null}
          <Pill t={t} t0={EV.kasar} x={290} y={665} text="PERMUKAAN KASAR" bg={K.ink} size={24} />
          <Pill t={t} t0={EV.tebal2 + 0.1} x={740} y={665} text="CAT DITEBALKAN" bg={K.pink} size={24} />
          <Pill t={t} t0={EV.halus} x={520} y={760} text="TETAP NGGAK HALUS!" bg={K.red} size={30} rot={-4} />
        </g>
        {/* persamaan */}
        <Pill t={t} t0={EV.halus + 0.3} x={205} y={1150} text="KULIT KASAR" bg={K.sky} fg={K.ink} size={22} />
        <Pill t={t} t0={EV.halus + 0.4} x={520} y={1150} text="+ FOUNDATION TEBAL" bg={K.pink2} fg={K.ink} size={22} />
        <Pill t={t} t0={EV.halus + 0.5} x={830} y={1150} text="= CAKEY" bg={K.red} size={22} />
      </Stage2>
      <Title2 t={t} t0={22.65} kicker="BAYANGKAN" color={K.teal} hl={K.mint} lines={[["Mengecat"], [{ i: "dinding kasar" }]]} />
    </AbsoluteFill>
  );
};
