// Pola alur bersama video Sari: strip langkah (slot 1-2-3 terkunci -> flip terbuka saat narator menyebut), panel kulit, dll.
import React from "react";
import { Card, E, K, SANS, SERIF, ip, spr } from "../cakey/kit";
import { Burst, CommentSticker } from "../body/common";

/** strip 3 langkah di y=1130 (posisi sama dengan LockStrip hook) yang terbuka satu-satu */
export const StepStrip: React.FC<{ t: number; t0: number; opens: number[]; labels: string[]; color: string; title: string; end?: number; bener?: boolean }> = ({
  t, t0, opens, labels, color, title, end = 999, bener = true,
}) => {
  const Y = 1130;
  const s = spr(t, t0 - 0.2, 13, 190);
  const cur = opens.reduce((a, o, i) => (t >= o - 0.1 ? i : a), -1);
  return (
    <g>
      <g transform={`translate(0 ${(1 - s) * 160})`} opacity={Math.min(1, s * 2)}>
        <Card x={60} y={Y} w={900} h={124} r={30} fill={K.white} />
        <rect x={60} y={Y} width={900} height={124} rx={30} fill="none" stroke={K.ink} strokeWidth={4} />
        <text x={88} y={Y + 40} fontFamily={SANS} fontWeight={900} fontSize={22} letterSpacing={1} fill={color}>
          {title}
        </text>
        {[0, 1, 2].map((i) => {
          const x = 90 + i * 286;
          const fl = ip(t, [opens[i] - 0.12, opens[i] + 0.18], [0, 1], E.io);
          const sy = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
          const shown = fl >= 0.5;
          const act = i === cur;
          const pulse = (Math.sin(t * 4 - i) + 1) / 2;
          return (
            <g key={i} transform={`translate(${x + 128} ${Y + 80}) scale(${1 + (act ? 0.05 : 0)}, ${Math.max(0.03, sy)})`}>
              <rect x={-128} y={-30} width={256} height={60} rx={20} fill={shown ? (act ? color : "#fff") : "#FFF8F3"} stroke={shown ? K.ink : color} strokeWidth={shown ? (act ? 5 : 3.5) : 3.5} strokeDasharray={shown ? undefined : "9 7"} />
              <circle cx={-98} cy={0} r={21} fill={shown ? K.ink : "#fff"} stroke={color} strokeWidth={shown ? 0 : 3} />
              <text x={-98} y={8} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={22} fill={shown ? "#fff" : color}>
                {i + 1}
              </text>
              {shown ? (
                <text x={14} y={9} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={labels[i].length > 11 ? 20 : 24} fill={act ? "#fff" : K.ink}>
                  {labels[i]}
                </text>
              ) : (
                <>
                  <rect x={-66} y={-8} width={120} height={16} rx={8} fill={color} opacity={0.15 + pulse * 0.1} />
                  <text x={92} y={14} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={40} fill={color}>
                    ?
                  </text>
                </>
              )}
            </g>
          );
        })}
      </g>
      {opens.map((o, i) => (
        <Burst key={i} t={t} t0={o + 0.12} x={218 + i * 286} y={Y + 80} n={i === 2 ? 12 : 8} r={i === 2 ? 140 : 90} c={i === 2 ? K.yellow : color} />
      ))}
      {bener ? <CommentSticker t={t} t0={opens[2] + 1.0} t1={end} x={330} y={1078} text="Tebakanmu bener?" word="BENER" color={color} rot={-2} tail="down" /> : null}
    </g>
  );
};

/** label nomor langkah besar di atas area konten */
export const StepHead: React.FC<{ t: number; t0: number; n: number; text: string; color: string; y?: number }> = ({ t, t0, n, text, color, y = 640 }) => {
  const p = spr(t, t0, 11, 230);
  if (p <= 0.01) return null;
  const w = text.length * 24 + 120;
  return (
    <g transform={`translate(540 ${y}) scale(${p}) rotate(${(1 - p) * -6})`}>
      <rect x={-w / 2} y={-34} width={w} height={68} rx={34} fill={K.ink} transform="translate(0 6)" />
      <rect x={-w / 2} y={-34} width={w} height={68} rx={34} fill="#fff" stroke={K.ink} strokeWidth={4} />
      <circle cx={-w / 2 + 34} cy={0} r={26} fill={color} stroke={K.ink} strokeWidth={4} />
      <text x={-w / 2 + 34} y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff">
        {n}
      </text>
      <text x={28} y={11} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={32} fill={K.ink}>
        {text}
      </text>
    </g>
  );
};

/** fade jendela untuk panel per langkah */
export const span = (t: number, a: number, b: number, fi = 0.25, fo = 0.2) => ip(t, [a, a + fi], [0, 1]) * (1 - ip(t, [b - fo, b], [0, 1]));
