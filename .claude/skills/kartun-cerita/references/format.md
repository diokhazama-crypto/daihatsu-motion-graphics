# Format cerita.json

Isi: [atas](#tingkat-atas) · [tokoh](#tokoh) · [tempat](#tempat) · [adegan](#adegan) · [aktor](#aktor) · [efek & bunyi](#efek--bunyi)

## Tingkat atas
| Kunci | Isi |
|---|---|
| `tokoh`, `tempat`, `adegan` | lihat bawah |
| `musik` | `"lucu"` (bawaan), `"tegang"`, `false`, atau nama file lagu relatif terhadap cerita.json |
| `volumeMusik` | bawaan 0.3 |
| `narator` | `{ "nada": 1, "cepat": 1.12 }` |
| `tandaAir` | mis. `"@akunku"`, kecil di bawah |
| `fps`, `lebar`, `tinggi` | bawaan 24, 1080, 1920 |

## tokoh
`"joko": { ... }`, kuncinya dipakai sebagai `id`. Tokoh siap pakai cukup ditulis namanya: `"dio": "dio"` (ada di `assets/tokoh/`: `dio` = karakter milik pengguna, sales Daihatsu; `rahmat` = pelanggan).
- `gender`: `"l"` / `"p"` (alis tipis, bulu mata)
- `kulit`, `warna` (baju), `celana`, `sepatu`, `warnaRambut`: kode warna
- `baju`: `kemeja` · `dasi` · `batik` · `celemek` · `sales` (polo + ID card, `warnaKerah`) · `seragam` (kerah, lanyard, ID card; `teksDada`, `teksKartu`) · `polos`
- `rambut`: `pendek` · `model:rambut_dio` (rambut Dio, ekspor dari model Blender) · `jambul` · `keriting` · `botak` · `sanggul` · `panjang` · `jilbab` (+`warnaJilbab`)
- `topi`: `songkok` · `peci` · `topi` · `caping` · `helm` (+`warnaTopi`)
- `kacamata`, `kumis`, `jenggot`, `pipi`, `alisTebal`, `hidung`, `jam`, `lenganKulit`: `true`; `lisLengan`, `sneaker`: warna; `kakiTebal`: .075-.12; `tahiLalat`: `[[x,y]]` dari tengah wajah (±150, ±110)
- `suara`: `{ "nada": 0.8-1.45, "cepat": 0.9-1.2 }`. Bapak berat 0.82, pemuda 1.1, ibu 1.4.

Beri tiap tokoh utama warna baju dan siluet kepala yang berbeda, supaya langsung dikenali.

## tempat
`"warung": { "jenis": "warung", "papan": "KOPI BU SARI", "menu": "KOPI • TEH" }`
- `jenis`: `warung` (`papan`, `menu`, `dinding`) · `kampung` · `kantor` (`papan`, `dinding`) · `showroom` (`papan`, `warnaPapan`, `warnaTeks`, `warnaMobil`, `mobil`: `pickup`/`minibus`)
- Papan warung terpotong di kamera dekat; nama ≤ 16 huruf lebih mudah terbaca.

## adegan
| Kunci | Isi |
|---|---|
| `tempat` | kunci di `tempat`, atau langsung nama jenis |
| `waktu` | `"siang"` (bawaan) · `"sore"` · `"malam"` |
| `teks` | kalimat; `*kata*` = kuning |
| `ucap` | ejaan khusus untuk mesin suara bila `teks` salah dibaca. `Rp15.000`, `RT`, `DP`, `HP` sudah ditangani |
| `oleh` | `"narator"` (bawaan), id tokoh (mulutnya bergerak), atau `"warga"` (kerumunan) |
| `sub` | `false` = tanpa subtitle |
| `subY` | tinggi subtitle 0-1, bawaan 0.705 |
| `jeda` | detik diam setelah kalimat (bawaan .12). Beri .6-1 sesudah punchline atau papan yang harus dibaca |
| `minimal` | durasi minimal detik |
| `judul` | `"TEKS"`, `["BARIS PUTIH","BARIS KUNING"]`, atau `{ "teks":…, "y":0-1, "miring":derajat, "besar":1 }` |
| `kamera` | `ekstrem` · `dekat` · `sedang` · `penuh` (1 tokoh + papan) · `berdua` · `lebar` (kerumunan) |
| `fokus` | id aktor yang diikuti kamera |
| `kameraX/Y/Lebar/Putar/Miring/Tinggi`, `mundur` | penyetelan halus |
| `aktor` | daftar, lihat bawah |
| `warga` | `{ "jumlah": 9, "susun": "antre"/"kumpul", "wajah", "pose", "pegang", "lompat", "x", "z" }`. Untuk satu tokoh utama di depan kerumunan, beri aktor `z: 1.5` |
| `papan` | `{ "x":0.95, "lebar":1.7, "tinggi":2.1, "baris":["TEKS",{ "teks","besar","warna","pita" }] }` |
| `mobil` | `{ "jenis":"pickup"/"minibus", "warna", "x", "z", "hadap", "dari": x awal, "lama": detik }` |
| `benda` | benda besar sendirian: `{ "nama":"kopi", "skala":3, "x","y","z" }` |
| `hp` | `{ "grup":"Grup Warga", "pesan":[{ "dari","teks","aku":true }], "jeda":0.9 }`; pasangkan dengan `subY: 0.78` |
| `efek`, `bunyi` | lihat bawah |

## aktor
`{ "id":"joko", "x":0, "z":0, "wajah":"senang", "pose":"tunjuk", ... }`
- `wajah`: `netral` `senyum` `senang` `licik` `bingung` `sedih` `kaget` `marah` `panik` `tidur`
- `wajahLalu`: `["kaget", 1.6]` = berganti di detik 1.6 (bagus untuk reaksi)
- `pose`: `diam` `tunjuk` `sapa` `angkat` `jempol` `pikir` `pinggang` `pegang` `sodor` `bahu` `lipat`
- `pegang`: `kopi` `gelas` `sendok` `uang` `hp` `kunci` `kertas` `gorengan` (di tangan kanan layar; pakai pose `pegang`, `sodor`, atau `angkat`)
- `hadap`: radian; + = menoleh ke kanan layar. Dua tokoh berhadapan: kiri `x:-1.08, hadap:.35`, kanan `x:1.08, hadap:-.35`
- `toleh` (kepala saja), `miring`, `geleng`, `lompat`, `gemetar`, `duduk`, `skala`
- `jalan`: `{ "dari": -2.6, "lama": 1.3 }` = masuk berjalan ke `x`

## efek & bunyi
- `efek`: `sinar` `uang` `kilau` `redup`, dan yang menempel di kepala: `keringat` `tanya` `seru` `zzz` `marah`. Pilih tokohnya dengan `"keringat:joko"`.
- `bunyi`: `pop` `whoosh` `ding` `kaching` `dramatis` `tegang` `boing` `sedih` `ngorok` `notif` `sorak` `klakson`. Waktu: `"kaching@0.5"`. Boleh daftar.
