---
name: kartun-cerita
description: Bikin video kartun 3D cerita lucu ala TikTok (9:16) dari ide atau naskah - tokoh kepala bulat besar bergaris tepi hitam, narator + dialog bahasa Indonesia, subtitle kuning-putih, judul besar, uang beterbangan, ending "BERSAMBUNG...". Semua dirender dari kode, suara gratis, tanpa kredit AI video. Pakai skill ini tiap kali pengguna minta video animasi/kartun, cerita Udin/warkop/kampung, video cerita lucu, storytelling jualan pakai kartun, "video kayak animasi kenangan", lanjutan/episode berikutnya, atau mengubah naskah jadi animasi, walau tidak menyebut nama skill.
---

# Kartun Cerita

Naskah ditulis di satu file `cerita.json`; skrip mengurus suara, subtitle, gerak mulut, musik, efek, dan gambar 3D. Video 1 menit = ±20 adegan. `$SKILL` di bawah = folder skill ini.

## Alur kerja

1. **Siapkan** (sekali per mesin): `bash $SKILL/scripts/siapkan.sh`
2. **Tulis cerita** ke `cerita.json` di folder kerja (mis. `out/<judul>/`, jangan di folder skill). Baca `$SKILL/references/format.md` untuk semua pilihan, dan tiru `$SKILL/assets/contoh.json` (cerita 52 detik yang utuh). Untuk cerita sales, tiru `assets/contoh_dio.json`: Dio adalah karakter milik pengguna, jadikan pemeran utama kecuali diminta lain.
3. **Suara & timeline**: `python3 $SKILL/scripts/suara.py cerita.json kerja/`. Durasi tiap adegan mengikuti panjang suaranya.
4. **Cek gambar**: `node $SKILL/scripts/render.mjs kerja cek`, lalu LIHAT `kerja/cek.png`. Render penuh makan beberapa menit, jadi salah framing lebih murah ketahuan di sini. Perbesar adegan yang meragukan: `... cek 3,7`.
   Cari: tokoh terpotong atau bertumpuk, judul menutupi mata, papan kepotong, ekspresi tidak cocok dengan kalimat.
5. **Render**: `node $SKILL/scripts/render.mjs kerja video hasil.mp4`. Jalankan di latar belakang. Untuk mencoba sebagian: tambah rentang detik, mis. `10-15`.
6. Periksa hasil (durasi, ada suara), lalu kirim ke pengguna.

Kalau pengguna hanya memberi ide, tulis ceritanya sendiri dan langsung buat; revisi naskah murah karena suara yang tidak berubah diambil dari cache.

## Resep cerita yang membuat orang nonton sampai habis

- **0-4 detik: hal yang janggal.** Sebut hasil yang aneh dulu, bukan perkenalan ("Pria ini digaji 15 juta, cuma buat tidur!"). Pasang judul besar + `sinar` + `uang` + bunyi `dramatis`.
- **4-20 detik: tokoh & tawaran aneh.** Perkenalkan tokoh dengan judul nama. Sisakan satu pertanyaan yang belum dijawab.
- **20-35 detik: rahasianya terbongkar** dan ternyata cerdik. Pakai angka konkret; angka membuat strategi terasa nyata. Pastikan hitungannya benar.
- **35-50 detik: ada yang melawan**, lalu dibalas satu kalimat dialog yang mematikan.
- **Akhir: masalah baru yang lebih gila**, lalu `BERSAMBUNG...`.

Satu adegan = satu kalimat pendek (4-12 kata, 2-4 detik). Selang-seling narator dan dialog. Dialog pakai bahasa lisan ("udah", "nggak", "cuma"). Tandai 1 frasa kunci per kalimat dengan `*bintang*` supaya kuning. Ganti ukuran kamera hampir tiap adegan: gambar yang sama dua kali berturut-turut terasa macet.

Buat tokoh dan nama sendiri. Jangan menyalin tokoh, naskah, atau nama akun dari video orang lain, termasuk contoh yang dikirim pengguna; yang ditiru gayanya saja. Untuk cerita jualan, taruh produk sebagai jalan keluar masalah tokoh, bukan iklan di tengah cerita, dan jangan mengarang harga atau promo: tanya pengguna.

## Suara

Bawaan: satu suara Indonesia offline (Piper) yang nadanya digeser per tokoh. Jelas, tapi agak datar. Kalau pengguna mau lebih hidup, taruh rekaman per adegan di `kerja/rekaman/01.wav`, `02.mp3`, ... (nomor adegan) lalu ulangi langkah 3; subtitle dan mulut menyesuaikan sendiri. Rekaman boleh suara pengguna atau hasil layanan TTS berbayar, tapi sebutkan biayanya dan minta izin dulu.

Lisensi model suara tidak jelas di paketnya. Sampaikan itu bila video dipakai untuk iklan berbayar. Musik dan efek suara dibuat oleh skrip, jadi bebas hak cipta.

## Kalau perlu yang belum ada

Benda, baju, topi, pose, wajah: `assets/tokoh.js`. Tempat dan mobil: `assets/latar.js`. Efek layar dan kamera: `assets/main.js`. Efek suara: `sfx()` di `scripts/suara.py`. Ikuti pola yang ada (`mesh(bentuk, warna, {pos, parent})` sudah otomatis bergaris tepi), lalu catat pilihan barunya di `references/format.md`.
