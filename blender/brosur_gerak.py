"""Gerakan video "Seratus Brosur" (138,43 detik, 30 fps). Mesin render sama dengan rice_gerak.
python brosur_gerak.py <folder> <adegan[:mulai-selesai],...> [skala] [sampel] [langkah]     frame = detik video x 30
Adegan berpocong (b1, b8, b10, b11, b13) menunggu pocong.py."""
import rice_gerak as RG
from rice_gerak import *
from iqbal import Iqbal; from ilham import Ilham
from brosur_set import *                                                 # terakhir: nama yang sama (rumput, brosur) memakai versi ini
SHOT = dict(b1=(0, 9.2), b2=(9.2, 17.7), b3=(17.7, 23.4), b4=(23.4, 32.3), b5=(32.3, 51.45), b7=(51.45, 64.4), b8=(64.4, 72.6), b9=(72.6, 77.1), c9=(77.1, 80.5), b10=(80.5, 97.3), b11=(97.3, 101.0), b12=(101.0, 109.4), b13=(109.4, 122.1), b14=(122.1, 126.8), b15=(126.8, 133.3), b16=(133.3, 138.43))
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
        k['bentuk_ka'] = k['bentuk_ki'] = 'buka'; tambah(k, ka=(.03*g, 0, .04*g)); hd(k, t, 0); I.pose(**{**k, 'mulut': 'bingung', 'mata': 'buka' if kedip(t, 123.4, 125.5) > .4 else 'senang'})
        k = jalur(t, dict(DASAR, kepala_rot=(0, 0, -14)), (124.2, .4, dict(ki=(-.50, -.36, 1.04), ka=(.50, -.36, 1.04), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), kepala_rot=(0, -6, -20), naik=4), 'pegas'), (125.9, .4, dict(kepala_rot=(0, 6, -4)), 'pegas')); t > 124.3 and k.update(bentuk_ki='buka', bentuk_ka='buka'); hd(k, t, 1.6); Q.pose(**{**k, 'mulut': 'o' if 124.3 < t < 125.8 else 'datar', 'mata': 'lebar' if 124.3 < t < 125.8 else 'datar'})
    return pose
def b15(dekat=False):
    """Dio merapikan stempel dan brosur; stempel nomornya ternyata nomor SPV"""
    siapkan('marketing'); lampu3(); D = Tokoh('dio', (0, -.9, 0), 0, K); kam((-.62, 0, 2.05), 4.7, 6) if dekat else kam((0, 0, 2.6), 8.4, 6); ky = mat('#7A4A2C', .45, 0, .2); box((4.4, 1.1, 1.22), (0, -1.95, 0), ky, None, .03); box((4.6, 1.2, .08), (0, -1.95, 1.22), mat('#8F5B38', .4, 0, .3), None, .02)
    P = stempel_(None, 1.5); T1 = brosur(None, 1.55, stempel=False); T1.location = (-1.15, -2.42, 1.33); T1.rotation_euler = (math.radians(-14), 0, math.radians(8)); [setattr(q, 'location', v) for q, v in ((tumpukan(None, 8, 1.2), (1.45, -1.75, 1.30)),)]
    z = empty((0, 0, 0), parent=T1); pt = mat('#2B4FA8', .6); box((.27, .002, .078), (0, -.0045, .012), pt, z, 0); box((.256, .002, .066), (0, -.0055, .018), mat('#F6F1E6', .6), z, 0); text('SPV GALAK', .036, (0, -.0070, .064), pt, z, depth=.0006, bevel=0); text('08XX-XXXX', .030, (0, -.0070, .034), pt, z, depth=.0006, bevel=0)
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
    C = empty((.18, -.62, 1.62)); C.rotation_euler = (math.radians(14), math.radians(180), 0); o = putar([(.012, -.26), (.10, -.02), (.16, .16)], mat('#F6F1E6', .7), C, 32); C.rotation_euler = (math.radians(10), 0, 0); [box((.10, .004, w), (x, -.125, z), mat(c, .5), C, 0, (-20, 0, 0)) for x, z, w, c in ((0, .02, .10, '#D3122E'),)]; [ball(.075, (.075*Co(a), .075*S(a), .18), mat('#D98A2B', .7), C, 2, (1.2, 1, .8)) for a in (0, 1.6, 3.1, 4.7)]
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
        elif t < 35.45: jalan(D, k, t, ((X[0], -.45), (X[1], -.45)), 34.55, .85, 100, 150, .3, tas='dua')
        elif t < 36.75: D.G.location = (X[1], -.45, 0); D.G.rotation_euler[2] = math.radians(150)
        elif t < 37.65: jalan(D, k, t, ((X[1], -.45), (.98, -.45)), 36.75, .85, 100, 212, .3, tas='dua')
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
def sopir_dio(G, x=.03): Q = Tokoh('dio', (0, 0, 0), 0, 1.12); naik(Q, G, x, -.36, 1.12, 58); return Q
def b9():
    """Dio lari ke balik mobil, muncul di kursi sopir, lalu tancap gas"""
    kuburan(.2, 5); mesh([(x, y, .02) for y in (-4.6, 1.0) for x in (-30, 30)], [(0, 1, 3, 2)], mat('#3B3F47', .8), None); G, E_ = sigra_((.55, -.9, 0), lampu=1); x0 = .55; D = Tokoh('dio', (0, 0, 0), 90, K); Q = sopir_dio(G); l = lampu_titik((0, 0, 0), 26, '#FFE2BC', .2); l.parent = G; l.location = (-.1, -.62, 1.40); GERAK.append(G); kam((0, 0, 2.6), 8.8, 3); lampu_area((-2, -8, 3.4), 1.8, 420, '#C9D8F4', (0, -1, 1.6)); M = 74.55
    def pose(t):
        k = dict(DASAR, mata='lebar', mulut='o', alis=-.8, naik=4, keringat=2)
        berjalan(D, k, t, ((-4.4, .55), (1.0, .55)), 72.25, 2.0, 90, 90, .2); k['ki'] = (-.24, -.30+.12*S2(t, 3), 1.02); k['ka'] = (.24, -.30-.12*S2(t, 3), 1.02); k['condong'] = (12, 0, k['condong'][2]); hd(k, t, 0, .4); pasang_pose(D, k, 1, [('teriak', 1)]); tampil(D.G, t < 74.2)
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

if __name__ == '__main__' and sys.argv[1] == 'uji':                      # uji <folder> <adegan:detik,...> [skala] [sampel]
    k = float(sys.argv[4]); spp = int(sys.argv[5]); n0 = None
    for x in sys.argv[3].split(','):
        n, d = x.split(':')
        if n != n0: reset(); GERAK.clear(); pose = globals()[n](); n0 = n; atur_cycles()
        pose(float(d)); bpy.context.scene.view_settings.exposure += 0; render(os.path.abspath(f'{sys.argv[2]}/{n}_{float(d):07.2f}.png'), round(1080*k), round(1920*k), spp); print(x, flush=True)
