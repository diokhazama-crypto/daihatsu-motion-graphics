import React from "react";
import { AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import jadwal from "./jadwal.json";
import klip from "./gerak.json";
import { DuaPikap, Subtitle, TigaJam, useHuruf } from "./Adegan";

const FPS = 30;
export const DURASI = Math.round(jadwal.durasi * FPS);
/** lama perpindahan antar-adegan (frame) */
const PINDAH = 17;
const JEPIT = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const HALUS = Easing.inOut(Easing.cubic);

/** Klip 3D 30 fps per adegan (hasil scripts/spv_susun.py); angka = [frame pertama, jumlah frame]. Tanpa b2, yang hanya latar kartu waktu. */
const KLIP = klip as Record<string, number[]>;
const ADEGAN = jadwal.shot.map((s, i) => {
  const mulai = i === 0 ? 0 : KLIP[s.nama]?.[0] ?? Math.round(s.a * FPS) - 8;
  return { nama: s.nama, mulai, a: s.a, b: s.b };
});

/** Dorongan kamera pelan. Kalimat penutup sedikit lebih dekat, bertumpu di sisi Dio supaya ia tidak terpotong. */
const dorong = (nama: string, t: number, a: number, b: number) =>
  nama === "b10"
    ? 1 + 0.02 * interpolate(t, [a, 30.2], [0, 1], JEPIT) + 0.05 * interpolate(t, [30.3, 32.6], [0, 1], { ...JEPIT, easing: HALUS })
    : 1 + 0.035 * interpolate(t, [a - 0.3, b + 0.3], [0, 1], JEPIT);

const Isi: React.FC<{ nama: string; mulai: number; a: number; b: number; pertama: boolean }> = ({ nama, mulai, a, b, pertama }) => {
  const f = useCurrentFrame();
  const t = (f + mulai) / FPS;
  const r = interpolate(f, [0, PINDAH], [-8, 118], { ...JEPIT, easing: HALUS });
  const topeng = pertama || f >= PINDAH ? undefined : `radial-gradient(circle 1100px at 50% 60%, #000 ${r}%, transparent ${r + 7}%)`;
  return (
    <AbsoluteFill style={{ maskImage: topeng, WebkitMaskImage: topeng }}>
      <AbsoluteFill style={{ transform: `scale(${dorong(nama, t, a, b)})`, transformOrigin: nama === "b10" ? "86% 62%" : "50% 58%" }}>
        {nama === "b2" ? (
          <Img src={staticFile("spv-kambing/gerak/b2.jpg")} style={{ width: "100%", height: "100%", filter: "blur(7px)", transform: "scale(1.03)" }} />
        ) : (
          <OffthreadVideo src={staticFile(`spv-kambing/gerak/${nama}.mp4`)} muted style={{ width: "100%", height: "100%" }} />
        )}
      </AbsoluteFill>
      {nama === "b2" ? <TigaJam mundur={interpolate(t, [a, a + 1.75], [0, 1], { ...JEPIT, easing: Easing.inOut(Easing.quad) })} /> : null}
      {nama === "b7" && t > 16.6 && t < 18.3 ? (
        <DuaPikap skala={interpolate(t, [16.6, 16.75, 16.88, 18.1, 18.3], [0.2, 1.07, 1, 1, 0], JEPIT)} />
      ) : null}
    </AbsoluteFill>
  );
};

/** Pecah kalimat jadi potongan paling banyak 4 kata; kata yang sedang diucapkan berwarna kuning. */
const POTONGAN: { a: number; b: number; kata: { t: string; a: number; b: number }[] }[] = jadwal.kalimat.flatMap((k) => {
  const n = Math.ceil(k.kata.length / 4);
  const per = Math.ceil(k.kata.length / n);
  return Array.from({ length: n }, (_, i) => k.kata.slice(i * per, (i + 1) * per)).map((kata, i, L) => ({
    a: kata[0].a, b: i + 1 < L.length ? L[i + 1][0].a : k.b + 0.28, kata,
  }));
});

const Teks: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  // potongan terakhir yang sudah mulai menang, supaya tidak pernah ada dua baris bertumpuk
  const p = [...POTONGAN].reverse().find((q) => t >= q.a - 0.03);
  if (!p || t > p.b || p.kata[0].t === "Tiga") return null;
  const kini = p.kata.reduce((i, w, j) => (t >= w.a - 0.03 ? j : i), 0);
  const muncul = interpolate(t - p.a, [-0.03, 0.09, 0.19], [0.75, 1.05, 1], JEPIT);
  return <Subtitle teks={p.kata.map((w, i) => (i === kini ? `*${w.t}*` : w.t)).join(" ")} skala={muncul} />;
};

export const SpvBaruKami: React.FC = () => {
  useHuruf();
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      {ADEGAN.map((s, i) => {
        const habis = i + 1 < ADEGAN.length ? ADEGAN[i + 1].mulai + PINDAH : DURASI;
        return (
          <Sequence key={s.nama} from={s.mulai} durationInFrames={habis - s.mulai}>
            <Isi {...s} pertama={i === 0} />
          </Sequence>
        );
      })}
      <Teks />
      <Audio src={staticFile("spv-kambing/vo_potong.wav")} volume={1} />
      <Audio src={staticFile("spv-kambing/efek.wav")} volume={0.8} />
      <Audio src={staticFile("spv-kambing/musik.wav")} volume={0.1} />
    </AbsoluteFill>
  );
};
