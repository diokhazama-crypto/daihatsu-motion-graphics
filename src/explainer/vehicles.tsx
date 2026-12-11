// Detailed vehicles. Front = +x, wheels' axle = z, wheel spin derives from distance travelled.
import React from "react";
import * as THREE from "three";
import { extend, ThreeElement } from "@react-three/fiber";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { P, Flat, V3 } from "./toon";
import { M, std, tex } from "./materials";

extend({ RoundedBoxGeometry });
declare module "@react-three/fiber" {
  interface ThreeElements {
    roundedBoxGeometry: ThreeElement<typeof RoundedBoxGeometry>;
  }
}
const RB = (w: number, h: number, d: number, r = 0.08) => <roundedBoxGeometry args={[w, h, d, 3, r]} />;

// ------------------------------------------------------------------ wheel
/** Wheel lying in the x-y plane (axle along z). `dist` = metres rolled. */
export const Wheel: React.FC<{ position: V3; r?: number; width?: number; dist?: number; rim?: string; side?: 1 | -1; dual?: boolean }> = ({
  position,
  r = 0.32,
  width = 0.22,
  dist = 0,
  rim = "#d6dade",
  side = 1,
  dual = false,
}) => {
  const angle = -dist / r; // rolling without slipping
  const rimMat = std(rim, { rough: 0.3, metal: 0.8, env: 1.2 });
  return (
    <group position={position}>
      <group rotation={[0, 0, angle]}>
        {/* tyre: cylinder along z, tread texture wraps around */}
        <P geo={<cylinderGeometry args={[r, r, width, 32, 1]} />} mat={M.rubber()} rotation={[Math.PI / 2, 0, 0]} outline={0.015} />
        {[-1, 1].map((s) => (
          <P key={s} geo={<torusGeometry args={[r - 0.03, 0.035, 8, 32]} />} mat={M.plastic("#2b2b2f")} position={[0, 0, (s * width) / 2]} />
        ))}
        {/* rim on the outer face */}
        <group position={[0, 0, (side * width) / 2 + side * 0.004]} rotation={[side === 1 ? 0 : Math.PI, 0, 0]}>
          <P geo={<cylinderGeometry args={[r * 0.62, r * 0.62, 0.03, 28]} />} mat={rimMat} rotation={[Math.PI / 2, 0, 0]} />
          <P geo={<torusGeometry args={[r * 0.62, 0.018, 6, 28]} />} mat={rimMat} />
          {Array.from({ length: 6 }).map((_, i) => {
            const a = (i / 6) * Math.PI * 2;
            return <Flat key={i} geo={<circleGeometry args={[r * 0.08, 10]} />} color="#2a2c30" position={[Math.cos(a) * r * 0.42, Math.sin(a) * r * 0.42, 0.017]} />;
          })}
          <P geo={<cylinderGeometry args={[r * 0.2, r * 0.24, 0.07, 18]} />} mat={M.chrome()} position={[0, 0, 0.03]} rotation={[Math.PI / 2, 0, 0]} />
          {Array.from({ length: 5 }).map((_, i) => {
            const a = (i / 5) * Math.PI * 2;
            return <P key={"n" + i} geo={<cylinderGeometry args={[0.014, 0.014, 0.05, 6]} />} mat={M.chrome()} position={[Math.cos(a) * r * 0.27, Math.sin(a) * r * 0.27, 0.04]} rotation={[Math.PI / 2, 0, 0]} />;
          })}
        </group>
        {dual && <P geo={<cylinderGeometry args={[r, r, width, 32]} />} mat={M.rubber()} position={[0, 0, -side * (width + 0.02)]} rotation={[Math.PI / 2, 0, 0]} />}
      </group>
    </group>
  );
};

const Arch: React.FC<{ x: number; z: number; r: number; side: 1 | -1 }> = ({ x, z, r, side }) => (
  <P geo={<torusGeometry args={[r + 0.06, 0.06, 8, 20, Math.PI]} />} mat={M.plastic("#1f2024")} position={[x, r + 0.02, z]} rotation={[0, side === 1 ? 0 : Math.PI, 0]} />
);

// ------------------------------------------------------------------ van
/** Small box van (generic). Length 4.4 m, width 1.7 m. */
export const Van: React.FC<{ position?: V3; rotY?: number; color?: string; dist?: number; label?: string; labelColor?: string; plate?: string }> = ({
  position = [0, 0, 0],
  rotY = 0,
  color = "#f4f4f2",
  dist = 0,
  label = "GALON SEGAR",
  labelColor = "#1f6fd1",
  plate = "B 1925 GL",
}) => {
  const paint = M.paint(color);
  const box = std(color, { rough: 0.45, clearcoat: 0.6, env: 0.9 });
  const rib = std(shade(color, 0.92), { rough: 0.5 });
  const W = 1.7;
  const wz = 0.78;
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      {/* chassis shadow block */}
      <P geo={<boxGeometry args={[3.9, 0.25, 1.5]} />} mat={M.plastic("#1b1c20")} position={[0, 0.42, 0]} />
      {/* cargo box */}
      <P geo={RB(3.25, 1.9, W + 0.06, 0.05)} mat={box} position={[-0.5, 1.4, 0]} outline={0.006} />
      {[-1, 1].map((s) => (
        <group key={s}>
          {Array.from({ length: 8 }).map((_, i) => (
            <P key={i} geo={<boxGeometry args={[0.04, 1.75, 0.02]} />} mat={rib} position={[-2.0 + i * 0.42, 1.4, s * (W / 2 + 0.035)]} />
          ))}
          {/* side label */}
          <mesh position={[-0.5, 1.5, s * (W / 2 + 0.05)]} rotation={[0, s === 1 ? 0 : Math.PI, 0]}>
            <planeGeometry args={[2.9, 2.9]} />
            <meshStandardMaterial map={tex.sideText(label, labelColor)} transparent roughness={0.5} />
          </mesh>
          <P geo={<boxGeometry args={[3.2, 0.12, 0.012]} />} mat={std("#e23b2e", { rough: 0.4 })} position={[-0.5, 0.95, s * (W / 2 + 0.04)]} />
        </group>
      ))}
      {/* rear doors */}
      <Flat geo={<planeGeometry args={[0.012, 1.7]} />} position={[-2.131, 1.4, 0]} rotation={[0, -Math.PI / 2, 0]} />
      {[-0.12, 0.12].map((z) => (
        <P key={z} geo={<boxGeometry args={[0.04, 0.22, 0.04]} />} mat={M.chrome()} position={[-2.15, 1.3, z]} />
      ))}
      {[-0.72, 0.72].map((z) => (
        <P key={"t" + z} geo={RB(0.06, 0.35, 0.14, 0.02)} mat={M.light("#ff3b30")} position={[-2.14, 0.85, z]} />
      ))}
      <P geo={RB(0.18, 0.2, W + 0.04, 0.04)} mat={M.plastic()} position={[-2.15, 0.48, 0]} />
      <mesh position={[-2.25, 0.62, 0]} rotation={[0, -Math.PI / 2, 0]}>
        <planeGeometry args={[0.5, 0.5]} />
        <meshStandardMaterial map={tex.plate(plate)} transparent alphaTest={0.01} />
      </mesh>
      {/* cab */}
      <P geo={RB(1.15, 1.65, W, 0.16)} mat={paint} position={[1.68, 1.25, 0]} outline={0.006} />
      <P geo={RB(0.45, 0.62, W - 0.04, 0.12)} mat={paint} position={[2.15, 0.7, 0]} outline={0.01} />
      {/* windscreen (slightly raked) */}
      <P geo={RB(0.05, 0.66, W - 0.18, 0.03)} mat={M.glass()} position={[2.245, 1.55, 0]} rotation={[0, 0, 0.08]} />
      {[-1, 1].map((s) => (
        <group key={"c" + s}>
          <P geo={RB(0.72, 0.56, 0.03, 0.04)} mat={M.glass()} position={[1.72, 1.55, s * (W / 2 + 0.005)]} />
          <Flat geo={<planeGeometry args={[0.012, 1.15]} />} position={[1.18, 1.0, s * (W / 2 + 0.008)]} rotation={[0, s === 1 ? 0 : Math.PI, 0]} />
          <Flat geo={<planeGeometry args={[0.012, 1.0]} />} position={[2.1, 0.95, s * (W / 2 + 0.008)]} rotation={[0, s === 1 ? 0 : Math.PI, 0]} />
          <P geo={RB(0.16, 0.04, 0.03, 0.01)} mat={M.chrome()} position={[1.35, 1.15, s * (W / 2 + 0.02)]} />
          {/* mirror */}
          <P geo={<boxGeometry args={[0.04, 0.04, 0.16]} />} mat={M.plastic()} position={[2.12, 1.32, s * (W / 2 + 0.07)]} />
          <P geo={RB(0.06, 0.2, 0.14, 0.03)} mat={M.plastic()} position={[2.1, 1.38, s * (W / 2 + 0.17)]} outline={0.04} />
          {/* headlight + indicator */}
          <P geo={RB(0.05, 0.17, 0.32, 0.04)} mat={M.light()} position={[2.385, 0.86, s * 0.56]} />
          <P geo={RB(0.04, 0.2, 0.36, 0.05)} mat={M.chrome()} position={[2.37, 0.86, s * 0.56]} />
          <P geo={RB(0.04, 0.07, 0.14, 0.02)} mat={M.light("#ffa21a")} position={[2.385, 0.7, s * 0.66]} />
          {/* wipers */}
          <P geo={<boxGeometry args={[0.02, 0.02, 0.55]} />} mat={M.plastic("#111")} position={[2.29, 1.24, s * 0.3]} rotation={[0.25 * s, 0, 0]} />
        </group>
      ))}
      {/* grille + emblem */}
      <P geo={RB(0.03, 0.18, 0.75, 0.03)} mat={M.plastic("#24252a")} position={[2.39, 0.72, 0]} />
      {[0.67, 0.77].map((y) => (
        <P key={y} geo={<boxGeometry args={[0.02, 0.015, 0.72]} />} mat={M.chrome()} position={[2.41, y, 0]} />
      ))}
      <mesh position={[2.415, 1.02, 0]} rotation={[0, Math.PI / 2, 0]}>
        <circleGeometry args={[0.07, 24]} />
        <meshStandardMaterial map={tex.logo("K", "#c9ced4", "#2b2f36")} metalness={0.8} roughness={0.25} />
      </mesh>
      {/* front bumper + plate */}
      <P geo={RB(0.2, 0.22, W + 0.04, 0.06)} mat={M.plastic()} position={[2.36, 0.45, 0]} />
      <mesh position={[2.465, 0.47, 0]} rotation={[0, Math.PI / 2, 0]}>
        <planeGeometry args={[0.5, 0.5]} />
        <meshStandardMaterial map={tex.plate(plate)} transparent alphaTest={0.01} />
      </mesh>
      {/* wheels */}
      {[1.45, -1.45].map((x) =>
        ([1, -1] as const).map((s) => (
          <group key={x + "_" + s}>
            <Wheel position={[x, 0.32, s * wz]} r={0.32} dist={dist} side={s} />
            <Arch x={x} z={s * (W / 2 + 0.01)} r={0.32} side={s} />
          </group>
        ))
      )}
    </group>
  );
};

// ------------------------------------------------------------------ truck
/** Big rigid dump truck. Length ~9.5 m. */
export const Truck: React.FC<{ position?: V3; rotY?: number; cab?: string; bed?: string; dist?: number; label?: string }> = ({
  position = [0, 0, 0],
  rotY = 0,
  cab = "#2f62b8",
  bed = "#9aa3ad",
  dist = 0,
  label = "MAX MUAT",
}) => {
  const paint = M.paint(cab);
  const bedM = std(bed, { rough: 0.55, metal: 0.3, env: 0.8 });
  const bedDark = std(shade(bed, 0.75), { rough: 0.6, metal: 0.3 });
  const W = 2.45;
  return (
    <group position={position} rotation={[0, rotY, 0]}>
      {/* frame */}
      <P geo={<boxGeometry args={[8.6, 0.3, 1.1]} />} mat={M.plastic("#1d1e22")} position={[0.3, 0.95, 0]} />
      {/* cab */}
      <P geo={RB(2.1, 2.3, W, 0.18)} mat={paint} position={[3.4, 2.0, 0]} outline={0.006} />
      <P geo={RB(1.25, 1.15, W - 0.15, 0.16)} mat={paint} position={[4.95, 1.35, 0]} outline={0.008} />
      <P geo={RB(0.3, 0.12, W + 0.05, 0.05)} mat={paint} position={[4.4, 3.2, 0]} />
      {Array.from({ length: 5 }).map((_, i) => (
        <P key={i} geo={RB(0.08, 0.06, 0.14, 0.02)} mat={M.light("#ffb21a")} position={[4.5, 3.28, -0.8 + i * 0.4]} />
      ))}
      <P geo={RB(0.05, 0.85, W - 0.25, 0.04)} mat={M.glass()} position={[4.46, 2.55, 0]} />
      {/* big chrome grille */}
      <P geo={RB(0.08, 0.95, 1.5, 0.05)} mat={M.chrome()} position={[5.6, 1.4, 0]} outline={0.01} />
      {Array.from({ length: 7 }).map((_, i) => (
        <P key={"g" + i} geo={<boxGeometry args={[0.03, 0.8, 0.05]} />} mat={M.plastic("#26282d")} position={[5.645, 1.4, -0.6 + i * 0.2]} />
      ))}
      <mesh position={[5.65, 1.95, 0]} rotation={[0, Math.PI / 2, 0]}>
        <planeGeometry args={[1.6, 1.6]} />
        <meshStandardMaterial map={tex.sideText(label, "#e8ecf0")} transparent roughness={0.3} metalness={0.6} />
      </mesh>
      <P geo={RB(0.3, 0.38, W + 0.1, 0.08)} mat={M.chrome()} position={[5.62, 0.68, 0]} outline={0.008} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <P geo={RB(0.06, 0.2, 0.38, 0.04)} mat={M.light()} position={[5.66, 1.0, s * 0.95]} />
          <P geo={RB(0.6, 0.6, 0.03, 0.06)} mat={M.glass()} position={[3.75, 2.5, s * (W / 2 + 0.005)]} />
          <Flat geo={<planeGeometry args={[0.012, 1.5]} />} position={[2.75, 1.9, s * (W / 2 + 0.008)]} rotation={[0, s === 1 ? 0 : Math.PI, 0]} />
          <P geo={RB(0.18, 0.05, 0.03, 0.01)} mat={M.chrome()} position={[3.0, 2.0, s * (W / 2 + 0.02)]} />
          {/* side logo on door */}
          <mesh position={[3.45, 1.7, s * (W / 2 + 0.01)]} rotation={[0, s === 1 ? 0 : Math.PI, 0]}>
            <circleGeometry args={[0.34, 32]} />
            <meshStandardMaterial map={tex.logo("MM", "#f2c230", "#1f2a44")} roughness={0.4} />
          </mesh>
          {/* tall mirrors */}
          <P geo={<cylinderGeometry args={[0.02, 0.02, 0.6, 6]} />} mat={M.chrome()} position={[4.3, 2.5, s * (W / 2 + 0.25)]} rotation={[s * 0.9, 0, 0]} />
          <P geo={RB(0.08, 0.5, 0.2, 0.04)} mat={M.plastic()} position={[4.3, 2.55, s * (W / 2 + 0.45)]} outline={0.03} />
          {/* fuel tank + step */}
          <P geo={<cylinderGeometry args={[0.3, 0.3, 1.1, 24]} />} mat={M.chrome()} position={[3.3, 0.75, s * 1.0]} rotation={[0, 0, Math.PI / 2]} outline={0.01} />
          <P geo={<boxGeometry args={[0.5, 0.05, 0.3]} />} mat={M.chrome()} position={[2.6, 0.55, s * 1.1]} />
          {/* mudflaps */}
          <P geo={<boxGeometry args={[0.03, 0.55, 0.5]} />} mat={M.plastic("#141416")} position={[-3.2, 0.45, s * 1.0]} />
        </group>
      ))}
      {/* exhaust stack */}
      <P geo={<cylinderGeometry args={[0.09, 0.09, 2.4, 14]} />} mat={M.chrome()} position={[2.3, 2.6, 0.95]} outline={0.03} />
      <P geo={<cylinderGeometry args={[0.1, 0.09, 0.15, 14]} />} mat={M.plastic("#333")} position={[2.3, 3.85, 0.95]} rotation={[0, 0, 0.4]} />
      {/* tipper bed */}
      <P geo={RB(6.0, 1.6, W + 0.05, 0.05)} mat={bedM} position={[-0.6, 1.95, 0]} outline={0.005} />
      <P geo={RB(6.1, 0.12, W + 0.15, 0.04)} mat={bedDark} position={[-0.6, 2.78, 0]} />
      {[-1, 1].map((s) =>
        Array.from({ length: 9 }).map((_, i) => (
          <P key={s + "_" + i} geo={<boxGeometry args={[0.08, 1.5, 0.05]} />} mat={bedDark} position={[-3.4 + i * 0.7, 1.95, s * (W / 2 + 0.04)]} />
        ))
      )}
      {[-0.95, 0.95].map((z) => (
        <P key={z} geo={RB(0.06, 0.25, 0.25, 0.03)} mat={M.light("#ff3b30")} position={[-3.63, 1.4, z]} />
      ))}
      {/* wheels: front single, two rear dual axles */}
      {(
        [
          [4.55, false],
          [-1.1, true],
          [-2.35, true],
        ] as const
      ).map(([x, dual]) =>
        ([1, -1] as const).map((s) => (
          <group key={x + "_" + s}>
            <Wheel position={[x, 0.55, s * 1.02]} r={0.55} width={0.32} dist={dist} side={s} dual={dual} rim="#c9ced4" />
            <Arch x={x} z={s * 1.2} r={0.55} side={s} />
          </group>
        ))
      )}
    </group>
  );
};

function shade(hex: string, k: number) {
  const c = new THREE.Color(hex);
  c.multiplyScalar(k);
  return "#" + c.getHexString();
}
