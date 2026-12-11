import type { DioConfig, Mode, Scene } from "./types";

// Contoh DioStyle TANPA footage: semua latar adalah animasi (bg motion).
// Untuk video asli, ganti bg adegan dengan { type: "clip", src: "clips/xxx.mp4", t: 12 }
// atau { type: "image", src: "foto/xxx.jpg" }. Teks & CTA tinggal diedit.
//
// Ketukan mengikuti lagu DIO (130 BPM, ketukan pertama 0.105 dtk).
// Isi "music: 'music.wav'" bila file lagu sudah ada di public/.

const brand = { make: "DAIHATSU", model: "GRAN MAX" };

const cta = {
  beats: 16,
  head: "PROMO AKHIR TAHUN",
  brand: "DAIHATSU GRAN MAX",
  tag: "Teman setia usaha Anda.",
  promo: ["DP RINGAN", "ANGSURAN BERSAHABAT"],
  name: "DIO DAIHATSU",
  phone: "0822-5699-6949",
  note: "Chat WA sekarang!",
  fine: "*Syarat & ketentuan berlaku",
};

const jedagScenes: Scene[] = [
  { beats: 4, bg: { type: "motion", look: "studio" }, text: { style: "kicker", lines: ["BUTUH MOBIL", "BUAT KERJA?"] } },
  { beats: 4, bg: { type: "motion", look: "red" }, text: { style: "kicker", lines: ["YANG TANGGUH", "& IRIT?"] } },
  { beats: 6, bg: { type: "motion", look: "studio" }, in: "flash", leak: true, text: { style: "title", top: "DAIHATSU", main: "GRAN MAX", sub: "PICK UP 1.5" } },
  { beats: 4, bg: { type: "motion", look: "red" }, text: { style: "word", lines: ["TANGGUH", "BANDEL"] } },
  { beats: 4, bg: { type: "motion", look: "studio" }, text: { style: "lower", cat: "MESIN", main: "1.5L Dual VVT-i", sub: "Bertenaga & efisien" } },
  { beats: 8, bg: { type: "motion", look: "studio" }, in: "flash", text: { style: "chip", head: "FITUR", items: ["AC DINGIN", "POWER STEERING", "KABIN LEGA"] } },
  { beats: 4, bg: { type: "motion", look: "red" }, text: { style: "word", lines: ["KERJA KERAS", "UNTUNG DERAS"] } },
  { beats: 6, bg: { type: "motion", look: "studio" }, in: "flash", leak: true, text: { style: "statement", a: "Mau usaha", b: "makin lancar?" } },
];

const eleganScenes: Scene[] = [
  { beats: 8, bg: { type: "motion", look: "night" }, text: { style: "kicker", lines: ["Setiap usaha", "butuh partner yang bisa diandalkan."] } },
  { beats: 8, bg: { type: "motion", look: "studio" }, text: { style: "title", top: "DAIHATSU", main: "GRAN MAX", sub: "Pick Up  ·  Blind Van" } },
  { beats: 6, bg: { type: "motion", look: "night" }, text: { style: "lower", cat: "MESIN", main: "1.5L Dual VVT-i", sub: "Bertenaga & efisien" } },
  { beats: 8, bg: { type: "motion", look: "studio" }, text: { style: "chip", head: "FITUR", items: ["AC & Power Steering", "Kabin lega", "Bak rata & kuat"] } },
  { beats: 6, bg: { type: "motion", look: "night" }, text: { style: "statement", a: "Dirancang untuk", b: "kerja keras." } },
];

const base = (mode: Mode, scenes: Scene[]): DioConfig => ({
  mode,
  fps: 30,
  bpm: 130,
  t0: 0.105,
  brand,
  scenes,
  cta,
});

export const dioJedagDemo = base("jedag", jedagScenes);
export const dioEleganDemo = base("elegan", eleganScenes);
