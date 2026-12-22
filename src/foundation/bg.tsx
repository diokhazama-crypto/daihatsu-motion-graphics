import React from "react";
import { INK, R, range, S, rr, el, Bottle, k } from "./parts";

/** kamera: tiap lapis bisa punya kedalaman d (1 = ikut penuh, <1 = jauh) */
export type C = { x: number; y: number; z: number };
export const Layer: React.FC<{ c: C; d?: number; children: React.ReactNode }> = ({ c, d = 1, children }) => {
  const z = 1 + (c.z - 1) * d, x = 360 + (c.x - 360) * d, y = 640 + (c.y - 640) * d;
  return <g transform={`translate(360 640) scale(${z}) translate(${-x} ${-y})`}>{children}</g>;
};

const Cloud: React.FC<{ x: number; y: number; z: number; o?: number }> = ({ x, y, z, o = 0.6 }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`} fill="#fff" opacity={o}><ellipse rx={110} ry={17} /><ellipse cx={-30} cy={-13} rx={58} ry={18} /><ellipse cx={36} cy={-9} rx={52} ry={15} /><ellipse cx={80} cy={8} rx={70} ry={11} /></g>
);
const House: React.FC<{ x: number; y: number; z: number; wall?: string; roof?: string }> = ({ x, y, z, wall = "#f3dcae", roof = "#d0633a" }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`}>
    <S d="M-52 -58h104V0H-52z" f={wall} w={3} st="#5a3340" /><S d="M-68 -54L-44 -98H44L68 -54z" f={roof} w={3} st="#5a3340" />
    <path d="M-50 -66H50M-46 -78H46M-42 -89H42" stroke="#5a2030" strokeOpacity=".3" strokeWidth={3} />
    <rect x={-34} y={-40} width={22} height={40} fill="#7a4632" stroke="#5a3340" strokeWidth={3} /><rect x={8} y={-42} width={28} height={22} fill="#6fb7c4" stroke="#5a3340" strokeWidth={3} />
  </g>
);
export const Palm: React.FC<{ x: number; y: number; z?: number; s: number; dark?: boolean }> = ({ x, y, z = 1, s, dark }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`}>
    <S d="M-11 0Q2 -130 12 -262L32 -262Q24 -130 17 0z" f={dark ? "#5b3550" : "#a3683c"} sh="side" w={3} />
    {range(9).map((i) => <path key={i} d={`M-4 ${-36 - i * 26}q12 7 26 0`} stroke={INK} strokeOpacity=".3" strokeWidth={3} fill="none" />)}
    {[-172, -140, -100, -62, -28, 4, 32].map((a, i) => (
      <g key={a} transform={`translate(22 -262) rotate(${a + Math.sin(s * 1.7 + i) * 3})`}>
        <path d="M0 0Q80 -44 158 26Q132 14 122 26Q108 2 94 14Q80 -8 64 6Q48 -10 34 6Q20 -4 0 0z" fill={dark ? ["#3d3558", "#4a3d63"][i % 2] : ["#3f8a45", "#57a34c"][i % 2]} stroke={dark ? "#2c2145" : "#22583a"} strokeWidth={3} strokeLinejoin="round" />
      </g>
    ))}
  </g>
);
const Tree: React.FC<{ x: number; y: number; z: number }> = ({ x, y, z }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`}><S d="M-10 0L-6 -80H8L12 0z" f="#8a5636" w={3} /><S d="M-62 -84C-90 -130 -52 -160 -40 -160C-30 -206 34 -206 42 -164C84 -160 88 -110 58 -86C30 -66 -36 -66 -62 -84z" f="#5cab55" sh="ball" w={3} st="#22583a" /></g>
);

/** jalan kampung siang */
export const Street: React.FC<{ c: C; s: number }> = ({ c, s }) => (
  <>
    <Layer c={c} d={0.15}>
      <rect x={-300} y={-200} width={1320} height={1100} fill="url(#sky)" />
      <circle cx={560} cy={210} r={250} fill="url(#glow)" /><circle cx={560} cy={210} r={62} fill="#ffeb9d" />
      <Cloud x={170 + s * 6} y={190} z={1.1} /><Cloud x={590 + s * 4} y={330} z={0.8} o={0.5} /><Cloud x={60 + s * 5} y={360} z={0.7} o={0.4} />
    </Layer>
    <Layer c={c} d={0.35}>
      <path d="M-300 760L60 470Q100 430 140 470L420 760z" fill="#6f93a8" /><path d="M60 470Q100 430 140 470L176 508L140 520L112 500L86 526L40 488z" fill="#c4d8dc" opacity=".7" />
      <path d="M300 760L560 550Q600 520 640 550L1000 760z" fill="#86a9ad" />
      <path d="M-300 700Q0 600 330 670T1100 640V900H-300z" fill="#6fae74" /><path d="M-300 760Q160 660 520 730T1100 700V900H-300z" fill="#8cc265" />
      {range(5).map((i) => <path key={i} d={`M-300 ${780 + i * 22}Q160 ${690 + i * 22} 520 ${752 + i * 22}T1100 ${730 + i * 22}`} stroke="#5d9a50" strokeWidth={5} fill="none" opacity=".6" />)}
    </Layer>
    <Layer c={c} d={0.65}>
      <Tree x={-60} y={850} z={1.1} /><House x={100} y={856} z={1.7} roof="#c95a3c" /><Tree x={250} y={850} z={0.95} /><House x={420} y={858} z={1.9} wall="#f7cfae" roof="#2f7486" /><Tree x={590} y={850} z={1.2} /><House x={740} y={856} z={1.75} wall="#e6e0b6" /><Tree x={900} y={850} z={1} /><House x={1050} y={856} z={1.7} />
    </Layer>
    <Layer c={c}>
      <rect x={-900} y={846} width={2700} height={50} fill="#6faf4f" />
      {range(26).map((i) => <S key={i} d="M-9 0V-62L0 -72L9 -62V0z" f="#f0d8ae" w={3} t={`translate(${-560 + i * 62} 874)`} />)}
      <path d="M-900 832H1800" stroke={INK} strokeWidth={15} /><path d="M-900 832H1800" stroke="#e2bd87" strokeWidth={9} />
      <Palm x={-90} y={880} z={1.6} s={s} />
      <rect x={-900} y={876} width={2700} height={900} fill="#dfae6c" /><rect x={-900} y={876} width={2700} height={900} fill="url(#down)" />
      {range(70).map((i) => <ellipse key={i} cx={R("p" + i, -500, 1300)} cy={R("q" + i, 890, 1360)} rx={R("r" + i, 3, 15)} ry={3} fill={i % 2 ? "#b98448" : "#f3d197"} opacity=".7" />)}
      {range(40).map((i) => <path key={i} d={`M${-560 + i * 47} 886q-4 -20 -10 -24M${-560 + i * 47} 886q2 -24 6 -28M${-560 + i * 47} 886q8 -14 14 -16`} stroke="#4c8c3c" strokeWidth={4} fill="none" strokeLinecap="round" />)}
    </Layer>
  </>
);

/** kamar + meja rias; jam dinding h = jam */
export const Room: React.FC<{ c: C; s: number; h: number }> = ({ c, s, h }) => (
  <>
    <Layer c={c} d={0.7}>
      <rect x={-400} y={-300} width={1520} height={1300} fill="#f4b9a4" /><rect x={-400} y={-300} width={1520} height={1300} fill="url(#down)" opacity=".6" />
      {range(22).map((i) => <path key={i} d={`M${-400 + i * 70} -300V900`} stroke="#fff" strokeOpacity=".16" strokeWidth={26} />)}
      {/* jendela */}
      <g transform="translate(130 330)">
        <S d={rr(-112, -170, 224, 330, 10)} f="#9c5a3c" /><rect x={-96} y={-154} width={192} height={298} fill="url(#sky)" />
        <path d="M-96 80L-20 0Q0 -16 20 0L96 70V144H-96z" fill="#7fa3a8" /><path d="M-96 100Q0 60 96 104V144H-96z" fill="#78b562" /><Cloud x={0} y={-80} z={0.55} />
        <path d="M0 -154V144M-96 -10H96" stroke="#9c5a3c" strokeWidth={12} />
        <S d="M-146 -190Q-80 -176 -78 -188Q-66 0 -122 176L-150 176z" f="#fff3df" sh="side" /><S d="M146 -190Q80 -176 78 -188Q66 0 122 176L150 176z" f="#fff3df" sh="side" />
        <S d={rr(-168, -204, 336, 20, 9)} f="#c9824f" /><S d={rr(-126, 156, 252, 20, 7)} f="#c9824f" />
      </g>
      {/* jam */}
      <g transform="translate(545 220)">
        <S d={el(0, 0, 88)} f="#f05a7e" sh="ball" /><circle r={68} fill="#fffaf0" stroke={INK} strokeWidth={4} />
        {range(12).map((i) => <path key={i} d="M0 -60v11" transform={`rotate(${i * 30})`} stroke={INK} strokeWidth={i % 3 ? 3 : 7} strokeLinecap="round" />)}
        <path d="M0 8V-34" transform={`rotate(${h * 30})`} stroke={INK} strokeWidth={9} strokeLinecap="round" /><path d="M0 10V-50" transform={`rotate(${h * 360})`} stroke="#f05a7e" strokeWidth={6} strokeLinecap="round" /><circle r={7} fill={INK} />
      </g>
      <g transform="translate(556 440)"><S d={rr(-62, -76, 124, 136, 6)} f="#c9824f" /><rect x={-46} y={-60} width={92} height={104} fill="#cfe8d8" /><path d="M-30 44Q-30 6 0 6Q30 6 30 44z" fill="#f59a3e" /><circle cy={-12} r={25} fill="#f59a3e" /><path d="M-24 -20l2 -24l16 14M24 -20l-2 -24l-16 14" fill="#f59a3e" /></g>
      <rect x={-400} y={852} width={1520} height={26} fill="#fff0dc" stroke={INK} strokeOpacity=".5" strokeWidth={3} />
    </Layer>
    <Layer c={c}>
      <rect x={-600} y={870} width={1920} height={800} fill="#c5814f" /><rect x={-600} y={870} width={1920} height={800} fill="url(#down)" />
      {range(8).map((i) => <path key={i} d={`M-600 ${890 + i * i * 9 + i * 22}H1320`} stroke="#7a4128" strokeOpacity=".45" strokeWidth={4} />)}
      <ellipse cx={330} cy={968} rx={330} ry={64} fill="#8c5fa8" stroke={INK} strokeWidth={4} /><ellipse cx={330} cy={966} rx={286} ry={50} fill="none" stroke="#e9b9e4" strokeWidth={7} strokeDasharray="16 14" />
    </Layer>
  </>
);
export const Vanity: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    <ellipse cx={0} cy={4} rx={170} ry={20} fill="url(#shadow)" />
    <S d="M-120 -150h18V0h-18zM102 -150h18V0h-18z" f="#e9a06b" />
    <S d={rr(-140, -178, 280, 66, 9)} f="#f2b27c" /><path d="M0 -172V-118" stroke={INK} strokeWidth={3} /><circle cx={-22} cy={-144} r={7} fill="#ffd25e" stroke={INK} strokeWidth={3} /><circle cx={22} cy={-144} r={7} fill="#ffd25e" stroke={INK} strokeWidth={3} />
    <S d={el(10, -318, 96, 122)} f="#e9a06b" /><ellipse cx={10} cy={-318} rx={78} ry={104} fill="#bfe3ea" stroke={INK} strokeWidth={3} /><path d="M-36 -270L34 -384M-8 -254L66 -366" stroke="#fff" strokeOpacity=".7" strokeWidth={13} strokeLinecap="round" />
    <Bottle x={-92} y={-178} z={0.62} c="#f7d3ad" /><Bottle x={-50} y={-178} z={0.45} c="#f48aa4" />
    <S d={rr(76, -212, 44, 34, 6)} f="#f05a7e" />{[-10, 4, 16].map((r, i) => <g key={r} transform={`translate(${90 + i * 9} -210) rotate(${r})`}><path d="M0 0V-40" stroke={INK} strokeWidth={9} /><path d="M0 0V-40" stroke="#ffd9a0" strokeWidth={4} /><S d="M-8 -38Q-12 -64 0 -70Q12 -64 8 -38z" f={["#8c5fa8", "#e88a5a", "#f48aa4"][i]} w={3} /></g>)}
  </g>
);

export const SHADES = ["#fdf1e4", "#fae0c6", "#f3c9a2", "#e0a878", "#c08657", "#8f5b3a"];
/** toko makeup */
export const Shop: React.FC<{ c: C; s: number }> = ({ c, s }) => (
  <>
    <Layer c={c} d={0.75}>
      <rect x={-400} y={-300} width={1520} height={1300} fill="#8f6bb8" /><rect x={-400} y={-300} width={1520} height={1300} fill="url(#down)" />
      <S d={rr(-60, 190, 840, 690, 14)} f="#f6c7d3" />
      {[0, 1, 2].map((r) => <g key={r}>
        <rect x={-40} y={210 + r * 215} width={800} height={190} fill="#c9768f" opacity=".6" />
        {range(11).map((i) => <Bottle key={i} x={i * 73} y={396 + r * 215} z={[1.05, 0.9, 1][(i + r) % 3]} c={r === 1 ? SHADES[i % 6] : ["#f48aa4", "#ffd9a0", "#a8d8e0", "#c9a4e0"][(i * 3 + r) % 4]} />)}
        <S d={rr(-60, 396 + r * 215, 840, 22, 5)} f="#ffe3ea" />
      </g>)}
      <g>{range(12).map((i) => <S key={i} d="M0 0H80V96Q40 132 0 96z" f={i % 2 ? "#fff3ea" : "#f05a7e"} t={`translate(${-120 + i * 80} 60)`} />)}</g>
      {[80, 360, 640].map((x) => <g key={x}><circle cx={x} cy={190} r={130} fill="url(#glow)" opacity={0.55 + Math.sin(s * 3 + x) * 0.06} /></g>)}
    </Layer>
    <Layer c={c}><rect x={-600} y={880} width={1920} height={800} fill="#e9d3e4" /><rect x={-600} y={880} width={1920} height={800} fill="url(#down)" />
      {range(14).map((i) => <path key={i} d={`M${360 + (i - 7) * 90} 880L${360 + (i - 7) * 260} 1500`} stroke="#a67fae" strokeOpacity=".45" strokeWidth={4} />)}{[930, 1000, 1100, 1240].map((y) => <path key={y} d={`M-600 ${y}H1320`} stroke="#a67fae" strokeOpacity=".45" strokeWidth={4} />)}
    </Layer>
  </>
);

/** ruang kelas dengan papan tulis */
export const Class: React.FC<{ c: C; children?: React.ReactNode }> = ({ c, children }) => (
  <>
    <Layer c={c} d={0.8}>
      <rect x={-400} y={-300} width={1520} height={1300} fill="#7fbcae" /><rect x={-400} y={-300} width={1520} height={1300} fill="url(#down)" />
      <rect x={-400} y={720} width={1520} height={200} fill="#c98a55" /><path d="M-400 720H1120" stroke={INK} strokeWidth={8} />
      {range(26).map((i) => <path key={i} d={`M${-400 + i * 60} 724V900`} stroke="#7a4128" strokeOpacity=".4" strokeWidth={4} />)}
      <S d={rr(28, 170, 664, 470, 14)} f="#b87440" /><rect x={50} y={192} width={620} height={426} fill="#2f5d54" stroke={INK} strokeWidth={4} /><path d="M80 560L400 230M160 590L560 220" stroke="#fff" strokeOpacity=".05" strokeWidth={60} />
      <S d={rr(60, 632, 600, 18, 5)} f="#d99458" /><rect x={110} y={622} width={44} height={10} rx={4} fill="#fff" /><rect x={170} y={622} width={34} height={10} rx={4} fill="#ffd25e" />
      {children}
    </Layer>
    <Layer c={c}><rect x={-600} y={890} width={1920} height={800} fill="#b9794a" /><rect x={-600} y={890} width={1920} height={800} fill="url(#down)" />{range(7).map((i) => <path key={i} d={`M-600 ${905 + i * i * 9 + i * 22}H1320`} stroke="#6b3a24" strokeOpacity=".4" strokeWidth={4} />)}</Layer>
  </>
);

/** potongan kulit: permukaan di y=560 */
export const SkinCells: React.FC<{ s: number; top?: number }> = ({ s, top = 560 }) => (
  <g>
    <rect x={-300} y={top} width={1320} height={1200} fill="#b8506f" />
    {range(8).map((r) => range(13).map((i) => {
      const w = 116, x = -330 + i * w + (r % 2) * 58, y = top + 4 + r * 82;
      const c = ["#ffc3a8", "#fbae9c", "#f59a94", "#ec8590", "#df728a", "#cd6386", "#b85681", "#a34b7b"][r];
      return <g key={`${r}-${i}`}><S d={rr(x + 3, y + 3, w - 6, 74, 26)} f={c} w={3} st="#8c3a5c" /><circle cx={x + w / 2 + R(`${r}${i}`, -12, 12)} cy={y + 40 + Math.sin(s * 2 + i + r) * 2} r={11} fill="#8c3a78" opacity=".45" /></g>;
    }))}
  </g>
);

/** pantai senja */
export const Beach: React.FC<{ c: C; s: number }> = ({ c, s }) => (
  <>
    <Layer c={c} d={0.12}>
      <rect x={-300} y={-200} width={1320} height={900} fill="url(#dusk)" />
      <circle cx={470} cy={470} r={330} fill="url(#glow)" /><circle cx={470} cy={470} r={72} fill="#ffe27a" />
      <g opacity=".7"><Cloud x={180 + s * 5} y={170} z={1.2} o={0.35} /><Cloud x={560 + s * 4} y={270} z={1} o={0.3} /><Cloud x={90 + s * 4} y={350} z={0.8} o={0.3} /></g>
      {range(5).map((i) => <path key={i} d={`M${120 + i * 44 + s * 7} ${250 + (i % 3) * 26}q9 ${-9 - Math.sin(s * 8 + i) * 5} 17 0q8 ${-9 - Math.sin(s * 8 + i) * 5} 17 0`} stroke="#4a2f5c" strokeWidth={3.5} fill="none" />)}
    </Layer>
    <Layer c={c} d={0.3}>
      <path d="M-300 590L-40 480Q0 460 40 486L240 590z" fill="#7a5a94" /><path d="M560 590L740 520L1000 590z" fill="#8a6498" />
      <rect x={-300} y={584} width={1320} height={340} fill="url(#sea)" />
      {range(46).map((i) => { const y = R("w" + i, 592, 800); const near = i < 22; return <path key={i} d={`M${(near ? 470 + R("v" + i, -80, 60) : R("v" + i, -200, 900)) + Math.sin(s * 1.6 + i) * 10} ${y}h${R("u" + i, 14, 60)}`} stroke={near ? "#ffe9a0" : "#fff"} strokeOpacity={near ? 0.75 : 0.3} strokeWidth={4} strokeLinecap="round" />; })}
    </Layer>
    <Layer c={c}>
      <path d={`M-600 ${800 + Math.sin(s * 1.8) * 9}Q-200 ${770 + Math.sin(s * 1.8) * 14} 160 ${804 + Math.sin(s * 1.8) * 9}T760 ${794}T1400 800V1700H-600z`} fill="#fff" opacity=".85" />
      <path d={`M-600 ${816 + Math.sin(s * 1.8) * 9}Q-200 ${788 + Math.sin(s * 1.8) * 14} 160 ${822 + Math.sin(s * 1.8) * 9}T760 ${812}T1400 818V1700H-600z`} fill="#a86e4d" />
      <path d="M-600 868Q-200 838 160 870T760 860T1400 868V1700H-600z" fill="#eebd7c" /><rect x={-600} y={850} width={2000} height={850} fill="url(#down)" />
      {range(90).map((i) => <circle key={i} cx={R("a" + i, -300, 1100)} cy={R("b" + i, 890, 1400)} r={R("c" + i, 2, 5)} fill={i % 2 ? "#b87a4a" : "#ffe0a8"} opacity=".7" />)}
      <Palm x={690} y={940} z={1.75} s={s} dark />
      <g transform="translate(70 1010)"><path d="M0 -26L8 -8L27 -8L12 4L18 23L0 12L-18 23L-12 4L-27 -8L-8 -8z" fill="#f0705a" stroke={INK} strokeWidth={4} strokeLinejoin="round" /></g>
    </Layer>
  </>
);
