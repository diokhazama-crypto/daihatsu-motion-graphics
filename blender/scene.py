"""Scene Blender: mobil putih tembus pandang + suspensi (shock, link stabilizer, ball joint).
Dipanggil dari render.py. Satuan meter, mobil menghadap +X, kamera dominan di sisi -Y."""
import bpy, math, random
from mathutils import Vector

FPS = 30
DUR = 50.0
random.seed(4)

def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, col, rough=0.5, metal=0.0, emit=None, es=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = es
    return m

def ghost_mat(name, col):
    """Material body: mix transparan <-> cat putih, fac dianimasi (xray)."""
    m = bpy.data.materials.new(name)
    try: m.use_nodes = True
    except Exception: pass
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    gl = nt.nodes.new("ShaderNodeBsdfGlass")
    gl.inputs["Color"].default_value = (0.85, 0.92, 1, 1)
    gl.inputs["Roughness"].default_value = 0.08
    gl.inputs["IOR"].default_value = 1.05
    mix0 = nt.nodes.new("ShaderNodeMixShader")  # transparan + kaca tipis
    mix0.inputs[0].default_value = 0.35
    nt.links.new(tr.outputs[0], mix0.inputs[1]); nt.links.new(gl.outputs[0], mix0.inputs[2])
    pb = nt.nodes.new("ShaderNodeBsdfPrincipled")
    pb.inputs["Base Color"].default_value = (*col, 1)
    pb.inputs["Roughness"].default_value = 0.28
    pb.inputs["Coat Weight"].default_value = 0.6
    fac = nt.nodes.new("ShaderNodeValue"); fac.name = "XRAY"; fac.outputs[0].default_value = 0.0
    nt.links.new(fac.outputs[0], mix.inputs[0])
    nt.links.new(mix0.outputs[0], mix.inputs[1]); nt.links.new(pb.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    try: m.surface_render_method = "BLENDED"      # EEVEE 4.2+
    except Exception:
        try: m.blend_method = "BLEND"
        except Exception: pass
    return m

def link(o, parent=None, m=None):
    if m is not None:
        o.data.materials.clear(); o.data.materials.append(m)
    if parent is not None: o.parent = parent
    return o

def box(name, loc, size, m, parent=None, bevel=0.0, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        md = o.modifiers.new("bv", "BEVEL"); md.width = bevel; md.segments = 4
    bpy.ops.object.shade_smooth()
    return link(o, parent, m)

def cyl(name, loc, r, h, m, parent=None, rot=(0,0,0), verts=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    if verts > 8: bpy.ops.object.shade_smooth()
    return link(o, parent, m)

def sph(name, loc, r, m, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    return link(o, parent, m)

def empty(name, loc=(0,0,0), parent=None):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o)
    o.location = loc; o.parent = parent; return o

def curve(name, pts, r, m, parent=None, cyclic=False):
    cd = bpy.data.curves.new(name, "CURVE"); cd.dimensions = "3D"
    cd.bevel_depth = r; cd.bevel_resolution = 4
    sp = cd.splines.new("POLY"); sp.points.add(len(pts)-1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new(name, cd); bpy.context.collection.objects.link(o)
    o.data.materials.append(m); o.parent = parent
    return o

def stretch_cyl(name, r, m):
    """silinder panjang 1 sepanjang +Y dari origin: dipakai dgn STRETCH_TO."""
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1, vertices=16)
    o = bpy.context.object; o.name = name
    for v in o.data.vertices: v.co = (v.co.x, v.co.z + 0.5, 0)  # z->y
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    return o

def bool_diff(o, cutter):
    md = o.modifiers.new("b", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = cutter
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier="b")
    bpy.data.objects.remove(cutter)

# ---------- fungsi animasi gerak ----------
BUMP = (2.0, 2.5, 0.09)  # x0, x1, tinggi
def rise(x):
    x0, x1, h = BUMP; ramp = 0.14
    if x < x0-0.3 or x > x1+0.3: return 0.0
    # tinggi permukaan (trapesium) lalu dihaluskan oleh jari-jari roda
    def surf(v):
        if v < x0 or v > x1: return 0.0
        return h * min(1, (v-x0)/ramp, (x1-v)/ramp)
    return max(surf(x+dx*0.33) for dx in (-0.8,-0.4,0,0.4,0.8))

def car_d(t):
    u = min(1.0, t/3.2); return 1.7*(1-(1-u)**2)

def bounce(t, t0, amp, freq=2.2, decay=3.2):
    if t < t0: return 0.0
    s = t - t0
    return amp*math.exp(-decay*s)*math.cos(2*math.pi*freq*s)

def body_z(t):
    z = 0.0
    # shock = peredam mantul: ayunan kecil di 7.6-10 (shot shock)
    z += bounce(t, 7.7, 0.030) + bounce(t, 8.9, 0.025, decay=5)
    z += bounce(t, 3.2, 0.02)
    # tangan menekan kap (27.9-29.3) lalu lepas
    if 27.9 <= t < 29.0:
        u = (t-27.9)/1.1; z += -0.05*math.sin(min(1, u*1.3)*math.pi/2)
    elif t >= 29.0:
        z += -0.05*math.exp(-(t-29.0)*6.0)
    # demo shock rusak: ditekan lagi, lalu mantul berkali-kali
    if 32.6 <= t < 33.3:
        z += -0.05*math.sin(min(1, (t-32.6)/0.7)*math.pi/2)
    elif t >= 33.3:
        z += bounce(t, 33.3, -0.05, freq=1.7, decay=0.8)
    # kalau shock bagus: balik cepat tanpa mantul
    return z

def smooth(a, b, u): u = max(0, min(1, u)); u = u*u*(3-2*u); return a + (b-a)*u

# ---------- bangun adegan ----------
def build():
    clean()
    sc = bpy.context.scene
    M = dict(
        paint=ghost_mat("paint", (0.93, 0.89, 0.80)),
        paint_solid=mat("paint_solid", (0.93, 0.89, 0.80), 0.28, coat=0.6),
        glass=mat("glass", (0.30, 0.38, 0.44), 0.05, 0.0, coat=1.0),
        rubber=mat("rubber", (0.03, 0.03, 0.03), 0.8),
        dark=mat("dark", (0.07, 0.065, 0.06), 0.55, 0.3),
        steel=mat("steel", (0.45, 0.43, 0.40), 0.35, 1.0),
        chrome=mat("chrome", (0.92, 0.92, 0.92), 0.06, 1.0),
        alloy=mat("alloy", (0.62, 0.62, 0.62), 0.25, 1.0),
        bronze=mat("bronze", (0.78, 0.62, 0.40), 0.35, 0.9),
        brown=mat("brown", (0.20, 0.13, 0.09), 0.5, 0.4),
        orange=mat("orange", (0.95, 0.45, 0.06), 0.45),
        red=mat("red", (0.8, 0.05, 0.04), 0.4),
        lamp=mat("lamp", (1, 0.9, 0.7), 0.2, emit=(1, 0.8, 0.5), es=4),
        skin=mat("skin", (0.80, 0.53, 0.40), 0.55),
        sleeve=mat("sleeve", (0.35, 0.40, 0.55), 0.8),
        spring=mat("spring", (0.10, 0.10, 0.10), 0.4, 0.8),
        stud=mat("stud", (0.72, 0.60, 0.42), 0.3, 1.0),
        cup=mat("cup", (0.95, 0.93, 0.88), 0.45),
        inner=mat("inner", (0.95, 0.50, 0.08), 0.5),
    )
    # ---------- dunia & cahaya ----------
    w = bpy.data.worlds.new("w"); sc.world = w
    try: w.use_nodes = True
    except Exception: pass
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.95, 0.80, 0.62, 1); bg.inputs[1].default_value = 0.45
    sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 3.0; sun.color = (1, 0.78, 0.55); sun.angle = 0.08
    so = bpy.data.objects.new("sun", sun); bpy.context.collection.objects.link(so)
    so.rotation_euler = (math.radians(58), math.radians(8), math.radians(-35))
    for nm, loc, en, col in (("fillA", (7, -5, 4), 600, (1, 0.9, 0.8)), ("fillB", (0, 5, 5), 350, (0.9, 0.95, 1))):
        l = bpy.data.lights.new(nm, "AREA"); l.energy = en; l.size = 4; l.color = col
        lo = bpy.data.objects.new(nm, l); lo.location = loc; bpy.context.collection.objects.link(lo)
        lo.rotation_euler = (math.radians(60), 0, math.radians(-40 if loc[1] < 0 else 180))
    # lampu khusus ball joint
    l = bpy.data.lights.new("bjl", "AREA"); l.energy = 500; l.size = 3; l.color = (1, 0.92, 0.8)
    lo = bpy.data.objects.new("bjl", l); lo.location = (32, -4, 4); bpy.context.collection.objects.link(lo)
    lo.rotation_euler = (math.radians(65), 0, math.radians(35))

    # ---------- jalan, polisi tidur, bangunan ----------
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 0, 0)); g = bpy.context.object; g.name = "road"
    gm = bpy.data.materials.new("road"); 
    try: gm.use_nodes = True
    except Exception: pass
    nt = gm.node_tree; b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexNoise"); tx.inputs["Scale"].default_value = 45; tx.inputs["Detail"].default_value = 10
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.30, 0.26, 0.21, 1); cr.color_ramp.elements[1].color = (0.55, 0.47, 0.37, 1)
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 0.12, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], tx.inputs[0])
    nt.links.new(tx.outputs["Fac"], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.4
    nt.links.new(tx.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.75
    g.data.materials.append(gm)
    x0, x1, h = BUMP
    for i in range(9):  # polisi tidur: segmen oranye/hitam bergantian sepanjang Y
        y0 = -5.4 + i*1.2
        m_ = M["orange"] if i % 2 == 0 else M["dark"]
        bx = box(f"bump{i}", ((x0+x1)/2, y0+0.6, h/2), (x1-x0, 1.2, h), m_, bevel=0.03)
        if i % 2 == 0:
            for k in range(2):
                cyl(f"bolt{i}{k}", ((x0+x1)/2+(-0.12 if k == 0 else 0.12), y0+0.6, h+0.002), 0.025, 0.01, M["dark"], verts=12)
    pal = [(0.82, 0.62, 0.45), (0.55, 0.62, 0.58), (0.70, 0.45, 0.35), (0.85, 0.78, 0.65)]
    for i in range(16):
        a = math.radians(i*22.5 + 3); R = 15 + (i % 3)*2
        px, py = 3 + R*math.cos(a), R*math.sin(a)
        hh = random.uniform(5, 9)
        bm = mat(f"bd{i}", pal[i % 4], 0.8)
        bld = box(f"bd{i}", (px, py, hh/2), (4.2, 4.2, hh), bm, rot=(0, 0, a))
        for k in range(6):  # jendela hangat
            wz = 1.3 + (k % 3)*1.7
            ox = (k//3 - 0.5)*2.0
            wx = px - 2.12*math.cos(a) - ox*math.sin(a)
            wy = py - 2.12*math.sin(a) + ox*math.cos(a)
            box(f"win{i}{k}", (wx, wy, wz), (0.05, 0.9, 1.0), M["lamp"], rot=(0, 0, a))
    # tiang lampu
    cyl("pole", (6, 6, 2.4), 0.07, 4.8, M["dark"]); sph("lampb", (6, 6, 4.9), 0.22, M["lamp"])

    # ---------- mobil ----------
    car = empty("Car")
    body = empty("Body", parent=car)          # semua yang ikut bodi (naik-turun)
    wheelF = {s: empty(f"WF{s}", (1.3, 0.83*s, 0.33), car) for s in (-1, 1)}
    wheelR = {s: empty(f"WR{s}", (-1.2, 0.83*s, 0.33), car) for s in (-1, 1)}
    # cangkang
    box("shell_front", (1.15, 0, 0.60), (1.9, 1.70, 0.58), M["paint"], body, bevel=0.14)
    box("shell_rear", (-1.0, 0, 0.62), (2.3, 1.70, 0.62), M["paint_solid"], body, bevel=0.14)
    box("cabin_glass", (-0.35, 0, 1.13), (1.7, 1.50, 0.50), M["glass"], body, bevel=0.14)
    box("roof", (-0.4, 0, 1.40), (1.75, 1.54, 0.05), M["paint_solid"], body, bevel=0.02)
    for sx in (0.5, -1.25):
        for sy in (-1, 1):
            box("pillar", (sx, 0.76*sy, 1.13), (0.07, 0.05, 0.5), M["paint_solid"], body)
    for sy in (-1, 1):
        box("mirror", (0.6, 0.95*sy, 1.05), (0.1, 0.22, 0.12), M["orange"], body, bevel=0.03)
        box("hl", (2.05, 0.6*sy, 0.72), (0.1, 0.35, 0.12), M["lamp"], body, bevel=0.03)
        box("tl", (-2.13, 0.65*sy, 0.72), (0.05, 0.3, 0.1), M["red"], body, bevel=0.02)
    box("grille", (2.08, 0, 0.55), (0.06, 0.75, 0.2), M["dark"], body)
    box("bumper_f", (2.1, 0, 0.42), (0.14, 1.64, 0.14), M["paint_solid"], body, bevel=0.05)
    # mesin & ruang mesin
    box("engine", (0.95, 0.0, 0.52), (0.7, 0.55, 0.38), M["dark"], body, bevel=0.03)
    box("intake", (0.95, 0.0, 0.76), (0.6, 0.3, 0.1), M["steel"], body, bevel=0.02)
    box("battery", (1.45, -0.42, 0.74), (0.3, 0.2, 0.2), M["dark"], body, bevel=0.015)
    cyl("term", (1.45, -0.46, 0.86), 0.02, 0.04, M["red"], body)
    box("rad", (1.88, 0, 0.55), (0.08, 0.85, 0.5), M["steel"], body)
    for i in range(14):
        box(f"fin{i}", (1.93, 0, 0.32 + i*0.036), (0.04, 0.86, 0.012), M["dark"], body)
    box("xmember", (1.05, 0, 0.27), (0.1, 1.6, 0.07), M["brown"], body)
    box("xmember2", (1.45, 0, 0.27), (0.08, 1.4, 0.06), M["brown"], body)
    cyl("pipe", (1.35, 0.35, 0.7), 0.03, 0.9, M["steel"], body, rot=(math.radians(90), 0, math.radians(20)))
    # ----- roda -----
    def wheel(par, s):
        cyl("tire", (0, 0, 0), 0.33, 0.24, M["rubber"], par, rot=(math.radians(90), 0, 0), verts=48)
        cyl("rim", (0, 0.0, 0), 0.22, 0.26, M["alloy"], par, rot=(math.radians(90), 0, 0), verts=48)
        cyl("hub", (0, 0.02*s, 0), 0.06, 0.28, M["dark"], par, rot=(math.radians(90), 0, 0), verts=24)
        for k in range(10):
            a = k*math.tau/10
            sp = box("spoke", (0.12*math.cos(a), 0.135*s, 0.12*math.sin(a)), (0.045, 0.02, 0.16), M["alloy"], par,
                     rot=(0, -a + math.radians(90), 0))
    spin = {}
    for d_, ws in ((wheelF, "F"), (wheelR, "R")):
        for s, par in d_.items():
            sp_ = empty(f"spin{ws}{s}", parent=par); spin[(ws, s)] = sp_
            wheel(sp_, s)
    # ----- suspensi depan -----
    sus = {}
    for s in (-1, 1):
        n = "L" if s < 0 else "R"
        wf = wheelF[s]
        top = empty(f"top{n}", (1.35, 0.7*s, 0.93), body)         # dudukan atas (ikut bodi)
        bot = empty(f"bot{n}", (1.35, 0.7*s, 0.45), wf)           # dudukan bawah pegas (ikut roda)
        bot.parent = car; bot.location = (1.35, 0.7*s, 0.45)
        spr_pts = [(0.075*math.cos(t_), 0.075*math.sin(t_), t_/(2*math.pi*7)) for t_ in
                   [i*(2*math.pi*7)/140 for i in range(141)]]
        spr = curve(f"spring{n}", spr_pts, 0.011, M["spring"], car); spr.location = bot.location
        tube = cyl(f"tube{n}", (1.35, 0.7*s, 0.62), 0.04, 0.34, M["dark"], car)
        rod = cyl(f"rod{n}", (1.35, 0.7*s, 0.85), 0.014, 0.24, M["chrome"], body)
        for i in range(7):   # soft boot bergelombang
            cyl(f"boot{n}{i}", (1.35, 0.7*s, 0.99 - i*0.022), 0.034 if i % 2 else 0.04, 0.012, M["dark"], body, verts=24)
        cyl(f"seat{n}", (1.35, 0.7*s, 0.45), 0.095, 0.015, M["dark"], car)
        cyl(f"mnt{n}", (1.35, 0.7*s, 0.94), 0.07, 0.03, M["steel"], body)
        # braket + baut hex pada tabung (tempat link)
        br = box(f"bracket{n}", (1.34, 0.7*s + 0.06*s, 0.55), (0.06, 0.04, 0.2), M["dark"], car)
        for z in (0.50, 0.60):
            cyl(f"hex{n}{z}", (1.34, 0.7*s + 0.085*s, z), 0.022, 0.015, M["steel"], car, rot=(math.radians(90), 0, 0), verts=6)
        # lengan bawah + naplo
        arm = box(f"arm{n}", (1.3, 0.55*s, 0.30), (0.1, 0.45, 0.04), M["brown"], car)
        knuckle = box(f"knk{n}", (1.35, 0.7*s, 0.36), (0.1, 0.07, 0.22), M["dark"], car)
        # link: ujung bawah ke batang (tetap ikut bodi), ujung atas ke braket (ikut roda)
        lt = empty(f"linktop{n}", (1.31, 0.72*s, 0.62), car)
        lb = empty(f"linkbot{n}", (1.05, 0.58*s, 0.29), body)
        lk = stretch_cyl(f"link{n}", 0.011, M["bronze"]); lk.parent = lb
        c = lk.constraints.new("STRETCH_TO"); c.target = lt; c.rest_length = 1.0; c.volume = "NO_VOLUME"
        b1 = sph(f"ball1{n}", (0, 0, 0), 0.026, M["bronze"], lb); b2 = sph(f"ball2{n}", (0, 0, 0), 0.026, M["bronze"], lt)
        sus[s] = dict(top=top, bot=bot, spr=spr, tube=tube, lt=lt, br=br, arm=arm, knk=knuckle)
        sus[s]["extra"] = [o for o in bpy.data.objects if o.name.startswith((f"hex{n}", f"seat{n}"))]
    # batang stabilizer (bar)
    bar = curve("bar", [(1.05, -0.62, 0.29), (1.05, -0.55, 0.28), (1.05, 0.55, 0.28), (1.05, 0.62, 0.29)], 0.017, M["dark"], body)
    # ---- ball joint besar di (30,0,0) ----
    bj = empty("BJ", (0, 0, 0))   # dibangun di origin (boolean), lalu dipindah
    socket = box("socket", (0, 0, 0), (1.05, 1.05, 0.8), M["cup"], bj, bevel=0.04)
    sc_ = sph("cav", (0, 0, 0.06), 0.40, M["inner"])
    bool_diff(socket, sc_)
    cut = box("cut", (0, -0.6, 0), (3, 1.2, 3), M["cup"]); bool_diff(socket, cut)
    # cangkir dalam (oranye) berbentuk setengah bola tipis
    sh = sph("shellin", (0, 0, 0.06), 0.395, M["inner"], bj)
    cutter = sph("cutter", (0, 0, 0.06), 0.36, M["inner"]); bool_diff(sh, cutter)
    cut2 = box("cut2", (0, -0.6, 0), (3, 1.2, 3), M["cup"]); bool_diff(sh, cut2)
    cut3 = box("cut3", (0, 0, 0.6), (3, 3, 1), M["cup"]); bool_diff(sh, cut3)
    ballg = empty("ballg", (0, 0, 0.06), bj)
    ball = sph("ball", (0, 0, 0), 0.33, M["chrome"], ballg)
    cyl("neck", (0, 0, 0.45), 0.07, 0.35, M["stud"], ballg)
    cyl("stud", (0, 0, 1.05), 0.14, 0.9, M["stud"], ballg)
    for i in range(14):
        cyl(f"thr{i}", (0, 0, 0.67 + i*0.055), 0.155, 0.02, M["stud"], ballg)
    cyl("nut", (0, 0, 0.56), 0.27, 0.16, M["stud"], ballg, verts=6)
    cyl("washer", (0, 0, 0.47), 0.31, 0.03, M["steel"], ballg)
    for i in range(5):  # boot karet bergelombang
        cyl(f"pleat{i}", (0, 0, 0.30 + i*0.03), 0.30 - i*0.025 + (0.02 if i % 2 else 0), 0.03, M["rubber"], ballg, verts=40)
    # lengan pegangan socket
    box("arm_bj", (0.9, 0, -0.05), (1.2, 0.4, 0.25), M["cup"], bj, bevel=0.02)
    box("arm_bj2", (0, 0, -0.55), (1.6, 1.0, 0.2), M["dark"], bj)
    bj.location = (30, 0, 1.0)
    # ---- tangan ----
    hand = empty("Hand")
    hand.rotation_euler = (0, math.radians(25), math.radians(200))
    box("palm", (0, 0, 0), (0.16, 0.16, 0.035), M["skin"], hand, bevel=0.015)
    for k in range(4):
        box(f"f{k}", (0.14, -0.06 + k*0.04, 0.0), (0.12, 0.034, 0.028), M["skin"], hand, bevel=0.012)
    box("thumb", (0.06, 0.1, 0.0), (0.09, 0.035, 0.03), M["skin"], hand, bevel=0.012, rot=(0, 0, math.radians(35)))
    cyl("arm", (-0.45, 0, 0.0), 0.055, 0.7, M["skin"], hand, rot=(0, math.radians(90), 0), verts=20)
    cyl("slv", (-0.95, 0, 0.0), 0.075, 0.6, M["sleeve"], hand, rot=(0, math.radians(90), 0), verts=20)
    return dict(M=M, car=car, body=body, wheelF=wheelF, wheelR=wheelR, spin=spin, sus=sus,
                bj=bj, ballg=ballg, ball=ball, hand=hand)

# ---------- animasi ----------
HAND_PARK = (0, 0, 50)

def xray_at(t):
    """0 = bodi tembus pandang (X-ray), 1 = cat putih biasa."""
    return 1.0 if 25.0 <= t < 35.0 else 0.0

def ball_state(t):
    """(offset x, offset z, skala bola) ball joint: rapat -> aus/celah -> naik-turun."""
    worn = smooth(0, 1, (t-20.0)/0.9)
    scale = 1.08 - 0.12*worn
    x = z = 0.0
    if 20.0 <= t < 22.5:
        x = 0.035*worn*math.sin((t-20.0)*14)          # goyang di celah
    elif t >= 22.5:
        z = 0.05*math.sin((t-22.5)*6.5)
        x = 0.03*math.sin((t-22.5)*13)
    return x, z, scale

HIDE_NEAR_WHEEL = [(12.5, 17.5), (35.0, 45.0)]   # roda depan dekat kamera dicopot saat close-up link

def animate(S):
    try: bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    except Exception: pass
    car, body, hand, bg = S["car"], S["body"], S["hand"], S["ballg"]
    xray = S["M"]["paint"].node_tree.nodes["XRAY"].outputs[0]
    n = int(DUR*FPS)
    for fi in range(n + 1):
        t = fi/FPS; f = fi + 1
        d = car_d(t)
        car.location = (d, 0, 0); car.keyframe_insert("location", frame=f)
        wfz = rise(1.3 + d); wrz = rise(-1.2 + d)
        bz = body_z(t) + 0.4*wfz + 0.1*wrz
        body.location = (0, 0, bz); body.keyframe_insert("location", frame=f)
        body.rotation_euler = (0, -(wfz - wrz)*0.22, 0); body.keyframe_insert("rotation_euler", frame=f)
        for s, w in S["wheelF"].items():
            w.location = (1.3, 0.83*s, 0.33 + wfz); w.keyframe_insert("location", frame=f)
        for s, w in S["wheelR"].items():
            w.location = (-1.2, 0.83*s, 0.33 + wrz); w.keyframe_insert("location", frame=f)
        for sp in S["spin"].values():
            sp.rotation_euler = (0, d/0.33, 0); sp.keyframe_insert("rotation_euler", frame=f)
        for s, su in S["sus"].items():
            L = (0.93 + bz) - (0.45 + wfz)          # pegas mengikuti jarak bodi-roda
            su["spr"].location = (1.35, 0.7*s, 0.45 + wfz); su["spr"].keyframe_insert("location", frame=f)
            su["spr"].scale = (1, 1, L); su["spr"].keyframe_insert("scale", frame=f)
            for k_, base in (("tube", 0.62), ("br", 0.55), ("knk", 0.36), ("lt", 0.62)):
                o = su[k_]; o.location = (o.location.x, o.location.y, base + wfz); o.keyframe_insert("location", frame=f)
            for o in su["extra"]:
                if o.name.startswith("hex"):
                    z0 = o.get("z0", o.location.z); o["z0"] = z0
                    o.location = (o.location.x, o.location.y, z0 + wfz); o.keyframe_insert("location", frame=f)
            o = su["arm"]; o.location = (o.location.x, o.location.y, 0.30 + wfz*0.6); o.keyframe_insert("location", frame=f)
        xray.default_value = xray_at(t); xray.keyframe_insert("default_value", frame=f)
        # tangan menekan kap mesin (26.6 - 30 dtk)
        top = 0.915 + bz
        if 26.6 <= t < 30.0:
            if t < 27.0: hz = top + 0.6
            elif t < 27.9: hz = smooth(top + 0.6, top, (t-27.0)/0.9)
            elif t < 29.0: hz = top
            else: hz = smooth(top, top + 0.6, (t-29.0)/0.8)
            hand.location = (1.4 + d, 0.1, hz)
        else:
            hand.location = HAND_PARK
        hand.keyframe_insert("location", frame=f)
        x, z, sc_ = ball_state(t)
        bg.location = (x, 0, 0.06 + z); bg.keyframe_insert("location", frame=f)
        bg.rotation_euler = (0, 0.10*math.sin(t*2.5) if 17.5 <= t < 20 else 0, 0); bg.keyframe_insert("rotation_euler", frame=f)
        S["ball"].scale = (sc_, sc_, sc_); S["ball"].keyframe_insert("scale", frame=f)
    # sembunyikan roda depan kiri (sisi kamera) di shot close-up link
    near = [o for o in S["spin"][("F", -1)].children_recursive]
    prev = None
    for fi in range(n + 1):
        t = fi/FPS; hide = any(a <= t < b for a, b in HIDE_NEAR_WHEEL)
        if hide != prev:
            for o in near:
                o.hide_render = hide; o.keyframe_insert("hide_render", frame=fi + 1)
                o.hide_viewport = hide; o.keyframe_insert("hide_viewport", frame=fi + 1)
            prev = hide
