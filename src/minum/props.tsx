// Properti detail video minum (generik, tanpa merek): gelas, tumbler, pintu WC, ginjal, ember bocor, plester, jar pelembap,
// shower + uap, termometer, pelampung, teko. Bentuk tetap (path statis); gerak hanya lewat transform / dash / opacity.
import React from "react";
import { K, SANS, rnd } from "../cakey/kit";
import { shade } from "./mira";

const INK = "#2B1D3A";
export const AQ = { deep: "#1E88C8", mid: "#3DB2EE", light: "#9FE0FF", pale: "#DFF5FF", sun: "#FFC93C", coral: "#FF6F61", mint: "#7FDCC4", navy: "#24406B" };
export const DROP = "M0 -20 C9 -8 16 1 16 10 C16 21 9 27 0 27 C-9 27 -16 21 -16 10 C-16 1 -9 -8 0 -20 Z";

/** tetes air rapi + kilau */
export const Drop: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = AQ.mid }) => (
  <g transform={`scale(${s})`}>
    <path d={DROP} fill={c} stroke={INK} strokeWidth={3.5} />
    <ellipse cx={-5} cy={8} rx={4} ry={7} fill="#fff" opacity={0.8} />
  </g>
);

/** gelas bening, pusat (0,0) = tengah; level 0-1 */
export const Glass: React.FC<{ id: string; level?: number; t?: number; w?: number; h?: number; tilt?: number }> = ({ id, level = 0.8, t = 0, w = 100, h = 140 }) => {
  const hw = w / 2, bw = w * 0.4, hh = h / 2;
  const body = `M${-hw} ${-hh} L${hw} ${-hh} L${bw} ${hh} Q0 ${hh + 8} ${-bw} ${hh} Z`;
  const wy = hh - level * (h - 8);
  const ww = bw + (hw - bw) * ((hh - wy) / h);
  return (
    <g>
      <defs>
        <linearGradient id={`gw${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={AQ.light} />
          <stop offset="1" stopColor={AQ.mid} />
        </linearGradient>
        <clipPath id={`gc${id}`}>
          <path d={body} />
        </clipPath>
      </defs>
      <ellipse cy={hh + 10} rx={bw + 14} ry={8} fill={INK} opacity={0.12} />
      <path d={body} fill="#fff" opacity={0.45} />
      <g clipPath={`url(#gc${id})`}>
        {level > 0.01 ? (
          <>
            <rect x={-hw} y={wy} width={w} height={h} fill={`url(#gw${id})`} />
            <ellipse cy={wy} rx={ww} ry={6} fill="#D6F3FF" stroke={AQ.mid} strokeWidth={2} />
            {Array.from({ length: 5 }, (_, i) => {
              const ph = (t * (0.5 + rnd(`${id}b${i}`) * 0.5) + i / 5) % 1;
              const y = hh - ph * (hh - wy);
              return <circle key={i} cx={(rnd(`${id}x${i}`) - 0.5) * bw * 1.4} cy={y} r={2.5 + (i % 3)} fill="#fff" opacity={0.7 * (1 - ph)} />;
            })}
          </>
        ) : null}
        <rect x={-hw + 10} y={-hh} width={10} height={h} fill="#fff" opacity={0.6} transform={`skewX(${-6})`} />
        <rect x={-hw + 26} y={-hh} width={4} height={h} fill="#fff" opacity={0.5} transform={`skewX(${-6})`} />
      </g>
      <path d={`M${-bw + 4} ${hh - 6} Q0 ${hh + 2} ${bw - 4} ${hh - 6}`} fill="none" stroke="#fff" strokeWidth={6} opacity={0.7} />
      <path d={body} fill="none" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <ellipse cy={-hh} rx={hw} ry={7} fill="#fff" fillOpacity={0.5} stroke={INK} strokeWidth={4} />
    </g>
  );
};

/** tumbler kantor generik (pusat tengah, tinggi ±250) */
export const Tumbler: React.FC<{ id: string; c?: string; s?: number; open?: number }> = ({ id, c = AQ.mint, s = 1, open = 0 }) => (
  <g transform={`scale(${s})`}>
    <defs>
      <linearGradient id={`tb${id}`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor={shade(c, -0.18)} />
        <stop offset="0.35" stopColor={shade(c, 0.25)} />
        <stop offset="0.7" stopColor={c} />
        <stop offset="1" stopColor={shade(c, -0.25)} />
      </linearGradient>
      <linearGradient id={`tl${id}`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#9AA3B5" />
        <stop offset="0.4" stopColor="#F4F6FA" />
        <stop offset="1" stopColor="#8A93A6" />
      </linearGradient>
    </defs>
    <ellipse cy={128} rx={52} ry={9} fill={INK} opacity={0.14} />
    <path d="M-46 -78 L46 -78 L42 112 Q0 126 -42 112 Z" fill={`url(#tb${id})`} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    {/* sleeve silikon */}
    <path d="M-45 40 L45 40 L43 96 Q0 108 -43 96 Z" fill={shade(c, -0.32)} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    {[52, 64, 76, 88].map((y) => (
      <path key={y} d={`M-40 ${y} L40 ${y}`} stroke="#fff" strokeWidth={2.5} opacity={0.22} />
    ))}
    {/* stiker tetes */}
    <g transform="translate(0 -10)">
      <circle r={20} fill="#fff" opacity={0.92} stroke={INK} strokeWidth={3} />
      <path d="M0 -12 C5 -4 9 1 9 6 C9 12 5 15 0 15 C-5 15 -9 12 -9 6 C-9 1 -5 -4 0 -12 Z" fill={AQ.mid} />
    </g>
    <rect x={-34} y={-70} width={9} height={172} rx={4} fill="#fff" opacity={0.45} />
    {/* tutup + tali */}
    <g transform={`translate(0 ${-78 - open * 30}) rotate(${open * -24})`}>
      <rect x={-50} y={-36} width={100} height={38} rx={10} fill={`url(#tl${id})`} stroke={INK} strokeWidth={5} />
      {[-30, -15, 0, 15, 30].map((x) => (
        <path key={x} d={`M${x} -30 L${x} -4`} stroke={INK} strokeWidth={2} opacity={0.25} />
      ))}
      <path d="M-22 -36 Q-22 -72 0 -72 Q22 -72 22 -36" fill="none" stroke={INK} strokeWidth={15} strokeLinecap="round" />
      <path d="M-22 -36 Q-22 -72 0 -72 Q22 -72 22 -36" fill="none" stroke={shade(c, -0.32)} strokeWidth={8} strokeLinecap="round" />
    </g>
  </g>
);

/** pintu toilet; swing 0 = tertutup, 1 = terbuka (engsel kiri). pusat = tengah bawah */
export const Door: React.FC<{ swing: number; t: number }> = ({ swing }) => {
  const W = 230, H = 420;
  const sx = 1 - 0.78 * swing;
  return (
    <g>
      <rect x={-W / 2 - 22} y={-H - 22} width={W + 44} height={H + 22} rx={10} fill="#F3E6D8" stroke={INK} strokeWidth={6} />
      <rect x={-W / 2} y={-H} width={W} height={H} fill="#3A4A6B" />
      <rect x={-W / 2 + 10} y={-H + 10} width={W - 20} height={H - 10} fill="#C9E7F5" opacity={0.5} />
      {/* ubin dalam */}
      {Array.from({ length: 4 }, (_, i) => (
        <path key={i} d={`M${-W / 2} ${-H + 100 + i * 80} L${W / 2} ${-H + 100 + i * 80}`} stroke="#fff" strokeWidth={3} opacity={0.4} />
      ))}
      <g transform={`translate(${-W / 2} 0) skewY(${swing * 10}) scale(${sx} 1)`}>
        <defs>
          <linearGradient id="doorwood" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#E3A86B" />
            <stop offset="1" stopColor="#C9864C" />
          </linearGradient>
        </defs>
        <rect x={0} y={-H} width={W} height={H} fill="url(#doorwood)" stroke={INK} strokeWidth={6} />
        <rect x={26} y={-H + 26} width={W - 52} height={150} rx={10} fill="none" stroke="#A8693A" strokeWidth={6} />
        <rect x={26} y={-H + 200} width={W - 52} height={190} rx={10} fill="none" stroke="#A8693A" strokeWidth={6} />
        {Array.from({ length: 6 }, (_, i) => (
          <path key={i} d={`M${40 + i * 28} ${-H + 30} Q${46 + i * 28} ${-H / 2} ${38 + i * 28} -20`} stroke="#B8763F" strokeWidth={2} fill="none" opacity={0.4} />
        ))}
        {/* papan WC generik */}
        <g transform={`translate(${W / 2} ${-H + 100})`}>
          <rect x={-56} y={-38} width={112} height={76} rx={14} fill="#fff" stroke={INK} strokeWidth={4} />
          <circle cx={-24} cy={-16} r={8} fill={AQ.navy} />
          <path d="M-36 -4 L-12 -4 L-16 26 L-32 26 Z" fill={AQ.navy} />
          <circle cx={24} cy={-16} r={8} fill={K.pink} />
          <path d="M24 -4 L38 26 L10 26 Z" fill={K.pink} />
          <path d="M0 -26 L0 28" stroke={INK} strokeWidth={3} opacity={0.4} />
        </g>
        <circle cx={W - 30} cy={-H / 2 + 10} r={13} fill="#FFD36E" stroke={INK} strokeWidth={4} />
        <circle cx={W - 34} cy={-H / 2 + 6} r={4} fill="#fff" />
        <rect x={W * 0.08} y={-H} width={10} height={H} fill="#fff" opacity={0.18} />
      </g>
      <rect x={-W / 2 - 10} y={-6} width={W + 20} height={20} rx={8} fill="#7FC8E8" stroke={INK} strokeWidth={4} />
    </g>
  );
};

/** sepasang ginjal (pusat di tengah), glow 0-1 */
export const Kidneys: React.FC<{ glow?: number; t: number }> = ({ glow = 0, t }) => {
  const bean = "M0 -46 C30 -50 44 -24 40 4 C36 34 18 52 -6 46 C-22 42 -16 20 -24 8 C-32 -4 -36 -40 0 -46 Z";
  return (
    <g>
      <defs>
        <radialGradient id="kidg" cx="40%" cy="35%" r="70%">
          <stop offset="0" stopColor="#FF9AA8" />
          <stop offset="1" stopColor="#C2364F" />
        </radialGradient>
      </defs>
      {glow > 0.01 ? <circle r={110 + Math.sin(t * 8) * 6} fill="#FFF3A6" opacity={0.55 * glow} /> : null}
      {[-1, 1].map((sg) => (
        <g key={sg} transform={`translate(${sg * 46} 0) scale(${-sg} 1) scale(${1 + glow * 0.06})`}>
          <path d={bean} fill="url(#kidg)" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          <path d="M-14 -30 Q8 -40 26 -20" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.55} />
          <path d="M-20 12 Q-10 40 -14 70" fill="none" stroke={INK} strokeWidth={9} strokeLinecap="round" />
          <path d="M-20 12 Q-10 40 -14 70" fill="none" stroke="#F7B9C2" strokeWidth={4} strokeLinecap="round" />
        </g>
      ))}
    </g>
  );
};

/** ember logam dicat; pusat = tengah badan. holes: posisi lubang; patch 0-1 per lubang */
export const BUCKET_HOLES: [number, number][] = [[-62, 30], [14, 60], [70, 4]];
export const Bucket: React.FC<{ level: number; t: number; patch: number[]; id: string; spurt: number }> = ({ level, t, patch, id, spurt }) => {
  const body = "M-150 -120 L150 -120 L118 130 Q0 150 -118 130 Z";
  const wy = 116 - level * 220;
  const ww = 118 + 32 * ((116 - wy) / 236);
  return (
    <g>
      <defs>
        <linearGradient id={`bk${id}`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#2F8FB8" />
          <stop offset="0.3" stopColor="#7FD3F2" />
          <stop offset="0.55" stopColor="#4FB6E0" />
          <stop offset="1" stopColor="#1F6E96" />
        </linearGradient>
        <linearGradient id={`bw${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#BDEBFF" />
          <stop offset="1" stopColor="#5CC2F2" />
        </linearGradient>
      </defs>
      <ellipse cy={150} rx={170} ry={20} fill={INK} opacity={0.14} />
      {/* air terlihat di mulut ember (elips dalam) */}
      <ellipse cy={-120} rx={150} ry={30} fill="#1C5F80" stroke={INK} strokeWidth={6} />
      <clipPath id={`bm${id}`}>
        <ellipse cy={-120} rx={146} ry={27} />
      </clipPath>
      <g clipPath={`url(#bm${id})`}>
        <ellipse cy={-120 + (1 - level) * 30} rx={ww} ry={26} fill={`url(#bw${id})`} />
        {[0, 1].map((k) => {
          const q = (t * 0.9 + k * 0.5) % 1;
          return <ellipse key={k} cy={-118 + (1 - level) * 30} rx={20 + q * 110} ry={(20 + q * 110) * 0.2} fill="none" stroke="#fff" strokeWidth={3} opacity={(1 - q) * 0.7} />;
        })}
      </g>
      <path d={body} fill={`url(#bk${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      {[-60, 0, 60].map((y) => {
        const hw = 150 - (y + 120) * (32 / 250);
        return <path key={y} d={`M${-hw} ${y} Q0 ${y + 14} ${hw} ${y}`} fill="none" stroke={INK} strokeWidth={4} opacity={0.35} />;
      })}
      <path d="M-112 -100 L-86 118" stroke="#fff" strokeWidth={14} strokeLinecap="round" opacity={0.35} />
      <path d="M-80 -100 L-64 110" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.3} />
      {/* bibir ember */}
      <path d="M-150 -120 Q0 -84 150 -120" fill="none" stroke="#DDF3FB" strokeWidth={10} />
      <path d="M-150 -120 Q0 -84 150 -120" fill="none" stroke={INK} strokeWidth={4} transform="translate(0 6)" opacity={0.4} />
      {/* lubang + plester */}
      {BUCKET_HOLES.map(([x, y], i) => {
        const pp = patch[i] ?? 0;
        return (
          <g key={i} transform={`translate(${x} ${y})`}>
            <ellipse rx={11} ry={8} fill="#123A4F" stroke={INK} strokeWidth={3} />
            {pp > 0.01 ? (
              <g transform={`rotate(${-18 + i * 20}) scale(${pp * 1.0 + (1 - pp) * 1.8})`} opacity={Math.min(1, pp * 3)}>
                <Plaster w={86} />
              </g>
            ) : null}
          </g>
        );
      })}
      {/* pancuran dari lubang (parabola, tetes rapi) */}
      {spurt > 0.01
        ? BUCKET_HOLES.map(([x, y], i) => {
            const on = spurt * (1 - (patch[i] ?? 0));
            if (on < 0.02) return null;
            const dir = x < 0 ? -1 : 1;
            return (
              <g key={`s${i}`}>
                {Array.from({ length: 6 }, (_, k) => {
                  const q = (t * 1.6 + k / 6 + i * 0.3) % 1;
                  const px = x + dir * (14 + q * 70);
                  const py = y + 6 + q * q * (150 - y);
                  return (
                    <g key={k} transform={`translate(${px} ${py}) rotate(${-dir * (20 + q * 40)}) scale(${on * (0.6 + 0.4 * (1 - q))})`}>
                      <Drop s={0.55} />
                    </g>
                  );
                })}
              </g>
            );
          })
        : null}
      {/* pegangan */}
      <path d="M-150 -118 Q-150 -250 0 -260 Q150 -250 150 -118" fill="none" stroke={INK} strokeWidth={13} strokeLinecap="round" />
      <path d="M-150 -118 Q-150 -250 0 -260 Q150 -250 150 -118" fill="none" stroke="#C7D3DD" strokeWidth={6} strokeLinecap="round" />
      <rect x={-34} y={-272} width={68} height={24} rx={12} fill="#2B1D3A" />
      <rect x={-30} y={-268} width={60} height={16} rx={8} fill={AQ.sun} />
      {[-150, 150].map((x) => (
        <circle key={x} cx={x} cy={-116} r={10} fill="#C7D3DD" stroke={INK} strokeWidth={4} />
      ))}
    </g>
  );
};

/** plester luka generik (pusat 0,0) */
export const Plaster: React.FC<{ w?: number }> = ({ w = 160 }) => {
  const h = w * 0.36;
  return (
    <g>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill="#F4C9A2" stroke={INK} strokeWidth={Math.max(2.5, w / 40)} />
      <rect x={-w * 0.17} y={-h / 2 + 1} width={w * 0.34} height={h - 2} rx={6} fill="#FFF1E2" stroke="#D9A57E" strokeWidth={1.5} />
      {Array.from({ length: 8 }, (_, i) => (
        <circle key={i} cx={(i % 2 ? 1 : -1) * (w * 0.27 + (i >> 2) * w * 0.1)} cy={((i >> 1) % 2 ? 1 : -1) * h * 0.18} r={w / 70} fill="#C98B67" opacity={0.6} />
      ))}
      <rect x={-w / 2 + h * 0.3} y={-h / 2 + 3} width={w * 0.6} height={h * 0.16} rx={4} fill="#fff" opacity={0.35} />
    </g>
  );
};

/** jar pelembap generik; lid 0-1 (tutup terangkat & miring) */
export const Jar: React.FC<{ lid: number; s?: number }> = ({ lid, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <defs>
      <linearGradient id="jarb" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E9D9F2" />
        <stop offset="0.35" stopColor="#FFFFFF" />
        <stop offset="1" stopColor="#D7C3E6" />
      </linearGradient>
      <linearGradient id="jarl" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#E9849F" />
        <stop offset="0.4" stopColor="#FFC2D3" />
        <stop offset="1" stopColor="#D8607F" />
      </linearGradient>
    </defs>
    <ellipse cy={78} rx={110} ry={14} fill={INK} opacity={0.14} />
    <path d="M-96 -20 L96 -20 L92 62 Q0 82 -92 62 Z" fill="url(#jarb)" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <rect x={-90} y={6} width={180} height={34} fill="#B9E7F7" opacity={0.9} />
    <path d="M-90 6 L90 6 M-90 40 L90 40" stroke={INK} strokeWidth={2.5} opacity={0.5} />
    <path d="M-50 23 L30 23" stroke="#fff" strokeWidth={6} strokeLinecap="round" />
    <g transform="translate(58 23)">
      <path d="M0 -11 C5 -4 8 0 8 5 C8 10 4 13 0 13 C-4 13 -8 10 -8 5 C-8 0 -5 -4 0 -11 Z" fill={AQ.mid} stroke={INK} strokeWidth={2} />
    </g>
    <rect x={-80} y={-14} width={10} height={70} rx={5} fill="#fff" opacity={0.6} />
    {/* krim di dalam */}
    <ellipse cy={-20} rx={96} ry={18} fill="#F6F0F8" stroke={INK} strokeWidth={4} />
    <path d="M-30 -22 Q-10 -46 10 -26 Q24 -40 36 -24" fill="#fff" stroke="#E0D2E6" strokeWidth={3} strokeLinejoin="round" />
    <g transform={`translate(${lid * 80} ${-24 - lid * 140}) rotate(${lid * 18})`}>
      <path d="M-100 -2 L100 -2 L98 -42 Q0 -54 -98 -42 Z" fill="url(#jarl)" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      {Array.from({ length: 13 }, (_, i) => (
        <path key={i} d={`M${-90 + i * 15} -6 L${-90 + i * 15} -38`} stroke={INK} strokeWidth={2} opacity={0.22} />
      ))}
      <ellipse cy={-44} rx={98} ry={12} fill="#FFD3DF" stroke={INK} strokeWidth={4} />
      <ellipse cx={-30} cy={-46} rx={30} ry={4} fill="#fff" opacity={0.6} />
    </g>
  </g>
);

/** kepala shower + air + uap; flow 0-1, steam 0-1 */
export const Shower: React.FC<{ t: number; flow: number; steam: number }> = ({ t, flow, steam }) => (
  <g>
    <defs>
      <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#F5F8FC" />
        <stop offset="0.5" stopColor="#B8C3D1" />
        <stop offset="1" stopColor="#7D899B" />
      </linearGradient>
    </defs>
    <path d="M150 -150 L150 -60 Q150 -20 110 -20 L40 -20" fill="none" stroke={INK} strokeWidth={30} strokeLinecap="round" strokeLinejoin="round" />
    <path d="M150 -150 L150 -60 Q150 -20 110 -20 L40 -20" fill="none" stroke="url(#chrome)" strokeWidth={20} strokeLinecap="round" strokeLinejoin="round" />
    <g transform="rotate(-12)">
      <path d="M-90 10 Q0 -60 90 10 Z" fill="url(#chrome)" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-96} y={6} width={192} height={18} rx={9} fill="#D9E1EA" stroke={INK} strokeWidth={5} />
      {Array.from({ length: 9 }, (_, i) => (
        <circle key={i} cx={-72 + i * 18} cy={15} r={3} fill={INK} opacity={0.6} />
      ))}
      <path d="M-50 -18 Q0 -44 50 -18" fill="none" stroke="#fff" strokeWidth={6} opacity={0.8} strokeLinecap="round" />
      {flow > 0.01
        ? Array.from({ length: 9 }, (_, i) => (
            <path key={i} d={`M${-72 + i * 18} 28 L${-90 + i * 22} 300`} stroke={AQ.mid} strokeWidth={5} strokeLinecap="round" strokeDasharray="26 20" strokeDashoffset={-t * 420 - i * 13} opacity={0.75 * flow} />
          ))
        : null}
    </g>
    {steam > 0.01
      ? Array.from({ length: 9 }, (_, i) => {
          const q = (t * 0.45 + i / 9) % 1;
          const x = -150 + (i % 5) * 75 + Math.sin(t * 2 + i) * 14;
          const y = 280 - q * 360;
          return <circle key={`st${i}`} cx={x} cy={y} r={30 + q * 46} fill="#fff" opacity={steam * 0.55 * Math.sin(q * Math.PI)} />;
        })
      : null}
  </g>
);

/** termometer; v 0-1 (tinggi raksa), warna merah -> biru */
export const Thermo: React.FC<{ v: number; hot: number }> = ({ v, hot }) => {
  const c = hot > 0.5 ? K.red : AQ.mid;
  return (
    <g>
      <rect x={-22} y={-170} width={44} height={200} rx={22} fill="#fff" stroke={INK} strokeWidth={5} />
      <rect x={-9} y={-150 + (1 - v) * 160} width={18} height={20 + v * 160} rx={9} fill={c} />
      {Array.from({ length: 6 }, (_, i) => (
        <path key={i} d={`M8 ${-140 + i * 26} L20 ${-140 + i * 26}`} stroke={INK} strokeWidth={3} opacity={0.5} />
      ))}
      <circle cy={50} r={36} fill={c} stroke={INK} strokeWidth={5} />
      <circle cx={-10} cy={40} r={9} fill="#fff" opacity={0.6} />
      <rect x={-14} y={-160} width={6} height={150} rx={3} fill="#fff" opacity={0.6} />
    </g>
  );
};

/** pelampung belang */
export const Ring: React.FC<{ r?: number }> = ({ r = 70 }) => (
  <g>
    <circle r={r} fill="none" stroke={INK} strokeWidth={r * 0.62 + 10} />
    <circle r={r} fill="none" stroke="#fff" strokeWidth={r * 0.62} />
    <circle r={r} fill="none" stroke={AQ.coral} strokeWidth={r * 0.62} strokeDasharray={`${(Math.PI * 2 * r) / 8} ${(Math.PI * 2 * r) / 8}`} />
    <circle r={r} fill="none" stroke="#fff" strokeWidth={6} opacity={0.5} transform="translate(-6 -8)" strokeDasharray="40 400" />
  </g>
);

/** teko bening (pusat tengah) */
export const Jug: React.FC<{ level?: number }> = ({ level = 0.7 }) => {
  const body = "M-56 -80 L48 -80 L58 70 Q0 86 -58 70 Z";
  return (
    <g>
      <clipPath id="jugc">
        <path d={body} />
      </clipPath>
      <path d="M48 -50 Q100 -40 96 10 Q92 50 54 50" fill="none" stroke={INK} strokeWidth={18} strokeLinecap="round" />
      <path d="M48 -50 Q100 -40 96 10 Q92 50 54 50" fill="none" stroke="#DFF5FF" strokeWidth={9} strokeLinecap="round" />
      <path d={body} fill="#fff" opacity={0.5} />
      <g clipPath="url(#jugc)">
        <rect x={-70} y={70 - level * 150} width={140} height={200} fill={AQ.light} />
        <ellipse cy={70 - level * 150} rx={60} ry={6} fill="#E6F8FF" />
        <rect x={-44} y={-80} width={10} height={160} fill="#fff" opacity={0.6} />
      </g>
      <path d={body} fill="none" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <path d="M-56 -80 L-80 -98 L-50 -94" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    </g>
  );
};

export const Check: React.FC<{ s?: number; c?: string }> = ({ s = 1, c = K.teal }) => (
  <g transform={`scale(${s})`}>
    <circle r={30} fill={INK} transform="translate(0 4)" />
    <circle r={30} fill={c} stroke={INK} strokeWidth={4} />
    <path d="M-13 0 L-4 10 L14 -10" fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
  </g>
);
export const Cross: React.FC<{ s?: number }> = ({ s = 1 }) => (
  <g transform={`scale(${s})`}>
    <circle r={30} fill={INK} transform="translate(0 4)" />
    <circle r={30} fill={K.red} stroke={INK} strokeWidth={4} />
    <path d="M-11 -11 L11 11 M11 -11 L-11 11" stroke="#fff" strokeWidth={7} strokeLinecap="round" />
  </g>
);

/** label tag kecil */
export const Tag: React.FC<{ x: number; y: number; text: string; bg: string; s: number; rot?: number; size?: number; fg?: string }> = ({ x, y, text, bg, s, rot = 0, size = 28, fg = "#fff" }) => {
  if (s <= 0.01) return null;
  const w = text.length * size * 0.72 + 44;
  const h = size * 2;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={Math.min(1, s * 2)}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={INK} transform="translate(0 5)" />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={h / 2} fill={bg} stroke={INK} strokeWidth={4} />
      <text y={size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={size} fill={fg} letterSpacing={1}>
        {text}
      </text>
    </g>
  );
};
