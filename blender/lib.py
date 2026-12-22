"""Alat bantu Blender (bpy) untuk video 3D: material, lampu, SDF -> mesh, render."""
import bpy, math, os
import numpy as np
from mathutils import Vector

FPS = 30


def reset(w=720, h=1280, spp=24, bounces=4):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    c.samples = spp
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.06
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.max_bounces = bounces
    c.diffuse_bounces = 2
    c.glossy_bounces = 2
    c.transmission_bounces = 4
    c.transparent_max_bounces = 6
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.fps = FPS
    s.render.image_settings.file_format = "PNG"
    s.view_settings.view_transform = "Khronos PBR Neutral"
    w = bpy.data.worlds.new("w")
    s.world = w
    return s


def lin(hexs):
    v = [int(hexs[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v) + (1.0,)


def world(top="#FFE3EC", bot="#FFC2D6", strength=0.9):
    w = bpy.context.scene.world
    try:
        w.use_nodes = True
    except Exception:
        pass
    n, l = w.node_tree.nodes, w.node_tree.links
    n.clear()
    out = n.new("ShaderNodeOutputWorld")
    bg = n.new("ShaderNodeBackground")
    g = n.new("ShaderNodeValToRGB")
    tc = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ")
    g.color_ramp.elements[0].color = lin(bot)
    g.color_ramp.elements[0].position = 0.35
    g.color_ramp.elements[1].color = lin(top)
    g.color_ramp.elements[1].position = 0.75
    l.new(tc.outputs["Generated"], sep.inputs[0])
    m = n.new("ShaderNodeMapRange")
    m.inputs[1].default_value, m.inputs[2].default_value = -1, 1
    l.new(sep.outputs["Z"], m.inputs[0])
    l.new(m.outputs[0], g.inputs[0])
    l.new(g.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength
    l.new(bg.outputs[0], out.inputs[0])


def mat(name, color="#FFFFFF", rough=0.45, metal=0.0, sss=0.0, sss_r=(1, 0.35, 0.2), sss_s=0.1, coat=0.0, trans=0.0, ior=1.45,
        emit=0.0, sheen=0.0, spec=0.5, alpha=1.0):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    i = b.inputs
    i["Base Color"].default_value = lin(color)
    i["Roughness"].default_value = rough
    i["Metallic"].default_value = metal
    i["Subsurface Weight"].default_value = sss
    i["Subsurface Radius"].default_value = sss_r
    i["Subsurface Scale"].default_value = sss_s
    i["Coat Weight"].default_value = coat
    i["Coat Roughness"].default_value = 0.08
    i["Transmission Weight"].default_value = trans
    i["IOR"].default_value = ior
    i["Sheen Weight"].default_value = sheen
    i["Specular IOR Level"].default_value = spec
    i["Alpha"].default_value = alpha
    if emit:
        i["Emission Color"].default_value = lin(color)
        i["Emission Strength"].default_value = emit
    m["b"] = b.name
    return m


def bsdf(m):
    return m.node_tree.nodes[m["b"]]


def attr_color(m, name="Col", sock="Base Color"):
    n = m.node_tree.nodes.new("ShaderNodeAttribute")
    n.attribute_name = name
    m.node_tree.links.new(n.outputs["Color"], bsdf(m).inputs[sock])
    return n


def bump(m, scale=40, strength=0.2, kind="noise", dist=0.02, detail=3):
    t, l = m.node_tree.nodes, m.node_tree.links
    tc = t.new("ShaderNodeTexCoord")
    x = t.new({"noise": "ShaderNodeTexNoise", "voronoi": "ShaderNodeTexVoronoi", "wave": "ShaderNodeTexWave"}[kind])
    x.inputs["Scale"].default_value = scale
    if kind == "noise":
        x.inputs["Detail"].default_value = detail
    b = t.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = strength
    b.inputs["Distance"].default_value = dist
    l.new(tc.outputs["Object"], x.inputs["Vector"])
    l.new(x.outputs[0], b.inputs["Height"])
    l.new(b.outputs[0], bsdf(m).inputs["Normal"])
    return x


def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def empty(name="e", loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    return link(o, parent)


def mesh(name, v, f, m=None, parent=None, smooth=True, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, p)) for p in v] if not isinstance(v, np.ndarray) else v.tolist(), [], f if isinstance(f, list) else f.tolist())
    me.update()
    if smooth:
        me.shade_smooth()
    if m:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.location = loc
    return link(o, parent)


def vcol(o, cols, name="Col"):
    """cols: Nx3 linear"""
    a = o.data.color_attributes.new(name, "FLOAT_COLOR", "POINT")
    c = np.ones((len(cols), 4), np.float32)
    c[:, :3] = cols
    a.data.foreach_set("color", c.ravel())


def sphere(name, r=1, loc=(0, 0, 0), m=None, parent=None, scale=(1, 1, 1), seg=48):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    if m:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.location, o.scale = loc, scale
    return link(o, parent)


def box(name, size=(1, 1, 1), loc=(0, 0, 0), m=None, parent=None, bev=0.05, seg=4):
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bev:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=seg, affect="EDGES", profile=0.5)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    if m:
        me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.location = loc
    return link(o, parent)


def lathe(name, prof, m=None, parent=None, loc=(0, 0, 0), seg=64):
    """prof: [(r,z)...]"""
    v, f = [], []
    n = len(prof)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        v += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
    for i in range(seg):
        j = (i + 1) % seg
        f += [(i * n + k, j * n + k, j * n + k + 1, i * n + k + 1) for k in range(n - 1)]
    return mesh(name, v, f, m, parent, True, loc)


def tube(name, pts, r, m=None, parent=None, radii=None, res=6, flat=1.0, cyc=False):
    """kurva halus (bezier otomatis) bertabung"""
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r
    c.bevel_resolution = 4
    c.resolution_u = res
    c.use_fill_caps = True
    sp = c.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*map(float, p), 1)
        sp.points[i].radius = radii[i] if radii else 1
    sp.order_u = min(4, len(pts))
    sp.use_endpoint_u = not cyc
    sp.use_cyclic_u = cyc
    sp.use_smooth = True
    if m:
        c.materials.append(m)
    o = bpy.data.objects.new(name, c)
    return link(o, parent)


def area(loc, target=(0, 0, 0), size=2, power=300, color="#FFFFFF", parent=None):
    l = bpy.data.lights.new("a", "AREA")
    l.size, l.energy, l.color = size, power, lin(color)[:3]
    o = bpy.data.objects.new("a", l)
    o.location = loc
    link(o, parent)
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def camera(lens=50, fstop=0):
    c = bpy.data.cameras.new("cam")
    c.lens = lens
    c.sensor_fit = "VERTICAL"
    c.sensor_height = 36
    o = link(bpy.data.objects.new("cam", c))
    bpy.context.scene.camera = o
    if fstop:
        c.dof.use_dof = True
        c.dof.aperture_fstop = fstop
    return o


def aim(cam, loc, tgt, roll=0, focus=None):
    cam.location = loc
    q = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y")
    e = q.to_euler()
    cam.rotation_euler = e
    if roll:
        cam.rotation_euler.rotate_axis("Z", roll)
    if cam.data.dof.use_dof:
        cam.data.dof.focus_distance = focus if focus else (Vector(tgt) - Vector(loc)).length


# ------------------------------------------------------------ SDF
def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def ell(P, c, r):
    r = np.array(r, np.float32)
    q = (P - np.array(c, np.float32))
    k0 = np.sqrt(((q / r) ** 2).sum(-1))
    k1 = np.sqrt(((q / (r * r)) ** 2).sum(-1)) + 1e-6
    return k0 * (k0 - 1) / k1


def cap(P, a, b, ra, rb=None):
    a, b = np.array(a, np.float32), np.array(b, np.float32)
    rb = ra if rb is None else rb
    pa, ba = P - a, b - a
    h = np.clip((pa @ ba) / (ba @ ba), 0, 1)
    return np.sqrt(((pa - h[..., None] * ba) ** 2).sum(-1)) - (ra + (rb - ra) * h)


def poly(P, pts, rs):
    d = None
    for i in range(len(pts) - 1):
        e = cap(P, pts[i], pts[i + 1], rs[i], rs[i + 1])
        d = e if d is None else np.minimum(d, e)
    return d


def march(fn, lo, hi, step):
    ax = [np.arange(l, h + step, step, dtype=np.float32) for l, h in zip(lo, hi)]
    out = np.empty([len(a) for a in ax], np.float32)
    Y, Z = np.meshgrid(ax[1], ax[2], indexing="ij")
    B = 16
    for i in range(0, len(ax[0]), B):
        X = ax[0][i:i + B]
        P = np.stack(np.broadcast_arrays(X[:, None, None], Y[None], Z[None]), -1).astype(np.float32)
        out[i:i + B] = fn(P)
    return nets(out, np.array(lo, np.float32), step)


def nets(d, lo, step):
    """surface nets: SDF grid -> quad mesh halus"""
    n = np.array(d.shape) - 1
    acc, cnt = np.zeros((*n, 3), np.float32), np.zeros(n, np.float32)
    for ax in range(3):
        a = np.moveaxis(d, ax, 0)
        d0, d1 = a[:-1], a[1:]
        cr = (d0 < 0) != (d1 < 0)
        t = np.where(cr, d0 / np.where(cr, d0 - d1, 1), 0).astype(np.float32)
        cr, t = np.moveaxis(cr, 0, ax), np.moveaxis(t, 0, ax)
        o = [i for i in range(3) if i != ax]
        for p in (0, 1):
            for q in (0, 1):
                sl = [slice(None)] * 3
                sl[o[0]] = slice(p, p + n[o[0]]); sl[o[1]] = slice(q, q + n[o[1]])
                c = cr[tuple(sl)]
                cnt += c
                acc[..., ax] += np.where(c, t[tuple(sl)], 0)
                acc[..., o[0]] += c * p
                acc[..., o[1]] += c * q
    on = cnt > 0
    idx = np.full(n, -1, np.int64); idx[on] = np.arange(on.sum())
    ijk = np.argwhere(on).astype(np.float32)
    v = (ijk + acc[on] / cnt[on][:, None]) * step + lo
    fs = []
    for ax in range(3):
        u, w = (ax + 1) % 3, (ax + 2) % 3
        a = np.moveaxis(d, ax, 0)
        cr = np.moveaxis((a[:-1] < 0) != (a[1:] < 0), 0, ax)
        c = np.argwhere(cr)
        c = c[(c[:, u] > 0) & (c[:, w] > 0) & (c[:, u] < n[u]) & (c[:, w] < n[w])]
        ins = d[tuple(c.T)] < 0
        eu, ew = np.eye(3, dtype=int)[u], np.eye(3, dtype=int)[w]
        g = lambda q: idx[tuple(q.T)]
        q = np.stack([g(c), g(c - eu), g(c - eu - ew), g(c - ew)], 1)
        q[~ins] = q[~ins][:, ::-1]
        fs.append(q)
    return v.astype(np.float32), np.concatenate(fs)


# ------------------------------------------------------------ waktu
def cl(x, a=0, b=1):
    return max(a, min(b, x))


def ss(t, a, b):
    x = cl((t - a) / (b - a)) if b != a else float(t >= a)
    return x * x * x * (x * (x * 6 - 15) + 10)


def spring(t, a, f=2.2, d=6):
    x = t - a
    return 0.0 if x <= 0 else 1 - math.exp(-d * x) * math.cos(2 * math.pi * f * x)


def L(a, b, p):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * p for x, y in zip(a, b))
    return a + (b - a) * p


def still(path, t, upd):
    upd(t)
    s = bpy.context.scene
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)
