import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

// Sampul TikTok 1080x1920. Judul ada di dalam potongan 3:4 tengah (y 240-1680) supaya tetap terbaca di halaman profil.
const Baris: React.FC<{ teks: string; besar: number; warna: string; tinta: string; miring: number; geser?: number }> = ({ teks, besar, warna, tinta, miring, geser = 0 }) => (
  <div style={{ background: warna, color: tinta, fontFamily: "Montserrat", fontWeight: 900, fontSize: besar, lineHeight: 1, letterSpacing: -2, padding: "18px 34px 20px", borderRadius: 22, whiteSpace: "nowrap", transform: `rotate(${miring}deg) translateY(${geser}px)`, boxShadow: "0 12px 26px rgba(0,0,0,.32)" }}>{teks}</div>
);
export const SampulJoget: React.FC = () => (
  <AbsoluteFill style={{ background: "#fff" }}>
    <Img src={staticFile("joget-closing/sampul-latar.png")} style={{ width: 1080, height: 1920 }} />
    <AbsoluteFill style={{ background: "linear-gradient(rgba(10,14,24,.42), rgba(10,14,24,0) 34%)" }} />
    <div style={{ position: "absolute", top: 285, width: 1080, display: "flex", flexDirection: "column", alignItems: "center" }}>
      <Baris teks="CLOSING 1 UNIT," besar={78} warna="#fff" tinta="#14181F" miring={-3} />
      <Baris teks="JOGET SEKANTOR!" besar={92} warna="#FFD21F" tinta="#14181F" miring={-3} geser={-6} />
    </div>
  </AbsoluteFill>
);
