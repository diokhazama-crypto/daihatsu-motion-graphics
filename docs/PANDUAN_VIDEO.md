# Panduan membuat video edukasi kecantikan (karakter 3D, 1080×1920, 60 fps)

Contoh jadi yang disukai: komposisi `Belang` (`src/belang/`, `scripts/build_belang.py`) dan `Foundation` (`src/foundation/`). Tiru mutunya, jangan menyalin adegannya.

## Mulai
```bash
npm ci; scripts/ambil_karakter.sh          # karakter A/B/C ke public/vrm/ (tidak di-commit)
python3 -c "import numpy" || pip install numpy
```
Audio narator tersimpan terkunci di `naskah/<kode>.enc` (sandi ada di pesan tugas):
`mkdir -p assets && openssl enc -d -aes-256-cbc -pbkdf2 -in naskah/<kode>.enc -out assets/<kode>_voice.flac -pass pass:<sandi>`
Repo ini PUBLIK: audio mentah, video, dan sandi tidak boleh di-commit (`assets/`, `out/` sudah diabaikan git; tambahkan `public/<nama>_audio.wav` ke `.gitignore`).

## Bahan yang bisa dipakai ulang
- `src/karakter/rig.ts` `muatKarakter` (IK dua tangan, rambut), `src/karakter/panjang.ts` (`warnaiTokohA`, `rambutPanjang`), `src/foundation/wajah.ts` (melukis wajah di tekstur), `src/belang/tokoh.ts` (pose, ekspresi, kamera, ubah kulit lewat shader).
- `src/foundation/alat.ts` (`halus, trek, bell, pantul, ss, kanvasTex, mesh, kotak, putar, kilap`), `src/foundation/kamar.ts` (kamar), `src/belang/dalam.ts` (sel kulit, melanosit, butir melanin, sinar), `src/belang/produk.ts` (meja produk, tube, bunga, buah), `Kata` di `src/foundation/Foundation.tsx` (teks muncul per kata).
- `scripts/build_belang.py`: gerak mulut dari suara + musik + efek. Musik gaya ini SUDAH disukai pemilik; pakai gaya yang sama, efek disesuaikan adegan, musik berhenti sebentar saat "Salah!".

## Aturan wajib
1. Kepala karakter TIDAK boleh getar; kamera tidak boleh goyang. Gerak hanya dari kunci yang dihaluskan + sinus pelan, jangan dari volume suara.
2. Semua animasi adalah fungsi waktu `t`; komponen menerima `laju`/`geser` supaya 60 fps (`<Id>60`, laju 0.5) mulus. Simulasi rambut punya titik awal tetap per adegan.
3. Semua teks di dalam `<div key={f} style={{...full, willChange:"transform"}}>` supaya tidak ada sisa teks berkedip. Jangan ada lapisan yang muncul/hilang mendadak; beri transisi halus (iris, sapuan, zoom masuk).
4. Teks di layar: judul besar 1–4 kata, pil keterangan di y≈1518–1640, kata sesuai naskah tapi ringkas. Jangan menutupi muka/tangan/produk. Jangan taruh hal penting di 160 px teratas, 280 px terbawah, atau tepi kanan 110 px di bawah y=900 (tertutup tombol TikTok).
5. Fragmen audio sangat pendek yang tidak jelas jangan ditulis. Klaim di layar tidak boleh lebih kuat dari naskah; jangan menambah janji hasil, angka, atau klaim medis sendiri.
6. Produk: tulis nama dengan ejaan resmi. Kemasan dibuat menyerupai yang diketahui; yang tidak diketahui dibuat polos. Jangan mengarang nomor BPOM, logo halal, klaim, atau kandungan. Laporkan bagian mana yang perkiraan.
7. Material three.js dipakai beberapa mesh: pasang `onBeforeCompile` sekali saja per material.

## Urutan kerja
1. Buat storyboard sesuai waktu naskah. 2 detik pertama = hook: adegan paling aneh/mengejutkan langsung bergerak sejak frame 0 + tulisan besar, tanpa pembukaan pelan, tanpa layar kosong. Frame 0 harus sudah menarik sebagai sampul. Ganti gambar/aksi tiap 2–4 detik.
2. `scripts/still.sh <Id> <nama> <frame...>`; lihat gambarnya, perbaiki sampai rapi (tangan, jari, benda tembus, teks menutupi muka, tangan keluar layar).
3. Cek gerak seluruh video: `npx remotion render <Id> out/cepat.mp4 --props='{"laju":6}' --frames=0-<total/6> --scale=0.4 --muted --gl=swangle --timeout=170000`, buat lembar gambar, lihat.
4. Commit + push kode, lalu render penuh di latar belakang: `scripts/render60.sh <Id>60 <jumlahFrame> public/<nama>_audio.wav out/<nama>_60fps.mp4` (≈1 frame/detik, sekitar 1 jam; perintah latar belakang, batas waktu 7200000 ms; kalau berhenti, jalankan lagi, bagian yang jadi dilewati).
5. `python3 scripts/cek_video.py out/<nama>_60fps.mp4 assets/<kode>_voice.flac <detik kepala terlihat...>`, lihat lembar gambar akhir, perbaiki lalu render ulang bagian yang salah saja (hapus `out/bagian_<Id>60/pNNN.mp4`).

## Tambahan (permintaan pemilik terbaru)
- **Hook dua kali.** Hook utama di frame 0, lalu satu "hook tengah" di sekitar 40–60% durasi: kejutan gambar baru yang besar (perubahan skala, benda tak terduga, adegan lucu) supaya penonton tidak pergi. Hook tengah harus nyambung dengan kalimat yang sedang diucapkan.
- **Efek suara menempel pada animasi.** Setiap aksi penting (tarik, jatuh, retak, muncul, sapuan, tetes, pantul, produk mendarat) punya efek suara sendiri yang waktunya diambil dari waktu animasi yang sama. Efek tidak boleh menutupi narator. Cek: buat daftar aksi + detik, pastikan semuanya ada di skrip audio.
- **Cek frame sebelum render penuh.** Lihat gambar diam minimal tiap 1 detik sepanjang video pada skala cukup besar untuk melihat tangan, wajah, teks dan tembusan. Tulis masalahnya, perbaiki, lihat lagi. Baru render penuh kalau semua sudah beres.
- **Produk harus sangat mirip aslinya.** Ambil foto produk asli dari internet, simpan di `assets/` (jangan di-commit, repo publik), lihat baik-baik, lalu tiru bentuk, proporsi, warna, tutup, letak dan isi tulisan. Bandingkan berdampingan foto asli vs hasil 3D sebelum render. Foto dipakai sebagai acuan; tulisan label digambar ulang. Kalau foto tidak bisa didapat, buat polos dan laporkan.
- **Masalah yang pernah terjadi:** lengan tembus rambut/baju saat menyentuh leher; tulisan bunyi menutupi mulut; latar putih judul muncul mendadak (kedipan); pergantian adegan patah. Periksa khusus hal ini.
- Kode video sebelumnya ada di branch `claude/video-cuci-muka`, `-sheet-mask`, `-tone-up`, `-bulu-mata`, `-niacinamide`; boleh diambil bagiannya (`git fetch origin <branch>`), tetapi adegan dan hook harus baru.

## Gaya penjelasan yang DISUKAI pemilik: `Niacinamide` (src/niacinamide/kulit.ts)
Bagian ilmiah harus memakai gaya ini (cek dengan `SKALA=0.35 scripts/still.sh Niacinamide lihat 400 560 700 830 900 960`; bila `mulut.json`/audio kosong, tidak masalah untuk gambar diam):
- sel, molekul dan bahan aktif jadi benda 3D mengilap seperti permen/jeli dengan wajah kecil yang lucu (mata, pipi merah muda, senyum); bahan aktif jadi tokoh yang punya tugas (penjaga, kurir, petugas);
- latar potongan kulit bersel krem-merah muda, warna tokoh kontras (ungu, toska), satu gerakan kamera menyambung dari luar kulit masuk ke dalam;
- proses diceritakan sebagai aksi yang terlihat (dikemas, dikirim, ditahan), lalu kembali ke wajah karakter untuk memperlihatkan akibatnya;
- judul serif besar + satu baris keterangan di atas, pil keterangan di bawah.
Pakai gaya ini untuk isi yang berbeda; jangan mengulang adegan melanosit yang sama persis.

## Retention (WAJIB di setiap video, permintaan pemilik)
Tujuan: penonton bertahan sampai akhir. TikTok menilainya dari grafik retention, persentase yang menonton sampai habis, dan rata-rata waktu tonton. Rancang ini saat storyboard, bukan setelah render.
- **Detik 0–3:** masalah atau kejutan langsung terlihat dan terdengar. Tanpa salam, logo, atau pembukaan. Teks hook terbaca walau tanpa suara.
- **Pertanyaan yang belum dijawab:** hook membuka rasa penasaran, jawaban lengkapnya baru datang di bagian akhir. Jawabannya harus benar-benar ada; jangan menipu penonton.
- **Tidak ada bagian datar:** tiap 2–4 detik ada hal baru (gambar, aksi, sudut kamera, teks). Kalau satu adegan lebih dari 4 detik, beri kejadian baru di dalamnya.
- **Pancingan ulang:** hook tengah di 40–60%, ditambah kejutan kecil kira-kira tiap 10 detik.
- **Produk masuk sebagai bagian cerita**, sesuai urutan naskah, tidak terasa seperti iklan yang memotong penjelasan.
- **Akhir singkat:** selesai begitu pesan selesai, tanpa layar diam. Bila cocok, gambar terakhir menyambung ke gambar pertama supaya enak terputar ulang.
- **Naskah/audio dari pemilik tidak dipotong atau diubah diam-diam.** Kalau ada bagian yang lambat, bantu dengan gambar dan sarankan perbaikannya ke pemilik.

Sebelum render penuh, buat **peta retention**: tabel detik | yang dilihat | alasan penonton tetap menonton. Baris yang alasannya kosong atau lemah harus diperbaiki dulu. Saat mengirim video, sebutkan detik hook, hook tengah, dan bagian yang paling berisiko ditinggal.

Kalau pemilik mengirim tangkapan layar grafik retention video yang sudah tayang, cari detik penurunan terbesar, cocokkan dengan adegannya, dan tulis pelajarannya di bawah ini untuk video berikutnya. Jangan menjanjikan FYP atau angka tertentu.

### Pelajaran dari grafik asli
- Detik 0-3 sudah cukup kuat di video 3D; kebocoran terbesar ada di **detik 4-15**, saat penjelasan dimulai. Di rentang ini beri kejadian baru tiap ±2 detik dan jangan masuk ke penjelasan sel/molekul yang panjang sebelum ada janji jawaban yang jelas.
- Hampir semua penonton pergi sebelum akhir pada video 50-80 detik. **Sarankan naskah 20-35 detik** untuk video baru. Kalau audio pemilik lebih panjang, jangan dipotong tanpa izin; tawarkan versi pendek.
- Retention bagus membantu tetapi tidak menjamin tayangan. Jangan menjanjikan hasil.
