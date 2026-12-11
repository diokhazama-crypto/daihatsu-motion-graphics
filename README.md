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

## DioStyle (template gabungan)

Satu komponen untuk semua video DIO DAIHATSU: `src/dio/DioStyle.tsx`.
Isi video ditulis sebagai data (`DioConfig`, lihat `src/dio/types.ts`), dan `mode` yang menentukan gayanya:

- `mode: "jedag"`: gaya v1-v2. Zoom, whip, flash, kilau cahaya, teks Anton tebal + kotak kuning, CTA dengan tombol WA hijau.
- `mode: "elegan"`: gaya v3. Dissolve, slide, lower-third, Montserrat + Playfair italic, grain, color grade.

Panjang tiap adegan diisi dalam **ketukan lagu** (`beats`), jadi potongan selalu jatuh di ketukan.
Latar adegan bisa berupa `motion` (animasi tanpa footage: `studio`, `red`, `night`), `clip` (video di `public/`), atau `image` (foto dengan Ken Burns).
Gaya teks yang tersedia: `kicker`, `title`, `word`, `chip`, `lower`, `statement`. Transisi: `cut`, `flash`, `zoom`, `whip`, `dissolve`, `slide`, `black` (kalau dikosongkan, dipilih otomatis sesuai mode).

Contoh tanpa footage ada di `src/dio/demo.ts`:

```bash
npx remotion render DioJedag  out/DioJedag_demo.mp4
npx remotion render DioElegan out/DioElegan_demo.mp4
```

Untuk mobil lain, salin `demo.ts`, lalu ganti `brand`, `scenes`, `cta` dan (opsional) `music`, kemudian daftarkan di `src/Root.tsx`.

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
