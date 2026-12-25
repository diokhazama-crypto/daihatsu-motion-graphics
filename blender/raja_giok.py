"""Raja Giok: raksasa batu giok berambut api (tokoh orisinal, ilham arca penjaga candi), gaya kartun 3D bergaris tinta.
python raja_giok.py <berkas.png> [skala] [sampel]"""
from gulita import *
from ruang import lampu_area, dunia_
G1, G2, G3 = '#3FA06A', '#2B7A50', '#7CCB8E'
TINTA = []
def tinta(o, t=.016):
    """garis tepi hitam: kulit luar terbalik"""
    TINTA.append((o, t)); return o
def pasang_tinta():
    m = bpy.data.materials.new('tinta'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); g = N.new('ShaderNodeNewGeometry'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (.006, .010, .008, 1); tr = N.new('ShaderNodeBsdfTransparent'); lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); mx2 = N.new('ShaderNodeMixShader'); o = N.new('ShaderNodeOutputMaterial'); L = t.links.new
    L(g.outputs['Backfacing'], mx.inputs[0]); L(e.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(lp.outputs['Is Camera Ray'], mx2.inputs[0]); L(tr.outputs[0], mx2.inputs[1]); L(mx.outputs[0], mx2.inputs[2]); L(mx2.outputs[0], o.inputs[0])
    for ob, w in TINTA:
        ob.data.materials.append(m); q = ob.modifiers.new('tinta', 'SOLIDIFY'); q.thickness = 1.45*w/max(ob.scale); q.offset = 1; q.use_flip_normals = True; q.use_rim = False; q.material_offset = len(ob.data.materials)-1
def bongkah(loc, dim, m, p=3.2, kasar=.03, seed=0, t=.016, rot=(0, 0, 0)):
    """bongkah batu membulat, dipahat kasar"""
    o = ball(1, (0, 0, 0), m, None, 6)
    for v in o.data.vertices:
        d = v.co.normalized(); r = 1/sum(abs(c)**p for c in d)**(1/p); q = Vector([d[i]*r*dim[i] for i in range(3)]); v.co = q*(1+kasar*noise.noise(q*2.4+Vector((seed*5, 0, 0)))*2)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return tinta(o, t)
def lidah(x, z, y, w, h, m, seed, miring=0):
    """lidah api kartun"""
    n = 18; A, B = [], []
    for i in range(n+1): u = i/n; c = x+miring*u*u*h+.16*w*S(5.2*u+seed)*u*2; b = w*(.55+.9*u if u < .22 else .748*(1-(u-.22)/.78)**.85*(1+.22*S(9*u+seed*2))); A.append((c-b, y, z+h*u)); B.append((c+b, y, z+h*u))
    vs = A+B[::-1]; o = mesh(vs, [(i, i+1, 2*n-i, 2*n+1-i) for i in range(n)], m); o.visible_shadow = False; return o
def api(titik, y, k=1, seed=0):
    R = random.Random(seed)
    for (c, e, s, dy) in (('#E8380A', 1.5, 1.0, .10), ('#FF7A12', 1.7, .78, .05), ('#FFC02E', 1.8, .52, 0)):
        m = mat(c, .6, emit=e); R.seed(seed)
        for x, z, w, h, mr in titik: q = R.uniform(0, 6); lidah(x, z, y+dy, w*s*k, h*s*k, m, q, mr)
def ikal(c, r, sg, m, y, tb=.030, putar=1.4):
    P = [Vector((c[0]+sg*r*(1-.8*u)*Co(2*pi*putar*u), y-.02*u, c[1]+r*(1-.8*u)*S(2*pi*putar*u))) for u in (i/36 for i in range(37))]; return tinta(selang(P, [tb*(1-.5*i/36) for i in range(37)], m, None, 5), .010)
def raja():
    batu_ = lava(1.9, .030, G1, 1.5, '#C8FF7A'); tua = mat(G2, .5, 0, .2); muda = mat(G3, .45, 0, .25); em = mat(EMAS, .28, .75); hit = mat('#0E1712', .6)
    Z = 2.62; dim = (.66, .56, .70); p = 3.2; my = lambda x, z: -dim[1]*max(.02, 1-abs(x/dim[0])**p-abs(z/dim[2])**p)**(1/p)
    bongkah((0, 0, Z), dim, batu_, p, .02)
    J = bongkah((0, -.16, Z-.50), (.58, .52, .27), batu_, 3.6, .02, 2)                                     # rahang maju
    # mata bulat melotot + kelopak dan alis berat
    for sg in (1, -1):
        c = Vector((sg*.255, my(.255, .06)+.045, Z+.06)); tinta(ball(.185, c, mat('#FFF9EC', .25, 0, .5), None, 5, (1.08, .72, .92)), .020)
        d = c+Vector((-sg*.035, -.128, -.012)); ball(.082, d, mat('#FF7A12', .3, 0, .5, .7), None, 4, (1, .28, 1)); ball(.044, d+Vector((0, -.016, 0)), hit, None, 4, (1, .32, 1)); ball(.018, d+Vector((.030, -.034, .035)), mat('#FFFFFF', emit=2), None, 3)
        tinta(selang(catmull([(sg*.045, my(0, .1)-.120, Z+.080), (sg*.17, my(.17, .1)-.150, Z+.165), (sg*.33, my(.33, .1)-.125, Z+.270), (sg*.50, my(.50, .1)-.050, Z+.330), (sg*.60, -.24, Z+.30)], 8), [.070+.030*S(pi*i/32) for i in range(33)], tua, None, 8), .018); ikal((sg*.565, Z+.31), .085, sg, tua, my(.5, .2)-.06, .036)
        for k in range(3): tinta(selang(catmull([(sg*(.13+.13*k), my(.2, .3)-.035, Z+.27+.05*k), (sg*(.15+.13*k), my(.2, .4)-.035, Z+.40+.03*k)], 4), [.030, .030, .026, .02, .008], tua, None, 5), .010)
        ikal((sg*.47, Z-.20), .115, -sg, muda, my(.47, .2)-.035, .034)                                               # ukiran pipi
        tinta(ball(.088, (sg*.085, my(0, 0)-.105, Z-.125), tua, None, 4, (1, .95, .78)), .014); ball(.034, (sg*.082, my(0, 0)-.178, Z-.145), hit, None, 3)
        bongkah((sg*.71, .06, Z-.02), (.085, .13, .24), tua, 2.6, .02, 4); o = tinta(cyl(.115, .10, (sg*.76, .02, Z-.32), em, None, .02, (0, 90, 0), 40), .012); o.location.x -= .05
        # tanduk patah satu
        P = catmull([(sg*.46, .02, Z+.52), (sg*.72, -.02, Z+.70), (sg*.84, -.05, Z+.98), (sg*.74, -.08, Z+1.24)], 8); n = len(P); q = P if sg > 0 else P[:15]; tinta(selang(q, [.125*(1-.92*i/(n-1)) for i in range(len(q))], mat('#E9DDBB', .45, 0, .2), None, 8), .016)
        for i in (3, 7): tinta(selang([P[i], P[i].lerp(P[i+1], .45)], [.128*(1-.9*i/n)+.012]*2, em, None, 8), .010)
    tinta(hull([(sg*x, y, z) for sg in (1, -1) for x, y, z in ((.050, my(0, .1)-.05, Z+.10), (.070, my(0, 0)-.18, Z-.10), (.035, my(0, 0)-.20, Z-.06), (.09, my(0, 0), Z-.17))], tua, None, .03), .014)
    # mulut menggeram, taring dari rahang bawah
    f = -.16-.50; W = .43; at = lambda x: Z-.300-.065*(x/W)**2; bw = lambda x: Z-.470-.055*(x/W)**2; yy = lambda x: f-.040+.30*abs(x/.58)**4.2; xs = [-W+2*W*i/30 for i in range(31)]
    mesh([(x, yy(x)-.022, at(x)+.016) for x in xs]+[(x, yy(x)-.022, bw(x)-.016) for x in xs[::-1]], [tuple(range(62))], hit)
    for sg, fz in ((1, at), (-1, bw)): tinta(selang([Vector((x, yy(x)-.02, fz(x)+sg*.030)) for x in [-W*1.06+2.12*W*i/30 for i in range(31)]], [.042*(.55+.45*S(pi*i/30)) for i in range(31)], tua, None, 7), .012)
    gg = mat('#FFF3D2', .3, 0, .5)
    for i in range(8):
        x = -.335+.0957*i; tinta(box((.080, .04, .070), (x, yy(x)-.035, at(x)-.066), gg, None, .012), .006)
        if i not in (0, 7): tinta(box((.080, .04, .058), (x, yy(x)-.032, bw(x)+.006), gg, None, .012), .006)
    for sg in (1, -1): P = catmull([(sg*.345, yy(.345)-.04, Z-.50), (sg*.385, yy(.36)-.095, Z-.36), (sg*.365, yy(.36)-.085, Z-.17)], 8); tinta(selang(P, [.066*max(.05, 1-i/(len(P)-1))**.75 for i in range(len(P))], gg, None, 8), .014)
    # badan
    bongkah((0, .10, 1.42), (.98, .52, .60), batu_, 2.7, .03, 5); bongkah((0, .08, .72), (.70, .46, .46), batu_, 2.7, .03, 6); K = mat('#B3212E', .7); K2 = mat('#7D1420', .7)
    for sg in (1, -1):
        bongkah((sg*1.13, .08, 1.66), (.42, .42, .40), batu_, 2.4, .05, 7+sg, .018); bongkah((sg*1.40, .02, 1.08), (.25, .27, .40), batu_, 2.6, .04, 9+sg, .016, (0, -sg*14, 0)); bongkah((sg*1.30, -.30, .62), (.27, .34, .27), batu_, 2.6, .04, 11+sg, .016, (18, sg*20, 0)); bongkah((sg*1.02, -.56, .58), (.24, .23, .23), batu_, 3, .04, 13+sg, .016)
        for i in range(4): bongkah((sg*(.90+.085*i), -.76+.02*i, .58), (.050, .075, .15), tua, 3, .02, 15+i, .010)
        for j in range(1): tinta(selang([Vector((sg*1.13+.34*Co(a)*(1-.18*j), .08-.44*(1-.10*j)*S(a), 1.80+.13*j)) for a in (pi*i/20 for i in range(21))], [.050]*21, em if j == 0 else (tua, muda)[j-1], None, 6), .012)
        for q, (x, y, h, r) in enumerate(((1.02, .02, .40, -4), (1.24, .0, .34, 16), (1.42, .04, .24, 36))): o = tinta(hull([(.105*Co(a), .105*S(a), 0) for a in (pi/3*i for i in range(6))]+[(.078*Co(a), .078*S(a), h*.55) for a in (pi/3*i for i in range(6))]+[(0, 0, h)], (tua, muda, tua)[q], None, .012, 20), .012); o.location = (sg*x, y, 1.98-.07*q*q*.5); o.rotation_euler[1] = math.radians(sg*r)
        ikal((sg*1.13, 1.60), .17, sg, muda, -.37, .040); tinta(selang([Vector((sg*1.40+.275*Co(a)*1.0, .02+.295*S(a), .86)) for a in (2*pi*i/32 for i in range(33))], [.055]*33, em, None, 6), .012)
    # kalung pelat emas berjurai + permata api
    for i in range(9): a = math.radians(-64+16*i); r = .86; c = Vector((r*S(a), -.18-.43*Co(a)*1.0, 1.77-.30*Co(a)**2)); d = abs(i-4); G = empty(c, math.degrees(a)*.75); h = .34-.035*d; tinta(hull([(x, y, z) for y in (0, -.05) for x, z in ((-.095, 0), (.095, 0), (.085, -h*.6), (0, -h), (-.085, -h*.6))], em, G, .012), .012); ball(.036, (0, -.055, -h*.45), mat('#D3222F', .1, 0, 1, .3), G, 3, (1, .6, 1.3)).parent = G
    o = tinta(ball(.12, (0, -.72, 1.40), mat('#FF7A12', .1, 0, 1, 1.8), None, 4, (1, .5, 1.2)), .018); tinta(selang([Vector((.135*Co(a), -.70, 1.40+.16*S(a))) for a in (2*pi*i/32 for i in range(33))], [.030]*33, em, None, 6), .012)
    # sabuk kepala singa + kain bersulam
    N = 64; tinta(selang([Vector((.73*Co(a), .08+.50*S(a), .50)) for a in (2*pi*i/N for i in range(N+1))], [.115]*(N+1), K2, None, 8), .016); [tinta(selang([Vector((.75*Co(a), .08+.53*S(a), z)) for a in (2*pi*i/N for i in range(N+1))], [.032]*(N+1), em, None, 6), .010) for z in (.41, .59)]
    tinta(cyl(.215, .09, (0, -.50, .50), em, None, .03, (90, 0, 0), 8), .016); tinta(ball(.115, (0, -.60, .50), mat('#D3222F', .1, 0, 1, .4), None, 4, (1, .5, 1)), .012)
    tinta(cyl(.95, 1.0, (0, .08, -.52), K, None, .02, n=64, r2=.70), .016); tinta(box((.46, .06, 1.0), (0, -.72, -.55), K2, None, .02, (-13, 0, 0)), .014)
    for j in range(4):
        z = .20-.20*j; o = tinta(hull([(x*.085, q, w*.075) for q in (0, -.02) for x, w in ((1, 0), (-1, 0), (0, 1), (0, -1))], em, None, .006), .008); o.location = (0, -.755-.26*(.40-z), z)
        for sg in (1, -1): r = .70+.25*(.48-z); a = .62; q = (sg*r*S(a), .08-r*Co(a)-.012, z); o = tinta(hull([(x*.065, w, v*.065) for w in (0, -.02) for x, v in ((1, 0), (-1, 0), (0, 1), (0, -1))], em, None, .006), .008); o.location = q; o.rotation_euler[2] = sg*a
    # rambut dan janggut api
    R = random.Random(4); T = [(x, Z+.40+.30*(1-abs(x/.62)**2.2), .155+.05*R.random(), .62+.60*(1-abs(x/.62))+.22*R.random(), x*.42) for x in (-.60, -.46, -.32, -.18, -.05, .09, .22, .36, .49, .61)]; api(T, .10, 1, 3); api([(x*.86, z-.12, w*.8, h*.62, m) for x, z, w, h, m in T[1:-1:2]], -.40, 1, 8)
    api([(sg*(.70+.03*k), Z-.42+.27*k, .10, .42, sg*.30) for sg in (1, -1) for k in range(3)], -.12, 1, 11); a = asap((0, .35, Z+.75), 1.7, 1.5, '#FF6A14', None, .85, 0, .55)
    l = bpy.data.lights.new('api', 'POINT'); l.energy = 60; l.color = lin('#FF8A3A'); l.shadow_soft_size = .3; o = bpy.data.objects.new('api', l); bpy.context.scene.collection.objects.link(o); o.location = (0, -.75, Z+1.05)
def candi():
    """halaman candi malam hari: gapura, tangga, lentera"""
    b = mat('#A98C74', .85); b2 = mat('#7D6456', .85); box((40, 40, .1), (0, 8, -.72), mat('#6E5A55', .8), None, 0)
    for sg in (1, -1):
        for i in range(9): box((2.5-.23*i, 1.8-.10*i, .72), (sg*(1.95+.115*i), 6.5, -.62+.74*i), b if i % 2 == 0 else b2, None, .05); box((2.62-.23*i, 1.95-.10*i, .12), (sg*(1.95+.115*i), 6.5, -.62+.74*i+.62), b, None, .03)
        o = empty((sg*1.42, 2.6, 2.75)); cyl(.03, 1.0, (0, 0, .62), mat('#2A1D18', .5), o, 0, n=10); cyl(.26, .20, (0, 0, .42), mat('#2A1D18', .5), o, .01, n=6, r2=.05); cyl(.19, .50, (0, 0, -.08), mat('#FFC46A', emit=2.6), o, .01, n=6); cyl(.23, .06, (0, 0, -.14), mat('#2A1D18', .5), o, .01, n=6); [box((.03, .03, .5), (.2*Co(a), .2*S(a), -.08), mat('#2A1D18', .5), o, 0) for a in (pi/3*i for i in range(6))]; asap((sg*1.42, 2.9, 2.9), 1.1, 1.1, '#FFB45A', None, .7, 0, .5)
        lampu_area((sg*3, 3.5, 3), 1, 160, '#FFC080', (sg*2.4, 6.4, 3))
    for i in range(8): box((9, .5, .2), (0, 7+.4*i, -.7+.2*i), b2, None, .02)
    mesh([(-30, 26, -5), (30, 26, -5), (30, 26, 30), (-30, 26, 30)], [(0, 1, 2, 3)], mat('#2A2450', .9, emit=.55)); R = random.Random(2)
    for i in range(70): ball(R.uniform(.008, .024), (R.uniform(-1.9, 1.9), R.uniform(-1.4, 2), R.uniform(1.6, 5)), bara(5), None, 2)
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[1]) if len(A) > 1 else 1; reset(); candi(); raja(); pasang_tinta(); dunia_('#7A78B0', .55); t = (0, 0, 2.2)
    lampu_area((-3, -5.5, 5), 2.2, 420, '#FFE6CC', t); lampu_area((3.6, -4, 2.6), 2, 130, '#A9C4FF', t); lampu_area((3, 3, 4.6), 1.2, 420, '#FFB070', t); lampu_area((-3, 3, 4.4), 1.2, 380, '#9FE0FF', t)
    camera((0, 0, 2.16), 11, 0, 1, 76); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((0, -.5, 2.6)); c.dof.aperture_fstop = .8; render(os.path.abspath(A[0]), round(1080*k), round(1920*k), int(A[2]) if len(A) > 2 else 40)
