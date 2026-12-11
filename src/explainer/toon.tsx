// Toon building blocks: cel-shaded material + inverted-hull black outline.
import React, { useMemo } from "react";
import * as THREE from "three";

let gradient: THREE.DataTexture | null = null;
const gradientMap = () => {
  if (gradient) return gradient;
  // 3 tones: shadow, mid, lit -> the flat "cartoon" look
  const data = new Uint8Array([90, 90, 90, 255, 175, 175, 175, 255, 255, 255, 255, 255]);
  gradient = new THREE.DataTexture(data, 3, 1, THREE.RGBAFormat);
  gradient.minFilter = THREE.NearestFilter;
  gradient.magFilter = THREE.NearestFilter;
  gradient.needsUpdate = true;
  return gradient;
};

const outlineMat = new THREE.MeshBasicMaterial({ color: "#151515", side: THREE.BackSide });

type V3 = [number, number, number];

export const ToonMat: React.FC<{ color: string }> = ({ color }) => (
  <meshToonMaterial color={color} gradientMap={gradientMap()} />
);

/** One cel-shaded mesh with an optional outline shell. */
export const T: React.FC<{
  geo: React.ReactElement;
  color: string;
  position?: V3;
  rotation?: V3;
  scale?: V3 | number;
  outline?: number; // outline thickness in world units, 0 = none
  shadow?: boolean;
}> = ({ geo, color, position, rotation, scale, outline = 0.03, shadow = true }) => {
  const s: V3 = typeof scale === "number" ? [scale, scale, scale] : scale ?? [1, 1, 1];
  // Outline = same geometry, slightly bigger, back faces only, flat black.
  const k = useMemo(() => {
    // approximate size to convert absolute thickness into scale factor
    return 1 + outline * 2.2;
  }, [outline]);
  return (
    <group position={position} rotation={rotation} scale={s}>
      <mesh castShadow={shadow} receiveShadow>
        {geo}
        <ToonMat color={color} />
      </mesh>
      {outline > 0 && (
        <mesh scale={[k, k, k]} material={outlineMat}>
          {geo}
        </mesh>
      )}
    </group>
  );
};

/** Flat unlit shape (face features, decals). */
export const Flat: React.FC<{
  geo: React.ReactElement;
  color: string;
  position?: V3;
  rotation?: V3;
  scale?: V3 | number;
}> = ({ geo, color, position, rotation, scale }) => (
  <mesh position={position} rotation={rotation} scale={scale as any}>
    {geo}
    <meshBasicMaterial color={color} side={THREE.DoubleSide} />
  </mesh>
);
