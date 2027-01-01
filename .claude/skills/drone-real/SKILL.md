---
name: drone-real
description: Membuat atau merevisi video drone 3D gedung/dealer bergaya realistis (Blender + Remotion) yang ukuran, warna, dan teksturnya mengikuti foto asli gedung. Pakai saat pengguna menyebut "drone real", "skill drone real", minta video drone/POV dealer yang detail dan hidup seperti video "3D Rome", atau mengeluh model 3D masih seperti animasi atau ukurannya tidak sesuai foto.
---

# Drone Real

Contoh jadi: dealer Daihatsu Balikpapan (Klandasan), repo `diokhazama-crypto/daihatsu-motion-graphics`, folder `drone/` + `drone/rinci/` (cabang `claude/focused-franklin-usrpmn` bila belum digabung). Baca `CLAUDE.md` di repo lebih dulu: aturan pengguna di sana selalu menang atas isi skill ini.

## Yang membuat hasilnya disukai pengguna
1. Bentuk, UKURAN, warna, dan tekstur ikut FOTO ASLI gedung, diukur, bukan dikira-kira.
2. Detail dibangun sebagai bentuk nyata: sambungan panel, balok kaca, ukiran berlubang, huruf timbul, lampu tanam.
3. Suasana hidup: orang, mobil, motor, bendera, burung bergerak; baju tiap orang berbeda.
4. Cat BERSIH. Video acuan ("3D Rome") hanya contoh detail, cahaya, dan gerakan, bukan contoh cat kusam atau bernoda.
5. Siang cerah, langit biru, bayangan jelas, tanpa blur, kamera halus tanpa goyang.

## Urutan kerja
1. **Cari foto asli.** Google Maps/Street View dulu, lalu berita peresmian. Periksa apakah foto itu gedung terbaru (foto utama Maps bisa gedung lama). Jangan commit foto orang lain; catat sumbernya saja. Beri tahu pengguna bagian yang tidak ada fotonya.
2. **Ukur dari foto.** Luruskan bidang muka dengan `alat/lurus.py`, lalu hitung satuan berulang (kotak kaca, ubin, panel). Tulis semua ukuran sebagai kelipatan satuan itu (contoh `UK` di `drone/scene.py`), dan samakan skalanya dengan orang dan mobil.
3. **Bangun / ubah model.** Berkas: `scene.py` (gedung & kota), `hidup.py` (isi & gerak), `rinci/bahan.py` (bahan), `rinci/muka.py` (detail muka), `rinci/cahaya.py`, `rinci/poles.py`, `camera.py` (jalur). Gedung baru: buat folder sendiri, jangan menimpa Klandasan.
4. **Bandingkan dari titik kamera yang sama.** `alat/pose.py` menghitung posisi kamera foto, `alat/potret.py` memotret model dari sana, `alat/banding.py` menumpuk keduanya. Selisih >10 px berarti ukuran model masih salah. Perbaiki sampai cocok SEBELUM mengirim ke pengguna.
5. **Foto contoh** di beberapa detik jalur kamera, kirim bersama perbandingan foto asli, dan sebut jujur yang masih beda.
6. **Video hanya setelah pengguna bilang render:** contoh 40% 15 fps, lalu 30 fps, lalu 60 fps. Periksa tabrakan kamera dengan hitungan. Tanpa musik. Caption + hashtag hasil riset + thumbnail.

## Menjalankan
Perlu: `pip install bpy` (5.x), `shapely` hanya untuk `rinci/ukir_dayak.py`, `ffmpeg`.
```
cd drone && python3 rinci/ambil.py             # tekstur & langit Poly Haven (host api.polyhaven.com, dl.polyhaven.org)
Q=<folder kerja> bash <skill>/alat/mulai.sh    # jalankan di latar; muat +-2 menit sampai log berisi SIAP
echo "foto_([9,20.8,27],'<folder>',60)" | Q=<folder kerja> bash <skill>/alat/do.sh 65
```
Adegan dimuat sekali; tiap perintah berikutnya hanya 10-15 detik per foto. Setelah mengubah `scene.py`/`rinci/*.py`, hentikan lalu mulai lagi. Variabel di berkas `rinci/` berbagi satu ruang nama dengan `scene.py`: bungkus kode dalam fungsi, jangan pakai nama pendek yang sudah dipakai (`cy`, `_nz`, `G`, `K_`).

## Alat ukur
- `python3 -I lurus.py foto.jpg keluar.jpg "x,y x,y x,y x,y" lebar tinggi` : 4 sudut persegi di foto (kiri-atas, kanan-atas, kanan-bawah, kiri-bawah).
- `python3 pose.py titik.json pose.npy` : `{"ukuran":[1600,720],"titik":[{"xyz":[..],"px":[..]},...],"tinggi":1.7}`; minimal 5 titik yang tersebar, lebih baik tidak semuanya sebidang. Tebakan awal `"awal":[x,y]` = posisi kira-kira pemotret.
- `potret.py` : tempel isinya + `potret('pose.npy','hasil.jpg',1600,720)` ke `do.sh`.
- `python3 banding.py foto.jpg hasil.jpg keluar.jpg`

## Pelajaran
- Kotak kaca: nat putih harus hampir rata dengan permukaan kaca; kalau terbenam jadi gelap. Nat dibuat satu lajur per kolom supaya sudut bulat tidak bergerigi.
- Jangan menambah palang, sambungan, atau spanduk yang tidak ada di foto; jangan menutupi muka gedung dengan umbul-umbul.
- Orang dekat kamera wajib model realistis, bukan low poly.
