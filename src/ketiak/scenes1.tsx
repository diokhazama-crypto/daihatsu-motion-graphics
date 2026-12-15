// Adegan 1-7: mitos, SALAH, kebiasaan sehari-hari, gesekan, cukur, produk tidak cocok, proses melanin
import React from "react";
import { AbsoluteFill } from "remotion";
import {
  C, Chip, Cross, E, EV, Glass, Label, P, Pop, SANS, Section, Stage, Stamp, Title, ToneBar, Underarm, ip, spr,
} from "./kit";

// ------------------------------------------------------------------ ikon
export const Shirt: React.FC<{ color?: string }> = ({ color = C.lav }) => (
  <path
    d="M-30 -50 L-70 -30 L-90 10 L-60 25 L-50 5 L-50 60 L50 60 L50 5 L60 25 L90 10 L70 -30 L30 -50 Q0 -25 -30 -50 Z"
    fill={color}
    stroke={C.ink}
    strokeWidth={5}
    strokeLinejoin="round"
  />
);
export const Razor: React.FC<{ color?: string }> = ({ color = C.mint }) => (
  <g>
    <rect x={-12} y={-10} width={24} height={110} rx={12} fill={color} stroke={C.ink} strokeWidth={5} />
    <rect x={-55} y={-48} width={110} height={42} rx={10} fill={C.paper} stroke={C.ink} strokeWidth={5} />
    <line x1={-45} y1={-27} x2={45} y2={-27} stroke="#9AA3AD" strokeWidth={5} />
  </g>
);
export const Bottle: React.FC<{ color?: string }> = ({ color = C.peach }) => (
  <g>
    <rect x={-22} y={-78} width={44} height={28} rx={8} fill={C.paper} stroke={C.ink} strokeWidth={5} />
    <rect x={-42} y={-52} width={84} height={130} rx={24} fill={color} stroke={C.ink} strokeWidth={5} />
    <rect x={-26} y={-15} width={52} height={50} rx={6} fill={C.paper} />
  </g>
);
export const Drop: React.FC<{ color?: string }> = ({ color = "#8FD3FF" }) => (
  <path d="M0 -55 C25 -20 42 5 42 25 A42 42 0 0 1 -42 25 C-42 5 -25 -20 0 -55 Z" fill={color} stroke={C.ink} strokeWidth={5} />
);

const Shower: React.FC<{ t: number; t0: number }> = ({ t, t0 }) => (
  <g>
    <path d="M140 -120 L140 -40 Q140 0 100 0 L40 0" fill="none" stroke="#C9D2DC" strokeWidth={18} strokeLinecap="round" />
    <path d="M-60 -10 L60 -10 L40 30 L-40 30 Z" fill="#DDE4EC" stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
    {Array.from({ length: 14 }, (_, i) => {
      const ph = (t * 1.6 + i / 14) % 1;
      const on = ip(t, [t0 - 0.3, t0], [0, 1]);
      return (
        <ellipse
          key={i}
          cx={-34 + (i % 5) * 17 - ph * 60}
          cy={40 + ph * 300}
          rx={5}
          ry={11}
          fill="#8FD3FF"
          opacity={on * (1 - ph)}
          transform={`rotate(20 ${-34 + (i % 5) * 17 - ph * 60} ${40 + ph * 300})`}
        />
      );
    })}
  </g>
);

// ================================================================== 1. MITOS
export const Mitos: React.FC<P> = ({ t }) => {
  const arm = spr(t, 0.05, 15, 90);
  return (
    <AbsoluteFill>
      <Stage>
        <g transform={`translate(430 ${1090 + (1 - arm) * 200}) scale(0.74)`} opacity={arm}>
          <Underarm t={t} dark={0.85} />
        </g>
        <Pop t={t} t0={0.35} x={800} y={760}>
          <Shower t={t} t0={EV.mandi} />
        </Pop>
        <Chip t={t} t0={EV.ketiak + 0.3} x={230} y={1060} text="GELAP" color="#7A4E3C" fg={C.paper} />
      </Stage>
      <Title t={t} t0={0.0} kicker="MITOS ATAU FAKTA?" lines={[["Ketiak", "gelap", "karena"], [{ i: "jarang mandi?" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. SALAH BESAR
export const Salah: React.FC<P> = ({ t }) => {
  const shake = t - EV.salah < 0.3 ? Math.sin(t * 90) * 14 * (1 - (t - EV.salah) / 0.3) : 0;
  const cr = ip(t, [EV.salah + 0.1, EV.salah + 0.5], [0, 1]);
  return (
    <AbsoluteFill style={{ transform: `translateX(${shake}px)` }}>
      <Stage>
        <rect width={1080} height={1920} fill={C.red} opacity={ip(t, [EV.salah, EV.salah + 0.25], [0.35, 0])} />
        <g transform="translate(430 1090) scale(0.74)">
          <Underarm t={t} dark={0.85} />
        </g>
        <g transform="translate(800 760)">
          <Shower t={t} t0={EV.mandi} />
          <g transform="translate(0 40)">
            <circle r={110} fill="none" stroke={C.red} strokeWidth={14} opacity={cr} />
            <Cross p={cr} size={110} />
          </g>
        </g>
        <Stamp t={t} t0={EV.salah} text="SALAH!" y={560} />
        <Chip t={t} t0={EV.besar} x={430} y={1220} text="GELAP ≠ KOTOR" color={C.gold} size={38} />
      </Stage>
    </AbsoluteFill>
  );
};

// ================================================================== 3. KEBIASAAN SEHARI-HARI
export const Kebiasaan: React.FC<P> = ({ t }) => {
  const items = [
    { t0: EV.beberapa, x: 220, icon: <Shirt />, n: "1" },
    { t0: EV.kebiasaan, x: 540, icon: <Razor />, n: "2" },
    { t0: EV.sehari, x: 860, icon: <Bottle />, n: "3" },
  ];
  const tone = ip(t, [EV.warna, EV.gelap + 0.4], [0.18, 0.78], E.io);
  const bar = spr(t, EV.warna - 0.3, 15, 140);
  const dark = ip(t, [EV.warna, EV.gelap + 0.4], [0.1, 0.85], E.io);
  return (
    <AbsoluteFill>
      <Stage>
        {items.map((it, i) => (
          <Pop key={i} t={t} t0={it.t0} x={it.x} y={720} rot={-12}>
            <Glass x={-130} y={-130} w={260} h={260} r={44} />
            <g transform="translate(0 10)">{it.icon}</g>
            <circle cx={-100} cy={-100} r={32} fill={C.gold} />
            <text x={-100} y={-89} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={C.ink}>
              {it.n}
            </text>
          </Pop>
        ))}
        {/* kebiasaan -> warna */}
        {bar > 0.01 ? (
          <g opacity={bar} transform={`translate(0 ${(1 - bar) * 60})`}>
            <g transform="translate(250 1110) scale(0.42)">
              <Underarm t={t} dark={dark} />
            </g>
            <ToneBar x={420} y={1090} w={480} v={tone} label="WARNA KULIT KETIAK" />
          </g>
        ) : null}
      </Stage>
      <Title t={t} t0={3.3} kicker="TERNYATA PENYEBABNYA" color={C.gold} lines={[["Kebiasaan"], [{ i: "sehari-hari" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 4. GESEKAN
export const Gesekan: React.FC<P> = ({ t }) => {
  const inP = spr(t, EV.pertama, 15, 120);
  const rub = ip(t, [EV.gesekan - 0.2, EV.gesekan + 0.2], [0, 1]);
  const press = ip(t, [EV.ketat, EV.ketat + 0.3], [0, 1], E.back);
  const fx = Math.sin(t * 9) * 90 * rub;
  const heat = ip(t, [EV.gesekan, EV.ketat + 0.4], [0, 1]);
  const Y = 960;
  return (
    <AbsoluteFill>
      <Stage>
        <g opacity={inP} transform={`translate(0 ${(1 - inP) * 120})`}>
          {/* permukaan kulit */}
          <rect x={100} y={Y} width={880} height={270} rx={30} fill="#F7B9A4" />
          {Array.from({ length: 10 }, (_, i) => (
            <ellipse key={i} cx={145 + i * 88} cy={Y + 40} rx={42} ry={28} fill="#FFD2BC" stroke="#E5A48C" strokeWidth={3} />
          ))}
          <rect x={100} y={Y} width={880} height={270} rx={30} fill={C.red} opacity={heat * 0.3} />
          {/* panas / gesekan */}
          {Array.from({ length: 9 }, (_, i) => {
            const ph = (t * 1.8 + i / 9) % 1;
            return (
              <path
                key={i}
                d="M0 0 q8 -14 0 -28 q-8 -14 0 -28"
                transform={`translate(${150 + i * 95} ${Y - 10 - ph * 90})`}
                fill="none"
                stroke={C.red}
                strokeWidth={5}
                strokeLinecap="round"
                opacity={heat * (1 - ph)}
              />
            );
          })}
          {/* kain pakaian */}
          <g transform={`translate(${fx} ${Y - 70 + press * 46})`}>
            <rect x={120} y={-40} width={840} height={80} rx={18} fill={C.lav} stroke={C.ink} strokeWidth={5} />
            {Array.from({ length: 14 }, (_, i) => (
              <line key={i} x1={150 + i * 58} y1={-30} x2={170 + i * 58} y2={30} stroke={C.ink} strokeWidth={3} opacity={0.25} />
            ))}
          </g>
          {/* panah dua arah */}
          <g opacity={rub} transform={`translate(540 ${Y - 190})`}>
            <line x1={-200} y1={0} x2={200} y2={0} stroke={C.cream} strokeWidth={10} strokeLinecap="round" />
            <path d="M-230 0 L-190 -26 L-190 26 Z" fill={C.cream} />
            <path d="M230 0 L190 -26 L190 26 Z" fill={C.cream} />
          </g>
          {/* tekan ke bawah saat "ketat" */}
          {[300, 540, 780].map((x, i) => (
            <g key={i} opacity={press} transform={`translate(${x} ${Y - 150 + Math.sin(t * 8 + i) * 6})`}>
              <path d="M0 -40 L0 10 M-20 -10 L0 12 L20 -10" stroke={C.gold} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
            </g>
          ))}
        </g>
        <Chip t={t} t0={EV.ketat + 0.2} x={540} y={1290} text="GESEKAN BERULANG" color={C.gold} size={32} />
      </Stage>
      <Title t={t} t0={EV.pertama} kicker="PENYEBAB #1" color={C.lav} lines={[["Gesekan"], [{ i: "pakaian ketat" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. CUKUR
export const Cukur: React.FC<P> = ({ t }) => {
  const inP = spr(t, EV.kedua, 15, 120);
  const sweep = ip(t, [EV.mencukur, EV.iritasi], [0, 1], E.io);
  const hair = 1 - ip(t, [EV.mencukur + 0.3, EV.iritasi - 0.2], [0, 1]);
  const bumps = ip(t, [EV.iritasi, EV.iritasi + 0.6], [0, 1]);
  const rx = 260 + Math.sin(sweep * Math.PI * 3) * 120;
  const ry = 830 + sweep * 260;
  const tips = ["Pisau tumpul", "Cukur kering", "Melawan arah bulu"];
  return (
    <AbsoluteFill>
      <Stage>
        <g opacity={inP} transform={`translate(360 ${1000 + (1 - inP) * 120}) scale(0.82)`}>
          <Underarm t={t} hair={Math.max(0.05, hair)} bumps={bumps} red={bumps} />
        </g>
        {sweep > 0 && sweep < 1 ? (
          <g transform={`translate(${rx} ${ry}) rotate(-30)`}>
            <Razor />
          </g>
        ) : null}
        {tips.map((s, i) => (
          <Chip key={s} t={t} t0={EV.bulu + 0.3 + i * 0.3} x={770} y={700 + i * 110} text={s.toUpperCase()} color={i === 2 ? C.rose : C.paper} size={24} />
        ))}
        <Chip t={t} t0={EV.iritasi + 0.15} x={380} y={1250} text="IRITASI" color={C.red} fg={C.paper} size={34} />
      </Stage>
      <Title t={t} t0={EV.kedua} kicker="PENYEBAB #2" color={C.mint} lines={[["Cara", "cukur"], [{ i: "yang salah" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 6. PRODUK TIDAK COCOK
const Piece: React.FC<{ color: string; tab: number }> = ({ color, tab }) => (
  <path
    d={`M-110 -110 L110 -110 L110 -30 ${tab > 0 ? "Q170 -40 170 0 Q170 40 110 30" : "Q60 -40 60 0 Q60 40 110 30"} L110 110 L-110 110 Z`}
    fill={color}
    stroke={C.ink}
    strokeWidth={6}
    strokeLinejoin="round"
  />
);
export const Produk: React.FC<P> = ({ t }) => {
  const join = ip(t, [EV.tidak - 0.2, EV.cocok], [0, 1], E.io);
  const bounce = ip(t, [EV.cocok, EV.cocok + 0.35], [0, 1], E.back);
  const lx = 330 + join * 90 - bounce * 70;
  const rx = 760 - join * 90 + bounce * 70;
  const x = ip(t, [EV.cocok + 0.05, EV.cocok + 0.4], [0, 1]);
  return (
    <AbsoluteFill>
      <Stage>
        <Pop t={t} t0={EV.produk - 0.1} x={lx} y={920}>
          <Piece color={C.peach} tab={1} />
          <g transform="translate(-10 10) scale(0.9)">
            <Bottle color={C.rose} />
          </g>
        </Pop>
        <Pop t={t} t0={EV.produk + 0.1} x={rx} y={920}>
          <g transform="scale(-1 1)">
            <Piece color="#F6C7A8" tab={-1} />
          </g>
          <text x={14} y={-14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={C.ink}>
            KONDISI
          </text>
          <text x={14} y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={C.ink}>
            KULITMU
          </text>
        </Pop>
        <g transform="translate(545 920)" opacity={x}>
          <circle r={56} fill={C.ink} />
          <Cross p={x} size={60} />
        </g>
        <Chip t={t} t0={EV.produk + 0.4} x={330} y={1130} text="PEWANGI KUAT" color={C.paper} size={26} />
        <Chip t={t} t0={EV.produk + 0.7} x={330} y={1220} text="ALKOHOL TINGGI" color={C.paper} size={26} />
        <Chip t={t} t0={EV.kondisi} x={770} y={1130} text="SENSITIF" color={C.rose} size={26} />
        <Chip t={t} t0={EV.kondisi + 0.2} x={770} y={1220} text="MUDAH LEMBAP" color={C.rose} size={26} />
      </Stage>
      <Title t={t} t0={EV.ketiga} kicker="PENYEBAB #3" color={C.peach} lines={[["Produk"], [{ i: "tidak cocok" }]]} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. PROSES: IRITASI -> MELANIN
const Bolt: React.FC = () => (
  <path d="M10 -70 L-30 5 L0 5 L-15 70 L35 -15 L5 -15 Z" fill={C.gold} stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
);
export const Melanin: React.FC<P> = ({ t }) => {
  const inP = spr(t, EV.ketika, 16, 110);
  const glow = ip(t, [EV.melanin - 0.1, EV.melanin + 0.4], [0, 1]);
  const emit = ip(t, [EV.melanin, EV.meningkat + 0.3], [0, 1]);
  const pig = ip(t, [EV.meningkat, EV.gelap3 + 0.4], [0, 1], E.io);
  const hits = [0, 1, 2].map((k) => EV.iritasi2 + k * 0.28);
  return (
    <AbsoluteFill>
      <Stage>
        <g opacity={inP} transform={`translate(0 ${(1 - inP) * 140})`}>
          <Section t={t} x={110} y={660} w={860} pig={pig} glow={glow} emit={emit} />
          {hits.map((h, k) => {
            const a = t - h;
            if (a < 0) return null;
            const fall = ip(t, [h, h + 0.18], [0, 1], E.in);
            const fade = ip(t, [h + 0.5, h + 0.9], [1, 0]);
            const x = 260 + k * 280;
            return (
              <g key={k} opacity={fade}>
                <g transform={`translate(${x} ${470 + fall * 150})`}>
                  <Bolt />
                </g>
                {fall >= 1 ? <circle cx={x} cy={640} r={30 + a * 160} fill="none" stroke={C.red} strokeWidth={8 * (1 - Math.min(1, a))} /> : null}
              </g>
            );
          })}
          <Chip t={t} t0={EV.berulang} x={540} y={1150} text="IRITASI BERULANG" color={C.red} fg={C.paper} size={30} />
        </g>
        <Label t={t} t0={EV.melanin + 0.1} x={253} y={943} tx={170} ty={1220} text="melanosit" />
        <Label t={t} t0={EV.meningkat + 0.2} x={830} y={860} tx={790} ty={1235} text="butir melanin" />
      </Stage>
      <Title t={t} t0={EV.ketika} kicker="PROSESNYA" color={C.gold} lines={[["Iritasi", "memicu"], [{ i: "melanin" }]]} />
    </AbsoluteFill>
  );
};
