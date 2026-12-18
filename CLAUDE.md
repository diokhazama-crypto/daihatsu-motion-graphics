# Panduan proyek video edukasi TikTok

Pengguna menulis dalam bahasa Indonesia santai. Balas dalam bahasa Indonesia.

## Alur wajib untuk video edukasi baru

Video **"Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?"** (`src/MakeupCakey.tsx`, `src/cakey/`) yang paling ramai.
Pengguna menilai penonton suka bagian **interaktif yang bikin penasaran**: kartu bernomor yang terkunci ("?")
lalu terbuka satu per satu (`Sebab` di `src/cakey/scenesA.tsx`). Pakai alur dan pola ini sebagai acuan.

### Data TikTok Studio video cakey (±12 jam setelah posting, 320 tayangan — sampel masih kecil)
- 98,3% tayangan dari For You (Saran); pencarian 0%.
- Waktu tonton rata-rata 9,2 dtk dari 60 dtk; yang menonton sampai habis 2,46%.
- Retensi: sekitar separuh penonton pergi dalam ±5 dtk pertama, lalu landai rendah.
- Puncak "suka" di **0:05** (wajah jadi "topeng" + label RETAK/MENGGUMPAL), puncak kecil ±0:12, **0% setelah 0:16**.
- Artinya: momen visual paling kuat ada di hook. Kartu terkunci baru muncul di 0:14, saat kebanyakan penonton sudah pergi,
  jadi datanya belum bisa membuktikan pola itu bekerja — tapi pola rasa penasaran harus dipindah ke awal.

### Data video cakey v2 (`MakeupCakey2`, 42 dtk, efek mahal; ±5 jam setelah posting, 533 tayangan)
- Waktu tonton rata-rata 7,4 dtk (18% durasi; v1: 9,2 dtk = 15%). Yang menonton sampai habis 3,34% (v1: 2,46%). Pengikut baru 0.
- Puncak "suka" di **0:02** (±16%, wajah topeng retak + 3 slot terkunci di frame pertama), puncak kedua ±0:05, lalu kecil-kecil sampai ±0:24 (area kartu penyebab); 0% setelah ±0:25 (v1: 0% setelah 0:16).
- Tayangan memuncak di jam ke-3–4 lalu turun (gelombang FYP pertama).
- Artinya: hook di frame pertama terbukti menarik "suka" lebih awal, dan kartu penyebab ikut disukai. Masalah utama masih penonton pergi sebelum ±8 dtk
  (rata-rata 7,4 dtk = sebelum "SALAH!" di 8,5 dtk). Belum ada alasan untuk follow. Rata-rata waktu tonton dalam detik turun dibanding v1, padahal persentasenya naik — jangan klaim hook "sudah berhasil".
- Belum ada data grafik retensi per detik; minta lagi saat 24/48 jam sebelum mengubah aturan.

### Aturan dari data (wajib)
1. **Detik 0–2 sudah penuh**: visual paling dramatis (seperti wajah "topeng") tampil di frame pertama, bukan setelah animasi masuk.
2. **Buka "loop penasaran" di 3 detik pertama**: tampilkan slot terkunci 1-2-3 (atau janji "no. 3 paling sering") sejak hook,
   lalu buka satu per satu sepanjang video. Jangan tunggu sampai detik 14.
3. **Lebih pendek**: utamakan 25–40 dtk. Potong pengulangan; satu poin = satu adegan.
4. Ganti visual tiap ±2–3 dtk; tiap adegan punya satu aksi yang jelas.
5. Bandingkan lagi data setelah 48 jam dan untuk video berikutnya sebelum mengubah aturan ini.

### Urutan adegan (contoh dari video cakey, 60 dtk)

| # | Adegan | Isi | Pola interaktif |
|---|--------|-----|-----------------|
| 1 | Hook (0–6 dtk) | masalah yang relate ("makeup retak, menggumpal, kayak topeng") | label masalah muncul satu-satu di sekitar ilustrasi |
| 2 | Kebiasaan keliru | yang biasanya dilakukan orang ("tambah foundation") | aksi visual (pump, tetes, meter "lapisan" naik) |
| 3 | **"Salah!"** | stempel/hentakan full layar, musik berhenti sejenak | potongan keras (cut), tanpa caption |
| 4 | Penjelasan konsep | grafik/konsep "lebih banyak ≠ lebih bagus" | kurva tergambar + titik bergerak, catatan "*grafik konsep" |
| 5 | **Daftar penyebab bernomor** (slot terkunci sebaiknya sudah dipamerkan di hook) | 3 penyebab | **semua slot muncul terkunci (lingkaran putus-putus, garis placeholder, "?"), lalu tiap kartu FLIP terbuka tepat saat narator menyebutnya; kartu aktif diberi bingkai tebal** |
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

### Pemancing komen (wajib sejak video body care; komen hampir nol di versi sebelumnya)
Alur tetap sama, tapi tiap video harus memberi penonton jawaban **1 kata/angka** yang gampang diketik, muncul di 4 titik:
1. **Hook** (saat slot no. 3 menyala): stiker "Tebak no. 3 apa? tulis tebakanmu di komen" menunjuk slot 3.
2. **Kebiasaan keliru**: stiker "Kamu pernah juga? ketik PERNAH" (pengakuan = komen paling ringan).
3. **Kartu no. 3 terbuka**: stiker "Tebakanmu bener? ketik BENER".
4. **CTA polling**: kartu bernomor **1** dan **2** + banner "ketik 1 atau 2 di komen".
Komponen: `CommentSticker` dan `Poll` di `src/body/common.tsx`. Caption juga minta tebakan + angka, dan akun sendiri menyematkan komentar pertama (pendapat asli, bukan menyamar jadi orang lain).
Bandingkan jumlah komen setelah 48 jam sebelum mengubah aturan ini.

### Gaya visual
- Video cakey: tema cerah (krem, pink, kuning), kartu putih bergaris tinta, font Montserrat + Playfair italic.
- Video baru boleh ganti palet/ilustrasi/transisi supaya tidak monoton (contoh: `src/SunscreenEdu.tsx` tema cahaya),
  tapi **alur dan pola interaktif di atas tetap dipakai**.
- **Bentuk harus rapi dan mulus.** Jangan mendeformasi bentuk per titik (tetes/cairan "goyang" lewat path yang berubah tiap frame) — pengguna menilai itu "peyot, kayak AI". Gerak hidup cukup lewat transform (squash & stretch, scale, rotate, flip), partikel, jejak gerak, riak, kilau.
- **Karakter Sari** (`src/sari/Sari.tsx`): dalam **satu video pakai satu baju utama** (mis. satu baju formal/kuliah untuk "sehari") — jangan gonta-ganti baju tiap adegan.
  Ganti baju hanya kalau cerita benar-benar butuh (mis. adegan tidur). **Video baru = baju beda** dari video sebelumnya. Ekspresi & pose tetap berubah per adegan; bando/handuk/keringat hanya kalau cocok.
- **Gaya = video GPT "Foundation-Pink" (acuan utama, 6,3k tayangan), hanya karakternya Sari.** Komposisi per adegan:
  - **Hook**: Sari setengah badan BESAR di tengah (kepala ±40% lebar layar, x≈540), masalah digambar langsung di wajah/badannya, label menunjuk ke wajah, slot 1-2-3 di bawah.
  - **Kebiasaan keliru**: objek kebiasaannya besar di tengah (mis. deret shade + keranjang), tanpa karakter.
  - **Penyebab / "ternyata" / analogi**: close-up detail TANPA karakter (tetes + partikel oksidasi, bola "?", potongan lapisan kulit dengan sel & kelenjar, sinar pantul, pantai pasir kering vs basah).
  - **Langkah 1-2-3**: Sari setengah badan BESAR sedang melakukan langkahnya (pegang cermin, swatch di rahang), prop kecil di sampingnya; judul atas berganti "LANGKAH n" + kalimat langkah; pelacak 3 langkah tetap di bawah.
  - **Jangan** Sari kecil di pojok dengan produk besar di samping — pengguna menilai itu salah.
- 60 fps (permintaan pengguna sejak 19 Des; `finish(..., fps=60)`), 1080×1920. Zona aman TikTok: judul y≈280–600, konten y≈600–1230, caption mulai y≈1310, hindari x>940 (ikon kanan).

## Pipeline
1. Narasi → `assets/<nama>_vo.wav`; transkrip kata pakai faster-whisper (decode ffmpeg ke f32le dulu), simpan `scripts/<nama>_words.json`.
2. Cek onset kata penting (terutama "Salah!") dengan envelope energi; whisper sering telat ±0,4–1 dtk.
3. Placeholder yang ikut terbaca TTS (mis. "nama produk") dipotong dari audio.
4. `scripts/build_<nama>.py` → `src/<nama>.json` (adegan, caption, SFX, kunci `vo`/`audio`/`bgm`).
5. `python3 scripts/make_edu_audio.py src/<nama>.json` → `public/<audio>`; backsound file (`bgm`, `bgm_level`, `duck`) atau musik sintesis. Target −14 LUFS.
6. Render `npx remotion render <Id> "out/<judul>.mp4" --crf=20`, lalu kompres `ffmpeg -crf 23 -preset slow -tune grain`.
7. Cek frame (contact sheet) sebelum dikirim. Klaim angka di grafik konsep diberi catatan "*ilustrasi/konsep". Kemasan produk digambar generik.
