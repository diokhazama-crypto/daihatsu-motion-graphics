# Daihatsu Motion Graphics

Video promo TikTok "jedag jedug" (9:16, 1080×1920, 30 fps) yang dibuat dengan [Remotion](https://remotion.dev).
Potongan, zoom, flash dan teks semuanya dikunci ke ketukan lagu.

## Video yang ada

| ID | Isi | Durasi |
|----|-----|--------|
| `GranMaxPromo` | v1-v2: jedag jedug TikTok, sinkron lagu MP3 | 60 detik |
| `GranMaxIklan` | v3: iklan profesional, pakai lagu MP3 yang sama, potongan tiap bar | 60 detik |
| `GranMaxAnimasi` | v4: animasi kartun bercerita, 60 fps, semua gambar + musik dari kode | 45 detik |
| `Komedo` | edukasi 2.5D (three.js): kenapa komedo hitam | 10 detik |
| `Glow` | karakter 3D (VRM): 3 langkah cegah komedo | 12 detik |
| `Skincare` | karakter 3D bicara, ikut suara video acuan: skincare hemat | 47 detik |
| `Gigi` | gigi 3D potongan + karakter: kenapa gigi bolong (`python3 scripts/build_gigi_audio.py`, render 720p `--scale=0.6666666666666666 --gl=swangle`) | 10 detik |
| `Makeup` | wajah sebelum dan sesudah makeup, riasan dilukis di tekstur wajah (`python3 scripts/build_makeup_audio.py`, render sama seperti Gigi) | 10 detik |
| `Ayla` | mobil Daihatsu Ayla 3D dari kode (`src/ayla/mobil.ts`), berputar 360° (tanpa audio, render sama seperti Gigi) | 8 detik |
| `Foundation` | kenapa foundation menggelap: karakter VRoid, potongan kulit, pantai, dan botol 3D dengan suara asli (`python3 scripts/build_foundation.py`, butuh `assets/foundation_ref.mp4`; render 1080×1920 30 fps dengan `--gl=swangle`) | 82,6 detik |
| `Belang` / `Belang60` | kenapa kulit tangan belang: gulung lengan, melanosit & melanin, sinar UV, produk (`python3 scripts/build_belang.py`, butuh `assets/belang_voice.wav`; render 1080×1920 dengan `--gl=swangle`) | 57 detik |
| `Karakter` | gambar katalog: 3 karakter stok VRoid + contoh modifikasi | gambar |

Render Glow: `scripts/ambil_karakter.sh && python3 scripts/build_glow_audio.py && npx remotion render Glow out/glow.mp4 --gl=swangle --crf=17`

Render Skincare: taruh video acuan di `assets/skincare_ref.mp4` (tidak ikut di-commit), lalu `scripts/ambil_karakter.sh && python3 scripts/build_skincare.py && npx remotion render Skincare out/skincare.mp4 --gl=swangle --crf=18`
Karakter: "AvatarSample_A" oleh VRoid Project (lisensi VRoid Hub: boleh komersial & modifikasi, kredit tidak wajib).

Render Komedo: `python3 scripts/build_komedo_audio.py && npx remotion render Komedo out/komedo.mp4 --gl=swangle --crf=17`

Render versi 4 (tidak butuh klip video):

```bash
python3 scripts/build_animasi.py      # naskah -> src/animasi/data.json + public/animasi_audio.wav
npx remotion render GranMaxAnimasi out/granmax_animasi.mp4 --crf=18
```

Narasi opsional: taruh `assets/voice/1.mp3` ... `9.mp3` (satu per kalimat `NASKAH`), jalankan ulang dua perintah
di atas. Durasi adegan mengikuti suara dan musik otomatis mengecil.

Render versi 3:

```bash
python3 scripts/prep_music.py assets/lagu.mp3   # public/music.wav (lagu MP3, sama dgn v1-v2)
python3 scripts/build_iklan.py        # src/iklan.json (edit SHOTS/TEXTS/CTA di sini)
npx remotion render GranMaxIklan out/granmax_iklan.mp4 --crf=18
```

## Struktur

```
src/GranMaxPromo.tsx      komposisi utama (transisi, teks, CTA)
src/timeline.json         HASIL GENERATE: daftar shot & teks dalam frame
scripts/build_timeline.py EDIT DI SINI: urutan shot/teks per ketukan lagu
scripts/prep_music.py     MP3 33 dtk -> music.wav 60 dtk (loop di awal bar)
scripts/prep_clips.sh     konversi video HP (HEVC) -> H.264 1080x1920
public/clips/*.mp4        klip (tidak di-commit, terlalu besar)
public/music.wav          musik (tidak di-commit)
```

## Cara render ulang

```bash
npm install
scripts/prep_clips.sh <folder-video-mentah>     # bikin public/clips/*
python3 scripts/prep_music.py assets/lagu.mp3   # bikin public/music.wav
python3 scripts/build_timeline.py               # bikin src/timeline.json
npm run render                                  # -> out/granmax_promo.mp4
```

Preview interaktif: `npm run studio`.

## Mengganti isi

- **Teks, nomor WA, promo**: ubah `TEXTS` / `CTA` di `scripts/build_timeline.py`, lalu jalankan lagi `build_timeline.py`.
- **Urutan shot**: ubah `SHOTS` (ketukan mulai, nama klip, detik di klip, jenis transisi).
  Transisi yang tersedia: `cut`, `zoom`, `whip`, `spin`, `flash`, `fade`.
- **Lagu lain**: ukur BPM & ketukan pertama (mis. dengan `librosa`), lalu isi `T0` dan `BEAT`
  di `build_timeline.py` dan `prep_music.py`.

Lagu yang dipakai: 130 BPM, ketukan pertama di 0.105 dtk, "jedug" terkuat di awal tiap bar.
