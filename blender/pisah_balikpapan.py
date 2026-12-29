"""Video perpisahan, bagian Balikpapan (dtk 0-9, frame 0..269, 30 fps): pagi keemasan di depan dealer.
  python pisah_balikpapan.py <folder> <awal> <akhir> [skala] [sampel]     # awal..akhir ikut dirender; skala 1 = 1080x1920, 0.5 = 540x960; berkas yang sudah ada dilewati
  from pisah_balikpapan import bingkai, simpan;  bingkai(f)               # f = nomor frame video; set dibangun sekali per adegan
Adegan 1 (f 0-119): helikopter menapak di halaman, umbul-umbul tertiup.  Adegan 2 (f 120-269): Pak Muhajir menoleh, staf melambai, ia naik, helikopter terangkat.
Butuh: dealer_balikpapan, muhajir, haris, ilham, iqbal, aron. Kalau helikopter.py belum ada, dipakai Heli pengganti di berkas ini (pasang yang asli lewat fungsi heli_())."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subprocess, time
from gerak_umum import *
import dio, numpy as np, dealer_balikpapan as DB, ilham
from dealer_balikpapan import muka, bidik, ke, mutu, GRADE, SET
from muhajir import Muhajir, POSE; from haris import Haris; from ilham import Ilham; from iqbal import Iqbal; from aron import Aron
FPS, AWAL, GANTI, AKHIR = 30, 0, 120, 270
HX, HY = -1.0, .15                                     # tempat menapak (satuan adegan); moncong ke kanan (+X), pintu di sisi kamera
PX = .10                                               # tengah pintu dari pusat helikopter
LANTAI, UNDAK = .95, .48                               # tinggi lantai kabin dan pijakan
D = {}
mul = lambda a, b, u: a+(b-a)*u
hal = lambda t, a, d: io(seg(t, a, d))

# ================================================================ helikopter pengganti
def kaca_(nama='kaca_heli', warna='#1B2C3E', a=.34):
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; N = t.nodes.new; o = t.nodes['Material Output']; x = N('ShaderNodeMixShader'); T = N('ShaderNodeBsdfTransparent'); T.inputs[0].default_value = (*lin('#9FB6C8'), 1); g = N('ShaderNodeBsdfPrincipled'); g.inputs['Base Color'].default_value = (*lin(warna), 1); g.inputs['Roughness'].default_value = .04
    x.inputs[0].default_value = a; t.links.new(T.outputs[0], x.inputs[1]); t.links.new(g.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0]); return m
def cat_():
    m = bpy.data.materials.new('cat_heli'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .22; b.inputs['Coat Weight'].default_value = .5
    c = t.nodes.new('ShaderNodeTexCoord'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); v = t.nodes.new('ShaderNodeMath'); v.operation = 'DIVIDE'; v.inputs[1].default_value = 5; t.links.new(c.outputs['Object'], s.inputs[0]); t.links.new(s.outputs[2], v.inputs[0]); t.links.new(v.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Base Color'])
    e = r.color_ramp; e.interpolation = 'CONSTANT'; e.elements[0].color = (*lin('#22252B'), 1); e.elements[1].position = 1.12/5; e.elements[1].color = (*lin('#D50F1C'), 1)
    for p, w in ((1.52/5, '#F6F6F4'), (1.62/5, '#D50F1C'), (1.70/5, '#F6F6F4')): e.elements.new(p).color = (*lin(w), 1)
    return m
def mulus(x, y, X):
    """interpolasi kubik monoton (tanpa scipy)"""
    h = np.diff(x); d = np.diff(y)/h; m = np.zeros(len(x)); m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(x)-1):
        if d[i-1]*d[i] > 0: a, b = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (a+b)/(a/d[i-1]+b/d[i])
    i = np.clip(np.searchsorted(x, X)-1, 0, len(h)-1); u = (X-x[i])/h[i]; return (1+2*u)*(1-u)**2*y[i]+u*(1-u)**2*h[i]*m[i]+u*u*(3-2*u)*y[i+1]+u*u*(u-1)*h[i]*m[i+1]
class Heli:
    """atur(z, miring (derajat), baling (putaran), pintu 0 tertutup .. 1 terbuka)"""
    def __init__(s, loc):
        s.G = empty(loc); s.dasar = Vector(loc); G = s.G; cat, kc = cat_(), kaca_(); hit, abu, baja = mat('#15171B', .45), mat('#5B6068', .4, .6), mat('#C9CDD2', .25, .9)
        ST = [(-3.05, .20, .24, 3.05), (-2.6, .72, .72, 2.92), (-2.0, 1.16, 1.18, 2.72), (-1.2, 1.48, 1.60, 2.52), (-.2, 1.60, 1.78, 2.45), (.9, 1.58, 1.74, 2.42), (1.8, 1.40, 1.52, 2.30), (2.5, 1.10, 1.16, 2.12), (3.0, .74, .76, 1.96), (3.28, .36, .38, 1.86), (3.36, .06, .06, 1.84)]
        xs = np.array([q[0] for q in ST]); X = np.concatenate([np.linspace(-3.05, 2.6, 46), np.linspace(2.68, 3.36, 16)])
        W, H, Z = (mulus(xs, np.array([q[i] for q in ST]), X) for i in (1, 2, 3)); n = 72
        def kulit(k):
            V = []; pw = lambda c: math.copysign(abs(c)**.80, c)
            for x, w, h, z in zip(X, W, H, Z): V += [(x*(1 if k == 1 else .985), w*k*pw(Co(2*pi*i/n)), z+h*k*pw(S(2*pi*i/n))) for i in range(n)]
            m = len(X); return V, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[tuple(range(n)), tuple(range((m-1)*n, m*n))[::-1]]
        def kotak_(x0, x1, y0, y1, z0, z1, r=.22):
            o = box((x1-x0, y1-y0, z1-z0), ((x0+x1)/2, (y0+y1)/2, z0), hit, None, r); return o
        def potong(o, P, cara):
            for p in P:
                q = o.modifiers.new('b', 'BOOLEAN'); q.operation = cara; q.object = p; q.solver = 'EXACT'
            bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; [bpy.data.objects.remove(p) for p in P]; return o
        a0, a1 = PX-.98, PX+.98; luar = mesh(*kulit(1), cat, None); dalam_ = mesh(*kulit(.955), mat('#D8D3CA', .7), None)
        LUB = lambda: [kotak_(a0, a1, -2.4, -.6, LANTAI, 3.92, .20), kotak_(-1.75, a0-.16, -2.4, 2.4, 2.35, 3.55, .16), kotak_(PX-.98, PX+.98, .6, 2.4, 2.25, 3.62, .2), kotak_(1.42, 4, -2.4, 2.4, 2.02, 3.62, .25)]
        badan = potong(luar, [dalam_]+LUB(), 'DIFFERENCE'); badan.parent = G
        gl = potong(mesh(*kulit(.985), kc, None), [mesh(*kulit(.965), kc, None)], 'DIFFERENCE'); A = [kotak_(-1.75, a0-.16, -2.4, 2.4, 2.35, 3.55, .16), kotak_(PX-.98, PX+.98, .6, 2.4, 2.25, 3.62, .2), kotak_(1.42, 4, -2.4, 2.4, 2.02, 3.62, .25)]
        for p in A:
            g = bpy.data.objects.new('kc', gl.data.copy()); bpy.context.scene.collection.objects.link(g); potong(g, [p], 'INTERSECT').parent = G
        bpy.data.objects.remove(gl)
        # pintu geser: potongan kulit yang sama, berjendela
        P = potong(mesh(*kulit(1.012), cat, None), [mesh(*kulit(.985), cat, None)], 'DIFFERENCE'); potong(P, [kotak_(a0+.02, a1-.02, -2.4, -.6, LANTAI+.02, 3.90, .20)], 'INTERSECT'); potong(P, [kotak_(a0+.26, a1-.26, -2.4, -.6, 2.15, 3.62, .16)], 'DIFFERENCE')
        K_ = potong(mesh(*kulit(1.004), kc, None), [mesh(*kulit(.992), kc, None)], 'DIFFERENCE'); potong(K_, [kotak_(a0+.2, a1-.2, -2.4, -.6, 2.09, 3.68, .16)], 'INTERSECT'); s.pintu = empty(parent=G); P.parent = K_.parent = s.pintu; box((.30, .05, .07), (a1-.34, -1.63, 1.95), baja, s.pintu, .02)
        # lantai kabin, jok, ekor, rangka pendarat, baling
        box((3.6, 2.5, .06), (-.1, 0, LANTAI-.07), hit, G, .02); box((.9, 2.0, .42), (-1.15, .1, LANTAI), mat('#A5161D', .6), G, .12); box((.25, 2.0, 1.2), (-1.55, .1, LANTAI+.3), mat('#A5161D', .6), G, .10)
        selang([Vector((x, 0, z)) for x, z in ((-2.55, 3.02), (-3.6, 3.14), (-5.0, 3.32), (-6.3, 3.50))], [.62, .42, .30, .22], cat, G, 28)
        sirip = lambda Q, y: bev(mesh([(x, sy*y, z) for sy in (-1, 1) for x, z in Q], [tuple(range(len(Q))), tuple(range(2*len(Q)-1, len(Q)-1, -1))]+[(i, (i+1) % len(Q), len(Q)+(i+1) % len(Q), len(Q)+i) for i in range(len(Q))], mat('#D50F1C', .25, 0, .5), G), .03)
        sirip([(-5.75, 3.4), (-6.45, 4.85), (-6.95, 4.85), (-6.55, 3.35)], .06); sirip([(-5.9, 3.45), (-6.35, 2.75), (-6.6, 2.75), (-6.45, 3.45)], .05); box((.55, 2.0, .06), (-5.2, 0, 3.32), mat('#D50F1C', .25, 0, .5), G, .02)
        for y in (-1.18, 1.18):
            selang(catmull([Vector(p) for p in ((-2.0, y, .075), (0, y, .075), (1.9, y, .075), (2.35, y, .16), (2.55, y, .36))], 6), [.075]*25, abu, G, 14); [selang([Vector((x, y, .08)), Vector((x, y*.80, .95))], [.06, .07], abu, G, 12) for x in (-1.25, 1.35)]
        box((1.5, .40, .07), (PX, -1.42, UNDAK-.07), abu, G, .025); [selang([Vector((PX+q, -1.20, .08)), Vector((PX+q, -1.35, UNDAK-.05))], [.035, .035], abu, G, 10) for q in (-.6, .6)]
        box((1.9, 1.0, .52), (-.35, 0, 4.06), cat, G, .22); selang([Vector((-.1, 0, 4.3)), Vector((-.1, 0, 5.05))], [.11, .09], abu, G, 16)
        s.rotor = empty((-.1, 0, 5.02), parent=G); ball(.20, (0, 0, 0), abu, s.rotor, 4, (1, 1, .6))
        for i in range(4): e = empty(parent=s.rotor); e.rotation_euler[2] = pi/2*i; box((4.7, .27, .045), (2.5, 0, 0), hit, e, .015, (5, 0, 0)); box((.34, .28, .05), (4.66, 0, 0), mat('#E9B51D', .4), e, .015, (5, 0, 0))
        ca = bpy.data.materials.new('cakram'); ca.use_nodes = True; q = ca.node_tree; tr = q.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.86, .87, .89, 1); q.links.new(tr.outputs[0], q.nodes['Material Output'].inputs[0]); c_ = mesh([(4.82*Co(2*pi*i/96), 4.82*S(2*pi*i/96), .03) for i in range(96)], [tuple(range(96))], ca, s.rotor); c_.visible_shadow = False      # sapuan baling
        s.ekor = empty((-6.45, -.20, 3.95), parent=G); [box((1.5, .035, .13), (0, 0, -.065), hit, s.ekor, .01, (0, 90*i, 0)) for i in range(2)]; ball(.08, (0, 0, 0), abu, s.ekor, 3)
    def atur(s, z=0, miring=(0, 0, 0), baling=0, pintu=1, geser=(0, 0)):
        s.G.location = s.dasar+Vector((*geser, z)); s.G.rotation_euler = [math.radians(a) for a in miring]; s.rotor.rotation_euler[2] = 2*pi*baling; s.ekor.rotation_euler[1] = 2*pi*baling*2.3; s.pintu.location = (-1.86*pintu, -.06*min(1, pintu*6), 0); bpy.context.view_layer.update()
def heli_(): return Heli((HX, HY, 0))                  # ganti di sini bila helikopter.py sudah jadi

# ================================================================ angin
def siap_angin():
    """umbul-umbul dan bendera: titik kain di mesh halaman, digeser menurut jarak dari tiang"""
    o = next(o for o in SET['grup']['halaman'] if o.name.startswith('halaman')); me = o.data; i0 = [i for i, m in enumerate(me.materials) if m == DB.bahan('spanduk')][0]
    v = np.unique([k for p in me.polygons if p.material_index == i0 for k in p.vertices]); C = np.empty(len(me.vertices)*3, 'f'); me.vertices.foreach_get('co', C); C = C.reshape(-1, 3); T = np.array((-37.6, -36.0, -34.4, -31.5, -28.2, -24.9, -21.6, -18.3, -15.0, -11.7, 15.2, 18.3, 21.4, 24.5, 27.6, 30.7)); x = C[v, 0]; j = np.searchsorted(T, x+.001)-1; D['angin'] = (me, v, C, np.clip(x-T[j]-.04, 0, 3), T[j])
def angin(t, kuat=1):
    me, v, C, u, p = D['angin']; Q = C.copy(); z = C[v, 2]; g = np.minimum(u/.86, 1.6)
    Q[v, 1] += kuat*g*(.15*np.sin(9.5*t-4.6*u+1.1*z+p)+.06*np.sin(15.7*t-7*u+2.3*z+2*p)); Q[v, 0] -= kuat*.05*g*(1+np.sin(9.5*t+p)); Q[v, 2] += kuat*.03*g*np.sin(8*t+p); me.vertices.foreach_set('co', Q.ravel()); me.update()
def siap_daun(n=26):
    R = random.Random(5); D['daun'] = []
    for i in range(n):
        o = mesh([(-.10, 0, 0), (0, -.045, .012), (.12, 0, 0), (0, .045, .012)], [(0, 1, 2, 3)], mat(R.choice(('#5E9A2E', '#8DB33A', '#D9A62A', '#C9772A')), .6)); D['daun'].append((o, R.uniform(0, 2*pi), R.uniform(0, 1), R.uniform(2.2, 3.4), R.uniform(1.0, 1.7), R.uniform(.05, .55), R.random()*6))
def daun(t, kuat=1):
    """daun kering terdorong angin baling, menjauh dari helikopter"""
    for o, a, f, r0, v, h, p in D['daun']:
        q = (t/2.6+f) % 1; r = r0+(1-(1-q)**1.7)*5.2*v*kuat; o.location = (HX+r*Co(a), HY-1+r*S(a)*.75, .05+h*S(pi*q)*(1+.4*S(7*t+p))); o.rotation_euler = (5*t+p, 3.7*t+p, a+2*t); o.scale = (min(1, 6*q, 6*(1-q)),)*3; o.hide_render = o.location.y > 4.5 or o.location.y < -6.6

# ================================================================ tokoh
STAF = ((Iqbal, 4.60, -1.20, -40), (Haris, 5.80, -1.00, -34), (Aron, 7.00, -.80, -38), (Ilham, 8.15, -.60, -42))
def siap_tokoh():
    ilham.ransel = lambda s: None; D['staf'] = [(K((x, y, 0), r, 1.5, **(dict(tas=False) if K is Iqbal else {})), x, y, r, i) for i, (K, x, y, r) in enumerate(STAF)]; D['M'] = Muhajir((0, 0, 0), 0, 1.5)
def staf(t, lambai):
    """lambai(i) = 0..1; tiap orang punya irama sendiri"""
    for T, x, y, r, i in D['staf']:
        j = lambai(i, t); k = dict(DASAR, mata='buka'); hidup(k, t, 1.7*i); w = S(2*pi*(1.55+.12*i)*t+1.3*i); k['ka'] = tuple(mul(a, b, j) for a, b in zip(k['ka'], (.56+.085*w, -.16, 1.47+.03*i-.02*abs(w)))); k['siku_ka'] = (1, mul(.25, .1, j), mul(.1, -.6, j)); k['jempol_ka'] = tuple(mul(a, b, j) for a, b in zip((0, -1, 0), (-1, -.05, .1)))
        tambah(k, condong=(0, 0, 2.5*w*j), kepala_rot=(-6-6*D.get('naik', 0), 0, 3*w*j)); k['bentuk_ka'] = 'buka' if j > .25 else 'kepal'; k['kelopak'] = kedip(t, .8+.37*i, 2.9+.41*i, 4.6-.3*i); q = dict(brosur=False) if isinstance(T, Haris) else {}
        pose_(T, mulut='senyum', **q, **k)
def pose_(T, **k): dio.KELOPAK[0] = k.pop('kelopak', 1); T.pose(**k); dio.KELOPAK[0] = 1
def dunia(M, w): r = M.G.rotation_euler[2]; d = Vector(w)-M.G.location; return ((d.x*Co(r)+d.y*S(r))/1.5, (-d.x*S(r)+d.y*Co(r))/1.5, d.z/1.5)
def sudut(a, b, u): return a+(b-a)*u

# ================================================================ adegan
def bangun(n):
    reset(); D.clear(); muka('pagi', heli='halaman'); siap_angin(); siap_daun(); siap_tokoh(); D['H'] = heli_(); D['adegan'] = n; mutu()
def adegan1(t):
    """0-4 dtk: menapak lembut, kamera mendekat sangat pelan"""
    H, M = D['H'], D['M']; z = .85*(1-hal(t, -.55, 1.75)); g = 1-hal(t, .6, .9); H.atur(z, (1.2*g*S(3.1*t), 1.6*g*Co(2.6*t), 0), 3.4*t, 1-hal(1.6-t, 0, .8) if t < 1.6 else 1)
    angin(t, 1.15); daun(t); staf(t, lambda i, t: .0); k = dict(kepala_rot=(-3+1.5*S(1.1*t), 0, 4*S(.7*t)), kelopak=kedip(t, 1.1, 3.1), pinggul=(0, 0, .006*S(3.8*t))); M.G.location = (3.10, -2.95, 0); M.G.rotation_euler[2] = math.radians(-62); pose_(M, **{**POSE['punggung'], **k})
    u = t/4; bidik((mul(4.2, 3.7, u), mul(-2.2, -1.2, u), mul(2.7, 2.6, u)), (-7.6, 23, mul(7.6, 7.3, u)), 24.5)
def adegan2(t):
    """0-5 dtk: menoleh ke dealer (0-1.35), jalan (1.35-2.45), naik (2.45-3.35), berbalik dan melambai dari pintu (3.2-5), terangkat (3.85-5)"""
    H, M = D['H'], D['M']; n = max(0, t-3.85); z = 1.55*n*n*(1 if n < .9 else 1); D['naik'] = min(1, n); H.atur(z, (0, 2.2*hal(t, 3.8, .7), 0), 3.4*t, 1); angin(t+4, 1.2); daun(t+4, 1.1); staf(t, lambda i, t: hal(t, -.25+.14*i, .4))
    X0, Y0_ = 3.10, -2.95; XP, YP = HX+PX, HY-2.55; k = dict(DASAR, mata='buka'); hidup(k, t, 0, .8); k['kelopak'] = kedip(t, 1.25, 3.0, 4.4); G = M.G
    if t < 2.45:
        a0 = mul(-90, -132, hal(t, -.35, .75)); a0 = mul(a0, -83, hal(t, .98, .45)); berjalan(M, k, t, ((X0, Y0_), (XP, YP)), 1.32, 1.12, a0, -180, .42); lihat = hal(t, -.2, .6)*(1-hal(t, .95, .45)); tambah(k, kepala_rot=(-13*lihat, 0, -16*lihat))
        l = lihat*hal(t, .05, .4); k['ka'] = tuple(mul(a, b, l) for a, b in zip(k['ka'], (.50+.05*S(9*t), -.18, 1.42))); k['bentuk_ka'] = 'buka' if l > .25 else 'kepal'; k['siku_ka'] = (1, .1, mul(.1, -.6, l)); k['jempol_ka'] = (-l, -(1-l), 0) if 0 < l < 1 else ((-1, 0, 0) if l else (0, -1, 0))
    else:
        s = lambda a, d: hal(t, a, d); by = mul(mul(YP, HY-1.55, s(2.45, .42)), HY-.10, s(2.80, .60)); bz = mul(mul(0, UNDAK*.8, s(2.55, .35)), LANTAI, s(2.88, .42)); put = s(3.22, .55); G.location = (XP, by, bz+z); G.rotation_euler[2] = math.radians(mul(-180, 0, put)); lg = lambda t0, d, h: h*S(pi*seg(t, t0, d)); x = .17
        if t < 3.4:
            f = lambda sx, q: dunia(M, (XP+sx*x, *q)); A = (mul(mul(YP, HY-1.42, s(2.45, .30)), HY-.10, s(2.98, .32)), mul(mul(0, UNDAK, s(2.42, .26)), LANTAI, s(2.94, .28))+lg(2.45, .30, .10)+lg(2.98, .32, .12)); B = (mul(YP, HY-.10, s(2.72, .40)), mul(0, LANTAI, s(2.66, .34))+lg(2.72, .40, .14))
            k['kaki_ki'], k['kaki_ka'] = f(1, A), f(-1, B)
            if put > 0: k['kaki_ki'], k['kaki_ka'] = (tuple(mul(a, b, min(1, put*2)) for a, b in zip(k[n_], q)) for n_, q in (('kaki_ki', (-.115, 0, .03*S(pi*put))), ('kaki_ka', (.115, 0, 0))))
            tambah(k, condong=(9*S(pi*seg(t, 2.45, .95)), 0, 0)); k['ki'], k['ka'] = (-.30, -.22-.1*S(pi*seg(t, 2.5, .8)), .78+.18*S(pi*seg(t, 2.5, .8))), (.30, -.16, .74)
        l = s(3.62, .4); k['ka'] = tuple(mul(a, b, l) for a, b in zip(k['ka'], (.42+.06*S(9.5*t), -.24, 1.40))); k['siku_ka'] = (1, .1, mul(.1, -.6, l)); k['bentuk_ka'] = 'buka' if l > .25 else 'kepal'; k['jempol_ka'] = (-1, 0, 0) if l > .25 else (0, -1, 0); tambah(k, kepala_rot=(0, 0, 14*l))
    pose_(M, mulut='senyum', **k)
    u = hal(t, 0, 5); bidik((mul(2.5, 2.2, u), mul(5.3, 4.9, u), 2.05), (mul(-6.2, -5.9, u), 23, mul(5.4, 7.6, hal(t, 2.6, 2.6))), 19.8)
def bingkai(f):
    if not 0 <= f < AKHIR: raise ValueError('frame Balikpapan: 0..269')
    n = 1 if f < GANTI else 2
    if D.get('adegan') != n: bangun(n)
    (adegan1 if n == 1 else adegan2)((f if n == 1 else f-GANTI)/FPS)
def simpan(f, folder, skala=1, spp=24):
    p = f'{folder}/{f:04d}.png'
    if os.path.exists(p): return 0
    t = time.time(); bingkai(f); t1 = time.time(); mutu(spp); r = bpy.context.scene.render; r.resolution_x, r.resolution_y, r.resolution_percentage = round(1080*skala/2)*2, round(1920*skala/2)*2, 100; r.image_settings.file_format = 'PNG'; a, b = f'{folder}/_{f:04d}.png', f'{folder}/_{f:04d}g.png'; r.filepath = a; bpy.ops.render.render(write_still=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-vf', GRADE['pagi'], '-frames:v', '1', b], check=True); os.remove(a); os.replace(b, p); print(f'frame {f}: susun {t1-t:.1f} dtk, render {time.time()-t1:.1f} dtk', flush=True); return 1
if __name__ == '__main__':
    d = os.path.abspath(sys.argv[1]); a, b = int(sys.argv[2]), int(sys.argv[3]); sk = float(sys.argv[4]) if len(sys.argv) > 4 else 1; spp = int(sys.argv[5]) if len(sys.argv) > 5 else 24; os.makedirs(d, exist_ok=True)
    for f in range(max(a, 0), min(b, AKHIR-1)+1): simpan(f, d, sk, spp)
