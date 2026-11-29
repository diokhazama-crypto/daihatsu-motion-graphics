"""Langkah 1 gaya "Dio roasting": siapkan video voice over baru.

  python3 scripts/dio_prepare.py <video.mp4>

- salin video -> assets/vo_dio/source.mp4
- suara  -> assets/vo_dio/voice.wav
- footage -> public/clips/vo_dio.mp4 (1080x1920, 30 fps, tanpa suara)
- transkrip per kata (faster-whisper) + koreksi ejaan otomatis -> scripts/vo_dio_words.json
- cetak daftar kata bernomor (dipakai untuk mengisi REACTS / CARD / CTA di build_vo_dio.py)
Butuh: ffmpeg, pip install faster-whisper numpy
"""
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# koreksi ejaan yang sering salah dari transkrip
FIX = {
    "aila": "Ayla", "aila!": "Ayla!", "ayla": "Ayla", "sigra": "Sigra", "terios": "Terios", "xenia": "Xenia",
    "rocky": "Rocky", "granmax": "Gran Max", "irid": "irit", "haryan": "harian", "haryan,": "harian,",
    "daihatsu": "Daihatsu",
}
SPLIT = {"karimobil": ["cari", "mobil"], "promoden": ["promo", "dan"]}


def run(cmd):
    subprocess.run(cmd, check=True)


def main(src):
    os.makedirs(os.path.join(ROOT, "assets", "vo_dio"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "public", "clips"), exist_ok=True)
    dst = os.path.join(ROOT, "assets", "vo_dio", "source.mp4")
    if os.path.abspath(src) != dst:
        shutil.copy(src, dst)
    voice = os.path.join(ROOT, "assets", "vo_dio", "voice.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", dst, "-vn", "-ac", "1", "-ar", "44100", voice])
    run(["ffmpeg", "-v", "error", "-y", "-i", dst, "-an", "-vf",
         "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", os.path.join(ROOT, "public", "clips", "vo_dio.mp4")])
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dst],
                               capture_output=True, text=True).stdout)

    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", dst, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    from faster_whisper import WhisperModel
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(a, language="id", word_timestamps=True)
    words = []
    for s in segs:
        for w in s.words:
            t = w.word.strip()
            if not t:
                continue
            key = t.lower()
            core = re.sub(r"[^a-z]", "", key)
            if core in SPLIT:
                p1, p2 = SPLIT[core]
                m = w.start + (w.end - w.start) * len(p1) / (len(p1) + len(p2))
                words += [[round(w.start, 2), round(m, 2), p1], [round(m, 2), round(w.end, 2), p2 + t[len(core):]]]
                continue
            if key in FIX:
                t = FIX[key]
            elif core in FIX:
                t = FIX[core] + t[len(core):]
            words.append([round(w.start, 2), round(w.end, 2), t])
    out = os.path.join(ROOT, "scripts", "vo_dio_words.json")
    open(out, "w").write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False) for x in words) + "\n]\n")
    print(f"durasi video {dur:.2f} dtk, {len(words)} kata -> {out}")
    print(" ".join(f"{i}:{w[2]}" for i, w in enumerate(words)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1])
