"""Lima sales kumpul di Lokale: 'duduk' = di meja panjang, 'berdiri' = di depan toko waktu senja. Semua setinggi Dio.
python kumpul.py <folder> duduk,berdiri [lebar] [sampel] [lebar|tegak]"""
import grogot; from grogot import *
import ilham, iqbal; from aron import Aron; from haris import Haris; from ilham import Ilham; from iqbal import Iqbal, JEMPOL
KAM_KUMPUL = dict(duduk=dict(lebar=((-1.9, 3.4, 2.15), 6.9, 0, 8, 40), tegak=((-1.9, 3.4, 2.5), 18.2, 0, 8, 50)), berdiri=dict(lebar=((0, 0, 2.75), 11.0, 2, 1, 46), tegak=((0, 0, 3.5), 19.6, 2, 2, 50)))
CX, CY = -1.9, 3.1; KAKI = dict(kaki_ki=(-.15, -.36, 0), kaki_ka=(.15, -.36, 0), arah_ki=(0, 0, -6), arah_ka=(0, 0, 6), lutut=(0, -1, 1.2), pinggul=(0, 0, -.215))
MEJA = 1.485*.82                                                       # tinggi muka meja
DI_MEJA = dict(ki=(-.20, -.36, .905), siku_ki=(-1, .2, -.2), jempol_ki=(1, 0, .2)); DI_MEJA2 = dict(ka=(.20, -.36, .905), siku_ka=(1, .2, -.2), jempol_ka=(-1, 0, .2))
PEGANG = dict(ka=(.34, -.36, 1.14), siku_ka=(.9, .2, -.6)); CANGKIR = (.34, -.47, 1.00)
def duduk():
    K = [(-2.80, .30, 52), (-1.50, 1.38, 6), (0, 1.40, 0), (1.50, 1.38, -6), (2.80, .30, -52)]; siapkan_grogot('rapat', kumpul=K); W = lambda i, d=0: (CX+K[i][0], CY+K[i][1], 0)
    tas = ilham.ransel; ilham.ransel = lambda s: None
    Q = Iqbal(W(0), K[0][2], 1.5, tas=False); Q.pose(**dict(JEMPOL, **KAKI, ki=(-.18, -.36, .905), siku_ki=(-1, .2, -.2), jempol_ki=(1, 0, .2)), kepala_rot=(3, 0, -30))
    A = Aron(W(1), K[1][2], 1.5); A.pose(mulut='lebar', mata='sipit', **KAKI, **DI_MEJA, ka=(.46, -.22, 1.40), siku_ka=(.5, 0, -1), bentuk_ka='buka', jempol_ka=(-1, 0, 0), kepala_rot=(2, 4, 0))
    D = Tokoh('dio', W(2), 0, 1.5); D.pose(mulut='tawa', **KAKI, **DI_MEJA, **PEGANG, kepala_rot=(2, 3, 4)); gelas(CANGKIR, D.badan, s=.60)
    H = Haris(W(3), K[3][2], 1.5); H.pose(brosur=False, mulut='senyum', **KAKI, **DI_MEJA, **DI_MEJA2, kepala_rot=(2, 0, 4))
    I = Ilham(W(4), K[4][2], 1.5); I.pose(mulut='tawa', mata='senang', **KAKI, **DI_MEJA2, ki=(-.44, -.26, 1.36), siku_ki=(-.6, 0, -1), bentuk_ki='damai', jempol_ki=(1, 0, 0), kepala_rot=(2, -4, 30)); ilham.ransel = tas
    for x, y, c in ((-1.72, -.55, "#5A2F1A"), (-1.05, .45, '#B07A4A'), (1.95, .45, '#7FB06A'), (1.95, -.35, '#E2A0B8')): gelas((CX+x, CY+y, MEJA), isi=c, s=.92)
    g = empty((CX+.15, CY-.25, MEJA)); cyl(.36, .025, (0, 0, 0), mat('#FFFFFF', .2, 0, .5), g, .008, n=48)
    for i in range(6): a = 1.05*i; q = empty((.20*Co(a), .20*S(a), .075), parent=g); m = tube([(.075*Co(2*pi*k/20), .075*S(2*pi*k/20), 0) for k in range(20)], .046, mat('#D99A55', .6), q, True); m = tube([(.075*Co(2*pi*k/20), .075*S(2*pi*k/20), .013) for k in range(20)], .042, mat(('#E2447F', '#6B3A1E', '#F6E3B8', '#8FC7F0', '#6B3A1E', '#F0A020')[i], .25, 0, .6), q, True)
    for x, y, rt, c in ((-1.18, -.45, 12, '#F0A020'), (-.62, -.52, -8, '#D3222F'), (1.15, -.40, 10, '#2F9BE0')):      # brosur promo dan ponsel di meja
        g = empty((CX+x, CY+y, MEJA+.004), rt); box((.46, .64, .008), (0, 0, 0), mat('#FFFFFF', .5), g, 0); box((.43, .61, .004), (0, 0, .008), mat(c, .4, 0, .2), g, 0); text('PROMO', .12, (0, .16, .014), mat('#FFFFFF', .4), g, (0, 0, 0), depth=.002, bevel=0); hull([(u*.16, v-.10, .012+h) for h in (0, .006) for u, v in ((-1, 0), (1, 0), (1, .06), (.5, .14), (-.4, .14), (-1, .07))], mat('#FFFFFF', .4), g, 0)
    g = empty((CX+1.62, CY-.62, MEJA), 24); box((.17, .34, .025), (0, 0, 0), mat('#F0B020', .3, 0, .5), g, .01); lampu_area((CX, -4, 5.4), 4, 330, "#FFF0DC", (CX, 3, 1.8))
def berdiri():
    siapkan_grogot('depan', papan=False); X = (-2.52, -1.26, 0, 1.26, 2.52); L = dict(kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)); PG = dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1)); PG2 = dict(ka=(.27, -.12, .68), siku_ka=(1, .25, .1))
    Q = Iqbal((X[0], -1.2, 0), 8, 1.5); Q.pose(**JEMPOL, **L, kepala_rot=(0, 0, -4)); iqbal.brosur(Q)
    A = Aron((X[1], -1.2, 0), 4, 1.5); A.pose(mulut='lebar', mata='sipit', **L, **PG, ka=(.42, -.18, 1.46), siku_ka=(.6, 0, -1), bentuk_ka='buka', jempol_ka=(-1, 0, 0), kepala_rot=(0, 4, 0))
    D = Tokoh('dio', (X[2], -1.2, 0), 2, 1.5); D.pose(mulut='tawa', **L, **PG, **PEGANG, kepala_rot=(0, 3, 0)); gelas((.34, -.47, 1.00), D.badan, s=.62)
    H = Haris((X[3], -1.2, 0), -4, 1.5); H.pose(mulut='senyum', **L)
    I = Ilham((X[4], -1.2, 0), -8, 1.5); I.pose(mulut='tawa', **L, **PG, ka=(.42, -.20, 1.40), siku_ka=(.6, 0, -1), bentuk_ka='damai', jempol_ka=(-1, 0, 0), kepala_rot=(0, 5, 4)); lampu_area((-3, -8, 5.5), 3.5, 480, '#FFE2BC', (0, -1, 2))
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[2]) if len(A) > 2 else 1080; spp = int(A[3]) if len(A) > 3 else 40; v = A[4] if len(A) > 4 else 'lebar'; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','): globals()[n](); camera(*KAM_KUMPUL[n][v]); render(os.path.abspath(f'{A[0]}/kumpul_{n}_{v}.png'), w, w*9//16 if v == 'lebar' else w*16//9, spp)
