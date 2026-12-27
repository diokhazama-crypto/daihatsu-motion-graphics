---
name: iklan-stickman-3d
description: Buat iklan komedi stickman 3D vertikal 9:16 sekitar 30 detik (hook konflik, produk ditahan sampai tengah, bukti, punchline, ajakan beli) dengan Blender lewat Python, suara, dan teks Remotion. Pakai saat pengguna minta iklan kartun 3D, stickman, "gaya TypeMotion", sidang lucu, atau video cerita promo Gran Max/produk lain dengan kamera sinematik.
---

# Iklan stickman 3D

Contoh jadi: "Sidang Gran Max" (`scripts/sidang.py`, komposisi Remotion `SidangGranMax`).
Yang ditiru dari video rujukan hanya **teknik** (struktur, ritme, bahasa kamera). Tokoh, naskah, set, dan merek
harus selalu baru; jangan menyalin karakter, dialog, logo, atau musik milik orang lain.

## Resep cerita (30 detik)

| Waktu | Isi | Aturan |
|---|---|---|
| 0-1,5 | Hantaman + tuduhan | Aksi terbesar di detik pertama. Tanpa logo/salam |
| 1,5-9 | Tuduhan bertumpuk, tanya-jawab pendek | "Pakai X?" "Nggak." Produk belum disebut |
| 9-12 | Produk terungkap | Jeda sepi dulu, lalu produk datang dengan hantaman |
| 12-18 | "Coba." -> bukti | Masalah di awal berbalik jadi beres, terlihat di gambar |
| 18-20 | Punchline | Benda menakutkan jadi konyol (palu raksasa -> palu mainan) |
| 20-26 | Balik ke penonton | "Kamu juga nggak perlu ..." (kekurangan jadi nilai jual) |
| 26-30 | Merek, promo, kontak | Kamera naik, semua tokoh senang |

Dialog maksimal 5 kata per kalimat. Potongan tiap 0,9-2,3 detik. Jangan mengarang harga, diskon, atau
daya angkut: tanyakan ke pengguna, dan tampilkan muatan yang wajar.

## Kamera & gerak

Baca `references/kamera.md` sebelum menulis shot baru.

## Cara kerja

1. Sekali saja: `python3 -m venv ~/bv && ~/bv/bin/pip install bpy numpy` (butuh Python versi yang cocok dengan bpy), `apt-get install espeak-ng`, `npm install`.
2. Tulis dialog + waktu di `scripts/naskah.json`: `[mulai, selesai, tokoh J/A/B, ucapan, subtitel]`. Mulut & subtitel ikut otomatis.
3. Atur shot di `Film.frame(t)` pada `sidang.py` (satu cabang `elif` = satu potongan). Untuk cerita lain, salin file ini. Model siap pakai ada di `kit.py`: `Stick`, `podium`, `gavel`, `stall`, `ruko`, `Truck`, `crate`, `sack`, `carton`, `tree`, `lamp`.
4. Cek diam dulu, minimal satu gambar per potongan, dan **lihat hasilnya**:
   `~/bv/bin/python sidang.py --stills 0.5,2.4,3.9 --size 270 --spp 4 --out /tmp/st`
5. Render penuh (bisa dilanjutkan bila terputus; 4 inti CPU ±1,5 jam per putaran), bagi dua proses paralel `--threads 2`:
   putaran 1 frame genap `--range 0 914 --step 2` + `--range 914 1830 --step 2` (= 30 fps), putaran 2 frame ganjil `--range 1 915 --step 2` + `--range 915 1830 --step 2` (= 60 fps). Tambah `--size 720 --spp 4 --out FR`.
6. `ffmpeg -framerate 60 -i FR/f_%04d.jpg -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 14 -pix_fmt yuv420p public/sidang_raw.mp4`
   (baru frame genap: `-framerate 30 -pattern_type glob -i 'FR/f_*.jpg'`)
7. `python3 scripts/suara.py` -> `public/sidang.wav`. Suara tokoh asli: taruh rekaman `public/voice/01.wav` dst. (urut naskah), lalu ulangi langkah ini. Tanpa rekaman dipakai suara robot sementara.
8. `npx remotion render SidangGranMax out/sidang_granmax.mp4 --crf=18`

Ganti teks/nomor/promo saja: ubah `CTA` di `src/SidangGranMax.tsx`, ulangi langkah 8 (tanpa render 3D ulang).

## Cek sebelum dikirim

- Gerakan mulus: 30/60 fps penuh, tidak ada tokoh yang bergerak 12 fps (pengguna menolak hasil patah-patah).
- Wajah, tangan, dan benda penting tidak terpotong tepi; jempol terbaca sebagai jempol, telunjuk TIDAK terbaca sebagai jari tengah (lihat dari dekat).
- Mobil/benda tidak menembus podium.
- Subtitel di aspal (±75% tinggi layar), tidak menutupi wajah dan di atas tombol TikTok.
- Efek suara jatuh tepat di potongan/hantaman (waktu di `suara.py` harus ikut bila shot digeser).
