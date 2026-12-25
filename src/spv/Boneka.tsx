import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import lapisJson from "./lapis.json";
import urutan from "./urutan.json";
import jadwal from "./jadwal.json";

/** Boneka berlapis: tiap bagian tokoh digerakkan sendiri dengan matriks 2D, jadi tidak ada yang diam. */
type Lapis = { k: number[]; p?: number[] };
const DATA = lapisJson as unknown as Record<string, Record<string, Lapis>>;
export const KANVAS = { w: 1240, h: 2204 };

// ---- matriks 2D
type M = [number, number, number, number, number, number];
const kali = (m: M, n: M): M => [
  m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3],
  m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5],
];
/** putar (derajat, + searah jarum jam), skala, dan geser terhadap titik p */
type G = { r?: number; x?: number; y?: number; sx?: number; sy?: number };
const gerak = (p: number[], { r = 0, x = 0, y = 0, sx = 1, sy = 1 }: G): M => {
  const a = (r * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a);
  const m: M = [c * sx, s * sx, -s * sy, c * sy, 0, 0];
  return [...m.slice(0, 4), p[0] + x - m[0] * p[0] - m[2] * p[1], p[1] + y - m[1] * p[0] - m[3] * p[1]] as M;
};
const tengah = (a: M, b: M, u: number) => a.map((v, i) => v + (b[i] - v) * u) as M;

// ---- waktu
const TAU = Math.PI * 2;
const sin = (t: number, hz: number, fase = 0) => Math.sin(TAU * hz * t + fase);
const jepit = (v: number) => Math.min(1, Math.max(0, v));
/** halus 0 -> 1 mulai t0 selama d detik */
const ke = (t: number, t0: number, d: number) => { const u = jepit((t - t0) / d); return u * u * (3 - 2 * u); };
/** pegas 0 -> 1 dengan pantulan */
const pegas = (t: number, t0: number, hz = 2.6, redam = 7) => (t < t0 ? 0 : 1 - Math.exp(-redam * (t - t0)) * Math.cos(TAU * hz * (t - t0)));
/** getaran yang meredam sesudah t0 */
const getar = (t: number, t0: number, hz = 4, redam = 7) => (t < t0 ? 0 : Math.exp(-redam * (t - t0)) * Math.sin(TAU * hz * (t - t0)));
/** lompatan kecil: 0 -> 1 -> 0 */
const lompat = (t: number, t0: number, d = 0.32) => { const u = (t - t0) / d; return u <= 0 || u >= 1 ? 0 : 4 * u * (1 - u); };
/** ayun lalu hantam tepat di t0: 1 = terangkat penuh, 0 = menempel */
const hantam = (t: number, t0: number, angkat = 0.2) => (t < t0 - angkat || t > t0 ? 0 : t < t0 - 0.07 ? ke(t, t0 - angkat, angkat - 0.07) : 1 - ((t - t0 + 0.07) / 0.07) ** 2);

export const mulai = (awal: string) => jadwal.kalimat.find((k) => k.teks.startsWith(awal))!.a;

/** Siapa yang mengucapkan tiap kalimat (urut sesuai jadwal). null = suara dari luar gambar. */
const SUARA: (string | null)[] = [
  "dio", null, "hendra", "hendra", "hendra", "hendra", "dio", "juragan", "aron", "juragan", "juragan", "hendra", "hendra", "dio",
  "juragan", "juragan", "dio", "dio", "hendra", "hendra", "dio",
];
/** Bentuk mulut dari huruf kata: tiap vokal dibuka bergantian, konsonan bibir menutup. */
const HURUF: Record<string, string> = { a: "a", e: "e", i: "e", o: "o", u: "u", m: "m", b: "m", p: "m" };
const ANGKA: Record<string, string> = { spk: "espeka", spv: "espeve", ac: "ase", "dp-nya": "depenya", "spv-nya": "espevenya" };
const bentuk = (t: number): { siapa: string; v: string } | null => {
  for (let i = 0; i < jadwal.kalimat.length; i++) {
    const k = jadwal.kalimat[i];
    const siapa = SUARA[i];
    if (!siapa || t < k.a - 0.04 || t > k.b + 0.06) continue;
    const w = k.kata.find((q) => t >= q.a - 0.02 && t < q.b);
    if (!w) return { siapa, v: "m" };
    const bersih = w.t.toLowerCase().replace(/[^a-z-]/g, "");
    const urut = [...(ANGKA[bersih] ?? bersih)].map((c) => HURUF[c]).filter(Boolean);
    if (!urut.length) return { siapa, v: "e" };
    return { siapa, v: urut[Math.min(urut.length - 1, Math.floor(((t - w.a) / Math.max(0.12, w.b - w.a)) * urut.length))] ?? "e" };
  }
  return null;
};
/** 0..1: seberapa kuat tokoh ini sedang bicara, dan anggukan di tiap kata */
const bicara = (siapa: string, t: number) => {
  let e = 0, angguk = 0;
  jadwal.kalimat.forEach((k, i) => {
    if (SUARA[i] !== siapa) return;
    e = Math.max(e, ke(t, k.a - 0.08, 0.14) * (1 - ke(t, k.b, 0.22)));
    k.kata.forEach((w) => { angguk += lompat(t, w.a - 0.02, Math.max(0.2, Math.min(0.36, w.b - w.a + 0.06))); });
  });
  return { e, angguk: Math.min(1, angguk) };
};

// ---- gerakan
type Pose = { badan: G; kepala: G; ki: G; ka: G; kakiki: G; kakika: G; rahang: G; telki: G; telka: G };
const FASE: Record<string, number> = { dio: 0.3, hendra: 1.7, juragan: 3.1, aron: 4.4, ilham: 5.2, haris: 2.4, jenderal: 0.9 };
const tambah = (a: G, b: G | undefined): G => (b ? { r: (a.r ?? 0) + (b.r ?? 0), x: (a.x ?? 0) + (b.x ?? 0), y: (a.y ?? 0) + (b.y ?? 0), sx: (a.sx ?? 1) * (b.sx ?? 1), sy: (a.sy ?? 1) * (b.sy ?? 1) } : a);

/** gerakan dasar: napas, goyang badan, kepala hidup, gerak saat bicara */
const dasar = (siapa: string, T: number): Pose => {
  const f = FASE[siapa];
  const b = bicara(siapa, T);
  if (siapa === "jenderal")
    return {
      badan: { r: 0.5 * sin(T, 0.4, f), sy: 1 + 0.007 * sin(T, 0.55, f) }, kepala: { r: 1.8 * sin(T, 0.42, f), y: 5 * sin(T, 0.84, f) },
      ki: {}, ka: {}, kakiki: {}, kakika: {}, rahang: { y: 2 + 2 * sin(T, 0.9), r: 0.8 * sin(T, 0.9) },
      telki: { r: 3.2 * sin(T, 0.7, f) + 7 * getar(T % 2.3, 0.4, 5, 6) }, telka: { r: -3.2 * sin(T, 0.7, f + 0.6) - 7 * getar(T % 2.9, 1.1, 5, 6) },
    };
  return {
    badan: { r: 0.9 * sin(T, 0.42, f) + 1.3 * b.e * sin(T, 1.05, f), y: -9 * b.angguk * b.e, sy: 1 + 0.008 * sin(T, 0.6, f) },
    kepala: { r: 2.1 * sin(T, 0.5, f + 1) + 3.4 * b.e * sin(T, 1.45, f), y: 3 * sin(T, 0.6, f + 0.5) + 8 * b.angguk * b.e },
    ki: { r: 2.2 * sin(T, 0.55, f + 2) + 6 * b.e * sin(T, 1.7, f) }, ka: { r: -2.2 * sin(T, 0.55, f + 2.6) - 6 * b.e * sin(T, 1.7, f + 0.9) },
    kakiki: {}, kakika: {}, rahang: {}, telki: {}, telka: {},
  };
};

type Khusus = Partial<Record<keyof Pose, G>>;
/** gerakan khusus tiap adegan; t = detik sejak adegan mulai, T = detik video */
const ADEGAN: Record<string, (t: number, T: number) => Record<string, Khusus>> = {
  a1b: (t) => ({ jenderal: {
    badan: { y: -26 * ke(t, 0, 0.42) + (t > 0.55 ? 26 : 0) + 22 * getar(t, 0.55, 6, 9), sy: 1 + 0.03 * ke(t, 0, 0.42) * (t < 0.5 ? 1 : 0) - 0.03 * getar(t, 0.55, 6, 10) },
    kepala: { r: 4 * sin(t, 3) * (t < 0.5 ? 1 : 0.4), y: -14 * ke(t, 0, 0.42) + 26 * lompat(t, 0.5, 0.18) }, rahang: { y: t > 0.55 ? 6 * sin(t, 9) : 0 },
    telki: { r: 12 * getar(t, 0.55, 5, 5) + 5 * ke(t, 0, 0.4) }, telka: { r: -12 * getar(t, 0.55, 5, 5) - 5 * ke(t, 0, 0.4) },
  } }),
  a1: (t) => ({
    jenderal: { badan: { y: 10 * getar(t, 0, 6, 7) }, kepala: { r: 4 * sin(t, 4) }, rahang: { y: 5 * sin(t, 8) }, telki: { r: 9 * getar(t, 0, 5, 4) }, telka: { r: -9 * getar(t, 0, 5, 4) } },
    ...Object.fromEntries([["dio", 0], ["ilham", 0.04], ["aron", 0.08], ["haris", 0.12]].map(([n, d]) => [n, {
      badan: { y: -58 * lompat(t, d as number, 0.3) - 14 * lompat(t, (d as number) + 0.3, 0.16) }, kepala: { r: 4 * getar(t, (d as number) + 0.25, 5, 8) },
      [n === "dio" || n === "aron" ? "ki" : "ka"]: { r: (n === "dio" || n === "aron" ? -22 : 22) * (1 - pegas(t, (d as number) + 0.03, 3, 12)) },
    }])),
  }),
  a3: (t, T) => {
    const pukul = Math.max(hantam(T, mulai("Satu") + 1.02, 0.24), hantam(T, mulai("Satu") + 1.5, 0.24), t < 0.07 ? 1 - t / 0.07 : 0);
    return { hendra: { ki: { r: 20 * pukul }, badan: { r: 2.4 * pukul, y: -8 * pukul }, kepala: { r: 4 * pukul + 3 * getar(t, 0.07, 6, 6), y: 3 * sin(t, 7) }, ka: { r: -5 * pukul } } };
  },
  a4a: (t) => ({ juragan: {
    badan: { r: 2.6 * sin(t, 1.25, 0.6), y: -14 * Math.abs(sin(t, 1.25, 0.6)) + 46 * ke(t, 0, 0.95) - 40, sx: 0.9 + 0.1 * jepit(t / 0.95), sy: 0.9 + 0.1 * jepit(t / 0.95) },
    kepala: { r: -3.4 * sin(t, 1.25, 0.2) }, ki: { r: 8 * sin(t, 1.25, 1.2) }, ka: { r: 11 * sin(t, 1.25, 0.2) },
    kakiki: { y: -34 * jepit(sin(t, 1.25)) + 14, r: 4 * sin(t, 1.25) }, kakika: { y: -40 * jepit(-sin(t, 1.25)), r: 4 * sin(t, 1.25) },
  } }),
  a4b: (t) => ({
    aron: { ki: { y: 6 * sin(t, 7.5), r: 1.6 * sin(t, 5.2) }, ka: { y: 6 * sin(t, 7.5, 2.4), r: 1.6 * sin(t, 4.6) }, kepala: { r: 3.5 * sin(t, 2.2), y: 3 * sin(t, 4.4) } },
    ilham: { ka: { r: 3.5 * sin(t, 2.6), y: 3 * sin(t, 5) }, kepala: { r: 3.5 * sin(t, 1.8, 1), y: 4 * sin(t, 3.6) } },
    juragan: { kepala: { r: 6 * sin(t, 0.95) }, ka: { r: -9 * sin(t, 1.7) }, badan: { r: 1.4 * sin(t, 0.95) } },
  }),
  a4c: (t, T) => {
    const jab = [mulai("Dio, urus"), mulai("Dio, urus") + 0.66, mulai("Paling"), mulai("Paling") + 0.78].reduce((s, q) => s + lompat(T, q - 0.03, 0.26), 0);
    return {
      hendra: { ka: { r: -9 * jab, x: 14 * jab }, badan: { x: 12 * jab, r: 1.4 * jab }, ki: { r: 3 * sin(t, 1.5) } },
      dio: { badan: { y: -46 * lompat(t, 0.12, 0.3), r: -2.4 * jab }, kepala: { r: 5 * getar(t, 0.3, 3.2, 3) + 3 * sin(t, 1.7), y: 4 * sin(t, 2.4) }, ki: { r: 7 * jepit(sin(t, 2.6)) }, ka: { r: -6 * jepit(sin(t, 1.3)) } },
      juragan: { badan: { x: 10 * sin(t, 0.6) }, kepala: { r: 5 * sin(t, 0.9) }, ki: { r: 7 * sin(t, 0.9) }, ka: { r: 6 * sin(t, 1.2) } },
    };
  },
  a5: (t) => ({
    juragan: { ki: { r: 5 * sin(t, 1.5) }, ka: { r: -6 * jepit(sin(t, 1.5, 0.5)) }, kepala: { r: 3 * sin(t, 1.1), y: 5 * sin(t, 2.2) }, badan: { r: 1.2 * sin(t, 1.1) } },
    dio: { ka: { r: 3.4 * sin(t, 3.4), y: 5 * sin(t, 3.4, 1) }, ki: { r: 5 * sin(t, 1.3) }, kepala: { r: 7 * ke(t, 0.25, 0.4) - 4, y: -10 * lompat(t, 0.1, 0.3) }, badan: { y: -16 * lompat(t, 0.1, 0.3), r: 1.3 * sin(t, 0.9) } },
  }),
  a6a: (t) => {
    const naik = 1 - pegas(t, 0.02, 1.9, 8);
    return { juragan: { ka: { r: 34 * naik + 4 * sin(t, 2.6) }, ki: { r: 4 * sin(t, 1.7) }, kepala: { r: -3 * naik + 2.4 * sin(t, 2.1), y: 5 * sin(t, 4.2) }, badan: { y: 10 * naik, r: 1.2 * sin(t, 1.4) } } };
  },
  a6b: (t) => {
    const pijat = sin(t, 3.7);
    return {
      aron: { badan: { x: 330 * (1 - pegas(t, 0, 1.7, 11)), r: 1.8 * sin(t, 1.85) }, ki: { y: 11 * pijat, x: 4 * pijat }, ka: { y: -11 * pijat, x: -4 * pijat }, kepala: { r: 4.5 * sin(t, 1.85, 0.5), y: 5 * sin(t, 3.7) } },
      juragan: { badan: { y: 5 * sin(t, 3.7, 1), r: 1.3 * pijat }, kepala: { r: 4 * sin(t, 1.85), y: 5 * sin(t, 3.7, 0.6) }, ki: { r: 2.5 * sin(t, 1.85) }, ka: { r: -2.5 * sin(t, 1.85) } },
      dio: { badan: { y: -36 * lompat(t, 0.12, 0.3), r: -1.6 * ke(t, 0.1, 0.2) }, kepala: { r: 4 * getar(t, 0.3, 3, 2.4) + 2 * sin(t, 1.1) }, ki: { r: 8 * lompat(t, 0.1, 0.4) }, ka: { r: -8 * lompat(t, 0.1, 0.4) } },
    };
  },
  a7: (t, T) => {
    const serobot = mulai("Saya SPV") - 0.2, dorong = mulai("Dio cuma"), marah = mulai("Magang lima");
    const h = pegas(T, serobot, 1.4, 8), d = pegas(T, serobot + 0.13, 1.6, 7), m = ke(T, marah - 0.1, 0.12);
    const dua = pegas(t, 0.1, 2.4, 8), sorong = lompat(T, dorong, 0.34) + lompat(T, dorong + 0.48, 0.34);
    return {
      juragan: { ki: { r: -18 * (1 - dua) + 5 * sin(t, 1.6) }, ka: { r: 4 * sin(t, 0.9) }, kepala: { r: 6 * ke(T, serobot + 0.1, 0.2) - 3 * m + 2 * sin(t, 0.8) }, badan: { x: -16 * getar(T, serobot + 0.1, 2.2, 4) } },
      hendra: { badan: { x: -980 * (1 - h), r: 5 * getar(T, serobot, 1.8, 4) + 2.2 * sorong }, ka: { r: -5 * sorong, x: 14 * sorong }, ki: { r: 7 * sin(t, 1.5) }, kepala: { r: -4 * m * sin(t, 2.2) } },
      dio: { badan: { x: -300 * (1 - d) + 16 * sorong, r: 9 * getar(T, serobot + 0.13, 1.7, 3.6) + 1.6 * sorong, y: -26 * lompat(T, serobot + 0.13, 0.3) - 24 * m * Math.abs(sin(T - marah, 1.6)) }, kepala: { r: 5 * getar(T, dorong, 3, 3) + 4 * m * sin(t, 2.3) }, ki: { r: 7 * m * sin(t, 3.1) }, ka: { r: -8 * m * sin(t, 2.9) + 3 * sin(t, 1.2) } },
    };
  },
  a8a: (t, T) => {
    const j = pegas(t, 0, 1.2, 7), tunjuk = lompat(T, mulai("Pikapnya"), 0.4) + lompat(T, mulai("Pikapnya") + 0.85, 0.4);
    const kaget = (d: number, k: number): Khusus => ({ badan: { y: -k * lompat(t, 0.18 + d, 0.3), r: 1.2 * sin(t, 1.3, d * 20) }, kepala: { r: 5 * getar(t, 0.4 + d, 3, 3) + 2.5 * sin(t, 1.4, d * 30), y: 4 * sin(t, 2.6, d * 9) }, ki: { r: 7 * lompat(t, 0.2 + d, 0.4) + 3 * sin(t, 2) }, ka: { r: -7 * lompat(t, 0.2 + d, 0.4) - 3 * sin(t, 2.2) } });
    return {
      jenderal: { badan: { x: 860 * (1 - j), r: -4 * getar(t, 0.05, 1.3, 4) }, kepala: { r: 6 * getar(t, 0.15, 1.6, 3) }, telki: { r: 22 * getar(t, 0.1, 1.9, 3) }, telka: { r: 22 * getar(t, 0.1, 1.9, 3) } },
      juragan: { ka: { r: -7 * tunjuk, x: 10 * tunjuk }, badan: { r: 1.6 * tunjuk }, ki: { r: 4 * sin(t, 1.2) } },
      hendra: kaget(0, 50), dio: kaget(0.06, 40), aron: kaget(0.12, 46),
    };
  },
  a8b: (t) => ({ jenderal: { badan: { sy: 1 + 0.012 * sin(t, 0.9) }, kepala: { r: 6 * ke(t, 0.15, 0.4) - 7 * ke(t, 0.65, 0.35), y: 8 * lompat(t, 0.7, 0.36) }, rahang: { y: 7 * Math.abs(sin(t, 1.7)), x: 5 * sin(t, 1.7) } } }),
  a9a: (t) => ({ jenderal: { badan: { y: -12 * ke(t, 0, 0.1) * (t < 0.18 ? 1 : 0) + 12 * getar(t, 0.18, 6, 10) }, kepala: { y: 24 * lompat(t, 0.12, 0.26) - 8 * ke(t, 0.44, 0.2), r: 5 * ke(t, 0.45, 0.3) }, telki: { r: 13 * getar(t, 0.18, 4, 4) }, telka: { r: -13 * getar(t, 0.18, 4, 4) } } }),
  a9b: (t, T) => {
    const beri = 1 - pegas(t, 0, 1.8, 9), angguk = lompat(T, mulai("Siap, Bos"), 0.3) + lompat(T, mulai("Siap, Bos") + 0.33, 0.3);
    return {
      jenderal: { kepala: { r: 4 * ke(t, 0.2, 0.4), y: 10 * lompat(t, 0.05, 0.3) }, rahang: { y: 4 * Math.abs(sin(t, 1.8)) } },
      dio: { badan: { x: 26 * beri, r: -2.4 * angguk }, ki: { r: -9 * beri + 2 * sin(t, 1.7) }, kepala: { r: -5 * angguk, y: 14 * angguk }, ka: { r: 3 * sin(t, 1.4) } },
    };
  },
  a10a: (t) => ({
    jenderal: { rahang: { y: 5 * Math.abs(sin(t, 1.9)) * ke(t, 1.1, 0.1) }, kepala: { y: -10 * lompat(t, 0.72, 0.4) + 3 * ke(t, 1.1, 0.3) }, telki: { r: 16 * getar(t, 0.85, 2.4, 3.4) }, telka: { r: 16 * getar(t, 0.85, 2.4, 3.4) } },
    hendra: { badan: { x: -30 * ke(t, 0, 0.5) + 30 - 22 * lompat(t, 1.15, 0.5) - 18 * lompat(t, 1.75, 0.45), r: -1.6 * lompat(t, 1.15, 0.5) + 1.2 * sin(t, 1) }, ki: { r: 4 * sin(t, 2.1), y: 5 * sin(t, 2.1) }, ka: { r: 4 * sin(t, 2.1), y: 5 * sin(t, 2.1) } },
  }),
  a10b: (t) => tarikDasi(t, 1),
  a10c: (t, T) => ({ ...tarikDasi(t, 0.8), dio: { badan: { r: 0.6 * sin(t, 0.4), y: -7 * lompat(T, mulai("Dia nggak") + 0.72, 0.4) }, kepala: { r: 5 * ke(T, mulai("Dia nggak") + 1.5, 0.3) } } }),
};
/** Jenderal mengunyah dan menarik dasi; Hendra terhuyung */
function tarikDasi(t: number, k: number): Record<string, Khusus> {
  const kunyah = Math.abs(sin(t, 1.85)), tarik = lompat(t % 0.95, 0.12, 0.42);
  return {
    jenderal: { rahang: { y: 15 * k * kunyah, x: 5 * sin(t, 1.85) }, kepala: { r: -6 * k * tarik, y: 5 * kunyah, x: -8 * tarik }, telki: { r: 8 * k * sin(t, 1.85) }, telka: { r: -6 * k * sin(t, 1.85) } },
    hendra: { badan: { r: -4.2 * k * tarik, x: -10 * tarik }, kepala: { r: 7 * k * sin(t, 2.3), y: 6 * sin(t, 3.4) }, ka: { r: 10 * k * sin(t, 2.6) }, ki: { r: 9 * k * sin(t, 2.9) } },
  };
}

/** Jenderal punya beberapa pose utuh: lapisan mana yang tampil saat ini */
const VARIAN: Record<string, { pose: string[]; kini: (t: number) => string; bagian: string[] }> = {
  a1b: { pose: ["a1b@0", "a1b@0.5", "a1b"], kini: (t) => (t < 0.47 ? "a1b@0" : t < 0.55 ? "a1b@0.5" : "a1b"), bagian: ["jenderal.badan", "jenderal.badanmeja", "jenderal.rahang"] },
  a9a: { pose: ["a9a@0", "a9a@0.5", "a9a"], kini: (t) => (t < 0.11 ? "a9a" : t < 0.18 ? "a9a@0.5" : t < 0.37 ? "a9a@0" : t < 0.45 ? "a9a@0.5" : "a9a"), bagian: ["jenderal.badan", "jenderal.badanmeja"] },
};
const TOLEH = ["a10a@0", "a10a@0.2", "a10a@0.4", "a10a@0.6", "a10a@0.8", "a10a"];
const toleh = (t: number) => TOLEH[Math.round(ke(t, 0.72, 0.36) * 5)];

const kedip = (siapa: string, T: number) => { const f = FASE[siapa]; const u = (T + f * 0.83) % (1.9 + (f % 1) * 0.8); return u < 0.12; };
const berkas = (n: string, q: string) => staticFile(`spv-kambing/lapis/${n.replace("@", "_")}/${q}.${q === "latar" ? "jpg" : "webp"}`);
const tepi = "linear-gradient(to right, transparent, #000 7%, #000 93%, transparent), linear-gradient(to bottom, transparent, #000 7%, #000 93%, transparent)";
const Potong: React.FC<{ n: string; q: string; l: Lapis; m?: M; o?: number; halus?: boolean }> = ({ n, q, l, m, o = 1, halus }) => (
  <Img
    src={berkas(n, q)}
    style={{
      position: "absolute", left: l.k[0], top: l.k[1], width: l.k[2], height: l.k[3], opacity: o, maxWidth: "none",
      ...(m ? { transform: `matrix(${m.map((v) => v.toFixed(5)).join(",")})`, transformOrigin: `${-l.k[0]}px ${-l.k[1]}px` } : {}),
      ...(halus ? { maskImage: tepi, WebkitMaskImage: tepi, maskComposite: "intersect", WebkitMaskComposite: "source-in" } : {}),
    }}
  />
);

export const Panggung: React.FC<{ nama: string; t: number; T: number; buram?: boolean }> = ({ nama, t, T, buram }) => {
  const L = DATA[nama];
  const khusus = ADEGAN[nama]?.(t, T) ?? {};
  const cache: Record<string, Pose> = {};
  const pose = (s: string) => {
    if (!cache[s]) { const a = dasar(s, T), b = khusus[s] ?? {}; cache[s] = Object.fromEntries(Object.entries(a).map(([k, v]) => [k, tambah(v, b[k as keyof Pose])])) as Pose; }
    return cache[s];
  };
  /** matriks lapisan "tokoh.bagian" */
  const matriks = (q: string, D = L): M => {
    const [s, bag] = q.split(".");
    const p = pose(s);
    const b = gerak(D[`${s}.badan`]?.p ?? L[`${s}.badan`].p!, p.badan);
    if (bag === "badan" || bag === "badanmeja") return b;
    if (bag === "ki" || bag === "ka" || bag === "kakiki" || bag === "kakika") return kali(b, gerak(D[q].p!, p[bag]));
    const h = kali(b, gerak((D[`${s}.kepala`]?.p ?? L[`${s}.kepala`].p)!, p.kepala));
    return bag === "rahang" || bag === "telki" || bag === "telka" ? kali(h, gerak(D[q].p!, p[bag])) : h;
  };
  /** bayangan lembut di lantai yang ikut bergeser dan mengecil saat tokoh melompat */
  const bayangan = () => Object.keys(FASE).filter((s) => L[`${s}.badan`]?.p && (s !== "jenderal" || L.kursi)).map((s) => {
    const [x, y] = L[`${s}.badan`].p!;
    const [a, b] = s === "jenderal" ? [L["jenderal.telki"].p!, L["jenderal.telka"].p!] : [L[`${s}.ki`].p!, L[`${s}.ka`].p!];
    const w = Math.hypot(a[0] - b[0], a[1] - b[1]) * (s === "jenderal" ? 3.6 : 2.3);
    const g = pose(s).badan;
    const naik = jepit(-(g.y ?? 0) / 70);
    return (
      <div key={`bayang${s}`} style={{ position: "absolute", left: x + (g.x ?? 0) - w / 2, top: y - w * 0.14, width: w, height: w * 0.3, transform: `scale(${1 - 0.25 * naik})`, opacity: 0.62 - 0.25 * naik, background: "radial-gradient(closest-side, rgba(12,14,20,.85), rgba(12,14,20,.55) 45%, transparent)" }} />
    );
  });
  const mulut = bentuk(T);
  const v = VARIAN[nama];
  const mk = nama === "a10a" ? toleh(t) : null;
  return (
    <div style={{ position: "absolute", left: (1080 - KANVAS.w) / 2, top: (1920 - KANVAS.h) / 2, width: KANVAS.w, height: KANVAS.h, filter: buram ? "blur(5px) saturate(.45)" : undefined }}>
      {(urutan as Record<string, string>)[nama].split(" ").flatMap((q) => {
        const l = L[q];
        if (!l) return [];
        const [s, bag] = q.split(".");
        if (v && (v.bagian.includes(q) || q === "depan")) {
          const kini = q === "depan" ? (nama === "a9a" && t < 0.37 ? "a9a@0" : nama === "a1b" && t < 0.55 ? "a1b@0" : nama) : v.kini(t);
          return v.pose.filter((n) => DATA[n][q]).map((n) => <Potong key={q + n} n={n} q={q} l={DATA[n][q]} m={q === "depan" ? undefined : matriks(q, DATA[n])} o={n === kini ? 1 : 0} />);
        }
        if (mk && s === "jenderal" && ["kepala", "telki", "telka", "rahang"].includes(bag)) {
          const asli = <Potong key={q} n={nama} q={q} l={l} m={matriks(q)} o={mk === nama ? 1 : 0} />;
          return bag === "kepala" ? [...TOLEH.slice(0, 5).map((n) => <Potong key={n} n={n} q={q} l={DATA[n][q]} m={matriks(q)} o={n === mk ? 1 : 0} />), asli] : [asli];
        }
        if (q === "latar") return [<Potong key={q} n={nama} q={q} l={l} />, ...bayangan()];
        if (q === "depan") return [<Potong key={q} n={nama} q={q} l={l} />];
        if (q === "kursi") { const b = pose("jenderal").badan; return [<Potong key={q} n={nama} q={q} l={l} m={[1, 0, 0, 1, b.x ?? 0, 0]} />]; }
        if (q === "genggam") return [<Potong key={q} n={nama} q={q} l={l} m={matriks("juragan.ka")} />];
        if (q === "spk") return [<Potong key={q} n={nama} q={q} l={l} m={matriks("dio.ki")} />];
        if (q === "dasi") return [<Potong key={q} n={nama} q={q} l={l} m={tengah(matriks("hendra.badan"), matriks("jenderal.kepala"), 0.55)} />];
        if (q === "jatuh") { const u = jepit(t / 0.85); return [<Potong key={q} n={nama} q={q} l={l} m={[1, 0, 0, 1, 14 * sin(t, 1.6), -130 + 330 * u * u]} o={1 - ke(t, 0.55, 0.3)} />]; }
        if (q === "efek") {
          const p = [l.k[0] + l.k[2] / 2, l.k[1] + l.k[3] * (nama === "a1b" || nama === "a1" ? 0.85 : 0.5)];
          const denyut = (t0: number, d: number) => (t < t0 ? null : { sk: 0.72 + 0.4 * ke(t, t0, 0.1), y: 0, o: 1 - ke(t, t0 + d, 0.18) });
          let e: { sk: number; y: number; o: number } | null = { sk: 1, y: 0, o: 1 };
          if (nama === "a1b") { const u = t - 0.55; e = u < 0 ? null : { sk: 0.7 + 0.34 * ke(u, 0, 0.16), y: -150 * u + 260 * u * u, o: 1 }; }
          else if (nama === "a1") e = { sk: 1.02 + 0.05 * ke(t, 0, 0.4), y: -40 * t + 200 * t * t, o: 1 - ke(t, 0.36, 0.2) };
          else if (nama === "a3") { const w = [0.07, mulai("Satu") + 1.02 - T + t, mulai("Satu") + 1.5 - T + t].filter((x) => t >= x).pop(); e = w === undefined ? null : denyut(w, 0.2); }
          else if (nama === "a9a") e = denyut(0.18, 0.42);
          else if (nama === "a6b") e = { sk: 1 + 0.05 * sin(t, 3.7), y: 8 * sin(t, 3.7), o: ke(t, 0.4, 0.15) * (0.45 + 0.55 * jepit(sin(t, 3.7) + 0.6)) };
          return [<Potong key={q} n={nama} q={q} l={l} m={gerak(p, { sx: e?.sk ?? 1, sy: e?.sk ?? 1, y: e?.y ?? 0 })} o={e?.o ?? 0} />];
        }
        const m = matriks(q);
        const isi = [<Potong key={q} n={nama} q={q} l={l} m={m} />];
        if (bag === "kepala" && s !== "jenderal") {
          const ada = ["m", "a", "e", "o", "u"].filter((x) => L[`${s}.mulut_${x}`]);
          const v0 = mulut?.siapa === s ? mulut.v : nama === "a7" && s !== "hendra" ? "m" : null;
          ada.forEach((x) => isi.push(<Potong key={q + x} n={nama} q={`${s}.mulut_${x}`} l={L[`${s}.mulut_${x}`]} m={m} o={v0 === x ? 1 : 0} halus />));
          if (L[`${s}.kedip`]) isi.push(<Potong key={q + "kedip"} n={nama} q={`${s}.kedip`} l={L[`${s}.kedip`]} m={m} o={kedip(s, T) ? 1 : 0} halus />);
        }
        return isi;
      })}
      <AbsoluteFill />
    </div>
  );
};
