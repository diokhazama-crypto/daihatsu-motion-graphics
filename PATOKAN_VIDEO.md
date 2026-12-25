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
