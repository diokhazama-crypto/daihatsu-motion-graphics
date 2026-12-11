// Indonesian-style houses, each one different: style, roof, materials, facade and props come from `seed`.
import React, { useMemo } from "react";
import * as THREE from "three";
import { P, Flat, V3 } from "./toon";
import { M, std, tex } from "./materials";
import { Wheel } from "./vehicles";

export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const pick = <T,>(seed: number, arr: T[]): T => arr[Math.floor(rnd(seed) * arr.length) % arr.length];
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();

export type HouseStyle = "gable" | "hip" | "flat" | "shed" | "shop";
const WALLS = ["#f3e3c3", "#d9e8d1", "#f2d3c4", "#e2dcef", "#fbeec1", "#cfe3ee", "#f6f1e7", "#e9d2b0", "#d4e6e1", "#f5c9a8"];
const SHOPS = ["WARUNG BU SRI", "TOKO MAKMUR", "AGEN GAS & GALON", "BENGKEL JAYA", "LAUNDRY KILAT", "WARKOP MANG UJANG"];
const FH = 2.9; // floor height

// ------------------------------------------------------------------ facade parts
type WinKind = "bars" | "nako" | "curtain";
const Window: React.FC<{ position: V3; w?: number; h?: number; frame: string; kind: WinKind; seed: number }> = ({ position, w = 0.9, h = 1.0, frame, kind, seed }) => {
  const fm = std(frame, { rough: 0.45, clearcoat: 0.3 });
  const curtain = pick(seed * 5.1, ["#e8c37a", "#c9d9ef", "#e7a3a3", "#bfe0c0", "#f1ece2"]);
  return (
    <group position={position}>
      <P geo={<boxGeometry args={[w + 0.14, h + 0.14, 0.07]} />} mat={fm} />
      <P geo={<boxGeometry args={[w, h, 0.03]} />} mat={M.glass()} position={[0, 0, 0.025]} />
      {kind === "curtain" && (
        <>
          <P geo={<boxGeometry args={[w * 0.42, h * 0.9, 0.01]} />} mat={std(curtain, { map: tex.fabric(curtain) })} position={[-w * 0.27, 0, 0.012]} />
          <P geo={<boxGeometry args={[w * 0.42, h * 0.9, 0.01]} />} mat={std(curtain, { map: tex.fabric(curtain) })} position={[w * 0.27, 0, 0.012]} />
        </>
      )}
      <P geo={<boxGeometry args={[0.04, h, 0.05]} />} mat={fm} position={[0, 0, 0.04]} />
      {kind === "bars" &&
        Array.from({ length: Math.max(3, Math.round(w / 0.17)) }).map((_, i, a) => (
          <P key={i} geo={<cylinderGeometry args={[0.011, 0.011, h, 6]} />} mat={std("#2b2d33", { metal: 0.6, rough: 0.4 })} position={[-w / 2 + ((i + 0.5) * w) / a.length, 0, 0.09]} />
        ))}
      {kind === "bars" && [-h / 2 + 0.1, h / 2 - 0.1].map((y) => <P key={y} geo={<boxGeometry args={[w, 0.02, 0.02]} />} mat={std("#2b2d33", { metal: 0.6 })} position={[0, y, 0.09]} />)}
      {kind === "nako" &&
        Array.from({ length: Math.round(h / 0.11) }).map((_, i) => (
          <P key={i} geo={<boxGeometry args={[w - 0.06, 0.1, 0.008]} />} mat={M.glass()} position={[0, -h / 2 + 0.06 + i * 0.11, 0.06]} rotation={[-0.35, 0, 0]} />
        ))}
      <P geo={<boxGeometry args={[w + 0.3, 0.06, 0.2]} />} mat={std(shade(frame, 0.92), { rough: 0.6 })} position={[0, -h / 2 - 0.1, 0.08]} />
    </group>
  );
};

const Door: React.FC<{ position: V3; color: string; double?: boolean }> = ({ position, color, double }) => {
  const w = double ? 1.5 : 0.92;
  const wood = color === "wood";
  const leaf = wood ? std("#ffffff", { rough: 0.5, map: tex.wood() }) : std(color, { rough: 0.4, clearcoat: 0.6 });
  const panel = wood ? std("#8a5a35", { rough: 0.45, map: tex.wood() }) : std(shade(color, 0.82), { rough: 0.4, clearcoat: 0.6 });
  return (
    <group position={position}>
      <P geo={<boxGeometry args={[w + 0.16, 2.18, 0.08]} />} mat={std("#f4f1ea", { rough: 0.5 })} position={[0, 1.09, 0]} />
      {(double ? [-w / 4, w / 4] : [0]).map((x, i) => (
        <group key={i} position={[x, 0, 0]}>
          <P geo={<boxGeometry args={[double ? w / 2 - 0.03 : w, 2.04, 0.06]} />} mat={leaf} position={[0, 1.04, 0.03]} />
          {[0.55, 1.45].map((y) => (
            <P key={y} geo={<boxGeometry args={[(double ? w / 2 : w) * 0.72, 0.62, 0.02]} />} mat={panel} position={[0, y, 0.07]} />
          ))}
          <P geo={<sphereGeometry args={[0.035, 10, 8]} />} mat={M.chrome()} position={[double ? (i ? -0.25 : 0.25) : 0.36, 1.02, 0.1]} />
        </group>
      ))}
      <P geo={<boxGeometry args={[w + 0.5, 0.16, 0.55]} />} mat={std("#ffffff", { map: tex.tile("#d8d2c4", [2, 1]) })} position={[0, 0.08, 0.27]} />
    </group>
  );
};

const Railing: React.FC<{ len: number; h?: number; position: V3; rotY?: number; color?: string }> = ({ len, h = 0.9, position, rotY = 0, color = "#2b2d33" }) => {
  const m = std(color, { metal: 0.6, rough: 0.35 });
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      <P geo={<boxGeometry args={[len, 0.05, 0.06]} />} mat={m} position={[0, h, 0]} />
      <P geo={<boxGeometry args={[len, 0.03, 0.03]} />} mat={m} position={[0, 0.12, 0]} />
      {Array.from({ length: Math.round(len / 0.14) }).map((_, i, a) => (
        <P key={i} geo={<cylinderGeometry args={[0.012, 0.012, h - 0.1, 5]} />} mat={m} position={[-len / 2 + ((i + 0.5) * len) / a.length, (h + 0.1) / 2, 0]} />
      ))}
    </group>
  );
};

/** Low wall + pillars + iron bars + gate, along x, centred. */
export const Fence: React.FC<{ len: number; position: V3; seed: number }> = ({ len, position, seed }) => {
  const wall = std("#ffffff", { rough: 0.9, map: tex.plaster(pick(seed * 4.3, WALLS), [2, 1]) });
  const bar = pick(seed * 6.1, ["#2b2d33", "#2e6f5e", "#3b5b8c", "#7a2f2a"]);
  const gateX = (rnd(seed * 8.3) - 0.5) * (len - 3);
  const segs = [
    [-len / 2, gateX - 1.1],
    [gateX + 1.1, len / 2],
  ];
  return (
    <group position={position}>
      {segs.map(([a, b], i) => (
        <group key={i} position={[(a + b) / 2, 0, 0]}>
          <P geo={<boxGeometry args={[b - a, 0.55, 0.2]} />} mat={wall} position={[0, 0.275, 0]} outline={0.01} />
          <P geo={<boxGeometry args={[b - a + 0.04, 0.06, 0.26]} />} mat={std("#d8d2c4")} position={[0, 0.58, 0]} />
          <Railing len={b - a} h={0.75} position={[0, 0.6, 0]} color={bar} />
        </group>
      ))}
      {[-len / 2, gateX - 1.1, gateX + 1.1, len / 2].map((x) => (
        <P key={x} geo={<boxGeometry args={[0.3, 1.5, 0.3]} />} mat={wall} position={[x, 0.75, 0]} outline={0.02} />
      ))}
      {/* sliding gate, half open */}
      <Railing len={1.1} h={1.25} position={[gateX - 0.5, 0.05, 0.12]} color={bar} />
    </group>
  );
};

const Clothesline: React.FC<{ position: V3; len: number; seed: number }> = ({ position, len, seed }) => (
  <group position={position}>
    {[-len / 2, len / 2].map((x) => (
      <P key={x} geo={<cylinderGeometry args={[0.025, 0.025, 1.8, 6]} />} mat={std("#8d9298", { metal: 0.6 })} position={[x, 0.9, 0]} />
    ))}
    <P geo={<cylinderGeometry args={[0.006, 0.006, len, 4]} />} mat={std("#ddd")} position={[0, 1.78, 0]} rotation={[0, 0, Math.PI / 2]} />
    {Array.from({ length: Math.floor(len / 0.45) }).map((_, i) => {
      const w = 0.28 + rnd(seed + i) * 0.15;
      const h = 0.35 + rnd(seed * 2 + i) * 0.3;
      return <P key={i} geo={<boxGeometry args={[w, h, 0.015]} />} mat={std("#ffffff", { map: tex.clothes(seed + i), rough: 0.9 })} position={[-len / 2 + 0.3 + i * 0.45, 1.78 - h / 2, 0]} rotation={[0, 0, (rnd(i + seed) - 0.5) * 0.15]} />;
    })}
  </group>
);

export const Motorbike: React.FC<{ position: V3; rotY?: number; color?: string }> = ({ position, rotY = 0, color = "#c0392b" }) => {
  const paint = M.paint(color);
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      <Wheel position={[0.62, 0.28, 0]} r={0.28} width={0.09} rim="#2b2d33" />
      <Wheel position={[-0.62, 0.28, 0]} r={0.28} width={0.1} rim="#2b2d33" />
      <P geo={<boxGeometry args={[0.9, 0.12, 0.2]} />} mat={M.plastic("#1f2024")} position={[0, 0.42, 0]} rotation={[0, 0, -0.1]} />
      <P geo={<capsuleGeometry args={[0.15, 0.55, 6, 12]} />} mat={paint} position={[-0.15, 0.62, 0]} rotation={[0, 0, Math.PI / 2 + 0.08]} outline={0.03} />
      <P geo={<capsuleGeometry args={[0.1, 0.5, 4, 10]} />} mat={std("#1c1c1f", { rough: 0.6 })} position={[-0.2, 0.8, 0]} rotation={[0, 0, Math.PI / 2]} />
      <P geo={<boxGeometry args={[0.12, 0.6, 0.26]} />} mat={paint} position={[0.45, 0.65, 0]} rotation={[0, 0, -0.35]} outline={0.03} />
      <P geo={<cylinderGeometry args={[0.025, 0.025, 0.7, 8]} />} mat={M.chrome()} position={[0.58, 0.55, 0]} rotation={[0, 0, -0.35]} />
      <P geo={<cylinderGeometry args={[0.018, 0.018, 0.62, 8]} />} mat={M.plastic("#111")} position={[0.66, 1.02, 0]} rotation={[Math.PI / 2, 0, 0]} />
      <P geo={<sphereGeometry args={[0.08, 14, 10]} />} mat={M.light()} position={[0.76, 0.9, 0]} scale={[0.6, 1, 1]} />
      {[-1, 1].map((s) => (
        <P key={s} geo={<cylinderGeometry args={[0.01, 0.01, 0.25, 4]} />} mat={M.chrome()} position={[0.64, 1.14, s * 0.24]} />
      ))}
      <P geo={<cylinderGeometry args={[0.045, 0.035, 0.6, 10]} />} mat={M.chrome()} position={[-0.4, 0.35, 0.14]} rotation={[0, 0, Math.PI / 2 - 0.15]} />
      <P geo={<boxGeometry args={[0.2, 0.12, 0.02]} />} mat={std("#ffffff", { map: tex.plate("B 4521") })} position={[-0.78, 0.6, 0]} rotation={[0, -Math.PI / 2, 0]} />
    </group>
  );
};

const GasRack: React.FC<{ position: V3 }> = ({ position }) => (
  <group position={position}>
    {Array.from({ length: 6 }).map((_, i) => (
      <group key={i} position={[(i % 3) * 0.32 - 0.32, 0, Math.floor(i / 3) * 0.32]}>
        <P geo={<capsuleGeometry args={[0.13, 0.22, 6, 14]} />} mat={std("#3fa34d", { rough: 0.35, clearcoat: 0.8 })} position={[0, 0.28, 0]} outline={0.03} />
        <P geo={<cylinderGeometry args={[0.05, 0.05, 0.08, 10]} />} mat={M.chrome()} position={[0, 0.53, 0]} />
      </group>
    ))}
  </group>
);

// ------------------------------------------------------------------ house
export const House: React.FC<{
  position: V3;
  w?: number;
  d?: number;
  h?: number; // ignored for most styles (floors decide), kept for compatibility
  color?: string;
  rotY?: number;
  seed?: number;
  style?: HouseStyle;
  floors?: 1 | 2;
  yard?: number; // free depth in front (m): enables terrace / fence / props
  sign?: string;
}> = ({ position, w = 5, d = 5, color, rotY = 0, seed = 1, style, floors, yard = 0, sign }) => {
  const st: HouseStyle = style ?? (() => {
    const r = rnd(seed * 1.7);
    return r < 0.28 ? "gable" : r < 0.48 ? "hip" : r < 0.72 ? "flat" : r < 0.86 ? "shed" : "shop";
  })();
  const F = floors ?? (st === "flat" ? (rnd(seed * 2.9) > 0.35 ? 2 : 1) : st === "gable" && rnd(seed * 3.3) > 0.7 ? 2 : 1);
  const H = F * FH;
  const wallCol = color ?? pick(seed * 1.3, WALLS);
  const wall = std("#ffffff", { rough: 0.92, map: tex.plaster(wallCol, [Math.max(1, Math.round(w / 3)), 1]) });
  const trim = std(shade(wallCol, 0.7), { rough: 0.8 });
  const rr = rnd(seed * 2.3);
  const roofKind = rr < 0.45 ? "clay" : rr < 0.7 ? "concrete" : "metal";
  const metalCol = pick(seed * 7.7, ["#4f7f9e", "#9b3b2f", "#5d7f4a", "#8d9298"]);
  const roofMat = (rep: [number, number]) =>
    std("#ffffff", {
      rough: roofKind === "metal" ? 0.45 : 0.7,
      metal: roofKind === "metal" ? 0.4 : 0,
      map: roofKind === "clay" ? tex.roof(rep) : roofKind === "concrete" ? tex.concreteRoof(rep) : tex.metalRoof(metalCol, [rep[0] * 2, 1]),
    });
  const rw = rnd(seed * 3.7);
  const wainscot = rw < 0.3 ? null : rw < 0.55 ? std("#ffffff", { map: tex.stone([Math.round(w), 1]) }) : rw < 0.75 ? std("#ffffff", { map: tex.brick([Math.round(w), 1]) }) : std("#ffffff", { map: tex.tile(pick(seed * 9.1, ["#eef0f0", "#cfe0e8", "#efe2cf"]), [Math.round(w * 2), 2]) });
  const frame = pick(seed * 4.1, ["#f4f1ea", "#6b4526", "#2c2c2c", "#f3e6c8"]);
  const winKind = pick(seed * 5.3, ["bars", "nako", "curtain", "bars"] as WinKind[]);
  const doorCol = pick(seed * 6.7, ["wood", "#2e6f5e", "#3b5b8c", "#7a2f2a", "#f4f1ea", "wood"]);
  const shopSign = sign ?? pick(seed * 8.9, SHOPS);
  const front = d / 2;

  // facade layout (ground floor)
  const doorX = st === "shop" ? -w / 2 + 0.9 : Math.max(-w / 2 + 0.8, Math.min(w / 2 - 0.8, (rnd(seed * 11.1) - 0.5) * (w - 2.2)));
  const winXs: number[] = [];
  if (st !== "shop") {
    if (doorX + 0.6 < w / 2 - 1.0) winXs.push((doorX + 0.6 + w / 2) / 2);
    if (doorX - 0.6 > -w / 2 + 1.0) winXs.push((doorX - 0.6 - w / 2) / 2);
  }
  const double = st !== "shop" && w > 5.5 && rnd(seed * 12.7) > 0.5;

  // gable prism (ridge along x)
  const hr = Math.min(1.7, d * 0.3);
  const prism = useMemo(() => {
    const sh = new THREE.Shape();
    if (st === "shed") {
      sh.moveTo(-d / 2, 0);
      sh.lineTo(d / 2, 0);
      sh.lineTo(-d / 2, hr * 0.6);
    } else {
      sh.moveTo(-d / 2, 0);
      sh.lineTo(d / 2, 0);
      sh.lineTo(0, hr);
    }
    sh.closePath();
    const g = new THREE.ExtrudeGeometry(sh, { depth: w, bevelEnabled: false });
    g.translate(0, 0, -w / 2);
    g.rotateY(Math.PI / 2);
    // fix: rotateY maps shape x -> -z; we want shape x -> +z (front low for shed)
    g.scale(1, 1, -1);
    return g;
  }, [w, d, hr, st]);
  const a = Math.atan(hr / (d / 2));
  const L = Math.sqrt((d / 2) ** 2 + hr ** 2) + 0.5;

  return (
    <group position={position} rotation={[0, rotY, 0]}>
      {/* walls per floor, trim band between floors */}
      <P geo={<boxGeometry args={[w, H, d]} />} mat={wall} position={[0, H / 2, 0]} outline={0.004} />
      {F === 2 && <P geo={<boxGeometry args={[w + 0.12, 0.18, d + 0.12]} />} mat={trim} position={[0, FH, 0]} />}
      {wainscot ? (
        <P geo={<boxGeometry args={[w + 0.04, 0.95, d + 0.04]} />} mat={wainscot} position={[0, 0.475, 0]} />
      ) : (
        <P geo={<boxGeometry args={[w + 0.04, 0.35, d + 0.04]} />} mat={trim} position={[0, 0.175, 0]} />
      )}

      {/* ---------- roof ---------- */}
      {(st === "gable" || st === "shed") && (
        <group>
          <mesh geometry={prism} material={wall} position={[0, H, 0]} castShadow receiveShadow />
          {st === "gable" ? (
            <>
              {[-1, 1].map((s) => (
                <P key={s} geo={<boxGeometry args={[w + 0.6, 0.1, L]} />} mat={roofMat([Math.max(2, Math.round(w / 1.1)), Math.max(2, Math.round(L / 0.9))])} position={[0, H + hr / 2 + 0.07, (s * d) / 4 + s * 0.13]} rotation={[s * a, 0, 0]} outline={0.006} />
              ))}
              <P geo={<cylinderGeometry args={[0.1, 0.1, w + 0.6, 10]} />} mat={roofKind === "metal" ? std(metalCol, { metal: 0.4, rough: 0.4 }) : std("#7d3424", { rough: 0.6 })} position={[0, H + hr + 0.1, 0]} rotation={[0, 0, Math.PI / 2]} />
              {[-1, 1].map((s) => (
                <P key={"fb" + s} geo={<boxGeometry args={[0.06, 0.18, L]} />} mat={trim} position={[s * (w / 2 + 0.3), H + hr / 2 + 0.02, (s * 0 + 1) * 0]} rotation={[a, 0, 0]} />
              ))}
            </>
          ) : (
            <P geo={<boxGeometry args={[w + 0.6, 0.1, Math.sqrt(d * d + (hr * 0.6) ** 2) + 0.7]} />} mat={roofMat([Math.round(w / 1.1), 4])} position={[0, H + hr * 0.3 + 0.07, 0.15]} rotation={[Math.atan((hr * 0.6) / d), 0, 0]} outline={0.006} />
          )}
        </group>
      )}
      {st === "hip" && (
        <group position={[0, H, 0]}>
          <mesh position={[0, hr / 2, 0]} rotation={[0, Math.PI / 4, 0]} scale={[((w / 2 + 0.35) * Math.SQRT2), 1, ((d / 2 + 0.35) * Math.SQRT2)]} material={roofMat([4, 4])} castShadow receiveShadow>
            <coneGeometry args={[1, hr, 4, 1]} />
          </mesh>
          <P geo={<boxGeometry args={[w + 0.75, 0.16, d + 0.75]} />} mat={trim} position={[0, 0.05, 0]} />
        </group>
      )}
      {(st === "flat" || st === "shop") && (
        <group position={[0, H, 0]}>
          <P geo={<boxGeometry args={[w + 0.3, 0.22, d + 0.3]} />} mat={std("#ffffff", { rough: 0.9, map: tex.plaster("#d9d6cf", [2, 1]) })} position={[0, 0.11, 0]} outline={0.006} />
          {/* parapet: roster blocks in front, plain elsewhere */}
          <P geo={<boxGeometry args={[w + 0.3, 0.9, 0.15]} />} mat={std("#ffffff", { map: tex.roster() })} position={[0, 0.67, d / 2 + 0.07]} />
          {[-1, 1].map((s) => (
            <P key={s} geo={<boxGeometry args={[0.15, 0.9, d + 0.3]} />} mat={wall} position={[s * (w / 2 + 0.07), 0.67, 0]} />
          ))}
          <P geo={<boxGeometry args={[w + 0.3, 0.9, 0.15]} />} mat={wall} position={[0, 0.67, -d / 2 - 0.07]} />
          {rnd(seed * 13.3) > 0.4 && (
            <group position={[w / 4, 0.22, -d / 4]}>
              <P geo={<cylinderGeometry args={[0.5, 0.5, 1.0, 22]} />} mat={std(pick(seed * 3.1, ["#e9a72b", "#2f7fd1", "#3fa34d"]), { rough: 0.4, clearcoat: 0.6 })} position={[0, 1.15, 0]} outline={0.02} />
              <P geo={<boxGeometry args={[1, 0.65, 1]} />} mat={std("#7d8087", { metal: 0.6, rough: 0.5 })} position={[0, 0.32, 0]} />
            </group>
          )}
          {rnd(seed * 14.1) > 0.55 && <Clothesline position={[-w / 4, 0.22, 0]} len={Math.min(2.4, w * 0.45)} seed={seed} />}
        </group>
      )}
      {/* satellite dish */}
      {rnd(seed * 15.7) > 0.78 && (
        <group position={[-w / 2 + 0.5, H + (st === "flat" || st === "shop" ? 0.3 : 0.2), d / 2 - 0.3]} rotation={[0.5, 0.6, 0]}>
          <P geo={<sphereGeometry args={[0.35, 20, 8, 0, Math.PI * 2, 0, 0.6]} />} mat={std("#e9eaec", { rough: 0.4 })} rotation={[-Math.PI / 2, 0, 0]} outline={0.02} />
          <P geo={<cylinderGeometry args={[0.02, 0.02, 0.4, 6]} />} mat={std("#555")} position={[0, 0, 0.2]} rotation={[Math.PI / 2, 0, 0]} />
        </group>
      )}

      {/* ---------- gutter + downpipe ---------- */}
      {st !== "flat" && st !== "shop" && <P geo={<boxGeometry args={[w + 0.6, 0.1, 0.12]} />} mat={std("#eaeaea", { rough: 0.4 })} position={[0, H - 0.02, front + 0.5]} />}
      <P geo={<cylinderGeometry args={[0.045, 0.045, H, 8]} />} mat={std("#d9d9d9", { rough: 0.4 })} position={[w / 2 - 0.12, H / 2, front + 0.08]} />

      {/* ---------- ground floor facade ---------- */}
      {st === "shop" ? (
        <group position={[0, 0, front]}>
          <Door position={[doorX, 0, 0.01]} color={doorCol} />
          <group position={[0.6, 0, 0.02]}>
            {/* shop opening with half-raised rolling door */}
            <P geo={<boxGeometry args={[w - 2.4, 2.4, 0.05]} />} mat={std("#2a2622", { rough: 0.9 })} position={[0, 1.2, 0]} />
            <P geo={<boxGeometry args={[w - 2.4, 0.9, 0.08]} />} mat={std("#ffffff", { metal: 0.6, rough: 0.35, map: tex.shutter() })} position={[0, 2.0, 0.04]} />
            {/* shelves with goods */}
            {[0.7, 1.25].map((y) => (
              <group key={y}>
                <P geo={<boxGeometry args={[w - 2.6, 0.04, 0.4]} />} mat={std("#8a5a35", { map: tex.wood() })} position={[0, y, 0.2]} />
                {Array.from({ length: Math.floor((w - 2.8) / 0.22) }).map((_, i) => (
                  <P key={i} geo={<boxGeometry args={[0.16, 0.22 + rnd(i + y) * 0.12, 0.16]} />} mat={std(pick(i * 3.3 + y * 7, ["#e8433a", "#f2c230", "#2f8be0", "#3cb34a", "#ffffff", "#ff8a3a"]), { rough: 0.5 })} position={[-(w - 2.8) / 2 + 0.11 + i * 0.22, y + 0.14, 0.2]} />
                ))}
              </group>
            ))}
            {/* striped awning */}
            <P geo={<boxGeometry args={[w - 2.0, 0.04, 1.1]} />} mat={std("#ffffff", { map: tex.stripes(pick(seed * 2.2, ["#e8433a", "#2f8be0", "#3cb34a"]), "#f6f1e7") })} position={[0, 2.62, 0.5]} rotation={[0.28, 0, 0]} outline={0.02} />
            {shopSign.includes("GAS") ? <GasRack position={[-(w - 2.4) / 2 + 0.6, 0, 0.6]} /> : null}
          </group>
          <mesh position={[0, 2.95, 0.1]}>
            <boxGeometry args={[w - 0.3, 0.6, 0.08]} />
            <meshStandardMaterial map={tex.sign(shopSign, pick(seed * 3.9, ["#c0392b", "#1f6fd1", "#2e8b57", "#d35400"]))} roughness={0.4} />
          </mesh>
        </group>
      ) : (
        <group position={[0, 0, front]}>
          <Door position={[doorX, 0, 0.01]} color={doorCol} double={double} />
          {winXs.map((x, i) => (
            <Window key={i} position={[x, 1.55, 0.03]} w={Math.min(1.4, (w - 2) / 2.2)} h={1.05} frame={frame} kind={winKind} seed={seed + i} />
          ))}
          {/* roster vents above door & windows */}
          {rnd(seed * 16.3) > 0.35 &&
            [doorX, ...winXs].map((x, i) => (
              <P key={"r" + i} geo={<boxGeometry args={[0.9, 0.22, 0.04]} />} mat={std("#ffffff", { map: tex.roster() })} position={[x, 2.42, 0.03]} />
            ))}
          {/* wall lamp + kWh meter + house number */}
          <P geo={<boxGeometry args={[0.1, 0.18, 0.1]} />} mat={std("#2b2d33", { metal: 0.5 })} position={[doorX + 0.75, 2.2, 0.06]} />
          <P geo={<sphereGeometry args={[0.07, 12, 8]} />} mat={M.light("#fff3c4")} position={[doorX + 0.75, 2.08, 0.1]} />
          <group position={[doorX - 0.85, 1.65, 0.06]}>
            <P geo={<boxGeometry args={[0.26, 0.36, 0.1]} />} mat={std("#e7e7e2", { rough: 0.4 })} outline={0.04} />
            <Flat geo={<planeGeometry args={[0.14, 0.1]} />} color="#9fc4d8" position={[0, 0.06, 0.052]} />
          </group>
          <mesh position={[doorX + 0.75, 1.75, 0.04]}>
            <planeGeometry args={[0.24, 0.24]} />
            <meshStandardMaterial map={tex.logo(String(1 + (seed % 37)), "#1f4f8f")} roughness={0.4} />
          </mesh>
          {/* AC outdoor unit */}
          {rnd(seed * 17.9) > 0.5 && (
            <group position={[w / 2 - 0.75, 2.55, 0.22]}>
              <P geo={<boxGeometry args={[0.8, 0.5, 0.3]} />} mat={std("#f0f0ee", { rough: 0.35 })} outline={0.02} />
              <Flat geo={<circleGeometry args={[0.17, 20]} />} color="#55585e" position={[0.15, 0, 0.152]} />
              {Array.from({ length: 4 }).map((_, i) => (
                <Flat key={i} geo={<planeGeometry args={[0.34, 0.012]} />} color="#33363b" position={[0.15, -0.12 + i * 0.08, 0.155]} />
              ))}
            </group>
          )}
          {/* bird cage */}
          {rnd(seed * 18.7) > 0.72 && (
            <group position={[winXs[0] ?? doorX + 1, 2.3, 0.45]}>
              <P geo={<cylinderGeometry args={[0.16, 0.16, 0.32, 12, 1, true]} />} mat={std("#c9a46a", { rough: 0.5 })} />
              <P geo={<sphereGeometry args={[0.16, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2]} />} mat={std("#c9a46a")} position={[0, 0.16, 0]} />
              <P geo={<sphereGeometry args={[0.05, 10, 8]} />} mat={std("#f2c230")} position={[0, -0.02, 0]} />
            </group>
          )}
          {/* potted plants */}
          {Array.from({ length: Math.floor(rnd(seed * 19.3) * 3) }).map((_, i) => {
            const x = doorX + (i % 2 ? 1 : -1) * (0.85 + Math.floor(i / 2) * 0.45);
            if (Math.abs(x) > w / 2 - 0.2) return null;
            return (
              <group key={"p" + i} position={[x, 0, 0.3]}>
                <P geo={<cylinderGeometry args={[0.16, 0.12, 0.28, 14]} />} mat={std(pick(seed + i, ["#b5653b", "#3a3d44", "#e8e3d9"]), { rough: 0.7 })} position={[0, 0.14, 0]} outline={0.04} />
                {i % 2 ? (
                  <P geo={<icosahedronGeometry args={[0.26, 1]} />} mat={std("#3f9a3c", { map: tex.leaves(seed + i) })} position={[0, 0.45, 0]} outline={0.04} />
                ) : (
                  Array.from({ length: 5 }).map((_, k) => (
                    <P key={k} geo={<coneGeometry args={[0.05, 0.55, 5]} />} mat={std("#2f8a3a", { map: tex.leaves(k) })} position={[Math.cos(k * 1.3) * 0.05, 0.5, Math.sin(k * 1.3) * 0.05]} rotation={[Math.cos(k * 1.3) * 0.35, 0, Math.sin(k * 1.3) * 0.35]} />
                  ))
                )}
              </group>
            );
          })}
        </group>
      )}

      {/* ---------- upper floor ---------- */}
      {F === 2 && (
        <group position={[0, FH, front]}>
          {rnd(seed * 20.9) > 0.45 ? (
            <group>
              {/* balcony with door + railing */}
              <P geo={<boxGeometry args={[w * 0.6, 0.14, 1.0]} />} mat={std("#ffffff", { map: tex.tile("#e6e1d6", [3, 1]) })} position={[-w * 0.1, 0.07, 0.5]} outline={0.01} />
              <Railing len={w * 0.6} position={[-w * 0.1, 0.14, 0.98]} color={pick(seed * 9.9, ["#2b2d33", "#f4f1ea", "#3b5b8c"])} />
              <Door position={[-w * 0.1, 0.05, 0.01]} color={doorCol} />
              <Window position={[w / 2 - 0.85, 1.5, 0.03]} w={0.9} h={1.0} frame={frame} kind={winKind} seed={seed + 7} />
              {rnd(seed * 21.7) > 0.5 && <Clothesline position={[-w * 0.1, 0.14, 0.55]} len={Math.min(2.2, w * 0.5)} seed={seed * 3} />}
            </group>
          ) : (
            [-w / 4, w / 4].map((x, i) => <Window key={i} position={[x, 1.5, 0.03]} w={Math.min(1.3, w / 3)} h={1.05} frame={frame} kind={winKind} seed={seed + 3 + i} />)
          )}
        </group>
      )}

      {/* ---------- yard: terrace, fence, motorbike ---------- */}
      {yard > 1.5 && st !== "shop" && rnd(seed * 22.3) > 0.4 && (
        <group position={[doorX, 0, front]}>
          <P geo={<boxGeometry args={[2.6, 0.18, 1.6]} />} mat={std("#ffffff", { map: tex.tile("#d8d2c4", [3, 2]) })} position={[0, 0.09, 0.8]} />
          {[-1.15, 1.15].map((x) => (
            <P key={x} geo={<boxGeometry args={[0.2, 2.45, 0.2]} />} mat={std("#ffffff", { map: tex.plaster(wallCol) })} position={[x, 1.3, 1.45]} outline={0.02} />
          ))}
          <P geo={<boxGeometry args={[2.9, 0.12, 1.9]} />} mat={roofMat([3, 2])} position={[0, 2.6, 0.85]} rotation={[0.12, 0, 0]} outline={0.01} />
          {rnd(seed * 23.1) > 0.5 && (
            <group position={[0.75, 0.18, 0.9]}>
              <P geo={<boxGeometry args={[0.45, 0.05, 0.45]} />} mat={std("#e8433a", { rough: 0.4 })} position={[0, 0.42, 0]} />
              <P geo={<boxGeometry args={[0.45, 0.45, 0.05]} />} mat={std("#e8433a", { rough: 0.4 })} position={[0, 0.65, -0.2]} />
              {[-0.18, 0.18].map((x) => [-0.18, 0.18].map((z) => <P key={x + "" + z} geo={<cylinderGeometry args={[0.02, 0.02, 0.42, 5]} />} mat={std("#e8433a")} position={[x, 0.21, z]} />))}
            </group>
          )}
        </group>
      )}
      {yard > 2.5 && rnd(seed * 24.7) > 0.35 && <Fence len={w} position={[0, 0, front + yard - 0.3]} seed={seed} />}
      {yard > 2.5 && rnd(seed * 25.3) > 0.5 && <Motorbike position={[w / 2 - 1.0, 0, front + 1.2]} rotY={0.3 + rnd(seed) * 0.4} color={pick(seed * 26.1, ["#c0392b", "#1f1f22", "#2f62b8", "#f4f4f2"])} />}
    </group>
  );
};
