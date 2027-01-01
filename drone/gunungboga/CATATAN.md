# Gunung Boga / Gunung Embun (Saing Boga), Desa Luan, Muara Samu, Paser

Status: tahap foto contoh. Video BELUM boleh dirender sebelum pengguna bilang kerjakan render.

## Aturan pengguna
- Acuan kondisi tempat HANYA video/foto 2026 (2025 untuk pelengkap bila tidak bertentangan). Yang lebih lama jangan dipakai. Papan kayu nama & ban cat (2020-2021) sudah dihapus.
- Kabut/embun harus tipis, tembus pandang, realistis; jangan seperti busa (`kabut.py`).

## Sesuai referensi
Tanggal = tanggal unggah; tanggal rekam bisa lebih lama (Crw80pgCmcs diunggah Apr 2026 tetapi bertuliskan 03-08-2025).
- Gapura kayu "Selamat Datang di Negeri Atas Awan GUNUNG BOGA" + pondok segitiga: u_cJW60UyQo (Des 2026).
- Jalan beton, pagar kuning-hitam, lampu, pondok atap curam, tenda: 841KcRACm-o (Des 2026; gambar sampulnya tampak diolah, jadi bentuk rinci perlu hati-hati).
- Lampu tenaga surya, tong sampah kuning-hijau, umbul-umbul pastel: dKE7ykgyVzA (Jul 2026), IejJ81L6Zs8 (Jun 2026).
- Tiang putih kembar + tiang bendera: m5SLkXNkv8I (Feb 2026).
- Pelataran hijau pudar bertepi merah, kotak hijau muda, tenda di tepi, kantong angin merah-putih, lautan kabut rata, gunung kubah: MOVbQz_CapY (Apr 2026), rduOprvNN74 (Agu 2026, paving aus).
- Letak: -1,94692; 116,00308 (penanda Google Maps) = titik 0,0. Garis jalan dijiplak dari Google Maps. Bentuk tanah: data ketinggian terbuka (`medan.npz`).

## Taksiran / karangan
- Arah pelataran (timur laut ke barat daya) disimpulkan dari foto, jalan, dan kontur. Ukuran pelataran 27 x 20 m ditaksir.
- Letak, ukuran, warna bangunan dan pohon satu per satu; jumlah pengunjung; warna parasut; bentuk kabut dan langit.
- Puncak kubah dibulatkan ±16 m supaya cocok dengan foto (data satelit terlalu datar).
- Jalan dekat puncak dibuat beton, yang jauh kerikil tanah merah; batas persisnya tidak diketahui.

- Letak persis gapura di jalan (dipasang di tanjakan selatan), ruas pagar kuning-hitam, dan kantong angin.
- Bangunan di kiri jalur: dari sumber 2024-2025 (bangunan atap toska tampak Jun 2025), belum terbukti di gambar 2026.

## Berkas
- `kabut.py` kabut dihitung di material sepanjang sinar kamera (env KR = kepekatan, KZ = tinggi permukaan, KN = langkah).
- `scene.py` adegan (`still <sudut,..> <folder> [skala%] [spp]` atau `siaga`), `medan.py` bentuk tanah, `grade.txt` warna akhir, `buat_terios.py` -> `terios.blend`.
- Foto/video orang lain hanya dilihat untuk referensi, tidak disimpan di repo.
- Model Terios: "2024 Daihatsu Terios" oleh Raysh (Sketchfab), CC BY 4.0. WAJIB dicantumkan di caption/deskripsi (lihat `ATRIBUSI_TERIOS.txt`).
