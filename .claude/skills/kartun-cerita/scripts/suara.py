#!/usr/bin/env python3
"""cerita.json -> <kerja>/timeline.json + audio.wav (suara tokoh, subtitle, gerak mulut, efek, musik).

Pakai: python3 suara.py cerita.json folder_kerja
Rekaman sendiri: taruh folder_kerja/rekaman/01.wav (nomor adegan, wav/mp3/m4a) -> menggantikan suara mesin.
"""
import json, os, re, subprocess, sys, hashlib, wave, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
SR = 44100
CACHE = Path(os.environ.get("KARTUN_CACHE", Path.home() / ".cache/kartun-cerita"))
MODEL = CACHE / "vits-piper-id_ID-news_tts-medium/id_ID-news_tts-medium.onnx"
_v = None

def ucapan(t):
    """Rapikan teks subtitle supaya dibaca benar oleh mesin suara."""
    t = t.replace("*", "")
    t = re.sub(r"Rp\s?([\d.,]+)(\s?(?:ribu|juta|miliar|rb|jt))?", lambda m: m[1].rstrip(".,") + (m[2] or "") + " rupiah" + m[1][len(m[1].rstrip(".,")):], t)
    t = re.sub(r"(?<=\d)\.(?=\d{3})", "", t)
    for a, b in {"jt": "juta", "rb": "ribu", "RT": "er te", "RW": "er we", "WA": "we a", "HP": "ha pe", "DP": "de pe", "nggak": "enggak"}.items():
        t = re.sub(rf"\b{a}\b", b, t)
    t = re.sub(r"(\d)(juta|ribu)", r"\1 \2", t).replace("%", " persen")
    return re.sub(r"\.{2,}|…", ",", t)

def baca(path, af="anull"):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()

def pangkas(x):
    e = np.convolve(np.abs(x), np.ones(441) / 441, "same"); i = np.where(e > .012)[0]
    return x[max(0, i[0] - 900): i[-1] + 2600] if len(i) else x

def bicara(teks, s, kerja):
    global _v
    teks = ucapan(teks); nada, cepat = s.get("nada", 1.0), s.get("cepat", 1.0)
    f = kerja / "tts" / (hashlib.md5(f"{teks}|{nada}|{cepat}".encode()).hexdigest()[:12] + ".wav")
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        if _v is None:
            try: from piper_tts import PiperVoice
            except ImportError: from piper import PiperVoice
            _v = PiperVoice.load(str(MODEL))
        try: from piper_tts import SynthesisConfig
        except ImportError: from piper import SynthesisConfig
        tmp = f.with_suffix(".tmp")
        with wave.open(str(tmp), "wb") as w: _v.synthesize_wav(teks, w, syn_config=SynthesisConfig(length_scale=1 / cepat, noise_scale=.7))
        tmp.rename(f)
    # nada digeser bersama formannya: tokoh kecil/besar terdengar beda orang, bukan cuma beda nada
    return baca(f, f"rubberband=pitch={nada}:formant=shifted" if nada != 1 else "anull")

def potong_sub(teks, dur):
    """Bagi kalimat jadi potongan 2-5 kata; waktu dibagi menurut jumlah huruf + jeda tanda baca."""
    kata, h = [], False
    for w in teks.split():
        if w.startswith("*"): h = True
        kata.append({"t": w.replace("*", ""), "h": h})
        if re.search(r"\*\W*$", w): h = False
    grup, g = [], []
    for i, k in enumerate(kata):
        # jangan memutus di tengah kata kuning (mis. "15 | juta")
        nyambung = k["h"] and i + 1 < len(kata) and kata[i + 1]["h"] and not re.search(r"[.,!?…]$", k["t"])
        g.append(k); n = sum(len(x["t"]) + 1 for x in g); sisa = len(kata) - i - 1
        if re.search(r"[.,!?…:]$", k["t"]) and (n > 7 or sisa == 0) or (n >= 19 and sisa != 1) or len(g) >= 5:
            if nyambung: continue
            grup.append(g); g = []
    if g: grup.append(g)
    b = [sum(len(k["t"]) + 1 for k in g) + (4 if re.search(r"[.,!?…]$", g[-1]["t"]) else 0) + 4 * sum(k["t"][:1].isdigit() for k in g) for g in grup]
    t, out = 0, []
    for g, w in zip(grup, b):
        d = dur * w / sum(b); out.append({"dari": round(t, 3), "sampai": round(t + d, 3), "kata": g}); t += d
    if out: out[0]["dari"] = 0; out[-1]["sampai"] = 99
    return out

# ---------- efek suara & musik (dibuat sendiri, bebas hak cipta) ----------
rs = np.random.default_rng(1)
def T(d): return np.arange(int(d * SR)) / SR
def nada_(f, d, tau, h=(1, .4, .15)): t = T(d); return sum(a * np.sin(2 * np.pi * f * (i + 1) * t) for i, a in enumerate(h)) * np.exp(-t / tau) * np.minimum(1, t / .003)
def halus(x, n): return np.convolve(x, np.ones(n) / n, "same")
def sfx(n):
    if n == "pop": t = T(.12); return np.sin(2 * np.pi * (380 * t + 2600 * t ** 2)) * np.exp(-t / .035) * .5
    if n == "whoosh": t = T(.38); return halus(rs.normal(size=len(t)), 14) * np.sin(np.pi * t / .38) ** 2 * .75
    if n == "ding": return nada_(1318, .9, .25) * .3 + np.pad(nada_(1976, .8, .25), (int(.1 * SR), 0))[:int(.9 * SR)] * .3
    if n == "kaching": L = int(.9 * SR); return sum(np.pad(nada_(f, .7, .16, (1, .6, .5, .3)), (int(d * SR), L))[:L] * .2 for f, d in ((2093, 0), (2637, .09), (3136, .09)))
    if n == "dramatis": t = T(1.6); return (np.sin(2 * np.pi * (70 * t + 40 * np.exp(-t * 9) / -9)) * np.exp(-t / .5) + halus(rs.normal(size=len(t)), 40) * np.exp(-t / .12) * 1.5) * .8
    if n == "tegang": t = T(1.5); return sum(np.sign(np.sin(2 * np.pi * f * t)) * .07 for f in (110, 116.5, 164.8)) * np.minimum(1, t / .05) * np.exp(-t / .7)
    if n == "boing": t = T(.5); return np.sin(2 * np.pi * (220 * t + 14 * np.sin(2 * np.pi * 9 * t) / 9)) * np.exp(-t / .16) * .5
    if n == "sedih": x = np.zeros(int(1.7 * SR)); return sum(np.pad(nada_(f, .5, .3, (1, .6, .5, .3)), (int(i * .32 * SR), len(x)))[:len(x)] * .22 for i, f in enumerate((392, 370, 349, 330)))
    if n == "ngorok": t = T(1.3); return halus(rs.normal(size=len(t)), 60) * (np.sin(2 * np.pi * 27 * t) > 0) * np.sin(np.pi * t / 1.3) ** 2 * 1.6
    if n == "notif": return np.concatenate([nada_(1047, .12, .08), nada_(1568, .5, .15)]) * .4
    if n == "sorak": t = T(1.5); return halus(rs.normal(size=len(t)), 9) * (1 + .4 * np.sin(2 * np.pi * 6 * t)) * np.sin(np.pi * t / 1.5) * .5
    if n == "klakson": t = T(.45); return sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (392, 494)) * .1 * np.minimum(1, (.45 - t) / .03)
    raise SystemExit(f'Efek suara "{n}" tidak dikenal')

def musik(total, suasana, bpm=112):
    n = int(total * SR); x = np.zeros(n + SR * 2); b = 60 / bpm
    prog = {"lucu": [(48, 0), (53, 0), (55, 0), (48, 0)], "tegang": [(45, 1), (45, 1), (41, 0), (40, 0)]}[suasana]
    def put(at, s, v): i = int(at * SR); s = s[:len(x) - i]; x[i:i + len(s)] += s * v
    f = lambda m: 440 * 2 ** ((m - 69) / 12); pl = {}
    def P(m, tau): return pl.setdefault((m, tau), nada_(f(m), .6, tau, (1, .5, .25, .12)))
    hat = halus(rs.normal(size=int(.05 * SR)), 3) * np.exp(-T(.05) / .012); mel = [0, 7, 4, 7, 12, 7, 4, 2]
    bar = 0
    while bar * 4 * b < total:
        r, mn = prog[bar % 4]
        for k in range(4):
            at = (bar * 4 + k) * b; put(at, P(r - (5 if k == 2 else 0) - (12 if r > 50 else 0), .16), .5 if k % 2 == 0 else 0)
            if k % 2:
                for s in (0, 3 if mn else 4, 7): put(at, P(r + 12 + s, .07), .16)
            put(at + b / 2, hat, .1)
        for k in range(8):
            if (bar + k * 3) % 5 != 0: s = mel[(k + bar * 3) % 8]; put((bar * 4 + k * .5) * b, P(r + 24 + (3 if mn and s == 4 else s), .1), .13)
        bar += 1
    return x[:n]

def main():
    src, kerja = Path(sys.argv[1]), Path(sys.argv[2]); kerja.mkdir(parents=True, exist_ok=True)
    D = json.loads(src.read_text()); fps = D.setdefault("fps", 24); D.setdefault("lebar", 1080); D.setdefault("tinggi", 1920)
    for k, v in D["tokoh"].items():  # "dio": "dio" -> assets/tokoh/dio.json
        if isinstance(v, str):
            p = Path(__file__).parent.parent / "assets/tokoh" / f"{v}.json"
            if not p.exists(): raise SystemExit(f'Tokoh siap pakai "{v}" tidak ada di {p.parent}')
            D["tokoh"][k] = json.loads(p.read_text())
    suara = {"narator": D.get("narator", {"nada": 1.0, "cepat": 1.12})}
    suara |= {k: v.get("suara", {}) for k, v in D["tokoh"].items()}; suara["warga"] = {"nada": 1.12, "cepat": 1.1}
    t, vo, fx = 0.0, [], []
    for i, a in enumerate(D["adegan"]):
        x = np.zeros(0, np.float32); a.setdefault("oleh", "narator")
        if a["oleh"] not in suara: raise SystemExit(f'Adegan {i+1}: "oleh": "{a["oleh"]}" tidak ada di daftar tokoh')
        if a.get("teks"):
            rek = [p for e in ("wav", "mp3", "m4a") if (p := kerja / "rekaman" / f"{i+1:02d}.{e}").exists()]
            x = pangkas(baca(rek[0]) if rek else bicara(a.get("ucap") or a["teks"], suara[a["oleh"]], kerja))
            e = np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) if np.any(np.abs(x) > .02) else 1; x = np.tanh(x * .16 / e * 1.1)
            a["sub"] = [] if a.get("sub") is False else potong_sub(a["teks"], len(x) / SR)
        d = max(len(x) / SR + a.get("jeda", .12), a.get("minimal", .7)); d = round(d * fps) / fps
        a["mulai"], a["durasi"] = round(t, 4), round(d, 4); vo.append((t, x))
        for s in [a["bunyi"]] if isinstance(a.get("bunyi"), str) else a.get("bunyi", []):
            n, _, at = s.partition("@"); fx.append((t + float(at or 0), sfx(n)))
        t += d
    N = int(t * SR); V = np.zeros(N + SR * 3); F = np.zeros(N + SR * 3)
    for at, x in vo: i = int(at * SR); V[i:i + len(x)] += x
    for at, x in fx: i = int(at * SR); x = x[:len(F) - i]; F[i:i + len(x)] += x
    V, F = V[:N], F[:N]; hop = SR // fps
    env = np.array([np.sqrt(np.mean(V[k * SR // fps: k * SR // fps + hop] ** 2)) if k * SR // fps < N else 0 for k in range(round(t * fps))])
    D["mulut"] = [round(float(min(1, max(0, e - .03) / .17)), 3) for e in env]; D["total"] = round(t, 4)
    m = D.get("musik", "lucu"); M = np.zeros(N)
    if m in ("lucu", "tegang"): M = musik(t, m)[:N]
    elif m: y = baca(src.parent / m); M = np.tile(y, N // len(y) + 1)[:N]; M = M / (np.abs(M).max() + 1e-6) * .6
    duck = 1 - .5 * np.interp(np.arange(N), np.arange(len(env)) * hop, np.minimum(1, halus(env, 7) / .06))  # musik mengalah saat ada suara
    fade = np.minimum(1, (N - np.arange(N)) / (SR * .6)); mix = V + F * .5 + M * D.get("volumeMusik", .3) * duck * fade
    mix = np.tanh(mix * 1.15) * .92
    with wave.open(str(kerja / "audio.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype("<i2").tobytes())
    (kerja / "timeline.json").write_text(json.dumps(D, ensure_ascii=False))
    print(f"{len(D['adegan'])} adegan, {t:.1f} detik, {round(t*fps)} frame")
    for i, a in enumerate(D["adegan"]): print(f"  {i+1:02d} {a['mulai']:6.2f}s +{a['durasi']:.2f}  {a['oleh']}: {a.get('teks','')}")
main()
