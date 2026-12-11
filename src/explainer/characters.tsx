// Detailed stick-figure character: round head, egg body, stick limbs.
import React, { useMemo } from "react";
import * as THREE from "three";
import { P, Flat, V3 } from "./toon";
import { M, std, tex } from "./materials";

export type Expr = "neutral" | "happy" | "smug" | "laugh" | "shock" | "sad" | "angry";
export type Hat = "cap" | "ranger" | "bald" | "hair" | "none";
export type Outfit = "overall" | "shirt" | "jacket";

// ------------------------------------------------------------------ face
const R = 0.4;
const onHead = (x: number, y: number, lift = 0.006) => {
  const z = Math.sqrt(Math.max(0, R * R - x * x - y * y)) + lift;
  return { position: [x, y, z] as V3, rotation: [-Math.asin(y / R), Math.asin(x / R), 0] as V3 };
};
const Feature: React.FC<{ x: number; y: number; geo: React.ReactElement; color?: string; rz?: number; scale?: V3; lift?: number; mat?: THREE.Material }> = ({ x, y, geo, color, rz = 0, scale, lift, mat }) => {
  const { position, rotation } = onHead(x, y, lift);
  return (
    <group position={position} rotation={rotation}>
      <Flat geo={geo} color={color} mat={mat} rotation={[0, 0, rz]} scale={scale} />
    </group>
  );
};

const blush = () =>
  new THREE.MeshBasicMaterial({ color: "#ff8f8f", transparent: true, opacity: 0.45, side: THREE.DoubleSide, depthWrite: false });
let blushMat: THREE.Material | null = null;

const Face: React.FC<{ expr: Expr; blink: boolean; glasses?: boolean }> = ({ expr, blink, glasses }) => {
  blushMat = blushMat ?? blush();
  const eyeY = 0.04;
  const eyeX = 0.13;
  const arc = (r: number, t = 0.017) => <torusGeometry args={[r, t, 8, 18, Math.PI]} />;
  const eye = (x: number) => {
    if (blink) return <Feature key={x} x={x} y={eyeY} geo={<planeGeometry args={[0.1, 0.022]} />} />;
    if (expr === "laugh" || expr === "happy") return <Feature key={x} x={x} y={eyeY - 0.02} geo={arc(0.05)} />;
    if (expr === "smug")
      return (
        <group key={x}>
          {/* half-closed: pupil with a flat lid on top */}
          <Feature x={x} y={eyeY - 0.01} geo={<circleGeometry args={[0.04, 20, Math.PI, Math.PI]} />} scale={[1.2, 1, 1]} />
          <Feature x={x} y={eyeY - 0.01} geo={<planeGeometry args={[0.12, 0.022]} />} lift={0.008} />
        </group>
      );
    if (expr === "angry") return <Feature key={x} x={x} y={eyeY} geo={<circleGeometry args={[0.034, 18]} />} scale={[1, 0.8, 1]} />;
    const r = expr === "shock" ? 0.052 : 0.038;
    return (
      <group key={x}>
        <Feature x={x} y={eyeY} geo={<circleGeometry args={[r, 20]} />} scale={[1, 1.3, 1]} />
        <Feature x={x + 0.014} y={eyeY + 0.022} geo={<circleGeometry args={[r * 0.32, 10]} />} mat={M.white()} lift={0.009} />
      </group>
    );
  };
  const brow = (x: number, side: number) => {
    const tilt = expr === "angry" ? side * 0.45 : expr === "smug" ? side * 0.22 : expr === "sad" ? -side * 0.42 : 0;
    const y = expr === "shock" ? 0.205 : 0.16;
    return <Feature key={"b" + x} x={x} y={y} geo={<capsuleGeometry args={[0.014, 0.1, 4, 8]} />} rz={Math.PI / 2 + tilt} />;
  };
  const mouth = () => {
    const y = -0.14;
    switch (expr) {
      case "happy":
        return <Feature x={0} y={y + 0.02} geo={arc(0.07)} rz={Math.PI} />;
      case "laugh":
        return (
          <group>
            <Feature x={0} y={y + 0.02} geo={<circleGeometry args={[0.095, 24, Math.PI, Math.PI]} />} color="#5e1b1b" />
            <Feature x={0} y={y - 0.035} geo={<circleGeometry args={[0.05, 16, Math.PI, Math.PI]} />} color="#e86a6a" lift={0.008} />
            <Feature x={0} y={y + 0.012} geo={<planeGeometry args={[0.15, 0.025]} />} mat={M.white()} lift={0.008} />
          </group>
        );
      case "shock":
        return <Feature x={0} y={y} geo={<circleGeometry args={[0.052, 18]} />} color="#3a1212" scale={[1, 1.3, 1]} />;
      case "sad":
        return <Feature x={0} y={y - 0.02} geo={arc(0.06)} />;
      case "smug":
        return <Feature x={0.04} y={y} geo={arc(0.06, 0.015)} rz={Math.PI + 0.35} scale={[1, 0.5, 1]} />;
      case "angry":
        return <Feature x={0} y={y - 0.02} geo={arc(0.055)} />;
      default:
        return <Feature x={0} y={y} geo={<capsuleGeometry args={[0.011, 0.08, 4, 8]} />} rz={Math.PI / 2} />;
    }
  };
  const cheeks = expr === "happy" || expr === "laugh";
  return (
    <group>
      {eye(-eyeX)}
      {eye(eyeX)}
      {brow(-eyeX, -1)}
      {brow(eyeX, 1)}
      {mouth()}
      {cheeks && [-0.22, 0.22].map((x) => <Feature key={x} x={x} y={-0.07} geo={<circleGeometry args={[0.055, 16]} />} mat={blushMat!} lift={0.004} />)}
      {glasses &&
        [-eyeX, eyeX].map((x) => (
          <Feature key={"g" + x} x={x} y={eyeY} geo={<torusGeometry args={[0.075, 0.012, 6, 24]} />} lift={0.03} />
        ))}
      {glasses && <Feature x={0} y={eyeY + 0.01} geo={<planeGeometry args={[0.07, 0.014]} />} lift={0.035} />}
    </group>
  );
};

// ------------------------------------------------------------------ body helpers
// Egg body: sphere r=0.3 scaled [1, 1.25, 0.85] centred at y=1.15.
const BY = 1.15, BRX = 0.3, BRY = 0.375, BRZ = 0.255;
const bodyZ = (x: number, y: number) => {
  const k = 1 - (x / BRX) ** 2 - ((y - BY) / BRY) ** 2;
  return k > 0 ? BRZ * Math.sqrt(k) : 0;
};
const onBody = (x: number, y: number, lift = 0.006) => {
  const z = bodyZ(x, y) + lift;
  // normal of the ellipsoid
  const n = new THREE.Vector3(x / (BRX * BRX), (y - BY) / (BRY * BRY), z / (BRZ * BRZ)).normalize();
  return { position: [x, y, z] as V3, rotation: [-Math.asin(n.y), Math.atan2(n.x, n.z), 0] as V3 };
};
const OnBody: React.FC<{ x: number; y: number; lift?: number; children: React.ReactNode }> = ({ x, y, lift, children }) => {
  const { position, rotation } = onBody(x, y, lift);
  return (
    <group position={position} rotation={rotation}>
      {children}
    </group>
  );
};

const Strap: React.FC<{ from: [number, number]; to: [number, number]; mat: THREE.Material }> = ({ from, to, mat }) => {
  const geo = useMemo(() => {
    const pts: THREE.Vector3[] = [];
    for (let i = 0; i <= 12; i++) {
      const t = i / 12;
      const x = from[0] + (to[0] - from[0]) * t;
      const y = from[1] + (to[1] - from[1]) * t;
      pts.push(new THREE.Vector3(x, y, bodyZ(x, y) + 0.012));
    }
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.022, 6, false);
  }, [from, to]);
  return <mesh geometry={geo} material={mat} castShadow />;
};

// ------------------------------------------------------------------ hats
const CapHat: React.FC<{ color: string; logo?: string }> = ({ color, logo = "G" }) => {
  const m = std(color, { rough: 0.6, map: tex.fabric(color) });
  const dark = std(shade(color, 0.6), { rough: 0.7 });
  return (
    <group>
      <P geo={<sphereGeometry args={[0.415, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2.25]} />} mat={m} position={[0, 0.05, 0]} outline={0.02} />
      {/* seams */}
      {[0, 1, 2].map((i) => (
        <mesh key={i} position={[0, 0.05, 0]} rotation={[0, (i * Math.PI) / 3, 0]} material={dark}>
          <torusGeometry args={[0.417, 0.005, 4, 40, Math.PI]} />
        </mesh>
      ))}
      <P geo={<sphereGeometry args={[0.035, 12, 8]} />} mat={m} position={[0, 0.465, 0]} />
      {/* front logo patch */}
      <mesh position={[0, 0.24, 0.335]} rotation={[-0.6, 0, 0]}>
        <circleGeometry args={[0.1, 28]} />
        <meshStandardMaterial map={tex.logo(logo, "#ffffff", color)} roughness={0.6} />
      </mesh>
      {/* brim: curved, darker underside */}
      <group position={[0, 0.12, 0.33]} rotation={[0.12, 0, 0]}>
        <P geo={<cylinderGeometry args={[0.26, 0.26, 0.035, 32, 1, false, Math.PI / 2, Math.PI]} />} mat={m} scale={[1.35, 1, 1]} outline={0.04} />
        <P geo={<cylinderGeometry args={[0.255, 0.255, 0.01, 32, 1, false, Math.PI / 2, Math.PI]} />} mat={dark} position={[0, -0.02, 0]} scale={[1.33, 1, 1]} />
      </group>
    </group>
  );
};

const shade = (hex: string, k: number) => {
  const c = new THREE.Color(hex);
  c.multiplyScalar(k);
  return "#" + c.getHexString();
};

// ------------------------------------------------------------------ character
export type CharacterProps = {
  position?: V3;
  rotY?: number;
  body?: string;
  shirt?: string; // under-shirt / sleeve colour
  outfit?: Outfit;
  hatColor?: string;
  hat?: Hat;
  logo?: string;
  glasses?: boolean;
  expr?: Expr;
  walk?: number;
  hold?: "none" | "cup" | "gallon" | "paper";
  armUp?: number;
  bob?: number;
  blink?: boolean;
  scale?: number;
  steam?: number; // frame, animates cup steam
};

export const Character: React.FC<CharacterProps> = ({
  position = [0, 0, 0],
  rotY = 0,
  body = "#2f5fa8",
  shirt,
  outfit = "overall",
  hatColor = "#d83a2e",
  hat = "cap",
  logo,
  glasses = false,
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
  const lean = bob ? Math.sin(bob * 0.5) * 0.06 : walk ? 0.05 : 0;
  const LEG = std("#25314d", { rough: 0.6 });
  const shirtCol = shirt ?? (outfit === "overall" ? "#e9e4da" : body);
  const bodyMat = std(body, { rough: 0.75, map: tex.fabric(body) });
  const sleeveMat = std(shirtCol, { rough: 0.75, map: tex.fabric(shirtCol) });
  const strapMat = std(shade(body, 0.45), { rough: 0.6 });
  const skin = M.skin();
  const shoe = std("#2a2522", { rough: 0.45, clearcoat: 0.5 });
  const sole = std("#f2efe8", { rough: 0.8 });
  const btn = std("#f4f1ea", { rough: 0.3, clearcoat: 1 });
  return (
    <group position={position} rotation={[0, rotY, 0]} scale={scale}>
      <group position={[0, lift + bounce, 0]} rotation={[lean, 0, 0]}>
        {/* legs + shoes */}
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.11, 0.86, 0]} rotation={[s * swing, 0, 0]}>
            <P geo={<cylinderGeometry args={[0.034, 0.03, 0.82, 10]} />} mat={LEG} position={[0, -0.41, 0]} />
            <group position={[0, -0.84, 0.05]}>
              <P geo={<sphereGeometry args={[0.075, 16, 12]} />} mat={shoe} scale={[0.95, 0.6, 1.6]} outline={0.05} />
              <P geo={<cylinderGeometry args={[0.075, 0.075, 0.025, 16]} />} mat={sole} position={[0, -0.035, 0]} scale={[0.95, 1, 1.6]} />
            </group>
          </group>
        ))}
        {/* body */}
        <P geo={<sphereGeometry args={[0.3, 40, 28]} />} mat={bodyMat} position={[0, BY, 0]} scale={[1, 1.25, 0.85]} outline={0.025} />
        {/* neck collar of under-shirt */}
        <P geo={<torusGeometry args={[0.1, 0.03, 8, 20]} />} mat={sleeveMat} position={[0, 1.5, 0]} rotation={[Math.PI / 2, 0, 0]} />
        {outfit === "overall" && (
          <group>
            <Strap from={[-0.2, 1.42]} to={[0.17, 0.92]} mat={strapMat} />
            <Strap from={[0.2, 1.42]} to={[-0.17, 0.92]} mat={strapMat} />
            {[-0.17, 0.17].map((x) => (
              <OnBody key={x} x={x} y={0.95} lift={0.02}>
                <P geo={<cylinderGeometry args={[0.025, 0.025, 0.012, 12]} />} mat={M.chrome()} rotation={[Math.PI / 2, 0, 0]} />
              </OnBody>
            ))}
            <OnBody x={-0.1} y={1.16} lift={0.008}>
              <P geo={<boxGeometry args={[0.13, 0.11, 0.01]} />} mat={std(shade(body, 0.8))} />
            </OnBody>
          </group>
        )}
        {outfit !== "overall" && (
          <group>
            {[1.36, 1.22, 1.08, 0.95].map((y) => (
              <OnBody key={y} x={0} y={y} lift={0.008}>
                <P geo={<cylinderGeometry args={[0.02, 0.02, 0.012, 12]} />} mat={btn} rotation={[Math.PI / 2, 0, 0]} />
              </OnBody>
            ))}
            <OnBody x={-0.13} y={1.24} lift={0.006}>
              <P geo={<boxGeometry args={[0.11, 0.1, 0.008]} />} mat={std(shade(body, 0.82))} />
              <P geo={<boxGeometry args={[0.12, 0.03, 0.012]} />} mat={std(shade(body, 0.7))} position={[0, 0.05, 0.002]} />
            </OnBody>
            {/* lapels */}
            {[-1, 1].map((s) => (
              <OnBody key={"l" + s} x={s * 0.06} y={1.42} lift={0.01}>
                <P geo={<coneGeometry args={[0.06, 0.12, 3]} />} mat={std(outfit === "jacket" ? shade(body, 0.7) : "#f4f1ea")} rotation={[0, 0, Math.PI + s * 0.4]} scale={[1, 1, 0.15]} />
              </OnBody>
            ))}
          </group>
        )}
        {/* belt */}
        <P geo={<torusGeometry args={[0.24, 0.022, 8, 40]} />} mat={std("#3b2a1e", { rough: 0.5 })} position={[0, 0.9, 0]} rotation={[Math.PI / 2, 0, 0]} scale={[1, 0.84, 1]} />
        <P geo={<boxGeometry args={[0.07, 0.05, 0.02]} />} mat={M.chrome()} position={[0, 0.9, 0.205]} />
        {/* arms */}
        {[-1, 1].map((s) => {
          const up = s === 1 ? armUp : 0;
          const holding = hold !== "none" && s === 1;
          const rx = holding ? -1.1 : -s * swing * 0.8 - up * 2.4;
          return (
            <group key={"a" + s} position={[s * 0.27, 1.34, 0]} rotation={[rx, 0, s * (0.25 + up * 0.2)]}>
              <P geo={<cylinderGeometry args={[0.055, 0.045, 0.14, 12]} />} mat={sleeveMat} position={[0, -0.04, 0]} />
              <P geo={<cylinderGeometry args={[0.03, 0.028, 0.52, 10]} />} mat={LEG} position={[0, -0.3, 0]} />
              <P geo={<sphereGeometry args={[0.055, 14, 10]} />} mat={skin} position={[0, -0.57, 0]} outline={0.06} />
              {holding && hold === "cup" && (
                <group position={[0, -0.6, 0.06]} rotation={[1.1, 0, 0]}>
                  <P geo={<cylinderGeometry args={[0.075, 0.062, 0.16, 20]} />} mat={std("#fbfbf8", { rough: 0.25, clearcoat: 1 })} outline={0.04} />
                  <P geo={<cylinderGeometry args={[0.077, 0.077, 0.035, 20]} />} mat={std("#c0392b")} position={[0, 0.02, 0]} />
                  <P geo={<torusGeometry args={[0.035, 0.012, 6, 12]} />} mat={std("#fbfbf8")} position={[0.085, 0, 0]} />
                  <P geo={<cylinderGeometry args={[0.068, 0.068, 0.005, 20]} />} mat={std("#5b3416", { rough: 0.15 })} position={[0, 0.075, 0]} />
                </group>
              )}
              {holding && hold === "gallon" && <Gallon position={[0, -0.85, 0.15]} rotation={[1.1, 0, 0]} />}
              {holding && hold === "paper" && (
                <group position={[0, -0.62, 0.12]} rotation={[1.1, 0, 0]}>
                  <P geo={<boxGeometry args={[0.3, 0.38, 0.015]} />} mat={std("#9a6a3a")} outline={0.03} />
                  <P geo={<boxGeometry args={[0.26, 0.32, 0.01]} />} mat={std("#fafafa")} position={[0, -0.01, 0.012]} />
                </group>
              )}
            </group>
          );
        })}
        {/* head */}
        <group position={[0, 1.88, 0]}>
          <P geo={<sphereGeometry args={[0.4, 48, 32]} />} mat={skin} outline={0.02} />
          <Face expr={expr} blink={blink} glasses={glasses} />
          {hat === "cap" && <CapHat color={hatColor} logo={logo} />}
          {hat === "ranger" && (
            <group position={[0, 0.24, 0]}>
              <P geo={<cylinderGeometry args={[0.64, 0.66, 0.035, 40]} />} mat={std(hatColor, { map: tex.fabric(hatColor) })} outline={0.02} />
              <P geo={<cylinderGeometry args={[0.3, 0.36, 0.38, 24]} />} mat={std(hatColor, { map: tex.fabric(hatColor) })} position={[0, 0.2, 0]} outline={0.03} />
              <P geo={<cylinderGeometry args={[0.365, 0.365, 0.07, 24]} />} mat={std("#3a2a1c")} position={[0, 0.05, 0]} />
              <P geo={<boxGeometry args={[0.04, 0.12, 0.5]} />} mat={std(shade(hatColor, 0.7))} position={[0, 0.39, 0]} />
            </group>
          )}
          {hat === "bald" && (
            <group>
              <P geo={<sphereGeometry args={[0.41, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2.7]} />} mat={std(hatColor, { rough: 0.85, map: tex.fabric(hatColor) })} position={[0, 0.03, 0]} />
              {[-1, 1].map((s) => (
                <P key={s} geo={<sphereGeometry args={[0.13, 16, 12]} />} mat={std(hatColor, { rough: 0.9 })} position={[s * 0.36, 0.05, -0.05]} scale={[0.5, 1, 1.2]} />
              ))}
            </group>
          )}
          {hat === "hair" && (
            <group>
              <P geo={<sphereGeometry args={[0.425, 40, 16, 0, Math.PI * 2, 0, Math.PI / 2.1]} />} mat={std(hatColor, { rough: 0.5, clearcoat: 0.4 })} position={[0, 0.03, -0.03]} outline={0.02} />
              {[-0.18, -0.06, 0.06, 0.18].map((x, i) => (
                <P key={x} geo={<coneGeometry args={[0.08, 0.18, 8]} />} mat={std(hatColor, { rough: 0.5 })} position={[x, 0.26, 0.31]} rotation={[2.5, 0, (i - 1.5) * 0.15]} />
              ))}
            </group>
          )}
        </group>
      </group>
    </group>
  );
};

/** 19 L water gallon: translucent blue, ridges, cap, label. */
export const Gallon: React.FC<{ position?: V3; rotation?: V3; s?: number }> = ({ position, rotation, s = 1 }) => {
  const water = std("#6ec4f5", { rough: 0.08, clearcoat: 1, transparent: true, opacity: 0.88, env: 1.3 });
  return (
    <group position={position} rotation={rotation} scale={s}>
      <P geo={<cylinderGeometry args={[0.17, 0.17, 0.4, 24]} />} mat={water} position={[0, 0.22, 0]} outline={0.02} />
      <P geo={<sphereGeometry args={[0.17, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2]} />} mat={water} position={[0, 0.42, 0]} scale={[1, 0.5, 1]} />
      {[0.12, 0.32].map((y) => (
        <P key={y} geo={<torusGeometry args={[0.172, 0.012, 6, 28]} />} mat={water} position={[0, y, 0]} rotation={[Math.PI / 2, 0, 0]} />
      ))}
      <P geo={<cylinderGeometry args={[0.172, 0.172, 0.1, 24, 1, true]} />} mat={std("#ffffff", { rough: 0.5 })} position={[0, 0.22, 0]} />
      <P geo={<cylinderGeometry args={[0.055, 0.06, 0.09, 14]} />} mat={std("#1d5fae", { rough: 0.4 })} position={[0, 0.53, 0]} outline={0.05} />
    </group>
  );
};
