import React, { useEffect, useState } from "react";
import { AbsoluteFill, Img, continueRender, delayRender, staticFile } from "remotion";
import "@fontsource/montserrat/900.css";
import "@fontsource/anton/400.css";

// Area aman TikTok pada 1080x1920: jauh dari bar atas, tombol kanan, dan keterangan bawah.
export const AMAN = { kiri: 90, kanan: 150, atas: 180, bawah: 430 };

/** Tahan render sampai huruf selesai dimuat. */
export const useHuruf = () => {
  const [h] = useState(() => delayRender("huruf"));
  useEffect(() => {
    Promise.all(['900 84px "Montserrat"', '400 118px "Anton"'].map((f) => document.fonts.load(f))).then(() => continueRender(h));
  }, [h]);
};

/** Subtitle besar di atas kepala tokoh, jauh dari keterangan bawah dan tombol kanan TikTok. Kata di antara *bintang* diberi warna kuning. */
export const Subtitle: React.FC<{ teks: string; skala?: number }> = ({ teks, skala = 1 }) => (
  <div style={{ position: "absolute", left: AMAN.kiri, right: AMAN.kanan, top: 330, height: 250, display: "flex", alignItems: "center", justifyContent: "center" }}>
    <div
      style={{
        fontFamily: "Montserrat", fontWeight: 900, fontSize: 84, lineHeight: 1.08, textAlign: "center", color: "#fff", letterSpacing: -1,
        WebkitTextStroke: "18px #111318", paintOrder: "stroke fill", filter: "drop-shadow(0 8px 10px rgba(0,0,0,.45))", transform: `scale(${skala})`,
      } as React.CSSProperties}
    >
      {teks.split("*").map((t, i) => (<span key={i} style={{ color: i % 2 ? "#FFD52E" : "#fff" }}>{t}</span>))}
    </div>
  </div>
);

const Jam: React.FC<{ mundur: number }> = ({ mundur }) => (
  <svg width={430} height={430} viewBox="-215 -215 430 430" style={{ filter: "drop-shadow(0 16px 30px rgba(0,0,0,.5))" }}>
    <circle r={200} fill="#FDFBF4" stroke="#D3122E" strokeWidth={24} />
    {Array.from({ length: 12 }, (_, i) => (<rect key={i} x={-6} y={-172} width={12} height={i % 3 ? 20 : 36} rx={4} fill="#1B1E25" transform={`rotate(${i * 30})`} />))}
    <path d="M 118 -72 A 138 138 0 1 0 128 52" fill="none" stroke="#D3122E" strokeWidth={18} strokeLinecap="round" />
    <path d="M 84 -92 L 142 -98 L 132 -36 Z" fill="#D3122E" />
    <rect x={-9} y={-92} width={18} height={106} rx={9} fill="#1B1E25" transform={`rotate(${-90 * mundur + 90})`} />
    <rect x={-6} y={-140} width={12} height={156} rx={6} fill="#1B1E25" transform={`rotate(${-1080 * mundur})`} />
    <circle r={16} fill="#D3122E" />
  </svg>
);

export const TigaJam: React.FC<{ mundur: number }> = ({ mundur }) => (
  <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 42%, rgba(20,26,44,.50), rgba(8,10,18,.88))", alignItems: "center" }}>
    <div style={{ position: "absolute", top: 480 }}><Jam mundur={mundur} /></div>
    <div style={{ position: "absolute", top: 980, fontFamily: "Anton", color: "#FFD52E", fontSize: 210, lineHeight: 1, textShadow: "0 10px 0 rgba(0,0,0,.45)" }}>3 JAM</div>
    <div style={{ position: "absolute", top: 1205, fontFamily: "Anton", color: "#fff", fontSize: 118, lineHeight: 1.1, letterSpacing: 2, textShadow: "0 8px 0 rgba(0,0,0,.45)" }}>SEBELUMNYA</div>
  </AbsoluteFill>
);

const Pikap: React.FC<{ warna: string }> = ({ warna }) => (
  <svg width={170} height={96} viewBox="0 0 170 96">
    <path d="M6 74 V44 H92 V14 Q92 8 98 8 H128 Q134 8 137 14 L150 42 L160 47 Q164 50 164 56 V74 Z" fill={warna} stroke="#15181F" strokeWidth={5} strokeLinejoin="round" />
    <path d="M102 18 H126 L137 41 H102 Z" fill="#BFE3F2" stroke="#15181F" strokeWidth={4} strokeLinejoin="round" />
    {[36, 134].map((x) => (<g key={x}><circle cx={x} cy={76} r={17} fill="#15181F" /><circle cx={x} cy={76} r={7} fill="#D5DAE0" /></g>))}
  </svg>
);

/** Balon pikiran bapak: dua pikap. */
export const DuaPikap: React.FC<{ skala?: number }> = ({ skala = 1 }) => (
  <div style={{ position: "absolute", left: 40, top: 560, transform: `scale(${skala * 0.82})`, transformOrigin: "35% 100%", filter: "drop-shadow(0 10px 16px rgba(0,0,0,.35))" }}>
    <div style={{ background: "#fff", borderRadius: 60, padding: "30px 34px", display: "flex", gap: 16 }}><Pikap warna="#F4F5F7" /><Pikap warna="#D3122E" /></div>
    <div style={{ position: "absolute", left: 120, top: 172, width: 40, height: 40, borderRadius: 40, background: "#fff" }} />
    <div style={{ position: "absolute", left: 158, top: 222, width: 24, height: 24, borderRadius: 24, background: "#fff" }} />
  </div>
);

export const Gambar: React.FC<{ nama: string; gaya?: React.CSSProperties }> = ({ nama, gaya }) => (
  <AbsoluteFill><Img src={staticFile(`spv-kambing/adegan/${nama}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", ...gaya }} /></AbsoluteFill>
);
