"""Seri "Cerita Sales di Jalan": bagian dalam mobil keluarga dilihat dari dasbor; Dio menyetir, jok belakang kelihatan.
python mobil_dalam.py <folder> <1,2,3,4> [skala] [sampel]"""
import sys, os
if __name__ == '__main__': ARG = sys.argv[1:]; sys.argv = ['x']
from brosur_gerak import *
from PIL import Image, ImageDraw, ImageFilter
XD, XP = -.60, .74                                                              # letak Dio (setir kanan) dan penumpang belakang

def jalan_malam():
    """lampu kota buram di luar kaca"""
    W, H = 2400, 1200; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); R = random.Random(5)
    for y in range(H): u = y/H; d.line((0, y, W, y), fill=(int(9+20*u), int(16+26*u), int(44+46*u)))
    for _ in range(26): x = R.randrange(W); w, h = R.randint(70, 190), R.randint(140, 420); d.rectangle((x, 760-h, x+w, 760), fill=(13, 20, 44)); [d.rectangle((x+12+i*30, 772-h+j*42, x+26+i*30, 792-h+j*42), fill=(214, 172, 96)) for i in range(w//32) for j in range(h//46) if R.random() < .35]
    d.rectangle((0, 760, W, H), fill=(20, 23, 36)); im = im.filter(ImageFilter.GaussianBlur(9)); L = Image.new('RGB', (W, H)); d = ImageDraw.Draw(L)
    for _ in range(190): x, y, r = R.randrange(W), R.gauss(690, 110), R.randint(12, 38); c = R.choice(((255, 186, 92), (255, 214, 150), (255, 84, 70), (150, 196, 255))); d.ellipse((x-r, y-r, x+r, y+r), fill=tuple(int(v*R.uniform(.35, .85)) for v in c))
    from PIL import ImageChops
    return ImageChops.screen(im, L.filter(ImageFilter.GaussianBlur(5)))
def jok(x, y, w, h, z0=.6, kepala=True, m=None, m2=None):
    G = empty((x, y, z0)); G.rotation_euler[0] = math.radians(-7); box((w, .34, h), (0, 0, h/2), m, G, .13); box((w*.62, .06, h*.84), (0, -.17, h*.08), m2, G, .028); [box((w*.60, .02, .016), (0, -.205, h*(.14+.13*i)), mat('#4A505C', .9), G, .006) for i in range(6)]
    if kepala:                                                                   # sandaran kepala menyatu, mengecil ke atas
        R_ = [(w*.44, .15, h-.22), (w*.36, .15, h+.02), (.33, .13, h+.22), (.29, .12, h+.52), (.24, .09, h+.60), (.05, .03, h+.62)]; V = [(a*abs(Co(q))**.5*(1 if Co(q) > 0 else -1), b*abs(S(q))**.5*(1 if S(q) > 0 else -1), z) for a, b, z in R_ for q in (2*pi*i/32 for i in range(32))]; mesh(V, [(32*r+i, 32*r+(i+1) % 32, 32*r+32+(i+1) % 32, 32*r+32+i) for r in range(5) for i in range(32)], m, G)
    return G
def ktp():
    """kartu identitas contoh, tanpa data asli"""
    G = empty((0, 0, 0)); box((.92, .02, .58), (0, 0, -.29), mat('#A9D3EE', .8), G, .008); g = mat('#16324F', .6)
    for s_, sz, x, z in (('KARTU PENDUDUK', .066, 0, .205), ('NAMA   : UDIN', .056, .13, .09), ('LAHIR  : 1901', .056, .13, .005), ('BERLAKU HINGGA', .050, .13, -.095), ('SEUMUR HIDUP', .080, .13, -.20)): text(s_, sz, (x, -.014, z), g if 'SEUMUR' not in s_ else mat('#B3202B', .6), G, (90, 0, 0), .002, 900, bevel=0)
    box((.24, .01, .30), (-.31, -.012, -.17), mat('#D8412F', .6), G, .004); ball(.075, (-.31, -.02, .03), mat('#E9EDF2', .8), G, 3, (1, .25, 1.15)); box((.17, .012, .12), (-.31, -.02, -.165), mat('#E9EDF2', .8), G, .005); return G
def kabin():
    dunia_('#22345C', .55); bpy.context.scene.view_settings.exposure = 0; ab, gl, hr, mr = mat('#363B45', .85), mat('#30333A', .95), mat('#0E1116', .45, .2, .3), mat('#3C4048', .98); plf = mat('#33363D', .95)
    p = mesh([(-13, 9, -3.2), (13, 9, -3.2), (13, 9, 9.8), (-13, 9, 9.8)], [(0, 1, 2, 3)], gambar_mat('jalanmalam', jalan_malam, 1, (1, 1), 1.25), None); u = p.data.uv_layers.new(name='UVMap') if not p.data.uv_layers else p.data.uv_layers[0]; [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    box((5.4, 6.4, .16), (0, 1.4, 4.03), plf, None, .05); box((.62, .40, .07), (.05, .35, 3.93), gl, None, .02); box((.40, .24, .03), (.05, .35, 3.89), mat('#FFF1D2', .4, emit=2.4), None, .01)          # plafon dan lampu kabin
    box((4.4, .22, 1.95), (0, 3.55, .95), ab, None, .06); box((4.4, .2, .30), (0, 3.55, 3.92), ab, None, .06); [box((.50, .2, 2.4), (sg*1.80, 3.55, 2.7), ab, None, .08, (0, 0, 0)) for sg in (-1, 1)]    # rangka kaca belakang
    for sg in (-1, 1): box((.14, 6, 1.95), (sg*1.92, .9, .90), ab, None, .05); box((.20, 6, .10), (sg*1.90, .9, 1.92), gl, None, .03); box((.13, .30, 2.4), (sg*1.90, .95, 2.9), gl, None, .05); box((.16, 6, .30), (sg*1.90, .9, 3.90), ab, None, .05); cyl(.03, .44, (sg*1.80, 2.0, 3.55), hr, None, 0, (90, 0, 0))
    jok(XD, .62, 1.22, 1.62, .55, True, gl, mr); jok(1.78, .62, 1.10, 1.62, .55, True, gl, mr)
    b = jok(0, 2.75, 3.5, 1.45, .55, False, gl, mr); [box((.56, .22, .32), (x, 2.90, 2.12), gl, None, .09) for x in (-1.0, XP, )]
    # dasbor, setir, kaca spion
    box((5, .7, .80), (0, -1.75, .74), hr, None, .18); box((1.5, .5, .34), (XD, -1.62, 1.12), hr, None, .14); box((.66, .62, .84), (.42, .30, .50), gl, None, .12); box((.50, .40, .05), (.42, .20, 1.33), mat('#2B323E', .5), None, .02); box((5, .05, .13), (0, -2.10, 1.20), mat('#B3262B', .35, 0, .5), None, .03); box((5, .05, .022), (0, -2.12, 1.345), mat('#C9CED6', .3, .8), None, .008); ST = empty((XD, -1.02, 1.34)); ST.rotation_euler = (math.radians(-20), 0, 0)
    o = selang([Vector((.60*Co(a), 0, .60*S(a))) for a in (2*pi*i/72 for i in range(72))], [.060]*72, hr, ST, 12); o.data.splines[0].use_cyclic_u = True; ball(.20, (0, .03, 0), hr, ST, 4, (1.15, .35, .85)); [selang([Vector((.12*Co(a), .02, .12*S(a))), Vector((.58*Co(a), 0, .58*S(a)))], [.055, .045], gl, ST, 10) for a in (-pi/2,)]; [selang([Vector((.12*Co(a), .02, .12*S(a)-.02)), Vector((.58*Co(a), 0, .58*S(a)))], [.075, .055], mat('#C4C9D1', .3, .85), ST, 10) for a in (0, pi)]; cyl(.075, .02, (0, .10, 0), mat('#D9DEE6', .25, .9), ST, .004, (90, 0, 0))
    WG = empty((.12, -.55, 3.86)); selang([Vector((0, 0, 0)), Vector((0, 0, -.30))], [.008]*2, gl, WG, 6); [cyl(r, .13, (0, 0, -.38-.11*i), mat('#2E9E62', .8), WG, 0, n=28, r2=r*.35) for i, r in enumerate((.09, .12, .15))]              # pengharum pohon
    lampu_area((XD+.3, -3.4, 2.7), 1.0, 46, '#FFE3BC', (XD, 0, 2.3)); lampu_area((XD, -1.6, .95), .5, 6, '#7FC1FF', (XD, 0, 2.4)); lampu_area((1.6, .2, 3.6), .6, 34, '#CFE0FF', (XP, 2.2, 2.4)); lampu_area((XP, .5, 1.2), .5, 9, '#BFD4FF', (XP, 2.2, 2.5)); lampu_area((-1.7, 1.6, 3.4), .6, 40, '#FFB765', (XD, .1, 2.6)); return ST
def jalan_depan():
    """jalan malam di kaca depan"""
    W, H = 1600, 1200; im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); R = random.Random(8); hz = 640
    for y in range(H): u = y/H; d.line((0, y, W, y), fill=(int(8+24*u), int(14+30*u), int(40+56*u)))
    for sg in (-1, 1):
        for i in range(9): z = 1.15**i*.7; x = W/2+sg*(1500/(z*1.9)); w, h = 300/z, 620/z; d.rectangle((x-w/2, hz-h, x+w/2, hz+90/z), fill=(int(12+3*i), int(18+4*i), int(40+6*i)))
    d.polygon([(W/2-26, hz), (W/2+26, hz), (W+500, H), (-500, H)], fill=(34, 37, 50)); im = im.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(im)
    for i in range(7): a, b = (i/7)**2.2, ((i+.5)/7)**2.2; ya, yb = hz+a*560, hz+b*560; d.polygon([(W/2-2-14*a, ya), (W/2+2+14*a, ya), (W/2+2+14*b, yb), (W/2-2-14*b, yb)], fill=(226, 214, 170))
    from PIL import ImageChops; L = Image.new('RGB', (W, H)); d = ImageDraw.Draw(L)
    for sg in (-1, 1):
        for i in range(8): z = 1.42**i; x, y, r = W/2+sg*620/z, hz-430/z, 46/z+4; d.ellipse((x-r, y-r, x+r, y+r), fill=(255, 190, 104))
    for x in (-44, 44): d.ellipse((W/2-120+x-9, hz+34, W/2-120+x+9, hz+52), fill=(255, 40, 40))
    return ImageChops.screen(ImageChops.screen(im, L.filter(ImageFilter.GaussianBlur(4))), L.filter(ImageFilter.GaussianBlur(46)))
def layar_():
    im = Image.new('RGB', (620, 360), (16, 22, 40)); d = ImageDraw.Draw(im); C = ('#E5484D', '#2F9BFF', '#33C46A', '#FFB224', '#9B6CFF', '#19C3C3', '#FF7AB2', '#8A93A5'); [d.rounded_rectangle((46+138*(i % 4), 50+140*(i//4), 146+138*(i % 4), 150+140*(i//4)), 24, fill=c) for i, c in enumerate(C)]; return im
def bidang(nama, buat, x0, x1, y, z0, z1, em, G=None):
    p = mesh([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)], gambar_mat(nama, buat, 1, (1, 1), em), G); u = p.data.uv_layers.new(name='UVMap') if not p.data.uv_layers else p.data.uv_layers[0]; [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; return p
def dasbor_sigra():
    """pandangan dari jok belakang: dasbor hitam-merah, setir palang perak, layar tengah; kamera melihat ke -Y"""
    dunia_('#22345C', .55); bpy.context.scene.view_settings.exposure = 0; hi, h2, mr, pr, kr, pf = mat('#1C1F25', .75), mat('#0D0F13', .4, .1, .3), mat('#B3262B', .38, 0, .5), mat('#C4C9D1', .3, .85), mat('#3A3D43', .98), mat('#2C2F36', .95)
    bidang('jalandepan', jalan_depan, 7.2, -7.2, -9, -1.6, 9.2, 1.25)
    box((5.2, 5.4, .16), (0, 1.2, 4.03), pf, None, .05); box((4.6, .30, .26), (0, -1.75, 3.86), hi, None, .08); [box((1.15, .07, .42), (x, -1.42, 3.62), pf, None, .05, (math.radians(-28), 0, 0)) for x in (-1.0, 1.0)]
    for sg in (-1, 1):
        o = selang([Vector((sg*2.05, -2.3, 1.6)), Vector((sg*1.78, -1.75, 4.05))], [.13, .13], mat('#6A6F79', .8), None, 10); box((.16, 6, 1.95), (sg*2.0, .9, -.05), hi, None, .06); box((.10, 1.7, .52), (sg*1.90, .1, .92), mr, None, .05); box((.12, 1.9, .06), (sg*1.88, .1, 1.50), pr, None, .02); box((.10, .34, .13), (sg*1.90, -.55, 1.60), pr, None, .04); box((.2, 6, .12), (sg*1.96, .9, 1.84), h2, None, .04)
        G = empty((sg*2.35, -1.75, 2.02)); box((.50, .16, .36), (0, 0, -.18), h2, G, .12); box((.42, .02, .28), (0, .085, -.14), mat('#8FA3C4', .15, .6, 0, .15), G, .10)
    # dasbor
    box((4.1, .9, .34), (0, -1.95, 1.66), hi, None, .15); box((4.1, .5, .36), (0, -1.72, 1.36), mr, None, .09); box((4.1, .5, 1.0), (0, -1.76, .42), hi, None, .10); box((4.1, .05, .025), (0, -1.46, 1.34), pr, None, .008)
    box((1.18, .16, .52), (.10, -1.44, 1.30), h2, None, .06); bidang('layarsigra', layar_, .10+.30, .10-.30, -1.350, 1.40, 1.74, 1.15); [box((.16, .05, .36), (.10+x, -1.36, 1.38), hi, None, .03) for x in (-.45, .45)]; [box((.13, .03, .014), (.10+x, -1.325, 1.43+.055*i), pr, None, .004) for x in (-.45, .45) for i in range(6)]
    box((.86, .20, .72), (.10, -1.42, .60), pr, None, .12); box((.72, .08, .60), (.10, -1.32, .66), mat('#9A9FA8', .45, .5), None, .08); box((.30, .05, .40), (-.12, -1.275, .72), h2, None, .05); [cyl(.105, .05, (.10+x, -1.25, 1.02), h2, None, .015, (90, 0, 0)) for x in (.24, .02)]; [cyl(.066, .04, (.10+x, -1.22, 1.02), pr if x > .1 else h2, None, .012, (90, 0, 0)) for x in (.24, .02)]
    selang([Vector((-.12, -1.20, .82)), Vector((-.12, -1.02, 1.16))], [.026, .024], pr, None, 10); ball(.085, (-.12, -1.00, 1.22), h2, None, 4, (1, 1, 1.2)); [(cyl(.15, .05, (x, -1.43, 1.54), pr, None, .012, (90, 0, 0)), cyl(.115, .05, (x, -1.40, 1.54), h2, None, .01, (90, 0, 0))) for x in (1.22, -1.72)]; [box((.21, .02, .018), (1.22, -1.365, 1.48+.045*i), mat('#2B2F37', .5), None, .004) for i in range(4)]
    box((.98, .34, .34), (XD, -1.50, 1.62), hi, None, .14); [(cyl(r, .02, (XD+x, -1.31, 1.80), mat('#C4C9D1', .3, .85), None, .004, (90, 0, 0)), cyl(r-.014, .022, (XD+x, -1.305, 1.80), h2, None, .003, (90, 0, 0))) for x, r in ((.02, .19), (.27, .11))]; [box((.010, .012, .035), (XD+.02+.150*S(a), -1.285, 1.80+.150*Co(a)-.017), mat('#F2F5FA', .4, emit=1.2), None, 0) for a in (math.radians(-125+25*i) for i in range(11))]; selang([Vector((XD+.02, -1.28, 1.80)), Vector((XD+.10, -1.28, 1.89))], [.009, .005], mat('#FF4A3D', .4, emit=1.6), None, 6)
    ST = empty((XD, -1.02, 1.34)); ST.rotation_euler = (math.radians(-20), 0, 0); o = selang([Vector((.60*Co(a), 0, .60*S(a))) for a in (2*pi*i/72 for i in range(72))], [.062]*72, h2, ST, 12); o.data.splines[0].use_cyclic_u = True; ball(.23, (0, .02, 0), h2, ST, 4, (1.2, .45, .95)); [selang([Vector((.18*Co(a), .03, -.02)), Vector((.58*Co(a), 0, 0))], [.095, .06], pr, ST, 10) for a in (0, pi)]; selang([Vector((0, .02, -.12)), Vector((0, 0, -.58))], [.10, .06], h2, ST, 10)
    # spion memantulkan wajah Dio
    M = Vector((.05, -1.35, 3.42)); a = (KM5-M).normalized(); b = (Vector((XD, -.35, 2.62))-M).normalized(); G = empty(M); G.rotation_mode = 'QUATERNION'; G.rotation_quaternion = (a+b).to_track_quat('Y', 'Z'); box((1.02, .10, .40), (0, -.05, -.20), h2, G, .09); box((.92, .012, .31), (0, .008, -.155), mat('#FFFFFF', .02, 1), G, .005); selang([Vector((.05, -1.45, 3.55)), Vector((.05, -1.55, 3.95))], [.03, .04], h2, None, 8)
    kt = mat('#45484F', .98); jok(XD, .66, 1.10, 1.05, .45, False, kr, kt); box((1.16, 1.3, .62), (XD, .02, .52), kr, None, .16); box((1.16, 1.3, .62), (1.02, .02, .52), kr, None, .16); box((.86, .9, .03), (1.02, .02, 1.13), kt, None, .012); [box((.80, .02, .014), (1.02, -.28+.2*i, 1.155), mat('#5C6068', .95), None, .005) for i in range(4)]; box((6, 7, .1), (0, 0, .02), mat('#15171B', .95), None, 0); box((.40, 1.1, .50), (.16, .1, .40), hi, None, .10)
    WG = empty((.05, -1.52, 3.25)); selang([Vector((0, 0, 0)), Vector((0, 0, -.22))], [.007]*2, h2, WG, 6); [cyl(r, .10, (0, 0, -.30-.085*i), mat('#2E9E62', .8), WG, 0, n=28, r2=r*.35) for i, r in enumerate((.07, .095, .12))]
    lampu_area((.2, 1.6, 3.7), .8, 95, '#FFE3BC', (.0, -1.2, 1.6)); lampu_area((XD, -1.2, 3.3), .4, 12, '#FFE3BC', (XD, 0, 2.6)); lampu_area((1.7, .4, 3.4), .6, 26, '#AFC8FF', (.3, -1.3, 1.5)); lampu_area((-1.75, -.6, 3.3), .5, 26, '#FFB765', (XD, .2, 2.6))
KM5 = Vector((.95, 3.3, 3.05))
def sabuk(x0, x1, y, z0, z1, w=.075, c='#C23B3B'):
    P = [Vector((lerp(x0, x1, u), y-.16*S(pi*u), lerp(z0, z1, u))) for u in (i/14 for i in range(15))]; return mesh([tuple(p+Vector((q*.5, 0, q))) for p in P for q in (-w, w)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(14)], mat(c, .7), None)
SET = dict(DASAR, mata='buka', naik=2, siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1))
def adegan(no):
    reset(); GERAK.clear()
    if no == 5:
        dasbor_sigra(); D = Tokoh('dio', (XD, .05, 0), 0, K); k = dict(SET, kepala_rot=(0, 0, 8), mata='lebar', lirik=(3, 2)); q = dict(k)
        for s_, a in (('ki', 158), ('ka', 22)): r = math.radians(a); tangan_di(D, q, Vector((XD+.62*Co(r), -.98, 1.36+.60*S(r))), s_); k[s_] = q[s_]
        pasang_pose(D, k, 1, [('kaget', .8)]); t = Vector((.02, -1.3, 2.16)); v = KM5-t; h = math.hypot(v.x, v.y); kam(tuple(t), 5.2, math.degrees(math.atan2(v.z, h)), 180-math.degrees(math.atan2(v.x, v.y)), v.length); return
    kabin(); D = Tokoh('dio', (XD, .05, 0), 0, K); P = Pocong((XP, 2.12, -.26), -6, K, 0, 1); kam((.02, 0, 2.42), 4.1, 3, 0, 7.5)
    def setir(k, s, a):
        r = math.radians(a); tangan_di(D, k, Vector((XD+.62*Co(r), -1.06, 1.36+.60*S(r))), s)
    k = dict(SET); m = None; d = {}
    if no == 1: k.update(kepala_rot=(2, 0, 10), lirik=(1, 0), naik=6); m = [('o', .8)]; P.G.location.z = -.98; d = dict(atas=66, lirik=(-3, 1))
    if no == 2: k.update(kepala_rot=(-3, 5, -6), mata='senang', naik=5); m = [('tawa', .9)]; d = dict(EKSPRESI['bahagia'], kepala_rot=(9, 0, 6)); d = campur({}, d, 0); d.update(atas=58, senyum=.7, kepala_rot=(8, 0, 6), lirik=(-3, 0))
    if no == 3: k.update(kepala_rot=(-4, 0, 26), mata='lebar', lirik=(5, 0), alis=-1, naik=9, keringat=3); m = [('kaget', 1)]; d = dict(atas=66, senyum=1, lebar=.09, buka=.05, gigi=1, kepala_rot=(3, 8, 0), lirik=(-2, 0)); sabuk(XP+.42, XP-.44, 1.22, 2.02, 1.02)
    if no == 4: k.update(kepala_rot=(6, 0, 12), mata='buka', lirik=(3, -3), alis=-.8, naik=5, keringat=2, ka=(.30, -.46, 1.02), siku_ka=(1, .1, -.6)); m = [('gelombang_', 1)]; d = dict(atas=60, senyum=.5, kepala_rot=(4, -6, 0), lirik=(-4, 0)); sabuk(XP+.42, XP-.44, 1.22, 2.02, 1.02); c = ktp(); c.location = (.40, -1.30, 1.98); c.rotation_euler = (math.radians(-8), 0, math.radians(-4)); c.scale = (1.25,)*3
    sabuk(XD-.36, XD+.40, -.50, 1.92, 1.08, .055, '#8D96A5'); d.setdefault('tangan', 0); P.pose(**d); bpy.context.view_layer.update()
    q = dict(k); setir(q, 'ki', 158); k['ki'] = q['ki']
    if no in (1, 3): q = dict(k); setir(q, 'ka', 22); k['ka'] = q['ka']
    if no == 2: k.update(ka=(.42, -.46, 1.24), bentuk_ka='buka', siku_ka=(1, .1, -.7))
    if no == 4: q = dict(k); tangan_di(D, q, Vector((.0, -1.36, 1.72)), 'ka'); k['ka'] = q['ka']; m = None; k['mulut'] = 'gelombang'
    pasang_pose(D, k, 1, m)
if __name__ == '__main__':
    sk = float(ARG[2]) if len(ARG) > 2 else 1; sp = int(ARG[3]) if len(ARG) > 3 else 64; os.makedirs(ARG[0], exist_ok=True)
    for n in map(int, ARG[1].split(',')): adegan(n); render(os.path.abspath(f'{ARG[0]}/{n}.png'), round(1080*sk), round(1920*sk), sp); print('jadi', n, flush=True)
