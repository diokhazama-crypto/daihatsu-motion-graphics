"""Jalan Jenderal Sudirman, Balikpapan (gaya ilustrasi 3D): dua jalur dengan median, sisi kiri kota, sisi kanan pantai.
Letak bangunan tetap menurut jarak s, jadi semua adegan berada di jalan yang sama. Bangunan = tafsiran dari kode, bukan salinan foto."""
from toon import *
import jalan_toon as J
from jalan_toon import M_, titik, belok, pita, semak
S, Co, pi = math.sin, math.cos, math.pi
while len(J._P) < 3600: x, y, _ = J._P[-1]; a = belok(J.S0+(len(J._P)-1)*.5); J._P.append((x+.5*Co(a), y+.5*S(a), a))
MALAM = [False]; HD_ = False
MED, L, TR, LAJUR = 1.4, 12.0, 6.5, 4.1                                     # setengah median, tepi jalan, lebar trotoar, lajur mobil
KACA, KACA2, KUSEN, GELAP = '#3E6E86', '#5B8FA3', '#F2EBDD', '#23303A'
T_ = lambda x=0, y=0, z=0, r=0: Matrix.Translation((x, y, z))@Matrix.Rotation(r, 4, 'Z')
def tulis(M, s, uk, x, y, z, c, tebal=.06, sisi=None, w=900, putar=0):
    cu = bpy.data.curves.new('tl', 'FONT'); cu.body = s; cu.size = uk; cu.extrude = tebal; cu.resolution_u = 3; cu.font = bpy.data.fonts.load(f'{HERE}/fonts/Inter-{w}.ttf', check_existing=True); cu.align_x = 'CENTER'; cu.space_character = .97
    o = link('tl', cu, mat(c, .9, emit=.25)); o.matrix_world = M@T_(x, y, z, putar)@Matrix.Rotation(pi/2, 4, 'X'); return o
def tembok(K, M, x0, x1, z0, z1, y, c, d=.3): K.kotak(M, (x1-x0, d, z1-z0), ((x0+x1)/2, y, z0), c)
def jendela(K, M, x, z, w, h, y=0, bilah=1, kaca=KACA, kusen=KUSEN, ambang=True):
    """jendela masuk ke dalam: kusen menonjol, kaca mundur, ambang bawah"""
    K.kotak(M, (w, .06, h), (x, y-.02, z), kaca)
    for q in (-1, 1): K.kotak(M, (.14, .26, h+.28), (x+q*(w/2+.07), y-.05, z-.14), kusen)
    for q in (z-.14, z+h): K.kotak(M, (w, .26, .14), (x, y-.05, q), kusen)
    for i in range(1, bilah+1): K.kotak(M, (.09, .16, h), (x-w/2+w*i/(bilah+1), y-.04, z), kusen)
    if h > 2: K.kotak(M, (w, .16, .09), (x, y-.04, z+h*.68), kusen)
    if ambang: K.kotak(M, (w+.6, .5, .14), (x, y-.18, z-.30), kusen)
def ac(K, M, x, z, y=0): K.kotak(M, (1.3, .6, .95), (x, y-.34, z), '#E7E9E6'); K.tiang(M@Matrix.Translation((x-.18, y-.66, z+.47))@Matrix.Rotation(pi/2, 4, 'X'), .34, .05, (0, 0, -.02), '#6F7A80', 10); K.kotak(M, (1.5, .5, .08), (x, y-.3, z-.1), '#7A8186')
def toren(K, M, x, y, z, c='#E8772E'): [K.kotak(M, (.14, .14, 1.4), (x+a, y+b, z), '#7A8186') for a in (-.7, .7) for b in (-.7, .7)]; K.kotak(M, (1.9, 1.9, .12), (x, y, z+1.4), '#7A8186'); K.tiang(M, .95, 1.9, (x, y, z+1.5), c, 14); K.tiang(M, .95, .35, (x, y, z+3.4), c, 14, .25); [K.tiang(M, .99, .08, (x, y, z+1.9+.5*i), '#C75E1C' if c == '#E8772E' else '#2C6E9E', 14) for i in range(3)]
def pagar(K, M, x0, x1, y, z, h=1.5, c=GELAP, jrk=.5):
    K.kotak(M, (x1-x0, .12, .12), ((x0+x1)/2, y, z+h), c); K.kotak(M, (x1-x0, .08, .08), ((x0+x1)/2, y, z+.12), c); n = int((x1-x0)/jrk); [K.kotak(M, (.07, .07, h), (x0+(x1-x0)*i/n, y, z), c) for i in range(n+1)]
def atap(K, M, w, d, z, t, c='#B4512F', c2='#8E3B20', o=1.0, y0=0, gerigi=.62):
    """atap limasan bergenteng: alur genteng dari tepi ke bubungan"""
    a, b, e, f = -w/2-o, w/2+o, y0-o, y0+d+o; m = (e+f)/2; r = min((f-e)/2, (b-a)/2-.3); P = [(a, e, z), (b, e, z), (b, f, z), (a, f, z), (a+r, m, z+t), (b-r, m, z+t)]
    K.muka(P, [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], c, M); K.kotak(M, (b-a, f-e, .28), ((a+b)/2, m, z-.28), '#EDE3D0'); K.muka([(a+r-.2, m-.2, z+t), (b-r+.2, m-.2, z+t), (b-r+.2, m+.2, z+t), (a+r-.2, m+.2, z+t), (a+r, m, z+t+.3), (b-r, m, z+t+.3)], [(0, 1, 5, 4), (2, 3, 4, 5)], c2, M)
    n = max(3, int((m-e)/gerigi))
    for i in range(1, n): u = i/n; x0, x1, y, h = a+r*u, b-r*u, e+(m-e)*u, z+t*u; K.muka([(x0, y, h+.02), (x1, y, h+.02), (x1, y+.02, h+.17), (x0, y+.02, h+.17), (x1, y+gerigi*.5, h+.17+.02), (x0, y+gerigi*.5, h+.19)], [(0, 1, 2, 3), (3, 2, 4, 5)], c2, M)
def tenda(K, M, x0, x1, z, y, c1, c2='#F6EEDC', maju=2.2):
    n = max(4, round((x1-x0)/.75))
    for i in range(n): a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n; c = c1 if i % 2 else c2; K.muka([(a, y, z), (b, y, z), (b, y-maju, z-.9), (a, y-maju, z-.9), (b, y-maju, z-1.35), (a, y-maju, z-1.35)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, M)
    [K.kotak(M, (.09, .09, z-1.0), (x, y-maju+.1, 0), '#8A9196') for x in (x0+.2, x1-.2)]
def rolling(K, M, x, w, h, y, c='#AEB7BA', buka=0): K.kotak(M, (w, .14, h*(1-buka)), (x, y, h*buka), c); [K.kotak(M, (w, .20, .06), (x, y, h*buka+.42*i), '#8D979B') for i in range(1, int(h*(1-buka)/.42))]; buka and K.kotak(M, (w, .04, h*buka), (x, y+.04, 0), '#2B3338')
NAMA = [('APOTEK', '#1E8A5A'), ('KOPI KLANDASAN', '#5B3A24'), ('TOKO EMAS', '#B8871B'), ('RM. SERUMPUN', '#B8322A'), ('FOTOKOPI', '#2C6FB0'), ('OPTIK', '#2F4F8F'), ('SEAFOOD', '#1F6E8C'), ('BARBERSHOP', '#22303C'), ('TOKO BUKU', '#7A3E8E'), ('OLEH-OLEH KALTIM', '#C2571A'), ('LAUNDRY', '#2D8FBF'), ('NASI KUNING', '#D79A15'), ('SERVIS HP', '#B0303A'), ('BATIK KALTIM', '#6A2F2A')]
CAT = ['#EFE2C8', '#E3C79E', '#CFDAD2', '#D98F6B', '#E9D3C4', '#BCCDD6', '#F0DDB4', '#D7C7DB', '#C9D6B8', '#EDE8DC']
def ruko(K, M, seed):
    """deret 2-3 unit ruko, tiap unit berbeda warna, tinggi, dan muka. Lebar total 20"""
    R = random.Random(seed*7+3); n = R.choice((2, 2, 3)); w = 20/n; k0 = R.randrange(len(NAMA)); d = 13; c0 = R.randrange(len(CAT))
    for i in range(n):
        x = -10+w*(i+.5); lt = R.choice((2, 3, 3, 4)); h = 5.6+lt*4.6-4.6*0-4.6+4.6*(lt > 1)*0+ (0); h = 5.8+(lt-1)*4.7; c = CAT[(c0+i*3) % len(CAT)]; N = M@T_(x); nm, cs = NAMA[(k0+i*5) % len(NAMA)]
        K.kotak(N, (w-.05, d, h), (0, d/2, 0), c); K.kotak(N, (.5, .5, h+.5), (-w/2+.25, -.05, 0), '#EAE2D2'); K.kotak(N, (w, .5, .35), (0, -.1, 5.3), '#EAE2D2')
        K.kotak(N, (w-1, .1, 4.4), (0, -.02, .25), '#2A3940'); K.kotak(N, (w-.4, 1.6, .25), (0, -.6, 0), '#B9AE9B')
        g = R.randrange(3)
        if g == 0: [rolling(K, N, q*(w-1)/4, (w-1.4)/2, 4.3, -.10, buka=.75*(q < 0)) for q in (-1, 1)]
        elif g == 1: [K.kotak(N, (.12, .22, 4.4), (-w/2+.5+(w-1)*j/4, -.1, .25), KUSEN) for j in range(5)]; K.kotak(N, (w-1, .06, 4.2), (0, -.08, .3), KACA); K.kotak(N, (w*.5, .3, .9), (w*.12, -.3, .3), '#A5673C')
        else: K.kotak(N, (w*.55, .06, 3.4), (-w*.16, -.08, .9), KACA2); K.kotak(N, (1.8, .10, 4.0), (w*.28, -.08, .25), '#7A4B2C'); K.kotak(N, (.12, .3, .5), (w*.28-.6, -.2, 2.0), '#E8C24A')
        if R.random() < .72: tenda(K, N, -w/2+.4, w/2-.4, 5.1, -.2, R.choice(('#B4452F', '#1F6B5A', '#2F6C94', '#C98A1E', '#8E2F45')))
        K.kotak(N, (w-.8, .35, 1.45), (0, -.35, 5.75), cs); K.kotak(N, (w-.6, .25, .12), (0, -.35, 7.2), '#F6EEDC'); tulis(N, nm, min(.98, (w-1.6)/len(nm)*1.45), 0, -.55, 6.12, '#FFF6E2')
        for f in range(1, lt):
            z = 7.9+(f-1)*4.7; v = (seed+i+f) % 4
            if v == 0: nb = 3; [jendela(K, N, -w/2+w*(j+.5)/nb, z+.2, w/nb*.62, 2.3, 0, 1) for j in range(nb)]
            elif v == 1: jendela(K, N, -w*.18, z, w*.5, 2.6, 0, 3); ac(K, N, w*.33, z+.2)
            elif v == 2: K.kotak(N, (w-.6, 1.6, .25), (0, -.8, z-.6), '#EAE2D2'); pagar(K, N, -w/2+.4, w/2-.4, -1.5, z-.35, 1.25, R.choice((GELAP, '#F2EBDD', '#7A4B2C'))); [jendela(K, N, q*w*.24, z-.2, w*.3, 3.0, 0, 1, ambang=False) for q in (-1, 1)]
            else: [K.kotak(N, (.35, .5, 3.6), (-w/2+.9+(w-1.8)*j/6, -.2, z-.4), '#F2EBDD') for j in range(7)]; K.kotak(N, (w-1.6, .06, 3.0), (0, -.02, z-.1), KACA)
            K.kotak(N, (w, .4, .22), (0, -.12, z+3.45), '#EAE2D2')
        if (seed+i) % 3 == 0: atap(K, N, w, d, h, 3.6, *R.choice((('#B4512F', '#8E3B20'), ('#7E3B2A', '#5E2A1E'), ('#3C5E6E', '#2A4754'))), o=.7)
        else: K.kotak(N, (w, .4, 1.1), (0, .1, h), '#EAE2D2'); K.kotak(N, (.4, d, 1.1), (-w/2+.2, d/2, h), '#DDD3C0'); K.kotak(N, (.4, d, 1.1), (w/2-.2, d/2, h), '#DDD3C0'); toren(K, N, w*.18, 4.5, h, R.choice(('#E8772E', '#2F7FB5'))); K.kotak(N, (2.6, 2.6, 2.4), (-w*.2, 8, h), c); [K.kotak(N, (.06, .06, 2.6), (-w*.3, 3, h), '#6F7A80'), K.kotak(N, (1.6, .06, .06), (-w*.3, 3, h+2.4), '#6F7A80'), K.kotak(N, (1.1, .06, .06), (-w*.3, 3, h+2.0), '#6F7A80')]
def hotel(K, M, seed=0, nama='HOTEL PANTAI', lt=11):
    c, c2 = (('#EFE7D8', '#B96A3C'), ('#DDE4E4', '#2F6C94'), ('#F0E0C8', '#7C5236'))[seed % 3]; h = 7+lt*4.2; K.kotak(M, (24, 14, 7), (0, 8, 0), c); K.kotak(M, (20, 12, h-7), (0, 9, 7), c); K.kotak(M, (5, 1.4, h+2), (-7.5, 2.7, 0), c2)
    for f in range(lt):
        z = 7.6+f*4.2; K.kotak(M, (14.4, 1.5, .25), (2.6, 2.3, z-.5), '#F7F1E4'); K.kotak(M, (14.0, .1, 3.1), (2.6, 2.96, z-.2), KACA if f % 3 else KACA2); K.kotak(M, (14.2, .10, 1.0), (2.6, 1.6, z-.25), '#A9C6CE'); K.kotak(M, (14.4, .16, .12), (2.6, 1.6, z+.8), '#F7F1E4')
        [K.kotak(M, (.22, 1.4, 3.8), (-4.5+14.2*j/5, 2.3, z-.4), c) for j in range(6)]; [K.kotak(M, (.9, .12, 2.1), (-9.2+1.7*q, 1.96, z), KACA2) for q in range(3)]
    K.kotak(M, (13, 6, .5), (2, -1.6, 5.2), c2); [K.tiang(M, .32, 5.2, (x, -4, 0), '#F7F1E4', 10) for x in (-3.5, 7.5)]; K.kotak(M, (22, .1, 5), (0, .95, .6), KACA); [K.kotak(M, (.18, .3, 5), (-11+22*j/11, .9, .6), KUSEN) for j in range(12)]
    K.kotak(M, (20.6, 12.6, .7), (0, 9, h), '#F7F1E4'); K.kotak(M, (8, 6, 3), (2, 9, h+.7), c); tulis(M, nama, 1.9, 2.4, 2.4, h+.9, c2, .15); tulis(M, nama, .9, 2, -4.75, 5.05, '#FFF6E2')
def bank(K, M, nama='BANK KOTA', c='#2C5F8A'):
    h = 30; K.kotak(M, (20, 12, h), (0, 7, 0), '#C9D3D6'); K.kotak(M, (15, .3, h-6), (1.5, .85, 5.5), '#4E86A0')
    for j in range(11): K.kotak(M, (.28, .8, h-5), (-6+15*j/10, .7, 5), '#EEF2F1')
    for f in range(6): K.kotak(M, (15, .5, .5), (1.5, .75, 9+f*4), '#DCE4E5'); K.kotak(M, (15, .36, 1.6), (1.5, .8, 6+f*4), '#6FA3B7' if f % 2 else '#3E7690')
    K.kotak(M, (4, 1.6, h+3), (-8.2, .8, 0), c); [K.kotak(M, (2.6, .2, 1.2), (-8.2, -.05, 4+3.4*i), '#A9D2E2') for i in range(8)]; K.kotak(M, (18, 5, .6), (0, -1.5, 5), c); [K.tiang(M, .35, 5, (x, -3.5, 0), '#EEF2F1', 10) for x in (-7, 0, 7)]; K.kotak(M, (18, .1, 4.4), (0, .95, .4), KACA); tulis(M, nama, 1.2, 0, -4.1, 5.05, '#FFFFFF', .1); tulis(M, nama, 1.5, 2, .4, h-2.4, '#FFFFFF', .15)
def masjid(K, M):
    p, h = '#F4EFE2', '#2E8B74'; K.kotak(M, (20, 16, 9), (0, 9, .8), p); K.kotak(M, (24, 20, .8), (0, 8, 0), '#D8CDB8')
    for i in range(5):
        x = -8+4*i; K.kotak(M, (3.0, .1, 6), (x, .92, 1.2), '#2C5A55'); K.muka([(x-1.5, .86, 5.2)]+[(x-1.5*Co(a), .86, 5.2+2.4*S(a)**.8) for a in (pi*k/12 for k in range(1, 12))]+[(x+1.5, .86, 5.2)], [tuple(range(13))], '#2C5A55', M); [K.kotak(M, (.5, .8, 7.6), (x+q*1.85, .7, .8), p) for q in (-1, 1)]; K.kotak(M, (.12, .16, 5.6), (x, .84, 1.2), '#D9B24A')
    K.kotak(M, (20.8, 16.8, .8), (0, 9, 9.8), h); [K.kotak(M, (.8, .5, 1.0), (-9.6+1.6*i, .9, 10.6), p) for i in range(13)]; K.tiang(M, 5.0, 2.6, (0, 9, 10.6), p, 20); [K.kotak(M, (.9, .3, 1.6), (4.95*Co(a), 9+4.95*S(a), 11.1), KACA) for a in (2*pi*k/10 for k in range(10))]
    V, F, n, q = [], [], 20, 9; [V.append((r*Co(2*pi*i/n), 9+r*S(2*pi*i/n), z)) for r, z in ((5.4*(Co(u*pi/2)**.75)*(1+.12*S(u*pi)), 13.2+7.2*u**1.08) for u in (k/q for k in range(q+1))) for i in range(n)]; K.muka(V, [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(q) for i in range(n)], h, M); K.tiang(M, .14, 2.4, (0, 9, 20.3), '#D9B24A', 6); K.bola(M, .45, (0, 9, 21.6), '#D9B24A', 1, 2)
    for x in (-11.5, 11.5): K.tiang(M, 1.3, 17, (x, 2.5, 0), p, 12, 1.1); K.tiang(M, 1.9, .5, (x, 2.5, 17), h, 12); K.tiang(M, 1.0, 3.4, (x, 2.5, 17.5), p, 12); K.tiang(M, 1.3, 3.2, (x, 2.5, 20.9), h, 12, .05); K.tiang(M, 1.35, .3, (x, 2.5, 8), '#D9B24A', 12)
    tulis(M, "MASJID", 1.1, 0, .55, 8.5, '#2E8B74')
def balai(K, M):
    """Kantor Wali Kota: gedung putih bertiang tinggi, atap limasan bersusun, taman, tiang bendera"""
    p = '#F6F1E6'; K.kotak(M, (40, 16, 15), (0, 16, 1), p); K.kotak(M, (46, 22, 1), (0, 15, 0), '#D8CDB8'); K.kotak(M, (14, 6, 1), (0, 5.4, 0), '#CFC3AC'); [K.kotak(M, (14-1.2*i, 1, .25), (0, 2.2+.6*i, .25*i), '#E4DAC6') for i in range(4)]
    for f in range(3): [jendela(K, M, x, 2.4+f*4.6, 1.9, 2.7, 8, 1) for x in (-18, -14.8, -11.6, -8.4, 8.4, 11.6, 14.8, 18)]
    for f in (1, 2): K.kotak(M, (40.6, .8, .5), (0, 7.8, 1+f*4.75), '#E2D6BE')
    [K.kotak(M, (.7, .9, 15), (x, 7.7, 1), '#EDE4D2') for x in (-20, -16.4, -13.2, -10, 10, 13.2, 16.4, 20)]; K.kotak(M, (13, .2, 12), (0, 7.9, 1.5), KACA); [K.kotak(M, (.2, .4, 12), (-6+2*i, 7.8, 1.5), KUSEN) for i in range(7)]
    [(K.tiang(M, .75, 13.6, (x, 3.4, 1), p, 14), K.kotak(M, (2, 2, .6), (x, 3.4, 1), '#E2D6BE'), K.kotak(M, (2.1, 2.1, .7), (x, 3.4, 14.4), '#E2D6BE')) for x in (-6.4, -2.2, 2.2, 6.4)]; K.kotak(M, (17, 7.5, 1.6), (0, 5.6, 15.1), '#E9DFCB')
    atap(K, M, 40, 16, 16.2, 6.4, o=1.8, y0=8); atap(K, M, 15, 9, 17, 4.6, o=1.2, y0=1.8); atap(K, M, 12, 7, 22.4, 3.6, o=.8, y0=12.5); tulis(M, 'KANTOR WALI KOTA BALIKPAPAN', 1.02, 0, 1.7, 15.45, '#9A3A22', .08)
    K.kotak(M, (40, 9, .2), (0, -.6, 0), '#6FAE57'); K.kotak(M, (9, 9.4, .24), (0, -.7, 0), '#D8CDB8'); [semak(K, M@T_(x, -3.6, .15), 5, int(x)) for x in (-19, -13, 6.5, 13)]; K.tiang(M, .14, 16, (-11, 0, 0), '#E7E9E6', 8); K.kotak(M, (3.6, .08, 1.1), (-9.1, 0, 14.6), '#D3202C'); K.kotak(M, (3.6, .08, 1.1), (-9.1, 0, 13.5), '#FFFFFF')
def lapangan(K, M):
    """Lapangan Merdeka: rumput luas, jalur lari, papan nama"""
    K.kotak(M, (44, 30, .16), (0, 16, 0), '#6FB257'); K.kotak(M, (40, 1.6, .03), (0, 2.6, .17), '#C9573C'); K.kotak(M, (40, 1.6, .03), (0, 29, .17), '#C9573C'); [K.kotak(M, (1.6, 26, .03), (x, 16, .17), '#C9573C') for x in (-20, 20)]; [K.kotak(M, (38, 2.1, .02), (0, 6.5+4.2*i, .165), '#63A54D') for i in range(5)]
    K.kotak(M, (22, 1.4, 1.2), (0, -1.6, 0), '#8E9AA0'); K.kotak(M, (22.6, 1.8, .25), (0, -1.6, 1.2), '#EDE4D2'); tulis(M, 'LAPANGAN MERDEKA', 1.75, 0, -1.6, 1.55, '#D3392C', .25)
def kuda(K, M, s=1, fase=0, c='#A8743A', c2='#6E451C'):
    """kuda perunggu berlari; menghadap +x lokal"""
    N = M@Matrix.Scale(s, 4); Nb = [N@T_(-1.2, 0, 2.4)@Matrix.Rotation(-.86, 4, 'Y')@T_(1.2, 0, -2.4) if fase == 2 else N]
    def ruas(P, R, w, n=9):
        V = []
        for i, p in enumerate(P):
            t = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); a = Vector((0, 1, 0)); b = t.cross(a).normalized(); V += [p+(a*Co(q)*(R[i][0] if isinstance(R[i], tuple) else R[i])+b*S(q)*(R[i][1] if isinstance(R[i], tuple) else R[i])) for q in (2*pi*k/n for k in range(n))]
        K.muka(V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(len(P)-1) for k in range(n)]+[tuple(range(n)), tuple(range((len(P)-1)*n, len(P)*n))], w, Nb[0])
    v = lambda *a: Vector(a); ruas([v(-1.55, 0, 2.55), v(-1.25, 0, 2.72), v(-.5, 0, 2.55), v(.35, 0, 2.62), v(1.05, 0, 2.85), v(1.4, 0, 3.0)], [(.34, .40), (.52, .62), (.50, .56), (.50, .60), (.48, .66), (.34, .50)], c, 12)
    ruas([v(1.1, 0, 3.0), v(1.6, 0, 3.6), v(1.95, 0, 4.25), v(2.1, 0, 4.6)], [(.34, .56), (.27, .44), (.22, .33), (.20, .26)], c); ruas([v(1.98, 0, 4.72), v(2.35, 0, 4.62), v(2.8, 0, 4.25), v(3.0, 0, 4.05)], [(.20, .24), (.23, .30), (.16, .19), (.13, .14)], c)
    for q in (-1, 1): ruas([v(2.02, q*.13, 4.85), v(2.0, q*.15, 5.18)], [.09, .02], c, 5)
    for i in range(7): u = i/6; p = v(1.0+1.0*u, 0, 3.55+1.35*u); K.muka([(p.x-.05, 0, p.z-.5), (p.x+.25, 0, p.z), (p.x-.55, .10*(-1)**i, p.z+.10), (p.x-.75, .16*(-1)**i, p.z-.35)], [(0, 1, 2, 3)], c2, Nb[0])
    A_ = Nb[0]
    if fase == 2: Nb[0] = N; ruas([v(-1.65, 0, 2.35), v(-2.15, 0, 2.15), v(-2.45, 0, 1.3), v(-2.35, 0, .25)], [.12, .24, .24, .06], c2, 7)
    else: ruas([v(-1.6, 0, 2.95), v(-2.15, 0, 3.15), v(-2.8, 0, 2.95), v(-3.3, 0, 2.5)], [.12, .22, .20, .04], c2, 7)
    kaki = (((.95, 2.45), (1.75, 2.05), (1.95, 1.25), (2.35, 1.05)), ((.85, 2.4), (1.25, 1.55), (.75, 1.05), (.55, .75)), ((-1.2, 2.4), (-1.75, 1.6), (-2.35, 1.1), (-2.75, .62)), ((-1.05, 2.35), (-.85, 1.5), (-1.45, .85), (-1.6, .35))); kaki = kaki if fase == 0 else (((.95, 2.45), (1.55, 1.85), (1.35, 1.0), (1.7, .7)), ((.85, 2.4), (1.45, 2.0), (1.95, 1.45), (2.3, 1.55)), ((-1.2, 2.4), (-1.35, 1.45), (-2.0, .85), (-2.2, .3)), ((-1.05, 2.35), (-1.6, 1.7), (-2.1, 1.05), (-2.6, .9)))
    if fase == 2: kaki = (((.95, 2.45), (1.85, 2.2), (2.15, 1.45), (2.6, 1.25)), ((.85, 2.4), (1.7, 1.75), (1.55, 1.0), (1.85, .72)), ((-1.2, 2.5), (-.55, 1.65), (-1.35, .95), (-1.05, .2)), ((-1.1, 2.5), (-.75, 1.6), (-1.6, .95), (-1.4, .2)))
    for i, P in enumerate(kaki): Nb[0] = A_ if i < 2 else N; y = .27*(1 if i % 2 else -1); ruas([v(a, y, b) for a, b in P], [.30, .18, .115, .10], c, 7); a, b = P[-1]; K.kotak(Nb[0], (.30, .24, .16), (a+.05, y, b-.12), c2)
def bsb(K, M):
    """Mall BSB menurut foto udara: gerbang kanopi putih bersirip dengan kuda perunggu melompat keluar, pelataran, menara kaca hijau melebar di bawah. Lebar 84"""
    pt, ab = '#F2F1EC', '#AEB8BD'; K.kotak(M, (84, 24, .10), (0, 11, 0), '#66727A')
    # gedung utama: bidang putih, kaca hijau lengkung yang melebar di bawah, hotel berjendela kotak
    K.kotak(M, (46, 18, 34), (-6, 35, 0), pt); K.kotak(M, (47, 19, 1.2), (-6, 35, 34), ab); K.kotak(M, (12, 10, 4), (-6, 36, 35.2), ab)
    n, m_ = 16, 12; lb = lambda u: 6.6+5.2*max(0, 1-u*2.6)**2; P = lambda k, j: (lambda q, u: (-12-lb(u)*Co(q), 26-lb(u)*.62*S(q), 7+27*u))(pi*k/n, j/m_)
    K.muka([P(k, j) for j in range(m_+1) for k in range(n+1)], [(j*(n+1)+k, j*(n+1)+k+1, (j+1)*(n+1)+k+1, (j+1)*(n+1)+k) for j in range(m_) for k in range(n)], '#2C5A55', M)
    def bilah(a, b, w, c=pt): a, b = Vector(a), Vector(b); d = (b-a).normalized(); u = Vector((0, -1, 0)); v = d.cross(u); v = v.normalized() if v.length > .1 else Vector((1, 0, 0)); u = v.cross(d); K.muka([(q+v*i*w+u*j*w)[:] for q in (a, b) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], c, M)
    [bilah(P(k, j), P(k, j+1), .10) for k in range(0, n+1, 2) for j in range(m_)]; [bilah(P(k, j), P(k+1, j), .09) for j in range(0, m_+1, 1) for k in range(n)]
    K.kotak(M, (27, 9, 1.3), (-12, 21.6, 6.2), ab); K.kotak(M, (28, 9.8, .5), (-12, 21.6, 7.5), pt); [bilah((x*1.0-12, 17.4, 0), (x*.86-12, 18.4, 6.3), .55, ab) for x in (-12, -6, 6, 12)]; K.kotak(M, (22, .3, 5.4), (-12, 24.6, .3), KACA); K.bola(M, 1.5, (-12, 17.0, 9.0), '#D3392C', 3, 3); tulis(M, 'e-Walk', 2.5, -5.6, 16.6, 7.9, '#D3392C', .25)
    for f in range(8):
        for i in range(6): x, z = 1.4+2.75*i, 8.8+3.05*f; K.kotak(M, (1.75, .3, 1.75), (x, 25.95, z), '#3E7690'); K.kotak(M, (2.1, .5, .22), (x, 25.8, z-.22), ab); K.kotak(M, (.12, .5, 1.75), (x, 25.85, z), pt)
        [K.kotak(M, (1.3, .3, 1.5), (-27+2.6*i, 25.95, 8.8+3.05*f), '#3E7690' if (f*3+i) % 4 else '#5FA3A0') for i in range(3) if f < 7]
    [K.kotak(M, (2.4, .4, 3.2), (1.6+2.4*i, 25.8, .8+3.3*j), ('#2F6C94', pt, '#7FB4D0')[(i+j) % 3]) for i in range(7) for j in range(2)]; tulis(M, 'BSB', 5.4, -12, 25.0, 35.6, '#C8322A', .6)
    # sayap kanan: mal panjang, papan biru; kiri: gedung kotak-kotak toska
    K.kotak(M, (25, 16, 17), (30, 36, 0), pt); K.kotak(M, (25.8, 17, .9), (30, 36, 17), ab); [K.kotak(M, (2.3, .4, 2.4), (19.2+2.45*i, 27.9, 1+2.5*j), ('#2F6C94', pt, '#7FB4D0', ab)[(i*2+j) % 4]) for i in range(10) for j in range(5)]; K.kotak(M, (18, 2.4, 1.0), (30, 27, 5.8), '#D9A62E'); tulis(M, 'PENTACITY', 2.3, 30, 27.2, 14.0, '#2F6C94', .25)
    K.kotak(M, (13, 14, 27), (-36, 40, 0), pt); [K.kotak(M, (1.5, .3, 1.9), (-41+2.0*i, 32.9, 3+2.3*f), ('#5FA3A0', '#3E7690', ab)[(i*2+f) % 3]) for i in range(6) for f in range(10)]; K.kotak(M, (4.4, 14.4, 31), (-36, 40, 0), '#B4324A')
    # gerbang: pilar putih, kanopi, sirip melengkung ke arah jalan, kuda di pulau tiap lajur
    K.kotak(M, (80, 4.6, .55), (0, 6.6, 6.6), pt); [K.kotak(M, (80, .16, .30), (0, 4.6+.55*i, 7.15), '#E1E4E2') for i in range(8)]; X = (-34, -20.4, -6.8, 6.8, 20.4, 34)
    for i, x in enumerate(X):
        K.kotak(M, (2.0, 2.6, 10.2), (x+5.2, 7.4, 0), pt); K.kotak(M, (2.4, 3.0, .4), (x+5.2, 7.4, 10.2), ab); K.kotak(M, (3.0, 12.5, .42), (x, 4.4, 0), '#8E9AA0'); K.kotak(M, (2.5, 12.0, .10), (x, 4.4, .42), '#6FB257'); [K.kotak(M, (.62, .34, .44), (x-1.2+.8*j, -1.9, .02), ('#E8B21E', '#22282C')[j % 2]) for j in range(4)]; [K.kotak(M, (.34, .8, .44), (x+sg*1.52, -1.2+.95*j, .02), ('#E8B21E', '#22282C')[j % 2]) for j in range(13) for sg in (-1, 1)]
        for j in range(18):                                                                 # rumpun pipa putih: naik dari tanah lalu mekar ke arah jalan
            q_ = (j%9)/8*2-1; la = j//9; B_ = [(x+q_*(.75+.25*u+3.0*max(0, u-.42)**1.5), 4.6-.55*la-(8.6-1.1*la-1.2*abs(q_))*max(0, u-.36)**1.35*1.75, (.5+6.6*min(1, u/.62)**.85+2.1*max(0, u-.5)-.45*la)) for u in (q/9 for q in range(10))]; [bilah(B_[q], B_[q+1], .115) for q in range(9)]
        K.kotak(M, (1.7, 2.6, 2.7), (x, 8.2, .5), '#EDE4D2'); K.kotak(M, (1.8, 1.6, 1.1), (x, 8.0, 1.6), KACA); K.kotak(M, (2.3, 3.2, .25), (x, 8.2, 3.2), '#D3392C')
        K.kotak(M, (2.4, 5.6, .35), (x, 3.0, 8.0), pt); K.kotak(M, (2.0, 4.8, .3), (x, 3.0, 8.35), '#3A2A1C'); K.kotak(M, (.5, 2.6, 1.4), (x, 5.2, 6.7), pt); kuda(K, M@T_(x, 2.5, 8.6, -pi/2+.45), 1.32, 2, '#3A2A1C', '#2A1E14'); semak(K, M@T_(x-.4, -.6, .5), 2, i)
    [palem(K, M@T_(x, 13.5, .1), .62, int(x)) for x in (-29, -1, 11, 27)]; K.kotak(M, (17, .8, 1.0), (27.2, 11.6, 0), '#7F8C92'); tulis(M, 'BALIKPAPAN', 2.5, 27.2, 11.4, 1.0, '#2F78B8', .3)
def plaza(K, M):
    """Balikpapan Plaza: mal lama bertingkat dengan papan besar"""
    K.kotak(M, (42, 18, 22), (0, 10, 0), '#E4DCCB'); K.kotak(M, (13, 2.4, 25), (-11, .4, 0), '#B8322A'); K.kotak(M, (24, .3, 13), (7.5, .85, 6.5), KACA)
    for i in range(9): K.kotak(M, (.3, .8, 13.6), (-4.5+3*i, .7, 6.4), '#F7F1E4')
    for f in range(4): K.kotak(M, (24.4, .9, .5), (7.5, .7, 6+4.4*f), '#F7F1E4')
    for i, c in enumerate(('#2F8FD0', '#E8A62E', '#35A66B')): K.kotak(M, (5.6, .5, 6.8), (1.2+7.0*i, .2, 13.4), c); K.kotak(M, (4.8, .55, 1.0), (1.2+7.0*i, .15, 14.2), '#FFF6E2'); K.bola(M@T_(1.2+7.0*i, 0, 17.6), 1.3, (0, 0, 0), '#FFF6E2', i, 2)
    [K.kotak(M, (9, .4, 1.6), (-11, -.9, 5+4*i), '#F2D9C8' if i % 2 else '#D9695A') for i in range(4)]; K.kotak(M, (42, 4, .7), (0, -1.0, 5.2), '#F7F1E4'); K.kotak(M, (40, .2, 4.4), (0, .9, .5), KACA2); [K.kotak(M, (.5, .7, 5), (-20+4*i, .7, .2), '#F7F1E4') for i in range(11)]; tulis(M, 'BALIKPAPAN PLAZA', 1.9, 3, -3.05, 6.05, '#B8322A', .3); K.kotak(M, (42.6, 18.6, 1), (0, 10, 22), '#CFC5B1'); toren(K, M, 12, 8, 23); toren(K, M, 15, 8, 23)
def warung(K, M, seed=0):
    """deret lapak pantai"""
    for i, (c, n) in enumerate((('#2F6C94', 'PISANG GAPIT'), ('#C98A1E', 'ES KELAPA'), ('#B4452F', 'JAGUNG BAKAR'))): N = M@T_(-6.5+6.5*i, 1); K.kotak(N, (4.6, 2.2, 2.1), (0, 0, 0), '#A5673C'); K.kotak(N, (4.8, 2.4, .2), (0, 0, 2.1), '#E9D6B4'); [K.kotak(N, (.14, .14, 5), (x, y, 0), '#7A4B2C') for x in (-2.4, 2.4) for y in (-1.4, 1.6)]; tenda(K, N, -2.7, 2.7, 5.4, 1.9, c, maju=3.6); K.kotak(N, (4.2, .1, .9), (0, -1.2, .8), c); tulis(N, n, .52, 0, -1.28, 1.02, '#FFF6E2', .04); [K.bola(N, .32, (-1.6+.7*j, -.2, 2.55), ('#7BA83C', '#E8C24A', '#C98A1E')[i], j, 2) for j in range(5)]
# ---------------------------------------------------------------- jalan dan taman
def pohon(K, M, s=1, seed=0, bak=True):
    """trembesi: batang bercabang, tajuk lebar berlapis"""
    R = random.Random(seed)
    if bak: K.kotak(M, (2.6, 2.6, .4), (0, 0, 0), '#8E9AA0'); K.kotak(M, (2.2, 2.2, .12), (0, 0, .38), J.HJ2)
    K.tiang(M, .42*s, 4.2*s, (0, 0, .3), '#6E4A33', 8, .28*s)
    for a in range(4): b = a*pi/2+R.random(); K.muka([(q[0]*s, q[1]*s, q[2]*s) for q in ((-.12, 0, 4.0), (.12, 0, 4.0), (.10+2.2*Co(b), 2.2*S(b), 6.1), (-.10+2.2*Co(b), 2.2*S(b), 6.1), (0, .2, 4.0))], [(0, 1, 2, 3), (1, 4, 2), (4, 0, 3)], '#6E4A33', M)
    for i in range(9): a = i*2.4+R.random(); r = (.6+2.4*(i/9)**.6)*s; K.bola(M, R.uniform(1.25, 1.7)*s, (r*Co(a), r*S(a), (6.9-.16*i+R.uniform(-.2, .3))*s), ('#4E8F4F', '#6FAA4C', '#3F7E55', '#83B858')[(i+seed) % 4], seed+i, 2, .72)
def palem(K, M, s=1, seed=0):
    R = random.Random(seed); V = []; n = 8; l = R.uniform(-.8, .8)
    for i in range(9): u = i/8; V += [((l*u*u+(.34-.16*u)*Co(2*pi*k/n))*s, (.34-.16*u)*S(2*pi*k/n)*s, 10*u*s) for k in range(n)]
    K.muka(V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(8) for k in range(n)], '#94775A', M); [K.tiang(M, (.36-.17*u)*s, .10*s, (l*u*u*s, 0, 10*u*s), '#7A5F45', 8) for u in (.15, .3, .45, .6, .75)]; [K.bola(M, .3*s, ((l+.35*Co(a))*s, .35*S(a)*s, 9.7*s), '#C98A3A', 1) for a in (0, 2.1, 4.2)]
    for i in range(12):
        a = i*2.4; Lp = R.uniform(3.4, 4.2); P = [(l+Co(a)*Lp*u, S(a)*Lp*u, 10+1.5*S(u*2.3)-2.4*u*u) for u in (k/7 for k in range(8))]; nx, ny = -S(a), Co(a); V = []
        for k, p in enumerate(P): w = .62*S(pi*min(1, .14+k/7*.86))**.8; V += [((p[0]+nx*w)*s, (p[1]+ny*w)*s, (p[2]-.28*w)*s), (p[0]*s, p[1]*s, (p[2]+.05)*s), ((p[0]-nx*w)*s, (p[1]-ny*w)*s, (p[2]-.28*w)*s)]
        K.muka(V, [q for k in range(7) for q in ((3*k, 3*k+1, 3*k+4, 3*k+3), (3*k+1, 3*k+2, 3*k+5, 3*k+4))], ('#4E9A3F', '#6BB04A', '#3C8436')[i % 3], M)
def lampu(K, M, dua=True):
    K.tiang(M, .24, 1.2, (0, 0, 0), '#3A4850', 8); K.tiang(M, .15, 13, (0, 0, 0), '#4A5A63', 8, .10)
    for q in ((-1, 1) if dua else (1,)): K.kotak(M, (.14, 3.6, .14), (0, q*1.8, 13), '#4A5A63'); K.kotak(M, (.5, 1.5, .22), (0, q*3.6, 12.9), '#5B6B74'); K.kotak(M, (.36, 1.2, .06), (0, q*3.6, 12.84), '#FFF1C2')
    if dua: [K.kotak(M, (.08, 1.3, 3.0), (0, q*1.0, 7.2), c) for q, c in ((-1, '#D3392C'), (1, '#F0B52C'))]
def rambu(K, M, t='Jl. Jend. Sudirman'): K.tiang(M, .16, 9.6, (0, 0, 0), '#8A979C', 8); K.kotak(M, (.3, 5.4, .3), (0, -2.6, 9.0), '#8A979C'); K.kotak(M, (.14, 6.2, 2.4), (-.2, -3.6, 7.6), '#1E7A4C'); K.kotak(M, (.16, 5.9, 2.1), (-.215, -3.6, 7.75), '#1E7A4C'); tulis(M@Matrix.Rotation(-pi/2, 4, 'Z'), t, .62, 3.6, -.32, 8.85, '#FFFFFF', .02, w=800); tulis(M@Matrix.Rotation(-pi/2, 4, 'Z'), 'BALIKPAPAN', .5, 3.6, -.32, 8.05, '#FFFFFF', .02, w=800)
def halte(K, M): K.kotak(M, (8, 2.6, .25), (0, .4, 4.6), '#2F6C94'); K.kotak(M, (8, .12, 3.0), (0, 1.5, 1.2), '#A9CBD6'); [K.kotak(M, (.18, .18, 4.6), (x, 1.5, 0), '#4A5A63') for x in (-3.8, 0, 3.8)]; K.kotak(M, (6.4, .8, .16), (0, .8, 1.1), '#A5673C'); tulis(M, 'HALTE', .6, 0, -.95, 4.65, '#FFF6E2', .04)
def motor(K, M, c): [K.tiang(M@Matrix.Translation((x, 0, .62))@Matrix.Rotation(pi/2, 4, 'X'), .62, .22, (0, 0, -.11), '#1B1E24', 14) for x in (-1.3, 1.3)]; [K.tiang(M@Matrix.Translation((x, 0, .62))@Matrix.Rotation(pi/2, 4, 'X'), .34, .26, (0, 0, -.13), '#AEB7BA', 10) for x in (-1.3, 1.3)]; K.kotak(M, (1.7, .46, .55), (-.4, 0, .85), c); K.kotak(M, (1.5, .5, .16), (-.45, 0, 1.4), '#22252B'); K.muka([(.55, -.24, .8), (.55, .24, .8), (1.0, .26, 1.9), (1.0, -.26, 1.9), (.75, .24, 1.9), (.75, -.24, 1.9)], [(0, 1, 2, 3), (0, 5, 4, 1), (3, 2, 4, 5)], c, M); K.kotak(M, (.10, 1.3, .10), (.75, 0, 2.05), '#22252B'); K.kotak(M, (.1, .3, .24), (1.05, 0, 1.6), '#FFF1C2')
def orang(K, M, baju, celana='#2B3340', rambut='#1D1712', kulit='#C98F66', s=1.0, pose=0):
    """pejalan kaki berproporsi sederhana"""
    N = M@Matrix.Scale(s, 4); [K.tiang(N, .19, 1.55, (x, y*pose, 0), celana, 8, .24) for x, y in ((-.22, .25), (.22, -.25))]; [K.kotak(N, (.26, .5, .16), (x, y*pose-.08, 0), '#2A2D33') for x, y in ((-.22, .25), (.22, -.25))]; K.tiang(N, .40, 1.35, (0, 0, 1.5), baju, 10, .46); K.tiang(N, .46, .25, (0, 0, 2.85), baju, 10, .18); K.bola(N, .44, (0, 0, 3.5), kulit, 1, 2, 1.1); K.bola(N, .47, (0, .08, 3.66), rambut, 2, 2, .95)
    for q in (-1, 1): K.muka([(q*.46, -.12, 2.85), (q*.46, .12, 2.85), (q*.66, .10-.25*pose*q, 1.75), (q*.66, -.10-.25*pose*q, 1.75), (q*.64, 0, 2.85), (q*.84, -.25*pose*q, 1.75)], [(0, 1, 2, 3), (1, 4, 5, 2), (4, 0, 3, 5)], baju, N); K.bola(N, .13, (q*.74, -.25*pose*q, 1.66), kulit, 3)
# bangunan Jalan Sudirman menurut rekaman udara
def lengkung(K, M, cx, cy, r, a0, a1, z0, z1, c, n=20, t=0):
    P = [(cx+r*Co(a0+(a1-a0)*k/n), cy+r*S(a0+(a1-a0)*k/n)) for k in range(n+1)]; K.muka([(x, y, z) for x, y in P for z in (z0, z1)], [(2*k, 2*k+2, 2*k+3, 2*k+1) for k in range(n)], c, M); return P
def dealer(K, M):
    """Dealer Daihatsu: ruang pamer putih memanjang berkaca penuh, sudut kaca melengkung, garis merah, kanopi putih, tiang papan nama merah, tempat parkir. Lebar 60"""
    p, ab = '#F2F1EC', '#AEB8BD'; K.kotak(M, (60, 34, .10), (0, 16, 0), '#66727A'); [K.kotak(M, (.14, 5.4, .02), (-20+3.5*i, 3.6, .10), '#F7F3E6') for i in range(11)]; K.kotak(M, (60, .9, .5), (0, .1, 0), '#7F8C92'); [semak(K, M@T_(-28+6*i, .1, .45), 6, i) for i in range(9) if i not in (4, 5)]
    K.kotak(M, (46, 15, 7.6), (5, 23, 0), p); K.kotak(M, (46.6, 15.8, .8), (5, 23, 7.6), ab); K.kotak(M, (40, .3, 5.0), (3, 15.4, .5), KACA); [K.kotak(M, (.18, .45, 5.2), (-17+2.5*i, 15.3, .45), p) for i in range(17)]; K.kotak(M, (40, .4, .16), (3, 15.3, 2.8), p); K.kotak(M, (46, .5, .55), (5, 15.2, 5.75), '#D3202C'); K.kotak(M, (46, .4, 1.5), (5, 15.25, 6.35), p)
    K.kotak(M, (9, 16, 13), (25.5, 23, 0), p); K.kotak(M, (9.4, 16.4, .5), (25.5, 23, 13), ab); K.kotak(M, (6.6, .3, 9.4), (25.5, 14.9, .6), KACA); [K.kotak(M, (.16, .5, 9.6), (22.4+1.55*i, 14.85, .5), p) for i in range(5)]
    for x in (-3, 14): K.kotak(M, (7.6, 6.0, .7), (x, 12.6, 5.6), p); [K.kotak(M, (.5, .5, 5.6), (x+q, 10.0, 0), p) for q in (-3.4, 3.4)]; K.kotak(M, (7.7, .12, .22), (x, 9.55, 5.84), '#D3202C')
    lengkung(K, M, -20, 20, 7.4, pi*.55, pi*1.75, .5, 8.4, KACA2, 30); lengkung(K, M, -20, 20, 7.9, 0, 2*pi, 8.4, 10.0, p, 40); K.tiang(M, 7.9, .3, (-20, 20, 9.7), ab, 40); K.tiang(M, 7.8, .5, (-20, 20, 0), ab, 40)
    for k in range(17): a = pi*(.55+1.2*k/16); K.kotak(M@T_(-20+7.45*Co(a), 20+7.45*S(a)), (.2, .2, 8.2), (0, 0, .4), p)
    lengkung(K, M, -20, 20, 8.0, 0, 2*pi, 8.5, 8.85, '#D3202C', 40); tulis(M, 'DAIHATSU', 1.25, -20, 11.65, 8.98, '#D3202C', .18, w=900); tulis(M, 'DAIHATSU  BALIKPAPAN', .95, 5, 14.95, 6.72, '#2E3338', .06)
    for x in (-27.6, -24.4): K.kotak(M, (.42, .42, 10.4), (x, 2.4, 0), '#8A979C')                                    # papan nama merah
    K.kotak(M, (4.6, .7, 3.2), (-26, 2.4, 7.4), '#D3202C'); K.kotak(M, (4.6, .72, 1.3), (-26, 2.4, 6.1), p); tulis(M, 'DAIHATSU', .72, -26, 2.0, 6.5, '#2E3338', .03)
    q = tulis(M, 'D', 2.7, -26.2, 2.0, 8.05, '#FFFFFF', .05); q.data.shear = .35
    K.kotak(M, (7, 5, .18), (17, 4.6, 3.2), '#D3202C'); [K.kotak(M, (.14, .14, 3.2), (17+x, 4.6+y, 0), '#8A979C') for x in (-3.3, 3.3) for y in (-2.3, 2.3)]; [(K.tiang(M, .10, 6.2, (-14+7*i, .6, .4), '#8A979C', 8), K.kotak(M, (1.3, .06, 3.6), (-13.3+7*i, .6, 2.7), ('#D3202C', '#F2F1EC')[i % 2])) for i in range(3)]
def merah_marun(K, M):
    """gedung parkir kuning gading beratap merah marun. Lebar 30"""
    k, a_ = '#E3CFA4', '#D08A2E'; K.kotak(M, (28, 22, 23), (0, 13, 0), k); K.kotak(M, (28.4, 22.4, 4.4), (0, 13, 0), a_)
    for f in range(4):
        z = 5.6+4.4*f; [K.kotak(M, (5.6, .5, 1.7), (-10.2+6.8*i, 1.9, z+.9), '#2E3338') for i in range(4)]; K.kotak(M, (28.6, .7, .5), (0, 1.8, z), '#F2EBDD')
    [K.kotak(M, (.7, 1.0, 19), (-13.6+6.8*i, 1.7, 4.4), '#C6B699') for i in range(5)]; K.kotak(M, (28.6, 22.6, 1.2), (0, 13, 23), '#F2EBDD'); atap(K, M, 28, 22, 24.2, 7.5, '#8E2F3C', '#6E2430', 1.6, y0=2); K.kotak(M, (12, 3, .4), (0, 0, 4.2), '#F2EBDD'); [toko_ for toko_ in (K.kotak(M, (5.4, .2, 3.0), (-9+6*i, 1.75, .4), KACA) for i in range(4))]
def masjid(K, M):
    """masjid putih bersudut merah dengan kubah emas dan menara. Lebar 28"""
    p = '#F2F1EC'; K.kotak(M, (22, 20, 10), (0, 13, .6), p); K.kotak(M, (26, 25, .6), (0, 12, 0), '#D8CDB8'); K.kotak(M, (22.8, 20.8, .8), (0, 13, 10.6), p); [K.kotak(M, (2.6, .4, 9.6), (x, 2.9, .7), '#B4413A') for x in (-9.6, 9.6)]; K.kotak(M, (13, .5, 8.0), (0, 2.85, .6), '#C6B699')
    for i in range(5): x = -5+2.5*i; K.muka([(x-.8, 2.5, 5.2)]+[(x-.8*Co(a), 2.5, 5.2+1.5*S(a)) for a in (pi*k/12 for k in range(1, 12))]+[(x+.8, 2.5, 5.2), (x+.8, 2.5, .9), (x-.8, 2.5, .9)], [tuple(range(15))], '#2C5A55', M)
    n, q = 26, 12; K.tiang(M, 4.0, 1.6, (0, 13, 11.4), p, 26); K.muka([(r*Co(2*pi*i/n), 13+r*S(2*pi*i/n), z) for r, z in ((4.3*max(.02, Co(u*pi/2)**.7)*(1+.10*S(u*pi)), 12.9+5.6*u) for u in (k/q for k in range(q+1))) for i in range(n)], [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(q) for i in range(n)], '#D9A43A', M); K.tiang(M, .12, 1.8, (0, 13, 18.4), '#D9A43A', 8)
    K.tiang(M, 1.2, 21, (12.2, 3, 0), p, 14, 1.0); [K.tiang(M, 1.7, .5, (12.2, 3, z), '#B4413A', 14) for z in (9, 21)]; K.tiang(M, .9, 3.4, (12.2, 3, 21.5), p, 14); K.tiang(M, 1.1, 2.6, (12.2, 3, 24.9), '#D9A43A', 14, .05); tulis(M, 'MASJID', 1.3, 0, 2.55, 8.9, '#8C5A1E', .08)
def menara_biru(K, M, seed=0):
    """kantor bersirip tegak abu-biru dengan bidang kuning. Lebar 24"""
    K.kotak(M, (22, 18, 6), (0, 12, 0), '#AEB8BD'); K.kotak(M, (17, 15, 30), (0, 13, 6), '#3E7690'); [K.kotak(M, (.45, .8, 29), (-8.2+1.17*i, 5.2, 6.5), '#D5DBDD' if i % 3 else '#8A979C') for i in range(15)]; [K.kotak(M, (17.3, .5, .3), (0, 5.3, 9.6+3.4*f), '#AEB8BD') for f in range(8)]; K.kotak(M, (1.2, 4, 31), (8.9, 6.4, 6), '#E2B33C'); K.kotak(M, (18, 16, 1), (0, 13, 36), '#F2F1EC'); K.kotak(M, (9, 5, .6), (3, .6, 5.0), '#2C4E9C'); [K.kotak(M, (.4, .4, 5), (x, -1.2, 0), '#8A979C') for x in (-1, 7)]; K.kotak(M, (14, .3, 3.6), (-2, 2.85, .5), KACA)
def merah_besar(K, M):
    """toko besar serba merah dengan sayap kuning. Lebar 36"""
    K.kotak(M, (22, 24, 15), (-6, 14, 0), '#C9222C'); K.kotak(M, (22.6, 24.6, .8), (-6, 14, 15), '#A81C26'); K.kotak(M, (12, 20, 11), (11, 14, 0), '#E8C93A'); K.kotak(M, (12.4, 20.4, .6), (11, 14, 11), '#F2F1EC'); [K.kotak(M, (.3, .5, 14), (-16+2.2*i, 1.9, .6), '#A81C26') for i in range(10)]; K.kotak(M, (19, .4, 3.8), (-6, 1.8, .4), KACA); [K.kotak(M, (3, .4, 2.4), (7.4+3.6*i, 3.8, z), KACA2) for i in range(3) for z in (1.0, 6.4)]; tenda(K, M, -16, 5, 4.6, 1.8, '#F2F1EC', maju=2.2); tulis(M, 'PASAR SUDIRMAN', 1.5, -6, 1.6, 10.4, '#FFF6E2', .15)
def hotel_abu(K, M):
    """hotel abu muda bertingkat undak dengan jendela biru dan podium lengkung. Lebar 44"""
    p = '#D5DBDD'; K.kotak(M, (42, 20, 5.2), (0, 14, 0), '#F2F1EC'); lengkung(K, M, 0, 16, 21, pi*1.12, pi*1.88, 3.4, 5.6, '#F2F1EC', 30); tulis(M, 'HOTEL SUDIRMAN', 1.5, 0, -5.4, 4.0, '#2F5F9C', .15)
    for x, w, y, h in ((-14, 14, 17, 22), (14, 14, 17, 22), (-5, 9, 21, 27), (5, 9, 21, 27)):
        K.kotak(M, (w, 13, h), (x, y+4, 5), p); [K.kotak(M, (w*.8/3, .3, 1.5), (x+(i-1)*w*.3, y-2.55, 7+2.9*f), '#3E7690') for i in range(3) for f in range(int((h-2)/2.9))]; K.kotak(M, (w+.5, 13.5, .7), (x, y+4, h+5), '#F2F1EC')
# letak tetap: (s tengah, sisi, bangunan, lebar). sisi +1 = kota (kiri), -1 = pantai (kanan)
PETAK = [(66, 1, balai, 48), (121, 1, dealer, 60), (174, 1, merah_marun, 30), (210, 1, menara_biru, 24), (1135, 1, dealer, 60), (150, -1, merah_besar, 36), (205, -1, hotel_abu, 44), (610, -1, merah_besar, 36), (1010, -1, hotel_abu, 44), (274, 1, bsb, 84), (60, -1, lapangan, 46), (1012, 1, masjid, 28), (1120, -1, lapangan, 46), (490, 1, masjid, 28), (420, 1, lambda K, M: hotel(K, M, 0, 'HOTEL KLANDASAN'), 27), (560, 1, lambda K, M: bank(K, M, 'BANK KALTIM'), 24), (620, 1, lambda K, M: hotel(K, M, 1, 'HOTEL MELAWAI', 8), 27), (700, 1, balai_ := (lambda K, M: hotel(K, M, 2, 'HOTEL BEKAPAI', 13)), 27), (860, 1, lambda K, M: bank(K, M, 'GEDUNG NIAGA', '#1F6B5A'), 24), (930, 1, lambda K, M: hotel(K, M, 0, 'HOTEL MANGGAR', 9), 27), (1190, 1, lambda K, M: hotel(K, M, 1, 'HOTEL KEMALA', 12), 27), (1260, 1, masjid, 28),
         (330, 1, menara_biru, 24)]
def isi_petak():
    """isi celah sisi kota dengan ruko"""
    P = [p for p in PETAK]; i = 0
    for g_ in (1, -1):
        T = sorted((s-w/2, s+w/2) for s, g, _, w in PETAK if g == g_); a = -160
        for x0, x1 in T+[(1500, 1500)]:
            while a+20.5 <= x0: P.append((a+10.2, g_, (lambda k: (lambda K, M: ruko(K, M, k)))(i), 20.4)); a += 20.5; i += 1
            a = max(a, x1)
    return P
TERBUKA = [(52, 80), (92, 152), (1104, 1168), (250, 298), (996, 1028), (478, 502)]                                 # depan bangunan penting: tanpa pohon tinggi
def kota(s0, s1, kosong=(), terbuka=(), median=True):
    K = Kumpul(); c = titik((s0+s1)/2)[0]; KJ = '#5F6B74'
    pita(K, s0, s1, -L, L, 0, KJ); pita(K, s0, s1, L, L+TR, .22, '#D9CCB4'); pita(K, s0, s1, -L-TR, -L, .22, '#D9CCB4'); pita(K, s0, s1, L+TR, L+TR+70, -.02, '#9FA79B'); pita(K, s0, s1, -L-TR-70, -L-TR, -.02, '#9FA79B'); pita(K, s0, s1, -L-TR-600, -L-TR-190, -.24, '#2F8FA6', 6)
    pita(K, s0, s1, -MED, MED, .30, '#7DB35C')
    for sg in (-1, 1):
        for o, w in ((L-.55, .09), (MED+.6, .09)): pita(K, s0, s1, sg*o-w, sg*o+w, .014, '#F7F3E6')
        for q in range(math.ceil(s0/1.7), int(s1/1.7)): cc = ('#F4EDD8', '#2E3338')[q % 2]; K.kotak(M_(q*1.7, sg*(L+.15)), (1.74, .42, .36), (0, 0, 0), cc); K.kotak(M_(q*1.7, sg*MED), (1.74, .36, .40), (0, 0, 0), cc)
        for q in range(math.ceil(s0/1.6), int(s1/1.6)):
            K.kotak(M_(q*1.6, sg*(L+3.4)), (.05, 5.6, .012), (0, 0, .222), '#C4B598'); q % 2 or K.kotak(M_(q*1.6+.8, sg*(L+3.2)), (1.55, .75, .02), (0, 0, .222), '#E2B33C')
        for o in (2.1, 4.6): pita(K, s0, s1, sg*(L+o)-.03, sg*(L+o)+.03, .235, '#C4B598')
        for q in range(math.ceil(s0/7), int(s1/7)): K.kotak(M_(q*7, sg*(MED+L)/2), (3.4, .18, .012), (0, 0, .010), '#F7F3E6')
        for q in range(math.ceil(s0/31), int(s1/31)+1): K.tiang(M_(q*31+4, sg*(L-2.2)), .95, .016, (0, 0, .006), '#4C5760', 16); K.kotak(M_(q*31+17, sg*(L-.35)), (1.6, .5, .02), (0, 0, .012), '#2E3338')
    for q in range(math.ceil((s0-20)/96), int((s1-20)/96)+1): [K.kotak(M_(q*96+20, o), (4.4, .75, .014), (0, 0, .012), '#F7F3E6') for o in [sg*(MED+.9+1.5*j) for sg in (-1, 1) for j in range(7)]]
    K.muka([(c+Vector((x, y, -.5)))[:] for x, y in ((-700, -700), (700, -700), (700, 700), (-700, 700))], [(0, 1, 2, 3)], '#8FA489')
    kosong_ = lambda s, g: any(a <= s <= b and k in (0, g) for a, b, k in kosong)
    lapang = lambda s: any(a <= s <= b for a, b in (*TERBUKA, *terbuka))
    for i in range(math.floor(s0/11), int(s1/11)+1):                                                             # median: palem, bunga, lampu
        s = i*11; M = M_(s, 0, 0, .3)
        if kosong_(s, 2): continue
        if not median and i % 3 < 2: semak(K, M_(s-1.5, 0, 0, .3), 5, i)
        elif i % 3 == 0:
            lampu(K, M)
            if MALAM[0] and not HD_: [K.muka([(3.6*r*Co(a), o+3.0*r*S(a), z) for a in (2*pi*k/28 for k in range(28))], [tuple(range(28))], c, M_(s)) for o in (-6.6, 6.6) for r, z, c in ((1.9, .0045, '#77756F'), (1.35, .0052, '#94897A'), (.8, .0058, '#B5A184'))]
        else: pohon(K, M, .84, i, False) if i % 3 == 1 else [K.bola(M, .62, (-1.8+1.2*j, 0, .45), ('#D8567A', '#E8A23C', '#6FAA4C', '#D8567A')[j % 4], i+j, 2) for j in range(4)]
    for i in range(math.floor(s0/13), int(s1/13)+1):                                                             # trotoar kota
        s = i*13+3; M = M_(s, L+1.4, 0, .22); R = random.Random(i)
        if not kosong_(s, 1):
            if lapang(s): i % 2 and J.bangku(K, M_(s, L+1.8, pi, .22))
            elif i % 2 == 0: pohon(K, M, R.uniform(.72, .9), i)
            else: J.bangku(K, M_(s, L+1.8, pi, .22)); K.tiang(M_(s+2.2, L+1.6), .4, 1.3, (0, 0, .22), '#2E7D5A', 10, .46)
            # i 29: dari kamera promo p4/p5 kepalanya menempel di atap mobil, jadi ditiadakan
            if i % 4 == 1 and i != 29 and not lapang(s+5): orang(K, M_(s+5, L+3.6, R.choice((0, pi)), .22), R.choice(('#E2673F', '#3C78C2', '#F0D28A', '#4E9B6B', '#E9E4D6')), pose=1)
            if i % 5 == 2 and not lapang(s+4): [motor(K, M_(s+3+1.5*k, L+4.6, pi/2+.25, .22), ('#C9382F', '#2C6FB0', '#2F3D4D')[k]) for k in range(3)]
        if not kosong_(s, -1):
            if i % 2 and not lapang(s): pohon(K, M_(s+6, -L-1.4, 0, .22), .78, i+50)
            i % 3 == 1 and J.bangku(K, M_(s+1, -L-1.8, 0, .22)); i % 5 == 0 and orang(K, M_(s+2, -L-3.8, R.choice((0, pi)), .22), R.choice(('#E2673F', '#8A5BB5', '#F0D28A')), pose=1); i % 4 == 2 and [motor(K, M_(s+1.5*k, -L-4.6, -pi/2+.25, .22), ('#C9382F', '#2C6FB0', '#2F3D4D')[k]) for k in range(3)]
        if i % 6 == 0 and not kosong_(s, 1) and not lapang(s+7): rambu(K, M_(s+7, L+.9, 0, .22))
        if i % 9 == 4 and not kosong_(s, 1) and not lapang(s): halte(K, M_(s, L+3.6, 0, .22))
    for s, g, f, w in isi_petak():
        if s+w/2 < s0-10 or s-w/2 > s1+10 or kosong_(s, g): continue
        f(K, M_(s, g*(L+TR+1.6), 0 if g > 0 else pi))
    for i, (d, h, w) in enumerate(((150, 46, 26), (190, 70, 22), (170, 34, 34), (230, 90, 24), (210, 52, 30))):       # gedung jauh, warna pudar
        for j in range(math.floor(s0/180)-1, int(s1/180)+2): M = M_(j*180+i*37, d, .3*i); K.kotak(M, (w, w*.8, h), (0, 0, 0), ('#B9C8CC', '#C6CFCB', '#AFC1C8')[i % 3]); [K.kotak(M, (w+.2, w*.8+.2, .9), (0, 0, 5+4.2*f), '#A3B7BF') for f in range(int((h-6)/4.2))]
    for i in range(8): M = M_((s0+s1)/2+(i-4)*60, 330+20*(i % 3)); K.bola(M, 75, (0, 0, -40), '#7FA38C', i, 2, .9)                                      # bukit di belakang kota
    return K
