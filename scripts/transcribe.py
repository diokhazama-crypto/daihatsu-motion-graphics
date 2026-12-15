"""Transkrip voiceover -> src/edukasi_captions.json (subtitle per kata, dipecah jadi potongan pendek).

  pip install faster-whisper
  python3 scripts/transcribe.py <voiceover.wav> [bahasa=id]

Catatan: Whisper sering salah di istilah (mis. "pigmentasi", nama produk). SELALU baca hasilnya dan
koreksi kata-katanya di src/edukasi_captions.json (jangan ubah angka waktunya).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
wav = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "id"

# decode lewat ffmpeg (faster-whisper + PyAV lama kadang gagal membuka wav langsung)
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], check=True, capture_output=True).stdout
audio = np.frombuffer(raw, dtype=np.float32)
segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(audio, language=lang, word_timestamps=True, beam_size=5)
words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]

chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    txt = " ".join(x["w"] for x in cur)
    if w["w"][-1] in ".,!?" or len(cur) >= 4 or len(txt) >= 19 or (nxt and nxt["s"] - w["e"] > 0.35) or not nxt:
        chunks.append({"s": cur[0]["s"], "e": cur[-1]["e"], "words": cur})
        cur = []
(ROOT / "src" / "edukasi_captions.json").write_text(json.dumps({"chunks": chunks}, ensure_ascii=False))
for c in chunks:
    print(c["s"], " ".join(x["w"] for x in c["words"]))
