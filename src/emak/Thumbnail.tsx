import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { useHuruf } from "../spv/Adegan";

/** Sampul "1000 Sales vs 1000 Emak-Emak". Teks dan wajah ada di area 3:4 tengah (y 240-1680) supaya aman di profil TikTok. */
const g = (n: string) => staticFile(`sales-vs-emak/thumbnail/${n}`);
const tepi = (w: number): React.CSSProperties => ({ WebkitTextStroke: `${w}px #10131F`, paintOrder: "stroke fill", strokeLinejoin: "round" } as React.CSSProperties);
const teks: React.CSSProperties = { fontFamily: "Anton", lineHeight: 1, whiteSpace: "nowrap", filter: "drop-shadow(0 10px 8px rgba(0,0,0,.45))" };

export const ThumbnailEmak: React.FC = () => {
  useHuruf();
  return (
    <AbsoluteFill style={{ background: "#14213D", overflow: "hidden" }}>
      <Img src={g("latar.jpg")} style={{ position: "absolute", width: 1240, left: -80, top: -10, filter: "blur(2px) saturate(1.15)" }} />
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(20,70,190,.30) 0 47%, rgba(226,40,120,.26) 53% 100%)" }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(10,14,34,.80) 0, rgba(10,14,34,.55) 32%, rgba(10,14,34,0) 48%, rgba(10,14,34,0) 80%, rgba(10,14,34,.6) 100%)" }} />
      <Img src={g("tokoh.webp")} style={{ position: "absolute", width: 1121, left: -36, top: 143, filter: "drop-shadow(0 0 5px #fff) drop-shadow(0 0 5px #fff) drop-shadow(0 16px 22px rgba(0,0,0,.5))" }} />
      <div style={{ position: "absolute", top: 265, width: 1080, display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ ...teks, ...tepi(26), fontSize: 184, color: "#fff" }}>1000 <span style={{ color: "#6FB6FF" }}>SALES</span></div>
        <div style={{ ...teks, ...tepi(26), fontSize: 150, color: "#fff", marginTop: 16 }}>
          1000 <span style={{ color: "#FF7DB8" }}>EMAK-EMAK</span>
        </div>
      </div>
      <div style={{ ...teks, position: "absolute", left: 392, top: 742, width: 146, height: 146, borderRadius: 99, background: "#D3122E", border: "9px solid #fff", color: "#fff", fontSize: 86, display: "flex", alignItems: "center", justifyContent: "center", transform: "rotate(-6deg)" }}>VS</div>
      <div style={{ position: "absolute", top: 1490, width: 1080, display: "flex", justifyContent: "center" }}>
        <div style={{ ...teks, fontSize: 112, color: "#14213D", background: "#FFD52E", border: "10px solid #fff", borderRadius: 26, padding: "12px 44px 20px", transform: "rotate(-3deg)" }}>DITAWAR 50 RIBU?!</div>
      </div>
    </AbsoluteFill>
  );
};
