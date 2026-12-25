import React from "react";
import { AbsoluteFill, Audio, Img, interpolate, random, staticFile, useCurrentFrame } from "remotion";
import { useHuruf } from "../spv/Adegan";
import daftar from "./gambar.json";
import { Bagian, Debu, Hitungan, JudulRonde, Kalender, KembangApi, Kilau, Konfeti, Ledakan, PapanSkor, Pembuka, Penutup, Petir, PromoTerbang, SiangMalam, Subtitle, Tolak, jepit } from "./Lapis";
import pandang from "./pandang.json";
import waktu from "./waktu.json";

/** "1000 Sales vs 1000 Emak-Emak", 60 fps. Gambar 3D: blender/emak_pandang.py lalu scripts/emak_halus.py; suara: scripts/emak_audio.py.
 *  Waktu di berkas ini = detik pada VO. Perpindahan antarpandangan melarut 0,6 detik; kamera hanya mendekat sangat pelan. */
const D: Record<string, number[]> = daftar;
const { batas, larut } = pandang;
const berkas = (n: string) => staticFile(`sales-vs-emak/pandang/${n}`);
const penuh: React.CSSProperties = { position: "absolute", width: "100%", height: "100%" };
const halus = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...jepit, easing: (x) => x * x * (3 - 2 * x) });
const pada = (t: number, s: number) => (t - s) * 30;

const Pandangan: React.FC<{ n: number; t: number }> = ({ n, t }) => {
  const mulai = Math.max(0, batas[n - 1] - larut / 2), selesai = Math.min(70.5, batas[n] + larut / 2);
  const id = `p${String(n).padStart(2, "0")}`, L = D[id] ?? [], q = Math.floor((t - mulai) * 60 + 0.01), k = L.reduce((b, x) => (x <= q ? x : b), L[0]);
  const zoom = interpolate(t, [mulai, selesai], [1, n === 2 ? 1.05 : 1.025]), f = t * 30;
  const kuat = n === 16 && t > 63.9 && t < 65.2 ? 5 * halus(t, 63.9, 64.3) : n === 7 && t > 33.9 && t < 34.5 ? 7 * (1 - halus(t, 33.9, 34.5)) : 0;
  const x = kuat * Math.sin(t * 47), y = kuat * Math.sin(t * 61 + 1);
  const PINTU = [40.95, 41.47, 41.99];
  return (
    <AbsoluteFill style={{ transform: `translate(${x}px, ${y}px) scale(${zoom + kuat / 500})`, transformOrigin: "50% 62%" }}>
      <Img src={berkas(n === 10 ? "p10v0.jpg" : `${id}.jpg`)} style={penuh} />
      {n === 10 ? PINTU.map((p, i) => <Img key={p} src={berkas(`p10v${i + 1}.jpg`)} style={{ ...penuh, opacity: halus(t, p - 0.14, p + 0.14) }} />) : null}
      {n === 5 ? <SiangMalam t={t} /> : null}
      {k === undefined ? null : <Img src={berkas(`${id}_${String(k).padStart(4, "0")}.webp`)} style={penuh} />}
      {n === 1 ? <Debu f={f} n={34} y={1560} kuat={0.6} /> : null}
      {n === 4 && t > 12.4 && t < 14.2 ? <Debu f={f} n={16} y={1560} kuat={0.38 * halus(t, 12.4, 12.8) * (1 - halus(t, 13.6, 14.2))} /> : null}
      {n === 5 && t > 22.4 && t < 23.7 ? <Kilau f={pada(t, 22.4)} titik={[[150, 900], [420, 850], [130, 1120], [460, 1060]]} /> : null}
      {n === 7 ? <><PromoTerbang f={pada(t, 28.75)} /><Ledakan f={pada(t, 34)} x={400} y={1130} s={0.95} /></> : null}
      {n === 14 ? <Debu f={f} n={22} y={1480} kuat={0.7 * halus(t, 57.8, 58.8)} /> : null}
      {n === 15 && t > 61.9 ? <Kilau f={pada(t, 61.9)} titik={[[110, 900], [430, 850], [90, 1130], [470, 1080]]} /> : null}
      {n === 16 && t < 65.4 ? <Debu f={f} n={18} y={1590} kuat={0.6 * (1 - halus(t, 65.1, 65.4))} /> : null}
    </AbsoluteFill>
  );
};

export const SalesVsEmak: React.FC = () => {
  useHuruf();
  const f = useCurrentFrame() / 2, t = f / 30; // waktu.json dalam frame 30 fps
  const n = batas.findIndex((b, i) => i > 0 && t < b) < 0 ? batas.length - 1 : batas.findIndex((b, i) => i > 0 && t < b);
  const awal = batas[n - 1], akhir = batas[n];
  const lain = n > 1 && t < awal + larut / 2 ? { bawah: n - 1, atas: n, u: halus(t, awal - larut / 2, awal + larut / 2) } : n < batas.length - 1 && t > akhir - larut / 2 ? { bawah: n, atas: n + 1, u: halus(t, akhir - larut / 2, akhir + larut / 2) } : { bawah: n, atas: 0, u: 0 };
  const s = waktu.sub.find(([p, q]) => f >= (p as number) && f < (q as number)) as [number, number, string] | undefined, r = waktu.ronde.find((x) => f >= x.mulai && f < x.selesai);
  const muncul = (a: number, b: number, isi: React.ReactNode) => (t >= a && t < b ? <AbsoluteFill style={{ opacity: Math.min(halus(t, a, a + 0.25), 1 - halus(t, b - 0.25, b)) }}>{isi}</AbsoluteFill> : null);
  const ditolak = Math.round(interpolate(t, [40.6, 41, 41.5, 42.1], [1, 60, 420, 1000], jepit));
  return (
    <AbsoluteFill style={{ background: "#111" }}>
      <Audio src={staticFile("sales-vs-emak/campuran.wav")} />
      <Pandangan n={lain.bawah} t={t} />
      {lain.atas ? <AbsoluteFill style={{ opacity: lain.u }}><Pandangan n={lain.atas} t={t} /></AbsoluteFill> : null}
      {muncul(2.9, 4.4, <Petir f={pada(t, 2.9)} />)}
      {muncul(20.2, 22.45, <Bagian nama={t < 20.95 ? "MESIN" : t < 21.6 ? "JOK" : "BAUT"} f={pada(t, t < 20.95 ? 20.2 : t < 21.6 ? 20.95 : 21.6)} />)}
      {muncul(38.35, 39.3, <Tolak f={pada(t, 38.35)} />)}
      {muncul(39.2, 40.6, <Kalender f={pada(t, 39.3)} />)}
      {muncul(40.4, 42.75, <Hitungan n={ditolak} />)}
      {muncul(43.9, 46.6, <Konfeti f={pada(t, 43.9)} />)}
      {muncul(55.3, 57.5, <><Konfeti f={pada(t, 55.3)} /><KembangApi f={pada(t, 55.3)} /></>)}
      {muncul(-1, 2.75, <Pembuka f={f} />)}
      {muncul(4.4, 57.4, <PapanSkor />)}
      {r ? <JudulRonde no={r.no} judul={r.judul} f={f - r.mulai} lama={r.selesai - r.mulai} /> : null}
      {t >= 67.45 ? <Penutup f={pada(t, 67.45)} /> : null}
      {s ? <Subtitle teks={s[2]} skala={f < 3 ? 1 : interpolate(f - s[0], [0, 4], [0.92, 1], jepit)} bawah={t < 2.6} /> : null}
    </AbsoluteFill>
  );
};
