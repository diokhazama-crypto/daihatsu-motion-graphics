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
        bpy.ops.wm.read_factory_settings(use_empty=True); s.sc = bpy.context.scene; s.suas = suas; s.langit(); s.tanah(); s.awan(); s.rute(); s.kota(); s.khas(); s.hiasan(); s.kapal(); s.helikopter()
    def tanah(s):
        im = bpy.data.images.load(f'{A}/tinggi.png'); im.colorspace_settings.name = 'Non-Color'; w, h = im.size; p = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(p); z = p.reshape(h, w, 4)[..., 0]*4.2*TG; s.z = z; s.zs = (w, h)
        X, Y = np.meshgrid((np.arange(w)+.5)/w, (np.arange(h)+.5)/h); v = np.stack([(X-.5)*W/U, (Y-.5)*H/U, z], -1).reshape(-1, 3).astype('f4'); i = (np.arange(h-1)[:, None]*w+np.arange(w-1)).ravel(); f = np.stack([i, i+1, i+w+1, i+w], 1).astype('i4')
        d = bpy.data.meshes.new('tanah'); d.vertices.add(len(v)); d.vertices.foreach_set('co', v.ravel()); d.loops.add(f.size); d.loops.foreach_set('vertex_index', f.ravel()); d.polygons.add(len(f)); d.polygons.foreach_set('loop_start', np.arange(0, f.size, 4, 'i4')); d.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); d.update()
        uv = np.stack([X, Y], -1).reshape(-1, 2)[f.ravel()].astype('f4'); d.uv_layers.new().data.foreach_set('uv', uv.ravel())
        m = bpy.data.materials.new('tanah'); m.use_nodes = True; t = m.node_tree; N = t.nodes.new; L = t.links.new; b = t.nodes['Principled BSDF']
        c = N('ShaderNodeTexImage'); c.image = bpy.data.images.load(f'{A}/warna.jpg'); L(c.outputs[0], b.inputs['Base Color']); k = N('ShaderNodeTexImage'); k.image = bpy.data.images.load(f'{A}/darat.png'); k.image.colorspace_settings.name = 'Non-Color'
        r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .20; r.inputs['To Max'].default_value = .92; L(k.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Roughness'])
        g = N('ShaderNodeTexCoord'); a = N('ShaderNodeTexNoise'); a.noise_dimensions = '4D'; s.omb = a; a.inputs['Scale'].default_value = 7; a.inputs['Detail'].default_value = 7; a.inputs['Roughness'].default_value = .62; L(g.outputs['Object'], a.inputs['Vector']); u = N('ShaderNodeBump'); u.inputs['Strength'].default_value = .30; u.inputs['Distance'].default_value = .05; L(a.outputs[0], u.inputs['Height']); L(u.outputs[0], b.inputs['Normal'])
        s.kabut(m); benda('tanah', d, m); ml = bahan('laut', '#083A70', .20); s.kabut(ml); jala('laut', [(x*160, y*160, -.02) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], ml)
    def kabut(s, m):
        """udara tipis: makin jauh makin menyatu dengan warna kaki langit (bukan blur)"""
        t = m.node_tree; N = t.nodes.new; L = t.links.new; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); c = N('ShaderNodeCameraData'); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = 16; r.inputs['From Max'].default_value = 95; r.inputs['To Max'].default_value = 1; s.kb = getattr(s, 'kb', [])+[r]
        g = N('ShaderNodeNewGeometry'); v = N('ShaderNodeVectorMath'); v.operation = 'MULTIPLY'; v.inputs[1].default_value = (-1, -1, 0); L(g.outputs['Incoming'], v.inputs[0]); u = N('ShaderNodeVectorMath'); u.operation = 'NORMALIZE'; L(v.outputs[0], u.inputs[0])
        e = N('ShaderNodeEmission'); L(s.warna_langit(t, u.outputs[0]), e.inputs[0]); e.inputs[1].default_value = s.kuat; x = N('ShaderNodeMixShader'); L(c.outputs['View Distance'], r.inputs[0]); L(r.outputs[0], x.inputs[0]); L(t.nodes['Principled BSDF'].outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
    def tinggi(s, p):
        w, h = s.zs; i = int((p.x*U/W+.5)*w); j = int((p.y*U/H+.5)*h); return float(s.z[max(0, min(h-1, j)), max(0, min(w-1, i))])
    def warna_langit(s, t, arah):
        """warna langit untuk satu arah pandang (dipakai langit dan kabut); hasilnya socket warna"""
        sj = s.suas == 'senja'; N = t.nodes.new; L = t.links.new; p = N('ShaderNodeSeparateXYZ'); L(arah, p.inputs[0]); r = N('ShaderNodeValToRGB'); L(p.outputs[2], r.inputs[0]); e = r.color_ramp.elements
        for q, (x, c) in zip([e[0], e[1], e.new(.07), e.new(.20), e.new(.36)], ((0, '#FFB45C' if sj else '#8FD2F7'), (.8, '#1E2C6E' if sj else '#0F5FBE'), (.07, '#FF8A50' if sj else '#6FC0F2'), (.20, '#D9607A' if sj else '#3F9FE6'), (.36, '#5E4C9C' if sj else '#1F78D0'))): q.position = x; q.color = lin(c)
        d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = s.mth; L(arah, d.inputs[0]); m = N('ShaderNodeValToRGB'); L(d.outputs['Value'], m.inputs[0]); q = m.color_ramp.elements
        m.color_ramp.interpolation = 'EASE'
        for e2, (x, c, k) in zip([q[0], q[1], q.new(.86), q.new(.965), q.new(.9955), q.new(.9984)], ((.45, '#000000', 0), (.9990, '#FFF6DC', 16), (.86, '#FF8A3C' if sj else '#FFE2A8', .07), (.965, '#FF9A48' if sj else '#FFE6B4', .20), (.9955, '#FFB866', .55), (.9984, '#FFD08A', .95))): e2.position = x; e2.color = (*[v*k for v in lin(c)[:3]], 1)
        a = N('ShaderNodeVectorMath'); a.operation = 'ADD'; L(r.outputs[0], a.inputs[0]); L(m.outputs[0], a.inputs[1]); return a.outputs[0]
    def langit(s):
        sj = s.suas == 'senja'; l = bpy.data.lights.new('m', 'SUN'); l.energy = 5.2 if sj else 5.0; l.angle = .015; l.color = lin('#FF9148' if sj else '#FFE4B8')[:3]; o = benda('m', l)
        o.rotation_euler = (math.radians(81 if sj else 57), 0, math.radians(-80 if sj else 66)); bpy.context.view_layer.update(); s.mth = o.matrix_world.to_3x3()@Vector((0, 0, 1))            # arah ke matahari: senja di barat, pagi di timur
        w = bpy.data.worlds.new('w'); s.sc.world = w; w.use_nodes = True; t = w.node_tree; g = t.nodes.new('ShaderNodeTexCoord'); b = t.nodes['Background']; t.links.new(s.warna_langit(t, g.outputs['Generated']), b.inputs[0]); s.kuat = b.inputs[1].default_value = .62 if sj else .60
    def awan(s):
        R = random.Random(12); m = s.bahan_awan(); s.aw = []; J = []; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3); q = bpy.context.object; dv = [v.co.copy() for v in q.data.vertices]; df = [tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q)
        for k in range(7):                                      # gumpalan: banyak bola bertumpuk, alasnya rata
            V, F = [], []
            for i in range(64):
                a = R.uniform(0, 6.28); d = R.random()**.7; r = R.uniform(.13, .36)*(1.2-.72*d); c = Vector((math.cos(a)*d*1.25, math.sin(a)*d*.62, r*.45+R.uniform(0, .30)*(1-d))); n = len(V); V += [Vector((v.x*r+c.x, v.y*r+c.y, max(-.02, v.z*r*.86+c.z))) for v in dv]; F += [tuple(n+j for j in f) for f in df]
            V = [v+v.normalized()*(.055*noise.noise(v*4.2)+.035*noise.noise(v*9.5)) if v.z > 0 else v for v in V]; o = jala(f'awan{k}', V, F, m); x = o.modifiers.new('satu', 'REMESH'); x.mode = 'VOXEL'; x.voxel_size = .034; x.use_smooth_shade = True; x = o.modifiers.new('halus', 'SMOOTH'); x.factor = .5; x.iterations = 7
            bpy.context.view_layer.update(); J.append(bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))); bpy.data.objects.remove(o)
        n = 0
        while n < 74:
            p = Vector((R.uniform(-27, 21), R.uniform(-17, 15), R.uniform(1.15, 1.7)))
            if s.jarak(p) < 1.7: continue
            if (p.xy-Vector((3.4, -4.2))).length < 4.2: continue                     # jalur kamera senja
            if any((p.xy-xy(k).xy).length < 2.9 for k in KOTA): continue      # kota tidak boleh tertutup awan
            o = benda('awan', R.choice(J)); o.location = p; o.scale = [R.uniform(.45, 1.05)]*3; o.rotation_euler[2] = R.uniform(-.5, .5); s.aw.append((o, p.copy())); n += 1
    def bahan_awan(s):
        m = bahan('awan', '#FFFFFF', 1, .16); t = m.node_tree; N = t.nodes.new; L = t.links.new; b = t.nodes['Principled BSDF']; o = t.nodes['Material Output']; b.inputs['Emission Color'].default_value = lin('#FFC9A6' if s.suas == 'senja' else '#EAF2FF')
        g = N('ShaderNodeTexCoord'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 7; n.inputs['Detail'].default_value = 5; L(g.outputs['Object'], n.inputs['Vector']); w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5
        a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .55; L(n.outputs[0], a.inputs[0]); L(w.outputs['Facing'], a.inputs[2]); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = .72; r.inputs['From Max'].default_value = 1.22; L(a.outputs[0], r.inputs[0])
        k = N('ShaderNodeBump'); k.inputs['Strength'].default_value = .35; k.inputs['Distance'].default_value = .08; L(n.outputs[0], k.inputs['Height']); L(k.outputs[0], b.inputs['Normal']); x = N('ShaderNodeMixShader'); L(r.outputs[0], x.inputs[0]); L(b.outputs[0], x.inputs[1]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
    def benda_(s, e, jenis, m, p, u, r=(0, 0, 0), u2=None, sisi=20):
        """bentuk dasar bertepi rapi: 'kotak' (u = x, y, z), 'tabung' (u = jari-jari, tinggi; u2 = jari-jari atas), 'bola' (u = x, y, z)"""
        if jenis == 'kotak': bpy.ops.mesh.primitive_cube_add(size=1)
        elif jenis == 'bola': bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=24, ring_count=14)
        else: bpy.ops.mesh.primitive_cone_add(radius1=u[0], radius2=u[0] if u2 is None else u2, depth=u[1], vertices=sisi)
        o = bpy.context.object; o.parent = e; o.location = p; o.rotation_euler = r; o.data.materials.append(m)
        if jenis != 'tabung': o.scale = u
        if jenis == 'kotak' and min(u) > .05: b = o.modifiers.new('b', 'BEVEL'); b.width = .012; b.segments = 2
        o.data.polygons.foreach_set('use_smooth', [jenis == 'bola' or (jenis == 'tabung' and len(f.vertices) == 4 and sisi > 8) for f in o.data.polygons]); return o
    def hiasan(s):
        """miniatur yang muncul (membal) saat helikopter lewat: rumah betang, perahu sungai, kelapa sawit, rumah kota, enggang"""
        K = s.benda_; R = random.Random(5); s.mun = []; ky, at, pt, dn, dn2, bt, ht, kn, mr = [bahan(f'h{i}', c, r) for i, (c, r) in enumerate((('#8A5228', .6), ('#8E4A2B', .6), ('#F6F1E6', .5), ('#2F8F4E', .6), ('#57B054', .6), ('#7A5230', .7), ('#17191C', .4), ('#F5B021', .35), ('#D3323A', .5)))]
        def E(x, y, k, r=0, z=None): o = benda('hias', None); o.location = (x, y, s.tinggi(Vector((x, y))) if z is None else z); o.rotation_euler[2] = r; s.mun.append((o, k, Vector((x, y)))); return o
        def betang(x, y, r):
            e = E(x, y, .56, r); K(e, 'kotak', ky, (0, 0, .30), (1.5, .36, .22)); [K(e, 'tabung', at, (-.68+.27*i, .13*q, .10), (.018, .22)) for i in range(6) for q in (-1, 1)]
            P = [(-.86, -.27, .39), (.86, -.27, .39), (.86, .27, .39), (-.86, .27, .39), (-.92, 0, .68), (.92, 0, .68)]; jala('atap', P, [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], at, e, False); [K(e, 'kotak', kn, (q*.92, 0, .74), (.03, .03, .17), (0, q*.5, 0)) for q in (-1, 1)]; [K(e, 'kotak', pt, (-.55+.275*i, -.185, .31), (.10, .012, .11)) for i in range(5)]; K(e, 'kotak', ky, (0, -.30, .10), (.12, .28, .02), (.62, 0, 0))
        def sawit(x, y, n=5):
            for _ in range(n):
                a = R.uniform(0, 6.28); d = R.uniform(.05, .42); e = E(x+d*math.cos(a), y+d*math.sin(a), R.uniform(.75, 1.05), a); h = R.uniform(.26, .42); K(e, 'tabung', bt, (0, 0, h/2), (.026, h), u2=.018, sisi=10); V, F = [], []
                for i in range(9):
                    b = i*.698+R.uniform(-.12, .12); L = R.uniform(.20, .26); nn = len(V)
                    for q in range(6): v = q/5; w = .036*math.sin(math.pi*(v*.86+.10)); r = L*v; z = h+.10*v-.24*v*v; V += [(r*math.cos(b)-w*math.sin(b), r*math.sin(b)+w*math.cos(b), z-.018), (r*math.cos(b), r*math.sin(b), z), (r*math.cos(b)+w*math.sin(b), r*math.sin(b)-w*math.cos(b), z-.018)]
                    F += [(nn+3*q+c, nn+3*q+c+1, nn+3*q+c+4, nn+3*q+c+3) for q in range(5) for c in (0, 1)]
                jala('pelepah', V, F, R.choice((dn, dn2)), e)
        def perahu(x, y, r, c):
            e = E(x, y, .62, r, .10); V = []
            for i in range(9): u = -1+i/4; w = .10*(1-abs(u)**2.4); z = .07+.10*u*u; V += [(u*.5, -w, z), (u*.47, -w*.5, .0), (u*.47, w*.5, .0), (u*.5, w, z)]
            jala('lb', V, [(4*i+k, 4*i+4+k, 4*i+5+k, 4*i+1+k) for i in range(8) for k in range(3)], ky, e); jala('atp', [(a, .10*math.cos(b), .12+.13*math.sin(b)) for a in (-.24, .16) for b in [math.pi*q/8 for q in range(9)]], [(q, q+1, q+10, q+9) for q in range(8)], c, e)
        def rumah(n, k, pusat, jari):
            c = xy(n)
            for i in range(k):
                a = R.uniform(0, 6.28); d = R.uniform(.34, jari); p = c+Vector(pusat)+Vector((math.cos(a)*d, math.sin(a)*d, 0)); e = E(p.x, p.y, R.uniform(.55, .8), R.choice((0, .3, 1.57)))
                if i % 4 == 0: h = R.uniform(.32, .62); K(e, 'kotak', pt, (0, 0, h/2), (.17, .17, h)); [K(e, 'kotak', bahan('jd', '#3B78A8', .15), (0, 0, .06+.08*q), (.176, .176, .028)) for q in range(int(h/.08))]; K(e, 'kotak', mr, (0, 0, h+.012), (.19, .19, .025))
                else: K(e, 'kotak', pt, (0, 0, .06), (.22, .16, .12)); jala('atap', [(-.135, -.105, .115), (.135, -.105, .115), (.135, .105, .115), (-.135, .105, .115), (-.135, 0, .205), (.135, 0, .205)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], R.choice((mr, mr, at, kn)), e, False)
        for x, y, r in ((-2.4, .95, .3), (-7.4, .15, -.4), (-4.6, -3.0, .6), (-10.2, 2.4, .2)): betang(x, y, r)
        for x, y in ((-1.2, 1.5), (-3.6, 2.2), (-3.4, -.3), (-5.6, 1.6), (-6.2, -1.2), (-8.6, 1.4), (-9.4, -1.0), (-11.6, 1.1), (-6.8, -3.6), (-3.0, -4.6), (-1.9, -2.7), (-7.8, 3.4), (-4.2, 4.2), (5.9, -5.0), (6.0, -2.4), (6.4, 1.0), (4.9, -7.0)): sawit(x, y)
        for n, k, q, j in (('BALIKPAPAN', 11, (-.35, .15, 0), .75), ('PONTIANAK', 11, (.62, .22, 0), .75), ('MAKASSAR', 11, (.42, .25, 0), .55)): rumah(n, k, q, j)
        s.sng = [(-12.2, -.35, .15, mr), (-10.9, .15, .4, kn), (-9.0, .7, .2, dn)]; [perahu(*q) for q in s.sng]
        s.eng = []                                              # burung enggang, lambang Kalimantan, terbang mengiringi
        for i, (a, b, c) in enumerate(((1.0, 1.25, .25), (1.75, 1.75, .05), (.35, 2.1, .4))):
            e = benda('enggang', None); K(e, 'bola', ht, (0, 0, 0), (.15, .055, .055)); K(e, 'bola', ht, (.17, 0, .025), (.05, .04, .04)); K(e, 'tabung', kn, (.26, 0, .018), (.022, .14), (0, 1.75, 0), .002, 12); K(e, 'bola', bahan('jambul', '#E8482B', .35), (.215, 0, .062), (.05, .014, .02)); K(e, 'kotak', pt, (-.22, 0, .0), (.20, .075, .012)); K(e, 'kotak', ht, (-.21, 0, .003), (.045, .08, .013)); W2 = []
            for q in (-1, 1): w = benda('sayap', None, None, e); w.location = (.02, q*.04, .02); V = [(.09, 0, 0), (.10, q*.18, .0), (.05, q*.36, 0), (-.02, q*.40, 0), (-.07, q*.32, 0), (-.09, q*.16, 0), (-.08, 0, 0)]; jala('sy', V, [tuple(range(7))[::q]], ht, w, False); jala('sy2', [(-.02, q*.402, .001), (-.07, q*.322, .001), (-.09, q*.16, .001), (-.115, q*.17, .001), (-.10, q*.33, .001), (-.05, q*.415, .001)], [tuple(range(6))[::q]], pt, w, False); W2.append((w, q))
            s.eng.append((e, W2, a, b, c, i))
    def khas(s):
        """tanda khas miniatur: kilang Balikpapan, Tugu Khatulistiwa Pontianak, pinisi Makassar"""
        def E(n, d, k, r=0): o = benda(n, None); p = xy(n.split('_')[1])+Vector(d); o.location = (p.x, p.y, s.tinggi(p)); o.scale = [k]*3; o.rotation_euler[2] = r; return o
        def sil(e, r, h, p, m, r2=None, arah=None):
            bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, vertices=28); o = bpy.context.object; o.parent = e; o.location = p; o.data.materials.append(m)
            if arah: o.rotation_euler = arah
            o.data.polygons.foreach_set('use_smooth', [len(f.vertices) == 4 for f in o.data.polygons]); return o
        def kotak(e, u, p, m, r=(0, 0, 0)): bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.parent = e; o.scale = u; o.location = p; o.rotation_euler = r; o.data.materials.append(m); return o
        pt, mr, bs, ky, ht = bahan('kp', '#EDEDE8', .4), bahan('km', '#D3122E', .4), bahan('kb', '#9AA6AE', .3, 0, .7), bahan('kayu', '#7A4522', .5), bahan('ulin', '#2A211C', .5); Hp = math.pi/2; s.khasnya = {}
        e = s.khasnya['kilang'] = E('khas_BALIKPAPAN', (-.95, .30, 0), .62)
        for x, y, r in ((-.55, .1, .24), (-.05, .38, .24), (-.55, -.45, .20), (.0, -.2, .20)): sil(e, r, .30, (x, y, .15), pt); sil(e, r, .07, (x, y, .335), pt, r*.25); sil(e, r*1.01, .05, (x, y, .22), mr)
        for x, y, h, r in ((.45, .2, 1.15, .07), (.65, .05, .85, .085), (.48, -.18, 1.4, .055)): sil(e, r, h, (x, y, h/2), bs); [sil(e, r*1.35, .025, (x, y, h*q), pt) for q in (.35, .6, .85)]
        sil(e, .03, 1.75, (.85, -.35, .87), mr); a = sil(e, .075, .30, (.85, -.35, 1.88), bahan('api', '#FF8A1E', 1, 9), 0); [kotak(e, (.9, .03, .03), (.2, y, .10), bs) for y in (.02, .08, -.36)]
        e = s.khasnya['tugu'] = E('khas_PONTIANAK', (.30, -1.05, 0), .72, Hp+.35)
        sil(e, .55, .5, (0, 0, -.15), pt); sil(e, .42, .08, (0, 0, .14), pt)
        for x, h in ((-.24, .95), (.24, .95), (-.10, 1.35), (.10, 1.35)): sil(e, .045, h, (x, 0, .16+h/2), ht)
        for r in ((0, 0, 0), (0, 0, Hp)): bpy.ops.mesh.primitive_torus_add(major_radius=.36, minor_radius=.035, major_segments=48, minor_segments=12); o = bpy.context.object; o.parent = e; o.location = (0, 0, 1.38); o.rotation_euler = (Hp, 0, r[2]); o.data.materials.append(ht); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
        sil(e, .022, 1.15, (0, 0, 1.38), ht, None, (0, Hp, 0)); sil(e, .075, .17, (.64, 0, 1.38), ht, 0, (0, Hp, 0))
        e = s.khasnya['pinisi'] = E('khas_MAKASSAR', (-1.25, 2.1, 0), .78, .3); e.location.z = .02; V, F = [], []
        for i in range(13):
            x = -1+i/6; l = .24*(1-abs(x)**2.6)**.7+.012; zt = .20+.16*x*x+.05*x; V += [(x, -l, zt), (x*.93, -l*.72, .06), (x*.86, 0, -.04), (x*.93, l*.72, .06), (x, l, zt)]
        F = [(5*i+j, 5*i+5+j, 5*i+6+j, 5*i+1+j) for i in range(12) for j in range(4)]+[(5*i, 5*i+4, 5*i+9, 5*i+5) for i in range(12)]; jala('lambung', V, F, ky, e); jala('lis', [(v[0], v[1]*1.02, v[2]+d) for v in V[::5] for d in (-.035, .0)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(12)], pt, e); jala('lis2', [(v[0], v[1]*1.02, v[2]+d) for v in V[4::5] for d in (-.035, .0)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(12)], pt, e)
        kotak(e, (.34, .22, .14), (-.52, 0, .33), ky); ly = bahan('layar', '#FFF6E6', .8, .12); T = [(.28, 1.45), (-.38, 1.20)]; [sil(e, .02, h, (x, 0, .15+h/2), ky) for x, h in T]; sil(e, .014, .72, (1.2, 0, .47), ky, None, (0, 1.25, 0))
        def layar(a, b, c, d=None):
            P = [Vector(q) for q in (a, b, c)+((d,) if d else (c,))]; V = []; K = 8
            for i in range(K+1):
                for j in range(K+1): p = P[0].lerp(P[1], i/K).lerp(P[3].lerp(P[2], i/K), j/K); V.append((p.x, p.y+.13*math.sin(math.pi*i/K)*math.sin(math.pi*(j+.3)/(K+.6)), p.z))
            jala('layar', V, [((K+1)*i+j, (K+1)*i+j+1, (K+1)*(i+1)+j+1, (K+1)*(i+1)+j) for i in range(K) for j in range(K)], ly, e)
        layar((.25, 0, .42), (-.30, 0, .46), (-.16, 0, 1.12), (.25, 0, 1.22)); layar((.25, 0, 1.25), (-.13, 0, 1.15), (.26, 0, 1.55)); layar((-.41, 0, .55), (-1.0, 0, .58), (-.84, 0, 1.0), (-.41, 0, 1.06)); layar((-.41, 0, 1.09), (-.80, 0, 1.03), (-.40, 0, 1.33))
        [layar((x, 0, z), (.33, 0, .48+.06*i), (.30, 0, 1.0+.24*i)) for i, (x, z) in enumerate(((.88, .38), (1.18, .47), (1.50, .57)))]
    def kapal(s):
        """tiga kapal barang kecil dengan jejak ombak"""
        s.kpl = []; m, a, b = bahan('kl', '#1F3C5A', .5), bahan('kd', '#F2F2EE', .5), [bahan(f'pk{i}', c, .6) for i, c in enumerate(('#C8322C', '#2E6FA8', '#E0A32E'))]; j = bahan('jejak', '#5E9DBE', .5)
        for x, y, r in ((.9, -4.4, .5), (2.75, -3.0, -.7), (-11.6, 2.6, 1.0), (3.4, -8.0, 2.7)):
            e = benda('kapal', None); e.location = (x, y, .0); e.rotation_euler[2] = r; e.scale = [.34]*3; s.kpl.append((e, Vector((x, y, 0)), r)); P = ((-.7, -.16), (.5, -.16), (.8, 0), (.5, .16), (-.7, .16)); jala('lb', [(*p, z) for z in (-.05, .14) for p in P], [(5, 6, 7, 8, 9)]+[(i, (i+1) % 5, (i+1) % 5+5, i+5) for i in range(5)], m, e, False)
            for i in range(9): bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.parent = e; o.scale = (.24, .085, .10); o.location = (-.22+.26*(i % 3), -.09+.09*(i//3), .20); o.data.materials.append(b[(i*2+i//3) % 3])
            bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.parent = e; o.scale = (.16, .26, .28); o.location = (-.56, 0, .28); o.data.materials.append(a); jala('jj', [(.75, 0, .012), (-2.4, -.40, .012), (-2.3, -.34, .012), (.55, 0, .012), (-2.3, .34, .012), (-2.4, .40, .012)], [(0, 3, 2, 1), (0, 5, 4, 3)], j, e)
    def titik(s, r, u):
        a, b = (xy('BALIKPAPAN'), xy('PONTIANAK')) if r == 1 else (xy('PONTIANAK'), xy('MAKASSAR')); p = a.lerp(b, u); t = Vector((-(b-a).y, (b-a).x, 0)).normalized(); p += t*math.sin(math.pi*u)*(-1.5 if r == 1 else 1.4); p.z = .10+math.sin(math.pi*u)**.6*(1.55 if r == 1 else 1.35); return p
    def jarak(s, p): return min((Vector((p.x, p.y))-Vector((q.x, q.y))).length for r in (1, 2) for q in (s.titik(r, i/14) for i in range(15)))
    def rute(s):
        s.garis = {}
        for r in (1, 2):
            c = bpy.data.curves.new(f'rute{r}', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .02; c.bevel_resolution = 4; c.use_fill_caps = True; k = c.splines.new('POLY'); k.points.add(160); [setattr(k.points[i], 'co', (*s.titik(r, i/160), 1)) for i in range(161)]; s.garis[r] = benda(f'rute{r}', c, bahan('rute', '#FF1E38', .4, 2.6)); d = c.copy(); d.materials.clear(); d.bevel_depth = .055; m = bahan('pendar', '#FF2A40', 1); t = m.node_tree; N = t.nodes.new; L = t.links.new; e = N('ShaderNodeEmission'); e.inputs[0].default_value = lin('#FF3A4C'); e.inputs[1].default_value = 1.6; w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; q = N('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs['From Min'].default_value = .75; q.inputs['From Max'].default_value = 0; q.inputs['To Max'].default_value = .20; x = N('ShaderNodeMixShader'); L(w.outputs['Facing'], q.inputs[0]); L(q.outputs[0], x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], t.nodes['Material Output'].inputs[0]); s.pendar = getattr(s, 'pendar', {}); s.pendar[r] = benda('pendar', d, m); s.pendar[r].visible_shadow = False; s.garis[r].visible_shadow = False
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
        for r, o in [*s.garis.items(), *s.pendar.items()]: o.data.bevel_factor_end = max(.0001, u if r == rute else (1 if r < rute else .0001)); o.hide_render = r > rute or (r == rute and u <= 0)
        p, q = s.titik(rute, u), s.titik(rute, min(1, u+.01) if u < .99 else 1); d = q-p if u < .99 else p-s.titik(rute, .985); s.heli.location = p+Vector((0, 0, .30)); s.heli.scale = [skala]*3; s.heli.rotation_euler = (0, .13, math.atan2(d.y, d.x)); s.bal.rotation_euler[2] = t*31
        depan = [s.titik(rute, i/60).xy for i in range(61)]
        for o, k, a in s.mun: i = min(range(61), key=lambda i: (depan[i]-a).length); v = max(0, min(1, (u-(i/60-.20))/.075)) if (depan[i]-a).length < 6 and u > 0 else 1; w = v-1; o.scale = [max(.001, k*(1+2.7*w**3+1.7*w*w))]*3; [setattr(c, 'hide_render', v <= 0) for c in o.children]
        h = s.heli.rotation_euler[2]; M = Matrix.Rotation(h, 3, 'Z')
        for e, W2, a, b, c, i in s.eng: e.location = s.heli.location+M@Vector((a+.12*math.sin(t*.9+i), b*(1 if rute == 1 else -1), c-.25+.07*math.sin(t*1.7+i*2))); e.rotation_euler = (0, 0, h); e.scale = [1.15]*3; [setattr(q, 'rotation_euler', (g2*(.10+.62*math.sin(t*8.5+i*1.7)), 0, 0)) for q, g2 in W2]; [setattr(o, 'hide_render', not .05 < u < .93) for o in e.children_recursive]
        s.omb.inputs['W'].default_value = t*.22
        for o, a in s.aw: o.location.x = a.x+t*.05
        for o, a, b in s.kpl: o.location = a+Vector((math.cos(b), math.sin(b), 0))*t*.03
        for n, (E, T) in s.nama.items(): v = tampil is None or n in tampil; [setattr(o, 'hide_render', not v) for o in E.children_recursive]
    def hadap(s, besar=1):
        """tulisan kota sejajar layar dan ukurannya tetap terbaca dari jarak berapa pun; panggil setelah kamera()"""
        c = s.sc.camera; k = c.matrix_world.translation.z; [setattr(r.inputs['From Min'], 'default_value', max(13, k*1.5)) or setattr(r.inputs['From Max'], 'default_value', max(75, k*4)) for r in s.kb]; R3 = c.matrix_world.to_3x3(); atas = R3@Vector((0, 1, 0))
        for E, T in s.nama.values():
            p = E.matrix_world.translation+Vector((0, 0, .8)); k = max(.6, (c.matrix_world.translation-p).length/c.data.lens*1.35*besar); E.scale = (1, 1, 1); T.scale = [k]*3; T.location = Vector((0, 0, .8))+atas*(.42*k); T.rotation_euler = (R3@Matrix.Rotation(-math.pi/2, 3, 'X')).to_euler()
            pin = max(1, k*.75); [setattr(o, 'scale', [pin]*3) or setattr(o, 'location', (0, 0, z*pin)) for o, z in zip([o for o in E.children if o is not T], (0, .60, .77))]; T.location += Vector((0, 0, .8*(pin-1)))
def kamera(p, jarak, arah=0, turun=60, lensa=45):
    sc = bpy.context.scene; c = sc.camera
    if not c: k = bpy.data.cameras.new('k'); k.clip_end = 900; k.sensor_fit = 'VERTICAL'; k.sensor_height = 36; c = benda('k', k); sc.camera = c
    c.data.lens = lensa; e, a = math.radians(turun), math.radians(arah); p = Vector(p); c.location = p+Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*jarak; c.rotation_euler = (math.pi/2-e, 0, a); bpy.context.view_layer.update()
def simpan(f, k=1, spp=24):
    r = bpy.context.scene.render; r.engine = 'CYCLES'; y = bpy.context.scene.cycles; y.samples = spp; y.use_denoising = True; y.max_bounces = 4; y.transparent_max_bounces = 12; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(k*100); bpy.context.scene.view_settings.view_transform = 'AgX'; bpy.context.scene.view_settings.look = 'AgX - High Contrast'; bpy.context.scene.view_settings.exposure = .25; r.filepath = f; bpy.ops.render.render(write_still=True)
def adegan(P, n):
    if n == 'atas': P.waktu(1, .0, 0, ('BALIKPAPAN', 'PONTIANAK'), 1.3); kamera((-6.0, .2, 0), 50, 0, 74, 46)
    if n == 'kejar': P.waktu(1, .46, 3); p = P.heli.location; kamera(p+Vector((-2.4, -.1, -.4)), 9.5, 74, 25, 34)
    if n == 'laut': P.waktu(2, .66, 9); p = P.heli.location; kamera(p+Vector((2.4, -.9, -.4)), 9.5, -100, 24, 34)
    if n == 'depan': P.waktu(2, .74, 7); p = P.heli.location; kamera(p+Vector((-1.2, -.1, .0)), 7.6, 98, 11, 30)
    if n == 'dua': P.waktu(2, 1, 14); kamera((-3.9, -3.2, 0), 60, 0, 72, 46)
    P.hadap()
if __name__ == '__main__':
    d, L = sys.argv[1], sys.argv[2].split(','); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 24; os.makedirs(d, exist_ok=True)
    for suas in ('siang', 'senja'):
        Q = [n for n in L if (n in ('laut', 'dua', 'depan')) == (suas == 'senja')]
        if Q:
            P = Peta(suas)
            for n in Q: adegan(P, n); simpan(os.path.abspath(f'{d}/{n}.png'), k, spp)
