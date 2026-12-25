"""Video komedi "Joget Closing": tujuh belas gambar adegan (satu gambar per adegan utama).
python joget.py <folder> <f0,f120,...> [skala 1=1080x1920] [sampel]        # nama = frame mulai adegan"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latar, spv_kambing as SK, juragan, figuran, kafe
from spv_kambing import *
from figuran import Polisi, Kacab, OB, Figur, kain_pel, ember
_konteks = SK.konteks; SK.konteks = lambda T: type(T).jadi() if isinstance(T, Figur) else _konteks(T); BIBIR.update({Polisi: '#8E4B38', Kacab: '#B8705A', OB: '#94503C'})
MULUT_Y = {Polisi: -36}
def pose(T, v=None, **k):
    """pose + bentuk mulut bicara"""
    if v: k['mulut'] = ''
    if isinstance(T, Haris): k.setdefault('brosur', False)
    T.pose(**{**KK, **LEPAS, **k}); v and bicara(T, v, MULUT_Y.get(type(T))); return T

# ---------------------------------------------------------------- joget
def joget(u, gaya='kucing', kuat=1, **lain):
    """pose joget pada ketukan u (siklus 2 ketukan). kucing = tangan di depan dada, pinggul ke kiri-kanan (gaya video kucing);
    gantian = tangan naik turun bergantian; angkat = dua tangan melambai di atas; pompa = siku memompa; pel = satu tangan bebas"""
    s, t = S(pi*u), .5-.5*Co(2*pi*u); mir = -9*s*kuat; turun = .050+.055*t*kuat; x0 = .085*s*kuat
    d = dict(pinggul=(x0-.6*S(math.radians(mir)), 0, -turun), condong=(3, mir, 7*s*kuat), kepala_rot=(3*t, 12*s*kuat, 7*s), kaki_ki=(-.21, 0, .075*max(0, s)*kuat), kaki_ka=(.21, 0, .075*max(0, -s)*kuat), arah_ki=(-22*max(0, s), 0, -22), arah_ka=(-22*max(0, -s), 0, 22))
    if gaya == 'kucing': d |= dict(ki=(-.15, -.37, .93+.06*s), ka=(.15, -.37, .93-.06*s), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1), jempol_ki=(1, 0, .2), jempol_ka=(-1, 0, .2))
    elif gaya == 'gantian': d |= dict(ki=(-.46, -.20, 1.14+.28*s), ka=(.46, -.20, 1.14-.28*s), siku_ki=(-1, .2, -.8), siku_ka=(1, .2, -.8), bentuk_ki='jempol', bentuk_ka='jempol', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1))
    elif gaya == 'angkat': d |= dict(ki=(-.50+.07*s, -.14, 1.42+.05*s), ka=(.50+.07*s, -.14, 1.42-.05*s), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0))
    elif gaya == 'pompa': d |= dict(ki=(-.24, -.32+.12*s, 1.02-.10*s), ka=(.24, -.32-.12*s, 1.02+.10*s), siku_ki=(-1, .4, -.3), siku_ka=(1, .4, -.3), jempol_ki=(0, -.2, 1), jempol_ka=(0, -.2, 1))
    d |= lain; return d

# ---------------------------------------------------------------- properti
def spk_(parent, loc, rot=(0, 0, 0), s=1, unit='1 UNIT'):
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; box((.46, .006, .62), (0, 0, -.31), mat('#FDFDFB', .6), G, 0); y = -.0045; t = lambda q, z, x, h, c='#1A2230', a='CENTER', w=900: text(q, z, (x, y, h), mat(c, .5), G, (90, 0, 0), .0006, w=w, align=a, bevel=0)
    box((.46, .002, .13), (0, y+.001, .18), mat(MERAH, .5), G, 0); t('SPK', .115, 0, .203, 'white'); t(unit, .085, 0, .07, '#1F4FA8'); [box((.38 if i % 2 else .32, .001, .012), (0 if i % 2 else -.03, y, .01-.045*i), mat('#AEB5BF', .7), G, 0) for i in range(3)]; tokoh.selang([Vector((.02+.028*i, y-.002, -.20+.035*S(i*1.9))) for i in range(6)], [.006]*6, mat('#1F4FA8', .5), G, 3); return G
def kerucut(loc):
    G = empty(loc); o = mat('#F2641F', .4, 0, .3); box((.62, .62, .06), (0, 0, 0), o, G, .02); cyl(.23, .95, (0, 0, .05), o, G, 0, n=40, r2=.05); [cyl(a, .15, (0, 0, z), mat('white', .4), G, 0, n=40, r2=b) for a, b, z in ((.193, .164, .30), (.137, .108, .60))]
def ponsel(parent, loc, rot=(0, 0, 0), s=1):
    """HP polos, layar menghadap ke tokoh, punggung ke penonton"""
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]; box((.20, .024, .40), (0, 0, -.20), mat('#2B6FE0', .22, .1, .8), G, .010); box((.175, .003, .365), (0, .0125, -.182), mat('#EAF6FF', .3, emit=2.5), G, 0); box((.085, .010, .085), (-.045, -.014, .095), mat('#1D3F86', .25, .2, .6), G, .004)
    for x, z in ((-.063, .157), (-.063, .118), (-.026, .157)): cyl(.0145, .006, (x, -.018, z), mat('#0C0E13', .08, 0, 1), G, .001, (90, 0, 0), 20)
    return G
def kerdut(p, warna='#F7B61E', n=9, a0=0, a1=2*pi, r=(.30, .44)):
    for i in range(n): t = a0+(a1-a0)*i/max(1, n-1 if a1-a0 < 6 else n); d = Vector((Co(t), -.1, S(t))); tokoh.selang([Vector(p)+d*r[0], Vector(p)+d*r[1]], [.018, .003], mat(warna, .5, emit=.4), None, 5)
def kertas_terbang(n=9, seed=2, x=1.7, z=(3.0, 4.3)):
    R = random.Random(seed)
    for i in range(n): spk_(None, (R.uniform(-x, x), R.uniform(-.6, 1.6), R.uniform(*z)), (R.uniform(-50, 30), R.uniform(-50, 50), R.uniform(-30, 30)), .62, f'{1+i % 3} UNIT')

# ---------------------------------------------------------------- set ruang rapat
def kursi_rapat(loc, rot): kursi_kantor(loc, rot, '#8E1626', 1.02)
PX_ = 1.05                                                                              # tengah pintu
def rapat_set(pintu=0, meja=None, kursi=True):
    """ruang rapat dealer: dinding krem, lis merah, layar, pintu kayu yang bisa terbuka ke lorong. meja = y tengah meja panjang"""
    X, Y0, Y1, H = 5.4, -9, 4.6, 5.5; pt = mat(PUTIH, .85); kr = mat('#E9DFCF', .85); ky = mat('#A8744A', .45, 0, .2); kt = mat('#8A5B37', .45, 0, .2); a, b, h = PX_-.72, PX_+.72, 3.45
    bidang(-30, 30, -30, 40, -.02, mat('#6A6F78', .95)); ubin('#7E8693', (-X, X), (Y0, Y1), .9, .008, .004); ubin('#8D95A2', (-X, X), (Y0, Y1), .9, .008, .005, True)
    for x0, x1, z0, z1 in ((-X, a, 0, H), (b, X, 0, H), (a, b, h, H)): box((x1-x0, .2, z1-z0), ((x0+x1)/2, Y1+.1, z0), kr, None, 0)
    [box((.2, Y1-Y0, H), (sg*(X+.1), (Y0+Y1)/2, 0), pt, None, 0) for sg in (-1, 1)]; [box((x1-x0, .05, .34), ((x0+x1)/2, Y1-.02, 4.35), mat(MERAH, .5), None, .005) for x0, x1 in ((-X, X),)]; box((2*X, .06, .05), (0, Y1-.02, 4.27), mat('white', .5), None, 0)
    [box((x1-x0, .05, 1.15), ((x0+x1)/2, Y1-.02, .0), mat('#B98B62', .5, 0, .15), None, .005) for x0, x1 in ((-X, a-.1), (b+.1, X))]; [box((.03, .06, 1.12), (x, Y1-.03, 0), kt, None, 0) for x in [-X+.6*i for i in range(19)] if not a-.15 < x < b+.15]
    bidang(-X, X, Y0, Y1, H, mat('#F3F2EE', .9)); [box((1.9, .5, .04), (x, y, H-.05), mat('#FFF8EA', .5, emit=2.2), None, .01) for x in (-2, 2) for y in (-1.5, 2.2)]
    # kusen, daun pintu, lorong
    for x in (a-.05, b+.05): box((.14, .30, h+.07), (x, Y1+.06, 0), kt, None, .015)
    box((b-a+.24, .30, .15), (PX_, Y1+.06, h), kt, None, .015); D = empty((a, Y1+.02, 0), pintu); w = b-a; box((w-.02, .09, h-.03), (w/2, .05, .02), ky, D, .012)
    for z0, z1 in ((.25, 1.35), (1.60, 3.15)): box((w-.42, .11, z1-z0), (w/2-.05, .05, z0), mat('#BC8658', .45, 0, .2) if z0 < 1 else mat('#CFE6EE', .08, 0, .6), D, .02)
    for y in (-.02, .12): box((.05, .03, .30), (w-.13, y, 1.40), mat('#C8CDD6', .2, .95), D, .008); tokoh.selang([Vector((w-.13, y-.05*(1 if y < 0 else -1), 1.58)), Vector((w-.34, y-.05*(1 if y < 0 else -1), 1.58))], [.022]*2, mat('#C8CDD6', .2, .95), D, 6)
    text('RUANG RAPAT', .135, (PX_, Y1-.10, h+.24), mat('#2A2D33', .5), None, depth=.01, bevel=0)
    if pintu: tegak(a-3, b+3, 0, 5, Y1+3.2, mat('#FFF1D2', .9, emit=.30)); lampu_area((PX_, Y1+2.6, 4.2), 1.6, 230, '#FFE2A8', (PX_, Y1-1.5, 1)); bidang(a-3, b+3, Y1, Y1+3.2, .002, mat('#C9B394', .4))
    # layar presentasi dan jam
    T = empty((-1.65, Y1-.08, 2.95)); box((2.75, .08, 1.62), (0, 0, -.81), mat('#15171C', .25, 0, .6), T, .02); box((2.62, .01, 1.49), (0, -.045, -.745), mat('#16335F', .3, emit=.55), T, 0); text('RAPAT PENJUALAN', .185, (0, -.056, .45), mat('white', emit=1), T, depth=.002, bevel=0)
    for i, q in enumerate((.22, .34, .30, .52, .44, .78)): box((.22, .004, q), (-.95+.38*i, -.056, -.55), mat('#5FC3F0' if i < 5 else '#FFD23F', emit=.9), T, 0)
    latar.jam((3.0, Y1-.06, 3.3), 10, 10, .36); pot((2.95, 3.6, 0), 1.35, 'white'); pot((-4.4, 3.4, 0), 1.35, 'white')
    if meja is not None: meja_rapat(meja, kursi)
def meja_rapat(y=1.9, kursi=True, z=1.16, w=4.6):
    k = mat('#B9814F', .32, 0, .4); box((w, 1.15, .08), (0, y, z), k, None, .03); box((w-.5, .10, z-.05), (0, y, 0), mat('#5B4030', .5), None, .01); box((w-1.2, .10, .012), (0, y, z+.08), mat('#2B2E33', .5), None, .004)
    for i, (x, c) in enumerate(((-1.55, MERAH), (-.5, '#2F6FD0'), (.62, '#F2C21E'), (1.6, '#2F9E8F'))): box((.40, .30, .018), (x, y-.28, z+.08), mat('white', .6), None, .002, (0, 0, 8-7*i)); cyl(.055, .13, (x+.36, y-.18, z+.08), mat(c, .3, 0, .5), None, .008, n=24)
    if kursi: [kursi_rapat((x, y+1.05, 0), 0) for x in (-1.6, -.55, .55, 1.6)]
def set_rapat(**k):
    rapat_set(**k); dunia_('#EFEAE4', .36); lampu_area((0, -7.0, 5.2), 5, 330, '#FFF6EC', (0, 0, 1.6)); [lampu_area((x, y, 5.3), 2, 62, '#FFF6EC') for x in (-2.4, 2.4) for y in (-.5, 2.6)]; cahaya_(); bpy.context.scene.view_settings.exposure = -.34
def set_kantor(): set_(); cahaya_(0, -1, 2.2)
def set_jalan():
    depan(False); cahaya_depan(); bpy.context.scene.view_settings.exposure = -.16; kafe.skuter((-1.75, .75, 0), -28, '#D3122E'); kerucut((1.85, .7, 0)); kerucut((1.35, 2.3, 0)); kerucut((-.35, 2.6, 0))

# ---------------------------------------------------------------- pose pokok
def dio_awal(T, v='teriak', **k):
    """pose frame 0 = pose akhir video: pinggul ke kanan, SPK di atas"""
    d = joget(.5, 'kucing', 1.1); d |= dict(ka=(.47, -.20, 1.36), siku_ka=(1, .1, -.6), jempol_ka=(-1, 0, .2), ki=(-.16, -.37, .99), mata='lebar', alis=-.6, naik=2, keringat=2) | k; pose(T, v, **d); spk_(T.badan, (.53, -.29, 1.60), (4, 14, -6), .92); return T
SENYUM_J = dict(mata='senang', mulut='tawa')

def f0():
    """Dio joget sendiri: Pak, saya nggak bisa berhenti!"""
    set_kantor(); dio_awal(Tokoh('dio', (-.06, -.6, 0), 4, K)); kam((0, 0, 2.02), 96, 2, fok=(0, -.9, 2.4))

def f120():
    """aturan kantor: dapat SPK, badan joget sendiri; OB lewat di belakang"""
    set_kantor(); T = pose(Tokoh('dio', (-.62, -.7, 0), 10, K), **joget(1.5, 'kucing', 1.1, **SENYUM_J, ki=(-.47, -.20, 1.36), siku_ki=(-1, .1, -.6), jempol_ki=(1, 0, .2))); spk_(T.badan, (-.53, -.29, 1.60), (4, -14, 6), .92)
    A = pose(Aron((.22, 2.5, 0), -8, K), mulut='kaget', mata='lebar', lirik=(-3, -1), kepala_rot=(4, 0, -12))
    B = pose(OB((1.16, .20, 0), -12, K), mulut='senyum', mata='buka', lirik=(-2, 0), ki=(-.10, -.40, .82), siku_ki=(-1, .2, -.3), ka=(.06, -.30, 1.08), siku_ka=(1, .3, -.4), jempol_ki=(.4, .3, 1), jempol_ka=(.4, .3, 1), kaki_ki=(-.13, -.12, 0), kaki_ka=(.13, .13, .02), condong=(7, 0, 0), kepala_rot=(-4, 0, -6)); pegang_pel(B, Vector((-.10, -.46, .82)), Vector((.05, -.37, 1.10))); ember((1.72, 1.25, 0), 10, 1.4); kam((-.02, 0, 1.92), 66, 4, fok=(0, -.7, 2.2), f=.8)

def pegang_pel(B, bawah, atas, kibas=0):
    """tongkat pel lewat dua titik genggam (koordinat badan) sampai lantai"""
    bpy.context.view_layer.update(); M = B.badan.matrix_world; a, b = M @ bawah, M @ atas; d = (b-a).normalized(); return kain_pel(a-d*(a.z/d.z), d, 1.62, s=1.45, kibas=kibas)
def polisi_(P_, v=None, **k): return pose(P_, v, **{**dict(ka=(.30, -.13, .66), siku_ka=(1, .3, .2)), **k})
def f255():
    """polisi menghentikan Dio di jalan: Mas, kamu mabuk?"""
    set_jalan(); T = pose(Tokoh('dio', (-.74, -1.0, 0), 20, K), **joget(.5, 'gantian', 1.1, mulut='tawa', mata='lebar', alis=-.5, naik=2, lirik=(3, 0), keringat=2))
    polisi_(Polisi((.74, -1.0, 0), -26, K), 'u', mata='sipit', alis=.5, ki=(-.30, -.46, 1.16), siku_ki=(-1, .2, -.5), bentuk_ki='buka', jempol_ki=(1, 0, 0), kepala_rot=(5, 5, -6), condong=(5, 0, 0)); kam((0, 0, 2.05), 72, 2.5, fok=(0, -1.2, 2.3), f=.8)

def f300():
    """Dio: Closing, Pak!  polisi bengong, kakinya mulai ikut"""
    set_jalan(); T = pose(Tokoh('dio', (-.48, -1.1, 0), 12, K), 'a', **joget(1.5, 'kucing', 1.1, mata='lebar', alis=-.3, naik=3, ki=(-.47, -.22, 1.34), siku_ki=(-1, .1, -.6), jempol_ki=(1, 0, .2), ka=(.22, -.40, 1.0), bentuk_ka='jempol', jempol_ka=(0, 0, 1))); spk_(T.badan, (-.53, -.31, 1.58), (4, -10, 6), .92)
    polisi_(Polisi((.95, -.8, 0), -22, K), 'u', mata='lebar', alis=-.7, naik=3, lirik=(-3, 0), kepala_rot=(0, -8, -8), **{k: v for k, v in joget(.5, 'kucing', .7).items() if k in ('pinggul', 'condong', 'kaki_ki', 'kaki_ka', 'arah_ki', 'arah_ka')}); kam((0, 0, 2.05), 74, 2.5, fok=(0, -1.2, 2.3), f=.8)

def f390():
    """rapat: Dio! Rapat yang sopan!"""
    set_rapat(meja=-.95, kursi=False); H = pose(Hendra((1.02, .10, 0), -24, K), mulut='bentak', mata='lebar', alis=.5, urat=1, ki=(-.44, -.40, 1.18), siku_ki=(-.6, .2, -1), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), ka=(.34, -.42, .80), siku_ka=(1, .2, 0), bentuk_ka='buka', jempol_ka=(-1, 0, 0), condong=(7, 0, 0), kepala_rot=(3, 0, -4))
    T = pose(Tokoh('dio', (-.92, .15, 0), 16, K), **joget(.5, 'gantian', 1.1, mulut='gelombang', mata='lebar', alis=-.8, naik=2, lirik=(3, 0), keringat=2)); pose(Kacab((.02, 2.15, -.22), 0, K), mulut='datar', mata='sipit', alis=.2, ki=(-.14, -.40, 1.02), ka=(.14, -.40, 1.02), siku_ki=(-1, .2, -.2), siku_ka=(1, .2, -.2)); kam((0, 0, 2.10), 72, 5, fok=(0, -.3, 2.4), f=.8)

def f480():
    """Pak Hendra pamer: Bulan ini, saya sepuluh SPK, Pak"""
    set_rapat(meja=2.6); H = pose(Hendra((-.72, -.7, 0), 16, K), mulut='', mata='buka', alis=-3, ki=(-.42, -.36, 1.20), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.34, -.40, 1.16), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(-1, 0, 0), lirik=(2, 0), kepala_rot=(-5, 4, 8), condong=(-3, 0, 0)); bicara(H, 'e')
    pose(Kacab((1.0, -.35, 0), -20, K), mulut='senyum', mata='buka', lirik=(-3, 0), ki=(-.10, -.34, .96), ka=(.16, -.38, .92), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), kepala_rot=(4, 0, -6)); kam((.05, 0, 2.12), 72, 2.5, fok=(0, -1, 2.5), f=.7)

def sales_joget(u=.5, y=1.35, tengah=True, lebar=1):
    L = [(Aron, -1.42*lebar, y-.1, 8, 'angkat'), (Haris, 1.45*lebar, y-.1, -8, 'angkat')]+([(Ilham, -.52*lebar, y+.35, 4, 'angkat'), (Iqbal, .55*lebar, y+.35, -4, 'angkat')] if tengah else [])
    for i, (c, x, yy, r, g) in enumerate(L): T = c((x, yy, 0), r, K); d = joget(u+(i % 2), g, 1.15, mata='senang' if c is not Haris else 'sipit'); pose(T, 'tawa', **d)
def f555():
    """musik keras: semua joget, Pak Hendra diam"""
    set_rapat(); kertas_terbang(10, 2, 1.9, (3.5, 4.6)); sales_joget(.5, 1.5, lebar=1.36); T = pose(Tokoh('dio', (-1.16, -.55, 0), 10, K), 'tawa', **joget(1.5, 'kucing', 1.15, mata='senang', keringat=1)); pose(Kacab((1.24, -.45, 0), -10, K), 'nyengir', **joget(.5, 'pompa', 1.0, mata='senang' if 0 else 'sipit', alis=-.4))
    pose(Hendra((.0, -.25, 0), 0, K), mulut='cemberut', mata='buka', ki=(-.30, -.10, .66), ka=(.30, -.10, .66)); kam((0, 0, 1.95), 52, 12, fok=(0, -.4, 2.3), f=1)

def hendra_kaku(H, v=None, **k): return pose(H, v, **{**dict(ki=(-.29, -.10, .66), ka=(.29, -.10, .66)), **k})
def f645():
    """Kacab: Kok kamu nggak joget?"""
    set_rapat(); sales_joget(1.5, 2.1); K_ = pose(Kacab((-.72, -.7, 0), 18, K), 'o', **joget(.5, 'pompa', .8, mata='buka', alis=-.5, naik=1, lirik=(3, 0), kepala_rot=(3, 6, 14))); H = hendra_kaku(Hendra((.86, -.6, 0), -14, K), 'm', mata='lebar', alis=-6, naik=2, lirik=(-3, 1), keringat=2, kepala_rot=(0, 0, -6)); kam((0, 0, 2.15), 74, 3, fok=(0, -1, 2.5), f=.6)

def f690():
    """Pak Hendra: Jogetnya di dalam hati, Pak"""
    set_rapat(); sales_joget(.5, 2.3); H = pose(Hendra((0, -.8, 0), -6, K), mulut='', mata='buka', alis=-5, naik=1, lirik=(-3, 1), ka=(.02, -.38, .98), siku_ka=(1, .1, -.4), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.29, -.10, .66), kepala_rot=(2, 8, -4), keringat=1); bicara(H, 'i'); kam((0, 0, 2.18), 92, 2, fok=(0, -1.1, 2.6), f=.5)

def f735():
    """Pak Hendra pura-pura joget: tangan kaku seperti senam"""
    set_rapat(); H = pose(Hendra((-.08, -.6, 0), 0, K), mulut='geram', mata='lebar', alis=-5, naik=1, lirik=(3, 0), ki=(-.72, -.06, 1.12), siku_ki=(-1, 0, 1), bentuk_ki='buka', jempol_ki=(0, -.3, 1), ka=(.30, -.08, 1.62) if 0 else (.44, -.10, 1.50), siku_ka=(1, 0, -.2), bentuk_ka='buka', jempol_ka=(-1, 0, 0), condong=(0, 9, 0), pinggul=(-.10, 0, -.04), kaki_ki=(-.26, 0, 0), kaki_ka=(.22, 0, .10), arah_ka=(-10, 0, 20), kepala_rot=(0, -6, 4), keringat=3)
    pose(Tokoh('dio', (-1.42, 2.0, 0), 16, K), 'nganga', mata='lebar', lirik=(3, 0), naik=2, kepala_rot=(0, 0, 10)); pose(Aron((1.55, 1.3, 0), -16, K), mulut='kaget', mata='lebar', lirik=(-3, 0), kepala_rot=(0, 0, -10)); kam((0, 0, 2.0), 66, 3, fok=(0, -.9, 2.4), f=.7)

def f810():
    """Kacab: Itu senam lansia, Hendra"""
    set_rapat(); H = pose(Hendra((.98, 1.5, 0), -8, K), mulut='geram', mata='lebar', alis=-6, naik=2, lirik=(-3, 0), ki=(-.50, -.10, 1.40), siku_ki=(-1, 0, -.2), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.70, -.06, 1.06), siku_ka=(1, 0, 1), bentuk_ka='buka', jempol_ka=(0, -.3, 1), condong=(0, -7, 0), pinggul=(.07, 0, -.04), kaki_ki=(-.20, 0, .08), kaki_ka=(.24, 0, 0), keringat=3)
    pose(Kacab((-.72, -.95, 0), 6, K), 'a', mata='sipit', alis=.1, lirik=(2, 0), ki=(.10, -.36, .98), ka=(-.08, -.40, .93), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), kepala_rot=(2, 3, 10)); kam((.05, 0, 2.15), 76, 2.5, fok=(-.5, -1.2, 2.6), f=.6)

def ob_pel(B, u=.5, v='tawa', spk=0, **k):
    """OB joget sambil memegang pel di tangan kanan layar"""
    d = joget(u, 'kucing', 1.15); d |= dict(ka=(.46, -.26, 1.14), siku_ka=(1, .1, -.5), jempol_ka=(0, 0, 1), ki=(-.48, -.18, 1.40), siku_ki=(-1, .1, -.5), bentuk_ki='buka', jempol_ki=(1, 0, 0), mata='senang') | k; pose(B, v, **d); a = Vector((.10, -.05, 1)).normalized(); G = kain_pel(Vector((.47, -.30, 1.16))-a*.98, a, 1.62, B.badan, 1, kibas=.6)
    return B
def f870():
    """pintu terbuka, OB joget masuk"""
    set_rapat(pintu=78); B = ob_pel(OB((PX_, 2.7, 0), -6, K), 1.5); ember((PX_-1.0, 3.3, 0), 0, 1.35)
    pose(Hendra((-.52, .30, 0), 38, K), 'nganga', mata='lebar', naik=3, alis=-6, lirik=(3, 0), kepala_rot=(0, 0, 20)); kam((.42, 0, 1.95), 74, 3, fok=(PX_, 3.0, 2.2), f=.9)

def f960():
    """Kacab kaget: Kamu jual berapa?!"""
    set_rapat(pintu=78); pose(Kacab((0, -.85, 0), 6, K), 'teriak', mata='lebar', alis=-.8, naik=6, ki=(-.44, -.30, 1.30), siku_ki=(-1, .1, -.6), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.30, -.44, 1.10), siku_ka=(1, .2, -.6), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), condong=(6, 0, 0), kepala_rot=(-2, 0, 6)); pose(Hendra((-1.25, 1.3, 0), 18, K), mulut='geram', mata='lebar', alis=-6, naik=3, lirik=(3, 0)); kam((0, 0, 2.22), 92, 2, fok=(0, -1.2, 2.7), f=.5)

def f990():
    """OB: Dua belas, Pak. Sambil ngepel"""
    set_rapat(pintu=78); B = ob_pel(OB((0, -.8, 0), 0, K), .5, 'nyengir', mata='buka', alis=-.4, naik=1, bentuk_ki='kepal', ki=(-.46, -.26, 1.22))
    for i in range(12): kipas(B.badan, (-.46, -.32-.006*i, 1.28), -74+9.5*i)
    ember((1.10, -.10, 0), 10, 1.5); kam((0, 0, 1.98), 84, 2.5, fok=(0, -1.1, 2.3), f=.6)
def kipas(parent, p, a, s=.62):
    """satu lembar SPK dalam kipas; berputar di tepi bawah"""
    q = empty(p, parent=parent); q.rotation_euler = (0, math.radians(a), 0); return spk_(q, (0, 0, .27*s+.06), (0, 0, 0), s)

def f1050():
    """semua joget bersama OB"""
    set_rapat(pintu=78); kertas_terbang(14, 5, 1.9, (3.5, 4.6)); ob_pel(OB((0, -1.25, 0), 0, K), .5); sales_joget(1.5, 1.5, lebar=1.36); H = pose(Hendra((-.05, .75, 0), 0, K), 'nyengir', **joget(.5, 'angkat', .7, mata='sipit', alis=-5)); pose(Tokoh('dio', (-1.26, -.35, 0), 10, K), 'tawa', **joget(1.5, 'kucing', 1.15, mata='senang', keringat=1)); pose(Kacab((1.36, -.25, 0), -10, K), 'tawa', **joget(1.5, 'gantian', 1.1, mata='sipit', alis=-.4))
    kam((0, 0, 1.95), 52, 15, fok=(0, -.5, 2.3), f=1)

def f1125():
    """bunyi HP, musik mati, Dio membeku"""
    set_kantor(); T = dio_awal(Tokoh('dio', (-.06, -.6, 0), 4, K), 'm', lirik=(-3, -3), alis=-.8, naik=4, ki=(-.24, -.40, .99), jempol_ki=(0, 0, 1)); ponsel(T.badan, (-.20, -.485, 1.10), (14, -6, 6), .85); kam((0, 0, 2.02), 96, 2, fok=(0, -.9, 2.4))
def f1140():
    """muka Dio lemas, chat batal"""
    set_kantor(); T = pose(Tokoh('dio', (0, -.6, 0), 0, K), 'protes', mata='lebar', alis=-1.0, naik=1, lirik=(0, -3), keringat=1, ki=(-.12, -.42, .98), ka=(.14, -.40, .95), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), kepala_rot=(8, 0, 0), condong=(5, 0, 0), pinggul=(0, 0, -.02)); ponsel(T.badan, (0, -.50, 1.05), (22, 0, 0), .85); kam((0, 0, 2.02), 96, 2, fok=(0, -.9, 2.4))
def f1215():
    """chat jadi: Dio melotot senang"""
    set_kantor(); T = pose(Tokoh('dio', (0, -.6, 0), 0, K), 'tawa', mata='lebar', alis=-.4, naik=5, lirik=(0, -2), ki=(-.12, -.42, 1.02), ka=(.46, -.24, 1.32), siku_ka=(1, .1, -.6), jempol_ka=(-1, 0, .2), siku_ki=(-1, .2, -.4), kepala_rot=(2, 0, 0)); ponsel(T.badan, (-.06, -.51, 1.10), (18, 0, 0), .85); kam((0, 0, 2.02), 96, 2, fok=(0, -.9, 2.4))

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True); import time
    for n in A[1].split(','):
        t = time.time(); reset(); globals()[n](); s = bpy.context.scene; s.cycles.adaptive_threshold = .03; t1 = time.time(); render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); print('SELESAI', n, 'bangun', round(t1-t), 'render', round(time.time()-t1), 'dtk', flush=True)
