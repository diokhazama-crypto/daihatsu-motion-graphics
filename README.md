# Daihatsu Motion Graphics

Video promo TikTok "jedag jedug" (9:16, 1080×1920, 30 fps) yang dibuat dengan [Remotion](https://remotion.dev).
Potongan, zoom, flash dan teks semuanya dikunci ke ketukan lagu.

## Video yang ada

| ID | Isi | Durasi |
|----|-----|--------|
| `GranMaxPromo` | v1-v2: jedag jedug TikTok, sinkron lagu MP3 | 60 detik |
| `GranMaxIklan` | v3: iklan profesional, pakai lagu MP3 yang sama, potongan tiap bar | 60 detik |
| `EdukasiKusam` | TikTok affiliate edukasi skincare: tokoh 2D berhijab, latar 2.5D, bubble chat kuis, sinkron voiceover | 60 detik |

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

## EdukasiKusam (TikTok affiliate edukasi)

Animasi 100% dari kode: tokoh "Kak Nisa" (SVG, kedip + lip sync dari volume suara + gestur tangan),
latar 2.5D (lapisan parallax + blur kedalaman), bubble chat pilihan A/B dengan tangan yang mengetuk,
kartu "3 tersangka", penampang kulit, kaca pembesar pipi, tabung minyak vs air, checklist kebutuhan,
produk masker + tombol keranjang kuning, dan polling penutup. Subtitle per kata dengan kata kunci disorot.

```bash
python3 scripts/prep_edukasi.py <voiceover.wav>   # public/edukasi_vo.wav, src/edukasi_mouth.json, public/sfx/*
npx remotion render EdukasiKusam out/edukasi_kusam.mp4 --crf=18
```

- Timeline adegan (detik dari voiceover): `T` di `src/edukasi/EdukasiKusam.tsx`
- Ekspresi / kondisi kulit / gerak tangan / posisi tokoh: `EXPR`, `SKINK`, `R_ARM`/`L_ARM`, `POS` di file yang sama
- Teks subtitle: `src/edukasi_captions.json` (transkrip Whisper, sudah dikoreksi)
- Tokoh: `src/edukasi/Character.tsx` · latar: `Background.tsx` · elemen edukasi: `props.tsx` · bubble/tombol: `ui.tsx`
- Produk di video masih generik ("Hydrating Face Sheet Mask", `MaskSachet` di `props.tsx`): ganti dengan produk affiliate kamu.
