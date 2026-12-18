// Karakter video minum: SARI (kuncir kuda, src/fpink/chars2.tsx) dengan baju per adegan. Kepala = Chibi2 (src/fpink/chars2.tsx) + badan penuh sendiri,
// lengan 2 ruas berpose (sudut bahu & siku), tangan beberapa bentuk, kaki berjalan. Semua gerak lewat transform (tanpa deformasi titik).
import React from "react";
import { Chibi2, Ex, Look2, SARI } from "../fpink/chars2";

const INK = "#2B1D3A";
export const SKIN_M = "#F8D8C2"; // = kulit bawaan Sari
const hex = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
export const shade = (c: string, p: number) => {
  const to = p < 0 ? [40, 20, 30] : [255, 255, 255];
  const q = Math.abs(p);
  return "#" + hex(c).map((v, i) => Math.round(v + (to[i] - v) * q).toString(16).padStart(2, "0")).join("");
};

export type Hand = "open" | "fist" | "point" | "thumb" | "hold" | "wave";
/** a = sudut bahu (0 = lurus ke bawah, 90 = mendatar keluar, 180 = ke atas, negatif = menyilang ke dalam); b = tekuk siku (positif = ke atas/keluar) */
export type Pose = { a: number; b: number; hand?: Hand };
/** baju utama Sari untuk seluruh video minum */
export const DRESS: Outfit = { kind: "dress", top: "#FF8A7A", bottomKind: "dress", shoe: "#FFFFFF" };

export type Outfit = {
  kind: "shirt" | "blazer" | "cardigan" | "robe" | "hoodie" | "tee" | "dress";
  top: string;
  second?: string;
  bottom?: string;
  bottomKind?: "skirt" | "pants" | "dress";
  shoe?: string;
};

const L1 = 122, L2 = 114, SW = 48;
const SX = 148, SY = 250;
const rad = (d: number) => (d * Math.PI) / 180;
/** IK 2 ruas: target pergelangan (x,y) di koordinat sisi kanan; up = siku ke sisi lain (mis. siku di depan dada) */
export const ik = (x: number, y: number, hand: Hand = "open", up = false): Pose => {
  const dx = x - SX, dy = y - SY;
  const d = Math.max(20, Math.min(L1 + L2 - 2, Math.hypot(dx, dy)));
  const phi = (Math.atan2(dx, dy) * 180) / Math.PI;
  const al = (Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)) * 180) / Math.PI;
  const a = up ? phi - al : phi + al;
  const ex = SX + Math.sin(rad(a)) * L1, ey = SY + Math.cos(rad(a)) * L1;
  const th = (Math.atan2(x - ex, y - ey) * 180) / Math.PI;
  return { a, b: th - a, hand };
};
export const P = {
  down: ik(178, 470, "open"),
  hip: ik(150, 410, "fist"),
  cheek: ik(118, 168, "open", true),
  cover: ik(14, 150, "open", true),
  chin: ik(54, 214, "fist", true),
  shrug: ik(300, 200, "open"),
  up: { a: 158, b: 8, hand: "open" } as Pose,
  point: ik(370, 250, "point"),
  pointDown: ik(300, 440, "point"),
  pointUp: { a: 128, b: 26, hand: "point" } as Pose,
  thumb: ik(250, 260, "thumb"),
  hold: ik(176, 384, "hold"),
  holdOut: ik(280, 330, "hold"),
  drink: ik(40, 196, "hold", true),
  wave: { a: 140, b: 30, hand: "wave" } as Pose,
  chest: ik(30, 300, "open", true),
};
export const mixPose = (p: Pose, q: Pose, k: number): Pose => {
  const c = Math.max(0, Math.min(1, k));
  let db = q.b - p.b;
  if (db > 180) db -= 360;
  if (db < -180) db += 360;
  let da = q.a - p.a;
  if (da > 180) da -= 360;
  if (da < -180) da += 360;
  return { a: p.a + da * c, b: p.b + db * c, hand: c < 0.5 ? p.hand : q.hand };
};


const HandShape: React.FC<{ kind: Hand; th: number; skin: string }> = ({ kind, th, skin }) => {
  const o = { fill: skin, stroke: INK, strokeWidth: 5, strokeLinejoin: "round" as const };
  if (kind === "fist" || kind === "hold" || kind === "point" || kind === "thumb") {
    // arah "atas dunia" di koordinat lokal (untuk jempol)
    const ux = Math.sin(rad(th)), uy = -Math.cos(rad(th));
    const ta = (Math.atan2(uy, ux) * 180) / Math.PI;
    return (
      <g>
        {kind === "point" ? <rect x={-9} y={20} width={18} height={62} rx={9} {...o} /> : null}
        <rect x={-26} y={-6} width={52} height={52} rx={22} {...o} />
        <path d="M-14 30 L14 30 M-14 18 L14 18" stroke={INK} strokeWidth={3} opacity={0.35} strokeLinecap="round" />
        {kind === "thumb" ? (
          <g transform={`translate(0 18) rotate(${ta + 90})`}>
            <rect x={-10} y={-62} width={20} height={44} rx={10} {...o} />
          </g>
        ) : (
          <path d="M-22 8 Q-34 22 -20 34" fill={skin} stroke={INK} strokeWidth={5} strokeLinecap="round" />
        )}
      </g>
    );
  }
  // telapak terbuka (open/wave): jari rapat + jempol
  return (
    <g>
      {[-15, -5, 5, 15].map((x, i) => (
        <rect key={i} x={x - 6} y={26} width={12} height={[30, 38, 36, 28][i]} rx={6} {...o} />
      ))}
      <rect x={-24} y={-8} width={48} height={50} rx={20} {...o} />
      <g transform="translate(-20 12) rotate(36)">
        <rect x={-8} y={0} width={16} height={34} rx={8} {...o} />
      </g>
      <path d="M-12 30 L-12 40 M2 30 L2 42" stroke={INK} strokeWidth={2.5} opacity={0.3} strokeLinecap="round" />
    </g>
  );
};

/** satu lengan. side 1 = sisi kanan layar, -1 = kiri. prop digambar tegak di pergelangan (di belakang jari). */
export const Arm: React.FC<{ side: 1 | -1; pose: Pose; sleeve: string; skin: string; short?: boolean; prop?: React.ReactNode; cuff?: string }> = ({
  side, pose, sleeve, skin, short, prop, cuff,
}) => {
  const sx = SX, sy = SY;
  const a = rad(pose.a), th = pose.a + pose.b;
  const ex = sx + Math.sin(a) * L1, ey = sy + Math.cos(a) * L1;
  const wx = ex + Math.sin(rad(th)) * L2, wy = ey + Math.cos(rad(th)) * L2;
  const hand = pose.hand ?? "open";
  return (
    <g transform={`scale(${side} 1)`}>
      <path d={`M${sx} ${sy} L${ex} ${ey} L${wx} ${wy}`} fill="none" stroke={INK} strokeWidth={SW + 10} strokeLinecap="round" strokeLinejoin="round" />
      {short ? (
        <>
          <path d={`M${ex} ${ey} L${wx} ${wy}`} fill="none" stroke={skin} strokeWidth={SW - 8} strokeLinecap="round" />
          <path d={`M${sx} ${sy} L${sx + (ex - sx) * 0.7} ${sy + (ey - sy) * 0.7}`} fill="none" stroke={sleeve} strokeWidth={SW} strokeLinecap="round" />
        </>
      ) : (
        <>
          <path d={`M${sx} ${sy} L${ex} ${ey} L${wx} ${wy}`} fill="none" stroke={sleeve} strokeWidth={SW} strokeLinecap="round" strokeLinejoin="round" />
          <path d={`M${sx} ${sy} L${ex} ${ey}`} fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.18} transform="translate(-8 0)" />
          <g transform={`translate(${wx} ${wy}) rotate(${-th})`}>
            <rect x={-SW / 2 - 2} y={-16} width={SW + 4} height={14} rx={6} fill={cuff ?? shade(sleeve, 0.35)} stroke={INK} strokeWidth={4} />
          </g>
        </>
      )}
      {prop ? <g transform={`translate(${wx + Math.sin(rad(th)) * 22} ${wy + Math.cos(rad(th)) * 22}) scale(${side} 1)`}>{prop}</g> : null}
      <g transform={`translate(${wx} ${wy}) rotate(${-th})`}>
        <HandShape kind={hand} th={th} skin={skin} />
      </g>
    </g>
  );
};

const TORSO = "M-34 184 C-100 186 -146 200 -156 250 L-114 412 L114 412 L156 250 C146 200 100 186 34 184 Z";

const Torso: React.FC<{ o: Outfit; id: string; skin: string }> = ({ o, id, skin }) => {
  const sec = o.second ?? shade(o.top, -0.3);
  const k = o.kind;
  return (
    <g>
      <defs>
        <linearGradient id={`mt${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(o.top, 0.2)} />
          <stop offset="1" stopColor={shade(o.top, -0.1)} />
        </linearGradient>
        <linearGradient id={`ms${id}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={shade(sec, 0.15)} />
          <stop offset="1" stopColor={shade(sec, -0.12)} />
        </linearGradient>
      </defs>
      {k === "hoodie" ? <path d="M-110 200 Q0 160 110 200 Q120 240 90 250 Q0 214 -90 250 Q-120 240 -110 200 Z" fill={shade(o.top, -0.15)} stroke={INK} strokeWidth={5} /> : null}
      {/* leher */}
      <path d="M-30 120 L-30 200 L30 200 L30 120 Z" fill={shade(skin, -0.1)} stroke={INK} strokeWidth={5} />
      <path d="M-30 146 Q0 166 30 146 L30 120 L-30 120 Z" fill={shade(skin, -0.32)} opacity={0.35} />
      <path d={TORSO} fill={`url(#mt${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      {k === "shirt" ? (
        <g>
          <path d="M0 214 L0 410" stroke={INK} strokeWidth={3} opacity={0.4} />
          {[250, 296, 342, 388].map((y) => (
            <circle key={y} cx={8} cy={y} r={5} fill="#fff" stroke={INK} strokeWidth={2.5} />
          ))}
          <path d="M-34 182 L-4 214 L-34 244 L-70 198 Z M34 182 L4 214 L34 244 L70 198 Z" fill={shade(o.top, 0.55)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-96 270 L-50 270 L-52 312 L-94 312 Z" fill="none" stroke={INK} strokeWidth={3} opacity={0.35} />
          <path d="M-120 300 Q-112 350 -110 400 M120 300 Q112 350 110 400" stroke={INK} strokeWidth={3} opacity={0.15} fill="none" />
        </g>
      ) : null}
      {k === "blazer" ? (
        <g>
          <path d="M-34 184 L0 268 L34 184 Q0 200 -34 184 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-14 200 L0 230 L14 200 L6 214 L0 252 L-6 214 Z" fill={o.top} stroke={INK} strokeWidth={3} strokeLinejoin="round" />
          <path d="M-34 184 C-100 186 -146 200 -156 250 L-114 412 L-4 412 L-4 312 L-44 236 L-62 190 Z M34 184 C100 186 146 200 156 250 L114 412 L4 412 L4 312 L44 236 L62 190 Z" fill={`url(#ms${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-44 236 L-80 250 L-62 190 M44 236 L80 250 L62 190" fill={shade(sec, 0.12)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <circle cx={-16} cy={350} r={7} fill="#FFD36E" stroke={INK} strokeWidth={2.5} />
          <path d="M-120 330 L-60 330" stroke={INK} strokeWidth={4} opacity={0.4} strokeLinecap="round" />
          <path d="M70 300 L112 300" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.6} />
        </g>
      ) : null}
      {k === "cardigan" ? (
        <g>
          <path d="M-34 184 Q0 210 34 184" fill="none" stroke={INK} strokeWidth={4} />
          <path d="M-34 184 C-100 186 -146 200 -156 250 L-114 412 L-46 412 L-28 210 Z M34 184 C100 186 146 200 156 250 L114 412 L46 412 L28 210 Z" fill={`url(#ms${id})`} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          {[260, 310, 360].map((y) => (
            <circle key={y} cx={-38} cy={y} r={6} fill="#fff" stroke={INK} strokeWidth={2.5} />
          ))}
          {Array.from({ length: 6 }, (_, i) => (
            <path key={i} d={`M${-150 + i * 8} ${270 + i * 22} l20 0 M${100 - i * 8} ${270 + i * 22} l20 0`} stroke="#fff" strokeWidth={3} opacity={0.35} strokeLinecap="round" />
          ))}
        </g>
      ) : null}
      {k === "robe" ? (
        <g>
          <path d="M-34 184 L40 330 L60 312 L34 184 Z" fill={shade(o.top, -0.06)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-60 192 Q-20 260 40 330 L20 412 L-114 412 L-156 250 C-146 200 -100 186 -60 192 Z" fill={shade(o.top, 0.25)} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d="M-58 196 Q-18 262 38 326" fill="none" stroke={shade(o.top, -0.15)} strokeWidth={16} strokeLinecap="round" opacity={0.5} />
          <rect x={-118} y={352} width={236} height={26} rx={12} fill={sec} stroke={INK} strokeWidth={4} />
          <path d="M40 366 L70 420 M44 368 L28 424" stroke={sec} strokeWidth={14} strokeLinecap="round" />
          <circle cx={42} cy={366} r={12} fill={sec} stroke={INK} strokeWidth={4} />
          {Array.from({ length: 10 }, (_, i) => (
            <circle key={i} cx={-120 + (i % 5) * 56 + (i > 4 ? 26 : 0)} cy={i > 4 ? 300 : 250} r={3} fill={INK} opacity={0.12} />
          ))}
        </g>
      ) : null}
      {k === "hoodie" ? (
        <g>
          <path d="M-18 210 L-22 290 M18 210 L22 290" stroke="#fff" strokeWidth={6} strokeLinecap="round" />
          <circle cx={-22} cy={294} r={7} fill="#fff" stroke={INK} strokeWidth={2.5} />
          <circle cx={22} cy={294} r={7} fill="#fff" stroke={INK} strokeWidth={2.5} />
          <path d="M-80 340 L80 340 L96 410 L-96 410 Z" fill={shade(o.top, -0.08)} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        </g>
      ) : null}
      {k === "dress" ? (
        <g>
          {/* kerah bulat putih + kancing + pita pinggang */}
          <path d="M-36 184 Q-40 226 -2 222 Q0 200 0 196 Q0 200 2 222 Q40 226 36 184 Q0 204 -36 184 Z" fill="#FFFFFF" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          {[246, 282].map((y) => (
            <circle key={y} cx={0} cy={y} r={5.5} fill="#fff" stroke={INK} strokeWidth={2.5} />
          ))}
          <path d="M-122 330 L122 330 L118 360 L-118 360 Z" fill={shade(o.top, -0.22)} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          <path d="M64 345 l-26 -16 l0 32 Z M64 345 l26 -16 l0 32 Z" fill={shade(o.top, -0.3)} stroke={INK} strokeWidth={3.5} strokeLinejoin="round" />
          <circle cx={64} cy={345} r={7} fill={shade(o.top, -0.36)} stroke={INK} strokeWidth={3} />
          <path d="M-128 244 Q-118 290 -116 322" stroke="#fff" strokeWidth={6} opacity={0.22} fill="none" strokeLinecap="round" />
        </g>
      ) : null}
      {k === "tee" ? (
        <g>
          <path d="M-34 186 Q0 214 34 186" fill="none" stroke={INK} strokeWidth={5} />
          <path d="M-30 190 Q0 216 30 190" fill="none" stroke={shade(o.top, -0.15)} strokeWidth={6} />
          <g transform="translate(0 300)">
            <circle r={34} fill="#fff" opacity={0.85} />
            <path d="M0 -20 C10 -6 18 2 18 10 C18 20 10 26 0 26 C-10 26 -18 20 -18 10 C-18 2 -10 -6 0 -20 Z" fill={o.second ?? "#4FC3F7"} stroke={INK} strokeWidth={3} />
          </g>
        </g>
      ) : null}
      {o.bottomKind && o.bottomKind !== "dress" ? <rect x={-114} y={398} width={228} height={18} rx={6} fill={shade(o.bottom ?? INK, -0.25)} stroke={INK} strokeWidth={4} /> : null}
    </g>
  );
};

const Legs: React.FC<{ o: Outfit; walk: number; skin: string; still: boolean }> = ({ o, walk, skin, still }) => {
  const sw = still ? 0 : Math.sin(walk) * 22;
  const shoe = o.shoe ?? INK;
  const bot = o.bottom ?? "#2F3A66";
  const leg = (sgn: number, ang: number) => {
    const hx = sgn * 48;
    if (o.bottomKind === "pants") {
      return (
        <g key={sgn} transform={`rotate(${ang} ${hx} 430)`}>
          <path d={`M${hx - 44} 420 L${hx + 44} 420 L${hx + 50} 630 L${hx - 50} 630 Z`} fill={bot} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d={`M${hx + sgn * 20} 440 L${hx + sgn * 24} 620`} stroke="#fff" strokeWidth={4} opacity={0.18} />
          <path d={`M${hx - 36} 630 Q${hx - 40} 666 ${hx + 6} 664 L${hx + 44} 664 Q${hx + 50} 640 ${hx + 30} 630 Z`} fill={shoe} stroke={INK} strokeWidth={5} strokeLinejoin="round" transform={sgn < 0 ? `translate(${2 * hx} 0) scale(-1 1)` : undefined} />
        </g>
      );
    }
    return (
      <g key={sgn} transform={`rotate(${ang} ${hx} 500)`}>
        <rect x={hx - 19} y={490} width={38} height={150} rx={18} fill={skin} stroke={INK} strokeWidth={5} />
        <path d={`M${hx - 24} 632 Q${hx - 28} 666 ${hx + 4} 666 L${hx + 40} 666 Q${hx + 46} 644 ${hx + 22} 632 Z`} fill={shoe} stroke={INK} strokeWidth={5} strokeLinejoin="round" transform={sgn < 0 ? `translate(${2 * hx} 0) scale(-1 1)` : undefined} />
      </g>
    );
  };
  return (
    <g>
      {leg(-1, sw)}
      {leg(1, -sw)}
      {o.bottomKind === "dress" ? (
        <g>
          <path d="M-116 400 L116 400 L150 552 Q0 572 -150 552 Z" fill={shade(o.top, -0.06)} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M-40 412 L-52 556 M40 412 L52 556" stroke={INK} strokeWidth={3} opacity={0.22} />
          <path d="M-146 536 Q0 556 146 536" stroke="#fff" strokeWidth={5} opacity={0.5} fill="none" />
          <path d="M-96 430 Q-104 490 -110 540" stroke="#fff" strokeWidth={6} opacity={0.18} fill="none" strokeLinecap="round" />
        </g>
      ) : o.bottomKind === "skirt" ? (
        <g>
          <path d="M-114 404 L114 404 L134 548 Q0 562 -134 548 Z" fill={bot} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <path d="M40 470 L46 550" stroke={INK} strokeWidth={3} opacity={0.35} />
          <path d="M-90 430 Q-96 490 -100 540" stroke="#fff" strokeWidth={6} opacity={0.15} fill="none" strokeLinecap="round" />
        </g>
      ) : (
        <path d="M-114 404 L114 404 L118 470 Q0 486 -118 470 Z" fill={bot} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      )}
    </g>
  );
};

/** handuk lilit di kepala (adegan mandi) */
const Turban: React.FC = () => (
  <g>
    <path d="M-166 0 C-196 -240 196 -240 166 0 Q130 -40 70 -56 Q0 -44 -70 -56 Q-130 -40 -166 0 Z" fill="#FFFFFF" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-150 -40 Q-60 -110 40 -100 Q120 -90 150 -40" fill="none" stroke="#D5EAF3" strokeWidth={10} strokeLinecap="round" />
    <path d="M-130 -110 Q-20 -190 120 -130" fill="none" stroke="#D5EAF3" strokeWidth={10} strokeLinecap="round" />
    <path d="M-40 -166 C-40 -256 120 -266 140 -176 Q60 -150 -40 -166 Z" fill="#FFFFFF" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
    <path d="M-10 -180 Q50 -230 110 -190" fill="none" stroke="#D5EAF3" strokeWidth={8} strokeLinecap="round" />
    <path d="M-150 -70 Q-120 -150 -60 -170" fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={0.9} />
  </g>
);

export type MiraProps = {
  t: number;
  id: string;
  outfit: Outfit;
  ex?: Ex;
  armL?: Pose;
  armR?: Pose;
  propL?: React.ReactNode;
  propR?: React.ReactNode;
  legs?: "stand" | "walk" | "none";
  walk?: number;
  tilt?: number;
  band?: string;
  turban?: boolean;
  sweat?: boolean;
  noBlink?: boolean;
};

export const Mira: React.FC<MiraProps> = ({ t, id, outfit, ex = {}, armL = P.down, armR = P.down, propL, propR, legs = "stand", walk = 0, tilt = 0, band, turban, sweat, noBlink }) => {
  const look: Look2 = { ...SARI, id: `mi${id}`, skin: SKIN_M, top: outfit.top, outfit: undefined, towel: false, band, sweat, mouth: undefined };
  const ph = (t * 0.83 + id.length * 0.37) % 3.1;
  const blink = noBlink ? 0 : ph < 0.12 ? Math.sin((ph / 0.12) * Math.PI) : 0;
  const e: Ex = { ...ex, blink: Math.max(ex.blink ?? 0, blink) };
  const sleeve = outfit.kind === "blazer" || outfit.kind === "cardigan" ? outfit.second ?? outfit.top : outfit.top;
  const short = outfit.kind === "tee";
  const bob = legs === "walk" ? Math.abs(Math.sin(walk)) * -10 : 0;
  return (
    <g transform={`translate(0 ${bob})`}>
      {!turban ? <Chibi2 l={look} layer="back" /> : null}
      {legs !== "none" ? <Legs o={outfit} walk={walk} skin={SKIN_M} still={legs === "stand"} /> : null}
      <Torso o={outfit} id={id} skin={SKIN_M} />
      <g transform={`rotate(${tilt} 0 160)`}>
        <Chibi2 l={look} layer="front" ex={e} />
        {turban ? <Turban /> : null}
      </g>
      <Arm side={-1} pose={armL} sleeve={sleeve} skin={SKIN_M} short={short} prop={propL} />
      <Arm side={1} pose={armR} sleeve={sleeve} skin={SKIN_M} short={short} prop={propR} />
    </g>
  );
};
