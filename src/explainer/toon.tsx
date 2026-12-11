// Mesh helpers: shaded PBR part + optional cartoon outline (inverted hull).
import React from "react";
import * as THREE from "three";
import { M, std } from "./materials";

export type V3 = [number, number, number];

/** A shaded part. `mat` = material (from materials.ts) or a colour string. */
export const P: React.FC<{
  geo: React.ReactElement;
  mat: THREE.Material | string;
  position?: V3;
  rotation?: V3;
  scale?: V3 | number;
  outline?: number; // relative outline thickness (0.03 = 3 % bigger shell), 0 = none
  shadow?: boolean;
}> = ({ geo, mat, position, rotation, scale, outline = 0, shadow = true }) => {
  const material = typeof mat === "string" ? std(mat) : mat;
  const s: V3 = typeof scale === "number" ? [scale, scale, scale] : scale ?? [1, 1, 1];
  const k = 1 + outline;
  return (
    <group position={position} rotation={rotation} scale={s}>
      <mesh castShadow={shadow} receiveShadow material={material}>
        {geo}
      </mesh>
      {outline > 0 && (
        <mesh scale={[k, k, k]} material={M.outline()}>
          {geo}
        </mesh>
      )}
    </group>
  );
};

/** Unlit decal / face feature. */
export const Flat: React.FC<{
  geo: React.ReactElement;
  color?: string;
  mat?: THREE.Material;
  position?: V3;
  rotation?: V3;
  scale?: V3 | number;
}> = ({ geo, color, mat, position, rotation, scale }) => (
  <mesh position={position} rotation={rotation} scale={scale as any} material={mat ?? (color ? undefined : M.ink())}>
    {geo}
    {!mat && color && <meshBasicMaterial color={color} side={THREE.DoubleSide} />}
  </mesh>
);
