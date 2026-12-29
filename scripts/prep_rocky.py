"""Siapkan bahan RockyPromo dari satu video mentah.

  python3 scripts/prep_rocky.py <video.mp4> <isnet-general-use.onnx>

Hasil (tidak di-commit): public/rocky/<id>.mp4 (60 fps, kecepatan sudah jadi),
public/rocky/fg_<id>/*.webp (mobil tanpa latar), public/rocky/music.wav.
Butuh: ffmpeg, pip install onnxruntime opencv-python-headless numpy
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "rocky")
FPS = 60
MUSIC_START, DUR = 32.0, 20.0


def bake(src, s):
    # durasi output = durasi shot + ekor untuk transisi; kecepatan dihitung dari panjang sumber
    out = s["dur"] + s["tail"]
    a, b = s["src"]
    slow = out / (b - a)
    vf = f"setpts=(PTS-STARTPTS)*{slow:.5f},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none,tpad=stop_mode=clone:stop_duration=1,scale=1080:1920,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", src, "-an", "-vf", vf,
                    "-t", f"{out + 0.1:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-g", "10",
                    f"{OUT}/{s['id']}.mp4"], check=True)
    print("klip", s["id"], f"x{1/slow:.2f}", flush=True)


def matte(s, model):
    import cv2, numpy as np, onnxruntime as ort
    ses = ort.InferenceSession(model)
    name = ses.get_inputs()[0].name
    d = f"{OUT}/fg_{s['id']}"
    os.makedirs(d, exist_ok=True)
    cap = cv2.VideoCapture(f"{OUT}/{s['id']}.mp4")
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    def infer(f):
        x = cv2.resize(f, (1024, 1024))[:, :, ::-1].astype("float32")
        x = (x / max(x.max(), 1) - 0.5).transpose(2, 0, 1)[None]
        m = ses.run(None, {name: x})[0][0, 0]
        m = (m - m.min()) / (m.max() - m.min() + 1e-6)
        return cv2.resize(m, (f.shape[1], f.shape[0]))
    idx = list(range(0, len(frames), 3))
    if idx[-1] != len(frames) - 1:
        idx.append(len(frames) - 1)
    ms = [infer(frames[i]) for i in idx]
    ks = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (91, 91))

    def write(i):
        w = np.clip(1 - np.abs(np.array(idx) - i) / 4, 0, None)
        w = w / w.sum()
        m = sum(w[k] * ms[k] for k in np.nonzero(w)[0])
        # badan mobil utuh: ambang rendah, tutup celah (gril, pelat), isi lubang, ambil objek terbesar
        b = cv2.copyMakeBorder((m > 0.06).astype("uint8"), 100, 100, 100, 100, cv2.BORDER_CONSTANT)
        b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, ks)[100:-100, 100:-100].copy()
        cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        b[:] = 0
        cv2.drawContours(b, [max(cs, key=cv2.contourArea)], -1, 1, -1)
        solid = cv2.GaussianBlur(cv2.erode(b, np.ones((5, 5), "uint8")).astype("float32"), (0, 0), 2)
        cv2.imwrite(f"{d}/{i:04d}.webp", np.dstack([frames[i], (solid * 255).astype("uint8")]), [cv2.IMWRITE_WEBP_QUALITY, 88])

    with ThreadPoolExecutor(4) as ex:
        list(ex.map(write, range(len(frames))))
    print("matte", s["id"], len(frames), flush=True)


if __name__ == "__main__":
    src, model = sys.argv[1:3]
    os.makedirs(OUT, exist_ok=True)
    shots = json.load(open(os.path.join(ROOT, "src", "rocky.json")))["shots"]
    only = sys.argv[3:]
    shots = [s for s in shots if "same" not in s and (not only or s["id"] in only)]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda s: bake(src, s), shots))
    for s in shots:
        if s.get("matte"):
            matte(s, model)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(MUSIC_START), "-t", str(DUR), "-i", src, "-vn",
                    "-af", f"afade=t=in:d=0.15,afade=t=out:st={DUR-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5", "-ar", "48000",
                    f"{OUT}/music.wav"], check=True)
    # layar speedometer dari dekat (stiker nomor unit terpotong keluar)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "25.55", "-t", "3", "-i", src, "-an", "-vf",
                    "crop=656:370:225:786,setpts=(PTS-STARTPTS)*0.57,fps=60,scale=1312:740:flags=lanczos,unsharp=5:5:0.5,format=yuv420p",
                    "-c:v", "libx264", "-crf", "15", "-g", "10", f"{OUT}/screen.mp4"], check=True)
