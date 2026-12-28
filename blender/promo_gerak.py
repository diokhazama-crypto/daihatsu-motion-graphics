"""Promo "Jangan Tunggu Tahun Depan": Dio menyetir Sigra keliling kota, kamera mengikuti mobil.
python promo_gerak.py uji <folder> <adegan:detik,...> [skala] [sampel]
python promo_gerak.py render <folder> <adegan,...> [skala] [sampel]     (bisa dilanjutkan; tiap frame NNNN.png)"""
import sys, os, time
import numpy as np
ARG = sys.argv[1:]; sys.argv = ['x']
import kota_gerak as KG
from kota_gerak import *
import toon, jalan_toon as J, balikpapan as B
from toon import *
from jalan_toon import M_, titik as titik_jalan, belok
import hd
from mobil_sigra import sigra
HD = os.environ.get('HD', '1') == '1'
if HD: hd.pasang_hd()
from rice import Anak
CMB, LAJU, LAJUR = 2.1, 14.0, B.LAJUR
H = {}                                                                    # isi adegan yang sedang dibuka
WAKTU = dict(p1=(0, 4.62), p2=(4.62, 8.25), p3=(8.25, 12.72), p4=(12.72, 15.12), p5=(15.12, 17.50), p6=(17.50, 24.10), p7=(24.10, 29.36), p8=(29.36, 36.42), p9=(36.42, 40.30), p10=(40.30, 47.20), p11=(47.20, 54.0), p12=(54.0, 60.0))
halus = lambda u: io(cl(u))
def jatuh_(t, a, d=.42):
    """1 -> 0 jatuh lalu memantul dua kali"""
    u = (t-a)/d
    if u < 0: return 1
    if u < 1: return 1-u*u
    u = (t-a-d)/.30
    if u < 1: return .10*4*u*(1-u)
    u = (t-a-d-.30)/.18; return .03*4*u*(1-u) if u < 1 else 0
def timbul(t, a, d=.40): u = cl((t-a)/d); return 0 if t < a else 1+2.2*(u-1)**3+1.2*(u-1)**2
def cerahkan():
    """warna wajah dan kabin tetap hangat walau di dalam bayangan"""
    terang([o for T in H['orang'] for o in T.G.children_recursive]); [terang([o for o in G.children_recursive if any(q.material and ('jok' in q.material.name or 'dasbor' in q.material.name) for q in getattr(o, 'material_slots', ()))], .7) for G in H['mobil']]
def buka(s0, s1, suas='siang', langit='#A9D5DC', orang=('dio',), ibu=False, anak=False, kosong=(), set_=None, terbuka=(), median=True):
    reset(); GERAK.clear(); TOKOH_.clear(); H.clear(); H.update(orang=[], mobil=[], set=[], rentang=(s0, s1)); toon_lama(); B.MALAM[0] = suas == 'malam'
    K = B.kota(s0, s1, kosong, terbuka, median); H['K'] = K
    if set_: set_(K)
    K.jadi(nyala=H.get('nyala', {})); G = sigra((0, 0, 0), 0, CMB); H['G'] = G; H['mobil'].append(G); bayangan(G)
    [box((.015, .215, .50), (-1.65, y_, .96), mat('#0B0D11', .9), G, 0) for y_ in (-.675, .675)]                                   # lampu belakang tidak tembus terlihat dari kabin
    for m in bpy.data.materials:
        if m.name.startswith('sigra_jok'): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin('#15161A' if 'jokm' in m.name else '#34373E'), 1)
    [setattr(o, 'hide_render', True) for o in G.children if abs(o.location.z-1.36) < .002 and abs(o.location.x-.26) < .002]                    # kaca spion tengah menutupi penumpang
    parkir(s0, s1)
    D = Tokoh('dio', (0, 0, 0), 0, 1.12); naik(D, G, .03, -.36, 1.08, 90); D.G.location.z -= .022; H['D'] = D; H['orang'].append(D)
    if ibu: I = Emak('promo', (0, 0, 0), 0, 1.12); naik(I, G, -.70, .03, 1.0, 90); H['I'] = I; H['orang'].append(I)
    if anak: A = Anak((0, 0, 0), 0, 1.12); naik(A, G, -.62, .02, 1.12, 90); H['A'] = A; H['orang'].append(A)
    (hd.langit_hd(suas), hd.cycles_hd(), setattr(bpy.context.scene.render, 'use_persistent_data', False)) if HD else (matahari(), dunia_datar(langit), cycles_datar(6)); bpy.context.view_layer.update(); H['suas'] = suas
def parkir(s0, s1):
    """Sigra pajangan di halaman dealer: satu koleksi dipakai berulang, hemat memori"""
    D = [s for s, g, f, w in B.PETAK if f is B.dealer and s0 < s+w/2 and s-w/2 < s1]
    if not D or not HD: return
    X = sigra((0, 0, 0), 0, CMB); bpy.context.view_layer.update(); C = bpy.data.collections.new('pajangan')
    for o in [X, *X.children_recursive]: [c.objects.unlink(o) for c in list(o.users_collection)]; C.objects.link(o)
    for s in D:
        for x in (-12.6, -9.1, -5.6, 2.0, 5.5, 9.0, 24): e = bpy.data.objects.new('pj', None); bpy.context.scene.collection.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = C; e.matrix_world = M_(s, B.L+B.TR+1.6)@Matrix.Translation((x+.25, 4.4, .10))@Matrix.Rotation(-pi/2, 4, 'Z')
def toon_lama():
    for g in list(bpy.data.node_groups): bpy.data.node_groups.remove(g)
def bayangan(G): HD or mesh([(x, y, .006) for x, y in ((2.08, .55), (1.75, .86), (-1.75, .86), (-1.98, .6), (-1.98, -.6), (-1.75, -.86), (1.75, -.86), (2.08, -.55))], [tuple(range(8))], mat('#3B484F', .9), G)
def tutup_hd():
    bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'MESH' and not o.parent and max(o.dimensions) < .5 and (o.matrix_world@Vector(o.bound_box[0])).length < .6]
    for m in bpy.data.materials:
        m.cycles.emission_sampling = 'NONE'
        if m.use_nodes and not m.name.startswith(('HD_', 'sigra', 'rocky', 'MB_')) and not m.get('mobil') and H['suas'] != 'malam':
            for n in m.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED' and 0 < n.inputs['Emission Strength'].default_value < 2: n.inputs['Emission Strength'].default_value *= .15
    if H['suas'] == 'malam': [setattr(n.inputs['Emission Strength'], 'default_value', 1.6) for m in bpy.data.materials if m.get('kaca') for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED']
    hd.kaca_bersih()
    if H['suas'] == 'malam':
        for s_ in range(int(H['rentang'][0])//33*33, int(H['rentang'][1]), 33):
            for o_ in (-3.6, 3.6):
                l = bpy.data.lights.new('jalan', 'SPOT'); l.energy = 9000; l.color = lin('#FFC98A'); l.spot_size = 2.1; l.spot_blend = .9; l.shadow_soft_size = .25; o = bpy.data.objects.new('jalan', l); bpy.context.scene.collection.objects.link(o); o.matrix_world = M_(s_, o_, 0, 13.0); o.visible_glossy = False
        for y_ in (-.55, .55): l = bpy.data.lights.new('sorot', 'SPOT'); l.energy = 2600; l.color = lin('#FFF3DC'); l.spot_size = .9; l.spot_blend = .6; l.shadow_soft_size = .08; o = bpy.data.objects.new('sorot', l); bpy.context.scene.collection.objects.link(o); o.parent = H['G']; o.location = (2.15, y_, .72); o.rotation_euler = (0, -math.radians(82), 0)
    k = {'siang': 1.0, 'senja': .7, 'malam': .30}.get(H['suas'], 1.0)
    for G in H['mobil']:
        for p_, e_, c_, r_ in (((.98, .30, 1.16), 60, '#FFF1DC', .22), ((.05, .0, 1.30), 26, '#FFE0B8', .25), ((-1.0, .30, 1.25), 14, '#DCEBFF', .2), ((.62, -.74, 1.18), 62, '#FFF1DC', .18)): l = bpy.data.lights.new('kabin', 'POINT'); l.energy = e_*k; l.color = lin(c_); l.shadow_soft_size = r_; o = bpy.data.objects.new('kabin', l); bpy.context.scene.collection.objects.link(o); o.parent = G; o.location = p_; o.visible_glossy = o.visible_transmission = o.visible_camera = False
def tutup_set():
    if HD: return tutup_hd()
    [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'MESH' and not o.parent and max(o.dimensions) < .5 and (o.matrix_world@Vector(o.bound_box[0])).length < .6]; tooni(bening='semua'); suasana(H['suas']); cerahkan()
    if H['suas'] == 'malam':
        for m in bpy.data.materials:
            if m.get('mobil') and m.name.startswith("('#3E6E86'") or m.name.startswith(("('#FFF1C2'", "('#FFE9A8'")): [(setattr(n.inputs[0], 'default_value', (*lin('#FFD488'), 1)), setattr(n.inputs[4 if n.node_tree.name == 'MOBIL' else 2], 'default_value', .95)) for n in m.node_tree.nodes if n.type == 'GROUP']
def mobil_di(s, G=None, o=LAJUR, goyang=0):
    G = G or H['G']; M = M_(s, o); G.location = M.translation+Vector((0, 0, goyang)); h = belok(s); G.rotation_euler = (0, 0, h); drive(G, s); st = (belok(s+3)-h)*1.6
    for W, sg in WHEELS[G.name]:
        if W.parent and W.parent.location.x > .5: W.parent.rotation_euler[2] = math.radians(0 if sg > 0 else 180)+st
    return M, st
def kamera(M, h, t0, dist, az, el, lens=42, geser=(0, 0, 0)):
    """t0 = titik bidik di ruang mobil (meter dunia); az relatif terhadap mobil: 0 = sisi kanan, 90 = depan, 180 = sisi kiri, 270 = belakang"""
    c = bpy.context.scene.camera or camera((0, 0, 0), 10, 0, 10, lens); c.data.lens = lens; c.data.clip_start = .05; aim(c, tuple(M@Vector(t0)+Vector(geser)), dist, math.degrees(h)+az, el)
def arah_halus(s, r=9): return sum(belok(s+q*r/3) for q in range(-3, 4))/7                                     # kamera tidak ikut menyentak saat mobil belok
def dio(t, m=None, **k):
    """Dio menyetir: tangan di setir, badan mengayun pelan"""
    rasa = k.pop('rasa', 'senyum'); m = [(rasa if b == 'diam' else b, w) for b, w in (m or [('senyum', 1)])]; bc = sum(w for b, w in m if b != rasa)          # mulut kembali ke ekspresi, bukan datar
    q = dict(SOP, mata='buka', naik=1.5, alis=0, kepala_rot=(-4+1.2*S(t*1.7), 1.5*S(t*1.1), 6*S(t*.55)+4), condong=(0, 0, 1.6*S(t*.9))); q.update(k); q['keringat'] = k.get('keringat', 0); q['naik'] += 2.2*bc; r_ = q['kepala_rot']; q['kepala_rot'] = (r_[0]+3*bc, r_[1], r_[2]); pasang_pose(H['D'], q, kedip((t*1.0) % 3.1, 1.2), m or [('senyum', 1)]); polos(H['D'])
# ---------------------------------------------------------------- benda
def huruf(s, uk, c, sisi='#8C1B1B', tebal=.35):
    o = text(s, uk, (0, 0, 0), mat(c, .9, emit=.6), None, (90, 0, 0), tebal, 900, bevel=.03); o.data.materials.append(mat(sisi, .9)); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); p = link('huruf', me); me.transform(Matrix.Rotation(pi/2, 4, 'X')); me.update(); bpy.data.objects.remove(o)
    p.data.materials.clear(); p.data.materials.append(mat(c, .9, emit=.6)); p.data.materials.append(mat(sisi, .9)); [setattr(f, 'material_index', 0 if f.normal.y < -.9 else 1) for f in p.data.polygons]; return p
def taruh(o, s, off=0, z=0, putar=-pi/2, sk=1): p, h = titik_jalan(s, off); o.location = p+Vector((0, 0, z)); o.rotation_euler = (0, 0, h+putar); o.scale = (sk,)*3
def kado(c, p, r=1.0):
    g = empty(); box((r*1.5, r*1.5, r*1.3), (0, 0, 0), mat(c, .9), g, 0); box((r*1.62, r*1.62, r*.34), (0, 0, r*1.2), mat(c, .9), g, 0); [box(q, (0, 0, .01), mat(p, .9, emit=.1), g, 0) for q in ((r*.32, r*1.66, r*1.56), (r*1.66, r*.32, r*1.56))]
    for sg in (-1, 1): o = selang([Vector((sg*r*.52*S(a)*1.0, 0, r*1.55+r*.62*S(a)*Co(a/2)**1)) for a in (pi*i/14 for i in range(15))], [.10*r]*15, mat(p, .9), g, 3)
    return g
def orang_neduh(K, M, c, helm, motor):
    """pengendara motor kehujanan (bentuk sederhana)"""
    if motor: [K.tiang(M@Matrix.Translation((0, y, .42))@Matrix.Rotation(pi/2, 4, 'Y'), .42, .16, (0, 0, -.08), '#1B1E24', 12) for y in (-.95, .95)]; K.kotak(M, (.34, 1.5, .42), (0, 0, .5), motor); K.kotak(M, (.40, .95, .14), (0, .25, .92), '#22252B'); K.kotak(M, (.44, .16, .8), (0, -.72, .55), motor); K.kotak(M, (1.0, .10, .10), (0, -.66, 1.34), '#22252B')
    z = .55 if motor else 0; [K.kotak(M, (.22, .26, .85), (x, .1, z-.25 if motor else 0), '#2B3340') for x in (-.2, .2)]; K.tiang(M, .52, 1.15, (0, .1, z+.6 if motor else .8), c, 8, .24); y = z+(1.95 if motor else 2.15); K.bola(M, .33, (0, .05, y), '#C98F66', 1, 2); K.bola(M, .40, (0, .10, y+.12), helm, 2, 2)
    [K.kotak(M, (.16, .5, .18), (x, -.25, z+(1.25 if motor else 1.35)), c) for x in (-.42, .42)]
def hujan(t, M, n=170, r=17, dasar=0, dekat=0):
    """garis hujan jatuh di sekitar mobil"""
    if 'hujan' not in H:
        o = bpy.data.objects.new('hujan', bpy.data.meshes.new('hujan')); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat('#DCEBF5', .9, emit=.5)); H['hujan'] = o; H['tetes'] = [(random.Random(i).uniform(-r, r), random.Random(i+999).uniform(-r, r), random.Random(i+555).random()) for i in range(n)]
    V, F = [], []
    for i, (x, y, f) in enumerate(H['tetes']):
        if abs(y+2.3) < 2.3 and abs(x) < 5: continue
        z = 15*(1-(f+t*1.5) % 1); k = len(V); V += [(x-.022, y, z), (x+.022, y, z), (x+.022+.12, y, z+.95), (x-.022+.12, y, z+.95), (x, y-.022, z), (x, y+.022, z), (x+.12, y+.022, z+.95), (x+.12, y-.022, z+.95)]; F += [(k, k+1, k+2, k+3), (k+4, k+5, k+6, k+7)]
    me = H['hujan'].data; me.clear_geometry(); me.from_pydata([(M@Vector(v))[:] for v in V], [], F); H['hujan'].hide_render = False
def kembang(t, pusat, a, c, R=7, n=22):
    """kembang api: garis cahaya menyebar"""
    k = f'k{a}{c}'
    if k not in H: o = bpy.data.objects.new(k, bpy.data.meshes.new(k)); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat(c, .9, emit=2)); H[k] = o
    u = (t-a)/1.5; me = H[k].data; me.clear_geometry()
    if not 0 < u < 1: return
    V, F = [], []; r1 = R*(1-(1-u)**3); r0 = r1*(.35+.6*u); w = .13*(1-u)
    for i in range(n*3):
        el = math.asin(-1+2*(i+.5)/(n*3)); az_ = i*2.399; d = Vector((Co(az_)*Co(el), S(az_)*Co(el), S(el))); p, q = pusat+d*r0-Vector((0, 0, 2.2*u*u)), pusat+d*r1-Vector((0, 0, 2.2*u*u)); s_ = d.orthogonal().normalized()*w; s2 = d.cross(s_); m = len(V); V += [p, q+s_, q-s_, q+s2, q-s2]; F += [(m, m+1, m+2), (m, m+3, m+4)]
    me.from_pydata([v[:] for v in V], [], F)
# ---------------------------------------------------------------- adegan
def ibu_ngumpet(t, z, y=.03, x=-.70, **k):
    """Ibu bersembunyi di jok belakang; z -1.05 = tak terlihat, 0 = duduk tegak"""
    I = H['I']; I.G.location.x, I.G.location.y = x, y; I.G.location.z = .65-.735/CS+z*.75/CMB
    aksi(I, dict(SOP, naik=3, keringat=0, kepala_rot=(-6, 0, 6), mata='senang', ki=(-.12, -.40, .92), ka=(.12, -.40, .92)) | k, t, [('senyum', 1)], mata=False); lantai(I); return I
def lantai(T, z0=.17):
    """bagian badan yang lebih rendah dari lantai mobil disembunyikan, supaya tidak keluar lewat kolong"""
    bpy.context.view_layer.update(); Gi = H['G'].matrix_world.inverted(); tadi = H.setdefault('lantai', set())
    for o in T.G.children_recursive:
        if o.type not in ('MESH', 'CURVE') or (o.hide_render and o.name not in tadi): continue
        M = Gi@o.matrix_world; b = min((M@Vector(q)).z for q in o.bound_box) < z0; o.hide_render = b; (tadi.add if b else tadi.discard)(o.name)
def p1():
    """2027 jatuh dari langit di depan Dio; Dio mengerem dan kaget, lalu tancap gas menabraknya tepat di kata Salah"""
    T0 = 2.86; V_ = lambda t: 14 if t < .30 else lerp(14, 2.5, io(cl((t-.30)/.45))) if t < 1.75 else lerp(2.5, 24, io(cl((t-1.75)/.95))) if t < 3.0 else lerp(24, 14, io(cl((t-3.0)/1.2)))
    dt = 1/240; X_ = [0.0]
    for i in range(1500): X_.append(X_[-1]+dt*V_(i*dt))
    jr = lambda t: (lambda q: X_[int(q)]+(X_[int(q)+1]-X_[int(q)])*(q-int(q)))(min(1498, max(0, t/dt)))
    W_ = [0.0]                                                               # waktu dunia melambat sesaat begitu angka pecah
    for i in range(1300): x_ = i*dt; W_.append(W_[-1]+dt*(1-.74*(halus((x_-T0-.05)/.07)-halus((x_-T0-.38)/.35))))
    wt = lambda t: W_[min(1299, max(0, round(t/dt)))] if t > T0 else t
    s0 = 20; sT = s0+jr(T0)+4.4; TJ = (-.20, -.10, .02, .14); D_ = .36; buka(-50, 190, terbuka=[(-30, 100)], median=False); H['h'] = [huruf(c, 7.4, '#F23B2F', '#7E1414', .5) for c in '2027']; H['o'] = tuple(6.7+q for q in (5.4, 1.8, -1.8, -5.4)); R = random.Random(4)
    H['b'] = [box((R.uniform(.4, 1.1), R.uniform(.4, 1.0), R.uniform(.4, .9)), (0, 0, 0), mat(R.choice(('#F23B2F', '#7E1414', '#FFD95A')), .9), None, 0) for _ in range(34)]; H['rb'] = [(R.uniform(4, 15), R.uniform(-9, 9), R.uniform(5, 15), R.uniform(-6, 6), R.uniform(-5, 5)) for _ in range(34)]
    H['kr'] = [(box((R.uniform(.15, .5), R.uniform(.15, .45), R.uniform(.12, .3)), (0, 0, 0), mat(R.choice(('#4C5054', '#6B7176', '#8E9AA0')), .9), None, 0), i % 4, R.uniform(0, 2*pi), R.uniform(2.5, 7), R.uniform(4, 9)) for i in range(40)]; tutup_set()
    def p(t):
        n = wt(t); s = s0+jr(n); M, st = mobil_di(s); q = n-T0; tukik = 3.2*(seg(t, .36, .22)-seg(t, .80, .35))-2.6*(seg(t, 1.80, .25)-seg(t, 2.55, .4)); H['G'].rotation_euler[1] = math.radians(tukik)
        for i, (o, of, a) in enumerate(zip(H['h'], H['o'], TJ)):
            y = jatuh_(t, a, D_); taruh(o, sT, of, .05+11*y); g_ = max(0, 1-(t-a-D_)/.45) if t > a+D_ else 0; o.rotation_euler[0] = .10*g_*S(26*t+i); o.rotation_euler[1] = (.28, -.2, .22, -.25)[i]*(1-cl((t-a)/D_))
            if q > 0: a_ = (-1, -1.4, 1.2, 1)[i]*-1; d = Vector((Co(belok(sT)), S(belok(sT)), 0)); n = Vector((-d.y, d.x, 0)); v = (9, 15, 16, 9)[i]; o.location += d*v*q+n*(5, 4.2, -4.2, -5)[i]*q+Vector((0, 0, (8, 12, 11, 7)[i]*q-9*q*q)); o.rotation_euler = ((-2.0, -3.4, -3.8, -2.2)[i]*q, a_*1.5*q, o.rotation_euler[2]+a_*q)
            o.hide_render = q > 1.7
        for o, i, an, v, w in H['kr']:
            e = t-TJ[i]-D_; o.hide_render = not 0 < e < 1.4; pp, _ = titik_jalan(sT-.5, H['o'][i]); g = min(e, 2*w/22) if e > 0 else 0; o.location = pp+Vector((Co(an)*v*g, S(an)*v*g, max(.1, .1+w*g-11*g*g))); o.rotation_euler = (g*w, g*v, 0)
        for o, (a, b, c, e, f) in zip(H['b'], H['rb']):
            o.hide_render = q < 0
            if q > 0: d = belok(sT); z = max(.0, 2+c*q-13*q*q); g = min(q, 1.3); pp, _ = titik_jalan(sT, LAJUR+b*.35); o.location = pp+Vector((Co(d)*a*g-S(d)*b*g, S(d)*a*g+Co(d)*b*g, z)); o.rotation_euler = (e*g, f*g, e*g)
        kg = seg(t, .55, .14)*(1-seg(t, 1.46, .16)); tk = seg(t, 1.46, .16); u = halus((t-1.75)/1.0); v = halus((t-2.7)/1.7)
        dio(t, ngomong(t, .05, 2.0, 'teriak' if kg > .3 else 'a') if t < 2.1 else ngomong(t, 2.86, 4.1, 'teriak', 'a', 2.2), rasa='o' if kg > .3 else 'nyengir', alis=-.7*kg+.55*tk if t < 3 else 0, naik=3+7*kg-3*tk, mata='lebar' if kg > .3 else 'buka', kepala_rot=(-4-7*kg+1*tk, 0, 4), condong=(-7*kg-1.5*tk, 0, 0))
        gt = Vector((0, 0, .16*sum(math.exp(-9*(t-a-D_))*S(48*(t-a-D_)) for a in TJ if t > a+D_)+.20*(math.exp(-7*q)*S(46*q) if q > 0 else 0)))
        if .72 <= t < 1.72: w = halus((t-.72)/1.0); kamera(M, 0, (.35, -.66, 2.78), lerp(4.1, 3.5, w), math.degrees(belok(s))+lerp(84, 92, w), 5, 46, gt*.3)                      # wajah Dio dari depan
        elif t < .72: w = halus(t/.8); kamera(M, 0, (lerp(8, 9, w), 1.2, lerp(5.2, 4.6, w)), lerp(25, 24, w), math.degrees(arah_halus(s))-84, 12, 30, gt)
        else: kamera(M, 0, (lerp(7, 3.4, u)-3*v, 1.5*u-1.0*v, lerp(3.4, 3.7, u)-.5*v), lerp(22, 21, u)+3*v, math.degrees(arah_halus(s))+lerp(-86, -66, u)+54*v, lerp(17, 13, u)+1*v, 34, gt)
    return p
def p2():
    """perkenalan; petunjuk pertama: jilbab hijau mengintip dari jok belakang, lalu cepat bersembunyi"""
    buka(60, 260, ibu=True); tutup_set()
    def p(t):
        s = 140+LAJU*.8*t; M, st = mobil_di(s); lr = seg(t, 2.35, .22)*(1-seg(t, 2.95, .25)); dio(t, ngomong(t, .15, 1.75) if t < 2 else ngomong(t, 2.2, 3.4), rasa='nyengir' if t < 1.9 else 'senyum', naik=3+3*S(pi*seg(t, 1.75, .5)), mata='buka', lirik=(3.0*lr, 1.5*lr), kepala_rot=(-5+2*S(t*2.1), 2*S(t*1.4), 4+5*S(t*.9)+5*lr)); u = halus(t/3.6)
        z = lerp(-1.8, -1.44, halus((t-1.15)/.45)); z = lerp(z, -1.8, halus((t-2.30)/.20)); ibu_ngumpet(t, z, .10, mata='buka', naik=6)
        kamera(M, 0, (.35, -.62+.20*u, 2.80+.12*u), lerp(8.4, 4.1, halus(t/1.7)), math.degrees(belok(s))+lerp(62, 90, halus(t/1.8)), lerp(8, 5, u), lerp(38, 47, halus(t/1.7)))
    return p
def p3():
    """kado promo berjatuhan di trotoar dan spanduk PROMO terbentang; kamera memutari mobil"""
    s0 = 232; buka(150, 390, kosong=[(150, 390, -1)], median=False)
    H['k'] = [(kado(c, p_, r), s0+x, o, a) for c, p_, r, x, o, a in (('#E23B34', '#FFD95A', 1.2, 22, 14.4, 1.0), ('#2F8FD0', '#FFFFFF', 1.0, 27, 1.0, 1.5), ('#FFC83D', '#E23B34', 1.3, 33, 14.2, 2.0), ('#35A66B', '#FFF3D0', 1.0, 46, 1.0, 2.4), ('#E23B34', '#FFFFFF', 1.3, 52, 14.4, 2.75), ('#7A55C7', '#FFD95A', 1.0, 58, .6, 3.0), ('#FFC83D', '#FFFFFF', 1.1, 63, 14.8, 3.2), ('#2F8FD0', '#FFD95A', 1.2, 69, 14.2, 3.45), ('#E23B34', '#FFD95A', 1.0, 72, 1.0, 3.7))]
    H['sp'] = []
    for x, a in ((74, 3.05),): g = empty(); box((11.4, .20, 2.6), (0, 0, 0), mat('#E23B34', .9), g, 0); q = huruf('PROMO', 2.1, '#FFF7E0', '#C9A23A', .05); q.parent = g; q.location = (0, -.16, .55); [cyl(.16, 9.4, (x_, 0, -6.8), mat('#1F3A4A', .9), g, 0, n=10) for x_ in (-5.7, 5.7)]; H['sp'].append((g, s0+x, a))
    tutup_set()
    def p(t):
        s = s0+LAJU*t; M, st = mobil_di(s); dio(t, ngomong(t, .2, 2.7) if t < 2.9 else ngomong(t, 3.2, 4.3, 'teriak', 'a', 2.6))
        for g, sk, o, a in H['k']: y = jatuh_(t, a); taruh(g, sk, o, .16+16*y, sk % 3); g.scale = (1+.12*S(pi*seg(t, a+.38, .22)),)*2+(1-.18*S(pi*seg(t, a+.38, .22)),); g.hide_render = t < a
        for g, sk, a in H['sp']: taruh(g, sk, 6.7, lerp(-9, 6.8, timbul(t, a, .45)))
        u = halus(t/4.6); kamera(M, 0, (1.0, 2.5, 10.6), lerp(38, 35, u), math.degrees(arah_halus(s))+lerp(34, -24, u), lerp(9, 15, u), 34)
    return p
def p4():
    buka(290, 480, median=False); tutup_set()
    def p(t):
        s = 370+LAJU*.8*t; M, st = mobil_di(s); u = halus(t/2.3); w = seg(t, 1.05, .28)*(1-seg(t, 2.15, .25)); k = dict(mata='buka' if w < .5 else 'senang', naik=3, kepala_rot=(-4, 0, lerp(4, -66, halus(t/.9))))
        if w: k.update(ki=tuple(lerp(a, b, halus(w)) for a, b in zip(SOP['ki'], (-.30, -.62, 1.30))), siku_ki=(-1, .1, -.4), bentuk_ki='tunjuk')
        dio(t, ngomong(t, .2, 1.1) if t < 1.2 else ngomong(t, 1.3, 1.8, 'a', 'u'), **k); kamera(M, 0, (.32, -.72, 2.66), lerp(4.7, 4.1, u), math.degrees(belok(s))+lerp(4, 16, u), lerp(5, 7, u), 40)
    return p
def p5():
    s0 = 396; sJ = s0+LAJU*.75*1.45+10; buka(330, 530, kosong=[(330, 530, -1)], terbuka=[(sJ-16, sJ+16)], median=False); H['e'] = [huruf(q, z, '#FFC21F', '#B26A00', .7) for q, z in (('10', 6.4), ('JUTA', 4.4))]; H['kn'] = [coin((0, 0, 0), .55, None, (90, 0, 0), .14, None) for _ in range(16)]; R = random.Random(3); H['rk'] = [(R.uniform(-9, 9), R.uniform(12.6, 17.5), R.uniform(0, 1.1), R.uniform(4, 9)) for _ in range(16)]; tutup_set()
    def p(t):
        s = s0+LAJU*.75*t; M, st = mobil_di(s); dio(t, ngomong(t, .25, 2.2), kepala_rot=(-5, 0, lerp(4, 26, seg(t, 1.4, .3))), mata='lebar' if t > 1.4 else 'buka', naik=4 if t > 1.4 else 2)
        for o, z, a, d in zip(H['e'], (4.6, .2), (1.42, 1.26), (0, 0)): y = jatuh_(t, a, .34); taruh(o, sJ, 15.0, z+15*y, -pi/2+.55+pi/2+.35); o.hide_render = t < a
        for c, (x, o, a, w) in zip(H['kn'], H['rk']): y = 15-((t-1.35-a*.6)*13); taruh(c, sJ+x, o, max(.4, y), 0); c.rotation_euler = (pi/2 if y > .3 else 0, t*w if y > .3 else 0, w); c.hide_render = t < 1.3 or y > 14.9
        u = halus(t/2.4); kamera(M, 0, (lerp(2, 4.5, u), lerp(1, 3.0, u), lerp(2.6, 5.4, u)), lerp(17, 29, u), math.degrees(arah_halus(s))+lerp(52, 36, u), lerp(5, 7, u), 34)
    return p
def p6():
    """empat papan cicilan menghadang jalan; Sigra menabraknya satu per satu, yang keempat tepat di kata 4 bulan"""
    s0 = 470; TB = (3.0, 3.64, 4.28, 4.92); buka(400, 680, kosong=[(462, 590, 2), (400, 680, -1)], terbuka=[(500, 590)]); H['g'] = []; R = random.Random(6)
    for i, tb in enumerate(TB):
        c = ('#2F8FD0', '#35A66B', '#F08A1D', '#E23B34')[i]; g = empty(); K_ = []
        for a in range(5):
            for b in range(3): K_.append((box((2.06, .55, 1.56), (-4.2+2.1*a, 0, .85+1.6*b), mat(c if (a+b) % 2 else ('#3F9FE0', '#43B87A', '#FF9C33', '#F25248')[i], .9), g, 0), -4.2+2.1*a, .85+1.6*b, R.uniform(8, 20), R.uniform(-3, 3), R.uniform(4, 12), R.uniform(-6, 6)))
        q = huruf(f'BULAN {i+1}', 2.1, '#FFF7E0', '#D8CDB8', .16); q.parent = g; q.location = (0, -.42, 1.75); H['g'].append((g, q, K_, s0+LAJU*tb+4.4, .7+i*.28, tb))
    tutup_set()
    def p(t):
        s = s0+LAJU*t; M, st = mobil_di(s); dio(t, ngomong(t, .2, 4.2) if t < 4.4 else ngomong(t, 4.9, 5.9, 'teriak', 'a', 2.4), mata='senang' if 4.2 < t < 4.9 else 'buka')
        for g, q, K_, sg_, a, tb in H['g']:
            taruh(g, sg_, 6.7, lerp(-5.6, 0, timbul(t, a, .45))); e = t-tb; [setattr(o, 'hide_render', t < a or e > 1.5) for o in (q, *(k[0] for k in K_))]
            if e > 0:
                for o, x, z, v, w, up, r in K_: y = z+up*e-13*e*e; h_ = e if y > .3 else (up+math.sqrt(up*up+52*max(0, z-.3)))/26; o.location = (x+w*h_+x*.5*h_, v*h_, max(.3, y)); o.rotation_euler = (r*h_, r*.7*h_, w*h_)
                q.location = (0, -.42+15*e, 1.75+13*e-11*e*e); q.rotation_euler = (5.5*e, .6*e, 0)
        gt = Vector((0, 0, .11*sum(math.exp(-8*(t-tb))*S(46*(t-tb)) for tb in TB if t > tb))); u = halus(t/2.8); v = halus((t-4.0)/2.6); kamera(M, 0, (lerp(1, 5.5, u)-6.0*v, lerp(0, 1.2, u), lerp(1.6, 3.4, u)), lerp(16, 24, u)-3*v, math.degrees(arah_halus(s))+lerp(4, -66, u)+88*v, lerp(14, 17, u)-2*v, 34, gt)
    return p
def p7():
    """hujan; pengendara motor berteduh di bawah jembatan penyeberangan, Sigra melaju terus"""
    s0 = 640; sj = s0+LAJU*3.7; G_, BT = '#B8566A', '#C77A88'
    def set_(K):
        M = M_(sj); K.kotak(M, (5.0, 2*(B.L+5.8), .8), (0, -1.2, 11), '#8E9AA3'); K.kotak(M, (6.4, 2*(B.L+6.6), .3), (0, -1.2, 16.2), G_); [B.pagar(K, M@B.T_(x, 0, 0, pi/2), -B.L-4, B.L+4, 0, 11.8, 1.7, BT, 1.0) for x in (-2.4, 2.4)]; [K.kotak(M, (.22, .22, 4.6), (x, y, 11.8), G_) for x in (-2.4, 2.4) for y in range(-16, 17, 4)]
        [K.kotak(M, (2.4, 1.2, 11), (0, y, 0), '#7B8891') for y in (-B.L-6.6, B.L+2.2)]; K.kotak(M, (.3, 17, 2.2), (-2.7, B.L-5.5, 12.4), '#E23B34'); B.tulis(M@B.T_(-2.88, B.L-5.5, 0, -pi/2), 'PROMO AKHIR TAHUN', 1.25, 0, 0, 13.0, '#FFF6E2', .05)
        for sg in (1,):
            for i in range(15): K.kotak(M, (.9, 2.6, .25), (sg*(3+.85*i), sg*(B.L+4.4), 11-.72*i), '#A3AEB4')
        for x, y, c, h_, m in ((-1.9, B.L-1.7, '#E7B02B', '#C9382F', '#C9382F'), (.2, B.L-1.9, '#3C78C2', '#F3F3F0', '#2C6FB0'), (2.1, B.L-1.6, '#C7503F', '#2B2F36', '#2F3D4D'), (-3.4, B.L+1.8, '#4E9B6B', '#E9E4D6', None), (3.2, B.L+1.6, '#8A5BB5', '#E0A93A', None)): orang_neduh(K, M@Matrix.Translation((x, y, .22 if y > B.L else 0))@Matrix.Rotation(-pi/2 if m else 0, 4, 'Z'), c, h_, m)
    buka(560, 790, 'hujan', '#7E95A8', kosong=[(560, 790, -1)], terbuka=[(sj-24, sj+20)], median=False, set_=set_); tutup_set()
    def p(t):
        s = s0+LAJU*t; M, st = mobil_di(s); dio(t, ngomong(t, .3, 1.3) if t < 1.6 else ngomong(t, 2.2, 2.9) if t < 3 else ngomong(t, 3.4, 4.9)); hujan(t, Matrix.Translation(M.translation), 230, 20); u = halus(t/3.4); v = halus((t-1.2)/3.9)
        kamera(M, 0, (1.2+1.5*v, 1.6*v, 1.5+2.0*v), lerp(34, 23, u), math.degrees(arah_halus(s))+lerp(-62, -40, u)+lerp(0, 88, v), lerp(48, 24, u)-13*v, 36)
    return p
def p8():
    """kabin hangat; petunjuk kedua: tangan Ibu mengambil keripik; petunjuk ketiga: anak membuka satu mata dan melirik"""
    buka(760, 960, 'kabin_hujan', '#8CA2B2', anak=True, ibu=True); k_ = H['kp'] = empty(); k_.parent = H['G']; box((.16, .10, .22), (0, 0, 0), mat('#E23B34', .5), k_, 0); box((.165, .105, .07), (0, 0, .07), mat('#FFC83D', .5), k_, 0); selang([Vector((.10, .02, -.62)), Vector((.07, .02, -.36)), Vector((.02, .01, -.17))], [.062, .055, .044], mat('#EFE3C8', .8), k_, 10); selang([Vector((.02, .01, -.18)), Vector((.0, .0, -.13)), Vector((.0, -.03, -.07)), Vector((.0, -.05, -.02))], [.036, .046, .044, .022], mat('#B97F58', .6), k_, 10); tutup_set()
    def p(t):
        s = 800+LAJU*.8*t; M, st = mobil_di(s); hujan(t, Matrix.Translation(M.translation), 130, 18); b = S(t*5.2)*seg(t, 3.4, .3)*(1-seg(t, 5.1, .4)); dio(t, ngomong(t, .2, .6) if t < .7 else ngomong(t, .8, 2.1) if t < 2.2 else ngomong(t, 2.7, 3.2) if t < 3.3 else ngomong(t, 3.5, 4.7) if t < 4.9 else ngomong(t, 5.2, 6.7), kepala_rot=(-4, 5*b, 4+4*S(t*.7)), mata='senang' if 2.6 < t < 4.9 else 'buka', naik=3)
        w = halus((t-5.75)/.22)*(1-halus((t-6.75)/.2)); z = .012*S(t*1.6); pasang_pose(H['A'], dict(SOP, mata='intip' if w > .5 else 'senang', lirik=(4*w, 0), naik=4*w, alis=0, kepala_rot=(16+2*S(t*1.6)-8*w, 13-6*w, -8+16*w), ki=(-.12, -.34, .86), ka=(.12, -.34, .86), pinggul=(0, 0, z), keringat=0), 1 if w > .5 else .12, [('diam', 1)]); polos(H['A'])
        n = halus((t-1.35)/.35)*(1-halus((t-2.45)/.30)); m = halus((t-5.35)/.45); g = S(t*22)*.03*n*(1.75 < t < 2.4)
        I = ibu_ngumpet(t, lerp(-1.25, -.52, m)+.05*m*S(t*7), .46, -.80, naik=6, mata='buka' if m > 0 else 'senang'); k_.location = (-.40, .24, lerp(.80, 1.20, n)+g); k_.rotation_euler = (0, .15+g*3, pi/2); k_.scale = (1 if .01 < n else .001,)*3
        u = halus(t/4.6); v = halus((t-4.7)/1.1); kamera(M, 0, (lerp(.35, -.85, v), lerp(-.42, .16, v), 2.98-.40*v), lerp(4.8, 4.4, u)+.6*v, math.degrees(belok(s))+lerp(76, 88, u)+2*v, lerp(9, 7, u)-3.5*v, lerp(47, 57, v))
    return p
TIDUR = ()
def lembar(tgl):
    """satu lembar kalender Desember; koordinat (kiri-kanan, atas-bawah, tebal) dalam -.5...5"""
    V, F, I_ = [], [], []; mt = [mat(c, .85) for c in ('#FBF7EC', '#D3202C', '#22303C')]
    def kisi(y0, y1, w, m, nx=10, ny=10):
        k = len(V); V.extend(((-.5+x/nx), y0+(y1-y0)*y/ny, w) for y in range(ny+1) for x in range(nx+1))
        for y in range(ny):
            for x in range(nx): a = k+y*(nx+1)+x; F.append((a, a+1, a+nx+2, a+nx+1)); I_.append(m)
    def tulis(q, uk, x, y, m):
        o = huruf(q, uk*10, '#22303C', '#22303C', .04); k = len(V); V.extend((v.co.x/10+x, v.co.z/10+y, .014-.03*v.co.y) for v in o.data.vertices)
        for f in o.data.polygons: F.append(tuple(k+a for a in f.vertices)); I_.append(m)
        bpy.data.objects.remove(o)
    kisi(-.5, .5, 0, 0); kisi(.24, .5, .008, 1); tulis('DES', .22, 0, .30, 0); tulis(str(tgl), .56, 0, -.27, 2)
    me = bpy.data.meshes.new('lembar'); me.from_pydata(V, [], F); [me.materials.append(m) for m in mt]; [setattr(f, 'material_index', a) for f, a in zip(me.polygons, I_)]; o = bpy.data.objects.new('lembar', me); bpy.context.scene.collection.objects.link(o); return o, [Vector(v) for v in V]
def p9():
    """senja di depan masjid kubah emas; lembar kalender Desember beterbangan, satu menempel di kaca depan lalu disapu wiper tepat di kata Belum"""
    from mobil_sigra import titik as kaca_; import mobil_sigra
    s0 = 1036; buka(920, 1150, 'senja', '#F3A97C', kosong=[(940, 1085, -1), (940, 1085, 2)], median=False); R = random.Random(12); G = H['G']; H['lb'] = []
    for i in range(30): o, _ = lembar((28, 29, 30, 31)[i % 4]); sg = 1 if i % 2 else -1; H['lb'].append((o, i*.12-1.1+R.uniform(0, .1), sg*R.uniform(1.7, 4.2), R.uniform(1.2, 5.4), R.uniform(3, 7), R.uniform(0, 6), R.uniform(1.05, 1.45)))
    U, HV = lembar(31); U.parent = G; wp = [o for o in G.children if o.get('wiper')]; [setattr(o, 'hide_render', True) for o in wp]; mh = mat('#15171B', .5); H['wp'] = []; tutup_set()
    Kc = lambda a, y, o: Vector(kaca_('t', a, abs(y), o, 1 if y >= 0 else -1)[0])
    tempel_ = [Kc(.62-.40*v.y, -.33+.44*v.x, .030+.5*max(0, v.z)) for v in HV]; T1, T2 = 1.42, 2.44
    def sapu(P, sudut, L=.63): return [Kc(P[0]-.84*L*u*S(sudut), P[1]+L*u*Co(sudut), .016) for u in np.linspace(0, 1, 15)]
    def p(t):
        s = s0+LAJU*t; M, st = mobil_di(s); kena = seg(t, T1, .10)*(1-seg(t, 1.95, .3)); lp = t > T2+.10
        dio(t, ngomong(t, .25, 2.0) if t < 2.2 else ngomong(t, 2.5, 3.3, 'teriak', 'u'), rasa='o' if kena > .2 else 'nyengir' if lp else 'senyum', mata='lebar' if kena > .2 else 'buka', alis=.45 if lp else -.5*kena, naik=3+5*kena, lirik=(0, 2.5*seg(t, .8, .3)*(1-seg(t, T1, .1))), kepala_rot=(-4-6*kena, 0, 4+(11*S((t-2.5)*7.5)*(1-seg(t, 3.3, .3)) if t > 2.5 else 0)))
        for o, a, y, z, w, f, k in H['lb']: e = t-a; o.hide_render = not 0 < e < 2.6; o.matrix_world = M@Matrix.Translation((17-11*e, y+.5*S(e*4+f), z+.45*S(e*5+f)))@Matrix.Rotation(w*e*.7+f, 4, 'Z')@Matrix.Rotation(.9*S(w*e+f), 4, 'X')@Matrix.Rotation(pi/2, 4, 'X')@Matrix.Scale(k, 4)
        # lembar utama: terbang -> menempel -> tersapu ke samping
        c = Kc(.62, -.33, .03); u = cl((t-.55)/(T1-.55)); e = max(0, t-T2); r = Matrix.Rotation(pi/2, 4, 'Z')@Matrix.Rotation(pi/2, 4, 'X')
        if e > 0: X = Matrix.Translation(c+Vector((-.5*e, -2.6*e, .9*e-.2*e*e)))@Matrix.Rotation(7*e, 4, 'X')@Matrix.Rotation(3*e, 4, 'Z')@r
        else: X = Matrix.Translation(c+Vector((1.25*(1-u)+.3*S(pi*u), .95*(1-u)+.12*S(8*u)*(1-u), 1.15*(1-u)**1.4)))@Matrix.Rotation(7*(1-u), 4, 'Y')@Matrix.Rotation(2.5*(1-u), 4, 'X')@r
        k = seg(t, T1-.09, .09) if e <= 0 else 1-seg(t, T2, .10); fl = .012*S(t*31)*(T1 < t < T2)
        for v, hv, q in zip(U.data.vertices, HV, tempel_): v.co = (X@Vector((hv.x*.46, hv.y*.52, hv.z*.4))).lerp(q+Vector((fl*(hv.y+.5)*.6, 0, fl*(hv.y+.5))), k)
        U.data.update(); U.hide_render = t < .55 or e > .9
        th = lerp(.25, 1.72, halus((t-2.30)/.26)) if t < 2.60 else lerp(1.72, .25, halus((t-2.62)/.34)); [bpy.data.objects.remove(o) for o in H['wp']]; H['wp'] = []
        for P in ((.955, -.42), (.985, .10)): T = sapu(P, th*(1 if P[1] < 0 else .97)); H['wp'] += [mobil_sigra.selang(T, [.0085]*4+[.0065]*11, mh, G)]
        w = halus(t/1.35); kamera(M, 0, (lerp(1.0, .35, w), lerp(.6, -.52, w), lerp(3.7, 2.88, w)), lerp(19, 4.3, w), math.degrees(arah_halus(s))*(1-w)+math.degrees(belok(s))*w+lerp(48, 88, w), lerp(5, 6, w), lerp(36, 46, w), Vector((0, 0, .03*math.exp(-9*(t-T1))*S(50*(t-T1)) if t > T1 else 0)))
    return p
def p10():
    """hitung mundur: angka raksasa meledak saat mobil lewat, lalu kembang api"""
    s0 = 1052; T_ = (2.54, 3.62, 4.64, 5.24); buka(980, 1230, 'malam', '#23305A', kosong=[(1080, 1140, 2)], terbuka=[(1080, 1140)]); H['a'] = [huruf(c, 9.6, k, k2, .7) for c, k, k2 in (('3', '#FFC21F', '#B26A00'), ('2', '#FF8A1F', '#9A3F00'), ('1', '#F23B2F', '#7E1414'))]; H['sa'] = [s0+LAJU*(q+d)+5.2 for q, d in zip(T_, (.62, .62, .50))]; tutup_set(); [setattr(l, 'energy', l.energy*3.2) for l in bpy.data.lights if l.name.startswith('kabin')]
    def p(t):
        s = s0+LAJU*t; M, st = mobil_di(s); jm = seg(t, .55, .25)*(1-seg(t, 1.75, .25)); pn = t < 5.2; dio(t, ngomong(t, .3, 1.9) if t < 2.2 else ngomong(t, *next(((a, a+.45) for a in T_ if a <= t < a+.6), (9, 9.5)), 'teriak', 'i', 1.4), rasa='panik' if pn else 'tawa', mata='lebar' if pn else 'senang', alis=-.85 if pn else 0, naik=5, keringat=3 if pn else 0, lirik=(3*S(t*5.5)*(1-jm), -2.5*jm), kepala_rot=(-4+7*jm, 1.5*S(t*13)*(t > 2.4), 4+(7*S(t*2.6) if t < 2.4 else 5*S(t*9))), condong=(-2*seg(t, 2.2, .3), 0, 0)); muka = t < 2.36 or 3.98 <= t < 4.58
        for o, sa, a in zip(H['a'], H['sa'], T_): v = timbul(t, a-.10, .32); q = s+3.6-sa; e_ = max(0, q/LAJU); taruh(o, sa+q*1.1*(q > 0), LAJUR, .05+(9*e_+4*S(min(1.5, 5*e_)))*(q > 0), sk=max(.001, v*(1-cl(e_/.42)))); o.rotation_euler[0] = -5*e_; o.rotation_euler[2] += 3.5*e_; o.hide_render = t < a-.10 or e_ > .42 or muka
        for i, (a, x, y, z, c) in enumerate(((5.24, 26, 9, 21, '#FFD95A'), (5.45, 34, -9, 25, '#FF6A5A'), (5.75, 22, -3, 27, '#7FE0FF'), (6.05, 38, 6, 22, '#FFF1C0'))): pp, h_ = titik_jalan(s0+LAJU*5.2+x, y); kembang(t, pp+Vector((0, 0, z)), a, c)
        if muka: w = halus(t/2.4) if t < 3 else 1+.6*seg(t, 3.98, .6); kamera(M, 0, (.35, -.60, 2.86), lerp(4.7, 3.8, w), math.degrees(belok(s))+lerp(70, 90, min(w, 1)), 5, 46); return
        u = halus(t/2.4); v = halus((t-4.7)/1.6); kamera(M, 0, (lerp(1, 5, u), 0, lerp(1.6, 3.2, u)+3.4*v), lerp(15, 21, u)+3*v, math.degrees(arah_halus(s))+lerp(-34, -80, u)-12*v, lerp(20, 10, u)-5*v, 32)
    return p
def p11():
    """tiga mobil berjejer"""
    s0 = 1150; buka(960, 1290, kosong=[(1120, 1290, 2), (1125, 1290, -1)], terbuka=[(1100, 1290)], median=False)
    from mobil_ayla import ayla; from mobil_rocky import rocky
    n0 = set(bpy.data.materials.keys()); A = ayla((0, 0, 0), 0, CMB); R_ = rocky((0, 0, 0), 0, CMB)
    for m in bpy.data.materials:
        if m.name not in n0: m['mobil'] = 1
    [bayangan(g) for g in (A, R_)]; H['mobil'] += [A, R_]; tutup_set()
    def p(t):
        s = s0+LAJU*.8*t; M, st = mobil_di(s, None, 4.05); mobil_di(s-lerp(24, 10.5, halus(t/1.6)), A, 9.4); mobil_di(s-lerp(38, 21, halus((t-.3)/1.8)), R_, 4.05); dio(t, ngomong(t, .2, 3.05) if t < 3.3 else ngomong(t, 3.55, 5.95), rasa='tawa'); u = halus(t/5); kamera(M, 0, (-2.6, .9, 1.6), lerp(19, 22, u), math.degrees(arah_halus(s))+lerp(112, 66, u), lerp(16, 20, u), 34)
    return p
def p12():
    """Ibu muncul dari jok belakang"""
    buka(1140, 1330, ibu=True); tutup_set()
    def p(t):
        s = 1215+LAJU*.7*t; M, st = mobil_di(s); v = halus((t-1.2)/.38); w = seg(t, 2.9, .22); I = H['I']; z = lerp(-1.9, 0, v)+.05*S(pi*seg(t, 1.5, .3)); lm = v*(1-halus((t-4.1)/.7)); I.G.location.z = .65-.735/CS+z*.75/CMB*1.0
        aksi(I, dict(SOP, naik=4, keringat=0, kepala_rot=(-6, 4*S(t*5)*v, 8), mata='senang', ki=(-.12, -.40, .92), ka=(lerp(.14, .40, lm)+.03*S(t*9)*lm, -.42, lerp(.90, 1.50, lm)), siku_ka=(1, .2, -.5), bentuk_ka='buka'), t, ngomong(t, 1.45, 3.0) if t < 3.05 else [('tawa', 1)], mata=False); lantai(I)
        if t < 1.2: [(setattr(o, 'hide_render', True), H['lantai'].add(o.name)) for o in I.G.children_recursive if not o.hide_render]                    # belum waktunya: benar-benar tak terlihat
        dio(t, [('senyum', 1)] if t < 1.5 else [('teriak', 1.1*w), ('senyum', 1-w)] if t < 3.6 else ngomong(t, 3.62, 3.95, 'teriak', 'a', 1.4) if t < 4.1 else ngomong(t, 4.2, 5.45, 'a', 'u'), mata='buka' if t < 1.5 else 'lebar', naik=lerp(2, 10, w), rasa='o' if t > 2.9 else 'senyum', alis=-.75*w, keringat=3 if w > .5 else 0, kepala_rot=(-4-7*w, 0, lerp(4, 24, halus((t-1.7)/.4))-24*w+3*S(t*30)*w*(t < 3.4)), lirik=(lerp(0, .8, seg(t, 1.7, .3))*(1-w), 0)); u = halus(t/1.2)
        kamera(M, 0, (.15, -.22, 2.98), lerp(4.3, 4.5, u), math.degrees(belok(s))+lerp(82, 92, u), 7, 45)
    return p
def mulai(n): p = globals()[n](); H['pose'] = p; return p
def pose_(t):
    H['pose'](t); HD or (tooni(bening='semua'), cerahkan()); lampu_belakang()
def lampu_belakang():
    """dari depan mobil, lampu belakang disembunyikan supaya merahnya tidak mengintip lewat kabin"""
    bpy.context.view_layer.update(); G = H['G']; Gi = G.matrix_world.inverted()
    if 'lampu_blk' not in H: H['lampu_blk'] = [o for o in G.children_recursive if o.type == 'MESH' and o.data.materials and o.data.materials[0] and ('nyala' in o.data.materials[0].name or 'merah' in o.data.materials[0].name) and max((Gi@o.matrix_world@Vector(q)).x for q in o.bound_box) < -1.2]
    c = Gi@bpy.context.scene.camera.matrix_world.translation; b = c.x > 1.5 and abs(c.y) < .6*c.x
    for o in H['lampu_blk']: o.hide_render = b
def simpan(f, sk, spp): r = bpy.context.scene.render; bpy.context.scene.cycles.samples = spp; r.resolution_x, r.resolution_y, r.resolution_percentage = round(1080*sk), round(1920*sk), 100; r.filepath = f; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    e = os.path.abspath(ARG[1]); os.makedirs(e, exist_ok=True); sk = float(ARG[3]) if len(ARG) > 3 else .4; spp = int(ARG[4]) if len(ARG) > 4 else 6
    if ARG[0] == 'uji':
        n0 = None
        for x in ARG[2].split(','):
            n, d = x.split(':'); t0 = time.time()
            if n != n0: mulai(n); n0 = n; bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 1
            pose_(float(d)); t1 = time.time(); simpan(f'{e}/{n}_{float(d):05.2f}.png', sk, spp); print('OK', x, round(t1-t0, 1), round(time.time()-t1, 1), flush=True)
    else:
        lc = int(os.environ.get('LONCAT', '1'))                            # 2 = hanya frame genap (cek gerakan)
        for n in ARG[2].split(','):
            d = f'{e}/{n}'; os.makedirs(d, exist_ok=True); a, b = WAKTU[n]; L_ = range(0, round(b*30)-round(a*30), lc); buka_ = False
            for f in L_:
                q = f'{d}/{f:04d}.png'
                if os.path.exists(q): continue
                try: os.close(os.open(q+'.kunci', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                if os.path.exists(q): os.remove(q+'.kunci'); continue
                if not buka_: mulai(n); buka_ = True; bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 1
                t0 = time.time(); pose_(f/30); c = bpy.context.scene.camera; print('G', n, f, *(round(v, 4) for v in (*c.location, *(H['G'].matrix_world.inverted()@c.location), *c.rotation_euler, c.data.lens)), flush=True)
                simpan(q+f'.{os.getpid()}.tmp.png', sk, spp); os.replace(q+f'.{os.getpid()}.tmp.png', q); os.remove(q+'.kunci'); print('T', round(time.time()-t0, 1), flush=True)
