import React from "react";
import { AbsoluteFill, Audio, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Subtitle, useHuruf } from "../spv/Adegan";
import { ADEGAN, CHAT, Dering, LayarChat } from "./FrameJoget";

/** "Joget Closing": 1260 frame, 30 fps. Gambar masih satu per adegan; diganti gerak setelah disetujui. */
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
  const a = kembali ? ADEGAN[0] : [...ADEGAN].reverse().find((x) => f >= x.mulai)!;
  const s = SUB.find(([m, n]) => f >= m && f < n);
  const naik = interpolate(f, [1138, 1150], [0, 1], { ...jepit, easing: Easing.out(Easing.back(1.2)) });
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Audio src={staticFile("joget-closing/vo-joget-closing.wav")} volume={VOL} />
      <Audio src={staticFile("joget-closing/sfx.wav")} />
      <Audio src={staticFile("joget-closing/musik.wav")} />
      <Img src={staticFile(`joget-closing/adegan/f${a.mulai}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      {f >= 1125 && f < 1138 && f % 6 < 4 ? <Dering x={470} y={1105} /> : null}
      {f >= 1138 && !kembali ? <LayarChat naik={naik} pesan={CHAT.slice(0, f >= 1215 ? 2 : 1)} /> : null}
      {s ? <Subtitle teks={s[2]} skala={f < 3 ? 1 : interpolate(f - s[0], [0, 3, 6], [0.8, 1.06, 1], jepit)} /> : null}
    </AbsoluteFill>
  );
};
