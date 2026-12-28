"""Draf gambar "Untung Sudah Beli Mobil".
python ibu_draf.py <folder> <adegan,...> [skala] [sampel]
belakang/kanan = pemandangan kaca (buat dulu); 1 Dio menyetir senja, 2 tetangga menyindir, 3 malam hujan bersama Ibu,
4 Dio dan Ibu dari depan, 5 kamera naik, 6 dari atas"""
import sys, os
ARG = sys.argv[1:]; sys.argv = ['x']
import kota_gerak as KG
from kota_gerak import *
import kota_listrik as KL
import mobil_dalam as DALAM
from mobil_dalam import kabin, sabuk, tangan_di, XD, XP, SET
CMB = 2.1

def jalur_x(x): return 26*(1-Co(x/78))                                       # sumbu jalan: lurus di mobil, melengkung di kejauhan
def pita_jalan(a, b, z, m, za=None, x0=-150, x1=150, n=200, gel=0, f=.5):
    V = []
    for i in range(n+1):
        x = lerp(x0, x1, i/n); y = jalur_x(x); g = gel*(S(x*.21)+.6*S(x*.47+1)); V += [(x, y+a+g*(a > 14), z if za is None else za), (x, y+b+g, z)]
    return mesh(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], m, None, 180)
def air_laut():
    m = bpy.data.materials.new('laut'); m.use_nodes = True; t = m.node_tree; L = t.links.new; b = t.nodes['Principled BSDF']; c = t.nodes.new('ShaderNodeTexCoord'); at = t.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'dalam'; r = t.nodes.new('ShaderNodeValToRGB'); L(at.outputs['Fac'], r.inputs[0]); e = r.color_ramp
    e.elements[0].position = 0; e.elements[0].color = (*lin('#8FE3D6'), 1); e.elements[1].position = 1; e.elements[1].color = (*lin('#1C5C8C'), 1); e.elements.new(.18).color = (*lin('#45C4C6'), 1); e.elements.new(.5).color = (*lin('#2388AE'), 1); L(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .16
    n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 5; q = t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .35; q.inputs['Distance'].default_value = .5; L(c.outputs['Object'], n.inputs['Vector']); L(n.outputs[0], q.inputs['Height']); L(q.outputs[0], b.inputs['Normal']); return m
def kelapa(loc, s=1, seed=0):
    """pohon kelapa melengkung ke arah laut"""
    g = empty(loc, 0, s); R = random.Random(seed); T = R.uniform(5.2, 6.6); c = R.uniform(.8, 1.8); P = [Vector((R.uniform(-.1, .1)*0+.3*S(seed)*u, c*u*u, T*u)) for u in (k/12 for k in range(13))]; selang(P, [.20*(1-.45*k/12) for k in range(13)], mat('#9C7B57', .9), g, 10); O = P[-1]
    [ball(.17, O+Vector((.24*Co(a), .24*S(a), -.12)), mat('#7A9A3C', .5), g, 2) for a in (0, 2.1, 4.2)]; D = [mat(q, .55, 0, .1) for q in ('#4E9A3F', '#3C8436', '#6BB04A')]
    for i in range(13):
        a = i*2.4+R.uniform(-.2, .2); L = R.uniform(2.3, 3.0); h = R.uniform(.5, 1.2); C = [O+Vector((Co(a)*L*u, S(a)*L*u, h*S(u*2.0)*1.1-1.7*u*u)) for u in (k/14 for k in range(15))]; nn = Vector((-S(a), Co(a), 0)); V = []
        for k, p in enumerate(C): w = .52*S(pi*min(1, .12+k/14*.88))**.7; V += [p+nn*w-Vector((0, 0, .22*w)), p+Vector((0, 0, .06)), p-nn*w-Vector((0, 0, .22*w))]
        mesh(V, [q for k in range(14) for q in ((3*k, 3*k+1, 3*k+4, 3*k+3), (3*k+1, 3*k+2, 3*k+5, 3*k+4))], D[i % 3], g, 180)
def langit_laut(malam=False):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; t = w.node_tree; L = t.links.new; b = t.nodes['Background']; g = t.nodes.new('ShaderNodeTexCoord'); x = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); L(g.outputs['Generated'], x.inputs[0]); L(x.outputs[2], r.inputs[0]); L(r.outputs[0], b.inputs[0]); e = r.color_ramp
    for i, (p, c) in enumerate(((0, '#FFC48A'), (.05, '#FFB07A'), (.14, '#F79A8E'), (.30, '#C79BC4'), (.62, '#7FA3DC'))): q = e.elements[i] if i < 2 else e.elements.new(p); q.position = p; q.color = (*lin(c), 1)
    b.inputs[1].default_value = .95
def pantai(mobil=True, dekat=True):
    langit_laut(); l = bpy.data.lights.new('m', 'SUN'); l.energy = 3.4; l.angle = math.radians(2.5); l.color = lin('#FFC58C'); o = bpy.data.objects.new('m', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector((-.62, .62, .48)).to_track_quat('Z', 'Y').to_euler()
    pt = mat('#F5F6F8', .7); pita_jalan(-160, -4.5, -.02, mat('#8FBE6E', .95)); pita_jalan(-4.6, 4.6, 0, mat('#59606C', .85)); [pita_jalan(q-.07, q+.07, .012, pt) for q in (-4.15, 4.15)]; pita_jalan(4.5, 7.2, .02, mat('#D9D0C0', .85)); pita_jalan(7.2, 15.2, -.35, mat('#F6DFB4', .95), .02, gel=.55)
    for x in range(-147, 148, 6): y = jalur_x(x); a = math.degrees(math.atan((jalur_x(x+.1)-y)/.1)); box((2.6, .16, .012), (x, y, .004), pt, None, 0).rotation_euler[2] = math.radians(a)
    m = air_laut(); n, k = 200, 40; V, W2 = [], []
    for i in range(n+1):
        x = lerp(-150, 150, i/n); y = jalur_x(x)+14.0+.9*S(x*.17)+.4*S(x*.43)
        for j in range(k+1): u = j/k; V.append((x, y+230*u**2.6, -.30)); W2.append(min(1, 230*u**2.6/42))
    q = mesh(V, [(i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1) for i in range(n) for j in range(k)], m, None, 180); at = q.data.attributes.new('dalam', 'FLOAT', 'POINT'); [setattr(at.data[i], 'value', v) for i, v in enumerate(W2)]
    bs = mat('#FFFFFF', .6, emit=.15)
    for d, w, f in ((14.0, .55, 0), (17.4, .32, 1.3), (21.5, .22, 2.9)):                                                   # buih ombak
        V = [];
        for i in range(401): x = lerp(-150, 150, i/400); y = jalur_x(x)+d+.9*S(x*.17)+.4*S(x*.43)+(f > 0)*.5*S(x*.31+f*3); h = w*(.55+.45*S(x*.6+f*2)*(1 if f else .4))*(1 if f == 0 else max(0, S(x*.11+f*4))**.5 if S(x*.11+f*4) > 0 else 0); V += [(x, y-h, -.27), (x, y+h, -.27)]
        mesh(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(400)], bs, None, 180)
    R = random.Random(8)
    for i, x in enumerate(range(-120, 121, 11)): x += R.uniform(-2, 2); abs(x) < 5 or kelapa((x, jalur_x(x)+R.uniform(8.2, 9.8), 0), R.uniform(.85, 1.12), i)
    for i in range(70): x = R.uniform(-130, 120); d = R.uniform(9, 60); tree((x, jalur_x(x)-d, 0), R.uniform(2, 3.4), None, R.choice(('leaf', 'leaf2')), i)
    for i in range(30): x = R.uniform(-90, 90); bush((x, jalur_x(x)-R.uniform(6, 8), 0), R.uniform(.7, 1.2), None)
    for x in range(-80, 81, 4): cyl(.09, .75, (x, jalur_x(x)+5.0, 0), pt, None, .02, n=16)
    for x, d, c in ((13, 10.6, '#F2545B'), (-15, 11.2, '#2C9BE5'), (24, 11, '#F2A93B')): y = jalur_x(x)+d; cyl(.05, 2.0, (x, y, -.2), pt, None, 0, n=12); cyl(1.35, .55, (x, y, 1.7), mat(c, .6), None, 0, n=10, r2=.05); box((.9, 1.9, .10), (x+1.5, y, -.05), mat('#FFFFFF', .8), None, .04)
    for x, d, r in ((-11, 30, 25), (19, 37, -35)): g = empty((x, jalur_x(x)+d, -.3), r); hull([(a, b, z) for a, b, z in ((-2.1, 0, .75), (2.3, 0, .8), (-1.5, .55, .55), (-1.5, -.55, .55), (1.4, .6, .55), (1.4, -.6, .55), (-1.2, 0, 0), (1.2, 0, 0))], mat('#F4F6F8', .5), g, .05); box((1.5, .7, .06), (0, 0, .57), mat('#C8763C', .7), g, .02); cyl(.05, 2.7, (.1, 0, .5), mat('#8A5A34', .7), g, 0, n=10); mesh([(.16, 0, .9), (1.7, 0, 1.0), (.16, 0, 3.1)], [(0, 1, 2)], mat('#FF7A59', .7), g)
    if not mobil: return
    G = ayla((0, -2.15, .0), 0, CMB, lights=.4); D = Tokoh('dio', (0, 0, 0), 0, 1.12); naik(D, G, .03, -.36, 1.08, 82); I = Emak('bergo', (0, 0, 0), 0, 1.12); naik(I, G, .03, .36, 1.04, 92); bpy.context.view_layer.update(); return G, D, I
def isi_mobil(G, e=30):
    for x, y, z, w in ((.62, 0, 1.18, 1.0),): l = lampu_titik((0, 0, 0), e, '#FFE3C2', .25); l.parent = G; l.location = (x, y, z); l.visible_camera = l.visible_glossy = l.visible_transmission = False
def rapikan(): bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'MESH' and not o.parent and max(o.dimensions) < .5 and (o.matrix_world@Vector(o.bound_box[0])).length < .6]
def pose_berdua(D, I):
    pasang_pose(D, dict(SOP, mata='senang', naik=3, alis=.2, keringat=0, kepala_rot=(-6, 0, 12)), 1, [('senyum', 1)]); polos(D)
    aksi(I, dict(SOP, naik=3, keringat=0, kepala_rot=(-6, 0, -10), mata='senang', ki=(-.12, -.40, .92), ka=(.12, -.40, .92)), 0, [('tawa', 1)], mata=False)
def di_kabin(f, malam):
    from PIL import ImageFilter as IF
    KL.ImageFilter = type('F', (), dict(GaussianBlur=staticmethod(lambda r: IF.GaussianBlur(0))))                          # aturan: tanpa blur
    if malam: kabin()
    else: KL.kabin_siang(f)
    D = Tokoh('dio', (XD, .05, 0), 0, K); k = dict(SET); q = dict(k)
    for s_, a in (('ki', 158), ('ka', 22)): r = math.radians(a); tangan_di(D, q, Vector((XD+.62*Co(r), -1.06, 1.36+.60*S(r))), s_); k[s_] = q[s_]
    sabuk(XD-.36, XD+.40, -.50, 1.92, 1.08, .055, '#8D96A5'); kam((.02, 0, 2.42), 4.1, 3, 0, 7.5); return D, k
def adegan_d(n, f):
    reset(); GERAK.clear(); TOKOH_.clear()
    if n in ('belakang', 'kanan'):
        pantai(False); camera((-20, -2.15, 4.2), 20, 90, 0, 30) if n == 'belakang' else camera((0, 12, 3.6), 14.5, 0, 0, 30); return 1500, 700
    if n == '1':
        D, k = di_kabin(f, False); k.update(kepala_rot=(3, 4, 8), mata='buka', alis=.9, naik=4, lirik=(2, 1), keringat=0); pasang_pose(D, k, 1, [('senyum', .7)])
        return 1080, 1920
    if n == '3':
        D, k = di_kabin(f, True); k.update(kepala_rot=(-2, 0, 6), mata='lebar', alis=.9, naik=8, keringat=3); pasang_pose(D, k, 1, [('kaget', .6)]); I = Emak('bergo', (XP+.12, 2.05, -.42), -8, K)
        aksi(I, dict(HH, mata='rapat', alis=.8, kepala_rot=(10, 14, 10), ki=(-.14, -.40, 1.02), ka=(.14, -.42, 1.06), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5)), 0, [('sedih', 1)], mata=False); selimut_ = box((1.5, .75, .52), (XP+.12, 1.62, .62), mat('#E9A0A8', .95), None, .2); R = random.Random(3)
        for _ in range(170): x, z, y = R.uniform(-2.4, 2.4), R.uniform(1.6, 4.4), R.uniform(3.9, 7); l = R.uniform(.16, .42); selang([Vector((x, y, z)), Vector((x+.10*l, y, z-l))], [.006]*2, mat('#CFE2FF', .3, emit=1.1), None, 5)
        return 1080, 1920
    if n == '2':
        jln(True); isi(); G = ayla((.7, 2.7, 0), -34, CK, lights=.3); D = Tokoh('dio', (-.05, -1.7, 0), 0, K); A = Emak('rol', (-1.75, -1.2, 0), 26, K); B = Kakek((1.7, -1.2, 0), -26, K); kam((0, 0, 2.95), 9.0, 5)
        aksi(D, dict(HH, alis=.9, naik=2, kepala_rot=(9, 0, 0), lirik=(0, -3), ki=(-.12, -.40, 1.02), ka=(.12, -.40, 1.02), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5)), 0, [('datar', 1)], mata=False)
        aksi(A, dict(HH, alis=-.6, kepala_rot=(0, 0, 4), ka=(.10, -.50, 1.42), siku_ka=(1, .1, -.6), bentuk_ka='kepal'), 0, [('tawa', 1)], mata=False); aksi(B, dict(HH, alis=-.8, kepala_rot=(0, 5, -6), ki=(-.46, -.42, 1.14), siku_ki=(-1, .1, -.5), bentuk_ki='buka'), 0, [('protes', .8)], mata=False); return 1080, 1920
    G, D, I = pantai(); isi_mobil(G); pose_berdua(D, I); rapikan()
    if n == '4': camera((0, -2.15, 2.0), 17, 90, 7, 62)
    if n == '5': camera((1.0, -.4, 1.2), 27, 74, 34, 50)
    if n == '6': camera((2.0, 7.0, 0), 44, 90, 78, 42)
    return 1080, 1920
sk = float(ARG[2]) if len(ARG) > 2 else 1; sp = int(ARG[3]) if len(ARG) > 3 else 48; os.makedirs(ARG[0], exist_ok=True)
for n in ARG[1].split(','): w, h = adegan_d(n, ARG[0]); atur_cycles(); bpy.context.scene.cycles.transparent_max_bounces = 12; render(os.path.abspath(f'{ARG[0]}/{n}.png'), round(w*sk), round(h*sk), sp); print('jadi', n, flush=True)
