"""Gerakan video "Kota Tanpa Mobil Bensin" (88,2 detik, 30 fps). Mesin render sama dengan brosur_gerak.
python kota_gerak.py <folder> <adegan[:mulai-selesai],...> <skala> <sampel>     frame = detik video x 30
python kota_gerak.py uji <folder> <adegan:detik,...> <skala> <sampel>"""
import sys, os
_A = sys.argv; sys.argv = ['x']
import brosur_gerak as BG, rice_gerak as RG
from kota_listrik import *
import kota_listrik as KL
from rice import Kakek, PakRT, Sopir, Anak
from figuran import Kacab, ember
from ruang import siapkan as siapkan_r, unit, bunga, bidang
from spv_kambing import spk, meja_spv
from rice_gerak import TOKOH_, jalan, kosongkan, kotak_gerak, gambar, atur_cycles
sys.argv = _A
KAL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../src/kota/kalimat.json')))
def W_(k, ke=0): return [w['a'] for q in KAL for w in q['kata'] if w['t'].lower().strip('.,!?') == k][ke]
SHOT = dict(k1=(0, 5.92), k2=(5.92, 8.7), k3=(8.7, 13.95), k4=(13.95, 18.75), k5=(18.75, 22.1), k6=(22.1, 31.05), k8=(31.05, 36.85), k9=(36.85, 41.1), k10=(41.1, 45.78), k11=(45.78, 53.4), k12=(53.4, 56.7), k13=(56.7, 66.5), k14=(66.5, 72.4), k15=(72.4, 77.95), k16=(77.95, 80.85), k17=(80.85, 88.2))
AKHIR, PIN = 2646, .6
KOTAK = dict(k2=(0, 0, 1, 1), k16=(0, .20, 1, .95))
def rentang(n): a, b = SHOT[n]; return max(0, round((a-PIN/2)*30)), min(AKHIR, round((b+PIN/2)*30)+1)
def fase(n, t): return None if n in KOTAK else 'a'
CK = 1.5                                                                 # skala mobil di jalan
# ---------------------------------------------------------------- set dan benda
def awan():
    for x, y, z, s in ((-9, 60, 25, 2.6), (7, 62, 31, 3.0), (1, 62, 19, 1.7)): [setattr(ball(s*q, (x+a*s, y, z+e*s), mat('white', .9, emit=.45), None, 3, (1, .4, .75)), 'visible_shadow', False) for a, e, q in ((-1.1, 0, .8), (0, .35, 1.1), (1.1, 0, .85), (2, -.2, .5))]
def jln(rumah_=False, latar=True, k=.78):
    """trotoar lebar di depan, jalan dua lajur, deretan toko listrik"""
    langit(k); awan(); pl = lambda x0, x1, y0, y1, z, m: mesh([(x, y, z) for y in (y0, y1) for x in (x0, x1)], [(0, 1, 3, 2)], m, None); pl(-90, 90, -40, 130, -.03, mat('#A8CF8E', .95)); pl(-90, 90, -40, 1.3, 0, mat('#DDD7CC', .85))
    [box((60, .05, .004), (0, y, 0), mat('#C5BEB1', .9), None, 0) for y in (-6.6, -4.4, -2.2, 0)]; [box((.05, 9.4, .004), (x, -3.6, .0015), mat('#C5BEB1', .9), None, 0) for x in range(-12, 13, 2)]
    pl(-90, 90, 1.3, 9.3, -.012, mat('#5B616C', .85)); box((180, .26, .14), (0, 1.3, -.05), mat('#F3F0E9', .8), None, .03); box((180, .26, .16), (0, 9.4, -.05), mat('#F3F0E9', .8), None, .03); [box((1.5, .13, .01), (x, 5.3, -.01), mat('#F5F6F8', .7), None, 0) for x in range(-30, 31, 3)]; pl(-90, 90, 9.4, 13, .08, mat('#D9D4CB', .85))
    if not latar: return
    N_ = (('WARUNG CAS', 'red', 'cream'), ('KOPI COLOKAN', '#2C7BE5', '#F3D9C9'), ('BAKSO VOLT', '#F2A93B', '#D8E6EC'), ('CAS KILAT', '#22A06B', '#E9E2F2'), ('TOKO BATERAI', 'red', 'cream'))
    for i, x in enumerate((-9.6, -4.7, .2, 5.1, 10)):
        if rumah_ and i in (1, 3): house((x, 14.4, .08), 0, None, 1.75, ('#F6E7C8', '#DDEBF3')[i == 3], ('#C8553D', '#3F6E8C')[i == 3])
        else: shop((x, 14.4, .08), 0, 3.2, 2.6, 2, N_[i][2], N_[i][1], N_[i][0], None, 1.45)
        tree((x+2.5, 12.3+.3*(i % 2), .08), 1.5, None, 'leaf', i)
    [stasiun(x, 10.6, 0) for x in (-2.2, 3.0)]
    for i in range(9):                                                    # gedung pastel di belakang toko
        w, h, y = 3.9+.5*(i % 3), (6.4, 9.2, 7.4, 8.4)[(i*3) % 4], 24+2.5*(i % 2); x = -19+4.75*i; c = ('#F2D7C4', '#C9DDEB', '#E8E2D2', '#D3E3D2', '#E3D6EA')[(i*2) % 5]; box((w, 3, h), (x, y, 0), mat(c, .85), None, .06); box((w+.2, 3.2, .22), (x, y, h), mat('#FBFAF6', .8), None, .03); nk = int(w/1.05); jd = mat('#8FB9D2', .3, 0, .3)
        [box((.62, .06, .85), (x+(k-(nk-1)/2)*1.02, y-1.5, 4.6+1.45*j), jd, None, 0) for k in range(nk) for j in range(int((h-4.6)/1.45))]
def isi(x=0, y=-1.5): lampu_area((-3.8, -8, 4.6), 2.6, 300, '#FFE9CC', (x, y, 2)); lampu_area((4, -7.5, 3.8), 2.4, 110, '#DCE8FF', (x, y, 1.8))
def ev(x, y, r=0, w=0, s=CK, gerak=False):
    G = airev((x, y, -.01), r, s, WARNA[w % 5], lights=.4); gerak and GERAK.append(G); return G
def toa(p, loc=(0, 0, 0), s=1):
    """pengeras suara; corong ke -Y, titik pegang di gagang"""
    G = empty(loc, 0, s, p); pt, mr, hk = mat('#F4F6F8', .3, 0, .5), mat('#D3202C', .35, 0, .5), mat('#1C2027', .5); n = 40
    q = lambda R, m: mesh([Vector((r*Co(2*pi*i/n), y, .19+r*S(2*pi*i/n))) for r, y in R for i in range(n)], [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(R)-1) for i in range(n)], m, G, 40)
    q([(.0, .20), (.075, .20), (.085, .18), (.085, .02), (.07, 0)], mr); q([(.07, 0), (.085, -.12), (.125, -.25), (.20, -.36), (.235, -.40), (.245, -.40), (.245, -.385), (.215, -.355)], pt); q([(.235, -.40), (.19, -.35), (.11, -.24), (.06, -.10), (0, -.09)], mat('#C9CFD6', .5)); q([(.243, -.375), (.256, -.385), (.256, -.41), (.238, -.412)], mr); box((.055, .075, .20), (0, .09, -.06), hk, G, .02); return G
def bendera_p(p):
    G = empty((0, 0, 0), 0, 1, p); selang([Vector((0, 0, -.35)), Vector((0, 0, 1.25))], [.022]*2, mat('#B98A55', .6), G, 6); ball(.036, (0, 0, 1.27), mat('gold', .3, .7), G, 3); KN = empty((0, 0, .62), 180, 1, G); K_ = [None]
    def kibar(t):
        if K_[0]: d = K_[0].data; bpy.data.objects.remove(K_[0]); bpy.data.meshes.remove(d)
        V = [Vector((.02+.92*i/22, .075*S(1.2*2*pi*t*.8-i*.42)*(i/22)**.6, .58*j/8-.07*(i/22)*S(t*3))) for j in range(9) for i in range(23)]; o = mesh(V, [(j*23+i, j*23+i+1, (j+1)*23+i+1, (j+1)*23+i) for j in range(8) for i in range(22)], mat('#FDFDFB', .8), KN, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .012; K_[0] = o
    kibar(0); return G, kibar
def koper(p=None, s=1):
    G = empty((0, 0, 0), 0, s, p); m = mat('#8A4B25', .5, 0, .3); box((.86, .30, .62), (0, 0, 0), m, G, .06); [box((.07, .312, .63), (x, 0, -.003), mat('#5B2E14', .5), G, .02) for x in (-.26, .26)]; [box((.09, .02, .07), (x, -.16, .40), mat('gold', .25, .8), G, .01) for x in (-.26, .26)]
    selang([Vector((-.13, 0, .62)), Vector((-.11, 0, .71)), Vector((.11, 0, .71)), Vector((.13, 0, .62))], [.022]*4, mat('#3A1D0C', .5), G, 5); text('MERTUA', .11, (0, -.158, .17), mat('#FCEFD2', .6), G, depth=.003, bevel=0); return G
def panci(p, s=1):
    G = empty((0, 0, 0), 0, s, p); m = mat('#AEB7C1', .22, .85); n = 48; R = [(0, .36), (.30, .36), (.335, .34), (.345, .30), (.345, .02), (.372, .02), (.372, .0), (.33, .0)]
    mesh([Vector((r*Co(2*pi*i/n), r*S(2*pi*i/n), z)) for r, z in R for i in range(n)], [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(R)-1) for i in range(n)], m, G, 40); [selang([Vector((sg*.34, -.07, .22)), Vector((sg*.43, -.06, .22)), Vector((sg*.43, .06, .22)), Vector((sg*.34, .07, .22))], [.017]*4, mat('#20242B', .5), G, 5) for sg in (-1, 1)]; return G
def selempang(T, tulis='WALI KOTA'):
    m = mat('#F2C230', .45, 0, .3); P = []
    for i in range(41):
        u = i/40; a = -1.15+2.1*u; z = 1.10-.42*u; P.append((T.torso(a-.10, z+.05, .022), T.torso(a+.10, z-.05, .022)))
    mesh([v for q in P for v in q], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(40)], m, T.badan, 180)
    G = empty(T.torso(-.10, .885, .034), 0, 1, T.badan); G.rotation_euler = (0, math.radians(32), 0); text(tulis, .072, (0, 0, -.02), mat('#7A1420', .5), G, depth=.004, bevel=0, w=900)
def peci_hitam(T): n = 48; m = mat('#15151C', .8); R = [(0, .30), (.30, .30), (.325, .28), (.355, .02), (.352, 0)]; G = empty((0, .01, .235), 0, 1, T.kpl); G.rotation_euler[0] = math.radians(-7); G.scale = (.98, 1.08, .9); mesh([Vector((r*Co(2*pi*i/n), r*S(2*pi*i/n), z)) for r, z in R for i in range(n)], [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(4) for i in range(n)], m, G, 40)
def walikota(*a): W = Kacab(*a); selempang(W); return W
def tangis(T, t, g, ke=0):
    """dua pancuran air mata dari ujung mata"""
    m = mat('#7FD0FF', .06, 0, 1, .15); q = []
    if g < .03: return
    for sg in (-1, 1):
        for i in range(7):
            u = (t*1.5+i/7+ke*.13+.5*(sg > 0)) % 1; x = sg*(.20+.34*u*g); z = .07+.42*u*g-.98*u*u; o = ball(.034*(1.15-.4*u)*min(1, u*8), (x, -.34-.06*u, z), m, T.kpl, 2, (1, 1, 1.25)); q.append(o)
    T.sementara.extend(q)
EM = dict(teriak='teriak', kaget='o', o='o', senyum='senyum', tawa='tawa', nyengir='tawa', datar='datar', diam='datar', protes='cemberut', sedih='ngomel', nganga='o', a='ngomel', i='senyum')
LEBAR['sedih'] = (12, 2.4, 9, -4.5, 4.2)
def aksi(T, k, t, m=None, p=0, g=1, mata=True):
    """pose satu tokoh apa pun (Dio, warga, emak), dengan napas dan kedip"""
    k = dict(k); hd(k, t, p, g); kd_ = kedip((t+p*1.7) % 3, 1.4) if mata else 1
    if isinstance(T, Emak):
        b = max(m or [('senyum', 1)], key=lambda q: q[1])[0]; k.pop('kelopak', 0); kr = k.pop('keringat', 0)
        if kd_ < .5: k['mata'] = 'rapat'
        T.pose(**{**k, 'mulut': EM.get(b, 'datar'), 'keringat': min(3, kr)})
    else: pasang_pose(T, k, kd_, m or [('senyum', 1)])
def ngomong(t, a, b, x='a', y='o', f=3.8): w = (.5+.5*S2(t, f))*(.55+.45*S2(t, 1.4, 1))*seg(t, a, .12)*(1-seg(t, b-.12, .12)); return [(x, w), (y, .35*w), ('diam', 1.02-w)]
AT = dict(ki=(-.34, -.18, 1.50), ka=(.34, -.18, 1.50), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1), bentuk_ki='buka', bentuk_ka='buka')
LINDUNG = dict(ki=(-.24, -.06, 1.86), ka=(.24, -.06, 1.86), siku_ki=(-1, .1, .2), siku_ka=(1, .1, .2), bentuk_ki='buka', bentuk_ka='buka')
PEGANG = dict(ka=(.13, -.47, 1.27), siku_ka=(1, .1, -.7), bentuk_ka='kepal')        # memegang toa di mulut
TOA = (.05, -.56, 1.31); TURUN = dict(ka=(.36, -.22, .72), siku_ka=(1, .25, .1))
def pasang_toa(T): G = toa(T.badan, TOA, .92); return G
def ikut_toa(G, k):
    """toa menempel di tangan kanan; di mulut mengarah ke depan, di bawah menghadap ke bawah"""
    a, b = Vector(PEGANG['ka']), Vector(TURUN['ka']); h = Vector(k['ka']); u = cl((h-b).dot(a-b)/(a-b).length_squared); G.location = h+Vector((lerp(.0, -.06, u), lerp(-.02, -.10, u), lerp(-.10, .04, u))); G.rotation_euler = (math.radians(lerp(62, -4, u)), 0, 0)
def tiarap(T, k, t, a, yaw, dasar, d=.42):
    """jatuh telungkup, lalu melindungi kepala"""
    u = io(seg(t, a, d)); T.G.rotation_euler = (math.radians(90*u), 0, math.radians(lerp(dasar, yaw, u))); T.G.location.z = .36*u+.45*S(pi*seg(t, a, d))*(1-u)+.05*abs(getar(t, a+d, 3, 7))
    if u > .4: k.update({q: LINDUNG[q] for q in LINDUNG}); k['kepala_rot'] = (lerp(0, -52, u), k['kepala_rot'][1], k['kepala_rot'][2]); k['kaki_ki'], k['kaki_ka'] = (-.17, 0, 0), (.17, 0, 0); k['pinggul'] = (0, 0, 0)
    return u
# ---------------------------------------------------------------- adegan
def atap(G, D, off=(-.05, 0)): D.G.parent = G; q = 1/G.scale[0]; D.G.scale = (K*q,)*3; D.G.location = (off[0], off[1], 1.462)
def k1():
    """Dio di atap Ayla berteriak; semua orang kaget"""
    jln(); isi(0, 1); G = ayla((.1, 3.0, 0), -34, CK, lights=.3); GERAK.append(G); D = Tokoh('dio', (0, 0, 0), 34-6, K); atap(G, D); B = pasang_toa(D); ev(-5.3, 7.3, 180, 1); ev(4.6, 7.3, 180, 3); E1 = Emak('rol', (-2.05, -1.4, 0), 158, K); E2 = Sopir((2.0, -1.2, 0), -160, K); kam((0, 1, 3.55), 11.6, 5)
    def pose(t):
        tr = seg(t, .0, .1)*(1-seg(t, 1.95, .2)); w = (.5+.5*S2(t, 3.4)); L = [('teriak', .35+.65*w)] if tr > .3 else ngomong(t, 2.5, 5.5)
        k = jalur(t, dict(HH, **PEGANG, ki=(-.40, -.20, 1.75), siku_ki=(-1, .1, .1), bentuk_ki='kepal', alis=-.9, condong=(8, 0, 0), kepala_rot=(-6, 0, 0)), (2.05, .5, dict(**TURUN, ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), alis=.4, condong=(0, 0, 0), kepala_rot=(4, 0, 12)), 'io'), (3.3, .5, dict(kepala_rot=(4, 0, -22), naik=4, alis=-.4), 'io'), (4.6, .5, dict(kepala_rot=(3, 6, 4), naik=1, ki=(-.46, -.40, 1.06), siku_ki=(-1, .1, -.6)), 'pegas'))
        if t > 4.7: k['bentuk_ki'] = 'buka'
        tambah(k, ki=(0, 0, .10*tr*S2(t, 3.4)), pinggul=(0, 0, .02*tr*S2(t, 3.4))); aksi(D, k, t, L); ikut_toa(B, k); G.rotation_euler[1] = math.radians(.9*tr*S2(t, 3.4))
        for i, (T, x0, r0) in enumerate(((E1, -2.05, 158), (E2, 2.0, -160))):
            q = jalur(t, dict(HH, mata='lebar'), (.35+.12*i, .35, dict(AT, naik=6, kepala_rot=(-12, 0, 0), condong=(-7, 0, 0)), 'pegas'), (1.5, .4, dict(ki=(-.30, -.13, .66), ka=(.30, -.13, .66), kepala_rot=(-6, 0, 0), condong=(0, 0, 0)), 'io'), (2.7+.2*i, .4, dict(AT, kepala_rot=(0, 0, 0)), 'pegas')); a = 2.55+.25*i; s = -1 if i == 0 else 1; hop(q, t, .4+.12*i, .3, .16)
            if t > 1.6 and t < a: q.update(bentuk_ki='kepal', bentuk_ka='kepal')
            T.G.rotation_euler[2] = math.radians(lerp(r0, s*20, io(seg(t, 2.35, .5)))); u = lerp(0, .14, 1)*seg(t, 3.0, .4); tambah(q, ki=(.06*S2(t, 2.6)*u*7, 0, 0), ka=(.06*S2(t, 2.6, 1)*u*7, 0, 0)); q['angkat'] = q.get('angkat', 0)+.10*abs(S2(t, 1.7, i))*seg(t, 3.0, .3); aksi(T, q, t, [('teriak', 1)] if t > .35 else [('datar', 1)], 1+i)
    return pose
def k2():
    """kota penuh mobil listrik, bergerak tanpa suara"""
    ada = set(bpy.data.objects); KL.CM = 2.1; kota(False, jauh=34); M = [o for o in bpy.data.objects if o not in ada and o.type == 'EMPTY' and any(c.name.startswith('airev') for c in o.children)]; camera((.6, 2.2, 1.0), 24, 74, 32, 50); L = [(o, o.location.x, 1 if o.location.y > 0 else -1) for o in M]
    def pose(t):
        for o, x, s in L: v = 4.6 if abs(o.location.y) < 5 else 3.7; o.location.x = x-s*0+s*v*(t-7.3)
    return pose
def lampu_merah(x, y):
    G = empty((x, y, 0)); cyl(.07, 4.3, (0, 0, 0), mat('#3A404A', .5), G, 0); box((.52, .36, 1.35), (0, -.05, 3.55), mat('#1E232B', .4, 0, .4), G, .08)
    for i, (c, e) in enumerate((('#2E7D4B', 0), ('#7A6420', 0), ('#FF2A2A', 5))): ball(.155, (0, -.22, 3.79+.42*i), mat(c, .3, emit=e), G, 4, (1, .35, 1))
def k3():
    """lampu merah yang hening; ada yang kentut, semua menoleh"""
    jln(); isi(); lampu_merah(2.35, .9); ev(-3.4, 3.4, 0, 0); ev(3.6, 7.3, 180, 2); [box((.42, 7.4, .008), (-3.0+.9*i, 5.35, -.012), mat('#F5F6F8', .7), None, 0) for i in range(8)]
    P = [Emak('bergo', (-1.65, -1.2, 0), 0, K), Sopir((-.05, -1.6, 0), 0, K), Kakek((1.55, -1.2, 0), 0, K)]; kam((0, 0, 2.95), 9.4, 4); a = W_('kentut')+.12; b = W_('dengar')-.55
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka', naik=1), (a-.55, .3, dict(condong=(6, 0, 0), pinggul=(0, 0, -.05), alis=-.8, kelopak=.6), 'io'), (a, .25, dict(condong=(-4, 0, 0), pinggul=(0, 0, .02), naik=8, alis=.3, kelopak=1, kepala_rot=(-4, 0, 0)), 'pegas'), (a+.9, .5, dict(lirik=(4, 0), kepala_rot=(0, 0, 8), condong=(0, 0, 0), naik=4), 'io'), (b+.2, .5, dict(lirik=(-4, 0), kepala_rot=(3, 0, -10), alis=-.9), 'io'))
        if t > a-.1: k['mata'] = 'lebar'
        k['keringat'] = 3 if t > b else 1 if t > a+.6 else 0; tambah(k, pinggul=(.012*S2(t, 9)*S(pi*seg(t, a, .6)), 0, 0)); aksi(P[1], k, t, [('datar', 1)] if t < a else [('gelombang', 1)] if 0 else [('kaget', .5)] if t < a+.5 else [('i', .8), ('datar', .3)], 1)
        for T, s, i in ((P[0], 1, 0), (P[2], -1, 1)):
            k = jalur(t, dict(DASAR, mata='buka', kelopak=.75), (a+.45+.2*i, .3, dict(naik=5, kepala_rot=(0, 0, 0), kelopak=1), 'pegas'), (b-.05+.12*i, .5, dict(kepala_rot=(0, 0, 52*s), condong=(0, 0, 8*s), lirik=(3*s, 0), alis=-.7), 'pegas'), (b+.75+.1*i, .4, {'ki' if s > 0 else 'ka': (.03*-s, -.36, 1.52), 'siku_ki' if s > 0 else 'siku_ka': (-s, .1, -.4)}, 'pegas'))
            if t > a+.45: k['mata'] = 'lebar'
            if t > b+.9: k['bentuk_ki' if s > 0 else 'bentuk_ka'] = 'buka'
            T.G.rotation_euler[2] = math.radians(26*s*io(seg(t, b, .5))); aksi(T, k, t, [('datar', 1)] if t < b else [('kaget', .7)] if t < b+.8 else [('protes', .7)], 2+i)
    return pose
def depan_ayla(x=.95, r=-38):
    """showroom Dio dari depan dengan Ayla merah"""
    import ruang; asli = ruang.unit; ruang.unit = lambda n, loc, *a: None if n == 'sigra' else asli(n, loc, *a); siapkan_r('depan'); ruang.unit = asli; G = ayla((x, 3.1, .03), r, 1.75, lights=.4); GERAK.append(G); return G
def k4():
    """satu-satunya sales mobil bensin; mesin dinyalakan"""
    G = depan_ayla(); D = Tokoh('dio', (-.95, -1.0, 0), 8, K); lampu_area((-4, -7, 5), 2.2, 280, '#FFE2BC', (-1, -1, 2)); kam((0, 0, 3.15), 10.2, 4); a = W_('nyalakan'); kc = empty((0, 0, 0), 0, 1, D.badan); box((.10, .05, .17), (0, 0, -.03), mat('#15181F', .3, 0, .6), kc, .025); ball(.022, (0, -.03, .09), mat('#D3202C', .3, emit=.6), kc, 3)
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka'), (14.1, .4, dict(ki=(-.10, -.38, 1.04), siku_ki=(-1, .1, -.5), kepala_rot=(3, 5, 0), alis=-.4), 'pegas'), (15.0, .45, dict(kepala_rot=(4, -4, -6), alis=-1, condong=(3, 0, 0)), 'io'), (15.95, .4, dict(ki=(-.50, -.26, 1.62), siku_ki=(-1, 0, -.3), alis=.3, naik=3, kepala_rot=(-3, 6, 4), condong=(-3, 0, 0)), 'pegas'), (17.1, .4, dict(ki=DASAR['ki'], siku_ki=DASAR['siku_ki'], ka=(.46, -.46, 1.20), siku_ka=(1, .1, -.6), kepala_rot=(0, 0, 24), naik=1), 'pegas'), (a+.12, .16, dict(ka=(.46, -.52, 1.15)), 'io'), (a+.3, .3, dict(condong=(-5, 0, -4), naik=6, kepala_rot=(-3, 0, 20)), 'pegas'))
        k['bentuk_ki'] = 'buka' if 14.1 < t < 17.2 else 'kepal'; k['ki'] = tuple(x+y for x, y in zip(k['ki'], (.09*S2(t, 2.2)*seg(t, 16.1, .2)*(1-seg(t, 17.0, .15)), 0, 0)))
        g = seg(t, a+.2, .15); G.location = (.95+.012*g*S2(t, 11), 3.1, .03+.020*g*abs(S2(t, 9))); G.rotation_euler[1] = math.radians(.9*g*S2(t, 10)); tambah(k, pinggul=(.006*g*S2(t, 11), 0, 0)); tampil(kc, t > 16.95); kc.location = Vector(k['ka'])+Vector((0, -.06, .06)); aksi(D, dict(k, mata='senang' if 16.0 < t < 16.95 else 'lebar' if g else 'buka'), t, ngomong(t, 14.0, 15.95) if t < 15.95 else [('tawa', .7)] if t < 17.0 else ngomong(t, 17.2, 18.5) if t < a+.2 else [('i', .8), ('nyengir', .4)])
    return pose
def k5():
    """warga berhamburan keluar rumah: dikira gempa"""
    jln(True); isi(); ev(-4.5, 7.3, 180, 0); P = [Emak('rol', (0, 0, 0), 0, K), Kakek((0, 0, 0), 0, K), Anak((0, 0, 0), 0, K)]; pc = panci(P[0].kpl, 1.62); pc.location = (0, .02, .20); pc.rotation_euler = (math.radians(-9), math.radians(5), 0); bt = box((.70, .24, .46), (0, 0, 0), mat('#8FB7E8', .9), empty((0, -.40, .74), 0, 1, P[1].badan), .11); kam((0, 0, 2.95), 9.6, 4); d = W_('gempa')-.5
    J = (((-3.9, 1.6), (-1.35, -1.3), 18.6, 1.75, 0), ((3.9, .6), (1.35, -1.1), 18.75, 1.75, 1), ((-3.8, -2.3), (.05, -2.0), 18.7, 1.7, 2))
    def pose(t):
        for T, (p, q, a, du, i) in zip(P, J):
            k = dict(HH, naik=6, alis=-.8); s = 1 if q[0] > p[0] else -1; h = math.degrees(math.atan2(q[0]-p[0], -(q[1]-p[1]))); j = 1-seg(t, a+du-.1, .3); u = io(seg(t, d+.08*i, .35))
            if i != 1: k.update({w: AT[w] for w in AT}); tambah(k, ki=(.10*S2(t, 3.2)*j, 0, .05*S2(t, 2.9)), ka=(.10*S2(t, 3.2, 1)*j, 0, .05*S2(t, 2.9, 1)))
            else: k.update(ki=(-.36, -.46, 1.0), ka=(.36, -.46, 1.0), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5))
            hx = dict(k); jalan(T, k, t, (p, q), a, du, h, 0, .4, tas='dua'); k['ki'], k['ka'] = hx['ki'], hx['ka']
            if u > 0:                                                    # jongkok melindungi kepala
                if i != 1: [k.__setitem__(w, tuple(lerp(x, y, u) for x, y in zip(k[w], LINDUNG[w]))) for w in ('ki', 'ka')]
                tambah(k, pinggul=(0, .06*u, -.30*u), condong=(14*u, 0, 0), kepala_rot=(-8*u, 0, 0)); k['kaki_ki'] = tuple(lerp(x, y, u) for x, y in zip(k['kaki_ki'], (-.20, 0, 0))); k['kaki_ka'] = tuple(lerp(x, y, u) for x, y in zip(k['kaki_ka'], (.20, 0, 0)))
            tambah(k, pinggul=(.010*S2(t, 8, i), 0, 0)); aksi(T, dict(k, keringat=2), t, [('teriak', 1)] if t < d+.2 else [('i', .7), ('datar', .4)], i, .6, t > d)
    return pose
def k6():
    """keliling kota di atap Ayla; satu kota tiarap"""
    jln(); isi(0, 0); G = ayla((0, 3.1, 0), 0, CK, lights=.3); GERAK.append(G); D = Tokoh('dio', (0, 0, 0), -10, K); atap(G, D); B = pasang_toa(D); ev(4.5, 7.4, 180, 4); ev(-5.0, 7.4, 180, 1); P = [Emak('keriting', (-1.95, -.3, 0), 0, K), PakRT((1.95, -1.7, 0), 0, K), Anak((-.75, -2.7, 0), 0, K)]; kam((0, .4, 3.1), 11.6, 11); a = W_('jangan', 1); b = W_('langsung', 0); c = W_('perang'); ban = [o for o in G.children_recursive if 'roda' in o.name.lower() or 'velg' in o.name.lower()]
    def pose(t):
        v = seg(t, 21.6, 3.5); x = -7.6+7.7*(1-(1-v)**2.2); G.location.x = x; g = 1-seg(t, 25.0, .3); G.location.z = .012*abs(S2(t, 4))*g; G.rotation_euler[1] = math.radians(-1.6*getar(t, 25.05, 1.6, 4))
        tr = seg(t, a-.1, .1)*(1-seg(t, 27.8, .2)); w = .5+.5*S2(t, 3.4); k = jalur(t, dict(HH, **PEGANG, ki=(-.46, -.16, 1.10), siku_ki=(-1, .1, -.2), alis=-.4, condong=(2, 0, 4), kepala_rot=(-2, 0, 10)), (a-.35, .35, dict(ki=(-.40, -.20, 1.78), siku_ki=(-1, .1, .1), alis=-.9, condong=(9, 0, 0), kepala_rot=(-6, 0, 0)), 'pegas'), (27.95, .5, dict(**TURUN, ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), condong=(0, 0, 0), kepala_rot=(5, 0, 0), alis=.3, naik=4), 'io'), (29.3, .5, dict(kepala_rot=(9, 0, -24), lirik=(-2, -2), naik=6), 'io'), (30.1, .5, dict(kepala_rot=(9, 0, 20), lirik=(2, -2), alis=-.5), 'io'))
        tambah(k, ki=(0, 0, .10*tr*S2(t, 3.4)), pinggul=(.012*g*S2(t, 2), 0, .02*tr*S2(t, 3.4))); aksi(D, k, t, [('teriak', .3+.7*w*(tr if t > 25 else .7))] if t < 27.9 else [('o', .6)] if t > 29 else [('datar', 1)]); ikut_toa(B, k)
        for i, (T, yw, r) in enumerate(zip(P, (80, -78, 72), (150, -150, 172))):
            s = 1 if i != 1 else -1; q = jalur(t, dict(HH, mata='buka', kepala_rot=(-8, 0, -24*s)), (23.4+.2*i, 1.6, dict(kepala_rot=(-10, 0, 0)), 'io'), (a+.15, .3, dict(naik=7, condong=(-6, 0, 0), ki=(-.34, -.18, 1.40), ka=(.34, -.18, 1.40)), 'pegas')); t > a+.2 and q.update(bentuk_ki='buka', bentuk_ka='buka', mata='lebar'); hop(q, t, a+.15, .3, .14); T.G.location.z = 0; r_ = r
            u = tiarap(T, q, t, b+.05+.13*i, yw, r_); up = io(seg(t, c+.1+.1*i, .3)); tambah(q, kepala_rot=(-10*up, 0, 12*s*up)); aksi(T, dict(q, keringat=2 if u else 0), t, [('kaget', .6)] if t > a+.2 else [('datar', 1)], 1+i, .5 if u else 1)
    return pose
def k8():
    """Pak Wali Kota datang membawa bendera putih"""
    jln(); isi(); G = ayla((-1.6, 4.0, 0), 0, CK, lights=.3); ev(3.9, 7.4, 180, 2); D = Tokoh('dio', (-.98, -1.6, 0), 22, K); B = pasang_toa(D); V = walikota((0, 0, 0), 0, K); F, kibar = bendera_p(V.badan); L = PakRT((-4.0, .9, 0), 0, K); kam((0, 0, 3.05), 9.8, 4); a = W_('bendera'); b = W_('memangnya')
    def pose(t):
        k = jalur(t, dict(DASAR, **TURUN, mata='lebar', naik=3, kepala_rot=(0, 0, 16)), (33.0, .4, dict(naik=7, condong=(-6, 0, 0)), 'pegas'), (34.2, .5, dict(condong=(0, 0, 0), naik=3, kepala_rot=(0, 5, 14)), 'io'), (36.3, .4, dict(kepala_rot=(4, -4, 6), alis=-.6, lirik=(-3, 1)), 'io')); aksi(D, k, t, [('kaget', .6)] if 33 < t < 34.3 else [('datar', 1)]); ikut_toa(B, k)
        k = jalur(t, dict(DASAR, mata='lebar', alis=-.7, naik=3, ka=(.40, -.40, 1.12), siku_ka=(1, .1, -.6)), (a-.1, .4, dict(ka=(.40, -.30, 1.42), alis=-.9), 'pegas'), (b-.3, .4, dict(ki=(-.50, -.36, 1.06), siku_ki=(-1, .1, -.6), kepala_rot=(0, 7, -4), condong=(6, 0, 0), naik=6), 'pegas'))
        jalan(V, k, t, ((3.7, -1.3), (1.02, -1.55)), 30.9, 1.75, -90, -26, .45, tas='dua'); w = seg(t, a, .2)*(1-seg(t, b, .4)); tambah(k, ka=(.13*w*S2(t, 1.3), 0, .03*w*S2(t, 2.6))); j = 1-seg(t, 32.5, .2); k['ki'] = (k['ki'][0], k['ki'][1]-.2*S2(t, 1.2)*j, k['ki'][2]); t > b-.2 and k.update(bentuk_ki='buka'); aksi(V, dict(k, keringat=2), t, ngomong(t, 34.2, 34.8) if t < 35 else ngomong(t, b, 36.6), 1); F.location = Vector(k['ka'])+Vector((0, -.055, 0)); F.rotation_euler = (math.radians(6), math.radians(10+18*w*S2(t, 1.3, .5)), 0); kibar(t)
        q = dict(DASAR, mata='lebar', naik=4, **{}); T = L; q['kepala_rot'] = (0, 0, 0); tiarap(T, q, 40, 0, 62, 0); tambah(q, kepala_rot=(0, 0, 14*S2(t, .3))); aksi(T, q, t, [('datar', 1)], 2, .5)
    return pose
def k9():
    """dari dekat: bukan karena jelek"""
    jln(); isi(); lampu_area((0, -7, 2.4), 1.2, 70, '#FFF0DC', (0, -1.5, 2.4)); ayla((-1.6, 4.2, 0), 0, CK, lights=.3); D = Tokoh('dio', (0, -1.5, 0), 4, K); kam((0, -1.5, 2.38), 5.0, 2); a = W_('tapi', 0); b = W_('sales', 0)
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(2, 0, 0), naik=2, alis=-.6), (37.1, .5, dict(ki=(-.36, -.44, 1.24), siku_ki=(-1, .1, -.6)), 'pegas'), (38.35, .5, dict(ki=DASAR['ki'], siku_ki=DASAR['siku_ki'], kepala_rot=(12, 0, -8), lirik=(-3, -3), kelopak=.7, alis=-1), 'io'), (a, .5, dict(kepala_rot=(5, 7, 6), lirik=(0, 0), kelopak=.95, ka=(.07, -.42, 1.22), ki=(-.07, -.42, 1.20), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5)), 'io'), (b+.55, .4, dict(ki=(-.50, -.34, 1.26), ka=(.50, -.34, 1.26), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), kepala_rot=(-2, 9, 0), naik=5, alis=-.3, pinggul=(0, 0, .02)), 'pegas'))
        g = seg(t, 37.2, .2)*(1-seg(t, 38.2, .2)); tambah(k, kepala_rot=(0, 0, 11*g*S2(t, 1.9)), ki=(.05*g*S2(t, 1.9), 0, 0)); k['bentuk_ki'] = 'buka' if t < 38.4 or t > b+.6 else 'tunjuk' if t > a+.15 else 'kepal'; k['bentuk_ka'] = 'buka' if t > b+.6 else 'tunjuk' if t > a+.15 else 'kepal'; k['keringat'] = 2 if t > 38.4 else 0; aksi(D, k, t, ngomong(t, 37.1, 38.3) if t < 38.4 else [('i', .7), ('datar', .4)] if t < a else ngomong(t, a, 40.75) if t < 40.7 else [('nyengir', .8)], 0, .8)
    return pose
def k10():
    """hening, lalu satu kota menangis"""
    jln(); isi(); ayla((-1.8, 4.2, 0), 0, CK, lights=.3); ev(4.2, 7.4, 180, 3); D = Tokoh('dio', (0, -2.2, 0), 0, K); P = [Emak('rol', (-1.55, -.5, 0), 14, K), walikota((1.55, -.5, 0), -14, K), Kakek((-.72, 1.1, 0), 4, K), Emak('bergo', (.85, 1.2, 0), -4, K)]; kam((0, 0, 3.1), 9.8, 5); a = W_('satu', 5); a = next(q['a'] for q in KAL if q['kata'][0]['t'].lower().startswith('lalu'))+.35; tisu = [box((.24, .01, .20), (0, 0, 0), mat('white', .8), empty((0, 0, 0), 0, 1, T.badan), .004) for T in P[:2]]
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka', naik=1, kelopak=.95), (41.5, .4, dict(lirik=(-4, 0)), 'io'), (42.0, .4, dict(lirik=(4, 0)), 'io'), (a+.1, .35, dict(lirik=(0, 0), naik=6, condong=(-4, 0, 0)), 'pegas'), (a+.8, .5, dict(kepala_rot=(0, 0, -34), lirik=(-3, 0)), 'io'), (44.1, .5, dict(kepala_rot=(0, 0, 32), lirik=(3, 0)), 'io'), (44.85, .5, dict(kepala_rot=(3, 7, 0), lirik=(0, 0), ki=(-.50, -.36, 1.04), ka=(.50, -.36, 1.04), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), alis=-.6), 'pegas'))
        t > a and k.update(mata='lebar'); t > 44.9 and k.update(bentuk_ki='buka', bentuk_ka='buka'); aksi(D, k, t, [('datar', 1)] if t < a or t > 44.8 else [('o', .7)])
        for i, T in enumerate(P):
            b = a+.12*i; g = seg(t, b, .35); q = jalur(t, dict(DASAR, mata='buka', kelopak=.95), (b, .4, dict(kepala_rot=(-14, 6*(-1)**i, 0), condong=(-5, 0, 0), alis=-1.2, naik=5, ki=(-.24, -.38, 1.10), ka=(.24, -.38, 1.10), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6)), 'pegas')); tambah(q, pinggul=(0, 0, .022*g*S2(t, 3.4, i)), condong=(3*g*S2(t, 1.7, i), 0, 0), kepala_rot=(3*g*S2(t, 3.4, i), 0, 5*g*S2(t, .9, i)))
            if i < 2: u = io(seg(t, b+.7, .4))*(.5+.5*S(2*pi*.8*(t-b)))**.5 if t > b+.7 else 0; q['ka'] = tuple(lerp(x, y, u) for x, y in zip(q['ka'], (.16, -.44, 1.50))); tisu[i].parent.location = Vector(q['ka'])+Vector((0, -.07, .06)); tampil(tisu[i], t > b+.5)
            if g > .3: q['mata'] = 'rapat' if isinstance(T, Emak) else 'senang'
            aksi(T, q, t, [('datar', 1)] if g < .1 else [('sedih', .7+.3*S2(t, 3.4, i))], 1+i, 1, g < .1); tangis(T, t, g, i)
    return pose
def k11():
    """showroom penuh; ada yang membawa mertuanya, sudah siap dengan koper"""
    siapkan_r('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); D = Tokoh('dio', (-1.55, -1.3, 0), 30, K); M = Kakek((0, 0, 0), 0, K); S_ = Sopir((0, 0, 0), 0, K); E1 = Emak('pashmina', (-.45, 1.2, 0), 4, K); E2 = Emak('keriting', (-2.4, .5, 0), 16, K); kp = koper(None, 1.35); GERAK.append(kp); kam((0, 0, 3.0), 9.6, 5); a = W_('mertuanya', 0); b = W_('koper'); c = W_('tukar')
    def pose(t):
        k = jalur(t, dict(DASAR, mata='senang', ki=(-.46, -.16, 1.52), ka=(.46, -.16, 1.52), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1)), (47.6, .5, dict(ki=DASAR['ki'], ka=DASAR['ka'], siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), kepala_rot=(0, 0, 20)), 'io'), (49.9, .4, dict(naik=7, condong=(-6, 0, 0), kepala_rot=(-2, 0, 18)), 'pegas'), (50.7, .5, dict(ki=(-.36, -.42, 1.14), siku_ki=(-1, .1, -.6), kepala_rot=(3, 6, 12), alis=-.8, condong=(0, 0, 0), naik=4), 'io'), (b+.1, .3, dict(naik=9, condong=(-7, 0, 0), kepala_rot=(-4, 0, 14)), 'pegas'))
        if t > 47.7: k['mata'] = 'lebar' if t > 49.8 else 'buka'
        t < 47.7 and k.update(bentuk_ki='buka', bentuk_ka='buka', angkat=.08*abs(S2(t, 1.5))); t > 50.8 and k.update(bentuk_ki='buka'); aksi(D, k, t, [('tawa', .9)] if t < 47.7 else [('senyum', 1)] if t < 49.8 else [('kaget', .8)] if t < 50.7 or t > b+.1 else [('datar', 1)])
        # menantu mendorong mertua ke depan
        k = dict(DASAR, mata='buka', ki=(-.30, -.52, 1.16), ka=(.30, -.52, 1.16), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka'); k = jalur(t, k, (c-.1, .4, dict(ka=(.52, -.40, 1.34), siku_ka=(1, .1, -.6), kepala_rot=(0, 5, -10), naik=4), 'pegas'), (51.2, .4, dict(ka=(.30, -.13, .66), ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), siku_ka=(1, .3, .2)), 'io')); t > c and k.update(bentuk_ka='tunjuk' if t < 51.3 else 'kepal'); jalan(S_, k, t, ((5.0, .5), (1.72, -.55)), 47.3, 1.9, -80, -18, .45, tas='dua'); aksi(S_, k, t, ngomong(t, c-.4, 50.9) if c-.4 < t < 51 else [('nyengir', .7)], 1)
        k = jalur(t, dict(DASAR, mata='buka', alis=-.2, kelopak=.8), (49.7, .4, dict(kepala_rot=(0, 0, -20), kelopak=1, naik=3), 'io'), (b-1.05, .4, dict(kepala_rot=(3, 0, 0), condong=(5, 0, -8), pinggul=(0, 0, -.06), naik=1), 'io'), (b-.15, .4, dict(kepala_rot=(-3, 6, 0), condong=(0, 0, 0), pinggul=(0, 0, 0), ka=(.44, -.34, 1.30), siku_ka=(1, 0, -.7), alis=.4, naik=5), 'pegas')); jalan(M, k, t, ((4.0, -.6), (.62, -1.75)), 47.25, 1.95, -80, -6, .45, tas='dua'); t > b and k.update(bentuk_ka='jempol', jempol_ka=(0, 0, 1)); aksi(M, dict(k, mata='senang' if t > b+.05 else 'buka'), t, [('datar', 1)] if t < b-.1 else [('nyengir', .9)], 2)
        u = seg(t, b-.95, .32); v = pegas(t-(b-.95)-.28) if t > b-.67 else 0; kp.location = (lerp(-.4, -.38, u), -2.55, lerp(4.6, 0, u*u)+.08*max(0, getar(t, b-.63, 2.5, 6))); kp.rotation_euler = (0, math.radians(8*getar(t, b-.63, 2.2, 5)), math.radians(6)); tampil(kp, t > b-.95)
        for i, T in enumerate((E1, E2)): k = jalur(t, dict(DASAR, mata='senang', **{w: AT[w] for w in AT}), (47.7, .5, dict(ki=DASAR['ki'], ka=DASAR['ka'], kepala_rot=(0, 0, 14)), 'io')); t > 47.8 and k.update(mata='buka', bentuk_ki='kepal', bentuk_ka='kepal'); k['angkat'] = .10*abs(S2(t, 1.6, i))*(1-seg(t, 47.6, .3)); t > b+.2 and k.update(mata='lebar'); aksi(T, k, t, [('tawa', 1)] if t < 47.7 else [('o', 1)] if t > b+.2 else [('senyum', 1)], 3+i)
    return pose
def k12():
    """tumpukan SPK dan Dio joget"""
    siapkan_r('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); D = Tokoh('dio', (-.35, -.8, 0), 0, K); box((1.5, .95, 1.1), (1.55, -1.5, 0), mat('#8A5F3C', .4, 0, .3), None, .04); box((1.62, 1.05, .07), (1.55, -1.5, 1.1), mat('white', .3, 0, .4), None, .02); R = random.Random(3); T_ = []; kam((.1, 0, 3.0), 9.4, 4); a = W_('seratus', 0)
    for i in range(13): g = empty((1.55+R.uniform(-.05, .05), -1.5+R.uniform(-.04, .04), 1.17+.075*i), R.uniform(-9, 9)); box((.74, .56, .068), (0, 0, 0), mat(('#FDFDFB', '#EFE9DC')[i % 2], .7), g, .006); box((.742, .562, .012), (0, 0, .045), mat('#D3202C', .5), g, 0); T_.append(g); GERAK.append(g)
    L = spk(None, (1.55, -2.10, 1.62), (0, 0, 0), 1.25, True, ('100 UNIT', 'SATU KOTA')); L.rotation_euler = (math.radians(-6), 0, 0); GERAK.append(L)
    def pose(t):
        for i, g in enumerate(T_): u = seg(t, a-.25+.085*i, .22); g.location.z = 1.17+.075*i+2.6*(1-u*u if u < 1 else 0); tampil(g, u > 0)
        s = max(.001, pegas((t-a-1.35)/.5)); L.scale = (1.25*s,)*3; tampil(L, t > a+1.35); q = t*2*pi*1.9; g = seg(t, 53.4, .4); k = dict(DASAR, mata='senang', bentuk_ki='kepal', bentuk_ka='kepal'); u = .5+.5*S(q); k.update(ki=(-.42, -.18, 1.12+.62*u), ka=(.42, -.18, 1.12+.62*(1-u)), siku_ki=(-1, .1, -.1), siku_ka=(1, .1, -.1), pinggul=(.07*S(q), 0, -.03+.03*Co(2*q)), condong=(0, 0, 0), kepala_rot=(0, 9*S(q), 0)); k['angkat'] = .10*abs(S(q)); aksi(D, k, t, [('tawa', .7+.3*u)], 0, .5)
    return pose
def selimut(p, dasar):
    """selimut kotak-kotak yang jatuh mengikuti badan mobil"""
    from mathutils.bvhtree import BVHTree
    M = 34; N = 46; dp = bpy.context.evaluated_depsgraph_get(); V = []
    for j in range(M+1):
        for i in range(N+1):
            x, y = -1.75+3.5*i/N, -1.28+2.56*j/M; ok, l, *_ = dasar(x, y); V.append((x, y, l))
    z = np.array([v[2] for v in V]).reshape(M+1, N+1)
    for _ in range(3): z = np.maximum(z, (np.roll(z, 1, 0)+np.roll(z, -1, 0)+np.roll(z, 1, 1)+np.roll(z, -1, 1))/4)
    return V, z
def k13():
    """mobil pertama: berasap dikira kebakaran, bergetar dikira demam"""
    jln(True); isi(0, 0); C = CK; G = ayla((.15, 1.0, 0), -90-62+90, C, '#2F6FD0', lights=.4, plate='BENSIN'); GERAK.append(G); O = Sopir((-2.1, -1.0, 0), 26, K); P = [Emak('rol', (0, 0, 0), 0, K), PakRT((0, 0, 0), 0, K)]; kam((0, 0, 3.1), 10.2, 5); em = [ember((0, 0, 0), 0, .92, c, False) for c in ('#D3222F', '#2C7BE5')]
    for g, T in zip(em, P): g.parent = T.badan
    # selimut dibentuk dari tinggi badan mobil
    bpy.context.view_layer.update(); inv = G.matrix_world.inverted(); dg = bpy.context.evaluated_depsgraph_get(); hz = np.zeros((33, 45)); sc = bpy.context.scene
    for j in range(33):
        for i in range(45):
            x, y = -1.72+3.44*i/44, -1.0+2.0*j/32; p = G.matrix_world @ Vector((x, y, 3)); hit, l, nn, ix, ob, mm = sc.ray_cast(dg, p, Vector((0, 0, -1))); q = (inv @ l).z if hit and ob and (ob == G or ob in G.children_recursive) else .22; hz[j, i] = max(q, .22)
    for _ in range(5): h2 = np.pad(hz, 1, mode='edge'); hz = np.maximum(hz, (h2[:-2, 1:-1]+h2[2:, 1:-1]+h2[1:-1, :-2]+h2[1:-1, 2:])/4)
    def kain_s():
        a = Image.new('RGB', (512, 512), '#E94F64'); d = ImageDraw.Draw(a, 'RGBA')
        for x in (0, 128, 256, 384): d.rectangle((x, 0, x+62, 512), fill=(255, 232, 170, 150)); d.rectangle((0, x, 512, x+62), fill=(255, 255, 255, 110))
        return a
    sm = gambar_mat('selimut', kain_s, .95, (3.4, 2)); V = [((-1.72+3.44*i/44), (-1.0+2.0*j/32), hz[j, i]+.03+.012*S(i*1.1+j*.5)) for j in range(33) for i in range(45)]; F = [(j*45+i, j*45+i+1, (j+1)*45+i+1, (j+1)*45+i) for j in range(32) for i in range(44)]; sl = mesh(V, F, sm, G, 180); uvl = sl.data.uv_layers.new(name='UVMap'); [setattr(uvl.data[li], 'uv', ((sl.data.loops[li].vertex_index % 45)/44, (sl.data.loops[li].vertex_index//45)/32)) for li in range(len(sl.data.loops))]; sl.modifiers.new('t', 'SOLIDIFY').thickness = .03
    Z0 = np.array([v[2] for v in V]); XY = np.array([v[:2] for v in V]); rt = np.hypot(XY[:, 0]/1.72, XY[:, 1]); a1, a2, a3, a4, a5 = W_('knalpotnya'), W_('bawa', 3), W_('bergetar'), W_('selimut'), W_('demam')
    tm = empty((0, 0, 0), 0, 1, O.badan); selang([Vector((0, 0, 0)), Vector((0, 0, .34))], [.028]*2, mat('#F6FAFF', .15, 0, .6), tm, 6); ball(.045, (0, 0, -.02), mat('#E3202C', .2, 0, .6), tm, 3); selang([Vector((0, -.020, .02)), Vector((0, -.020, .26))], [.012]*2, mat('#E3202C', .3, emit=.4), tm, 4)
    def pose(t):
        g = seg(t, 57.3, .15); f = seg(t, a3-.1, .3); A_ = .5*g+1.3*f; G.location.z = .012*A_*abs(S2(t, 9)); G.rotation_euler[1] = math.radians(.8*A_*S2(t, 10)); G.location.x = .15+.010*A_*S2(t, 11)
        k = jalur(t, dict(DASAR, mata='senang', ka=(.46, -.40, 1.18), siku_ka=(1, .1, -.6)), (57.5, .4, dict(ki=(-.44, -.16, 1.56), siku_ki=(-1, .1, .1)), 'pegas'), (a1+.15, .35, dict(ki=(-.34, -.18, 1.50), ka=(.34, -.18, 1.50), naik=7, condong=(-7, 0, 0), kepala_rot=(-3, 0, 18)), 'pegas'), (61.9, .5, dict(ki=DASAR['ki'], ka=DASAR['ka'], condong=(0, 0, 0), kepala_rot=(0, 0, 24), naik=4, alis=-.6), 'io'), (a5-.55, .4, dict(ka=(.36, -.46, 1.36), siku_ka=(1, .1, -.6), kepala_rot=(3, 7, 14), alis=-1.0), 'pegas')); t > 57.5 and t > a1 and k.update(mata='lebar', bentuk_ki='buka' if t < 62 else 'kepal'); tampil(tm, t > a5-.6); tm.location = Vector(k['ka'])+Vector((0, -.06, -.04)); tm.rotation_euler[1] = math.radians(10); aksi(O, k, t, [('tawa', .9)] if t < a1+.1 else [('teriak', 1)] if t < 61 else [('o', .6)] if t < a5-.5 else [('sedih', .5)], 1)
        for i, (T, p, q, r1) in enumerate(((P[0], (-4.0, -2.5), (-.72, -2.15), 158), (P[1], (4.2, -1.6), (2.12, -1.6), -140))):
            t0 = a2-.35+.12*i; k = dict(HH, ki=(-.24, -.46, .86), ka=(.24, -.46, .86), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), alis=-.8, naik=5); th = 60.75+.12*i
            k = jalur(t, k, (th-.3, .28, dict(ki=(-.24, -.36, .70), ka=(.24, -.36, .70), condong=(7, 0, 0)), 'io'), (th, .22, dict(ki=(-.24, -.60, 1.30), ka=(.24, -.60, 1.30), condong=(-4, 0, 0)), 'out'), (62.0, .5, dict(ki=(-.30, -.36, .92), ka=(.30, -.36, .92), condong=(0, 0, 0), naik=3), 'io'), (a4-.55, .4, dict(ki=(-.36, -.30, 1.66), ka=(.36, -.30, 1.66), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1)), 'pegas'), (a4+.05, .4, dict(ki=(-.34, -.52, .98), ka=(.34, -.52, .98), condong=(8, 0, 0)), 'io'), (a5-.2, .5, dict(ki=DASAR['ki'], ka=DASAR['ka'], condong=(0, 0, 0), kepala_rot=(4, 8*(-1)**i, 0), alis=-1), 'io')); hh = (k['ki'], k['ka']); jalan(T, k, t, (p, q), t0, 1.0, 95 if i == 0 else -95, r1, .3, tas='dua'); k['ki'], k['ka'] = hh; tampil(em[i], t < 62.2); em[i].location = ((k['ki'][0]+k['ka'][0])/2, k['ki'][1]-.12, k['ki'][2]-.26); em[i].rotation_euler[0] = math.radians(68*io(seg(t, th-.02, .2))*(1-io(seg(t, th+.5, .3)))); T.G.rotation_euler[2] += math.radians((-60 if i == 0 else 60)*io(seg(t, a5-.2, .5))); aksi(T, k, t, [('teriak', 1)] if t < 61.4 else [('datar', 1)] if t < a5-.2 else [('sedih', .5)], 2+i, .6)
        u = seg(t, a4-.35, .75); tampil(sl, u > 0)
        if u > 0: e = np.clip(u*1.5-.5*np.clip(rt, 0, 1.4), 0, 1)**1.6; z = (Z0.max()+1.5)*(1-e)+Z0*e+.10*(1-e)*np.sin(XY[:, 0]*5+t*9)+.02*np.sin(XY[:, 0]*9+t*20)*f*0; c = np.column_stack((XY*(.86+.14*e[:, None]), z)); sl.data.vertices.foreach_set('co', c.astype('f').ravel()); sl.data.update()
    return pose
def k14():
    """patung Dio penuh bunga; dikira sudah meninggal"""
    jln(); isi(); ps = mat('#D9D6CE', .6); box((2.3, 1.7, .35), (.35, .1, 0), ps, None, .04); box((1.7, 1.25, .95), (.35, .1, .35), ps, None, .04); box((1.85, 1.4, .12), (.35, .1, 1.30), ps, None, .03); box((1.3, .03, .52), (.35, -.54, .56), mat('#3A2A18', .35, .5), None, .02); tg = empty(); text('DIO', .24, (.35, -.57, .82), mat('gold', .25, .8), tg, depth=.01, bevel=0); text('PAHLAWAN BENSIN', .105, (.35, -.57, .65), mat('gold', .25, .8), tg, depth=.01, bevel=0)
    A = Tokoh('dio', (.35, .1, 1.42), 0, 1.28); TOKOH_.remove(A); k = dict(DASAR, mata='buka', ka=(.42, -.12, 1.80), siku_ka=(1, .1, .1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), ki=(-.27, -.20, .82)); pasang_pose(A, k, 1, [('nyengir', .7)]); em_ = mat('#D9A32B', .28, .85); tua = mat('#6B4A10', .5, .6)
    for o in A.G.children_recursive:
        if o.type in ('MESH', 'CURVE') and o.data:
            for i, m in enumerate(o.data.materials): c = m.diffuse_color if m else None; o.data.materials[i] = tua if m and any(s in m.name.lower() for s in ('#0', '#1', 'ink')) else em_
    [bunga((x, y, 0), s) for x, y, s in ((-.95, -.9, 1.0), (.0, -1.15, 1.1), (1.0, -1.1, 1.05))]; E1 = Emak('rol', (0, 0, 0), 0, K); W1 = Kakek((2.0, -1.5, 0), -152, K); D = Tokoh('dio', (0, 0, 0), 0, K); bg = empty((0, 0, 0), 0, .8, E1.badan); bunga((0, 0, 0), 1, bg); kam((0, 0, 3.35), 10.6, 4); a = W_('bunga'); b = W_('meninggal')
    def pose(t):
        k = dict(DASAR, mata='buka', alis=-1, ki=(-.15, -.46, .98), ka=(.15, -.46, .98), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5)); k = jalur(t, k, (a-.35, .4, dict(ki=(-.15, -.52, .74), ka=(.15, -.52, .74), condong=(16, 0, 0), pinggul=(0, 0, -.12)), 'io'), (a+.35, .45, dict(ki=(-.10, -.40, 1.16), ka=(.10, -.40, 1.16), condong=(4, 0, 0), pinggul=(0, 0, 0), kepala_rot=(12, 0, 0)), 'io'), (b+.25, .35, dict(kepala_rot=(-4, 0, 0), naik=8), 'pegas')); hh = (k['ki'], k['ka']); jalan(E1, k, t, ((-3.8, -2.0), (-1.05, -1.75)), 67.6, 1.6, 90, 150, .5, tas='dua'); k['ki'], k['ka'] = hh; E1.G.rotation_euler[2] += math.radians(-72*io(seg(t, b-.1, .4)))
        if t < a+.05: bg.parent = E1.badan; bg.scale = (.8,)*3; bg.location = (0, k['ki'][1]-.04, k['ki'][2]-.06)
        else: bg.parent = None; bg.scale = (1.1,)*3; bg.location = (-.62, -1.75+.0, 0)
        aksi(E1, dict(k, mata='rapat' if a < t < b+.2 else 'lebar' if t > b+.2 else 'buka'), t, [('sedih', .6)] if t < b+.2 else [('teriak', 1)], 1); tangis(E1, t, .55*seg(t, a+.3, .3)*(1-seg(t, b+.2, .2)))
        k = jalur(t, dict(DASAR, mata='buka', alis=-1, kepala_rot=(14, 0, 0), ki=(-.08, -.36, .92), ka=(.08, -.36, .92), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4)), (b+.35, .35, dict(kepala_rot=(-4, 0, -10), naik=7), 'pegas')); W1.G.rotation_euler[2] = math.radians(-152+70*io(seg(t, b+.05, .4))); aksi(W1, k, t, [('datar', 1)] if t < b+.3 else [('kaget', .9)], 2)
        k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(-6, 0, 0)), (b-.55, .4, dict(kepala_rot=(-8, 0, -30), naik=6), 'io'), (b, .4, dict(ki=(-.06, -.40, 1.10), siku_ki=(-1, .1, -.5), kepala_rot=(2, 6, 0), naik=7, alis=-.5), 'pegas')); hh = k['ki']; jalan(D, k, t, ((4.4, -3.1), (.62, -2.9)), 69.55, 1.5, -90, 0, .4, tas=False); t > b and k.update(bentuk_ki='tunjuk', ki=hh); aksi(D, dict(k, mata='lebar' if t > b-.5 else 'buka'), t, [('datar', 1)] if t < b-.4 else [('kaget', .7)], 0)
    return pose
def k15():
    """telepon: pom bensinnya di mana?"""
    BG.siapkan('marketing'); BG.lampu3(); D = Tokoh('dio', (0, -1.2, 0), 0, K); HP, lp = BG.ponsel((0, 0, 0), 0, .92); HP.parent = D.badan; kam((0, 0, 2.55), 7.6, 4); a = W_('bunyi'); b = W_('mas'); c = W_('bensinnya'); s = W_('sadar')
    def pose(t):
        rg = seg(t, 72.7, .1)*(1-seg(t, 73.95, .05))*(1 if (t*1.25) % 1 < .7 else .15); k = jalur(t, dict(DASAR, mata='buka', ka=(.20, -.46, 1.12), siku_ka=(1, .1, -.6)), (73.0, .4, dict(kepala_rot=(9, 0, 6), naik=4), 'io'), (73.95, .45, dict(ka=(.335, -.10, 1.50), siku_ka=(1, -.1, -.3), kepala_rot=(0, 9, 0), naik=2), 'pegas'), (c+.25, .5, dict(kepala_rot=(0, 6, 0), naik=5, alis=-.2), 'io'), (76.6, .8, dict(kepala_rot=(3, 2, 0), alis=-1.0, naik=6, condong=(-3, 0, 0)), 'io'), (s+.05, .35, dict(naik=10, condong=(-7, 0, 0), kepala_rot=(-3, 0, 0), ki=(-.30, -.34, 1.62), siku_ki=(-1, .1, -.1)), 'pegas'))
        t > s and k.update(bentuk_ki='buka'); u = io(seg(t, 73.95, .4)); w = 1-io(seg(t, c+.2, 1.4)); tambah(k, ka=(.010*rg*S2(t, 13), 0, 0)); k['keringat'] = 3 if t > s else 1 if t > 76.4 else 0; aksi(D, dict(k, mata='senang' if 74.2 < t < c-.1 else 'lebar' if t > c+.2 else 'buka'), t, [('senyum', 1)] if t < 74.1 else [('nyengir', .9*w+.02), ('datar', 1-w)] if t < s else [('kaget', 1)], 0, .8); h = Vector(k['ka']); HP.location = h+Vector((lerp(0, .015, u), lerp(-.075, -.01, u), lerp(.13, .10, u))); HP.rotation_euler = (math.radians(lerp(62, 80, u)), math.radians(lerp(0, 0, u)), math.radians(lerp(0, 84, u)))
    return pose
def k16():
    """mobil bensin mogok didorong; di mana-mana cuma tempat cas"""
    jln(); isi(0, 0); G = ayla((.4, 3.2, 0), 0, CK, '#F2F4F7', lights=.0, plate='HABIS'); P = [Sopir((0, 0, 0), 90, K), Emak('keriting', (0, 0, 0), 90, K)]; ev(4, 7.4, 180, 0); kam((0, 1, 3.3), 11.2, 5)
    q = empty((1.6, .5, 0)); cyl(.06, 2.5, (0, 0, 0), mat('#8C949D', .3, .7), q, 0); box((2.1, .10, 1.05), (0, -.02, 2.3), mat('#17864F', .5, 0, .3), q, .05); text('POM BENSIN', .245, (0, -.085, 2.92), mat('white', .5), q, depth=.008, bevel=0); text('TIDAK ADA', .245, (0, -.085, 2.55), mat('#FFE14D', .5), q, depth=.008, bevel=0)
    def pose(t):
        x = .55*(t-79.4); G.location.x = .7+x
        for i, T in enumerate(P):
            k = dict(DASAR, mata='buka', alis=-1); y = 2.7-i*1.5; x0 = -2.95+(i*1.3); ks = dict(ki=(-.22, -.56, 1.06), ka=(.22, -.56, 1.06), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka')
            berjalan(T, k, t, ((x0-1.2, y), (x0+1.2, y)), 79.4-2.18, 4.36, 90, 90, .2, tas='dua'); T.G.location.x = x0+x; k.update(ks); k['condong'] = (24, 0, k['condong'][2]); k['kepala_rot'] = (-16, 0, 22 if i else 10); i and k.update(ki=(-.30, -.20-.12*S2(t, .9), .80), ka=(.42, -.20, 1.42+.05*S2(t, 2.4)), condong=(8, 0, 0), bentuk_ki='kepal'); aksi(T, dict(k, keringat=3), t, [('i', .7)] if i == 0 else ngomong(t, 77, 82), 1+i, .4)
    return pose
def k17():
    """massa bertoa mencari Dio; Dio kabur diam-diam di belakang mereka"""
    jln(); isi(); P = [Emak('rol', (-1.75, -1.0, 0), 0, K), Sopir((1.75, -1.0, 0), 0, K), Kakek((0, -1.75, 0), 0, K), walikota((.78, .35, 0), 0, K), Emak('keriting', (-.80, .35, 0), 0, K)]; TB = [pasang_toa(T) for T in P]; G = ev(9, 4.4, 0, 4, 1.62, True); D = Tokoh('dio', (0, 0, 0), 0, 1.12); kam((0, 0, 3.0), 10.2, 14); a = W_('kabur'); b = W_('bunyi', 1); c = W_('dikira', 7)
    D.G.parent = G; D.G.location = (.05, -.1, .62); D.G.scale = (.82,)*3; D.G.rotation_euler[2] = math.radians(20); l = lampu_titik((0, 0, 0), 10, '#FFF1DC', .2); l.parent = G; l.location = (.3, -.75, 1.35); l.visible_camera = l.visible_glossy = l.visible_transmission = False
    def pose(t):
        u = seg(t, a-.35, 3.4); G.location.x = lerp(-7.2, 9.5, .82*u+.18*io(u)); kk = dict(DASAR, mata='lebar', kepala_rot=(4, 0, 12*S2(t, .6)), alis=-.6, ki=(-.2, -.4, .95), ka=(.2, -.4, .95), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), keringat=3); aksi(D, kk, t, [('i', .8)], 0, .4); polos(D)
        for i, T in enumerate(P):
            s = -1 if T.G.location.x < 0 else 1; tr = 1-seg(t, 83.0+.05*i, .25); w = .5+.5*S2(t, 2.6, i*1.3); q = jalur(t, dict(HH, **PEGANG, ki=(-.42, -.16, 1.72), siku_ki=(-1, .1, .1), alis=-1, condong=(6, 0, 0), kepala_rot=(-4, 0, 0)), (83.05+.07*i, .45, dict(**TURUN, ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), condong=(0, 0, 0), kepala_rot=(0, 0, -20*s), alis=-.3, naik=3), 'io'), (84.3+.1*i, .5, dict(kepala_rot=(0, 0, 16*s), lirik=(2*s, 0)), 'io'), (b+.15, .3, dict(naik=8, lirik=(0, 0), kepala_rot=(-3, 0, 0), condong=(-4, 0, 0)), 'pegas'))
            tambah(q, ki=(0, 0, .12*tr*S2(t, 2.6, i*1.3))); q['angkat'] = .09*tr*abs(S2(t, 1.3, i))
            if i != 2:
                ar = math.degrees(math.atan2(P[2].G.location.x-T.G.location.x, -(P[2].G.location.y-T.G.location.y))); v = io(seg(t, c-.15+.06*i, .5)); T.G.rotation_euler[2] = math.radians(ar*.55*v); q = jalur(t, q, (c-.12+.06*i, .4, dict(kepala_rot=(6, 0, ar*.40), condong=(5, 0, 0), alis=-1, naik=2), 'pegas')); mm = [('teriak', .25+.75*w)] if tr > .4 else [('datar', 1)] if t < b+.1 else [('kaget', .5)] if t < c else [('protes', .6)]
            else: q = jalur(t, q, (c+.05, .35, dict(kepala_rot=(0, 0, 0), naik=9, condong=(-3, 0, 0), ki=(-.34, -.44, 1.22), siku_ki=(-1, .1, -.6)), 'pegas')); g = seg(t, c+.45, .15); tambah(q, kepala_rot=(0, 0, 17*g*S2(t, 2.0)), ki=(.07*g*S2(t, 2.0), 0, 0)); t > c+.05 and q.update(bentuk_ki='buka'); mm = [('teriak', .25+.75*w)] if tr > .4 else [('datar', 1)] if t < b+.1 else [('kaget', .5)] if t < c+.1 else [('i', .8)]; q['keringat'] = 3 if t > c+.1 else 0
            aksi(T, q, t, mm, 1+i); ikut_toa(TB[i], q)
    return pose
# ---------------------------------------------------------------- mesin render
RG.SHOT, RG.rentang, RG.TEPI = SHOT, rentang, {}
def mulai(n): reset(); GERAK.clear(); TOKOH_.clear(); bpy.context.scene.render.film_transparent = False; bpy.context.scene.view_settings.exposure = 0; p = globals()[n](); atur_cycles(); bpy.context.scene.cycles.transparent_max_bounces = 12; return p
def buang_sisa():
    for o in bpy.data.objects:
        if o.type == 'MESH' and not o.parent and o.data and max(o.dimensions) < .5 and (o.matrix_world@Vector(o.bound_box[0])).length < .6: o.hide_render = True
def utama(A):
    sk, spp = float(A[2]), int(A[3]); W, Hh = round(1080*sk), round(1920*sk)
    for tugas in A[1].split(','):
        n, _, rg = tugas.partition(':'); a, b = rentang(n)
        if rg: p, q = map(int, rg.split('-')); a, b = max(a, p), min(b, q)
        e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True); pose = mulai(n); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 1; ada = set()
        for f in range(a, b):
            tanda = f'{e}/{f:04d}.ok'; ls = fase(n, f/30)
            if os.path.exists(tanda): continue
            t1 = time.time(); pose(f/30); nm = f'latar_{ls}' if ls else 'penuh'
            if nm not in ada:
                ada.add(nm); buang_sisa()
                if not os.path.exists(f'{e}/{nm}.kunci'): open(f'{e}/{nm}.kunci', 'w').close(); ls and kosongkan(True); s.render.use_border = False; render(f'{e}/{nm}.tmp.png', W, Hh, 40); os.replace(f'{e}/{nm}.tmp.png', f'{e}/{nm}.png'); ls and kosongkan(False)
            x0, y0, x1, y1 = KOTAK.get(n, (0, 0, 1, 1)); B = kotak_gerak(n, W, Hh) if ls else [(int(x0*W), int(y0*Hh), int(x1*W), int(y1*Hh))]; t2 = time.time(); [gambar(e, f'{f:04d}', W, Hh, spp, q) for q in B]; open(tanda, 'w').close(); print(n, f, round(t2-t1, 2), round(time.time()-t2, 2), round(sum((q[2]-q[0])*(q[3]-q[1]) for q in B)/W/Hh, 2), flush=True)
if __name__ == '__main__' and _A[1] == 'uji':
    k, spp, n0 = float(_A[4]), int(_A[5]), None
    for x in _A[3].split(','):
        n, d = x.split(':')
        if n != n0: t0 = time.time(); pose = mulai(n); n0 = n; print(n, 'siap', round(time.time()-t0, 1), flush=True)
        pose(float(d)); buang_sisa(); render(os.path.abspath(f'{_A[2]}/{n}_{float(d):07.2f}.png'), round(1080*k), round(1920*k), spp); print(x, flush=True)
elif __name__ == '__main__': utama(_A[1:])
