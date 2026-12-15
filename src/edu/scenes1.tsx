// Adegan 1-7: hook, 1 hal terlupa, regenerasi kulit, sel mati menumpuk, scrub tiap hari, SALAH!, skin barrier rusak
import React from "react";
import { AbsoluteFill } from "remotion";
import { C, Check, Chip, Defs, E, EV, Face, Glass, Pop, SANS, SERIF, Title, ip, rnd, spr } from "./kit";

type P = { t: number };

export const Stage: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
    <Defs />
    {children}
  </svg>
);

// ------------------------------------------------------------------ produk skincare ilustrasi
const Product: React.FC<{ kind: string; color: string }> = ({ kind, color }) => {
  if (kind === "dropper")
    return (
      <g>
        <ellipse cx={0} cy={-120} rx={26} ry={34} fill="#2B2030" />
        <ellipse cx={-8} cy={-130} rx={7} ry={12} fill="#fff" opacity={0.3} />
        <rect x={-30} y={-92} width={60} height={26} rx={6} fill="#D9B77A" />
        <rect x={-58} y={-68} width={116} height={160} rx={30} fill={color} opacity={0.9} />
        <rect x={-58} y={-68} width={116} height={160} rx={30} fill="url(#glass)" />
        <rect x={-40} y={-10} width={80} height={60} rx={8} fill={C.cream} opacity={0.9} />
        <rect x={-28} y={4} width={56} height={6} rx={3} fill={color} />
        <rect x={-28} y={18} width={40} height={5} rx={2.5} fill="#bbb" />
      </g>
    );
  if (kind === "jar")
    return (
      <g>
        <rect x={-78} y={-70} width={156} height={44} rx={14} fill="#E9D3B0" />
        <rect x={-78} y={-70} width={156} height={14} rx={7} fill="#fff" opacity={0.35} />
        <rect x={-72} y={-30} width={144} height={96} rx={26} fill={color} />
        <rect x={-72} y={-30} width={144} height={96} rx={26} fill="url(#glass)" />
        <rect x={-46} y={0} width={92} height={36} rx={8} fill={C.cream} opacity={0.9} />
      </g>
    );
  return (
    <g>
      <path d="M-46 -90 L46 -90 L36 80 L-36 80 Z" fill={color} />
      <path d="M-46 -90 L46 -90 L36 80 L-36 80 Z" fill="url(#glass)" />
      <rect x={-50} y={-102} width={100} height={18} rx={4} fill="#E9D3B0" />
      <rect x={-24} y={80} width={48} height={40} rx={8} fill="#2B2030" />
      <rect x={-26} y={-40} width={52} height={70} rx={6} fill={C.cream} opacity={0.9} />
    </g>
  );
};

const Tag: React.FC<{ t: number; t0: number; text: string }> = ({ t, t0, text }) => {
  if (t < t0) return null;
  const a = t - t0;
  const ang = 32 * Math.exp(-a * 3.2) * Math.cos(a * 11);
  const s = spr(t, t0, 10, 200);
  return (
    <g transform={`rotate(${ang}) scale(${s})`}>
      <line x1={0} y1={0} x2={0} y2={40} stroke={C.gold} strokeWidth={3} />
      <path d="M-70 40 L50 40 L80 72 L50 104 L-70 104 Z" fill={C.gold} />
      <circle cx={52} cy={72} r={7} fill={C.ink} />
      <text x={-12} y={83} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={C.ink}>
        {text}
      </text>
    </g>
  );
};

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const dull = ip(t, [EV.kusam - 0.05, EV.kusam + 0.5], [0, 1]);
  const tex = ip(t, [EV.tekstur, EV.tekstur + 0.8], [0, 1], E.io);
  const faceIn = spr(t, 0.05, 15, 90);
  const lens = spr(t, EV.tekstur + 0.15, 13, 120);
  const items = [
    { x: 165, y: 770, kind: "dropper", color: "#F2A0B0", rot: -14, d: 0.3, price: "459rb" },
    { x: 900, y: 650, kind: "jar", color: "#B8A6F5", rot: 12, d: 0.44, price: "690rb" },
    { x: 170, y: 1110, kind: "tube", color: "#8FD9C6", rot: 10, d: 0.58, price: "325rb" },
  ];
  const recede = ip(t, [EV.kusam, EV.kusam + 0.6], [1, 0.75]);
  return (
    <AbsoluteFill>
      <Stage>
        {/* halo di belakang wajah */}
        <circle cx={520} cy={900} r={360 * faceIn} fill={C.peach} opacity={0.12 * (1 - dull * 0.6)} filter="url(#soft)" />
        <circle cx={520} cy={900} r={300} fill="none" stroke={C.peach} strokeOpacity={0.25 * faceIn} strokeWidth={2} strokeDasharray="4 14" transform={`rotate(${t * 12} 520 900)`} />
        <g transform={`translate(520 ${900 + (1 - faceIn) * 160}) scale(${0.9 * faceIn})`} opacity={faceIn}>
          <Face t={t} dull={dull} texture={tex} />
        </g>
        {items.map((it, i) => {
          const s = spr(t, it.d, 10, 160);
          const fy = Math.sin(t * 1.7 + i * 2) * 10;
          return s > 0 ? (
            <g key={i} transform={`translate(${it.x} ${it.y + fy}) rotate(${it.rot + (1 - s) * 40}) scale(${s * recede})`} opacity={recede}>
              <Product kind={it.kind} color={it.color} />
              <g transform="translate(0 -70)">
                <Tag t={t} t0={EV.mahal - 0.04 + i * 0.07} text={it.price} />
              </g>
            </g>
          ) : null;
        })}
        {/* kaca pembesar tekstur */}
        {lens > 0.01 ? (
          <g transform={`translate(700 930) scale(${lens})`}>
            <clipPath id="lensclip">
              <circle r={112} />
            </clipPath>
            <g clipPath="url(#lensclip)">
              <rect x={-120} y={-120} width={240} height={240} fill={C.skin2} style={{ filter: "saturate(0.4) brightness(0.85)" }} />
              {Array.from({ length: 16 }, (_, i) => {
                const bx = (rnd(`lx${i}`) - 0.5) * 200;
                const by = (rnd(`ly${i}`) - 0.5) * 200;
                const br = 10 + rnd(`lr${i}`) * 14;
                const p = ip(t, [EV.tekstur + 0.2 + i * 0.03, EV.tekstur + 0.5 + i * 0.03], [0, 1], E.back);
                return (
                  <g key={i} transform={`translate(${bx} ${by}) scale(${p})`}>
                    <circle r={br} fill="#B07A66" />
                    <circle cx={-br * 0.3} cy={-br * 0.35} r={br * 0.35} fill="#fff" opacity={0.35} />
                  </g>
                );
              })}
            </g>
            <circle r={112} fill="url(#glass)" opacity={0.5} />
            <circle r={112} fill="none" stroke={C.cream} strokeWidth={14} />
            <line x1={80} y1={80} x2={150} y2={150} stroke={C.cream} strokeWidth={26} strokeLinecap="round" />
          </g>
        ) : null}
        <Chip t={t} t0={EV.kusam} x={520} y={605} text="KUSAM" color="#9B93A3" fg={C.cream} />
        <Chip t={t} t0={EV.tekstur + 0.15} x={720} y={1115} text="BERTEKSTUR" color={C.peach} />
      </Stage>
      <Title t={t} t0={0.02} kicker="SKINCARE UDAH MAHAL" lines={[["Kok", "wajah", "masih"], [{ i: "kusam?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. 1 HAL TERLUPA
export const Lupa: React.FC<P> = ({ t }) => {
  const rows = ["Cleanser", "Toner", "Serum", "Moisturizer", "Sunscreen"];
  const t0 = 4.05;
  const card = spr(t, t0, 16, 120);
  const one = spr(t, EV.satu - 0.05, 9, 220, 1.1);
  const glowRow = ip(t, [EV.satu, EV.satu + 0.3], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - card) * 120})`} opacity={card}>
          <Glass x={90} y={600} w={600} h={590} />
          <text x={130} y={665} fontFamily={SANS} fontWeight={800} fontSize={26} letterSpacing={5} fill={C.gold}>
            RUTINITAS KAMU
          </text>
          {rows.map((r, i) => {
            const d = t0 + 0.25 + i * 0.14;
            const p = ip(t, [d, d + 0.35], [0, 1], E.out5);
            const ck = ip(t, [d + 0.15, d + 0.4], [0, 1]);
            return (
              <g key={r} transform={`translate(${(1 - p) * 60} ${700 + i * 78})`} opacity={p}>
                <rect x={130} y={0} width={52} height={52} rx={14} fill={C.mint} />
                <g transform="translate(156 27)">
                  <Check p={ck} size={30} />
                </g>
                <text x={210} y={38} fontFamily={SANS} fontWeight={700} fontSize={36} fill={C.cream}>
                  {r}
                </text>
              </g>
            );
          })}
          {/* baris misteri */}
          {(() => {
            const d = t0 + 1.0;
            const p = ip(t, [d, d + 0.4], [0, 1], E.out5);
            const pulse = 0.5 + 0.5 * Math.sin(t * 8);
            return (
              <g transform={`translate(0 ${700 + 5 * 78 + 4})`} opacity={p}>
                <rect x={118} y={-12} width={540} height={76} rx={18} fill={C.gold} opacity={glowRow * (0.15 + 0.1 * pulse)} />
                <rect x={130} y={0} width={52} height={52} rx={14} fill="none" stroke={C.gold} strokeWidth={4} strokeDasharray="8 7" />
                <text x={156} y={39} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.gold}>
                  ?
                </text>
                <rect x={210} y={14} width={300} height={26} rx={13} fill={C.gold} opacity={0.25 + 0.35 * pulse} />
              </g>
            );
          })()}
        </g>
        {/* angka 1 + gelombang kejut */}
        {[0, 0.12, 0.24].map((d, i) => {
          const a = t - EV.satu - d;
          if (a < 0 || a > 0.9) return null;
          return <circle key={i} cx={820} cy={850} r={60 + a * 420} fill="none" stroke={C.gold} strokeWidth={10 * (1 - a / 0.9)} opacity={1 - a / 0.9} />;
        })}
        {one > 0.01 ? (
          <g transform={`translate(820 850) scale(${0.4 + one * 0.6 + (1 - Math.min(1, one)) * 0})`} opacity={Math.min(1, one * 1.5)}>
            <circle r={150} fill={C.gold} opacity={0.18} filter="url(#soft)" />
            <text y={140} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={420} fill={C.gold}>
              1
            </text>
          </g>
        ) : null}
        <Chip t={t} t0={EV.penting} x={820} y={1080} text="PENTING" color={C.gold} size={30} />
        {/* kilau di sekitar angka */}
        {Array.from({ length: 8 }, (_, i) => {
          const a = t - EV.penting - i * 0.05;
          if (a < 0) return null;
          const ang = (i / 8) * Math.PI * 2;
          const r = 170 + a * 60;
          const s = Math.max(0, 1 - a / 1.2);
          return (
            <path
              key={i}
              transform={`translate(${820 + Math.cos(ang) * r} ${850 + Math.sin(ang) * r}) scale(${s})`}
              d="M0 -18 L5 -5 L18 0 L5 5 L0 18 L-5 5 L-18 0 L-5 -5 Z"
              fill={C.cream}
            />
          );
        })}
      </Stage>
      <Title t={t} t0={4.0} kicker="JANGAN-JANGAN..." color={C.gold} lines={[["Ada", "1", "hal"], [{ i: "yang terlupa" }]]} />
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ penampang kulit
const Epidermis: React.FC<{ x: number; y: number; w: number; h: number; rows?: number; o?: number }> = ({ x, y, w, h, rows = 3, o = 1 }) => {
  const cells: React.ReactNode[] = [];
  const cw = 64;
  for (let r = 0; r < rows; r++) {
    const off = r % 2 ? cw / 2 : 0;
    for (let i = -1; i < w / cw + 1; i++) {
      const cx = x + i * cw + off + cw / 2;
      const cy = y + (r + 0.5) * (h / rows);
      cells.push(
        <g key={`${r}-${i}`}>
          <ellipse cx={cx} cy={cy} rx={cw * 0.46} ry={h / rows * 0.42} fill="#FFC9B5" stroke="#E79A8C" strokeWidth={3} />
          <circle cx={cx + 4} cy={cy + 2} r={7} fill="#D9788A" opacity={0.7} />
        </g>,
      );
    }
  }
  return <g opacity={o}>{cells}</g>;
};

const Dermis: React.FC<{ x: number; y: number; w: number; h: number; t: number }> = ({ x, y, w, h, t }) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="url(#derm)" />
    {Array.from({ length: 6 }, (_, i) => {
      const yy = y + 30 + i * (h / 6);
      let d = `M${x} ${yy}`;
      for (let k = 0; k <= 12; k++) {
        const xx = x + (k / 12) * w;
        d += ` L${xx.toFixed(1)} ${(yy + Math.sin(k * 1.3 + i + t * 0.8) * 12).toFixed(1)}`;
      }
      return <path key={i} d={d} fill="none" stroke="#FFD1D6" strokeWidth={5} strokeOpacity={0.35} strokeLinecap="round" />;
    })}
    <path d={`M${x + 120} ${y + h} Q${x + 160} ${y + 40} ${x + 220} ${y + h}`} fill="none" stroke="#B3263F" strokeWidth={10} strokeOpacity={0.6} />
    <path d={`M${x + w - 260} ${y + h} Q${x + w - 210} ${y + 60} ${x + w - 160} ${y + h}`} fill="none" stroke="#B3263F" strokeWidth={10} strokeOpacity={0.6} />
  </g>
);

const Korneum: React.FC<{ x: number; y: number; w: number; dead?: number }> = ({ x, y, w, dead = 0 }) => (
  <g>
    {[0, 1].map((r) =>
      Array.from({ length: Math.ceil(w / 92) + 1 }, (_, i) => (
        <rect
          key={`${r}-${i}`}
          x={x + i * 92 - (r ? 46 : 0)}
          y={y + r * 22}
          width={86}
          height={18}
          rx={9}
          fill={dead ? C.dead : "#FFE6D8"}
          stroke={dead ? "#A69C96" : "#EDBFAE"}
          strokeWidth={2.5}
        />
      )),
    )}
  </g>
);

const Label: React.FC<{ x: number; y: number; text: string; o: number }> = ({ x, y, text, o }) => (
  <g opacity={o} transform={`translate(${x + (1 - o) * -20} ${y})`}>
    <rect x={0} y={-24} width={text.length * 17 + 36} height={44} rx={22} fill={C.ink} opacity={0.75} />
    <text x={18} y={7} fontFamily={SANS} fontWeight={700} fontSize={26} fill={C.cream}>
      {text}
    </text>
  </g>
);

// ================================================================== 3. REGENERASI
export const Renew: React.FC<P> = ({ t }) => {
  const L = (k: number) => ip(t, [EV.tahukah + 0.55 + k * 0.32, EV.tahukah + 0.95 + k * 0.32], [0, 1], E.out5);
  const box = spr(t, EV.tahukah - 0.1, 16, 120);
  const flow = ip(t, [EV.perbarui - 0.1, EV.perbarui + 0.4], [0, 1]);
  const X = 90, Y = 600, W = 840;
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - box) * 100})`} opacity={box}>
          <rect x={X} y={Y + 10} width={W} height={530} rx={40} fill="#000" opacity={0.3} filter="url(#soft)" />
          <clipPath id="renewclip">
            <rect x={X} y={Y} width={W} height={530} rx={40} />
          </clipPath>
          <g clipPath="url(#renewclip)">
            <rect x={X} y={Y} width={W} height={530} fill="#1D1528" />
            <g transform={`translate(0 ${(1 - L(0)) * 120})`} opacity={L(0)}>
              <Dermis x={X} y={Y + 270} w={W} h={260} t={t} />
            </g>
            <g transform={`translate(0 ${(1 - L(1)) * 120})`} opacity={L(1)}>
              <rect x={X} y={Y + 60} width={W} height={212} fill="url(#epi)" />
              <Epidermis x={X} y={Y + 62} w={W} h={208} o={1 - flow * 0.55} />
            </g>
            <g transform={`translate(0 ${(1 - L(2)) * 120})`} opacity={L(2)}>
              <rect x={X} y={Y} width={W} height={62} fill="#F7D3C3" />
              <Korneum x={X} y={Y + 10} w={W} />
            </g>
            {/* sel baru naik dari bawah -> pipih di atas */}
            {flow > 0
              ? Array.from({ length: 13 }, (_, i) => {
                  const ph = (((t - EV.perbarui) * 0.42 + i / 13 + rnd(`ph${i}`) * 0.1) % 1 + 1) % 1;
                  const cx = X + 60 + i * 60 + Math.sin(ph * 6 + i) * 8;
                  const cy = Y + 255 - ph * 210;
                  const rx = 24 + ph * 18;
                  const ry = 21 - ph * 13;
                  const col = ph < 0.6 ? "#FFB09A" : ph < 0.85 ? "#FFE1D2" : C.dead;
                  const o = flow * Math.min(1, ph * 6) * Math.min(1, (1 - ph) * 6);
                  return (
                    <g key={i} opacity={o}>
                      <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill={col} stroke="#fff" strokeWidth={3} />
                      {ph < 0.7 ? <circle cx={cx} cy={cy} r={6 * (1 - ph)} fill="#D9788A" /> : null}
                    </g>
                  );
                })
              : null}
            {/* panah naik */}
            {flow > 0
              ? [0, 1, 2].map((k) => {
                  const a = ((t * 1.3 + k / 3) % 1);
                  return (
                    <path
                      key={k}
                      transform={`translate(${X + W - 56} ${Y + 250 - a * 170})`}
                      d="M-18 10 L0 -8 L18 10"
                      fill="none"
                      stroke="#fff"
                      strokeWidth={7}
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      opacity={flow * Math.sin(a * Math.PI)}
                    />
                  );
                })
              : null}
          </g>
          <rect x={X} y={Y} width={W} height={530} rx={40} fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
          <Label x={X + 22} y={Y + 31} text="Stratum korneum" o={L(2)} />
          <Label x={X + 22} y={Y + 110} text="Epidermis" o={L(1)} />
          <Label x={X + 22} y={Y + 320} text="Dermis" o={L(0)} />
          {/* ikon siklus */}
          {(() => {
            const s = spr(t, EV.perbarui, 12, 150);
            return s > 0.01 ? (
              <g transform={`translate(${X + W - 110} ${Y + 440}) scale(${s})`}>
                <circle r={62} fill={C.ink} opacity={0.75} />
                <g transform={`rotate(${t * 140})`}>
                  <path d="M-38 -10 A40 40 0 0 1 30 -26" fill="none" stroke={C.mint} strokeWidth={9} strokeLinecap="round" />
                  <path d="M38 10 A40 40 0 0 1 -30 26" fill="none" stroke={C.mint} strokeWidth={9} strokeLinecap="round" />
                  <path d="M22 -40 L34 -24 L14 -16" fill="none" stroke={C.mint} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
                  <path d="M-22 40 L-34 24 L-14 16" fill="none" stroke={C.mint} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
                </g>
              </g>
            ) : null;
          })()}
        </g>
        <Chip t={t} t0={EV.perbarui + 0.3} x={520} y={1215} text="REGENERASI ALAMI" color={C.mint} size={30} />
      </Stage>
      <Title t={t} t0={7.1} kicker="TAHUKAH KAMU?" color={C.rose} lines={[["Kulit", "memperbarui"], [{ i: "sel-selnya" }, "sendiri"]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 4. SEL MATI MENUMPUK
const SunIcon: React.FC<{ dim: number }> = ({ dim }) => (
  <g>
    {Array.from({ length: 8 }, (_, i) => (
      <line key={i} x1={0} y1={-52} x2={0} y2={-68} stroke={C.gold} strokeWidth={8} strokeLinecap="round" transform={`rotate(${i * 45})`} opacity={1 - dim * 0.6} />
    ))}
    <circle r={38} fill={C.gold} />
    <path d="M0 -38 A38 38 0 0 1 0 38 Z" fill="#7D7585" opacity={dim} />
  </g>
);

export const Dead: React.FC<P> = ({ t }) => {
  const box = spr(t, 12.0, 16, 120);
  const X = 90, Y = 590, W = 840, SURF = 760;
  const flakes = Array.from({ length: 16 }, (_, k) => {
    const layer = Math.floor(k / 6);
    return {
      x: X + 40 + ((k % 6) * 140 + rnd(`fx${k}`) * 50 + layer * 55) % 780,
      y: SURF - 12 - layer * 20 - rnd(`fy${k}`) * 6,
      w: 100 + rnd(`fw${k}`) * 40,
      r: (rnd(`fr${k}`) - 0.5) * 14,
      d: EV.menumpuk + Math.floor(k / 2) * 0.11,
    };
  });
  const ray = ip(t, [EV.kusam2 - 1.1, EV.kusam2 - 0.6], [0, 1]);
  const cards = [
    { t0: EV.kusam2, label: "KUSAM", sub: "cahaya tak terpantul rata" },
    { t0: EV.kasar, label: "KASAR", sub: "permukaan tidak halus" },
    { t0: EV.makeup, label: "MAKEUP", sub: "tidak menempel rata" },
  ];
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(0 ${(1 - box) * 100})`} opacity={box}>
          <rect x={X} y={Y + 10} width={W} height={300} rx={36} fill="#000" opacity={0.3} filter="url(#soft)" />
          <clipPath id="deadclip">
            <rect x={X} y={Y} width={W} height={300} rx={36} />
          </clipPath>
          <g clipPath="url(#deadclip)">
            <rect x={X} y={Y} width={W} height={300} fill="#221B2C" />
            <rect x={X} y={SURF} width={W} height={200} fill="url(#epi)" />
            <Epidermis x={X} y={SURF + 4} w={W} h={140} rows={2} />
            {/* sinar cahaya */}
            {ray > 0 ? (
              <g opacity={ray}>
                <line x1={X + 60} y1={Y - 10} x2={X + 60 + (330 - 60) * ray} y2={Y - 10 + (SURF - 70 - Y + 10) * ray} stroke={C.gold} strokeWidth={10} strokeLinecap="round" />
                {[-150, -110, -60, -20, 30].map((a, i) => {
                  const p = ip(t, [EV.kusam2 - 0.6 + i * 0.05, EV.kusam2 - 0.2 + i * 0.05], [0, 1]);
                  const rad = (a * Math.PI) / 180;
                  return (
                    <line
                      key={i}
                      x1={X + 330}
                      y1={SURF - 70}
                      x2={X + 330 + Math.cos(rad) * 140 * p}
                      y2={SURF - 70 + Math.sin(rad) * 140 * p}
                      stroke={C.gold}
                      strokeWidth={5}
                      strokeDasharray="10 10"
                      strokeDashoffset={-t * 80}
                      opacity={0.7 * p}
                    />
                  );
                })}
              </g>
            ) : null}
            {flakes.map((f, k) => {
              const s = spr(t, f.d, 9, 200);
              if (s <= 0) return null;
              return (
                <g key={k} transform={`translate(${f.x} ${f.y - (1 - s) * 260}) rotate(${f.r * s + (1 - s) * 40})`}>
                  <rect x={-f.w / 2} y={-9} width={f.w} height={18} rx={9} fill={C.dead} stroke="#8E847F" strokeWidth={2.5} />
                  <rect x={-f.w / 2 + 10} y={-6} width={f.w * 0.4} height={4} rx={2} fill="#fff" opacity={0.35} />
                </g>
              );
            })}
          </g>
          <rect x={X} y={Y} width={W} height={300} rx={36} fill="none" stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
          <Chip t={t} t0={EV.menumpuk + 0.5} x={X + 200} y={Y + 52} text="SEL KULIT MATI" color={C.dead} size={26} />
        </g>
        {cards.map((c, i) => {
          const x = 117 + i * 275;
          const s = spr(t, c.t0, 12, 170);
          if (s <= 0.01) return null;
          return (
            <g key={i} transform={`translate(${x + 127} ${1075}) scale(${s}) translate(${-127} ${-135})`} opacity={Math.min(1, s * 2)}>
              <Glass x={0} y={0} w={255} h={270} r={30} />
              <g transform="translate(127 95)">
                {i === 0 ? <SunIcon dim={ip(t, [c.t0 + 0.2, c.t0 + 0.7], [0, 1])} /> : null}
                {i === 1 ? (
                  <g>
                    <path d="M-80 20 L-60 -10 L-45 15 L-25 -30 L-5 10 L15 -20 L35 18 L55 -15 L80 20" fill="none" stroke={C.peach} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" strokeDasharray={420} strokeDashoffset={420 * (1 - ip(t, [c.t0 + 0.1, c.t0 + 0.6], [0, 1]))} />
                    <rect x={-80} y={26} width={160} height={14} rx={7} fill={C.peach} opacity={0.3} />
                  </g>
                ) : null}
                {i === 2 ? (
                  <g>
                    <path d="M-70 -30 Q-80 -60 -30 -55 Q10 -70 40 -45 Q85 -40 70 0 Q80 40 30 45 Q-20 60 -50 35 Q-90 20 -70 -30 Z" fill="#E8B596" />
                    {[[-30, -20, 14], [20, 10, 18], [-10, 30, 10], [45, -25, 11]].map(([x2, y2, r2], j) => (
                      <circle key={j} cx={x2} cy={y2} r={r2 * ip(t, [c.t0 + 0.2 + j * 0.08, c.t0 + 0.5 + j * 0.08], [0, 1], E.back)} fill="#2D2438" />
                    ))}
                  </g>
                ) : null}
              </g>
              <text x={127} y={205} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={C.cream}>
                {c.label}
              </text>
              <text x={127} y={240} textAnchor="middle" fontFamily={SANS} fontWeight={500} fontSize={19} fill={C.cream} opacity={0.75}>
                {c.sub}
              </text>
            </g>
          );
        })}
      </Stage>
      <Title t={t} t0={12.0} kicker="MASALAHNYA" color={C.peach} lines={[["Sel", "kulit", "mati"], [{ i: "menumpuk" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. SCRUB TIAP HARI?
const ScrubPad: React.FC = () => (
  <g>
    <ellipse cx={0} cy={8} rx={66} ry={58} fill="#000" opacity={0.25} />
    <ellipse rx={66} ry={58} fill="#7FCBB8" />
    <ellipse rx={66} ry={58} fill="url(#glass)" opacity={0.6} />
    {Array.from({ length: 22 }, (_, i) => (
      <circle key={i} cx={(rnd(`sx${i}`) - 0.5) * 100} cy={(rnd(`sy${i}`) - 0.5) * 84} r={4 + rnd(`sr${i}`) * 3} fill="#fff" opacity={0.75} />
    ))}
    <rect x={-50} y={-14} width={100} height={28} rx={14} fill="#3E8C7C" opacity={0.9} />
  </g>
);

export const Scrub: React.FC<P> = ({ t }) => {
  const days = ["SEN", "SEL", "RAB", "KAM", "JUM", "SAB", "MIN"];
  const faceIn = spr(t, 18.85, 15, 110);
  const g0 = EV.gosok;
  const active = t > g0 - 0.3;
  const enter = ip(t, [g0 - 0.3, g0], [0, 1], E.out5);
  const w = (t - g0) * Math.PI * 2 * 2.3;
  const px = 520 + Math.cos(w) * 46 + (1 - enter) * 500;
  const py = 870 + Math.sin(w * 2) * 22;
  const red = ip(t, [g0, g0 + 2.2], [0, 0.9]);
  const q = spr(t, 19.0, 8, 120);
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(420 ${860 + (1 - faceIn) * 120}) scale(${0.74 * faceIn})`} opacity={faceIn}>
          <Face t={t} red={red} />
        </g>
        {/* butiran beterbangan */}
        {active
          ? Array.from({ length: 26 }, (_, i) => {
              const life = 0.7;
              const a = ((t - g0) + i * (life / 26)) % life;
              if (t - g0 < i * (life / 26) - life) return null;
              const ang = rnd(`ga${i}`) * Math.PI * 2;
              const sp = 160 + rnd(`gs${i}`) * 200;
              const x = px + Math.cos(ang) * sp * a;
              const y = py + Math.sin(ang) * sp * a + 300 * a * a;
              return <circle key={i} cx={x} cy={y} r={5 * (1 - a / life)} fill="#E9FFF8" opacity={enter * (1 - a / life)} />;
            })
          : null}
        {active ? (
          <g transform={`translate(${px} ${py}) rotate(${Math.sin(w) * 10})`} opacity={enter}>
            <ScrubPad />
          </g>
        ) : null}
        {/* garis gerak */}
        {active
          ? [0, 1, 2].map((k) => (
              <path key={k} d={`M${px + 80} ${py - 40 + k * 40} q 30 -10 60 0`} fill="none" stroke={C.cream} strokeWidth={5} strokeLinecap="round" opacity={0.5 * enter * (0.5 + 0.5 * Math.sin(t * 20 + k))} />
            ))
          : null}
        {q > 0.01 ? (
          <g transform={`translate(830 700) scale(${q}) rotate(${Math.sin(t * 3) * 8})`}>
            <circle r={90} fill={C.rose} opacity={0.18} filter="url(#soft)" />
            <text y={70} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={220} fill={C.rose}>
              ?
            </text>
          </g>
        ) : null}
        {/* kalender seminggu */}
        {days.map((d, k) => {
          const x = 128 + k * 114;
          const p = spr(t, 19.2 + k * 0.04, 15, 160);
          const st = spr(t, EV.setiap + k * 0.09, 9, 260);
          return (
            <g key={d} transform={`translate(${x + 50} ${1180}) scale(${p})`} opacity={p}>
              <rect x={-50} y={-50} width={100} height={100} rx={22} fill="url(#card)" stroke="rgba(255,255,255,0.25)" strokeWidth={2} />
              <text y={-18} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={20} fill={C.cream} opacity={0.75}>
                {d}
              </text>
              {st > 0.01 ? (
                <g transform={`translate(0 18) scale(${st * 0.38})`}>
                  <ScrubPad />
                </g>
              ) : null}
            </g>
          );
        })}
      </Stage>
      <Title t={t} t0={18.85} kicker="TERUS SOLUSINYA..." color={C.rose} lines={[["Digosok", { i: "scrub" }], ["tiap", "hari?"]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 6. SALAH!
export const Salah: React.FC<P> = ({ t }) => {
  const t0 = EV.salah - 0.03;
  const a = t - t0;
  const s = spr(t, t0, 9, 320, 1.2);
  const shake = Math.exp(-Math.max(0, a) * 8);
  const dx = Math.sin(a * 85) * 22 * shake;
  const dy = Math.cos(a * 70) * 14 * shake;
  const x1 = ip(t, [t0, t0 + 0.1], [0, 1]);
  const x2 = ip(t, [t0 + 0.06, t0 + 0.16], [0, 1]);
  const split = 18 * shake;
  const stamp = (col: string, ox: number) => (
    <g transform={`translate(${520 + ox} 900) rotate(-8) scale(${2.2 - 1.2 * s})`}>
      <rect x={-370} y={-125} width={740} height={230} rx={30} fill="none" stroke={col} strokeWidth={16} />
      <text y={60} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={160} fill={col} letterSpacing={2}>
        SALAH!
      </text>
    </g>
  );
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 47%, rgba(255,59,78,${0.55 * Math.max(0.3, shake)}), rgba(40,0,8,0.6) 65%)` }} />
      <Stage>
        <g transform={`translate(${dx} ${dy})`}>
          <g opacity={0.35}>
            <line x1={200} y1={580} x2={200 + 640 * x1} y2={580 + 640 * x1} stroke={C.red} strokeWidth={70} strokeLinecap="round" />
            <line x1={840} y1={580} x2={840 - 640 * x2} y2={580 + 640 * x2} stroke={C.red} strokeWidth={70} strokeLinecap="round" />
          </g>
          {Array.from({ length: 22 }, (_, i) => {
            const ang = (i / 22) * Math.PI * 2 + rnd(`sa${i}`);
            const r = 120 + a * (900 + rnd(`sv${i}`) * 600);
            const o = Math.max(0, 1 - a * 1.6);
            return a > 0 ? (
              <rect key={i} x={520 + Math.cos(ang) * r} y={900 + Math.sin(ang) * r} width={16} height={46} rx={6} fill={i % 3 ? C.cream : C.red} opacity={o} transform={`rotate(${(ang * 180) / Math.PI + 90} ${520 + Math.cos(ang) * r} ${900 + Math.sin(ang) * r})`} />
            ) : null;
          })}
          <g style={{ mixBlendMode: "screen" }}>
            {stamp("#00E5FF", -split)}
            {stamp("#FF2D55", split)}
          </g>
          {stamp(C.cream, 0)}
        </g>
      </Stage>
    </AbsoluteFill>
  );
};

// ================================================================== 7. SKIN BARRIER RUSAK
export const Barrier: React.FC<P> = ({ t }) => {
  const X = 110, W = 820, TOP = 655, ROWS = 6, RH = 64, BW = 154;
  const bottom = TOP + ROWS * RH;
  const scrubOn = ip(t, [EV.eksfo + 0.7, EV.eksfo + 1.0, EV.iritasi + 0.6, EV.iritasi + 0.9], [0, 1, 1, 0]);
  const sx = 520 + Math.sin((t - EV.eksfo) * Math.PI * 2 * 1.4) * 300;
  const wear = ip(t, [EV.eksfo + 0.8, EV.iritasi + 0.5], [0, 1]);
  const irr = ip(t, [EV.iritasi - 0.1, EV.iritasi + 0.4], [0, 1]);
  const crack = ip(t, [EV.rusak, EV.rusak + 0.4], [0, 1], E.out5);
  const falling: Record<string, number> = { "5-1": 0, "4-2": 1, "5-3": 2, "3-1": 3 };
  const bricks: React.ReactNode[] = [];
  for (let r = 0; r < ROWS; r++) {
    const rowBottomIdx = ROWS - 1 - r; // 0 = baris paling bawah
    const p = spr(t, EV.eksfo + 0.08 + rowBottomIdx * 0.1, 13, 200);
    if (p <= 0.001) continue;
    const off = r % 2 ? -BW / 2 : 0;
    for (let i = 0; i < 7; i++) {
      const bx = X + off + i * (BW + 10);
      const key = `${r}-${i}`;
      const top = r === 0;
      let ty = TOP + r * RH + (1 - p) * -70;
      let rot = 0;
      let o = Math.min(1, p * 1.5);
      if (key in falling) {
        const age = t - (EV.rusak + 0.1 + falling[key] * 0.12);
        if (age > 0) {
          ty += 0.5 * 2600 * age * age;
          rot = age * 160 * (i % 2 ? 1 : -1);
          o *= Math.max(0, 1 - age * 1.2);
        }
      }
      const h = RH - 10 - (top ? wear * 20 : 0);
      bricks.push(
        <g key={key} transform={`rotate(${rot} ${bx + BW / 2} ${ty + h / 2})`} opacity={o}>
          <rect x={bx} y={ty + (top ? wear * 20 : 0)} width={BW} height={h} rx={12} fill={top && wear > 0 ? "#E9B7A5" : "#FFD2BF"} stroke="#E7A08E" strokeWidth={3} />
          <rect x={bx + 12} y={ty + 8 + (top ? wear * 20 : 0)} width={BW * 0.5} height={6} rx={3} fill="#fff" opacity={0.45} />
        </g>,
      );
    }
  }
  return (
    <AbsoluteFill>
      <Stage>
        <clipPath id="wallclip">
          <rect x={X} y={TOP - 120} width={W} height={ROWS * RH + 320} rx={30} />
        </clipPath>
        {/* lapisan hidup di bawah */}
        <rect x={X} y={bottom} width={W} height={140} rx={30} fill="url(#derm)" opacity={ip(t, [EV.eksfo, EV.eksfo + 0.4], [0, 1])} />
        <rect x={X} y={bottom} width={W} height={140} rx={30} fill={C.red} opacity={irr * (0.35 + 0.25 * Math.sin(t * 9))} />
        {/* semen lipid */}
        <rect x={X} y={TOP - 6} width={W} height={ROWS * RH} rx={10} fill={C.gold} opacity={0.55 * ip(t, [EV.eksfo + 0.2, EV.eksfo + 0.8], [0, 1]) * (1 - crack * 0.4)} />
        <g clipPath="url(#wallclip)">{bricks}</g>
        {/* iritan menembus celah */}
        {irr > 0
          ? Array.from({ length: 14 }, (_, i) => {
              const ph = ((t - EV.iritasi) * 0.9 + i / 14) % 1;
              const x = X + 60 + ((i * 131) % 700);
              const y = TOP - 80 + ph * (ROWS * RH + 200);
              return (
                <g key={i} transform={`translate(${x} ${y}) rotate(${t * 200 + i * 40})`} opacity={irr * Math.sin(ph * Math.PI)}>
                  <path d="M0 -16 L5 -5 L16 0 L5 5 L0 16 L-5 5 L-16 0 L-5 -5 Z" fill={C.red} />
                </g>
              );
            })
          : null}
        {/* retakan */}
        {crack > 0 ? (
          <g>
            <path d="M330 655 L360 715 L320 780 L390 845 L360 910 L430 975 L410 1035" fill="none" stroke="#2A0F18" strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={600} strokeDashoffset={600 * (1 - crack)} />
            <path d="M390 845 L470 870 L540 835 L620 880" fill="none" stroke="#2A0F18" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={320} strokeDashoffset={320 * (1 - ip(t, [EV.rusak + 0.15, EV.rusak + 0.5], [0, 1]))} />
            <path d="M330 655 L360 715 L320 780 L390 845 L360 910 L430 975 L410 1035" fill="none" stroke={C.gold} strokeWidth={3} opacity={Math.max(0, 1 - (t - EV.rusak) * 2)} strokeDasharray={600} strokeDashoffset={600 * (1 - crack)} />
          </g>
        ) : null}
        {/* scrub menggosok bagian atas */}
        {scrubOn > 0 ? (
          <g transform={`translate(${sx} ${TOP - 22}) scale(0.7)`} opacity={scrubOn}>
            <ScrubPad />
          </g>
        ) : null}
        {scrubOn > 0
          ? [0, 1].map((k) => (
              <g key={k} opacity={scrubOn * 0.8}>
                <path d={`M${180 + k * 600} ${TOP - 78} l 60 0 m -14 -12 l 14 12 l -14 12`} fill="none" stroke={C.cream} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" transform={k ? `rotate(180 ${210 + k * 600} ${TOP - 78})` : undefined} />
              </g>
            ))
          : null}
        <Pop t={t} t0={EV.eksfo + 0.75} x={250} y={TOP - 78}>
          <text textAnchor="middle" y={10} fontFamily={SANS} fontWeight={800} fontSize={26} fill={C.cream} opacity={scrubOn}>
            GOSOK BERLEBIHAN
          </text>
        </Pop>
        <Chip t={t} t0={EV.eksfo + 0.9} x={760} y={TOP - 78} text="SEL KULIT + LIPID" color={C.cream} size={22} />
        <Chip
          t={t}
          t0={EV.iritasi}
          x={290}
          y={1225}
          text="IRITASI"
          color={C.rose}
          size={32}
          icon={<path d="M0 -16 C10 -4 12 4 6 14 C2 8 -2 8 -6 14 C-12 4 -8 -6 0 -16 Z" fill={C.ink} />}
        />
        <Chip
          t={t}
          t0={EV.rusak + 0.1}
          x={690}
          y={1225}
          text="BARRIER RUSAK"
          color={C.red}
          fg={C.cream}
          size={32}
          icon={
            <g>
              <path d="M0 -17 L17 13 L-17 13 Z" fill={C.cream} />
              <rect x={-2.5} y={-6} width={5} height={11} fill={C.red} />
              <circle cy={9} r={2.6} fill={C.red} />
            </g>
          }
        />
      </Stage>
      <Title t={t} t0={EV.eksfo - 0.05} kicker="SCRUB BERLEBIHAN" color={C.red} lines={[["Skin", "barrier"], [{ i: "bisa rusak" }]]} />
    </AbsoluteFill>
  );
};
