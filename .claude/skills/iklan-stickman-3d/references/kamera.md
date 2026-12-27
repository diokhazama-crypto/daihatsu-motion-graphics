# Bahasa kamera & gerak

Sumbu: kamera di Y negatif melihat ke +Y. Panggung: hakim raksasa di belakang (y 7), tokoh di depan (y -0,3 s.d. -1,6).
Dasar: **kamera setinggi lutut (z 0,4-0,6), lensa lebar 21-24 mm, mendongak**. Tokoh jadi heroik, hakim mengancam, garis jalan mengarahkan mata.

| Momen | Shot | Posisi/lensa | Gerak |
|---|---|---|---|
| Hook hantaman | lebar, rendah | z 0,5 / 21 mm | diam + guncang 0,22 yang meluruh (`exp(-5t)`) tepat saat kena |
| Tuduhan | medium lebar, miring 3 derajat | z 0,55 / 23 | diam, tokoh yang bergerak |
| Pertanyaan hakim | close-up dari bawah | 27 | push-in pelan |
| Bantahan | medium setinggi mata | 30, f/2.8 | diam, tangan melambai cepat |
| Panik / runtuh | 3 potongan ±1 dtk | 22-23 | handheld + kemiringan berayun |
| "Terus... pakai apa?" | ekstrem, nyaris fisheye | 19 | crash zoom 0,35 dtk lalu merayap |
| Produk datang | lebar, rendah | 23 | guncang saat mendarat |
| Bukti | agak tinggi supaya bak terlihat | z 2,5 / 22 | mundur pelan |
| Dunia pulih | crane | z 1 -> 7 / 22 | naik + mundur 2,3 dtk |
| Punchline | close-up lebar | 20 | diam, biar leluconnya terbaca |
| Bicara ke penonton | medium close-up setinggi mata | 31, f/2.4 | handheld halus |
| Produk melaju | angle cacing | z 0,35 / 21 | kamera mundur memimpin mobil |
| Penutup | crane pelan | z 1,2 -> 4,4 / 23 | naik + mundur 4 dtk |

Aturan: ganti ukuran shot di setiap potongan; jangan dua push-in berturut-turut; guncangan hanya saat ada benturan.

## Gerak tokoh

- Tokoh dan kamera bergerak penuh 30 fps. Jangan "on twos"/12 fps: di HP terlihat patah-patah.
- Pindah pose minimal 0,42 dtk; ayunan tangan maksimal ±3 kali per detik; handheld bergoyang pelan (±1 Hz), getaran cepat hanya saat benturan.
- Pindah pose = antisipasi 0,12 dtk (memendek) -> `spring()` melewati target -> tenang. Pakai `seq(t, (waktu, pose), ...)`.
- Benda berat: gepeng saat mendarat, memantul, semua tokoh ikut terlonjak, ada debu.
- Ekspresi kaget: mata membesar `eye 1.18`, pupil mengecil `ps .5`, alis naik `bh 1.6`. Marah: `ba .9`, `bh -.3`.

## Tampilan

Wajah digambar tinta di atas bola, tepi hitam (inverted hull), sarung tangan dan sepatu besar, tangan/kaki mie.
Matahari hangat dari kiri atas, langit sian, awan gembul, bangunan pastel, satu warna kuat per tokoh.
