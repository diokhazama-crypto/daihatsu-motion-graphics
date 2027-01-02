# Aset 3D Grogot (siap dipakai di chat/proyek lain)
Ambil dari cabang `claude/masjid-agung-grogot`:
```bash
git fetch origin claude/masjid-agung-grogot
git checkout origin/claude/masjid-agung-grogot -- drone      # hati-hati: menimpa folder drone; untuk aset saja pakai: -- drone/grogot/aset
pip install bpy==5.3.1 opencv-python-headless pillow numpy
```
| Berkas | Isi |
|---|---|
| `bangunan.blend` + `bangunan.json` | 61 bangunan pinggir jalan (tiap bangunan satu objek bernama) + `tembok_limau`. Titik nol = tengah muka di tanah, menghadap -y, satuan meter. JSON: lebar, dalam, tinggi, posisi & putaran aslinya di adegan. Gambar: `katalog_bangunan.jpg` |
| `masjid.blend` | `masjid`, `gapura` (dua gapura) |
| `kolam.blend` | kolam bintang, air, `butir` air mancur |
| `perahu.blend` | klotok, ketinting, speedboat 4 warna |
| `pohon.blend` | kelapa, pisang, mangga/ketapang/jati dll., palem, alang-alang |
| `kompleks.blend`, `halaman.blend`, `hidup_kota.blend` | parkir beratap & tembok belakang, taman, pedagang |
| `mobil/` | Ayla, Sigra, Rocky, Gran Max (bodi + 4 roda, JSON = posisi roda) dan `motor.blend` (Scoopy, NMAX, Vario, Stylo) |
| `suara_45dtk.flac` | suara suasana + lalu lintas 45 detik (tanpa musik) |
| `video_30fps_bangunan_lama.mp4` | salinan video 30 fps pertama (bangunan sekitar masih versi lama) |
Manusia: `drone/penajam/orang.blend`, `orang2.blend`. Langit awan 3D: `../tex/langit.hdr`. Tekstur sudah dikemas di dalam tiap `.blend`.

Contoh memasukkan satu bangunan:
```python
with bpy.data.libraries.load('drone/grogot/aset/bangunan.blend') as (a,b): b.objects=['sahabat_fit_club']
o=b.objects[0]; bpy.context.scene.collection.objects.link(o); o.location=(0,0,0); o.rotation_euler[2]=0
```
Adegan lengkap: `python drone/grogot/scene.py still d30 <folder> 50 6` (foto detik 30). Ekspor ulang aset: `python drone/grogot/ekspor_aset.py`. Perkakas (grading, lembar foto, ukur Street View): `drone/grogot/alat/`.
