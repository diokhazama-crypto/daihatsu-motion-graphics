import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, staticFile, useCurrentFrame } from "remotion";
import { Subtitle, useHuruf } from "../spv/Adegan";
import { CHAT, Dering, LayarChat } from "./FrameJoget";

/** "Joget Closing": 1560 frame, 30 fps. Gambar bergerak: gerak.mp4 dari blender/joget_gerak.py lalu scripts/joget_rangkai.py. */
const VOL = 0.82; // sama dengan VOL di scripts/joget_audio.py

/** [mulai, selesai, teks] mengikuti waktu kata di transkrip.json. */
export const SUB: [number, number, string][] = [
  [0, 80, "Pak, saya *nggak bisa berhenti!*"],
  [120, 146, "Di *kantor ini*,"],
  [146, 175, "siapa yang dapat *SPK*,"],
  [175, 222, "badannya *joget sendiri*"],
  [255, 297, "Mas, kamu *mabuk?*"],
  [304, 360, "*Closing*, Pak!"],
  [391, 440, "Dio! Rapat yang *sopan!*"],
  [481, 553, "Bulan ini, saya *sepuluh SPK*, Pak"],
  [646, 682, "Kok kamu *nggak joget?*"],
  [691, 734, "Jogetnya *di dalam hati*, Pak"],
  [811, 867, "Itu *senam lansia*, Hendra"],
  [961, 988, "Kamu jual *berapa?!*"],
  [991, 1048, "*Dua belas*, Pak. Sambil *ngepel*"],
];

const jepit = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const JogetClosing: React.FC = () => {
  useHuruf();
  const f = useCurrentFrame();
  const kembali = f >= 1240;
  const s = SUB.find(([m, n]) => f >= m && f < n);
  const naik = kembali ? interpolate(f, [1240, 1252], [1, 0], { ...jepit, easing: Easing.in(Easing.cubic) }) : interpolate(f, [1138, 1154], [0, 1], { ...jepit, easing: Easing.out(Easing.back(1.1)) });
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Audio src={staticFile("joget-closing/vo-joget-closing.wav")} volume={VOL} />
      <Audio src={staticFile("joget-closing/sfx.wav")} />
      <Audio src={staticFile("joget-closing/musik.wav")} />
      <OffthreadVideo muted src={staticFile("joget-closing/gerak.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      {f >= 1125 && f < 1138 && f % 6 < 4 ? <div style={{ position: "absolute", left: 495, top: 1195, transform: "scale(.55)" }}><Dering x={0} y={0} /></div> : null}
      {f >= 1138 && f < 1252 ? <LayarChat naik={naik} pesan={CHAT.slice(0, f >= 1215 ? 2 : 1)} /> : null}
      {/* teks di ruang kosong di atas kepala supaya badan tokoh tidak tertutup */}
      {s ? (
        <AbsoluteFill style={{ transform: "translateY(-930px)", opacity: Math.min(s[0] === 0 ? 1 : interpolate(f - s[0], [0, 4], [0, 1], jepit), interpolate(f, [s[1] - 4, s[1]], [1, 0], jepit)) }}>
          <Subtitle teks={s[2]} skala={s[0] === 0 ? 1 : interpolate(f - s[0], [0, 7], [0.92, 1], { ...jepit, easing: Easing.out(Easing.cubic) })} />
        </AbsoluteFill>
      ) : null}
      {/* tutup video: memudar ke hitam bersama musik */}
      <AbsoluteFill style={{ background: "#000", opacity: interpolate(f, [1515, 1555], [0, 1], { ...jepit, easing: Easing.inOut(Easing.quad) }) }} />
    </AbsoluteFill>
  );
};
