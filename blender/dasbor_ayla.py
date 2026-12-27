"""Interior Ayla R ADS gaya kartun, mengikuti foto. X = kanan dilihat dari kursi, dunia x = -X.
python dasbor_ayla.py <keluar.png> <0 kosong lebar | 1 dengan Dio> [skala] [sampel]; pemandangan depan: depan.png di folder keluar"""
import sys, os
if __name__ == '__main__': ARG = sys.argv[1:]; sys.argv = ['x']
from dasbor_sigra import *
KREM = '#C6C0B5'
def layar_ayla():
    """layar tengah dengan ikon"""
    im = Image.new('RGB', (820, 430), (9, 11, 16)); d = ImageDraw.Draw(im)
    for y in range(20, 410): u = y/430; d.line((120, y, 700, y), fill=(int(38+150*u), int(92-20*u), int(190-90*u)))
    C = ('#2FD158', '#FF3B5C', '#F4F6FA', '#34C759', '#FF453A', '#FFFFFF', '#AF52DE', '#FF9F0A', '#F4F6FA', '#8E8E93')
    for i, c in enumerate(C): x, y = 150+108*(i % 5), 92+142*(i//5); d.rounded_rectangle((x, y, x+82, y+82), 20, fill=c); d.rounded_rectangle((x+16, y+94, x+66, y+101), 3, fill='#E9EDF5')
    for i in range(4): y = 62+92*i; d.ellipse((42, y, 72, y+30), fill='#DCE2EC'); d.rounded_rectangle((752, y+4, 784, y+24), 5, fill='#DCE2EC')
    return im
def garis_z(f, y, X0, X1, r, m, n=60): return selang([Vector((-X, lengkung(X, y), f(X))) for X in (lerp(X0, X1, i/n) for i in range(n+1))], [r]*(n+1), m, None, 6)
def isi(A_, n, z0, dz, y, m, t=.013):
    """bilah kisi udara di dalam poligon"""
    O = tumpul(A_, .02)
    for i in range(n):
        z = z0+dz*i; xs = [a.x+(b.x-a.x)*(z-a.y)/(b.y-a.y) for a, b in zip(O, O[1:]+O[:1]) if (a.y-z)*(b.y-z) < 0]
        if len(xs) > 1: a, b = min(xs)+.012, max(xs)-.012; box((b-a, .03, t), (-(a+b)/2, lengkung((a+b)/2, y), z), m, None, .004)
def setir_ayla(G, hi, h2, ab):
    o = selang([Vector((.64*Co(a), 0, .64*S(a))) for a in (2*pi*i/96 for i in range(96))], [.072]*96, hi, G, 16); o.data.splines[0].use_cyclic_u = True
    for sg in (-1, 1): Q = [(.18, .15), (.40, .115), (.63, .13), (.63, -.05), (.46, -.12), (.20, -.13)]; kubah([(sg*x, z) for x, z in (Q if sg > 0 else Q[::-1])], -.05, .11, h2, G, .05, .035, .01, False)
    kubah([(-.20, -.16), (.20, -.16), (.16, -.60), (.06, -.64), (-.06, -.64), (-.16, -.60)], -.05, .085, ab, G, .04, .03, 0, False); kubah([(-.085, -.24), (.085, -.24), (.055, -.52), (-.055, -.52)], .025, .016, h2, G, .03, .008, 0, False)
    kubah([(-.27, .20), (-.14, .27), (.14, .27), (.27, .20), (.29, -.04), (.19, -.25), (-.19, -.25), (-.29, -.04)], -.05, .20, h2, G, .12, .08, .035, False)
    pr = mat('#D3D7DD', .22, .9); E = empty((0, .175, .03), 0, 1, G); E.rotation_euler[0] = math.radians(4); o = selang([Vector((.150*Co(a), .024, .100*S(a))) for a in (2*pi*i/64 for i in range(64))], [.0125]*64, pr, E, 12); o.data.splines[0].use_cyclic_u = True
    import ruang; ruang.logo((0, .022, 0), .195, E, 180, None, '#E6E9EE', .25)
def jok_ayla(x, y, dengan=True):
    """jok depan menyatu dengan sandaran kepala; tengah bergaris merah tipis"""
    kr, kt, mr = mat('#121316', .85), mat('#24252A', .9), mat('#8E2A2C', .85)
    box((1.30, 1.45, .55), (x, y, .42), kr, None, .20); [box((.24, 1.40, .28), (x+q*.55, y+.02, .84), kr, None, .11) for q in (-1, 1)]; box((.80, 1.16, .04), (x, y-.06, .955), kt, None, .018)
    for i in range(9): box((.70, .010, .008), (x, y-.55+.12*i, .992), mr, None, .003)
def depan_():
    import kota_listrik as KL; f = KL.FOLDER+'/depan.png'
    return Image.open(f).convert('RGB').filter(ImageFilter.GaussianBlur(2))
def dasbor_ayla(dio_=True, siang=True):
    dunia_('#DCEAFB' if siang else '#2A3C66', .55); bpy.context.scene.view_settings.exposure = .0
    hi, h2, ab, pr, gl, pf, kl = mat('#3A3C41', .72), mat('#17181C', .42, .05, .2), mat('#6E7278', .5, .3), mat('#A9AEB5', .34, .7), mat('#24221F', .6), mat(KREM, .95), mat('#05070A', .12, 0, .6)
    bidang('depanayla', depan_, 9.2, -9.2, -9, -2.1, 9.9, 1.15)
    atas = lambda X: 1.86-.08*(abs(X)/2.05)**2+.15*math.exp(-(abs(X-XS)/.56)**6); X_ = [lerp(-2.15, 2.15, i/140) for i in range(141)]; B = []
    for v, w in ((0, 0), (.35, .0), (.62, .0), (.82, .015), (.91, .08), (.96, .24), (1.0, .55), (1.0, 1.0)): B.append([(-X, lerp(-3.1, lengkung(X, -1.42), v), lerp(2.0, atas(X), hal(0, .75, v))-w*.13) for X in X_])
    loft(B, hi)
    O = tumpul([(-1.52, -1.72), (-.84, -1.78), (-.74, -2.32), (-1.44, -2.26)], .10); o = selang([Vector((-q.x, q.y, lerp(atas(q.x), 2.0, hal(-1.8, -3.1, q.y))+.014)) for q in O], [.006]*len(O), h2, None, 6); o.data.splines[0].use_cyclic_u = True      # tutup airbag
    # garis perak berusuk, turun ke arah tengah
    zg = lambda X: 1.735-.075*hal(-1.5, -.6, X)*(1-hal(.4, 1.5, X))
    for a, b in ((-2.13, -.56), (.42, 2.13)):
        pita_(lambda X: zg(X)+.052, lambda X: zg(X)-.040, -1.52, .13, a, b, pr, n=60, k=8); [garis_z(lambda X: zg(X)+q, -1.386, a+.01, b-.01, .0042, mat('#33363B', .6)) for q in (.030, .012, -.006, -.024)]
    pita_(lambda X: zg(X)-.03, lambda X: 1.40+.05*(abs(X)/2.05)**2, -1.60, .19, -2.13, 2.13, gl); garis_z(lambda X: 1.415+.05*(abs(X)/2.05)**2, -1.405, -2.1, -.62, .010, ab)
    pita_(lambda X: 1.44, lambda X: 1.02, -1.72, .24, -2.13, 2.13, hi); pita_(lambda X: 1.06, lambda X: -.1, -1.95, .22, -2.13, 2.13, h2); kubah([(-1.60, 1.36), (-.86, 1.33), (-.86, 1.10), (-1.60, 1.13)], -1.50, .035, hi, None, .04, .02); box((.24, .03, .035), (1.12, lengkung(1.12, -1.455), 1.27), h2, None, .012)
    # gugus tengah: rumah kisi trapesium, tombol hazard merah
    L_ = [(-.70, 1.70), (.52, 1.70), (.37, 1.42), (.29, 1.385), (-.45, 1.385), (-.54, 1.42)]; kubah(L_, -1.46, .15, ab, None, .05, .03); D_ = [(-.61, 1.655), (.44, 1.655), (.32, 1.435), (-.49, 1.435)]; kubah(D_, -1.32, .012, kl, None, .03, .006)
    isi(D_, 4, 1.475, .046, -1.292, hi); [box((.05, .035, .024), (-x, -1.27, 1.558), pr, None, .008) for x in (-.36, .20)]; box((.115, .06, .20), (.075, -1.305, 1.445), h2, None, .015); box((.085, .06, .165), (.075, -1.285, 1.462), mat('#E0202B', .35, 0, .6, .12), None, .014)
    o = selang([Vector((.075+.028*S(a), -1.250, 1.538+.028*Co(a))) for a in (0, 2*pi/3, 4*pi/3)], [.0045]*3, mat('#FFFFFF', .5, emit=.6), None, 6); o.data.splines[0].use_cyclic_u = True
    # layar melayang berbingkai tebal
    G = empty((.08, -1.40, 2.005)); G.rotation_euler[0] = math.radians(-5); kubah([(-.46, .255), (.46, .255), (.47, -.255), (-.47, -.255)], -.12, .20, hi, G, .07, .045, 0, False); kubah([(-.385, .188), (.385, .188), (.385, -.188), (-.385, -.188)], .078, .010, kl, G, .03, .005, 0, False); bidang('layarayla', layar_ayla, .362, -.362, .0925, -.172, .172, .95, G)
    # kisi ujung
    for sg in (-1, 1):
        A_ = [(sg*x, z) for x, z in ((2.06, 1.70), (1.74, 1.685), (1.78, 1.50), (2.04, 1.515))]; A_ = A_ if sg > 0 else A_[::-1]; A_ = A_[::-1]
        kubah([(x+(x-sg*1.9)*.16, z+(z-1.6)*.20) for x, z in A_], -1.47, .10, ab, None, .04, .02); kubah(A_, -1.375, .010, kl, None, .03, .005); isi(A_, 3, 1.55, .048, -1.352, hi)
    # AC digital + tombol start
    kubah([(-.56, 1.305), (.40, 1.305), (.37, 1.115), (.31, 1.075), (-.47, 1.075), (-.53, 1.115)], -1.50, .13, h2, None, .05, .03); kubah([(-.46, 1.265), (.10, 1.265), (.09, 1.125), (-.45, 1.125)], -1.375, .010, kl, None, .025, .005)
    text('24°', .085, (.30, -1.360, 1.166), mat('#EAF4FF', .5, emit=1.6), None, (90, 0, 180), .001, 800, bevel=0); text('AUTO', .042, (.075, -1.360, 1.18), mat('#7FD4FF', .5, emit=1.4), None, (90, 0, 180), .001, 800, bevel=0); [box((.07, .02, .022), (-(-.40+.115*i), -1.355, 1.128), pr, None, .006) for i in range(5)]
    cyl(.068, .03, (-.245, -1.345, 1.19), pr, None, .008, (90, 0, 0)); cyl(.054, .034, (-.245, -1.342, 1.19), h2, None, .006, (90, 0, 0)); o = selang([Vector((-.245+.040*Co(a), -1.306, 1.19+.040*S(a))) for a in (2*pi*i/40 for i in range(40))], [.004]*40, mat('#4FB4FF', .5, emit=1.6), None, 6); o.data.splines[0].use_cyclic_u = True
    # konsol tuas: pelat miring, list perak berusuk di kedua sisi
    P = lambda u, x, h=0: (-(-.08+x*lerp(.40, .335, u)), lerp(-1.56, -.28, u), lerp(1.02, .70, u**1.25)+h)
    loft([[P(j/24, i/10-1) for i in range(21)] for j in range(25)], gl); [loft([[P(j/24, sg*1.0), (P(j/24, sg*1.0)[0]-sg*.02, P(j/24, 0)[1], .0)] for j in range(25)], h2) for sg in (-1, 1)]
    for sg in (-1, 1): selang([Vector(P(j/24, sg*.93, .012)) for j in range(25)], [.040]*25, pr, None, 12); selang([Vector(P(j/24, sg*.80, .012)) for j in range(25)], [.010]*25, h2, None, 6)
    mesh([P(1, -1), P(1, 1), (P(1, 1)[0], P(1, 1)[1]+.03, .0), (P(1, -1)[0], P(1, -1)[1]+.03, .0)], [(0, 1, 2, 3)], h2, None)
    c = Vector(P(.52, 0, .0)); box((.36, .52, .03), (c.x, c.y, c.z-.004), kl, None, .012, (math.radians(-14), 0, 0)); cyl(.155, .26, (c.x, c.y, c.z), h2, None, .02, (0, 0, 0), 28, .055); selang([c+Vector((0, -.0, .22)), c+Vector((0, -.03, .42))], [.032, .030], pr, None, 10); G = empty(c+Vector((0, -.04, .40))); G.rotation_euler[0] = math.radians(8); kubah([(-.075, 0), (.075, 0), (.095, .15), (.080, .245), (-.080, .245), (-.095, .15)], -.08, .17, h2, G, .06, .06, .02, False)
    [text(q, .046, tuple(Vector(P(.34+.075*i, -.42, .035))), mat('#EDF0F4', .5, emit=.5), None, (60, 0, 180), .001, 900, bevel=0) for i, q in enumerate('PRNDS')]; p = P(.94, 0, .03); text('DS', .085, (p[0]-.045, p[1], p[2]), mat('#D5DAE0', .3, .3), None, (22, 0, 180), .002, 900, bevel=0); text('A', .085, (p[0]+.075, p[1], p[2]), mat('#FF2A20', .4), None, (22, 0, 180), .002, 900, bevel=0)
    # panel jarum: satu speedometer bulat + layar oranye
    YG = lengkung(XS, -1.27); kubah([(.62, 1.98), (.80, 2.11), (1.52, 2.11), (1.70, 1.98), (1.62, 1.50), (.70, 1.50)], -1.58, .24, h2, None, .12, .05); kubah([(.70, 1.95), (.84, 2.045), (1.48, 2.045), (1.62, 1.95), (1.55, 1.56), (.77, 1.56)], -1.345, .012, kl, None, .10, .006)
    X, r = XS-.10, .205; cyl(r, .02, (-X, YG, 1.80), pr, None, .005, (90, 0, 0)); cyl(r-.012, .024, (-X, YG+.002, 1.80), kl, None, .003, (90, 0, 0))
    for i in range(13): a = math.radians(-125+250*i/12); q = r-.03; G = empty((-X-q*S(a), YG+.020, 1.80+q*Co(a))); G.rotation_euler[1] = -a; box((.009, .006, .034 if i % 2 == 0 else .018), (0, 0, -.017), mat('#F2F5FA', .4, emit=1.4), G, 0)
    selang([Vector((-X, YG+.030, 1.80)), Vector((-X+.12, YG+.030, 1.90))], [.010, .004], mat('#FF4A3D', .4, emit=1.8), None, 6); text('60', .070, (-X, YG+.020, 1.70), mat('#F2F5FA', .4, emit=1.2), None, (90, 0, 180), .001, 800, bevel=0)
    box((.26, .012, .19), (-(XS+.255), YG+.015, 1.71), mat('#FF6A1A', .5, emit=1.5), None, .01); [box((.18-.05*i, .008, .018), (-(XS+.255), YG+.026, 1.76+.045*i), mat('#3A1204', .6), None, .002) for i in range(3)]
    ST = empty((-XS, -.88, 1.64)); ST.rotation_euler = (math.radians(-22), 0, 0); setir_ayla(ST, hi, h2, ab); selang([Vector((-XS, -1.45, 1.36)), Vector((-XS, -.98, 1.60))], [.17, .13], h2, None, 16)
    for sg in (-1, 1): selang([Vector((-XS+sg*.14, -1.06, 1.60)), Vector((-XS+sg*.44, -1.05, 1.68))], [.030, .038], h2, None, 10); box((.10, .012, .012), (-XS+sg*.36, -1.008, 1.665), mat('#E9EDF3', .5, emit=.3), None, .002, (0, 0, 0))
    bingkai_kaca(mat(KREM, .85), h2, mat('#CC0C08', .28, .1, .9))
    # pintu: hitam, segitiga perak berusuk, sandaran tangan + tombol kaca
    for sg in (-1, 1):
        box((.2, 6, 1.75), (sg*2.28, 1.4, .1), hi, None, .06); box((.16, 1.7, .10), (sg*2.13, .30, .98), ab, None, .035); [box((.05, .13, .03), (sg*2.12, -.22+.19*i, 1.075), h2, None, .010) for i in range(3)]
        hull([(sg*2.165, y, z) for y, z in ((-1.02, 1.70), (-1.02, 1.36), (-.10, 1.66))]+[(sg*2.19, y, z) for y, z in ((-1.02, 1.70), (-1.02, 1.36), (-.10, 1.66))], pr, None, .008); [box((.012, .92-.17*i, .007), (sg*2.158, -.56-.075*i, 1.655-.058*i), mat('#33363B', .6), None, 0, (math.radians(4*i-1), 0, 0)) for i in range(5)]; box((.06, .26, .10), (sg*2.15, -.42, 1.24), h2, None, .03)
    box((5.6, 5.6, .16), (0, 1.35, 4.03), pf, None, .05); box((5.6, .30, .20), (0, -1.02, 3.93), pf, None, .08)
    for sg in (-1, 1): G = empty((sg*.74, -.92, 3.93)); G.rotation_euler[0] = math.radians(24); kubah([(-.52, 0), (.52, 0), (.52, -.24), (.42, -.34), (-.42, -.34), (-.52, -.24)], -.03, .07, mat('#D2CCC1', .9), G, .09, .03, 0, False)
    kubah([(-.17, 4.0), (.17, 4.0), (.14, 3.78), (-.14, 3.78)], -1.02, .12, pf, None, .05, .04, 0, False); M = Vector((0, -1.0, 3.44)); a = (MDL.KM5-M).normalized(); b = (Vector((-XS-.05, -.20, 2.66))-M).normalized(); G = empty(M); G.rotation_mode = 'QUATERNION'; G.rotation_quaternion = (a+b).to_track_quat('Y', 'Z'); Q = [(-.50, .13), (-.44, .185), (.44, .185), (.50, .13), (.46, -.14), (.40, -.185), (-.40, -.185), (-.46, -.14)]; kubah(Q, -.10, .10, h2, G, .05, .04, 0, False); kubah([(x*.92, z*.84) for x, z in Q], -.004, .008, mat('#FFFFFF', .02, 1), G, .05, .004, 0, False); selang([Vector((0, -1.06, 3.50)), Vector((0, -1.0, 3.84))], [.03, .04], h2, None, 8)
    for x in (-XS, XS+.02): jok_ayla(x, .10)
    kr = mat('#121316', .85); jok(-XS, .86, 1.22, 1.05, .55, False, kr, kr) if dio_ else None
    box((.52, 1.0, .74), (.08, .72, .30), hi, None, .14); box((6, 8, .1), (0, 0, .0), mat('#17181B', .95), None, 0)
    lampu_area((.3, 2.6, 3.7), 1.5, 150, '#FFFFFF', (.0, -1.4, 1.3)); lampu_area((0, -1.9, 3.6), 1.8, 60, '#EAF3FF', (0, -1.0, 1.5)); lampu_area((-1.9, -.7, 3.5), .5, 22, '#FFF1DA', (-XS, .2, 2.6))
if __name__ == '__main__':
    import kota_listrik as KL; KL.FOLDER = os.path.dirname(os.path.abspath(ARG[0])); L = ARG[1] == '0'; reset(); dasbor_ayla(not L); sk = float(ARG[2]) if len(ARG) > 2 else 1; sp = int(ARG[3]) if len(ARG) > 3 else 64
    if L: kamera_lebar(); render(os.path.abspath(ARG[0]), round(1600*sk), round(1100*sk), sp)
    else: dio_nyetir(); t = Vector((-.52, -1.3, 2.14)); v = Vector((.30, 5.2, 3.45))-t; h = math.hypot(v.x, v.y); kam(tuple(t), 5.5, math.degrees(math.atan2(v.z, h)), 180-math.degrees(math.atan2(v.x, v.y)), v.length); render(os.path.abspath(ARG[0]), round(1080*sk), round(1920*sk), sp)
