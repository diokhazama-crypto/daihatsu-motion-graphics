"""Alat bantu: material, panel bodi di atas permukaan lengkung, primitif, tangan."""
import bpy, bmesh, math, os
import numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.geometry import delaunay_2d_cdt
from shapely.geometry import Polygon, MultiPolygon, Point, box, LineString
from shapely import contains_xy, segmentize

ASSETS = os.environ.get("GM_ASSETS", os.path.join(os.path.dirname(__file__), "..", "assets", "3d"))
MATS = {}

def link(ob, parent=None, col=None):
    (col or bpy.context.scene.collection).objects.link(ob)
    if parent: ob.parent = parent
    return ob

def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); e.location = loc; e.rotation_euler = rot
    return link(e, parent)

def smooth_img(path, nc=False):
    im = bpy.data.images.load(path, check_existing=True)
    if nc: im.colorspace_settings.name = "Non-Color"
    return im

def mat(name, color=(.8, .8, .8), rough=.5, metal=0., coat=0., coat_rough=.03, emit=None, es=1., bump=0., bscale=400., sheen=0., spec=.5, var=0., sss=0.):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = coat_rough; b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Sheen Weight"].default_value = sheen
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Scale"].default_value = .01
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = es
    if bump or var:
        tc = nt.nodes.new("ShaderNodeTexCoord"); n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = bscale; n.inputs["Detail"].default_value = 3
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .001
            nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        if var:
            n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 6; n2.inputs["Detail"].default_value = 5
            nt.links.new(tc.outputs["Object"], n2.inputs["Vector"])
            r = nt.nodes.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = rough - var; r.inputs["To Max"].default_value = rough + var
            nt.links.new(n2.outputs["Fac"], r.inputs["Value"]); nt.links.new(r.outputs["Result"], b.inputs["Roughness"])
    MATS[name] = m; return m

def glass(name, tint=(.93, .97, .95), rough=0., f=1.0):
    """Kaca tipis tanpa kaustik: transparan + pantulan fresnel (cepat & bersih)."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); mx = nt.nodes.new("ShaderNodeMixShader")
    t = nt.nodes.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value = (*tint, 1)
    g = nt.nodes.new("ShaderNodeBsdfAnisotropic"); g.inputs["Roughness"].default_value = rough
    fr = nt.nodes.new("ShaderNodeLayerWeight"); fr.inputs["Blend"].default_value = .28
    mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY_ADD"; mu.inputs[1].default_value = .55 * f; mu.inputs[2].default_value = .03 * f
    nt.links.new(fr.outputs["Fresnel"], mu.inputs[0]); nt.links.new(mu.outputs[0], mx.inputs[0])
    nt.links.new(t.outputs[0], mx.inputs[1]); nt.links.new(g.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0])
    MATS[name] = m; return m

def texmat(name, tex, scale=1., rough_mul=1., rough_add=0., tint=(1, 1, 1), bump=1., coords="Object", box_=True, contrast=None, sat=1.):
    """PBR Poly Haven dgn proyeksi kotak (scale = pengulangan per meter)."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L = nt.links
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale,) * 3; L.new(tc.outputs[coords], mp.inputs["Vector"])
    def im(s, nc):
        p = f"{ASSETS}/t/{tex}_{s}.jpg"
        if not os.path.exists(p): return None
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = smooth_img(p, nc)
        if box_: n.projection = "BOX"; n.projection_blend = .2
        L.new(mp.outputs["Vector"], n.inputs["Vector"]); return n
    d = im("d", False); h = nt.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value = sat
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs["Factor"].default_value = 1
    L.new(d.outputs["Color"], h.inputs["Color"]); L.new(h.outputs[0], mul.inputs["A"]); mul.inputs["B"].default_value = (*tint, 1)
    L.new(mul.outputs["Result"], b.inputs["Base Color"])
    r = im("r", True)
    if r:
        ma = nt.nodes.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = rough_mul; ma.inputs[2].default_value = rough_add
        L.new(r.outputs["Color"], ma.inputs[0]); L.new(ma.outputs[0], b.inputs["Roughness"])
    # bump dari luminans: aman untuk proyeksi kotak (tidak butuh tangent)
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .35 * bump; bp.inputs["Distance"].default_value = .01
    L.new(d.outputs["Color"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    MATS[name] = m; return m

def mesh(name, V, F, m=None, parent=None, smooth=True, angle=None, normals=None, mats=None, fm=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); me.update()
    for mm in (mats or ([m] if m else [])): me.materials.append(mm)
    if fm is not None: me.polygons.foreach_set("material_index", fm)
    if smooth: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    ob = bpy.data.objects.new(name, me); link(ob, parent)
    if normals is not None: me.normals_split_custom_set_from_vertices([tuple(map(float, n)) for n in normals])
    elif angle and smooth: me.set_sharp_from_angle(angle=math.radians(angle))
    return ob

def rnd(p, r):
    """Bulatkan semua sudut poligon."""
    return p.buffer(-r).buffer(2 * r).buffer(-r) if r else p

def polys(p):
    if p.is_empty: return []
    return [q for q in (p.geoms if hasattr(p, "geoms") else [p]) if isinstance(q, Polygon) and q.area > 1e-6]

def panel(name, poly, f, m, parent=None, off=0., fl=.018, res=.04, edge=.0025, flip=False, back=False):
    """Poligon 2D -> panel di permukaan f(u,v), tepi membulat + lipatan ke dalam."""
    out = []
    def N(u, v):
        e = 1e-3; a = f(u + e, v) - f(u - e, v); b = f(u, v + e) - f(u, v - e); n = np.cross(a, b)
        n /= np.linalg.norm(n, axis=1)[:, None] + 1e-12
        return -n if flip else n
    for p in polys(poly):
        q = p.buffer(-edge) if edge else p
        for q in polys(q):
            q = segmentize(q.simplify(1e-4), res)
            pts, edges, outn, loops = [], [], [], []
            for ring, sg in [(q.exterior, 1)] + [(r, -1) for r in q.interiors]:
                c = np.array(ring.coords)[:-1]
                if len(c) < 3: continue
                ccw = ring.is_ccw
                i0 = len(pts); n = len(c); t = np.roll(c, -1, 0) - np.roll(c, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-12
                nn = np.stack([t[:, 1], -t[:, 0]], 1) * (1 if ccw else -1) * sg
                pts += list(c); outn += list(nn); edges += [(i0 + i, i0 + (i + 1) % n) for i in range(n)]
                loops.append((i0, n))
            nb = len(pts); x0, y0, x1, y1 = q.bounds
            gx, gy = np.meshgrid(np.arange(x0 + res / 2, x1, res), np.arange(y0 + res / 2, y1, res)); g = np.stack([gx.ravel(), gy.ravel()], 1)
            inn = q.buffer(-res * .45)
            if not inn.is_empty and len(g): pts += list(g[contains_xy(inn, g[:, 0], g[:, 1])])
            r = delaunay_2d_cdt([Vector(a) for a in pts], edges, [], 0, 1e-7)
            V2 = np.array([list(v) for v in r[0]]); T = np.array([list(t) for t in r[2]])
            ce = V2[T].mean(1); T = T[contains_xy(q, ce[:, 0], ce[:, 1])]
            P = f(V2[:, 0], V2[:, 1]); Nn = N(V2[:, 0], V2[:, 1]); P = P + off * Nn
            # arah segitiga mengikuti normal
            fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); bad = (fn * Nn[T[:, 0]]).sum(1) < 0; T[bad] = T[bad][:, ::-1]
            VV, NN, FF = list(P), list(Nn), list(map(tuple, T))
            if fl:
                B = np.array(pts[:nb]); O = np.array(outn); E2 = B + O * edge
                P2 = f(E2[:, 0], E2[:, 1]); N2 = N(E2[:, 0], E2[:, 1]); d = P2 - f(B[:, 0], B[:, 1]); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-12
                # indeks hasil cdt utk titik tepi: cari terdekat
                from scipy.spatial import cKDTree
                idx = cKDTree(V2).query(B)[1]
                a = len(VV); VV += list(P2 + (off - edge) * N2); NN += list(d); b = len(VV); VV += list(P2 + (off - fl) * N2); NN += list(d)
                for i0, n in loops:
                    for i in range(n):
                        j = i0 + (i + 1) % n; i_ = i0 + i
                        for A, Bq in ((idx, None), (None, None)):
                            if A is not None: fc = [idx[i_], idx[j], a + j, a + i_]
                            else: fc = [a + i_, a + j, b + j, b + i_]
                            v = [VV[k] for k in fc]; nn = np.cross(v[1] - v[0], v[3] - v[0])
                            if nn @ d[i_] < 0: fc = fc[::-1]
                            FF.append(tuple(fc))
            out.append(mesh(name, VV, FF, m, parent, normals=NN))
    return out

def prim_box(name, size, loc, m, parent=None, rot=(0, 0, 0), bev=.005, seg=2):
    x, y, z = [s / 2 for s in size]
    V = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(name, V, F, m, parent); o.location = loc; o.rotation_euler = rot
    if bev:
        b = o.modifiers.new("b", "BEVEL"); b.width = min(bev, min(size) * .49); b.segments = seg; b.harden_normals = True
    return o

def lathe(name, prof, m, parent=None, seg=48, loc=(0, 0, 0), rot=(0, 0, 0), angle=35, mats=None, fm=None):
    """profil (r,z) diputar di sumbu Z."""
    V, F, M = [], [], []
    n = len(prof)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        V += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
    for i in range(seg):
        for j in range(n - 1):
            k = (i + 1) % seg; F.append((i * n + j, k * n + j, k * n + j + 1, i * n + j + 1)); M.append(fm[j] if fm else 0)
    o = mesh(name, V, F, m, parent, angle=angle, mats=mats, fm=M if mats else None); o.location = loc; o.rotation_euler = rot; return o

def tube(name, pts, r, m, parent=None, res=10, cyc=False, kind="POLY", caps=True):
    c = bpy.data.curves.new(name, "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 4; c.resolution_u = res; c.use_fill_caps = caps
    s = c.splines.new("NURBS" if kind == "N" else "POLY"); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q[:3], 1); p.radius = q[3] if len(q) > 3 else 1
    if kind == "N": s.order_u = 4; s.use_endpoint_u = not cyc
    s.use_cyclic_u = cyc; s.use_smooth = True
    o = bpy.data.objects.new(name, c); c.materials.append(m); return link(o, parent)

def text(name, s, size, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), ext=.001, font=None, align="CENTER", bev=0., sx=1.):
    c = bpy.data.curves.new(name, "FONT"); c.body = s; c.size = size; c.extrude = ext; c.align_x = align; c.align_y = "CENTER"; c.bevel_depth = bev
    if font: c.font = bpy.data.fonts.load(font, check_existing=True)
    o = bpy.data.objects.new(name, c); c.materials.append(m); o.location = loc; o.rotation_euler = rot; o.scale.x = sx; return link(o, parent)

def extrude_x(name, prof, x0, x1, m, parent=None, bev=.01, seg=3, angle=35):
    """profil (y,z) diekstrusi sepanjang X."""
    n = len(prof); V = [(x0, *p) for p in prof] + [(x1, *p) for p in prof]
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    o = mesh(name, V, F, m, parent)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if bev:
        b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = seg; b.limit_method = "ANGLE"; b.angle_limit = math.radians(20); b.harden_normals = True
    return o

def bake(o):
    """terapkan modifier"""
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; return o

# ---------------------------------------------------------------- tangan bersarung
POSES = {
    "grip":  dict(f=[(62, 72, 48)] * 4, th=(38, 30, 42), sp=2),
    "knob":  dict(f=[(40, 55, 35), (42, 58, 36), (46, 60, 38), (50, 62, 40)], th=(50, 18, 25), sp=5),
    "reach": dict(f=[(12, 18, 12), (10, 16, 10), (14, 20, 12), (18, 24, 15)], th=(22, 10, 12), sp=6),
    "pinch": dict(f=[(48, 50, 25), (58, 70, 40), (64, 78, 45), (68, 80, 48)], th=(52, 16, 18), sp=2),
}
def hand(name, pose, mglove, mcuff, msleeve, parent=None, left=False, sleeve=.42):
    """Pergelangan di origin, jari ke +Y, telapak ke -Z, jempol ke -X (kanan)."""
    P = POSES[pose]; root = empty(name, parent)
    bm = bmesh.new()
    def cap(a, b, ra, rb):
        a, b = Vector(a), Vector(b); d = b - a; L = d.length; q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=ra, radius2=rb, depth=L, matrix=Matrix.Translation((a + b) / 2) @ q)
        for p, r in ((a, ra), (b, rb)): bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r, matrix=Matrix.Translation(p))
    xs = [-.030, -.010, .0105, .029]; ky = [.096, .100, .095, .086]; ln = [(.045, .027, .021), (.050, .031, .022), (.046, .029, .022), (.036, .022, .020)]; rr = [.0108, .0112, .0106, .0095]
    seams = []
    for i in range(4):
        p = Vector((xs[i], ky[i], .004)); ang = 0; az = math.radians((i - 1.5) * -P["sp"])
        cap((xs[i] * .62, .012, .002), p, .0165, .0135)
        for k in range(3):
            ang += math.radians(P["f"][i][k]); d = Vector((-math.sin(az) * math.cos(ang), math.cos(ang) * math.cos(az), -math.sin(ang)))
            q = p + d * ln[i][k]; cap(p, q, rr[i] * (1.06 - .07 * k), rr[i] * (.99 - .07 * k)); p = q
    for x in (-.018, 0, .018): cap((x, .02, -.006), (x * 1.3, .078, -.005), .0155, .0135)
    a, b_, c_ = [math.radians(v) for v in P["th"]]; p = Vector((-.022, .022, -.006)); ang = a
    cap((-.005, .012, -.005), p, .017, .016)
    dirs = [Vector((-math.cos(ang) * .75, .62, -math.sin(ang))), Vector((-math.cos(ang + b_) * .55, .72, -math.sin(ang + b_) * .9)), Vector((-math.cos(ang + b_ + c_) * .35, .75, -math.sin(ang + b_ + c_) * .8))]
    for d, L, r in zip(dirs, (.040, .031, .024), (.0145, .0122, .0112)):
        q = p + d.normalized() * L; cap(p, q, r, r * .93); p = q
    cap((0, -.035, 0), (0, .02, 0), .026, .027)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name + "_g", me); link(o, root)
    r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = .0021; r.use_smooth_shade = True
    s = o.modifiers.new("s", "SMOOTH"); s.iterations = 9; s.factor = .5
    # kerutan halus sarung tangan
    t = bpy.data.textures.new(name, "CLOUDS"); t.noise_scale = .018; d = o.modifiers.new("d", "DISPLACE"); d.texture = t; d.strength = .0022; d.texture_coords = "LOCAL"
    bake(o); o.data.materials.clear(); o.data.materials.append(mglove); o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    lathe(name + "_c", [(.024, -.07), (.0305, -.07), (.0315, -.066), (.0305, -.022), (.0312, -.019), (.0300, -.016), (.027, -.014)], mcuff, root, rot=(-math.pi / 2, 0, 0), seg=40)
    # lengan kemeja: sumbu -Y, dipasang ke titik siku lewat constraint
    arm = empty(name + "_arm", root, (0, -.052, 0)); V, F = [], []
    nr, ns = 90, 48; rng = np.random.default_rng(3)
    for i in range(nr):
        u = i / (nr - 1); L = u * sleeve; R = .034 + .034 * min(L, .5) ** .9
        for j in range(ns):
            a = 2 * math.pi * j / ns
            w = .0030 * math.sin(L * 95 + 2.2 * math.sin(a * 1 + 1) + 1.3 * math.sin(a * 2)) * (.35 + .65 * math.sin(L * 21 + a) ** 2) + .0016 * math.sin(a * 5 + L * 40)
            if u < .09: w = .002
            V.append(((R + w) * math.cos(a), -L, (R * .9 + w) * math.sin(a)))
    for j in range(ns): V.append((.03 * math.cos(2 * math.pi * j / ns), .0, .027 * math.sin(2 * math.pi * j / ns)))
    for i in range(nr - 1):
        for j in range(ns): k = (j + 1) % ns; F.append((i * ns + j, (i + 1) * ns + j, (i + 1) * ns + k, i * ns + k))
    e = nr * ns
    for j in range(ns): k = (j + 1) % ns; F.append((j, k, e + k, e + j))
    mesh(name + "_s", V, F, msleeve, arm)
    if left: root.scale = (-1, 1, 1)
    return root, arm
