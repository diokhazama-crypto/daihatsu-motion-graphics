# Panduan proyek video edukasi TikTok

Pengguna menulis dalam bahasa Indonesia santai. Balas dalam bahasa Indonesia.

## Alur wajib untuk video edukasi baru

Video **"Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?"** (`src/MakeupCakey.tsx`, `src/cakey/`) yang paling ramai.
Menurut pengamatan pengguna, penonton suka bagian **interaktif yang bikin penasaran**: kartu bernomor yang terkunci
("?") lalu terbuka satu per satu mengikuti narasi (`Sebab` di `src/cakey/scenesA.tsx`).
Pakai alur dan pola ini sebagai acuan untuk setiap video edukasi berikutnya.

### Urutan adegan (contoh dari video cakey, 60 dtk)

| # | Adegan | Isi | Pola interaktif |
|---|--------|-----|-----------------|
| 1 | Hook (0–6 dtk) | masalah yang relate ("makeup retak, menggumpal, kayak topeng") | label masalah muncul satu-satu di sekitar ilustrasi |
| 2 | Kebiasaan keliru | yang biasanya dilakukan orang ("tambah foundation") | aksi visual (pump, tetes, meter "lapisan" naik) |
| 3 | **"Salah!"** | stempel/hentakan full layar, musik berhenti sejenak | potongan keras (cut), tanpa caption |
| 4 | Penjelasan konsep | grafik/konsep "lebih banyak ≠ lebih bagus" | kurva tergambar + titik bergerak, catatan "*grafik konsep" |
| 5 | **Daftar penyebab bernomor** | 3 penyebab | **semua slot muncul terkunci (lingkaran putus-putus, garis placeholder, "?"), lalu tiap kartu FLIP terbuka tepat saat narator menyebutnya; kartu aktif diberi bingkai tebal** |
| 6 | Analogi | sehari-hari (ngecat dinding kasar) | animasi sebab-akibat langsung (roller, cat retak) |
| 7–9 | Solusi | langkah 1, 2, 3 + contoh produk | meter (hidrasi 20→100%), perbandingan A vs B, swipe before/after |
| 10 | Cara pakai | langkah praktis | **pelacak langkah (step tracker)** yang maju per langkah |
| 11 | Skenario relate | "ngopi vs kondangan" | dua kartu meter berdampingan |
| 12 | CTA | pertanyaan **"Tim A atau tim B?"** | dua kartu + lencana VS, ajakan komentar |

### Pola "bikin penasaran" yang harus ada di setiap video
- **Slot terkunci → terbuka**: tampilkan dulu jumlah poinnya (1, 2, 3) dalam keadaan tersembunyi, lalu buka satu per satu sinkron dengan kata narator. Minimal satu adegan seperti ini; bisa juga untuk langkah solusi.
- **HUD bab bernomor** di atas (01 MASALAH, 02 KESALAHAN, 03 PENYEBAB, …) dengan progress bar per bab, supaya penonton tahu masih ada bagian berikutnya.
- **Caption karaoke** per kata dengan pil warna pada kata aktif (gaya video cakey paling jelas terbaca).
- **"Salah!"** sebagai titik balik setelah hook.
- **Penutup polling "Tim A vs Tim B"** untuk memancing komentar.
- Setiap animasi dipicu waktu kata di narasi (`EV` dari whisper), bukan waktu kira-kira.

### Gaya visual
- Video cakey: tema cerah (krem, pink, kuning), kartu putih bergaris tinta, font Montserrat + Playfair italic.
- Video baru boleh ganti palet/ilustrasi/transisi supaya tidak monoton (contoh: `src/SunscreenEdu.tsx` tema cahaya),
  tapi **alur dan pola interaktif di atas tetap dipakai**.
- 30 fps, 1080×1920. Zona aman TikTok: judul y≈280–600, konten y≈600–1230, caption mulai y≈1310, hindari x>940 (ikon kanan).

## Pipeline
1. Narasi → `assets/<nama>_vo.wav`; transkrip kata pakai faster-whisper (decode ffmpeg ke f32le dulu), simpan `scripts/<nama>_words.json`.
2. Cek onset kata penting (terutama "Salah!") dengan envelope energi; whisper sering telat ±0,4–1 dtk.
3. Placeholder yang ikut terbaca TTS (mis. "nama produk") dipotong dari audio.
4. `scripts/build_<nama>.py` → `src/<nama>.json` (adegan, caption, SFX, kunci `vo`/`audio`/`bgm`).
5. `python3 scripts/make_edu_audio.py src/<nama>.json` → `public/<audio>`; backsound file (`bgm`, `bgm_level`, `duck`) atau musik sintesis. Target −14 LUFS.
6. Render `npx remotion render <Id> "out/<judul>.mp4" --crf=20`, lalu kompres `ffmpeg -crf 23 -preset slow -tune grain`.
7. Cek frame (contact sheet) sebelum dikirim. Klaim angka di grafik konsep diberi catatan "*ilustrasi/konsep". Kemasan produk digambar generik.
