"""Dunia ciptaan Maharaja Gulita: pulau batu melayang, sungai lava, dua bulan, istana, singgasana dan panggung mobil.
python dunia_gulita.py <folder> poster,dunia,tawar [skala] [sampel]     (0,0,0) = tempat tokoh berdiri, kamera dari -Y"""
from gulita import *; import gulita as GL
from ruang import lampu_area, dunia_, unit
def langit():
    m = bpy.data.materials.new('langit'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); L = t.links.new; g = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); n = N.new('ShaderNodeTexNoise'); mp = N.new('ShaderNodeMapping'); ad = N.new('ShaderNodeMath'); r = N.new('ShaderNodeValToRGB'); e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); mu = N.new('ShaderNodeMath')
    L(g.outputs['Generated'], sx.inputs[0]); L(g.outputs['Generated'], mp.inputs[0]); mp.inputs['Scale'].default_value = (3.2, 1, 6.5); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = .9; L(mp.outputs[0], n.inputs['Vector']); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = .34; mu.inputs[2].default_value = -.17; L(n.outputs[0], mu.inputs[0]); L(mu.outputs[0], ad.inputs[0]); L(sx.outputs[2], ad.inputs[1]); L(ad.outputs[0], r.inputs[0])
    C_ = r.color_ramp; C_.elements[0].position = .0; C_.elements[0].color = (*lin('#FF9A3D'), 1); C_.elements[1].position = 1; C_.elements[1].color = (*lin('#0C0618'), 1)
    for p, c in ((.14, '#F0602F'), (.26, '#A82C5C'), (.42, '#56207A'), (.62, '#27104A')): C_.elements.new(p).color = (*lin(c), 1)
    L(r.outputs[0], e.inputs[0]); e.inputs[1].default_value = .95; L(e.outputs[0], o.inputs[0]); q = mesh([(-150, 120, -25), (150, 120, -25), (150, 120, 95), (-150, 120, 95)], [(0, 1, 2, 3)], m); q.visible_shadow = False; mesh([(-300, 121, -160), (300, 121, -160), (300, 121, -24), (-300, 121, -24)], [(0, 1, 2, 3)], mat('#F08038', .9, emit=.8)).visible_shadow = False
    R = random.Random(1); st = mat('#FFF1E0', emit=3)
    for i in range(260): z = R.uniform(18, 92); ball(R.uniform(.05, .20), (R.uniform(-90, 90), 118, z), st, None, 1)
def bulan(loc, r, col, tepi=None):
    m = bpy.data.materials.new('bulan'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; v = t.nodes.new('ShaderNodeTexNoise'); g = t.nodes.new('ShaderNodeTexCoord'); c = t.nodes.new('ShaderNodeValToRGB'); v.inputs['Scale'].default_value = 2.6; v.inputs['Detail'].default_value = 6; t.links.new(g.outputs['Generated'], v.inputs['Vector']); t.links.new(v.outputs[0], c.inputs[0]); c.color_ramp.elements[0].position = .38; c.color_ramp.elements[1].position = .62; k = lin(col); c.color_ramp.elements[0].color = (*[x*.42 for x in k], 1); c.color_ramp.elements[1].color = (*k, 1); t.links.new(c.outputs[0], b.inputs['Emission Color']); b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Emission Strength'].default_value = 1.05
    o = ball(r, loc, m, None, 5); o.visible_shadow = False; a = asap((loc[0], loc[1]+r*1.3, loc[2]), r*1.9, r*1.9, col, None, .8, 0, .55)
    if tepi: c = tube([(loc[0]+r*1.75*Co(2*pi*i/48), loc[1]+r*1.2*S(2*pi*i/48), loc[2]+r*.42*Co(2*pi*i/48+.5)) for i in range(48)], r*.045, mat(tepi, emit=.9), None, True); c.visible_shadow = False
def batu(loc, r, h, m, seed=0, puncak=True):
    """pulau melayang: atas datar, bawah meruncing"""
    N, K = 40, 16; vs = [(0, 0, .02*h)]; fs = []
    for k in range(1, K+1):
        u = k/K; q = r*(u/.35 if u < .35 else (1-(u-.35)/.65)**.72); z = 0 if u < .35 else -h*((u-.35)/.65)**1.25
        for i in range(N): a = 2*pi*i/N; p = Vector((Co(a), S(a), 0)); d = noise.noise(p*1.6+Vector((seed, k*.33, 0)))*.34+noise.noise(p*4+Vector((0, seed, k*.8)))*.17; qq = q*(1+d*(1 if u > .25 else u*3)); vs.append((qq*Co(a), qq*S(a), z+(noise.noise(Vector((qq*Co(a), qq*S(a), seed))*.9)*.05*h if u < .4 else d*h*.10)))
    fs = [(0, 1+i, 1+(i+1) % N) for i in range(N)]+[(1+(k-1)*N+i, 1+k*N+i, 1+k*N+(i+1) % N, 1+(k-1)*N+(i+1) % N) for k in range(1, K) for i in range(N)]; o = mesh(vs, fs, m, None, 28); o.location = loc; return o
def rumpun(loc, s=1, seed=0, col=None):
    """rumpun kristal"""
    R = random.Random(seed); G = empty(loc, R.uniform(0, 360), s)
    for i in range(8): h = R.uniform(.5, 1.7)*(1.25 if i == 0 else .8); a = R.uniform(0, 360); G2 = empty((0, 0, -.1), a, 1, G); kristal((R.uniform(0, .32), 0, 0), h*.13, h, mat(col or ('#8C4BE0', '#6A2FD0', '#B87BFF')[i % 3], .06, 0, 1, (1.1, .5, 1.6)[i % 3], .0), G2, (0, R.uniform(5, 38) if i else 0, 0), 6, seed*9+i)
def obor(x, y, z=0, h=2.3):
    """tiang lentera api jingga"""
    ob = mat('#1A1322', .3, .2, .5); G = empty((x, y, z)); cyl(.30, .16, (0, 0, 0), ob, G, .02, n=8); cyl(.10, h, (0, 0, .16), ob, G, 0, n=8, r2=.07)
    for q in (.5, h*.6, h): cyl(.13, .05, (0, 0, q), emas(), G, .01, n=16)
    for i in range(4): a = pi/2*i+.78; tube([(.06*Co(a), .06*S(a), h+.1), (.30*Co(a), .30*S(a), h+.32), (.26*Co(a), .26*S(a), h+.66), (.36*Co(a), .36*S(a), h+.86)], .022, emas(), G)
    R = random.Random(int(x*10+y)); ball(.13, (0, 0, h+.34), mat('#FFD27A', emit=7), G, 3)
    for i in range(6): a = R.uniform(0, 6.3); selang([Vector((.10*Co(a+2.6*u)*(1-u*.5), .10*S(a+2.6*u)*(1-u*.5), h+.26+.75*u*R.uniform(.9, 1.1))) for u in (k/12 for k in range(13))], [.075*(1-k/12)**.8+.002 for k in range(13)], bara(4+i % 3*2), G, 3)
    asap((x, y+.1, z+h+.45), .95, 1.0, '#FF7A1E', None, .9, 0, .5); l = bpy.data.lights.new('ob', 'POINT'); l.energy = 95; l.color = lin('#FF9148'); l.shadow_soft_size = .25; o = bpy.data.objects.new('ob', l); bpy.context.scene.collection.objects.link(o); o.location = (x, y-.1, z+h+.5)
def menara(x, y, z, r, h, seed=0):
    R = random.Random(seed); d = mat('#1D1230', .7); d2 = mat('#130B22', .6); w = mat('#FF9A3D', emit=1.7); cyl(r, h, (x, y, z), d, None, 0, n=8, r2=r*.72); cyl(r*.98, h*.07, (x, y, z+h), d2, None, 0, n=8, r2=r*1.15); cyl(r*1.12, h*.62, (x, y, z+h*1.07), d2, None, 0, n=8, r2=.02); [cyl(r*(1.02-.28*q), h*.02, (x, y, z+h*q), d2, None, 0, n=8) for q in (.3, .6, .85)]
    for i in range(int(h*.8)): a = -pi/2+R.uniform(-.8, .8); q = R.uniform(.15, .95); rr = r*(1-.28*q)*.96; box((r*.09, .1, r*.27), (x+rr*Co(a), y+rr*S(a), z+h*q), w, None, 0, (0, 0, math.degrees(a)+90))
def singgasana(y, z=0):
    ob = mat('#1A1322', .25, .2, .6); mr = kain(MARUN, .6, 300, .16)
    for i in range(4): box((5.2-.8*i, 2.6-.35*i, .24), (0, y+.2*i, z+.24*i), ob, None, .03); box((5.24-.8*i, .05, .05), (0, y+.2*i-(1.3-.175*i), z+.24*i+.19), emas(), None, .01)
    G = empty((0, y+.6, z+.96)); box((1.7, 1.1, .55), (0, 0, 0), ob, G, .05); box((1.4, .95, .16), (0, -.04, .55), mr, G, .06); box((1.5, .22, 2.3), (0, .5, .5), ob, G, .05); box((1.15, .10, 1.7), (0, .37, .72), mr, G, .05)
    for sg in (1, -1): box((.24, 1.05, .30), (sg*.86, -.02, .62), ob, G, .05); ball(.17, (sg*.86, -.54, .95), emas(), G, 3); [kristal((sg*(.45+.36*i), .58, 1.7-.35*i), .17-.015*i, 2.4-.42*i, mat('#0D0A13', .1, .1, 1) if i % 2 else mat('#7A3AD8', .06, 0, 1, .9), G, (0, sg*(8+13*i), 0), 6, i) for i in range(5)]
    e = gerhana(G, Vector((0, .20, 3.0)), .52)
def dunia(mobil=False):
    R = random.Random(12); langit(); bulan((-15.5, 100, 43), 7.5, '#FFB27A', '#E8C9FF'); bulan((17, 104, 47), 4.2, '#C79BFF')
    # tanah: batu berlava, datar di sekitar panggung
    N = 130; vs = []; tn = lambda x, y: -.62+(lambda d: (noise.noise(Vector((x*.35, y*.35, 0)))*.9+noise.noise(Vector((x*1.1, y*1.1, 3)))*.35+.25)*ss(5.2, 10, d))(math.hypot(x, y-2))
    for j in range(N+1):
        for i in range(N+1): x, y = -19+38*i/N, -13+38*j/N; vs.append((x, y, tn(x, y)))
    mesh(vs, [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(N) for i in range(N)], lava(.75, .035, '#1F1729', 5), None, 40)
    cair = lava(1.3, .34, '#8A1D06', 9, '#FF8A1E')
    for sg in (1, -1): P = [(sg*6.6, -14, 0), (sg*5.9, -6, 0), (sg*6.8, 0, 0), (sg*5.6, 6, 0), (sg*7.6, 12, 0), (sg*6.2, 25, 0)]; ribbon(catmull(P, 16), 1.7, -.34, cair, h=.3)
    # panggung bertingkat + karpet
    ob = mat('#241A33', .16, .15, .7)
    for i, (r, z) in enumerate(((5.0, -.60), (4.6, -.40), (4.2, -.20))): cyl(r, .20, (0, 2, z), ob, None, .02, n=96); tube([(r*Co(2*pi*k/64), 2+r*S(2*pi*k/64), z+.17) for k in range(64)], .028, emas(), None, True)
    tube([(3.85*Co(2*pi*k/64), 2+3.85*S(2*pi*k/64), .0) for k in range(64)], .022, bara(4), None, True); tube([(3.6*Co(2*pi*k/64), 2+3.6*S(2*pi*k/64), .0) for k in range(64)], .012, emas(), None, True)
    for k in range(24): a = 2*pi*k/24; c = Vector((3.72*Co(a), 2+3.72*S(a), .012)); hull([c+Vector((.10*Co(a), .10*S(a), 0)), c-Vector((.10*Co(a), .10*S(a), 0)), c+Vector((-.05*S(a), .05*Co(a), 0)), c-Vector((-.05*S(a), .05*Co(a), 0)), c+Vector((0, 0, .015))], emas(), None, 0, 1)
    kr = kain('#A3122E', .85, 200, .2); box((2.3, 11, .03), (0, 4.4, .0), kr, None, .01); [box((.09, 11, .036), (sg*1.05, 4.4, .0), emas(), None, .005) for sg in (1, -1)]
    singgasana(9.2, -.2)
    for sg in (1, -1): [obor(sg*x, y, z) for x, y, z in ((3.55, -.6, -.2), (4.05, 3.4, -.2), (3.3, 7.6, -.55))]
    for i, (x, y, s) in enumerate(((-4.9, -2.4, 1.0), (4.9, -2.7, 1.15), (-5.0, 5.8, 1.7), (5.1, 6.2, 1.9), (-8.8, 2.0, 2.1), (9.0, 1.5, 2.3), (-9.6, 11, 3), (9.8, 12, 3.2), (-2.9, 11.5, 1.6), (3.1, 11.8, 1.5))): rumpun((x, y, tn(x, y)-.05), s, i)
    # puncak batu di belakang, istana, pulau melayang dengan air terjun lava
    for i in range(26): x = -34+2.75*i+R.uniform(-1, 1); h = R.uniform(3, 9)+4*abs(x)/34; kristal((x, R.uniform(28, 40), -22), R.uniform(2.6, 4.6), h+22, mat(('#1A1028', '#221335', '#150C22')[i % 3], .8), None, (R.uniform(-8, 8), R.uniform(-10, 10), 0), 7, i)
    for i, (x, r, h) in enumerate(((0, 2.4, 19), (-4.6, 1.7, 14), (4.8, 1.8, 15), (-8.6, 1.4, 10), (9.0, 1.3, 11), (-2.4, 1.2, 16), (2.5, 1.1, 13), (-12, 1.1, 8), (12.4, 1.2, 8))): menara(x, 56+(i % 3)*2, 3, r, h, i)
    batu((0, 58, 5), 17, 22, mat('#1D1230', .8), 3); lr = lava(.55, .05, '#241736', 5)
    for i, (x, y, z, r) in enumerate(((-13, 26, 10.5, 3.0), (12.5, 24, 13, 2.4), (-7.5, 40, 20, 2.6), (16, 42, 23, 3.6), (-20, 46, 17, 4.2), (7.8, 17, 9.8, 1.0), (-7.4, 15, 8.4, .85))):
        batu((x, y, z), r, r*1.7, lr, i+5); rumpun((x-.2*r, y-.3*r, z), r*.75, 20+i)
        if r > 2: P = catmull([(x+.45*r, y-.72*r, z+.05), (x+.5*r, y-1.05*r, z-.1*r), (x+.5*r, y-1.12*r, z-1.4*r), (x+.52*r, y-1.12*r, z-3.6*r)], 8); selang(P, [.16*r*(1-.75*k/(len(P)-1)) for k in range(len(P))], bara(3.2), None, 3)
    for i in range(150): ball(R.uniform(.008, .024), (R.uniform(-6.5, 6.5), R.uniform(.5, 13), R.uniform(.1, 8.5)), bara(8), None, 1)
    for i, (x, y, z, w, h, c, k) in enumerate(((-8, 14, 1.2, 9, 3, '#6A2BB0', .42), (8, 15, 1.4, 9, 3.2, '#B0305A', .42), (0, 22, 2.6, 18, 4.5, '#C2456A', .5), (-10, 48, 5, 20, 6, '#E0703A', .45), (12, 49, 6, 20, 6, '#8A3BC0', .45))): asap((x, y, z), w, h, c, None, k, 1.7, .8, i)
    dunia_('#6A4AA0', .32)
    if mobil: unit('ayla', (-.05, 3.1, .02), -66, 1.38)
def cahaya(t=(0, 0, 2.6)):
    lampu_area((-4.2, -7, 6), 2.6, 820, '#FFE2CC', t); lampu_area((4.6, 3.6, 6.2), 1.5, 620, '#A45CFF', t); lampu_area((-4.6, 3.4, 5.0), 1.4, 520, '#FF7A2E', t); lampu_area((1.5, -8, 1.6), 2.4, 190, '#D9BFFF', t)
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 28; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); dunia(n == 'tawar'); vw = bpy.context.scene.view_settings; w, h = 1080, 1920; fok = None
        if n == 'poster':
            M = Gulita((0, -.6, 0), 6, 1.5); M.pose(ki=(-.46, -.20, .98), siku_ki=(-.8, .5, -.8), ka=(.46, -.20, .98), siku_ka=(.8, .5, -.8), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(-1, 0, .2), jempol_ka=(1, 0, .2), sihir_ki=1.15, sihir_ka=1.15, kibar=.85, mata='buka', mulut='angkuh', alis=.5, kepala_rot=(2, 0, -5)); cahaya(); camera((0, -.6, 2.42), 12.5, 0, -4.5, 74); fok = (0, -.9, 3)
        elif n == 'dunia': cahaya((0, 2, 1)); camera((0, 6, 4.0), 21, 0, 4, 34); w, h = 1920, 1080
        else:
            M = Gulita((1.95, -.1, .03), -34, 1.5); M.pose(**{**RAUT['terpesona'], 'kepala_rot': (6, 0, -18)}, ki=(-.17, -.30, 1.02), siku_ki=(-1, .3, -.6), ka=(.17, -.30, 1.02), siku_ka=(1, .3, -.6), lirik=(-2, -1.5), kibar=.05); D = Tokoh('dio', (-1.85, -.5, .03), 16, 1.5); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.50, -.14, 1.12), siku_ka=(.6, .2, -1), bentuk_ka='buka', jempol_ka=(0, 0, 1), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14), mulut='tawa', kepala_rot=(-3, 3, 6), lirik=(1.5, .5)); cahaya((0, -.5, 2.4)); lampu_area((-1.5, -5, 5.5), 2, 420, '#FFE9D0', (0, 3, .8)); camera((0, 0, 2.5), 16, 0, 5, 54); fok = (0, -.4, 2.2)
        if fok: c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty(fok); c.dof.aperture_fstop = .9
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
