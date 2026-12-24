export const FPS = 30, FRAMES = 1722;
/** awal adegan mengikuti kalimat narator (detik); pindah dunia ditutup sapuan busa */
export const W = { hook: 0, lepas: 3.02, salah: 6.86, hilang: 8.3, dalam: 12.55, surf: 15.3, dua: 16.9, air: 19.5, minyak: 21.65, angkat: 24.15, bilas: 28.3, keras: 30.78, kering: 36.68, tarik: 39.5, produk: 42.38, kesat: 51.28, ikut: 55.5, end: 57.4 };
/** saat layar tertutup penuh busa = ganti dunia; arah sapuan (derajat) */
export const SAPU: [number, number][] = [[W.dalam, 0], [W.angkat, 90], [W.keras, 180], [W.kering, 0], [W.tarik, -90], [W.produk, 0], [W.kesat, 180]];
