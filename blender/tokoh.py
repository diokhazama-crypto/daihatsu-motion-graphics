"""Tokoh 3D seri sales: Dio, Pak Hendra, Pak Rahmat. Semua dari kode.
T = Tokoh('dio', loc, rot, skala); T.pose(tangan_ki=(x,y,z), ..., mata='buka', mulut='senyum')
Tokoh menghadap -Y. Tinggi sekitar 2 satuan. 'ki' = sisi -X (kiri layar), 'ka' = sisi +X."""
from lib import *
from mathutils import Matrix
import random
S, Co, pi = math.sin, math.cos, math.pi
HZ = 1.60                                   # pusat kepala
GAYA = dict(
    dio=dict(kulit='#F2BE98', baju='#1E3A8A', celana='#D9C6A0', sol='#F2552C', sepatu='#1C2F6B', rambut='#17130F', lengan='pendek', nama='DIO'),
    hendra=dict(kulit='#EDB58E', baju='#F7F7F5', celana='#20263A', sol='#0C0E13', sepatu='#15171C', rambut='#17130F', lengan='panjang', dasi='#D0121B', perut=1.22),
    rahmat=dict(kulit='#C0825A', baju='#1F8F5B', celana='#5B3B28', sol='#2B1B12', sepatu='#6B4024', rambut='#17130F', lengan='pendek', peci=1, kumis=1, kancing=1, perut=1.08))

def kulit(col):
    m = mat(col, .5, 0, .08); b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Subsurface Weight'].default_value = .18; b['Subsurface Radius'].default_value = (1, .35, .2); b['Subsurface Scale'].default_value = .05
    return m

def kepala(az, el, o=0):
    """titik di permukaan kepala; az 0 = depan, + = kanan layar; el derajat"""
    a, e = math.radians(az), math.radians(el); z = S(e)
    r = .43*(1+.055*math.exp(-((z+.38)/.38)**2))+o            # pipi sedikit lebih penuh
    return Vector((r*1.03*S(a)*Co(e), -r*.96*Co(a)*Co(e), r*1.0*z))

def tempel(bentuk, az, el, m, parent, o=.004, tebal=0, ring=6):
    """bentuk 2D (derajat) ditempel mengikuti lengkung kepala"""
    n = len(bentuk); vs = [kepala(az, el, o+tebal)]; fs = []
    for k in range(1, ring+1):
        u = k/ring; t = tebal*math.sqrt(max(0, 1-u**3))
        vs += [kepala(az+x*u, el+y*u, o+t) for x, y in bentuk]
    fs += [(0, 1+i, 1+(i+1) % n) for i in range(n)]
    for k in range(ring-1): fs += [(1+k*n+i, 1+(k+1)*n+i, 1+(k+1)*n+(i+1) % n, 1+k*n+(i+1) % n) for i in range(n)]
    return mesh(vs, fs, m, parent, 180)

oval = lambda rx, ry, n=36, p=1: [(rx*math.copysign(abs(Co(a))**p, Co(a)), ry*math.copysign(abs(S(a))**p, S(a))) for a in (2*pi*i/n for i in range(n))]

def garis(pts, r, m, parent, o=.006, ujung=.35):
    """garis lembut menempel di wajah, menipis di ujung"""
    P = catmull([kepala(a, e, o) for a, e in pts], 10); return selang(P, [r*(ujung+(1-ujung)*S(pi*i/(len(P)-1))**.6) for i in range(len(P))], m, parent)

def selang(P, R, m, parent, seg=6):
    cu = bpy.data.curves.new('sl', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = seg; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_smooth = True
    for b, p, r in zip(sp.points, P, R): b.co = (*p, 1); b.radius = r
    return link('sl', cu, m, parent)

def kapsul(a, b, r, m, parent, r2=None):
    a, b = Vector(a), Vector(b); r2 = r2 or r; d = (b-a).normalized(); P, R = [], []
    for i in range(7): t = pi/2*i/6; P.append(a-d*r*Co(t)); R.append(max(.001, r*S(t)))
    for i in range(7): t = pi/2*i/6; P.append(b+d*r2*S(t)); R.append(max(.001, r2*Co(t)))
    return selang(P, R, m, parent)

def sendi(a, b, l1, l2, arah):
    """siku/lutut: dua ruas l1, l2 dari a ke b, menekuk ke 'arah'"""
    a, b = Vector(a), Vector(b); d = b-a; L = min(d.length, (l1+l2)*.999); u = d.normalized(); b = a+u*L
    x = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(0, l1*l1-x*x)); n = Vector(arah); n = (n-u*n.dot(u)).normalized()
    return a+u*x+n*h, b

def lentur(a, e, b, n=12):
    """lengan karet: sudut siku dibulatkan"""
    P = []; p, q = a.lerp(e, .55), e.lerp(b, .45)
    P += [a.lerp(p, i/5) for i in range(5)]
    P += [p*(1-t)**2+e*2*t*(1-t)+q*t*t for t in (i/n for i in range(n+1))]
    P += [q.lerp(b, i/5) for i in range(1, 6)]
    return P

class Tokoh:
    def __init__(s, gaya, loc=(0, 0, 0), rot=0, skala=1):
        s.g = g = GAYA[gaya]; s.gaya = gaya; s.G = empty(loc, rot, skala); s.akar = empty(parent=s.G); s.badan = empty(parent=s.akar); s.kpl = empty((0, 0, HZ), parent=s.badan)
        s.k = kulit(g['kulit']); s.sementara = []; s.bangun_badan(); s.bangun_kepala()

    # ---------------------------------------------------------------- badan
    def torso(s, a, z, o=0):
        """permukaan baju: a radian (0 = depan), z tinggi"""
        T = [(.60, .245, .185), (.70, .262, .20), (.85, .262, .20), (1.0, .258, .185), (1.10, .235, .165), (1.17, .175, .135), (1.215, .11, .105)]
        z = max(T[0][0], min(T[-1][0], z))
        for i in range(len(T)-1):
            if T[i][0] <= z <= T[i+1][0]: break
        g = lambda k, j: T[max(0, min(len(T)-1, k))][j]; u = (z-T[i][0])/(T[i+1][0]-T[i][0])
        cr = lambda j: .5*(2*g(i, j)+(g(i+1, j)-g(i-1, j))*u+(2*g(i-1, j)-5*g(i, j)+4*g(i+1, j)-g(i+2, j))*u*u+(3*g(i, j)-g(i-1, j)-3*g(i+1, j)+g(i+2, j))*u**3)
        f = 1+(s.g.get('perut', 1)-1)*math.exp(-((z-.78)/.2)**2); rx, ry = cr(1)*f**.6+o, cr(2)*f**1.6+o; p = .82
        c, n = Co(a), S(a); return Vector((rx*math.copysign(abs(n)**p, n), -ry*math.copysign(abs(c)**p, c), z))

    def patch(s, fa, z0, z1, m, o=.004, n=16, k=24):
        """lembaran di atas baju; fa(z) -> (a0, a1)"""
        vs = []
        for j in range(k+1):
            z = z0+(z1-z0)*j/k; a0, a1 = fa(z); vs += [s.torso(a0+(a1-a0)*i/n, z, o) for i in range(n+1)]
        return mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, s.badan, 180)

    def bangun_badan(s):
        g, B = s.g, s.badan; baju = mat(g['baju'], .62); n, k = 72, 40; zs = [.60+.615*j/k for j in range(k+1)]
        vs = [s.torso(2*pi*i/n, .60, -.03) + Vector((0, 0, .015)) for i in range(n)]+[s.torso(2*pi*i/n, z) for z in zs for i in range(n)]
        mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k+1) for i in range(n)]+[tuple(range(n)), tuple((k+1)*n+i for i in range(n))], baju, B, 50)
        P = [s.torso(2*pi*i/n, .605, .004) for i in range(n)]; c = selang(P, [.012]*n, baju, B); c.data.splines[0].use_cyclic_u = True
        # pinggul
        cel = mat(g['celana'], .8); s.pinggul = hull([(x*.215*Co(a), y, z) for a in (0,) for x in (-1, 1) for y in (-.13, .13) for z in (.50, .66)], cel, B, .06)
        cyl(.082, .2, (0, 0, 1.17), s.k, B, 0, n=32)
        put = mat('white', .6)
        if s.gaya == 'dio':
            biru, muda = mat('#4AA8E8', .55), mat('#BFE6F7', .55)
            for sg in (1, -1):
                w = lambda z: .62*max(0, 1-((z-.60)/.40))**1.3
                s.patch(lambda z: (sg*(pi/2-.12-w(z)), sg*(pi/2+.12+w(z))), .612, 1.0, biru, .004)
                s.patch(lambda z: (sg*(pi/2-w(z)*.62), sg*(pi/2+w(z)*.62)), .612, .92, muda, .008)
            s.tulis('DAIHATSU', .030, -.180, 1.03, mat('white', .5))
            # tali + kartu nama
            tali = mat('#7FD0F2', .5)
            for sg in (1, -1):
                Q = [s.torso(sg*(.62-.58*u**.8), 1.18-.36*u, .012) for u in (i/14 for i in range(15))]; vs = []
                for q in Q: vs += [q+Vector((-.014, 0, 0)), q+Vector((.014, 0, 0)), q+Vector((.014, -.006, 0)), q+Vector((-.014, -.006, 0))]
                mesh(vs, [(4*i+a, 4*i+(a+1) % 4, 4*i+4+(a+1) % 4, 4*i+4+a) for i in range(14) for a in range(4)], tali, B, 40)
                for i in (3, 6, 9, 12): ball(.0095, Q[i]+Vector((0, -.007, 0)), mat('#F0609A', .5), B, 2, (1, .5, 1))
            y = s.torso(0, .74).y-.02; box((.025, .02, .05), (0, y, .805), mat('grey', .25, .9), B, .006)
            box((.15, .018, .19), (0, y-.004, .62), mat('white', .25, 0, .6), B, .014); box((.15, .02, .035), (0, y-.005, .772), mat('#1E3A8A', .4), B, .006)
            f = mat('#7E8A9A', .5); ball(.022, (0, y-.012, .738), f, B, 3, (1, .25, 1)); ball(.036, (0, y-.010, .695), f, B, 3, (1, .2, .55)); text(g['nama'], .046, (0, y-.0145, .636), mat('#1E3A8A'), B, depth=.001, bevel=0)
        # kerah
        ker = put if s.gaya != 'rahmat' else baju
        for sg in (1, -1):
            a = [s.torso(sg*t, z, o) for t, z, o in ((.05, 1.135, .012), (.75, 1.10, .02), (1.35, 1.20, .02), (.35, 1.215, .022))]
            hull([p+Vector((0, d, d*.5)) for p in a for d in (0, .014)], ker if s.gaya != 'dio' else mat('#1E3A8A', .62), B, .006)
            if s.gaya == 'dio': hull([p+Vector((0, d-.006, d*.5-.008)) for p in a for d in (0, .010)], put, B, .004)
        if g.get('dasi'):
            d = mat(g['dasi'], .45); Q = [(.034, 1.13), (.026, 1.09), (.03, 1.085), (.058, .80), (0, .73)]
            hull([(sg*w, s.torso(0, z, .012).y-e, z) for w, z in Q[:2] for sg in (1, -1) for e in (0, .025)], d, B, .008)
            vs = [];
            for j in range(13):
                z = 1.09-.35*j/12; w = .024+.036*min(1, j/9) if j < 10 else .06*(12-j)/3+.001
                vs += [Vector((x*w, s.torso(0, z, .010).y-.01*(1-x*x), z)) for x in (-1, -.5, 0, .5, 1)]
            mesh(vs, [(5*j+i, 5*j+i+1, 5*j+i+6, 5*j+i+5) for j in range(12) for i in range(4)], d, B, 180)
            hull([s.torso(sg, z, .004+e) for sg in (.55, .95) for z in (.95, 1.03) for e in (0, .006)], put, B, .004)
        if g.get('kancing'):
            s.patch(lambda z: (-.1, .1), .612, 1.13, mat('#187A4C', .62), .004, 4)
            for z in (.72, .84, .96, 1.07): ball(.014, s.torso(0, z, .008), mat('white', .3), B, 3, (1, .5, 1))
        if g.get('dasi') or g.get('kancing'):
            P = [s.torso(2*pi*i/n, .615, .005) for i in range(n)]
            mesh([p+Vector((0, 0, h)) for h in (-.025, .025) for p in P], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], mat('#2A1A12', .35), B, 60).modifiers.new('t', 'SOLIDIFY').thickness = .012
            box((.07, .02, .045), (0, s.torso(0, .615, .018).y, .592), mat('gold', .25, .9), B, .008)

    def tulis(s, t, size, x, z, m, o=.003):
        o_ = text(t, size, (0, 0, 0), m, None, (0, 0, 0), 0, 900, bevel=0); dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(o_.evaluated_get(dg)); bpy.data.objects.remove(o_)
        for v in me.vertices:
            zz = z+v.co.y; X = x+v.co.x; lo, hi = -1.5, 1.5
            for _ in range(24):
                mi = (lo+hi)/2
                if s.torso(mi, zz, o).x < X: lo = mi
                else: hi = mi
            v.co = s.torso(lo, zz, o)
        return link('tl', me, None, s.badan)

    # ---------------------------------------------------------------- kepala
    def bangun_kepala(s):
        g, H = s.g, s.kpl; n, k = 64, 40
        vs = [kepala(360*i/n, -90+180*j/k) for j in range(k+1) for i in range(n)]
        mesh(vs, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)], s.k, H, 180, 1e-5)
        for sg in (1, -1):
            ball(.085, kepala(sg*92, -6, .008), s.k, H, 4, (.45, .75, 1)); ball(.045, kepala(sg*86, -6, .035), mat('#D98E6B' if g['kulit'] != '#C0825A' else '#9A6040', .7), H, 3, (.35, .6, .9))
        ball(.042, kepala(0, -9, .012), s.k, H, 4, (.95, 1.0, .85))
        if s.gaya == 'dio': return s.rambut_klimis()
        ramb = mat(g['rambut'], .38, 0, .25)
        ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(max(0, min(1, (x-a)/(b-a))))
        def batas(az):                                  # elevasi garis rambut
            a = (az+180) % 360-180; A = abs(a)
            depan = 33+(10*S(math.radians(a*1.7+20)) if s.gaya == 'dio' else 4*Co(math.radians(a*2)))
            if s.gaya == 'dio': depan -= 15*max(0, 1-abs((a+22)/30-.0))*1.0; depan += 2.8*abs(S(math.radians(a*4.6+10)))
            samping = -4 if A < 84 else 8; belakang = -34
            e = depan+(samping-depan)*ss(50, 68, A); return e+(belakang-e)*ss(80, 122, A)
        N, K = 220, 44; vs = []
        for j in range(K+1):
            u = j/K
            for i in range(N):
                az = 360*i/N; e0 = batas(az); el = 90-(90-e0)*u; a = math.radians(az); ad = (az+180) % 360-180
                hv = .072 if s.gaya == 'dio' else .035
                t = hv*(1+(.55*math.exp(-((el-55)/26)**2)*max(0, Co(a+.35)) if s.gaya == 'dio' else 0))
                alur = (.010 if s.gaya == 'dio' else .004)*S(az*math.radians(13)+u*3.2+1.1*S(a*2))*ss(.12, .5, u)
                o = (t+alur)*(max(0, 1-u**7))**.5-.004*u**12
                p = kepala(az, el, o)
                if s.gaya == 'dio' and abs(ad) < 80: p.x -= .035*u*(1-u)*Co(a)
                vs.append(p)
        if g.get('peci'):                                # rambut pendek di bawah peci
            pass
        mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], ramb, H, 70, 1e-5)
        if g.get('peci'):
            P = [(.375, .225), (.390, .235), (.375, .34), (.345, .50), (.328, .52), (.0, .53)]; M = 64; vs = [Vector((r*1.0*S(2*pi*i/M), -r*1.06*Co(2*pi*i/M), z)) for r, z in P for i in range(M)]
            peci = mesh(vs, [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(len(P)-1) for i in range(M)], mat('#15151C', .85), H, 40, 1e-5); peci.scale = (1.13, 1.13, 1)
            vs = [Vector((r*1.13*S(2*pi*i/M), -r*1.2*Co(2*pi*i/M), z)) for r, z in ((.3935, .245), (.3875, .29)) for i in range(M)]
            mesh(vs, [(i, (i+1) % M, M+(i+1) % M, M+i) for i in range(M)], mat('gold', .35, .6), H, 60)

    def rambut_klimis(s):
        """belah samping disisir rapi: alur sisir mengikuti arah rambut dari garis belah, sisi tipis, mengilap pomade"""
        H = s.kpl; m = mat('#15100D', .24, 0, .55); ss = lambda a, b, x: (lambda u: u*u*(3-2*u))(cl_((x-a)/(b-a))); cl_ = lambda x: max(0, min(1, x)); BL = -27
        def batas(az):
            a = (az+180) % 360-180; A = abs(a)
            e = 40+3.5*Co(math.radians((a-6)*2.2))                                        # dahi rapi
            e += (17-e)*ss(43, 60, A); e += (-3-e)*ss(61, 72, A)                         # pelipis miring + cambang pendek
            e += (15-e)*ss(76, 88, A); return e+(-30-e)*ss(98, 128, A)                    # lekuk telinga, tengkuk
        BT = [batas(i/2) for i in range(720)]; BH = [sum(BT[(i+k) % 720]*math.exp(-(k/7)**2) for k in range(-18, 19))/sum(math.exp(-(k/7)**2) for k in range(-18, 19)) for i in range(720)]
        def batas(az): q = (az % 360)*2; i = int(q); f = q-i; return BH[i % 720]*(1-f)+BH[(i+1) % 720]*f      # garis rambut dihaluskan
        def sisir(az, el):
            a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e)
            return math.degrees(math.atan2(x, z+1e-6)), math.degrees(math.asin(max(-1, min(1, y))))
        rg = lambda x: 1-(1-abs(S(x)))**3                               # punggung lebar, lembah sempit
        def tebal(az, el, u):
            ph, yy = sisir(az, el); d = ph-BL; k = .50 if d > 0 else .30; psi = yy-k*abs(d); depan = 1-ss(-5, 30, yy)
            atas = 1-ss(38, 82, abs(ph-6))
            t = .015+.047*atas
            if d > 0: t += .040*depan*math.exp(-((d-26)/30)**2)*ss(0, 12, d)              # volume sisi yang disisir
            t -= (.030*math.exp(-(d/2.3)**2)+.010*math.exp(-(d/6)**2))*depan*atas          # garis belah
            r = math.radians; g1 = rg(r(psi*180/9.5+14*S(r(d*2.2)))); g2 = rg(r(psi*180/3.1+20*S(r(d*3))))
            am = ss(.03, .30, u)*(.30+.70*atas); return t+am*(.0125*(g1-1)+.0050*(g2-1)), d
        N, K = 540, 130; vs = []
        for j in range(K+1):
            u = (j/K)**.85
            for i in range(N):
                az = 360*i/N; el = 90-(90-batas(az))*u; t, d = tebal(az, el, u); vs.append(kepala(az, el, t*(max(0, 1-u**14))**.5-.005*u**20))
        mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
        R = random.Random(11)
        for i in range(34):                                                              # helai tipis di atas alur
            ps = -62+2.7*i+R.uniform(-.8, .8); P = []; d0 = R.uniform(3, 9); L = R.uniform(48, 80)
            for q in range(27):
                d = d0+L*q/26; yy = ps+.50*d; ph = BL+d; c = Co(math.radians(yy)); x, y, z = c*S(math.radians(ph)), S(math.radians(yy)), c*Co(math.radians(ph)); el = math.degrees(math.asin(z)); az = math.degrees(math.atan2(x, -y)); b = batas(az)
                if el < b+3: break
                P.append(kepala(az, el, tebal(az, el, (90-el)/(90-b))[0]+.0015))
            if len(P) > 8: selang(P, [.0052*S(pi*(.06+.94*q/(len(P)-1)))**.7+.0004 for q in range(len(P))], m, H, 3)

    # ---------------------------------------------------------------- wajah
    def wajah(s, mata='buka', mulut='senyum', alis=0, naik=0, lirik=(0, 0), kacamata=False, pipi=1, keringat=0):
        H, a = s.kpl, s.sementara; hit = mat('#17130F', .3, 0, .4); put = mat('#FFFFFF', .22, 0, .5); X = 21
        for sg in (1, -1):
            if kacamata: pass
            elif mata in ('buka', 'lebar', 'sipit'):
                rx, ry = {'buka': (10.2, 13), 'lebar': (12, 15.5), 'sipit': (10.6, 8.2)}[mata]
                a.append(tempel(oval(rx+1.1, ry+1.1), sg*X, 4, hit, H, .001, .004)); a.append(tempel(oval(rx, ry), sg*X, 4, put, H, .004, .012))
                pr = 5.2 if mata == 'lebar' else 6.6; lx, ly = lirik
                a.append(tempel(oval(pr, min(pr*1.18, ry-.6)), sg*X+lx-sg*1.2, 4+ly, hit, H, .0165, .003)); a.append(tempel(oval(2.0, 2.4, 20), sg*X+lx+1.4-sg*1.2, 7.0+ly if mata != 'sipit' else 5.6+ly, mat('#FFFFFF', .2, emit=.6), H, .0215, .001, 3))
            elif mata == 'senang': a.append(garis([(sg*X-9, 0), (sg*X-5, 6.5), (sg*X, 8.6), (sg*X+5, 6.5), (sg*X+9, 0)], .0135, hit, H))
            elif mata == 'rapat': a.append(garis([(sg*X-sg*8, 4), (sg*X+sg*7, 9.5)], .013, hit, H)); a.append(garis([(sg*X-sg*8, 4), (sg*X+sg*7, -1.5)], .013, hit, H))
            y = (23 if mata != 'lebar' else 27)+naik
            a.append(garis([(sg*(X-10), y-1.5-alis*5.5), (sg*(X-1), y+2-alis*.5), (sg*(X+10), y-1+alis*3.5)], .0155 if s.gaya != 'hendra' else .024, mat(s.g['rambut'], .5), H, .010, .45))
            if pipi: a.append(tempel(oval(6.8, 4.2), sg*36, -15, mat('#F28D80' if s.gaya != 'rahmat' else '#B8694C', .7), H, .0015))
        if kacamata:
            f = mat('#0A0C12', .06, 0, 1)
            for sg in (1, -1): a.append(tempel([(x*sg, y) for x, y in ((-14, 9), (-7, 10.5), (3, 10.8), (13, 10), (14.5, 5), (12, -6), (6, -11), (-3, -11.5), (-10, -7), (-13.5, 1))][::sg], sg*20, 4, f, H, .028, .012))
            a.append(garis([(-9, 10), (0, 10.8), (9, 10)], .013, f, H, .036, 1))
            for sg in (1, -1): a.append(garis([(sg*33, 10), (sg*50, 7), (sg*72, 3), (sg*88, 0)], .010, f, H, .034, 1)); a.append(tempel([(-1.6, 4), (1.0, 5.5), (3.6, -1), (1, -2)], sg*20-6*1, 6, mat('#FFFFFF', .2, emit=.5), H, .0415, .0, 2))
        merah, lidah, gelap = mat('#B3202B', .4), mat('#F0707A', .45), mat('#4A0E14', .5); Y = -29 if not s.g.get('kumis') else -33
        def buka(w, atas, bawah, gigi=1, lid=1):
            n = 24; tp = [(-w+2*w*i/n, atas*(1-(2*i/n-1)**2)) for i in range(n+1)]; bt = [(w-2*w*i/n, -bawah*(1-(abs(1-2*i/n))**2.4)**.7) for i in range(1, n)]
            c = lambda L, k=1: [(x*k, y+(0 if k == 1 else 0)) for x, y in L]
            out = [(x*1.06, y*1.05+(.7 if j <= n else -.7)) for j, (x, y) in enumerate(tp+bt)]
            sh = -bawah*.45; a.append(tempel([(x, y-sh) for x, y in out], 0, Y+sh, hit, H, .001, .002)); a.append(tempel([(x, y-sh) for x, y in tp+bt], 0, Y+sh, gelap, H, .0045))
            if lid: a.append(tempel(oval(w*.55, bawah*.30), 0, Y-bawah*.72, lidah, H, .006, .004))
            if gigi:
                q = [(x*.93, y-.3) for x, y in tp]+[(x*.90, -bawah*.30*(1-(abs(x)/w)**3)) for x, y in reversed(tp)]; ym = -bawah*.1; a.append(tempel([(x, y-ym) for x, y in q], 0, Y+ym, put, H, .0075, .002))
        if mulut == 'senyum': a.append(garis([(-11, Y+3), (-6, Y-1), (1, Y-2.2), (8, Y), (12.5, Y+4)], .011, hit, H))
        elif mulut == 'datar': a.append(garis([(-8, Y-1), (0, Y), (8, Y-1)], .011, hit, H))
        elif mulut == 'cemberut': a.append(garis([(-9, Y-4), (-4, Y), (4, Y), (9, Y-4)], .011, hit, H))
        elif mulut == 'gelombang': a.append(garis([(-11, Y-2), (-7, Y+1.5), (-3.5, Y-2), (0, Y+1.5), (3.5, Y-2), (7, Y+1.5), (11, Y-2)], .010, hit, H, .006, .8))
        elif mulut == 'tawa': buka(15, -3.2, 17)
        elif mulut == 'teriak': buka(12.5, 6, 18)
        elif mulut == 'o': buka(8.5, 9, 13, 0)
        if s.g.get('kumis'):
            for sg in (1, -1): a.append(tempel([(sg*x, y) for x, y in ((0, 1.6), (5, 3.4), (11, 2.2), (17, -2.6), (11, -2.4), (5, -2.4), (0, -1.8))][::sg], 0, -18.6, ramb_(s), H, .006, .02))
        if keringat:
            for az, el, r in ((-47, 27, .036), (49, 14, .030), (-60, 6, .024))[:keringat]:
                p = kepala(az, el, .03); m = mat('#8FDCFF', .08, 0, 1); a.append(ball(r, p, m, H)); a.append(cyl(r*.9, r*1.9, p+Vector((0, 0, r*.35)), m, H, 0, n=24, r2=.001))

    # ---------------------------------------------------------------- tangan
    def tangan(s, p, d, up, bentuk, sg):
        """p pergelangan, d arah lengan, up arah jempol"""
        d = Vector(d).normalized(); up = Vector(up); up = (up-d*up.dot(d)).normalized(); n = d.cross(up)
        E = empty(parent=s.badan); E.matrix_local = Matrix.Translation(p) @ Matrix((d, up, n)).transposed().to_4x4(); a = s.sementara; a.append(E); k = s.k
        add = lambda o: a.append(o)
        add(ball(.074, (.055, 0, 0), k, E, 4, (1.05, 1, .72)))
        if bentuk == 'buka':
            for i, (y, an, L) in enumerate(((.05, 20, .095), (.018, 5, .11), (-.018, -8, .105), (-.048, -24, .085))):
                q = Vector((.10, y, 0)); t = math.radians(an); add(kapsul(q, q+Vector((Co(t), S(t), 0))*L*.75, .0235, k, E, .021))
            add(kapsul((.04, .055, 0), (.085, .125, 0), .025, k, E, .023))
        else:
            for i, y in enumerate((.040, .013, -.014, -.040)): add(kapsul((.115, y, .012), (.075, y, .058), .0225, k, E, .021))
            if bentuk == 'jempol': add(kapsul((.05, .05, .01), (.052, .150, .0), .028, k, E, .026))
            elif bentuk == 'tunjuk': add(kapsul((.10, .040, .0), (.225, .045, 0), .0235, k, E, .021)); add(kapsul((.05, .045, .04), (.10, .03, .065), .025, k, E))
            else: add(kapsul((.045, .05, .03), (.10, .035, .066), .025, k, E))
        return E

    # ---------------------------------------------------------------- pose
    def pose(s, ki=(-.42, -.08, .66), ka=(.42, -.08, .66), siku_ki=(-1, .4, -.3), siku_ka=(1, .4, -.3), bentuk_ki='kepal', bentuk_ka='kepal', jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0),
             kaki_ki=(-.115, 0, 0), kaki_ka=(.115, 0, 0), arah_ki=(0, 0, -8), arah_ka=(0, 0, 8), lutut=(0, -1, 0), pinggul=(0, 0, 0), condong=(0, 0, 0), kepala_rot=(0, 0, 0), angkat=0, gepeng=1, **wj):
        for o in s.sementara:
            d = o.data; bpy.data.objects.remove(o)
            if d and d.users == 0: (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.curves).remove(d)
        s.sementara = []; g = s.g; a = s.sementara; rad = lambda r: [math.radians(x) for x in r]
        s.akar.location.z = angkat; s.badan.location = pinggul; s.badan.rotation_euler = rad(condong); s.badan.scale = (1/math.sqrt(gepeng), 1/math.sqrt(gepeng), gepeng); s.kpl.rotation_euler = rad(kepala_rot)
        s.wajah(**wj); baju, cel = mat(g['baju'], .62), mat(g['celana'], .8); pj = g['lengan'] == 'panjang'
        for sg, h, sk, bt, jp in ((-1, ki, siku_ki, bentuk_ki, jempol_ki), (1, ka, siku_ka, bentuk_ka, jempol_ka)):
            A = Vector((sg*.205, 0, 1.095)); e, b = sendi(A, h, .27, .27, sk); P = lentur(A, e, b); n = len(P)
            a.append(selang(P, [.056-.010*i/(n-1) for i in range(n)], s.k, s.badan))
            L = [0];
            for p, q in zip(P, P[1:]): L.append(L[-1]+(q-p).length)
            uj = L[-1]*(.94 if pj else .50); Q = [p for p, l in zip(P, L) if l < uj]; i = len(Q); Q.append(P[i-1].lerp(P[i], (uj-L[i-1])/(L[i]-L[i-1]))); m = len(Q)
            R = [(.088 if not pj else .084)+(.004 if not pj else -.018)*j/(m-1) for j in range(m)]; a.append(ball(R[0]*1.0, A, baju, s.badan)); a.append(selang(Q, R, baju, s.badan))
            def di(l): k = max(1, next((x for x, y in enumerate(L) if y >= l), n-1)); return P[k-1].lerp(P[k], (l-L[k-1])/(L[k]-L[k-1]))
            u = (Q[-1]-Q[-2]).normalized()
            if s.gaya == 'dio': a.append(selang([di(uj-.052), di(uj-.030)], [R[-1]+.004]*2, mat('white', .6), s.badan))
            if pj: a.append(selang([Q[-1]-u*.03, Q[-1]+u*.012], [R[-1]+.006]*2, mat('white', .55), s.badan))
            s.tangan(b, b-P[-3], jp, bt, sg)
        M = Matrix.Translation(Vector(pinggul)) @ s.badan.rotation_euler.to_matrix().to_4x4()
        for sg, f, ar in ((-1, kaki_ki, arah_ki), (1, kaki_ka, arah_ka)):
            A = M @ Vector((sg*.112, 0, .60)); F = Vector(f)+Vector((0, 0, .11)); e, b = sendi(A, F, .275, .275, lutut); P = lentur(A, e, b); n = len(P)
            a.append(selang(P, [.112-.018*i/(n-1) for i in range(n)], cel, s.akar)); u = (P[-1]-P[-2]).normalized(); a.append(selang([P[-1]-u*.045, P[-1]+u*.0], [.099]*2, cel, s.akar))
            E = empty(f, parent=s.akar); E.rotation_euler = rad(ar); a.append(E); sp = mat(g['sepatu'], .5)
            sl = lambda z0, z1, w, m, bv: hull([(w*Co(t)*(1 if S(t) < 0 else .92), -.055+(.165 if S(t) < 0 else .14)*S(t)*w/.085, z) for t in (2*pi*i/28 for i in range(28)) for z in (z0, z1)], m, E, bv)
            a.append(sl(0, .032, .092, mat(g['sol'], .6), .008)); a.append(sl(.030, .052, .089, mat('white' if s.gaya == 'dio' else g['sol'], .5), .006))
            a.append(ball(.086, (0, -.095, .058), sp, E, 4, (.97, 1.18, .82))); a.append(ball(.086, (0, .01, .075), sp, E, 4, (.95, 1.0, 1.05)))
            if s.gaya == 'dio':
                a.append(ball(.05, (0, -.172, .062), mat('white', .5), E, 4, (1.25, .62, .8)))
                for j in range(3): a.append(tube([(-.045, -.088+j*.03, .118+j*.011), (0, -.095+j*.03, .137+j*.012), (.045, -.088+j*.03, .118+j*.011)], .0075, mat('white', .5), E))
                for q in (1, -1):
                    for j in range(2): a.append(tube([(q*.083, -.055+j*.035, .055), (q*.084, -.035+j*.035, .085), (q*.074, -.012+j*.035, .118)], .008, mat('white', .5), E))
        return s

def ramb_(s): return mat(s.g['rambut'], .5)

def cahaya(kiri='#FFF1DC', tepi='#CFE4FF', kuat=1, t=(0, 0, 1), jarak=6):
    """softbox utama + cahaya tepi supaya tokoh terpisah dari latar"""
    for nm, p, e, sz, c in (('utama', (-4, -5, 5), 260, 3.5, kiri), ('tepi', (4.5, 3.5, 5), 420, 2.5, tepi), ('isi', (1.5, -8, 2.5), 130, 4, kiri)):
        l = bpy.data.lights.new(nm, 'AREA'); l.energy = e*kuat*(jarak/6)**2; l.size = sz*jarak/6; l.color = lin(c); o = bpy.data.objects.new(nm, l); bpy.context.scene.collection.objects.link(o)
        o.location = Vector(t)+Vector(p)*jarak/6; o.rotation_euler = (Vector(t)-o.location).to_track_quat('-Z', 'Y').to_euler()
