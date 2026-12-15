# Daihatsu Motion Graphics

Video promo TikTok "jedag jedug" (9:16, 1080×1920, 30 fps) yang dibuat dengan [Remotion](https://remotion.dev).
Potongan, zoom, flash dan teks semuanya dikunci ke ketukan lagu.

## Video yang ada

| ID | Isi | Durasi |
|----|-----|--------|
| `GranMaxPromo` | v1-v2: jedag jedug TikTok, sinkron lagu MP3 | 60 detik |
| `GranMaxIklan` | v3: iklan profesional, pakai lagu MP3 yang sama, potongan tiap bar | 60 detik |
| `EduEksfoliasi` | edukasi TikTok skincare: eksfoliasi AHA/BHA/PHA, 60 fps, dari voiceover | 63.6 detik |
| `EduKetiak` | edukasi TikTok: ketiak gelap (mitos, penyebab, proses melanin, perawatan), 30 fps, gaya flat terang | 61 detik |

## Video edukasi ketiak gelap (`EduKetiak`)

```bash
cp <voiceover.wav> assets/ketiak_vo.wav
python3 scripts/build_ketiak.py     # src/ketiak.json (adegan, caption, SFX; timestamp kata di scripts/ketiak_words.json)
EDU_JSON=src/ketiak.json EDU_OUT=public/ketiak_audio.wav python3 scripts/make_edu_audio.py assets/ketiak_vo.wav
npx remotion render EduKetiak out/edu_ketiak.mp4 --crf=18 --audio-bitrate=320k
```

Adegan: `src/ketiak/scenes1.tsx`, `src/ketiak/scenes2.tsx`; tema & komponen: `src/ketiak/kit.tsx`;
kotak FAKTA/KENAPA per bagian: `FACTS` di `src/EduKetiak.tsx`.

## Video edukasi (`EduEksfoliasi`)

Semua animasi, caption karaoke dan ~100 sound effect dikunci ke **kata** di voiceover
(timestamp per kata dari faster-whisper, disimpan di `scripts/edu_words.json`).

```bash
cp <voiceover.wav> assets/edu_vo.wav
cp <backsound.mp3> assets/edu_bgm.mp3   # opsional; tanpa file ini dipakai musik sintesis
python3 scripts/build_edu.py            # src/edu.json  (adegan, caption, titik peristiwa, SFX)
python3 scripts/make_edu_audio.py       # public/edu_audio.wav (VO + backsound ducking + SFX)
npx remotion render EduEksfoliasi out/edu_eksfoliasi.mp4 --crf=18 --audio-bitrate=320k
```

- Ejaan caption: `FIX` di `build_edu.py`. Waktu kata yang meleset dikoreksi di sana juga.
- Volume backsound: `BGM_LEVEL` di `make_edu_audio.py` (otomatis turun saat ada suara).
- Adegan: `src/edu/scenes1.tsx`, `src/edu/scenes2.tsx`; transisi, caption & HUD: `src/EduEksfoliasi.tsx`.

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
