"""Set kafe Lokale (acuan foto dari pengguna): 'depan' = fasad logam putih bergaris, balkon biru abu, kaca; 'dalam' = meja bar putih, kanopi ubin biru, dinding krem bercahaya.
python kafe.py <folder> depan,dalam [lebar] [sampel] [lebar|tegak]      (0,0,0) = tempat tokoh berdiri, kamera dari -Y"""
from pasar import *; import tokoh
BIRU, BIRU2, ABU = '#0E57B5', '#5E8FB4', '#3F5468'
KAM_KAFE = dict(depan=dict(lebar=((0, 3.5, 4.3), 21, 5, 1, 44), tegak=((0, 0, 3.5), 17, 3, 2, 46)), dalam=dict(lebar=((-.3, 2.5, 2.55), 13.6, -5, 5, 42), tegak=((0, 0, 2.7), 14, 0, 4, 48)))
def merek(loc, h, col='#FFFFFF', G=None, rot=0, nyala=0, tambahan=None, col2=None, celah=BIRU):
    """tulisan lokale: huruf o berbentuk biji kopi"""
    g = empty(loc, rot, h, G); m = mat(col, .35, 0, .3, nyala); a = text('l', 1, (0, 0, 0), m, g, depth=.04, bevel=.004, align='LEFT', w=800); cyl(.285, .05, (.555, .0, .272), m, g, .012, (90, 0, 0), 56)
    c = mat(celah, .5); selang(catmull([(.66, -.052, .545), (.575, -.052, .40), (.58, -.052, .27), (.535, -.052, .14), (.45, -.052, .0)], 6), [.024]*25, c, g, 5); b = text('kale', 1, (.90, 0, 0), m, g, depth=.04, bevel=.004, align='LEFT', w=800)
    if tambahan: text(tambahan, 1, (3.34, 0, 0), mat(col2 or col, .35, 0, .3, nyala), g, depth=.04, bevel=.004, align='LEFT', w=800)
    return g
def gelas(loc, G=None, isi='#B07A4A', s=1, sedotan=True):
    """gelas es kopi susu berlapis"""
    g = empty(loc, R_.uniform(0, 360), s, G); cyl(.085, .30, (0, 0, 0), mat('#EAF4FA', .08, 0, .6, 0, .7), g, 0, n=28, r2=.112); cyl(.080, .12, (0, 0, .008), mat('#F1E2CC', .4), g, 0, n=28, r2=.090); cyl(.0905, .12, (0, 0, .128), mat(isi, .3, 0, .3), g, 0, n=28, r2=.1035); [box((.055, .055, .055), (.045*Co(a), .045*S(a), .235), mat('#F4FAFD', .08, 0, .6), g, .008, (20*a, 30, 50*a)) for a in (0, 2.1, 4.2)]
    cyl(.119, .022, (0, 0, .30), mat('#F6FBFD', .15, 0, .6), g, .004, n=28); ball(.108, (0, 0, .318), mat('#F6FBFD', .12, 0, .6, 0, .5), g, 3, (1, 1, .52)); sedotan and selang([Vector((.01, 0, .1)), Vector((.05, 0, .60))], [.014]*2, mat(BIRU, .4, 0, .3), g, 5)
    N = 24; mesh([(r*Co(a), r*S(a), z) for z, r in ((.10, .0965), (.21, .1070)) for a in (2*pi*i/N for i in range(N))], [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], mat(BIRU, .45, 0, .2), g, 60); return g
def tanaman(loc, s=1, G=None, pot='#F4F6F7', seed=0):
    g = empty(loc, seed*40, s, G); R = random.Random(seed); cyl(.26, .50, (0, 0, 0), mat(pot, .5, 0, .2), g, .02, r2=.33, n=32); cyl(.30, .02, (0, 0, .47), mat('#3A2A1E', .95), g, 0, n=24)
    for i in range(15):
        a = i*2.4; L = R.uniform(.7, 1.25); lb = R.uniform(.09, .15); up = R.uniform(.7, 1.4); C_ = [Vector((Co(a)*L*.62*u, S(a)*L*.62*u, .48+L*up*(u-.42*u*u*(1+.4*(i % 3))))) for u in (k/9 for k in range(10))]; n = Vector((-S(a), Co(a), 0)); vs = []
        for k, c in enumerate(C_): u = k/9; w = lb*S(pi*min(1, .06+u*.94))**.7; vs += [c-n*w+Vector((0, 0, .02)), c, c+n*w+Vector((0, 0, .02))]
        mesh(vs, [(3*k+j, 3*k+j+1, 3*k+j+4, 3*k+j+3) for k in range(9) for j in (0, 1)], mat(('#2F7D45', '#3F9A55', '#246339')[i % 3], .45, 0, .2), g, 180).modifiers.new('t', 'SOLIDIFY').thickness = .008
def meja(loc, G=None, r=.62, h=1.32): g = empty(loc, 0, 1, G); cyl(r, .06, (0, 0, h), mat('#D9B88F', .45, 0, .2), g, .015, n=56); cyl(.045, h, (0, 0, 0), mat('#23272F', .4, .5), g, 0, n=16); cyl(.36, .035, (0, 0, 0), mat('#23272F', .4, .5), g, .01, n=40); return g
def kursi(loc, rot, col=BIRU, G=None):
    """kursi kayu berdudukan bantalan"""
    g = empty(loc, rot, 1, G); k = mat('#C99F70', .55, 0, .15); c = kain(col, .8, 200, .2); hull([(x*.34, y*.33, z) for x in (1, -1) for y in (1, -1) for z in (.76, .84)], c, g, .035); box((.66, .64, .05), (0, 0, .71), k, g, .01)
    for sx in (1, -1): selang([Vector((sx*.27, -.26, .72)), Vector((sx*.32, -.32, 0))], [.030, .022], k, g, 5); selang([Vector((sx*.32, .34, 0)), Vector((sx*.28, .28, .75)), Vector((sx*.27, .36, 1.45))], [.022, .032, .024], k, g, 5)
    vs = [(.34*S(a), .36-.10*(1-Co(a))*1.6, z) for z in (1.10, 1.45) for a in (-1+2*i/14 for i in range(15))]; o = mesh(vs, [(i, i+1, 16+i, 15+i) for i in range(14)], c, g, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .06
def gantung_(x, y, z, r=.30): cyl(.012, 3, (x, y, z+.30), mat('#17181D', .6), None, 0, n=8); mesh([(q*Co(a), q*S(a), h) for q, h in ((.05, .30), (.10, .28), (.22, .20), (r, 0)) for a in (2*pi*i/40 for i in range(40))], [(j*40+i, j*40+(i+1) % 40, (j+1)*40+(i+1) % 40, (j+1)*40+i) for j in range(3) for i in range(40)], mat('#F4F6F7', .3, 0, .4), None, 180).location = (x, y, z); ball(.11, (x, y, z+.06), mat('#FFE0A8', emit=7), None, 3)
def mesin(loc, G=None):
    """mesin espreso dua kepala + penggiling"""
    g = empty(loc, 0, 1, G); st, h = mat('#D5D8DC', .22, .9), mat('#17181D', .35, 0, .4); box((1.35, .75, .16), (0, 0, .06), st, g, .03); box((1.35, .34, .78), (0, .20, .20), st, g, .04); box((1.42, .80, .26), (0, 0, .80), st, g, .06); box((1.10, .03, .15), (0, -.405, .86), h, g, .01); text('LOKALE', .11, (0, -.425, .895), mat('#FFFFFF', .4, emit=.6), g, depth=.004, bevel=0); [cyl(.04, .07, (x, y, 0), h, g, 0, n=14) for x in (-.58, .58) for y in (-.3, .3)]
    for x in (-.36, .36): cyl(.105, .12, (x, -.20, .70), st, g, .01, n=28); cyl(.10, .06, (x, -.20, .645), h, g, .01, n=28); selang([Vector((x, -.28, .67)), Vector((x, -.62, .64))], [.028, .036], h, g, 7); cyl(.075, .13, (x, -.22, .235), mat('#FFFFFF', .25, 0, .6), g, .008, n=24, r2=.095); cyl(.03, .035, (x-.13, -.405, .97), st, g, 0, (90, 0, 0), 18); cyl(.05, .02, (x+.14, -.41, .93), mat('#FFFFFF', .3), g, 0, (90, 0, 0), 20)
    box((1.05, .42, .02), (0, -.16, .215), h, g, 0); [selang([Vector((sx*.62, -.36, .80)), Vector((sx*.66, -.42, .50)), Vector((sx*.62, -.46, .34))], [.014]*3, st, g, 5) for sx in (1, -1)]; [cyl(.075, .095, (-.55+.16*i, .12+.17*j, 1.065), mat('#FFFFFF' if (i+j) % 3 else BIRU, .25, 0, .6), g, .006, n=20, r2=.092) for i in range(8) for j in (0, 1)]
    for q, x in enumerate((1.02, 1.42)): box((.27, .36, .60), (x, .05, 0), h if q else st, g, .03); cyl(.12, .30, (x, .05, .60), mat('#6B4A30', .15, 0, .6, 0, .35), g, 0, n=28, r2=.165); cyl(.17, .03, (x, .05, .90), h, g, .008, n=28); cyl(.05, .12, (x, -.16, .32), st, g, 0, n=16); cyl(.09, .015, (x, -.20, .12), st, g, 0, n=20)
def etalase(loc, G=None):
    """etalase roti kaca"""
    g = empty(loc, 0, 1, G); st = mat('#23272F', .35, .4); box((1.7, .72, .10), (0, 0, 0), st, g, .02); box((1.7, .72, .05), (0, 0, .92), st, g, .015); [box((.035, .035, .84), (x, y, .09), st, g, 0) for x in (-.83, .83) for y in (-.34, .34)]; box((1.62, .62, .015), (0, .02, .50), mat('#EAF4FA', .1, 0, .5, 0, .6), g, 0); box((1.62, .01, .82), (0, -.352, .10), mat('#F4FAFD', .03, 0, .6, 0, .96), g, 0); box((1.5, .05, .015), (0, -.2, .905), mat('#FFE6BC', emit=6), g, 0)
    for i in range(4):                                                                                            # kroisan
        q = empty((-.60+.40*i, 0, .16), 15*i, 1, g); [ball(.085-.018*abs(k), (.062*k, .03*abs(k)**1.5, .0), mat('#C9822F' if k % 2 else '#DD9A45', .4, 0, .3), q, 3, (.62, 1, .85)) for k in range(-3, 4)]
    for i in range(5): c = ('#E2447F', '#6B3A1E', '#F6E3B8', '#8FC7F0', '#6B3A1E')[i]; q = (-.62+.31*i, .0, .565); o = tube([(.085*Co(2*pi*k/20), .085*S(2*pi*k/20), 0) for k in range(20)], .052, mat('#D99A55', .6), g, True); o.location = q; o = tube([(.085*Co(2*pi*k/20), .085*S(2*pi*k/20), .014) for k in range(20)], .048, mat(c, .25, 0, .6), g, True); o.location = q
def layar(loc, w, h, judul, isi, G=None, col=BIRU):
    g = empty(loc, 0, 1, G); box((w+.08, .07, h+.08), (0, .02, -.04), mat('#17181D', .4), g, .02); box((w, .02, h), (0, -.02, 0), mat(col, .3, emit=.45), g, 0); text(judul, .20, (0, -.035, h-.30), mat('#FFFFFF', emit=1.0), g, depth=.002, bevel=0)
    for i, t in enumerate(isi): text(t, .125, (-w/2+.12, -.035, h-.62-.235*i), mat('#FFFFFF', emit=.9), g, depth=.002, bevel=0, align='LEFT', w=800); ball(.055, (w/2-.16, -.03, h-.575-.235*i), mat(('#C98A4A', '#5A2F1A', '#7FB06A', '#E9C48A', '#E2447F')[i % 5], .4, emit=.3), g, 3, (1, .2, 1))
def barista(loc, rot, warna='#0E57B5', **k):
    tokoh.GAYA['hendra'], a = dict(tokoh.GAYA['hendra'], baju='#F4F6F7', dasi='#F4F6F7', perut=1.0), tokoh.GAYA['hendra']; B = Tokoh('hendra', loc, rot, 1.40); B.pose(**dict(dict(mulut='tawa'), **k)); tokoh.GAYA['hendra'] = a; m = kain(warna, .7, 200, .2)
    s = B; s.patch(lambda z: (-.85, .85), .56, 1.0, m, .014, 12); s.patch(lambda z: (-.42, .42), .98, 1.10, m, .014, 8); merek((-.115, s.torso(0, .92, .022).y-.012, .90), .070, G=s.badan, celah=warna)
    ball(.47, (0, .05, .36), m, s.kpl, 4, (1.0, 1.0, .50)); hull([(x*.34*Co(a), -.30-.30*S(a), .385-.05*S(a)+h) for x in (1,) for a in (pi*i/16 for i in range(17)) for h in (0, .035)], m, s.kpl, .008); return B
def skuter(loc, rot, col='#2B2E36', s=1.12):
    """motor skuter parkir"""
    G = empty(loc, rot, s); c, h, st = mat(col, .18, .2, 1), mat('#15161B', .7), mat('#C9CED6', .22, .9)
    for x in (-.78, .82): tube([(x+.25*Co(2*pi*i/28), 0, .33+.25*S(2*pi*i/28)) for i in range(28)], .085, h, G, True); cyl(.17, .09, (x, .045, .33), st, G, .01, (90, 0, 0), 28)
    L_ = lambda P, W, m: mesh([(x, sg*w*k, z) for (x, z), w in zip(P, W) for sg, k in ((1, 1), (-1, 1))], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)], m, G, 180).modifiers.new('t', 'SOLIDIFY')
    hull([(x, y*w, z) for y in (1, -1) for x, z, w in ((.30, .50, .16), (.40, .80, .18), (.95, .88, .15), (1.20, .82, .09), (1.12, .62, .12), (.60, .46, .16))], c, G, .06); hull([(x, y*w, z) for y in (1, -1) for x, z, w in ((.22, .84, .14), (.30, .95, .15), (.75, .98, .15), (1.10, .94, .10), (1.10, .86, .10))], h, G, .04); box((.62, .32, .07), (-.12, 0, .30), c, G, .03); hull([(x, y*w, z) for y in (1, -1) for x, z, w in ((-.36, .34, .20), (-.46, .36, .16), (-.62, .98, .17), (-.50, 1.0, .20), (-.44, .7, .22))], c, G, .04)
    hull([(x, y*w, z) for y in (1, -1) for x, z, w in ((-1.06, .50, .07), (-.92, .64, .10), (-.62, .62, .10), (-.56, .50, .09))], c, G, .03); selang([Vector((-.78, 0, .34)), Vector((-.56, 0, 1.15))], [.05, .04], st, G, 6); hull([(x, y*w, z) for y in (1, -1) for x, z, w in ((-.70, 1.02, .12), (-.74, 1.18, .13), (-.52, 1.24, .13), (-.44, 1.08, .12))], c, G, .04); ball(.075, (-.735, 0, 1.11), mat('#FFF6E0', .1, emit=1.2), G, 3, (.5, 1.2, .8))
    for sg in (1, -1): selang([Vector((-.56, 0, 1.18)), Vector((-.54, sg*.20, 1.22)), Vector((-.46, sg*.36, 1.20))], [.018, .018, .030], h, G, 6); selang([Vector((-.55, sg*.20, 1.22)), Vector((-.58, sg*.28, 1.44))], [.010]*2, h, G, 4); ball(.065, (-.58, sg*.29, 1.47), st, G, 3, (.25, 1, .7))
    ball(.05, (1.19, 0, .78), mat('#D3222F', .2, 0, .8, .4), G, 3, (.5, 1.5, .8)); selang([Vector((.55, -.18, .36)), Vector((1.05, -.20, .42))], [.05, .06], st, G, 7); box((.02, .24, .15), (1.22, 0, .52), mat('#F4F6F7', .5), G, 0, (0, 14, 0)); selang([Vector((.1, .12, .30)), Vector((.16, .30, .0))], [.018]*2, h, G, 4)
def standee(loc, rot):
    G = empty(loc, rot); box((1.05, .06, 1.9), (0, 0, .12), mat('#F7F9FA', .5), G, .02); box((.95, .01, 1.78), (0, -.035, .18), mat('#2F9BC8', .4, 0, .2), G, 0); [box((.08, .5, .06), (x, 0, 0), mat('#23272F', .5), G, .01) for x in (-.4, .4)]; merek((-.33, -.055, 1.62), .20, G=G, celah='#2F9BC8'); text('KOPI SUSU', .165, (0, -.045, 1.32), mat('#FFFFFF', emit=.3), G, depth=.003, bevel=0); gelas((0, -.14, .42), G, s=1.75, sedotan=False); text('YUK NGOPI!', .125, (0, -.045, .235), mat('#FFFFFF', emit=.3), G, depth=.003, bevel=0)
def depan(mobil=True):
    """muka kafe dua lantai"""
    langit_pagi(); pv = [mat(c, .85) for c in ('#A7A9A6', '#B5B3AC', '#989B99', '#BDB9B0')]; bidang(-60, 60, -30, 60, -.02, mat('#8E908E', .9)); R = random.Random(3)
    vs, fs, mi = [], [], []                                                                   # paving batu bata miring
    for j in range(60):
        for i in range(46): x = -13.5+.6*i+(.3 if j % 2 else 0); y = -9+.3*j; k = len(vs); g = .012; q = .575; w = .278; vs += [(x+g, y+g, 0), (x+q, y+g, 0), (x+q, y+w, 0), (x+g, y+w, 0)]; fs.append((k, k+1, k+2, k+3)); mi.append(R.randrange(4))
    o = mesh(vs, fs, pv[0], None); [o.data.materials.append(m) for m in pv[1:]]; [setattr(p, 'material_index', q) for p, q in zip(o.data.polygons, mi)]
    Y = 7; pt, ab, bg = mat('#EEF1F3', .55), mat(ABU, .45, 0, .2), mat(BIRU2, .45, 0, .2); X0, X1 = -5.6, 5.2
    n = 130; P = [(X0+(X1-X0)*i/(4*n), Y-.10-(.10 if (i % 4) in (1, 2) else 0)) for i in range(4*n+1)]; o = mesh([(x, y, z) for z in (7.7, 12.6) for x, y in P], [(i, i+1, len(P)+i+1, len(P)+i) for i in range(len(P)-1)], mat('#F7F9FA', .42, .05, .3), None); box((X1-X0+.24, 4.6, .16), ((X0+X1)/2, Y+2.1, 12.55), ab, None, .02)          # pelat logam bergaris tegak
    box((X1-X0+.3, .5, .42), ((X0+X1)/2, Y-.10, 7.35), ab, None, .03); merek((-1.35, Y-.34, 7.86), 1.0, '#FFFFFF', tambahan=None, nyala=.15, celah=ABU); text('select', 1.0, (1.85, Y-.36, 7.86), mat('#2A9BD0', .35, 0, .3, .25), None, depth=.05, bevel=.004, align='LEFT', w=800)
    box((X1-X0+.3, 1.0, 1.15), ((X0+X1)/2, Y-.25, 3.72), bg, None, .04); text('COFFEE  &  DINING', .40, ((X0+X1)/2, Y-.80, 4.13), mat('#FFFFFF', .4, emit=.3), None, depth=.035, bevel=.003)
    [box((.42, .9, 3.1), (x, Y-.1, 4.6), ab, None, .02) for x in (X0+.2, X1-.2)]; box((X1-X0, .12, 3.0), ((X0+X1)/2, Y+3.2, 4.8), mat('#D9C9AE', .8), None, 0); bidang(X0, X1, Y, Y+3.4, 4.86, mat('#B08A62', .6)); box((X1-X0, 3.4, .1), ((X0+X1)/2, Y+1.6, 7.6), mat('#F4F1EA', .7), None, 0)
    box((X1-X0-.7, .09, .10), ((X0+X1)/2, Y-.62, 5.95), pt, None, .02); box((X1-X0-.7, .07, .08), ((X0+X1)/2, Y-.62, 5.02), pt, None, .01); [box((.05, .05, .92), (X0+.55+(X1-X0-1.1)*i/62, Y-.62, 5.06), pt, None, .006) for i in range(63)]; [box((.13, .13, 1.12), (X0+.45+(X1-X0-.9)*i/6, Y-.62, 4.92), pt, None, .01) for i in range(7)]
    for x in (-3.8, -1.3, 1.3, 3.8): gantung_(x, Y+1.2, 6.5, .26); meja((x, Y+.6, 4.86), None, .55, 1.2); kursi((x-.85, Y+.8, 4.86), 80); kursi((x+.85, Y+.8, 4.86), -80, '#F4F6F7')
    # lantai dasar: kaca, pintu, isi ruangan
    box((X1-X0, .14, 3.8), ((X0+X1)/2, Y+4.4, 0), mat('#E8D9BE', .8), None, 0); bidang(X0, X1, Y-.3, Y+4.4, .16, mat('#D8D4CB', .3)); box((X1-X0+.2, 1.6, .16), ((X0+X1)/2, Y-.6, 0), mat('#C9CBC9', .7), None, .02); fr = mat('#23272F', .4, .4); kc = mat('#DCEAF0', .02, 0, .4, 0, .93)
    for i, x in enumerate((X0+.2, -3.5, -1.55, 1.55, 3.4, X1-.2)): box((.12, .14, 3.62), (x, Y, .16), fr, None, .01) if i not in (2, 3) else box((.55, .7, 3.62), (x, Y-.1, .16), pt, None, .03)
    [box((b-a, .02, 3.4), ((a+b)/2, Y, .2), kc, None, 0) for a, b in ((X0+.2, -3.5), (-3.5, -1.8), (1.8, 3.4), (3.4, X1-.2))]; [box((X1-X0, .12, .10), ((X0+X1)/2, Y, z), fr, None, .01) for z in (3.5,)]; [box((.07, .10, 3.3), (x, Y, .16), fr, None, 0) for x in (-1.25, 0, 1.25)]; box((1.2, .02, 3.2), (-.62, Y, .2), kc, None, 0); [selang([Vector((x, Y-.10, 1.2)), Vector((x, Y-.10, 2.2))], [.025]*2, mat('#C9CED6', .2, .9), None, 6) for x in (-.16, .16)]
    box((5.6, 1.0, 1.5), (1.4, Y+2.9, .16), pt, None, .03); box((5.8, 1.1, .07), (1.4, Y+2.9, 1.66), mat('#D9B88F', .5), None, .01); mesin((1.9, Y+2.8, 1.73)); etalase((-.35, Y+2.8, 1.73)); [layar((x, Y+4.28, 2.3), 1.5, 1.15, t, i) for x, t, i in ((-.2, 'KOPI', ('KOPI SUSU', 'AMERICANO')), (1.6, 'NON KOPI', ('MATCHA', 'COKELAT')))]; [gantung_(x, Y+1.6, 2.95, .24) for x in (-4.4, -2.6, 2.6, 4.2)]
    for x in (-4.4, -2.7): meja((x, Y+1.5, .16)); kursi((x+.75, Y+1.7, .16), -70)
    barista((.75, Y+3.75, .42), 0); L_ = lampu_area((0, Y+2, 3.4), 6, 260, '#FFE0B0', (0, Y+2, 0)); lampu_area((0, Y+1.4, 7.5), 6, 120, '#FFE0B0', (0, Y+1.4, 5))
    # tetangga, pohon, isi halaman
    box((8, 6, 11.4), (X1+4.6, Y+3.4, 0), mat('#7C828A', .85), None, .04); [box((6.2, .05, .13), (X1+4.6, Y+.38, .1+.165*q), mat('#3B4048', .5, .4), None, .012) for q in range(23)]; box((8.2, .4, .3), (X1+4.6, Y+.3, 4.2), mat('#5F656D', .8), None, .02); ruko(X0-4.6, Y+.6, 8, 7.0, '#C98A6A', 1); [pohon((x, y, 0), k, i) for i, (x, y, k) in enumerate(((-11.5, 4.2, 1.0), (-13, 16, 1.5), (13.5, 15, 1.4)))]
    for i, (x, y, k) in enumerate(((-1.95, Y-1.1, 1.05), (1.95, Y-1.1, 1.05), (X0+.3, Y-1.2, 1.2), (X1-.3, Y-1.2, 1.2))): tanaman((x, y, .16 if abs(x) < 3 else .12), k, None, '#F4F6F7' if i < 2 else ABU, i)
    for i in range(9): ruko(-32+8*i, 26+(i % 3), 8, 6.6+(i*2.3) % 3, ('#E9C99A', '#B9D6C4', '#D9A79A', '#EAD9A8', '#C7CFE0')[i % 5], i % 2); i in (3, 4, 5) or pohon((-31+7.8*i, 21, 0), 1.1+.1*(i % 3), i+9)
    for sg, c in ((-1, '#EAD9A8'), (1, '#C7CFE0')): ruko(sg*19.5, 9, 7.5, 7.6, c, int(sg > 0))
    standee((-2.75, 3.6, 0), 14)
    for x, y, r in ((3.6, 4.0, 1), ): meja((x, y, 0)); kursi((x-.95, y+.1, 0), 78); kursi((x+.95, y+.1, 0), -78, '#F4F6F7'); gelas((x-.2, y-.15, 1.38)); gelas((x+.22, y+.05, 1.38), isi='#7FB06A')
    skuter((-5.3, 3.4, 0), 68); skuter((-6.8, 3.7, 0), 70, '#B3202E'); skuter((-8.2, 3.9, 0), 66, '#E9ECEF')
    if mobil: unit('ayla', (7.6, 3.6, .02), 28, 1.38)
    return lambda t: None
def dalam():
    """ruang dalam: bar panjang dan area duduk"""
    tr = bpy.data.materials.new('teraso'); tr.use_nodes = True; t = tr.node_tree; b = t.nodes['Principled BSDF'].inputs; v = t.nodes.new('ShaderNodeTexVoronoi'); g = t.nodes.new('ShaderNodeTexCoord'); r = t.nodes.new('ShaderNodeValToRGB'); v.inputs['Scale'].default_value = 5.5; r.color_ramp.interpolation = 'CONSTANT'; t.links.new(g.outputs['Object'], v.inputs['Vector']); t.links.new(v.outputs['Distance'], r.inputs[0]); r.color_ramp.elements[0].color = (*lin('#9FB4C2'), 1); r.color_ramp.elements[1].position = .20; r.color_ramp.elements[1].color = (*lin('#E9E7E1'), 1); r.color_ramp.elements.new(.12).color = (*lin('#CDB89A'), 1); t.links.new(r.outputs[0], b['Base Color']); b['Roughness'].default_value = .16; bidang(-14, 14, -14, 12, 0, tr); [box((.018, 26, .004), (x, -1, 0), mat('#C3C6C6', .5), None, 0) for x in range(-12, 13, 3)]; [box((28, .018, .004), (0, y, 0), mat('#C3C6C6', .5), None, 0) for y in range(-12, 12, 3)]
    pt, kr, ky = mat('#F4F6F7', .30, 0, .4), mat('#D9C4A0', .75), mat('#C99F70', .5, 0, .15); YB = 7.2
    tegak(-9, 9, 0, 8, YB, kr); mesh([(-7.6, y, z) for y in (-14, YB) for z in (0, 8)], [(0, 1, 3, 2)], mat('#EDEBE5', .8)); mesh([(8.6, y, z) for y in (-14, YB) for z in (0, 8)], [(0, 1, 3, 2)], mat('#EDEBE5', .8)); bidang(-14, 14, -14, 12, 7.4, mat('#F4F6F7', .8))
    box((7.4, .06, .05), (-.4, YB-.09, 4.10), mat('#FFDFA6', emit=7), None, 0); box((7.6, .30, .10), (-.4, YB-.16, 4.16), pt, None, .01); [selang([Vector((-4.0+.9*i, YB-.012, .0)), Vector((-4.0+.9*i, YB-.012, 4.1))], [.006]*2, mat('#BFA982', .8), None, 4) for i in range(9)]
    # rak belakang
    for z in (2.35, 3.15):
        box((3.1, .44, .06), (-2.55, YB-.26, z), ky, None, .01)
        for i in range(11):
            x = -3.95+.28*i; k = (i+int(z)) % 4
            if k == 0: cyl(.10, .27, (x, YB-.28, z+.06), mat('#F6E9D2', .1, 0, .6, 0, .3), None, 0, n=20); cyl(.09, .18, (x, YB-.28, z+.07), mat(('#5A2F1A', '#C98A4A', '#7FB06A')[i % 3], .7), None, 0, n=20); cyl(.105, .05, (x, YB-.28, z+.33), ky, None, .008, n=20)
            elif k == 1: [cyl(.085, .10, (x, YB-.28, z+.06+.085*q), mat('#FFFFFF' if q % 2 else BIRU, .25, 0, .6), None, .005, n=20, r2=.10) for q in range(3)]
            elif k == 2: box((.20, .16, .36), (x, YB-.26, z+.06), mat('#1F5FB8' if i % 2 else '#E8D9BE', .6), None, .02); box((.13, .01, .10), (x, YB-.345, z+.20), pt, None, 0)
            else: tanaman((x, YB-.28, z+.06), .30, None, '#F4F6F7', i)
    [layar((x, YB-.10, 2.35), 1.62, 1.45, t_, i_) for x, t_, i_ in ((.05, 'KOPI', ('KOPI SUSU', 'AMERICANO', 'CAPPUCCINO')), (1.80, 'NON KOPI', ('MATCHA', 'COKELAT', 'TEH LECI')))]; box((7.6, .75, 1.45), (-.4, YB-.45, 0), pt, None, .02); box((7.6, .8, .06), (-.4, YB-.45, 1.45), mat('#C9CED2', .3), None, .01)
    # bar depan
    a, c = -4.3, 3.5; Yb = 4.6; box((c-a, .95, 1.62), ((a+c)/2, Yb, .10), pt, None, .02); box((c-a-.1, .85, .12), ((a+c)/2, Yb+.02, 0), mat(ABU, .5), None, 0); [box((.012, .012, 1.55), (a+(c-a)*i/6, Yb-.478, .13), mat('#C4CACF', .6), None, 0) for i in range(1, 6)]; box((c-a+.14, 1.10, .08), ((a+c)/2, Yb-.02, 1.72), mat('#DDE2E5', .18, 0, .5), None, .015); box((c-a, .02, .035), ((a+c)/2, Yb-.485, .16), mat('#7FC4FF', emit=5), None, 0)
    mesin((1.05, Yb+.05, 1.80)); etalase((-3.25, Yb+.02, 1.80))
    for i in range(3): g = empty((-1.85+.24*i, Yb+.22, 1.80), 0, 1); [cyl(.095, .22, (0, 0, .055*q), mat('#F4F6F7' if (q+i) % 2 else '#8FC7F0', .4, 0, .3), g, 0, n=24, r2=.115) for q in range(10-2*i)]
    g = empty((-1.0, Yb-.10, 1.80), 14); box((.44, .30, .03), (0, 0, 0), mat('#23272F', .4), g, .01); selang([Vector((0, .05, .02)), Vector((0, .08, .22))], [.03]*2, mat('#C9CED6', .3, .8), g, 6); q = empty((0, .06, .20), parent=g); q.rotation_euler[0] = -.28; box((.62, .04, .44), (0, 0, 0), mat('#17181D', .3, 0, .4), q, .02); box((.56, .01, .38), (0, -.024, .03), mat('#2F6FD0', .3, emit=.6), q, 0); [box((.13, .008, .10), (-.19+.19*(i % 3), -.032, .07+.15*(i//3)), mat(('#FFFFFF', '#F0A020', '#7FB06A')[i % 3], .4, emit=.4), q, .008) for i in range(6)]
    g = empty((-.32, Yb-.30, 1.80), -8); box((.34, .16, .02), (0, 0, 0), ky, g, .005); box((.32, .02, .46), (0, 0, .02), mat(BIRU, .4, 0, .2), g, .01); box((.24, .005, .24), (0, -.013, .06), pt, g, 0); R = random.Random(4); [box((.022, .004, .022), (-.099+.022*i, -.017, .072+.022*j), mat('#17181D', .6), g, 0) for i in range(10) for j in range(10) if R.random() < .5 or (i < 3 or i > 6) and (j > 6 or j < 3 and i < 3)]; text('SCAN', .085, (0, -.014, .36), pt, g, depth=.002, bevel=0)
    gelas((.10, Yb-.32, 1.80)); gelas((.36, Yb-.28, 1.80), isi='#7FB06A'); cyl(.12, .20, (3.05, Yb-.2, 1.80), ky, None, .01, n=20); [selang([Vector((3.05+.05*Co(i), Yb-.2+.05*S(i), 1.9)), Vector((3.05+.12*Co(i), Yb-.2+.10*S(i), 2.28))], [.012]*2, mat((BIRU, '#F4F6F7')[i % 2], .4), None, 4) for i in range(8)]
    # kanopi ubin biru
    y0 = Yb-.75; z0, z1 = 4.55, 5.95; ub = mat(BIRU, .08, 0, 1); nt = mat('#A9D0F2', .5); box((c-a+1.0, 1.9, z1-z0-.04), ((a+c)/2, y0+1.02, z0+.02), mat('#E7F0F7', .5), None, 0)
    nx = 8; w = (c-a+1.0)/nx; [box((w-.025, .06, (z1-z0)/2-.025), (a-.5+w*(i+.5), y0+.05, z0+.0125+(z1-z0)/2*j), ub, None, .012) for i in range(nx) for j in (0, 1)]; [box((.06, 1.88/2-.025, (z1-z0)/2-.025), (c+.5+.01, y0+.08+.94*(k+.5), z0+.0125+(z1-z0)/2*j), ub, None, .012) for k in (0, 1) for j in (0, 1)]
    merek((.45, y0-.04, z0+.36), 1.0, nyala=.9); text('ORDER HERE', .26, (-3.3, y0+.005, z0+.24), mat('#FFFFFF', emit=.8), None, depth=.006, bevel=0, w=800); text('PICK UP', .26, (-1.35, y0+.005, z0+.24), mat('#FFFFFF', emit=.8), None, depth=.006, bevel=0, w=800)
    for x in (-3.6, -1.9, -.2, 1.5, 3.2): cyl(.06, .16, (x, y0+.45, z0-.18), mat('#F4F6F7', .3), None, .01, (14, 0, 0), 20); ball(.045, (x, y0+.42, z0-.18), mat('#FFEFD0', emit=9), None, 2)
    [box((.16, .16, 5.95), (x, y0+1.85, 0), mat(ABU, .5), None, .01) for x in (a-.35, c+.35)]
    # plafon kisi kayu, lampu biru
    [box((.12, 9.5, .42), (-7.3+.62*i, -1.6, 6.75), ky, None, .01) for i in range(26)]; [box((15.6, .05, .05), (.4, y, 7.28), mat('#3FA0FF', emit=6), None, 0) for y in (-3.5, .5, 3.0)]; [gantung_(x, y, 4.75) for x, y in ((-5.4, 1.4), (5.4, 1.6), (-5.6, -1.8), (5.8, -1.6))]
    # jendela kiri, tangga kanan
    lg = mat('#D6ECFA', emit=2.0); [(box((.06, 2.3, 3.7), (-7.57, y, 1.0), mat('#23272F', .4, .4), None, .01), box((.07, 2.12, 3.52), (-7.55, y, 1.09), lg, None, 0), box((.09, .05, 3.52), (-7.54, y, 1.09), mat('#23272F', .4, .4), None, 0)) for y in (-3.2, -.4, 2.4, 5.2)]
    for i in range(12): box((1.7, .46, .10), (6.6, 6.9-.0*i-.36*(11-i), .42*(i+1)), mat('#D8D4CB', .5), None, .01); box((.05, .05, 1.35), (5.75, 6.9-.36*(11-i), .42*(i+1)+.1), mat('#17181D', .4), None, 0)
    for h in (1.40, .75): selang([Vector((5.75, 6.9-.36*11, .52+h)), Vector((5.75, 6.9, .42*12+.1+h))], [.03]*2, mat('#17181D', .4), None, 6)
    # area duduk
    for i, (x, y) in enumerate(((-5.4, 1.4), (5.3, 1.4), (-5.6, -1.8), (5.7, -1.7))): meja((x, y, 0)); kursi((x-1.0, y+.1, 0), 80); kursi((x+1.0, y+.1, 0), -80, '#F4F6F7'); gelas((x-.18, y-.12, 1.38), isi=('#B07A4A', '#7FB06A', '#5A2F1A', '#E2A0B8')[i]); gelas((x+.25, y+.10, 1.38), isi='#B07A4A') if i % 2 else (cyl(.16, .02, (x+.24, y+.05, 1.38), pt, None, .005, n=32), ball(.10, (x+.24, y+.05, 1.44), mat('#DD9A45', .45), None, 3, (1.2, .8, .6)))
    for i, (x, y, k) in enumerate(((-4.95, 4.4, 1.35), (4.35, 4.5, 1.25), (-7.0, 6.4, 1.6))): tanaman((x, y, 0), k, None, ('#F4F6F7', BIRU, ABU)[i], i+3)
    barista((-2.15, 5.85, .42), 6, ki=(-.45, -.3, 1.25), siku_ki=(-.6, 0, -1), bentuk_ki='buka'); barista((2.62, 5.85, .42), -10, mulut='senyum'); return lambda t: None
def cahaya_depan_():
    cahaya_pasar()
    for l in bpy.data.lights:
        if l.type == 'SUN': l.color = lin('#FFEFD6'); l.energy = 3.9
def cahaya_dalam():
    dunia_('#FFF6EA', .50); lampu_area((-7.2, -.5, 3), 5, 260, '#DCEEFF', (0, 2, 1)); lampu_area((0, -1, 6.6), 7, 330, '#FFF1DE', (0, 1, 0)); lampu_area((-.4, 5.9, 4.4), 4, 90, '#FFE6C0', (-.4, 6, 1)); lampu_area((2, -9, 4.5), 5, 170, '#FFF4E6', (0, 1, 2)); bpy.context.scene.view_settings.exposure = -.30
def siapkan_kafe(n, **k): reset(); g = globals()[n](**k); globals()['cahaya_'+n+('_' if n == 'depan' else '')](); return g
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[2]) if len(A) > 2 else 1080; spp = int(A[3]) if len(A) > 3 else 40; v = A[4] if len(A) > 4 else 'lebar'; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        siapkan_kafe(n); camera(*KAM_KAFE[n][v])
        if v == 'tegak':
            D = Tokoh('dio', (0, -1.0, 0), 4, 1.5); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.34, 1.16), siku_ka=(.9, .2, -.6), mulut='tawa' if n == 'depan' else 'senyum', kepala_rot=(0, 4, 4), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); gelas((.36, -.45, 1.02), D.badan, s=.62); lampu_area((-4, -6, 5), 2.2, 240, '#FFE2BC', (0, -1, 2)); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((0, -1.3, 2)); c.dof.aperture_fstop = .7
        render(os.path.abspath(f'{A[0]}/kafe_{n}_{v}.png'), w, w*9//16 if v == 'lebar' else w*16//9, spp)
