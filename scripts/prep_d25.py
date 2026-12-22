"""Potong VO video acuan (bersih, tanpa musik) jadi naskah versi lengkap (tanpa bagian produk bermerek) -> assets/d25_vo.wav + scripts/d25_words.json
python3 scripts/prep_d25.py <video.mp4> <words.json hasil whisper dari video yang sama>"""
import json, subprocess, sys
import numpy as np
SR = 24000
a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", sys.argv[1], "-t", "84", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
W = json.load(open(sys.argv[2]))
def quiet(t, r=0.16):  # titik paling sepi di sekitar t
    h = SR // 200
    c = [(float((a[int((t + d) * SR):int((t + d) * SR) + h * 3] ** 2).mean()), t + d) for d in np.arange(-r, r, 0.005) if t + d > 0]
    return min(c)[1]
SEG = [(0, 9.25), (9.55, 12.02), (13.75, 15.2), (19.1, 23.45), (23.6, 37.9), (40.35, 43.95), (44.12, 59.4), (65.5, 74.95), (75.6, 83.0)]
out, words, off = [], [], 0.0
for s, e in SEG:
    s2 = 0 if s == 0 else quiet(s); e2 = quiet(e)
    x = a[int(s2 * SR):int(e2 * SR)].copy(); n = int(.012 * SR)
    x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    print(round(s2, 2), round(e2, 2), "db tepi", [round(10 * np.log10(float((a[int(q * SR):int(q * SR) + 360] ** 2).mean()) + 1e-10)) for q in (s2, e2)])
    for w in W:
        if s2 - .12 <= w["s"] < e2 - .05:
            words.append({"w": w["w"], "s": round(w["s"] - s2 + off, 3), "e": round(min(w["e"], e2) - s2 + off, 3)})
    out += [x, np.zeros(int(.22 * SR), np.float32)]; off += len(x) / SR + .22
y = np.concatenate(out)
y.astype(np.float32).tofile("/tmp/d25.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "/tmp/d25.f32", "-c:a", "pcm_s16le", "assets/d25_vo.wav"], check=True)
json.dump(words, open("scripts/d25_words.json", "w"), ensure_ascii=False)
print(round(off, 2), " ".join(f"{w['w']}@{w['s']}" for w in words))
i = [w["w"] for w in words].index("Salah!"); t0 = words[i]["s"]
r = [(round(t, 2), round(10 * np.log10(float((y[int(t * SR):int(t * SR) + 480] ** 2).mean()) + 1e-10))) for t in np.arange(t0 - .4, t0 + 1.2, .06)]
print(r)
