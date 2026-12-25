import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, staticFile, useCurrentFrame } from "remotion";
import { Subtitle, useHuruf } from "../spv/Adegan";
import { CHAT, Dering, LayarChat } from "./FrameJoget";

/** "Joget Closing": 42 dtk, 60 fps. Gambar bergerak: gerak.mp4 dari blender/joget_gerak.py lalu scripts/joget_halus.py. */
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

/** Kamera: hentakan kecil di tiap ketukan saat musik keras, dorongan pelan saat dialog penting. Frame 0 dan 1260 sama (skala 1). */
const zum = (f: number) => {
  for (const [a, b, kuat] of [[555, 645, 0.03], [1050, 1125, 0.035], [870, 960, 0.015]]) if (f >= a && f < b) return 1 + kuat * Math.exp(-((f - a) % 13) / 4);
  for (const [a, b, kuat] of [[390, 440, 0.05], [690, 735, 0.05], [960, 990, 0.08], [1140, 1190, 0.05]]) if (f >= a && f < (a === 1140 ? 1215 : a === 390 ? 480 : b)) return 1 + kuat * interpolate(f, [a, b], [0, 1], { ...jepit, easing: Easing.out(Easing.quad) });
  return 1;
};

export const JogetClosing: React.FC = () => {
  useHuruf();
  const f = useCurrentFrame() / 2; // semua waktu ditulis dalam hitungan 30 fps; video 60 fps
  const kembali = f >= 1240;
  const s = SUB.find(([m, n]) => f >= m && f < n);
  const naik = interpolate(f, [1138, 1150], [0, 1], { ...jepit, easing: Easing.out(Easing.back(1.2)) });
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Audio src={staticFile("joget-closing/vo-joget-closing.wav")} volume={VOL} />
      <Audio src={staticFile("joget-closing/sfx.wav")} />
      <Audio src={staticFile("joget-closing/musik.wav")} />
      <AbsoluteFill style={{ transform: `scale(${zum(f)})`, transformOrigin: "50% 42%" }}>
        <OffthreadVideo muted src={staticFile("joget-closing/gerak.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      {f >= 1125 && f < 1138 && f % 6 < 4 ? <Dering x={470} y={1105} /> : null}
      {f >= 1138 && !kembali ? <LayarChat naik={naik} pesan={CHAT.slice(0, f >= 1215 ? 2 : 1)} /> : null}
      {s ? <Subtitle teks={s[2]} skala={f < 3 ? 1 : interpolate(f - s[0], [0, 3, 6], [0.8, 1.06, 1], jepit)} /> : null}
    </AbsoluteFill>
  );
};
