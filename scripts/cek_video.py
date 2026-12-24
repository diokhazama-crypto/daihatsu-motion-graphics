"""Cek video jadi. Pakai: python3 scripts/cek_video.py <video.mp4> <suara_asli.wav> [detik kepala diukur ...]
Lapor: jumlah frame, jeda waktu tidak rata, lonjakan gambar (kedip/potongan mendadak), sisa gambar basi (berulang tiap 4 frame), getar kepala (piksel, std < 0.15 = stabil), geser suara."""
import subprocess as sp, numpy as np, sys
V, S = sys.argv[1:3]; T = [float(x) for x in sys.argv[3:]]
raw = lambda vf, pf, pre=(), n=None: np.frombuffer(sp.run(['ffmpeg', '-v', 'error', *pre, '-i', V, *(['-frames:v', str(n)] if n else []), '-vf', vf, '-f', 'rawvideo', '-pix_fmt', pf, '-'], capture_output=True).stdout, np.uint8)
p = np.sort([float(x) for x in sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', V], capture_output=True, text=True).stdout.replace(',', ' ').split()]); d = np.diff(p); print('frame', len(p), 'fps', round(1 / np.median(d), 2), 'jeda tidak rata', int((np.abs(d - np.median(d)) > 1e-3).sum()))
a = raw('scale=135:240:flags=area', 'rgb24').reshape(-1, 240, 135, 3); m = np.array([np.abs(a[i + 1].astype(np.int16) - a[i]).mean() for i in range(len(a) - 1)])
print('lonjakan (frame, besar)', [(i + 1, round(float(m[i]), 1)) for i in range(1, len(m) - 1) if m[i] > 3 and m[i] > 2.5 * max(m[i - 1], m[i + 1], .5)])
g = []
for i in range(0, len(a) - 12, 2):
    w = a[i:i + 12].astype(np.int16); sama = np.abs(w[4:] - w[:-4]).max(3).max(0); beda = (w[:4].max(0) - w[:4].min(0)).max(2); k = (beda > 9) & (sama < beda * .4)
    if k.sum() >= 6: y, x = np.nonzero(k); g.append((i, int(k.sum()), int(np.median(x) * 8), int(np.median(y) * 8)))
print('gambar basi? (frame, luas, x, y; lihat manual, gerak kamera cepat bisa salah tuduh)', g[:12], 'total', len(g))
for s in T:
    q = raw('scale=540:960,crop=260:130:140:120,format=gray', 'gray', ('-ss', str(s)), 80).reshape(-1, 130, 260).astype(float); v = []
    for x, y in zip(q[:-1], q[1:]): gy, gx = np.gradient((x + y) / 2); A = np.array([[(gx * gx).sum(), (gx * gy).sum()], [(gx * gy).sum(), (gy * gy).sum()]]) + np.eye(2) * 1e-6; v.append(-np.linalg.solve(A, [(gx * (y - x)).sum(), (gy * (y - x)).sum()]))
    if len(v) < 20: continue
    v = np.array(v); h = np.stack([v[:, i] - np.convolve(v[:, i], np.ones(9) / 9, 'same') for i in (0, 1)], 1)[5:-5]; print('kepala', s, 'std', h.std(0).round(3), 'maks', np.abs(h).max(0).round(3))
au = lambda f: np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
x, y = au(S), au(V); n = min(len(x), len(y)); c = np.fft.irfft(np.fft.rfft(y[:n], 2 * n) * np.conj(np.fft.rfft(x[:n], 2 * n))); L = int(np.argmax(c)); print('geser suara ms', (L - 2 * n if L > n else L) / 8)
