import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";

// Tes 3D: Sari dari primitif three.js, kamera orbit, lampu + bayangan. 10 dtk.
const SKIN = "#F5CBB0";
const HAIR = "#2A1B1A";
const TOP = "#9FD7F2";
const BG = "#FFE8EE";

const Pimple: React.FC<{ p: [number, number, number]; glow: number }> = ({ p, glow }) => (
  <group position={p}>
    <mesh castShadow>
      <sphereGeometry args={[0.045, 24, 24]} />
      <meshStandardMaterial color="#E4524F" roughness={0.35} emissive="#FF2A2A" emissiveIntensity={glow} />
    </mesh>
    <mesh position={[0, 0.012, 0.03]}>
      <sphereGeometry args={[0.014, 12, 12]} />
      <meshStandardMaterial color="#FFF3D6" roughness={0.3} />
    </mesh>
  </group>
);

const Eye: React.FC<{ x: number; blink: number; look: [number, number] }> = ({ x, blink, look }) => (
  <group position={[x, 0.06, 0.42]}>
    <mesh scale={[1, Math.max(0.08, blink), 0.6]}>
      <sphereGeometry args={[0.085, 32, 32]} />
      <meshStandardMaterial color="#ffffff" roughness={0.2} />
    </mesh>
    <mesh position={[look[0] * 0.03, look[1] * 0.03, 0.05]} scale={[1, Math.max(0.08, blink), 0.5]}>
      <sphereGeometry args={[0.052, 32, 32]} />
      <meshStandardMaterial color="#3A2418" roughness={0.15} />
    </mesh>
    <mesh position={[look[0] * 0.03 + 0.016, look[1] * 0.03 + 0.016, 0.085]} scale={[1, Math.max(0.08, blink), 1]}>
      <sphereGeometry args={[0.014, 12, 12]} />
      <meshBasicMaterial color="#fff" />
    </mesh>
    <mesh position={[0, 0.115, 0.01]} rotation={[0, 0, x > 0 ? -0.08 : 0.08]}>
      <boxGeometry args={[0.17, 0.018, 0.03]} />
      <meshStandardMaterial color={HAIR} />
    </mesh>
  </group>
);

const Girl: React.FC<{ t: number }> = ({ t }) => {
  const bob = Math.sin(t * 2.2) * 0.012;
  const tilt = Math.sin(t * 1.3) * 0.06;
  const turn = Math.sin(t * 0.9) * 0.18;
  const bl = (t * 0.55) % 1;
  const blink = bl > 0.94 ? 1 - Math.sin(((bl - 0.94) / 0.06) * Math.PI) * 0.95 : 1;
  const glow = 0.25 + 0.35 * (0.5 + 0.5 * Math.sin(t * 5));
  const show = (a: number) => interpolate(t, [a, a + 0.35], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.back(2.5)) });
  return (
    <group position={[0, bob, 0]}>
      {/* badan */}
      <mesh position={[0, -0.82, 0]} scale={[1.35, 1, 0.8]} castShadow>
        <capsuleGeometry args={[0.4, 0.4, 16, 32]} />
        <meshStandardMaterial color={TOP} roughness={0.7} />
      </mesh>
      <mesh position={[0, -0.38, 0]} castShadow>
        <cylinderGeometry args={[0.13, 0.15, 0.3, 24]} />
        <meshStandardMaterial color={SKIN} roughness={0.6} />
      </mesh>
      <mesh position={[0, -0.9, 0.42]} rotation={[0, 0, 0]} scale={[1, 1, 0.3]}>
        <sphereGeometry args={[0.1, 24, 24]} />
        <meshStandardMaterial color="#F28FA8" roughness={0.5} />
      </mesh>
      {/* kepala */}
      <group rotation={[0, turn, tilt]} position={[0, 0.1, 0]}>
        <mesh castShadow scale={[1, 1.06, 1]}>
          <sphereGeometry args={[0.46, 64, 64]} />
          <meshStandardMaterial color={SKIN} roughness={0.55} />
        </mesh>
        {/* rambut */}
        <mesh position={[0, 0.07, -0.05]} scale={[1.07, 1.06, 1.05]} castShadow>
          <sphereGeometry args={[0.46, 64, 64, 0, Math.PI * 2, 0, Math.PI * 0.52]} />
          <meshStandardMaterial color={HAIR} roughness={0.4} />
        </mesh>
        <mesh position={[0, -0.12, -0.2]} scale={[1.05, 1.15, 0.8]}>
          <sphereGeometry args={[0.44, 48, 48]} />
          <meshStandardMaterial color={HAIR} roughness={0.4} />
        </mesh>
        {/* poni */}
        <mesh position={[0, 0.4, 0.2]} scale={[1.0, 0.32, 0.5]} rotation={[0.7, 0, 0]}>
          <sphereGeometry args={[0.4, 48, 32]} />
          <meshStandardMaterial color={HAIR} roughness={0.4} />
        </mesh>
        <Eye x={-0.17} blink={blink} look={[Math.sin(t * 0.8), 0.2]} />
        <Eye x={0.17} blink={blink} look={[Math.sin(t * 0.8), 0.2]} />
        {/* pipi */}
        {[-0.28, 0.28].map((x) => (
          <mesh key={x} position={[x, -0.1, 0.36]} scale={[1, 0.6, 0.3]}>
            <sphereGeometry args={[0.09, 24, 24]} />
            <meshStandardMaterial color="#F59AA5" roughness={0.8} transparent opacity={0.8} />
          </mesh>
        ))}
        {/* mulut */}
        <mesh position={[0, -0.2, 0.43]} rotation={[0, 0, Math.PI]}>
          <torusGeometry args={[0.055, 0.012, 12, 24, Math.PI]} />
          <meshStandardMaterial color="#B5474E" />
        </mesh>
        {/* hidung */}
        <mesh position={[0, -0.06, 0.46]}>
          <sphereGeometry args={[0.022, 16, 16]} />
          <meshStandardMaterial color="#E9AE91" />
        </mesh>
        {/* jerawat di dahi, muncul satu-satu */}
        {([[-0.15, 0.2, 0.39], [0.04, 0.25, 0.4], [0.17, 0.17, 0.4]] as [number, number, number][]).map((p, i) => (
          <group key={i} scale={show(1.2 + i * 0.5)}>
            <Pimple p={p} glow={glow} />
          </group>
        ))}
      </group>
    </group>
  );
};

const Scene: React.FC<{ t: number }> = ({ t }) => {
  const ang = interpolate(t, [0, 10], [-0.5, 0.5], { easing: Easing.inOut(Easing.sin) });
  const dist = interpolate(t, [0, 3, 10], [4.6, 3.6, 3.0], { easing: Easing.inOut(Easing.cubic) });
  const camY = interpolate(t, [0, 6, 10], [0.2, 0.28, 0.12]);
  return (
    <group>
      <PerspectiveCam ang={ang} dist={dist} y={camY} />
      <ambientLight intensity={0.9} />
      <hemisphereLight args={["#ffffff", "#FFC9D8", 0.7]} />
      <directionalLight position={[2, 3, 3]} intensity={2.4} castShadow shadow-mapSize={[1024, 1024]} />
      <directionalLight position={[-3, 1, -2]} intensity={1.2} color="#9FD7F2" />
      <Girl t={t} />
      <mesh position={[0, -1.55, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <circleGeometry args={[2.2, 64]} />
        <meshStandardMaterial color="#FFD1DE" roughness={0.9} />
      </mesh>
    </group>
  );
};

const PerspectiveCam: React.FC<{ ang: number; dist: number; y: number }> = ({ ang, dist, y }) => {
  const ref = React.useRef<THREE.PerspectiveCamera>(null);
  React.useLayoutEffect(() => {
    const c = ref.current;
    if (!c) return;
    c.position.set(Math.sin(ang) * dist, y + 0.1, Math.cos(ang) * dist);
    c.lookAt(0, y - 0.05, 0);
    c.updateProjectionMatrix();
  });
  return <perspectiveCamera ref={ref} fov={32} near={0.1} far={50} />;
};

export const Sari3D: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const lab = (a: number, b: number) => interpolate(t, [a, a + 0.25, b - 0.25, b], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 35%, #fff 0%, ${BG} 70%, #FFC9D8 100%)` }}>
      <ThreeCanvas width={width} height={height} shadows camera={{ position: [0, 0.3, 3.6], fov: 32 }} gl={{ antialias: true }}>
        <Scene t={t} />
      </ThreeCanvas>
      <div style={{ position: "absolute", top: 120, width: "100%", textAlign: "center", fontFamily: "Montserrat, sans-serif", fontWeight: 900, fontSize: 64, color: "#2A1B1A", opacity: lab(0.3, 9.8) }}>
        JERAWAT DI DAHI?
      </div>
      <div style={{ position: "absolute", bottom: 150, width: "100%", textAlign: "center", fontFamily: "Montserrat, sans-serif", fontWeight: 800, fontSize: 40, color: "#E4524F", opacity: lab(4, 9.8) }}>
        tes 3D · kamera orbit
      </div>
    </AbsoluteFill>
  );
};
