"""Mode HD: bahan bertekstur (aspal, paving, plester, genteng, kaca, rumput, laut, daun), langit berawan, matahari lembut, pantulan asli."""
from toon import *
import toon, balikpapan as B, jalan_toon as J
S, Co, pi = math.sin, math.cos, math.pi
KACA_ = ('#3E6E86', '#5B8FA3', '#4E86A0', '#A9CBD6', '#A9C6CE', '#3E7690', '#6FA3B7', '#A9D2E2', '#2C5A55')
GENTENG = ('#B4512F', '#8E3B20', '#7E3B2A', '#5E2A1E', '#3C5E6E', '#2A4754', '#5C3B2C', '#432A1F', '#6B4636', '#4D3025')
RUMPUT, DAUN = ('#7DB35C', '#6FAE57', '#6FB257', '#63A54D', J.HJ2), ('#4E8F4F', '#6FAA4C', '#3F7E55', '#83B858', J.HJ, '#3B7A58', '#4E9A3F', '#6BB04A', '#3C8436')
BUNGA = ('#D8567A', '#E8A23C'); KAYU = ('#A5673C', '#A85A35', '#7A4B2C', '#6E4A33', '#94775A', '#7A5F45')
def bahan_hd(c):
    """satu bahan per warna; tekstur memakai posisi dunia sehingga tidak perlu UV"""
    k = 'HD_'+c
    if k in bpy.data.materials: return bpy.data.materials[k]
    m = bpy.data.materials.new(k); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; I = b.inputs; L = t.links.new; N = lambda x, **kw: (lambda o: ([setattr(o, a, v) for a, v in kw.items()], o)[1])(t.nodes.new('ShaderNode'+x)); g = N('NewGeometry'); P = g.outputs['Position']; warna = (*lin(c), 1); I['Base Color'].default_value = warna
    def noise(sk, d=4, r=.55, vec=None, skala=None):
        n = N('TexNoise'); n.inputs['Scale'].default_value = sk; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; v = vec or P
        if skala: q = N('Mapping'); q.inputs['Scale'].default_value = skala; L(v, q.inputs[0]); v = q.outputs[0]
        L(v, n.inputs['Vector']); return n.outputs[0]
    def ramp(f, *E):
        r = N('ValToRGB'); L(f, r.inputs[0]); e = r.color_ramp
        for i, (p, q) in enumerate(E): x = e.elements[i] if i < 2 else e.elements.new(p); x.position = p; x.color = (q, q, q, 1) if isinstance(q, (int, float)) else (*lin(q), 1)
        return r.outputs[0]
    def kali(a, f, k=1.0): x = N('MixRGB', blend_type='MULTIPLY'); x.inputs[0].default_value = k; (L(a, x.inputs[1]) if not isinstance(a, tuple) else setattr(x.inputs[1], 'default_value', a)); L(f, x.inputs[2]); return x.outputs[0]
    def campur(f, a, z): x = N('MixRGB'); L(f, x.inputs[0]) if not isinstance(f, float) else setattr(x.inputs[0], 'default_value', f); [(L(q, x.inputs[i]) if not isinstance(q, tuple) else setattr(x.inputs[i], 'default_value', q)) for i, q in ((1, a), (2, z))]; return x.outputs[0]
    def timbul(h, kuat, jarak=.05): u = N('Bump'); u.inputs['Strength'].default_value = kuat; u.inputs['Distance'].default_value = jarak; L(h, u.inputs['Height']); L(u.outputs[0], I['Normal'])
    if c in ('#5F6B74', '#647A84', '#66727A'):                                                     # aspal: butir, tambalan, jejak ban
        n1, n2, n3 = noise(38, 2, .7), noise(.35, 5, .6), noise(9, 3); x = kali((*lin('#4C5054'), 1), ramp(n1, (.3, .62), (.72, 1.35))); x = kali(x, ramp(n2, (.35, .72), (.65, 1.12))); L(x, I['Base Color']); L(ramp(n2, (.35, .55), (.7, .88)), I['Roughness']); timbul(n1, .55, .03)
    elif c == '#D9CCB4' or c == '#D9CDB8' or c == '#D8CDB8':                                      # paving bata
        q = N('TexBrick'); q.inputs['Scale'].default_value = 1; q.inputs['Mortar Size'].default_value = .022; q.inputs['Brick Width'].default_value = 1.05; q.inputs['Row Height'].default_value = .52; q.inputs['Color1'].default_value = (*lin('#C9B391'), 1); q.inputs['Color2'].default_value = (*lin('#B0987A'), 1); q.inputs['Mortar'].default_value = (*lin('#7E725F'), 1); L(P, q.inputs['Vector']); x = kali(q.outputs['Color'], ramp(noise(.5, 5), (.3, .74), (.7, 1.12))); L(kali(x, ramp(noise(24, 2), (.3, .85), (.7, 1.1))), I['Base Color']); I['Roughness'].default_value = .85; timbul(q.outputs['Fac'], -.6, .03)
    elif c in RUMPUT:
        x = campur(ramp(noise(.6, 5), (.35, 0), (.65, 1)), (*lin('#4F7A2C'), 1), (*lin('#86A848'), 1)); L(kali(x, ramp(noise(22, 3, .7), (.3, .5), (.7, 1.3))), I['Base Color']); I['Roughness'].default_value = .95; timbul(noise(30, 3, .8), 1, .12)
    elif c in KACA_:                                                                         # kaca: tiap ruang beda terang, pantulan langit
        q = N('VectorMath', operation='FLOOR'); s = N('VectorMath', operation='SCALE'); s.inputs['Scale'].default_value = .43; L(P, s.inputs[0]); L(s.outputs[0], q.inputs[0]); w = N('TexWhiteNoise'); L(q.outputs[0], w.inputs[0]); L(ramp(w.outputs[0], (0, '#0E1C24'), (.55, '#1D3642'), (.8, '#48636C'), (.93, '#B9AE93')), I['Base Color']); I['Roughness'].default_value = .035; I['Specular IOR Level'].default_value = .9; I['Coat Weight'].default_value = .7; I['Coat Roughness'].default_value = .02; timbul(noise(.5, 2), .05, .4)
        m['kaca'] = 1; L(ramp(w.outputs[0], (0, 0), (.45, 0), (.5, 1), (1, 1)), I['Emission Strength']); I['Emission Color'].default_value = (*lin('#FFC670'), 1); [t.links.remove(l) for l in list(t.links) if l.to_socket == I['Emission Strength']]; I['Emission Strength'].default_value = 0
    elif c in GENTENG:
        w = N('TexWave', bands_direction='X'); w.inputs['Scale'].default_value = 1.35; L(P, w.inputs['Vector']); w2 = N('TexWave', bands_direction='Y'); w2.inputs['Scale'].default_value = 1.35; L(P, w2.inputs['Vector']); x = kali(warna, ramp(noise(3, 5), (.3, .6), (.7, 1.35))); L(kali(x, ramp(w.outputs[1], (0, .55), (.5, 1.1))), I['Base Color']); I['Roughness'].default_value = .75; timbul(w.outputs[1], .8, .12)
    elif c in DAUN:
        o = N('ObjectInfo'); L(kali(campur(ramp(noise(1.1, 3), (.35, 0), (.65, 1)), (*lin('#3C6B22'), 1), (*lin('#7FA13A'), 1)), ramp(noise(9, 2), (.3, .7), (.7, 1.25))), I['Base Color']); I['Roughness'].default_value = .5; I['Subsurface Weight'].default_value = 0
        tr = N('BsdfTranslucent'); tr.inputs[0].default_value = (*lin('#9CC23E'), 1); mx = N('MixShader'); mx.inputs[0].default_value = .32; L(b.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], t.nodes['Material Output'].inputs[0])
    elif c in KAYU: L(kali(warna, ramp(noise(3, 5, .6, None, (1, 1, .16)), (.3, .5), (.7, 1.25))), I['Base Color']); I['Roughness'].default_value = .7; timbul(noise(6, 4, .6, None, (1, 1, .16)), .35, .04)
    elif c in ('#2F8FA6', '#5DBCC0', '#BFE6DE', '#4FA3BF'): I['Base Color'].default_value = (*lin({'#2F8FA6': '#16566B', '#5DBCC0': '#2C8E95', '#BFE6DE': '#CDE6DF'}.get(c, '#2C8E9F')), 1); I['Roughness'].default_value = .12; timbul(noise(.45, 6, .62), .8, .5)
    elif c == '#EBD6A8': L(kali(warna, ramp(noise(.8, 5), (.3, .8), (.7, 1.08))), I['Base Color']); I['Roughness'].default_value = .95; timbul(noise(2.5, 5), .5, .15)
    elif c in ('#4A5A63', '#4A5A63', '#8A979C', '#7A8186', GELAP_, '#5B6B74', '#3A4850'): I['Metallic'].default_value = .6; I['Roughness'].default_value = .42
    elif c in ('#B9A88C', '#C6B699', '#9C8A6E', '#6E7B82', '#7F8C92'):                                # batu
        v = N('TexVoronoi', feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value = .95; L(P, v.inputs['Vector']); L(kali(kali(warna, ramp(v.outputs[0], (0, .42), (.07, 1.0))), ramp(noise(2, 5), (.3, .62), (.7, 1.25))), I['Base Color']); I['Roughness'].default_value = .88; timbul(ramp(v.outputs[0], (0, 0), (.09, 1)), .8, .08)
    elif c in ('#A8743A', '#6E451C', '#3A2A1C', '#2A1E14', '#2C5A55', '#3A2A1C', '#2A1E14'): I['Base Color'].default_value = (*lin({'#A8743A': '#8A5A2A', '#6E451C': '#4A2D12'}.get(c, '#2E2119')), 1); I['Metallic'].default_value = .85; L(ramp(noise(3, 4), (.3, .28), (.7, .5)), I['Roughness']); timbul(noise(5, 4), .2, .05)
    elif c in ('#D9B36A', '#D9A43A'): I['Base Color'].default_value = (*lin('#C99A4A'), 1); I['Metallic'].default_value = .55; I['Roughness'].default_value = .38; timbul(noise(6, 3), .12, .04)
    elif c in ('#F7F3E6', '#F4EDD8', '#2E3338', '#F7F0DA'): L(kali(warna, ramp(noise(5, 6, .7), (.32, .52), (.55, 1.0))), I['Base Color']); I['Roughness'].default_value = .8            # cat jalan aus
    else:                                                                                   # plester bercat: noda halus, lumut di kaki tembok, garis bekas hujan
        x = kali(warna, ramp(noise(.45, 5), (.3, .86), (.7, 1.05))); x = kali(x, ramp(noise(1.2, 5, .6, None, (.5, .5, .07)), (.30, .78), (.60, 1.0)), .55); z = N('SeparateXYZ'); L(P, z.inputs[0]); mr = N('MapRange'); mr.inputs[2].default_value = 2.2; mr.inputs[3].default_value = .62; mr.inputs[4].default_value = 1; L(z.outputs[2], mr.inputs[0]); L(kali(x, mr.outputs[0]), I['Base Color']); I['Roughness'].default_value = .72; timbul(noise(14, 4, .65), .18, .03)
    return m
GELAP_ = B.GELAP
# ---------------------------------------------------------------- bentuk yang diganti lebih rinci
def daun_awan(K, M, pusat, r, seed, n, uk, gepeng=.75, c=None):
    """gumpalan daun: ratusan helai kecil di sekitar permukaan bola"""
    R = random.Random(seed); D = defaultdict(lambda: ([], []))
    for i in range(n):
        z = R.uniform(-.75, 1); a = R.uniform(0, 2*pi); q = math.sqrt(max(0, 1-z*z)); d = Vector((q*Co(a), q*S(a), z)); p = Vector(pusat)+Vector((d.x, d.y, d.z*gepeng))*r*R.uniform(.62, 1.06); u = Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.6, .4))).normalized(); w = u.cross(d+Vector((R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(-.3, .5)))).normalized(); s = uk*R.uniform(.7, 1.3); V, F = D[c or R.choice(DAUN[:4])]; k = len(V); V += [p-u*s, p+w*s*.42, p+u*s, p-w*s*.42]; F.append((k, k+1, k+2, k+3))
    for w, (V, F) in D.items(): K.muka(V, F, w, M)
def pohon(K, M, s=1, seed=0, bak=True):
    R = random.Random(seed)
    if bak: K.kotak(M, (2.8, 2.8, .42), (0, 0, 0), '#8E9AA0'); K.kotak(M, (2.4, 2.4, .1), (0, 0, .36), J.HJ2)
    def dahan(a, b, r0, r1, n=8):
        a, b = Vector(a), Vector(b); m = (a+b)/2+Vector((R.uniform(-.25, .25), R.uniform(-.25, .25), .15)); P = [a, a.lerp(m, .6), m, m.lerp(b, .6), b]; V = []
        for i, p in enumerate(P): t = (b-a).normalized(); u = t.orthogonal().normalized(); w = t.cross(u); r = r0+(r1-r0)*i/4; V += [p+(u*Co(2*pi*k/n)+w*S(2*pi*k/n))*r for k in range(n)]
        K.muka(V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(4) for k in range(n)], '#6E4A33', M)
    dahan((0, 0, .3), (.1*s, 0, 3.9*s), .40*s, .27*s, 10)
    for i in range(7): a = i*2.4+R.random()*.6; r = R.uniform(1.6, 3.0)*s; e = (r*Co(a), r*S(a), R.uniform(5.4, 6.9)*s); dahan((.1*s, 0, 3.7*s), e, .19*s, .06*s, 6); daun_awan(K, M, (e[0], e[1], e[2]+.3*s), R.uniform(1.35, 1.9)*s, seed*31+i, 330, .27*s)
    daun_awan(K, M, (0, 0, 7.3*s), 1.9*s, seed*31+9, 420, .27*s)
def semak(K, M, n=4, seed=0): [daun_awan(K, M, (.75*i, 0, .42), .56, seed*13+i, 190, .13, .85) for i in range(n)]
def palem(K, M, s=1, seed=0):
    R = random.Random(seed); n = 12; l = R.uniform(-.9, .9); V = []
    for i in range(21): u = i/20; r = .33-.15*u+(.035 if i % 2 else 0)+.22*max(0, 1-u*7)**2; V += [((l*u*u+r*Co(2*pi*k/n))*s, r*S(2*pi*k/n)*s, 10*u*s) for k in range(n)]
    K.muka(V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(20) for k in range(n)], '#94775A', M); [K.bola(M, .27*s, ((l+.34*Co(a))*s, .34*S(a)*s, (9.65+.1*S(a*3))*s), '#8A9A3A', int(a*9), 2) for a in (0, 1.3, 2.6, 3.9, 5.2)]
    for i in range(17):                                                                     # pelepah: tulang + puluhan helai daun yang menjuntai
        a = i*2.4; Lp = R.uniform(3.5, 4.4); el = R.uniform(.3, 1.9); c = ('#4E9A3F', '#6BB04A', '#3C8436')[i % 3]; T = lambda u: Vector((l+Co(a)*Lp*u, S(a)*Lp*u, 10+el*S(u*2.2)-2.7*u*u)); sd = Vector((-S(a), Co(a), 0)); V, F = [], []
        for k in range(12): p, q = T(k/12), T((k+1)/12); m = len(V); w = .035*(1-k/13); V += [p-sd*w, p+sd*w, q+sd*w, q-sd*w]; F.append((m, m+1, m+2, m+3))
        for k in range(2, 30):
            u = k/30; p = T(u); d = (T(min(1, u+.03))-T(u-.03)).normalized(); h = 1.15*S(pi*min(1, .10+u*.88))**.7
            for g in (-1, 1): e = p+sd*g*h*.86+d*h*.50-Vector((0, 0, h*(.38+.2*u))); m = len(V); mm = p.lerp(e, .5)+Vector((0, 0, .06)); V += [p-d*.05, p+d*.05, mm+d*.055, e, mm-d*.055]; F.append((m, m+1, m+2, m+3, m+4))
        K.muka([(v*s)[:] for v in V], F, c, M)
def pasang_hd():
    B.HD_ = True; B.pohon, B.palem, B.semak, J.semak = pohon, palem, semak, semak; toon.kaca_gedung = bahan_hd
    def jadi(s, G=None, nyala={}):
        O = []
        for c, (v, f) in s.D.items():
            o = mesh(v, f, bahan_hd(c), G); O.append(o)
            if c in ('#A8743A', '#6E451C', '#94775A', '#6E4A33') or (c in DAUN): [setattr(p, 'use_smooth', True) for p in o.data.polygons]
            elif len(f) < 9000 and c not in RUMPUT+KACA_+('#5F6B74', '#D9CCB4', '#2F8FA6', '#5DBCC0', '#EBD6A8', '#C4B598', '#F7F3E6'): b = o.modifiers.new('b', 'BEVEL'); b.width = .045; b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50); b.use_clamp_overlap = True; b.harden_normals = False
        return O
    Kumpul.jadi = jadi
LANGIT = dict(siang=('#2F6FB8', '#A9CFE6', '#FFF3DE', 1.0, '#FFE2B8', 4.6, (-.55, -.62, .80), .0), hujan=('#5B6B7A', '#A3B2BD', '#BAC5CC', 1.45, '#D9E4EC', .9, (-.4, -.5, 1), 1.0), senja=('#3E66A8', '#C9AFC0', '#FFC98E', .95, '#FFBE84', 3.8, (-.62, -.70, .42), .15), malam=('#101C4A', '#2C4080', '#5A5C96', .62, '#9DB4F0', .8, (-.4, -.5, 1), .1))
LANGIT['kabin_hujan'] = LANGIT['hujan']
def langit_hd(n):
    """langit bergradasi dengan awan; juga menerangi dan memantul di mobil"""
    a, b, h, k, cm, em, ar, md = LANGIT[n]; s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; t = w.node_tree; L = t.links.new; N = lambda x: t.nodes.new('ShaderNode'+x); bg = t.nodes['Background']; g = N('TexCoord'); x = N('SeparateXYZ'); L(g.outputs['Generated'], x.inputs[0])
    r = N('ValToRGB'); L(x.outputs[2], r.inputs[0]); e = r.color_ramp; e.elements[0].color = (*lin(h), 1); e.elements[1].color = (*lin(a), 1); e.elements[1].position = .75; q = e.elements.new(.16); q.color = (*lin(b), 1); q = e.elements.new(.02); q.color = (*lin(h), 1); e.elements[0].position = 0
    dv = N('Math'); dv.operation = 'ADD'; dv.inputs[1].default_value = .16; L(x.outputs[2], dv.inputs[0]); vv = N('VectorMath'); vv.operation = 'DIVIDE'; L(g.outputs['Generated'], vv.inputs[0]); cb = N('CombineXYZ'); [L(dv.outputs[0], cb.inputs[i]) for i in range(3)]; L(cb.outputs[0], vv.inputs[1]); no = N('TexNoise'); no.inputs['Scale'].default_value = 1.5; no.inputs['Detail'].default_value = 8; no.inputs['Roughness'].default_value = .55; L(vv.outputs[0], no.inputs['Vector']); cr = N('ValToRGB'); L(no.outputs[0], cr.inputs[0]); cr.color_ramp.elements[0].position = .50-.25*md; cr.color_ramp.elements[1].position = .68-.1*md; mu = N('Math'); mu.operation = 'MULTIPLY'; L(cr.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = .85
    mx = N('MixRGB'); L(mu.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[1]); mx.inputs[2].default_value = (*lin({'siang': '#FFFFFF', 'senja': '#FFD9C2', 'malam': '#2A3560'}.get(n, '#8B98A3')), 1); L(mx.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = k; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512
    l = bpy.data.lights.new('surya', 'SUN'); l.angle = math.radians(1.2); l.energy = em; l.color = lin(cm); o = bpy.data.objects.new('surya', l); s.collection.objects.link(o); o.rotation_euler = Vector(ar).to_track_quat('Z', 'Y').to_euler(); o.visible_glossy = False
def cycles_hd(spp=24):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoising_quality = 'HIGH'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 24; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.use_light_tree = False
    v = s.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; v.exposure = .15; s.render.image_settings.file_format = 'PNG'; s.render.use_persistent_data = True
def kaca_bersih():
    """sisi dalam kaca tidak memantul, supaya kabin terlihat terang dan wajah jelas"""
    for m in bpy.data.materials:
        if not (m.use_nodes and '_kaca_' in m.name) or any(q in m.name for q in ('merah', 'mika')): continue
        t = m.node_tree; x = next((n for n in t.nodes if n.type == 'MIX_SHADER'), None); f = next((n for n in t.nodes if n.type == 'FRESNEL'), None)
        if not x or not f: continue
        g = t.nodes.new('ShaderNodeNewGeometry'); a = t.nodes.new('ShaderNodeMath'); a.operation = 'SUBTRACT'; a.inputs[0].default_value = .75; b = t.nodes.new('ShaderNodeMath'); b.operation = 'MULTIPLY'; c = t.nodes.new('ShaderNodeMath'); c.operation = 'MAXIMUM'; c.inputs[1].default_value = 0; t.links.new(g.outputs['Backfacing'], a.inputs[1]); t.links.new(a.outputs[0], c.inputs[0]); t.links.new(f.outputs[0], b.inputs[0]); t.links.new(c.outputs[0], b.inputs[1]); t.links.new(b.outputs[0], x.inputs[0])
