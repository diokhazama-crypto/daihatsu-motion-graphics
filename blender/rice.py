"""Bahan video "Rice Cooker": Dio bersarung, rice cooker, warga, Sigra yang pintunya bisa dibuka, rumah malam, dapur, rumah pembeli, Pak RT.
Semua tokoh orisinal. Istri Dio tidak pernah tampak (permintaan pemilik)."""
from baru_satu_gerak import *
import contextlib, tempfile, figuran, spv, juragan, emak, tokoh, dio
from figuran import Figur, telinga, kerah, pinggang, saku, kp_kcb, kp_ob, kp_pol, BD_KCB, BD_OB, BD_POL
from juragan import sandal_, Juragan
from emak import Emak
from ruang import lampu_area, dunia_
from PIL import Image, ImageDraw
from dio import kain, ss
K = 1.5; CS = 2.1                                                       # skala tokoh dan mobil
TMP = tempfile.gettempdir()

def gambar_mat(nama, buat, rough=.8, ulang=(1, 1), emit=0):
    """bahan bergambar memakai UV"""
    k = ('g', nama)
    if k in lib_m: return lib_m[k]
    p = f'{TMP}/rice_{nama}_{os.getpid()}.png'; buat().save(p); m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(p)
    u = t.nodes.new('ShaderNodeUVMap'); q = t.nodes.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (*ulang, 1); t.links.new(u.outputs[0], q.inputs[0]); t.links.new(q.outputs[0], i.inputs[0]); t.links.new(i.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if emit: t.links.new(i.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    lib_m[k] = m; return m
import lib; lib_m = lib._m
def uv_kisi(o, n, k, tutup=True):
    """UV kisi (k+1) baris x n kolom; muka j*n+i"""
    L = o.data.uv_layers.new(name='UVMap'); d = []
    for j in range(k):
        for i in range(n): d += [(i/n, j/k), ((i+1)/n, j/k), ((i+1)/n, (j+1)/k), (i/n, (j+1)/k)]
    L.data.foreach_set('uv', [v for p in d for v in p])
def kisi(V, n, k, m, G):
    me = bpy.data.meshes.new('ks'); me.from_pydata([tuple(v) for v in V], [], [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)]); o = lib.link('ks', me, m, G, 180); uv_kisi(o, n, k); return o
def putar(prof, m, G, n=56, loc=(0, 0, 0), sm=40):
    V = [Vector((r*Co(2*pi*i/n), r*S(2*pi*i/n), z)) for r, z in prof for i in range(n)]; k = len(prof)-1
    o = mesh(V, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)], m, G, sm); o.location = loc; return o

# ---------------------------------------------------------------- kain sarung
def kotak_sarung():
    N = 512; a = Image.new('RGB', (N, N), '#7A1F2E'); d = ImageDraw.Draw(a, 'RGBA')
    for x, w, c in ((40, 120, (28, 44, 92, 150)), (300, 70, (28, 44, 92, 150)), (196, 14, (244, 226, 184, 210)), (226, 8, (244, 226, 184, 210)), (430, 12, (242, 178, 60, 220))): d.rectangle((x, 0, x+w, N), fill=c); d.rectangle((0, x, N, x+w), fill=c)
    return a
def bahan_sarung(): return gambar_mat('sarung', kotak_sarung, .85, (5, 4))

def kaos(col, leher=None):
    """kaus oblong"""
    def f(s):
        B = s.badan; cyl(.082, .20, (0, .004, 1.17), s.k, B, 0, n=40); n = 60
        P = [s.torso(2*pi*i/n, 1.196, .006)+Vector((0, 0, -.018*(1+Co(2*pi*i/n))/2)) for i in range(n)]; o = selang(P, [.0125]*n, kain(leher or col), B, 5); o.data.splines[0].use_cyclic_u = True
    return f
class DioS(Tokoh):
    """Dio berkaus polos dan bersarung; wajah dan rambut Dio asli"""
    G_ = dict(tokoh.GAYA['dio'], baju='#E8EBEF', celana='#E9BB98', jahit='#E9BB98', lis='#E8EBEF')
    @contextlib.contextmanager
    def jadi(s):
        gt = dict(baju=kaos('#E8EBEF', '#C9CED6'), sepatu=sandal_, jam=lambda s, E: None, jahit=emak.KOSONG); lama = {k: getattr(dio, k) for k in gt}; g = tokoh.GAYA['dio']; [setattr(dio, k, v) for k, v in gt.items()]; tokoh.GAYA['dio'] = s.G_
        try: yield
        finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1, duduk=False):
        s.duduk = duduk
        with s.jadi(): super().__init__('dio', loc, rot, skala)
        bpy.data.objects.remove(s.pinggul); s.nasi = None
    def torso(s, a, z, o=0):
        with s.jadi(): return super().torso(a, z, o)
    def pose(s, **k):
        with s.jadi():
            super().pose(**k)
            if s.duduk:
                for o in list(s.sementara):
                    r = o
                    while r.parent and r.parent not in (s.akar, s.badan): r = r.parent
                    if r.parent == s.akar: s.sementara.remove(o); bpy.data.objects.remove(o)
            s.sarung(k)
        return s
    def sarung(s, k):
        N, J = 96, 30; M = Matrix.Translation(s.badan.location) @ s.badan.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*s.badan.scale, 1)); V = []
        if s.duduk:
            R = [(.255, .195, 0, .765), (.300, .245, -.04, .735), (.43, .36, -.15, .700), (.505, .43, -.20, .640), (.520, .445, -.21, .575), (.49, .42, -.20, .535), (.30, .25, -.1, .53)]; Q = catmull([Vector((a, b, c)) for a, b, c, d in R], 5); Z = catmull([Vector((r[3], 0, 0)) for r in R], 5); J = len(Q)-1
            for j in range(J+1):
                rx, ry, cy = Q[j]; u = j/J
                for i in range(N):
                    a = 2*pi*i/N; lp = 1+(.018*S(a*7+u*4)+.012*S(a*13-u*6))*ss(.1, .4, u); kn = 1-.10*math.exp(-(a/.42)**2)*ss(.25, .6, u)-.10*math.exp(-((a-2*pi)/.42)**2)*ss(.25, .6, u); p = Vector((rx*lp*S(a), cy-ry*lp*kn*Co(a), Z[j].x+.028*S(2*a+pi/2)*0)); V.append(M @ p if u < .25 else (M @ p).lerp(p+Vector((0, 0, .20-0+s.akar.location.z*0)), ss(.25, .7, u)))
        else:
            L, R_ = Vector(k.get('kaki_ki', (-.14, 0, 0))), Vector(k.get('kaki_ka', (.14, 0, 0))); c = (L+R_)/2; hem = .135+.6*min(L.z, R_.z); dx, dy = abs(L.x-R_.x)/2, abs(L.y-R_.y)/2; pt = math.atan2(R_.y-L.y, max(.1, R_.x-L.x))
            for j in range(J+1):
                u = j/J; e = ss(0, 1, u)
                for i in range(N):
                    a = 2*pi*i/N; at = M @ Vector((.268*S(a), -.208*Co(a), .625)); n = Vector((S(a), -Co(a), 0)); w = ss(-.5, .5, n.x); kk = L.lerp(R_, w); lp = 1+(.05*S(a*6+.6)+.03*S(a*11+2))*u; ln = math.exp(-((a-.25)/.13)**2)*.020*ss(.0, .15, u)
                    bw = Vector((lerp(c.x, kk.x, .75)+n.x*(.150+.02*u)*lp, lerp(c.y, kk.y, .85)+n.y*(.185+.02*u)*lp-ln*2, hem+.45*max(0, kk.z-min(L.z, R_.z))*.5)); p = at.lerp(bw, u); p.x += n.x*(.035*S(pi*u))+0; p.y += n.y*(.05*S(pi*u)); V.append(p)
        o = kisi(V, N, J, bahan_sarung(), s.akar); o.modifiers.new('t', 'SOLIDIFY').thickness = .008; s.sementara.append(o)
        z0 = .765 if s.duduk else .625
        P = [M @ Vector((.268*S(a), -.212*Co(a), z0+.004+.012*S(a*3))) for a in (2*pi*i/60 for i in range(60))]; o = selang(P, [.024+.006*S(i*.9) for i in range(60)], mat('#6B1A28', .85), s.akar, 5); o.data.splines[0].use_cyclic_u = True; s.sementara.append(o)
        o = ball(.045, M @ Vector((.05, -.225, z0-.005)), mat('#6B1A28', .85), s.akar, 3, (1.25, .6, .9)); s.sementara.append(o)
    def wajah(s, mata='buka', **k):
        super().wajah(mata='' if mata == 'tidur' else mata, **k)
        if mata == 'tidur': hit = mat('#1A1210', .4); [s.sementara.append(garis([(sg*20-9, 1.5), (sg*20-5, -2.8), (sg*20, -4.4), (sg*20+5, -2.8), (sg*20+9, 1.5)], .0135, hit, s.kpl)) for sg in (1, -1)]
    def beri_nasi(s): ball(.018, dio.bentuk_kepala(38, -20, .010), mat('#FFFFFF', .35, 0, .4), s.kpl, 3, (1.9, .9, 1)).rotation_euler = (0, .5, .6)

# ---------------------------------------------------------------- rice cooker
def cooker(loc=(0, 0, 0), rot=0, s=1, parent=None, nyala=2.2, kabel=True, col='#D3202C'):
    """tanpa merek. Muka = -Y, tinggi .33, garis tengah .36"""
    G = empty(loc, rot, s, parent); b = mat(col, .25, 0, 1); p = mat('#F6F2E9', .3, 0, .6); kr = mat('#D5DAE0', .2, .9); ht = mat('#1A1C22', .5)
    putar([(.0, 0), (.135, 0), (.150, .012), (.172, .06), (.182, .13), (.180, .20), (.176, .222)], b, G); putar([(.178, .218), (.184, .224), (.184, .238), (.178, .243)], kr, G); putar([(.178, .240), (.172, .268), (.140, .298), (.08, .314), (.0, .318)], p, G)
    cyl(.024, .012, (.05, .055, .306), ht, G, .003, n=20)
    selang([Vector((x, 0, z)) for x, z in ((-.10, .295), (-.085, .335), (-.04, .352), (.04, .352), (.085, .335), (.10, .295))], [.014]*6, ht, G, 5)
    for sg in (1, -1): box((.050, .085, .026), (sg*.192, 0, .175), ht, G, .010)
    box((.125, .030, .092), (0, -.172, .050), p, G, .012); box((.050, .014, .020), (0, -.190, .064), ht, G, .004)
    lm = mat('#FFA51F', .3, emit=nyala) if nyala else mat('#5A3A18', .4); ball(.0135, (-.030, -.189, .115), lm, G, 3, (1, .5, 1)); ball(.0095, (.030, -.188, .115), mat('#7A2A22', .4), G, 3, (1, .5, 1)); text('WARM', .017, (-.030, -.1885, .092), mat('#7A4A10', .5), G, depth=.0004, bevel=0); text('COOK', .017, (.030, -.1885, .092), mat('#8A8F98', .5), G, depth=.0004, bevel=0)
    for a in (-55, 55): r = math.radians(a); q = empty((.182*S(r), -.182*Co(r), .150), a, 1, G); [ball(.013, (.017*Co(t), -.002, .017*S(t)), mat('#FBE3D8', .5), q, 2, (1, .25, 1)) for t in (2*pi*i/5 for i in range(5))]; ball(.009, (0, -.003, 0), mat('#FFC93C', .5), q, 2, (1, .4, 1))
    G['ada'] = 1; return G
def colokan(P, parent=None, r=.011):
    """kabel lewat titik P, ujungnya colokan"""
    ht = mat('#23262E', .5); Q = catmull([Vector(p) for p in P], 8); selang(Q, [r]*len(Q), ht, parent, 4); d = (Q[-1]-Q[-3]).normalized(); g = empty(Q[-1], parent=parent); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = d.to_track_quat('Z', 'Y'); cyl(.030, .06, (0, 0, 0), ht, g, .006, n=20, r2=.036); [cyl(.007, .05, (x, 0, .06), mat('#D8C27A', .2, .9), g, 0, n=10) for x in (-.015, .015)]; return g

# ---------------------------------------------------------------- warga
def peci(s, col='#15151C', sx=.98, sy=1.06):
    M = 72; H = s.kpl; R = [(.418, .200), (.428, .212), (.420, .33), (.398, .490), (.376, .512), (.0, .520)]; V = [Vector((r*sx*S(2*pi*i/M), -r*sy*Co(2*pi*i/M)+.010, z)) for r, z in R for i in range(M)]
    mesh(V, [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(len(R)-1) for i in range(M)], mat(col, .85), H, 40, 1e-5)
T_PECI = [(0, 36), (40, 34), (56, 12), (64, 2), (72, -7), (79, -8), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)]
def kemeja(col, motif=None, k_saku=True, kr=None):
    def f(s):
        bj = kain(col); kerah(s, kr or col); s.patch(lambda z: (-.085, .085), .612, 1.12, bj, .005, 4); [ball(.0100, s.torso(0, z, .008), mat('#F7F0DC', .3, 0, .4), s.badan, 3, (1, .5, 1)) for z in (.70, .80, .90, 1.0, 1.08)]
        pinggang(s, s.GY['celana'], None)
        if k_saku: saku(s, bj, 1)
    return f
def kepala_tua(kp, uban='#F1EFEA', kaca=False, sx=.98, sy=1.06):
    def f(s):
        telinga(s, kp, '#A9744E', 1.08); H = s.kpl; lk = mat('#A06C48', .7); spv.rambut_(s, T_PECI, kp, False, uban, (.5, .05, .1), .008); peci(s, sx=sx, sy=sy)
        for sg in (1, -1): garis([(sg*12, -12), (sg*17, -19), (sg*18.5, -27)], .0062, lk, H, -.0012, .15); [garis([(sg*33, y0), (sg*39, y1), (sg*44, y2)], .0045, lk, H, -.0012, .15) for y0, y1, y2 in ((4, 5.5, 9), (1, .3, 1.2))]
        if kaca:
            m = mat('#3A2A1C', .3, 0, .5)
            for sg in (1, -1): o = selang([kp(sg*20.5+13.6*Co(t), .6+12.4*S(t), .052) for t in (2*pi*i/48 for i in range(48))], [.0085]*48, m, H, 5); o.data.splines[0].use_cyclic_u = True; garis([(sg*34, 3), (sg*52, 5), (sg*72, 3), (sg*88, 0)], .0075, m, H, .046, 1)
            garis([(-7, 3), (0, 5), (7, 3)], .0080, m, H, .050, 1)
    return f
def jenggot(s, col='#F1EFEA', besar=1):
    """kumis dan jenggot putih pendek"""
    n = len(s.sementara); spv.kumis_(s); m = mat(col, .8)
    for o in s.sementara[n:]: o.data.materials.clear(); o.data.materials.append(m)
    if besar:
        R = random.Random(2)
        for i in range(17): a = -15+30*i/16; L = .055+.050*Co(math.radians(a*5.5)); p = kp_kcb(a, -52, .004); s.sementara.append(selang([p, p+Vector((S(math.radians(a))*.02, -.030, -L*.45)), p+Vector((S(math.radians(a))*.01, -.022, -L))], [.018, .014, .003], m, s.kpl, 3))
def alis_putih(s, sg, y, miring, X=20.5): figuran.alis_kcb(s, sg, y, miring, X); o = s.sementara[-1]; o.data.materials.clear(); o.data.materials.append(mat('#F1EFEA', .8))
G0 = dict(tokoh.GAYA['dio'])
class Kakek(Figur):
    GY = dict(G0, kulit='#C98F63', baju='#2E7D5B', celana='#3A3F4A', jahit='#2C313A', lis='#1F5A41', lengan='panjang', uj=.88, manset='#2E7D5B', rambut='#F1EFEA', nama='KAKEK'); TINGGI = .95; lepas_pinggul = True; perut = .02
    ganti = dict(bentuk_kepala=kp_kcb, BADAN=BD_KCB, lipatan=lambda a, z: 0, baju=kemeja('#2E7D5B'), kepala_dio=kepala_tua(kp_kcb, kaca=True), alis=alis_putih, sepatu=sandal_, jam=lambda s, E: None)
    def wajah(s, **k): super().wajah(**k); jenggot(s)
class PakRT(Figur):
    GY = dict(G0, kulit='#B87B50', baju='#8C7A55', celana='#3D3428', jahit='#2E271E', lis='#6B5C3E', rambut='#17120F', nama='RT'); TINGGI = 1.0; lepas_pinggul = True; perut = .05
    ganti = dict(bentuk_kepala=kp_pol, BADAN=BD_POL, lipatan=spv.lipatan_, baju=kemeja('#8C7A55'), kepala_dio=kepala_tua(kp_pol, '#17120F', sx=1.10, sy=1.16), alis=figuran.alis_pol, sepatu=spv.sepatu_, jam=lambda s, E: None)
    def wajah(s, **k): super().wajah(**k); spv.kumis_(s)
class Sopir(figuran.OB):
    GY = dict(figuran.G_OB, baju='#2B4C8C', celana='#30343C', lis='#1C3464', nama='SOPIR'); TINGGI = 1.0
    ganti = dict(figuran.OB.ganti, baju=kemeja('#2B4C8C', kr='#F3C623'), sepatu=dio.sepatu); lepas_pinggul = True
class Anak(Figur):
    GY = dict(G0, kulit='#E0A77C', baju='#F2B632', celana='#3A6FB0', jahit='#2F5A90', lis='#D3202C', nama='ANAK'); TINGGI = .62
    def kep(s): telinga(s, kp_ob, '#B87850', 1.1); spv.rambut_(s, [(0, 30), (30, 28), (50, 18), (62, 2), (71, -8), (78, -9), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)], kp_ob, False, '#17120F', (.5, 0, .1), .040)
    ganti = dict(bentuk_kepala=kp_ob, BADAN=BD_OB, lipatan=lambda a, z: 0, baju=kaos('#F2B632', '#D3202C'), kepala_dio=kep, sepatu=sandal_, jam=lambda s, E: None)
    def __init__(s, *a, **k): super().__init__(*a, **k); s.kpl.scale = tuple(v*1.18 for v in s.kpl.scale); s.kpl.location.z += .05

# ---------------------------------------------------------------- mobil
def sigra_(loc=(0, 0, 0), rot=0, lampu=0, plat='SIGRA', scale=CS):
    """Sigra putih; pintu belakang sisi -Y (dekat kamera) punya engsel. Hasil: (G, engsel)"""
    from mobil_sigra import sigra
    G = sigra((0, 0, 0), plate=plat, lights=lampu); bpy.context.view_layer.update(); E_ = empty((-.220, -.80, 0), parent=G); inv = Matrix.Translation((.220, .80, 0))
    for o in list(G.children_recursive):
        if o.type not in ('MESH', 'CURVE') or o.parent != G or not o.data.materials: continue
        B = [o.matrix_world @ Vector(b) for b in o.bound_box]; a = [min(p[i] for p in B) for i in range(3)]; b = [max(p[i] for p in B) for i in range(3)]; m = o.data.materials[0].name
        if b[1] > -.5: continue
        if 'dasbor' in m and a[0] < -1 and b[0] > .5:
            for sisi in (0, 1):
                me = o.data.copy(); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(-.222, 0, 0), plane_no=(1, 0, 0), clear_outer=sisi == 0, clear_inner=sisi == 1); bm.to_mesh(me); bm.free(); q = bpy.data.objects.new('lapis', me); bpy.context.scene.collection.objects.link(q); q.parent = E_ if sisi == 0 else G
                if sisi == 0: q.matrix_local = inv
            bpy.data.objects.remove(o); continue
        if a[0] > -1.21 and b[0] < -.20 and b[0]-a[0] > .03 and a[2] > .28 and b[2] > .9 and 'hitam' not in m and 'velg' not in m and 'poles' not in m: ml = o.matrix_local.copy(); o.parent = E_; o.matrix_local = inv @ ml
    G.location = loc; G.rotation_euler[2] = math.radians(rot); G.scale = (scale,)*3; return G, E_
def buka_pintu(E_, u): E_.rotation_euler[2] = math.radians(76*u)
def dudukan(G, y=-.12, x=-.74, s=1.34):
    """letak Dio duduk di jok belakang, menghadap pintu"""
    return tuple(G.matrix_world @ Vector((x, y, .65)) - Vector((0, 0, .735*s)))

# ---------------------------------------------------------------- lampu dan langit
def lampu_titik(loc, e, warna='#FFC477', r=.25):
    l = bpy.data.lights.new('t', 'POINT'); l.energy = e; l.color = lib.lin(warna); l.shadow_soft_size = r; o = bpy.data.objects.new('t', l); bpy.context.scene.collection.objects.link(o); o.location = loc; return o
def kam(t, tinggi, el=4, az=0, d=17):
    c = camera(t, d, az, el, 36*d/tinggi); return c
def langit(atas, bawah, y=30, kuat=1):
    def g():
        a = Image.new('RGB', (4, 256)); A, B = ([int(h[i:i+2], 16) for i in (1, 3, 5)] for h in (atas, bawah)); [a.putpixel((x, r), tuple(round(A[c]+(B[c]-A[c])*(r/255)**1.3) for c in range(3))) for r in range(256) for x in range(4)]; return a
    m = gambar_mat('langit', g, 1, (1, 1), kuat); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links and m.node_tree.links.remove(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links[0]); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0, 0, 0, 1)
    me = bpy.data.meshes.new('l'); me.from_pydata([(-45, y, -2), (45, y, -2), (45, y, 34), (-45, y, 34)], [], [(0, 1, 2, 3)]); o = lib.link('l', me, m); L = me.uv_layers.new(name='UVMap'); L.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); o.visible_shadow = False; return o

# ---------------------------------------------------------------- rumah Dio, malam
PX, JX = -1.15, .82                                                     # tengah pintu dan jendela
def dinding(x0, x1, z1, y, m, lubang, tebal=.18):
    """dinding dengan lubang (x0, x1, z0, z1)"""
    X = sorted({x0, x1, *[v for l in lubang for v in l[:2]]}); Z = sorted({0, z1, *[v for l in lubang for v in l[2:]]})
    for a, b in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            if not any(l[0] <= a and b <= l[1] and l[2] <= c and d <= l[3] for l in lubang): box((b-a, tebal, d-c), ((a+b)/2, y+tebal/2, c), m, None, 0)
def pot(loc, s=1, seed=0):
    G = empty(loc, seed*40, s); cyl(.20, .34, (0, 0, 0), mat('#A9533A', .8), G, .02, n=28, r2=.27); R = random.Random(seed)
    for i in range(13): a = 2.4*i; h = R.uniform(.5, 1.0); w = R.uniform(.20, .46); P = catmull([(0, 0, .3), (Co(a)*w*.4, S(a)*w*.4, .3+h*.7), (Co(a)*w, S(a)*w, .3+h*.75)], 5); selang(P, [.012+.045*S(pi*k/(len(P)-1)) for k in range(len(P))], mat(('#2F7A4A', '#3F9455', '#266B45')[i % 3], .7), G, 2)
def rumah(malam=True, warna='#D8C7A3', lampu=True):
    """teras, pintu berengsel, jendela. Hasil dict: pintu, dalam (lampu di balik pintu), jendela"""
    D = {}; tb = mat(warna, .85); kusen = mat('#5A3522', .5, 0, .2); dn = mat('#8D2F26', .8)
    dinding(-6, 12, 4.7, 2.2, tb, [(PX-.68, PX+.68, .22, 3.62), (JX-.58, JX+.58, 1.45, 3.05)]); box((18, .05, .62), (3, 2.19, .22), mat('#7B4A34', .7), None, 0)
    box((18, 3.4, .22), (3, 1.0, 0), mat('#8F8478', .55, 0, .2), None, .03)                                        # lantai teras
    for x in range(-6, 12): box((.02, 3.36, .004), (x, 1.0, .220), mat('#5F574E', .8), None, 0)
    for x, w, z, h in ((PX-.74, .14, .22, 3.54), (PX+.74, .14, .22, 3.54)): box((w, .30, h), (x, 2.22, z), kusen, None, .015)
    box((1.62, .30, .14), (PX, 2.22, 3.62), kusen, None, .015)
    E_ = empty((PX-.66, 2.12, .22)); D['pintu'] = E_; box((1.32, .09, 3.38), (.66, 0, 0), kusen, E_, .01); lis = mat('#70452C', .5, 0, .2)      # daun pintu; engsel kiri
    for z, h in ((.25, 1.15), (1.75, 1.35)):
        for x in (.36, .96): box((.46, .02, h), (x, -.050, z), lis, E_, .02)
    cyl(.035, .05, (1.18, -.045, 1.55), mat('gold', .25, .9), E_, .006, (90, 0, 0), 20); ball(.055, (1.18, -.13, 1.55), mat('gold', .25, .9), E_, 3)
    box((3, .1, 5), (PX, 4.4, 0), mat('#E9C48C', .9), None, 0); D['dalam'] = lampu_titik((PX, 3.3, 2.6), 0, '#FFC878', .4)            # ruang di balik pintu: hanya cahaya
    box((3, 2.2, .05), (PX, 3.4, .18), mat('#A98256', .7), None, 0)
    for x, w, z, h in ((JX-.62, .12, 1.39, 1.72), (JX+.62, .12, 1.39, 1.72), (JX, .07, 1.45, 1.6)): box((w, .26, h), (x, 2.20, z), kusen, None, .01)
    for z in (1.37, 3.05): box((1.40, .30, .11), (JX, 2.18, z), kusen, None, .01)
    D['jendela'] = grup_(lambda: box((1.3, .04, 1.7), (JX, 2.95, 1.4), mat('#1A2338' if malam else '#E9DDC4', .9), None, 0))
    for sg in (1, -1):
        for i in range(5): x = JX+sg*(.30+.065*i); selang([Vector((x, 2.46+.03*(i % 2), z)) for z in (1.45, 2.2, 3.05)], [.048, .040, .048], mat('#A8493F' if malam else '#F0C75E', .9), None, 4)
    hull([(x, y, z) for x in (-6.4, 12.4) for y, z in ((2.6, 5.7), (-.75, 4.45), (-.75, 4.32), (2.6, 4.6))], dn, None, .01)                                          # atap
    for i in range(48): x = -6.3+.39*i; selang([Vector((x, -.77, 4.47)), Vector((x, 2.6, 5.74))], [.07, .07], mat('#9C3A2E', .8), None, 3)
    box((18.8, .06, .26), (3, -.76, 4.20), mat('#E9E2D2', .7), None, .01)
    for x in (-3.1, 2.55): box((.28, .28, 4.2), (x, -.45, .1), mat('#EFE6D4', .8), None, .03)
    if lampu: cyl(.05, .28, (-.12, 1.95, 3.55), mat('#23262E', .5), None, 0, (-60, 0, 0), 16); ball(.15, (-.12, 1.70, 3.52), mat('#FFD38A', .3, emit=9 if malam else .3), None, 4); D['teras'] = lampu_titik((-.12, 1.35, 3.40), 0, '#FFBE6B', .16)
    pot((-2.55, 1.45, .22), 1.2, 1); pot((1.95, 1.75, .22), 1.0, 5)
    box((1.15, .62, .03), (PX, 1.35, .22), mat('#6B7A3E', .95), None, .01)                          # keset
    m = mat('#2B323D' if malam else '#9AA0A3', .22 if malam else .8, 0, .5 if malam else 0); box((60, 40, .1), (0, -10, -.1), m, None, 0); return D
def grup_(f): return f()
def cahaya_malam(kuat=1, x=0, teras=170):
    dunia_('#16264A', .42*kuat); lampu_area((x-6, -9, 9), 5, 520*kuat, '#8FB2FF', (x, 0, 1.5)); lampu_area((x+7, 3, 8), 3, 330*kuat, '#7EA0FF', (x, -1, 2)); lampu_area((x+1.5, -11, 3.2), 5, 150*kuat, '#C7D4F5', (x, 0, 2)); bpy.context.scene.view_settings.exposure = 0
def cahaya_siang(x=0):
    dunia_('#CFE6FF', .85); l = bpy.data.lights.new('sun', 'SUN'); l.energy = 2.6; l.angle = .06; l.color = lib.lin('#FFF0D2'); o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = (math.radians(48), 0, math.radians(-34)); lampu_area((x-3, -9, 4), 4, 160, '#FFF1DC', (x, 0, 2)); bpy.context.scene.view_settings.exposure = -.12
def latar_malam():
    langit('#0A1430', '#34508A', 34, .55); R = random.Random(4)
    for i in range(15): x = -22+3.2*i; h = R.uniform(2.6, 5); box((2.7, 2, h), (x, 16, 0), mat('#17233F', .9), None, 0); hull([(x+a, 16+b, z) for a, b, z in ((-1.7, -1.4, h), (1.7, -1.4, h), (-1.7, 1, h), (1.7, 1, h), (-.7, 0, h+1.1), (.7, 0, h+1.1))], mat('#101A31', .9), None, 0); i % 3 == 0 and box((.5, .1, .6), (x+.3, 14.95, 1.2), mat('#FFCE7A', emit=1.6), None, 0)

# ---------------------------------------------------------------- dapur
def dapur():
    """dapur malam; rice cooker di meja, diterangi seperti benda keramat"""
    dinding(-5, 5, 6.5, 2.4, mat('#8FA3A0', .9), [(-2.35, -1.15, 3.2, 4.8)]); box((12, 10, .1), (0, -2, -.1), mat('#6E5B4B', .6), None, 0)
    for i in range(-6, 7): box((.02, 10, .004), (i*.9, -2, 0), mat('#4A3D32', .9), None, 0); box((12, .02, .004), (0, -5+i*.9, 0), mat('#4A3D32', .9), None, 0)
    box((8, .06, 1.5), (0, 2.38, 1.55), mat('#D6DEDB', .35, 0, .5), None, 0); [box((.02, .07, 1.5), (-4+.5*i, 2.375, 1.55), mat('#93A19E', .8), None, 0) for i in range(17)]; [box((8, .07, .02), (0, 2.375, 1.55+.5*i), mat('#93A19E', .8), None, 0) for i in range(4)]
    box((8, 1.25, 1.40), (0, 1.80, 0), mat('#59402F', .6), None, .02); box((8.1, 1.40, .10), (0, 1.76, 1.40), mat('#C9C2B6', .3, 0, .5), None, .02)
    for i in range(8): x = -3.5+i; box((.90, .03, 1.05), (x, 1.16, .18), mat('#6C4E39', .55), None, .02); ball(.035, (x+.33*(1 if i % 2 == 0 else -1), 1.12, .95), mat('gold', .3, .9), None, 3)
    box((1.36, .06, 1.76), (-1.75, 2.42, 3.12), mat('#4B3223', .6), None, 0); box((1.14, .04, 1.54), (-1.75, 2.385, 3.23), mat('#2A4275', .3, emit=.55), None, 0); box((.06, .10, 1.6), (-1.75, 2.36, 3.2), mat('#4B3223', .6), None, 0)
    for x, h, r, c in ((-2.9, .5, .20, '#7F8891'), (-2.35, .34, .24, '#3A4049')): cyl(r, h, (x, 1.85, 1.50), mat(c, .3, .7), None, .02, n=36); cyl(r*1.04, .04, (x, 1.85, 1.50+h), mat('#AEB6BE', .25, .8), None, .01, n=36)
    for i, x in enumerate((1.75, 2.15, 2.55)): cyl(.04, .55, (x, 2.28, 3.35), mat('#A8AFB6', .3, .8), None, 0, n=14); ball(.13, (x, 2.26, 3.3), mat('#A8AFB6', .3, .8), None, 3, (1, .35, 1.2 if i % 2 else .9))
    box((1.5, .08, .06), (2.15, 2.33, 3.92), mat('#4B3223', .6), None, .01); box((.26, .05, .36), (1.62, 2.36, 2.05), mat('#F2F0EA', .4), None, .02)                # stopkontak
    dunia_('#101C38', .30); lampu_area((-3.2, 1.6, 4.2), 1.6, 100, '#86A9FF', (0, .2, 1.4)); lampu_area((-4, -8, 6), 4, 170, '#8FAEFF', (0, 1, 1.6)); lampu_area((4, -9, 3.6), 3, 90, '#FFD9A6', (0, 0, 2)); bpy.context.scene.view_settings.exposure = 0

# ---------------------------------------------------------------- rumah pembeli, siang
BAL = ('#E23B3B', '#F7B520', '#2F9BE0', '#46B36B', '#F06CA0')
def balon_(p, col, s=1):
    G = empty(p, 0, s); ball(.30, (0, 0, 0), mat(col, .15, 0, 1), G, 4, (1, 1, 1.18)); cyl(.05, .07, (0, 0, -.40), mat(col, .3), G, 0, n=14, r2=.02); selang([Vector((0, 0, -.40)), Vector((.05, 0, -1.0)), Vector((-.02, 0, -1.6))], [.006]*3, mat('#F4F4F0', .7), G, 2); return G
def tumpeng(loc, s=1):
    G = empty(loc, 0, s); cyl(.62, .05, (0, 0, 0), mat('#B98A4F', .7), G, .02, n=56); cyl(.58, .02, (0, 0, .05), mat('#3E8E4A', .6), G, 0, n=56)
    kn = mat('#F6C23A', .8); m = putar([(.30, .06), (.285, .12), (.20, .42), (.11, .70), (.025, .90), (0, .915)], kn, G, 44, sm=180); R = random.Random(3)
    for i in range(170): t = R.uniform(0, .95); a = R.uniform(0, 6.28); r = .30*(1-t)+.004; ball(.013, (r*Co(a), r*S(a), .07+.84*t), kn, G, 1, (1.5, 1, 1))
    hull([(x, y, z) for x, y, z in ((0, 0, .97), (.07, 0, .87), (-.07, 0, .87), (0, .07, .87), (0, -.07, .87))], mat('#D3202C', .4), G, .01)
    for i in range(16): a = 2*pi*i/16; c = ('#D3452C', '#FFFFFF', '#3E8E4A', '#8A4B24')[i % 4]; ball(.072, (.44*Co(a), .44*S(a), .11), mat(c, .5), G, 3, (1, 1, .75)); c == '#FFFFFF' and ball(.035, (.44*Co(a), .44*S(a)-.02, .155), mat('#F7A92A', .5), G, 3, (1, 1, .4))
    return G
def rumah_pembeli(meja=True, pita=True):
    langit('#58AEEA', '#D9F0FA', 34, .9); box((70, 50, .1), (0, -8, -.1), mat('#C9C3B5', .8), None, 0); box((70, 14, .06), (0, 9.4, -.04), mat('#79B356', .95), None, 0); tb = mat('#F3E6CC', .85); by = mat('#8A5A36', .5)
    dinding(-5.5, 5.5, 5.2, 4.4, tb, [(-.95, .95, 0, 3.7), (2.1, 4.0, 1.3, 3.2), (-4.0, -2.1, 1.3, 3.2)]); box((1.9, .08, 3.7), (0, 4.52, 0), by, None, .02); box((.04, .1, 3.7), (0, 4.46, 0), mat('#5A3522', .5), None, 0)
    for x in (-3.05, 3.05): box((1.9, .06, 1.9), (x, 4.56, 1.3), mat('#9CC9E2', .1, 0, .7), None, 0); [box((w, .16, h), (x+dx, 4.42, z), mat('white', .6), None, .01) for dx, w, z, h in ((-.98, .12, 1.25, 2.0), (.98, .12, 1.25, 2.0), (0, .08, 1.25, 2.0), (0, 2.1, 1.2, .12), (0, 2.1, 3.2, .12))]
    hull([(x*q, y, z) for x in (-1, 1) for q, y, z in ((6.3, 3.4, 5.1), (6.3, 3.4, 5.25), (4.2, 7, 7.6), (6.3, 9, 5.1))], mat('#B5452F', .75), None, .02); box((12.4, .06, .26), (0, 3.42, 4.98), mat('white', .6), None, .01)
    for sg in (1, -1): tree((sg*7.2, 6, 0), 3.0, None, 'leaf', 2 if sg > 0 else 5); [bush((sg*(1.8+.95*i), 3.9, 0), 1.25, None, 'leaf2') for i in range(4)]
    n = 26; P = [Vector((-4.6+9.2*i/n, 3.0, 4.75-.62*abs(S(pi*2*i/n)))) for i in range(n+1)]; selang(P, [.012]*len(P), mat('white', .7), None, 2)                             # umbul-umbul
    for i in range(1, n): p = P[i]; hull([(p.x+a, 2.99+d, p.z+z) for a, z in ((-.14, 0), (.14, 0), (0, -.30)) for d in (0, .01)], mat(BAL[i % 5], .6), None, 0)
    B = [balon_((sg*(2.15+.40*(i % 2)), 1.9+.15*i, 4.05+.42*(i % 3)+.12*i), BAL[(i+(sg > 0)) % 5], .95) for sg in (1, -1) for i in range(4)]
    if meja:
        kn = mat('#F7F4EC', .8); box((2.0, .95, 1.10), (0, -.30, 0), kn, None, .03); box((2.1, 1.05, .05), (0, -.30, 1.10), kn, None, .015); [selang([Vector((-1.0+.25*i, -.80, z)) for z in (.02, 1.08)], [.035, .02], kn, None, 3) for i in range(9)]; tumpeng((0, -.30, 1.15), .92)
    cahaya_siang(); return B
