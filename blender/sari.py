"""Sari 3D: kepala dipahat dari SDF, kelopak & bulu mata, rambut per gumpalan, sweater rajut."""
from lib import *
import random

EX, EY, EZ, ER = 0.36, -0.62, -0.02, 0.30


def head_sdf(P):
    Q = P.copy()
    Q[..., 0] = np.abs(Q[..., 0])
    d = ell(Q, (0, 0.1, 0.2), (0.95, 0.98, 0.98))
    d = smin(d, ell(Q, (0, -0.16, -0.40), (0.58, 0.64, 0.56)), 0.36)
    d = smin(d, ell(Q, (0.40, -0.50, -0.33), (0.29, 0.29, 0.24)), 0.22)
    d = smin(d, ell(Q, (0, -0.60, -0.84), (0.17, 0.16, 0.12)), 0.26)
    # rongga mata dangkal
    d = smax(d, -ell(Q, (EX, -1.08, 0.0), (0.27, 0.24, 0.2)), 0.16)
    # kelopak = bola, lalu bukaan mata
    d = smin(d, ell(Q, (EX, EY, EZ), (ER + .035,) * 3), 0.10)
    op = ell(Q, (EX + 0.005, -0.98, EZ - 0.005), (0.236, 0.34, 0.196))
    d = smax(d, -op, 0.035)
    # hidung
    d = smin(d, cap(Q, (0, -0.90, 0.06), (0, -0.985, -0.24), 0.035, 0.055), 0.16)
    d = smin(d, ell(Q, (0, -1.0, -0.265), (0.075, 0.075, 0.062)), 0.07)
    d = smin(d, ell(Q, (0.062, -0.945, -0.285), (0.045, 0.05, 0.036)), 0.05)
    # bibir
    up = poly(Q, [(0, -0.945, -0.532), (0.05, -0.945, -0.518), (0.115, -0.905, -0.532), (0.185, -0.845, -0.528)], [0.034, 0.038, 0.030, 0.010])
    lo = poly(Q, [(0, -0.925, -0.598), (0.08, -0.910, -0.590), (0.15, -0.870, -0.562), (0.19, -0.842, -0.535)], [0.046, 0.042, 0.026, 0.008])
    d = smin(d, up, 0.045)
    d = smin(d, lo, 0.045)
    gr = poly(Q, [(0, -0.985, -0.562), (0.06, -0.975, -0.556), (0.13, -0.925, -0.548), (0.215, -0.845, -0.512)], [0.016, 0.015, 0.013, 0.012])
    d = smax(d, -gr, 0.022)
    # telinga
    d = smin(d, ell(Q, (0.93, 0.08, -0.12), (0.09, 0.16, 0.22)), 0.06)
    d = smax(d, -ell(Q, (1.04, 0.02, -0.10), (0.07, 0.10, 0.14)), 0.05)
    # leher
    d = smin(d, cap(Q, (0, 0.16, -0.7), (0, 0.24, -1.75), 0.285, 0.33), 0.12)
    return d


def skin_mat():
    """Kulit + 'foundation berubah': batas x bergerak (node value 'wipe'), sisi kanan jadi gelap/oranye belang."""
    m = mat("skin", "#F3C3A6", rough=0.42, sss=0.22, sss_s=0.10, coat=0.12, spec=0.45)
    t, l = m.node_tree.nodes, m.node_tree.links
    col = t.new("ShaderNodeAttribute"); col.attribute_name = "Col"
    dark = t.new("ShaderNodeAttribute"); dark.attribute_name = "Dark"
    tc = t.new("ShaderNodeTexCoord")
    sep = t.new("ShaderNodeSeparateXYZ")
    l.new(tc.outputs["Object"], sep.inputs[0])
    wipe = t.new("ShaderNodeValue"); wipe.name = "wipe"; wipe.outputs[0].default_value = 2
    nz = t.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 5.5; nz.inputs["Detail"].default_value = 5
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    sub = t.new("ShaderNodeMath"); sub.operation = "SUBTRACT"
    l.new(sep.outputs["X"], sub.inputs[0]); l.new(wipe.outputs[0], sub.inputs[1])
    mr = t.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -0.012; mr.inputs[2].default_value = 0.012
    l.new(sub.outputs[0], mr.inputs[0])
    # belang oranye
    ramp = t.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[0].color = (0.62, 0.62, 0.62, 1)
    ramp.color_ramp.elements[1].position = 0.65; ramp.color_ramp.elements[1].color = (1.12, 1.0, 0.92, 1)
    l.new(nz.outputs[0], ramp.inputs[0])
    mul = t.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 0.55
    l.new(dark.outputs["Color"], mul.inputs[6]); l.new(ramp.outputs[0], mul.inputs[7])
    mx = t.new("ShaderNodeMix"); mx.data_type = "RGBA"
    l.new(mr.outputs[0], mx.inputs[0]); l.new(col.outputs["Color"], mx.inputs[6]); l.new(mul.outputs[2], mx.inputs[7])
    l.new(mx.outputs[2], bsdf(m).inputs["Base Color"])
    # pori halus
    n2 = t.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 90
    l.new(tc.outputs["Object"], n2.inputs["Vector"])
    b = t.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.05; b.inputs["Distance"].default_value = 0.01
    l.new(n2.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], bsdf(m).inputs["Normal"])
    # garis cahaya di batas
    ab = t.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; l.new(sub.outputs[0], ab.inputs[0])
    ln = t.new("ShaderNodeMapRange"); ln.inputs[1].default_value = 0.0; ln.inputs[2].default_value = 0.022; ln.inputs[3].default_value = 1; ln.inputs[4].default_value = 0
    l.new(ab.outputs[0], ln.inputs[0])
    bsdf(m).inputs["Emission Color"].default_value = (1, .93, .8, 1)
    l.new(ln.outputs[0], bsdf(m).inputs["Emission Strength"])
    return m


def g3(v, c, s):
    q = (v - np.array(c)) / np.array(s)
    return np.exp(-(q * q).sum(1))


def build(step=0.018, top="#B9A6EE", hair="#2C1712", seed=3):
    rnd = random.Random(seed)
    root = empty("sari")
    bodyr = empty("bodyr", (0, 0, 0.2), root)
    neck = empty("neck", (0, 0.15, -0.95), root)   # poros kepala
    hd = empty("headroot", (0, -0.15, 0.95), neck)
    v, f = march(head_sdf, (-1.15, -1.2, -1.8), (1.15, 1.25, 1.3), step)
    sk = skin_mat()
    H = mesh("head", v, f, sk, hd)
    sm = H.modifiers.new("s", "CORRECTIVE_SMOOTH") if False else None
    # warna per titik
    ax = v.copy(); ax[:, 0] = np.abs(ax[:, 0])
    base = np.tile(np.array(lin("#F6CDB2")[:3]), (len(v), 1))
    drk = np.tile(np.array(lin("#A9714F")[:3]), (len(v), 1))
    bl = g3(ax, (0.50, -0.74, -0.30), (0.20, 0.3, 0.13))[:, None]
    nose = g3(ax, (0, -1.04, -0.27), (0.08, 0.1, 0.07))[:, None] * 0.35
    k = np.clip(bl * 0.72 + nose, 0, 1)
    base = base * (1 - k) + np.array(lin("#F0798A")[:3]) * k
    drk = drk * (1 - k * 0.35) + np.array(lin("#8C3B2E")[:3]) * k * 0.35
    # bibir
    up = poly(ax[None], [(0, -0.945, -0.532), (0.05, -0.945, -0.518), (0.115, -0.905, -0.532), (0.185, -0.845, -0.528)], [0.034, 0.038, 0.030, 0.012])[0]
    lo = poly(ax[None], [(0, -0.925, -0.598), (0.08, -0.910, -0.590), (0.15, -0.870, -0.562), (0.19, -0.842, -0.535)], [0.046, 0.042, 0.026, 0.010])[0]
    lp = np.clip(1 - (np.minimum(up, lo) - 0.004) / 0.012, 0, 1)[:, None]
    base = base * (1 - lp) + np.array(lin("#DE5A70")[:3]) * lp
    drk = drk * (1 - lp) + np.array(lin("#8E3A38")[:3]) * lp
    vcol(H, base, "Col"); vcol(H, drk, "Dark")
    # ekspresi: shape key senyum & cemas
    H.shape_key_add(name="Basis")
    def key(name, fn):
        kb = H.shape_key_add(name=name)
        w = v + fn(ax, np.sign(v[:, :1]))
        kb.data.foreach_set("co", w.astype(np.float32).ravel())
        return kb
    cor = lambda a: g3(a, (0.20, -0.86, -0.53), (0.10, 0.2, 0.10))[:, None]
    chk = lambda a: g3(a, (0.44, -0.8, -0.38), (0.2, 0.3, 0.16))[:, None]
    smile = key("smile", lambda a, s: cor(a) * np.array([[0.03, 0.02, 0.055]]) * np.c_[s, np.ones_like(s), np.ones_like(s)] + chk(a) * np.array([[0, -0.03, 0.035]]))
    sad = key("sad", lambda a, s: cor(a) * np.array([[-0.035, 0, -0.085]]) * np.c_[s, np.ones_like(s), np.ones_like(s)] + g3(a, (0, -0.95, -0.58), (0.08, 0.2, 0.06))[:, None] * np.array([[0, -0.01, 0.03]]))

    # mata
    wm = mat("sclera", "#FFFDFB", rough=0.12, coat=1.0, sss=0.1, sss_s=0.04)
    im = mat("iris", "#5A2C17", rough=0.18, coat=1.0)
    t, l = im.node_tree.nodes, im.node_tree.links
    tc = t.new("ShaderNodeTexCoord"); sep = t.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sep.inputs[0])
    vl = t.new("ShaderNodeCombineXYZ"); l.new(sep.outputs[0], vl.inputs[0]); l.new(sep.outputs[2], vl.inputs[2])
    ln = t.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(vl.outputs[0], ln.inputs[0])
    rp = t.new("ShaderNodeValToRGB"); mrr = t.new("ShaderNodeMapRange"); mrr.inputs[2].default_value = 0.178
    l.new(ln.outputs["Value"], mrr.inputs[0]); l.new(mrr.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (0.004, 0.002, 0.003, 1)
    e[1].position, e[1].color = 1.0, lin("#1A0A08")
    for p, c in ((0.44, "#0A0405"), (0.52, "#3E1C10"), (0.72, "#8A4A28"), (0.86, "#5A2C18")):
        q = e.new(p); q.color = lin(c)
    # bagian bawah iris lebih terang
    gz = t.new("ShaderNodeMapRange"); gz.inputs[1].default_value = 0.13; gz.inputs[2].default_value = -0.15; gz.inputs[3].default_value = 0.45; gz.inputs[4].default_value = 1.7
    l.new(sep.outputs[2], gz.inputs[0])
    mm = t.new("ShaderNodeVectorMath"); mm.operation = "SCALE"; l.new(rp.outputs[0], mm.inputs[0]); l.new(gz.outputs[0], mm.inputs["Scale"])
    l.new(mm.outputs[0], bsdf(im).inputs["Base Color"])
    hl = mat("hl", "#FFFFFF", emit=2.2)
    lash = mat("lash", "#120808", rough=0.5)
    lidm = mat("lid", "#EDB39C", rough=0.45, sss=0.2, sss_s=0.08)
    eyes, lids, brows = [], [], []
    for s in (-1, 1):
        ec = empty("eye", (s * EX, EY, EZ), hd)
        sphere("sclera", ER, m=wm, parent=ec, seg=64)
        gaze = empty("gaze", (0, 0, 0), ec)
        # iris = topi bola sedikit lebih besar
        n1, n2 = 14, 64
        vv, ff = [(0, -(ER + .012), 0)], []
        am = 0.63
        for i in range(1, n1 + 1):
            a = am * i / n1
            rr = ER + .012 * (1 - (i / n1) ** 4)
            vv += [(rr * math.sin(a) * math.cos(b), -rr * math.cos(a), rr * math.sin(a) * math.sin(b)) for b in np.linspace(0, 2 * math.pi, n2, endpoint=False)]
        ff += [(0, 1 + (j + 1) % n2, 1 + j) for j in range(n2)]
        for i in range(n1 - 1):
            ff += [(1 + i * n2 + j, 1 + i * n2 + (j + 1) % n2, 1 + (i + 1) * n2 + (j + 1) % n2, 1 + (i + 1) * n2 + j) for j in range(n2)]
        mesh("iris", vv, ff, im, gaze)
        sphere("h1", 0.040, (0.062, -ER - .000, 0.075), hl, ec, (1, .35, 1), 24)
        sphere("h2", 0.018, (-0.058, -ER - .004, -0.070), hl, ec, (1, .35, 1), 16)
        # kelopak atas berputar
        lid = empty("lid", (0, 0, 0), ec)
        R = ER + 0.018
        vv, ff = [], []
        A, B = 20, 40
        for i in range(A + 1):
            th = math.radians(-2 + 92 * i / A)       # dari tepi depan ke belakang-atas
            for j in range(B + 1):
                ph = math.radians(-90 + 180 * j / B)
                d_ = Vector((math.sin(ph), -math.cos(ph) * math.cos(th), math.cos(ph) * math.sin(th)))
                vv.append(d_ * R)
        for i in range(A):
            ff += [(i * (B + 1) + j, i * (B + 1) + j + 1, (i + 1) * (B + 1) + j + 1, (i + 1) * (B + 1) + j) for j in range(B)]
        mesh("lidm", vv, ff, lidm, lid)
        # garis bulu mata mengikuti bukaan atas
        fx = lambda a: (0.232 * math.cos(a) * 1.02, 0.196 * math.sin(a) * 1.0)
        pts, rs = [], []
        for i in range(13):
            a = math.radians(8 + (178 - 8) * i / 12)
            x, z = fx(a)
            x *= s
            y = -math.sqrt(max(0, (ER + .034) ** 2 - x * x - z * z))
            pts.append((x, y - .006, z)); rs.append(0.55 + 0.7 * math.sin(math.pi * i / 12) ** .6 + (0.35 if i < 5 else 0))
        ln_ = tube("lash", pts, 0.0165, lash, ec, rs)
        for k_, a in enumerate((10, 26, 44, 64)):
            x, z = fx(math.radians(a)); x *= s
            y = -math.sqrt(max(0, (ER + .034) ** 2 - x * x - z * z)) - .006
            L_ = 0.105 - k_ * 0.014
            q = math.radians(a * .75 + 8)
            tube("l", [(x, y, z), (x + s * L_ * .55 * math.cos(q), y - .035, z + L_ * .45 * math.sin(q)), (x + s * L_ * math.cos(q), y - .035, z + L_ * math.sin(q) + .02)], 0.013, lash, ec, [.9, .6, .08])
        # alis
        bp = empty("brow", (s * EX, -0.93, 0.375), hd)
        pts = [(s * (-0.17), -0.035, -0.02), (s * (-0.06), -0.03, 0.035), (s * 0.08, 0.03, 0.045), (s * 0.20, 0.13, -0.02)]
        tube("browm", pts, 0.026, mat("browm", "#3A1F18", rough=0.7), bp, [.45, 1.1, .9, .2])
        eyes.append(gaze); lids.append(lid); brows.append(bp)
        # anting mutiara
        sphere("pearl", 0.062, (s * 0.985, 0.02, -0.40), mat("pearl", "#FFF6F0", rough=0.15, coat=1, sss=0.3), hd, seg=32)

    # ---------------------------------------------------------- rambut
    hm = mat("hair", hair, rough=0.34, coat=0.25, spec=0.6)
    bsdf(hm).inputs["Anisotropic"].default_value = 0.6
    hm2 = mat("hair2", "#4A271B", rough=0.34, coat=0.25, spec=0.6)
    def scalp(P):
        Q = P.copy(); Q[..., 0] = np.abs(Q[..., 0])
        d = ell(Q, (0, 0.12, 0.21), (1.0, 1.02, 1.03))
        d = smin(d, ell(Q, (0, 0.45, -0.7), (0.78, 0.5, 1.0)), 0.3)
        # buka muka: garis rambut
        fc = ell(Q, (0, -1.0, -0.22), (0.86, 0.80, 1.02))
        return smax(d, -fc, 0.05)
    v2, f2 = march(scalp, (-1.15, -1.1, -1.8), (1.15, 1.25, 1.35), 0.035)
    mesh("scalp", v2, f2, hm, hd)
    C = np.array((0, 0.12, 0.21))
    def strand(s, a, y0, lay, r, mm, ln):
        """s sisi, a azimut (0 depan, 180 belakang), y0 posisi akar di belahan"""
        R = np.array((1.02, 1.04, 1.05)) + lay
        d0 = np.array((s * -0.012, y0, 0)); d0[2] = math.sqrt(max(0.02, 1 - y0 * y0))
        d1 = np.array((s * math.sin(a), -math.cos(a), -0.12)); d1 /= np.linalg.norm(d1)
        pts, rad = [], []
        w = math.acos(np.clip(d0 @ d1, -1, 1))
        N = 7
        for i in range(N):
            u = i / (N - 1)
            q = (math.sin((1 - u) * w) * d0 + math.sin(u * w) * d1) / math.sin(w)
            lift = 0.05 * math.sin(math.pi * min(1, u * 1.6))
            pts.append(C + q * (R + lift))
            rad.append(0.45 + 0.55 * min(1, u * 3))
        last = pts[-1]
        jit = rnd.uniform(-.05, .05)
        fr = max(0, 1 - a / math.radians(100))  # 1 = depan
        for i in range(1, 9):
            u = i / 8
            z = last[2] - ln * u
            wav = 0.055 * math.sin(u * 7.5 + a * 2 + jit * 9)
            x = last[0] * (1 + 0.06 * math.sin(u * math.pi) - 0.10 * u) + s * wav * .6 + s * .10 * max(0, u - .5)
            y = last[1] * (1 - 0.15 * u) - (0.42 * fr + .02) * u ** 1.2 + wav * .5 + (0.05 if fr < .1 else 0)
            pts.append(np.array((x, y, z)))
            rad.append(1.0 - 0.12 * u if i < 7 else (0.62 if i == 7 else 0.12))
        return tube("st", pts, r, mm, hd, rad, res=5)
    for s in (-1, 1):
        n = 26
        for i in range(n):
            u = i / (n - 1)
            a = math.radians(62 + 116 * u)
            y0 = -0.80 + 1.35 * u
            strand(s, a, y0, 0.0 + rnd.uniform(0, .02), 0.092, hm if i % 4 else hm2, 2.2 + rnd.uniform(-.12, .12))
        for i in range(17):
            u = i / 16
            a = math.radians(60 + 111 * u) + rnd.uniform(-.03, .03)
            strand(s, a, -0.83 + 1.3 * u, 0.055, 0.05, hm2 if i % 3 == 0 else hm, 2.15 + rnd.uniform(-.2, .2))
        for i in range(12):
            a = math.radians(70 + 75 * rnd.random())
            strand(s, a, rnd.uniform(-.8, .1), 0.09, 0.017, hm2, 2.1 + rnd.uniform(-.3, .3))

    # ---------------------------------------------------------- badan
    def body(P):
        Q = P.copy(); Q[..., 0] = np.abs(Q[..., 0])
        d = ell(Q, (0, 0.30, -2.75), (0.98, 0.62, 1.15))
        d = smin(d, cap(Q, (0.2, 0.30, -1.82), (1.02, 0.34, -2.12), 0.24, 0.30), 0.35)
        d = smin(d, cap(Q, (1.05, 0.34, -2.15), (1.32, 0.18, -3.4), 0.31, 0.27), 0.16)
        d = smin(d, ell(Q, (0.36, -0.12, -2.72), (0.40, 0.34, 0.36)), 0.35)
        return d
    v3, f3 = march(body, (-1.75, -.7, -3.9), (1.75, 1.05, -1.4), 0.035)
    kn = mat("knit", top, rough=0.85, sheen=0.7)
    t, l = kn.node_tree.nodes, kn.node_tree.links
    tc = t.new("ShaderNodeTexCoord")
    w1 = t.new("ShaderNodeTexWave"); w1.inputs["Scale"].default_value = 5.5; w1.inputs["Distortion"].default_value = 1.2; w1.inputs["Detail Scale"].default_value = 3
    w2 = t.new("ShaderNodeTexWave"); w2.bands_direction = "Z"; w2.inputs["Scale"].default_value = 11
    l.new(tc.outputs["Object"], w1.inputs[0]); l.new(tc.outputs["Object"], w2.inputs[0])
    ad = t.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = 0.45
    l.new(w2.outputs[1], ad.inputs[0]); l.new(w1.outputs[1], ad.inputs[2])
    b = t.new("ShaderNodeBump"); b.inputs["Strength"].default_value = 0.55; b.inputs["Distance"].default_value = 0.035
    l.new(ad.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], bsdf(kn).inputs["Normal"])
    mesh("body", v3, f3, kn, bodyr)
    ring = [(0.41 * math.cos(a), 0.22 + 0.38 * math.sin(a), -1.62 + 0.10 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
    tube("collar", ring, 0.105, kn, bodyr, cyc=True)
    return dict(root=root, neck=neck, head=H, eyes=eyes, lids=lids, brows=brows, smile=smile, sad=sad, skin=sk, wipe=sk.node_tree.nodes["wipe"].outputs[0])


def pose(S, t, look=(0, 0), nod=0.0, turn=0.0, tilt=0.0, smile=0.0, sad=0.0, brow=0.0, lid=0.0):
    """look dalam radian; brow + = naik/cemas; lid 0 terbuka..1 tutup"""
    S["neck"].rotation_euler = (nod, tilt, turn)
    ph = (t + 1.9) % 2.9
    bl = math.sin(ph / .17 * math.pi) if ph < .17 else 0
    c = max(lid, bl)
    for e in S["eyes"]:
        e.rotation_euler = (look[1], 0, look[0])
    for d in S["lids"]:
        d.rotation_euler = (math.radians(-20 + 58 * c), 0, 0)
    for i, b in enumerate(S["brows"]):
        s = -1 if i == 0 else 1
        b.rotation_euler = (0, s * 0.30 * sad, 0)
        b.location.z = 0.375 + brow * .06
    S["smile"].value, S["sad"].value = smile, sad
