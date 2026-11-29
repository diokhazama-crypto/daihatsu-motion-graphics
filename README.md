# Daihatsu Motion Graphics

Video promo TikTok "jedag jedug" (9:16, 1080×1920, 30 fps) yang dibuat dengan [Remotion](https://remotion.dev).
Potongan, zoom, flash dan teks semuanya dikunci ke ketukan lagu.

## Video yang ada

| ID | Isi | Durasi |
|----|-----|--------|
| `GranMaxPromo` | v1-v2: jedag jedug TikTok, sinkron lagu MP3 | 60 detik |
| `GranMaxIklan` | v3: iklan profesional, pakai lagu MP3 yang sama, potongan tiap bar | 60 detik |

Render versi 3:

```bash
python3 scripts/prep_music.py assets/lagu.mp3   # public/music.wav (lagu MP3, sama dgn v1-v2)
python3 scripts/build_iklan.py        # src/iklan.json (edit SHOTS/TEXTS/CTA di sini)
npx remotion render GranMaxIklan out/granmax_iklan.mp4 --crf=18
```

## Roasting dengan karakter (`DioRoasting`)

Gaya video "roasting" ala presenter kartun di kanan bawah: karakter sales Daihatsu
(`assets/avatar/*_sheet.png`) bicara dengan lip-sync, kedip, goyang, angguk tiap kata, dan
condong ganti pose tiap kalimat. Saat ada sisipan heboh ("WADUH!", "HAJAR!") gambar langsung
dipotong ke close-up ekspresi dengan garis kejut dan teks besar. Teks muncul satu kata per layar.
Pembukanya komentar penonton, lalu segmen "Pertama! / Kedua! Mesin! / Masuk ke kabin!",
dan ditutup promo, kontak, dan Follow. Setiap hujatan dibalik jadi pujian.

```bash
pip install edge-tts numpy pillow
python3 scripts/prep_avatar.py       # sprite green screen -> public/avatar/*.png (mulut & kedip ditempel ke 1 badan)
python3 scripts/build_roasting.py    # naskah -> suara TTS + lip-sync -> public/roasting/audio.wav, src/roasting.json
npx remotion render DioRoastingToon out/dio_roasting_toon.mp4 --crf=20   # karakter digambar kode (SVG)
npx remotion render DioRoasting out/dio_roasting.mp4 --crf=20             # karakter dari foto (sprite)
```

- **Versi karakter kode** (`src/Toon.tsx`): karakter vektor dengan rig kepala, alis, mata, mulut, dan
  lengan IK (bahu-siku-tangan). Karakter bisa menunjuk konten, tangan di pinggang, tangan terbuka,
  dan saat reaksi bisa ketawa, kaget, kepal tangan, atau pegang dagu. Pose per kalimat diatur lewat `pose=` di `LINES`.

- **Naskah / ekspresi / latar**: edit `LINES` di `scripts/build_roasting.py` (`kind="react"` + `face=0..7` untuk close-up).
- **Latar video**: memakai `public/clips/*.mp4` (`shot=(klip, detik, label)`). Kalau klip belum ada, latar berupa placeholder berlabel. Jalankan ulang `build_roasting.py` setelah klip ada.
- **Suara asli**: suara saat ini dari TTS (`id-ID-ArdiNeural`). Untuk rekaman sendiri, ganti `public/roasting/audio.wav`. Lip-sync dan teks mengikuti timing TTS, jadi rekaman harus mengikuti ritme yang sama.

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
