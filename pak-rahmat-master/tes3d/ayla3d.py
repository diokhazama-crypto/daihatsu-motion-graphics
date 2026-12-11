"""Daihatsu Ayla (generasi baru, 1.2 R ADS) 3D dengan dimensi asli: P 3,66 x L 1,66 x T 1,515 m, sumbu roda 2,525 m.
Profil samping/atas diambil dari foto referensi (referensi Ayla merah pengguna). Tanpa logo merek (emblem polos).
Pakai: import ayla3d; mobil = ayla3d.bangun(loc=(x,y,0), arah_deg=0)  -> objek induk (empty). Depan mobil = +X lokal.
Uji: <venv-blender>/bin/python tes3d/ayla3d.py uji  -> plate3d/ayla_uji.png (4 sudut)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, bmesh
from mathutils import Vector

P, L, T, WB = 3.66, 1.66, 1.515, 2.525
X_RD, X_RB, R_RODA = 0.62, 0.62 + WB, 0.292                   # jarak roda dari ujung depan; jari-jari ban 175/65R14

# ---- profil dari foto (piksel crop 2x: ujung depan x=8, panjang 1082 px; tanah y=421, tinggi 416 px) ----
def _px(x): return (x - 8) / 1082 * P
def _pz(y): return (421 - y) / 416 * T
ATAS = [(8, 300), (11, 255), (22, 222), (45, 196), (90, 172), (160, 152), (230, 136), (292, 121), (330, 104), (380, 74), (430, 42),
        (475, 20), (560, 11), (700, 8), (850, 10), (960, 14), (1012, 24), (1035, 60), (1052, 104), (1072, 140), (1084, 180), (1090, 230),
        (1092, 300), (1090, 330)]
BAWAH = [(8, 342), (20, 360), (120, 364), (600, 366), (1000, 364), (1080, 352), (1090, 335)]
BAHU = [(8, 250), (100, 175), (292, 124), (500, 120), (870, 108), (960, 104), (1040, 112), (1092, 230)]   # garis jendela/bahu
def _interp(tab, xm):
    pts = [(_px(a), _pz(b)) for a, b in tab]
    if xm <= pts[0][0]: return pts[0][1]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if xm <= x1: u = (xm - x0) / (x1 - x0); return z0 + (z1 - z0) * u
    return pts[-1][1]
LEBAR = [(0, .60), (.05, .70), (.15, .78), (.35, .815), (.7, .83), (3.0, .83), (3.45, .82), (3.58, .79), (3.66, .72)]
def _lebar(xm):
    for (x0, w0), (x1, w1) in zip(LEBAR, LEBAR[1:]):
        if xm <= x1: u = (xm - x0) / (x1 - x0); u = u * u * (3 - 2 * u); return w0 + (w1 - w0) * u
    return LEBAR[-1][1]
X_KACA_DEPAN = (_px(296), _px(472))          # kaca depan
X_KACA_BLKG = (_px(1012), _px(1056))         # kaca pintu belakang (hatch)
JENDELA = [(_px(345), _px(608)), (_px(640), _px(800)), (_px(810), _px(868))]   # kaca samping (di antara pilar)

def _hex(h, g=2.2):
    h = h.lstrip('#'); return tuple((int(h[i:i + 2], 16) / 255) ** g for i in (0, 2, 4))

def _mat(nama, col, rough=.5, metal=0., coat=0., emis=None, kuat=1., alpha=1., trans=0.):
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .04
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = kuat
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    return m

def bahan(warna='#C5081A'):
    return dict(cat=_mat('ayla_cat' + warna, _hex(warna), rough=.28, metal=.15, coat=1.),
                kaca=_mat('ayla_kaca', _hex('#141A22'), rough=.04, coat=1.),
                hitam=_mat('ayla_hitam', _hex('#111215'), rough=.45),
                hitam_kilap=_mat('ayla_hitam_kilap', _hex('#0B0C0E'), rough=.12, coat=.6),
                krom=_mat('ayla_krom', (.85, .86, .88), rough=.12, metal=1.),
                velg=_mat('ayla_velg', _hex('#7C8088'), rough=.25, metal=.9),
                velg_gelap=_mat('ayla_velg_gelap', _hex('#2E3036'), rough=.3, metal=.8),
                ban=_mat('ayla_ban', _hex('#161616'), rough=.85),
                lampu=_mat('ayla_lampu', (.9, .95, 1.), rough=.05, emis=(.85, .92, 1.), kuat=2.5),
                lampu_kaca=_mat('ayla_lampu_kaca', _hex('#9AA6B4'), rough=.05, metal=.6),
                belakang=_mat('ayla_stop', _hex('#3A0006'), rough=.08, coat=1., emis=(1., .03, .04), kuat=1.2),
                putih=_mat('ayla_putih', (.95, .95, .95), rough=.4),
                merah_garis=_mat('ayla_merah_garis', _hex('#E01020'), rough=.4))

# ---------------------------------------------------------------- bodi (loft penampang beresolusi tinggi, fitur dicat per-face)
def _cr(pts, n):
    """Catmull-Rom lalu sampel ulang sejarak (n titik)."""
    P_ = [pts[0]] + pts + [pts[-1]]; dense = []
    for i in range(1, len(P_) - 2):
        p0, p1, p2, p3 = P_[i - 1], P_[i], P_[i + 1], P_[i + 2]
        for k in range(12):
            t = k / 12; t2, t3 = t * t, t * t * t
            dense.append(tuple(.5 * (2 * p1[d] + (-p0[d] + p2[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t2 + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * t3) for d in (0, 1)))
    dense.append(pts[-1]); L_ = [0]
    for a, b in zip(dense, dense[1:]): L_.append(L_[-1] + math.dist(a, b))
    out, j = [], 0
    for k in range(n):
        s = L_[-1] * k / (n - 1)
        while j < len(L_) - 2 and L_[j + 1] < s: j += 1
        u = (s - L_[j]) / max(L_[j + 1] - L_[j], 1e-9); out.append(tuple(dense[j][d] + (dense[j + 1][d] - dense[j][d]) * u for d in (0, 1)))
    return out

def _dims(xm):
    zt, zb, w = _interp(ATAS, xm), _interp(BAWAH, xm), _lebar(xm)
    zs = min(_interp(BAHU, xm), zt - .10); gh = zt - zs
    wr = max(w - .05 - .9 * gh, .30)
    return zt, zb, w, zs, wr

def _ring(xm, NH=44):
    zt, zb, w, zs, wr = _dims(xm)
    C = [(0, zb), (w - .14, zb), (w - .04, zb + .05), (w, zb + .25 * (zs - zb)), (w + .006, zb + .6 * (zs - zb)), (w - .01, zb + .9 * (zs - zb)),
         (w - .04, zs), (w - .075, zs + .025), (wr + .03, zt - .06), (wr - .04, zt - .012), (wr * .5, zt + .01), (0, zt + .014)]
    return _cr(C, NH)

def _z_fascia(yf):                          # baris foto tampak depan (crop 2x) -> tinggi z
    return .24 + (540 - yf) / 310 * (.82 - .24)

def _xA(z):                                 # posisi pilar A (kaca depan) pada tinggi z
    pts = [(_px(a), _pz(b)) for a, b in ATAS[7:12]]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if z1 <= z <= z0: return x0 + (x1 - x0) * (z0 - z) / (z0 - z1)
    return pts[0][0] if z < pts[0][1] else pts[-1][0]

def _cat_face(xm, y, z, n):
    """material sebuah face berdasar posisi (xm dari ujung depan, y, z) & normal n (x ke depan)."""
    ay = abs(y); zt, zb, w, zs, wr = _dims(xm)
    if z < zb + .035: return 'hitam'
    depan = n[0] > .35; blkg = n[0] < -.35
    # --- muka depan
    if xm < .3 and depan or xm < .06:
        if _z_fascia(330) < z < _z_fascia(272) and ay < .44: return 'hitam_kilap'                     # gril atas
        zg = (z - _z_fascia(500)) / (_z_fascia(330) - _z_fascia(500))                                    # gril bawah heksagon
        if 0 <= zg <= 1 and ay < (.34 + .18 * (zg / .45) if zg < .45 else .52 - .12 * ((zg - .45) / .55)): return 'hitam_kilap'
        if _z_fascia(455) < z < _z_fascia(355) and .70 < ay < .75: return 'lampu'                      # DRL vertikal
        if _z_fascia(470) < z < _z_fascia(340) and .55 < ay < .79 and (z - _z_fascia(470)) > (ay - .55) * .5: return 'hitam_kilap'
        if z < _z_fascia(515): return 'hitam'
    # --- lampu depan (menyapu ke samping)
    if xm < .48 and ay > .40:
        u = min(xm / .45, 1); zlo = _z_fascia(320) + u * (.86 - _z_fascia(320)); zhi = _z_fascia(232) + u * (.905 - _z_fascia(232))
        if zlo < z < zhi - .02 * (1 - u) and (xm < .45 - (ay - .4) * .0): return 'lampu_kaca' if z < zhi - .03 else 'lampu'
    # --- belakang
    if xm > P - .32 and ay > .50 and _pz(200) < z < _pz(128): return 'belakang'
    if xm > P - .08 and z < _pz(318): return 'hitam'
    if blkg and xm > X_KACA_BLKG[0] - .02 and z > _pz(112) and ay < wr - .02: return 'kaca'
    # --- kaca
    atas_ = n[2] > abs(n[1]) * 1.1
    if (n[0] > .25 or atas_) and abs(n[1]) < .55 and X_KACA_DEPAN[0] + .02 < xm < X_KACA_DEPAN[1] - .03 and ay < wr - .01 and z > zs + .02: return 'kaca'
    samping = abs(n[1]) > .45 and abs(n[1]) > n[2] * .9
    if samping and zs + .03 < z < zt - .055 and xm > _xA(z) + .07 and xm < _px(868) - .02 * (z - zs) * 0:
        if _px(606) < xm < _px(640): return 'hitam_kilap'                                               # pilar B hitam
        if _px(798) < xm < _px(812): return 'hitam_kilap'
        return 'kaca'
    return 'cat'

def _bodi(M, nx=320, NH=90):
    xs = [P * (1 - math.cos(math.pi * i / (nx - 1))) / 2 for i in range(nx)]
    bm = bmesh.new(); rings = []
    def ring3d(xm, sk=1.0, dx=0.0):
        half = _ring(xm, NH); zc = (_interp(BAWAH, xm) + _interp(ATAS, xm)) / 2 * .8 + .1
        full = [(-y, z) for y, z in half] + [(y, z) for y, z in reversed(half[1:-1])]
        return [(P / 2 - xm + dx, y * sk, zc + (z - zc) * sk) for y, z in full]
    K = 28
    seq = [(xs[0], math.cos(math.pi / 2 * k / K), .045 * math.sin(math.pi / 2 * k / K)) for k in range(K, 0, -1)]
    seq += [(x, 1.0, 0.0) for x in xs]
    seq += [(xs[-1], math.cos(math.pi / 2 * k / K), -.035 * math.sin(math.pi / 2 * k / K)) for k in range(1, K + 1)]
    for xm, sk, dx in seq:
        rings.append([bm.verts.new(v) for v in ring3d(xm, max(sk, .02), dx)])
    n = len(rings[0])
    for i in range(len(rings) - 1):
        for j in range(n):
            bm.faces.new((rings[i][j], rings[i][(j + 1) % n], rings[i + 1][(j + 1) % n], rings[i + 1][j]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    slot = ['cat', 'kaca', 'hitam', 'hitam_kilap', 'lampu', 'lampu_kaca', 'belakang']
    for f in bm.faces:
        c = f.calc_center_median(); xm = P / 2 - c.x
        f.material_index = slot.index(_cat_face(min(max(xm, 0), P), c.y, c.z, f.normal))
    me = bpy.data.meshes.new('ayla_bodi'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('ayla_bodi', me); bpy.context.collection.objects.link(o)
    for k in slot: me.materials.append(M[k])
    for p_ in me.polygons: p_.use_smooth = True
    sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = 1; sub.render_levels = 1
    for xr in (X_RD, X_RB):
        bpy.ops.mesh.primitive_cylinder_add(radius=.365, depth=2.2, location=(P / 2 - xr, 0, R_RODA + .02), rotation=(math.pi / 2, 0, 0), vertices=64)
        cut = bpy.context.object; cut.hide_render = True; cut.hide_viewport = True
        bo = o.modifiers.new('roda', 'BOOLEAN'); bo.object = cut; bo.operation = 'DIFFERENCE'; bo.solver = 'EXACT'
        cut.parent = o
        bpy.ops.mesh.primitive_cylinder_add(radius=.36, depth=1.45, location=(P / 2 - xr, 0, R_RODA + .02), rotation=(math.pi / 2, 0, 0), vertices=64, end_fill_type='NOTHING')
        ln = bpy.context.object; ln.data.materials.append(M['hitam']); ln.parent = o
        for p_ in ln.data.polygons: p_.use_smooth = True
    return o

def _kotak(loc, size, m, rot=(0, 0, 0), bevel=0.0, induk=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m)
    if bevel:
        bpy.ops.object.transform_apply(scale=True); b = o.modifiers.new('bv', 'BEVEL'); b.width = bevel; b.segments = 3
        bpy.ops.object.shade_smooth()
    if induk: o.parent = induk
    return o

def _tempel(o, target, jarak=.004):
    """tempelkan objek tipis ke permukaan bodi (shrinkwrap)."""
    sw = o.modifiers.new('sw', 'SHRINKWRAP'); sw.target = target; sw.wrap_method = 'NEAREST_SURFACEPOINT'; sw.offset = jarak; sw.wrap_mode = 'OUTSIDE_SURFACE'
    return o

def _pita(nama, pts, lebar, m, target, induk, jarak=.004):
    """pita tipis mengikuti titik (x,y,z) lalu ditempel ke bodi: garis pintu, lis, dsb."""
    me = bpy.data.meshes.new(nama); bm = bmesh.new(); prev = None
    for i, (x, y, z) in enumerate(pts):
        a = bm.verts.new((x, y, z - lebar / 2)); b = bm.verts.new((x, y, z + lebar / 2))
        if prev: bm.faces.new((prev[0], a, b, prev[1]))
        prev = (a, b)
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nama, me); bpy.context.collection.objects.link(o)
    me.materials.append(m); o.parent = induk; _tempel(o, target, jarak); return o

def _roda(M, x, y, sisi, induk):
    ob = []
    bpy.ops.mesh.primitive_cylinder_add(radius=R_RODA, depth=.175, location=(x, y, R_RODA), rotation=(math.pi / 2, 0, 0), vertices=48)
    ban = bpy.context.object; ban.data.materials.append(M['ban'])
    bpy.ops.object.transform_apply(rotation=True); bv = ban.modifiers.new('bv', 'BEVEL'); bv.width = .05; bv.segments = 5; bpy.ops.object.shade_smooth(); ob.append(ban)
    yy = y + sisi * .088
    bpy.ops.mesh.primitive_cylinder_add(radius=.18, depth=.02, location=(x, yy - sisi * .012, R_RODA), rotation=(math.pi / 2, 0, 0), vertices=48)
    v = bpy.context.object; v.data.materials.append(M['velg_gelap']); ob.append(v)
    bpy.ops.mesh.primitive_torus_add(major_radius=.185, minor_radius=.012, location=(x, yy, R_RODA), rotation=(math.pi / 2, 0, 0))
    v = bpy.context.object; v.data.materials.append(M['velg']); bpy.ops.object.shade_smooth(); ob.append(v)
    for k in range(5):                                                         # 5 palang ganda (velg ADS)
        for d in (-.12, .12):
            a = 2 * math.pi * k / 5 + d
            o = _kotak((x + math.sin(a) * .1, yy, R_RODA + math.cos(a) * .1), (.022, .016, .17), M['velg'], rot=(0, a, 0))
            ob.append(o)
    bpy.ops.mesh.primitive_cylinder_add(radius=.04, depth=.03, location=(x, yy + sisi * .005, R_RODA), rotation=(math.pi / 2, 0, 0), vertices=24)
    v = bpy.context.object; v.data.materials.append(M['krom']); ob.append(v)
    bpy.ops.object.empty_add(location=(x, y, R_RODA)); poros = bpy.context.object; poros.name = 'roda'
    for o in ob: o.parent = poros; o.matrix_parent_inverse = poros.matrix_world.inverted()
    poros.parent = induk
    return poros

def bangun(loc=(0, 0, 0), arah_deg=0.0, warna='#C5081A', nama='ayla'):
    M = bahan(warna)
    bpy.ops.object.empty_add(location=(0, 0, 0)); akar = bpy.context.object; akar.name = nama
    bodi = _bodi(M); bodi.parent = akar
    X = lambda xm: P / 2 - xm                                                   # jarak dari ujung depan -> x lokal
    ys = lambda xm, dz=0: _lebar(xm)
    # garis pintu & handle (kedua sisi)
    for s in (-1, 1):
        for x0, ztop, zbot in ((_px(318), _interp(BAHU, _px(318)) - .01, _pz(355)), (_px(625), _interp(ATAS, _px(625)) - .03, _pz(358))):
            pts = [(X(x0 + (z - zbot) * (-.18 if x0 < 1 else .0)), s * .9, z) for z in [zbot + (ztop - zbot) * i / 12 for i in range(13)]]
            _pita('garis', pts, .007, M['hitam'], bodi, akar)
        _pita('garis', [(X(_px(880) - .14 * (1 - i / 12) ** 2), s * .9, _pz(320) + (_pz(108) - _pz(320)) * i / 12) for i in range(13)], .007, M['hitam'], bodi, akar)
        for xm in (_px(570), _px(840)):
            _kotak((X(xm), s * (_lebar(xm) + .012), _pz(182)), (.15, .02, .03), M['cat'], bevel=.008, induk=akar)
        # list kaca (krom tipis) & pilar hitam
        for (x0, x1) in JENDELA:
            z0 = _interp(BAHU, (x0 + x1) / 2)
        # side skirt hitam + stiker ADS
        sk = _kotak((X((_px(300) + _px(820)) / 2), s * .835, .235), (_px(820) - _px(300), .05, .1), M['hitam'], bevel=.02, induk=akar)
        bpy.ops.object.text_add(location=(X(_px(735)), s * .862, .238), rotation=(math.pi / 2, 0, 0 if s < 0 else math.pi)); tx = bpy.context.object
        tx.data.body = 'ADS'; tx.data.size = .07; tx.data.extrude = .002; tx.data.align_x = 'CENTER'; tx.data.align_y = 'CENTER'
        tx.data.materials.append(M['putih']); tx.parent = akar
        _kotak((X(_px(700)), s * .861, .205), (.42, .004, .008), M['merah_garis'], induk=akar)
        # spion
        xm = _px(345); zs = _interp(BAHU, xm)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.1, location=(X(xm) - .03, s * (_lebar(xm) + .05), zs + .06), segments=24, ring_count=12)
        sp = bpy.context.object; sp.scale = (.75, .9, .58); sp.data.materials.append(M['cat']); bpy.ops.object.shade_smooth(); sp.parent = akar
        _kotak((X(xm) + .02, s * (_lebar(xm) - .01), zs + .03), (.09, .08, .05), M['hitam'], bevel=.01, induk=akar)
        # lis spakbor hitam (ADS)
        for xr in (X_RD, X_RB):
            pts = [(X(xr) + math.cos(a) * .39, s * .9, R_RODA + .02 + math.sin(a) * .39) for a in [math.radians(15 + 150 * i / 20) for i in range(21)]]
            _pita('lis', pts, .035, M['hitam'], bodi, akar, .003)
    # emblem polos + plat AYLA
    _kotak((X(.035), 0, _z_fascia(268)), (.03, .8, .012), M['krom'], induk=akar)                  # lis krom atas gril
    bpy.ops.mesh.primitive_cylinder_add(radius=.06, depth=.02, location=(X(.0) - .01, 0, _z_fascia(305)), rotation=(0, math.pi / 2, 0), vertices=32)
    em = bpy.context.object; em.scale = (1, 1.4, 1); em.data.materials.append(M['krom']); em.parent = akar
    for xm, z, s_ in ((-.035, _z_fascia(420), 1), (P + .01, _pz(262), -1)):
        pl = _kotak((X(xm) + s_ * .015, 0, z), (.012, .36, .11), M['hitam_kilap'], bevel=.006, induk=akar)
        bpy.ops.object.text_add(location=(X(xm) + s_ * .023, 0, z), rotation=(math.pi / 2, 0, math.pi / 2 if s_ > 0 else -math.pi / 2)); tx = bpy.context.object
        tx.data.body = 'AYLA'; tx.data.size = .06; tx.data.extrude = .001; tx.data.align_x = 'CENTER'; tx.data.align_y = 'CENTER'
        tx.data.materials.append(M['putih']); tx.parent = akar
    # bumper bawah hitam depan/belakang + spoiler atap
    sp = _kotak((X(_px(985)), 0, _pz(18)), (.3, 1.05, .05), M['cat'], rot=(0, -.12, 0), bevel=.02, induk=akar)
    _kotak((X(_px(1030)), 0, _pz(26)), (.03, .5, .02), M['belakang'], induk=akar)              # lampu rem atas
    roda = [_roda(M, X(xr), s * .7, s, akar) for xr in (X_RD, X_RB) for s in (-1, 1)]
    akar.location = loc; akar.rotation_euler = (0, 0, math.radians(arah_deg))
    akar['roda'] = [r.name for r in roda]
    return akar

def putar_roda(akar, sudut):
    for o in akar.children_recursive:
        if o.name.startswith('roda') and o.type == 'EMPTY': o.rotation_euler = (0, sudut, 0)

# ---------------------------------------------------------------- uji: 4 sudut
if __name__ == '__main__' and 'uji' in sys.argv:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    nt = w.node_tree; sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'NISHITA'; sky.sun_elevation = math.radians(40); sky.sun_rotation = math.radians(210)
    nt.links.new(sky.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = .12
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(45), 0, math.radians(30))); bpy.context.object.data.energy = 2.2
    bpy.ops.mesh.primitive_plane_add(size=40); lt = bpy.context.object; lt.data.materials.append(_mat('lantai', (.55, .56, .58), rough=.6))
    mobil = bangun()
    bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 50
    sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SAMPEL', 24)); sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 900, 600; sc.view_settings.view_transform = 'Standard'
    out = os.path.join(os.path.dirname(HERE), 'plate3d', 'ayla_uji')
    sudut = dict(depan34=(35, 13), samping=(90, 3), depan=(0, 6), belakang34=(150, 13))
    for k, (az, el) in sudut.items():
        a, e, r = math.radians(az), math.radians(el), 9.0
        cam.location = (r * math.cos(a) * math.cos(e), -r * math.sin(a) * math.cos(e), .7 + r * math.sin(e))
        d = Vector((0, 0, .7)) - cam.location; cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = f'{out}_{k}.png'; bpy.ops.render.render(write_still=True)
