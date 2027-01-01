# POV drone: Gapura Tana Paser -> Tugu Jam (Gentung Temiang), Tanah Grogot

- 60 detik, 1080x1920, skala 1:1 (jarak asli di jalan sekitar 980 m). Terios putih "pulang kampung" diikuti drone sampai parkir di depan tugu, disambut keluarga.
- `peta.py` letak & ketinggian, `landmark.py` gapura/tugu/stadion, `lingkungan.py` jalan/danau/bangunan/pohon, `warga.py` orang & kegiatan, `kamera.py` jalur drone, `scene.py` rakitan & render, `grade.txt` warna akhir (ffmpeg -vf).
- Permintaan pengguna: danau di samping tugu harus kelihatan; sepanjang video ada mobil, motor, pejalan kaki, kegiatan orang; jangan polos.
- Urutan: foto contoh, lalu video kualitas rendah, lalu HD 30 fps, lalu 60 fps. Video hanya setelah pengguna bilang kerjakan render.
- `drone/mobil/` (mobil hasil bake & `motor_cache.blend`) tidak masuk git; buat ulang mobil dengan `bake_cars.py` bila kontainer baru. Cache motor terbuat sendiri.

## Sumber acuan (dilihat saja, tidak disalin)
- Gapura: foto tempat "Monumen Selamat Datang" di Google Maps, YouTube short CxTN_oWZrlg.
- Gapura dipastikan: yang di depan SPBU Km 7 (pin Google Maps -1.85969,116.17436); bentuk SPBU dari foto tempat "Pom Bensin" (Juni 2025) dan "SPBU KM 7" (2020).
- Tugu Jam cat putih-kuning (Desember 2026): YouTube 7X7sf3oyJME, h3ZjmDaMWbM, short zIhX8rO1VPk, KZfTVyempYw, VQ2HYVpchCc.
- Denah jalan, danau, lapangan, atap bangunan: citra satelit Google Maps. Ketinggian: AWS elevation-tiles-prod.

## Tidak ada data (dibuat umum)
- Muka toko & rumah sepanjang jalan: Google Street View tidak tersedia di ruas ini. Letak & warna atap mengikuti satelit, papan hanya tulisan umum.
- Kegiatan warga, pedagang, perahu, dan layang-layang adalah ilustrasi.

## Wajib di deskripsi video
Model mobil: "2024 Daihatsu Terios" by Raysh (Sketchfab), CC BY 4.0

## Tambahan: perkantoran & lapangan
- `kantor.py`: kompleks kantor pemerintah kabupaten & RSUD di timur lapangan. Letak, ukuran, warna atap dari citra satelit Google (2027); muka gedung dinas (3 lantai, krem, lis cokelat, kaca kehijauan) dari foto pengunjung Dinas Pendidikan (2018). Muka gedung lain tidak ada datanya, memakai gaya yang sama. Tanpa papan nama instansi.
- `lapangan.py`: lapangan berpagar hijau (Taka Ballpark; aslinya tanah merah untuk sofbol), lapangan tenis di pelat beton selatannya, rumput stadion. Batas dari satelit, pagar & tribun dari foto pengunjung Nov 2026. Rumput hijau dan garis lapangan bola = permintaan pengguna, bukan keadaan asli.
- `terminal.py`: Terminal Antar Kota (Kantor Terminal Tepian Batang) sekitar -1.862185,116.174528 dan gedung Indomaret/Point Coffee di seberangnya (pin Point Coffee -1.862072,116.174997). Letak & ukuran dari satelit; kantor terminal dari foto pengunjung Apr 2023. Muka Indomaret tidak ada fotonya: memakai gaya umum toko itu. Tulisan spanduk ruang tunggu tidak terbaca di foto, jadi diisi nama terminal.
- `sekitar.py`: 93 bangunan sekitar jalan dijiplak satu per satu dari citra satelit (letak, ukuran, arah, warna atap). Muka dari foto Google Maps: Toko Agus Plafon (Jun 2023), los pasar mingguan Desa Janju (Agu 2019), rumah Kyraa Shop (Agu 2018). Nama toko lain dari Google Maps, tetapi bentuk muka & rancangan papannya (`tekstur_toko.js`) perkiraan karena tidak ada fotonya. Beberapa rumah digeser 1-6 m supaya tidak saling tembus / masuk jalan.
