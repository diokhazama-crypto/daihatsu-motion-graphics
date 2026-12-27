---
name: kartun-25d
description: Buat video kartun 2.5D vertikal (karakter 2D bergaris tebal di dunia 3D, depth of field, transisi "benda lewat", caption 1-2 kata, narasi datar yang lucu) sepenuhnya dari kode dengan Remotion + three.js. Pakai saat pengguna minta video kartun, animasi cerita/sejarah lucu, explainer kartun, "seperti video emu", atau iklan Daihatsu bergaya kartun.
---

# Kartun 2.5D

Dipelajari dari video "Emu War 1932" (48 dtk, 720x1280, 30 fps). Tiru **tekniknya**, bukan karakternya: selalu gambar tokoh, logo, dan naskah sendiri.

## Resep gaya (hasil ukur)

| Unsur | Aturan |
|---|---|
| Karakter | **Stickman**, papan 2D: kepala bola putih (tepi bawah keunguan), badan lonceng ramping berwarna baju, kaki & lengan pipa tipis sama tebal. Muka garis sederhana: mata almond kecil, alis, mulut satu garis. Rambut bidang rata bertepi tegas. Identitas datang dari topi + baju. Tidak terkena cahaya 3D, tetapi melempar bayangan |
| Tangan | Lengan melengkung lentur dengan **panjang tetap** (siku ke luar/bawah), manset muda di pergelangan, telapak putih mungil: 3 jari mekar + jempol. `genggam: 1` saat memegang benda. Tangan selalu bekerja: pegang kepala, lempar, sorak; jangan hanya tergantung |
| Dunia | 3D sungguhan: tanah bertekstur retak + batu kecil, barisan tanaman, properti 3D, bukit & awan jauh |
| Lensa | Fokus di tokoh; latar jauh dan tanah terdekat buram. Ada benda kecil buram di depan (bunga, peti) |
| Komposisi 9:16 | Atas ±40% langit, tokoh di tengah, kaki di ±63-68%, caption di 70%, sepertiga bawah tanah kosong (aman dari UI TikTok) |
| Kamera | Tidak pernah diam: dorong masuk pelan + mengitar sedikit. Adegan kerumunan: kamera naik jadi pandangan atas |
| Pose | Ganti **cepat** (2-4 frame, sedikit overshoot), lalu **tahan** dengan napas & kedip. Tanda "!" merah muncul saat kaget |
| Transisi | Tanpa potongan kasar. Benda besar buram menyapu layar ±0,5 dtk, adegan baru sudah berjalan di baliknya. Arah selang-seling. Bendanya dari dunia cerita: gandum, peti, batang pohon, karung, tirai |
| Mood | Babak berubah = palet berubah: siang biru -> senja magenta -> interior cokelat hangat |
| Caption | Putih tebal, garis hitam, 1-2 kata, pas dengan ucapan, pop dari 80%, selalu tampil sampai kata berikutnya |
| Audio | Narasi datar ±2 kata/detik, jeda sunyi 0,5-1 dtk setelah lelucon, SFX di tiap aksi, sekitar -14 LUFS |

## Struktur cerita (±45 dtk, 8-9 adegan, 2-6 dtk per adegan)

1. **Kail 0-6 dtk**: fakta absurd + hasilnya. "Tahun 1932, Australia perang lawan burung." jeda "Dan kalah."
2. **Masalah**: angka besar, tokoh panik.
3. **Solusi percaya diri**: daftar perlengkapan, lalu "Gampang, kan?"
4. **Gagal beruntun**: 2-3 adegan, makin konyol.
5. **Titik terendah**: senja, angka di papan berhitung naik.
6. **Kalimat pamungkas**: 3-4 kata, lalu satu kejutan terakhir.

Selipkan **lelucon berulang** tanpa disebut narator (emu mencuri topi komandan -> memakainya di kursi komandan). Kalimat pendek; gambar menunjukkan hal yang tidak diucapkan. Untuk iklan: produk masuk sebagai solusi di langkah 5-6, dan klaim/harga/muatan hanya dari data resmi pengguna.

## Kode

```
src/kartun/engine.ts     DOF, kamera, papan karakter (Board), palet SIANG/SENJA, wipe, pop/ease/rng
src/kartun/tekstur.ts    tekstur ber-relief: tanah retak (Voronoi), goni, kayu, kartu padi, pelepah, awan
src/kartun/dunia.ts      buatDunia(palet) = set lengkap; buatMotor(), buatPikap(), karung3D(); debu(), blob()
src/kartun/draw.ts       karakter 2D: petani(Pose), ayam, caping, tanda seru, benda penyapu
src/kartun/adegan.ts     EDIT DI SINI: tiap adegan = set + update(t) yang mengembalikan kamera
src/kartun/cerita.json   EDIT DI SINI: durasi, caption, waktu wipe, cue aksi
src/kartun/Kartun.tsx    komposisi `Kartun25D`
scripts/kartun_sfx.py    SFX sinkron dari cue yang sama (numpy + ffmpeg)
```

## Standar kualitas (jangan turun dari sini)

- **Hanya makhluk hidup yang 2D.** Kendaraan, karung, pohon, pagar, rumah, batu: 3D, kena cahaya, melempar & menerima bayangan. Kalau properti ikut ditempel sebagai gambar, hasilnya langsung terlihat murahan.
- Setiap permukaan besar punya normal map. Tidak ada bidang luas berwarna polos.
- Tanaman = ribuan kartu instanced dengan warna acak dan goyangan angin, bukan satu gambar lebar.
- Cat & kaca memantulkan langit (`env`), benda di tanah punya `blob()` bayangan kontak.
- Karakter: kepala menoleh (`turn`), bola mata mendahului kepala, alis, kelopak, jari, topi yang tertinggal saat bergerak. Tiap aksi: ancang-ancang -> aksi -> pegas mereda.
- Tiap adegan ada perpindahan nyata (datang, ngerem, lempar, lompat). Adegan pertama sudah bergerak di frame 0.
- Fisika kecil di mana-mana: suspensi mengangguk, karung gepeng saat mendarat, debu saat kontak.
- Warna latar sedikit kusam & buram, karakter paling jenuh. Kalau mata lari ke latar, kaburkan atau jauhkan.
- **Wajib**: sebelum menyerahkan, tempel still hasil di samping frame rujukan (`ffmpeg hstack`) dan sebutkan bedanya.

## Alur kerja

1. Tulis naskah, tunjukkan ke pengguna, lalu daftar adegan: *aksi, pose, kamera, palet, benda penyapu*.
2. Buat/terima narasi. Voiceover berbayar (kredit vidIQ) hanya setelah pengguna setuju biayanya. Ambil waktu tiap kata dengan Whisper (`word_timestamps=True`) dan isi `captions`. **Suara dulu, gambar mengikuti.** Tambahkan narasi sebagai `<Html5Audio>` kedua di `Kartun.tsx`.
3. Isi `cues`; taruh aksi 0-2 frame sebelum katanya.
4. Tulis adegan di `adegan.ts`, daftarkan di `PEMBUAT`. Tiap wipe butuh satu gambar di `PENYAPU` (jumlah adegan = jumlah wipe + 1).
5. Cek still dulu di awal, tengah, dan puncak aksi tiap adegan serta tengah wipe, baru render:

```bash
python3 scripts/kartun_sfx.py
npx tsc --noEmit
npx remotion bundle --out-dir /tmp/b && npx remotion still /tmp/b Kartun25D out/cek.png --frame=126 --scale=0.5
npx remotion render Kartun25D out/kartun.mp4 --crf=18
```

## Jebakan

- Semua gerak dihitung dari `t`. Jangan pakai `Math.random()`, `Date`, atau menumpuk state: frame dirender acak & paralel.
- Papan yang bertumpuk perlu selisih z >= 0,03, kalau tidak saling menembus.
- Bahan karakter harus `alphaTest` (bukan `transparent`) supaya masuk depth buffer; tanpa itu DOF dan bayangan salah. Hanya debu yang `transparent`.
- Putih jadi merah muda di palet senja: naikkan `emissiveIntensity` bodi.
- Tubuh tokoh ±1,66 unit. Kamera 7-9 unit untuk satu tokoh + kendaraan; lebih dekat membuat truk terpotong.
- Muka jangan tertutup benda jatuh: reaksi tokoh adalah leluconnya.
- Render butuh `Config.setChromiumOpenGlRenderer("swangle")` (sudah di `remotion.config.ts`).
- Render penuh ±1,6 dtk per frame di container 4 inti (12 dtk video = ±10 menit). Untuk draf pakai `--scale=0.5 --every-nth-frame=2`; untuk perbaikan satu bagian render `--frames=a-b` lalu sambung dengan ffmpeg.
