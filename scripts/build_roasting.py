"""Video "roasting" Gran Max dengan karakter sales Daihatsu (gaya presenter kartun kanan-bawah).

Naskah  -> suara TTS (edge-tts, id-ID-ArdiNeural) per kalimat + timing per kata
        -> lip-sync (viseme per frame), kedip, SFX
        -> public/roasting/audio.wav + src/roasting.json
Jalankan: python3 scripts/build_roasting.py      (butuh: pip install edge-tts numpy)
Edit naskah di LINES di bawah. Klip latar pakai public/clips/*.mp4 (sama dgn versi lain);
kalau klip belum ada, latar diganti placeholder berlabel.
"""
import asyncio
import hashlib
import json
import os
import re
import ssl
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30
SR = 44100
VOICE = "id-ID-ArdiNeural"
RATE = "+14%"
PITCH = "+4Hz"
CACHE = os.path.join(ROOT, "assets", "tts_cache")
OUTDIR = os.path.join(ROOT, "public", "roasting")

# ---------------------------------------------------------------------------
# NASKAH. Gaya: roasting ngegas, kalimat pendek, sapaan "Bang", lo/gua,
# pembuka = komentar penonton, segmen "Pertama! / Masuk ke kabin! / Sekarang mesin!",
# sisipan heboh (react) = potong ke close-up ekspresi + teks besar + "duar".
# Bedanya: tiap hujatan dibalik jadi pujian (ini akun dealer).
#
# kind: talk (badan + lip-sync) | react (close-up ekspresi, face=0..7)
# face: 0 senyum miring 1 kaget 2 curiga 3 ketawa 4 sombong 5 marah 6 panik 7 mikir
# hl  : kata yang diberi warna kuning
# shot: (klip, detik, label) -> ganti latar mulai kalimat ini
# pose: (versi karakter kode) point | pointUp | explain | open | hip  (kosong = bergiliran)
# ---------------------------------------------------------------------------
LINES = [
    dict(t="Bang! Roasting Gran Max dong!", card=True, pose="pointUp", shot=("pu_silver", 4.8, "GRAN MAX PICK UP")),
    dict(t="Mobil kotak yang katanya cuma buat angkut galon!", card=True, pose="pointUp", hl=["galon"]),
    dict(t="Hahaha!", kind="react", face=3, cap="HAHAHA!"),
    dict(t="Gran Max!", hl=["gran", "max"], shot=("pu_silver", 39.7, "GRAN MAX")),
    dict(t="Mobil yang bentuknya kayak kardus mi instan dikasih roda empat!", hl=["kardus"]),
    dict(t="Nggak ada emblem balap, nggak ada body kit, nggak ada gaya-gayanya sama sekali!",
         shot=("pu_silver", 8.88, "TAMPAK DEPAN")),
    dict(t="Waduh!", kind="react", face=1, cap="WADUH!"),
    dict(t="Tapi tunggu dulu, Bang!", hl=["tunggu"]),
    dict(t="Eh, eh!", kind="react", face=5, cap="EH, EH!"),
    dict(t="Jangan buru-buru ngeremehin.", shot=("pasar", 0.2, "DI PASAR")),
    dict(t="Kotak inilah yang tiap subuh udah nongkrong di pasar, pas mobil keren lo masih tidur di garasi!",
         hl=["subuh", "garasi"]),
    dict(t="Pertama! Baknya.", hl=["pertama"], shot=("pu_silver", 25.48, "BAK")),
    dict(t="Rata, lega, kuat.", hl=["kuat"]),
    dict(t="Mau angkut sayur, galon, semen, sampai kulkas tetangga juga bisa!",
         hl=["kulkas"], shot=("detail", 101.0, "BAK RATA")),
    dict(t="Hajar!", kind="react", face=4, cap="HAJAR!"),
    dict(t="Kedua! Mesin!", hl=["kedua", "mesin"], shot=("pu_silver", 32.67, "MESIN")),
    dict(t="Satu koma lima liter, Dual VVT-i.", cap_words={"satu": "1,5", "koma": "", "lima": "", "liter": "LITER"}),
    dict(t="Dipakai kerja dari pagi sampai malam, nggak rewel, nggak manja!", hl=["rewel", "manja"],
         shot=("spbu", 18.0, "DI JALAN")),
    dict(t="Masuk ke kabin!", hl=["kabin"], shot=("pu_silver", 12.97, "KABIN")),
    dict(t="Jangan ngarep jok kulit sama layar segede TV ya, Bang.", hl=["tv"]),
    dict(t="Masa sih?", kind="react", face=2, cap="MASA SIH?"),
    dict(t="Tapi AC dingin, setir ringan, jok empuk.", hl=["dingin", "ringan", "empuk"],
         shot=("detail", 28.0, "AC & SETIR")),
    dict(t="Sopir betah, bos tenang!", hl=["betah", "tenang"], shot=("detail", 85.0, "JOK")),
    dict(t="Mantap!", kind="react", face=0, cap="MANTAP!"),
    dict(t="Terus soal biaya.", hl=["biaya"], shot=("spbu", 1.0, "BIAYA")),
    dict(t="Servis gampang, suku cadang ada di mana-mana, bengkel mana pun kenal.", hl=["gampang"]),
    dict(t="Ini mobil yang nyari duit, bukan yang ngabisin duit!", hl=["nyari", "ngabisin"],
         shot=("pasar", 4.6, "CARI CUAN")),
    dict(t="Sekarang!", kind="react", face=7, cap="SEKARANG!"),
    dict(t="Coba pikir pake otak!", hl=["otak"], shot=("blindvan", 32.0, "BLIND VAN")),
    dict(t="Lo mau mobil yang dipuji tetangga, atau mobil yang bikin usaha lo jalan terus?",
         hl=["tetangga", "usaha"], shot=("pasar", 10.5, "USAHA JALAN")),
    dict(t="Gran Max emang nggak ganteng.", hl=["ganteng"], shot=("blindvan", 50.8, "GRAN MAX")),
    dict(t="Aduh!", kind="react", face=6, cap="ADUH!"),
    dict(t="Tapi soal kerja, dia nggak pernah bolos!", hl=["bolos"], shot=("pu_silver", 36.27, "SIAP KERJA")),
    dict(t="Lagi ada promo akhir tahun, DP ringan!", hl=["promo", "ringan"], cta=True, pose="pointUp"),
    dict(t="Langsung chat Dio Daihatsu, nomornya ada di layar!", hl=["dio", "daihatsu"], pose="pointUp"),
    dict(t="Comment pendapat kalian!", hl=["comment"], pose="open"),
    dict(t="Follow terus, biar pengetahuan otomotif lo naik level!", hl=["follow", "level!"], follow=True, pose="point"),
]

CARD = {"user": "@pelanggan_setia", "text": "Bang. Roasting Gran Max dong! Mobil kotak yang katanya cuma buat angkut galon wkwk"}
CTA = {"name": "DIO DAIHATSU", "phone": "0822-5699-6949", "promo": "PROMO AKHIR TAHUN · DP RINGAN",
       "handle": "@dio.daihatsu", "fine": "*Syarat & ketentuan berlaku"}
GAP = 0.10       # jeda antar kalimat (detik)
REACT_GAP = 0.30  # jeda sebelum/sesudah sisipan
TAIL = 2.5       # ekor setelah kalimat terakhir


# --------------------------------------------------------------------------- TTS
async def _tts(text, mp3):
    import edge_tts.communicate as c
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca):  # proxy lingkungan cloud
        c.SSL_CTX = ssl.create_default_context(cafile=ca)
    com = c.Communicate(text, VOICE, rate=RATE, pitch=PITCH, boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"s": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    return words


def tts(text):
    os.makedirs(CACHE, exist_ok=True)
    h = hashlib.md5(f"{VOICE}|{RATE}|{PITCH}|{text}".encode()).hexdigest()[:12]
    mp3, js = os.path.join(CACHE, h + ".mp3"), os.path.join(CACHE, h + ".json")
    if not os.path.exists(js):
        words = asyncio.run(_tts(text, mp3))
        json.dump(words, open(js, "w"))
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    return a, json.load(open(js))


def trim(a, words):
    """buang hening di awal/akhir hasil TTS, geser timing kata."""
    env = np.abs(a) > 0.01
    idx = np.nonzero(env)[0]
    if len(idx) == 0:
        return a, words
    s0 = max(0, idx[0] - int(0.02 * SR))
    s1 = min(len(a), idx[-1] + int(0.06 * SR))
    off = s0 / SR
    return a[s0:s1], [dict(w, s=max(0.0, w["s"] - off)) for w in words]


# --------------------------------------------------------------------------- SFX
def sfx_whoosh(dur=0.35):
    n = int(dur * SR)
    rng = np.random.default_rng(1)
    x = rng.standard_normal(n)
    # band-pass naik: rata-rata bergerak dengan panjang menyusut
    out = np.zeros(n)
    acc = 0.0
    for i in range(n):
        k = 0.02 + 0.5 * (i / n) ** 2
        acc += k * (x[i] - acc)
        out[i] = acc
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    out = out * env
    return (out / (np.abs(out).max() + 1e-9) * 0.35).astype(np.float32)


def sfx_boom(dur=0.6):
    t = np.arange(int(dur * SR)) / SR
    f = 90 * np.exp(-t * 5) + 38
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 6)
    click = np.random.default_rng(2).standard_normal(len(t)) * np.exp(-t * 60) * 0.4
    y = np.tanh((x + click) * 1.8)
    return (y * 0.55).astype(np.float32)


def sfx_pop(dur=0.12):
    t = np.arange(int(dur * SR)) / SR
    f = 1200 * np.exp(-t * 30) + 400
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35)
    return (y * 0.3).astype(np.float32)


def sfx_ding(dur=0.9):
    t = np.arange(int(dur * SR)) / SR
    y = (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 5)
    return (y * 0.18).astype(np.float32)


# --------------------------------------------------------------------------- lip-sync
# mulut (talk_N): 0 senyum tutup | 1 sedikit buka | 2 buka sedang | 3 buka lebar (a)
#                 4 bulat (o/u) | 5 nyengir (i/e) | 6 netral tutup
VOW = {"a": 3, "e": 2, "i": 5, "o": 4, "u": 4}
CLOSERS = set("mbpf")


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    parts = re.findall(r"[^aiueo]*[aiueo]+", w)
    if not parts:
        return [(False, 2)]
    out = []
    for p in parts:
        v = re.findall(r"[aiueo]", p)[0]
        out.append((bool(p) and p[0] in CLOSERS, VOW[v]))
    return out


def visemes(n_frames, spans, env):
    """spans: list (t0, dur, word) dalam detik absolut. env: rms per frame (0..1)."""
    mouth = [0] * n_frames
    for t0, d, w in spans:
        syl = syllables(w)
        f0, f1 = int(round(t0 * FPS)), int(round((t0 + d) * FPS))
        f1 = max(f1, f0 + 2)
        L = f1 - f0
        for f in range(f0, min(f1, n_frames)):
            ph = (f - f0) / L * len(syl)
            k = min(int(ph), len(syl) - 1)
            closer, v = syl[k]
            frac = ph - k
            if frac < 0.3:
                m = 6 if closer else 1
            else:
                m = v
            e = env[f]
            if e < 0.06:
                m = 0 if m != 6 else 6
            elif e < 0.2 and m == 3:
                m = 2
            mouth[f] = m
    # tahan minimal 2 frame supaya tidak "kedut"
    for f in range(1, n_frames - 1):
        if mouth[f] != mouth[f - 1] and mouth[f] != mouth[f + 1]:
            mouth[f] = mouth[f - 1]
    return mouth


def blinks(n_frames, busy):
    rng = np.random.default_rng(7)
    out = [0] * n_frames
    f = int(1.5 * FPS)
    while f < n_frames - 5:
        if not busy[f]:
            for k in range(4):
                out[f + k] = 1
        f += int(rng.uniform(2.2, 4.6) * FPS)
    return out


# --------------------------------------------------------------------------- build
def build():
    os.makedirs(OUTDIR, exist_ok=True)
    whoosh, boom, pop, ding = sfx_whoosh(), sfx_boom(), sfx_pop(), sfx_ding()
    pieces, lines, words, sfx = [], [], [], []
    t = 0.35
    prev_react = False
    for i, L in enumerate(LINES):
        kind = L.get("kind", "talk")
        a, ws = trim(*tts(L["t"]))
        if kind == "react" or prev_react:
            t += REACT_GAP - GAP
        start = t
        pieces.append((start, a))
        dur = len(a) / SR
        f0 = int(round(start * FPS))
        lines.append({"f": f0, "d": int(round(dur * FPS)) + 1, "kind": kind, "face": L.get("face", -1),
                      "text": L["t"], "i": i, "pose": L.get("pose")})
        hl = [h.lower() for h in L.get("hl", [])]
        cw = L.get("cap_words", {})
        for j, w in enumerate(ws):
            raw = w["w"]
            cap = cw.get(raw.lower(), raw)
            ws_end = ws[j + 1]["s"] if j + 1 < len(ws) else dur
            words.append({"f": int(round((start + w["s"]) * FPS)),
                          "e": int(round((start + ws_end) * FPS)),
                          "s": start + w["s"], "d": w["d"], "w": raw,
                          "cap": cap.upper(), "hl": raw.lower().strip("!?,.") in [h.strip("!?,.") for h in hl],
                          "react": kind == "react"})
        if kind == "react":
            lines[-1]["cap"] = L.get("cap", L["t"].upper())
            sfx.append((start - 0.18, whoosh))
            sfx.append((start, boom))
        if L.get("card") and i == 0:
            sfx.append((start - 0.2, pop))
        if L.get("shot"):
            sfx.append((start - 0.12, whoosh * 0.5))
        if L.get("follow"):
            sfx.append((start + dur - 0.3, ding))
        t = start + dur + GAP
        prev_react = kind == "react"
    total = t + TAIL
    n = int(total * SR)
    voice = np.zeros(n, np.float32)
    for s, a in pieces:
        k = int(s * SR)
        voice[k:k + len(a)] += a[: n - k]
    fx = np.zeros(n, np.float32)
    for s, a in sfx:
        k = max(0, int(s * SR))
        fx[k:k + len(a)] += a[: n - k]

    # envelope per frame untuk lip-sync (hanya suara)
    nf = int(np.ceil(total * FPS))
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(nf)])
    env = np.clip(env / (np.percentile(env[env > 1e-4], 95) + 1e-9), 0, 1)

    # normalisasi & mix
    voice *= 0.89 / (np.abs(voice).max() + 1e-9)
    mix = voice + fx
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    st = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    import wave
    with wave.open(os.path.join(OUTDIR, "audio.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(st.tobytes())

    talk_spans = [(w["s"], w["d"], w["w"]) for w in words if not w["react"]]
    mouth = visemes(nf, talk_spans, env)
    react_frames = [0] * nf
    for ln in lines:
        if ln["kind"] == "react":
            for f in range(max(0, ln["f"] - 3), min(nf, ln["f"] + ln["d"] + 14)):
                react_frames[f] = 1
    bl = blinks(nf, react_frames)
    # kode per frame: '0'-'6' mulut, 'a'-'g' mulut + mata tertutup
    code = "".join(chr(ord("a") + m) if b else str(m) for m, b in zip(mouth, bl))

    shots = []
    for L, ln in zip(LINES, lines):
        if L.get("shot"):
            clip, sec, label = L["shot"]
            shots.append({"f": 0 if not shots else ln["f"], "clip": clip, "t": sec, "label": label})
    for k, s in enumerate(shots):
        s["d"] = (shots[k + 1]["f"] if k + 1 < len(shots) else nf) - s["f"]

    card_lines = [ln for L, ln in zip(LINES, lines) if L.get("card")]
    cta_line = next(ln for L, ln in zip(LINES, lines) if L.get("cta"))
    follow_line = next(ln for L, ln in zip(LINES, lines) if L.get("follow"))
    clips_dir = os.path.join(ROOT, "public", "clips")
    has_clips = all(os.path.exists(os.path.join(clips_dir, s["clip"] + ".mp4")) for s in shots)
    out = {
        "fps": FPS, "durationInFrames": nf, "audio": "roasting/audio.wav",
        "music": "music.wav" if os.path.exists(os.path.join(ROOT, "public", "music.wav")) else None,
        "hasClips": has_clips,
        "mouth": code,
        "words": [{k: w[k] for k in ("f", "e", "cap", "hl", "react")} for w in words if w["cap"]],
        "lines": lines, "shots": shots,
        "card": {**CARD, "f": card_lines[0]["f"], "e": card_lines[-1]["f"] + card_lines[-1]["d"]},
        "cta": {**CTA, "f": cta_line["f"], "follow": follow_line["f"]},
    }
    json.dump(out, open(os.path.join(ROOT, "src", "roasting.json"), "w"), indent=1, ensure_ascii=False)
    print(f"durasi {total:.1f} dtk, {nf} frame, klip tersedia: {has_clips}")


if __name__ == "__main__":
    build()
