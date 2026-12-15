---
name: video-edukasi-tiktok
description: Buat video edukasi TikTok affiliate 9:16 (60 dtk) dari voiceover WAV, animasi 100% dari kode Remotion, gaya serial kartun (2 tokoh, latar kamar/warung, kuis A/B, panel edukasi pastel mewah, subtitle per kata). Pakai saat user kirim voiceover/naskah untuk video edukasi + produk affiliate.
---

# Video edukasi TikTok (Remotion)

Proyek: repo `daihatsu-motion-graphics`. Hasil referensi: komposisi `SeriKusam` (gaya serial, 2 tokoh) dan `EdukasiKusam` (presenter tunggal).

## Aturan kerja dengan user (penting)
- **Jangan mengerjakan/merender sebelum user bilang "kerjakan".** Tampilkan dulu rencana adegan + dialog, dan **gambar preview** (still) sebelum render video. Perubahan kecil pun tunggu aba-aba.
- Render video penuh hanya setelah preview disetujui. Kirim hasil dengan SendUserFile.
- Jujur: katakan bagian mana yang belum ditonton utuh; efek ini gambar 2D dari kode, bukan 3D/foto.

## Preferensi tampilan yang sudah disetujui
- Dua tokoh selalu terlihat (Sinta pelanggan berhijab, Rina teman/penjual), kamera **dekat** (zoom ~1.5) supaya masker/kulit di wajah jelas; jangan zoom out jauh.
- Latar: satu lokasi (kamar dengan meja rias, atau warung) -- tanyakan ke user bila voiceover cocok di tempat lain.
- **Tanpa judul/badge serial** ("Series", "EP x"). Penutup: polling A/B + "Follow untuk tips lainnya" + tombol keranjang kuning.
- Efek edukasi harus terasa "mahal": panel pastel dengan garis emas, label bergaris penunjuk, animasi sebab-akibat (bukan kartu putih datar).
- Setelah pakai produk (mis. masker) wajah langsung terlihat glowing (masker dilepas, kilau, bintang).
- Produk di video generik sampai user memberi nama/foto produk asli.

## Alur
1. `python3 scripts/prep_edukasi.py <voiceover.wav>` -> `public/edukasi_vo.wav`, `src/edukasi_mouth.json` (lip sync dari volume), `public/sfx/*`.
2. `python3 scripts/transcribe.py <voiceover.wav>` -> `src/edukasi_captions.json`. **Koreksi ejaan** (istilah, merek) tanpa mengubah waktu.
3. Susun timeline adegan dari waktu kata (objek `T`, `CAM`, `SINTA_F`/`RINA_F` ekspresi, `FX` kondisi kulit, `SINTA_H`/`RINA_H` tangan, `SFX`) di `src/seri/SeriKusam.tsx`. Ubah panjang total di `SERI_FRAMES` bila voiceover bukan 60 dtk.
4. Panel edukasi ada di `src/seri/Premium.tsx` (MicroSkin, UVSkin, DehydSkin) -- ganti isinya sesuai topik; kartu/label di `src/seri/parts.tsx`; tokoh `src/seri/Toon.tsx`; latar `src/seri/World.tsx`.
5. Preview: `npx remotion still SeriKusam out.png --frame=N --scale=0.4` (satu per satu, **jangan paralel**: render paralel sering gagal). Gabungkan jadi contact sheet dengan PIL.
6. Render final (menit-an, jalankan di background): `npx remotion render SeriKusam out/seri_kusam.mp4 --codec=h264 --crf=18 --audio-bitrate=320k`.

## Struktur naskah yang cocok
Hook (mitos/pertanyaan) -> "SALAH!" -> kuis A/B -> "3 tersangka" (kartu dibalik) -> penjelasan tiap tersangka dengan panel animasi -> fakta mengejutkan -> solusi (checklist produk) -> produk affiliate (keranjang kuning) -> "TAPI INGAT" -> polling penutup.

## Jebakan
- Browser Remotion di container: `remotion.config.ts` sudah memakai chromium bawaan.
- `faster-whisper` + PyAV: decode audio via ffmpeg dulu (sudah di `transcribe.py`).
- Folder `out/`, `public/*.wav`, `public/clips` tidak di-commit (.gitignore).
- Commit/push ke branch `claude/clever-hamilton-orlzo5`.
