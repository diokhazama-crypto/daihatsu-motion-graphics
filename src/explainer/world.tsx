// Detailed environment: houses, trees, poles & wires, roads, sets.
import React, { useMemo } from "react";
import * as THREE from "three";
import { P, Flat, V3 } from "./toon";
import { M, std, tex } from "./materials";

const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

// ------------------------------------------------------------------ vegetation
export const Tree: React.FC<{ position: V3; s?: number; seed?: number; kind?: "round" | "pine" }> = ({ position, s = 1, seed = 1, kind }) => {
  const k = kind ?? (rnd(seed) > 0.45 ? "round" : "pine");
  const bark = std("#6b4526", { rough: 0.9, map: tex.bark() });
  if (k === "pine")
    return (
      <group position={position} scale={s}>
        <P geo={<cylinderGeometry args={[0.12, 0.2, 1.2, 8]} />} mat={bark} position={[0, 0.6, 0]} />
        {[0, 1, 2, 3].map((i) => (
          <P key={i} geo={<coneGeometry args={[1.35 - i * 0.28, 1.5, 9]} />} mat={std("#2f7d34", { rough: 0.8, map: tex.leaves(i + seed) })} position={[0, 1.4 + i * 0.75, 0]} rotation={[0, i * 0.7, 0]} outline={0.02} />
        ))}
      </group>
    );
  const blobs: [number, number, number, number][] = [
    [0, 2.6, 0, 1.1],
    [0.75, 2.25, 0.2, 0.8],
    [-0.7, 2.3, -0.1, 0.85],
    [0.2, 3.25, -0.2, 0.8],
    [-0.25, 2.2, 0.7, 0.7],
    [0.3, 2.3, -0.75, 0.7],
  ];
  return (
    <group position={position} scale={s} rotation={[0, seed, 0]}>
      <P geo={<cylinderGeometry args={[0.13, 0.22, 2.2, 8]} />} mat={bark} position={[0, 1.1, 0]} outline={0.03} />
      <P geo={<cylinderGeometry args={[0.05, 0.09, 0.9, 6]} />} mat={bark} position={[0.3, 1.9, 0]} rotation={[0, 0, -0.7]} />
      {blobs.map(([x, y, z, r], i) => (
        <P key={i} geo={<icosahedronGeometry args={[r, 2]} />} mat={std("#3f9a3c", { rough: 0.85, map: tex.leaves(i + seed) })} position={[x, y, z]} outline={0.025} />
      ))}
    </group>
  );
};

export const Bush: React.FC<{ position: V3; s?: number; seed?: number; flowers?: string }> = ({ position, s = 1, seed = 3, flowers }) => (
  <group position={position} scale={s}>
    {[
      [0, 0.35, 0, 0.5],
      [0.45, 0.3, 0.1, 0.38],
      [-0.42, 0.28, -0.05, 0.4],
      [0.05, 0.3, 0.38, 0.35],
    ].map(([x, y, z, r], i) => (
      <P key={i} geo={<icosahedronGeometry args={[r, 2]} />} mat={std("#3f9a3c", { rough: 0.85, map: tex.leaves(i + seed) })} position={[x, y, z]} outline={0.03} />
    ))}
    {flowers &&
      Array.from({ length: 9 }).map((_, i) => {
        const a = rnd(seed * 10 + i) * Math.PI * 2;
        const r = 0.35 + rnd(seed * 20 + i) * 0.15;
        return <P key={"f" + i} geo={<sphereGeometry args={[0.06, 8, 6]} />} mat={std(flowers, { rough: 0.5 })} position={[Math.cos(a) * r, 0.45 + rnd(i) * 0.25, Math.sin(a) * r]} />;
      })}
  </group>
);

export const Cloud: React.FC<{ position: V3; s?: number }> = ({ position, s = 1 }) => (
  <group position={position} scale={s}>
    {[
      [0, 0, 0, 1],
      [1.15, -0.25, 0.1, 0.8],
      [-1.15, -0.3, 0, 0.75],
      [0.5, 0.5, -0.1, 0.75],
      [-0.5, 0.35, 0.2, 0.65],
    ].map(([x, y, z, r], i) => (
      <mesh key={i} position={[x, y, z]}>
        <sphereGeometry args={[r, 20, 14]} />
        <meshStandardMaterial color="#ffffff" emissive="#dfe9ff" emissiveIntensity={0.3} roughness={1} />
      </mesh>
    ))}
  </group>
);

export { House, Fence, Motorbike } from "./houses";
import { House, Motorbike } from "./houses";

// ------------------------------------------------------------------ street furniture
export const Pole: React.FC<{ position: V3; h?: number }> = ({ position, h = 7 }) => (
  <group position={position}>
    <P geo={<cylinderGeometry args={[0.09, 0.14, h, 10]} />} mat={std("#a9abaf", { rough: 0.8 })} position={[0, h / 2, 0]} outline={0.03} />
    <P geo={<boxGeometry args={[0.1, 0.1, 1.6]} />} mat={std("#55585e", { metal: 0.5 })} position={[0, h - 0.4, 0]} />
    {[-0.6, 0, 0.6].map((z) => (
      <P key={z} geo={<cylinderGeometry args={[0.04, 0.05, 0.12, 8]} />} mat={std("#f2f2f2")} position={[0, h - 0.3, z]} />
    ))}
    <P geo={<cylinderGeometry args={[0.18, 0.18, 0.45, 12]} />} mat={std("#7d8087", { metal: 0.4 })} position={[0.2, h - 1.2, 0]} />
  </group>
);

export const Wire: React.FC<{ from: V3; to: V3; sag?: number }> = ({ from, to, sag = 0.6 }) => {
  const geo = useMemo(() => {
    const a = new THREE.Vector3(...from), b = new THREE.Vector3(...to);
    const pts = Array.from({ length: 16 }, (_, i) => {
      const t = i / 15;
      const p = a.clone().lerp(b, t);
      p.y -= Math.sin(t * Math.PI) * sag;
      return p;
    });
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 32, 0.015, 4, false);
  }, [from, to, sag]);
  return <mesh geometry={geo} material={std("#1d1d22")} />;
};

export const Lamp: React.FC<{ position: V3; rotY?: number }> = ({ position, rotY = 0 }) => (
  <group position={position} rotation={[0, rotY, 0]}>
    <P geo={<cylinderGeometry args={[0.06, 0.09, 5, 10]} />} mat={std("#3a3d44", { metal: 0.6, rough: 0.4 })} position={[0, 2.5, 0]} outline={0.03} />
    <P geo={<boxGeometry args={[0.08, 0.08, 1.2]} />} mat={std("#3a3d44", { metal: 0.6 })} position={[0, 4.95, 0.55]} />
    <P geo={RBlamp()} mat={std("#3a3d44", { metal: 0.6 })} position={[0, 4.9, 1.15]} />
    <P geo={<boxGeometry args={[0.25, 0.04, 0.4]} />} mat={M.light()} position={[0, 4.82, 1.15]} />
  </group>
);
const RBlamp = () => <boxGeometry args={[0.32, 0.12, 0.5]} />;

export const Sign: React.FC<{ position: V3; rotY?: number; color?: string }> = ({ position, rotY = 0, color = "#2b2b30" }) => (
  <group position={position} rotation={[0, rotY, 0]}>
    <P geo={<cylinderGeometry args={[0.06, 0.06, 2.2, 8]} />} mat={std("#7b8088", { metal: 0.6, rough: 0.4 })} position={[0, 1.1, 0]} />
    <P geo={<boxGeometry args={[1.4, 0.9, 0.1]} />} mat={std(color, { rough: 0.4 })} position={[0, 2.4, 0]} outline={0.02} />
  </group>
);

/** Road strip along x: asphalt + edge lines + dashed centre + curbs + sidewalks. */
export const Road: React.FC<{ z?: number; width?: number; length?: number; x?: number; sidewalk?: boolean }> = ({ z = 0, width = 6, length = 160, x = 0, sidewalk = true }) => (
  <group position={[x, 0, z]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.012, 0]} receiveShadow material={std("#ffffff", { rough: 0.85, map: tex.asphalt([length / 5, width / 5]) })}>
      <planeGeometry args={[length, width]} />
    </mesh>
    {[-1, 1].map((s) => (
      <group key={s}>
        <Flat geo={<planeGeometry args={[length, 0.12]} />} color="#f0f0ea" position={[0, 0.02, s * (width / 2 - 0.25)]} rotation={[-Math.PI / 2, 0, 0]} />
        {sidewalk && (
          <>
            <P geo={<boxGeometry args={[length, 0.18, 0.2]} />} mat={std("#cfcac0", { rough: 0.8 })} position={[0, 0.09, s * (width / 2 + 0.1)]} />
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.16, s * (width / 2 + 1.1)]} receiveShadow material={std("#ffffff", { rough: 0.9, map: tex.paving([length / 2, 1]) })}>
              <planeGeometry args={[length, 1.8]} />
            </mesh>
          </>
        )}
      </group>
    ))}
    {Array.from({ length: Math.floor(length / 4) }).map((_, i) => (
      <Flat key={i} geo={<planeGeometry args={[1.8, 0.14]} />} color="#f2c230" position={[-length / 2 + i * 4, 0.02, 0]} rotation={[-Math.PI / 2, 0, 0]} />
    ))}
  </group>
);

// ------------------------------------------------------------------ sets
export type SetName = "street" | "alley" | "field" | "none";

const Hills: React.FC = () => (
  <group>
    {[
      [-60, -110, 40, 14],
      [-15, -120, 45, 18],
      [35, -115, 38, 13],
      [80, -105, 42, 16],
    ].map(([x, z, r, h], i) => (
      <mesh key={i} position={[x, 0, z]} scale={[1, h / r, 0.6]}>
        <sphereGeometry args={[r, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} />
        <meshStandardMaterial color={i % 2 ? "#79b85a" : "#6aab52"} roughness={1} map={tex.grass([10, 10])} />
      </mesh>
    ))}
  </group>
);

const Sky: React.FC = () => (
  <group>
    {[
      [-30, 24, -70, 4],
      [-6, 30, -80, 5],
      [18, 22, -65, 3.5],
      [40, 28, -75, 4.5],
      [5, 20, -50, 2.5],
    ].map(([x, y, z, s], i) => (
      <Cloud key={i} position={[x, y, z]} s={s} />
    ))}
    <Hills />
  </group>
);

// deterministic layouts: widths, gaps and setbacks vary so no two neighbours look copy-pasted
type HS = { x: number; z: number; w: number; d: number; seed: number; yard: number; style?: "gable" | "hip" | "flat" | "shed" | "shop"; sign?: string };
const STREET_HOUSES: HS[] = (() => {
  const out: HS[] = [];
  let x = -48;
  let i = 0;
  while (x < 50) {
    const w = 5 + rnd(i * 3.1) * 3.5;
    const d = 5 + rnd(i * 4.7) * 1.5;
    const yard = 2.6 + rnd(i * 5.9) * 2.2;
    const front = -5.6 - yard;
    const shop = Math.abs(x + w / 2 - 9) < 4.5 && !out.some((h) => h.style === "shop");
    out.push({ x: x + w / 2, z: front - d / 2, w, d, seed: 40 + i * 7, yard, style: shop ? "shop" : undefined, sign: shop ? "AGEN GAS & GALON" : undefined });
    x += w + 0.6 + rnd(i * 6.3) * 2.6;
    i++;
  }
  return out;
})();
const ALLEY_HOUSES: { side: 1 | -1; z: number; w: number; seed: number }[] = (() => {
  const out: { side: 1 | -1; z: number; w: number; seed: number }[] = [];
  for (const side of [-1, 1] as const) {
    let z = 2.3;
    let i = 0;
    while (z > -36) {
      const w = 3.6 + rnd(i * 2.7 + side * 11) * 1.9;
      out.push({ side, z: z - w / 2, w, seed: 100 + i * 13 + (side + 1) * 50 });
      z -= w + 0.05;
      i++;
    }
  }
  return out;
})();

export const SetPiece: React.FC<{ set: SetName }> = ({ set }) => {
  if (set === "none") return null;
  const grass = std("#ffffff", { rough: 1, map: tex.grass() });
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow material={grass}>
        <planeGeometry args={[400, 400]} />
      </mesh>
      <Sky />
      {set === "street" && <StreetSet />}
      {set === "alley" && <AlleySet />}
      {set === "field" &&
        Array.from({ length: 30 }).map((_, i) => {
          const a = i * 2.399, r = 16 + rnd(i) * 30;
          return <Tree key={i} position={[Math.cos(a) * r, 0, Math.sin(a) * r - 10]} s={0.9 + rnd(i + 5) * 0.5} seed={i} />;
        })}
    </group>
  );
};

const StreetSet: React.FC = () => (
  <group>
    <Road z={0} width={6} />
    {/* far side: a row of different houses with varied widths, gaps and yards */}
    {STREET_HOUSES.map((h, i) => (
      <House key={i} position={[h.x, 0, h.z]} w={h.w} d={h.d} seed={h.seed} yard={h.yard} style={h.style} sign={h.sign} />
    ))}
    {Array.from({ length: 8 }).map((_, i) => (
      <Pole key={i} position={[-42 + i * 12, 0, -5.4]} />
    ))}
    {Array.from({ length: 7 }).map((_, i) => (
      <Wire key={i} from={[-42 + i * 12, 6.7, -5.4]} to={[-30 + i * 12, 6.7, -5.4]} />
    ))}
    {Array.from({ length: 7 }).map((_, i) => (
      <Wire key={"b" + i} from={[-42 + i * 12, 6.7, -4.8]} to={[-30 + i * 12, 6.7, -4.8]} sag={0.8} />
    ))}
    {[-38, -22, -6, 9, 26, 40].map((x, i) => (
      <Tree key={x} position={[x + 3.5, 0, -6.6]} s={0.85} seed={i + 1} kind="round" />
    ))}
    {[-30, -14, 2, 18, 34].map((x, i) => (
      <Bush key={x} position={[x, 0.16, -5.7]} s={0.7} seed={i} flowers={["#ff6fa0", "#ffd23f", "#ffffff"][i % 3]} />
    ))}
    {/* near side: open grass, bushes and trees only far left/right */}
    {[-26, -18, 18, 27].map((x, i) => (
      <Tree key={"n" + x} position={[x, 0, 9 + rnd(i) * 4]} s={1.1} seed={i + 9} />
    ))}
    {[-12, 11, 14].map((x, i) => (
      <Bush key={"nb" + x} position={[x, 0, 6.5]} s={0.8} seed={i + 4} flowers="#ff6fa0" />
    ))}
    {[-16, 16].map((x) => (
      <Lamp key={x} position={[x, 0.16, 4.3]} rotY={Math.PI} />
    ))}
  </group>
);

const AlleySet: React.FC = () => (
  <group>
    {/* narrow lane (2.5 m) along -z; every house different, packed wall to wall */}
    {ALLEY_HOUSES.map((h, i) => (
      <House key={i} position={[h.side * 3.3, 0, h.z]} w={h.w} d={4.1} rotY={(h.side * -Math.PI) / 2} seed={h.seed} />
    ))}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.015, -14]} receiveShadow material={std("#ffffff", { rough: 0.9, map: tex.paving([2, 30]) })}>
      <planeGeometry args={[2.5, 36]} />
    </mesh>
    {/* drains (selokan) both edges with grates */}
    {[-1, 1].map((s) => (
      <group key={s}>
        <P geo={<boxGeometry args={[0.28, 0.06, 36]} />} mat={std("#5e6066", { rough: 0.8 })} position={[s * 1.1, 0.03, -14]} />
        {Array.from({ length: 50 }).map((_, i) => (
          <Flat key={i} geo={<planeGeometry args={[0.26, 0.04]} />} color="#2a2b30" position={[s * 1.1, 0.065, 3.5 - i * 0.7]} rotation={[-Math.PI / 2, 0, 0]} />
        ))}
      </group>
    ))}
    {/* poles & sagging wires along the lane */}
    {[0, 1, 2, 3].map((i) => (
      <Pole key={i} position={[-1.05, 0, 1.8 - i * 9.2]} h={6.5} />
    ))}
    {[0, 1, 2].map((i) =>
      [-0.6, 0, 0.6].map((dz) => <Wire key={i + "_" + dz} from={[-1.05 + dz * 0.3, 6.2, 1.8 - i * 9.2]} to={[-1.05 + dz * 0.3, 6.2, 1.8 - (i + 1) * 9.2]} sag={0.7 + dz * 0.2} />)
    )}
    <Wire from={[-1.05, 6.0, 1.8]} to={[2.0, 3.0, -2.2]} sag={0.4} />
    <Wire from={[-1.05, 6.0, -7.4]} to={[-2.0, 3.0, -11.4]} sag={0.4} />
    {/* main road at the alley mouth */}
    <Road z={5.5} width={6} />
    {[-24, -17, 17, 24].map((x, i) => (
      <Tree key={x} position={[x, 0, 11]} s={1.1} seed={i + 3} />
    ))}
    {[-9, -6, 6, 9].map((x, i) => (
      <Bush key={"b" + x} position={[x, 0.16, 2.6]} s={0.6} seed={i + 2} flowers={["#ff6fa0", "#ffd23f"][i % 2]} />
    ))}
  </group>
);

function shade(hex: string, k: number) {
  const c = new THREE.Color(hex);
  c.multiplyScalar(k);
  return "#" + c.getHexString();
}
