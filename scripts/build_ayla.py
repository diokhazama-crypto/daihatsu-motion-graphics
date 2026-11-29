"""Video Ayla "jangan beli Ayla!" pakai REKAMAN SUARA SENDIRI (bukan TTS).

assets/ayla/voice.wav      rekaman suara
scripts/ayla_words.json    timing per kata [mulai, selesai, kata] (hasil transkrip, sudah dikoreksi;
                           ubah teks kata di sini kalau ejaan teks layar mau diganti)
-> public/ayla/audio.wav + src/ayla.json  (komposisi DioAyla)
Jalankan: python3 scripts/build_ayla.py
"""
import json
import os
import re
import subprocess
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_roasting as br  # noqa: E402  (pakai ulang lip-sync, kedip, SFX)

ROOT = br.ROOT
FPS, SR = br.FPS, br.SR
VOICE = os.path.join(ROOT, "assets", "ayla", "voice.wav")
WORDS = os.path.join(ROOT, "scripts", "ayla_words.json")
OUTDIR = os.path.join(ROOT, "public", "ayla")
LEAD = 0.4  # detik hening di awal (karakter masuk)
TAIL = 2.2

# reaksi close-up: (indeks kata awal, indeks kata akhir, ekspresi 0..7, teks besar)
# 0 senyum miring 1 kaget 2 curiga 3 ketawa 4 sombong 5 marah 6 panik 7 mikir
REACTS = [
    (0, 0, 5, "WOI!"),
    (4, 4, 1, "SERIUS!"),
    (17, 18, 1, "IRIT BANGET!"),
    (26, 26, 3, "YESSS!"),
    (54, 54, 2, "JULIT!"),
]
HL = {"ayla", "ayla!", "spbu", "irit", "kecil", "gampang", "murah", "sporty", "duit", "ramah", "kantong",
      "julit", "penasaran", "ketik", "komentar"}
# ganti latar mulai kata ke-N: (indeks kata, klip, detik, label). Klip Ayla belum ada -> placeholder.
SHOTS = [
    (0, "ayla_depan", 0.0, "AYLA"),
    (6, "spbu", 1.0, "SPBU"),
    (16, "ayla_dashboard", 0.0, "IRIT"),
    (19, "ayla_samping", 0.0, "BODI KECIL"),
    (21, "ayla_parkir", 0.0, "PARKIR"),
    (27, "ayla_depan", 4.0, "TAMPANG SPORTY"),
    (33, "ayla_rumah", 0.0, "TETANGGA"),
    (45, "ayla_belakang", 0.0, "AYLA"),
]
CARD = {"user": "@calon_pembeli", "text": "Bang, Ayla bagus nggak? Rencana mau ambil nih", "until_word": 5}
CTA = {"name": "DIO DAIHATSU", "phone": "0822-5699-6949", "promo": "CICILAN RAMAH DI KANTONG",
       "handle": "@dio.daihatsu", "fine": "*Syarat & ketentuan berlaku", "comment": "AYLA",
       "start_word": 55, "comment_word": 59}


def load_voice():
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", VOICE, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768


def build():
    os.makedirs(OUTDIR, exist_ok=True)
    raw = json.load(open(WORDS))
    words = [{"s": s + LEAD, "e": e + LEAD, "w": w} for s, e, w in raw]
    a = load_voice()
    total = LEAD + len(a) / SR + TAIL
    n = int(total * SR)
    voice = np.zeros(n, np.float32)
    k0 = int(LEAD * SR)
    voice[k0:k0 + len(a)] = a
    nf = int(np.ceil(total * FPS))

    react_idx = {}
    for i0, i1, face, cap in REACTS:
        for i in range(i0, i1 + 1):
            react_idx[i] = (i0, i1, face, cap)

    # SFX: whoosh+duar di tiap reaksi, whoosh kecil di tiap ganti latar, pop untuk kartu komentar
    whoosh, boom, pop, ding = br.sfx_whoosh(), br.sfx_boom(), br.sfx_pop(), br.sfx_ding()
    sfx = [(LEAD - 0.15, pop)]
    for i0, i1, face, cap in REACTS:
        sfx += [(words[i0]["s"] - 0.18, whoosh * 0.8), (words[i0]["s"], boom * 0.7)]
    for i, *_ in SHOTS[1:]:
        sfx.append((words[i]["s"] - 0.12, whoosh * 0.45))
    sfx.append((words[CTA["comment_word"]]["s"] + 0.9, ding))
    fx = np.zeros(n, np.float32)
    for s, x in sfx:
        k = max(0, int(s * SR))
        fx[k:k + len(x)] += x[: n - k]

    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nf)])
    env = np.clip(env / (np.percentile(env[env > 1e-4], 95) + 1e-9), 0, 1)

    peak = np.abs(voice).max() + 1e-9
    mix = voice * (0.9 / peak) + fx
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(OUTDIR, "audio.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(st.tobytes())

    # lip-sync dari rekaman (kata reaksi tidak dihitung: wajah close-up statis)
    spans = [(w["s"], w["e"] - w["s"], w["w"]) for i, w in enumerate(words) if i not in react_idx]
    mouth = br.visemes(nf, spans, env)
    busy = [0] * nf
    lines = []
    for i0, i1, face, cap in REACTS:
        f0 = int(round(words[i0]["s"] * FPS))
        d = max(int(round((words[i1]["e"] - words[i0]["s"]) * FPS)), 14)
        lines.append({"f": f0, "d": d, "kind": "react", "face": face, "text": cap, "i": i0, "cap": cap})
        for f in range(max(0, f0 - 3), min(nf, f0 + d + 14)):
            busy[f] = 1
    bl = br.blinks(nf, busy)
    code = "".join(chr(ord("a") + m) if b else str(m) for m, b in zip(mouth, bl))

    # "kalimat" (untuk ganti condong badan): dipecah di tanda baca akhir
    start = None
    for i, w in enumerate(words):
        if i in react_idx:
            start = None
            continue
        if start is None:
            start = i
        if re.search(r"[!.?]$", w["w"]) or i == len(words) - 1:
            f0 = int(round(words[start]["s"] * FPS))
            lines.append({"f": f0, "d": int(round((w["e"] - words[start]["s"]) * FPS)), "kind": "talk", "face": -1,
                          "text": " ".join(x["w"] for x in words[start:i + 1]), "i": len(lines)})
            start = None
    lines.sort(key=lambda l: l["f"])

    out_words = []
    for i, w in enumerate(words):
        nxt = words[i + 1]["s"] if i + 1 < len(words) else w["e"] + 0.3
        out_words.append({"f": int(round(w["s"] * FPS)), "e": int(round(min(nxt, w["e"] + 0.25) * FPS)),
                          "cap": re.sub(r"[,.]$", "", w["w"]).upper(),
                          "hl": re.sub(r"[^a-z]", "", w["w"].lower()) in {re.sub(r"[^a-z]", "", h) for h in HL},
                          "react": i in react_idx})

    shots = []
    for k, (i, clip, sec, label) in enumerate(SHOTS):
        f0 = 0 if k == 0 else int(round(words[i]["s"] * FPS))
        shots.append({"f": f0, "clip": clip, "t": sec, "label": label})
    for k, s in enumerate(shots):
        s["d"] = (shots[k + 1]["f"] if k + 1 < len(shots) else nf) - s["f"]
    clips_dir = os.path.join(ROOT, "public", "clips")
    has_clips = all(os.path.exists(os.path.join(clips_dir, s["clip"] + ".mp4")) for s in shots)

    card = {k: v for k, v in CARD.items() if k != "until_word"}
    card.update(f=int(round(LEAD * FPS)), e=int(round(words[CARD["until_word"]]["e"] * FPS)))
    cta = {k: v for k, v in CTA.items() if not k.endswith("_word")}
    cta.update(f=int(round(words[CTA["start_word"]]["s"] * FPS)), follow=int(round(words[CTA["comment_word"]]["s"] * FPS)))

    out = {"fps": FPS, "durationInFrames": nf, "audio": "ayla/audio.wav", "music": None, "hasClips": has_clips,
           "mouth": code, "words": out_words, "lines": lines, "shots": shots, "card": card, "cta": cta}
    json.dump(out, open(os.path.join(ROOT, "src", "ayla.json"), "w"), indent=1, ensure_ascii=False)
    print(f"durasi {total:.1f} dtk, {nf} frame, klip tersedia: {has_clips}")


if __name__ == "__main__":
    build()
