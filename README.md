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

## Versi Ayla irit (frame 3D Blender)

9 frame kunci 1080×1920 untuk video "BBM mahal, nggak bisa hemat?". Hasilnya ada di `frames/`.

```bash
uv venv -p 3.13 .venv && uv pip install -p .venv/bin/python bpy
.venv/bin/python blender/frames.py frames 1,2,3 1080 48   # folder, nomor frame, lebar, sampel
node blender/overlay.js frames                            # tempel teks + bikin storyboard.png (butuh playwright)
```

- `blender/lib.py`: mobil, pohon, toko, koin, pompa, kamera, cahaya
- `blender/frames.py`: isi tiap adegan
- `blender/overlay.js`: teks dan perkiraan waktu

### Video 30 detik

```bash
.venv/bin/python blender/anim.py render 1,2,3,4,5,6,7,8,9 720 8   # gerakan 3D, bisa dilanjut kalau berhenti
.venv/bin/python scripts/make_ayla_audio.py out/ayla.wav          # musik 120 BPM + efek suara
node blender/compose.js render out/jpg                            # teks animasi + transisi
ffmpeg -r 30 -i out/jpg/%04d.jpg -i out/ayla.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out/ayla30.mp4
```

Narasi: suara Supertonic 3 (sid 1, lang `id`, lewat sherpa-onnx) ada di `voiceover/`. Pasang dengan
`python scripts/mix_vo.py out/ayla.wav voiceover out/mix.wav`, lalu ganti audio videonya dengan `out/mix.wav`.
