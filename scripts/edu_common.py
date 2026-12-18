"""Pembantu bersama untuk video edukasi body care (alur jerawat): rapatkan jeda VO, remap waktu kata, caption karaoke."""
import json
import os
import re
import subprocess

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 24000
BREAK_WORDS = {"terus", "satu", "dua", "dan", "solusinya", "kalau", "kalo", "kamu", "hasilnya", "ada"}


def load_words(name, fix, merge_dash=True):
    raw = json.load(open(os.path.join(ROOT, "scripts", f"{name}_words.json")))
    words = []
    for w in raw:
        if merge_dash and w["w"].startswith("-") and words:
            words[-1]["w"] += w["w"]
            words[-1]["e"] = w["e"]
        else:
            words.append(dict(w))
    out = []
    for w in words:
        t = fix.get(w["w"], w["w"])
        if t is None:  # gabung ke kata sebelumnya
            out[-1]["e"] = w["e"]
            continue
        if t == "":  # buang (desahan dsb.)
            continue
        out.append({"w": t, "s": w["s"], "e": w["e"]})
    return out


def merge_pair(words, a, b, into):
    """gabung dua kata berurutan a+b jadi satu kata 'into'"""
    for i in range(len(words) - 1):
        if words[i]["w"] == a and words[i + 1]["w"] == b:
            words[i] = {"w": into, "s": words[i]["s"], "e": words[i + 1]["e"]}
            del words[i + 1]
            return words
    raise KeyError(a + " " + b)


def key(s):
    return re.sub(r"[^\w–-]", "", s).lower()


def compress(name, words, salah_on, tempo=1.05):
    """salah_on: onset "Salah!" (dtk) dari envelope energi. Mengembalikan (VO_END, words yang sudah diremap)."""
    src = os.path.join(ROOT, "assets", f"{name}_vo.wav")
    out = os.path.join(ROOT, "assets", f"{name}_vo_fit.wav")
    for w in words:
        if key(w["w"]) == "salah":
            w["s"], w["e"] = salah_on, salah_on + 0.95
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    hop = SR // 100
    n = len(a) // hop
    db = 20 * np.log10(np.array([np.sqrt((a[i * hop:(i + 1) * hop] ** 2).mean()) for i in range(n)]) + 1e-9)
    sil = db < db.max() - 42
    runs, i = [], 0
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]:
                j += 1
            if (j - i) * 0.01 >= 0.25 and i > 0:
                runs.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1

    def next_word(t):
        c = [w for w in words if w["s"] >= t - 0.35]
        return c[0] if c else None

    cuts = []
    for s, e in runs:
        nw = next_word(e)
        k = 0.16
        if nw is not None:
            kw = key(nw["w"])
            if kw == "salah" and abs(nw["s"] - e) < 0.4:
                k = 0.30
            elif kw in BREAK_WORDS:
                k = 0.28
        if abs(s - (salah_on + 0.95)) < 0.5:
            k = 0.34
        if e - s > k + 0.02:
            cuts.append((s + k / 2, e - k / 2))

    def remap(x):
        d = 0.0
        for s, e in cuts:
            if x >= e:
                d += e - s
            elif x > s:
                d += x - s
        return round((x - d) / tempo, 3)

    keep, p = [], 0.0
    for s, e in cuts:
        keep.append(a[int(p * SR):int(s * SR)])
        p = e
    keep.append(a[int(p * SR):])
    y = np.concatenate(keep)
    tmp = out + ".tmp.f32"
    y.astype(np.float32).tofile(tmp)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp,
                    "-af", f"atempo={tempo}", "-c:a", "pcm_s16le", out], check=True)
    os.remove(tmp)
    for w in words:
        w["s"], w["e"] = remap(w["s"]), remap(w["e"])
    return round(len(y) / SR / tempo, 2), words


def make_captions(words, emph, end):
    caps, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        end_punct = w["w"][-1] in ".,!?"
        nxt = words[i + 1] if i + 1 < len(words) else None
        txt = " ".join(words[j]["w"] for j in cur)
        gap = nxt["s"] - w["e"] if nxt else 9
        if end_punct or len(cur) >= 4 or len(txt) >= 19 or gap > 0.3:
            caps.append(cur)
            cur = []
    if cur:
        caps.append(cur)
    out = []
    for c in caps:
        out.append({"s": words[c[0]]["s"], "e": words[c[-1]]["e"],
                    "w": [{"w": words[j]["w"], "s": words[j]["s"], "x": 1 if key(words[j]["w"]) in emph else 0} for j in c]})
    for x, y in zip(out, out[1:]):
        x["e"] = min(y["s"], x["e"] + 0.6)
    out[-1]["e"] = end - 0.2
    return out


class Finder:
    def __init__(self, words):
        self.words = words

    def __call__(self, text, nth=0):
        hits = [w for w in self.words if w["w"] == text]  # persis dulu (huruf besar + tanda baca)
        if len(hits) <= nth:
            hits = [w for w in self.words if key(w["w"]) == key(text)]
        if not hits:
            raise KeyError(text)
        return round(hits[nth]["s"], 3)


TR_SFX = {"iris": ["whoosh_up", "shimmer"], "stripes": ["swish", "whoosh"], "liquid": ["whoosh", "bubble"],
          "flip": ["flip"], "slide": ["whip", "whoosh"], "zoom": ["whoosh_up"], "cut": [], "none": []}


def finish(name, ev, scenes_def, words, emph, sfx_list, vo_end, music, fps=60):
    end = round(vo_end + 1.6, 2)
    scenes = []
    for i, (sid, s, tr) in enumerate(scenes_def):
        e = scenes_def[i + 1][1] if i + 1 < len(scenes_def) else end
        scenes.append({"id": sid, "s": round(s, 3), "e": round(e, 3), "in": tr})
    sfx = list(sfx_list)
    for sc in scenes[1:]:
        for k, nm in enumerate(TR_SFX[sc["in"]]):
            sfx.append({"t": round(sc["s"] - 0.25 + k * 0.12, 3), "n": nm, "db": -7 - k * 4, "pan": 0})
    sfx.sort(key=lambda x: x["t"])
    data = {
        "fps": fps, "durationInFrames": int(round(end * fps)), "end": end,
        "vo": f"assets/{name}_vo_fit.wav", "audio": f"{name}_audio.wav", "bgm": "assets/none.mp3",
        "music": music, "ev": ev, "scenes": scenes, "captions": make_captions(words, emph, end), "sfx": sfx,
    }
    json.dump(data, open(os.path.join(ROOT, "src", f"{name}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{name}: VO {vo_end} dtk, video {end} dtk, {len(data['captions'])} caption, {len(sfx)} SFX")
    for sc in scenes:
        print(" ", sc)
    return data


class Sfx(list):
    def __call__(self, t, name, db=0.0, pan=0.0):
        self.append({"t": round(t, 3), "n": name, "db": db, "pan": pan})
