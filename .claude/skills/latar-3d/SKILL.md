---
name: latar-3d
description: Buat & pakai LATAR 3D sungguhan (Blender) untuk video animasi Pak Rahmat / video lepas sales Daihatsu, dengan tokoh tetap kartun 2D di atasnya. Pakai setiap membuat video/episode baru atau saat pengguna minta latar 3D, showroom/lapangan/stadion 3D, atau "kayak video Aron".
---

# Latar 3D (standar video sejak Aron ep902)

**Gaya yang disetujui pengguna:** tokoh KARTUN 2,5D (aset_*.py dengan `lib.VOLUME = True`), latar 3D sungguhan dari Blender, plus semua efek di
`aset_efek.py`. Tokoh 3D (figur chibi) DITOLAK pengguna — jangan dipakai.
**Jangan ada getar:** `GOYANG_KEPALA = False`, `GOYANG_BADAN = False` (aset_dasar.py), `GETAR_KAMERA = False` (gaya.py).
Menoleh sekali / mengangguk sekali boleh; jangan tilt/goyang berulang.

## Cara kerja
- Plate = gambar 3D besar (3500x2600) yang menutup dunia 2D X -750..2750, Y -150..2450, dirender perspektif dan
  dikalibrasi supaya kaki tokoh 2D (Y = 1430) tepat di lantai 3D. 1 m 3D = 100 px dunia 2D pada bidang tokoh;
  X dunia 2D -> x3D = (X - 1000) / 100; kedalaman y3D: 0 = bidang tokoh, positif = ke belakang.
- Kamera video 2D (geser, zoom, parallax lewat `lapisan`) tetap jalan di atas plate. Elemen hidup (awan, burung, debu,
  kilatan kamera, figuran, partikel, tokoh) tetap 2D.

## Pakai di episode
```python
from aset_efek import *          # sudah termasuk plate3d(), showroom_3d(), lapangan_3d(), stadion_3d()
TRANSISI = 0.3
lib.VOLUME = True; lib.LENTUR = True               # tokoh 2,5D + anggota badan lentur
def akting(who, t, po): po.setdefault('tq', .55)   # tokoh tampak 3/4
def sc_x(c, t, t0):
    showroom_3d(c, t)                               # atau lapangan_3d(c, t, gawang=True/False), stadion_3d(c, t)
    orang_kilap(c, t, [ ... ])                      # tokoh + pantulan lantai (showroom); di luar: tokoh_sinematik(...)
```
Contoh lengkap: `pak-rahmat-master/episode/ep902.py`.

## Membuat / memperbarui plate
1. Blender (sekali per sesi, ~1 menit): `python3.11 -m venv $SCRATCH/blender_env && $SCRATCH/blender_env/bin/pip install bpy==4.2.0`
2. Tekstur kartun (poster, mobil, spanduk): `python3 pak-rahmat-master/tes3d/buat_tekstur.py`
3. Pratinjau cepat (25%, 8 sampel): `PRATINJAU=1 $SCRATCH/blender_env/bin/python pak-rahmat-master/tes3d/plate3d_bangun.py showroom`
4. Final (~4 menit per plate): `.../python pak-rahmat-master/tes3d/plate3d_bangun.py <showroom|lapangan|lapangan_gawang|stadion> 32`
   -> `pak-rahmat-master/plate3d/<nama>.png` (tidak di-commit; buat ulang di sesi baru sebelum render video).
5. Lokasi baru: tambah fungsi di `tes3d/plate3d_bangun.py` memakai `util3d` (X(), kotak, bidang, silinder, bola, teks,
   mat, mat_gambar, kamera(), render()), lalu fungsi `<lokasi>_3d(c, t)` di `aset_efek.py` yang memanggil
   `plate3d(c, '<nama>', split, f)` (split = garis Y dunia antara dinding/latar jauh dan lantai; f = parallax).
6. Kalibrasi berubah? Uji penanda garis kaki & tiang X (lihat riwayat: kaki di baris 1580 plate, X=1000 di kolom 1750).

## Catatan teknis
- Jalankan render Blender di background dan JANGAN dua proses sekaligus; cek `pgrep -f plate3d_bangun` sebelum mulai.
- Paparan cahaya: langit Nishita kekuatan ~0.11, matahari ~2.2; showroom area light ~1800.
- Waktu render video dengan plate sama dengan video 2D biasa (~15 menit untuk 36 dtk).

## Tambahan (upgrade lanjut)
- Plate: `kampung` & `kampung_sore` (toko sembako X 620..1720, rumah Bu Julit X 1850..2710, rumah biru kiri, jalan aspal, tiang listrik).
  Pakai `kampung_3d(c, t, sore=False)` di episode Pak Rahmat; Gran Max & tokoh tetap aset 2D di atasnya.
- Plate lebih tajam: `TAJAM=1.5 <python> tes3d/plate3d_bangun.py <nama> 32` -> `<nama>_hd.png` (dipakai otomatis; ~40 menit/plate).
- Cahaya tokoh: tiap fungsi latar 3D memanggil `atur_cahaya(...)`; street_people/tokoh_sinematik/orang_kilap otomatis memberi
  bayangan kontak, warna suasana, cahaya berarah, pantulan lantai, rim light & light-wrap. Episode lama (tanpa latar 3D) tidak berubah.
