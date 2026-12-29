"""Adegan peta untuk video perpisahan (30 fps). bingkai: '1' = frame 270-509 (Balikpapan-Pontianak, pagi); '2a' = 1080-1238 (menyongsong helikopter, matahari terbenam); '2b' = 1221-1379 (mengejar ke Makassar).
2a dan 2b bertumpuk 18 frame untuk larut halus. python pisah_peta.py <folder> <1|2a|2b> <awal> <akhir> [skala] [sampel] [langkah]; file yang sudah ada dilewati."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import peta; from mathutils import Vector
RENTANG = {'1': (270, 509), '2a': (1080, 1238), '2b': (1221, 1379)}
def halus(x): x = max(0, min(1, x)); return x*x*x*(x*(6*x-15)+10)
def laju(x, a=.18): x = max(0, min(1, x)); v = 1/(1-a); return v*x*x/(2*a) if x < a else (1-v*(1-x)**2/(2*a) if x > 1-a else v*(x-a/2))          # berangkat dan tiba pelan, tengahnya tetap
camp = lambda a, b, k: a+(b-a)*k
def bingkai(P, b, f):
    if b == '1':
        t = (f-270)/30; u = .955*laju((t-1.0)/7.0); P.waktu(1, u, t, ('BALIKPAPAN', 'PONTIANAK'), camp(1.7, 1, halus((t-1)/2.6))); k = halus((t-.7)/3.6); h = P.heli.location
        c = Vector((-6.0, .2, 0)).lerp(h+Vector((-2.2, -.1, -.45)), k); peta.kamera(c, math.exp(camp(math.log(50-1.2*t), math.log(9.6-.12*t), k)), camp(0, 74+1.2*(t-4), k), camp(74, 24, k), camp(46, 34, k))
    else:
        t = (f-1080)/30; u = .34+.63*laju(t/10, .12); P.waktu(2, u, t+20, ('PONTIANAK', 'MAKASSAR')); h = P.heli.location
        if b == '2a': peta.kamera(h+Vector((-1.2, -.1, 0)), 8.6-.22*t, 101-1.6*t, 11.5, 30)
        else: v = t-4.7; peta.kamera(h+Vector((2.4, -.9, -.4)), 10.4-.24*v, -104+1.6*v, 24-.4*v, 34)
    P.hadap()
if __name__ == '__main__':
    d, b, a, z = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); k = float(sys.argv[5]) if len(sys.argv) > 5 else .5; spp = int(sys.argv[6]) if len(sys.argv) > 6 else 14; n = int(sys.argv[7]) if len(sys.argv) > 7 else 1; os.makedirs(d, exist_ok=True); P = peta.Peta('siang' if b == '1' else 'senja')
    for f in range(max(a, RENTANG[b][0]), min(z, RENTANG[b][1])+1, n):
        o = os.path.abspath(f'{d}/{b}_{f:04d}.png')
        if not os.path.exists(o): bingkai(P, b, f); peta.simpan(o, k, spp)
