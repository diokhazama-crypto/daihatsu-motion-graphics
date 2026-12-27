# Patokan video Seri Sales (pilihan pemilik)

Acuan: `out/seri_sales.mp4`, gerak di `blender/seri_sales.py`. Kata pemilik: "Ak itu mau begini ukuran kamerenya gerakan aku jg suka. Transisi jgn jg terlalu cepat biar org bisa enjoy nntn tpi mata gk cape".

**Kamera**
- Badan utuh dari rambut sampai sepatu, lantai di depan kaki terlihat. Tinggi Dio 35-42% tinggi layar, sepatu di 78-85% dari atas, ruang di atas kepala untuk teks.
- Tinggi pandang di titik tokoh kira-kira 9-9,5 satuan untuk tokoh skala 1.5. Contoh: `camera((0, 0, 2.85), 15.8, 0, 8, 60)`.
- Kamera hanya bergeser atau mendekat sangat pelan. Tanpa guncangan keras dan tanpa zoom berulang.
- Lebih dekat (pinggang ke atas) hanya untuk satu-dua punchline, masuk dengan gerak pelan.

**Gerak**
- 30 fps (permintaan pemilik, supaya render tidak lama), pose dihitung tiap frame. Jangan menukar gambar diam.
- Tokoh bergerak terus: napas, kedip, kepala, tangan, lompat, reaksi. Gerak besar memakai ancang-ancang dan sedikit lewat lalu kembali.

**Tempo**
- Satu adegan tampil minimal 2 detik, lebih baik 3-5 detik. Beberapa kalimat boleh dalam satu adegan; pindah pandangan cukup lewat gerak tokoh.
- Perpindahan 0,5-0,7 detik dan halus (lingkaran membuka, geser, atau larut). Tanpa kilat putih, tanpa potongan beruntun.

**Prioritas: gerak mulus di atas gambar bagus.** Kata pemilik: "Kamera gitu jgn krna mau telrlau bagus malah jd kaku patah2".
- Kalau waktu render kurang, turunkan sampel, detail bahan, rambut, atau blur latar. Jangan mengurangi frame gerak, jangan menahan pose, jangan membuat tokoh diam.
- Semua frame 30 fps dirender asli: tidak ada pose per 2-3 frame dan tidak ada frame kembar saat tokoh bergerak.
- Lengkung gerak memakai percepatan dan perlambatan halus; anggota badan tidak mulai dan berhenti bersamaan. Kamera juga bergerak dengan lengkung halus, tanpa sentakan.
- Sebelum dikirim: uji gerak kasar (kecil, sampel rendah) dulu dan tonton deretan framenya, lalu di hasil akhir cari frame kembar (mis. `ffmpeg -vf mpdecimate`) dan lompatan pose.

**Tanpa blur.** Kata pemilik: "Yg blur2 jgn kamu pake ya". Latar dan tokoh selalu tajam; jangan memakai kedalaman bidang (depth of field) atau latar yang dikaburkan.
