// Komponen bersama video body care (gaya video jerawat): slot terkunci di hook, SALAH!, kartu penyebab (terkunci -> flip),
// pelacak langkah, kartu polling Tim A vs Tim B, plus ilustrasi tubuh (lengan, badan mengangkat tangan).
import React from "react";
import { Burst } from "../cakey2/scenesA";
import { Card, E, K, SANS, SERIF, ip, rnd, spr } from "../cakey/kit";

export { Burst };
export const SKIN = { base: "#F2C3A2", mid: "#E7AC86", dark: "#A8704F", line: "#C98B67", light: "#FAD8C0" };

// ------------------------------------------------------------------ strip "3 PENYEBAB" terkunci sejak frame 0
export const LockStrip: React.FC<{ t: number; hot: number; color: string; title: string; sub: [string, string]; teaser?: React.ReactNode }> = ({
  t, hot, color, title, sub, teaser,
}) => {
  const s = spr(t, -1.2, 13, 190);
  const Y = 1130;
  return (
    <g transform={`translate(0 ${(1 - s) * 160})`} opacity={Math.min(1, s * 2)}>
      <Card x={70} y={Y} w={880} h={120} r={30} fill={K.white} />
      <rect x={70} y={Y} width={880} height={120} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
      <clipPath id="blockc">
        <rect x={70} y={Y} width={880} height={120} rx={30} />
      </clipPath>
      <g clipPath="url(#blockc)">
        <rect x={220 + ((t * 0.7) % 1.4) * 1100} y={Y - 40} width={70} height={200} fill="#fff" opacity={0.55} transform="skewX(-20)" />
      </g>
      <text x={100} y={Y + 52} fontFamily={SANS} fontWeight={900} fontSize={28} letterSpacing={1} fill={color}>
        {title}
      </text>
      <text x={100} y={Y + 88} fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
        {hot > 0.5 ? sub[1] : sub[0]}
      </text>
      {[0, 1, 2].map((i) => {
        const x = 520 + i * 150;
        const p = spr(t, -1.2 + i * 0.09, 10, 240);
        const pulse = (Math.sin(t * 4.2 - i * 0.9) + 1) / 2;
        const h = i === 2 ? hot : 0;
        const wob = Math.sin(t * 5 + i * 1.3) * 4 + h * Math.sin(t * 22) * 5;
        const col = h > 0.5 ? K.red : color;
        return (
          <g key={i} transform={`translate(${x} ${Y + 60}) scale(${p * (1 + pulse * 0.04 + h * 0.14)}) rotate(${wob})`}>
            <rect x={-70} y={-46} width={140} height={92} rx={28} fill="none" stroke={col} strokeWidth={10} opacity={0.12 + pulse * 0.28 + h * 0.3} />
            <rect x={-62} y={-38} width={124} height={76} rx={22} fill={h > 0.5 ? "#FFE3E8" : K.white} stroke={col} strokeWidth={4} strokeDasharray="10 7" />
            <text x={-24} y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill={col}>
              {i + 1}
            </text>
            {i === 2 && teaser && h > 0.5 ? (
              <g transform="translate(24 0)">{teaser}</g>
            ) : (
              <text x={24} y={16} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={46} fill={col}>
                ?
              </text>
            )}
          </g>
        );
      })}
    </g>
  );
};

// ------------------------------------------------------------------ stiker pemancing komen (balon komentar + ajakan 1 kata)
export const CommentIcon: React.FC<{ t: number; color: string; s?: number }> = ({ t, color, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <path d="M-34 -26 Q-34 -38 -22 -38 L22 -38 Q34 -38 34 -26 L34 8 Q34 20 22 20 L-4 20 L-20 36 L-16 20 L-22 20 Q-34 20 -34 8 Z" fill={K.white} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
    {[-14, 0, 14].map((x, i) => (
      <circle key={x} cx={x} cy={-9 - Math.max(0, Math.sin(t * 9 - i * 0.8)) * 5} r={5} fill={color} />
    ))}
  </g>
);
/** stiker "ketik X di komen"; text = baris atas, word = kata yang diminta diketik (disorot) */
export const CommentSticker: React.FC<{ t: number; t0: number; t1?: number; x: number; y: number; text: string; word: string; color: string; rot?: number; tail?: "down" | "none"; line2?: string }> = ({
  t, t0, t1 = 999, x, y, text, word, color, rot = -3, tail = "none", line2: l2,
}) => {
  const p = spr(t, t0, 10, 210) * (1 - ip(t, [t1 - 0.2, t1], [0, 1]));
  if (p <= 0.01) return null;
  const line2 = l2 ?? `ketik "${word}" di komen`;
  const w = Math.max(text.length * 17.5, line2.length * 14.5) + 130;
  const wob = Math.sin((t - t0) * 4) * 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot + wob}) scale(${p * 1.2})`} opacity={Math.min(1, p * 2)}>
      <rect x={-w / 2} y={-46} width={w} height={92} rx={26} fill={K.ink} transform="translate(0 7)" />
      <rect x={-w / 2} y={-46} width={w} height={92} rx={26} fill={K.white} stroke={K.ink} strokeWidth={5} />
      {tail === "down" ? <path d="M30 44 L52 74 L60 44 Z" fill={K.white} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" /> : null}
      {tail === "down" ? <rect x={26} y={36} width={38} height={10} fill={K.white} /> : null}
      <g transform={`translate(${-w / 2 + 52} 2)`}>
        <CommentIcon t={t} color={color} s={0.78} />
      </g>
      <text x={-w / 2 + 100} y={-8} fontFamily={SANS} fontWeight={900} fontSize={28} fill={K.ink}>
        {text}
      </text>
      <text x={-w / 2 + 100} y={26} fontFamily={SANS} fontWeight={800} fontSize={23} fill={K.ink2}>
        {l2 ? l2 : <>ketik <tspan fill={color} fontWeight={900}>"{word}"</tspan> di komen</>}
      </text>
    </g>
  );
};

// ------------------------------------------------------------------ SALAH! (stempel komik + RGB split + kilat)
export const SalahScene: React.FC<{ t: number; t0: number; sub: string; bg: [string, string]; ray: [string, string]; dot: string }> = ({ t, t0, sub, bg, ray, dot }) => {
  const a = Math.max(0, t - t0);
  const s = spr(t, t0, 9, 320, 1);
  const shake = Math.exp(-a * 7);
  const dx = Math.sin(a * 80) * 20 * shake;
  const dy = Math.cos(a * 66) * 12 * shake;
  return (
    <>
      <div style={{ position: "absolute", inset: 0, background: `radial-gradient(circle at 50% 46%, ${bg[0]}, ${bg[1]} 70%)` }} />
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <g transform={`translate(540 880) rotate(${t * 25})`}>
          {Array.from({ length: 20 }, (_, i) => (
            <path key={i} d="M0 0 L-140 -1400 L140 -1400 Z" fill={i % 2 ? ray[0] : ray[1]} transform={`rotate(${i * 18})`} />
          ))}
        </g>
        {Array.from({ length: 14 }, (_, r) =>
          Array.from({ length: 9 }, (_, c) => {
            const x = 60 + c * 120 + (r % 2) * 60;
            const y = 300 + r * 100;
            const d = Math.hypot(x - 540, y - 880) / 900;
            return <circle key={`${r}-${c}`} cx={x} cy={y} r={Math.max(0, 22 * d - 4)} fill={dot} opacity={0.35} />;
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
        {(() => {
          const p = spr(t, t0 + 0.5, 11, 200);
          const w = sub.length * 23 + 90;
          return (
            <g transform={`translate(540 1130) scale(${p}) rotate(-3)`} opacity={Math.min(1, p * 2)}>
              <rect x={-w / 2} y={-44} width={w} height={88} rx={44} fill={K.ink} />
              <text y={14} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={38} fill={K.white}>
                {sub}
              </text>
            </g>
          );
        })()}
      </svg>
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: ip(t, [t0, t0 + 0.03, t0 + 0.16], [0, 0.75, 0]) }} />
    </>
  );
};

// ------------------------------------------------------------------ 3 kartu penyebab: terkunci -> flip terbuka, kamera fokus ke kartu aktif
export type CauseItem = { t0: number; a: string; b: string; c: string };
export const CauseCards: React.FC<{
  t: number; st: number; items: CauseItem[]; color: string; art: (i: number, a: number, t: number) => React.ReactNode; hot: string; id: string; end?: number;
}> = ({ t, st, items, color, art, hot, id, end = 999 }) => {
  const on = items.map((it) => ip(t, [it.t0 - 0.1, it.t0 + 0.4], [0, 1], E.io));
  const w = on.map((v, i) => v - (on[i + 1] ?? 0));
  const fz = w.reduce((x, y) => x + y, 0);
  const cy = fz > 0.001 ? w.reduce((acc, v, i) => acc + v * (600 + i * 210 + 95), 0) / fz : 905;
  const zs = 1 + 0.05 * fz;
  const lo = 585 - cy - (600 - cy) * zs;
  const hi = 1228 - cy - (1210 - cy) * zs;
  const ty = Math.min(hi, Math.max(lo, (905 - cy) * 0.45 * fz));
  return (
    <g>
    <g transform={`translate(0 ${ty}) translate(510 ${cy}) scale(${zs}) translate(-510 ${-cy})`}>
      {items.map((it, i) => {
        const y = 600 + i * 210;
        const dim = Math.max(0, fz - w[i]);
        const pop = spr(t, st - 0.1 + i * 0.1, 12, 170);
        const fl = ip(t, [it.t0 - 0.12, it.t0 + 0.18], [0, 1], E.io);
        const sy = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
        const shown = fl >= 0.5;
        const a = Math.max(0, (t - it.t0) / 1.4);
        const act = shown && t < (items[i + 1]?.t0 ?? 99) - 0.2 ? 1 : 0;
        if (pop <= 0.001) return null;
        return (
          <g key={i} opacity={1 - dim * 0.5} transform={`translate(510 ${y + 95}) scale(${pop * (1 + act * 0.02)}, ${pop * Math.max(0.02, sy)}) translate(-510 ${-(y + 95)})`}>
            <Card x={90} y={y} w={840} h={190} r={32} fill={shown ? K.white : "#FFF6F2"} />
            {shown ? (
              <>
                <rect x={90} y={y} width={840} height={190} rx={32} fill="none" stroke={K.ink} strokeWidth={act ? 5 : 0} />
                <rect x={115} y={y + 22} width={220} height={146} rx={24} fill={it.c} />
                <g transform={`translate(225 ${y + 95})`}>
                  <clipPath id={`${id}art${i}`}>
                    <rect x={-110} y={-73} width={220} height={146} rx={24} />
                  </clipPath>
                  <g clipPath={`url(#${id}art${i})`}>{art(i, a, t)}</g>
                </g>
                <circle cx={115} cy={y + 22} r={30} fill={K.ink} />
                <text x={115} y={y + 34} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.white}>
                  {i + 1}
                </text>
                <text x={365} y={y + 88} fontFamily={SANS} fontWeight={900} fontSize={it.a.length > 18 ? 34 : 40} fill={K.ink}>
                  {it.a}
                </text>
                <text x={365} y={y + 130} fontFamily={SANS} fontWeight={600} fontSize={25} fill={K.ink2}>
                  {it.b}
                </text>
                <clipPath id={`${id}sh${i}`}>
                  <rect x={90} y={y} width={840} height={190} rx={32} />
                </clipPath>
                <g clipPath={`url(#${id}sh${i})`}>
                  <g transform={`translate(${ip(t, [it.t0 + 0.12, it.t0 + 0.7], [-300, 1150], E.io)} ${y}) skewX(-22)`}>
                    <rect x={0} y={-20} width={90} height={240} fill="#fff" opacity={0.6} />
                    <rect x={110} y={-20} width={26} height={240} fill="#fff" opacity={0.45} />
                  </g>
                </g>
              </>
            ) : (
              <>
                <circle cx={170} cy={y + 95} r={44} fill={K.white} stroke={color} strokeWidth={5} strokeDasharray="10 8" />
                <text x={170} y={y + 112} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={46} fill={color}>
                  {i + 1}
                </text>
                <rect x={250} y={y + 70} width={420} height={26} rx={13} fill={color} opacity={0.22} />
                <rect x={250} y={y + 110} width={280} height={18} rx={9} fill={color} opacity={0.15} />
                <text x={850} y={y + 115} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={64} fill={color}>
                  ?
                </text>
              </>
            )}
          </g>
        );
      })}
      {items.map((it, i) => (
        <React.Fragment key={i}>
          <Burst t={t} t0={it.t0 + 0.15} x={115} y={600 + i * 210 + 22} n={i === 2 ? 12 : 8} r={i === 2 ? 130 : 90} c={i === 2 ? K.yellow : color} />
          {i === 2 ? <Burst t={t} t0={it.t0 + 0.25} x={850} y={600 + i * 210 + 95} n={10} r={120} c={K.yellow} /> : null}
        </React.Fragment>
      ))}
      {(() => {
        const p = spr(t, items[2].t0 + 0.5, 10, 200);
        if (p <= 0.01) return null;
        const w = hot.length * 17 + 50;
        return (
          <g transform={`translate(${930 - w / 2 - 10} 1018) scale(${p}) rotate(4)`}>
            <rect x={-w / 2} y={-24} width={w} height={48} rx={24} fill={K.red} stroke={K.ink} strokeWidth={4} />
            <text y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={K.white}>
              {hot}
            </text>
          </g>
        );
      })()}
    </g>
    <CommentSticker t={t} t0={items[2].t0 + 0.9} t1={end} x={340} y={1250} text="Tebakanmu bener?" word="BENER" color={color} rot={-2} />
    </g>
  );
};

// ------------------------------------------------------------------ pelacak langkah (pil) di y=1248
export const Tracker: React.FC<{ t: number; t0: number; labels: string[]; step: number; color: string }> = ({ t, t0, labels, step, color }) => {
  const size = labels.length > 3 ? 19 : 22;
  const ws = labels.map((l) => l.length * size * 0.74 + 30);
  const G = 12;
  const tot = ws.reduce((x, y) => x + y, 0) + G * (labels.length - 1);
  let x0 = 500 - tot / 2;
  return (
    <g>
      {labels.map((l, i) => {
        const x = x0 + ws[i] / 2;
        x0 += ws[i] + G;
        const on = i === step;
        const p = spr(t, t0 + 0.05 + i * 0.08, 12, 180);
        const w = ws[i];
        return (
          <g key={i} transform={`translate(${x} 1248) scale(${p * (on ? 1.06 : 0.94)})`}>
            <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={K.ink} transform="translate(0 5)" />
            <rect x={-w / 2} y={-26} width={w} height={52} rx={26} fill={on ? color : K.white} stroke={K.ink} strokeWidth={4} />
            <text y={8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={on ? K.white : K.ink2}>
              {l}
            </text>
            {i < step ? (
              <g transform={`translate(${w / 2 - 6} -24)`}>
                <circle r={16} fill={K.teal} stroke={K.ink} strokeWidth={3} />
                <path d="M-7 0 L-2 5 L7 -5" fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
              </g>
            ) : null}
          </g>
        );
      })}
    </g>
  );
};

/** jendela tampil panel langkah: fade-in di a, fade-out menjelang b */
export const win = (t: number, a: number, b: number) => ip(t, [a, a + 0.25], [0, 1]) * (1 - ip(t, [b - 0.2, b], [0, 1]));

// ------------------------------------------------------------------ CTA: dua kartu + VS + bar polling + ikon komen
export type Team = { name: string; c: string; bg: string; art: (t: number) => React.ReactNode; t0: number };
export const Poll: React.FC<{ t: number; kamu: number; atau: number; komen: number; a: Team; b: Team; color: string }> = ({ t, kamu, atau, komen, a, b, color }) => {
  const sa = spr(t, kamu + 0.3, 12, 160);
  const sb = spr(t, kamu + 0.45, 12, 160);
  const vs = spr(t, atau - 0.05, 8, 260);
  const cards = [
    { x: 90, s: sa, h: spr(t, a.t0, 7, 260), tm: a },
    { x: 530, s: sb, h: spr(t, b.t0, 7, 260), tm: b },
  ];
  return (
    <g>
      {cards.map((c, i) => {
        if (c.s <= 0.01) return null;
        const bump = 1 + 0.06 * Math.sin(Math.min(1, c.h) * Math.PI);
        return (
          <g key={i} transform={`translate(${c.x + 200} 870) scale(${c.s * bump}) rotate(${(1 - c.s) * (i ? 14 : -14)}) translate(${-c.x - 200} -870)`}>
            <Card x={c.x} y={600} w={400} h={540} fill={c.tm.bg} />
            <rect x={c.x} y={600} width={400} height={540} rx={36} fill="none" stroke={K.ink} strokeWidth={5} />
            <g transform={`translate(${c.x + 200} 800)`}>{c.tm.art(t)}</g>
            <g transform={`translate(${c.x + 52} 652) rotate(-8)`}>
              <circle r={40} fill={K.ink} transform="translate(0 5)" />
              <circle r={40} fill={c.tm.c} stroke={K.ink} strokeWidth={5} />
              <text y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={K.white} stroke={K.ink} strokeWidth={2}>
                {i + 1}
              </text>
            </g>
            <text x={c.x + 200} y={985} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={28} fill={K.ink2}>
              TIM
            </text>
            <text x={c.x + 200} y={1045} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={c.tm.name.length > 7 ? 46 : 56} fill={c.tm.c} stroke={K.ink} strokeWidth={2}>
              {c.tm.name}
            </text>
            {c.h > 0.01 ? <Burst t={t} t0={c.tm.t0} x={c.x + 200} y={700} c={c.tm.c} /> : null}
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
        const pb = spr(t, atau + 0.25, 12, 170);
        if (pb <= 0.01) return null;
        const sh = 0.5 + 0.09 * Math.sin((t - atau) * 2.4) + 0.04 * Math.sin((t - atau) * 5.3);
        const L = 90, W = 840, mid = L + W * sh;
        return (
          <g transform={`translate(0 ${(1 - pb) * 80})`} opacity={pb}>
            <rect x={L} y={1158} width={W} height={34} rx={17} fill={K.ink} transform="translate(0 5)" />
            <clipPath id="bpollc">
              <rect x={L} y={1158} width={W} height={34} rx={17} />
            </clipPath>
            <g clipPath="url(#bpollc)">
              <rect x={L} y={1158} width={mid - L} height={34} fill={a.c} />
              <rect x={mid} y={1158} width={L + W - mid} height={34} fill={b.c} />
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
        const bp = spr(t, atau + 0.45, 10, 200);
        if (bp <= 0.01) return null;
        const pulse = 1 + 0.04 * Math.max(0, Math.sin((t - komen) * 8)) * (t > komen ? 1 : 0);
        return (
          <g transform={`translate(440 1252) scale(${bp * pulse}) rotate(-2)`}>
            <rect x={-300} y={-36} width={600} height={72} rx={36} fill={K.ink} transform="translate(0 6)" />
            <rect x={-300} y={-36} width={600} height={72} rx={36} fill={K.yellow} stroke={K.ink} strokeWidth={5} />
            <text y={12} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.ink}>
              ketik <tspan fill={K.white} stroke={K.ink} strokeWidth={2.5} fontSize={42}>1</tspan> atau <tspan fill={K.white} stroke={K.ink} strokeWidth={2.5} fontSize={42}>2</tspan> di komen
            </text>
          </g>
        );
      })()}
      {(() => {
        const cb = spr(t, komen + 0.15, 9, 220);
        if (cb <= 0.01) return null;
        const pulse = 1 + 0.1 * Math.max(0, Math.sin(t * 7));
        return (
          <g transform={`translate(845 1250) scale(${cb * pulse}) rotate(${Math.sin(t * 5) * 6})`}>
            <circle r={42 + (t * 60) % 30} fill="none" stroke={color} strokeWidth={4} opacity={1 - ((t * 60) % 30) / 30} />
            <path d="M-34 -26 Q-34 -38 -22 -38 L22 -38 Q34 -38 34 -26 L34 8 Q34 20 22 20 L-4 20 L-20 36 L-16 20 L-22 20 Q-34 20 -34 8 Z" fill={K.white} stroke={K.ink} strokeWidth={5} strokeLinejoin="round" />
            {[-14, 0, 14].map((x, i) => (
              <circle key={x} cx={x} cy={-9 - Math.max(0, Math.sin(t * 9 - i * 0.8)) * 5} r={5} fill={color} />
            ))}
          </g>
        );
      })()}
      <Burst t={t} t0={komen} x={510} y={880} n={14} r={260} c={K.yellow} />
      <Burst t={t} t0={komen + 0.1} x={510} y={880} n={10} r={160} c={color} />
    </g>
  );
};

// ------------------------------------------------------------------ ilustrasi tubuh
/** badan setengah (kepala Face2 tidak dipakai): wajah sederhana + tank top, lengan kanan diangkat memperlihatkan ketiak.
 *  pusat (0,0) = ketiak kanan. dark 0-1 = ketiak menggelap. lift 0-1 = lengan terangkat. */
export const Bust: React.FC<{ t: number; dark?: number; lift?: number; top?: string; blush?: number; mood?: "sad" | "ok" | "happy"; neck?: number }> = ({
  t, dark = 0, lift = 1, top = "#B79CFF", blush = 0, mood = "ok", neck = 0,
}) => {
  const ang = -152 * lift + -18 * (1 - lift);
  const blink = Math.abs(Math.sin(t * 0.9)) > 0.985 ? 0.15 : 1;
  return (
    <g>
      {/* lengan kiri turun */}
      <path d="M-330 40 Q-380 200 -350 380" fill="none" stroke={K.ink} strokeWidth={96} strokeLinecap="round" />
      <path d="M-330 40 Q-380 200 -350 380" fill="none" stroke={SKIN.base} strokeWidth={84} strokeLinecap="round" />
      {/* badan */}
      <path d="M-330 20 Q-170 -40 0 20 L30 460 L-360 460 Z" fill={SKIN.base} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M-300 60 Q-170 130 -10 60 L20 460 L-345 460 Z" fill={top} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d="M-250 60 L-235 -10 M-60 60 L-80 -10" stroke={top} strokeWidth={14} strokeLinecap="round" />
      {/* leher + kepala */}
      <rect x={-205} y={-120} width={70} height={110} rx={30} fill={SKIN.base} stroke={K.ink} strokeWidth={6} />
      {neck > 0 ? <rect x={-200} y={-80} width={60} height={60} rx={24} fill={SKIN.dark} opacity={0.55 * neck} /> : null}
      <g transform="translate(-170 -230)">
        <path d="M-120 -10 Q-130 -150 0 -160 Q130 -150 120 -10 Q130 80 100 120 L-100 120 Q-130 80 -120 -10 Z" fill="#5A3B2E" />
        <ellipse rx={98} ry={112} fill={SKIN.base} stroke={K.ink} strokeWidth={6} />
        <path d="M-100 -50 Q-40 -130 60 -110 Q100 -90 104 -40 Q40 -90 -100 -50 Z" fill="#5A3B2E" />
        <ellipse cx={-36} cy={6} rx={9} ry={12 * blink} fill={K.ink} />
        <ellipse cx={36} cy={6} rx={9} ry={12 * blink} fill={K.ink} />
        <circle cx={-56} cy={40} r={16} fill={K.pink} opacity={0.25 + blush * 0.45} />
        <circle cx={56} cy={40} r={16} fill={K.pink} opacity={0.25 + blush * 0.45} />
        {mood === "sad" ? <path d="M-22 62 Q0 46 22 62" fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" /> : null}
        {mood === "ok" ? <path d="M-18 56 L18 56" fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" /> : null}
        {mood === "happy" ? <path d="M-26 50 Q0 76 26 50" fill="none" stroke={K.ink} strokeWidth={6} strokeLinecap="round" /> : null}
      </g>
      {/* lengan kanan diangkat (berputar di bahu) */}
      <g transform={`translate(0 20) rotate(${ang})`}>
        <path d="M0 0 L0 330" stroke={K.ink} strokeWidth={100} strokeLinecap="round" />
        <path d="M0 0 L0 330" stroke={SKIN.base} strokeWidth={88} strokeLinecap="round" />
        <circle cy={360} r={46} fill={SKIN.base} stroke={K.ink} strokeWidth={6} />
      </g>
      {/* ketiak */}
      <ellipse cx={-12} cy={52} rx={62} ry={44} fill={SKIN.mid} opacity={lift} />
      <ellipse cx={-12} cy={52} rx={56} ry={38} fill={SKIN.dark} opacity={dark * 0.85 * lift} />
      <ellipse cx={-4} cy={44} rx={30} ry={18} fill="#7A4A33" opacity={dark * 0.5 * lift} />
    </g>
  );
};

/** lengan horizontal (lengan bawah di kiri, telapak + jari di kanan), panjang ±w+150, pusat (0,0). tone 0 = cerah, 1 = gelap; uneven = bercak. */
export const Arm: React.FC<{ tone?: number; uneven?: number; sheen?: number; seed?: string; id: string; w?: number }> = ({ tone = 0.3, uneven = 0, sheen = 0, seed = "a", id, w = 560 }) => {
  const mix = (a: string, b: string, k: number) => {
    const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
    const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
    return `rgb(${pa.map((v, i) => Math.round(v + (pb[i] - v) * k)).join(",")})`;
  };
  const col = mix("#F7D2B6", "#B27A57", tone);
  const L = w / 2;
  const fa = `M${-L} -66 Q${-L * 0.2} -76 ${L} -44 L${L} 44 Q${-L * 0.2} 76 ${-L} 66 Z`;
  const H = L + 10; // pangkal telapak
  return (
    <g>
      <clipPath id={`arm${id}`}>
        <path d={fa} />
      </clipPath>
      {/* jari (di belakang telapak) */}
      {[-34, -11, 12, 34].map((y, i) => {
        const len = [62, 74, 70, 56][i];
        return (
          <g key={i}>
            <rect x={H + 60} y={y - 13} width={len} height={26} rx={13} fill={col} stroke={K.ink} strokeWidth={5} />
          </g>
        );
      })}
      {/* jempol */}
      <path d={`M${H + 20} -40 Q${H + 50} -86 ${H + 92} -78`} fill="none" stroke={K.ink} strokeWidth={34} strokeLinecap="round" />
      <path d={`M${H + 20} -40 Q${H + 50} -86 ${H + 92} -78`} fill="none" stroke={col} strokeWidth={24} strokeLinecap="round" />
      {/* telapak */}
      <rect x={H - 30} y={-52} width={120} height={104} rx={44} fill={col} stroke={K.ink} strokeWidth={6} />
      {/* lengan bawah */}
      <path d={fa} fill={col} stroke={K.ink} strokeWidth={6} strokeLinejoin="round" />
      <rect x={H - 26} y={-40} width={30} height={80} fill={col} />
      <g clipPath={`url(#arm${id})`}>
        {uneven > 0
          ? Array.from({ length: 9 }, (_, i) => (
              <ellipse key={i} cx={-L + 60 + rnd(`${seed}x${i}`) * (w - 100)} cy={-36 + rnd(`${seed}y${i}`) * 72} rx={20 + rnd(`${seed}r${i}`) * 26} ry={12 + rnd(`${seed}q${i}`) * 14} fill="#8E5A3C" opacity={0.3 * uneven} />
            ))
          : null}
        <path d={`M${-L} -38 Q0 -58 ${L} -26`} fill="none" stroke="#fff" strokeWidth={14} opacity={0.25 + sheen * 0.5} strokeLinecap="round" />
      </g>
    </g>
  );
};

/** palet nada kulit 1..5 dengan penanda */
export const ToneScale: React.FC<{ x: number; y: number; v: number; label?: string; w?: number }> = ({ x, y, v, label, w = 420 }) => {
  const cols = ["#F7D9C4", "#EDC1A0", "#D9A27C", "#BE845E", "#9A6343"];
  const cw = w / 5;
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect x={-6} y={-6} width={w + 12} height={60} rx={18} fill={K.ink} transform="translate(0 6)" />
      <rect x={-6} y={-6} width={w + 12} height={60} rx={18} fill={K.white} stroke={K.ink} strokeWidth={4} />
      {cols.map((c, i) => (
        <rect key={i} x={i * cw + 4} y={4} width={cw - 8} height={40} rx={10} fill={c} />
      ))}
      <g transform={`translate(${4 + v * (w - 8)} 0)`}>
        <path d="M-16 -30 L16 -30 L0 -6 Z" fill={K.red} stroke={K.ink} strokeWidth={3} strokeLinejoin="round" />
      </g>
      {label ? (
        <text x={w / 2} y={86} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={20} fill={K.ink2}>
          {label}
        </text>
      ) : null}
    </g>
  );
};
