# Daihatsu Motion Graphics

Video promo TikTok "jedag jedug" (9:16, 1080×1920, 30 fps) yang dibuat dengan [Remotion](https://remotion.dev).
Potongan, zoom, flash dan teks semuanya dikunci ke ketukan lagu.

## Video yang ada

| ID | Isi | Durasi |
|----|-----|--------|
| `GranMaxPromo` | v1-v2: jedag jedug TikTok, sinkron lagu MP3 | 60 detik |
| `GranMaxIklan` | v3: iklan profesional, pakai lagu MP3 yang sama, potongan tiap bar | 60 detik |
| `MakeupCakey` | edukasi TikTok "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?", tema cerah, 30 fps | 60.2 detik |
| `MakeupCakey2` | versi 2 video cakey, dibuat ulang dari data TikTok Studio: hook kuat + 3 slot terkunci sejak detik 0 | 42 detik |
| `SunscreenEdu` | edukasi TikTok "Udah Pakai Sunscreen, Kok Tetap Kusam & Flek?", tema sinematik cahaya, 30 fps | 70.2 detik |
| `EduEksfoliasi` | edukasi TikTok skincare: eksfoliasi AHA/BHA/PHA, 60 fps, dari voiceover | 63.6 detik |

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
- Video makeup cakey: `python3 scripts/build_cakey.py && python3 scripts/make_edu_audio.py src/cakey.json`,
  lalu `npx remotion render MakeupCakey "out/Kenapa Makeup Orang Lain Mulus, Punyamu Cakey.mp4"`.
  Adegan di `src/cakey/`, transisi (iris, stripes, liquid, flip, zoom, slide) di `src/MakeupCakey.tsx`.
- Video cakey versi 2: `python3 scripts/build_cakey2.py && python3 scripts/make_edu_audio.py src/cakey2.json`, lalu
  `npx remotion render MakeupCakey2 "out/Kenapa Makeup Orang Lain Mulus, Punyamu Cakey v2.mp4" --crf=20`.
  Narasi asli dipangkas ke ±40 dtk (lihat `SEG` di skrip). Adegan di `src/cakey2/`.
- Video sunscreen: taruh narasi di `assets/sun_vo.wav` dan backsound di `assets/sun_bgm.mp3`, lalu
  `python3 scripts/build_sun.py && python3 scripts/make_edu_audio.py src/sun.json` dan
  `npx remotion render SunscreenEdu "out/Udah Pakai Sunscreen, Kok Tetap Kusam & Flek.mp4"`.
  `build_sun.py` memotong kalimat placeholder "nama produk" dari narasi (54.75–60.30 dtk).
  Adegan di `src/sun/`, transisi cahaya (flare, blinds, burst, dive, doors) di `src/SunscreenEdu.tsx`.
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
