export const FPS = 30, FRAMES = 1866;
/** awal adegan mengikuti kalimat narator (detik) */
export const W = { hook: 0, salah: 5.43, kamar: 6.86, sawo: 7.2, dua: 10.62, kasar: 15.3, kedua: 17.55, sebar: 20.45, nabrak: 22.55, rata: 24.7, banding: 27.55, kulit: 29.45, lapis: 32.45, hidrasi: 34.0, kenyal: 36.2, cahaya: 39.2, glow: 41.0, jangan: 44.2, sendiri: 47.0, produk: 50.3, buka: 53.1, cek: 56.3, ikut: 59.7, end: 62.2 };
/** luncuran butir cahaya di wajah: [mulai, jalur, selesai] */
export const LUNCUR: [number, number, number][] = [[-1.0, 0, 0.8], [1.15, 1, 2.35], [2.7, 2, 4.1]];
/** detik butir cahaya menyentuh permukaan kasar / rata */
export const NR = 16, NH = 20;
export const kenaKasar = (i: number) => 21.1 + i * 0.16;
export const kenaRata = (i: number) => 25.35 + Math.floor(i / 4) * 0.52;
/** butir cahaya memantul di kulit kenyal */
export const LOMPAT = [36.65, 37.35, 38.05, 38.75];
/** sel ke-i (15 sel lapisan terluar) minum di detik */
export const minum = (i: number) => 34.25 + ((i * 7) % 15) * 0.115;
