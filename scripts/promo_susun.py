"""Menyusun promo "Jangan Tunggu Tahun Depan": gambar, tulisan bergerak, larut halus antar adegan, suara.
python scripts/promo_susun.py <folder render> <suara.wav> <keluaran.mp4> [lompat=1]      lompat 2 = frame genap saja (cek gerakan)"""
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from promo_teks import *
from PIL import ImageFilter
from multiprocessing import Pool
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D, SU, KEL = sys.argv[1:4]; LC = int(sys.argv[4]) if len(sys.argv) > 4 else 1; TRI = 7
WAKTU = eval(re.search(r'^WAKTU = (dict\(.*\))$', open(f'{A}/blender/promo_gerak.py').read(), re.M)[1]); URUT = list(WAKTU); BTS = [round(WAKTU[n][0]*30) for n in URUT]+[round(WAKTU[URUT[-1]][1]*30)]; N = BTS[-1]
@lru_cache(4)
def gambar(n, f): im = Image.open(f'{D}/{n}/{f//LC*LC:04d}.png').convert('RGB'); return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
def bingkai(i):
    k = max(j for j in range(len(URUT)) if BTS[j] <= i); n = URUT[k]; f = i-BTS[k]; im = gambar(n, f)
    if k and f < TRI: u = (f+1)/(TRI+1); im = Image.blend(gambar(URUT[k-1], BTS[k]-BTS[k-1]-1), im, u*u*(3-2*u))
    return pasang(im, n, f/30).convert('RGB')
def bagian(k):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(30//LC), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-threads', '1', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'{KEL}.{k}.mp4'], stdin=subprocess.PIPE)
    for i in range(N*k//4//LC*LC, N*(k+1)//4//LC*LC, LC): p.stdin.write(bingkai(i).tobytes())
    p.stdin.close(); assert p.wait() == 0
if __name__ == '__main__':
    with Pool(4) as q: q.map(bagian, range(4), 1)
    open(KEL+'.txt', 'w').write(''.join(f"file '{os.path.abspath(KEL)}.{k}.mp4'\n" for k in range(4)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', KEL+'.txt', '-i', SU, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'volume=1.0dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', KEL], check=True); [os.remove(f'{KEL}.{k}.mp4') for k in range(4)]; os.remove(KEL+'.txt'); print(N, 'frame', os.path.getsize(KEL)//2**20, 'MB')
