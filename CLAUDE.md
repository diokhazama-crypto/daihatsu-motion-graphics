# Aturan tetap: video animasi Pak Rahmat (berlaku otomatis, pengguna tidak perlu mengetik pembuka)

Jika pengguna mengirim audio narasi dan/atau minta "buat ep N" (atau hanya mengirim audio), langsung ikuti aturan ini.
Ini menggantikan membaca PANDUAN_VIDEO_V4 dan MASTER_PAK_RAHMAT di Drive: JANGAN buka Drive untuk episode biasa.

## Bahasa
- Selalu pakai bahasa Indonesia di semua pesan ke pengguna (termasuk pesan singkat saat bekerja). Jangan bahasa Inggris.

## Standar visual terbaru (wajib untuk video berikutnya)
- NAMA PANGGILAN: "PRO PLUS 3D" (atau "gaya ep 4 baru") = seluruh standar di bagian ini; contoh lengkapnya episode/ep104.py.
- Tokoh KARTUN 2,5D (lib.VOLUME = True: kilau lembut, tepi membulat, lengan/kaki bervolume) + LATAR 3D sungguhan dari Blender (skill `.claude/skills/latar-3d`, plate di pak-rahmat-master/plate3d,
  skrip di pak-rahmat-master/tes3d). Tokoh 3D (figur chibi) DITOLAK pengguna, jangan dipakai.
- Upgrade terbaru (wajib): lib.NATURAL = True (lutut menekuk, mulut a-i-u-e-o dari words.json, kedip), TEKS_PRO = True (teks gradasi,
  kata aktif memantul, kata kunci berwarna + ikon), FILM = True (warna sinematik), MOTION_BLUR = [(t0, t1)] di momen gerak cepat.
  Tokoh otomatis menyatu dengan cahaya latar 3D (atur_cahaya: showroom/siang/sore/malam/dalam). Lokasi seri: kampung_3d(c, t, sore)
  = toko sembako + rumah Bu Julit + jalan (tokoh di Y 1430). Episode baru: `jalankan.py N draf` (draf adegan otomatis) lalu dipoles.
- Semua efek di aset_efek.py tetap dipakai (parallax, partikel, transisi, slow-motion, teks komik, tampak 3/4, dsb).
- Cahaya SEPERLUNYA: jangan tambah cahaya/pendaran/rim light/sinar/debu cahaya kecuali adegan memang kena cahaya
  (atur_cahaya(..., efek=True) / showroom_3d(c, t, efek=True) / BLOOM hanya untuk adegan itu). Detail gambar harus tetap jelas.
- Tanpa getar: GOYANG_KEPALA = False, GOYANG_BADAN = False (aset_dasar.py), GETAR_KAMERA = False (gaya.py).

## DIO SERIES (nama panggilan gaya, dipakai bila pengguna bilang "Dio series" / "gaya ep903")
- = gaya & efek episode/ep903.py: tokoh kartun 2,5D (standar PRO PLUS 3D di atas) + kota 3D Blender kamera samping parallax
  (tes3d/dunia_ayla.py, dunia x2: tokoh s .72, Ayla s .816 di Y 1430; plate ay_rumah/spbu/sekolah/toko/taman/jalan/jalan_sore),
  mobil halus dari kode (aset_ayla2.ayla: tampak samping/serong, roda berputar, sopir terlihat di kaca), showroom_3d untuk dealer,
  Terios halus: aset_terios.terios(c, x, y, s, arah, roda, sopir, warna); Gran Max PU halus: aset_granmax2.granmax(..., muatan='kardus'),
  Sigra halus: aset_sigra.sigra(c, x, y, s, arah, roda, sopir, warna='marun').
  UKURAN MOBIL = DIMENSI ASLI (s sama untuk semua, 245 px/m): Terios 4,435 > Gran Max PU 4,195 > Sigra 4,11 > Ayla 3,66 m
  (tinggi: Gran Max 1,89, Terios 1,705, Sigra 1,60, Ayla 1,52). Pakai s yang SAMA untuk semua mobil di satu adegan (dunia x2: .816).
  Jalan tanjakan hutan Kalimantan: plate kal_jalan (tes3d/jalan_kalimantan.py), aset_efek.kalimantan_3d(c, t);
  kaki/roda di Y = kal_y(X) (miring 9 %), mobil diputar kal_miring(c, x, y).
  Kota Martapura (Haul Abah Guru Sekumpul, nuansa islami): plate mtp_haul (tes3d/kota_martapura.py), aset_efek.martapura_3d(c, t).
  Tumbuhan di plate baru WAJIB realistis (daun partikel + rumput helai dari jalan_kalimantan.py), bukan bola ditumpuk.
  Tokoh nyata (ulama dsb) TIDAK digambar wajahnya; cukup suasana/nama acara.
  kartu ikon pop-up, layar angka berputar, stempel centang/silang, teks_komik, garis_laju, confetti, CTA 2 pilihan, WATERMARK None.
- Plate ay_*.png SUDAH di git (git add -f). Bila ada latar baru, render `dunia_ayla.py <nama> 24` (~10-15 mnt/plate) sebelum render video.
- Kerangka episode baru: salin episode/ep903.py lalu ganti adegan/teks sesuai audio.

## Urutan kerja video baru
- Tokoh baru: buat lembar karakter dulu, kirim, tunggu oke. Adegan BARU dikerjakan setelah pengguna bilang "kerjakan".

## Dilarang
- Getar / goyang kepala berulang-ulang (bikin pusing): GOYANG_KEPALA/GOYANG_BADAN = False, GETAR_KAMERA = False; jangan tilt berosilasi.
  BOLEH: gerak kepala sekali-sekali karena menoleh, mengangguk sekali, atau kaget.
- Unggah / backup apa pun ke Google Drive (video, MP3, words.json, CATATAN, kode). Hasil cukup dikirim ke pengguna (SendUserFile).
- Membuka arsip episode lama, cerita lain, skill/tool video lain, web search. Pakai kode master saja.
- Membuat banyak versi: langsung PRO PLUS satu kali.
- Menulis ulang kode di chat. Balasan chat maks 5 baris, tanpa rekap langkah.

## Langkah (kode master: `pak-rahmat-master/`, lihat README.md di sana; jangan baca aset_*.py utuh, pakai grep)
1. Terima audio. Jika ada yang kurang jelas, tanya SEKALI dalam satu pesan.
2. `pip install pycairo faster-whisper` lalu `python3 jalankan.py N siap <audio>`. Tampilkan teks polos terkoreksi (nama/merek),
   koreksi `kerja/epN/words.json`. Usulkan kartu penutup 2 pilihan. Tunggu konfirmasi pengguna.
3. Tulis `episode/epN.py` (salin TEMPLATE.py; contoh lengkap ep4.py, ep5.py). Cek: `jalankan.py N cek <dtk...>`, lihat 1-2 gambar saja.
4. Render `python3 jalankan.py N render` (~15-20 menit, jalankan di background, JANGAN jalankan dua kali). Kirim MP4 ke pengguna.
5. Revisi: `render --seg i` (segmen yang berubah saja).
6. Simpan: commit + push kode episode ke git (bukan Drive). Tambah ringkasan episode + cliffhanger ke bagian "Ringkasan" di bawah.

## Gaya PRO PLUS (sudah ada di gaya.py)
9:16 1080x1920 30 fps. Hook detik pertama (close-up + teks besar + garis fokus). Teks per kata putih bergaris hitam, kata aktif kuning,
maks 3 kata/baris, zona aman (x~490, y~1330). KAMERA TENANG: tanpa whip pan, kilatan putih, handheld, kamera miring; zoom hentak (PUNCH) maks 2.
Sound effect + musik ukulele (ducking). Penutup: kartu 2 pilihan + "FOLLOW UNTUK EP N+1". Watermark "PAK RAHMAT SERIES • EP N".
Sensor nama jika diminta: "tiiit" 1000 Hz + balok hitam.

## Cerita Pak Rahmat
- Latar: toko sembako Pak Rahmat, kampung, rumah Bu Julit, dealer Daihatsu (tulisan DAIHATSU merah, tanpa logo). Gran Max pick up putih
  (stiker kuning-merah). Bentuk toko, mobil, tokoh HARUS sama: pakai aset_*.py, jangan gambar ulang.
- Tokoh: Pak Rahmat (peci hitam, kumis, kaos hijau), Bu Rahmat (CH burahmat), anak, Bu Julit (daster ungu, rol rambut pink),
  teman julit (friend), Dio - Sales Daihatsu (CH['dio'], jangan diubah), Pak Bos (CH['pakbos']: tokoh orisinal, safari krem,
  badan gendut, safari=True; jangan dibuat mirip orang sungguhan), Ibu Ira (CH['ira']: sales Daihatsu hamil, seragam seperti Dio,
  rambut cepol, tanpa jilbab), Pak Hendra SPV (CH['hendra']: kemeja putih, dasi merah, alis tebal menukik), Aron (CH['aron_sales'] seragam Daihatsu + sneaker putih-hitam
  [beda dari Dio], kulit lebih putih; CH['aron'] jersey no. 7 hanya untuk mimpi; KIDAL: tendang & pegang bola dengan kiri; idola pemain bernomor 7 -> pakai selebrasi/nomor, bukan wajah orang asli), pembeli b1-b4, Kepala Dapur MBG, koki, murid, guru.
- Awalan nama file: `PakRahmat_GranMax_ep<N>_`.

## Ringkasan episode
- Ep 1: juragan sembako kerja keras, Bu Julit nyinyir; suatu pagi Gran Max baru ternyata milik Pak Rahmat.
- Ep 2: toko kosong dikira bangkrut, ternyata bungkus 200 paket sembako. Cliff: pesanan 500 paket bayar belakangan.
- Ep 3: pemesannya Dapur MBG (pemasok sembako lokal). Cliff: ditawari pasokan rutin tiap pagi, sanggup?
- Ep 4: "nyesel beli Gran Max" ke Mas Dio (sales), ternyata nyesel kenapa nggak dari dulu; mau nambah armada. Cliff: dulu hampir menyerah.
- Ep 5 (84 dtk): kilas balik 3 tahun lalu, modal dibawa kabur pemasok, utang pelanggan numpuk, Bu Julit mengejek; Pak Rahmat narik ojek,
  jaga toko, jual bensin botolan; istri menangis, toko bangkit; Bu Julit datang mau ngutang, "utang yang dulu aja belum lunas".
  Penutup: "masih dibolehin utang?" (BOLEH UTANG / GAK BOLEH). Properti baru di ep5.py: rak_bensin, buku_utang, kaleng_uang, air_mata, sc_ojek.
- Ep 6 (43 dtk, audio revisi: hook Pak Rahmat 3,8 + lagu 130 BPM dipotong 27,25 dtk + ending 11,7; ep6.py punya pemetaan waktu U2T): Pak Rahmat joget sambil antar sembako pakai Gran Max,
  Bu Julit kira stres & norak, ternyata orderan banjir. Penutup: TIM JOGET / TIM NYINYIR (tanpa kartu gelap, tokoh tetap terlihat).
  Baru di ep6.py: kios_bg (deretan kios/pasar), kabin (tampak depan kaca), speaker, not_musik, joget_po/nyetir_po (per ketukan), kotak.
  Jika pengguna memberi audio final berisi lagu: hapus suara() di episode -> audio dipakai apa adanya; CTA = None untuk penutup sendiri.
- Ep 7: (isi setelah dibuat)

## Video lepas (bukan seri Pak Rahmat)
- ep901 Ibu Ira sales hamil (34 dtk, lucu-lucuan grup sales, tidak diunggah): dimarahi Pak Hendra SPV, bayi di perut ikut kerja,
  kata pertama "mau DP berapa, Pak?", bos dapat pencerahan. WATERMARK = None, CTA = None. Properti: showroom_bg, kursi, bayi, kartu_nama.
  Nomor 9xx dipakai untuk video lepas supaya tidak bentrok dengan episode seri.
- ep902 Aron sales hobi bola (36,5 dtk, SUDAH dibuat): showroom -> lapangan samping dealer (gol kaki kiri) -> nanya harga ->
  papan arah REAL MADRID/DAIHATSU -> mimpi stadion jersey 7 SIUUU -> skor SPK vs GOL. Teknik baru di ep902.py: kam()/lapisan() parallax,
  lapangan_bg, gedung_dealer 2,5D, gawang 2,5D, stadion_bg, partikel (debu_cahaya, bokeh, rumput_terbang, confetti_, jejak_bola).
  Upgrade "mirip 3D": pilar, lampu_gantung, AO, tekstur_lantai, sinar_jendela, orang_kilap (pantulan lantai), kabut, burung, mobil_lewat,
  bayangan awan, daun_gugur, api_bola, slow-motion gol + bilah sinematik, stiker HAHA, TRANSISI crossfade (gaya.py), suara lebih kaya.
  STANDAR BARU video berikutnya = versi ini. Semua efek & latar tersimpan di pak-rahmat-master/aset_efek.py
  (`from aset_efek import *`, set TRANSISI = 0.3); contoh pemakaian lengkap: episode/ep902.py.
  Level berikutnya (juga standar): lib.LENTUR = True (lengan/kaki melengkung), po squash / jari ('tunjuk'/'peace') / malu / kaca,
  tokoh_sinematik (bayangan panjang + rim light), teks_komik ("DUG!"), figuran_jalan, loncat (squash & stretch), freeze frame + label nama.
  Spektakuler (juga standar): po 'tq' (tampak 3/4; di episode lewat akting() po.setdefault('tq', .55)), kembang_api, lens_flare,
  cahaya_belakang, bayangan_berlapis (afterimage), swoosh, wipe_bola (transisi), cincin_waktu (bullet time), bintang_jejak, latar_depan_blur.
  Tes latar 3D sungguhan (Blender bpy 4.2, venv python3.11): pak-rahmat-master/tes3d/lapangan_3d.py. Permintaan adegan: latar & bangunan 2,5D detail (tidak flat,
  bergradasi + cahaya), banyak partikel & efek, kamera parallax (lapisan latar bergerak beda kecepatan) dengan zoom in/out, gerak halus,
  kualitas lebih bagus dari PRO PLUS biasa. Aron main bola dengan seragam Daihatsu; idola no. 7 lewat selebrasi "SIUUU", bukan wajah asli.
- ep903 Daihatsu Ayla "hemat bukan gengsi" (66 dtk, SUDAH dibuat): Mama Nadia (CH['mama']) vs Om Gengsi (CH['bos'], mobil hitam besar),
  SPBU -> rumah (beban BBM/gaji) -> kerja/sekolah/Indomaret/taman -> showroom -> fitur -> tabungan -> KEBUTUHAN vs GENGSI -> jalan sore.
  Ayla HALUS dari kode: aset_ayla2.ayla(c, x, y, s, tampak='samping'|'serong', arah, roda, sopir, warna) (jiplakan foto, dimensi asli).
  Latar: tes3d/dunia_ayla.py (kota 3D, plate ay_rumah/spbu/sekolah/toko[Indomaret]/taman/jalan/jalan_sore, dunia x2). WATERMARK None.
  render_otomatis.py N = render per adegan + lanjut otomatis + render-log.txt + gabung (untuk jalan sendiri di komputer pengguna).
