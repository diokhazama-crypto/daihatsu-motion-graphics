import { halus } from "../foundation/alat";
export const FPS = 30, FRAMES = 1554;
/** awal adegan mengikuti kalimat narator (detik) */
export const W = { hook: 0, hah: 4.2, kok: 4.85, melanin: 6.7, salah: 9.68, lihat: 11.2, partikel: 14.3, sebar: 17.3, mata: 21.9, cerah: 25.5, bilas: 29.85, segar: 34.1, produk: 37.85, tipis: 41.85, provinsi: 45.05, ikut: 48.95, end: 51.8 };
/** dunia kedua (kulit / produk) menutup kamar lewat lingkaran: [mulai masuk, penuh, mulai keluar, habis] */
export const DUNIA = [[6.35, 6.95, 10.8, 11.35], [13.1, 13.7, 25.2, 25.8], [31.5, 32.05, 33.65, 34.2], [37.5, 38.1, 41.4, 41.95]];
export const iris = (t: number) => Math.max(...DUNIA.map(([a, b, c, d]) => halus(t, a, b) * (1 - halus(t, c, d))));
/** sapuan krim penutup layar antar adegan di kamar */
export const SAPU = [45.05];
