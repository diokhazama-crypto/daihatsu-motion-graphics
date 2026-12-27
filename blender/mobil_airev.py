"""Mobil listrik mungil gaya Wuling Air ev Long Range (2 pintu, atap hitam). Satuan meter, moncong ke +x, sama seperti ayla().
  from mobil_airev import airev;  G = airev((0, 0, 0), rot=-38, scale=1.38, steer=15);  drive(G, jarak)
Panel depan/belakang ditulis dalam (sudut, tinggi): dilihat dari sumbu tegak di (+-CX, 0), 0 = lurus ke depan/belakang.
Uji: python mobil_airev.py <folder> <depan,samping,belakang,muka,buritan> [skala] [sampel]"""
import mobil_ayla as A
from mobil_ayla import *
FW, RW, R, AR, CX = 1.005, -1.005, .275, .335, .5
PLAN = [(-1.52, .66), (-1.38, .705), (-1.1, .742), (-.6, .752), (.5, .752), (1.0, .742), (1.3, .705), (1.52, .62)]
MIRING = [(.15, .040), (.25, .014), (.38, .002), (.6, 0), (.85, .008), (1.02, .026), (1.12, .045), (1.3, .092), (1.5, .150), (1.7, .225)]
KAP = [(.6, 1.10), (.95, 1.066), (1.10, 1.040), (1.25, 1.000), (1.35, .955), (1.45, .88), (1.55, .78)]
ATAP = [(-1.55, 1.560), (-1.3, 1.592), (-1.0, 1.612), (-.6, 1.626), (-.2, 1.628), (.1, 1.612), (.35, 1.575), (.6, 1.51)]
MUKA = [(.14, 1.385), (.20, 1.430), (.32, 1.470), (.48, 1.487), (.62, 1.484), (.76, 1.462), (.88, 1.425), (.97, 1.385), (1.06, 1.32), (1.2, 1.2)]
BURIT = [(.14, -1.36), (.20, -1.41), (.34, -1.462), (.52, -1.487), (.66, -1.482), (.82, -1.450), (.96, -1.425), (1.07, -1.405), (1.12, -1.375), (1.3, -1.350), (1.48, -1.325), (1.64, -1.31)]
kaca_dpn = lambda x, y: (1.135-x-.13*(np.abs(y)/.62)**2.3)*.665+1.030+.030*np.clip(1-((x-.72)/.40)**2, 0, 1)
def medan_air(p):
    x, y, z = p[..., 0], np.abs(p[..., 1]), p[..., 2]
    w = tab(x, PLAN)-tab(z, MIRING); w = w-.013*ss(.455, .425, z)*ss(-.60, -.47, x-.45*(.43-z))*ss(.70, .63, x)*ss(.24, .30, z)       # cekungan bawah pintu
    for wx in (FW, RW): w = w+.012*ss(AR+.11, AR+.03, np.hypot(x-wx, z-R))
    kap = tab(x, KAP)-.055*(y/.72)**2.4; atap = tab(x, ATAP)-.045*(y/.55)**2.6
    top = np.minimum(smax(kap, smin(kaca_dpn(x, y), atap, .10), .03)-z, 9)*np.where((x > .25) & (x < 1.12), .83, .985)
    f = smin(smin((w-y)*np.where(z > 1.08, .95, 1), top, .085), z-.175, .06)
    f = smin(f, (tab(z, MUKA)-.200*(y/.74)**3.0-x)*.95, .09); return smin(f, (x-tab(z, BURIT)-.150*(y/.74)**3.4)*.95, .075)
atas_air = lambda x: float(np.clip(np.maximum(tab(np.array(x), KAP), np.minimum(tab(np.array(x), ATAP), kaca_dpn(x, 0))), 0, 2))

# ------------------------------------------------------------------ panel (sudut, tinggi)
def ke3(Q, o, arah):
    Q = np.array([tuple(q)[:2] for q in Q], float); a = Q[:, 0]/.8; O = np.stack([np.full(len(Q), CX*arah), np.zeros(len(Q)), Q[:, 1]], -1); d = np.stack([np.cos(a)*arah, np.sin(a), np.zeros(len(Q))], -1); p = cari(O, d, 1.6, medan, 0, 90); return p+normal(p)*o
def pol(q, r=.012): return bulat([V((math.radians(a)*.8, z, 0)) for a, z in q], r)
def panel(q, m, G, o=.004, arah=1, r=.012, h=.02, tebal=.0):
    q = rapat(pol(q, r), h); q = [V((a.x, a.y)) for a in q]; N = len(q); xs, ys = [a.x for a in q], [a.y for a in q]; W_ = np.array([a[:] for a in q])
    g = [V((min(xs)+h*i, min(ys)+h*j)) for i in range(1, int((max(xs)-min(xs))/h)+1) for j in range(1, int((max(ys)-min(ys))/h)+1)]; g = [p for p in g if np.min(np.hypot(*(W_-np.array(p[:])).T)) > h*.55]
    t = delaunay_2d_cdt(q+g, [], [list(range(N))], 1, 1e-6); vs = ke3(t[0], o, arah); nm = normal(vs); ob = mesh([tuple(a) for a in vs], [tuple(f) for f in t[2]], m, G, 60)
    if ob.data.polygons and np.dot(np.array(ob.data.polygons[0].normal), nm[ob.data.polygons[0].vertices[0]]) < 0: ob.data.flip_normals()
    if tebal: s = ob.modifiers.new('t', 'SOLIDIFY'); s.thickness = tebal; s.offset = 1
    return ob
def lis(q, r, m, G, o=.004, arah=1, tutup_=True, br=.012, h=.02):
    q = rapat(pol(q, br) if tutup_ else [V((math.radians(a)*.8, z, 0)) for a, z in q], h, tutup_); return tube([tuple(p) for p in ke3(q, o, arah)], r, m, G, tutup_, False)
cm = lambda q, sg: q if sg > 0 else [(-a, z) for a, z in q][::-1]
sd = lambda *q: [V((x, .75, z)) for x, z in q]; S, D, B = (0, 1, 0), (1, 0, 0), (-1, 0, 0); KD, KB = (.554, 0, .832), (-.99, 0, .13)
JD = lambda: bulat(sd((-.415, 1.100), (-.415, 1.505), (.10, 1.505), (.29, 1.460), (.53, 1.295), (.555, 1.100)), [.02, .03, .12, .15, .05, .02])
JS = lambda: bulat(sd((.625, 1.100), (.625, 1.235), (.655, 1.225), (.845, 1.100)), [.01, .01, .02, .02])
JB = lambda: bulat(sd((-.965, 1.100), (-.950, 1.470), (-.655, 1.490), (-.655, 1.100)), [.03, .05, .02, .02])
KDP = lambda: bulat([V(p) for p in ((.955, .625, 1.075), (1.075, .3, 1.075), (1.09, 0, 1.075), (1.075, -.3, 1.075), (.955, -.625, 1.075), (.36, -.475, 1.50), (.40, 0, 1.535), (.36, .475, 1.50))], [.05, .3, 0, .3, .05, .06, .5, .06])
KBL = lambda: bulat([V((-1.35, y, z)) for y, z in ((.60, 1.115), (-.60, 1.115), (-.50, 1.455), (.50, 1.455))], .05)

def cat2(warna, hitam='#07080B', batas=1.082):
    """cat dua warna: bodi berwarna, bagian atas hitam mengilap"""
    k = ('cat2', warna)
    if k in lib._m: return lib._m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; N = lambda x: t.nodes.new('ShaderNode'+x); c, s, g, x = N('TexCoord'), N('SeparateXYZ'), N('Math'), N('MixRGB'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = batas
    x.inputs[1].default_value = (*lin(warna), 1); x.inputs[2].default_value = (*lin(hitam), 1); t.links.new(c.outputs['Object'], s.inputs[0]); t.links.new(s.outputs[2], g.inputs[0]); t.links.new(g.outputs[0], x.inputs[0]); t.links.new(x.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .28; b.inputs['Coat Weight'].default_value = .9; b.inputs['Coat Roughness'].default_value = .04; lib._m[k] = m; return m
def badan_air(cat, hitam, dalam):
    P, F = kulit(.018, .0085, medan, 0, ((-1.42, 1.42), (-.72, .72), (.19, None)), (-.92, .98, .62)); mats = (cat, hitam, dalam); me = bpy.data.meshes.new('airev'); me.from_pydata([tuple(p) for p in P], [], F); [me.materials.append(m) for m in mats]
    ob = bpy.data.objects.new('airev', me); bpy.context.scene.collection.objects.link(ob); pt = []
    f0 = lambda p: smin(smin(medan(p)-.040, p[..., 2]-.40, .03), smin(.86-p[..., 0], p[..., 0]+1.30, .03), .03); fk = lambda p: np.minimum(f0(p), .43+.6*ss(.72, .80, p[..., 2])-np.abs(p[..., 1]))
    Pk, Fk = kulit(.05, .05, fk, 0, ((-1.2, .78), (-.6, .6), (.45, 1.42)), (-.9, .5, .95)); pt.append(([V(p) for p in Pk], Fk, 2))
    for sg in (1, -1):
        k = lambda P, n: (P, n) if sg > 0 else cermin(P, n)
        for J in (JD, JS, JB): pt.append(prisma(*k(J(), S), .3, 1.1, 1))
        for wx in (FW, RW): pt.append(prisma([V((wx+AR*Co(a), 0, R+AR*Si(a))) for a in (2*pi*i/72 for i in range(72))], (0, sg, 0), .46, 1.1, 1))
        pt.append(alur(*k(garis_(sd((.735, 1.07), (.738, .85), (.735, .55), (.725, .33), (.69, .262), (.60, .252), (0, .250), (-.26, .254), (-.36, .30), (-.46, .44), (-.545, .64), (-.565, .80), (-.566, .93)), 8), S), .50, 1.1, 1))
    pt.append(prisma(KDP(), KD, .5, 1.9, 1)); pt.append(prisma(KBL(), KB, 1.1, 2.0, 1)); buang = []
    for v, f, k in pt:
        mc = bpy.data.meshes.new('potong'); mc.from_pydata([tuple(q) for q in v], [], f); [mc.materials.append(m) for m in mats]; mc.polygons.foreach_set('material_index', [k]*len(f)); bm = bmesh.new(); bm.from_mesh(mc); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(mc); bm.free()
        oc = bpy.data.objects.new('potong', mc); bpy.context.scene.collection.objects.link(oc); buang.append(oc); md = ob.modifiers.new('p', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = oc; md.solver = 'MANIFOLD'; md.material_mode = 'INDEX'
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(ob)
    for o in buang: q = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(q)
    nv = len(me.vertices); co = np.empty(nv*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3).astype(float); luar = np.abs(medan(co)) < .004; nm = normal(co); nl = len(me.loops); li = np.empty(nl, int); me.loops.foreach_get('vertex_index', li); np_ = len(me.polygons); mi = np.empty(np_, int); me.polygons.foreach_get('material_index', mi)
    tot = np.empty(np_, int); me.polygons.foreach_get('loop_total', tot); fn = np.empty(np_*3, np.float32); me.polygons.foreach_get('normal', fn); fn = fn.reshape(-1, 3); pi_ = np.repeat(np.arange(np_), tot); N = np.where(((mi[pi_] == 0) & luar[li])[:, None], nm[li], fn[pi_]); me.shade_smooth(); me.normals_split_custom_set([tuple(a) for a in N]); return me
def roda_air(W):
    """ban kecil + dop empat kelopak abu-abu"""
    kr, hit, pr = mat('#17181C', .75), mat('#1C2027', .35, .2, .5), mat('#A9B2BF', .32, .55, .5)
    putar([(.170, -.060), (.185, -.076), (.220, -.082), (.252, -.078), (R-.006, -.068), (R, -.055), (R, -.030), (R-.008, -.028), (R-.008, -.022), (R, -.020), (R, .020), (R-.008, .022), (R-.008, .028), (R, .030), (R, .055), (R-.006, .068), (.252, .078), (.220, .082), (.190, .078), (.176, .066)], 192, kr, W, 28)
    putar([(.176, -.07), (.168, 0), (.170, .058), (.178, .070), (.184, .070)], 72, hit, W, 50); putar([(.0, .052), (.10, .050), (.165, .046), (.170, .030)], 72, hit, W, 40); putar([(.166, .056), (.171, .064), (.178, .066)], 72, pr, W, 60)
    for k in range(4):
        a = pi/2*k+pi/4; u, v = V((Co(a), 0, Si(a))), V((-Si(a), 0, Co(a))); q = bulat([V((x, y, 0)) for x, y in ((.036, -.008), (.036, .008), (.096, .072), (.140, .076), (.161, .034), (.161, -.034), (.140, -.076), (.096, -.072))], .012); n = len(q); c = V((.108, 0, 0)); r = [(p, .050) for p in q]+[(p, .064) for p in q]+[(c.lerp(p, .90), .070) for p in q]
        vs = [u*p.x+v*p.y+V((0, y, 0)) for p, y in r]; mesh(vs, [(i*n+j, i*n+(j+1) % n, i*n+n+(j+1) % n, i*n+n+j) for i in range(2) for j in range(n)]+[tuple(2*n+j for j in range(n))], pr, W, 40)
        a = pi/2*k; cyl(.008, .012, (.040*Co(a), .050, .040*Si(a)), pr, W, .002, (-90, 0, 0), 6)
    putar([(0, .066), (.022, .065), (.028, .060), (.030, .05)], 48, hit, W, 40)
LOGO_W = [[(-200, 112), (-135, 112), (-95, 48), (-165, 48)], [(-160, 40), (-92, 40), (-55, -28), (-120, -28)], [(0, 45), (42, -28), (0, -100), (-42, -28)]]; LOGO_W += [[(-x, y) for x, y in q][::-1] for q in LOGO_W[:2]]
def lambang(arah, z, l, m, G, o=.004):
    for q in LOGO_W: tutup(bulat([V((arah*1.5, x*l/200, z+y*l/200)) for x, y in q], .0025), (arah, 0, 0), m, G, o, .012, .004)

def kotak(E, m, x0, x1, k):
    """rumah spion: kotak membulat, dipotong datar di belakang"""
    f = lambda c, e: math.copysign(abs(c)**e, c); a, b = 40, 22; vs = [(max(x0, min(x1, .085*f(Co(v), .6)*f(Co(u), .7))), .112*k*f(Co(v), .6)*f(Si(u), .7), .070*k*f(Si(v), .7)) for v in (-pi/2+pi*i/b for i in range(b+1)) for u in (2*pi*j/a for j in range(a))]
    return mesh(vs, [(i*a+j, i*a+(j+1) % a, (i+1)*a+(j+1) % a, (i+1)*a+j) for i in range(b) for j in range(a)], m, E, 40, .0004)
def spoiler(G, m):
    at = lambda x, y: float(tab(np.array(x), ATAP))-.045*(abs(y)/.55)**2.6; vs = []; n = 48; L = ((0, -.004), (.35, .004), (.75, .006), (.96, .000), (1., -.012), (.97, -.024), (.6, -.050), (.1, -.100))
    for i in range(n+1):
        y = -.560+1.12*i/n; e = -1.405+.060*(abs(y)/.56)**5
        for u, h in L: x = -1.27+(e+1.27)*u; vs.append((x, y, at(x, y)+h))
    k = len(L); return mesh(vs, [(i*k+j, i*k+j+1, i*k+k+j+1, i*k+k+j) for i in range(n) for j in range(k-1)]+[tuple(range(k)), tuple(n*k+j for j in range(k))[::-1]], m, G, 50)
def airev(loc=(0, 0, 0), rot=0, scale=1, color=None, parent=None, steer=0, plate='AIR EV', lights=0):
    A.BENTUK[:] = [medan_air, atas_air]; warna = color or '#F6D3CB'; G = empty(loc, rot, scale, parent); cat = cat2(warna); hk, abu, krt, kr = mat('#07080B', .10, 0, 1), mat('#3B4048', .55), mat('#0E0F12', .6), mat('#DDE2E8', .12, 1); kab = mat('#A3A7AF', .8); led, mrh = mat('#F4F8FF', .2, 0, 0, 1.3+lights*4), mat('#FF1A22', .2, 0, 1, .9+lights*3); gls, gls2 = kaca_('#DCE8EA', .80, 'kaca_ayla'), kaca_('#66707C', .55, 'kaca_air')
    simpan = next((m for m in bpy.data.meshes if m.get('_bodi_air') == cat.name), None)
    if not simpan: simpan = badan_air(cat, mat('#08090C', .75), kab); simpan['_bodi_air'] = cat.name
    ob = bpy.data.objects.new('airev', simpan); bpy.context.scene.collection.objects.link(ob); ob.parent = G; ps = lambda P, n, sg: (P, n) if sg > 0 else cermin(P, n)
    tutup(KDP(), KD, gls, G, -.004, .03); pita_(KDP(), KD, .006, krt, G, -.001); tutup(KBL(), KB, gls2, G, -.004, .03); pita_(KBL(), KB, .005, krt, G, -.001)
    for sg in (1, -1):
        for J, m in ((JD, gls), (JS, gls), (JB, gls2)): tutup(*ps(J(), S, sg), m, G, -.006, .03); pita_(*ps(J(), S, sg), .005, krt, G, 0)
        tutup(*ps(bulat(sd((-1.015, 1.09), (-1.015, .925), (-.432, .925), (-.432, 1.09)), [.005, .05, .03, .005]), S, sg), hk, G, .0015, .03); pita_(*ps(sd((-.57, .925), (-.57, 1.52)), S, sg), .0025, mat('#30343C', .5), G, .001, False)
        pita_(*ps(sd((-.425, 1.086), (.74, 1.086)), S, sg), .0055, kr, G, .001, False); tutup(*ps(bulat(sd((-.535, 1.045), (-.535, .955), (-.462, .955), (-.462, 1.045)), .01), S, sg), mat('#23272F', .3, .3, .6), G, .004, .02, .004)
        # lampu depan: rumah hitam + dua modul LED
        panel(cm([(29.6, .520), (30.2, .715), (34.5, .792), (43.5, .792), (44.5, .70), (42, .520)], sg), hk, G, .004, 1, .014); lis(cm([(29.6, .520), (30.2, .715), (34.5, .792), (43.5, .792), (44.5, .70), (42, .520)], sg), .0025, krt, G, .003, 1, True, .014)
        for z0 in (.548, .652): q = cm([(32.0, z0), (32.0, z0+.078), (41.2, z0+.078), (40.6, z0)], sg); panel(q, mat('#5E6875', .2, .7, .8), G, .007, 1, .02); lis(q, .0036, led, G, .009, 1, True, .02); panel(cm([(33.6, z0+.028), (33.6, z0+.050), (39.6, z0+.050), (39.4, z0+.028)], sg), led, G, .009, 1, .006)
        q = cm([(27.6, .402), (27.6, .452), (36, .452), (36, .402)], sg); panel(q, mat('#C6CDD8', .2, .8, .6), G, .010, 1, .014); lis(q, .0035, krt, G, .010, 1, True, .014); panel(cm([(28.8, .418), (28.8, .436), (34.8, .436), (34.8, .418)], sg), led, G, .012, 1, .005)
        # lampu belakang
        q = cm([(28.5, .555), (28.5, .690), (33.5, .800), (44.5, .800), (45, .70), (42, .555)], sg); panel(q, hk, G, .004, -1, .014)
        for z0 in (.580, .680): e = cm([(31.2, z0), (31.2, z0+.075), (42.0, z0+.075), (41.2, z0)], sg); panel(e, mat('#5A0810', .15, 0, 1), G, .007, -1, .016); lis(e, .0055, mrh, G, .009, -1, True, .016)
        panel(cm([(33.5, .27), (33.5, .40), (36, .40), (36, .27)], sg), mat('#C8101A', .2, 0, 1, .2), G, .012, -1, .006)
        # spion menyambung dari garis lampu
        E = empty((.575, sg*.925, 1.075), 0, 1, G); kotak(E, hk, -.052, 9, 1.); kotak(E, mat('#B9C6D6', .02, 1), -.056, -.048, .88); a = [tuple(V(ke3([(sg*math.radians(78)*.8, .950)], .004, 1)[0])), (.625, sg*.80, .985), (.60, sg*.865, 1.030)]; tube(a, .022, hk, G)
        for wx in (FW, RW):
            W = empty((0, 0, 0), 0, 1, empty((wx, sg*.655, R), (steer if wx > 0 else 0)+(0 if sg > 0 else 180), 1, G)); WHEELS.setdefault(G.name, []).append((W, sg)); c = next((o for o in bpy.data.objects if o.get('_roda_air') and o.children), None)
            if c:
                for a in c.children: q = a.copy(); bpy.context.scene.collection.objects.link(q); q.parent = W
            else: roda_air(W); W['_roda_air'] = 1
    # garis lampu depan melingkar sampai spion
    H = [(-79, .935), (-60, .912), (-30, .893), (0, .885), (30, .893), (60, .912), (79, .935)]; T = [(79, .968), (60, .972), (30, .966), (0, .962), (-30, .966), (-60, .972), (-79, .968)]; panel(H+T, hk, G, .005, 1, .008); up = [(a, .944+.012*(abs(a)/60)**2) for a in range(-60, 61, 5)]; lis(up, .0062, led, G, .009, 1, False); lis([(a, .905+.022*(abs(a)/70)**2) for a in range(-70, 71, 5)], .003, kr, G, .007, 1, False)
    # bemper depan
    bp = [(-37.5, .512), (37.5, .512), (38, .36), (36.5, .205), (29.5, .205), (26, .325), (-26, .325), (-29.5, .205), (-36.5, .205), (-38, .36)]; panel(bp, abu, G, .007, 1, .02); panel([(-25.5, .340), (-25.5, .436), (25.5, .436), (25.5, .340)], mat('#0B0C10', .6), G, .009, 1, .012)
    for z in (.357, .379, .401, .422): lis([(a, z) for a in range(-24, 25, 3)], .0045, mat('#2C313A', .5), G, .011, 1, False)
    for a in range(-24, 25, 4): lis([(a, .345), (a, .432)], .0035, mat('#2C313A', .5), G, .010, 1, False)
    panel([(-4, .350), (-4, .425), (4, .425), (4, .350)], mat('#16181D', .3), G, .014, 1, .008); pelat(plate, (float(jatuh([(0, .490)], D, .012)[0][0]), 0, .490), 90, G)
    pita_(bulat([V((1.5, y, z)) for y, z in ((-.158, .700), (.158, .700), (.158, .846), (-.158, .846))], .035), D, .0022, mat('#4A3A38', .6), G, 0); lambang(1, .775, .072, mat('#FFFFFF', .2, .2, .8, .55+lights), G)
    # buritan: garis lampu merah, bemper, tulisan
    panel([(-52, .985), (-30, .968), (0, .962), (30, .968), (52, .985), (52, 1.088), (30, 1.088), (0, 1.088), (-30, 1.088), (-52, 1.088)], hk, G, .004, -1, .008); lis([(a, 1.040) for a in range(-49, 50, 4)], .0068, mrh, G, .009, -1, False); lis([(a, .978+.012*(abs(a)/50)**2) for a in range(-50, 51, 5)], .003, kr, G, .006, -1, False)
    panel([(-37.5, .535), (37.5, .535), (38, .36), (36.5, .205), (29.5, .205), (26, .325), (-26, .325), (-29.5, .205), (-36.5, .205), (-38, .36)], abu, G, .007, -1, .02); pelat(plate, (float(jatuh([(0, .435)], B, .012)[0][0]), 0, .435), -90, G); lambang(-1, .800, .060, kr, G)
    pita_([V((-1.5, y, z)) for y, z in ((.555, .95), (.545, .70), (.53, .545))], B, .0022, mat('#4A3A38', .6), G, 0, False); pita_([V((-1.5, -y, z)) for y, z in ((.555, .95), (.545, .70), (.53, .545))], B, .0022, mat('#4A3A38', .6), G, 0, False)
    p = V(jatuh([(-.36, .640)], B, .004)[0]); text('Air ev', .062, tuple(p), kr, G, (86, 0, -90), .003, 900, bevel=.0005).data.shear = .25
    tube([tuple(p) for p in jatuh(ke2([V((-1.35, y, 1.135+.05*y)) for y in (-.02, .10, .22, .34)], KB), KB, .012)], .006, krt, G)
    for y0, y1 in ((-.05, .48), (-.52, -.10)): q = [V((1.04-.10*(abs(y0+(y1-y0)*i/8)/.6)**2-.06*i/8, y0+(y1-y0)*i/8, 1.10)) for i in range(9)]; tube([tuple(p) for p in jatuh(ke2(q, KD), KD, .011)], .0055, krt, G)
    p = V((-.95, 0, 1.612)); ball(.036, p, hk, G, 3, (1.7, .55, .8))
    spoiler(G, hk)
    # kolong dan kabin
    box((2.0, .92, .20), (0, 0, .20), mat('#0A0B0E', .8), G, .02); hull([(x, y, z) for x, z in ((.92, 1.00), (.62, 1.02), (.55, .94), (.60, .66), (.92, .55)) for y in (-.60, .60)], kab, G, .03); box((.02, .62, .15), (.545, -.14, .98), mat('#0A0C10', .1, 0, 1), G, .012, (0, -10, 0)); box((.006, .28, .115), (.532, .0, .997), mat('#1B4F98', .2, 0, 1, .5), G, .004, (0, -10, 0)); box((.006, .28, .115), (.532, -.30, .997), mat('#1B78A8', .2, 0, 1, .5), G, .004, (0, -10, 0))
    jk = mat('#C9CCD2', .85)
    for y in (.32, -.32): jok(-.05, y, G, jk, .44)
    jok(-.78, 0, G, jk, 1.02, True); E = empty((.36, -.32, .93), 0, 1, G); E.rotation_euler[1] = math.radians(-24); k = mat('#1A1C21', .45); tube([(0, .17*Co(a), .16*Si(a)) for a in (2*pi*i/48 for i in range(48))], .015, k, E, True, False); ball(.055, (.02, 0, 0), k, E, 4, (.5, 1.15, 1)); [tube([(.015, .03*s, 0), (0, .16*s, 0)], .014, kr, E) for s in (-1, 1)]; tube([(.03, 0, 0), (.20, 0, -.02)], .025, k, E)
    return G
SUDUT = dict(depan=((0, 0, .77), 9.5, 40, 10, 142, 1600, 1100), samping=((0, 0, .80), 12, 0, 4, 215, 1600, 960), belakang=((0, 0, .77), 9.5, -46, 12, 142, 1600, 1100), muka=((1.0, 0, .80), 11, 90, 5, 170, 1200, 1100), buritan=((-1.0, 0, .80), 11, -90, 5, 170, 1200, 1100))
if __name__ == '__main__':
    d, nm = sys.argv[1], sys.argv[2].split(','); k = float(sys.argv[3]) if len(sys.argv) > 3 else 1; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 96; os.makedirs(d, exist_ok=True); reset(); studio(); airev(lights=.1)
    for n in nm: t, j, az, el, ln, w, h = SUDUT[n]; camera(t, j, az, el, ln); bpy.context.scene.cycles.transparent_max_bounces = 16; render(os.path.abspath(f'{d}/{n}.png'), int(w*k), int(h*k), spp)
