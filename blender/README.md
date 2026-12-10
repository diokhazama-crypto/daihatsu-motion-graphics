# Video "Kolong Gluduk" — Blender

Video penjelasan 3D 9:16 (1080×1920, 30 fps, 50 detik): mobil lewat polisi tidur, bodi tembus pandang,
shock, link stabilizer, potongan ball joint, tes tekan kap, plus caption gaya TikTok.
Semua dibuat dari kode; satu perintah langsung jadi MP4.

## Yang dibutuhkan
- **Blender 4.2 atau lebih baru** (gratis, blender.org). Disarankan laptop dengan GPU (NVIDIA/AMD/Intel/Apple).
- Tidak perlu ffmpeg / Python terpisah.

## Cara pakai
Buka terminal / Command Prompt **di folder `blender/` ini**, lalu:

```bash
# 1) Uji cepat dulu (resolusi 50%) — cek alur & caption
blender -b -P make_video.py -- --preview

# 2) Render penuh (EEVEE, cepat di GPU) -> out/video.mp4
blender -b -P make_video.py

# Tambah suara (voiceover/musik Anda sendiri, mp3/wav)
blender -b -P make_video.py -- --audio suara.mp3

# Kualitas lebih realistis (Cycles, GPU otomatis terdeteksi: OptiX/CUDA/HIP/oneAPI/Metal)
blender -b -P make_video.py -- --cycles --samples 96

# Lihat beberapa frame sebagai PNG dulu (detik ke-1, 11, 21)
blender -b -P make_video.py -- --stills 1,11,21

# Buka di Blender (GUI) untuk diedit/diputar manual
blender -P make_video.py -- --no-render
```

Windows: kalau `blender` tidak dikenal, pakai path lengkap, mis.
`"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" -b -P make_video.py`
Mac: `/Applications/Blender.app/Contents/MacOS/Blender -b -P make_video.py`

Opsi lain: `--car mobil_lain.glb` (ganti model mobil), `--car kotak` (mobil sederhana tanpa model), `--frames 1-150` (render sebagian), `--out hasil.mp4`, `--save-blend scene.blend`, `--cpu`.

## Model mobil
Default memakai `models/terios.glb`, yaitu **"2024 Daihatsu Terios" oleh Raysh**
(Sketchfab, lisensi **CC BY 4.0**). Lisensi ini mewajibkan atribusi, jadi tulis di deskripsi video:
`Model mobil: "2024 Daihatsu Terios" by Raysh (Sketchfab), CC BY 4.0`.
Detailnya ada di `models/ATTRIBUTION.txt`.

Model ini otomatis diskalakan ke ukuran asli, roda dipisah supaya bisa berputar, dan bagian depannya
dibuat tembus pandang. Model mobil lain (.glb/.fbx/.obj/.blend) bisa dipakai lewat `--car`.
Kalau nama material ban/cat-nya berbeda, buat file `.json` dengan nama yang sama di sebelah modelnya
(isinya lihat `CAR_DEFAULT` di `scene.py`).

## Mengubah isi
| Mau ubah | File |
|----------|------|
| Teks caption, label, panel "6 dari 10", badge pojok | `captions.json` → lalu `pip install pillow` dan `python3 make_overlays.py` |
| Sudut & gerak kamera per shot | `SHOTS` di `make_video.py` |
| Model mobil, warna, lampu, animasi (tekan kap, mantul, ball joint aus) | `scene.py` |

Di `captions.json`: `[kata]` = kotak kuning, `{kata}` = abu-abu, `\n` = baris baru, posisi label dalam piksel 1080×1920.

## Perkiraan waktu render penuh (1.500 frame)
- EEVEE + GPU laptop: ± 10–30 menit
- Cycles + GPU (96 sampel): ± 1–2 jam
- Tanpa GPU (CPU saja): beberapa jam — pakai `--preview` atau `--cycles --samples 16`

Font: Inter (SIL Open Font License, lihat `fonts/LICENSE-Inter.txt`).
