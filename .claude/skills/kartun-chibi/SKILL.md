---
name: kartun-chibi
description: Bikin video kartun chibi vertikal 9:16 gaya "Kok Baru Ngeh" (cewek kantoran, cowok di meja, meja rias, panggung parfum) dari file VO, semua gambar digambar pakai kode SVG di Remotion, caption & adegan dikunci ke VO, plus musik & efek suara sintesis. Pakai saat user kirim VO/naskah dan minta animasi kartun/explainer chibi seperti ini, atau minta ubah video KartunScarlett.
---

# Kartun chibi dari VO (Remotion + SVG)

Contoh jadi: komposisi `KartunScarlett` (73 dtk). Semua kode di `src/kartun/`.

## File

| File | Isi |
|---|---|
| `src/kartun/Karakter.tsx` | `Cewek` (pose `down` `fist` `sniff` `hold` `chest`), `Cowok`, mata `open` `closed` `happy` `wide`, mulut `smile` `grin` `flat` `frown` `o`, `Flower` |
| `src/kartun/Latar.tsx` | `Kantor`, `Kursi`, `Meja` (prop `layar` = layar laptop "LAPORAN"), `MejaRias`, `Panggung`, `SemakBunga`, `Botol` (`label`, `sub`, `uid`, `liquid`), `Lotion` |
| `src/kartun/KartunDemo.tsx` | overlay yang dipakai ulang: `Caption` (2-3 baris), `Bubble`, `Hearts`, `JejakWangi`, `PapanSalah`, `JudulBesar`, `Kamera`, `Badge`, `Debu`, `Kelopak` |
| `src/kartun/KartunScarlett.tsx` | mesin shot: baca JSON, render 5 jenis shot |
| `src/kartun/scarlett.json` | storyboard: `shots` + `captions` (semua dalam DETIK) |
| `scripts/make_scarlett_audio.py` | VO + musik sintesis (auto-duck saat VO bicara) + SFX dari JSON |

## Alur kerja

1. **Simpan VO**: `cp <vo> assets/<nama>_vo.wav` (folder `assets/` tidak di-commit).
2. **Transkrip dengan cap waktu** (faster-whisper; decode pakai ffmpeg sendiri karena `av` bawaan error):
   ```bash
   pip install -q faster-whisper numpy scipy
   ```
   ```python
   import numpy as np, subprocess
   from faster_whisper import WhisperModel
   a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",VO,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
   for s in WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="id")[0]:
       print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}")
   ```
3. **Tulis storyboard JSON** (salin `scarlett.json`, ganti `durasi` = durasi VO). Satu shot per ide kalimat, mulai ~0,1-0,3 dtk sebelum kalimatnya. Momen kunci (mis. "Salah!") tepat di detik kata itu.
   - `panggung`: `label`, `sub`, `title`, `titleSub?` (botol tunggal di podium)
   - `jenis`: `pulses` [3 detik] (3 botol cologne/EDP/parfum berdenyut bergantian)
   - `kantor`: `enter?`, `cewek` [[t, arm, eyes|"auto", mouth]], `cowok` [[t, eyes, mouth, blush]], `trail?`, `hearts?`, `bubbles` [[t, teks, "cewek"|"cowok"]]
   - `rias`: `pose` [[t, arm, eyes|"auto", mouth]], `talk?` [t0,t1], `bubble?` [t, teks], `salah?` [t, teks], `trail?`, `spray?` [t...], `lotion?` t
   - `close`: `bubble` [t, teks], `hearts`, `layar?`
   - Waktu di dalam shot = detik absolut (0 = dari awal shot).
   - `captions`: [mulai, selesai, baris putih, baris kuning, baris kecil?]. Teks pendek: ≤ 22 karakter per baris (lebih panjang otomatis mengecil).
4. **Audio**: `python3 scripts/make_scarlett_audio.py assets/<nama>_vo.wav` → `public/scarlett_audio.wav`. Untuk video baru, ubah path JSON & nama output di skrip, dan `staticFile(...)` di komposisi. Jalankan ulang setiap JSON berubah.
5. **Daftarkan** di `src/Root.tsx` (durasi = `Math.round(durasi*30)`, 30 fps, 1080×1920).
6. **Cek still dulu** sebelum render penuh (murah):
   ```bash
   npx remotion still KartunScarlett /tmp/x.png --frame=<detik*30> --scale=0.4
   ```
   Gabung beberapa dengan `ffmpeg -filter_complex hstack=6`, lalu lihat.
7. **Render penuh** di background (±15-20 menit untuk 73 dtk):
   ```bash
   npx remotion render KartunScarlett out/<nama>.mp4 --crf=20 --audio-bitrate=320k
   ```
8. Kirim file dari `out/` (bukan scratchpad; kirim dari scratchpad pernah gagal). Commit kode, jangan commit VO / wav / mp4.

## Aturan gaya (biar mirip ilustrasi GPT)

- Garis luar `O = #272042`, tebal 5-6. Semua bidang punya gradasi + bayangan satu sisi + highlight putih tipis.
- Mata: putih, iris 3 warna, pupil, 2 kilau + bintang. Garis kelopak JANGAN rendah (ujung di `y-22`), bayangan kelopak tipis (opacity ≤ 0,15). Kalau rendah, karakter kelihatan galak.
- Bayangan poni di dahi: gambar ulang path poni digeser (4,16) warna kulit gelap, di-clip ke wajah.
- Tidak ada guncangan kamera (user tidak suka getar); pakai zoom pelan `Kamera` saja.
- Crossfade 10 frame hanya saat ganti lokasi; lokasi sama = potong langsung (supaya pose tidak "berbayang").
- Font caption: Barlow Condensed 800, baris 1 putih, baris 2 kuning `#ffd54f`.
- Jangan pakai logo merek lain (mis. logo laptop) — pakai bunga. Nama produk boleh kalau itu produk user sendiri.

## Menambah pose / properti

- Pose tangan baru: tambah ke `ArmPose` di `Karakter.tsx`, gambar pakai `Limb` (polyline tebal bergaris luar) + `Hand`. Kalau pose memakai tangan kiri juga, tangani seperti `chest`.
- Properti baru: komponen SVG di `Latar.tsx`, munculkan dengan `spring` di shot terkait, tambah field di JSON + SFX di skrip audio.
