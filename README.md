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

## Seri Sales (3D Blender, 10 detik, 60 fps)

5 adegan x 2 detik dengan tokoh 3D Dio, Pak Hendra (SPV), dan Pak Rahmat. Hasilnya di `frames_sales/`.

```bash
uv venv -p 3.13 .venv && uv pip install -p .venv/bin/python bpy
.venv/bin/python blender/seri_sales.py frames_sales 1,2,3,4,5 1080 40   # folder, adegan, lebar, sampel
node blender/overlay_sales.js frames_sales                              # teks + storyboard.png
```

- `blender/tokoh.py`: tokoh (pose tangan/kaki, mata, mulut, alis)
- `blender/seri_sales.py`: isi tiap adegan
- `blender/lib.py`: mobil, koin, kamera (dari versi Ayla irit)

### Video 10 detik

```bash
.venv/bin/python blender/seri_sales.py anim out/sales 1,2,3,4,5 720 6   # gerakan 3D, bisa dilanjut kalau berhenti
python3 scripts/make_sales_audio.py out/sales.wav                       # musik 120 BPM + efek suara
node blender/compose_sales.js out/sales out/sales_jpg                   # teks animasi + transisi
ffmpeg -r 60 -i out/sales_jpg/%04d.jpg -i out/sales.wav -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -t 10 -movflags +faststart out/seri_sales.mp4
```

### Seri Sales: 5 gaya visual

```
python blender/gaya.py frames_gaya 1,2,3,4,5 1080 36
node blender/overlay_gaya.js frames_gaya
```

1 Sinematik, 2 Tanah liat, 3 Komik, 4 Neon malam, 5 Miniatur. Hasil: `gaya1..5.png` dan `semua_gaya.png`.

### Dio menurut character sheet

`blender/dio.py` berisi wajah, rambut, kemeja, celana, sepatu dan kartu nama Dio (dipakai otomatis oleh `Tokoh('dio')`).

```
python blender/lembar_dio.py frames_dio badan,wajah,wajah34,depan,samping,belakang,sepatu,sepatu2 1.4 40
node blender/overlay_lembar.js frames_dio
```
