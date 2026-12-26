"""Gerakan video "Seratus Brosur" (138,43 detik, 30 fps). Mesin render sama dengan rice_gerak.
python brosur_gerak.py <folder> <adegan[:mulai-selesai],...> [skala] [sampel] [langkah]     frame = detik video x 30
Adegan berpocong: b1 (jauh), b8, m10 (kaca spion), b10, b11, b13."""
import rice_gerak as RG
from rice_gerak import *
from iqbal import Iqbal; from ilham import Ilham
from brosur_set import brosur, tumpukan, stempel_, senter, bulan, malam_angker, tanah, rumput, kamboja, nisan, rumah_gelap, kampung, kuburan, ponsel, kamar, JAJAR, BIRU       # terakhir: nama yang sama memakai versi ini
SHOT = dict(b1=(0, 9.2), b2=(9.2, 17.7), b3=(17.7, 23.4), b4=(23.4, 32.3), b5=(32.3, 51.45), b7=(51.45, 64.4), b8=(64.4, 72.6), b9=(72.6, 77.1), c9=(77.1, 80.5), m10=(80.5, 87.35), b10=(87.35, 97.3), b11=(97.3, 101.0), b12=(101.0, 109.4), b13=(109.4, 122.1), b14=(122.1, 126.8), b15=(126.8, 133.3), b16=(133.3, 138.43))
import numpy as np
import pocong; pocong.SAMA_DIO = 1                                    # ukuran sudah disetel per adegan
from pocong import Pocong, EKSPRESI, campur, lompat as lompat_p
AKHIR = 4153
MD = dict(ki=(-.17, -.50, .88), ka=(.17, -.50, .88), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1))
def dekap(T, n=10):
    """tumpukan brosur didekap di depan dada, sampul menghadap penonton"""
    B = tumpukan(T.badan, n); B.location = (0, -.53, .70); B.rotation_euler[0] = math.radians(-8); return B
def tangan_pucat(p=None):
    """tangan pucat terjulur ke +X; pergelangan tenggelam di kegelapan pintu"""
    G = empty((0, 0, 0), 0, 1, p); k = mat('#AEBBB4', .7); ku = mat('#6E7A78', .5); selang([Vector((-1.3, 0, -.05)), Vector((-.6, 0, 0)), Vector((0, 0, 0))], [.085, .075, .060], k, G, 6); ball(.090, (.07, 0, 0), k, G, 4, (1.15, .55, .95))
    for i in range(4): z = .066-.044*i; L = (.20, .23, .22, .17)[i]; selang([Vector((.12, 0, z)), Vector((.12+L*.55, -.012, z+.008)), Vector((.12+L, -.004, z-.010))], [.026, .024, .018], k, G, 4); ball(.015, (.12+L-.006, -.010, z-.004), ku, G, 2, (1.2, .7, .9))
    selang([Vector((.04, -.03, .06)), Vector((.10, -.07, .12)), Vector((.17, -.07, .14))], [.030, .026, .018], k, G, 4); return G

# ---------------------------------------------------------------- kantor
def b2():
    siapkan('marketing'); lampu3(); H = Hendra((.86, -1.0, 0), -32, K); D = Tokoh('dio', (-.80, -1.2, 0), 26, K); B1, B2 = tumpukan(H.badan), dekap(D); B1.scale = B2.scale = (1.05,)*3; kam((0, 0, 2.75), 9.2, 5); A = 12.35
    def pose(t):
        k = jalur(t, dict(HH, **MD, alis=.4), (11.75, .5, dict(ki=(-.36, -.62, 1.00), ka=(.02, -.66, 1.00), condong=(9, 0, 0)), 'io'), (A+.12, .5, dict(condong=(0, 0, 0), ki=(-.30, -.13, .66), ka=(.30, -.13, .66)), 'io'), (13.7, .4, dict(ka=(.36, -.30, 1.34), siku_ka=(1, .1, -.6), kepala_rot=(3, 0, 4)), 'pegas'), (15.1, .4, dict(ki=(-.46, -.44, 1.16), siku_ki=(-1, .1, -.6), ka=(.30, -.13, .66), condong=(9, 0, 0), kepala_rot=(5, 0, -4)), 'pegas'))
        k.update(bentuk_ka='tunjuk' if 13.75 < t < 15.1 else 'buka' if t < A+.2 else 'kepal', bentuk_ki='tunjuk' if t > 15.15 else 'buka' if t < A+.2 else 'kepal'); B1.location = (sum(v[0] for v in (k['ki'], k['ka']))/2, k['ki'][1]-.03, k['ki'][2]-.18)
        w = (.5+.5*S2(t, 3.6))*(.6+.4*S2(t, 1.3, 1)); hd(k, t, 0); pasang_pose(H, k, kedip(t, 10.3, 12.9, 14.9, 16.6), [('protes', .6*(1-w)+.1), ('teriak', w if t > 13.7 else .35*w)]); tampil(B1, t < A); tampil(B2, t >= A)
        k = jalur(t, dict(HH, kepala_rot=(-3, 0, 6), lirik=(2, 0), naik=2, alis=-.4), (11.9, .45, dict(ki=(-.17, -.56, .92), ka=(.17, -.56, .92), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), kepala_rot=(7, 0, 4)), 'io'), (A, .5, dict(ki=MD['ki'], ka=MD['ka'], pinggul=(0, 0, -.05), condong=(-6, 0, 0), naik=5), 'pegas'), (15.2, .3, dict(condong=(-9, 0, 0), kepala_rot=(-5, 0, 8), alis=-.9), 'pegas'))
        if t > 11.9: k.update({q: MD[q] for q in ('bentuk_ki', 'bentuk_ka', 'jempol_ki', 'jempol_ka')})
        k['keringat'] = 2 if t > 12.6 else 0; hd(k, t, 2); pasang_pose(D, dict(k, mulut='gelombang' if t > 12.4 else 'senyum'), kedip(t, 9.9, 11.4, 13.6, 16.2), [('kaget', 1)] if A+.05 < t < 13.4 else None)
    return pose
def b12():
    """pagi: Dio masuk segar, meja SPV kosong"""
    siapkan('marketing'); lampu3(); D = Tokoh('dio', (-.55, -1.3, 0), 0, K); kam((0, 0, 2.75), 9.2, 5); ky = mat('#7A4A2C', .45, 0, .2)
    box((1.7, .9, 1.20), (1.55, -1.0, 0), ky, None, .03); box((1.82, 1.0, .08), (1.55, -1.0, 1.20), mat('#8F5B38', .4, 0, .3), None, .02); g = empty((1.55, -1.42, 1.28)); box((.95, .10, .25), (0, 0, 0), mat('#15181F', .4), g, .02); text('SPV GALAK', .125, (0, -.056, .125), mat('gold', .35, .7), g, depth=.004, bevel=0)
    q = empty((1.55, .15, 0)); box((.95, .22, 1.25), (0, .12, 1.15), mat('#20242C', .5), q, .10); box((.95, .8, .16), (0, -.2, .95), mat('#20242C', .5), q, .06); cyl(.06, .9, (0, 0, .05), mat('#8C949D', .3, .8), q)
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka', naik=2, kepala_rot=(-3, 0, 0)), (104.5, .5, dict(ki=(-.52, -.10, 1.52), ka=(.52, -.10, 1.52), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1), condong=(-6, 0, 0), kepala_rot=(-10, 0, 0)), 'pegas'), (105.9, .5, dict(ki=DASAR['ki'], ka=DASAR['ka'], siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), condong=(0, 0, 0), kepala_rot=(0, 0, 0)), 'io'), (106.8, .5, dict(kepala_rot=(3, 0, 36), lirik=(4, -1), naik=4, condong=(3, 0, 6)), 'io'), (108.5, .5, dict(kepala_rot=(0, 5, 0), lirik=(0, 0), naik=1, condong=(0, 0, 0)), 'pegas'))
        if t < 103.6: jalan(D, k, t, ((-3.7, -2.0), (-.55, -1.3)), 100.9, 2.5, 78, 2, .5)
        else: D.G.location = (-.55, -1.3, 0); D.G.rotation_euler[2] = math.radians(2)
        hd(k, t, 0); pasang_pose(D, dict(k, mata='senang' if 104.6 < t < 105.9 else 'buka'), kedip(t, 102.0, 104.2, 106.5, 108.2), [('tawa', 1)] if 104.6 < t < 106 else [('o', .7)] if 107 < t < 108.4 else SN)
    return pose
def b14():
    """Daeng Ilham (bersongkok) dan Iqbal (tanpa songkok) kebingungan"""
    siapkan('marketing'); lampu3(); I = Ilham((-.80, -1.2, 0), 12, K, songkok=True); Q = Iqbal((.82, -1.2, 0), -12, K); kam((0, 0, 2.75), 9.2, 5)
    def pose(t):
        g = (.5+.5*S2(t, 2))*seg(t, 122.9, .3)*(1-seg(t, 125.8, .3)); k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(0, 0, 14), naik=2), (122.6, .5, dict(ka=(.30, -.20, 1.78), siku_ka=(1, .1, .1), kepala_rot=(4, 8, 14), alis=-.5), 'io'), (124.4, .4, dict(kepala_rot=(0, -4, 24), naik=5), 'pegas'), (125.9, .4, dict(ki=(-.50, -.34, 1.02), ka=(.50, -.34, 1.02), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), kepala_rot=(0, 6, 4)), 'pegas'))
        k['bentuk_ka'] = k['bentuk_ki'] = 'buka'; tambah(k, ka=(.03*g, 0, .04*g)); hd(k, t, 0); k.pop('kelopak', 0); I.pose(**{**k, 'mulut': 'bingung', 'mata': 'buka' if kedip(t, 123.4, 125.5) > .4 else 'senang'})
        k = jalur(t, dict(DASAR, kepala_rot=(0, 0, -14)), (124.2, .4, dict(ki=(-.50, -.36, 1.04), ka=(.50, -.36, 1.04), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), kepala_rot=(0, -6, -20), naik=4), 'pegas'), (125.9, .4, dict(kepala_rot=(0, 6, -4)), 'pegas')); t > 124.3 and k.update(bentuk_ki='buka', bentuk_ka='buka'); hd(k, t, 1.6); k.pop('kelopak', 0); Q.pose(**{**k, 'mulut': 'o' if 124.3 < t < 125.8 else 'datar', 'mata': 'lebar' if 124.3 < t < 125.8 else 'datar'})
    return pose
def b15(dekat=False):
    """Dio merapikan stempel dan brosur; stempel nomornya ternyata nomor SPV"""
    siapkan('marketing'); lampu3(); D = Tokoh('dio', (0, -.9, 0), 0, K); kam((-.62, 0, 2.05), 4.7, 6) if dekat else kam((0, 0, 2.6), 8.4, 6); ky = mat('#7A4A2C', .45, 0, .2); box((4.4, 1.1, 1.22), (0, -1.95, 0), ky, None, .03); box((4.6, 1.2, .08), (0, -1.95, 1.22), mat('#8F5B38', .4, 0, .3), None, .02)
    P = stempel_(None, 1.5); T1 = brosur(None, 1.55, stempel=False); T1.location = (-1.15, -2.42, 1.33); T1.rotation_euler = (math.radians(-14), 0, math.radians(8)); [setattr(q, 'location', v) for q, v in ((tumpukan(None, 8, 1.2), (1.45, -1.75, 1.30)),)]
    z = empty((0, 0, 0), parent=T1); pt = mat('#2B4FA8', .6); box((.27, .002, .078), (0, -.0045, .012), pt, z, 0); box((.256, .002, .066), (0, -.0055, .018), mat('#F6F1E6', .6), z, 0); text('SPV GALAK', .036, (0, -.0070, .064), pt, z, depth=.0006, bevel=0); text('08XX-XXXX', .030, (0, -.0070, .034), pt, z, depth=.0006, bevel=0)
    GERAK.extend((P, T1))
    def pose(t):
        R = 129.9; x = lerp(.62, .12, io(seg(t, 128.4, .6))); y = -2.05; zz = 1.30+.16*S(pi*seg(t, 128.4, .6)); P.location = (x, y, zz); P.rotation_euler[2] = .5*(1-io(seg(t, 128.8, .5)))
        k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(0, 0, 0), naik=1), (128.2, .4, dict(kepala_rot=(10, 0, 6), lirik=(1, -3)), 'io'), (R, .5, dict(kepala_rot=(3, 0, 0), lirik=(0, 0)), 'io'), (131.6, .6, dict(kepala_rot=(4, 0, -20), lirik=(-3, -2)), 'io'), (134.8, .5, dict(kepala_rot=(0, 5, 0), lirik=(0, 0), naik=4), 'pegas'))
        for s_, tt in (('ka', P.location+Vector((.02, .02, .33))), ('ki', Vector((-.62, -1.75, 1.42)))): q = dict(k); tangan_di(D, q, tt, s_); u = io(seg(t, 128.0, .45))*(1-io(seg(t, R+.1, .5))) if s_ == 'ka' else 1; k[s_] = tuple(lerp(a, b, u) for a, b in zip((.30, -.42, .92), q[s_])); k['siku_'+s_] = (1 if s_ == 'ka' else -1, .2, -.4)
        hd(k, t, 0, .7); u = io(seg(t, 131.4, .7)); T1.scale = (1.55+.15*u,)*3; pasang_pose(D, dict(k, mata='senang' if t > 135.0 else 'buka'), kedip(t, 127.6, 129.6, 131.2, 133.4), [('tawa', 1)] if t > 135 else SN)
    return pose

def b16(): return b15(True)                                              # dekat: nomor di brosur terbaca

# ---------------------------------------------------------------- maghrib
def gorengan(loc):
    G = empty(loc, 0, 1); ky = mat('#B5652E', .6); box((2.3, 1.0, .85), (0, 0, .45), ky, G, .03); box((2.45, 1.1, .07), (0, 0, 1.30), mat('#D8A05A', .5), G, .01); [cyl(.26, .08, (x, -.52, .28), mat('#22262E', .6), G, .02, (90, 0, 0), 32) for x in (-.8, .8)]; [box((.06, .06, 1.75), (x, y, 1.35), ky, G, 0) for x in (-1.15, 1.15) for y in (-.45, .45)]
    for i in range(8): box((.34, 1.5, .05), (-1.19+.34*i, 0, 3.10), mat('#D3202C' if i % 2 else '#F7F1E2', .7), G, 0); box((.34, .04, .22), (-1.19+.34*i, -.76, 2.93), mat('#D3202C' if i % 2 else '#F7F1E2', .7), G, 0)
    text('GORENGAN', .26, (0, -.56, .84), mat('#FFF0C8', .5), G, depth=.008, bevel=0); R = random.Random(4); box((1.5, .7, .05), (.32, 0, 1.37), mat('#C9CDD2', .3, .7), G, .01)
    for i in range(26): ball(.095, (.32+R.uniform(-.62, .62), R.uniform(-.25, .25), 1.46+R.uniform(0, .12)), mat(('#D98A2B', '#C67A22', '#E39B3A')[i % 3], .7), G, 2, (1.3, .8, .7))
    return G
def b3():
    langit('#4A3A72', '#FF9A58', 34, .95); box((70, 60, .1), (0, 0, -.1), mat('#7C6A62', .9), None, 0); R = random.Random(4); [box((2.6, 2, R.uniform(2.6, 5)), (-14+3.2*i, 14, 0), mat('#4B3A58', .95), None, 0) for i in range(10)]; dunia_('#B98A9E', .55); lampu_area((-7, 4, 6), 3, 1100, '#FF9A55', (0, -1, 1.5)); lampu_area((3, -9, 4), 4, 330, '#FFD3B0', (0, -1, 2)); s_ = ball(1.7, (-4.2, 30, 5.2), mat('#FFD48A', emit=2.6), None, 4); s_.visible_shadow = False; bpy.context.scene.view_settings.exposure = 0
    gorengan((1.05, .1, 0)); lampu_titik((1.05, -.4, 2.75), 40, '#FFD08A', .1); D = Tokoh('dio', (-1.05, -1.2, 0), 14, K); dekap(D); kam((0, 0, 2.75), 9.2, 3)
    C = empty((.18, -.62, 1.62)); C.rotation_euler = (math.radians(14), math.radians(180), 0); o = putar([(.012, -.26), (.10, -.02), (.16, .16)], mat('#F6F1E6', .7), C, 32); C.rotation_euler = (math.radians(10), 0, 0); [box((.10, .004, w), (x, -.125, z), mat(c, .5), C, 0, (-20, 0, 0)) for x, z, w, c in ((0, .02, .10, '#D3122E'),)]; [ball(.075, (.075*Co(a), .075*S(a), .18), mat('#D98A2B', .7), C, 2, (1.2, 1, .8)) for a in (0, 1.6, 3.1, 4.7)]; GERAK.append(C)
    def pose(t):
        k = jalur(t, dict(DASAR, **MD, mata='buka', kepala_rot=(6, 0, -12), alis=-.8, kelopak=.8), (20.6, .5, dict(kepala_rot=(5, 0, 30), lirik=(4, -1), naik=4, kelopak=1), 'io'), (22.2, .5, dict(kepala_rot=(12, 0, 6), lirik=(0, -2), naik=0, alis=-1, condong=(5, 0, 0), pinggul=(0, 0, -.03), kelopak=.6), 'io')); hd(k, t, 0); pasang_pose(D, dict(k, mulut='gelombang'), kedip(t, 18.4, 20.3, 21.8, 23.1)); C.location.z = 1.62+.04*abs(S2(t, 1))
    return pose

# ---------------------------------------------------------------- kampung malam
def b4():
    kampung(); D = Tokoh('dio', (0, 0, 0), 180, K); tumpukan(D.badan).location = (0, -.53, .70); kam((0, 0, 3.3), 9.6, 4)
    def pose(t):
        k = jalur(t, dict(DASAR, **MD, mata='buka'), (27.7, .7, dict(kepala_rot=(0, 0, 38)), 'io'), (29.2, .8, dict(kepala_rot=(0, 0, -38)), 'io'), (30.8, .6, dict(kepala_rot=(-4, 0, 0)), 'io')); jalan(D, k, t, ((.3, -5.4), (0, .2)), 23.3, 4.0, 180, 180, .4, tas='dua'); hd(k, t, 0, .8); pasang_pose(D, k, 1, SN)
    return pose
PT = (-1.85, .05, 1.95)                                                  # pintu-pintu rumah petak
def petak():
    """deret rumah petak bambu, tiga pintu terbuka yang di dalamnya gelap gulita"""
    malam_angker(); tanah(); ky = mat('#574A3E', .9); gl = mat('#2B2524', .9); hit = mat('#020306', 1); y = 1.2; L = [(p-.46, p+.46, 0, 3.0) for p in PT]; dinding(-5, 5, 3.9, y, ky, L, .14); [box((.025, .02, 3.9), (x, y-.01, 0), gl, None, 0) for x in [-4.9+.24*i for i in range(41)] if all(abs(x-p) > .52 for p in PT)]
    for p in PT: [box((.12, .24, 3.05), (p+sg*.50, y+.02, 0), gl, None, .01) for sg in (1, -1)]; box((1.12, .24, .13), (p, y+.02, 3.0), gl, None, .01)
    box((10, .02, 4), (0, y+1.6, 0), hit, None, 0); box((10, 1.6, .02), (0, y+.85, .012), hit, None, 0); box((10, 1.6, .02), (0, y+.85, 3.6), hit, None, 0)
    hull([(x, a, z) for x in (-5.6, 5.6) for a, z in ((y-1.2, 3.75), (y-1.2, 3.86), (y+1.6, 5.4), (y+2.5, 3.8))], mat('#2A2626', .95), None, .02); [selang([Vector((-5.5+.33*i, y-1.28, 3.80)), Vector((-5.5+.33*i, y+1.6, 5.44))], [.075, .05], mat('#3A3432', .95), None, 2) for i in range(34)]
    kamboja((-3.6, 7, 0), 2.2, 3); kamboja((4.2, 10, 0), 2.4, 8); rumput([(random.Random(i).uniform(-4, 4), random.Random(i+9).uniform(-3.8, -.1), .4) for i in range(26)])
SERAH = (33.75, 35.95, 38.1)
def b5():
    petak(); D = Tokoh('dio', (PT[0]+.95, -.55, 0), 0, K); B = dekap(D); kam((0, 0, 2.95), 8.9, 3); lampu_area((-1.5, -7, 3.2), 1.6, 330, '#C9D8F4', (0, -.5, 2.0)); X = [PT[i]+.62 for i in range(3)]; TP = []
    for p in PT: h = tangan_pucat(); h.scale = (1.35,)*3; h.rotation_euler = (0, math.radians(8), math.radians(-52)); b = brosur(h, .85); b.location = (.30, -.03, -.05); b.rotation_euler = (0, 0, math.radians(52)); GERAK.append(h); TP.append((h, b, p))
    S1 = brosur(None, 1.28); GERAK.append(S1)
    def pose(t):
        k = dict(DASAR, **MD, mata='buka', naik=1); ak = None
        for i, s0 in enumerate(SERAH):
            h, b, p = TP[i]; u = io(seg(t, s0-.55, .5)); v = io(seg(t, s0+.45, .8)); rs = io(seg(t, 47.2+.25*i, .7)); m = u*(1-.42*v)+.25*rs; h.location = (p-.42+.36*m, 1.55-1.02*m, 1.98+.03*S2(t, P3, i)); tampil(h, m > .02); tampil(b, m > .02 and t >= s0+.10)
        if t < 33.0: jalan(D, k, t, ((-3.6, -.75), (X[0], -.45)), 31.9, 1.1, 84, 150, .35, tas='dua')
        elif t < 34.55: D.G.location = (X[0], -.45, 0); D.G.rotation_euler[2] = math.radians(150)
        elif t < 35.45: jalan(D, k, t, ((X[0], -.45), (X[1], -.45)), 34.55, .85, 100, 150, .3, tas='dua'); D.G.rotation_euler[2] += math.radians(50)*(1-io(seg(t, 34.55, .3)))
        elif t < 36.75: D.G.location = (X[1], -.45, 0); D.G.rotation_euler[2] = math.radians(150)
        elif t < 37.65: jalan(D, k, t, ((X[1], -.45), (.98, -.45)), 36.75, .85, 100, 212, .3, tas='dua'); D.G.rotation_euler[2] += math.radians(50)*(1-io(seg(t, 36.75, .3)))
        else: D.G.location = (.98, -.45, 0); D.G.rotation_euler[2] = math.radians(lerp(212, 366, io(seg(t, 39.5, .7))))
        k = jalur(t, k, (40.4, .5, dict(alis=-.7, naik=5, kepala_rot=(-4, 5, 0)), 'pegas'), (42.2, .6, dict(kepala_rot=(4, 8, 0), alis=-1), 'io'), (44.2, .5, dict(kepala_rot=(10, 0, 0), kelopak=.55, condong=(5, 0, 0)), 'io'), (45.9, .4, dict(kepala_rot=(0, 0, 0), kelopak=1, condong=(0, 0, 0), alis=0, naik=2), 'pegas'), (47.7, .7, dict(kepala_rot=(0, 0, -34), lirik=(-4, 0), naik=5), 'io'), (50.2, .35, dict(kepala_rot=(-5, 0, 0), lirik=(0, 0), naik=7, alis=-.6, condong=(-6, 0, 0), ki=(-.15, -.46, .98), ka=(.15, -.46, .98)), 'pegas'))
        S1v = False
        for i, s0 in enumerate(SERAH):
            if s0-.45 < t < s0+.5:
                h = TP[i][0]; tgt = h.matrix_world @ Vector((.30, -.03, .02)); bpy.context.view_layer.update(); tgt = h.matrix_world @ Vector((.33, -.03, .10)); q = dict(k); tangan_di(D, q, tgt+Vector((.10, -.10, 0)), 'ka' if i < 2 else 'ki'); s_ = 'ka' if i < 2 else 'ki'; u = io(seg(t, s0-.42, .4))*(1-io(seg(t, s0+.12, .36))); k[s_] = tuple(lerp(a, b, u) for a, b in zip(k[s_], q[s_]))
                if t < s0+.10 and u > .15: S1v = True; bpy.context.view_layer.update(); S1.location = D.badan.matrix_world @ Vector(k[s_])+Vector((-.08, .02, -.12)); S1.rotation_euler = (0, 0, 0)
        tampil(S1, S1v); g = seg(t, 48.6, .5); tambah(k, pinggul=(.006*g*S2(t, 7), 0, 0)); hd(k, t, 0, .8); md = 'senang' if 40.5 < t < 44.2 else 'lebar' if t > 47.9 else 'buka'
        pasang_pose(D, dict(k, mata=md, mulut='gelombang'), kedip(t, 40.2, 45.0, 46.4, 47.7, 49.3), None if t > 44.3 and t < 46 or 47.9 < t < 50.2 else [('kaget', 1)] if t >= 50.2 else DM if t >= 46 else SN)
    return pose
def b7():
    """senter merayap di batu nisan, dari nama ke tanggal"""
    kuburan(.2); nisan((.42, 1.1, 0), 0, 2.05, 0, ('ALM. UDIN', 'LAHIR 1901', 'WAFAT 1945')); D = Tokoh('dio', (-1.02, -1.35, 0), 158, K); T_, l = senter(None, 1.45, 520); GERAK.append(T_); kam((-.1, 0, 2.65), 8.6, 3); lampu_area((-3.5, -5.5, 3.4), 1.4, 150, '#A9C2EA', (-1, -1.4, 2.2))
    def pose(t):
        k = jalur(t, dict(DASAR, mata='buka', ka=(.26, -.52, 1.02), siku_ka=(1, .1, -.5), jempol_ka=(0, 0, 1), kepala_rot=(3, 0, 6)), (55.6, .5, dict(kepala_rot=(0, 0, 8)), 'io'), (57.2, .6, dict(kepala_rot=(5, 0, 8)), 'io'), (58.8, .6, dict(kepala_rot=(8, 0, 8)), 'io'), (61.0, .4, dict(kepala_rot=(-2, 0, 8), condong=(-5, 0, 0)), 'pegas'), (62.8, .5, dict(condong=(-9, 0, 0), kepala_rot=(-6, 0, 8), ki=(-.24, -.42, 1.30), siku_ki=(-1, .1, -.5)), 'pegas'))
        g = seg(t, 60.9, .4); tambah(k, pinggul=(.006*g*S2(t, 7), 0, 0)); hd(k, t, 0, .8); pasang_pose(D, k, 1, DM); bpy.context.view_layer.update(); p = D.badan.matrix_world @ Vector(k['ka']); T_.location = p+Vector((.02, .02, .05)); a = Vector((.42, 1.0, lerp(lerp(lerp(.5, 1.95, io(seg(t, 52.3, 1.0))), 1.42, io(seg(t, 56.6, .8))), 1.02, io(seg(t, 58.6, .8)))+.55*io(seg(t, 60.6, .7)))); a.x += .05*S2(t, P3)+.02*g*S2(t, 5); T_.rotation_euler = (a-T_.location).to_track_quat('-Y', 'Z').to_euler(); q = 1 if t > 52.25 else 0
        l.data.energy = 620*q; l.data.spot_size = math.radians(lerp(26, 36, io(seg(t, 60.6, .7))))
    return pose

# ---------------------------------------------------------------- mobil malam
SOP = dict(DASAR, mata='lebar', ki=(-.22, -.50, .98), ka=(.22, -.50, .98), kepala_rot=(4, 0, 8), alis=-.7, naik=3, keringat=2)
def sopir_dio(G, x=.03, rot=58): Q = Tokoh('dio', (0, 0, 0), 0, 1.12); naik(Q, G, x, -.36, 1.12, rot); return Q
def b9():
    """Dio lari ke balik mobil, muncul di kursi sopir, lalu tancap gas"""
    kuburan(.2, 5); mesh([(x, y, .02) for y in (-4.6, 1.0) for x in (-30, 30)], [(0, 1, 3, 2)], mat('#3B3F47', .8), None); G, E_ = sigra_((2.1, -.9, 0), lampu=1); x0 = 2.1; D = Tokoh('dio', (0, 0, 0), 90, K); Q = sopir_dio(G); l = lampu_titik((0, 0, 0), 26, '#FFE2BC', .2); l.parent = G; l.location = (-.1, -.62, 1.40); GERAK.append(G); kam((.1, 0, 4.0), 14.6, 3); lampu_area((-2, -8, 3.4), 1.8, 420, '#C9D8F4', (0, -1, 1.6)); M = 74.55
    def pose(t):
        k = dict(DASAR, mata='lebar', mulut='o', alis=-.8, naik=4, keringat=2)
        berjalan(D, k, t, ((-5.0, -3.5), (1.75, -3.3)), 72.35, 1.95, 90, 90, .2); k['ki'] = (-.24, -.30+.12*S2(t, 3), 1.02); k['ka'] = (.24, -.30-.12*S2(t, 3), 1.02); k['condong'] = (12, 0, k['condong'][2]); hd(k, t, 0, .4); pasang_pose(D, k, 1, [('teriak', 1)]); tampil(D.G, t < 74.3)
        u = max(0, t-75.2); x = .5*4.6*u*u; G.location.x = x0+x; r = seg(t, 74.7, .1); G.location.z = .010*r*S2(t, 11)-.05*S(pi*seg(t, 74.35, .3)); G.rotation_euler[1] = math.radians(-1.6*io(seg(t, 75.1, .3))*(1-.6*seg(t, 76.0, .6))); mobil_sigra.drive(G, x)
        k = dict(SOP); v = io(seg(t, 74.3, .35)); tambah(k, pinggul=(0, 0, -.30*(1-v)), kepala_rot=(-8*seg(t, 75.1, .2), 0, 0)); hd(k, t, 1, .5); pasang_pose(Q, k, 1, [('teriak', .8), ('i', .3)]); polos(Q); tampil(Q.G, t > 74.25)
    return pose
def malam_mobil():
    """mobil di jalan malam tanpa latar; pemandangan malam digeser saat menyusun"""
    dunia_('#2A4270', .75); lampu_area((1, -10, 6), 4, 1100, '#B9CDF4', (4.5, -1.5, 1.4)); lampu_area((10, 3, 7), 3, 900, '#8FB0F2', (5, -1, 1.5)); box((60, 32, .1), (4, -14, -.1), mat('#2F343D', .8), None, 0); bpy.context.scene.render.film_transparent = True; bpy.context.scene.view_settings.exposure = 0; G, E_ = sigra_(MB, lampu=1); l = lampu_titik((0, 0, 0), 30, '#FFE2BC', .2); l.parent = G; l.location = (-.1, -.62, 1.40); return G, E_
def jalan_mobil(G, t, v=7): G.location.z = .012*S2(t, 5*P3)+.006*S2(t, 11*P3); G.rotation_euler[1] = math.radians(.35*S2(t, 4*P3, 1)); mobil_sigra.drive(G, (t-72)*2*pi*.345*CS*v/3)
def c9():
    G, E_ = malam_mobil(); Q = sopir_dio(G); kam((5.75, 0, 3.9), 15.5, 3)
    def pose(t):
        jalan_mobil(G, t); k = jalur(t, dict(SOP), (77.9, .6, dict(naik=1, kepala_rot=(-6, 0, 8), kelopak=.35, condong=(-4, 0, 0)), 'io'), (79.4, .6, dict(kepala_rot=(4, 0, 8), kelopak=.9, condong=(0, 0, 0)), 'io')); hd(k, t, 1, .6); pasang_pose(Q, k, kedip(t, 77.6, 80.1), [('o', .5+.4*S(pi*seg(t, 78.4, 1.0)))] if 78.2 < t < 79.6 else DM); polos(Q)
    return pose

# ---------------------------------------------------------------- pocong
def ps(P, *a, **k):
    """pose pocong: campuran berurutan (ekspresi, bobot) lalu tambahan"""
    d = {}
    for e, u in a:
        if u > 0: d = campur(d, EKSPRESI[e], u)
    for q, v in k.items(): d[q] = tuple(x+y for x, y in zip(d.get(q, (0,)*len(v)), v)) if isinstance(v, tuple) else v
    P.pose(**d)
def napas_p(t, p=0, g=1): return dict(kepala_rot=(1.0*g*S2(t, P3, p), 1.6*g*S2(t, P3, p+1), 1.5*g*S2(t, P3, p+2)), condong=(0, .9*g*S2(t, P3, p), 0))
def brosur_p(P, s=.9):
    b = brosur(P.akar, s); b.location = (0, -.43, .92); b.rotation_euler = (math.radians(-28), 0, math.pi); c = brosur(b, 1); c.rotation_euler[2] = math.pi; c.location.y = .008; return b
def b1():
    """pembuka: jalan gelap; jauh di belakang ada yang putih melompat lewat"""
    malam_angker(); tanah(); mesh([(x, y, .015) for y, w in ((-12, 2.2), (0, 1.5), (10, 1.1), (30, .8)) for x in (-w, w)], [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], mat('#3B3A38', .95), None); [kamboja(p, q, i) for p, q, i in (((-3.3, 4.4, 0), 1.6, 3), ((3.7, 7, 0), 1.7, 8), ((-2.6, 16, 0), 1.9, 5), ((5.6, 18, 0), 2.1, 6))]
    R = random.Random(2); rumput([(sg*R.uniform(1.7, 6), R.uniform(-3, 9), .5) for _ in range(50) for sg in (1, -1)]); D = Tokoh('dio', (0, -1.4, 0), 0, K); dekap(D); lampu_area((-.8, -6.5, 1.0), .8, 90, '#FFE2B0', (0, -1.4, 2.2)); P = Pocong((0, 0, 0), 60, 1.45, 1, .6); GERAK.append(P.G); kam((0, 0, 2.95), 9.0, 4)
    def pose(t):
        k = jalur(t, dict(DASAR, **MD, mata='lebar', alis=-.7, naik=2), (1.7, .6, dict(kepala_rot=(0, 0, -30), lirik=(-4, 0)), 'io'), (3.2, .7, dict(kepala_rot=(0, 0, 30), lirik=(4, 0)), 'io'), (4.9, .35, dict(kepala_rot=(-4, 0, 0), lirik=(0, 0), naik=6, condong=(-5, 0, 0)), 'pegas'), (6.5, .6, dict(kepala_rot=(3, 5, 0), condong=(0, 0, 0), naik=2, lirik=(0, 1)), 'io')); hd(k, t, 0); tambah(k, pinggul=(.004*S2(t, 7), 0, 0)); pasang_pose(D, dict(k, mulut='gelombang'), kedip(t, 1.2, 2.8, 4.4, 6.3, 8.0), [('kaget', 1)] if 4.95 < t < 6.2 else None)
        u = (t-5.6)/.62; n = int(max(0, min(4.999, u))); f = u-n if 0 < u < 5 else 0; q = lompat_p(f, .35); x = lerp(2.9, -2.2, (n+min(1, max(0, (f-.24)/.47)) if 0 < u < 5 else 0 if u <= 0 else 5)/5); P.G.location = (x, 11.5, 0); P.G.rotation_euler[2] = math.radians(-60); tampil(P.G, 5.5 < t < 8.8); P.pose(**q)
    return pose
ANTRE = [(.92, -.75, -38), (.98, 1.25, -20), (.62, 3.3, -12), (.10, 5.4, -8), (-.50, 7.6, -4), (-1.2, 9.9, 0), (-2.0, 12.4, 0)]
def b8():
    """Dio menoleh pelan; pocong antre rapi, lalu sambil membaca brosur"""
    kuburan(2.0); D = Tokoh('dio', (-1.02, -2.0, 0), 0, K); kam((0, 0, 2.85), 8.9, 4); PP = [Pocong((x, y, 0), r, K, i, 1 if i < 2 else .7) for i, (x, y, r) in enumerate(ANTRE[:3])]; [GERAK.append(P.G) for P in PP]; BR = [brosur_p(P) for P in PP]; LL = []
    for i, (x, y, r) in enumerate(ANTRE[3:]):
        q = PP[(i+1) % 3].salin((x, y, 0), r, K); GERAK.append(q); a = q.children[0]; b = brosur(a, .9); b.location = (0, -.43, .92); b.rotation_euler = (math.radians(-28), 0, math.pi); c = brosur(b, 1); c.rotation_euler[2] = math.pi; c.location.y = .008; BR.append(b)
    L = lampu_area((.2, -4.6, .7), .6, 0, '#CFE2FF', (.9, -.6, 2.4)); L2 = lampu_area((3.2, 1.0, 5.0), 1.4, 0, '#B9D2FF', (.4, 3.5, 2.0)); lampu_area((-1.9, -6, 1.1), .7, 75, '#FFE2B0', (-1.0, -2, 2.4)); L = L or bpy.data.objects[-1]
    La = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.energy == 0]
    def pose(t):
        n = io(seg(t, 66.7, .8)); [setattr(o.data, 'energy', e*n) for o, e in zip(La, (95, 420))]; bc = io(seg(t, 69.75, .6)); at = io(seg(t, 71.5, .35))
        for i, P in enumerate(PP):
            b_ = bc*(1-(.8*at if i == 0 else 0)); kd_ = kedip((t+i*.9) % 3, 1.4); d = campur({}, EKSPRESI['baca'], b_); np_ = napas_p(t, i, .8); d['kepala_rot'] = tuple(x+y for x, y in zip(d['kepala_rot'], np_['kepala_rot'])); d['condong'] = np_['condong']; d['tangan'] = d['tangan_ki'] = d['tangan_ka'] = bc; d['atas'] = lerp(-20, d['atas'], kd_); q = EKSPRESI['baca']; d.update({w: q[w] for w in ('ki', 'ka', 'arah_ki', 'arah_ka', 'jempol_ki', 'jempol_ka')}); P.pose(**d)
        for b in BR: tampil(b, bc > .3)
        k = jalur(t, dict(DASAR, mata='lebar', alis=-.8, naik=2, lirik=(0, 0), ka=(.26, -.44, .98), siku_ka=(1, .1, -.5)), (64.7, 1.9, dict(kepala_rot=(0, 0, 30), lirik=(4, 0)), 'io'), (67.25, .3, dict(condong=(-8, 0, 0), naik=7, kepala_rot=(-6, 0, 18), ki=(-.30, -.36, 1.40), ka=(.30, -.36, 1.40), siku_ki=(-1, .1, -.3), siku_ka=(1, .1, -.3)), 'pegas')); t > 67.3 and k.update(bentuk_ki='buka', bentuk_ka='buka'); hop(k, t, 67.3, .3, .10)
        g = seg(t, 67.5, .3); tambah(k, pinggul=(.007*g*S2(t, 8), 0, 0)); hd(k, t, 0, .6); D.G.rotation_euler[2] = math.radians(lerp(0, 76, io(seg(t, 65.1, 1.9)))); pasang_pose(D, dict(k, mulut='gelombang', keringat=3 if t > 67.6 else 0), kedip(t, 64.9, 68.9, 71.1), [('kaget', 1)] if t > 67.2 else None)
    return pose
def m10():
    """kaca spion tengah: jok belakang kosong, lalu pocong muncul pelan, klik sabuk pengaman"""
    dunia_('#1B2C52', .6); bpy.context.scene.view_settings.exposure = 0; langit('#0C1B38', '#3A5C84', 20, .6); ht = mat('#0E1118', .4, .2, .3)
    W_, H_ = 1.62, .98; dinding_ = mat('#141A26', .9); X = [(-9, -W_/2, 0, 9), (W_/2, 9, 0, 9)]
    pts = [Vector((W_/2*abs(Co(a))**.42*(1 if Co(a) > 0 else -1), -2.0, 2.55+H_/2*abs(S(a))**.42*(1 if S(a) > 0 else -1))) for a in (2*pi*i/96 for i in range(96))]; o = selang(pts, [.062]*96, ht, None, 8); o.data.splines[0].use_cyclic_u = True
    n = 96; V = [tuple(p) for p in pts]+[(9*Co(2*pi*i/n)*1.6, -2.0, 2.55+9*S(2*pi*i/n)*1.6) for i in range(n)]; mesh(V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], gambar_mat('kacadepan', kaca_malam, .9, (1, 1)) if 0 else mat('#1C2C4A', .9, emit=.35), None); cyl(.05, 1.3, (0, -1.95, 3.05), ht, None, 0)
    box((3.0, .5, 1.9), (0, 1.2, 1.3), mat('#2A2F3A', .8), None, .16); [box((.62, .3, .42), (x, 1.15, 3.2), mat('#343A47', .8), None, .10) for x in (-.95, .95)]; box((3.6, .1, .9), (0, 1.9, 2.95), mat('#25406A', .8, emit=.30), None, .02); box((5, 5, .1), (0, 0, 4.0), mat('#12161F', .9), None, 0)
    P = Pocong((0, .15, 0), 0, 1.42, 0); GERAK.append(P.G); lampu_area((0, -1.2, 1.7), .5, 16, '#CFE2FF', (0, .1, 2.5)); lampu_area((1.2, -1, 3.6), .4, 14, '#FFE0B0', (0, .2, 2.4)); lampu_area((0, -9, 4), 3, 110, '#9FB9E8', (0, -2, 2.5)); sb = mat('#C23B3B', .7); SB = [None]; kam((0, 0, 2.50), 3.5, 0)
    def pose(t):
        u = io(seg(t, 82.0, 1.3)); P.G.location.z = lerp(-1.35, .40, u); b = io(seg(t, 85.45, .45)); q = napas_p(t, 0, .5); kd_ = kedip(t, 84.6); d = campur({}, dict(atas=70, bawah=-66), u); d['kepala_rot'] = (q['kepala_rot'][0], q['kepala_rot'][1]+9*io(seg(t, 86.2, .4)), 0); d['atas'] = lerp(-20, d['atas'], kd_); s_ = io(seg(t, 86.1, .4)); d = campur(d, dict(d, senyum=.8, lebar=.075, pipi=.5), s_); P.pose(**d)
        if SB[0]: bpy.data.objects.remove(SB[0]); SB[0] = None
        if b > .02:
            A_, B_ = Vector((.60, -.56, 2.62)), Vector((-.56, -.56, 1.98)); C_ = A_.lerp(B_, b); SB[0] = mesh([tuple(p+Vector((dx*.62, -.02*S(pi*i/8)-.05*S(pi*i/8), dx))) for i in range(9) for p in [A_.lerp(C_, i/8)] for dx in (-.055, .055)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(8)], sb, None); GERAK[1:] = [SB[0]]
        else: GERAK[1:] = []
    return pose
def duduk_mobil(P, G, x, y=-.30, rot=6, s=1.10):
    q = s/CS; P.G.parent = G; P.G.scale = (q,)*3; P.G.rotation_euler = (0, 0, math.radians(rot)); P.pose(duduk=1); d = P.duduk_di()*q; r = math.radians(rot); P.G.location = (x-(d.x*Co(r)-d.y*S(r)), y-(d.x*S(r)+d.y*Co(r)), .83-d.z); return P.G.location.copy()
def gencet(P, lim):
    """jambul kain tertekan plafon mobil"""
    me = P.o.data; V = np.empty(len(me.vertices)*3, 'f'); me.vertices.foreach_get('co', V); z = V[2::3]; m = z > lim-.05; z[m] = lim-.05+.05*np.tanh((z[m]-lim+.05)/.05); V[2::3] = z; me.vertices.foreach_set('co', V); me.update()
def b10():
    """dari samping: pocong mendekat dan berbisik; Dio memberi brosur terakhir tanpa berani menoleh"""
    G, E_ = malam_mobil(); Q = sopir_dio(G, .03, 34); P = Pocong(varian=0); L0 = duduk_mobil(P, G, -.76); GERAK.append(P.G); kam((5.0, 0, 2.62), 6.6, 3); B = brosur(G, .40); GERAK.append(B); l = lampu_titik((0, 0, 0), 9, '#CFE2FF', .15); l.parent = G; l.location = (-.52, -.95, 1.22); T0 = 94.35
    def pose(t):
        jalan_mobil(G, t); m = io(seg(t, 87.7, 1.1))*(1-io(seg(t, 95.9, .8))); P.G.location = L0+Vector((.11*m, -.05*m, .01*m)); bs = io(seg(t, 88.4, .5))*(1-io(seg(t, 95.0, .4))); hp = io(seg(t, 95.5, .5)); w = (.5+.5*S2(t, 4.2))*(.6+.4*S2(t, 1.5, 1))*(1 if 88.9 < t < 93.35 else 0)
        d = campur(campur({}, EKSPRESI['bisik'], bs), EKSPRESI['bahagia'], hp); d['duduk'] = 1; d['tangan_ka'] = d['tangan_ki'] = d['tangan'] = 0; d['buka'] += .030*w; d['jambul'] = (-.10, .34); q = napas_p(t, 1, .6); d['kepala_rot'] = tuple(x+y for x, y in zip(d['kepala_rot'], q['kepala_rot'])); d['atas'] = lerp(-20 if hp < .5 else d['atas'], d['atas'], kedip(t, 88.2, 90.2, 92.4, 94.6)); P.pose(**d); gencet(P, (1.49-P.G.location.z)/P.G.scale[0])
        k = jalur(t, dict(SOP, kelopak=1.05), (88.6, .5, dict(kepala_rot=(3, 0, 14), lirik=(-4, 0), naik=6), 'io'), (91.0, .4, dict(kepala_rot=(-3, 0, 12), naik=8), 'pegas'), (93.9, .5, dict(kepala_rot=(3, 0, 16), alis=-1, lirik=(0, 0)), 'io')); tambah(k, pinggul=(.005*S2(t, 8), 0, 0)); hd(k, t, 1, .4); pasang_pose(Q, k, kedip(t, 88.0, 90.0, 92.0, 95.2)*(1 if t < 93.9 else .75), None if t < 90.6 else [('i', .8)] if t > 93.8 else [('kaget', .8)]); polos(Q)
        u = io(seg(t, 93.95, .5)); v = io(seg(t, T0+.55, .8)); tampil(B, u > .02); B.location = (lerp(-.02, -.50, v), -.66, lerp(.80, 1.045, u)-.02*S(pi*v)+.006*S2(t, 8)*(1-v)); B.rotation_euler = (0, .12*S2(t, 7)*(1-v)*u, 0)
    return pose
def b11():
    """pocong turun dan melompat pulang dengan bahagia"""
    kuburan(2.6, 5); mesh([(x, y, .02) for y in (-1.2, 3.4) for x in (-30, 30)], [(0, 1, 3, 2)], mat('#3B3F47', .8), None); G, E_ = sigra_((-.9, 1.5, 0), lampu=1); Q = sopir_dio(G); l = lampu_titik((0, 0, 0), 30, '#FFE2BC', .2); l.parent = G; l.location = (-.1, -.62, 1.40); P = Pocong((0, 0, 0), 0, K); GERAK.append(P.G); GERAK.append(E_); br = brosur_p(P); kam((0, 0, 3.2), 9.8, 3); lampu_area((0, -8, 2.2), 1.6, 330, '#D6E4FF', (0, -1.6, 1.8)); N_, DL = 4, .72; T0 = 98.1
    def pose(t):
        buka_pintu(E_, io(seg(t, 97.2, .5))); u = (t-T0)/DL; n = int(max(0, min(N_-.001, u))); f = u-n if 0 < u < N_ else 0; q = lompat_p(f, .50); j = (n+min(1, max(0, (f-.24)/.47)) if 0 < u < N_ else 0 if u <= 0 else N_)/N_; x = lerp(-1.62, 1.45, j); P.G.location = (x, lerp(-.75, -2.3, min(1, j*1.6)), 0); P.G.rotation_euler[2] = math.radians(lerp(12, 34, j)); r = napas_p(t, 0, .7)
        d = campur({}, EKSPRESI['bahagia'], 1); d.update(tangan=1, tangan_ki=1, tangan_ka=1, **{w: EKSPRESI['baca'][w] for w in ('ki', 'ka', 'arah_ki', 'arah_ka', 'jempol_ki', 'jempol_ka', 'genggam')}); d.update(q); d['kepala_rot'] = tuple(a+b for a, b in zip(d['kepala_rot'], r['kepala_rot'])); P.pose(**d); br.scale.z = br.scale.x*1; br.location.z = .92*(1+(q['tekan']-1)*.8)
        k = dict(SOP, kepala_rot=(3, 0, 0)); hd(k, t, 1, .5); pasang_pose(Q, k, kedip(t, 98.0, 99.8), DM); polos(Q)
    return pose
def b13():
    """SPV Galak di ranjang, ponselnya terus berdering; akhirnya ada yang mengintip di jendela"""
    HP, lp = kamar(); H = Hendra((-.55, .95, .10), 0, K); sl = mat('#6F86B8', .9); box((3.26, 2.85, .30), (-.6, -.72, .98), sl, None, .13); ball(.55, (-.55, -.25, 1.16), sl, None, 5, (1.25, 1.5, .52)); box((3.28, .34, .10), (-.6, .72, 1.25), mat('#E6E9F2', .9), None, .04)
    P = Pocong((2.25, 3.55, 0), -14, K, 0); GERAK.append(P.G); GERAK.append(HP); br = brosur_p(P, .8); lampu_area((2.25, 2.75, 2.3), .5, 26, '#CFE2FF', (2.25, 3.4, 3.7)); kam((.62, 0, 2.95), 8.9, 7); z0 = HP.location.z
    def pose(t):
        rg_ = 1 if (t % 1.0) < .62 and t < 117.8 else 0; HP.rotation_euler[2] = math.radians(8+rg_*3*S2(t, 9)); HP.location.z = z0+.012*rg_*abs(S2(t, 9)); lp.data.energy = 42 if t < 117.9 else 16
        k = jalur(t, dict(HH, ki=(-.36, -.34, .92), ka=(.36, -.34, .92), kelopak=.62, alis=-.6, keringat=2, kepala_rot=(4, 0, 0)), (110.6, .5, dict(kepala_rot=(4, 0, 32), lirik=(4, -2), kelopak=.9), 'io'), (112.4, .4, dict(ki=(-.34, -.18, 1.50), ka=(.34, -.18, 1.50), siku_ki=(-1, .1, .1), siku_ka=(1, .1, .1), kepala_rot=(10, 0, 0), lirik=(0, 0), kelopak=.35), 'pegas'), (115.7, .5, dict(ki=(-.36, -.34, .92), ka=(.36, -.34, .92), siku_ki=(-1, .3, .2), siku_ka=(1, .3, .2), kepala_rot=(3, 0, 28), kelopak=.9), 'io'), (118.0, .4, dict(kepala_rot=(-2, 0, 0), lirik=(0, 0), naik=4, kelopak=1), 'pegas'), (119.6, .7, dict(kepala_rot=(-3, 0, 46), lirik=(4, 1)), 'io'), (120.55, .3, dict(condong=(-9, 0, -8), naik=9, alis=-1, ki=(-.28, -.44, 1.12), ka=(.28, -.44, 1.12)), 'pegas'))
        if 112.45 < t < 115.8: k.update(bentuk_ki='buka', bentuk_ka='buka')
        g = seg(t, 120.6, .2); tambah(k, pinggul=(.008*g*S2(t, 8), 0, 0)); hd(k, t, 0, .7); pasang_pose(H, k, kedip(t, 110.2, 112.0, 116.6, 119.2), [('kaget', 1)] if t > 120.55 else [('protes', .8)])
        u = io(seg(t, 118.2, 1.0)); P.G.location.z = lerp(-1.0, 1.22, u); sn = io(seg(t, 120.5, .4)); q = napas_p(t, 0, .7); d = campur({}, EKSPRESI['bahagia'], .0); d = campur(dict(atas=70), dict(atas=66, senyum=1, lebar=.09, buka=.05, gigi=1, pipi=.7, alis=.02), sn); w = (.5+.5*S2(t, 4))*(1 if 118.9 < t < 120.3 else 0); d['buka'] += .03*w; d['kepala_rot'] = (q['kepala_rot'][0], q['kepala_rot'][1]+7*sn, -6); d['atas'] = lerp(-20, d['atas'], kedip(t, 119.4, 121.2)); h_ = io(seg(t, 120.5, .4)); d.update({w_: EKSPRESI['baca'][w_] for w_ in ('arah_ki', 'arah_ka', 'jempol_ki', 'jempol_ka', 'genggam')}, ki=(-.17, -.36, 1.16), ka=(.17, -.36, 1.16), tangan_ki=h_, tangan_ka=h_, tangan=h_); P.pose(**d); br.location.z = 1.06; br.rotation_euler = (0, 0, 0); tampil(br, h_ > .3); tampil(P.G, u > .01) if u <= .01 else None
        if u > .01: [setattr(o, 'hide_render', False) for o in [P.o]]
    return pose

# ---------------------------------------------------------------- mesin render
KOTAK = dict(b7=(0, .28, 1, .93), b8=(0, .28, 1, .93), b9=(0, .40, 1, .93), c9=(0, .48, 1, .86), b10=(0, .30, 1, .96), m10=(0, .24, 1, .76))
def rentang(n): a, b = SHOT[n]; return max(0, round((a-PIN/2)*30)), min(AKHIR, round((b+PIN/2)*30)+1)
def fase(n, t):
    """latar kosong untuk saat t; None = seluruh KOTAK digambar"""
    if n in ('b7', 'b9', 'c9', 'b10', 'm10'): return None
    if n == 'b8': return 'a' if t < 66.65 else None if t < 67.55 else 'b'
    if n == 'b13': return 'a' if t < 117.88 else 'b'
    return 'a'
BENING = ('c9', 'b10')                                                   # mobil tanpa latar
RG.SHOT, RG.rentang, RG.TEPI = SHOT, rentang, {}
def utama(A):
    sk, spp = float(A[2]), int(A[3]); W, Hh = round(1080*sk), round(1920*sk); from rice_gerak import TOKOH_
    for tugas in A[1].split(','):
        n, _, rg = tugas.partition(':'); a, b = rentang(n)
        if rg: p, q = map(int, rg.split('-')); a, b = max(a, p), min(b, q)
        e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True); reset(); GERAK.clear(); TOKOH_.clear(); s = bpy.context.scene; s.render.film_transparent = False; pose = globals()[n](); s = bpy.context.scene; atur_cycles(); s.render.threads_mode = 'FIXED'; s.render.threads = 1; ada = set()
        for f in range(a, b):
            tanda = f'{e}/{f:04d}.ok'; ls = fase(n, f/30)
            if os.path.exists(tanda): continue
            t1 = time.time(); pose(f/30); nm = f'latar_{ls}' if ls else 'penuh'
            if n not in BENING and nm not in ada:
                ada.add(nm)
                if not os.path.exists(f'{e}/{nm}.kunci'): open(f'{e}/{nm}.kunci', 'w').close(); ls and kosongkan(True); s.render.use_border = False; render(f'{e}/{nm}.tmp.png', W, Hh, 24); os.replace(f'{e}/{nm}.tmp.png', f'{e}/{nm}.png'); ls and kosongkan(False)
            x0, y0, x1, y1 = KOTAK.get(n, (0, .3, 1, .93)); B = kotak_gerak(n, W, Hh) if ls else [(int(x0*W), int(y0*Hh), int(x1*W), int(y1*Hh))]
            t2 = time.time(); [gambar(e, f'{f:04d}', W, Hh, spp, q) for q in B]; open(tanda, 'w').close(); print(n, f, round(t2-t1, 2), round(time.time()-t2, 2), round(sum((q[2]-q[0])*(q[3]-q[1]) for q in B)/W/Hh, 2), flush=True)

if __name__ == '__main__' and sys.argv[1] == 'uji':                      # uji <folder> <adegan:detik,...> [skala] [sampel]
    k = float(sys.argv[4]); spp = int(sys.argv[5]); n0 = None
    for x in sys.argv[3].split(','):
        n, d = x.split(':')
        if n != n0: reset(); GERAK.clear(); pose = globals()[n](); n0 = n; atur_cycles()
        pose(float(d)); bpy.context.scene.view_settings.exposure += 0; render(os.path.abspath(f'{sys.argv[2]}/{n}_{float(d):07.2f}.png'), round(1080*k), round(1920*k), spp); print(x, flush=True)
elif __name__ == '__main__': utama(sys.argv[1:])
