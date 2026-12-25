import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, random, staticFile, useCurrentFrame } from "remotion";
import { Subtitle, useHuruf } from "../spv/Adegan";
import daftar from "./gambar.json";
import { Bagian, Debu, Hitungan, HujanStiker, JudulRonde, Kalender, KembangApi, Kilau, Konfeti, Ledakan, PapanSkor, Pembuka, Penutup, Petir, PromoTerbang, SiangMalam, jepit } from "./Lapis";
import waktu from "./waktu.json";

/** "1000 Sales vs 1000 Emak-Emak". Gambar 3D: blender/emak_adegan.py; suara: scripts/emak_audio.py; waktu adegan dan subtitle: waktu.json. */
const D: Record<string, number[]> = daftar;
const A = waktu.adegan;
const berkas = (n: string) => staticFile(`sales-vs-emak/adegan/${n}`);

/** Frame (di dalam adegan 18) saat pintu berganti; makin lama makin cepat. */
const PINTU = [0, 10, 18, 25, 31, 36, 40, 44, 48, 52, 56, 60];

const Tokoh: React.FC<{ n: number; t: number }> = ({ n, t }) => {
  const id = `a${String(n).padStart(2, "0")}`, L = D[id] ?? [], q = Math.floor(t * 2 + 0.001), k = L.reduce((b, x) => (x <= q ? x : b), L[0]);
  return k === undefined ? null : <Img src={berkas(`${id}_${String(k).padStart(4, "0")}.webp`)} style={{ position: "absolute", width: "100%", height: "100%" }} />;
};

const guncang = (n: number, t: number) => {
  const k = n === 27 ? 20 : n === 15 ? (t < 22 ? 5 + t * 0.6 : Math.max(0, 40 - (t - 22) * 2.2)) : n === 1 ? 7 : n === 18 && PINTU.some((p) => t - p >= 5 && t - p < 8) ? 12 : n === 23 && t < 56 ? 7 : n === 25 && t > 45 && t < 52 ? 18 : n === 2 && t % 27 < 6 ? 12 : 0;
  return { x: (random(`x${n}${t}`) - 0.5) * 2 * k, y: (random(`y${n}${t}`) - 0.5) * 2 * k, z: 1 + k / 380 };
};
/** Gerak kamera pelan: zoom awal dan akhir adegan, titik tumpu. */
const ZOOM: Record<number, [number, number]> = { 1: [1, 1.12], 2: [1, 1.16], 4: [1, 1.09], 5: [1.12, 1], 8: [1.08, 1], 10: [1, 1.06], 12: [1.08, 1], 16: [1.08, 1], 17: [1, 1.07], 19: [1, 1.08], 20: [1.08, 1], 24: [1.1, 1], 26: [1, 1.07] };

export const SalesVsEmak: React.FC = () => {
  useHuruf();
  const f = useCurrentFrame() / 2; // komposisi 60 fps, waktu.json dalam frame 30 fps
  const i = A.reduce((a, s, k) => (f >= s.mulai ? k : a), 0), a = A[i], t = f - a.mulai, akhir = A[i + 1]?.mulai ?? waktu.durasi, n = a.no, m = Math.min(n, 28);
  const tt = n === 29 ? f - A[27].mulai : t, g = guncang(n, Math.floor(t)), z = ZOOM[n] ?? [1, 1.03], zoom = interpolate(t, [0, akhir - a.mulai], z, jepit) * g.z;
  const pintu = PINTU.reduce((x, p, k) => (t >= p ? k : x), 0), latar = n === 18 ? `a18v${Math.min(3, pintu % 4)}` : `a${String(m).padStart(2, "0")}`;
  const tPintu = n === 18 ? ((t - PINTU[pintu]) / ((PINTU[pintu + 1] ?? 70) - PINTU[pintu])) * 9.9 : tt;
  const s = waktu.sub.find(([p, q]) => f >= (p as number) && f < (q as number)) as [number, number, string] | undefined, r = waktu.ronde.find((x) => f >= x.mulai && f < x.selesai);
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Audio src={staticFile("sales-vs-emak/campuran.wav")} />
      <AbsoluteFill style={{ transform: `translate(${g.x}px, ${g.y}px) scale(${zoom})`, transformOrigin: "50% 45%" }}>
        <Img src={berkas(`${latar}_latar.jpg`)} style={{ position: "absolute", width: "100%", height: "100%", filter: n === 28 || n === 29 ? "saturate(.8)" : undefined }} />
        {n === 9 ? <SiangMalam f={t} /> : null}
        <Tokoh n={m} t={tPintu} />
        {n === 1 ? <Debu f={t} n={40} y={1640} kuat={0.75} /> : null}
        {n === 7 ? <Debu f={t} n={22} y={1500} kuat={0.8} /> : null}
        {n === 10 ? <Kilau f={t} titik={[[190, 640], [470, 560], [250, 1000], [520, 900]]} /> : null}
        {n === 13 && !r ? <PromoTerbang f={t - 62} /> : null}
        {n === 14 ? <HujanStiker f={t} /> : null}
        {n === 15 ? <><Ledakan f={t - 22} x={540} y={900} s={1.15} /><Ledakan f={t - 29} x={200} y={560} s={0.6} /><Ledakan f={t - 33} x={880} y={620} s={0.6} /></> : null}
        {n === 20 || n === 24 ? <Konfeti f={t} /> : null}
        {n === 25 ? <Debu f={t} n={30} y={1450} kuat={interpolate(t, [10, 40], [0.2, 1], jepit)} /> : null}
        {n === 26 && t > 64 ? <Kilau f={t} titik={[[110, 640], [430, 560], [90, 900], [470, 860]]} /> : null}
        {n === 27 ? <Debu f={t} n={26} y={1560} /> : null}
      </AbsoluteFill>
      {n === 2 ? <Petir f={t} /> : null}
      {n === 24 ? <KembangApi f={t} /> : null}
      {n === 9 && t >= 106 ? <Bagian nama={t < 129 ? "MESIN" : t < 148 ? "JOK" : "BAUT"} f={t < 129 ? t - 106 : t < 148 ? t - 129 : t - 148} /> : null}
      {n === 17 && t >= 96 ? <Kalender f={t - 96} /> : null}
      {n === 18 ? <Hitungan n={[1, 7, 24, 61, 118, 205, 342, 480, 615, 760, 890, 1000][pintu]} /> : null}
      {n === 1 ? <Pembuka f={t} /> : null}
      {n >= 3 && n <= 24 ? <PapanSkor /> : null}
      {r ? <JudulRonde no={r.no} judul={r.judul} f={f - r.mulai} lama={r.selesai - r.mulai} /> : null}
      {n === 29 ? <Penutup f={t} /> : null}
      {s ? <Subtitle teks={s[2]} skala={f < 3 ? 1 : interpolate(f - s[0], [0, 3, 6], [0.8, 1.06, 1], jepit)} /> : null}
    </AbsoluteFill>
  );
};
