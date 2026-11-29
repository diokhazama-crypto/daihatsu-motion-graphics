---
name: dio-roasting
description: Buat video gaya "Dio roasting" — footage + voice over (video mp4 dari user) ditambah karakter presenter sales Daihatsu (kartun 3D, karakter foto tanpa tangan) yang lip-sync ke suara, teks per kata, close-up reaksi, kartu komentar pembuka dan CTA Dio Daihatsu. Pakai setiap kali user bilang "Dio roasting", "pakai animasi Dio", "buat video pakai karakter", atau mengirim video voice over untuk dibuatkan versi berkarakter.
---

# Dio roasting

Gaya yang sudah disetujui user (video referensi: `out/dio_vo.mp4`, komposisi `DioVO`).
Jangan ubah gaya tanpa diminta. Bahasa ke user: Indonesia santai.

## Gaya yang DIKUNCI (sudah disetujui)

- **Karakter**: karakter foto sales Daihatsu TANPA tangan (`CHARACTER = "sprite"`, sprite `public/avatar/talk_*/blink_*`),
  kanan-bawah layar. **Badan DIAM** (`MOTION = "diam"`): hanya mulut lip-sync + kedip. User TIDAK suka badan getar/goyang.
  Versi bertangan (rig) & gerak goyang ada di kode tapi JANGAN dipakai kecuali user minta.
- **Latar**: footage asli user utuh, tidak dipotong, sinkron dengan suaranya (`LEAD = 0`).
- **Teks**: 1 kata per layar, Anton tebal miring, putih bergaris hitam; kata penting kuning (`HL`).
  Posisi `CAP_Y = 930` (di bawah judul bawaan footage, di atas kepala karakter). Kalau footage punya teks di area itu, geser `CAP_Y`.
- **Close-up reaksi**: 1–3 kali, di frasa paling "heboh" (mis. "banyak banget", "gagah", "irit banget").
  Ekspresi `face`: 0 senyum miring, 1 kaget, 2 curiga, 3 ketawa, 4 sombong, 5 marah, 6 panik, 7 mikir. Teks besar = frasanya + "!".
- **Pembuka**: kartu "Balas komentar @calon_pembeli" berisi pertanyaan penonton yang dijawab kalimat pertama voice over
  (`until_word` = kata terakhir kalimat pertama).
- **Penutup (CTA)**: mulai di kalimat ajakan ("Penasaran…", "Langsung hubungi…") — kartu promo merah-putih,
  `DIO DAIHATSU`, WA `0822-5699-6949`, lalu tombol Follow di kata "hubungi"/ajakan terakhir (`comment: None`).
  Kalau voice over menyuruh "ketik X di komentar", pakai `comment: "X"` (kolom komentar mengetik X).
- Durasi video = durasi video user. Render: `--crf=23 --audio-bitrate=160k`.

## Langkah

1. Siapkan (user kirim video mp4 dengan suara):
   ```bash
   python3 scripts/dio_prepare.py "<path video>"
   ```
   Hasil: footage `public/clips/vo_dio.mp4`, suara `assets/vo_dio/voice.wav`, transkrip `scripts/vo_dio_words.json`,
   dan daftar kata bernomor di terminal.
2. Periksa transkrip: koreksi ejaan nama mobil/merek/tempat langsung di `scripts/vo_dio_words.json`
   (tambahkan koreksi umum ke `FIX`/`SPLIT` di `dio_prepare.py`). Lihat beberapa frame footage untuk tahu posisi teks bawaan.
3. Isi `scripts/build_vo_dio.py` sesuai nomor kata: `REACTS`, `HL`, `CARD` (teks + `until_word`),
   `CTA` (`start_word`, `comment_word`, `promo`, `comment`), `CAP_Y` bila perlu.
4. Build & cek sebelum render (hemat kuota user — kirim gambar diam dulu bila ada perubahan gaya):
   ```bash
   python3 scripts/build_vo_dio.py
   npx tsc --noEmit -p .
   npx remotion still DioVO /tmp/x.png --frame=<f> --scale=0.4
   ```
   Cek: teks tidak menabrak teks footage, kartu CTA terbaca, close-up muncul di frasa yang benar.
5. Render & kirim:
   ```bash
   npx remotion render DioVO out/dio_vo.mp4 --codec=h264 --crf=23 --audio-bitrate=160k
   ```
   Kirim `out/dio_vo.mp4` ke user. Commit & push (jangan commit `public/clips/`, `out/`).
   Kalau ingin menyimpan hasil sebelumnya, salin dulu `out/dio_vo.mp4` ke nama lain.

## Catatan

- Mesin bersama: `scripts/build_ayla.py` (lip-sync, kedip, SFX, JSON) → `src/DioRoasting.tsx` (`makeRoasting`).
  `build_vo_dio.py` hanya mengisi konfigurasi.
- Teks kartu komentar dan handle `@dio.daihatsu` adalah karangan; tanyakan user bila ada nama akun asli.
- Video roasting dengan naskah TTS (tanpa voice over user): `scripts/build_roasting.py` → komposisi `DioRoasting`.
