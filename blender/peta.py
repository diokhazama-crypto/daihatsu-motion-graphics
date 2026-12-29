"""Peta 3D Kalimantan dan Sulawesi dari atas, untuk adegan terbang antarkota.
  import peta;  P = peta.Peta(suas='siang'|'senja');  P.waktu(rute=1, u=.4)   # garis merah dan helikopter di 40% jalur 1 (Balikpapan-Pontianak) atau 2 (Pontianak-Makassar)
  peta.kamera(titik, jarak, arah, turun, lensa)                             # arah 0 = dari selatan; turun 90 = tegak lurus dari atas
Satuan: 50 piksel Mercator zoom 7 = 1 (kira-kira 61 km); tinggi gunung dibesar-besarkan. P.heli = Empty pembawa helikopter; benda lain bisa ditempelkan ke situ.
Data: garis pantai dan sungai Natural Earth (domain publik); ketinggian Terrain Tiles di AWS (SRTM, GMTED, ETOPO1). python peta.py <folder> <atas,kejar,laut,dua> [skala] [sampel]"""
import bpy, sys, os, math, random, numpy as np
from mathutils import Vector, Matrix, noise
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'peta_aset'); W, H, U = 2304, 2048, 50; TG = .34            # TG = satuan per 1000 m
KOTA = {'BALIKPAPAN': (1162.13, 1139.61), 'PONTIANAK': (479.46, 1026.73), 'MAKASSAR': (1397.87, 1492.48)}
xy = lambda n: Vector(((KOTA[n][0]-W/2)/U, -(KOTA[n][1]-H/2)/U, 0)); halus = lambda u: (lambda v: v*v*(3-2*v))(max(0, min(1, u)))
lin = lambda c: tuple((v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for v in (int(c[i:i+2], 16)/255 for i in (1, 3, 5)))+(1,)
def bahan(n, c, kasar=.5, nyala=0, logam=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = lin(c); b['Roughness'].default_value = kasar; b['Metallic'].default_value = logam
    if nyala: b['Emission Color'].default_value = lin(c); b['Emission Strength'].default_value = nyala
    return m
def benda(n, data, m=None, induk=None):
    o = bpy.data.objects.new(n, data); bpy.context.scene.collection.objects.link(o); o.parent = induk
    if m: data.materials.append(m)
    return o
def jala(n, v, f, m=None, induk=None, rata=True):
    d = bpy.data.meshes.new(n); d.from_pydata(v, [], f); d.update(); d.polygons.foreach_set('use_smooth', [rata]*len(d.polygons)); return benda(n, d, m, induk)
class Peta:
    def __init__(s, suas='siang'):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.sc = bpy.context.scene; s.suas = suas; s.tanah(); s.langit(); s.awan(); s.rute(); s.kota(); s.helikopter()
    def tanah(s):
        im = bpy.data.images.load(f'{A}/tinggi.png'); im.colorspace_settings.name = 'Non-Color'; w, h = im.size; p = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(p); z = p.reshape(h, w, 4)[..., 0]*4.2*TG; s.z = z; s.zs = (w, h)
        X, Y = np.meshgrid((np.arange(w)+.5)/w, (np.arange(h)+.5)/h); v = np.stack([(X-.5)*W/U, (Y-.5)*H/U, z], -1).reshape(-1, 3).astype('f4'); i = (np.arange(h-1)[:, None]*w+np.arange(w-1)).ravel(); f = np.stack([i, i+1, i+w+1, i+w], 1).astype('i4')
        d = bpy.data.meshes.new('tanah'); d.vertices.add(len(v)); d.vertices.foreach_set('co', v.ravel()); d.loops.add(f.size); d.loops.foreach_set('vertex_index', f.ravel()); d.polygons.add(len(f)); d.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, 'i4')); d.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); d.update()
        uv = np.stack([X, Y], -1).reshape(-1, 2)[f.ravel()].astype('f4'); d.uv_layers.new().data.foreach_set('uv', uv.ravel())
        m = bpy.data.materials.new('tanah'); m.use_nodes = True; t = m.node_tree; N = t.nodes.new; L = t.links.new; b = t.nodes['Principled BSDF']
        c = N('ShaderNodeTexImage'); c.image = bpy.data.images.load(f'{A}/warna.jpg'); L(c.outputs[0], b.inputs['Base Color']); k = N('ShaderNodeTexImage'); k.image = bpy.data.images.load(f'{A}/darat.png'); k.image.colorspace_settings.name = 'Non-Color'
        r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .20; r.inputs['To Max'].default_value = .92; L(k.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Roughness'])
        g = N('ShaderNodeTexCoord'); a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 9; a.inputs['Detail'].default_value = 5; L(g.outputs['Object'], a.inputs['Vector']); u = N('ShaderNodeBump'); u.inputs['Strength'].default_value = .16; u.inputs['Distance'].default_value = .05; L(a.outputs[0], u.inputs['Height']); L(u.outputs[0], b.inputs['Normal'])
        s.kabut(m); benda('tanah', d, m); ml = bahan('laut', '#083A70', .20); s.kabut(ml); jala('laut', [(x*160, y*160, -.02) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], ml)
    def kabut(s, m):
        """udara tipis: makin jauh makin menyatu dengan warna kaki langit (bukan blur)"""
        t = m.node_tree; N = t.nodes.new; L = t.links.new; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); c = N('ShaderNodeCameraData'); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = 16; r.inputs['From Max'].default_value = 95; r.inputs['To Max'].default_value = 1; s.kb = getattr(s, 'kb', [])+[r]
        e = N('ShaderNodeEmission'); e.inputs[0].default_value = lin('#FFC48C' if s.suas == 'senja' else '#D2E8F4'); e.inputs[1].default_value = .8; x = N('ShaderNodeMixShader'); L(c.outputs['View Distance'], r.inputs[0]); L(r.outputs[0], x.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
    def tinggi(s, p):
        w, h = s.zs; i = int((p.x*U/W+.5)*w); j = int((p.y*U/H+.5)*h); return float(s.z[max(0, min(h-1, j)), max(0, min(w-1, i))])
    def langit(s):
        sj = s.suas == 'senja'; w = bpy.data.worlds.new('w'); s.sc.world = w; w.use_nodes = True; t = w.node_tree; N = t.nodes.new; b = t.nodes['Background']; g = N('ShaderNodeTexCoord'); p = N('ShaderNodeSeparateXYZ'); r = N('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'], p.inputs[0]); t.links.new(p.outputs[2], r.inputs[0]); t.links.new(r.outputs[0], b.inputs[0]); e = r.color_ramp.elements
        for q, (x, c) in zip([e[0], e[1], e.new(.1)], ((0, '#FFD9A0' if sj else '#E2F2FA'), (.75, '#4A6FB4' if sj else '#3E8FD6'), (.16, '#FF9E5E' if sj else '#8CC6EC'))): q.position = x; q.color = lin(c)
        b.inputs[1].default_value = .8 if sj else .75; l = bpy.data.lights.new('m', 'SUN'); l.energy = 4.2; l.angle = .012; l.color = lin('#FFB070' if sj else '#FFF0D8')[:3]; o = benda('m', l); o.rotation_euler = (math.radians(66 if sj else 50), 0, math.radians(-62 if sj else -48))
    def awan(s):
        R = random.Random(12); m = bahan('awan', '#FFFFFF', 1, .10); s.aw = []; J = []; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3); q = bpy.context.object; dv = [v.co.copy() for v in q.data.vertices]; df = [tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q)
        for k in range(7):                                      # gumpalan: banyak bola bertumpuk, alasnya rata
            V, F = [], []
            for i in range(64):
                a = R.uniform(0, 6.28); d = R.random()**.7; r = R.uniform(.13, .36)*(1.2-.72*d); c = Vector((math.cos(a)*d*1.25, math.sin(a)*d*.62, r*.45+R.uniform(0, .30)*(1-d))); n = len(V); V += [Vector((v.x*r+c.x, v.y*r+c.y, max(-.02, v.z*r*.86+c.z))) for v in dv]; F += [tuple(n+j for j in f) for f in df]
            V = [v+v.normalized()*(.055*noise.noise(v*4.2)+.035*noise.noise(v*9.5)) if v.z > 0 else v for v in V]; o = jala(f'awan{k}', V, F, m); J.append(o.data); bpy.data.objects.remove(o)
        n = 0
        while n < 74:
            p = Vector((R.uniform(-27, 21), R.uniform(-17, 15), R.uniform(1.15, 1.7)))
            if s.jarak(p) < 1.7 and R.random() < .93: continue
            if any((p.xy-xy(k).xy).length < 2.9 for k in KOTA): continue      # kota tidak boleh tertutup awan
            o = benda('awan', R.choice(J)); o.location = p; o.scale = [R.uniform(.45, 1.05)]*3; o.rotation_euler[2] = R.uniform(-.5, .5); s.aw.append((o, p.copy())); n += 1
    def titik(s, r, u):
        a, b = (xy('BALIKPAPAN'), xy('PONTIANAK')) if r == 1 else (xy('PONTIANAK'), xy('MAKASSAR')); p = a.lerp(b, u); t = Vector((-(b-a).y, (b-a).x, 0)).normalized(); p += t*math.sin(math.pi*u)*(-1.5 if r == 1 else 1.4); p.z = .10+math.sin(math.pi*u)**.6*(1.55 if r == 1 else 1.35); return p
    def jarak(s, p): return min((Vector((p.x, p.y))-Vector((q.x, q.y))).length for r in (1, 2) for q in (s.titik(r, i/14) for i in range(15)))
    def rute(s):
        s.garis = {}
        for r in (1, 2):
            c = bpy.data.curves.new(f'rute{r}', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .042; c.bevel_resolution = 4; c.use_fill_caps = True; k = c.splines.new('POLY'); k.points.add(160); [setattr(k.points[i], 'co', (*s.titik(r, i/160), 1)) for i in range(161)]; s.garis[r] = benda(f'rute{r}', c, bahan('rute', '#E3142C', .35, .9))
    def kota(s):
        f = bpy.data.fonts.load(os.path.join(A, '..', 'fonts', 'Inter-900.ttf')); s.nama = {}; mr = bahan('pin', '#E3142C', .25); mp = bahan('putih', '#FFFFFF', .4, .35); mg = bahan('gelap', '#0C2536', .6)
        for n in KOTA:
            E = benda(n, None); p = xy(n); E.location = (p.x, p.y, s.tinggi(p)); k = 28; V = [(0, 0, 0)]+[(.17*math.cos(6.2832*i/k), .17*math.sin(6.2832*i/k), .52) for i in range(k)]; jala('pin', V, [(0, 1+(i+1) % k, 1+i) for i in range(k)], mr, E)
            for r, z, m in ((.215, .60, mr), (.095, .77, mp)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=32, ring_count=20); o = bpy.context.object; o.parent = E; o.location.z = z; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
            T = benda('t', None, None, E); T.location.z = 1.18
            for m, of, y in ((mg, .035, .02), (mp, 0, 0)):
                c = bpy.data.curves.new(n, 'FONT'); c.body = n; c.font = f; c.size = .62; c.align_x = 'CENTER'; c.extrude = .012; c.offset = of; o = benda('tx', c, m, T); o.rotation_euler[0] = math.pi/2; o.location.y = y
            s.nama[n] = (E, T)
    def helikopter(s):
        """helikopter sementara; diganti model penuh dari helikopter.py"""
        s.heli = benda('heli', None); a, b, c = bahan('hp', '#F6F6F4', .2), bahan('hm', '#D3122E', .25), bahan('hg', '#15202B', .08)
        def bola(r, l, m): bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24); o = bpy.context.object; o.scale = r; o.location = l; o.parent = s.heli; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); return o
        bola((.40, .20, .21), (0, 0, 0), a); bola((.25, .185, .165), (.20, 0, .045), c); bola((.52, .045, .05), (-.62, 0, .06), a); bola((.36, .205, .05), (-.02, 0, -.05), b); bola((.05, .015, .16), (-1.08, 0, .16), b); bola((.16, .10, .07), (-.04, 0, .20), a)
        s.bal = benda('baling', None, None, s.heli); s.bal.location.z = .30
        for i in range(4): o = jala('b', [(x, y, 0) for x, y in ((0, -.03), (.98, -.03), (.98, .03), (0, .03))], [(0, 1, 2, 3)], c, s.bal); o.rotation_euler[2] = i*math.pi/2
        [bola((.34, .018, .018), (.04, y, -.27), c) for y in (-.17, .17)]
    def waktu(s, rute=1, u=.5, t=0, tampil=None, skala=1):
        """u = kemajuan jalur; t = detik (baling dan awan); tampil = nama kota yang ditulis"""
        for r, o in s.garis.items(): o.data.bevel_factor_end = max(.0001, u if r == rute else (1 if r < rute else .0001)); o.hide_render = r > rute or (r == rute and u <= 0)
        p, q = s.titik(rute, u), s.titik(rute, min(1, u+.01) if u < .99 else 1); d = q-p if u < .99 else p-s.titik(rute, .985); s.heli.location = p+Vector((0, 0, .30)); s.heli.scale = [skala]*3; s.heli.rotation_euler = (0, .13, math.atan2(d.y, d.x)); s.bal.rotation_euler[2] = t*31
        for o, a in s.aw: o.location.x = a.x+t*.05
        for n, (E, T) in s.nama.items(): v = tampil is None or n in tampil; [setattr(o, 'hide_render', not v) for o in E.children_recursive]
    def hadap(s, besar=1):
        """tulisan kota sejajar layar dan ukurannya tetap terbaca dari jarak berapa pun; panggil setelah kamera()"""
        c = s.sc.camera; k = c.matrix_world.translation.z; [setattr(r.inputs['From Min'], 'default_value', max(16, k*1.5)) or setattr(r.inputs['From Max'], 'default_value', max(95, k*4)) for r in s.kb]; R3 = c.matrix_world.to_3x3(); atas = R3@Vector((0, 1, 0))
        for E, T in s.nama.values():
            p = E.matrix_world.translation+Vector((0, 0, .8)); k = max(.6, (c.matrix_world.translation-p).length/c.data.lens*1.35*besar); E.scale = (1, 1, 1); T.scale = [k]*3; T.location = Vector((0, 0, .8))+atas*(.42*k); T.rotation_euler = (R3@Matrix.Rotation(-math.pi/2, 3, 'X')).to_euler()
            pin = max(1, k*.75); [setattr(o, 'scale', [pin]*3) or setattr(o, 'location', (0, 0, z*pin)) for o, z in zip([o for o in E.children if o is not T], (0, .60, .77))]; T.location += Vector((0, 0, .8*(pin-1)))
def kamera(p, jarak, arah=0, turun=60, lensa=45):
    sc = bpy.context.scene; c = sc.camera
    if not c: k = bpy.data.cameras.new('k'); k.clip_end = 900; k.sensor_fit = 'VERTICAL'; k.sensor_height = 36; c = benda('k', k); sc.camera = c
    c.data.lens = lensa; e, a = math.radians(turun), math.radians(arah); p = Vector(p); c.location = p+Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*jarak; c.rotation_euler = (math.pi/2-e, 0, a); bpy.context.view_layer.update()
def simpan(f, k=1, spp=24):
    r = bpy.context.scene.render; r.engine = 'CYCLES'; y = bpy.context.scene.cycles; y.samples = spp; y.use_denoising = True; y.max_bounces = 4; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(k*100); bpy.context.scene.view_settings.view_transform = 'AgX'; bpy.context.scene.view_settings.look = 'AgX - Medium High Contrast'; bpy.context.scene.view_settings.exposure = .25; r.filepath = f; bpy.ops.render.render(write_still=True)
def adegan(P, n):
    if n == 'atas': P.waktu(1, .0, 0, ('BALIKPAPAN', 'PONTIANAK'), 1.3); kamera((-6.0, .2, 0), 50, 0, 74, 46)
    if n == 'kejar': P.waktu(1, .46, 3); p = P.heli.location; kamera(p+Vector((-2.4, -.1, -.4)), 9.5, 74, 25, 34)
    if n == 'laut': P.waktu(2, .66, 9); p = P.heli.location; kamera(p+Vector((2.4, -.9, -.4)), 9.5, -100, 24, 34)
    if n == 'dua': P.waktu(2, 1, 14); kamera((-3.9, -3.2, 0), 60, 0, 72, 46)
    P.hadap()
if __name__ == '__main__':
    d, L = sys.argv[1], sys.argv[2].split(','); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 24; os.makedirs(d, exist_ok=True)
    for suas in ('siang', 'senja'):
        Q = [n for n in L if (n in ('laut', 'dua')) == (suas == 'senja')]
        if Q:
            P = Peta(suas)
            for n in Q: adegan(P, n); simpan(os.path.abspath(f'{d}/{n}.png'), k, spp)
