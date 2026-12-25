import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { DuaPikap, Gambar, Subtitle, TigaJam, useHuruf } from "./Adegan";

// Satu frame per adegan untuk diperiksa. Teks dari transkrip vo.wav.
const TEKS: Record<number, string> = {
  1: "Siap, *Pak!*", 3: "Satu tim, *nol SPK.*", 4: "Dio, *urus.*", 5: "*DP-nya?*", 6: "*Ayah!*", 7: "Magang *lima tahun*, Pak.",
  8: "Pikapnya buat *Jenderal.*", 9: "Dia yang pilih *sales-nya.*", 10: "Dia nggak bisa *disogok*, Pak.",
};

export const FrameAdegan: React.FC = () => {
  useHuruf();
  const n = useCurrentFrame() + 1;
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Gambar nama={`a${n}`} gaya={n === 2 ? { filter: "blur(5px) saturate(.45)", transform: "scale(1.04)" } : undefined} />
      {n === 2 ? <TigaJam mundur={0.31} /> : null}
      {n === 7 ? <DuaPikap /> : null}
      {TEKS[n] ? <Subtitle teks={TEKS[n]} /> : null}
    </AbsoluteFill>
  );
};
