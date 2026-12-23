"""5 gaya visual untuk adegan yang sama. python gaya.py <folder> <1,2,3,4,5> [lebar] [sampel] -> raw1..5.png
1 sinematik, 2 tanah liat, 3 komik, 4 neon malam, 5 miniatur"""
import sys; import seri_sales as SS
from seri_sales import *
T = 1.6

def semua(): return [m for m in bpy.data.materials if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes]
def bsdf(m): return m.node_tree.nodes['Principled BSDF'].inputs
def warnai(peta):
    """ganti warna material; peta {warna lama: (warna baru, kasar)}"""
    for (k, m) in _mat().items():
        if k[0] in peta: c, q = peta[k[0]]; b = bsdf(m); b['Base Color'].default_value = (*lin(c), 1); b['Roughness'].default_value = q
def _mat():
    import lib; return lib._m
def lampu(tipe, loc, ke, e, col, size=2, spot=None):
    l = bpy.data.lights.new('l', tipe); l.energy = e; l.color = lin(col); o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o)
    if tipe == 'AREA': l.size = size
    if tipe == 'SUN': l.angle = math.radians(size)
    o.location = loc; o.rotation_euler = (Vector(ke)-o.location).to_track_quat('-Z', 'Y').to_euler(); return o
def padam():
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
def dunia(col, k): b = bpy.context.scene.world.node_tree.nodes['Background'].inputs; b[0].default_value = (*lin(col), 1); b[1].default_value = k
_wajah = Tokoh.wajah
def wajah_terbuka(s, **k): k['kacamata'] = False; return _wajah(s, **k)       # wajah Dio terlihat, tanpa kacamata
def bangun(): Tokoh.wajah = wajah_terbuka; reset(); pose = SS.f1(); pose(T); return bpy.context.scene.camera

def g1():
    """film animasi: sore keemasan, lensa dangkal"""
    cam = bangun(); padam(); dunia('#BFD3F2', .38)
    warnai({'#FFBE2E': ('#E9DCC6', .8), '#F5AE1C': ('#D9C7A8', .8), 'yellow': ('#8A5A34', .5), '#FFCB45': ('#A8713F', .42), '#FFF0C4': ('#FFD9A0', .5)})
    for k, m in _mat().items():
        if k[0] == '#FFF0C4': bsdf(m)['Emission Strength'].default_value = 1.6
    lampu('SUN', (-7, -3, 6), (0, 1, 0), 4.2, '#FFC27A', 2.5); lampu('AREA', (5, -6, 4), (0, 0, 1.6), 260, '#A9C6FF', 5); lampu('AREA', (3.5, 5.5, 5), (-.4, -.8, 2.2), 420, '#FFDCA8', 1.6)
    cam.data.lens = 60; aim(cam, (.15, 0, 2.5), 14.2, -7, 5); cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 13.1; cam.data.dof.aperture_fstop = .2
    bpy.context.scene.view_settings.exposure = .05

def g2():
    """tanah liat: matte, bekas jari, warna plastisin"""
    cam = bangun(); padam(); dunia('#FFF4E4', .55)
    for m in semua():
        t = m.node_tree; b = bsdf(m); b['Roughness'].default_value = .78; b['Coat Weight'].default_value = 0; b['Metallic'].default_value = 0; b['Specular IOR Level'].default_value = .3; b['Transmission Weight'].default_value = 0
        g = t.nodes.new('ShaderNodeNewGeometry'); n1 = t.nodes.new('ShaderNodeTexNoise'); n2 = t.nodes.new('ShaderNodeTexNoise'); w = t.nodes.new('ShaderNodeTexWave'); a = t.nodes.new('ShaderNodeMath'); a2 = t.nodes.new('ShaderNodeMath'); bp = t.nodes.new('ShaderNodeBump')
        for n in (n1, n2, w): t.links.new(g.outputs['Position'], n.inputs['Vector'])
        n1.inputs['Scale'].default_value = 5; n2.inputs['Scale'].default_value = 30; n2.inputs['Detail'].default_value = 5; w.inputs['Scale'].default_value = 9; w.inputs['Distortion'].default_value = 14; w.wave_type = 'RINGS'
        a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 1.6; t.links.new(n1.outputs[0], a.inputs[0]); t.links.new(n2.outputs[0], a.inputs[2]); a2.operation = 'MULTIPLY_ADD'; a2.inputs[1].default_value = .22; t.links.new(w.outputs[1], a2.inputs[0]); t.links.new(a.outputs[0], a2.inputs[2])
        bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .055; t.links.new(a2.outputs[0], bp.inputs['Height']); t.links.new(bp.outputs[0], b['Normal'])
    warnai({'#FFBE2E': ('#6FB7B0', .8), '#F5AE1C': ('#5FA59E', .8), 'yellow': ('#E9C79A', .8), '#FFCB45': ('#F1D3A8', .8), '#FFF0C4': ('#FBEBCB', .8), '#F7C55A': ('#E79A6A', .8), '#FBD583': ('#F0B98A', .8)})
    lampu('AREA', (-5, -6, 7), (0, 0, 1.5), 1250, '#FFE9CC', 3); lampu('AREA', (6, -4, 3), (0, 0, 1.5), 240, '#CFE0FF', 5); lampu('AREA', (3, 6, 7), (0, 3, 2), 350, '#FFF1DC', 3)

def g3():
    """komik: bayangan tegas dua nada + garis tinta"""
    cam = bangun(); padam(); dunia('#FFFFFF', 0)
    for m in semua():
        t = m.node_tree; col = tuple(bsdf(m)['Base Color'].default_value); L = sum(col[:3])/3; em = t.nodes.new('ShaderNodeEmission'); tn = t.nodes.new('ShaderNodeBsdfToon'); ad = t.nodes.new('ShaderNodeAddShader')
        em.inputs[0].default_value = tuple(c*k for c, k in zip(col[:3], (.92, .88, 1.05)))+(1,); em.inputs[1].default_value = .50; tn.inputs[0].default_value = col; tn.inputs['Size'].default_value = .82; tn.inputs['Smooth'].default_value = .02
        [(t.links.new(k.from_socket, em.inputs[0]), t.links.new(k.from_socket, tn.inputs[0])) for k in list(bsdf(m)['Base Color'].links)]; t.links.new(em.outputs[0], ad.inputs[0]); t.links.new(tn.outputs[0], ad.inputs[1]); t.links.new(ad.outputs[0], next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL').inputs[0])
    tinta = bpy.data.materials.new('tinta'); tinta.use_nodes = True; t = tinta.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.006, .007, .02, 1); tr = t.nodes.new('ShaderNodeBsdfTransparent'); mx = t.nodes.new('ShaderNodeMixShader'); g = t.nodes.new('ShaderNodeNewGeometry'); lp = t.nodes.new('ShaderNodeLightPath'); q = t.nodes.new('ShaderNodeMath'); o = t.nodes.new('ShaderNodeOutputMaterial'); q.operation = 'SUBTRACT'; q.use_clamp = True
    t.links.new(lp.outputs['Is Camera Ray'], q.inputs[0]); t.links.new(g.outputs['Backfacing'], q.inputs[1]); t.links.new(q.outputs[0], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(e.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0])
    bpy.context.view_layer.update()
    for ob in [x for x in bpy.data.objects if x.type in ('MESH', 'CURVE')]:
        d = sorted(ob.dimensions); sc = sum(abs(v) for v in ob.matrix_world.to_scale())/3; y = ob.matrix_world.translation.y
        if d[2] > 11 or d[1] < .05 or not len(ob.data.materials): continue
        ob.data.materials.append(tinta); md = ob.modifiers.new('tinta', 'SOLIDIFY'); md.thickness = -(.034 if y < 1 else .024 if y < 5 else .018)/sc*min(1, d[1]/.35+.25); md.offset = -1; md.use_flip_normals = True; md.material_offset = len(ob.data.materials)-1; md.use_rim = False
    lampu('SUN', (-8, -4.5, 7), (0, 0, 0), 2.2, '#FFF6E6', 0); bpy.context.scene.cycles.transparent_max_bounces = 24

def g4():
    """neon malam: lantai basah memantul"""
    cam = bangun(); padam(); dunia('#1A1440', .22)
    warnai({'#FFBE2E': ('#1B1640', .5), '#F5AE1C': ('#120E30', .5), 'yellow': ('#14102E', .12), '#FFCB45': ('#1C1742', .10), '#FFF0C4': ('#141B48', .5), '#F7C55A': ('#1E1A55', .6), '#FBD583': ('#2A2470', .6), '#FFF3D6': ('#2A2460', .5)})
    for k, m in _mat().items():
        if k[0] == '#FFF0C4': bsdf(m)['Emission Color'].default_value = (*lin('#141B48'), 1)
    for o in bpy.data.objects:
        if o.type == 'FONT' and o.data.body == 'DAIHATSU': o.data.materials.clear(); o.data.materials.append(mat('#FF3040', .4, emit=1.6)); [(k.data.materials.clear(), k.data.materials.append(mat('#0E0B24', .4))) for k in o.parent.children if k.type == 'MESH']
    pk, cy = mat('#FF3DB8', .4, emit=6), mat('#28D8FF', .4, emit=6)
    tube([(-1.35, 7.7, 4.95), (2.45, 7.7, 4.95), (2.45, 7.7, 3.35), (-1.35, 7.7, 3.35)], .045, pk, None, True, False); [tube([(x, 7.8, 0), (x, 7.8, 3.1)], .05, m, None, False, False) for x, m in ((-1.62, cy), (2.52, cy), (-4.2, pk))]
    tube([(-6, 7.75, .42), (6, 7.75, .42)], .04, pk, None, False, False); R = 2.05
    tube([(R*Co(a)-.1, -.4+R*.72*S(a), .03) for a in (2*pi*i/60 for i in range(60))], .032, cy, None, True, False)
    lampu('AREA', (-5, -1, 3.5), (-.4, 0, 1.8), 330, '#FF3DB8', 2); lampu('AREA', (5, .5, 3.5), (0, 0, 1.6), 380, '#28C8FF', 2); lampu('AREA', (-1.5, -8, 4.5), (-.5, 0, 2), 560, '#E2DCFF', 3); lampu('AREA', (0, 6, 6), (0, 2.6, 1), 260, '#8A5CFF', 3)

def g5():
    """miniatur isometrik: ruangan mainan di atas alas"""
    asli = SS.l1, SS.Tokoh; X0, X1, Y0, Y1, H = -3.6, 3.7, -2.7, 5.6, 4.7; mx, my = (X0+X1)/2, (Y0+Y1)/2
    def ruang():
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.dimensions.x > 300: o.location.z = -.62
        box((X1-X0+.2, .22, H), (mx+.0, Y1+.1, 0), mat('#F6E7CC', .85), None, .05); box((.22, Y1-Y0+.2, H), (X0-.1, my, 0), mat('#EBD6B2', .85), None, .05); box((X1-X0+.5, Y1-Y0+.5, .55), (mx-.05, my+.05, -.6), mat('#B9753C', .5), None, .10); box((X1-X0+.1, Y1-Y0+.1, .04), (mx, my, -.03), mat('#F4C987', .6), None, 0)
        for i in range(1, 10): box((.03, Y1-Y0, .006), (X0+.74*i, my, .01), mat('#DDA85F', .7), None, 0)
        jendela((-2.45, Y1-.05, 2.75), 1.7, 2.5, langit='#CFEDF8'); papan_nama((.35, Y1-.1, 3.85), 3.1); rak((2.85, Y1-.4, 0), 1.45, 4, .95, 'white', 4); meja((-2.95, 2.0, 0), 90, 1.0); pot((-3.05, -.55, 0), .85); pot((3.15, 3.5, 0), .95)
        F = bingkai((0, 0, 0), 1.3, 1.0, '#F29A5B', 'white'); F.location = (X0+.06, .1, 3.3); F.rotation_euler[2] = math.radians(90); text('SALES', .22, (0, -.07, .08), mat('white'), F, depth=.004, bevel=0); text('HEBAT', .22, (0, -.07, -.18), mat('white'), F, depth=.004, bevel=0)
        return lambda t: None
    SS.l1 = ruang; SS.Tokoh = lambda g, loc, rot, sk: asli[1](g, (-.2, -1.0, 0), 34, 1.6); cam = bangun(); SS.l1, SS.Tokoh = asli; padam(); dunia('#EAF2FF', .5); warnai({'yellow': ('#8CC9E8', .9)})
    lampu('SUN', (6, -9, 12), (0, 0, 0), 2.6, '#FFF0DA', 4); lampu('AREA', (-6, -9, 9), (0, 1, 1), 700, '#FFE6C8', 5)
    cam.data.lens = 150; aim(cam, (mx+.05, my, 2.85), 87, 41, 25)

if __name__ == '__main__':
    A = sys.argv[1:]; d = A[0]; w = int(A[2]) if len(A) > 2 else 1080; spp = int(A[3]) if len(A) > 3 else 48; os.makedirs(d, exist_ok=True)
    for i in A[1].split(','): globals()['g'+i](); render(os.path.abspath(f'{d}/raw{i}.png'), w, w*16//9, spp)
