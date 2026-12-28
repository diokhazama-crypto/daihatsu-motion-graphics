"""Jalan kota berkelok gaya ilustrasi untuk mobil yang terus melaju."""
from toon import *
S, Co, pi = math.sin, math.cos, math.pi
HJ, HJ2, KREM, KREM2, NAVY, BATA, ASP = '#4E8F4F', '#7DB454', '#EBDCBF', '#D9C8A8', '#1F3A4A', '#A8492F', '#647A84'
LJ = 4.8                                                                  # setengah lebar jalan
_ds, S0 = .5, -200.0; _P = [(0.0, 0.0, 0.0)]                            # S0 = jarak awal lintasan
def belok(s): return .15*S(s/38)+.13*S(s/90+1)                            # arah jalan (radian) sepanjang jarak s
for i in range(2400): x, y, _ = _P[-1]; a = belok(S0+i*_ds); _P.append((x+_ds*Co(a), y+_ds*S(a), a))
def titik(s, o=0):
    """(posisi, arah) di jarak s, geser o ke kiri"""
    u = max(0, min(len(_P)-2, (s-S0)/_ds)); i = int(u); u -= i; a, b = _P[i], _P[i+1]; x, y = a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u; h = belok(s); return Vector((x-S(h)*o, y+Co(h)*o, 0)), h
def M_(s, o=0, putar=0, z=0): p, h = titik(s, o); return Matrix.Translation(p+Vector((0, 0, z)))@Matrix.Rotation(h+putar, 4, 'Z')
def pita(K, s0, s1, a, b, z, c, d=1.0):
    n = max(1, round((s1-s0)/d)); V = []
    for i in range(n+1): s = s0+(s1-s0)*i/n; V += [(*titik(s, a)[0][:2], z), (*titik(s, b)[0][:2], z)]
    K.muka(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], c)
def pohon(K, M, s=1, seed=0, bak=True):
    R = random.Random(seed)
    if bak: K.kotak(M, (2.0, 2.0, .34), (0, 0, 0), '#8A6A4A'); K.kotak(M, (1.7, 1.7, .10), (0, 0, .32), HJ2)
    K.tiang(M, .20*s, 1.8*s, (0, 0, .3), '#7A4B2C', 7); K.bola(M, 1.25*s, (0, 0, 3.0*s), HJ, seed, 1, 1.15); K.bola(M, .92*s, (.55*s, -.55*s, 2.7*s), HJ2, seed+1, 1, 1.15); K.bola(M, .80*s, (-.62*s, .30*s, 3.7*s), '#3B7A58', seed+2)
def semak(K, M, n=4, seed=0): [K.bola(M, .48, (.7*i, 0, .36), (HJ, HJ2)[(i+seed) % 2], seed+i) for i in range(n)]
def bangku(K, M): K.kotak(M, (2.0, .62, .13), (0, 0, .52), '#A85A35'); [K.kotak(M, (.18, .5, .52), (x, 0, 0), NAVY) for x in (-.7, .7)]
def lampu_jalan(K, M): K.tiang(M, .10, 4.2, (0, 0, 0), NAVY, 7); K.kotak(M, (.62, .62, .12), (0, 0, 4.2), NAVY); K.kotak(M, (.46, .46, .50), (0, 0, 4.32), '#F6E7AE'); K.kotak(M, (.70, .70, .12), (0, 0, 4.82), NAVY)
def jendela(K, M, x, z, w, h, y, kusen='#F3EAD6', kaca='#2C5D7C'): K.kotak(M, (w+.24, .16, h+.24), (x, y, z-.12), kusen); K.kotak(M, (w, .20, h), (x, y-.02, z), kaca); K.kotak(M, (.08, .24, h), (x, y-.03, z), kusen)
def tenda(K, M, x0, w, z, y, c1, c2='#F6EEDC'):
    n = max(4, round(w/.55))
    for i in range(n): a, b = x0+w*i/n, x0+w*(i+1)/n; K.muka([(a, y, z), (b, y, z), (b, y-1.3, z-.62), (a, y-1.3, z-.62), (b, y-1.3, z-.95), (a, y-1.3, z-.95)], [(0, 1, 2, 3), (3, 2, 4, 5)], c1 if i % 2 else c2, M)
def ruko(K, M, w, seed, tulis=None):
    """bangunan menghadap -y lokal"""
    R = random.Random(seed); d = 7; h = R.choice((6.2, 7.4, 9.2)); c = R.choice(('#F0E2C4', '#E8C9A0', '#F2D9B8', '#D9E0D2', '#D98A62')); aw = R.choice((BATA, '#1F6B5A', '#C23B32', '#2F6C94')); y = -d/2
    K.kotak(M, (w, d, h), (0, 0, 0), c); K.kotak(M, (w*.86, .16, 2.2), (0, y, .35), '#2A4B60'); [K.kotak(M, (.14, .26, 2.3), (-w*.43+w*.86*i/4, y, .3), '#F3EAD6') for i in range(5)]; tenda(K, M, -w*.46, w*.92, 3.55, y, aw)
    for z in ([4.4] if h < 7 else [4.4, 6.6] if h > 9 else [4.6]):
        n = max(2, round(w/2.4)); [jendela(K, M, -w/2+w*(i+.5)/n, z, 1.2, 1.35, y) for i in range(n)]
    if seed % 3 == 0:
        K.kotak(M, (w*.9, 1.0, .16), (0, y-.45, 4.0), '#F3EAD6'); [K.kotak(M, (.06, .06, .8), (-w*.44+w*.88*i/16, y-.9, 4.16), NAVY) for i in range(17)]; K.kotak(M, (w*.9, .10, .10), (0, y-.9, 4.9), NAVY)
    if seed % 2:
        cc = R.choice(('#C4552F', '#2C5566', '#8C3B2A')); K.muka([(-w/2-.5, y-.8, h), (w/2+.5, y-.8, h), (w/2+.5, 0, h+2.3), (-w/2-.5, 0, h+2.3), (w/2+.5, d/2+.8, h), (-w/2-.5, d/2+.8, h)], [(0, 1, 2, 3), (3, 2, 4, 5), (0, 3, 5), (1, 4, 2)], cc, M); [K.muka([(-w/2-.5, y-.8+.0+(3.5+.8)*u, h+.05+2.3*u), (w/2+.5, y-.8+4.3*u, h+.05+2.3*u), (w/2+.5, y-.8+4.3*u+.10, h+.11+2.3*u), (-w/2-.5, y-.8+4.3*u+.10, h+.11+2.3*u)], [(0, 1, 2, 3)], '#7E2F1C' if cc != '#2C5566' else '#1C3D4C', M) for u in (.1, .25, .4, .55, .7, .85)]
    else: K.kotak(M, (w+.3, d+.3, .35), (0, 0, h), '#F3EAD6'); K.kotak(M, (w-.5, d-.5, .02), (0, 0, h+.36), '#9FAFAF'); K.kotak(M, (1.6, 1.1, .8), (w*.2, .6, h+.36), '#E3E4DC'); K.kotak(M, (2.2, 1.6, .12), (-w*.2, .8, h+.5), '#2A5878')
    if tulis: K.kotak(M, (w*.7, .2, .9), (0, y-.05, h-1.15), NAVY)
def jalan_kota(s0, s1, kosong=(), kanan=True, lebar=0, zebra=True):
    """kosong = daftar (a, b, sisi) yang dibiarkan tanpa bangunan"""
    K = Kumpul(); L = LJ+lebar; R = random.Random(5); pita(K, s0, s1, -L, L, 0, ASP); pita(K, s0, s1, L, L+7.0, .16, KREM); pita(K, s0, s1, -L-7.0, -L, .16, KREM); K.muka([(titik((s0+s1)/2)[0]+Vector((x, y, -.06)))[:] for x, y in ((-160, -160), (160, -160), (160, 160), (-160, 160))], [(0, 1, 2, 3)], '#5E9C5C')
    for sg in (-1, 1):
        pita(K, s0, s1, sg*(L-.42)-.06, sg*(L-.42)+.06, .012, '#F7F3E6'); s = math.floor(s0/1.6)*1.6; i = 0
        while s < s1: K.kotak(M_(s+.8, sg*(L+.17)), (1.66, .36, .26), (0, 0, 0), ('#F7F0DA', '#6E6852')[round(s/1.6) % 2]); s += 1.6
        for q in range(math.ceil(s0/2.4), int(s1/2.4)): K.kotak(M_(q*2.4, sg*(L+3.6)), (.05, 6.6, .01), (0, 0, .165), KREM2)
        pita(K, s0, s1, sg*(L+3.4)-.03, sg*(L+3.4)+.03, .172, KREM2)
    for q in range(math.ceil(s0/5.5), int(s1/5.5)): K.kotak(M_(q*5.5), (2.7, .16, .01), (0, 0, .008), '#F7F3E6')
    if zebra:
        for q in range(math.ceil(s0/38), int(s1/38)+1): [K.kotak(M_(q*38+9, -L+.9+.92*j), (3.0, .5, .012), (0, 0, .010), '#F7F3E6') for j in range(int((2*L-1)/.92))]
    isi_ = lambda s, sg: any(a <= s <= b and (k == 0 or k == sg) for a, b, k in kosong)
    for sg in (1, -1):
        s = math.floor(s0/8.6)*8.6; i = round(s/8.6)
        while s < s1:
            if not isi_(s, sg): w = R.choice((8.4, 8.8, 9.0)); ruko(K, M_(s, sg*(L+10.6), 0 if sg > 0 else pi), w, 40+i*2+(sg > 0)*7)
            for x, o, f in ((1.9, 2.0, 'p'), (4.3, 1.7, 'b'), (6.4, 1.2, 'l'), (-1.0, 5.6, 's')):
                if isi_(s+x, sg): continue
                M = M_(s+x, sg*(L+o), 0 if sg > 0 else pi, .16)
                if f == 'p' and i % 2 == 0: pohon(K, M, 1, i*5+sg)
                if f == 'b' and i % 2: bangku(K, M)
                if f == 'l' and i % 2 == 0: lampu_jalan(K, M)
                if f == 's': semak(K, M, 4, i)
            s += 8.6; i += 1
    return K
