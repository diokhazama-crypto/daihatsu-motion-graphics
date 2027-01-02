"""Adegan POV: garasi -> naik Gran Max -> jalan pesisir. Semua gerak dihitung per frame."""
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))) if (os := __import__("os")) else 0
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
from car import *
from mathutils import noise, Quaternion
FPS, DUR = 24, 34.5; NF = int(FPS * DUR); rng = np.random.default_rng(7)
S = bpy.context.scene; ss = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - a) / max(1e-6, b - a))))
HX, HY = -2.3, -3.2                      # posisi parkir mobil utama
K = materials()

# ---------------------------------------------------------------- lintasan mobil
ds = .05; L0, RT = 14.2, 12.0
def kappa(s):
    e = 2.5; a = ss(L0, L0 + e, s) * (1 - ss(L0 + RT * math.pi / 2, L0 + RT * math.pi / 2 + e, s)) / RT; q = s - 42
    return a + (0 if q < 0 else .017 * math.sin(q / 21) * ss(0, 12, q))
path = [(HX, HY, math.pi / 2)]
for i in range(int(260 / ds)):
    x, y, h = path[-1]; h += kappa(i * ds) * ds; path.append((x + math.cos(h) * ds, y + math.sin(h) * ds, h))
path = np.array(path)
def at(s): return [np.interp(s / ds, np.arange(len(path)), path[:, k]) for k in range(3)]
T0 = 19.9
def speed(t):
    u = t - T0
    return 0 if u < 0 else min(1.75 * u, 6.6) + 1.72 * max(0, t - 26.3)
DIST = np.concatenate([[0], np.cumsum([speed(i / (FPS * 8)) / (FPS * 8) for i in range(int((DUR + 1) * FPS * 8))])])
dist = lambda t: float(np.interp(t * FPS * 8, np.arange(len(DIST)), DIST))

# ---------------------------------------------------------------- material dunia
HAZE = (1.0, .70, .42)
def haze(m, k=420., st=1.15):
    """kabut jarak murah: campur emisi hangat menurut jarak kamera"""
    nt = m.node_tree; o = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"][0]; src = o.inputs[0].links[0].from_socket
    c = nt.nodes.new("ShaderNodeCameraData"); e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*HAZE, 1); e.inputs[1].default_value = st
    d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = -k; ex = nt.nodes.new("ShaderNodeMath"); ex.operation = "EXPONENT"; sb = nt.nodes.new("ShaderNodeMath"); sb.operation = "SUBTRACT"; sb.inputs[0].default_value = 1
    lp = nt.nodes.new("ShaderNodeLightPath"); mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mx = nt.nodes.new("ShaderNodeMixShader"); L = nt.links
    L.new(c.outputs["View Distance"], d.inputs[0]); L.new(d.outputs[0], ex.inputs[0]); L.new(ex.outputs[0], sb.inputs[1]); L.new(sb.outputs[0], mu.inputs[0]); L.new(lp.outputs["Is Camera Ray"], mu.inputs[1]); L.new(mu.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0]); return m
def quad(name, pts, m, parent=None): return mesh(name, pts, [tuple(range(len(pts)))], m, parent, smooth=False)

# ---------------------------------------------------------------- aset Poly Haven
PROTO = bpy.data.collections.new("proto")
def asset(n, pick=None, join=True):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{ASSETS}/m/{n}/{n}.gltf"); new = [o for o in bpy.data.objects if o not in before]; out = []
    for o in new:
        if o.type == "MESH" and o.name != "Icosphere" and (pick is None or pick(o.name)):
            out.append((o.data, o.matrix_world.copy(), o.name))
    for o in new: bpy.data.objects.remove(o)
    return out
def put(proto, loc, rz=0., sc=1., rot=None, one=None):
    M = Matrix.Translation(loc) @ (rot.to_matrix().to_4x4() if rot else Matrix.Rotation(rz, 4, "Z")) @ Matrix.Scale(sc, 4)
    for me, mw, n in (proto if one is None else [proto[one]]):
        o = bpy.data.objects.new(n, me); link(o); o.matrix_world = M @ (mw if one is None else Matrix.Translation(-mw.translation) @ mw)

# ---------------------------------------------------------------- garasi
GX, GY, GH, OX, OH = 5.7, -12.2, 3.35, 4.9, 2.72
conc = texmat("conc", "concrete_wall_006", .33, tint=(2.3, 2.25, 2.15), bump=.5, sat=.45); floor = texmat("gfloor", "concrete_floor_worn_001", .25, rough_mul=.45, rough_add=.0, tint=(.80, .81, .83), bump=.12, sat=.15)
yard = texmat("yard", "concrete_floor_worn_001", .28, tint=(1.15, 1.1, 1.04), bump=.9, sat=.6, rough_add=.1)
prim_box("floor", (2 * GX, -GY, .1), (0, GY / 2, -.05), floor, bev=0)
for s in (-1, 1): prim_box("wall", (.25, -GY + .3, GH), (s * (GX + .125), GY / 2, GH / 2), conc, bev=0); prim_box("jamb", (GX - OX + .25, .30, GH + .9), (s * (GX + OX + .25) / 2, .15, (GH + .9) / 2), conc, bev=.008)
prim_box("back", (2 * GX + .5, .25, GH), (0, GY - .125, GH / 2), conc, bev=0); prim_box("ceil", (2 * GX + .5, -GY + .3, .2), (0, GY / 2, GH + .1), conc, bev=0)
prim_box("lintel", (2 * OX, .30, GH + .9 - OH), (0, .15, (GH + .9 + OH) / 2), conc, bev=.008)
for x in np.linspace(-GX, GX, 7)[1:-1]: prim_box("seam", (.012, .004, GH + .9 - OH), (x * 1.0, .3005, (GH + .9 + OH) / 2), K["rubber"], bev=0)
prim_box("beam", (2 * GX, .25, .28), (0, -6.2, GH - .14), conc, bev=.01); prim_box("edge", (2 * OX, .06, .05), (0, .315, OH + .02), K["steel"], bev=.006)
for s in (-1, 1): prim_box("track", (.06, 3.2, .07), (s * (OX - .05), -1.6, OH + .18), K["silver"], bev=.01); prim_box("track2", (.06, .07, OH), (s * (OX - .03), -.06, OH / 2), K["silver"], bev=.01)
# pintu kayu seksional
wood = texmat("doorwood", "wood_plank_wall", .8, tint=(1, .78, .58), bump=.8, sat=1.1); K["dpanel"] = mat("dpanel", (.55, .55, .53), .5); DOOR = []; NS = 5; SH = OH / NS
woods = [mat(f"slat{i}", c, .5, bump=.5, bscale=90, coat=.15, coat_rough=.3) for i, c in enumerate([(.20, .085, .036), (.25, .115, .05), (.16, .068, .030), (.29, .145, .068), (.22, .10, .04), (.13, .054, .025)])]
for i in range(NS):
    e = empty(f"sec{i}"); DOOR.append(e); prim_box("sb", (2 * OX - .02, .035, SH - .008), (0, -.022, 0), K["dpanel"], e, bev=.003)
    n = 68; w = (2 * OX - .04) / n
    for j in range(n): prim_box("slat", (w - .006, .020, SH - .014), (-OX + .02 + w * (j + .5), .008, 0), woods[int(rng.integers(6))], e, bev=.0025, seg=1)
    for z in (-SH / 2 + .05, SH / 2 - .05): prim_box("rib", (2 * OX - .05, .03, .05), (0, -.055, z), K["silver"], e, bev=.004)
prim_box("dh", (.16, .03, .03), (0, .04, -.05), K["steel"], DOOR[1], bev=.008); prim_box("dbot", (2 * OX - .02, .05, .04), (0, 0, -SH / 2 + .01), K["rubber"], DOOR[0], bev=.01)
def door_pose(t):
    lift = ss(.9, 4.2, t) * (OH + .05); R = .30
    for i, e in enumerate(DOOR):
        z = SH * (i + .5) + lift; zt = OH + .02
        if z < zt: p, a = (0, -.02, z), 0
        elif z < zt + R * math.pi / 2: a = (z - zt) / R; p = (0, -.02 - R * (1 - math.cos(a)), zt + R * math.sin(a))
        else: a = math.pi / 2; p = (0, -.02 - R - (z - zt - R * math.pi / 2), zt + R)
        e.location = p; e.rotation_euler = (a, 0, 0); e.keyframe_insert("location"); e.keyframe_insert("rotation_euler")
# lampu neon
tubem = mat("tube", (1, 1, 1), .4, emit=(1, .96, .88), es=120)
for y in (-2.2, -5.0, -8.0, -10.6):
    for x in (-3.5, 0, 3.5):
        prim_box("fix", (1.35, .16, .05), (x, y, GH - .05), K["white"], bev=.008); prim_box("tb", (1.25, .05, .03), (x, y, GH - .09), tubem, bev=.012)
# perabot
fluo = None; SHF, CH, TB, TY, BOX, CR, DP, EXT, CART, JC, HT, LD, PC, TBL, CLK, WL = [asset(n) for n in ("steel_frame_shelves_02", "metal_tool_chest", "metal_toolbox", "old_tyre", "cardboard_box_01", "wooden_crate_01", "drill_press_01", "korean_fire_extinguisher_01", "tool_cart", "metal_jerrycan", "hand_truck", "wooden_ladder", "plastic_crate_01", "wooden_table_02", "wall_clock", "industrial_wall_lamp")]
bx = GY + .38
for x in (-5.0, -4.38, 4.4, 5.0): put(SHF, (x, bx, 0))
for x in (-5.0, -4.38, 4.4, 5.0):
    for z in (.47, .96, 1.45): put([BOX, CR, TB, PC][int(rng.integers(4))], (x, bx, z), rng.uniform(-.2, .2), .8 if z else 1)
prim_box("bench", (3.6, .75, .07), (0, GY + .45, .90), wood, bev=.006); [prim_box("bleg", (.08, .6, .88), (x, GY + .45, .44), K["steel"], bev=.008) for x in (-1.7, -.6, .6, 1.7)]; prim_box("bsh", (3.5, .6, .04), (0, GY + .45, .30), wood, bev=.004)
put(CH, (-1.3, GY + .42, .935), 0, 1.1); put(DP, (1.35, GY + .45, .935), math.pi); put(TB, (.2, GY + .5, .935), .3); put(CR, (-.9, GY + .45, .32)); put(TB, (.6, GY + .45, .32)); put(JC, (1.2, GY + .45, .32), .4)
pegm = mat("peg", (.34, .24, .14), .8); prim_box("peg", (3.2, .03, 1.1), (0, GY + .03, 1.75), pegm, bev=.004)
for i in range(22):   # kunci-kunci di papan
    x = -1.45 + i * .138; h = .12 + .16 * abs(math.sin(i * 1.7)); z = 1.95 if i % 2 else 1.62; prim_box("wr", (.018, .008, h), (x, GY + .055, z), K["chrome"], bev=.003); lathe("wrh", [(.010, -.005), (.019, -.005), (.019, .005), (.010, .005), (.010, -.005)], K["chrome"], loc=(x, GY + .055, z + h / 2 + .012), rot=(math.pi / 2, 0, 0), seg=18)
for k, (x, y) in enumerate([(-5.25, -6.2), (5.25, -6.3)]):
    for i in range(4): put(TY, (x + .02 * math.sin(i * 3), y, .09 + i * .165), rot=Euler((math.pi / 2, 0, i * .7)))
put(EXT, (-5.45, -.75, 0), -math.pi / 2); put(CART, (5.15, -7.6, 0), math.pi / 2); put(HT, (-5.4, -7.3, 0), math.pi / 2); put(LD, (5.1, -9.6, 0), .3); put(CLK, (-3.0, GY + .02, 2.5), math.pi, 1.3); put(JC, (-5.35, -1.35, 0), .5); put(JC, (-5.35, -1.75, 0), .2)
neon = mat("neon", (1, .1, .05), .3, emit=(1, .09, .04), es=7); wtxt = mat("wtxt", (.75, .75, .72), .4)
text("sign", "DAIHATSU", .50, neon, loc=(2.3, GY + .06, 2.62), rot=(math.pi / 2, 0, math.pi), font=f"{ASSETS}/Anton.ttf", ext=.02); text("sign2", "GRAN MAX", .36, wtxt, loc=(-GX + .02, -3.4, 2.35), rot=(math.pi / 2, 0, math.pi / 2), font=f"{ASSETS}/Anton.ttf", ext=.012)
text("sign3", "SAHABAT USAHA INDONESIA", .15, wtxt, loc=(-GX + .02, -3.4, 2.0), rot=(math.pi / 2, 0, math.pi / 2), font=f"{ASSETS}/Mont.ttf", ext=.008); put(WL, (OX + .45, .30, 2.2), math.pi)
text("sign4", "DIO DAIHATSU", .62, K["white"], loc=(.2, .33, 3.52), rot=(math.pi / 2, 0, math.pi), font=f"{ASSETS}/Anton.ttf", ext=.03)

# ---------------------------------------------------------------- mobil
CAR = granmax(K, paint("silver", (.46, .47, .49)), "pickup", True, "hero")
for args, loc in (((paint("white", (.80, .80, .78), .0, .35), "blind"), (2.35, -3.3)), ((paint("black", (.012, .012, .014), .3, .25), "minibus"), (2.55, -8.9)), ((paint("orange", (.62, .10, .012), .35, .32), "pickup"), (-2.5, -8.9))):
    c = granmax(K, args[0], args[1], False, args[1] + str(loc[0])); c["root"].location = (*loc, 0)
seat = MATS["seatfab"]; DEN = texmat("denim", "denim_fabric", 5., tint=(.42, .46, .55), bump=.5, sat=.55)
LEGS = empty("legs", CAR["root"])
for dx, kx in ((-.10, -.17), (.10, .15)):
    x = .36 + dx; xk = .36 + kx; tube("leg", [(x, .30, .745, 1.05), (x + (xk - x) * .4, .50, .775, 1.0), (xk, .80, .760, .86), (xk, .88, .71, .80), (xk - .02, .99, .55, .66), (xk - .03, 1.06, .42, .6)], .082, DEN, LEGS, kind="N")
prim_box("torso", (.34, .22, .5), (.36, .30, .95), mat("shirt", (.13, .21, .32), .85, bump=.4, bscale=1500, sheen=.3), LEGS, bev=.09, seg=5)
# ---------------------------------------------------------------- halaman, jalan, pesisir
cl = []   # garis tengah jalan: jalur mobil digeser 1.7 m ke kanan (lajur kiri)
sA = L0 + RT * math.pi / 2 + 2.6; iA = int(sA / ds); x0, y0, h0 = path[iA]
for d in np.arange(60, 0, -1.): cl.append((x0 - math.cos(h0) * d, y0 - math.sin(h0) * d, h0))
for i in range(iA, len(path), 20): cl.append(tuple(path[i]))
cl = np.array(cl); NRM = np.stack([-np.sin(cl[:, 2]), np.cos(cl[:, 2])], 1); cl[:, :2] -= NRM * 1.7; sc = np.arange(len(cl)) - 60.
def strip(name, d0, d1, z, m, a=0, b=None):
    idx = range(a, b or len(cl)); V = [(*(cl[i, :2] + NRM[i] * d), z) for i in idx for d in (d0, d1)]; return mesh(name, V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(idx) - 1)], m)
asp = haze(texmat("asphalt", "asphalt_02", .30, tint=(.62, .60, .58), bump=1.0, rough_mul=.8, sat=.4)); line = haze(mat("line", (.62, .60, .55), .6, bump=1, bscale=60)); dirt = haze(texmat("dirt", "cliff_side", .22, tint=(1.0, .82, .58), bump=1.2, sat=.8, rough_add=.2))
strip("road", -3.5, 3.5, .004, asp); strip("edgeL", 3.15, 3.27, .009, line); strip("edgeR", -3.27, -3.15, .009, line)
for i in range(0, len(cl) - 3, 6): strip("dash", -.06, .06, .009, line, i, i + 4)
quad("yard", [(-9, -.05, -.004), (9, -.05, -.004), (9, 15, -.004), (-9, 15, -.004)], yard); quad("apron", [(-9, 15, -.006), (9, 15, -.006), (13, 23, -.006), (-15, 23, -.006)], asp)
for y in (3.4, 6.8, 10.2, 13.6): prim_box("joint", (18, .014, .002), (0, y, -.003), K["rubber"], bev=0)
for x in (-4.6, 0, 4.6): prim_box("joint", (.014, 14.6, .002), (x, 7.6, -.003), K["rubber"], bev=0)
prim_box("drain", (2 * OX, .14, .006), (0, .55, -.001), K["steel"], bev=.002)
for x in np.arange(-OX + .05, OX, .05): prim_box("dr", (.022, .11, .004), (x, .55, .003), K["rubber"], bev=0)
fb = lambda x, y, s, o=4: noise.fractal(Vector((x * s, y * s, 1.7)), 1., 2., o)
def prof(s, d):       # tinggi medan: s sepanjang jalan, d + = kiri (bukit)
    if d > 0:
        k = ss(4 + .9 * max(0, d - 8), 26 + 1.4 * max(0, d - 8), s); q = max(0, d - 5.4); up = (5.2 * ss(0, 2.6, q) + .34 * max(0, q - 2)) * k * (1 + .35 * fb(s, 3, .05)); return -.03 + up + fb(s, d, .22) * .7 * ss(5.4, 8, d) * (.3 + .7 * k) * (1 if k > 0 else .2)
    q = max(0, -d - 5.6); return -.03 - 15.5 * ss(0, 15, q) - .1 * q + fb(s, d, .2) * .9 * ss(6, 9, -d)
DL = np.concatenate([np.arange(-36, -5, 1.1), np.linspace(-5, 5, 6), np.arange(5.4, 12, .45), np.arange(12, 70, 2.2)]); V = []; n = len(DL)
for i in range(len(cl)):
    for d in DL: p = cl[i, :2] + NRM[i] * d; V.append((*p, prof(sc[i], d)))
mesh("terrain", V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(cl) - 1) for j in range(n - 1) if not (sc[i] < 2 and DL[j] > 4)], dirt)
quad("inland", [(-22, -40, -.05), (70, -40, -.05), (70, y0 - 2, -.05), (-22, y0 - 2, -.05)], dirt)
# laut
sea = bpy.data.materials.new("sea"); sea.use_nodes = True; nt = sea.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.010, .045, .060, 1); b.inputs["Roughness"].default_value = .16; b.inputs["IOR"].default_value = 1.33
tc = nt.nodes.new("ShaderNodeNewGeometry"); prev = None
for sc_, st in ((.10, .9), (.45, .6), (1.7, .30)):
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = sc_; nz.inputs["Detail"].default_value = 4; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = st; bp.inputs["Distance"].default_value = .25 / sc_ * .3; nt.links.new(tc.outputs["Position"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    if prev: nt.links.new(prev.outputs[0], bp.inputs["Normal"])
    prev = bp
nt.links.new(prev.outputs[0], b.inputs["Normal"]); haze(sea, 2600, 1.1); quad("sea", [(-9000, -3000, -16), (9000, -3000, -16), (9000, 9000, -16), (-9000, 9000, -16)], sea)
hillm = haze(mat("hill", (.16, .15, .10), .95), 900, 1.05)
for hx, hy, hw, hh in ((-1500, 900, 900, 150), (-2300, 2000, 1300, 230), (-900, 260, 420, 95)):    # tanjung di kejauhan
    V = []; 
    for i in range(60):
        for j in range(12): u, v = i / 59 * 2 - 1, j / 11; V.append((hx + u * hw * .8 - v * 200, hy + u * hw * .25 + v * 260, -18 + hh * (1 - u * u) ** 1.0 * math.sin(v * math.pi / 2) * (1 + .5 * fb(u * 3, v + hh, 1.5))))
    mesh("cape", V, [(i * 12 + j, i * 12 + j + 1, (i + 1) * 12 + j + 1, (i + 1) * 12 + j) for i in range(59) for j in range(11)], hillm)
def onroad(s, d, dz=0.):
    i = int(min(len(cl) - 1, max(0, s + 60))); p = cl[i, :2] + NRM[i] * d; return (*p, prof(s, d) + dz), cl[i, 2]
def hazeall(pr, k=420, tint=None):
    for me, _, _ in pr:
        for m in me.materials:
            if m and not m.get("hz"): m["hz"] = 1; haze(m, k)
# tebing batu
CLF, BLD, RF = asset("namaqualand_cliff_02"), asset("namaqualand_boulder_03"), asset("rock_face_01")
for p in (CLF, BLD, RF): hazeall(p)
s = 20.
while s < 190: w = rng.uniform(.62, .85); p, h = onroad(s, 7.9 + rng.uniform(-.2, .5)); put(CLF, (p[0], p[1], -.8 - rng.uniform(0, .6)), h + rng.uniform(-.08, .08) + (math.pi if 0 else 0), w); s += 12.5 * w
for _ in range(70): s, d = rng.uniform(14, 190), rng.choice([rng.uniform(5.3, 6.6), rng.uniform(-9, -6.3)]); p, h = onroad(s, d, -.08); put(BLD, p, rng.uniform(0, 6), rng.uniform(.12, .45) if d > 0 else rng.uniform(.4, 1.3))
# pagar jalan sisi laut + tiang listrik
post = haze(mat("postw", (.62, .60, .55), .8, bump=.6, bscale=40)); pblk = haze(mat("postb", (.03, .03, .03), .7)); gal = haze(mat("galv", (.42, .43, .44), .42, .8, bump=.2, bscale=60))
for s in np.arange(-58, 195, 2.0):
    (x, y, z), h = onroad(s, -4.5); prim_box("gp", (.16, .16, .55), (x, y, .24), post, rot=(0, 0, h), bev=.02); prim_box("gpb", (.164, .164, .16), (x, y, .36), pblk, rot=(0, 0, h), bev=.02)
prw = [(-.155, 0), (-.13, .022), (-.07, .03), (-.03, .0), (.03, 0), (.07, .03), (.13, .022), (.155, 0)]; V = []
for i in range(len(cl)):
    for z, o in prw: p = cl[i, :2] + NRM[i] * (-4.40 + o * 1.4); V.append((*p, .66 + z))
n = len(prw); mesh("wbeam", V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(cl) - 1) for j in range(n - 1)], gal)
polem = haze(mat("pole", (.16, .12, .09), .85, bump=.8, bscale=40)); tops = []
for s in np.arange(6, 200, 27.):
    (x, y, z), h = onroad(s, 5.35); tube("pole", [(x, y, -.2), (x, y, 8.0)], .11, polem); prim_box("arm", (.10, 2.0, .11), (x, y, 7.5), polem, rot=(0, 0, h), bev=.01); tops.append((x, y, h))
for a, b in zip(tops, tops[1:]):
    for o in (-.9, 0, .9):
        A_, B_ = [np.array([q[0] - math.sin(q[2]) * o, q[1] + math.cos(q[2]) * o, 7.62]) for q in (a, b)]; tube("wire", [A_ + (B_ - A_) * u - np.array([0, 0, .55 * 4 * u * (1 - u)]) for u in np.linspace(0, 1, 12)], .012, pblk)
# pohon, kelapa, rumput
TR1, TR2, GR, SB = asset("island_tree_01"), asset("island_tree_02"), asset("grass_medium_02"), asset("shrub_04")
for p in (TR1, TR2): hazeall(p)
for pr, tc_ in ((GR, (1.0, .74, .36)), (SB, (.9, .9, .55))):
    for me, _, _ in pr:
        for m in me.materials:
            if m.get("hz"): continue
            b = m.node_tree.nodes.get("Principled BSDF"); lk = b.inputs["Base Color"].links
            if lk: src = lk[0].from_socket; mx = m.node_tree.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MIX"; mx.inputs["Factor"].default_value = .62 if pr is GR else .3; mx.inputs["B"].default_value = (.50 * tc_[0], .44 * tc_[1], .30 * tc_[2], 1); m.node_tree.links.new(src, mx.inputs["A"]); m.node_tree.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    hazeall(pr)
for s, d, k, z in ((17, 9, 1.35, 0), (30, 12.5, 1.5, 0), (41, 11, 1.3, 1), (52, 13, 1.6, 0), (66, 11, 1.5, 1), (78, 14, 1.7, 0), (93, 11.5, 1.4, 1), (108, 14, 1.7, 0), (124, 12, 1.5, 1), (140, 13, 1.7, 0), (36, 19, 1.8, 1), (60, 21, 1.9, 0), (88, 22, 2, 1), (115, 21, 2, 0), (48, -7.4, 1.15, 0), (74, -7.2, 1.2, 1), (101, -7.6, 1.3, 0), (131, -7.4, 1.3, 1)):
    p, h = onroad(s, d, -.1); put([TR1, TR2][z], p, rng.uniform(0, 6), k)
def palm(loc, H, lean, seed):
    r = np.random.default_rng(seed); e = empty("palm", None, loc); pts = [(lean * (u ** 2) * H * .22, .03 * H * math.sin(u * 3), H * u, 1.25 - .5 * u + (.5 if u < .05 else 0)) for u in np.linspace(0, 1, 14)]; tube("trunk", pts, .13, polem, e, kind="N"); top = np.array(pts[-1][:3]); V, Fc = [], []
    for k in range(20):
        az = k * 2.399; el = r.uniform(-.25, 1.15); Ln = r.uniform(2.5, 3.2); d = np.array([math.cos(az), math.sin(az), 0]); sd = np.array([-math.sin(az), math.cos(az), 0]); q = top.copy(); ang = el; m = 34
        for i in range(m):
            st = d * math.cos(ang) + np.array([0, 0, math.sin(ang)]); q2 = q + st * Ln / m; ang -= (.055 + .02 * r.random()); ll = .62 * math.sin(math.pi * (i / m) ** .7 * .93 + .08)
            for sg in (-1, 1): tip = q + sd * sg * ll * .85 + st * ll * .45 + np.array([0, 0, -.30 * ll - .10 * r.random()]); a = len(V); V += [q, q + st * .05, tip]; Fc.append((a, a + 1, a + 2))
            a = len(V); V += [q - sd * .012, q + sd * .012, q2 + sd * .010, q2 - sd * .010]; Fc.append((a, a + 1, a + 2, a + 3)); q = q2
    mesh("fronds", V, Fc, leafm, e, smooth=False)
    for k in range(7): a = k * .9; c = top + np.array([.20 * math.cos(a), .20 * math.sin(a), -.18]); lathe("coco", [(.0, -.12), (.09, -.07), (.11, 0), (.08, .08), (0, .12)], cocom, e, seg=14, loc=c)
leafm = mat("leaf", (.085, .15, .030), .42, spec=.4); leafm.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0; haze(leafm); cocom = haze(mat("coco", (.20, .22, .05), .5))
for i, (x, y, H, l) in enumerate([(-7.6, 13.0, 7.2, .8), (-9.6, 16.5, 8.4, -.5), (4.6, 17.5, 7.0, .6), (8.2, 12.5, 8.0, -.8), (10.5, 18.5, 7.4, .5)]): palm((x, y, -.05), H, l, i)
for i, (s, d, H, l) in enumerate([(-9, -7.0, 6.5, .5), (12, -7.4, 7.5, -.6), (27, -6.8, 7.0, .7), (38, -8.2, 8.0, .4), (57, -7.0, 7.6, -.5), (63, -7.9, 6.8, .6), (84, -7.1, 7.8, .5), (92, -7.8, 7.0, -.6), (112, -7.2, 7.6, .5), (121, -7.7, 8.2, -.5), (146, -7.1, 7.5, .6), (26, 8.4, 7.4, -.6)]): palm(onroad(s, d, -.1)[0], H, l, 20 + i)
for _ in range(5200):
    s = rng.uniform(-55, 150); d = rng.choice([rng.uniform(4.9, 7.2), rng.uniform(9, 20), rng.uniform(-9.5, -4.8)], p=[.42, .18, .40])
    if d > 0 and s < 11: continue
    p, h = onroad(s, d, -.02); put(GR, p, rng.uniform(0, 6), rng.uniform(.8, 1.9), one=int(rng.integers(len(GR))))
for _ in range(1500):
    a = rng.integers(3); x, y = [(rng.uniform(-14, -9.1), rng.uniform(-1, 17)), (rng.uniform(9.1, 17), rng.uniform(0, 20)), (rng.choice([rng.uniform(-9, -5.6), rng.uniform(1, 9)]), rng.uniform(15.0, 16.6))][a]; put(GR, (x, y, -.05), rng.uniform(0, 6), rng.uniform(.9, 1.9), one=int(rng.integers(len(GR))))
for _ in range(420): s = rng.uniform(12, 150); d = rng.choice([rng.uniform(5.4, 7), rng.uniform(10, 22), rng.uniform(-8.5, -5.5)]); p, h = onroad(s, d, -.03); put(SB, p, rng.uniform(0, 6), rng.uniform(1.8, 4.2))
# gerbang
gcol = mat("gatepost", (.30, .27, .24), .8, bump=.6, bscale=40); G0, G1 = HX - 3.0, HX + 3.0
for x in (G0 - .25, G1 + .25): prim_box("gpost", (.46, .46, 2.1), (x, 14.6, 1.0), gcol, bev=.02); prim_box("gcap", (.56, .56, .09), (x, 14.6, 2.09), K["steel"], bev=.015)
for x, w in ((G0 - 2.3, 3.6), (G1 + 3.1, 5.2)): prim_box("fence", (w, .26, 1.0), (x, 14.6, .45), conc, bev=.015)
GATE = empty("gate", None, (HX, 14.85, 0)); prim_box("gt", (6.1, .05, .07), (0, 0, 1.62), K["steel"], GATE); prim_box("gb", (6.1, .05, .09), (0, 0, .16), K["steel"], GATE)
for x in np.arange(-3, 3.01, .125): prim_box("gbar", (.02, .02, 1.45), (x, 0, .89), K["steel"], GATE, bev=.003, seg=1)
# ---------------------------------------------------------------- tangan
GL = mat("glove", (.020, .016, .013), .42, bump=.5, bscale=900); CU = mat("cuff", (.030, .020, .015), .4); SL = MATS["shirt"]
Mx = lambda x, y, o: Matrix(((x[0], y[0], 0, o[0]), (x[1], y[1], 0, o[1]), (x[2], y[2], 0, o[2]), (0, 0, 0, 1)))
def frame(Y, Z, c, off, mir=False):
    """matriks tangan: jari ke Y, punggung tangan ke Z, titik genggam di c"""
    Y = Vector(Y).normalized(); Z = Vector(Z); Z = (Z - Y * Z.dot(Y)).normalized(); X = Y.cross(Z); M = Matrix((X, Y, Z)).transposed().to_4x4()
    if mir: M = M @ Matrix.Diagonal((-1, 1, 1, 1))
    return Matrix.Translation(Vector(c)) @ M @ Matrix.Translation(-Vector(off))
ATT = []
def attach(name, pose, parent, M, elbow, times, retreat, mir=False, sleeve=.42):
    """times: (masuk0, masuk1, keluar0, keluar1). elbow: fungsi t -> titik dunia"""
    r, a = hand(name, pose, GL, CU, SL, None, False, sleeve); r.parent = parent; r.rotation_mode = a.rotation_mode = "QUATERNION"; ATT.append((r, a, M, elbow, times, Vector(retreat))); return r
ROOT = CAR["root"]; cw = lambda *p: (lambda t: ROOT.matrix_world @ Vector(p)); GC = (.0, .100, -.034)
def wheelhand(nm, phi, mir, el, times):
    f = math.radians(phi); er = Vector((math.cos(f), math.sin(f), 0)); z = Vector((0, 0, 1)); Y = -z * .72 - er * .48 + Vector((0, .42, 0)); Z = er * .55 + z * .62 + Vector((0, .25, 0))
    attach(nm, "grip", CAR["steer"], frame(Y, Z, er * .188, GC, mir), el, times, (0, -.10, .22), mir)
for nm, tt in (("A", (14.5, 15.0, 15.25, 15.6)), ("B", (19.3, 19.8, 99, 99))): wheelhand("whr" + nm, 24, False, cw(.66, .46, .90), tt)
for nm, tt in (("A", (14.6, 15.1, 17.5, 17.9)), ("B", (19.25, 19.75, 99, 99))): wheelhand("whl" + nm, 152, True, cw(.06, .46, .90), tt)
attach("hkey", "pinch", CAR["ign"], frame((-.25, .62, -.75), (.55, .75, .2), (0, 0, .045), (-.022, .108, -.050)), cw(.74, .52, .74), (15.3, 15.8, 16.95, 17.3), (.10, -.10, .30))
attach("hsh", "knob", CAR["shift"], frame((-.80, .55, -.16), (.05, .15, 1), Vector(CAR["knob"]) + Vector((0, 0, .004)), (.006, .070, -.034), True), cw(.47, .36, .88), (17.5, 18.0, 19.1, 19.45), (.30, -.16, .05), True, .70)
dm = lambda *p: (lambda t: CAR["door"].matrix_world @ Vector(p))
attach("hdo", "grip", CAR["handle"], frame((-.85, .12, .30), (.3, 0, 1), (.030, 0, .004), (0, .104, -.030)), lambda t: CAMW[0] + Vector((.22, -.10, -.46)), (9.6, 10.25, 11.75, 12.1), (.30, .0, -.22), False, 1.05)
attach("hdi", "grip", CAR["door"], frame((1, .15, -.25), (.1, 0, 1), (-.115, -.60, .835), (0, .100, -.034)), cw(.56, .50, .74), (13.35, 13.65, 14.45, 14.7), (-.28, -.05, .05), False, .62)
CAMO = empty("camo"); REM = attach("hrem", "pinch", CAMO, frame((-.30, .32, -.72), (.25, .80, .35), (.105, -.150, -.36), (-.02, .10, -.045)), lambda t: CAMO.matrix_world @ Vector((.22, -.42, -.10)), (-1, -.5, 2.5, 3.2), (.06, -.30, .06))
rm = empty("remote", REM, (-.020, .118, -.040), (math.radians(-35), 0, math.radians(10))); prim_box("rmb", (.036, .066, .013), (0, .012, 0), K["piano"], rm, bev=.006, seg=4)
for y in (.022, .004): prim_box("rmk", (.018, .012, .004), (0, y, .0075), K["silver"], rm, bev=.0018)
lathe("ring", [(.013, -.0009), (.0145, 0), (.013, .0009), (.0118, 0), (.013, -.0009)], K["chrome"], rm, loc=(0, -.034, 0), seg=30); prim_box("tag", (.022, .055, .003), (.004, -.074, -.004), mat("tag", (.45, .17, .05), .5, bump=.5), rm, rot=(.2, 0, .1), bev=.003)
# cahaya pengisi kabin (meniru pantulan langit; tak terlihat kamera)
def area(nm, loc, rot, sx, sy, e, col, par):
    l = bpy.data.lights.new(nm, "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y, l.energy, l.color = sx, sy, e, col; o = link(bpy.data.objects.new(nm, l), par); o.location = loc; o.rotation_euler = rot; o.visible_camera = o.visible_glossy = o.visible_transmission = False; return o
area("gfill", (0, -5.5, GH - .2), (0, 0, 0), 9, 10, 330, (1, .96, .90), None); area("fill1", (0, .55, 1.70), (0, 0, 0), 1.0, .6, 3.8, (1, .93, .84), ROOT); area("fill2", (.0, .25, 1.55), (math.radians(60), 0, 0), 1.0, .3, 2.4, (.86, .93, 1), ROOT)
# bayangan tubuh pemain (tak terlihat kamera)
BODY = empty("body"); bm_ = mat("bodyd", (.1, .1, .1), .9)
for pr_, p in ((((-.1, 0, 0, .8), (-.1, 0, .85, 1)), .085), (((.1, 0, 0, .8), (.1, 0, .85, 1)), .085), (((0, 0, .8, 1), (0, 0, 1.42, 1.15)), .17), (((-.24, 0, 1.38, 1), (-.28, .05, .85, .8)), .055), (((.24, 0, 1.38, 1), (.30, .12, 1.12, .9), (.16, .42, 1.25, .7)), .055), (((0, 0, 1.45, 1), (0, 0, 1.56, 1)), .06)): tube("bd", pr_, p, bm_, BODY).visible_camera = False
hd = lathe("hd", [(0, -.13), (.07, -.10), (.1, 0), (.085, .08), (0, .13)], bm_, BODY, loc=(0, 0, 1.68)); hd.visible_camera = False
# ---------------------------------------------------------------- kamera
cam = bpy.data.cameras.new("cam"); CAM = link(bpy.data.objects.new("cam", cam)); S.camera = CAM; cam.sensor_fit = "HORIZONTAL"; cam.sensor_width = 36; cam.clip_start = .02; cam.clip_end = 20000; CAM.rotation_mode = "QUATERNION"
C = lambda x, y, z: (HX + x, HY + y, z)   # koordinat mobil saat parkir
E_ = (.36, .60, 1.455)
# t, posisi, target, lensa   (sesudah 13.7 dtk memakai koordinat lokal mobil)
W = [(0, (.9, 6.0, 1.64), (.2, 0, 1.75), 20), (1.6, (.85, 5.9, 1.64), (.2, 0, 1.62), 20), (3.4, (.6, 5.3, 1.63), (.1, -2, 1.15), 20), (4.7, (.35, 3.8, 1.62), (.9, -3, .95), 20), (5.9, (.1, 2.3, 1.61), (-.9, -2.2, .90), 20.5), (7.0, (-.25, .75, 1.58), (-2.05, -1.6, .82), 21), (8.1, (-.35, -.5, 1.56), (-1.9, -1.9, .88), 21), (9.0, (-.35, -1.65, 1.57), (-1.55, -2.5, 1.0), 20.5),
     (9.9, (-.45, -2.55, 1.56), C(.84, .36, .96), 20), (10.7, (-.42, -2.95, 1.56), C(.84, .42, .98), 20), (11.9, (-.50, -3.05, 1.55), C(.40, .95, .98), 19), (12.7, C(.95, .46, 1.46), C(.36, 1.15, 1.02), 18.5), (13.6, C(.42, .58, 1.43), C(.40, 1.30, 1.10), 18.5)]
I_ = [(13.6, E_, (.42, 1.30, 1.12), 18.5), (14.15, E_, (.86, 1.02, 1.04), 18.5), (14.75, E_, (.42, 1.18, 1.08), 18.5), (15.3, E_, (.38, 1.15, 1.10), 19), (16.0, (.37, .62, 1.445), (.40, 1.14, 1.10), 21), (17.1, (.36, .66, 1.44), (.36, 1.15, 1.125), 25), (17.7, (.34, .62, 1.45), (.10, 1.06, .88), 20), (18.4, (.32, .62, 1.45), (.04, 1.01, .80), 20), (19.0, (.33, .62, 1.45), (.10, 1.1, .96), 19.5), (19.6, E_, (.34, 1.35, 1.20), 18.5), (21, E_, (.32, 1.50, 1.27), 18.5), (22.6, E_, (.16, 1.50, 1.30), 18.5), (24.2, E_, (.10, 1.50, 1.28), 18.5), (25.6, E_, (-.04, 1.45, 1.28), 18.5), (27.0, E_, (.22, 1.50, 1.27), 18.5), (29, E_, (.34, 1.5, 1.265), 18.5), (30.6, E_, (.50, 1.5, 1.27), 18.5), (32.2, E_, (.38, 1.5, 1.245), 18.5), (34.6, E_, (.32, 1.5, 1.25), 18.5)]
def spl(T):
    t = np.array([k[0] for k in T]); Y = np.array([[*k[1], *k[2], k[3]] for k in T]); return PI(t, Y, axis=0)
WS, IS = spl(W), spl(I_)
def nz(t, f, k): return noise.noise(Vector((t * f, k * 7.3, .5)))
def setvis(o, v):
    for c in [o] + list(o.children_recursive): c.hide_render = not v; c.keyframe_insert("hide_render")
CAMW = [Vector()]
def steer_angle(t): return kappa(dist(t) + 1.2) * 2.65 * 1.05
STATIC = bpy.data.collections.new("static"); S.collection.children.link(STATIC)
def split_static():
    """benda diam dipisah supaya perhitungan gerak per frame cepat"""
    keep = set(); [keep.update([r, *r.children_recursive]) for r in [ROOT, BODY, GATE, CAM, CAMO, *DOOR]]
    for o in list(S.collection.objects):
        if o not in keep: S.collection.objects.unlink(o); STATIC.objects.link(o)
def build_anim(f0=0, f1=NF):
    split_static(); lc = bpy.context.view_layer.layer_collection.children["static"]; lc.exclude = True
    last = {}; gm = CAR["gauge_mat"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f in range(f0, f1):
        if f % 100 == 0: print("anim", f, flush=True)
        t = f / FPS; S.frame_set(f); s = dist(t); v = speed(t); x, y, h = at(s); acc = (speed(t + .1) - speed(t - .1)) / .2
        bump = .0035 * min(1, v / 5) * nz(t, 7, 1) + .0008 * nz(t, 22, 2) * (1 if t > 16.95 else 0) * (1 if v < 1 else .3)
        sit = ss(12.5, 13.3, t); ROOT.location = (x, y, bump - .012 * sit); ROOT.rotation_euler = (-.006 * acc * .6 + .004 * nz(t, 3, 3) * min(1, v / 5) + .0, -.10 * v * v * kappa(s) / 9.8 * .6 + .006 * sit * (1 if t < 14 else 1), h - math.pi / 2)
        ROOT.keyframe_insert("location"); ROOT.keyframe_insert("rotation_euler")
        for k in ("wfr", "wfl", "wrr", "wrl"): CAR[k].rotation_euler = (-s / RW, 0, steer_angle(t) if k[1] == "f" else 0); CAR[k].keyframe_insert("rotation_euler")
        CAR["steer"].rotation_euler.z = steer_angle(t) * 4.6 + .02 * nz(t, 1.5, 5) * min(1, v / 4); CAR["steer"].keyframe_insert("rotation_euler")
        o = ss(10.45, 11.9, t) * (1 - ss(13.75, 14.35, t)); CAR["door"].rotation_euler.z = math.radians(66) * o; CAR["door"].keyframe_insert("rotation_euler")
        door_pose(t) if t < 4.6 else None
        GATE.location.x = HX + 6.0 * ss(19.8, 22.9, t); GATE.keyframe_insert("location")
        ig = ss(15.95, 16.1, t); sw = ss(16.15, 16.5, t) * (1 - ss(16.55, 16.95, t)); rpm = sw * 8 if t < 17 else .9 + 1.5 * math.exp(-(t - 17) * 3) + .03 * nz(t, 9, 8)
        if v > 0:
            gr = [(0, 0), (2.6, 0), (6.4, 1), (10.5, 2), (15, 3)]; i = max(j for j in range(5) if v >= gr[j][0]); ratio = (1.15, .75, .46, .33, .26)[1 if i == 0 else min(i + 0, 4)] if v > 2.6 else .7; rpm = max(1.3, v * ratio)
        kmh = sw * 160 if t < 17 else v * 3.6
        CAR["rpm"].rotation_euler.z = math.radians(135 - 270 * rpm / 8); CAR["speed"].rotation_euler.z = math.radians(135 - 270 * kmh / 180); [CAR[k].keyframe_insert("rotation_euler") for k in ("rpm", "speed")]
        gm.default_value = 2.2 * ig; gm.keyframe_insert("default_value")
        for i, m in enumerate(CAR["leds"]): e = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e.default_value = 9 * ig * (1 if (t < 17.15 + i * .12 or i == 2 and t < 17.5) else 0); e.keyframe_insert("default_value")
        e = CAR["screen"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e.default_value = 3 * ss(16.3, 16.6, t); e.keyframe_insert("default_value")
        e = K["lamp"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e.default_value = 30 * ig; e.keyframe_insert("default_value")
        kt = ss(15.85, 16.0, t) * .6 + .6 * ss(16.75, 16.88, t) * (1 - ss(17.0, 17.1, t)); CAR["key"].rotation_euler.z = -kt; CAR["key"].keyframe_insert("rotation_euler")
        g1 = ss(18.15, 18.65, t); CAR["shift"].rotation_euler = (-.17 * g1 + .0, -.10 * ss(18.0, 18.2, t) * 1, 0); CAR["shift"].keyframe_insert("rotation_euler")
        LEGS_on = t > 12.95
        if last.get("l") != LEGS_on: setvis(LEGS, LEGS_on); last["l"] = LEGS_on
        # kamera
        bpy.context.view_layer.update()
        if t < 13.6:
            q = WS(t); p, g = Vector(q[:3]), Vector(q[3:6]); wk = ss(1.4, 2.6, t) * (1 - ss(9.2, 10, t)); ph = t * math.pi * 1.75; p += Vector((.018 * math.sin(ph) * wk, 0, .020 * abs(math.sin(ph)) * wk)); g += Vector((.010 * math.sin(ph) * wk, 0, .012 * abs(math.sin(ph)) * wk)); roll = .007 * math.sin(ph) * wk
        else:
            q = IS(t); M = ROOT.matrix_world; lp = Vector(q[:3]) + Vector((-.02 * max(-1, min(1, v * v * -kappa(s) / 3)), -.006 * acc, .003 * nz(t, 6, 11) * min(1, v / 6))); p, g = M @ lp, M @ Vector(q[3:6]); roll = -.05 * v * v * kappa(s) / 9.8
        g += Vector((nz(t, .7, 21), nz(t, .7, 22), nz(t, .8, 23))) * .012 * (g - p).length; fw = (g - p).normalized(); qt = fw.to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), roll)
        CAM.location = p; CAM.rotation_quaternion = qt if "q" not in last or qt.dot(last["q"]) > 0 else -qt; last["q"] = CAM.rotation_quaternion.copy(); CAMW[0] = p.copy(); CAM.keyframe_insert("location"); CAM.keyframe_insert("rotation_quaternion"); cam.lens = float(q[6]) * (1.27 + .0 * t); cam.keyframe_insert("lens")
        CAMO.matrix_world = CAM.matrix_basis.copy(); CAMO.keyframe_insert("location"); CAMO.keyframe_insert("rotation_euler")
        bv = t < 12.6; yaw = math.atan2(-fw.x, fw.y)
        if bv: BODY.location = (p.x - fw.x * .12, p.y - fw.y * .12, 0); BODY.rotation_euler.z = yaw; BODY.keyframe_insert("location"); BODY.keyframe_insert("rotation_euler")
        if last.get("b") != bv: setvis(BODY, bv); last["b"] = bv
        bpy.context.view_layer.update()
        for i, (r, a, M, el, (a0, a1, b0, b1), rt) in enumerate(ATT):
            on = a0 <= t <= b1
            if last.get(i) != on: setvis(r, on); last[i] = on
            if not on: continue
            am = ss(a0, a1, t) * (1 - ss(b0, b1, t)); MM = Matrix.Translation(rt * (1 - am)) @ M; l, qq, sc_ = MM.decompose(); r.location, r.rotation_quaternion, r.scale = l, qq, sc_
            [r.keyframe_insert(k) for k in ("location", "rotation_quaternion", "scale")]; bpy.context.view_layer.update()
            d = (r.matrix_world.inverted() @ el(t)) - a.location; a.rotation_quaternion = Vector((0, -1, 0)).rotation_difference(d); a.keyframe_insert("rotation_quaternion")
    lc.exclude = False
    for ac in bpy.data.actions:
        for ly in ac.layers:
            for stp in ly.strips:
                for cb in stp.channelbags:
                    for fc in cb.fcurves: fc.keyframe_points.foreach_set("interpolation", [1] * len(fc.keyframe_points))
# ---------------------------------------------------------------- cahaya + render
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; nt = w.node_tree; sk = nt.nodes.new("ShaderNodeTexSky"); SUN = Vector((-.50, .84, 0)).normalized()
sk.sky_type = "MULTIPLE_SCATTERING"; sk.sun_elevation = math.radians(13); sk.sun_rotation = math.atan2(SUN.x, SUN.y); sk.sun_size = math.radians(.9); sk.sun_intensity = .55; sk.aerosol_density = 2.2; sk.air_density = 1.2; sk.altitude = 10
nt.links.new(sk.outputs[0], nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value = .12
def settings(rx, ry, spp, pct=100):
    r = S.render; r.engine = "CYCLES"; c = S.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .04; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.denoising_prefilter = "FAST"
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 1; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 0; c.caustics_reflective = False; c.caustics_refractive = False; c.use_light_tree = True; c.blur_glossy = 1.
    r.resolution_x, r.resolution_y, r.resolution_percentage = rx, ry, pct; r.fps = FPS; r.use_motion_blur = True; r.motion_blur_shutter = .4; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.compression = 30
    for m in bpy.data.materials: m.cycles.emission_sampling = "NONE"      # pancaran kecil tidak disampling langsung (jauh lebih cepat)
    S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .45
