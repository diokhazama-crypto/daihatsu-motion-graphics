// "STRETCH MARK BISA HILANG TOTAL?" — adegan. Karakter: Sari (baju & ekspresi beda tiap adegan).
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../stretch.json";
import { Card, E, K, Pill, SANS, SERIF, Spark, Stage2, Title2, ip, rnd, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Sari, Tag, mix, shade, Hand } from "../sari/Sari";
import { Calendar, DoctorBadge, Glint, Jar, Magnifier, NoSign, Note, PregIcon, Tube } from "../sari/props";
import { StepHead, StepStrip, span } from "../sari/flow";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export const SM = { plum: "#8E4FD6", rose: "#F25C8A", lilac: "#EEE4FF", cream: "#FFF5EC", red: "#D9456B", violet: "#9B5CC9", silver: "#F4EEF6" };
const INK = K.ink;
const SKIN = "#F6D2BA";

// ------------------------------------------------------------------ garis stretch mark (mulus, digambar sebagai kurva)
/** age 0 = baru (merah-ungu), 1 = lama (putih keperakan); grow 0-1 = tergambar; fade 0-1 = memudar */
const Marks: React.FC<{ age?: number; grow?: number; fade?: number; n?: number; w?: number; seed?: string; glow?: number }> = ({
  age = 0, grow = 1, fade = 0, n = 5, w = 300, seed = "a", glow = 0,
}) => {
  const c1 = mix(mix(SM.red, SM.violet, 0.45), SM.silver, age);
  const c2 = mix(SM.red, "#FFFFFF", age * 0.9);
  return (
    <g opacity={1 - fade * 0.72}>
      {Array.from({ length: n }, (_, i) => {
        const y = (i - (n - 1) / 2) * 34 + (rnd(seed + i) - 0.5) * 10;
        const L = w * (0.62 + rnd(seed + "l" + i) * 0.38);
        const x0 = -L / 2 + (rnd(seed + "x" + i) - 0.5) * 40;
        const b = 10 + rnd(seed + "b" + i) * 12;
        const d = `M${x0} ${y} C${x0 + L * 0.3} ${y - b} ${x0 + L * 0.6} ${y + b} ${x0 + L} ${y - 4}`;
        const len = L * 1.08;
        const g = Math.max(0, Math.min(1, grow * 1.4 - i * 0.08));
        return (
          <g key={i}>
            {glow > 0 ? <path d={d} fill="none" stroke="#FFF3A6" strokeWidth={34} strokeLinecap="round" opacity={glow * 0.5} /> : null}
            <path d={d} fill="none" stroke={shade(c1, -0.12)} strokeWidth={15 - i % 2 * 3} strokeLinecap="round" strokeDasharray={`${len * g} 2000`} opacity={0.75} />
            <path d={d} fill="none" stroke={c2} strokeWidth={5} strokeLinecap="round" strokeDasharray={`${len * g} 2000`} opacity={0.75} transform="translate(0 -2)" />
          </g>
        );
      })}
    </g>
  );
};

/** panel close-up paha (kartu bulat berisi kulit + stretch mark) */
const ThighPanel: React.FC<{ x: number; y: number; w?: number; h?: number; id: string; children?: React.ReactNode; skin?: string; tilt?: number }> = ({
  x, y, w = 380, h = 420, id, children, skin = SKIN, tilt = 0,
}) => (
  <g transform={`translate(${x} ${y}) rotate(${tilt})`}>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={44} fill={INK} transform="translate(0 9)" />
    <clipPath id={id}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={44} />
    </clipPath>
    <g clipPath={`url(#${id})`}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} fill="#F3E9FF" />
      {Array.from({ length: 12 }, (_, i) => (
        <circle key={i} cx={-w / 2 + 30 + (i % 4) * (w / 4)} cy={-h / 2 + 40 + Math.floor(i / 4) * (h / 3)} r={5} fill="#E0D0F7" />
      ))}
      <defs>
        <linearGradient id={`${id}g`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={shade(skin, -0.12)} />
          <stop offset="0.35" stopColor={shade(skin, 0.18)} />
          <stop offset="0.8" stopColor={skin} />
          <stop offset="1" stopColor={shade(skin, -0.18)} />
        </linearGradient>
      </defs>
      {/* paha: atas lebar, mengecil ke lutut */}
      <path d={`M${-w * 0.42} ${-h / 2 - 10} C${-w * 0.46} ${-h * 0.05} ${-w * 0.36} ${h * 0.3} ${-w * 0.24} ${h / 2 + 10} L${w * 0.26} ${h / 2 + 10} C${w * 0.3} ${h * 0.32} ${w * 0.44} ${h * 0.02} ${w * 0.4} ${-h / 2 - 10} Z`} fill={`url(#${id}g)`} stroke={INK} strokeWidth={5} />
      {/* lutut */}
      <path d={`M${-w * 0.12} ${h / 2 - 34} Q0 ${h / 2 - 50} ${w * 0.14} ${h / 2 - 34}`} fill="none" stroke={shade(skin, -0.25)} strokeWidth={4} strokeLinecap="round" />
      <path d={`M${w * 0.28} ${-h * 0.3} C${w * 0.34} ${-h * 0.1} ${w * 0.3} ${h * 0.12} ${w * 0.2} ${h * 0.32}`} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.35} />
      {/* celana pendek */}
      <path d={`M${-w * 0.47} ${-h / 2 - 10} L${w * 0.45} ${-h / 2 - 10} L${w * 0.43} ${-h / 2 + 62} Q0 ${-h / 2 + 80} ${-w * 0.45} ${-h / 2 + 58} Z`} fill="#7FB8FF" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d={`M${-w * 0.42} ${-h / 2 + 46} Q0 ${-h / 2 + 64} ${w * 0.4} ${-h / 2 + 50}`} fill="none" stroke="#fff" strokeWidth={4} strokeDasharray="10 8" opacity={0.8} />
      <g transform="scale(0.78 1)">
      {children}
      </g>
    </g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={44} fill="none" stroke={INK} strokeWidth={6} />
  </g>
);

const Title: React.FC<{ t: number; t0: number; kicker: string; a: string; b: string; c?: string; size?: number }> = ({ t, t0, kicker, a, b, c = SM.plum, size = 1 }) => (
  <Title2 t={t} t0={t0} kicker={kicker} lines={[[a], [{ i: b }]]} color={c} hl="#FFE7A3" size={size} />
);

// ================================================================== 1. HOOK
export const Hook: React.FC<P> = ({ t }) => {
  const rub = ip(t, [EV.oles - 0.1, EV.oles + 1.6], [0, 1]);
  const days = Math.floor(ip(t, [EV.tiap - 0.1, EV.tiap + 0.8], [3, 14]));
  const pulse = spr(t, EV.hilang0, 7, 300);
  const exp = t < EV.kok - 0.05 ? "worry" : t < EV.ada - 0.1 ? "shock" : t < EV.ketiga ? "think" : "sneaky";
  const pose = t < EV.kok - 0.05 ? "holdR" : t < EV.ada - 0.1 ? "cheeks" : "point";
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.15], [0, 1]);
  const bob = Math.sin(t * 2.3) * 5;
  // krim dioles memutar di paha
  const ang = t * 7;
  const dab = rub > 0 && rub < 1;
  return (
    <AbsoluteFill>
      <Stage2>
        <g transform={`translate(720 ${870 + Math.sin(t * 1.8) * 4})`}>
          <g transform={`scale(${spr(t, -1, 11, 200)})`}>
            <ThighPanel x={0} y={0} w={400} h={440} id="hkth">
              <g transform={`translate(10 60) scale(${1 + pulse * 0.08 * Math.sin(Math.min(1, pulse) * Math.PI)})`}>
                <Marks age={0.05} grow={1} n={6} w={300} seed="hk" glow={ip(t, [EV.hilang0, EV.hilang0 + 0.2, EV.total0 + 0.5], [0, 1, 0])} />
              </g>
              {/* gumpalan krim + jejak oles */}
              {rub > 0 ? (
                <g opacity={1 - ip(t, [EV.oles + 1.4, EV.oles + 2], [0, 1])}>
                  <circle cx={10} cy={60} r={90 * Math.min(1, rub * 2)} fill="#fff" opacity={0.28} />
                  <g transform={`translate(${10 + Math.cos(ang) * 60 * rub} ${60 + Math.sin(ang) * 40 * rub})`}>
                    <ellipse rx={34} ry={22} fill="#FFFDF8" stroke="#EADFD3" strokeWidth={4} />
                    <path d="M-14 -6 Q0 -18 14 -6" fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round" />
                  </g>
                </g>
              ) : null}
            </ThighPanel>
          </g>
          {/* tag ? besar */}
          <g transform={`translate(150 -220) rotate(${8 + Math.sin(t * 3) * 4}) scale(${spr(t, -0.9, 9, 240) * (1 + pulse * 0.15)})`}>
            <circle r={54} fill={INK} transform="translate(0 6)" />
            <circle r={54} fill={K.yellow} stroke={INK} strokeWidth={5} />
            <text y={30} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={86} fill={INK}>
              ?
            </text>
          </g>
          <Tag x={-120} y={250} text="BELUM HILANG" bg={K.red} s={spr(t, EV.hilang0 - 0.05, 9, 260)} rot={-4} />
        </g>
        {/* kalender kecil dicentang tiap hari */}
        <g transform={`translate(905 625) rotate(6) scale(${spr(t, -0.8, 10, 200) * 0.55})`}>
          <Calendar title="OLES" n={days} days={14} c={SM.rose} />
        </g>
        {/* Sari */}
        <clipPath id="hksari">
          <rect x={0} y={560} width={1080} height={560} />
        </clipPath>
        <g clipPath="url(#hksari)">
          <g transform={`translate(285 ${880 + bob}) scale(0.8) rotate(${Math.sin(t * 1.6) * 2})`}>
            <Sari t={t} o={{ outfit: "tee", top: "#8ED8C8", print: "heart" }} exp={exp} pose={pose} item={pose === "holdR" ? <g transform="rotate(-20) scale(0.6)"><Tube c="#FFB8C9" label="KRIM SM" squeeze={dab ? 0.4 + 0.3 * Math.sin(t * 10) : 0} /></g> : undefined} />
          </g>
        </g>
        <Burst t={t} t0={EV.kok} x={285} y={700} c={K.yellow} n={10} r={150} />
        <LockStrip t={t} hot={hot} color={SM.plum} title="3 FAKTA" sub={["biar kamu nggak kecewa", "no. 3 jarang yang tahu"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={560} y={1078} text="Tebak fakta no. 3?" word="" line2="tulis tebakanmu di komen" color={SM.plum} tail="down" />
      </Stage2>
      <Title t={t} t0={-1} kicker="UDAH OLES KRIM TIAP HARI" a="Stretch mark" b="kok nggak hilang?" />
    </AbsoluteFill>
  );
};

// ================================================================== 2. GONTA-GANTI KRIM
const TUBES: [string, string, string][] = [["#FFB8C9", "#fff", "ANTI-SM"], ["#B9E4FF", "#3D7BFF", "HAPUS SM"], ["#FFE08A", "#FF8A3D", "SM HILANG"], ["#C9B8FF", "#fff", "7 HARI"]];
export const Ganti: React.FC<P> = ({ t }) => {
  const s0 = ST.ganti;
  const idx = Math.max(0, Math.min(3, Math.floor((t - EV.gonta + 0.12) / 0.24)));
  const swapP = ((t - EV.gonta + 0.12) / 0.24) % 1;
  const promise = spr(t, EV.janji - 0.05, 9, 240);
  const erase = ip(t, [EV.hapus - 0.05, EV.hapus + 0.6], [0, 1], E.io);
  const fail = spr(t, EV.seminggu + 0.25, 8, 300);
  const exp = t < EV.janji - 0.1 ? "happy" : t < EV.seminggu + 0.25 ? "proud" : t < EV.pernah - 0.05 ? "shock" : "shy";
  const pose = t < EV.seminggu + 0.25 ? "holdR" : t < EV.pernah - 0.05 ? "facepalm" : "mouth";
  const ti = TUBES[t < EV.gonta - 0.1 ? 0 : idx];
  return (
    <AbsoluteFill>
      <Stage2>
        {/* tube lama berjatuhan ke tumpukan */}
        {TUBES.map((tb, i) => {
          const tf = EV.gonta + i * 0.24 + 0.12;
          if (t < tf || i >= 3) return null;
          const a = Math.min(1, (t - tf) / 0.45);
          const x = 160 + i * 70, y = 640 + a * 420 + (1 - a) * -60;
          return (
            <g key={i} transform={`translate(${x} ${Math.min(1060, y)}) rotate(${a * (70 + i * 25)}) scale(0.42)`}>
              <Tube c={tb[0]} cap={tb[1]} label={tb[2]} />
            </g>
          );
        })}
        {/* tube aktif di tengah + label janji */}
        <g transform={`translate(560 ${860 + Math.sin(t * 3) * 6}) rotate(${Math.sin(t * 2.4) * 4})`}>
          <g transform={`scale(${(t > EV.gonta - 0.1 && swapP < 0.3 ? 0.75 + swapP : 1) * spr(t, s0 + 0.1, 10, 220) * 1.05})`}>
            <circle r={200} fill="#fff" opacity={0.6} />
            {Array.from({ length: 10 }, (_, i) => (
              <g key={i} transform={`rotate(${i * 36 + t * 30}) translate(0 -230) scale(${0.5 + 0.5 * Math.sin(t * 5 + i)})`}>
                <Spark s={1} c={i % 2 ? K.yellow : "#fff"} />
              </g>
            ))}
            <Tube c={ti[0]} cap={ti[1]} label={ti[2]} s={1.05} />
          </g>
          {/* stiker janji */}
          <g transform={`translate(150 -150) rotate(${10 - promise * 4}) scale(${promise})`}>
            <path d="M0 -92 L24 -60 L64 -70 L58 -30 L94 -10 L62 14 L74 52 L34 50 L14 86 L-8 54 L-46 66 L-44 28 L-82 8 L-48 -14 L-60 -54 L-20 -48 Z" fill={K.red} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <text y={-6} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={26} fill="#fff">
              HILANG
            </text>
            <text y={26} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={K.yellow}>
              7 HARI!
            </text>
          </g>
          {/* garis X saat janji gagal */}
          {fail > 0.01 ? (
            <g transform={`translate(150 -150) scale(${fail})`}>
              <path d="M-80 -80 L80 80 M80 -80 L-80 80" stroke={INK} strokeWidth={30} strokeLinecap="round" />
              <path d="M-80 -80 L80 80 M80 -80 L-80 80" stroke={K.white} strokeWidth={16} strokeLinecap="round" />
            </g>
          ) : null}
        </g>
        {/* paha: penghapus menyapu, stretch mark tetap */}
        <g transform={`translate(830 ${1000 + Math.sin(t * 2) * 4}) scale(0.55)`} opacity={ip(t, [EV.hapus - 0.3, EV.hapus], [0, 1])}>
          <ThighPanel x={0} y={0} w={340} h={300} id="gtth">
            <g transform="translate(0 40)">
              <Marks age={0.05} n={4} w={240} seed="gt" fade={erase * 0.2} />
            </g>
            <g transform={`translate(${-160 + erase * 320} ${30 + Math.sin(erase * 18) * 14}) rotate(-20)`}>
              <rect x={-44} y={-26} width={88} height={52} rx={10} fill="#FF8FB0" stroke={INK} strokeWidth={5} />
              <rect x={6} y={-26} width={38} height={52} rx={10} fill="#5AA9FF" stroke={INK} strokeWidth={5} />
            </g>
          </ThighPanel>
        </g>
        {/* Sari pakai bathrobe (habis mandi) */}
        <g transform={`translate(215 ${905 + Math.sin(t * 2.2) * 5}) scale(0.72) rotate(${Math.sin(t * 1.7) * 3})`}>
          <Sari t={t} o={{ outfit: "robe", top: "#FFC9D9" }} exp={exp} pose={pose} band="#FF9DB8" item={pose === "holdR" ? <g transform="rotate(-25) scale(0.5)"><Tube c={ti[0]} cap={ti[1]} label={ti[2]} /></g> : undefined} />
        </g>
        <Burst t={t} t0={EV.seminggu + 0.25} x={710} y={710} c={K.red} n={10} r={130} />
        <CommentSticker t={t} t0={EV.pernah - 0.05} x={560} y={1220} text="Kamu pernah juga?" word="PERNAH" color={SM.plum} rot={2} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KEBIASAAN" a="Gonta-ganti" b="krim ajaib" />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="susah hilang total!" bg={["#F3E8FF", "#B78CFF"]} ray={["#D9C2FF", "#E9DBFF"]} dot={SM.plum} />
  </AbsoluteFill>
);

// ================================================================== 4. KULIT MEREGANG CEPAT
export const Regang: React.FC<P> = ({ t }) => {
  const s0 = ST.regang;
  const str = ip(t, [EV.meregang - 0.1, EV.meregang + 0.5], [0, 1], E.io);
  const snap = ip(t, [EV.cepat - 0.05, EV.cepat + 0.2], [0, 1]);
  const fadeM = ip(t, [EV.dipudarkan, EV.dipudarkan + 1], [0, 1], E.io);
  const meter = ip(t, [EV.dipudarkan, EV.susah + 0.3], [0, 0.72], E.io);
  const stop = spr(t, EV.total1 - 0.1, 8, 300);
  const W = 560 + str * 160;
  const exp = t < EV.meregang ? "think" : t < EV.dipudarkan ? "pain" : t < EV.susah ? "relief" : "worry";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* lapisan kulit seperti kain elastis */}
        <g transform="translate(540 820)">
          <rect x={-W / 2} y={-120} width={W} height={240} rx={40} fill={INK} transform="translate(0 9)" />
          <clipPath id="rgclip">
            <rect x={-W / 2} y={-120} width={W} height={240} rx={40} />
          </clipPath>
          <g clipPath="url(#rgclip)">
            <rect x={-W / 2} y={-120} width={W} height={80} fill="#F9D9C6" />
            <rect x={-W / 2} y={-40} width={W} height={160} fill="#F6C1B4" />
            <path d={`M${-W / 2} -40 ${Array.from({ length: 13 }, (_, i) => `Q${-W / 2 + (i + 0.5) * (W / 13)} ${-56 + (i % 2) * 32} ${-W / 2 + (i + 1) * (W / 13)} -40`).join(" ")}`} fill="none" stroke="#E79C94" strokeWidth={5} />
            {/* serat kolagen: elastis meregang, sebagian putus saat "cepat" */}
            {Array.from({ length: 9 }, (_, r) =>
              Array.from({ length: 7 }, (_, c) => {
                const x = -W / 2 + 40 + c * ((W - 80) / 6);
                const y = -10 + r * 14;
                const broken = c === 3 && snap > 0.5;
                const gap = broken ? 26 * snap : 0;
                const len = ((W - 80) / 6) * 0.42;
                return (
                  <g key={`${r}-${c}`} opacity={0.85}>
                    <path d={`M${x - len} ${y} Q${x - len / 2} ${y - 6} ${x - gap} ${y}`} fill="none" stroke="#FFF2E8" strokeWidth={5} strokeLinecap="round" />
                    <path d={`M${x + gap} ${y} Q${x + len / 2} ${y + 6} ${x + len} ${y}`} fill="none" stroke="#FFF2E8" strokeWidth={5} strokeLinecap="round" />
                  </g>
                );
              }),
            )}
            {/* bekas garis yang terbentuk */}
            {snap > 0 ? (
              <g transform="translate(0 -60)" opacity={snap}>
                <ellipse rx={60 + snap * 30} ry={18} fill={mix(SM.red, SM.silver, fadeM * 0.75)} opacity={0.85 - fadeM * 0.35} />
                <ellipse rx={40 + snap * 20} ry={6} fill="#fff" opacity={0.35} />
              </g>
            ) : null}
            <text x={-W / 2 + 24} y={-70} fontFamily={SANS} fontWeight={800} fontSize={22} fill="#B7695E">
              KULIT
            </text>
            <text x={-W / 2 + 24} y={100} fontFamily={SANS} fontWeight={800} fontSize={20} fill="#B7695E">
              serat elastis
            </text>
          </g>
          <rect x={-W / 2} y={-120} width={W} height={240} rx={40} fill="none" stroke={INK} strokeWidth={6} />
          {/* tangan menarik dua sisi */}
          {[-1, 1].map((sg) => (
            <g key={sg} transform={`translate(${sg * (W / 2 + 10)} 0) rotate(${sg * 90}) scale(1.15)`}>
              <Hand kind="fist" flip={sg < 0} />
            </g>
          ))}
          {/* panah regang */}
          {[-1, 1].map((sg) => (
            <g key={`a${sg}`} transform={`translate(${sg * (W / 2 - 30)} -160)`} opacity={ip(t, [EV.meregang - 0.2, EV.meregang], [0, 1]) * (1 - snap * 0.6)}>
              <path d={`M${-sg * 40} 0 L${sg * 30} 0`} stroke={INK} strokeWidth={10} strokeLinecap="round" />
              <path d={`M${sg * 10} -18 L${sg * 34} 0 L${sg * 10} 18`} fill="none" stroke={INK} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
            </g>
          ))}
          {/* kilat putus */}
          {snap > 0 && snap < 1 ? <path d="M0 -150 L-20 -100 L14 -96 L-10 -40" fill="none" stroke={K.yellow} strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" /> : null}
          <Tag x={0} y={-180} text="MEREGANG CEPAT" bg={SM.rose} s={spr(t, EV.meregang + 0.1, 9, 240)} rot={-3} />
        </g>
        {/* meter pudar */}
        <g transform="translate(540 1050)" opacity={ip(t, [EV.dipudarkan - 0.2, EV.dipudarkan + 0.1], [0, 1])}>
          <text x={-330} y={-26} fontFamily={SANS} fontWeight={900} fontSize={26} fill={INK}>
            MEMUDAR
          </text>
          <rect x={-330} y={-10} width={660} height={46} rx={23} fill={INK} transform="translate(0 5)" />
          <rect x={-330} y={-10} width={660} height={46} rx={23} fill="#fff" stroke={INK} strokeWidth={4} />
          <rect x={-326} y={-6} width={652 * meter} height={38} rx={19} fill={SM.plum} />
          <rect x={-326 + 652 * 0.9} y={-14} width={6} height={54} fill={K.red} />
          <text x={330} y={-26} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.red}>
            HILANG TOTAL
          </text>
          {stop > 0.01 ? (
            <g transform={`translate(${-326 + 652 * meter + 20} 14) scale(${stop}) rotate(-8)`}>
              <rect x={-70} y={-30} width={140} height={60} rx={14} fill={K.yellow} stroke={INK} strokeWidth={5} />
              <text y={11} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill={INK}>
                SUSAH
              </text>
            </g>
          ) : null}
        </g>
        {/* Sari kecil, tank top */}
        <g transform={`translate(890 ${640 + Math.sin(t * 2) * 5}) scale(0.42)`}>
          <Sari t={t} o={{ outfit: "tank", top: "#FF9F68" }} exp={exp} pose={t > EV.dipudarkan && t < EV.susah ? "thumb" : "none"} />
        </g>
        <Burst t={t} t0={EV.cepat} x={540} y={760} c={K.yellow} n={10} r={150} />
        <Note x={760} y={1240} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="PENYEBAB" a="Kulit" b="meregang cepat" />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: WARNA = UMUR
export const Warna: React.FC<P> = ({ t }) => {
  const s0 = ST.warna;
  const pa = spr(t, EV.warnanya + 0.05, 10, 200);
  const pb = spr(t, EV.umurnya + 0.1, 10, 200);
  const clk = ip(t, [EV.umurnya - 0.2, EV.lama + 0.4], [0, 1], E.io);
  const ok = spr(t, EV.gampang, 9, 260);
  const mag = (t - s0) * 0.9;
  const lensX = t < EV.putih ? 300 + Math.sin(mag) * 20 : 780 + Math.sin(mag) * 20;
  const exp = t < EV.merah ? "think" : t < EV.putih ? "shock" : "smug";
  return (
    <AbsoluteFill>
      <Stage2>
        {/* garis waktu */}
        <g transform="translate(540 640)" opacity={ip(t, [s0 + 0.2, s0 + 0.5], [0, 1])}>
          <rect x={-380} y={-10} width={760} height={20} rx={10} fill="#fff" stroke={INK} strokeWidth={4} />
          <rect x={-376} y={-6} width={752 * clk} height={12} rx={6} fill={mix(SM.rose, "#C9C2D6", clk)} />
          <text x={-380} y={-24} fontFamily={SANS} fontWeight={900} fontSize={22} fill={SM.rose}>
            BARU
          </text>
          <text x={380} y={-24} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={22} fill="#8D86A0">
            LAMA
          </text>
          <g transform={`translate(${-376 + 752 * clk} 0) rotate(${clk * 720})`}>
            <circle r={26} fill="#fff" stroke={INK} strokeWidth={4} />
            <path d="M0 0 L0 -16 M0 0 L10 6" stroke={INK} strokeWidth={4} strokeLinecap="round" />
          </g>
        </g>
        {/* panel BARU */}
        <g transform={`translate(290 900) scale(${pa}) rotate(${(1 - pa) * -10})`}>
          <ThighPanel x={0} y={0} w={380} h={360} id="wnA">
            <g transform="translate(0 40)">
              <Marks age={0} n={5} w={280} seed="wa" />
            </g>
          </ThighPanel>
          <Tag x={0} y={-205} text="MERAH / UNGU" bg={SM.rose} s={spr(t, EV.merah - 0.1, 9, 260)} />
          <Tag x={-90} y={-130} text="BARU" bg={K.yellow} fg={INK} size={24} s={spr(t, EV.baru - 0.05, 9, 260)} rot={-6} />
          <g transform={`translate(0 222) scale(${ok}) rotate(-3)`}>
            <rect x={-130} y={-30} width={260} height={60} rx={30} fill={K.teal} stroke={INK} strokeWidth={4} />
            <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill="#fff">
              ✓ GAMPANG DIRAWAT
            </text>
          </g>
        </g>
        {/* panel LAMA */}
        <g transform={`translate(770 900) scale(${pb}) rotate(${(1 - pb) * 10})`}>
          <g opacity={ip(t, [EV.putih - 0.3, EV.putih], [0.55, 1])}><ThighPanel x={0} y={0} w={380} h={360} id="wnB" skin="#EFC6AA">
            <g transform="translate(0 40)">
              <Marks age={1} n={5} w={280} seed="wb" />
            </g>
          </ThighPanel></g>
          <Tag x={0} y={-205} text="PUTIH" bg="#8D86A0" s={spr(t, EV.putih - 0.1, 9, 260)} />
          <g transform={`translate(0 222) scale(${spr(t, EV.lama, 9, 260)}) rotate(3)`}>
            <rect x={-110} y={-30} width={220} height={60} rx={30} fill="#fff" stroke={INK} strokeWidth={4} />
            <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
              UDAH LAMA
            </text>
          </g>
        </g>
        {/* kaca pembesar mengamati */}
        <g transform={`translate(${lensX} ${880 + Math.cos(mag * 1.3) * 16}) scale(0.62)`} opacity={ip(t, [EV.warnanya - 0.2, EV.warnanya + 0.1], [0, 1])}>
          <Magnifier id="wnmag" r={110}>
            <rect x={-150} y={-150} width={300} height={300} fill={t < EV.putih ? SKIN : "#EFC6AA"} />
            <g transform="scale(1.7)">
              <Marks age={t < EV.putih ? 0 : 1} n={3} w={140} seed="wm" />
            </g>
          </Magnifier>
        </g>
        {/* Sari: knit kuning */}
        <g transform={`translate(540 ${1110 + Math.sin(t * 2.2) * 4}) scale(0.38)`}>
          <Sari t={t} o={{ outfit: "knit", top: "#F4C26B" }} exp={exp} pose={t < EV.putih ? "pointL" : "pointR"} />
        </g>
        <Note x={790} y={1250} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TERNYATA" a="Warnanya" b="kasih tahu umur" />
    </AbsoluteFill>
  );
};

// ================================================================== 6. 3 LANGKAH
export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah;
  const e = EN.langkah;
  const o = [EV.satu, EV.dua, EV.tiga];
  const w1 = span(t, s0 + 0.1, o[1] - 0.1);
  const w2 = span(t, o[1] - 0.05, o[2] - 0.1);
  const w3 = span(t, o[2] - 0.05, e + 0.5);
  const spot = spr(t, EV.rawat - 0.05, 9, 220);
  const res = ip(t, [EV.hasilnya, EV.kelihatan + 0.4], [0, 1], E.io);
  const jar = ip(t, [EV.pelembap - 0.2, EV.pelembap + 0.4], [0, 1], E.io);
  const massage = Math.max(0, t - EV.dipijat);
  const itch = 1 - ip(t, [EV.gatal - 0.1, EV.kering + 0.3], [0, 1]);
  const no = ip(t, [EV.hindari - 0.05, EV.hindari + 0.4], [0, 1], E.io);
  return (
    <AbsoluteFill>
      <Stage2>
        {/* ---- 1: rawat selagi merah */}
        {w1 > 0.01 ? (
          <g opacity={w1}>
            <StepHead t={t} t0={EV.satu + 0.05} n={1} text="RAWAT SELAGI MERAH" color={SM.rose} />
            <g transform={`translate(660 ${880 + Math.sin(t * 2) * 4})`}>
              <ThighPanel x={0} y={0} w={420} h={380} id="lk1">
                <g transform="translate(0 40)">
                  <Marks age={0} n={5} w={300} seed="l1" fade={res * 0.5} glow={spot * (1 - res)} />
                </g>
                {/* sorotan lampu */}
                <ellipse cx={0} cy={40} rx={190 * spot} ry={120 * spot} fill="#FFF7C2" opacity={0.25} />
                {Array.from({ length: 6 }, (_, i) => (
                  <g key={i} transform={`translate(${-140 + i * 56} ${-40 + (i % 2) * 150}) scale(${res * (0.6 + 0.4 * Math.sin(t * 6 + i))})`}>
                    <Glint s={0.9} />
                  </g>
                ))}
              </ThighPanel>
              {/* meter hasil */}
              <g transform="translate(260 -120)">
                <rect x={-26} y={-120} width={52} height={240} rx={26} fill="#fff" stroke={INK} strokeWidth={4} />
                <rect x={-20} y={114 - 228 * (0.25 + res * 0.7)} width={40} height={228 * (0.25 + res * 0.7)} rx={20} fill={K.teal} />
                <text y={150} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={INK}>
                  HASIL
                </text>
              </g>
              <Tag x={-30} y={235} text="MASIH MERAH = RAWAT!" bg={SM.rose} s={spr(t, EV.merah2, 9, 240)} rot={-3} size={24} />
            </g>
            <g transform={`translate(215 ${930 + Math.sin(t * 2.3) * 5}) scale(0.62)`}>
              <Sari t={t} o={{ outfit: "tee", top: "#9FC6FF", print: "stripe" }} exp={t < EV.hasilnya ? "neutral" : "happy"} pose="pointR" />
            </g>
          </g>
        ) : null}
        {/* ---- 2: pelembap + pijat */}
        {w2 > 0.01 ? (
          <g opacity={w2}>
            <StepHead t={t} t0={EV.dua + 0.05} n={2} text="OLES PELEMBAP + PIJAT" color={SM.plum} />
            <g transform={`translate(640 ${880 + Math.sin(t * 2) * 4})`}>
              <ThighPanel x={0} y={0} w={440} h={380} id="lk2">
                <g transform="translate(0 40)">
                  <Marks age={0.1} n={5} w={300} seed="l2" />
                </g>
                {/* krim mengilap */}
                <ellipse cx={0} cy={40} rx={140 * Math.min(1, massage * 1.5)} ry={90 * Math.min(1, massage * 1.5)} fill="#fff" opacity={0.3} />
                {/* garis gatal */}
                {itch > 0.01
                  ? [-110, 0, 110].map((x, i) => (
                      <path key={i} d={`M${x - 24} ${-70 + i * 8} l12 -14 l12 14 l12 -14 l12 14`} fill="none" stroke={K.red} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" opacity={itch * (0.6 + 0.4 * Math.sin(t * 14 + i))} />
                    ))
                  : null}
                {/* panah pijat memutar */}
                {massage > 0 ? (
                  <g transform={`translate(0 40) rotate(${massage * 140})`} opacity={0.8}>
                    <path d="M-110 0 A110 70 0 0 1 90 -40" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" strokeDasharray="22 16" />
                    <path d="M80 -58 L100 -36 L72 -28" fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" />
                  </g>
                ) : null}
                {/* dua tangan memijat */}
                {massage > 0
                  ? [0, 1].map((k) => {
                      const a = massage * 4 + k * Math.PI;
                      return (
                        <g key={k} transform={`translate(${Math.cos(a) * 80} ${40 + Math.sin(a) * 46}) rotate(${-90 + Math.cos(a) * 15})`}>
                          <Hand kind="open" s={1.1} flip={k === 1} />
                        </g>
                      );
                    })
                  : null}
              </ThighPanel>
              <g transform={`translate(-170 -150) scale(0.75) rotate(-8)`}>
                <Jar c="#CDEBFF" open={jar} label="PELEMBAP" />
              </g>
              <Tag x={40} y={235} text="NGGAK GATAL & KERING" bg={SM.plum} s={spr(t, EV.kering - 0.1, 9, 240)} rot={2} size={24} />
            </g>
            <g transform={`translate(190 ${960 + Math.sin(t * 2.3) * 5}) scale(0.56)`}>
              <Sari t={t} o={{ outfit: "pajama", top: "#B6A4F4" }} exp={t < EV.gatal ? "neutral" : "relief"} pose={t < EV.dipijat ? "holdR" : "thumb"} item={t < EV.dipijat ? <g transform="scale(0.45)"><Jar c="#CDEBFF" label="PELEMBAP" /></g> : undefined} />
            </g>
          </g>
        ) : null}
        {/* ---- 3: dokter kulit + hindari retinoid saat hamil */}
        {w3 > 0.01 ? (
          <g opacity={w3}>
            <StepHead t={t} t0={EV.tiga + 0.05} n={3} text="KONSULTASI DOKTER KULIT" color={K.teal} />
            <g transform={`translate(720 ${790 + Math.sin(t * 2) * 5}) scale(${spr(t, EV.dokter - 0.15, 9, 230)})`}>
              <DoctorBadge s={0.95} />
              {Array.from({ length: 6 }, (_, i) => (
                <g key={i} transform={`rotate(${i * 60 + t * 40}) translate(0 -130) scale(${0.6 + 0.3 * Math.sin(t * 5 + i)})`}>
                  <Spark s={1} c={i % 2 ? K.yellow : "#fff"} />
                </g>
              ))}
            </g>
            {/* hindari retinoid saat hamil */}
            <g transform={`translate(700 1010) scale(${spr(t, EV.hindari - 0.1, 9, 240)})`}>
              <g transform="translate(-120 0) scale(0.62)">
                <NoSign p={no}>
                  <g transform="rotate(-30) scale(0.55)">
                    <Tube c="#FFD6A6" label="RETINOID" />
                  </g>
                </NoSign>
              </g>
              <text x={-10} y={10} fontFamily={SANS} fontWeight={900} fontSize={44} fill={INK}>
                +
              </text>
              <g transform={`translate(110 0) scale(${0.95 * spr(t, EV.hamil - 0.1, 9, 240)})`}>
                <circle r={68} fill="#FFE3EC" stroke={INK} strokeWidth={5} />
                <PregIcon />
              </g>
              <Tag x={0} y={120} text="LAGI HAMIL? HINDARI" bg={K.red} s={spr(t, EV.hamil, 9, 240)} size={22} />
            </g>
            <g transform={`translate(240 ${930 + Math.sin(t * 2.3) * 5}) scale(0.62)`}>
              <Sari t={t} o={{ outfit: "blazer", top: "#fff" }} exp={t < EV.hindari ? "smug" : "worry"} pose={t < EV.hindari ? "peace" : "stop"} />
            </g>
          </g>
        ) : null}
        <StepStrip t={t} t0={s0} opens={o} labels={["RAWAT DINI", "PIJAT", "DOKTER"]} color={SM.plum} title="3 FAKTA · 3 CARA" end={e} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="LAKUKAN INI" a="Biar" b="cepat pudar" size={0.92} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. NORMAL
const TONES = ["#FAD9C4", "#E9B48F", "#C98B67", "#F2C3A2", "#A8704F"];
export const Normal: React.FC<P> = ({ t }) => {
  const s0 = ST.normal;
  return (
    <AbsoluteFill>
      <Stage2>
        {/* deretan kulit beragam dengan stretch mark */}
        {TONES.map((c, i) => {
          const p = spr(t, EV.kebanyakan - 0.05 + i * 0.11, 10, 220);
          const x = 140 + i * 200;
          const y = 760 + (i % 2) * 60 + Math.sin(t * 2.4 + i) * 6;
          return (
            <g key={i} transform={`translate(${x} ${y}) scale(${p * 0.48}) rotate(${(i - 2) * 4})`}>
              <ThighPanel x={0} y={0} w={300} h={300} id={`nm${i}`} skin={c}>
                <g transform="translate(0 40)">
                  <Marks age={i % 2 ? 0.9 : 0.1} n={4} w={210} seed={`nm${i}`} />
                </g>
              </ThighPanel>
              <g transform={`translate(110 -130) scale(${spr(t, EV.punya - 0.1 + i * 0.05, 9, 260)})`}>
                <path d="M0 26 C-38 0 -46 -26 -26 -40 C-12 -50 0 -40 0 -30 C0 -40 12 -50 26 -40 C46 -26 38 0 0 26 Z" fill={K.pink} stroke={INK} strokeWidth={5} />
              </g>
            </g>
          );
        })}
        <g transform={`translate(540 ${1010 + Math.sin(t * 2) * 5}) scale(0.64)`}>
          <Sari t={t} o={{ outfit: "hoodie", top: "#FFB3C7", print: "heart" }} exp={t < EV.punya ? "happy" : "laugh"} pose="shrug" />
        </g>
        <Pill t={t} t0={EV.normal - 0.05} x={540} y={640} text="NORMAL & WAJAR" bg={K.teal} size={34} />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="TENANG" a="Stretch mark itu" b="normal kok!" />
    </AbsoluteFill>
  );
};

// ================================================================== 8. CTA
export const Cta: React.FC<P> = ({ t }) => {
  const s0 = ST.cta;
  return (
    <AbsoluteFill>
      <Stage2>
        <Poll
          t={t}
          kamu={EV.kamu}
          atau={EV.atau}
          komen={EV.komen}
          color={SM.plum}
          a={{ name: "MERAH", c: SM.rose, bg: "#FFE6EE", t0: EV.tim1, art: () => <g transform="translate(0 10) scale(0.7)"><ThighPanel x={0} y={0} w={300} h={260} id="cta1"><g transform="translate(0 40)"><Marks age={0} n={4} w={200} seed="c1" /></g></ThighPanel></g> }}
          b={{ name: "PUTIH", c: "#8D86A0", bg: "#F1EEF6", t0: EV.tim2, art: () => <g transform="translate(0 10) scale(0.7)"><ThighPanel x={0} y={0} w={300} h={260} id="cta2" skin="#EFC6AA"><g transform="translate(0 40)"><Marks age={1} n={4} w={200} seed="c2" /></g></ThighPanel></g> }}
        />
      </Stage2>
      <Title t={t} t0={s0 + 0.05} kicker="KAMU TIM MANA?" a="Stretch mark-mu" b="warna apa?" />
    </AbsoluteFill>
  );
};
