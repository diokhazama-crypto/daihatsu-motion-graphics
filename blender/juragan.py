"""Bapak juragan bersandal jepit: rambut dan kumis putih, kemeja kotak-kotak lusuh, handuk di leher, celana digulung, sandal jepit.
  from juragan import Juragan;  B = Juragan(loc, rot, skala);  B.pose(mulut='senyum', ...)      # skala sama dengan Dio
Turunan spv.Spv (wajah tua), semua bagian pakaian diganti.
python juragan.py <folder> <badan,wajah> [skala] [sampel]"""
import spv, dio, tokoh, contextlib; from spv import *
KOTAK, CEL = '#9C4A38', '#6E6250'
JURAGAN = dict(SPV, kulit='#C08258', baju=KOTAK, celana=CEL, rambut='#D8D5CF', lengan='pendek', nama='JURAGAN', uj=.56, lis='#7E3527', manset='#7E3527', kelopak='#A96E48', garis_mata='#7A4128')
UBAN = '#CFCBC4'
kain_dio, rambut_spv = dio.kain, spv.rambut_

def kain_(col, *a, **k):
    """kain biasa; warna KOTAK diberi motif kotak-kotak"""
    m = kain_dio(col, *a, **k)
    if col == KOTAK and 'kotak' not in m:
        m['kotak'] = 1; t = m.node_tree; L = t.links.new; N = t.nodes.new; g = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); L(g.outputs['Object'], sp.inputs[0]); warna = None
        ax = N('ShaderNodeMath'); ax.operation = 'ADD'; L(sp.outputs[0], ax.inputs[0]); L(sp.outputs[1], ax.inputs[1])
        for sumber, k_, amb, w, fak in ((ax.outputs[0], 52, .25, '#E9D9BC', .62), (sp.outputs[2], 52, .25, '#E9D9BC', .62), (ax.outputs[0], 52, .93, '#22304A', .75), (sp.outputs[2], 52, .93, '#22304A', .75)):
            q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = k_; L(sumber, q.inputs[0]); s = N('ShaderNodeMath'); s.operation = 'SINE'; L(q.outputs[0], s.inputs[0]); c = N('ShaderNodeMath'); c.operation = 'GREATER_THAN' if amb > .5 else 'LESS_THAN'; c.inputs[1].default_value = amb if amb > .5 else -amb-.2; L(s.outputs[0], c.inputs[0])
            f = N('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.inputs[1].default_value = fak; L(c.outputs[0], f.inputs[0]); x = N('ShaderNodeMixRGB'); L(f.outputs[0], x.inputs[0]); x.inputs[2].default_value = (*lin(w), 1)
            if warna: L(warna, x.inputs[1])
            else: x.inputs[1].default_value = (*lin(KOTAK), 1)
            warna = x.outputs[0]
        L(warna, t.nodes['Principled BSDF'].inputs['Base Color'])
    return m

def kepala_jrg(s):
    spv.rambut_ = lambda q: rambut_spv(q, uban=False, hitam=UBAN, kilap=(.6, 0, .05))
    try: spv.kepala_spv(s)
    finally: spv.rambut_ = rambut_spv
    lk = mat('#9A6340', .7)
    for sg in (1, -1): garis([(sg*32, -2), (sg*38, -4), (sg*43, -4.5)], .0045, lk, s.kpl, -.0012, .15)

def alis_(s, sg, y, miring, X=20.5):
    """alis putih lebat, ramah"""
    y -= 1.6; m = mat('#E4E1DB', .75); c, n = Co(math.radians(miring*26-6)), S(math.radians(miring*26-6)); P = [(-13, -2.2), (-12, 2.4), (-2, 4.0), (7, 3.0), (14.6, -2.4), (6, -1.2), (-2, -1.2), (-10, -2.8)]
    rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n); Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 5)][:-1]; s.sementara.append(tempel([rot(x, z) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .020, 5))
    for i in range(13): x = -12+1.8*i; s.sementara.append(garis([(sg*X+u, y+v) for u, v in (rot(x, -2.0), rot(x+1.4, .8), rot(x+3.4, 3.2-max(0, x-3)*.42))], .0060, m, s.kpl, .017, .15))

def baju_(s):
    """kemeja kotak terbuka di dada, singlet putih, handuk di leher"""
    B = s.badan; bj = kain_(KOTAK); pt = kain_dio('#F1EEE6', .8); cyl(.088, .20, (0, .004, 1.18), s.k, B, 0, n=40); s.patch(lambda z: (-1.0, 1.0), 1.150, 1.214, s.k, .006)
    buka = lambda z: .02+.46*ss(.93, 1.15, z); s.patch(lambda z: (-buka(z), buka(z)), .93, 1.150, pt, .005, 14)
    for sg in (1, -1): P = [s.torso(sg*buka(z), z, .007) for z in (.90+.27*i/20 for i in range(21))]; selang(P, [.0075]*21, bj, B, 3)
    selang([s.torso(-1+2*i/20, 1.150-.028*Co(pi*(i-10)/20), .008) for i in range(21)], [.0060]*21, pt, B, 3)
    n = 48; A = [.62+(2*pi-1.24)*i/n for i in range(n+1)]; atas = lambda a: Vector((.118*S(a), -.114*Co(a)+.004, 1.250)); bawah = lambda a: s.torso(a, 1.150, .030); k = 8            # kerah
    vs = [atas(a).lerp(bawah(a), j/k)+(atas(a)-Vector((0, .004, 1.250))).normalized()*.022*S(pi*j/k) for j in range(k+1) for a in A]; o = mesh(vs, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], bj, B, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .008
    for z in (.68, .76, .84): ball(.0125, s.torso(0, z, .006), mat('#EDE3CF', .3, 0, .4), B, 3, (1, .5, 1))
    selang([s.torso(.03, .612+.30*i/20, .004) for i in range(21)], [.0025]*21, mat('#6E2C20', .8), B, 2)
    # saku berisi rokok-rokokan: pulpen dan kertas kecil
    s.patch(lambda z: (.46, .92), .86, .965, bj, .010, 8, 6); q = s.torso(.62, .98, .014); box((.060, .008, .075), q-Vector((0, 0, .03)), mat('#F6F1E2', .7), B, .001, (0, 6, 20))
    # handuk
    hd = kain_dio('#F3F1EC', .95, 160, .5); gr = mat('#2C6FB5', .8); W = .052
    P = [(0, .150, 1.205), (.075, .128, 1.225), (.130, .060, 1.240), (.150, -.020, 1.228)]
    for sg in (1, -1):
        Z = [1.150, 1.08, 1.00, .92, .85, .80] if sg > 0 else [1.150, 1.08, 1.01, .95, .90]; Q = catmull([Vector((sg*x, y, z)) for x, y, z in P]+[s.torso(sg*a, z, .020) for a, z in zip((.98, .86, .78, .74, .72, .72), Z)], 8); m = len(Q); V = []
        for i, q in enumerate(Q):
            T = (Q[min(m-1, i+1)]-Q[max(0, i-1)]).normalized(); o = Vector((q.x*.8, q.y, max(0, q.z-1.06)*2.4)).normalized(); o = (o-T*o.dot(T)).normalized(); b = T.cross(o); V += [q+b*W*x+o*(.010*Co(x*2.6+i*.12)+.004) for x in (-1, -.6, -.2, .2, .6, 1)]
        f = [(6*i+j, 6*i+j+1, 6*i+j+7, 6*i+j+6) for i in range(m-1) for j in range(5)]; o = mesh(V, f, hd, B, 180); o.data.materials.append(gr); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .014
        for p in o.data.polygons:
            i = min(p.vertices)//6
            if i in (m-9, m-8, m-5): p.material_index = 1
    cel = dio.kain(CEL, .8, 500, .12); N = 72; f = lambda rx, ry, z, a: Vector((rx*math.copysign(abs(S(a))**.84, S(a)), -ry*math.copysign(abs(Co(a))**.84, Co(a)), z))
    R = [(.232, .172, .622), (.236, .175, .59), (.240, .172, .54), (.232, .150, .49), (.19, .11, .455), (.10, .05, .44)]; mesh([f(*r, 2*pi*i/N) for r in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], cel, B, 180)

def sandal_(s, E):
    """kaki telanjang dan sandal jepit putih bertali biru"""
    add = s.sementara.append; k = s.k; bt = mat('#1F63C9', .35, 0, .3); pt = mat('#F5F3EC', .6); n = 48
    lb = lambda t: (.070+.022*ss(.35, .75, t))*max(0, 1-abs(2*t-1)**3.4)**(1/2.6); y0, y1 = .118, -.285; R = [(lb(i/n), y0+(y1-y0)*i/n) for i in range(n+1)]; L = R+[(-w, y) for w, y in reversed(R)]; m = len(L)
    for z0, z1, c in ((0, .018, bt), (.017, .034, pt)): add(mesh([Vector((x, y, z)) for z in (z0, z1) for x, y in L], [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)]+[tuple(range(m)), tuple(m+i for i in range(m))], c, E, 40))
    add(ball(.066, (0, .045, .074), k, E, 4, (.92, 1.0, .95))); add(selang(catmull([(0, .05, .085), (0, -.03, .088), (0, -.11, .068), (0, -.185, .054)], 6), [.056]*7+[.058]*6+[.050]*6, k, E, 8)); add(ball(.062, (0, -.165, .056), k, E, 4, (1.20, .9, .46)))
    for i, (x, r) in enumerate(((-.056, .021), (-.029, .019), (-.004, .018), (.020, .017), (.041, .016))): add(kapsul((x*.92, -.19, .052), (x, -.236+.010*i, .049), r, k, E, r*.95)); add(ball(r*.55, (x, -.246+.010*i, .060), mat('#EBC3A0', .35, 0, .3), E, 2, (.9, .8, .5)))
    for sg in (1, -1): add(selang(catmull([(-.040, -.200, .052), (-.034, -.178, .088), (sg*.040-.010, -.110, .104), (sg*.080, -.035, .060), (sg*.078, -.010, .030)], 6), [.0105]*25, bt, E, 4))

@contextlib.contextmanager
def jadi_juragan():
    ganti = dict(bentuk_kepala=spv.kepala_, BADAN=spv.BADAN_, lipatan=spv.lipatan_, baju=baju_, kepala_dio=kepala_jrg, alis=alis_, sepatu=sandal_, kain=kain_, jam=lambda s, E: None); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = JURAGAN
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Juragan(Spv):
    jadi = staticmethod(jadi_juragan); perut = .070; kumis = False
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1): super().__init__(loc, rot, skala*.985/spv.TINGGI)
    def wajah(s, mulut='senyum', **k):
        super().wajah(mulut=mulut, **k); n = len(s.sementara); spv.kumis_(s); ub = mat('#E4E1DB', .75)
        for o in s.sementara[n:]: o.data.materials.clear(); o.data.materials.append(ub)
    def pose(s, **k):
        super().pose(**k); s.gulung(); return s
    def gulung(s, u=.60):
        """celana digulung: betis telanjang"""
        cel = kain_dio(CEL, .8, 500, .12); kaki = []
        for o in list(s.sementara):
            if o.parent != s.akar or not o.data: continue
            sp = o.data.splines[0].points if o.type == 'CURVE' else ()
            if len(sp) == 60: kaki.append(([Vector(p.co[:3]) for p in sp], [p.radius for p in sp]))
            s.sementara.remove(o); bpy.data.objects.remove(o)
        for P, R in kaki:
            a = s.sementara; j = round(60*u); a.append(selang(P[20:], [.066-.018*i/39+.010*S(pi*min(1, i/26)) for i in range(40)], s.k, s.akar, 8)); a.append(selang(P[:j], [r*1.05 for r in R[:j]], cel, s.akar, 10)); T = (P[j-1]-P[j-2]).normalized(); a.append(selang([P[j-1]-T*.040, P[j-1]-T*.030, P[j-1]+T*.012, P[j-1]+T*.022], [R[j]*1.10, R[j]*1.19, R[j]*1.19, R[j]*1.08], kain_dio('#7E715C', .85), s.akar, 10))

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); stage('#D9DCE1', power=1.35, fill=.5); B = Juragan(rot=8 if n == 'badan' else 0); B.pose(mata='buka'); camera((0, 0, 1.14), 9, 0, 4, 119) if n == 'badan' else camera((0, 0, 1.80), 8, 0, 2, 225); render(os.path.abspath(f'{A[0]}/juragan_{n}.png'), round(800*k), round((1200 if n == 'badan' else 800)*k), spp)
