import React from "react";
import { AbsoluteFill, Audio, Easing, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import jadwal from "./jadwal.json";
import { DuaPikap, Gambar, Subtitle, TigaJam, useHuruf } from "./Adegan";

type Gerak = {
  /** zoom awal dan akhir shot, titik pusat dalam persen */
  z: [number, number]; pusat: [number, number];
  /** hentakan zoom cepat (detik sesudah shot mulai) */
  hentak?: number;
  /** guncangan kamera: detik mulai dan kuat (px) */
  guncang?: [number, number];
  /** shot ini hanya menambah zoom cepat sebesar ini */
  kuat?: number;
};
const GERAK: Record<string, Gerak> = {
  a1b: { z: [1, 1.05], pusat: [50, 42], guncang: [0.55, 34], hentak: 0.55 },
  a1: { z: [1.06, 1], pusat: [50, 45], guncang: [0, 16] },
  a2: { z: [1.04, 1.1], pusat: [50, 45] },
  a3: { z: [1, 1.06], pusat: [60, 32], guncang: [0.06, 26] },
  a4a: { z: [1.05, 1], pusat: [45, 85], guncang: [0.12, 5] },
  a4b: { z: [1, 1.05], pusat: [50, 40] },
  a4c: { z: [1, 1.05], pusat: [55, 35], hentak: 0.05, kuat: 0.05 },
  a5: { z: [1, 1.06], pusat: [50, 50] },
  a6a: { z: [1, 1.07], pusat: [52, 52], hentak: 0.05 },
  a6b: { z: [1, 1.05], pusat: [55, 32], hentak: 0.02, kuat: 0.05 },
  a7: { z: [1, 1.05], pusat: [50, 38] },
  a8a: { z: [1, 1.06], pusat: [50, 45] },
  a8b: { z: [1, 1.1], pusat: [50, 35], hentak: 0, kuat: 0.14 },
  a9a: { z: [1, 1.04], pusat: [52, 66], guncang: [0.16, 18], hentak: 0.16 },
  a9b: { z: [1, 1.05], pusat: [62, 52] },
  a10a: { z: [1, 1.06], pusat: [40, 38] },
  a10b: { z: [1, 1.08], pusat: [45, 42], hentak: 0, kuat: 0.13 },
  a10c: { z: [1, 1.08], pusat: [62, 36], hentak: 1.42, kuat: 0.06 },
};

/** Zoom cepat: melonjak dalam 4 frame, lalu turun ke 55%. */
const lonjak = (t: number, k: number) =>
  t < 0 ? 0 : interpolate(t, [0, 0.13, 0.4], [0, k, k * 0.55], { extrapolateRight: "clamp", easing: Easing.out(Easing.quad) });

const Shot: React.FC<{ nama: string; a: number; b: number }> = ({ nama, a, b }) => {
  const { fps } = useVideoConfig();
  const f = useCurrentFrame();
  const t = f / fps - a;
  const g = GERAK[nama];
  const u = Math.min(1, Math.max(0, t / (b - a)));
  const skala = 1.02 * (g.z[0] + (g.z[1] - g.z[0]) * u) + (g.hentak === undefined ? 0 : lonjak(t - g.hentak, g.kuat ?? 0.1));
  const s = g.guncang ? t - g.guncang[0] : -1;
  const amp = s >= 0 && g.guncang ? g.guncang[1] * Math.exp(-s * 7) : 0;
  const x = amp * (random(`x${f}`) * 2 - 1);
  const y = amp * (random(`y${f}`) * 2 - 1);
  return (
    <AbsoluteFill style={{ transform: `translate(${x * 0.5}px, ${y * 0.5}px) scale(${skala + amp * 0.0006})`, transformOrigin: `${g.pusat[0]}% ${g.pusat[1]}%` }}>
      <Gambar nama={nama} gaya={nama === "a2" ? { filter: "blur(5px) saturate(.45)" } : undefined} />
    </AbsoluteFill>
  );
};

/** Pecah kalimat jadi potongan paling banyak 4 kata; kata yang sedang diucapkan berwarna kuning. */
const POTONGAN: { a: number; b: number; kata: { t: string; a: number; b: number }[] }[] = jadwal.kalimat.flatMap((k) => {
  const n = Math.ceil(k.kata.length / 4);
  const per = Math.ceil(k.kata.length / n);
  return Array.from({ length: n }, (_, i) => k.kata.slice(i * per, (i + 1) * per)).map((kata, i, L) => ({
    a: kata[0].a, b: i + 1 < L.length ? L[i + 1][0].a : k.b + 0.22, kata,
  }));
});

const Teks: React.FC = () => {
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  // potongan terakhir yang sudah mulai menang, supaya tidak pernah ada dua baris bertumpuk
  const p = [...POTONGAN].reverse().find((q) => t >= q.a - 0.03);
  if (!p || t > p.b || p.kata[0].t === "Tiga") return null;
  const kini = p.kata.reduce((i, w, j) => (t >= w.a - 0.03 ? j : i), 0);
  const muncul = interpolate(t - p.a, [-0.03, 0.05, 0.12], [0.8, 1.07, 1], { extrapolateRight: "clamp" });
  return <Subtitle teks={p.kata.map((w, i) => (i === kini ? `*${w.t}*` : w.t)).join(" ")} skala={muncul} />;
};

export const SpvBaruKami: React.FC = () => {
  useHuruf();
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const shot = jadwal.shot.find((s) => t >= s.a - 1e-6 && t < s.b) ?? jadwal.shot[jadwal.shot.length - 1];
  const dt = t - shot.a;
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Shot {...shot} />
      {shot.nama === "a2" ? <TigaJam mundur={interpolate(dt, [0.1, 1.7], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.quad) })} /> : null}
      {shot.nama === "a7" && dt > 0.35 && dt < 2.0 ? <DuaPikap skala={interpolate(dt, [0.35, 0.47, 0.55], [0.2, 1.08, 1], { extrapolateRight: "clamp" })} /> : null}
      <Teks />
      <Audio src={staticFile("spv-kambing/vo_potong.wav")} volume={1} />
      <Audio src={staticFile("spv-kambing/efek.wav")} volume={0.8} />
      <Audio src={staticFile("spv-kambing/musik.wav")} volume={0.1} />
    </AbsoluteFill>
  );
};
export const DURASI = Math.round(jadwal.durasi * 30);
