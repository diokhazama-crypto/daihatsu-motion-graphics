// Actors & props for the cartoon-explainer world. All sizes in metres, y = up.
import React from "react";
import { T, Flat } from "./toon";

type V3 = [number, number, number];

// ---------------------------------------------------------------- character
export type Expr = "neutral" | "happy" | "smug" | "laugh" | "shock" | "sad" | "angry";
export type Hat = "cap" | "ranger" | "bald" | "hair" | "none";

const INK = "#1b1b22";

// Face features are glued onto the head sphere (r = 0.4): position from the surface,
// rotation from the surface normal, so nothing sinks inside the head at any angle.
const R = 0.4;
const onHead = (x: number, y: number, lift = 0.006): { position: V3; rotation: V3 } => {
  const z = Math.sqrt(Math.max(0, R * R - x * x - y * y)) + lift;
  return { position: [x, y, z], rotation: [-Math.asin(y / R), Math.asin(x / R), 0] };
};
const Feature: React.FC<{ x: number; y: number; geo: React.ReactElement; color?: string; rz?: number; scale?: V3 }> = ({ x, y, geo, color = INK, rz = 0, scale }) => {
  const { position, rotation } = onHead(x, y);
  return (
    <group position={position} rotation={rotation}>
      <Flat geo={geo} color={color} rotation={[0, 0, rz]} scale={scale} />
    </group>
  );
};

const Face: React.FC<{ expr: Expr; blink: boolean }> = ({ expr, blink }) => {
  const eyeY = 0.04;
  const eyeX = 0.13;
  const arc = (r: number, t = 0.016) => <torusGeometry args={[r, t, 6, 14, Math.PI]} />;
  const eye = (x: number) => {
    if (blink) return <Feature key={x} x={x} y={eyeY} geo={<planeGeometry args={[0.1, 0.022]} />} />;
    if (expr === "laugh" || expr === "happy") return <Feature key={x} x={x} y={eyeY - 0.02} geo={arc(0.05)} />; // ^ ^
    if (expr === "smug" || expr === "angry") return <Feature key={x} x={x} y={eyeY} geo={<planeGeometry args={[0.11, 0.026]} />} rz={x * (expr === "angry" ? -2 : 0)} />;
    const r = expr === "shock" ? 0.05 : 0.036;
    return <Feature key={x} x={x} y={eyeY} geo={<circleGeometry args={[r, 16]} />} scale={[1, 1.3, 1]} />;
  };
  const brow = (x: number, side: number) => {
    const tilt = expr === "angry" ? side * 0.4 : expr === "smug" ? side * 0.25 : expr === "sad" ? -side * 0.4 : 0;
    const y = expr === "shock" ? 0.2 : 0.155;
    return <Feature key={"b" + x} x={x} y={y} geo={<planeGeometry args={[0.13, 0.026]} />} rz={tilt} />;
  };
  const mouth = () => {
    const y = -0.14;
    switch (expr) {
      case "happy":
        return <Feature x={0} y={y + 0.02} geo={arc(0.07)} rz={Math.PI} />;
      case "laugh":
        return <Feature x={0} y={y + 0.02} geo={<circleGeometry args={[0.09, 18, Math.PI, Math.PI]} />} color="#6a1f1f" />;
      case "shock":
        return <Feature x={0} y={y} geo={<circleGeometry args={[0.05, 16]} />} color="#3a1212" scale={[1, 1.3, 1]} />;
      case "sad":
        return <Feature x={0} y={y - 0.02} geo={arc(0.06)} />;
      case "smug":
        return <Feature x={0.03} y={y} geo={<planeGeometry args={[0.13, 0.02]} />} rz={0.18} />;
      default:
        return <Feature x={0} y={y} geo={<planeGeometry args={[0.1, 0.02]} />} />;
    }
  };
  return (
    <group>
      {eye(-eyeX)}
      {eye(eyeX)}
      {brow(-eyeX, -1)}
      {brow(eyeX, 1)}
      {mouth()}
    </group>
  );
};

export type CharacterProps = {
  position?: V3;
  rotY?: number; // radians, 0 = facing camera (+z)
  body?: string; // shirt colour
  hatColor?: string;
  hat?: Hat;
  expr?: Expr;
  walk?: number; // walk phase (0 = standing). Pass frame*speed.
  hold?: "none" | "cup" | "gallon" | "paper";
  armUp?: number; // 0..1 raise right arm (pointing / waving)
  bob?: number; // laugh/bounce phase
  blink?: boolean;
  scale?: number;
};

export const Character: React.FC<CharacterProps> = ({
  position = [0, 0, 0],
  rotY = 0,
  body = "#2f5fa8",
  hatColor = "#d83a2e",
  hat = "cap",
  expr = "neutral",
  walk = 0,
  hold = "none",
  armUp = 0,
  bob = 0,
  blink = false,
  scale = 1,
}) => {
  const swing = walk ? Math.sin(walk) * 0.5 : 0;
  const lift = walk ? Math.abs(Math.cos(walk)) * 0.04 : 0;
  const bounce = bob ? Math.abs(Math.sin(bob)) * 0.06 : 0;
  const LEG = "#24324f";
  return (
    <group position={position} rotation={[0, rotY, 0]} scale={scale}>
      <group position={[0, lift + bounce, 0]}>
        {/* legs: long thin sticks, pivot at hip */}
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.11, 0.85, 0]} rotation={[s * swing, 0, 0]}>
            <T geo={<cylinderGeometry args={[0.035, 0.035, 0.85, 8]} />} color={LEG} position={[0, -0.42, 0]} outline={0} />
            <T geo={<sphereGeometry args={[0.07, 10, 8]} />} color={LEG} position={[0, -0.85, 0.04]} scale={[1, 0.6, 1.5]} outline={0} />
          </group>
        ))}
        {/* body: egg shape */}
        <T geo={<sphereGeometry args={[0.3, 20, 14]} />} color={body} position={[0, 1.15, 0]} scale={[1, 1.25, 0.85]} outline={0.025} />
        {/* buttons */}
        {[1.25, 1.12, 0.99].map((y) => (
          <Flat key={y} geo={<circleGeometry args={[0.022, 10]} />} color={INK} position={[0, y, 0.258]} />
        ))}
        {/* arms */}
        {[-1, 1].map((s) => {
          const up = s === 1 ? armUp : 0;
          const holding = hold !== "none" && s === 1;
          const rx = holding ? -1.1 : -s * swing * 0.8 - up * 2.4;
          return (
            <group key={"a" + s} position={[s * 0.27, 1.32, 0]} rotation={[rx, 0, s * (0.25 + up * 0.2)]}>
              <T geo={<cylinderGeometry args={[0.03, 0.03, 0.55, 8]} />} color={LEG} position={[0, -0.27, 0]} outline={0} />
              {holding && hold === "cup" && (
                <group position={[0, -0.55, 0.02]} rotation={[1.1, 0, 0]}>
                  <T geo={<cylinderGeometry args={[0.07, 0.06, 0.15, 14]} />} color="#f2f2f2" outline={0.03} />
                  <Flat geo={<boxGeometry args={[0.145, 0.03, 0.145]} />} color="#c0392b" position={[0, 0.02, 0]} />
                </group>
              )}
              {holding && hold === "gallon" && (
                <group position={[0, -0.62, 0.15]} rotation={[1.1, 0, 0]}>
                  <T geo={<cylinderGeometry args={[0.17, 0.17, 0.45, 16]} />} color="#5db7f0" outline={0.02} />
                  <T geo={<cylinderGeometry args={[0.06, 0.06, 0.08, 10]} />} color="#2d6fb3" position={[0, 0.27, 0]} outline={0.04} />
                </group>
              )}
              {holding && hold === "paper" && (
                <T geo={<boxGeometry args={[0.28, 0.36, 0.01]} />} color="#fafafa" position={[0, -0.6, 0.1]} rotation={[1.1, 0, 0]} outline={0.04} />
              )}
            </group>
          );
        })}
        {/* head */}
        <group position={[0, 1.88, 0]}>
          <T geo={<sphereGeometry args={[0.4, 28, 20]} />} color="#f4f1ec" outline={0.02} />
          <Face expr={expr} blink={blink} />
          {hat === "cap" && (
            <group>
              <T geo={<sphereGeometry args={[0.41, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2.3]} />} color={hatColor} position={[0, 0.06, 0]} outline={0.02} />
              <T geo={<cylinderGeometry args={[0.24, 0.24, 0.03, 20, 1, false, -Math.PI / 2, Math.PI]} />} color={hatColor} position={[0, 0.2, 0.3]} rotation={[0.15, Math.PI, 0]} scale={[1.3, 1, 1]} outline={0.04} />
            </group>
          )}
          {hat === "ranger" && (
            <group position={[0, 0.25, 0]}>
              <T geo={<cylinderGeometry args={[0.62, 0.62, 0.04, 24]} />} color={hatColor} outline={0.02} />
              <T geo={<coneGeometry args={[0.33, 0.42, 4]} />} color={hatColor} position={[0, 0.2, 0]} rotation={[0, Math.PI / 4, 0]} outline={0.03} />
            </group>
          )}
          {hat === "bald" && (
            <T geo={<sphereGeometry args={[0.405, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2.6]} />} color={hatColor} position={[0, 0.04, 0]} outline={0} />
          )}
          {hat === "hair" && (
            <T geo={<sphereGeometry args={[0.42, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2.1]} />} color={hatColor} position={[0, 0.03, -0.03]} outline={0.02} />
          )}
        </group>
      </group>
    </group>
  );
};

// ---------------------------------------------------------------- vehicles
const Wheel: React.FC<{ position: V3; r?: number; spin: number; hub?: string }> = ({ position, r = 0.32, spin, hub = "#d9a520" }) => (
  <group position={position} rotation={[0, 0, Math.PI / 2]}>
    <group rotation={[spin, 0, 0]}>
      <T geo={<cylinderGeometry args={[r, r, 0.24, 18]} />} color="#26262b" outline={0.02} />
      {[-1, 1].map((s) => (
        <group key={s}>
          <T geo={<cylinderGeometry args={[r * 0.55, r * 0.55, 0.25, 12]} />} color={hub} outline={0} />
          <Flat geo={<boxGeometry args={[r * 0.15, 0.252, r * 0.9]} />} color="#8c6d14" position={[0, 0, 0]} />
        </group>
      ))}
    </group>
  </group>
);

/** Small box van (generic, no real brand). Length ~4.2 m. */
export const Van: React.FC<{ position?: V3; rotY?: number; color?: string; spin?: number; label?: string }> = ({
  position = [0, 0, 0],
  rotY = 0,
  color = "#f2f2f0",
  spin = 0,
}) => (
  <group position={position} rotation={[0, rotY, 0]}>
    {/* body, front = +x */}
    <T geo={<boxGeometry args={[4.2, 1.55, 1.7]} />} color={color} position={[0, 1.2, 0]} outline={0.008} />
    <T geo={<boxGeometry args={[1.1, 0.5, 1.68]} />} color={color} position={[1.6, 0.6, 0]} outline={0} />
    {/* windscreen + side window */}
    <Flat geo={<planeGeometry args={[1.45, 0.65]} />} color="#30476e" position={[2.105, 1.5, 0]} rotation={[0, Math.PI / 2, 0]} />
    <Flat geo={<planeGeometry args={[0.8, 0.6]} />} color="#30476e" position={[1.5, 1.5, 0.855]} />
    <Flat geo={<planeGeometry args={[0.8, 0.6]} />} color="#30476e" position={[1.5, 1.5, -0.855]} rotation={[0, Math.PI, 0]} />
    {/* stripe */}
    <Flat geo={<planeGeometry args={[3.0, 0.18]} />} color="#d83a2e" position={[-0.5, 1.05, 0.856]} />
    <Flat geo={<planeGeometry args={[3.0, 0.18]} />} color="#d83a2e" position={[-0.5, 1.05, -0.856]} rotation={[0, Math.PI, 0]} />
    {/* lights */}
    <Flat geo={<planeGeometry args={[0.3, 0.18]} />} color="#ffe27a" position={[2.106, 0.9, 0.6]} rotation={[0, Math.PI / 2, 0]} />
    <Flat geo={<planeGeometry args={[0.3, 0.18]} />} color="#ffe27a" position={[2.106, 0.9, -0.6]} rotation={[0, Math.PI / 2, 0]} />
    {[1.35, -1.35].map((x) => [0.85, -0.85].map((z) => <Wheel key={x + "_" + z} position={[x, 0.32, z]} spin={spin} r={0.32} />))}
  </group>
);

/** Big rigid truck with tipper bed. Length ~9 m. */
export const Truck: React.FC<{ position?: V3; rotY?: number; cab?: string; bed?: string; spin?: number }> = ({
  position = [0, 0, 0],
  rotY = 0,
  cab = "#2f62b8",
  bed = "#9aa3ad",
  spin = 0,
}) => (
  <group position={position} rotation={[0, rotY, 0]}>
    <T geo={<boxGeometry args={[2.0, 2.2, 2.4]} />} color={cab} position={[3.4, 1.85, 0]} outline={0.008} />
    <T geo={<boxGeometry args={[1.0, 1.0, 2.4]} />} color={cab} position={[4.7, 1.25, 0]} outline={0.01} />
    <Flat geo={<planeGeometry args={[1.9, 0.8]} />} color="#30476e" position={[4.41, 2.4, 0]} rotation={[0, Math.PI / 2, 0]} />
    <Flat geo={<planeGeometry args={[0.9, 0.7]} />} color="#30476e" position={[3.6, 2.4, 1.21]} />
    <T geo={<boxGeometry args={[0.4, 0.9, 2.2]} />} color="#cfd4da" position={[5.22, 1.25, 0]} outline={0.01} />
    <T geo={<cylinderGeometry args={[0.08, 0.08, 2.0, 8]} />} color="#b5bcc4" position={[2.45, 3.1, 1.0]} outline={0.04} />
    <T geo={<boxGeometry args={[6.4, 0.3, 2.4]} />} color="#2a2a2e" position={[-0.6, 0.95, 0]} outline={0} />
    <T geo={<boxGeometry args={[6.2, 1.5, 2.5]} />} color={bed} position={[-0.7, 1.85, 0]} outline={0.006} />
    {[-2.8, -1.6, -0.4, 0.8].map((x) => (
      <Flat key={x} geo={<planeGeometry args={[0.1, 1.4]} />} color="#6d7680" position={[x, 1.85, 1.256]} />
    ))}
    {[4.0, -1.3, -2.6].map((x) => [1.05, -1.05].map((z) => <Wheel key={x + "_" + z} position={[x, 0.55, z]} spin={spin} r={0.55} hub="#d0d4d9" />))}
  </group>
);

// ---------------------------------------------------------------- world props
export const Tree: React.FC<{ position: V3; s?: number }> = ({ position, s = 1 }) => (
  <group position={position} scale={s}>
    <T geo={<cylinderGeometry args={[0.15, 0.2, 1, 6]} />} color="#6b4423" position={[0, 0.5, 0]} outline={0} />
    {[0, 1, 2].map((i) => (
      <T key={i} geo={<coneGeometry args={[1.2 - i * 0.28, 1.6, 7]} />} color={i === 1 ? "#2f8a3a" : "#277a33"} position={[0, 1.4 + i * 0.8, 0]} outline={0.015} />
    ))}
  </group>
);

export const House: React.FC<{ position: V3; w?: number; d?: number; h?: number; color?: string; roof?: string; rotY?: number }> = ({
  position,
  w = 4,
  d = 4,
  h = 3,
  color = "#efe0c2",
  roof = "#c4553b",
  rotY = 0,
}) => (
  <group position={position} rotation={[0, rotY, 0]}>
    <T geo={<boxGeometry args={[w, h, d]} />} color={color} position={[0, h / 2, 0]} outline={0.006} />
    <T geo={<boxGeometry args={[w + 0.3, 0.25, d + 0.3]} />} color={roof} position={[0, h + 0.12, 0]} outline={0.01} />
    <Flat geo={<planeGeometry args={[0.9, 1.9]} />} color="#7a4a2a" position={[0, 0.95, d / 2 + 0.01]} />
    <Flat geo={<planeGeometry args={[0.8, 0.7]} />} color="#5b84b8" position={[w / 2 - 0.8, 1.8, d / 2 + 0.01]} />
    <Flat geo={<planeGeometry args={[0.8, 0.7]} />} color="#5b84b8" position={[-w / 2 + 0.8, 1.8, d / 2 + 0.01]} />
  </group>
);

export const Gallon: React.FC<{ position: V3; s?: number }> = ({ position, s = 1 }) => (
  <group position={position} scale={s}>
    <T geo={<cylinderGeometry args={[0.17, 0.17, 0.45, 16]} />} color="#5db7f0" position={[0, 0.225, 0]} outline={0.02} />
    <T geo={<cylinderGeometry args={[0.06, 0.06, 0.08, 10]} />} color="#2d6fb3" position={[0, 0.49, 0]} outline={0.04} />
  </group>
);

export const Cloud: React.FC<{ position: V3; s?: number }> = ({ position, s = 1 }) => (
  <group position={position} scale={s}>
    {[
      [0, 0, 0, 1],
      [1.1, -0.2, 0, 0.8],
      [-1.1, -0.25, 0, 0.75],
      [0.5, 0.45, 0, 0.7],
    ].map(([x, y, z, r], i) => (
      <mesh key={i} position={[x, y, z]}>
        <sphereGeometry args={[r, 12, 10]} />
        <meshBasicMaterial color="#ffffff" />
      </mesh>
    ))}
  </group>
);

/** Road strip along x with dashed centre line. */
export const Road: React.FC<{ z?: number; width?: number; length?: number; x?: number }> = ({ z = 0, width = 6, length = 120, x = 0 }) => (
  <group position={[x, 0.01, z]}>
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
      <planeGeometry args={[length, width]} />
      <meshToonMaterial color="#8d939c" />
    </mesh>
    {Array.from({ length: Math.floor(length / 4) }).map((_, i) => (
      <Flat key={i} geo={<planeGeometry args={[1.6, 0.15]} />} color="#f2c230" position={[-length / 2 + i * 4, 0.01, 0]} rotation={[-Math.PI / 2, 0, 0]} />
    ))}
  </group>
);

export const Sign: React.FC<{ position: V3; rotY?: number; color?: string }> = ({ position, rotY = 0, color = "#2b2b30" }) => (
  <group position={position} rotation={[0, rotY, 0]}>
    <T geo={<cylinderGeometry args={[0.06, 0.06, 2.2, 8]} />} color="#7b8088" position={[0, 1.1, 0]} outline={0} />
    <T geo={<boxGeometry args={[1.4, 0.9, 0.1]} />} color={color} position={[0, 2.4, 0]} outline={0.02} />
  </group>
);
