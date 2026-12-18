import React from "react";
import { AbsoluteFill } from "remotion";
import { SANS } from "../cakey/kit";
import { Sari } from "./Sari";
const L: [string, string, string, any][] = [
  ["shock", "nose", "tee", { outfit: "tee", top: "#7FD1C1", print: "heart" }],
  ["happy", "thumb", "pajama", { outfit: "pajama", top: "#9DB7FF" }],
  ["worry", "chin", "robe", { outfit: "robe", top: "#FFD1DC" }],
  ["angry", "stop", "tank", { outfit: "tank", top: "#FF9F68" }],
  ["shy", "mouth", "dress", { outfit: "dress", top: "#FFB3C7" }],
  ["think", "point", "knit", { outfit: "knit", top: "#F4C26B" }],
  ["cry", "cheeks", "hoodie", { outfit: "hoodie", top: "#B9A7F5" }],
  ["smug", "peace", "blazer", { outfit: "blazer", top: "#fff" }],
  ["disgust", "facepalm", "tee", { outfit: "tee", top: "#FFE08A", print: "stripe" }],
  ["laugh", "shrug", "cardigan", { outfit: "cardigan", top: "#FFF4E6" }],
  ["pain", "fists", "apron", { outfit: "apron", top: "#E0F3FF" }],
  ["lick", "lip", "tee", { outfit: "tee", top: "#FF8FA3", print: "dots" }],
];
export const SariTest: React.FC = () => (
  <AbsoluteFill style={{ background: "#FFF6EE" }}>
    <svg width={1080} height={1920}>
      {L.map(([e, p, n, o], i) => (
        <g key={i} transform={`translate(${180 + (i % 3) * 360} ${270 + Math.floor(i / 3) * 450})`}>
          <g transform="scale(0.62)">
            <Sari t={1} exp={e} pose={p} o={o} id={`t${i}`} />
          </g>
          <text y={-170} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={26}>{`${e} · ${p} · ${n}`}</text>
        </g>
      ))}
    </svg>
  </AbsoluteFill>
);
