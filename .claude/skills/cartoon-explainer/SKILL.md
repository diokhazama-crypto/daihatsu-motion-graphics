---
name: cartoon-explainer
description: Buat video pendek 9:16 gaya "cerita kartun 3D + narasi + caption per kata" (tokoh stick-figure kepala bulat, dunia low-poly cel-shaded, potongan cepat, badge angka, punchline). Pakai saat user minta video explainer/cerita kartun seperti itu, mau bikin cerita baru, atau mengubah cerita di stories/*.json.
---

# Cartoon Explainer (kartun 3D bernarasi, 9:16)

Pipeline di repo ini: **cerita JSON → suara TTS Indonesia (dengan waktu per kata) → timeline → render Remotion + three.js**.
Analisis gaya video referensi ada di `reference.md`: baca dulu kalau menulis cerita baru.

## File

| File | Isi |
|---|---|
| `stories/<nama>.json` | **yang diedit**: kalimat narasi + shot (set, kamera, aktor, overlay) |
| `scripts/explainer/build.py` | TTS (edge-tts), sinkron kata, SFX whoosh/pop, musik latar, menulis timeline |
| `src/explainer/Explainer.tsx` | komposisi: shot 3D, kamera, caption, badge/panah/HA HA |
| `src/explainer/actors.tsx` | tokoh (`Character`), `Van`, `Truck`, `House`, `Tree`, `Gallon`, `Sign`, `Road`, `Cloud` |
| `src/explainer/toon.tsx` | material toon 3 tingkat + outline hitam (inverted hull) |
| `src/explainer/timeline.json` | HASIL GENERATE, jangan diedit tangan |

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
      "cam": { "from": [x,y,z], "to": [x,y,z], "look": [x,y,z], "lookTo": [x,y,z], "fov": 40, "shake": 0.05 },
      "actors": [
        { "use": "hero", "pos": [x,0,z], "rotY": 0, "expr": "happy", "hold": "gallon" },
        { "type": "truck", "pos": [-10,0,-1.3], "to": [6,0,-1.3], "ease": "linear" }
      ],
      "overlays": [
        { "type": "badge", "w": 2, "text": "2X MUATAN", "color": "#e8433a", "x": 50, "y": 24 },
        { "type": "arrow", "w": 3, "x": 50, "y": 44, "rot": 0 },   // rot derajat, 0 = ke bawah
        { "type": "ha" }, { "type": "q" }, { "type": "bigtext", "text": "BRAK!" }
      ]
    }]
  }]
}
```

**Aktor `char`**: `body`, `hat` (`cap|ranger|bald|hair|none`), `hatColor`, `expr` (`neutral|happy|smug|laugh|shock|sad|angry`),
`expr2` + `exprAt` (ganti ekspresi di tengah shot, 0–1), `walk: true`, `laugh: true` (badan memantul), `hold` (`cup|gallon|paper`), `armUp` 0–1, `scale`.
**Kendaraan**: `van` (depan = +x, panjang 4,2 m), `truck` (depan = +x, 9 m, `cab`, `bed`). Roda berputar otomatis kalau ada `to`.
**Lain**: `house` (`w,d,h,color`), `tree` (`s`), `gallon`, `sign`, `cloud`.
Overlay waktu: `w` (kata ke-w kalimat) atau `at` (detik sejak shot mulai). `x`,`y` dalam % layar.

## Koordinat & kamera (penting, sering salah)

- Satuan meter, y ke atas, tanah y=0. Tokoh tinggi ±2,3 m (kepala di y≈1,9). `rotY: 0` = menghadap +z (ke kamera yang ada di +z).
- `rotY: 1.5708` membuat kendaraan menghadap -z (masuk ke gang). `3.1416` = membelakangi kamera +z.
- Frame 9:16 itu **sempit horizontal**: fov 40 vertikal ≈ 24° horizontal. Supaya objek selebar W meter muat, jarak kamera ≈ 2,4×W.
  Close-up wajah: jarak 3–3,5 m, fov 34–36, `look` y≈1,7. Wide/establishing: jarak 14–17 m.
- Set `street`: jalan sepanjang sumbu x di z=0 (lebar 6). Set `alley`: gang lebar 2,5 m sepanjang -z mulai z≈2, rumah di x=±3,3, jalan raya di z=5,5.
- Setiap shot harus ada gerak kamera kecil (`from`→`to` 1–3 m) atau aktor bergerak: video referensi tidak pernah diam.

## Menambah aset baru

Bentuk baru = komponen di `actors.tsx` dari primitif (`T` dengan box/sphere/cylinder/cone + `color`), lalu daftarkan di `ActorView` (`Explainer.tsx`) dan tipe `Actor`. Set baru = cabang di `SetPiece`. Tetap pakai `T` agar dapat toon + outline.
Jangan meniru tokoh, logo atau merek asli: buat versi generik/orisinal.
