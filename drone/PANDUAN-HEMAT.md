# Panduan hemat usage untuk semua video drone 3D

Berlaku untuk tiap proyek dan chat baru, sedetail apa pun kota, mobil, motor, dan bangunannya. Baca sekali di awal.

**Yang makan usage:** tiap langkah Claude membaca ulang seluruh isi chat, jadi chat panjang, banyak langkah kecil, banyak foto, dan keluaran panjang itu mahal. **Yang hampir gratis:** render, jumlah mobil/pohon/bangunan, resolusi, 60 fps, dan hitungan di komputer. Jadi: detail boleh setinggi mungkin, yang dihemat adalah jumlah langkah dan gambar yang dilihat. Jangan mengurangi pemeriksaan; gabungkan.

## 1. Alur tetap
1. **Riset sekali** lalu tulis hasilnya di `drone/<proyek>/RISET.md` (ukuran, warna, sumber, koordinat). Sesudah itu baca berkas itu, jangan cari ulang.
2. **Satu kali tanya** di awal: kumpulkan semua pertanyaan (durasi, konsep, foto yang kurang) dalam satu pesan.
3. **Bangun lengkap** dulu, baru foto. Jangan foto tiap menambah satu benda.
4. **Satu lembar contoh** 6-8 sudut ke pengguna. Kumpulkan semua koreksi, kerjakan dalam satu putaran (target maksimal 3 putaran).
5. **Draf** seluruh video 40%, 15 fps. Pengguna menyetujui gerak kamera dan isi.
6. **HD 30 fps** setelah pengguna bilang render, lalu **60 fps** (gambar 30 fps dipakai ulang: salin gambar nomor n menjadi nomor 2n-1 di folder 60 fps, lalu render sisanya).
7. Narasi/TTS, label, dan musik ditempel terakhir; tidak perlu render ulang.

## 2. Pakai ulang, jangan membuat dari nol
| Butuh | Ambil dari |
|---|---|
| Kerangka adegan, siaga, foto, cek tabrakan | `drone/penajam/scene.py` |
| Jalur kamera halus | `drone/penajam/kamera.py` |
| Mobil Daihatsu (Ayla, Sigra, Gran Max, Rocky) | `drone/mobil.tar.xz`, dibuka otomatis oleh `pasang.sh` ke `drone/mobil/` |
| Motor dan pengendara | `drone/penajam/motor.py` |
| Orang, seragam, gerakan | `drone/penajam/orang.blend`, `gerak.py` |
| Toko dan rumah di tepi jalan | `drone/penajam/ruas.py`, `simpang.py` |
| Pohon, warung, label nama | `pohon.py`, `kedai.py`, `penanda.py` di `drone/penajam/` |
| Warna akhir | `drone/penajam/grade.txt` |

- Banyak benda = **satu model dipakai berkali-kali** (instance) dengan warna, ukuran, dan arah berbeda. RAM dan waktu muat tetap kecil.
- Bangunan asli ditulis sebagai **tabel data** (posisi, ukuran, warna, atap, papan nama) yang dibaca satu fungsi, bukan kode per bangunan.
- Detail tinggi hanya untuk yang dekat kamera; yang jauh cukup bentuk, warna, dan tekstur.

## 3. Alat siap pakai (`drone/alat/`)
```
bash drone/alat/pasang.sh                               # sekali per komputer (Blender + model mobil)
export P=drone/<proyek>
bash drone/alat/siaga.sh                                # lewat run_in_background; adegan dimuat SEKALI
bash drone/alat/minta.sh "d2 d10 d25 atas=0,-40,30,0,0,0,24"   # semua sudut jadi satu lembar: lihat $W/lembar.jpg saja
bash drone/alat/minta.sh "cek 1"                        # tabrakan kamera lewat hitungan
JALUR=penuh python3 drone/alat/mulus.py $P/kamera.py    # kehalusan kamera lewat hitungan
bash drone/alat/render.sh out/draf 40 1 2 30 <detik> FAST   # draf (matikan siaga dulu)
bash drone/alat/render.sh out/hd 160 3 1 30 <detik>         # HD, +-115 menit per sesi, jalankan lagi untuk menyambung
```
- Mengubah kamera tidak perlu memuat ulang (`kamera.py` dibaca ulang tiap permintaan). Tambalan kecil: `minta.sh "py tambalan.py"`.
- Hanya satu proses Blender sekaligus.

## 4. Kebiasaan Claude
- Satu perintah mengerjakan banyak hal; panggilan yang tidak saling bergantung dikirim bersamaan.
- Lihat **satu lembar kecil**, bukan foto satu-satu. Gambar penuh hanya untuk memastikan satu cacat.
- Yang bisa dihitung (tabrakan, kehalusan, posisi mobil bergerak, jumlah gambar) dihitung, bukan dilihat.
- Keluaran perintah dipotong (`tail`, `grep`, `cut`); jangan mencetak berkas panjang. Baca bagian yang perlu saja.
- Jangan pakai agen tambahan kecuali diminta pengguna.
- Render jalan lewat `run_in_background`, bukan `nohup` (mati ketika chat diam). Jangan mengecek berulang; tunggu pemberitahuan selesai sesi, periksa satu gambar terbaru, sambung.
- Laporan singkat, hanya di chat proyek itu sendiri. Tidak ada pesan antar chat.
- Simpan keputusan pengguna di `drone/<proyek>/CATATAN.md` dan commit, supaya bisa pindah ke chat baru tanpa mengulang.

## 5. Wajib dicek SEBELUM render HD (render ulang itu lama)
1. Mobil dan motor benar-benar bergerak: bandingkan 2 detik berbeda. (Di Penajam pernah diam semua karena mode siaga.)
2. Kamera: `cek 1` lolos dan `mulus.py` tanpa lonjakan.
3. Empat foto HD: awal, tengah, bagian terdekat kamera, akhir.
4. Koreksi pengguna semuanya sudah masuk.

## 6. Untuk pengguna
- Kerjakan 1-2 chat aktif sekaligus; yang lain menunggu. Render boleh berjalan bersamaan.
- Kirim koreksi sekaligus dalam satu pesan, dengan detik videonya.
- Kirim foto atau link Maps di awal.
- Chat yang sudah sangat panjang: minta "pindah ke chat baru". Semua catatan sudah tersimpan di repo.

## Wajib: daun & bayangan tajam (pelajaran Penajam)
- `cy.use_light_tree=True`. Tanpa itu, matahari berbagi giliran dengan semua lampu dalam ruangan; gambar luar penuh bintik lalu denoiser melelehkan daun/bayangan dan bergetar. Menaikkan spp saja tidak menolong (48 spp lama masih kalah dari 3 spp dengan light tree).
- Pemandangan jauh berpohon: 5 spp, prefilter ACCURATE, kualitas HIGH.
- Sebelum render panjang: buka potongan UKURAN PENUH (1:1) pohon jauh, rumput, bayangan; jangan hanya lembar kecil. Cek getar: dua foto diam dengan `cy.seed` berbeda, bandingkan selisihnya.
