import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame } from "remotion";
import { Subtitle, useHuruf } from "../spv/Adegan";

/** Satu gambar per adegan untuk persetujuan. Angka = frame mulai di video. Teks dari transkrip vo-joget-closing.wav. */
export const ADEGAN: { mulai: number; teks?: string }[] = [
  { mulai: 0, teks: "Pak, saya *nggak bisa berhenti!*" },
  { mulai: 120, teks: "badannya *joget sendiri*" },
  { mulai: 255, teks: "Mas, kamu *mabuk?*" },
  { mulai: 300, teks: "*Closing*, Pak!" },
  { mulai: 390, teks: "Dio! Rapat yang *sopan!*" },
  { mulai: 480, teks: "Bulan ini, saya *sepuluh SPK*, Pak" },
  { mulai: 555 },
  { mulai: 645, teks: "Kok kamu *nggak joget?*" },
  { mulai: 690, teks: "Jogetnya *di dalam hati*, Pak" },
  { mulai: 735 },
  { mulai: 810, teks: "Itu *senam lansia*, Hendra" },
  { mulai: 870 },
  { mulai: 960, teks: "Kamu jual *berapa?!*" },
  { mulai: 990, teks: "*Dua belas*, Pak. Sambil *ngepel*" },
  { mulai: 1050 },
  { mulai: 1125 },
  { mulai: 1140 },
  { mulai: 1215 },
];

const Pesan: React.FC<{ teks: string; jam: string; baru?: boolean }> = ({ teks, jam, baru }) => (
  <div style={{ alignSelf: "flex-start", maxWidth: 770, background: "#fff", borderRadius: "14px 44px 44px 44px", padding: "26px 38px 20px", boxShadow: "0 4px 10px rgba(0,0,0,.14)", border: baru ? "6px solid #FFD52E" : "6px solid #fff" }}>
    <div style={{ fontFamily: "Montserrat", fontWeight: 900, fontSize: 62, lineHeight: 1.12, whiteSpace: "nowrap", letterSpacing: -1, color: "#14181F" }}>{teks}</div>
    <div style={{ fontFamily: "Montserrat", fontWeight: 900, fontSize: 26, color: "#8B94A1", textAlign: "right", marginTop: 6 }}>{jam}</div>
  </div>
);

/** Layar HP polos (tanpa merek aplikasi); naik dari bawah, wajah Dio tetap terlihat. */
export const LayarChat: React.FC<{ pesan: { teks: string; jam: string }[]; naik?: number }> = ({ pesan, naik = 1 }) => (
  <div style={{ position: "absolute", left: 60, width: 880, top: 1010, height: 1100, transform: `translateY(${(1 - naik) * 950}px)`, background: "#14171D", borderRadius: 84, padding: 22, boxShadow: "0 -10px 60px rgba(0,0,0,.45)" }}>
    <div style={{ width: "100%", height: "100%", borderRadius: 64, overflow: "hidden", background: "#E4EBF3", display: "flex", flexDirection: "column" }}>
      <div style={{ height: 128, background: "#2B5FC7", display: "flex", alignItems: "center", gap: 24, padding: "0 40px" }}>
        <svg width={84} height={84} viewBox="0 0 84 84"><circle cx={42} cy={42} r={42} fill="#DCE6F7" /><circle cx={42} cy={33} r={15} fill="#7C93BD" /><path d="M14 72 a28 24 0 0 1 56 0 Z" fill="#7C93BD" /></svg>
        <div style={{ fontFamily: "Montserrat", fontWeight: 900, fontSize: 46, color: "#fff" }}>Calon Pembeli</div>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 20, padding: "28px 32px" }}>
        {pesan.map((p, i) => (<Pesan key={i} {...p} baru={i === pesan.length - 1} />))}
      </div>
    </div>
  </div>
);

/** HP berbunyi: getaran di sekitar HP yang dipegang Dio. */
export const Dering: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <svg style={{ position: "absolute", left: x - 300, top: y - 300 }} width={600} height={600} viewBox="-300 -300 600 600" fill="none" stroke="#FFD52E" strokeWidth={17} strokeLinecap="round">
    {[125, 170, 215].map((r) => [200, -20].map((a) => {
      const p = (d: number) => `${r * Math.cos((d * Math.PI) / 180)} ${r * Math.sin((d * Math.PI) / 180)}`;
      return <path key={`${r}${a}`} d={`M ${p(a - 24)} A ${r} ${r} 0 0 1 ${p(a + 24)}`} style={{ filter: "drop-shadow(0 3px 4px rgba(0,0,0,.45))" }} />;
    }))}
  </svg>
);

export const CHAT = [{ teks: "Mas, nggak jadi ya", jam: "16.02" }, { teks: "Eh, jadi deng", jam: "16.02" }];

export const FrameJoget: React.FC = () => {
  useHuruf();
  const a = ADEGAN[useCurrentFrame()];
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Img src={staticFile(`joget-closing/adegan/f${a.mulai}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      {a.mulai === 1125 ? <Dering x={470} y={1105} /> : null}
      {a.mulai === 1140 ? <LayarChat pesan={CHAT.slice(0, 1)} /> : null}
      {a.mulai === 1215 ? <LayarChat pesan={CHAT} /> : null}
      {a.teks ? <Subtitle teks={a.teks} /> : null}
    </AbsoluteFill>
  );
};
