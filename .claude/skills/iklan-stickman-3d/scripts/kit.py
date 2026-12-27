"""Kit model 3D kartun (Blender/bpy): material, stickman, podium, pasar, mobil pikap.

Sumbu: X kanan, Y menjauh dari kamera, Z atas. Tokoh menghadap -Y (ke kamera).
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

MATS = {}
FONT = None


def rgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def mat(name, color="#ffffff", rough=.55, metal=0, emit=0, coat=0, kind=None, color2=None, scale=1.0):
    """kind: None | wood | asphalt | plaster | cardboard | stripes | brick"""
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = rgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = rgb(color)
        b.inputs["Emission Strength"].default_value = emit
    m.diffuse_color = rgb(color)
    if kind:
        N, L = nt.nodes.new, nt.links.new
        co = N("ShaderNodeTexCoord")
        mp = N("ShaderNodeMapping")
        L(co.outputs["Object"], mp.inputs[0])
        ramp = N("ShaderNodeValToRGB")
        c2 = rgb(color2 or color)
        ramp.color_ramp.elements[0].color = c2
        ramp.color_ramp.elements[1].color = rgb(color)
        bump = N("ShaderNodeBump")
        if kind == "wood":
            mp.inputs["Scale"].default_value = (7 * scale, 7 * scale, .7 * scale)
            t = N("ShaderNodeTexNoise")
            t.inputs["Scale"].default_value = 1.6
            t.inputs["Detail"].default_value = 5
            t.inputs["Distortion"].default_value = 1.4
            L(mp.outputs[0], t.inputs["Vector"])
            ramp.color_ramp.elements[0].position = .36
            ramp.color_ramp.elements[1].position = .62
            f = t.outputs[0]
            bump.inputs["Strength"].default_value = .25
        elif kind == "stripes":
            sep = N("ShaderNodeSeparateXYZ")
            L(mp.outputs[0], sep.inputs[0])
            mth = N("ShaderNodeMath"); mth.operation = "MULTIPLY"; mth.inputs[1].default_value = scale
            fra = N("ShaderNodeMath"); fra.operation = "FRACT"
            L(sep.outputs[0], mth.inputs[0]); L(mth.outputs[0], fra.inputs[0])
            ramp.color_ramp.interpolation = "CONSTANT"
            ramp.color_ramp.elements[1].position = .5
            f = fra.outputs[0]
            bump.inputs["Strength"].default_value = 0
        elif kind == "brick":
            t = N("ShaderNodeTexBrick")
            t.inputs["Scale"].default_value = 1.5 * scale
            t.inputs["Mortar Size"].default_value = .015
            rot = mp.inputs["Rotation"]; rot.default_value = (math.pi / 2, 0, 0)
            L(mp.outputs[0], t.inputs["Vector"])
            f = t.outputs["Fac"]
            ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = rgb(color), c2
            bump.inputs["Strength"].default_value = .15
        else:
            t = N("ShaderNodeTexNoise")
            t.inputs["Scale"].default_value = {"asphalt": 1.2, "plaster": 1.1, "cardboard": 3}[kind] * scale
            t.inputs["Detail"].default_value = 8
            L(mp.outputs[0], t.inputs["Vector"])
            ramp.color_ramp.elements[0].position = .35
            ramp.color_ramp.elements[1].position = .65
            f = t.outputs[0]
            bump.inputs["Strength"].default_value = .5 if kind == "asphalt" else .15
        L(f, ramp.inputs[0])
        L(ramp.outputs[0], b.inputs["Base Color"])
        if bump.inputs["Strength"].default_value:
            bump.inputs["Distance"].default_value = .05
            L(f, bump.inputs["Height"])
            L(bump.outputs[0], b.inputs["Normal"])
    MATS[name] = m
    return m


def ink(curve=False):
    """Garis tepi tinta (inverted hull): hanya terlihat kamera, tidak menghasilkan bayangan."""
    k = "inkc" if curve else "ink"
    if k in MATS:
        return MATS[k]
    m = bpy.data.materials.new(k)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    g, lp, mix, tr, em, out = (N("ShaderNodeNewGeometry"), N("ShaderNodeLightPath"), N("ShaderNodeMixShader"),
                               N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeOutputMaterial"))
    em.inputs[0].default_value = rgb("#1a1018")
    # hull solidify: normal sudah dibalik -> sisi "depan" = tinta. Kurva: kebalikannya.
    vis = N("ShaderNodeMath"); vis.operation = "SUBTRACT"
    if curve:
        L(g.outputs["Backfacing"], vis.inputs[0]); vis.inputs[1].default_value = 0
    else:
        vis.inputs[0].default_value = 1; L(g.outputs["Backfacing"], vis.inputs[1])
    mul = N("ShaderNodeMath"); mul.operation = "MULTIPLY"
    L(vis.outputs[0], mul.inputs[0]); L(lp.outputs["Is Camera Ray"], mul.inputs[1])
    L(mul.outputs[0], mix.inputs[0]); L(tr.outputs[0], mix.inputs[1]); L(em.outputs[0], mix.inputs[2])
    L(mix.outputs[0], out.inputs[0])
    MATS[k] = m
    return m


# ---------- pembuat mesh ----------
def obj(name, data, parent=None, m=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = loc, rot, scale
    if parent:
        o.parent = parent
    if m and data:
        data.materials.append(m)
    return o


def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    return obj(name, None, parent, None, loc, rot, scale)


def outline(o, w):
    """Garis tepi untuk mesh apa pun (inverted hull)."""
    s = o.modifiers.new("ol", "SOLIDIFY")
    o.data.materials.append(ink())
    s.thickness, s.offset, s.use_flip_normals, s.use_rim, s.material_offset = w, 1, True, False, 1
    return o


def from_bm(bm, name, smooth=True):
    me = bpy.data.meshes.new(name)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return me


def ball(parent, m, loc, scale, rot=(0, 0, 0), ol=0, seg=28):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg * 2 // 3, radius=1)
    if not hasattr(scale, "__len__"):
        scale = (scale,) * 3
    bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
    o = obj("ball", from_bm(bm, "ball"), parent, m, loc, rot)
    return outline(o, ol) if ol else o


def box(parent, m, loc, size, bevel=.03, rot=(0, 0, 0), ol=0, seg=3):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    bevel = min(bevel, min(size) * .45)
    if bevel > 0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=seg, profile=.5, affect="EDGES")
    me = from_bm(bm, "box", False)
    o = obj("box", me, parent, m, loc, rot)
    return outline(o, ol) if ol else o


def lathe(parent, m, prof, loc=(0, 0, 0), rot=(0, 0, 0), seg=32, sy=1, ol=0):
    """prof: [(radius, z), ...] diputar mengelilingi Z."""
    bm = bmesh.new()
    rings = []
    for r, z in prof:
        rings.append([bm.verts.new((max(r, 1e-4) * math.cos(a), max(r, 1e-4) * sy * math.sin(a), z))
                      for a in (2 * math.pi * i / seg for i in range(seg))])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    me = from_bm(bm, "lathe")
    o = obj("lathe", me, parent, m, loc, rot)
    md = o.modifiers.new("es", "EDGE_SPLIT"); md.split_angle = math.radians(50)
    if ol:
        o.modifiers.remove(md)
        outline(o, ol)
    return o


def cyl(parent, m, loc, r, h, rot=(0, 0, 0), seg=28, bev=.02, ol=0):
    bev = min(bev, r * .4, h * .4)
    return lathe(parent, m, [(r - bev * (1 - math.sin(a)), e * (h / 2 - bev * (1 - math.cos(a)))) for e, aa in ((-1, (0, .5, 1.05, 1.57)), (1, (1.57, 1.05, .5, 0))) for a in aa], loc, rot, seg, 1, ol)


def tube(parent, m, pts, r, ol=0):
    """Pipa mulus lewat titik; bisa digerakkan dengan set_tube()."""
    cu = bpy.data.curves.new("tube", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = r, 4, True
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    o = obj("tube", cu, parent, m)
    set_tube(o, pts)
    if ol:
        c2 = cu.copy(); c2.bevel_depth = r + ol
        c2.materials.clear()
        o2 = obj("tubeol", c2, parent, ink(True))
        o["ol"] = o2.name
    return o


def set_tube(o, pts):
    for ob in (o, bpy.data.objects.get(o.get("ol", ""))):
        if ob:
            for p, q in zip(ob.data.splines[0].points, pts):
                p.co = (*q, 1)
            ob.data.update_tag()


def arc(a, b, bend, n=10):
    a, b, bend = Vector(a), Vector(b), Vector(bend)
    c = (a + b) / 2 + bend
    return [tuple((1 - u) ** 2 * a + 2 * u * (1 - u) * c + u * u * b) for u in (i / (n - 1) for i in range(n))]


def text(parent, m, s, loc, size, rot=(math.pi / 2, 0, 0), ext=.02):
    cu = bpy.data.curves.new("text", "FONT")
    cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = s, size, ext, "CENTER", "CENTER"
    if FONT:
        cu.font = FONT
    return obj("text", cu, parent, m, loc, rot)


def prism(parent, m, prof, width, bevel=.05, loc=(0, 0, 0), ol=0):
    """Profil samping [(y,z)] ditebalkan sepanjang X."""
    bm = bmesh.new()
    L_ = [bm.verts.new((-width / 2, y, z)) for y, z in prof]
    R_ = [bm.verts.new((width / 2, y, z)) for y, z in prof]
    bm.faces.new(L_); bm.faces.new(R_[::-1])
    n = len(prof)
    for i in range(n):
        bm.faces.new((L_[i], L_[(i + 1) % n], R_[(i + 1) % n], R_[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=3, profile=.6, affect="EDGES")
    o = obj("prism", from_bm(bm, "prism"), parent, m, loc)
    md = o.modifiers.new("es", "EDGE_SPLIT"); md.split_angle = math.radians(40)
    return o


def show(o, on):
    for c in [o, *o.children_recursive]:
        c.hide_render = not on


# ---------- tokoh ----------
class Stick:
    """Stickman: kepala bulat, wajah digambar tinta, tangan/kaki mie, sarung tangan & sepatu besar."""

    def __init__(self, name, skin="#f4b47a", shirt="#ff7a1a", pants="#2d3a66", shoe="#e8323c", style="hoodie",
                 hair=None, scale=1.0):
        self.style = style
        self.root = empty(name, scale=(scale,) * 3)
        self.body = empty(name + "_b", self.root, (0, 0, .62))
        ol = self.ol = .013
        M = lambda k, c, **kw: mat(f"{name}_{k}", c, **kw)
        sk = M("skin", skin, rough=.5)
        sh = M("shirt", shirt, rough=.8)
        blk, wht = mat("black", "#17121a", rough=.5), mat("white", "#ffffff", rough=.45)
        if style == "toga":
            blk2 = M("toga", "#1d1a2b", rough=.7)
            sh = blk2
            lathe(self.body, blk2, [(.36, -.6), (.37, -.2), (.33, .2), (.27, .45), (.14, .56), (.05, .58)], sy=.75, ol=ol)
            red = M("red", "#c5182c", rough=.6)
            for s in (-1, 1):
                tube(self.body, red, [(s * .08, -.2, .53), (s * .13, -.255, .35), (s * .14, -.29, .05), (s * .14, -.3, -.5)], .042, ol)
            for i in range(3):  # bef putih
                box(self.body, wht, (0, -.262 - .012 * i, .43 - .1 * i), (.12 + .035 * i, .04, .13), .02, (math.radians(-12), 0, 0), ol)
        else:
            lathe(self.body, sh, [(.2, -.1), (.25, -.06), (.255, .1), (.225, .3), (.15, .44), (.08, .48)], sy=.8, ol=ol)
            if style == "hoodie":
                lathe(self.body, sh, [(.09, .38), (.17, .4), (.19, .46), (.15, .52), (.08, .52)], sy=.95, ol=ol)
                box(self.body, M("pocket", shirt, rough=.85), (0, -.2, .06), (.24, .05, .13), .03, ol=.008)
                for s in (-1, 1):
                    tube(self.body, wht, [(s * .05, -.165, .44), (s * .06, -.205, .34), (s * .055, -.215, .25)], .011)
            else:  # rompi + kaos
                wh = M("tee", "#fff3d6", rough=.8)
                box(self.body, wh, (0, -.175, .2), (.13, .08, .46), .03)
                tie = M("trim", "#ffd23f", rough=.5)
                for s in (-1, 1):
                    tube(self.body, tie, [(s * .06, -.15, .42), (s * .085, -.205, .28), (s * .085, -.225, .1), (s * .08, -.21, -.07)], .014)
            lathe(self.body, M("pants", pants, rough=.8), [(.12, -.2), (.2, -.17), (.215, -.08), (.2, -.05)], sy=.8, ol=ol)
        # kepala
        self.head = empty(name + "_h", self.body, (0, 0, .5))
        self.hc = empty(name + "_hc", self.head, (0, 0, .36))
        ball(self.hc, sk, (0, 0, 0), (.36, .3, .36), ol=ol, seg=40)
        for s in (-1, 1):
            ball(self.hc, sk, (s * .36, .0, -.02), (.06, .05, .085), ol=ol)
        if style == "toga":
            w = M("wig", "#f3efe6", rough=.75)
            rnd = random.Random(4)
            for i in range(15):
                a = math.radians(-10 + 200 * i / 14)
                ball(self.hc, w, (.37 * math.cos(a), .02, .37 * math.sin(a) + .03), .105 + .015 * rnd.random(), ol=ol, seg=18)
            for i in range(11):
                a = math.radians(5 + 170 * i / 10)
                ball(self.hc, w, (.33 * math.cos(a), .19, .33 * math.sin(a) + .04), .13, ol=ol, seg=18)
            for s in (-1, 1):
                for k in range(4):
                    ball(self.hc, w, (s * (.405 + .012 * k), -.0, -.12 - .125 * k), (.095, .1, .078), ol=ol, seg=18)
            ball(self.hc, w, (0, .1, .1), (.35, .26, .33), seg=24)
        elif hair == "cap":
            c = M("cap", "#1f6fe0", rough=.7)
            lathe(self.hc, c, [(.335, .225), (.335, .25), (.31, .33), (.2, .415), (.03, .44)], sy=.87, ol=ol)
            ball(self.hc, c, (0, -.31, .28), (.25, .2, .028), (math.radians(-12), 0, 0), ol=ol)
            ball(self.hc, wht, (0, -.262, .35), (.075, .02, .045), (math.radians(-25), 0, 0))
        else:
            h = M("hair", hair or "#2a1a12", rough=.6)
            lathe(self.hc, h, [(.33, .23), (.335, .25), (.31, .32), (.2, .395), (.03, .415)], sy=.9, ol=ol)
            for i, (x, z, r) in enumerate([(-.2, .32, .13), (-.05, .4, .15), (.12, .39, .15), (.25, .28, .12)]):
                ball(self.hc, h, (x, -.12, z), (r, r * .9, r * .8), (0, .5 * x, 0), ol=ol, seg=20)
        # wajah
        self.face = empty(name + "_f", self.hc)
        self.eyes, self.pup, self.lid, self.brow = [], [], [], []
        for s in (-1, 1):
            e = empty("eye", self.face, (s * .122, -.268, .045), (0, 0, math.radians(s * 13)))
            ball(e, blk, (0, .016, 0), (.102, .03, .123))
            ball(e, wht, (0, 0, 0), (.093, .034, .114))
            p = empty("pup", e)
            ball(p, blk, (0, -.03, 0), (.043, .014, .054))
            ball(p, mat("glint", "#ffffff", emit=1), (-.014, -.042, .02), (.014, .006, .016), seg=12)
            self.eyes.append(e); self.pup.append(p)
            self.brow.append(tube(self.face, blk, arc((-.09, 0, 0), (.09, 0, 0), (0, 0, .03), 7), .021))
        ball(self.face, M("nose", skin, rough=.45), (0, -.325, -.055), (.042, .05, .036), ol=.009, seg=18)
        self.m_open = empty("mo", self.face, (0, -.285, -.185), (math.radians(-18), 0, 0))
        ball(self.m_open, blk, (0, .006, 0), (1.13, .03, 1.13))
        ball(self.m_open, M("mouth", "#6d1226", rough=.6), (0, 0, 0), (1, .034, 1))
        ball(self.m_open, M("tongue", "#ff6d7a", rough=.5), (0, -.012, -.5), (.62, .028, .42))
        self.teeth = box(self.m_open, wht, (0, -.022, .56), (1.0, .024, .36), .01)
        self.m_line = tube(self.face, blk, arc((-.1, 0, 0), (.1, 0, 0), (0, 0, 0), 9), .015)
        # tangan & kaki
        sleeve = sh
        self.arm, self.leg, self.hand, self.foot, self.slv = [], [], [], [], []
        armr = .07 if style == "toga" else .043
        for i, s in enumerate((-1, 1)):
            self.arm.append(tube(self.root, sleeve, [(0, 0, i * .01)] * 12, armr, ol))
            self.leg.append(None if style == "toga" else tube(self.root, blk, [(0, 0, 0)] * 10, .036))
            h = empty("hand", self.root)
            g = {}
            for kind in ("open", "fist", "point", "thumb"):
                q = empty(kind, h)
                ball(q, wht, (0, 0, .055), (.075, .05, .08), ol=ol, seg=20)
                if kind == "open":
                    for a, l in ((-28, .1), (-2, .115), (24, .1)):
                        a = math.radians(a)
                        tube(q, wht, [(.05 * math.sin(a), 0, .09), ((l + .07) * math.sin(a), -.01, .09 + l * math.cos(a))], .026, ol)
                    tube(q, wht, [(-s * .05, 0, .04), (-s * .13, -.02, .085)], .026, ol)
                else:
                    if kind == "thumb":  # kepalan menghadap samping, 4 jari terlipat, jempol tebal di atas
                        for k in range(4):
                            tube(q, wht, [(-s * .055, -.05, .0 + .036 * k), (s * .045, -.062, .0 + .036 * k)], .021, ol * .8)
                        tube(q, wht, [(s * .035, -.02, .1), (s * .05, -.02, .17), (s * .075, -.02, .245)], .036, ol)
                    for k in range(3 if kind != "thumb" else 0):
                        if kind == "point" and k == (0 if s > 0 else 2):
                            continue
                        ball(q, wht, (-.045 + .045 * k, -.035, .095), (.028, .036, .034), ol=ol * .7, seg=14)
                    if kind == "point":
                        # telunjuk di TEPI kepalan + jempol terbuka ke samping, supaya tidak terbaca jari tengah
                        tube(q, wht, [(-s * .058, -.01, .07), (-s * .066, -.02, .27)], .031, ol)
                        tube(q, wht, [(-s * .04, -.02, .035), (-s * .15, -.03, .075)], .028, ol)
                g[kind] = q
            lathe(h, sleeve if style == "toga" else wht, [(.05, -.035), (.062, -.03), (.062, .0), (.05, .005)] if style != "toga"
                  else [(.075, -.14), (.115, -.02), (.118, .0), (.06, .005)], ol=ol)
            self.hand.append((h, g))
            f = empty("foot", self.root)
            if style != "toga":
                sm = M("shoe", shoe, rough=.4, coat=.3)
                ball(f, sm, (0, -.06, .07), (.092, .165, .075), ol=ol, seg=24)
                ball(f, sm, (0, .035, .115), (.07, .075, .07), ol=ol, seg=20)
                ball(f, wht, (0, -.06, .028), (.1, .175, .03), ol=ol, seg=24)
                for k in range(3):
                    tube(f, wht, [(-.045, -.05 - .035 * k, .142 - .012 * k), (.045, -.05 - .035 * k, .142 - .012 * k)], .009)
            self.foot.append(f)
        for o in self.root.children_recursive:
            if o.name.startswith("tubeol"):
                o.visible_shadow = False

    def pose(self, p):
        """p: dict pose datar. Semua angka di ruang lokal tokoh (tinggi ±1.75)."""
        g = p.get
        sq = g("sq", 1.0)  # squash & stretch
        self.root.location = (g("x", 0), g("y", 0), g("z", 0))
        self.root.rotation_euler = (0, g("roll", 0), g("yaw", 0))
        bx, bz = g("bx", 0), g("bz", 0)
        self.body.location = (bx, 0, .62 + bz)
        self.body.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        self.body.rotation_euler = (g("pitch", 0), g("lean", 0), g("twist", 0))
        self.head.rotation_euler = (g("nod", 0), g("tilt", 0), g("turn", 0))
        hs = g("hs", 1.0)
        self.head.scale = (hs, hs, hs * g("hsq", 1))
        R = Matrix.Translation(self.body.location) @ self.body.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*self.body.scale, 1))
        for i, s in enumerate((-1, 1)):
            k = "LR"[i]
            sho = R @ Vector((s * (.24 if self.style == "toga" else .2), 0, .38))
            hp = Vector(g("h" + k, (s * .42, -.05, .62)))
            d = hp - sho
            slack = max(0, .62 - d.length) * .75
            bend = Vector(g("b" + k, (s * 1, .15, -.7))).normalized() * (slack + .05)
            set_tube(self.arm[i], arc(sho, hp, bend, 12))
            h, kinds = self.hand[i]
            h.location = hp
            out = (hp - (sho + (hp - sho) / 2 + bend))
            ry = g("r" + k)
            if ry is None:
                ry = math.atan2(out.x, out.z)
            h.rotation_euler = (g("hp" + k, 0), ry, 0)
            want = g("k" + k, "open")
            for n, q in kinds.items():
                show(q, n == want)
            if self.leg[i]:
                ft = Vector(g("f" + k, (s * .14, 0, 0)))
                self.foot[i].location = ft
                self.foot[i].rotation_euler = (g("fp" + k, 0), 0, g("fy" + k, s * .3))
                hip = R @ Vector((s * .1, 0, -.13))
                sl = max(0, .42 - (hip - ft).length)
                set_tube(self.leg[i], arc(hip, ft + Vector((0, .02, .12)), (s * .5 * sl, -1.1 * sl, 0), 10))
        # wajah
        lx, lz = g("look", (0, 0))
        eo, ps = g("eye", 1.0), g("ps", 1.0)
        for i, s in enumerate((-1, 1)):
            e = max(.07, eo if not g("wink") or i else .07)
            self.eyes[i].scale = (g("ew", 1), 1, e)
            self.pup[i].location = (lx * .045, 0, lz * .05)
            self.pup[i].scale = (ps, 1, ps / max(e, .5))
            bh, ba = g("bh", 0), g("ba", 0)  # tinggi alis, marah(+)/cemas(-)
            b = self.brow[i]
            b.location = (s * .135, -.292 + .02 * abs(ba), .2 + bh * .032)
            b.rotation_euler = (0, -s * ba * .5, s * .35)
            if self.brow[i].get("ol"):
                pass
        mo, mw = g("mo", 0), g("mw", .1)
        show(self.m_open, mo > .012)
        self.m_open.scale = (mw, 1, max(mo, .012))
        self.m_line.hide_render = mo > .012
        c = g("smile", 0)
        self.m_line.location = (0, -.296, -.175)
        self.m_line.rotation_euler = (math.radians(-10), 0, 0)
        w = g("lw", .1)
        set_tube(self.m_line, [(w * u, .33 * (w * u) ** 2 / .3 * 1.6, c * .07 * (2 * u * u - 1)) for u in (-1 + 2 * j / 8 for j in range(9))])


# ---------- properti ----------
def gavel(parent=None):
    r = empty("gavel", parent)
    w = mat("gwood", "#c8662f", rough=.35, coat=.4, kind="wood", color2="#8a3413")
    d = mat("gdark", "#9c3f1a", rough=.35, coat=.4)
    gold = mat("gold", "#ffc233", rough=.3, metal=.6)
    lathe(r, d, [(.05, 0), (.075, .02), (.06, .1), (.045, .5), (.055, 1.0), (.06, 1.1)], ol=.012)
    hd = empty("ghead", r, (0, 0, 1.25), (0, math.pi / 2, 0))
    lathe(hd, w, [(.3, -.5), (.34, -.47), (.34, -.36), (.27, -.3), (.27, .3), (.34, .36), (.34, .47), (.3, .5)], ol=.014, seg=40)
    for z in (-.29, .29):
        cyl(hd, gold, (0, 0, z), .29, .06)
    return r


def toy_gavel(parent=None):
    r = empty("toy", parent)
    y, p = mat("toyy", "#ffd21f", rough=.25, coat=.6), mat("toyp", "#ff3d8b", rough=.25, coat=.6)
    cyl(r, y, (0, 0, .13), .018, .26, ol=.006)
    h = empty("th", r, (0, 0, .28), (0, math.pi / 2, 0))
    for i in range(5):
        cyl(h, p, (0, 0, -.06 + .03 * i), .07 if i % 2 else .058, .03, bev=.012, ol=.005)
    for z in (-.1, .1):
        cyl(h, y, (0, 0, z), .082, .05, ol=.006)
    return r


def podium():
    r = empty("podium")
    w = mat("pwood", "#c2602c", rough=.42, coat=.25, kind="wood", color2="#8f3a16", scale=.35)
    d = mat("pdark", "#8a3817", rough=.4, coat=.3, kind="wood", color2="#6b260c", scale=.4)
    gold = mat("gold", "#ffc233", rough=.3, metal=.6)
    blk = mat("black", "#17121a", rough=.5)
    box(r, d, (0, 0, .2), (5.0, 2.6, .4), .08)
    box(r, w, (0, 0, .5), (4.7, 2.4, .25), .08)
    box(r, w, (0, 0, 2.2), (4.2, 2.1, 3.4), .06)
    box(r, d, (0, 0, 3.95), (4.6, 2.4, .2), .06)
    box(r, w, (0, 0, 4.15), (5.0, 2.7, .28), .1)
    for x in (-1.95, -.98, .98, 1.95):
        box(r, d, (x, -1.1, 2.25), (.2, .16, 3.2), .04)
        for z in (.75, 3.75):
            box(r, gold, (x, -1.12, z), (.28, .2, .1), .03)
    for x in (-1.46, 1.46):
        for z, h in ((1.35, 1.1), (2.95, 1.6)):
            box(r, d, (x, -1.06, z), (.68, .06, h), .03)
            box(r, w, (x, -1.1, z), (.5, .08, h - .2), .05)
    box(r, d, (0, -1.06, 2.25), (1.6, .06, 3.0), .03)
    e = empty("emb", r, (0, -1.12, 2.35), (math.pi / 2, 0, 0))
    cyl(e, gold, (0, 0, 0), .74, .1, seg=48)
    cyl(e, blk, (0, 0, .03), .66, .1, seg=48)
    s = empty("sc", r, (0, -1.22, 2.35))
    tube(s, gold, [(0, 0, -.4), (0, 0, .4)], .035)
    tube(s, gold, [(-.38, 0, .24), (0, 0, .3), (.38, 0, .24)], .03)
    ball(s, gold, (0, 0, .43), .06)
    box(s, gold, (0, 0, -.42), (.4, .05, .07), .02)
    for x in (-.38, .38):
        tube(s, gold, [(x - .15, 0, -.08), (x, 0, .24), (x + .15, 0, -.08)], .013)
        ball(s, gold, (x, 0, -.1), (.18, .05, .07))
    return r


def crate(parent, fruit=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, seed=0):
    """Peti kayu; fruit = warna isi. Mengembalikan (peti, isi)."""
    r = empty("crate", parent, loc, rot, (s,) * 3)
    w = mat("crate", "#d99a55", rough=.7, kind="wood", color2="#b0713a", scale=1.4)
    for z in (.07, .2, .33):
        for y in (-.24, .24):
            box(r, w, (0, y, z), (.7, .03, .1), .012)
        for x in (-.34, .34):
            box(r, w, (x, 0, z), (.03, .48, .1), .012)
    for x in (-.32, .32):
        for y in (-.22, .22):
            box(r, w, (x, y, .2), (.05, .05, .4), .01)
    box(r, w, (0, 0, .03), (.66, .46, .03), .01)
    f = empty("fill", r)
    if fruit:
        rnd = random.Random(seed)
        fm = mat("fruit" + fruit, fruit, rough=.35, coat=.3)
        box(f, fm, (0, 0, .2), (.6, .42, .26), .05)
        for i in range(4):
            for j in range(3):
                q = .092 + .01 * rnd.random()
                ball(f, fm, (-.235 + .157 * i, -.15 + .15 * j, .36 + .05 * rnd.random()), (q, q, q * .92), seg=14)
        for i in range(3):
            q = .09
            ball(f, fm, (-.15 + .15 * i, 0, .47), q, seg=14)
    return r, f


def carton(parent, loc=(0, 0, 0), s=(.5, .4, .38), rot=(0, 0, 0)):
    r = empty("carton", parent, loc, rot)
    box(r, mat("carton", "#d9a066", rough=.8, kind="cardboard", color2="#c98d52"), (0, 0, s[2] / 2), s, .02, ol=.008)
    box(r, mat("tape", "#f0d9a8", rough=.4), (0, 0, s[2] / 2), (.09, s[1] + .012, s[2] + .012), .01)
    return r


def sack(parent, loc=(0, 0, 0), rot=(0, 0, 0), col="#f2e6c8"):
    r = empty("sack", parent, loc, rot)
    m = mat("sack" + col, col, rough=.9, kind="cardboard", color2="#d9c79a")
    lathe(r, m, [(.16, 0), (.24, .05), (.27, .25), (.24, .45), (.11, .56), (.06, .59), (.12, .67), (.1, .69)], sy=.75, ol=.01)
    cyl(r, mat("rope", "#c0392b", rough=.8), (0, 0, .59), .078, .035)
    return r


STALL = [("#ff4d4d", "#ffb01f", "SAYUR"), ("#18a558", "#ff5a3c", "BUAH"), ("#2f7bff", "#7ac943", "BERAS"),
         ("#ff8a1f", "#b04be0", "BAKSO"), ("#e0358b", "#ffd93b", "KUE"), ("#12a5a5", "#ff7043", "SEMBAKO")]


def stall(i, loc, yaw):
    """Lapak pasar. .goods = isi yang bisa dimunculkan."""
    col, fr, name = STALL[i % len(STALL)]
    r = empty("stall", None, loc, (0, 0, yaw))
    w = mat("swood", "#b9763f", rough=.6, kind="wood", color2="#94562a", scale=.8)
    for x in (-1.15, 1.15):
        tube(r, w, [(x, -.55, 0), (x, -.55, 2.15)], .05)
        tube(r, w, [(x, .6, 0), (x, .6, 2.6)], .05)
    box(r, w, (0, 0, .42), (2.4, 1.2, .8), .04)
    for x in (-.9, -.45, 0, .45, .9):
        box(r, w, (x, -.62, .42), (.4, .05, .7), .03)
    box(r, w, (0, 0, .86), (2.6, 1.4, .08), .03)
    aw = empty("awn", r, (0, -.1, 2.42), (math.radians(20), 0, 0))
    sm = mat("aw" + col, "#fff6e6", rough=.75, kind="stripes", color2=col, scale=1.55)
    box(aw, sm, (0, 0, 0), (2.9, 1.9, .06), .02, ol=.01)
    for k in range(9):
        c = mat("awc" + (col if k % 2 == 0 else "w"), col if k % 2 == 0 else "#fff6e6", rough=.75)
        ball(aw, c, (-1.29 + .3225 * k, -.95, -.05), (.16, .025, .15), ol=.008, seg=16)
    sg = box(r, mat("sign", "#fff3cf", rough=.6), (0, -.5, 3.02), (1.7, .08, .5), .05, ol=.012)
    text(r, mat("aw_t" + col, col, rough=.5), name, (0, -.56, 3.0), .42)
    r_g = empty("goods", r)
    items = []
    for k, x in enumerate((-.82, 0, .82)):
        c, f = crate(r_g, [fr, "#ffd93b", "#7ac943"][k % 3], (x, -.15, .9), (math.radians(14), 0, 0), .95, seed=i * 7 + k)
        items.append(f)
    for x in (-1.0, 1.0):
        q = sack(r_g, (x * 1.0, -1.0, 0), (0, 0, x))
        items.append(q)
    return r, items


def lamp(loc, s=1):
    r = empty("lamp", None, loc)
    m = mat("lampm", "#2f6b5e", rough=.4)
    lathe(r, m, [(.16, 0), (.16, .15), (.08, .25), (.055, .5), (.05, 3.4)], ol=.01)
    tube(r, m, arc((0, 0, 3.4), (s * .7, 0, 3.75), (0, 0, .35)), .045, .01)
    lathe(r, m, [(.05, .14), (.22, 0), (.2, -.03)], (s * .72, 0, 3.6), ol=.01)
    ball(r, mat("bulb", "#fff1b0", emit=1.2), (s * .72, 0, 3.55), .13)
    return r


def ruko(loc, w, h, col, seed=0):
    """Bangunan ruko. Origin di dasar supaya bisa di-scale Z saat muncul."""
    r = empty("ruko", None, loc)
    rnd = random.Random(seed)
    m = mat("wall" + col, col, rough=.8, kind="plaster", color2=col, scale=.5)
    tr = mat("trim", "#fff4df", rough=.7)
    gl = mat("glass", "#5fb7dd", rough=.12, coat=.6)
    roof = mat("roof", "#c84a32", rough=.7)
    box(r, m, (0, 0, h / 2), (w, 3, h), .06)
    box(r, tr, (0, -.05, h), (w + .25, 3.2, .22), .05)
    if seed % 2:
        prism(r, roof, [(-1.7, 0), (1.7, 0), (0, 1.1)], w + .4, .05, (0, 0, h + .1))
    else:
        box(r, tr, (0, 0, h + .3), (w * .6, 1.2, .5), .05)
        cyl(r, mat("tank", "#ff7f27", rough=.4), (w * .1, 0, h + 1), .45, .9)
    n = max(2, int(w / 1.3))
    z = 1.9
    while z < h - .7:
        for i in range(n):
            x = (i - (n - 1) / 2) * w / n
            box(r, tr, (x, -1.5, z + .3), (.86, .14, 1.12), .04)
            box(r, gl, (x, -1.55, z + .3), (.66, .12, .92), .03)
            box(r, tr, (x, -1.6, z + .3), (.05, .1, .92), .01)
            if rnd.random() < .5:
                box(r, mat("awc" + rnd.choice(["#ff4d4d", "#18a558", "#2f7bff"]), "#ff4d4d"), (x, -1.75, z + .95), (.95, .5, .06), .02, (math.radians(25), 0, 0))
        z += 1.7
    return r


def tree(loc, s=1, seed=0):
    r = empty("tree", None, loc, scale=(s,) * 3)
    rnd = random.Random(seed)
    lathe(r, mat("bark", "#8a5a35", rough=.8), [(.2, 0), (.13, .3), (.1, 1.6)])
    g = [mat("leaf1", "#4fb83a", rough=.75), mat("leaf2", "#74d14c", rough=.75)]
    for i in range(9):
        a = i * 2.4
        q = .45 + .25 * rnd.random()
        ball(r, g[i % 2], (.55 * math.cos(a) * (i > 0), .5 * math.sin(a) * (i > 0), 1.9 + .13 * i), q, seg=18)
    return r


class Truck:
    """Pikap putih bergaya kartun, proporsi Gran Max. Depan mobil = -Y."""

    def __init__(self):
        r = self.root = empty("truck")
        b = self.body = empty("tb", r)
        wht = mat("tpaint", "#f7f9fc", rough=.22, coat=.8)
        blk = mat("tblk", "#23262d", rough=.6)
        gls = mat("tglass", "#223a52", rough=.08, coat=1)
        chr_ = mat("chrome", "#cfd6de", rough=.18, metal=.9)
        red = mat("tred", "#e02020", rough=.25, coat=.6)
        lens = mat("lens", "#f4fbff", rough=.1, coat=1, emit=.35)
        amb = mat("amber", "#ff9b1f", rough=.2, coat=.6)
        W = 1.66
        # kabin (profil samping y,z)
        prism(b, wht, [(-1.98, .42), (-2.02, .9), (-1.9, 1.08), (-1.3, 1.86), (-1.12, 1.93), (-.25, 1.93), (-.17, 1.85), (-.17, .42)], W, .07)
        # kaca depan
        n = math.atan2(1.86 - 1.08, 1.9 - 1.3)
        box(b, gls, (0, -1.625, 1.485), (1.4, .8, .04), .015, (n, 0, 0))
        for s in (-1, 1):
            tube(b, blk, [(s * .1 - .3, -1.86, 1.2), (s * .1 + .22, -1.72, 1.4)], .012)
            # kaca samping + pintu
            prism(b, gls, [(-1.6, 1.14), (-1.17, 1.74), (-.4, 1.74), (-.4, 1.14)], .05, .012, (s * .82, 0, 0))
            box(b, blk, (s * .832, -.32, 1.13), (.012, .018, 1.3), 0)
            box(b, blk, (s * .832, -1.3, .8), (.012, .018, .55), 0)
            box(b, blk, (s * .845, -.5, .98), (.04, .17, .045), .015)
            box(b, blk, (s * .98, -1.6, 1.3), (.13, .1, .24), .04, ol=.006)
            tube(b, blk, [(s * .82, -1.52, 1.2), (s * .95, -1.58, 1.25)], .02)
            # lampu
            ball(b, blk, (s * .6, -1.955, .88), (.2, .07, .125), (0, s * .15, s * .12))
            ball(b, lens, (s * .6, -1.975, .88), (.175, .075, .105), (0, s * .15, s * .12))
            ball(b, amb, (s * .755, -1.93, .87), (.05, .07, .08))
            ball(b, lens, (s * .6, -2.05, .5), (.07, .03, .05))
        box(b, blk, (0, -2.0, .87), (.72, .08, .15), .03)
        box(b, chr_, (0, -2.045, .87), (.66, .03, .03), .01)
        box(b, wht, (0, -2.03, .52), (W + .04, .16, .28), .06)
        box(b, blk, (0, -2.09, .47), (.95, .08, .13), .03)
        box(b, mat("plate", "#fafafa", rough=.5), (0, -2.135, .62), (.46, .02, .14), .01)
        text(b, mat("black", "#17121a"), "KT 6949 DIO", (0, -2.15, .62), .092, ext=.003)
        # bak
        box(b, blk, (0, .95, .52), (1.2, 2.3, .16), .03)
        box(b, wht, (0, .97, .74), (1.72, 2.26, .08), .02)
        for s in (-1, 1):
            box(b, wht, (s * .85, .97, .95), (.05, 2.26, .4), .015, ol=.006)
            for y in (.1, .5, .97, 1.44, 1.85):
                box(b, wht, (s * .885, y, .95), (.03, .06, .36), .01)
            box(b, blk, (s * .89, .97, .75), (.02, 2.2, .025), 0)
            text(b, red, "GRAN MAX", (s * .905, .97, .955), .27, (math.pi / 2, 0, s * math.pi / 2), .006)
            box(b, red, (s * .72, 2.13, .62), (.16, .04, .12), .02)
        box(b, wht, (0, -.13, 1.02), (1.72, .05, .54), .015)
        for x in (-.55, 0, .55):
            tube(b, blk, [(x, -.1, 1.2), (x, -.1, 1.72)], .02)
        tube(b, blk, [(-.78, -.1, 1.0), (-.78, -.1, 1.72), (.78, -.1, 1.72), (.78, -.1, 1.0)], .028)
        box(b, wht, (0, 2.1, .95), (1.72, .05, .4), .015, ol=.006)
        text(b, red, "GRAN MAX", (0, 2.13, .95), .26, (math.pi / 2, 0, math.pi), .006)
        for o in list(b.children):
            pass
        self.wheels = []
        for y in (-1.22, 1.25):
            for s in (-1, 1):
                w = empty("wh", r, (s * .72, y, .31))
                box(b, blk, (s * .74, y, .56), (.24, .78, .14), .06)
                lathe(w, mat("tire", "#1c1c20", rough=.85), [(.2, -.1), (.29, -.1), (.31, -.07), (.31, .07), (.29, .1), (.2, .1)], (0, 0, 0), (0, math.pi / 2, 0))
                lathe(w, chr_, [(.0, -.105), (.13, -.108), (.2, -.09), (.2, .09), (.13, .108), (0, .105)], (0, 0, 0), (0, math.pi / 2, 0))
                for k in range(5):
                    a = k * 2 * math.pi / 5
                    ball(w, blk, (s * .108, .125 * math.cos(a), .125 * math.sin(a)), (.012, .035, .035), seg=12)
                self.wheels.append(w)

    def pose(self, x=0, y=0, z=0, yaw=0, sq=1, roll=0, pitch=0, dist=0, on=True):
        self.root.location = (x, y, z)
        self.root.rotation_euler = (0, 0, yaw)
        self.body.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        self.body.rotation_euler = (pitch, roll, 0)
        for w in self.wheels:
            w.rotation_euler = (dist / .31, 0, 0)
