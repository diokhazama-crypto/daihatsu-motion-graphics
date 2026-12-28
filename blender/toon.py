"""Gaya ilustrasi: warna datar, bayangan tegas, tanpa bintik (Cycles, cahaya langsung saja).
Pakai: bangun adegan biasa -> tooni() -> matahari(). Suasana diganti lewat suasana('siang'|'hujan'|'senja'|'malam')."""
from lib import *
import bpy, math, random
from mathutils import Vector, Matrix
from collections import defaultdict
SUASANA = dict(siang=('#6F8F98', '#A9BFC0', '#FFF0D2', 2.05), hujan=('#3C5670', '#6F8CA6', '#C9DCEB', .75), senja=('#6B6A8E', '#B48F9C', '#FFC58A', 2.1), malam=('#2C3A66', '#4A5C94', '#8FA8E8', .55), kabin=('#8D8F98', '#D9D6D0', '#FFF2DC', 1.35), kabin_hujan=('#5C6478', '#A3A7B4', '#FFD9A0', 1.2))
def grup_toon():
    if 'TOON' in bpy.data.node_groups: return bpy.data.node_groups['TOON']
    g = bpy.data.node_groups.new('TOON', 'ShaderNodeTree'); I = g.interface
    I.new_socket('Warna', in_out='INPUT', socket_type='NodeSocketColor'); I.new_socket('Kilap', in_out='INPUT', socket_type='NodeSocketFloat'); I.new_socket('Nyala', in_out='INPUT', socket_type='NodeSocketFloat'); I.new_socket('Terang', in_out='INPUT', socket_type='NodeSocketFloat'); I.new_socket('Keluar', in_out='OUTPUT', socket_type='NodeSocketShader')
    N = lambda x, n=None: (lambda o: (setattr(o, 'name', n or o.name), o)[1])(g.nodes.new('ShaderNode'+x)); L = g.links.new; i = g.nodes.new('NodeGroupInput'); o = g.nodes.new('NodeGroupOutput')
    geo = N('NewGeometry'); sx = N('SeparateXYZ'); L(geo.outputs['Normal'], sx.inputs[0]); mr = N('MapRange'); mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1; L(sx.outputs[2], mr.inputs[0])
    am = N('MixRGB', 'AMB'); L(mr.outputs[0], am.inputs[0]); tr = N('MixRGB', 'DALAM'); tr.inputs[2].default_value = (*lin('#D6CCC4'), 1); L(i.outputs['Terang'], tr.inputs[0]); L(am.outputs[0], tr.inputs[1]); ml = N('MixRGB'); ml.blend_type = 'MULTIPLY'; ml.inputs[0].default_value = 1; L(i.outputs['Warna'], ml.inputs[1]); L(tr.outputs[0], ml.inputs[2])
    ao = N('AmbientOcclusion', 'AO'); ao.samples = 2; ao.only_local = False; ao.inputs['Distance'].default_value = 3.2; am2 = N('MapRange'); am2.inputs[1].default_value = .15; am2.inputs[2].default_value = .95; am2.inputs[3].default_value = .42; am2.inputs[4].default_value = 1.06; L(ao.outputs['AO'], am2.inputs[0]); ma = N('VectorMath'); ma.operation = 'SCALE'; L(ml.outputs[0], ma.inputs[0]); L(am2.outputs[0], ma.inputs['Scale']); ml = ma
    em = N('Emission'); L(ml.outputs[0], em.inputs[0]); df = N('BsdfDiffuse'); L(i.outputs['Warna'], df.inputs[0]); a1 = N('AddShader'); L(em.outputs[0], a1.inputs[0]); L(df.outputs[0], a1.inputs[1])
    tc = N('TexCoord'); s2 = N('SeparateXYZ'); L(tc.outputs['Reflection'], s2.inputs[0]); r2 = N('MapRange', 'PANTUL'); r2.interpolation_type = 'SMOOTHSTEP'; r2.inputs[1].default_value = .28; r2.inputs[2].default_value = .62; r2.inputs[4].default_value = 1; L(s2.outputs[2], r2.inputs[0]); k = N('Math'); k.operation = 'MULTIPLY'; L(r2.outputs[0], k.inputs[0]); L(i.outputs['Kilap'], k.inputs[1])
    e2 = N('Emission', 'KILAU'); e2.inputs[0].default_value = (*lin('#EAF4F8'), 1); L(k.outputs[0], e2.inputs[1]); a2 = N('AddShader'); L(a1.outputs[0], a2.inputs[0]); L(e2.outputs[0], a2.inputs[1])
    e3 = N('Emission'); L(i.outputs['Warna'], e3.inputs[0]); L(i.outputs['Nyala'], e3.inputs[1]); a3 = N('AddShader'); L(a2.outputs[0], a3.inputs[0]); L(e3.outputs[0], a3.inputs[1]); L(a3.outputs[0], o.inputs[0]); return g
def grup_mobil():
    """cat mobil: warna + pantulan lingkungan buatan (tanah, deretan bangunan, langit) menurut sudut pandang; tanpa bintik"""
    if 'MOBIL' in bpy.data.node_groups: return bpy.data.node_groups['MOBIL']
    g = bpy.data.node_groups.new('MOBIL', 'ShaderNodeTree'); I = g.interface
    for n, t in (('Warna', 'Color'), ('Logam', 'Float'), ('Kilap', 'Float'), ('Terang', 'Float'), ('Nyala', 'Float')): I.new_socket(n, in_out='INPUT', socket_type='NodeSocket'+t)
    I.new_socket('Keluar', in_out='OUTPUT', socket_type='NodeSocketShader'); N = lambda x, n=None: (lambda o: (setattr(o, 'name', n or o.name), o)[1])(g.nodes.new('ShaderNode'+x)); L = g.links.new; i = g.nodes.new('NodeGroupInput'); o = g.nodes.new('NodeGroupOutput')
    geo = N('NewGeometry'); sx = N('SeparateXYZ'); L(geo.outputs['Normal'], sx.inputs[0]); mr = N('MapRange'); mr.inputs[1].default_value = -1; L(sx.outputs[2], mr.inputs[0]); am = N('MixRGB', 'AMB'); L(mr.outputs[0], am.inputs[0])
    tc = N('TexCoord'); s2 = N('SeparateXYZ'); L(tc.outputs['Reflection'], s2.inputs[0]); m2 = N('MapRange'); m2.inputs[1].default_value = -1; L(s2.outputs[2], m2.inputs[0]); r = N('ValToRGB', 'LINGKUNGAN'); L(m2.outputs[0], r.inputs[0]); e = r.color_ramp
    for k, (p, c) in enumerate(((0, '#3D4A50'), (.49, '#5C6A70'), (.515, '#D8D2C0'), (.56, '#7F9296'), (.66, '#8FB0BA'), (.70, '#E4F0F3'), (1, '#BFD9E2'))): q = e.elements[k] if k < 2 else e.elements.new(p); q.position = p; q.color = (*lin(c), 1)
    fr = N('Fresnel'); fr.inputs[0].default_value = 1.5; k = N('Math'); k.operation = 'MULTIPLY'; L(fr.outputs[0], k.inputs[0]); L(i.outputs['Kilap'], k.inputs[1]); cp = N('CombineXYZ'); [L(k.outputs[0], cp.inputs[j]) for j in range(3)]
    w = N('MixRGB'); L(i.outputs['Logam'], w.inputs[0]); L(cp.outputs[0], w.inputs[1]); L(i.outputs['Warna'], w.inputs[2]); en = N('MixRGB'); en.blend_type = 'MULTIPLY'; en.inputs[0].default_value = 1; L(r.outputs[0], en.inputs[1]); L(w.outputs[0], en.inputs[2]); e1 = N('Emission'); L(en.outputs[0], e1.inputs[0])
    nm = N('MixRGB'); L(i.outputs['Logam'], nm.inputs[0]); L(i.outputs['Warna'], nm.inputs[1]); nm.inputs[2].default_value = (0, 0, 0, 1); tr = N('MixRGB', 'DALAM'); tr.inputs[2].default_value = (*lin('#D6CCC4'), 1); L(i.outputs['Terang'], tr.inputs[0]); L(am.outputs[0], tr.inputs[1])
    ml = N('MixRGB'); ml.blend_type = 'MULTIPLY'; ml.inputs[0].default_value = 1; L(nm.outputs[0], ml.inputs[1]); L(tr.outputs[0], ml.inputs[2]); e2 = N('Emission'); L(ml.outputs[0], e2.inputs[0]); df = N('BsdfDiffuse'); L(nm.outputs[0], df.inputs[0]); e3 = N('Emission'); L(i.outputs['Warna'], e3.inputs[0]); L(i.outputs['Nyala'], e3.inputs[1])
    a = e1
    for b in (e2, df, e3): q = N('AddShader'); L(a.outputs[0], q.inputs[0]); L(b.outputs[0], q.inputs[1]); a = q
    L(a.outputs[0], o.inputs[0]); return g
def suasana(n):
    a, b, c, e = SUASANA[n]
    for g in (grup_toon(), grup_mobil()): m = g.nodes['AMB'].inputs; m[1].default_value = (*lin(a), 1); m[2].default_value = (*lin(b), 1)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'SUN': o.data.energy = e*math.pi/3.14; o.data.color = lin(c)
def matahari(arah=(-.55, -.62, .95)):
    l = bpy.data.lights.new('surya', 'SUN'); l.angle = 0; l.specular_factor = 0; o = bpy.data.objects.new('surya', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(arah).to_track_quat('Z', 'Y').to_euler(); o.visible_glossy = False; return o
def terang(objek, v=1):
    for o in objek:
        for sl in getattr(o, 'material_slots', ()):
            if sl.material and sl.material.use_nodes: [setattr(n.inputs[3], 'default_value', v) for n in sl.material.node_tree.nodes if n.type == 'GROUP' and n.node_tree.name in ('TOON', 'MOBIL')]
def tooni(kaca='#24303D', bening=()):
    """semua bahan jadi datar; kaca -> gelap mengilap, kecuali nama yang ada di bening (tetap tembus)"""
    g = grup_toon()
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get('toon') or m.users == 0: continue
        t = m.node_tree; P = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None); out = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'), None); m['toon'] = 1; m.cycles.emission_sampling = 'NONE'
        if not out: continue
        tembus = any(n.type == 'BSDF_TRANSPARENT' for n in t.nodes) or (P and P.inputs['Transmission Weight'].default_value > .3); q = t.nodes.new('ShaderNodeGroup'); q.node_tree = g
        if tembus and bening != 'semua':
            q.inputs[0].default_value = (*lin('#E9F1F5' if 'mika' in m.name or 'lampu' in m.name else kaca), 1); q.inputs[1].default_value = .30; t.links.new(q.outputs[0], out.inputs['Surface']); continue
        if tembus or not P: continue
        b = P.inputs; bc = b['Base Color']
        if m.name.startswith(('sigra_', 'rocky', 'MB_')) or m.get('mobil'):
            q.node_tree = grup_mobil(); q.inputs[0].default_value = bc.default_value[:]; q.inputs[1].default_value = b['Metallic'].default_value; q.inputs[2].default_value = max(b['Coat Weight'].default_value, .8 if b['Roughness'].default_value < .25 else .3 if b['Roughness'].default_value < .5 else 0); q.inputs[4].default_value = min(1.2, b['Emission Strength'].default_value*.5) if b['Emission Strength'].default_value else 0
            if any(n.type == 'MIX_SHADER' for n in t.nodes): x = next(n for n in t.nodes if n.type == 'MIX_SHADER'); t.links.new(q.outputs[0], x.inputs[1])
            else: t.links.new(q.outputs[0], out.inputs['Surface'])
            continue
        if bc.is_linked: t.links.new(bc.links[0].from_socket, q.inputs[0])
        else:
            c = list(bc.default_value); mt = b['Metallic'].default_value; q.inputs[0].default_value = c
        kl = .22*b['Coat Weight'].default_value+.30*b['Metallic'].default_value; q.inputs[1].default_value = kl if b['Roughness'].default_value < .5 else 0
        e = b['Emission Strength'].default_value; q.inputs[2].default_value = min(1.2, e*.6) if e > .05 else 0; t.links.new(q.outputs[0], out.inputs['Surface'])
def dunia_datar(c):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (*lin(c), 1); w.cycles.sampling_method = 'NONE'
    for a in ('diffuse', 'glossy', 'transmission', 'scatter', 'shadow'): setattr(w.cycles_visibility, a, False)
def cycles_datar(spp=6):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'FAST'; c.use_adaptive_sampling = False; c.max_bounces = 0; c.diffuse_bounces = c.glossy_bounces = c.transmission_bounces = 0; c.transparent_max_bounces = 32; c.use_light_tree = False; c.pixel_filter_type = 'BLACKMAN_HARRIS'; c.filter_width = 1.6; c.seed = 1
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.render.image_settings.file_format = 'PNG'; s.render.use_persistent_data = True
# ---------------------------------------------------------------- pengumpul bentuk: satu mesh per warna, ringan
def kaca_gedung(c):
    m = mat(c, .2, 0, .9); m['mobil'] = 1; return m
class Kumpul:
    def __init__(s): s.D = defaultdict(lambda: ([], []))
    def muka(s, V, F, c, M=None): v, f = s.D[c]; n = len(v); v += [(M@Vector(p))[:] if M else tuple(p) for p in V]; f += [tuple(n+i for i in q) for q in F]
    def kotak(s, M, uk, pos, c):
        x, y, z = uk[0]/2, uk[1]/2, uk[2]; a, b, d = pos; V = [(a+i*x, b+j*y, d+k*z) for i in (-1, 1) for j in (-1, 1) for k in (0, 1)]; s.muka(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], c, M)
    def tiang(s, M, r, h, pos, c, n=8, r2=None): r2 = r if r2 is None else r2; a, b, d = pos; V = [(a+q*math.cos(2*math.pi*i/n), b+q*math.sin(2*math.pi*i/n), d+z) for q, z in ((r, 0), (r2, h)) for i in range(n)]; s.muka(V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n)), tuple(range(n, 2*n))], c, M)
    def bola(s, M, r, pos, c, seed=0, sub=1, gepeng=1):
        if not hasattr(s, '_i'): s._i = {}
        if sub not in s._i: b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); b.verts.ensure_lookup_table(); s._i[sub] = ([v.co.copy() for v in b.verts], [tuple(v.index for v in f.verts) for f in b.faces]); b.free()
        V, F = s._i[sub]; R = random.Random(seed); s.muka([(pos[0]+v.x*r*R.uniform(.88, 1.1), pos[1]+v.y*r*R.uniform(.88, 1.1), pos[2]+v.z*r*gepeng*R.uniform(.9, 1.08)) for v in V], F, c, M)
    def jadi(s, G=None, nyala={}): return [mesh(v, f, (kaca_gedung(c) if c in ('#3E6E86', '#5B8FA3', '#4E86A0', '#A9CBD6', '#4FA3BF', '#2F8FA6') else mat(c, .9, 0, 0, nyala.get(c, 0))), G) for c, (v, f) in s.D.items()]
