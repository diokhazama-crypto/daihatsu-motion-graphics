import React from "react";
import { R, range, S, rr, el, Bottle } from "./parts";

export type C = { x: number; y: number; z: number };
export const Layer: React.FC<{ c: C; d?: number; children: React.ReactNode }> = ({ c, d = 1, children }) => {
  const z = 1 + (c.z - 1) * d, x = 360 + (c.x - 360) * d, y = 640 + (c.y - 640) * d;
  return <g transform={`translate(360 640) scale(${z}) translate(${-x} ${-y})`}>{children}</g>;
};
const OL = "#5a3328";

/** awan: elips tipis bertumpuk */
const Cloud: React.FC<{ x: number; y: number; z: number; o?: number; f?: string }> = ({ x, y, z, o = 0.3, f = "#f7ecd6" }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`} fill={f} opacity={o}><ellipse rx={148} ry={17} /><ellipse cx={-36} rx={56} ry={20} /><ellipse cx={8} cy={-1} rx={48} ry={21} /><ellipse cx={52} rx={50} ry={18} /><ellipse cx={90} cy={1} rx={44} ry={13} /></g>
);
const Birds: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => <g fill="none" stroke="#4a3850" strokeWidth={2.6} strokeLinecap="round">{range(4).map((i) => { const f = 5 + Math.sin(s * 7 + i * 2) * 4; return <path key={i} d={`M${x + i * 40 + s * 9} ${y + [0, 26, 8, 34][i]}q8 ${-f} 14 0q7 ${-f} 14 0`} />; })}</g>;
const Hut: React.FC<{ x: number; y: number; z: number; lit?: boolean }> = ({ x, y, z, lit }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`}>
    <path d="M-44 -50H44V0H-44z" fill={lit ? "#b5795c" : "#e0c493"} /><path d="M-44 -50H44V-38H-44z" fill="#4a2c33" opacity=".22" /><path d="M-58 -46L-42 -82H42L58 -46z" fill={lit ? "#a04e38" : "#b9603f"} stroke={lit ? "#5f2c2e" : "#8a4632"} strokeWidth={2} />
    {range(9).map((i) => <path key={i} d={`M${-36 + i * 9} -80L${-49 + i * 12.2} -48`} stroke="#5f2c2e" strokeWidth={1.4} opacity=".35" />)}
    <rect x={-9} y={-32} width={18} height={32} fill="#6b3d33" />{[-34, 16].map((q) => <g key={q}><rect x={q} y={-34} width={18} height={19} fill={lit ? "#f8bd58" : "#5b98a3"} stroke="#6b3d33" strokeWidth={2} /><path d={`M${q + 9} -34v19M${q} -24h18`} stroke="#6b3d33" strokeWidth={1.5} /></g>)}
  </g>
);
/** pelepah melengkung dengan anak daun bergerigi */
export const Palm: React.FC<{ x: number; y: number; z?: number; s: number; dusk?: boolean }> = ({ x, y, z = 1, s, dusk }) => {
  const g = dusk ? ["#3c3a55", "#4a4260"] : ["#40704a", "#548650"];
  return (
    <g transform={`translate(${x} ${y}) scale(${z})`}>
      <path d="M-15 0Q-2 -130 10 -240H25Q18 -120 15 0z" fill={dusk ? "#4f3448" : "#8d5b3b"} /><path d="M4 0Q14 -130 18 -240H25Q18 -120 15 0z" fill="#3a1c22" opacity=".28" />
      {range(12).map((i) => <path key={i} d={`M${-13 + i * 2} ${-12 - i * 19}q12 6 25 0`} stroke="#4a2c33" strokeWidth={2} opacity=".35" fill="none" />)}
      {[-168, -140, -112, -84, -56, -28, -4, 188].map((a, i) => {
        const L = 150, n = 15, dir = Math.cos((a * Math.PI) / 180) >= 0 ? 1 : -1, w = Math.sin(s * 1.5 + i) * 4, q = ((a + w) * Math.PI) / 180;
        const pt = (t: number): [number, number] => [18 + Math.cos(q) * L * t, -240 + Math.sin(q) * L * t + t * t * 74];
        let up = "", dn = "";
        range(n).forEach((k) => { const t = (k + 1) / n, [px, py] = pt(t), [qx, qy] = pt(t + 0.05), h = 17 * Math.sin(Math.PI * (0.16 + t * 0.8)); const nx = -(qy - py), ny = qx - px, l = Math.hypot(nx, ny); up += `L${px} ${py}L${px + (nx / l) * h + dir * 7} ${py + (ny / l) * h + 4}`; dn += `L${px} ${py}L${px - (nx / l) * h + dir * 7} ${py - (ny / l) * h + 4}`; });
        const st = pt(0).join(" ");
        return <g key={i}><path d={`M${st}${up}L${pt(1)}z`} fill={g[i % 2]} /><path d={`M${st}${dn}L${pt(1)}z`} fill={g[(i + 1) % 2]} /><path d={`M${st}Q${pt(0.5)} ${pt(1)}`} stroke={dusk ? "#2c2742" : "#2f5a40"} strokeWidth={3.4} fill="none" strokeLinecap="round" /></g>;
      })}
    </g>
  );
};
const Mountain: React.FC<{ x: number; y: number; z: number; f: string; hi: string }> = ({ x, y, z, f, hi }) => (
  <g transform={`translate(${x} ${y}) scale(${z})`}><path d="M-330 0C-190 -60 -120 -200 -56 -290Q0 -346 56 -290C120 -200 190 -60 330 0z" fill={f} /><path d="M-30 -314Q6 -328 34 -308L96 -196L84 -150L64 -178L56 -120L20 -196z" fill={hi} opacity=".5" /><path d="M-40 -306L-104 -196L-90 -204L-118 -150L-40 -262z" fill={hi} opacity=".28" /></g>
);
const Trees: React.FC<{ y: number; f: string; seed: string }> = ({ y, f, seed }) => <g fill={f}>{range(34).map((i) => <ellipse key={i} cx={-300 + i * 40} cy={y - R(seed + i, 0, 26)} rx={R(seed + "r" + i, 24, 36)} ry={R(seed + "h" + i, 30, 62)} />)}<rect x={-330} y={y} width={1400} height={90} /></g>;

const Bamboo: React.FC<{ y: number; h?: number }> = ({ y, h = 120 }) => (
  <g>
    {[0.3, 0.78].map((q) => <g key={q}><rect x={-900} y={y - h + h * q - 8} width={2700} height={17} rx={8} fill="#b98a52" /><rect x={-900} y={y - h + h * q + 2} width={2700} height={7} fill="#5a3328" opacity=".35" />{range(20).map((i) => <path key={i} d={`M${-860 + i * 137} ${y - h + h * q - 8}v17`} stroke="#7a5232" strokeWidth={3} />)}</g>)}
    {range(9).map((i) => <g key={i} transform={`translate(${-560 + i * 250} ${y})`}><rect x={-11} y={-h} width={22} height={h + 8} rx={5} fill="#a87843" stroke={OL} strokeWidth={2} /><rect x={2} y={-h} width={9} height={h + 8} fill={OL} opacity=".3" /><ellipse cy={-h} rx={11} ry={4} fill="#d8b478" />{[0.3, 0.78].map((q) => <path key={q} d={`M-12 ${-h + h * q - 9}l24 18m0 -18l-24 18`} stroke="#5a3328" strokeWidth={3.5} />)}</g>)}
  </g>
);
const Dirt: React.FC<{ y: number }> = ({ y }) => (
  <g>
    <rect x={-900} y={y} width={2700} height={1000} fill="#d0a062" /><rect x={-900} y={y} width={2700} height={520} fill="url(#dirt)" />
    <ellipse cx={360} cy={y + 110} rx={560} ry={95} fill="#f4d08c" opacity=".2" />
    {range(190).map((i) => { const q = R("dy" + i); return <path key={i} d={`M${R("dx" + i, -500, 1300)} ${y + 14 + q * 440}l${R("dl" + i, 4, 13)} ${R("dt" + i, -3, 3)}`} stroke={i % 3 ? "#8d5f3a" : "#f2d6a0"} strokeWidth={R("dw" + i, 1.6, 4)} strokeLinecap="round" opacity={0.5} />; })}
  </g>
);
export const Sky: React.FC<{ s: number }> = ({ s }) => <><rect x={-300} y={-200} width={1320} height={1200} fill="url(#sky)" /><circle cx={520} cy={240} r={330} fill="url(#glow)" opacity=".75" /><circle cx={520} cy={240} r={60} fill="#f6e4a0" opacity=".85" /><Cloud x={300 + s * 5} y={150} z={1} o={0.26} /><Cloud x={400 + s * 4} y={232} z={1.05} o={0.24} /><Cloud x={470 + s * 5} y={284} z={0.85} o={0.24} /><Cloud x={20 + s * 4} y={330} z={0.8} o={0.24} /><Birds x={500} y={196} s={s} /></>;

/** kampung sawah siang */
export const Street: React.FC<{ c: C; s: number; far?: boolean }> = ({ c, s }) => (
  <>
    <Layer c={c} d={0.12}><Sky s={s} /></Layer>
    <Layer c={c} d={0.25}>
      <Mountain x={150} y={600} z={1.05} f="#5b7f97" hi="#a9c0c4" /><Mountain x={690} y={600} z={0.72} f="#7698a0" hi="#a9c0c4" />
      <rect x={-300} y={360} width={1320} height={250} fill="url(#haze)" />
    </Layer>
    <Layer c={c} d={0.42}>
      <Trees y={560} f="#7fa58d" seed="ta" /><Trees y={590} f="#5d8d72" seed="tb" />
      <path d="M-400 610Q0 560 360 604T1120 586V960H-400z" fill="#8fae56" /><rect x={-400} y={860} width={1520} height={700} fill="#527638" />
      {range(7).map((i) => { const y = 618 + i * 38; return <g key={i}><path d={`M-400 ${y}Q-20 ${y - 44} 340 ${y - 4}T1120 ${y - 16}V980H-400z`} fill={["#93b25a", "#86a94f", "#7a9f49", "#6f9543", "#648a3f", "#5b803b", "#527638"][i]} /><path d={`M-400 ${y}Q-20 ${y - 44} 340 ${y - 4}T1120 ${y - 16}`} stroke="#4c6f38" strokeWidth={4} fill="none" opacity=".55" /><path d={`M-400 ${y + 5}Q-20 ${y - 39} 340 ${y + 1}T1120 ${y - 11}`} stroke="#d6dc8c" strokeWidth={2.4} fill="none" opacity=".5" /></g>; })}
      <path d="M560 600Q470 650 560 700Q640 750 520 860H640Q720 740 630 690Q560 650 610 600z" fill="#dfe0a0" opacity=".32" />
      {range(130).map((i) => { const x = R("gx" + i, -200, 940), y = R("gy" + i, 620, 860); return <path key={i} d={`M${x} ${y}l${5 + Math.sin(s * 2 + i) * 1.5} -13`} stroke="#e6e08e" strokeWidth={2.6} strokeLinecap="round" opacity=".65" />; })}
      <Hut x={60} y={596} z={0.72} /><Hut x={420} y={600} z={0.95} /><Hut x={690} y={596} z={0.8} /><Hut x={-130} y={600} z={0.9} />
    </Layer>
    <Layer c={c} d={0.8}><Palm x={650} y={860} z={1.5} s={s} /><Palm x={-20} y={880} z={1.15} s={s + 2} /></Layer>
    <Layer c={c}>
      {range(150).map((i) => { const x = -520 + i * 12 + R("rx" + i, -4, 4), h = R("rh" + i, 34, 74), b = Math.sin(s * 2 + i * 0.4) * 3; return <path key={i} d={`M${x} 872Q${x + 2} ${872 - h * 0.6} ${x + 8 + b} ${872 - h}`} stroke={i % 3 ? "#7d9a48" : "#d8cf84"} strokeWidth={i % 3 ? 3 : 5} fill="none" strokeLinecap="round" />; })}
      <Bamboo y={876} /><Dirt y={870} />
    </Layer>
    <circle cx={640} cy={80} r={900} fill="url(#glow)" opacity=".26" />
  </>
);

/** depan rumah papan; jam dinding menunjukkan h */
export const Room: React.FC<{ c: C; s: number; h: number }> = ({ c, s, h }) => (
  <>
    <Layer c={c} d={0.12}><Sky s={s} /></Layer><Layer c={c} d={0.25}><Mountain x={20} y={620} z={1} f="#5b7f97" hi="#a9c0c4" /></Layer>
    <Layer c={c} d={0.42}><Trees y={600} f="#5d8d72" seed="tb" /><rect x={-400} y={630} width={1500} height={900} fill="#7a9f49" /></Layer>
    <Layer c={c} d={0.8}><Palm x={-10} y={880} z={1.2} s={s} /></Layer>
    <Layer c={c}>
      <rect x={120} y={120} width={1500} height={770} fill="#cdb490" />
      {range(48).map((i) => <path key={i} d={`M${150 + i * 31} 120V790`} stroke="#8a6a4c" strokeWidth={2.4} opacity=".45" />)}
      <rect x={120} y={110} width={1500} height={190} fill="#3a1c22" opacity=".3" /><path d="M820 220L820 460L250 780H120V640z" fill="#fff1c4" opacity=".2" />
      <rect x={120} y={770} width={1500} height={110} fill="#a5694b" />{range(3).map((r) => range(24).map((i) => <rect key={`${r}${i}`} x={122 + i * 64 + (r % 2) * 32} y={773 + r * 36} width={60} height={32} rx={3} fill={["#b27453", "#9c6045", "#a96a4c"][(i + r) % 3]} />))}
      <rect x={96} y={110} width={40} height={780} fill="#a86a3f" stroke={OL} strokeWidth={2.4} /><rect x={118} y={110} width={18} height={780} fill={OL} opacity=".3" />
      <path d="M70 -140H1600V120H10z" fill="#25505a" /><path d="M70 -140H1600V120H10z" fill="url(#down)" />{range(30).map((i) => <path key={i} d={`M${100 + i * 46} -140L${40 + i * 50} 120`} stroke="#163740" strokeWidth={3} opacity=".55" />)}
      <S d={rr(-10, 104, 1700, 36, 12)} f="#b87543" />
      {/* jendela */}
      <g transform="translate(320 420)"><rect x={-86} y={-120} width={172} height={240} fill="#2f6478" stroke="#5a3328" strokeWidth={11} /><path d="M-80 60L70 -114H20L-80 0z" fill="#7fb0b8" opacity=".35" /><path d="M0 -120V120M-86 0H86" stroke="#5a3328" strokeWidth={9} />
        {[-140, 96].map((x) => <g key={x}><rect x={x} y={-126} width={46} height={252} rx={4} fill="#2f7a78" stroke="#1d4a50" strokeWidth={3} />{range(10).map((i) => <path key={i} d={`M${x + 6} ${-110 + i * 25}h34`} stroke="#1d4a50" strokeWidth={4} opacity=".55" />)}</g>)}
        <S d={rr(-150, 126, 302, 22, 9)} f="#c07d48" /></g>
      <g transform="translate(580 340)"><ellipse cx={5} cy={7} rx={62} ry={62} fill="#3a1c22" opacity=".25" /><S d={el(0, 0, 60)} f="#9a5c38" sh="ball" /><circle r={47} fill="#f3e4c6" stroke={OL} strokeWidth={2.5} />{range(12).map((i) => <path key={i} d="M0 -41v7" transform={`rotate(${i * 30})`} stroke="#4a2c33" strokeWidth={i % 3 ? 2 : 4.5} strokeLinecap="round" />)}<path d="M0 5V-23" transform={`rotate(${h * 30})`} stroke="#2a1c26" strokeWidth={6} strokeLinecap="round" /><path d="M0 7V-35" transform={`rotate(${h * 360})`} stroke="#a83d56" strokeWidth={4} strokeLinecap="round" /><circle r={4.5} fill="#2a1c26" /></g>
      <Dirt y={878} /><S d={rr(80, 868, 1500, 26, 10)} f="#b87543" />
      <path d="M100 894H1500V930H60z" fill="#3a1c22" opacity=".16" />
    </Layer>
    <circle cx={640} cy={80} r={900} fill="url(#glow)" opacity=".26" />
  </>
);
export const Vanity: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    <path d="M-120 4L-300 90H-60L130 4z" fill="#3a1c22" opacity=".18" /><ellipse cx={0} cy={4} rx={140} ry={12} fill="url(#shadow)" />
    <S d="M-112 -150h15V0h-15zM97 -150h15V0h-15z" f="#8f5a38" sh="side" /><S d={rr(-126, -176, 252, 48, 6)} f="#b0713f" /><path d="M-116 -166H110M-90 -140H60" stroke="#6d4029" strokeWidth={2} opacity=".5" /><circle cy={-150} r={5} fill="#dba94f" />
    <S d={el(16, -282, 72, 100)} f="#a0623a" /><ellipse cx={16} cy={-282} rx={59} ry={86} fill="#7fb0b8" /><ellipse cx={16} cy={-282} rx={59} ry={86} fill="url(#down)" /><path d="M-18 -246L36 -338M6 -232L58 -316" stroke="#fff" strokeOpacity=".4" strokeWidth={10} strokeLinecap="round" />
    <Bottle x={-86} y={-176} z={0.56} c="#ecc9a4" /><Bottle x={-52} y={-176} z={0.42} c="#c97b86" />
  </g>
);

export const SHADES = ["#fbf3ea", "#f3dcc4", "#e4bd94", "#cb9b70", "#a87450", "#7c5038"];
/** warung makeup kayu */
export const Shop: React.FC<{ c: C; s: number }> = ({ c, s }) => (
  <>
    <Layer c={c} d={0.12}><Sky s={s} /></Layer><Layer c={c} d={0.42}><Trees y={600} f="#5d8d72" seed="tb" /><rect x={-400} y={630} width={1600} height={900} fill="#7a9f49" /></Layer>
    <Layer c={c}>
      <rect x={20} y={250} width={760} height={640} fill="#4a2c2c" />{range(16).map((i) => <path key={i} d={`M${20 + i * 48} 250V890`} stroke="#331c20" strokeWidth={3} />)}
      {[0, 1].map((r) => <g key={r}>{range(10).map((i) => <Bottle key={i} x={74 + i * 76} y={476 + r * 190} z={[0.95, 0.82, 0.9][(i + r) % 3]} c={r ? SHADES[i % 6] : ["#b86f7c", "#d3ab74", "#6fa0a4", "#8f7aa8"][(i * 3) % 4]} />)}<rect x={20} y={300 + r * 190} width={760} height={90} fill="#1d1020" opacity=".25" /><S d={rr(20, 476 + r * 190, 760, 18, 4)} f="#a86a3f" /></g>)}
      <S d={rr(0, 716, 800, 30, 8)} f="#c4854c" /><rect x={20} y={746} width={760} height={140} fill="#9a6138" />{range(17).map((i) => <path key={i} d={`M${20 + i * 46} 748V886`} stroke="#5f3826" strokeWidth={3} opacity=".6" />)}<rect x={20} y={746} width={760} height={34} fill="#2a1420" opacity=".3" />
      {[10, 760].map((x) => <S key={x} d={`M${x} 230h30V890h-30z`} f="#a86a3f" sh="side" />)}
      <path d="M-20 60H820L880 250H-80z" fill="#2c6068" /><path d="M-20 60H820L880 250H-80z" fill="url(#down)" />{range(20).map((i) => <path key={i} d={`M${-10 + i * 43} 60L${-70 + i * 49} 250`} stroke="#183f49" strokeWidth={3.4} opacity=".65" />)}<S d={rr(-90, 240, 980, 26, 10)} f="#b87543" />
      {[210, 560].map((x) => <g key={x} transform={`rotate(${Math.sin(s * 2 + x) * 2} ${x} 262)`}><circle cx={x} cy={322} r={120} fill="url(#glow)" opacity=".5" /><path d={`M${x} 262v42`} stroke="#1e151f" strokeWidth={4} /><path d={`M${x - 24} 322q24 -38 48 0z`} fill="#244a50" /><ellipse cx={x} cy={323} rx={15} ry={6} fill="#ffedae" /></g>)}
      <Dirt y={884} /><path d="M0 884H800L740 950H-80z" fill="#3a1c22" opacity=".2" />
    </Layer>
    <circle cx={640} cy={80} r={900} fill="url(#glow)" opacity=".26" />
  </>
);
/** papan tulis kayu berdiri di tanah lapang */
export const Board: React.FC<{ children?: React.ReactNode }> = ({ children }) => (
  <g>
    <path d="M150 900L-60 1010H420L620 900z" fill="#3a1c22" opacity=".16" />
    <S d="M150 600h22L150 906h-22zM548 600h22L592 906h-22z" f="#8f5a38" sh="side" />
    <S d={rr(70, 300, 580, 400, 10)} f="#a5683c" /><rect x={90} y={320} width={540} height={360} fill="#2c4b45" /><rect x={90} y={320} width={540} height={360} fill="url(#down)" opacity=".7" />
    <path d="M110 640Q260 560 400 600T610 400" stroke="#fff" strokeWidth={44} opacity=".035" fill="none" /><S d={rr(90, 690, 540, 16, 5)} f="#c08048" />
    {children}
  </g>
);

/** meja kayu dari atas (POV) */
export const Table: React.FC = () => (
  <g><rect x={-200} y={-200} width={1120} height={1700} fill="#a4683d" />{range(12).map((i) => <g key={i}><rect x={-200} y={-200 + i * 142} width={1120} height={140} fill={["#a86c40", "#9c6239", "#b07445"][i % 3]} /><path d={`M-200 ${-59 + i * 142}H920`} stroke="#5a3022" strokeWidth={5} opacity=".7" />{range(5).map((j) => <path key={j} d={`M${R(`tx${i}${j}`, -150, 700)} ${-180 + i * 142 + R(`ty${i}${j}`, 5, 110)}q60 ${R(`tq${i}${j}`, -8, 8)} ${R(`tl${i}${j}`, 90, 240)} 0`} stroke="#6d3f28" strokeWidth={2} fill="none" opacity=".45" />)}</g>)}
    <circle cx={400} cy={560} r={620} fill="url(#glow)" opacity=".3" />{range(26).map((i) => <path key={i} d={`M${R("sx" + i, 0, 720)} ${R("sy" + i, 0, 1280)}l${R("sl" + i, -16, 16)} ${R("sm" + i, -8, 8)}`} stroke="#e6c88a" strokeWidth={2} opacity=".6" />)}</g>
);

/** potongan kulit, dibuat lembut */
export const SkinCells: React.FC<{ s: number; top?: number }> = ({ s, top = 560 }) => (
  <g>
    <rect x={-300} y={top} width={1320} height={1200} fill="#a4596a" />
    {range(8).map((r) => range(13).map((i) => {
      const w = 116, x = -330 + i * w + (r % 2) * 58 + R(`cx${r}${i}`, -5, 5), y = top + 3 + r * 82, k = R(`cw${r}${i}`, 0, 8);
      return <g key={`${r}-${i}`}><path d={rr(x + 2, y + 2, w - 5 - k, 77, 34)} fill={["#edbfa6", "#e4ab9a", "#d99790", "#cb8388", "#b97081", "#a55f7a", "#8e5070", "#774466"][r]} /><path d={rr(x + 2, y + 2, w - 5 - k, 77, 34)} fill="url(#pearlbox)" opacity=".75" /><ellipse cx={x + w / 2} cy={y + 40 + Math.sin(s * 2 + i + r) * 2} rx={13} ry={11} fill="#7d3a5c" opacity=".38" /></g>;
    }))}
  </g>
);

/** pantai senja */
export const Beach: React.FC<{ c: C; s: number }> = ({ c, s }) => { const q = Math.sin(s * 1.6); return (
  <>
    <Layer c={c} d={0.12}><rect x={-300} y={-200} width={1320} height={1000} fill="url(#dusk)" /><circle cx={440} cy={360} r={380} fill="url(#glow)" opacity=".6" /><circle cx={440} cy={360} r={62} fill="#f8cf62" /><Cloud x={150 + s * 4} y={150} z={0.9} o={0.25} f="#f3c49a" /><Cloud x={560 + s * 3} y={210} z={0.9} o={0.25} f="#f3c49a" /><Cloud x={500 + s * 3} y={318} z={0.8} o={0.2} f="#ffdca0" /><Birds x={110} y={270} s={s} /></Layer>
    <Layer c={c} d={0.25}><Mountain x={200} y={612} z={0.92} f="#8b6787" hi="#d79b88" /><path d="M-300 612Q-40 540 200 580T700 540T1100 612z" fill="#6a557f" /></Layer>
    <Layer c={c} d={0.42}><rect x={-300} y={600} width={1320} height={420} fill="url(#sea)" /><rect x={-300} y={600} width={1320} height={420} fill="#4a3a68" opacity=".28" />
      {range(60).map((i) => { const y = R("w" + i, 606, 800), near = i < 30; return <path key={i} d={`M${(near ? 440 + R("v" + i, -90, 60) : R("v" + i, -200, 900)) + Math.sin(s * 1.4 + i) * 9} ${y}h${R("u" + i, 12, 50)}`} stroke={near ? "#ffdf94" : "#e9b7a6"} strokeOpacity={near ? 0.65 : 0.25} strokeWidth={3} strokeLinecap="round" />; })}</Layer>
    <Layer c={c} d={0.8}><Palm x={690} y={870} z={1.35} s={s} dusk /></Layer>
    <Layer c={c}>
      <path d={`M-600 ${800 + q * 8}Q-200 ${776 + q * 12} 160 ${804 + q * 8}T760 796T1400 800V1700H-600z`} fill="#f3dccb" opacity=".8" /><path d={`M-600 ${812 + q * 8}Q-200 ${790 + q * 12} 160 ${818 + q * 8}T760 810T1400 814V1700H-600z`} fill="#8d5a48" />
      <path d="M-600 866Q-200 842 160 868T760 858T1400 866V1700H-600z" fill="#cf9c62" /><rect x={-600} y={850} width={2000} height={520} fill="url(#down)" />
      {range(170).map((i) => <path key={i} d={`M${R("a" + i, -300, 1100)} ${R("b" + i, 884, 1380)}l${R("c" + i, 3, 11)} -1`} stroke={i % 3 ? "#8b5a3c" : "#f6d79c"} strokeWidth={R("d" + i, 1.6, 3.6)} strokeLinecap="round" opacity=".5" />)}
      {range(7).map((i) => { const x = [-60, 20, 60, 640, 690, 740, 800][i]; return <path key={i} d={`M${x} 900q-6 -26 -16 -34M${x} 900q0 -30 4 -42M${x} 900q8 -22 20 -28`} stroke="#6d6a3c" strokeWidth={4} fill="none" strokeLinecap="round" />; })}
    </Layer>
  </>
); };
