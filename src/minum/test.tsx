import React from "react";
import { AbsoluteFill } from "remotion";
import { Mira, P } from "./mira";
export const MiraTest: React.FC = () => {
  const items: [string, any][] = [
    ["shirt", { outfit: { kind: "shirt", top: "#BFE3FF", bottom: "#2F3A66", bottomKind: "skirt" }, ex: { eyes: "squint", brow: "worried", mouth: "frown", crack: 1, dull: 0.5 }, armL: P.cheek, armR: P.hold }],
    ["blazer", { outfit: { kind: "blazer", top: "#FFFFFF", second: "#2F6F8F", bottom: "#2F3A66", bottomKind: "pants" }, ex: { eyes: "wide", brow: "up", mouth: "o" }, armL: P.point, armR: P.hip }],
    ["cardigan", { outfit: { kind: "cardigan", top: "#FFF4E6", second: "#7FD6C0", bottom: "#C07A4A", bottomKind: "skirt" }, ex: { eyes: "side", brow: "flat", mouth: "wavy", blush: 1 }, armL: P.chin, armR: P.drink }],
    ["robe", { outfit: { kind: "robe", top: "#E7F6FF", second: "#7FC8E8" }, turban: true, ex: { eyes: "closed", mouth: "smile", drops: 1, cream: 0.8 }, armL: P.shrug, armR: P.shrug, legs: "none" }],
    ["hoodie", { outfit: { kind: "hoodie", top: "#FFC93C", bottom: "#3D4A80", bottomKind: "pants" }, ex: { eyes: "happy", mouth: "laugh" }, armL: P.thumb, armR: P.wave, legs: "walk", walk: 1 }],
    ["tee", { outfit: { kind: "tee", top: "#FF8FB5", bottom: "#3D4A80", bottomKind: "skirt" }, ex: { eyes: "open", brow: "angry", mouth: "teeth", gx: -10 }, armL: P.cover, armR: P.chest, band: "#FF8FB5" }],
  ];
  return (
    <AbsoluteFill style={{ background: "#EAF7FF" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        {items.map(([n, pr], i) => (
          <g key={n} transform={`translate(${200 + (i % 3) * 340} ${380 + Math.floor(i / 3) * 900}) scale(0.62)`}>
            <Mira t={1} id={n} {...pr} />
          </g>
        ))}
      </svg>
    </AbsoluteFill>
  );
};
