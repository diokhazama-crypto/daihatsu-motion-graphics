#!/usr/bin/env python3
"""Render otomatis per adegan (jalan sendiri, bisa dilanjut). Isi/gaya adegan TIDAK diubah: memakai gaya.render(frame) yang sama
dengan jalankan.py.

  python3 render_otomatis.py <N> [--out FOLDER] [--hanya 1,3 (tes: adegan tertentu saja)]

- adegan ke-i dari episode/ep<N>.py SCENES -> FOLDER/adegan_01.mp4, adegan_02.mp4, ... (default kerja/ep<N>/adegan/)
- file yang sudah ada & tidak kosong dilewati (jalankan ulang = lanjut)
- adegan gagal: error dicatat, lanjut ke adegan berikutnya
- log: FOLDER/render-log.txt (waktu | adegan | BERHASIL/GAGAL | pesan)
- akhir: suara (mix_pro.wav) + gabung semua adegan berhasil -> FOLDER/<N>_GABUNG.mp4
"""
import os, sys, time, subprocess, traceback

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import jalankan as J


def log(folder, nama, status, pesan=""):
    baris = f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {nama} | {status} | {pesan}".rstrip(" |")
    with open(os.path.join(folder, "render-log.txt"), "a") as f: f.write(baris + "\n")
    print(baris, flush=True)


def batas(n):
    """[(a, b)] rentang frame tiap adegan, urut waktu mulai, tanpa celah."""
    gaya, ep = J.muat_episode(n)
    nf = int(ep.DUR * gaya.FPS)
    mulai = sorted(max(0, min(nf, round(s[0] * gaya.FPS))) for s in ep.SCENES)
    mulai[0] = 0
    return [(a, mulai[i + 1] if i + 1 < len(mulai) else nf) for i, a in enumerate(mulai)]


def render_adegan(n, i, out):
    """dijalankan di proses terpisah: render satu adegan ke out (via file sementara)."""
    gaya, ep = J.muat_episode(n)
    a, b = batas(n)[i]
    tmp = out + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{gaya.W}x{gaya.H}",
                          "-r", str(gaya.FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(gaya.render(f))
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError("ffmpeg gagal menulis video")
    os.replace(tmp, out)


def utama(n, folder, hanya=None):
    os.makedirs(folder, exist_ok=True)
    me = os.path.abspath(__file__)
    rentang = subprocess.run([sys.executable, me, str(n), "_jumlah"], capture_output=True, text=True)
    if rentang.returncode != 0:
        log(folder, "episode", "GAGAL", rentang.stderr.strip().splitlines()[-1] if rentang.stderr.strip() else "tidak bisa dimuat")
        sys.exit(1)
    jml = int(rentang.stdout.strip().splitlines()[-1])
    log(folder, "MULAI", f"{jml} adegan")
    berhasil = []
    for i in range(jml):
        nama = f"adegan_{i + 1:02d}"; out = os.path.join(folder, nama + ".mp4")
        if hanya and i + 1 not in hanya: continue
        if os.path.exists(out) and os.path.getsize(out) > 0:
            log(folder, nama, "DILEWATI", "sudah ada"); berhasil.append(out); continue
        t0 = time.time()
        r = subprocess.run([sys.executable, me, str(n), "_adegan", str(i), out], capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 0:
            log(folder, nama, "BERHASIL", f"{time.time() - t0:.0f} dtk"); berhasil.append(out)
        else:
            err = (r.stderr.strip().splitlines() or ["tanpa pesan"])[-1]
            if os.path.exists(out + ".tmp.mp4"): os.remove(out + ".tmp.mp4")
            log(folder, nama, "GAGAL", err)
    # suara + gabung
    d = J.kerja(n); mix = os.path.join(d, "mix_pro.wav")
    if not (os.path.exists(mix) and os.path.getsize(mix) > 0):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "jalankan.py"), str(n), "_suara"], capture_output=True, text=True)
        log(folder, "suara", "BERHASIL" if r.returncode == 0 else "GAGAL", "" if r.returncode == 0 else (r.stderr.strip().splitlines() or [""])[-1])
    if not berhasil:
        log(folder, "GABUNG", "GAGAL", "tidak ada adegan berhasil"); return
    daftar = os.path.join(folder, "daftar.txt")
    with open(daftar, "w") as f:
        for p in berhasil: f.write(f"file '{os.path.abspath(p)}'\n")
    akhir = os.path.join(folder, f"ep{n}_GABUNG.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", daftar]
    if os.path.exists(mix): cmd += ["-i", mix, "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-b:v", "11M", "-maxrate", "14M", "-bufsize", "22M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", akhir]
    r = subprocess.run(cmd, capture_output=True, text=True)
    kurang = jml - len(berhasil)
    log(folder, "GABUNG", "BERHASIL" if r.returncode == 0 else "GAGAL",
        (akhir + (f" (KURANG {kurang} adegan, jalankan ulang)" if kurang else "")) if r.returncode == 0 else r.stderr.strip()[-300:])


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    n = int(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == "_jumlah":
        print(len(batas(n)))
    elif len(sys.argv) > 2 and sys.argv[2] == "_adegan":
        try: render_adegan(n, int(sys.argv[3]), sys.argv[4])
        except Exception as e:
            traceback.print_exc(); print(f"{type(e).__name__}: {e}", file=sys.stderr); sys.exit(1)
    else:
        folder = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(J.kerja(n), "adegan")
        hanya = [int(x) for x in sys.argv[sys.argv.index("--hanya") + 1].split(",")] if "--hanya" in sys.argv else None
        utama(n, os.path.abspath(folder), hanya)
