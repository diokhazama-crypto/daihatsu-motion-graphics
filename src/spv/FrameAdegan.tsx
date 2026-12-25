import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { DuaPikap, Gambar, Subtitle, TigaJam, useHuruf } from "./Adegan";

// Satu frame per shot untuk diperiksa. Teks dari transkrip vo.wav; shot tanpa teks memang tanpa dialog.
export const SHOT: { nama: string; teks?: string }[] = [
  { nama: "a1b" },
  { nama: "a1", teks: "Siap, *Pak!*" },
  { nama: "a2" },
  { nama: "a3", teks: "Satu tim, *nol SPK.*" },
  { nama: "a4a" },
  { nama: "a4b" },
  { nama: "a4c", teks: "Dio, *urus.*" },
  { nama: "a5", teks: "*DP-nya?*" },
  { nama: "a6a", teks: "Ini, *Pak.*" },
  { nama: "a6b", teks: "*Ayah!*" },
  { nama: "a7", teks: "Ambil *dua pikap.*" },
  { nama: "a8a", teks: "Pikapnya buat *Jenderal.*" },
  { nama: "a8b", teks: "Dia yang pilih *sales-nya.*" },
  { nama: "a9a" },
  { nama: "a9b" },
  { nama: "a10a", teks: "Bos, ini saya bawakan *sarapan.*" },
  { nama: "a10b", teks: "SPK saya *mana?*" },
  { nama: "a10c", teks: "Dia nggak bisa *disogok*, Pak." },
];

export const FrameAdegan: React.FC = () => {
  useHuruf();
  const { nama, teks } = SHOT[useCurrentFrame()];
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Gambar nama={nama} gaya={nama === "a2" ? { filter: "blur(5px) saturate(.45)", transform: "scale(1.04)" } : undefined} />
      {nama === "a2" ? <TigaJam mundur={0.31} /> : null}
      {nama === "a7" ? <DuaPikap /> : null}
      {teks ? <Subtitle teks={teks} /> : null}
    </AbsoluteFill>
  );
};
