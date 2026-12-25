"""Rangkai gambar blender/joget_gerak.py menjadi gerak 30 fps (public/joget-closing/gerak.mp4, tanpa suara).
Setiap frame adalah pose asli; antaradegan dilarutkan pelan.
python scripts/joget_rangkai.py <folder gambar> [dari-ke] [keluar.mp4]      # butuh <folder>/peta.json (joget_gerak.py rencana)"""
import sys, os, json, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; W, H = 1080, 1920; cv2.setNumThreads(1)
URUT = [0, 120, 255, 300, 390, 480, 555, 645, 690, 735, 810, 870, 960, 990, 1050, 1125, 1140, 1215, 1240, 1560]
peta = {int(k): v for k, v in json.load(open(f'{D}/peta.json')).items()}
baca = lambda n: cv2.resize(cv2.imread(f'{D}/{n}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)
LARUT = {1125: 5, 1140: 10, 1215: 7, 1240: 10}                              # lama larut antaradegan dalam frame (lainnya 15 = 0,5 dtk)
SEKALI = {870, 960, 1125, 1140, 1215}                                       # adegan yang geraknya tidak berulang: gambar akhirnya ditahan selama larut
adegan = lambda f: max(x for x in URUT[:-1] if x <= f)
akhir_ = lambda a: URUT[URUT.index(a)+1]
sumber = lambda f, a: peta[f if f < akhir_(a) else akhir_(a)-1 if a in SEKALI else f-26]          # lewat akhir adegan: ulangi satu siklus joget
def dorong(i, f, a):
    """kamera mendekat sangat pelan (paling banyak 3%); diam di awal dan akhir video supaya sambungannya sama"""
    if a == 1240: t = min(1, (f-a)/190); s = 1.07-.07*t*t*(3-2*t)              # ending: mundur pelan sampai semua terlihat
    else: s = 1+.03*min(1.2, (f-a)/max(60, akhir_(a)-a)) if a not in (0, 1125) else 1
    return i if s == 1 else cv2.warpAffine(i, np.float32([[s, 0, W/2*(1-s)], [0, s, H*.6*(1-s)]]), (W, H), flags=cv2.INTER_CUBIC)

def main():
    dari, ke = (int(x) for x in sys.argv[2].split('-')) if len(sys.argv) > 2 else (0, 1560); keluar = sys.argv[3] if len(sys.argv) > 3 else f'{AKAR}/public/joget-closing/gerak.mp4'; R = []
    for f in range(dari, ke):
        a = adegan(f); L = [(1, f, a)]; n = LARUT.get(a, 15)
        if a and f-a < n: t = (f-a+1)/(n+1); t = t*t*(3-2*t); L = [(1-t, f, URUT[URUT.index(a)-1]), (t, f, a)]
        R.append(L)
    hilang = {sumber(f, a) for r in R for _, f, a in r if not os.path.exists(f'{D}/{sumber(f, a)}.png')}; assert not hilang, (len(hilang), sorted(hilang)[:5])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-g', '15', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', keluar], stdin=subprocess.PIPE)
    def gambar(r):
        o = 0
        for w, f, a in r: g = dorong(baca(sumber(f, a)), f, a); o = g if w == 1 else o+g.astype(np.float32)*w
        return np.clip(o+.5, 0, 255).astype(np.uint8) if o.dtype != np.uint8 else o
    with ThreadPoolExecutor(4) as X:
        for i in range(0, len(R), 24):
            for g in X.map(gambar, R[i:i+24]): p.stdin.write(g.tobytes())
    p.stdin.close(); assert p.wait() == 0; print('frame', len(R), '->', keluar)
if __name__ == '__main__': main()
