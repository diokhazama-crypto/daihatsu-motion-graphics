---
name: cartoon-explainer
description: Buat video pendek 9:16 gaya "cerita kartun 3D + narasi + caption per kata" (tokoh stick-figure kepala bulat yang detail, dunia 3D bertekstur, mobil detail, efek kamera sinematik, potongan cepat, badge angka, punchline). Pakai saat user minta video explainer/cerita kartun seperti itu, mau bikin cerita baru, atau mengubah cerita di stories/*.json.
---

# Cartoon Explainer (kartun 3D bernarasi, 9:16)

Pipeline di repo ini: **cerita JSON → suara TTS Indonesia (dengan waktu per kata) → timeline → render Remotion + three.js**.
Analisis gaya video referensi ada di `reference.md`: baca dulu kalau menulis cerita baru.

## File

| File | Isi |
|---|---|
| `stories/<nama>.json` | **yang diedit**: kalimat narasi + shot (set, kamera, aktor, overlay) |
| `scripts/explainer/build.py` | TTS (edge-tts), sinkron kata, SFX whoosh/pop, musik latar, menulis timeline |
| `src/explainer/Explainer.tsx` | komposisi: kamera + efek, langit, cahaya, post-processing, caption, overlay |
| `src/explainer/characters.tsx` | `Character` (wajah, baju, topi, sepatu, pegangan) + `Gallon` |
| `src/explainer/vehicles.tsx` | `Van`, `Truck`, `Wheel` (ban berputar sesuai jarak tempuh) |
| `src/explainer/houses.tsx` | `House` (tiap seed beda: gaya atap, lantai, material, fasad, perabot), `Fence`, `Motorbike` |
| `src/explainer/world.tsx` | `Tree`, `Bush`, `Pole`+`Wire`, `Lamp`, `Road`, `Cloud`, layout rumah, set `street/alley/field` |
| `src/explainer/materials.ts` | tekstur prosedural (rumput, aspal, paving, plester, genteng, kayu, kain, ban, pelat) + material PBR |
| `src/explainer/toon.tsx` | `P` (part ber-shading + outline kartun), `Flat` (decal/fitur wajah) |
| `src/explainer/timeline.json` | HASIL GENERATE, jangan diedit tangan |

## Standar kualitas (permintaan user, wajib)

- **Detail tinggi**: karakter, latar dan mobil harus kaya detail (kancing, jahitan topi, kusen, teralis, genteng, kabel listrik, spion, gril, pelat...). Jangan bikin objek dari 1–2 kotak polos.
- **Jangan warna flat**: selalu `std()`/`M.*` dari `materials.ts` (PBR + tekstur), bukan warna polos tanpa tekstur. Cat mobil `M.paint`, kaca `M.glass`, krom `M.chrome`.
- **Efek kamera**: tiap shot bergerak; pakai `orbit`, `fovTo`, `roll`, `shake`, `trans` sesuai momen (lihat di bawah).
- **Cahaya secukupnya**: tanpa bloom/kabut berlebihan, DOF mati secara default (hanya `cam.dof` di close-up, kecil). Detail harus tajam.
- **Rumah tidak boleh copas**: pakai `seed` berbeda + lebar/jarak/halaman bervariasi (lihat `STREET_HOUSES`/`ALLEY_HOUSES`). Gaya: `gable|hip|flat|shed|shop`, 1–2 lantai; `yard` (m) mengaktifkan teras/pagar/motor; `sign` untuk papan warung.
- **Ban harus menggelinding**: poros roda = sumbu z, putaran = jarak tempuh / jari-jari (sudah di `Wheel`). Jangan putar roda di sumbu lain (kelihatan "kayak koin").

## Alur kerja

1. **Tulis naskah** dulu (lihat formula di `reference.md`): 8–20 kalimat pendek, 20–60 dtk, hook aneh → ejekan → fakta angka → twist → punchline callback.
2. **Pecah jadi shot**: ganti shot tiap 1,5–2,5 dtk. Satu kalimat boleh punya 1–3 shot; `"w"` = indeks kata tempat shot mulai.
3. **Isi `stories/<nama>.json`** (lihat skema di bawah; contoh lengkap: `stories/galon.json`).
4. `python3 scripts/explainer/build.py stories/<nama>.json`
5. **Cek framing dengan still** (wajib sebelum render penuh), satu per shot:
   ```bash
   python3 -c "import json;t=json.load(open('src/explainer/timeline.json'));print(' '.join(str(s['from']+s['dur']//2) for s in t['shots']))"
   npx remotion still Explainer /tmp/f.png --frame=<F> --gl=angle --scale=0.4
   ```
   Tokoh keluar frame / kamera nembus kepala / pohon menutupi → ubah `cam`, build ulang.
6. **Render**: `npx remotion render Explainer out/<nama>.mp4 --gl=angle --crf=20 --concurrency=4`
   (`--gl=angle` wajib: tanpa GPU, WebGL harus lewat ANGLE.)

Butuh: `npm install`, `pip install edge-tts numpy`, ffmpeg. Di sesi cloud, edge-tts sudah diarahkan ke CA proxy oleh build.py.

## Skema cerita

```jsonc
{
  "voice": "id-ID-ArdiNeural",      // atau id-ID-GadisNeural (cewek)
  "rate": "+12%",                    // narasi referensi cepat & datar
  "palette": ["#ffd23f","#ff5a4e","#5cc8ff","#7be26a"],  // warna kata kunci, bergiliran
  "music": true,
  "presets": { "hero": { "type": "char", "body": "#2f5fa8", "hat": "cap", "hatColor": "#d83a2e" } },
  "lines": [{
    "text": "Dia beli *mobil boks kecil* buat usaha antar galon.",  // *...* = kata kunci berwarna
    "tts": "(opsional) teks yang diucapkan, mis. angka ditulis huruf",
    "shots": [{
      "w": 0,                                  // mulai di kata ke-w kalimat ini
      "set": "street" | "alley" | "field" | "none",
      "sky": ["#5aa9e6", "#cfe9f7"],           // gradasi langit (oranye = sore)
      "punch": true,                           // zoom kecil saat cut (pakai di awal kalimat penting)
      "trans": "cut" | "whip" | "flash" | "zoom",   // transisi MASUK ke shot ini
      "cam": { "from": [x,y,z], "to": [x,y,z], "look": [x,y,z], "lookTo": [x,y,z],
               "fov": 40, "fovTo": 30,       // zoom pelan
               "orbit": 15,                  // derajat mengitari titik look
               "roll": -6,                   // dutch angle (derajat)
               "shake": 0.1,                 // guncangan benturan (meluruh)
               "handheld": 0.02,             // goyang tangan halus (default 0.02, 0 = tripod)
               "dof": true,                  // depth of field fokus di `look` (angka = kuat blur)
               "ease": "inout" | "linear" | "out" },
      "actors": [
        { "use": "hero", "pos": [x,0,z], "rotY": 0, "expr": "happy", "hold": "gallon" },
        { "type": "truck", "pos": [-10,0,-1.3], "to": [6,0,-1.3], "ease": "linear" }
      ],
      "overlays": [
        { "type": "badge", "w": 2, "text": "2X MUATAN", "color": "#e8433a", "x": 50, "y": 24 },
        { "type": "arrow", "w": 3, "x": 50, "y": 44, "rot": 0 },   // rot derajat, 0 = ke bawah
        { "type": "ha" }, { "type": "q" }, { "type": "bigtext", "text": "BRAK!" },
        { "type": "speed" }                                         // garis kecepatan ala anime
      ]
    }]
  }]
}
```

**Aktor `char`**: `outfit` (`overall|shirt|jacket`), `body`, `shirt` (warna lengan/kaos dalam), `logo` (huruf di topi), `glasses`, `hat` (`cap|ranger|bald|hair|none`), `hatColor`, `expr` (`neutral|happy|smug|laugh|shock|sad|angry`),
`expr2` + `exprAt` (ganti ekspresi di tengah shot, 0–1), `walk: true`, `laugh: true` (badan memantul), `hold` (`cup|gallon|paper`), `armUp` 0–1, `scale`.
**Kendaraan**: `van` (depan = +x, 4,4 m, `color`, `label` tulisan samping, `labelColor`, `plate`), `truck` (depan = +x, 9,5 m, `cab`, `bed`, `label`). Roda menggelinding otomatis kalau ada `to`.
**Lain**: `house` (`w,d,seed,style,floors,yard,sign,color`), `tree` (`s,seed,kind: round|pine`), `bush` (`flowers` warna), `gallon`, `sign`, `cloud`, `pole`, `lamp`.
Overlay waktu: `w` (kata ke-w kalimat) atau `at` (detik sejak shot mulai). `x`,`y` dalam % layar.

## Koordinat & kamera (penting, sering salah)

- Satuan meter, y ke atas, tanah y=0. Tokoh tinggi ±2,3 m (kepala di y≈1,9). `rotY: 0` = menghadap +z (ke kamera yang ada di +z).
- `rotY: 1.5708` membuat kendaraan menghadap -z (masuk ke gang). `3.1416` = membelakangi kamera +z.
- Frame 9:16 itu **sempit horizontal**: fov 40 vertikal ≈ 24° horizontal. Supaya objek selebar W meter muat, jarak kamera ≈ 2,4×W.
  Close-up wajah: jarak 3–3,5 m, fov 34–36, `look` y≈1,7. Wide/establishing: jarak 14–17 m.
- Set `street`: jalan sepanjang sumbu x di z=0 (lebar 6). Set `alley`: gang lebar 2,5 m sepanjang -z mulai z≈2, rumah di x=±3,3, jalan raya di z=5,5.
- Setiap shot harus ada gerak kamera kecil (`from`→`to` 1–3 m) atau aktor bergerak: video referensi tidak pernah diam.

## Jebakan teknis (sudah ditangani, jangan dirusak)

- Post-processing dibuat langsung dengan `postprocessing` + `n8ao` di `useMemo` (komponen `Effects`). Jangan pakai wrapper `@react-three/postprocessing`: dia butuh 2 update state React, sehingga frame pertama tiap shot kosong. Jangan pakai timer/rAF + `delayRender` juga, karena timer macet saat render paralel.
- Environment map (PMREM) juga dibuat sinkron, kalau tidak frame pertama lebih gelap.
- Komposer membuat kanvas jadi opak, jadi langit harus di 3D (`SkyDome`), bukan CSS.
- Jangan tambah efek `ToneMapping`: renderer sudah ACES, dan jika ditambah warna jadi pudar dua kali.
- Render 1080×1920 ±1–2 dtk/frame di CPU. Cek framing pakai still `--scale=0.4` dulu.

## Menambah aset baru

Bentuk baru = komponen dari banyak part `P` (pakai `roundedBoxGeometry` untuk bodi membulat, material dari `materials.ts`), taruh di file yang sesuai, lalu daftarkan di `ActorView` (`Explainer.tsx`) dan tipe `Actor`. Set baru = komponen di `world.tsx` + cabang di `SetPiece`. Outline kartun: `outline={0.01–0.04}` pada part besar.
Jangan meniru tokoh, logo atau merek asli: buat versi generik/orisinal.

## Status & lanjut nanti (catatan sesi terakhir)

- Versi terakhir: v3 (rumah bervariasi, cahaya tajam). Still sudah dicek, **video penuh v3 belum pernah selesai dirender**.
- Render di server cloud (CPU saja) lambat: 720p ±19 frame/menit (±30 menit untuk 21 detik), 1080p ±45 menit. Render final di laptop ber-GPU.
- Render 720p (sama dengan video referensi): `--scale=0.6666666666666666` (angka lain seperti `0.6667` membuat ukuran tidak bulat dan render gagal).
- Ide lanjutan: mode preview cepat (AO mati, shadow map 1024), cerita baru (mis. Gran Max di tanjakan), cek ulang framing adegan van masuk gang & "BRAK!".
