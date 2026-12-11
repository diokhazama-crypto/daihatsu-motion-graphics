#!/usr/bin/env python3
"""Build a cartoon-explainer video timeline from a story JSON.

    python3 scripts/explainer/build.py stories/galon.json

Steps: TTS per line (edge-tts, word timestamps) -> voice track -> word & shot frames
-> SFX (whoosh on cuts, pop on overlays) + light synth music bed -> mix
Outputs: public/explainer/audio.wav and src/explainer/timeline.json
Then:  npx remotion render Explainer out/explainer.mp4
"""
import asyncio, json, os, re, ssl, subprocess, sys, tempfile, wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SR = 44100
GAP = 0.16  # silence between narration lines (s) - keep it snappy
TAIL = 0.9  # hold after last word (s)


# ---------------------------------------------------------------- TTS
async def tts_line(text: str, voice: str, rate: str, mp3: Path):
    import edge_tts
    import edge_tts.communicate as c

    # The agent proxy re-signs TLS; edge-tts pins certifi, so trust the system/proxy bundle.
    ca = os.environ.get("SSL_CERT_FILE") or ("/root/.ccr/ca-bundle.crt" if os.path.exists("/root/.ccr/ca-bundle.crt") else None)
    if ca:
        c.SSL_CTX = ssl.create_default_context(cafile=ca)
    com = edge_tts.Communicate(text, voice, rate=rate, proxy=os.environ.get("HTTPS_PROXY"), boundary="WordBoundary")
    words = []
    with open(mp3, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
    return words


def decode(mp3: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    # trim leading/trailing silence so lines butt together tightly
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx) == 0:
        return a, 0.0
    start = max(0, idx[0] - int(0.03 * SR))
    end = min(len(a), idx[-1] + int(0.06 * SR))
    return a[start:end], start / SR


# ---------------------------------------------------------------- SFX & music
def whoosh(dur=0.28):
    n = int(dur * SR)
    rng = np.random.default_rng(1)
    x = rng.standard_normal(n)
    # crude band-pass sweep: running average with shrinking window
    out = np.zeros(n)
    acc = 0.0
    for i in range(n):
        k = 0.02 + 0.25 * (i / n)
        acc += k * (x[i] - acc)
        out[i] = acc
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (out * env / (np.abs(out).max() + 1e-9)) * 0.5


def pop(dur=0.09):
    t = np.arange(int(dur * SR)) / SR
    f = np.linspace(500, 1400, len(t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40) * 0.6


def music(total: float, bpm=104):
    """Light plucky ukulele-ish loop (I-V-vi-IV in C), quiet bed under the voice."""
    beat = 60 / bpm
    n = int(total * SR)
    out = np.zeros(n + SR)
    chords = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]

    def pluck(midi, dur, amp):
        fr = 440 * 2 ** ((midi - 69) / 12)
        t = np.arange(int(dur * SR)) / SR
        w = np.sin(2 * np.pi * fr * t) + 0.35 * np.sin(4 * np.pi * fr * t) + 0.15 * np.sin(6 * np.pi * fr * t)
        return w * np.exp(-t * 6) * amp

    step = beat / 2
    i = 0
    tpos = 0.0
    while tpos < total:
        ch = chords[(i // 8) % 4]
        note = ch[[0, 1, 2, 1, 0, 2, 1, 2][i % 8]] + 12
        s = int(tpos * SR)
        p = pluck(note, 0.5, 0.18)
        out[s : s + len(p)] += p[: len(out) - s]
        if i % 4 == 0:  # bass on beats 1 and 3
            b = pluck(ch[0] - 12, 0.8, 0.28)
            out[s : s + len(b)] += b[: len(out) - s]
        i += 1
        tpos += step
    out = out[:n]
    fade = np.minimum(1, np.minimum(np.arange(n) / (0.3 * SR), (n - np.arange(n)) / (0.8 * SR)))
    return out * fade


def add(buf, clip, t, gain=1.0):
    s = int(t * SR)
    if s >= len(buf):
        return
    e = min(len(buf), s + len(clip))
    buf[s:e] += clip[: e - s] * gain


# ---------------------------------------------------------------- helpers
def tokens(text: str):
    """Display tokens + colour flags. *keyword spans* get a highlight colour."""
    out = []
    span = -1
    in_kw = False
    for raw in text.split():
        start_kw = raw.startswith("*") or raw.startswith('"*') or raw.startswith("“*")
        if start_kw and not in_kw:
            in_kw = True
            span += 1
        clean = raw.replace("*", "")
        out.append((clean, span if in_kw else None))
        if raw.rstrip('.,!?"”…').endswith("*"):
            in_kw = False
    return out


def deep_merge(a: dict, b: dict) -> dict:
    r = json.loads(json.dumps(a))
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(r.get(k), dict):
            r[k] = deep_merge(r[k], v)
        else:
            r[k] = v
    return r


# ---------------------------------------------------------------- main
def main(story_path: str):
    story = json.loads(Path(story_path).read_text())
    fps = story.get("fps", 30)
    voice = story.get("voice", "id-ID-ArdiNeural")
    rate = story.get("rate", "+10%")
    palette = story.get("palette", ["#ffd23f", "#ff5a4e", "#5cc8ff", "#7be26a"])
    presets = story.get("presets", {})

    tmp = Path(tempfile.mkdtemp())
    voice_parts = []
    words_out = []
    cut_points = []  # (seconds, shot dict)
    overlay_abs = []  # (seconds, overlay)
    tpos = 0.0
    kw_count = 0
    for li, line in enumerate(story["lines"]):
        disp = tokens(line["text"])
        speak = line.get("tts") or re.sub(r"\*", "", line["text"])
        mp3 = tmp / f"l{li}.mp3"
        print(f"TTS {li + 1}/{len(story['lines'])}: {speak}")
        b = asyncio.run(tts_line(speak, voice, rate, mp3))
        audio, lead = decode(mp3)
        dur = len(audio) / SR
        voice_parts.append((tpos, audio))
        starts = [max(0.0, x[0] - lead) for x in b] or [0.0]
        # map display tokens -> boundary times (proportional if counts differ, e.g. numbers)
        times = []
        for i in range(len(disp)):
            j = i if len(starts) == len(disp) else min(len(starts) - 1, round(i * len(starts) / len(disp)))
            times.append(tpos + starts[j])
        spans_seen = {}
        for i, (txt, span) in enumerate(disp):
            color = None
            if span is not None:
                if span not in spans_seen:
                    spans_seen[span] = palette[kw_count % len(palette)]
                    kw_count += 1
                color = spans_seen[span]
            words_out.append({"t": times[i], "text": txt, "color": color})
        for sh in line.get("shots", []):
            shot = deep_merge(presets.get(sh.get("use"), {}), {k: v for k, v in sh.items() if k != "use"})
            shot["actors"] = [deep_merge(presets.get(a.get("use"), {}), {k: v for k, v in a.items() if k != "use"}) for a in shot.get("actors", [])]
            w = shot.pop("w", 0)
            t0 = tpos if (w == 0) else times[min(w, len(times) - 1)] - 0.05
            # overlays: "w" = word index in this line, else "at" seconds after shot start
            ovs = []
            for o in shot.get("overlays", []):
                o = dict(o)
                if "w" in o:
                    o["at"] = max(0.0, times[min(o.pop("w"), len(times) - 1)] - t0)
                ovs.append(o)
                overlay_abs.append((t0 + o.get("at", 0), o))
            shot["overlays"] = ovs
            cut_points.append((t0, shot))
        tpos += dur + GAP

    total = tpos - GAP + TAIL
    nframes = int(round(total * fps))

    # words -> frames; each word holds until the next starts (caption never blinks out mid-line)
    for i, w in enumerate(words_out):
        w["f"] = int(round(w.pop("t") * fps))
    for i, w in enumerate(words_out):
        nxt = words_out[i + 1]["f"] if i + 1 < len(words_out) else nframes
        w["d"] = max(1, min(nxt - w["f"], int(1.2 * fps)))
        if w["color"] is None:
            del w["color"]

    shots = []
    cut_points.sort(key=lambda x: x[0])
    cut_points[0] = (0.0, cut_points[0][1])
    for i, (t0, shot) in enumerate(cut_points):
        f0 = int(round(t0 * fps))
        f1 = int(round(cut_points[i + 1][0] * fps)) if i + 1 < len(cut_points) else nframes
        shot["from"] = f0
        shot["dur"] = max(1, f1 - f0)
        shots.append(shot)

    # ---- audio mix
    n = int(total * SR) + SR
    vo = np.zeros(n)
    for t, a in voice_parts:
        add(vo, a, t)
    fx = np.zeros(n)
    wh = whoosh()
    for t, _ in cut_points[1:]:
        add(fx, wh, max(0, t - 0.12), 0.25)
    pp = pop()
    for t, o in overlay_abs:
        if o.get("type") in ("badge", "ha", "bigtext", "q"):
            add(fx, pp, t, 0.5)
    mus = np.zeros(n)
    if story.get("music", True):
        m = music(total)
        mus[: len(m)] = m
        # duck music under voice
        env = np.convolve(np.abs(vo), np.ones(int(0.2 * SR)) / (0.2 * SR), mode="same")
        mus *= np.where(env > 0.01, 0.45, 1.0)
    mix = vo * 1.0 + fx + mus * 0.5
    mix = mix[: int(total * SR)]
    mix = mix / max(1.0, np.abs(mix).max() / 0.95)
    out_dir = ROOT / "public" / "explainer"
    out_dir.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_dir / "audio.wav"), "wb") as wv:
        wv.setnchannels(1)
        wv.setsampwidth(2)
        wv.setframerate(SR)
        wv.writeframes((mix * 32767).astype(np.int16).tobytes())

    tl = {"fps": fps, "durationInFrames": nframes, "audio": "explainer/audio.wav", "shots": shots, "words": words_out}
    (ROOT / "src" / "explainer" / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False))
    print(f"OK {total:.1f}s, {len(shots)} shots, {len(words_out)} words -> src/explainer/timeline.json")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "stories" / "galon.json"))
