"""Daihatsu Gran Max prosedural. +Y depan, +X kanan (setir kanan), Z atas, meter."""
from lib import *
from scipy.interpolate import PchipInterpolator as PI

AF, AR, RW = 1.30, -1.35, .292          # as roda depan/belakang, radius roda
ZT = 1.74
Yf = PI([.18, .30, .42, .56, .72, .85, .97, 1.06, 1.25, 1.5, 1.68, 1.80], [1.97, 2.025, 2.04, 2.03, 1.995, 1.95, 1.86, 1.72, 1.52, 1.25, 1.055, .92])
Wz = PI([.18, .30, .45, .62, .85, .98, 1.05, 1.2, 1.5, 1.74, 1.85], [.800, .822, .830, .832, .836, .830, .818, .795, .735, .672, .64])
Rc = PI([.18, .6, 1.0, 1.3, 1.8], [.22, .26, .29, .30, .26])

def front_y(x, z):
    x = np.abs(x); W, R = Wz(z), Rc(z); t = np.clip((x - (W - R)) / R, 0, .9999)
    return Yf(z) - .085 * (x / W) ** 2 - R * (1 - np.sqrt(1 - t ** 2))
def side_x(y, z):
    W = Wz(z); lo, hi = np.zeros_like(y) + .3, W * np.ones_like(y)
    for _ in range(26):
        mid = (lo + hi) / 2; ok = front_y(mid, z) > y; lo = np.where(ok, mid, lo); hi = np.where(ok, hi, mid)
    # garis bahu + lekuk bodi
    crease = .006 * np.exp(-((z - .90) / .018) ** 2) - .007 * np.exp(-((z - .55) / .07) ** 2)
    return lo + crease * (y < 1.45)
def F(x, z): return np.stack([x, front_y(x, z), z + 0 * x], 1)
def Sd(s): return lambda y, z: np.stack([s * side_x(y, z), y, z + 0 * y], 1)
def x45(z): return Wz(z) - Rc(z) * .30
def y45(z): return front_y(x45(z), np.asarray(z, float))

def P(*a): return Polygon(a)
def front_poly(z0, z1, x=None, n=24):
    zz = np.linspace(z0, z1, n); xx = x45(zz) if x is None else np.array([x(z) for z in zz])
    return Polygon([(a, b) for a, b in zip(xx, zz)] + [(-a, b) for a, b in zip(xx[::-1], zz[::-1])])
def side_poly(y0, z0, z1, n=24, d=0.):
    zz = np.linspace(z0, z1, n); return Polygon([(y0, z0)] + [(float(y45(z)) - d, z) for z in zz] + [(y0, z1)])

def materials():
    K = {}
    K["black"] = mat("trim_black", (.018, .018, .019), .55, bump=.25, bscale=700)
    K["rubber"] = mat("rubber", (.012, .012, .012), .75, bump=.2, bscale=300)
    K["tyre"] = mat("tyre", (.016, .016, .016), .82, bump=.3, bscale=250)
    K["chrome"] = mat("chrome", (.80, .81, .83), .08, 1.)
    K["rim"] = mat("rim", (.50, .51, .53), .30, .9, coat=.5)
    K["steel"] = mat("darksteel", (.05, .05, .055), .5, .6)
    K["glass"] = glass("carglass", (.86, .93, .90)); K["lens"] = glass("lens", (.97, .98, 1), f=1.1)
    K["red"] = mat("redlens", (.45, .01, .01), .15, coat=1); K["amber"] = mat("amber", (.75, .22, .02), .18, coat=1)
    K["lamp"] = mat("lampglow", (1, 1, 1), .3, emit=(1, .86, .65), es=0)
    K["white"] = mat("plate", (.8, .8, .78), .4); K["pltxt"] = mat("pltxt", (.01, .01, .012), .4)
    # interior
    K["dash"] = mat("dash", (.060, .061, .065), .62, bump=.55, bscale=520, spec=.35)
    K["dash2"] = mat("dash2", (.27, .255, .235), .62, bump=.45, bscale=520, spec=.35)
    K["soft"] = mat("softgrey", (.36, .345, .32), .75, bump=.3, bscale=400)
    K["roofl"] = mat("roofliner", (.50, .48, .45), .95, bump=.5, bscale=900)
    K["floor"] = mat("floormat", (.03, .03, .032), .95, bump=.8, bscale=300)
    K["piano"] = mat("piano", (.012, .012, .014), .12, coat=1)
    K["silver"] = mat("insilver", (.48, .49, .51), .32, .85)
    K["leather"] = mat("wheelleather", (.022, .021, .021), .48, bump=.6, bscale=650)
    K["stitch"] = mat("stitch", (.55, .22, .05), .7)
    return K

def paint(name, col, metal=.75, rough=.33):
    return mat("paint_" + name, col, rough, metal, coat=1., coat_rough=.025)

def wheel(K, parent, loc, side, name):
    w = empty(name, parent, loc); ax = (0, math.pi / 2, 0) if side > 0 else (0, -math.pi / 2, 0)
    g = empty(name + "_g", w, rot=ax)
    R, h = RW, .083
    lathe(name + "t", [(.185, -h + .01), (.20, -h), (.235, -h - .006), (.262, -h), (R - .012, -h + .014), (R - .002, -h + .028), (R, -.03), (R, .03), (R - .002, h - .028), (R - .012, h - .014), (.262, h), (.235, h + .006), (.20, h), (.185, h - .01)], K["tyre"], g, seg=96)
    for z in (-.045, -.016, .016, .045): lathe(name + "gr", [(R + .0006, z - .0035), (R + .0008, z), (R + .0006, z + .0035)], K["rubber"], g, seg=72)
    for i in range(64):   # blok tapak
        a = 2 * math.pi * i / 64
        for sg in (-1, 1): prim_box(name + "bl", (.0035, .016, .026), (math.cos(a) * (R + .0005), math.sin(a) * (R + .0005), sg * .060), K["tyre"], g, (0, 0, a), .001, 1)
    lathe(name + "ba", [(.186, -h + .012), (.172, -h + .015), (.168, 0), (.172, h - .024), (.180, h - .010), (.188, h - .004), (.190, h - .010), (.187, h - .018)], K["rim"], g, seg=72)
    zf = lambda u, v: np.stack([u, v, .050 + .018 * np.cos(np.clip(np.hypot(u, v) / .17, 0, 1) * math.pi * 1.6)], 1)
    d = Point(0, 0).buffer(.174, 48)
    for i in range(10):
        a = 2 * math.pi * i / 10; c = np.array([math.cos(a), math.sin(a)]); t = np.array([-c[1], c[0]])
        d = d.difference(rnd(Polygon([c * .100 - t * .012, c * .148 - t * .030, c * .148 + t * .030, c * .100 + t * .012]), .010))
    panel(name + "di", d, zf, K["rim"], g, res=.012, fl=.014, edge=.003)
    lathe(name + "cap", [(0, .083), (.018, .082), (.029, .078), (.032, .070), (.032, .05)], K["silver"], g, seg=32)
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; lathe(name + "nut", [(0, .078), (.007, .077), (.009, .072), (.009, .05)], K["steel"], g, seg=6, loc=(.055 * math.cos(a), .055 * math.sin(a), 0))
    lathe(name + "disc", [(0, .0), (.125, .0), (.125, -.012), (0, -.012)], K["steel"], g, seg=32)
    return w

def emblem(K, parent, loc, rot, s=1.):
    e = empty("emb", parent, loc, rot); e.scale = (s,) * 3
    f = lambda u, v: np.stack([u, v, 0 * u], 1)
    o = Point(0, 0).buffer(1, 48)
    from shapely import affinity as A
    ring = A.scale(o, .046, .034).difference(A.scale(o, .039, .027))
    dd = rnd(Polygon([(-.020, -.019), (-.002, -.019), (.018, -.006), (.022, .008), (.012, .019), (-.013, .019)]), .005).difference(rnd(Polygon([(-.009, -.011), (-.002, -.011), (.010, -.003), (.012, .006), (.006, .011), (-.005, .011)]), .002))
    for p in (ring, dd): panel("emb", p, f, K["chrome"], e, res=.01, fl=.004, edge=.0012, off=.004)
    return e

def cabin(K, C, seatmat):
    """Interior setir kanan. Mengembalikan objek animasi."""
    A = {}; DX = .36
    I = empty("interior", C)
    # dashboard
    extrude_x("dash_top", [(1.66, 1.03), (1.30, 1.085), (1.14, 1.080), (1.095, 1.055), (1.09, 1.00), (1.12, .965), (1.60, .93)], -.735, .735, K["dash"], I, .016)
    extrude_x("dash_mid", [(1.5, .965), (1.118, .962), (1.108, .90), (1.145, .74), (1.20, .66), (1.5, .60)], -.725, .725, K["dash2"], I, .014)
    prim_box("dash_line", (1.44, .010, .006), (0, 1.113, .963), K["silver"], I, bev=.002)
    # kerudung meter
    def hoodf(u, v):    # u sudut, v kedalaman
        return np.stack([DX + .185 * np.cos(u) * (1 + .1 * np.cos(2 * u)), 1.065 + v, 1.118 + .118 * np.sin(u)], 1)
    panel("hood", P((-.10, 0), (math.pi + .10, 0), (math.pi + .10, .24), (-.10, .24)), hoodf, K["dash"], I, fl=.016, res=.06, edge=.004)
    panel("hood2", P((-.10, .002), (math.pi + .10, .002), (math.pi + .10, .2), (-.10, .2)), hoodf, K["dash"], I, off=-.018, fl=0, res=.06, edge=0, flip=True)
    tube("hoodst", [hoodf(np.array([a]), np.array([.014]))[0] + np.array([0, 0, .002]) for a in np.linspace(.05, math.pi - .05, 40)], .0008, K["stitch"], I)
    # panel instrumen
    cl = empty("cluster", I, (DX, 1.150, 1.137), (math.radians(90 - 28), 0, 0))
    fl = lambda u, v: np.stack([u, v, 0 * u], 1)
    panel("clback", rnd(box(-.168, -.078, .168, .078), .03), fl, K["piano"], cl, fl=.01, res=.05)
    gm = bpy.data.materials.new("gauges"); gm.use_nodes = True; nt = gm.node_tree; b = nt.nodes["Principled BSDF"]
    im = nt.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(f"{ASSETS}/gauges.png", check_existing=True); uv = nt.nodes.new("ShaderNodeUVMap")
    nt.links.new(uv.outputs[0], im.inputs[0]); nt.links.new(im.outputs[0], b.inputs["Base Color"]); nt.links.new(im.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0; b.inputs["Roughness"].default_value = .5
    A["gauge_mat"] = gm
    o = mesh("gauge", [(-.15, -.075, .002), (.15, -.075, .002), (.15, .075, .002), (-.15, .075, .002)], [(0, 1, 2, 3)], gm, cl, smooth=False)
    u = o.data.uv_layers.new(name="UVMap")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): u.data[i].uv = c
    nm = mat("needle", (.8, .08, .02), .4, emit=(1, .10, .02), es=1.5); A["needle_mat"] = nm
    for k, x in (("speed", -.072), ("rpm", .072)):
        lathe("bez" + k, [(.060, .001), (.063, .006), (.066, .006), (.068, .001)], K["chrome"], cl, loc=(x, 0, .002), seg=64)
        n = empty("needle_" + k, cl, (x, 0, .007)); mesh("nd", [(-.0018, -.010, 0), (.0018, -.010, 0), (.0007, .047, 0), (-.0007, .047, 0), (-.0018, -.010, .0015), (.0018, -.010, .0015), (.0007, .047, .001), (-.0007, .047, .001)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], nm, n, smooth=False)
        lathe("hub" + k, [(0, .004), (.006, .004), (.008, .002), (.008, -.004)], K["black"], n, seg=24); A[k] = n
    A["leds"] = []
    for i, c in enumerate([(1, .03, .02), (1, .45, .02), (.05, 1, .12), (.1, .3, 1)]):
        m = mat(f"led{i}", tuple(.15 * v for v in c), .3, emit=c, es=0.); A["leds"].append(m)
        lathe("led", [(0, .004), (.0030, .0035), (.0036, .002), (.0036, 0)], m, cl, loc=(0, .045 - i * .017, .003), seg=16)
    panel("clglass", rnd(box(-.166, -.076, .166, .076), .03), fl, glass("clg", (.97, .97, .97), f=.35), cl, off=.014, fl=0, res=.1)
    # kolom + setir
    tl = math.radians(38); SW = empty("steer_tilt", I, (DX, .925, 1.130), (tl + math.radians(0), 0, 0)); SW.rotation_euler = (math.radians(55), 0, 0)
    # lokal: XY = bidang setir (Y ke atas), Z = ke pengemudi
    lathe("col", [(0, -.045), (.045, -.05), (.055, -.09), (.062, -.28), (0, -.28)], K["dash"], SW, seg=32)
    st = empty("steer", SW); A["steer"] = st; R = .188
    V, Fc = [], []; n, k = 128, 20
    for i in range(n):
        a = 2 * math.pi * i / n; thumb = .0016 * (math.exp(-((a - .35) / .15) ** 2) + math.exp(-((a - 2.79) / .15) ** 2))
        for j in range(k):
            b_ = 2 * math.pi * j / k; r = .0150 + thumb; V.append(((R + r * math.cos(b_)) * math.cos(a), (R + r * math.cos(b_)) * math.sin(a), r * 1.08 * math.sin(b_)))
    for i in range(n):
        for j in range(k): i2, j2 = (i + 1) % n, (j + 1) % k; Fc.append((i * k + j, i2 * k + j, i2 * k + j2, i * k + j2))
    mesh("rim", V, Fc, K["leather"], st)
    for i in range(150):   # jahitan dalam
        a = 2 * math.pi * i / 150; r = R - .0150
        tube("st", [(r * math.cos(a), r * math.sin(a), -.0024), ((r - .0003) * math.cos(a + .018), (r - .0003) * math.sin(a + .018), .0024)], .0006, K["stitch"], st)
    dome = lambda u, v: np.stack([u, v, .004 - 1.1 * (u ** 2 + v ** 2)], 1)
    sil = lambda u, v: np.stack([u, v, -.012 + .25 * np.hypot(u, v) * 0 + 0 * u], 1)
    for a0, hw in ((8, .026), (172, .026), (270, .030)):
        a = math.radians(a0); c, t = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        q = Polygon([c * .05 - t * hw * 1.5, c * .115 - t * hw * .80, c * (R + .002) - t * hw * .72, c * (R + .002) + t * hw * .72, c * .115 + t * hw * .80, c * .05 + t * hw * 1.5])
        panel("spoke", q.buffer(.003), sil, K["leather"], st, fl=.014, res=.02, edge=.004)
        if a0 != 270:
            q2 = Polygon([c * .092 - t * hw * .55, c * .160 - t * hw * .42, c * .160 + t * hw * .42, c * .092 + t * hw * .55]); panel("spokes", rnd(q2, .006), sil, K["silver"], st, off=.003, fl=.006, res=.02)
        else:
            for sg in (-1, 1): panel("spokes", rnd(Polygon([c * .088 + t * sg * .012, c * .168 + t * sg * .010, c * .168 + t * sg * .019, c * .088 + t * sg * .030]), .003), sil, K["silver"], st, off=.003, fl=.006, res=.02)
    pad = rnd(Polygon([(-.082, .034), (-.05, .056), (.05, .056), (.082, .034), (.072, -.030), (.040, -.074), (-.040, -.074), (-.072, -.030)]), .016)
    panel("pad", pad, dome, K["dash"], st, off=.012, fl=.030, res=.012, edge=.004); emblem(K, st, (0, .0, .0165), (0, 0, 0), .62)
    for sg, nme in ((1, "wiper"), (-1, "sein")):   # tuas
        tube("stalk", [(sg * .045, .01, -.075), (sg * .10, .022, -.065), (sg * .165, .035, -.055)], .0062, K["black"], SW); lathe("sk", [(0, .012), (.008, .01), (.0095, 0), (.008, -.022), (0, -.024)], K["black"], SW, loc=(sg * .172, .036, -.054), rot=(0, sg * math.pi / 2, .2), seg=20)
    ig = empty("ign", I, (DX + .165, 1.10, .945), (math.radians(80), 0, 0)); lathe("igc", [(0, .004), (.011, .004), (.017, .002), (.018, -.01)], K["silver"], ig, seg=32); A["ign"] = ig
    ky = empty("key", ig); A["key"] = ky; prim_box("kb", (.0022, .009, .03), (0, 0, .012), K["chrome"], ky, bev=.0005); panel("kh", rnd(box(-.011, -.0, .011, .034), .008), lambda u, v: np.stack([0 * u + .003, u, v + .018], 1), K["black"], ky, fl=.006, res=.01)
    # tengah: ventilasi, head unit, AC
    def vent(x, z, w, h):
        v = empty("vent", I, (x, 1.108, z), (math.radians(90 - 8), 0, 0)); fr = rnd(box(-w / 2, -h / 2, w / 2, h / 2), .010)
        panel("vf", fr.difference(rnd(box(-w / 2 + .008, -h / 2 + .008, w / 2 - .008, h / 2 - .008), .006)), fl, K["piano"], v, off=.006, fl=.02, res=.02)
        prim_box("vb", (w - .01, h - .01, .004), (0, 0, -.022), K["rubber"], v, bev=0)
        for i in range(5): prim_box("vs", (w - .018, .0018, .018), (0, -h / 2 + .014 + i * (h - .028) / 4, -.006), K["black"], v, (.35, 0, 0), .0006, 1)
        prim_box("vk", (.012, .010, .006), (0, 0, .004), K["silver"], v, bev=.002)
    for x, z, w, h in ((-.066, .915, .118, .060), (.066, .915, .118, .060), (-.64, .915, .12, .06), (.64, .915, .12, .06)): vent(x, z, w, h)
    hu = empty("hu", I, (0, 1.112, .838), (math.radians(90 + 11), 0, 0)); panel("huf", rnd(box(-.095, -.034, .095, .034), .006), fl, K["piano"], hu, off=.008, fl=.02, res=.03)
    sc = mat("huscreen", (.02, .05, .06), .2, emit=(.15, .75, .95), es=0.); A["screen"] = sc; text("hut", "FM 101.2", .020, sc, hu, (.0, .012, .009), ext=.0002); text("hut2", "DAIHATSU", .0075, K["silver"], hu, (-.0, -.006, .009), ext=.0002)
    for sg in (-1, 1): lathe("huk", [(0, .020), (.011, .0195), (.0125, .017), (.0135, 0)], K["silver"], hu, loc=(sg * .076, .004, .008), seg=40)
    for i in range(6): prim_box("hub", (.015, .007, .005), (-.046 + i * .0185, -.022, .009), K["black"], hu, bev=.0015)
    ac = empty("ac", I, (0, 1.140, .745), (math.radians(90 + 12), 0, 0)); panel("acf", rnd(box(-.098, -.030, .098, .030), .010), fl, K["dash"], ac, off=.006, fl=.02, res=.03)
    for i in (-1, 0, 1):
        lathe("ack", [(0, .020), (.0155, .0195), (.018, .016), (.020, .004), (.022, .003), (.0225, 0)], K["black"], ac, loc=(i * .062, 0, .006), seg=40); prim_box("acm", (.0022, .016, .002), (i * .062, .007, .0262), K["white"], ac, bev=.0005); lathe("acr", [(.0225, 0), (.0235, .002), (.0250, .002), (.026, 0)], K["silver"], ac, loc=(i * .062, 0, .006), seg=40)
    hz = mat("hazard", (.5, .02, .015), .35, emit=(1, .05, .02), es=.0); prim_box("hz", (.024, .008, .016), (.0, 1.104, .872), hz, I, bev=.002)
    # laci
    gl = empty("glove", I, (-.43, 1.128, .80), (math.radians(90 + 12), 0, 0)); panel("glv", rnd(box(-.20, -.085, .20, .085), .020), fl, K["dash2"], gl, off=.007, fl=.02, res=.05); prim_box("glh", (.075, .020, .010), (0, .055, .008), K["dash"], gl, bev=.004)
    # konsol + tuas transmisi
    extrude_x("console", [(1.22, .30), (1.22, .66), (1.10, .665), (.98, .655), (.80, .625), (.40, .60), (.12, .60), (.12, .30)], -.115, .115, K["dash2"], I, .022)
    prim_box("constop", (.19, .22, .006), (0, .99, .660), K["dash"], I, (math.radians(3), 0, 0), .003)
    sh = empty("shift", I, (0, .985, .648)); A["shift"] = sh
    lathe("boot", [(.056, .008), (.050, .020), (.044, .026), (.040, .038), (.032, .045), (.028, .058), (.020, .068), (.015, .082), (.010, .088)], K["leather"], sh, seg=40); lathe("bring", [(.055, .012), (.060, .016), (.066, .012), (.067, .004)], K["silver"], sh, seg=48)
    tube("stick", [(0, 0, .05), (0, -.008, .13), (0, -.012, .205)], .0058, K["chrome"], sh); A["knob"] = (0, -.014, .228)
    lathe("knob", [(0, .028), (.010, .0275), (.019, .023), (.0235, .013), (.0235, .002), (.019, -.012), (.013, -.022), (.010, -.026)], K["leather"], sh, loc=(0, -.014, .228), seg=40); lathe("knobc", [(0, .0295), (.012, .0285), (.013, .027)], K["silver"], sh, loc=(0, -.014, .228), seg=32)
    text("kt", "1 3 5\n2 4 R", .0068, K["pltxt"], sh, (0, -.014, .2582), ext=.0002)
    prim_box("hb", (.028, .17, .028), (.0, .60, .665), K["dash"], I, (math.radians(12), 0, 0), .011); lathe("hbb", [(0, .01), (.007, .008), (.007, 0)], K["chrome"], I, loc=(0, .688, .686), rot=(-math.pi / 2, 0, 0), seg=16)
    for y in (.33, .24): lathe("cup", [(.038, 0), (.044, .003), (.046, 0), (.036, 0), (.034, -.04), (0, -.04)], K["dash"], I, loc=(0, y, .604), seg=40)
    # lantai, dinding
    prim_box("fl", (1.50, 1.7, .03), (0, .80, .31), K["floor"], I, bev=0); mesh("fw", [(-.72, 1.25, .3), (.72, 1.25, .3), (.72, 1.60, .75), (-.72, 1.60, .75), (-.72, 1.60, 1.04), (.72, 1.60, 1.04)], [(0, 1, 2, 3), (3, 2, 5, 4)], K["floor"], I)
    for x, w in ((.44, .055), (.34, .055), (.235, .075)): prim_box("pedal", (w, .012, .075), (x, 1.245, .47), K["rubber"], I, (.5, 0, 0), .004)
    # jok
    for s in (-1, 1):
        x = s * DX; q = empty("seat", I, (x, .36, .60)); hh = [(-.24, .0), (.24, .0)]
        def puff(w, h, d, rib): return lambda u, v: np.stack([u, v, d * (1 - np.abs(u / (w / 2)) ** 4) ** .5 * (1 - np.abs(v / (h / 2)) ** 4) ** .5 + .020 * (np.abs(u) / (w / 2)) ** 3 - rib * (np.exp(-((np.abs(u) - w * .30) / .006) ** 2) + sum(np.exp(-((v - k) / .006) ** 2) for k in (-h * .22, 0, h * .22)) * (np.abs(u) < w * .30))], 1)
        for nm2, w, h, loc, rot, m in (("cush", .47, .50, (0, .20, .03), (math.radians(5), 0, 0), seatmat), ("back", .46, .60, (0, -.055, .40), (math.radians(90 - 12), 0, 0), seatmat), ("head", .25, .17, (0, -.125, .79), (math.radians(90 - 8), 0, 0), seatmat)):
            g = empty(nm2, q, loc, rot); e = .0005; sh_ = rnd(box(-w / 2 + e, -h / 2 + e, w / 2 - e, h / 2 - e), .05)
            panel(nm2, sh_, puff(w * 1.001, h * 1.001, .060, .010 if nm2 != "head" else 0), m, g, res=.011, fl=.10, edge=.004)
            panel(nm2 + "b", sh_, lambda u, v: np.stack([u, v, -.06 + 0 * u], 1), K["dash"], g, res=.05, fl=0, flip=True)
        for sx in (-.05, .05): tube("hp", [(sx, -.12, .66), (sx, -.13, .76)], .006, K["chrome"], q)
        # sabuk
        mesh("beltw", [(s * .30, -.22, .95), (s * .30, -.17, .95), (s * .38, -.17, -.1), (s * .38, -.22, -.1)], [(0, 1, 2, 3)], K["black"], q)
    # plafon + pelindung matahari + spion tengah + pilar A dalam
    mesh("liner", [(x * min(1, 1.14 - .28 * max(0, y - .5)), min(y, float(front_y(x, 1.72)) - .03), 1.800 - .04 * (x / .6) ** 2 - .10 * max(0, (y - .75) / .27) ** 2) for y in np.linspace(.12, 1.02, 12) for x in np.linspace(-.64, .64, 9)], [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(11) for j in range(8)], K["roofl"], I)
    for s in (-1, 1): prim_box("visor", (.40, .15, .014), (s * .31, .905, 1.722), K["roofl"], I, (math.radians(-24), 0, 0), .006)
    for s in (-1, 1):
        pts = [(s * (float(x45(z)) - .035), float(y45(z)) - .050, z) for z in np.linspace(1.03, 1.72, 14)]; tube("apil", pts, .034, K["soft"], I)
    mr = empty("mirror", I, (0, 1.00, 1.60), (math.radians(90 + 6), 0, math.radians(-14))); tube("mst", [(0, 1.085, 1.655), (0, 1.03, 1.625), (0, 1.01, 1.60)], .007, K["black"], I)
    sh2 = rnd(box(-.115, -.030, .115, .030), .022); panel("mrb", sh2.buffer(.005), fl, K["black"], mr, off=.0, fl=.028, res=.03, edge=.005); panel("mrg", sh2, fl, mat("mirr", (.9, .9, .9), .0, 1.), mr, off=.002, fl=0, res=.05)
    prim_box("rw", (1.36, .02, .75), (0, .115, .70), K["dash2"], I, bev=.005)
    return A

def granmax(K, body, kind="pickup", interior=True, name="gm", plate="GRAN MAX"):
    """kind: pickup | blind | minibus"""
    C = empty(name); A = {"root": C}; seat = mat("seatfab", (.085, .088, .095), .92, bump=1., bscale=520, sheen=.4)
    arch = Point(AF, RW).buffer(.355, 32); archR = Point(AR, RW).buffer(.355, 32)
    yb = .085 if kind == "pickup" else -2.13
    zz = np.linspace(1.04, 1.69, 20)
    bodyrail = P(*[(1.415, .30), (1.415, 1.04)], *[(float(y45(z)) - .060, z) for z in zz[1:]], (.27, 1.69), (.27, .30))
    door = rnd(bodyrail.difference(arch.buffer(.012)), .022)
    win = rnd(P(*[(float(y45(z)) - .125, z) for z in np.linspace(1.06, 1.64, 14)], (.33, 1.64), (.33, 1.06)), .028)
    for s in (1, -1):
        f = Sd(s); fp = s < 0; kw = dict(flip=s < 0)
        D = C
        if s > 0 and interior:   # pintu pengemudi: engsel
            hx, hy = float(side_x(np.array([1.40]), np.array([.8]))[0]) - .02, 1.405
            D = empty(name + "_door", C, (hx, hy, 0)); A["door"] = D; f0 = f; f = lambda y, z, f0=f0: f0(y, z) - np.array([hx, hy, 0])
        outer = door.difference(win.buffer(.012))
        panel("door", outer, f, body, D, fl=.030, **kw)
        panel("dseal", win.buffer(.014).difference(win.buffer(-.014)), f, K["rubber"], D, off=-.004, fl=.012, res=.03, edge=.002, **kw)
        panel("dglass", win, f, K["glass"], D, off=-.012, fl=0, res=.06, edge=0, **kw)
        panel("belt", rnd(box(.30, 1.030, 1.46, 1.050).intersection(door), .004), f, K["rubber"], D, off=.005, fl=.01, res=.03, **kw)
        # gagang pintu + spion
        hc = f(np.array([.375]), np.array([.945]))[0]
        he = empty("handle", D, hc); prim_box("hp", (.020, .135, .026), (s * .022, .0, 0), K["black"], he, bev=.009, seg=4); panel("hcup", rnd(box(.315, .915, .435, .975), .022), f, K["rubber"], D, off=.0025, fl=.004, res=.02, edge=.002, **kw)
        for q in (-.055, .055): prim_box("hp2", (.022, .016, .020), (s * .010, q, 0), K["black"], he, bev=.004)
        if s > 0: A["handle"] = he
        mc = f(np.array([1.36]), np.array([1.11]))[0]; me = empty("omir", D, mc + np.array([s * .125, .03, .05]))
        tube("mirarm", [(-s * .125, -.01, -.045), (-s * .07, 0, -.05), (-s * .01, .01, -.03)], .016, K["black"], me)
        shp = lambda u, v: np.stack([u, .055 * np.sqrt(np.clip(1 - (u / .088) ** 4, 0, 1)) * np.sqrt(np.clip(1 - (v / .108) ** 4, 0, 1)), v], 1)
        sp = rnd(box(-.082, -.100, .082, .100), .034); panel("mhous", sp, shp, K["black"] if kind != "minibus" else body, me, res=.014, fl=.03, edge=.004, flip=True); panel("mgl", sp.buffer(-.008), lambda u, v: np.stack([u, -.012 + 0 * u, v], 1), mat("mirr", (.9, .9, .9), .0, 1.), me, res=.05, fl=0); panel("mrimb", sp, lambda u, v: np.stack([u, -.010 + 0 * u, v], 1), K["black"], me, res=.05, fl=0)
        if interior:       # trim pintu dalam
            fi = lambda y, z, f=f: f(y, z) - np.array([s * .055, 0, 0]); low = door.intersection(box(-3, .32, 3, 1.045)).buffer(-.02)
            panel("dtrim", low, fi, K["dash2"], D, fl=.02, res=.04, flip=s > 0); panel("dtrim2", rnd(box(.34, .72, 1.20, .92), .03).intersection(low), fi, seat, D, off=.004, fl=.006, res=.03, flip=s > 0)
            panel("dtrimf", door.buffer(-.012).difference(win).difference(box(-3, 0, 3, 1.045)), fi, K["soft"], D, fl=.02, res=.03, flip=s > 0)
            a0 = fi(np.array([.65]), np.array([.80]))[0]; prim_box("armr", (.055, .34, .045), a0 + np.array([-s * .03, 0, 0]), K["dash"], D, bev=.016, seg=4)
            a1 = fi(np.array([.98]), np.array([.60]))[0]; lathe("spk", [(0, .002), (.055, .006), (.062, .004), (.064, 0)], K["black"], D, loc=a1, rot=(0, -s * math.pi / 2, 0)); lathe("crk", [(0, .03), (.014, .028), (.018, 0)], K["black"], D, loc=fi(np.array([.95]), np.array([.72]))[0], rot=(0, -s * math.pi / 2, 0)); a2 = fi(np.array([.95]), np.array([.72]))[0]; prim_box("crk2", (.012, .018, .11), a2 + np.array([-s * .026, 0, .045]), K["black"], D, bev=.005); a3 = fi(np.array([1.12]), np.array([.945]))[0]; prim_box("ihd", (.016, .085, .022), a3 + np.array([-s * .010, 0, 0]), K["chrome"], D, bev=.006)
        f = Sd(s)
        # fender + headlight samping
        hl = P((1.60, .69), (2.2, .60), (2.2, .895), (1.50, .905)); fen = side_poly(1.419, .30, 1.04).difference(arch)
        panel("fender", fen.difference(hl.buffer(.003)).difference(box(1, 0, 3, .565)), f, body, C, fl=.03, **kw)
        panel("bumps", fen.intersection(box(1, .2, 3, .560)), f, body, C, fl=.03, **kw)
        panel("apillar", side_poly(.27, 1.04, 1.735).difference(bodyrail.buffer(.004)).difference(box(0, 1.694, .9, 2)), f, body, C, fl=.02, **kw)
        panel("rail", box(yb, 1.694, .90, 1.738), f, body, C, fl=.02, **kw)
        rk = box(yb, .215, 1.0, .296).difference(arch.buffer(.006)).difference(archR if kind != "pickup" else Point(9, 9).buffer(.1)); panel("rocker", rk, f, K["black"], C, fl=.03, **kw)
        panel("archlip", arch.buffer(.014).difference(arch.buffer(-.004)).intersection(box(-3, .22, 3, 2)).intersection(side_poly(-3, .2, 1.)), f, K["black"], C, off=.003, fl=.02, res=.03, **kw)
        # tabung roda
        for a in (AF, AR):
            if a == AR and kind == "pickup": continue
            V = [(s * x, a + .36 * math.cos(t), RW + .36 * math.sin(t)) for t in np.linspace(-.25, math.pi + .25, 24) for x in (.45, .81)]; mesh("liner", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(23)], K["rubber"], C)
            mesh("lback", [(s * .45, a - .4, .2), (s * .45, a + .4, .2), (s * .45, a + .4, .75), (s * .45, a - .4, .75)], [(0, 1, 2, 3)], K["rubber"], C)
        if kind == "pickup": panel("bpil", box(yb, .30, .262, 1.69), f, body, C, fl=.02, **kw)
        else:
            sd = rnd(box(-.93, .30, .262, 1.69).difference(archR.buffer(.012)), .02); rear = box(yb, .30, -.938, 1.69).difference(archR); w1, w2 = rnd(box(-.86, 1.07, .19, 1.62), .035), rnd(box(-2.0, 1.07, -1.0, 1.62), .035)
            if kind == "blind": w1 = w2 = Point(50, 50).buffer(.1)
            for p, w in ((sd, w1), (rear, w2)):
                panel("sp", p.difference(w.buffer(.012)), f, body, C, fl=.03, **kw)
                if kind != "blind": panel("sgl", w, f, mat("tint", (.006, .007, .008), .03, coat=1), C, off=-.006, fl=0, edge=0, **kw); panel("sse", w.buffer(.014).difference(w.buffer(-.01)), f, K["rubber"], C, off=-.004, fl=.01, **kw)
            panel("slrail", box(-2.05, 1.005, -.95, 1.020), f, K["rubber"], C, off=.002, fl=.01, **kw); hc2 = f(np.array([.17]), np.array([.945]))[0]; prim_box("sh", (.03, .13, .028), hc2 + np.array([s * .014, 0, 0]), K["black"], C, bev=.009)
    # ------ muka
    hlf = lambda s: P((s * .40, .665), (s * .95, .600), (s * .95, .895), (s * .52, .885), (s * .43, .80))
    grille = rnd(P((-.385, .655), (.385, .655), (.415, .785), (-.415, .785)), .014)
    lowg = rnd(P((-.43, .275), (.43, .275), (.47, .415), (-.47, .415)), .02); fogs = [rnd(P((s * .53, .29), (s * .665, .29), (s * .675, .40), (s * .55, .40)), .02) for s in (1, -1)]
    bp = front_poly(.20, .560)
    for h in [lowg] + fogs: bp = bp.difference(h)
    panel("bump", bp, F, body, C, fl=.03, flip=True)
    nose = front_poly(.565, 1.04).difference(grille.buffer(.002)); HLS = []
    for s in (1, -1): nose = nose.difference(hlf(s).buffer(.003))
    hood = nose.intersection(front_poly(.80, 1.04, lambda z: .70 + 0 * z)); panel("hoodp", hood.buffer(-.0025), F, body, C, fl=.02, flip=True); panel("nose", nose.difference(hood), F, body, C, fl=.02, flip=True)
    mesh_m = K["rubber"]
    panel("grb", grille.buffer(.01), F, mesh_m, C, off=-.05, fl=0, flip=True); panel("lgb", lowg.buffer(.01), F, mesh_m, C, off=-.05, fl=0, flip=True)
    for i in range(3): panel("grs", rnd(box(-.40, .672 + i * .038, .40, .690 + i * .038).intersection(grille), .004), F, K["chrome"] if i == 1 else K["black"], C, off=-.004, fl=.03, res=.03, flip=True)
    panel("grf", grille.difference(grille.buffer(-.011)), F, K["chrome"], C, off=.003, fl=.02, res=.03, flip=True)
    for i in range(4): panel("lgs", box(-.46, .292 + i * .032, .46, .301 + i * .032).intersection(lowg), F, K["black"], C, off=-.012, fl=.02, res=.05, flip=True)
    for i in range(-9, 10): panel("lgv", box(i * .048 - .003, .27, i * .048 + .003, .42).intersection(lowg), F, K["black"], C, off=-.016, fl=.02, res=.05, flip=True)
    em = emblem(K, C, (0, float(Yf(.722)) + .012, .722), (math.radians(90 - 8), 0, math.pi), 1.15)
    pb = empty("plate", C, (0, float(Yf(.475)) + .012, .482), (math.radians(90), 0, math.pi)); fl = lambda u, v: np.stack([u, v, 0 * u], 1)
    panel("pl", rnd(box(-.215, -.055, .215, .055), .010), fl, K["white"], pb, fl=.008, res=.1); text("plt", plate, .068, K["pltxt"], pb, (0, 0, .001), font=f"{ASSETS}/Anton.ttf", ext=.0006); panel("plr", rnd(box(-.207, -.047, .207, .047), .008).difference(rnd(box(-.203, -.043, .203, .043), .007)), fl, K["pltxt"], pb, off=.0006, fl=0, edge=0)
    for s, fg in zip((1, -1), fogs):
        panel("fgb", fg.buffer(.01), F, K["black"], C, off=-.03, fl=0, flip=True); c = F(np.array([s * .602]), np.array([.345]))[0]; lathe("fog", [(0, .010), (.03, .006), (.040, 0), (.043, .004), (.046, .002), (.046, -.03)], K["chrome"], C, loc=c + np.array([0, -.022, 0]), rot=(-math.pi / 2, 0, 0)); panel("fgl", fg, F, K["lens"], C, off=-.012, fl=0, flip=True)
    for s in (1, -1):      # lampu depan
        h = hlf(s).intersection(front_poly(.5, 1.)); hs = P((1.60, .69), (2.2, .60), (2.2, .895), (1.50, .905)).intersection(side_poly(1.3, .5, 1.)); f = Sd(s)
        panel("hlb", h.buffer(.004), F, K["steel"], C, off=-.075, fl=0, flip=True); panel("hlb", hs.buffer(.004), f, K["silver"], C, off=-.045, fl=0, flip=s < 0)
        panel("hlw", h.difference(h.buffer(-.012)), F, K["black"], C, off=-.004, fl=.07, res=.03, flip=True); panel("hll", h, F, K["lens"], C, off=-.001, fl=0, edge=0, res=.05, flip=True); panel("hll", hs, f, K["lens"], C, off=-.001, fl=0, edge=0, res=.05, flip=s < 0)
        for x, z, r, m in ((.600, .765, .066, K["chrome"]), (.475, .745, .040, K["chrome"])):
            c = F(np.array([s * x]), np.array([z]))[0] + np.array([0, -.018, 0]); g = empty("hl", C, c, (-math.pi / 2, 0, 0)); lathe("refl", [(.006, -.055), (.02, -.052), (r * .6, -.036), (r * .9, -.014), (r, 0), (r + .004, .002), (r + .006, -.002), (r + .006, -.05)], m, g, seg=56); lathe("bulb", [(0, -.012), (.006, -.014), (.008, -.022), (.007, -.05)], K["lamp"], g, seg=20)
        c = f(np.array([1.70]), np.array([.80]))[0]; lathe("sein", [(0, .01), (.018, .006), (.024, -.01)], K["amber"], C, loc=c - np.array([s * .030, 0, 0]), rot=(0, s * math.pi / 2, 0)); A.setdefault("lamps", []).append(K["lamp"])
    # cowl, wiper, kaca depan
    panel("cowl", front_poly(1.043, 1.095, lambda z: x45(z) - .004), F, K["black"], C, fl=.02, flip=True)
    wsf = rnd(front_poly(1.085, 1.690, lambda z: float(x45(z)) - .022), .04); panel("ws", wsf, F, K["glass"], C, off=-.004, fl=0, edge=0, res=.05, flip=True)
    panel("frit", wsf.difference(rnd(wsf.buffer(-.030), .03)), F, K["rubber"], C, off=-.002, fl=.004, res=.03, edge=.001, flip=True); panel("wsfr", front_poly(1.08, 1.738, lambda z: float(x45(z))).difference(wsf.buffer(.002)), F, body, C, fl=.02, res=.03, flip=True)
    for x0, x1 in ((.50, -.08), (-.12, -.62)):
        a = F(np.array([x0]), np.array([1.075]))[0]; b = F(np.array([x1]), np.array([1.135]))[0]; n = np.array([0, .016, .018]); ln = [F(np.array([x]), np.array([z]))[0] + n for x, z in zip(np.linspace(x0, x1, 10), np.linspace(1.10, 1.120, 10))]; tube("wpb", ln, .0045, K["rubber"], C); tube("wpa", [a + n * .6, (a + b) / 2 + n * 1.9, ln[6] + n * .6], .0055, K["black"], C)
    # atap
    Wt = float(Wz(ZT)); 
    def roof(x, v):
        yf = front_y(x, 0 * x + ZT); y = yb + (yf - yb) * v; L = yf - yb
        ex = np.clip(1 - np.abs(x / Wt) ** 3.2, 0, 1) ** .55; dfr = np.clip((yf - y) / .35, 0, 1); dre = np.clip((y - yb) / .12, 0, 1)
        return np.stack([x, y, ZT + .105 * ex * (1 - (1 - dfr) ** 2.4) * (1 - (1 - dre) ** 2.2) ** .6 + .004 * np.cos(x * 42) * (np.abs(x) < .48) * dfr * dre], 1)
    w_ = Wt - .0005; n = 70 if kind == "pickup" else 130; xs = np.sin(np.linspace(-1, 1, 61) * math.pi / 2) * w_; vs = np.linspace(0, 1, n); X, Vv = np.meshgrid(xs, vs); mesh("roof", roof(X.ravel(), Vv.ravel()), [(i * 61 + j, i * 61 + j + 1, (i + 1) * 61 + j + 1, (i + 1) * 61 + j) for i in range(n - 1) for j in range(60)], body, C)
    # dinding belakang kabin
    zs = np.linspace(.25, 1.738, 24); rw = Polygon([(float(Wz(z)) - .002, z) for z in zs] + [(-float(Wz(z)) + .002, z) for z in zs[::-1]]); bwf = lambda x, z: np.stack([x, yb + 0 * x, z], 1)
    bw = rnd(box(-.52, 1.10, .52, 1.56), .04)
    panel("cabback", rw.difference(bw), bwf, body, C, fl=.02); panel("bgl", bw, bwf, K["glass"] if kind == "pickup" else mat("tint", (.006, .007, .008), .03, coat=1), C, off=-.004, fl=0)
    # sasis + roda
    prim_box("under", (.78, 3.7, .12), (0, -.15, .42), K["steel"], C)
    for s in (1, -1):
        for a, nme in ((AF, "f"), (AR, "r")): A["w" + nme + ("r" if s > 0 else "l")] = wheel(K, C, (s * .715, a, RW), s, f"{name}_w{nme}{s}")
    if kind == "pickup":   # bak 3 sisi
        y0, y1, zd, hw = -2.16, .03, .70, .825
        prim_box("deck", (2 * hw - .02, y1 - y0, .05), (0, (y0 + y1) / 2, zd - .03), body, C, bev=.008)
        for s in (-1, 1): prim_box("sill", (.05, y1 - y0, .09), (s * (hw - .035), (y0 + y1) / 2, zd - .085), K["steel"], C, bev=.01)
        zig = lambda d, flat=False: lambda u, v: d(u, v, .010 * np.clip(3 * np.sin(u * 2 * math.pi / .27), -1, 1) * np.clip((v - zd - .055) / .02, 0, 1) * np.clip((zd + .315 - v) / .02, 0, 1) * np.where(flat & (np.abs(u + 1.065) < .41), 0, 1) + np.where(flat & (np.abs(u + 1.065) < .41), .006, 0))
        for s in (-1, 1):
            g = rnd(box(y0 + .005, zd - .01, y1 - .01, zd + .36), .012); panel("bside", g, zig(lambda u, v, k: np.stack([s * (hw + k), u, v], 1), True), body, C, res=.014, fl=.028, flip=s < 0); panel("bsidei", g, zig(lambda u, v, k: np.stack([s * (hw - .03 + k), u, v], 1)), body, C, res=.014, fl=0, flip=s > 0)
            for y in (y1 - .10, y0 + .10): prim_box("latch", (.02, .035, .10), (s * (hw + .014), y, zd + .28), K["steel"], C, bev=.005)
            for y in np.linspace(y0 + .2, y1 - .2, 4): prim_box("hinge", (.02, .05, .035), (s * (hw + .006), y, zd - .015), K["steel"], C, bev=.006)
            text("bt", "GRAN MAX", .19, K["pltxt"], C, (s * (hw + .0070), (y0 + y1) / 2 - .0, zd + .185), (math.radians(90), 0, s * math.pi / 2), ext=.0005, font=f"{ASSETS}/Anton.ttf")
            prim_box("tl", (.20, .035, .10), (s * .62, y0 - .02, zd - .14), K["red"], C, bev=.012); prim_box("mud", (.24, .012, .30), (s * .68, AR - .36, .36), K["rubber"], C, bev=.003)
        g = rnd(box(-hw + .01, zd - .01, hw - .01, zd + .36), .012); panel("tail", g, zig(lambda u, v, k: np.stack([u, y0 - k, v], 1)), body, C, res=.014, fl=.028); panel("taili", g, lambda u, v: np.stack([u, y0 + .03 + 0 * u, v], 1), body, C, fl=0, flip=True)
        # pagar depan bak
        for z in (zd + .36, zd + .62, zd + .86): tube("hbar", [(-.76, .0, z), (.76, .0, z)], .017, body, C)
        for x in (-.76, -.38, 0, .38, .76): tube("hbv", [(x, 0, zd), (x, 0, zd + .86)], .017 if abs(x) > .7 else .011, body, C)
        for s in (-1, 1): prim_box("mudr", (.20, .80, .02), (s * .70, AR, zd - .07), K["rubber"], C, bev=.004)
        prim_box("tank", (.45, .5, .2), (-.42, -.55, .40), K["steel"], C, bev=.04, seg=4); prim_box("axle", (1.3, .09, .09), (0, AR, RW), K["steel"], C, bev=.03, seg=4)
    if interior: A.update(cabin(K, C, seat))
    else:
        prim_box("idash", (1.45, .5, .30), (0, 1.38, .93), K["dash"], C, bev=.05, seg=4)
        for s in (-1, 1): prim_box("iseat", (.48, .16, .62), (s * .36, .28, 1.02), seat, C, (math.radians(-10), 0, 0), .05, 4); prim_box("ihead", (.26, .10, .18), (s * .36, .20, 1.42), seat, C, bev=.04, seg=4); prim_box("icush", (.48, .5, .18), (s * .36, .52, .66), seat, C, bev=.05, seg=4)
        prim_box("ifl", (1.5, 1.6, .05), (0, .85, .40), K["floor"], C); o = lathe("isw", [(.175 + .013 * math.cos(t), .013 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], K["leather"], C, loc=(.36, .93, 1.06), rot=(math.radians(55), 0, 0))
        prim_box("iroof", (1.2, 1.0, .01), (0, .55, 1.79), K["roofl"], C)
        if kind != "pickup": prim_box("iback", (1.30, .03, 1.1), (0, .05, 1.1), K["dash"], C)
    return A
