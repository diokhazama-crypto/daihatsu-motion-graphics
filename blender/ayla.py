"""Daihatsu Ayla 1.2 R ADS (bodi luar). +Y depan, +X kanan, Z atas, meter. Titik nol: tengah jarak sumbu roda.
Bodi = satu permukaan implisit halus; tiap panel = poligon 2D yang diproyeksikan ke permukaan itu."""
from lib import *
import car as GM
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.ndimage import gaussian_filter1d

AF, AR, RW = 1.2625, -1.2625, .292
def smooth(x, y, sig):
    x, y = np.array(x, float), np.array(y, float); o = np.argsort(x); x, y = x[o], y[o]
    t = np.arange(x[0] - .4, x[-1] + .4, .004); p = PchipInterpolator(x, y); v = p(np.clip(t, x[0], x[-1])) + np.where(t < x[0], (t - x[0]) * p(x[0], 1), 0) + np.where(t > x[-1], (t - x[-1]) * p(x[-1], 1), 0)
    c = CubicSpline(t, gaussian_filter1d(v, sig / .004, mode="nearest")); return lambda q: c(np.clip(q, t[0], t[-1]))
S_ = lambda a, b, t: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(np.clip((t - a) / (b - a), 0, 1))
# titik-titik kurva; dikoreksi oleh ayla_shape.json (hasil pencocokan dengan foto asli)
Q = dict(
    zx=[2.1, 1.95, 1.8, 1.55, 1.3, 1.10, 1.02, .90, .60, .33, .18, 0, -.3, -.7, -1.1, -1.5, -1.8], zc=[.70, .800, .868, .935, .985, 1.018, 1.045, 1.115, 1.287, 1.428, 1.468, 1.492, 1.508, 1.507, 1.486, 1.440, 1.395],
    wx=[.1, .2, .32, .45, .58, .70, .80, .88, .94, .98, 1.10, 1.25, 1.40, 1.55], wz=[.765, .785, .803, .812, .822, .830, .829, .818, .800, .780, .731, .668, .600, .525],
    fx=[.1, .2, .30, .42, .58, .68, .76, .84, .95], yf=[1.90, 1.945, 1.972, 1.985, 1.985, 1.972, 1.945, 1.885, 1.74],
    rx=[.1, .22, .34, .46, .56, .62, .72, .86, .95, 1.0, 1.15, 1.35, 1.5], yr=[-1.67, -1.715, -1.745, -1.762, -1.758, -1.735, -1.722, -1.712, -1.694, -1.668, -1.592, -1.490, -1.415],
    c=[.055, .085, .050, .060, .045, .050, .135, .05, .075, .045, 0., 0., 0., 0.])
import json as _j
_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ayla_shape.json")
if os.path.exists(_f): Q.update(_j.load(open(_f)))
def curves():
    global zc, wz, yf, yr, CO
    zc = smooth(Q["zx"], Q["zc"], .050); wz = smooth(Q["wx"], Q["wz"], .016); yf = smooth(Q["fx"], Q["yf"], .020); yr = smooth(Q["rx"], Q["yr"], .014); CO = Q["c"]
curves()
belt = lambda y: .072 * S_(.9, -1.15, y)

def topz(x, y):
    a = np.abs(x); hood = S_(1.0, 1.15, y); ws = S_(1.08, .9, y) * S_(.1, .35, y)
    rx = np.interp(y, [1.15, 1.35, 1.51, 1.70, 1.85, 1.95], [.58, .522, .445, .392, .35, .31]); ridge = .018 * S_(rx + .045, rx - .045, a) * hood * S_(2.0, 1.75, y)
    return zc(y) - (CO[0] * hood + CO[1] * ws + CO[2] * (1 - hood) * (1 - ws)) * (a / .72) ** 2.2 + ridge
def sidex(y, z):
    up = S_(.86, 1.02, z); w = wz(z - belt(y) * up)
    ry = np.clip((-.75 - y) / 1.0, 0, 1.2) ** 2
    w = w - CO[3] * np.clip((y - .95) / 1.0, 0, 1.2) ** 2 - CO[4] * ry - CO[5] * ry * up + CO[10] * S_(-1.2, -1.7, y) * np.exp(-((z - .40) / .17) ** 2) + CO[11] * S_(1.45, 1.9, y) * np.exp(-((z - .40) / .17) ** 2) + CO[12] * S_(-1.2, -1.65, y) * np.exp(-((z - .88) / .10) ** 2)
    w = w + .020 * np.exp(-((y - AF) / .36) ** 2 - ((z - .60) / .17) ** 2) + .030 * np.exp(-((y - AR) / .40) ** 2 - ((z - .64) / .17) ** 2)       # fender menggembung
    cz = .80 + .045 * S_(1.5, -1.5, y); d = z - cz; w = w + .011 * np.exp(-np.abs(d) / .05) * (1 - np.exp(-(d / .008) ** 2) * .25)                   # garis karakter
    return w - .012 * np.exp(-((z - .46) / .085) ** 2) * S_(1.0, .6, y) * S_(-.95, -.55, y)
def fronty(x, z): a = np.abs(x) / .80; return yf(z) - CO[6] * a ** 2.6 - CO[7] * a ** 8
def reary(x, z): a = np.abs(x) / .78; return yr(z) + (CO[8] + CO[13] * S_(.95, 1.2, z)) * a ** 2.6 + CO[9] * a ** 8
def smax(a, b, k): m = np.maximum(a, b); return m + k * np.log1p(np.exp(-np.abs(a - b) / k))
def G(x, y, z):
    e = .004; st = (topz(x, y + e) - topz(x, y - e)) / (2 * e); sf = (yf(z + e) - yf(z - e)) / (2 * e); sr = (yr(z + e) - yr(z - e)) / (2 * e)
    sd = (np.abs(x) - sidex(y, z)) * .95; tp = (z - topz(x, y)) / np.sqrt(1 + st ** 2); fr = (y - fronty(x, z)) / np.sqrt(1 + sf ** 2); re = (reary(x, z) - y) / np.sqrt(1 + sr ** 2)
    return smax(smax(smax(sd, tp, .016), fr, .022), re, .018)
def root(f, lo, hi):
    lo, hi = lo * 1., hi * 1.
    for _ in range(23): m = (lo + hi) / 2; i = f(m) < 0; lo = np.where(i, m, lo); hi = np.where(i, hi, m)
    return lo
fl3 = lambda *a: [np.atleast_1d(np.asarray(v, float)) for v in a]
SC = None; HND = ((-.066, .898), (-.980, .938))
def warp(P):
    """lekuk tajam (bumper depan/belakang): geser sepanjang normal mendatar, sama untuk semua proyeksi"""
    global SC
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; amt = np.zeros(len(P))
    f = y > 1.55
    if f.any():
        import shapely
        if SC is None: SC = LineString([tuple(q) for q in foto("scoop", raw=1)[:5][:, [0, 2]]] )
        pts = shapely.points(x, z); d = shapely.distance(SC, pts); ln = np.array(SC.coords); o = np.argsort(ln[1:3, 0]); zt = np.interp(x, [.308, .40, .44, .70, .72], [.43, .549, .590, .598, .585]); inside = (z < zt) & (x > .30)
        amt += np.where(f & inside, -.042 * S_(0, .026, d) * S_(.30, .43, z) * S_(.735, .69, x) * S_(.33, .58, x), 0)
        amt += np.where(f, .020 * S_(.34, .24, z) * S_(.45, .62, x), 0)
    b = y < -1.35
    if b.any():
        xr = .345 + (z - .321) * .27; rec = S_(xr + .016, xr - .016, x) * S_(.494, .474, z); zl = .385 + .10 * (x - .5) + .10 * np.clip(-1.70 - y, -.5, 0) * -1
        fl = np.clip((zl - z) / .055, 0, 1) ** .8 * S_(.38, .52, x + .35 * (z - .39)) * S_(.745, .60, x)
        amt += np.where(b, -.030 * rec + .022 * fl + .008 * S_(.79, .715, z) * S_(.58, .46, x) * S_(-1.5, -1.62, y), 0)
    c = (x > .6) & (z > .8) & (z < 1.0) & (y > -1.1) & (y < .05)
    if c.any():
        for hy, hz in HND: amt -= np.where(c, .022 * S_(.056, .014, np.hypot((y - hy + .008) * .95, z - hz)), 0)
    k = np.abs(amt) > 1e-6
    if k.any():
        e = .004; q = P[k]; gx = G(q[:, 0] + e, q[:, 1], q[:, 2]) - G(q[:, 0] - e, q[:, 1], q[:, 2]); gy = G(q[:, 0], q[:, 1] + e, q[:, 2]) - G(q[:, 0], q[:, 1] - e, q[:, 2]); n = np.hypot(gx, gy) + 1e-9; P = P.copy(); P[k, 0] += gx / n * amt[k]; P[k, 1] += gy / n * amt[k]
    return P
def SIDE(s=1):
    def f(y, z):
        y, z = fl3(y, z); x = root(lambda m: G(m, y, z), 0 * y, 0 * y + 1.); P = warp(np.stack([x, y, z], 1)); P[:, 0] *= s; return P
    return f
def TOP(x, y): x, y = fl3(x, y); z = root(lambda m: G(x, y, m), 0 * x + .55, 0 * x + 1.7); return np.stack([x, y, z], 1)
def FRONT0(x, z): x, z = fl3(x, z); y = root(lambda m: G(x, m, z), 0 * x + .9, 0 * x + 2.2); return np.stack([x, y, z], 1)
def REAR0(x, z): x, z = fl3(x, z); y = -root(lambda m: G(x, -m, z), 0 * x + .9, 0 * x + 2.); return np.stack([x, y, z], 1)
def FRONT(x, z): return warp(FRONT0(x, z))
def REAR(x, z): return warp(REAR0(x, z))
def foto(name, pts=None, raw=0):      # piksel foto -> titik 3D di permukaan bodi (x dibuat positif)
    from ayla_foto import L
    k, u = L[name] if pts is None else (name, pts); c = Q["foto"][k]; u = np.array(u, float); p = np.array(c["p"])
    r = np.stack([(u[:, 0] - 750) / c["f"], (u[:, 1] - 1000) / c["f"], np.ones(len(u))], 1) @ np.array(c["M"]); r /= np.linalg.norm(r, axis=1)[:, None]
    s = np.linspace(1., 8., 1400); q = p + r[:, None] * s[None, :, None]; g = G(*q.reshape(-1, 3).T).reshape(len(u), -1); o = []
    for i in range(len(u)):
        j = int(np.argmax(g[i] < 0)) if (g[i] < 0).any() else int(np.argmin(g[i])); a, b = s[max(j - 1, 0)], s[j]
        for _ in range(20): m = (a + b) / 2; a, b = (a, m) if G(*[np.array([v]) for v in p + r[i] * m])[0] < 0 else (m, b)
        o.append(p + r[i] * b)
    o = np.array(o); o[:, 0] = np.abs(o[:, 0]); return o
def dens(p, n=10):
    p = np.array(p, float); return np.concatenate([np.linspace(a, b, n, endpoint=False) for a, b in zip(p, p[1:])] + [p[-1:]])
def crv(p, n=14):      # garis halus lewat titik
    p = np.array(p, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); q = np.linspace(0, t[-1], n * (len(p) - 1)); return np.stack([PchipInterpolator(t, p[:, k])(q) for k in range(2)], 1)
def on(f, pts, i, j): return f(*np.array(pts).T)[:, [i, j]]      # kurva 2D di proyeksi f -> koordinat proyeksi lain
def sym(h): h = [tuple(p) for p in h]; return Polygon(h + [(-a, b) for a, b in h[::-1]]).buffer(0)
mir = lambda p: __import__("shapely.affinity", fromlist=["scale"]).scale(p, -1, 1, origin=(0, 0))

def ads(K, C, f2, flip, x0, z0, h, up=1, off=.0012, m2="wht"):
    """logo ADS: f2(u,v)->permukaan; u maju ke arah baca"""
    from shapely.geometry import LineString as LS
    st = h * .15; sh = lambda q, a=.22: [(x0 + up * (u + a * v) * h, z0 + v * h) for u, v in q]
    L = [(sh([(0, 0), (.52, .96), (.78, 0)], .10), "orange"), (sh([(1.12, .07), (1.12, .93), (1.95, .93), (2.1, .78), (2.1, .25), (1.92, .07), (1.05, .07)]), m2), (sh([(3.32, .93), (2.5, .93), (2.38, .82), (2.38, .6), (2.5, .5), (3.15, .5), (3.27, .4), (3.27, .18), (3.13, .07), (2.3, .07)]), m2)]
    for q, m in L: panel("ads", LS(q).buffer(st / 2, cap_style=2, join_style=2), f2, K[m], C, off=off, fl=.0006, edge=0, res=.02, flip=flip)
def emblem(K, C, loc, rot, s, back=None):
    """logo D: oval + huruf D miring"""
    from shapely import affinity as A
    e = empty("emblem", C, loc, rot); e.scale = (s,) * 3; fl = lambda u, v: np.stack([u, v, 0 * u], 1); o = Point(0, 0).buffer(1, 64)
    panel("emb", A.scale(o, .050, .0365).difference(A.scale(o, .0435, .0300)), fl, K["chrome"], e, res=.006, fl=.005, edge=.0016, off=.005)
    D = Polygon([(-.038, -.020), (.006, -.020), (.036, .002), (-.002, .021), (-.018, .021)]).difference(Polygon([(-.016, -.011), (.003, -.011), (.018, .001), (-.001, .0115), (-.0075, .0115)]))
    panel("emb", rnd(D.buffer(0), .0015), fl, K["chrome"], e, res=.006, fl=.005, edge=.0014, off=.005)
    if back: panel("embk", A.scale(o, .046, .0325), fl, back, e, res=.02, fl=0, edge=0, off=.001)

def emblem_f(K, C, loc, rot, s):
    e = empty("emblemf", C, loc, rot); e.scale = (s,) * 3; fl = lambda u, v: np.stack([u, v, 0 * u], 1)
    panel("emr", Point(0, 0).buffer(.0455, 64).difference(Point(0, 0).buffer(.0385, 64)), fl, K["chrome"], e, res=.006, fl=.006, edge=.002, off=.005); panel("emb0", Point(0, 0).buffer(.0455, 64), fl, K["gloss"], e, res=.02, fl=0, edge=0, off=.0005)
    for q in ([(0, .040), (-.029, -.025), (0, -.006)], [(0, .040), (0, -.006), (.029, -.025)], [(0, -.010), (-.022, -.026), (0, -.022)], [(0, -.010), (0, -.022), (.022, -.026)]):
        V = [(u, v, .0095 - abs(u) * .24) for u, v in q] + [(u, v, .001) for u, v in q]; mesh("emt", V, [(0, 1, 2), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], K["chrome"], e)
def wheel8(K, parent, loc, side, name):
    w = empty(name, parent, loc); g = empty(name + "_g", w, rot=(0, side * math.pi / 2, 0)); R, h = RW, .086; B = K["rimblk"]
    lathe(name + "t", [(.180, -h + .012), (.196, -h), (.228, -h - .007), (.258, -h - .002), (R - .014, -h + .012), (R - .003, -h + .026), (R, -.035), (R, .035), (R - .003, h - .026), (R - .014, h - .012), (.258, h + .002), (.228, h + .007), (.196, h), (.180, h - .012)], K["tyre"], g, seg=128)
    for z in (-.040, -.014, .014, .040): lathe(name + "gr", [(R + .0005, z - .003), (R + .0008, z), (R + .0005, z + .003)], K["black"], g, seg=90)
    for i in range(72):
        a = 2 * math.pi * i / 72
        for sg in (-1, 1): prim_box("bl", (.003, .0165, .030), (math.cos(a) * R, math.sin(a) * R, sg * .062), K["tyre"], g, (.18 * sg, 0, a), .001, 1)
    for r, hh in ((.244, .0078), (.212, .0052)): lathe("ring", [(r - .0016, h + hh - .002), (r, h + hh), (r + .0016, h + hh - .002)], K["tyre"], g, seg=96)
    for s_, a0 in (("CHAMPIRO ECO", 90), ("GT RADIAL", 270)):
        for i, c in enumerate(s_): a = math.radians(a0 - (i - (len(s_) - 1) / 2) * 6.2); text("tt", c, .021, K["tyretxt"], g, (.228 * math.cos(a), .228 * math.sin(a), h + .0068), (0, 0, a - math.pi / 2), ext=.0007, font=f"{ASSETS}/Mont.ttf", sx=1.25)
    g0 = g; g = empty(name + "_r", g0); g.scale = (1.085, 1.085, 1)
    lathe(name + "ba", [(.183, -h + .012), (.170, -h + .014), (.163, -.02), (.166, h - .030), (.1745, h - .014), (.1800, h - .002), (.1835, h + .0015), (.1865, h - .002), (.1865, h - .016)], B, g, seg=96)
    def zf(u, v):
        r = np.hypot(u, v); a = np.arctan2(v, u); k = np.cos(a * 8); return np.stack([u, v, .062 + .012 * S_(.05, .16, r) - .016 * S_(.052, .030, r) + .0035 * S_(-.2, .9, k) * S_(.045, .08, r)], 1)
    d = Point(0, 0).buffer(.1725, 64)
    for i in range(8):        # 8 lubang di antara palang
        a = math.pi / 8 + i * math.pi / 4; hw = lambda r: math.pi / 8 - (.0085 + .004 * S_(.11, .16, r)) / r
        rs = np.linspace(.072, .1585, 14); L = [(r * math.cos(a + float(hw(r))), r * math.sin(a + float(hw(r)))) for r in rs]; M = [(r * math.cos(a - float(hw(r))), r * math.sin(a - float(hw(r)))) for r in rs]
        arc = [(.1585 * math.cos(t), .1585 * math.sin(t)) for t in np.linspace(a + float(hw(.1585)), a - float(hw(.1585)), 10)]; d = d.difference(rnd(Polygon(L + arc[1:-1] + M[::-1]).buffer(0), .0075))
    for i in range(4): a = math.pi / 4 + i * math.pi / 2; d = d.difference(Point(.050 * math.cos(a), .050 * math.sin(a)).buffer(.0125))
    panel(name + "di", d, zf, B, g, res=.008, fl=.026, edge=.0035)
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; q = (.050 * math.cos(a), .050 * math.sin(a), 0); lathe("nut", [(0, .066), (.0055, .0655), (.0085, .062), (.0085, .040)], K["chrome"], g, seg=6, loc=q); lathe("nutb", [(.0128, .060), (.0125, .046), (0, .046)], B, g, seg=24, loc=q)
    lathe("cap", [(0, .0560), (.024, .0555), (.0275, .0535), (.0285, .047)], B, g, seg=48); emblem(K | {"chrome": K["rimblk2"]}, g, (0, 0, .0545), (0, 0, 0), .36)
    lathe("disc", [(.02, .018), (.115, .018), (.118, .014), (.118, .004), (.02, .004)], K["disc"], g, seg=64)
    return w

def ayla(K, body, name="ayla", plate="AYLA"):
    K["rimblk"] = mat("rimblk", (.040, .039, .045), .22, .7, coat=.8, coat_rough=.06); K["rimblk2"] = mat("rimblk2", (.06, .06, .065), .3, .8); K["tyretxt"] = mat("tyretxt", (.028, .028, .028), .6); K["disc"] = mat("disc", (.06, .06, .065), .45, .6); K["tyre"] = mat("tyre2", (.011, .011, .012), .72, bump=.15, bscale=400)
    K["void"] = mat("void", (.0015, .0015, .0018), 1.); K["clr"] = mat("clr", (.36, .37, .39), .14, .6); K["gloss"] = mat("gloss", (.006, .006, .007), .10, coat=1.); K["matte"] = mat("matte", (.009, .009, .010), .50, bump=.2, bscale=800); K["tint"] = glass("tintglass", (.20, .23, .23), f=1.25); K["wsgl"] = glass("wsglass", (.62, .72, .68), f=1.2)
    K["ledw"] = mat("ledwhite", (.80, .82, .85), .22, emit=(.9, .95, 1), es=.10); K["tri"] = mat("trid", (.035, .035, .04), .22, .8); K["brow"] = mat("brow", (.42, .44, .47), .18, .8); K["redglow"] = mat("redglow", (.52, .004, .003), .10, coat=1, emit=(1, .015, .01), es=.06); K["reddark"] = mat("reddark", (.20, .006, .008), .10, coat=1); K["orange"] = mat("adsred", (.85, .07, .03), .4); K["wht"] = mat("adswht", (.75, .78, .8), .4); K["sil"] = mat("adssil", (.45, .46, .48), .35, .8)
    for k_, v_ in (("tyre", .10), ("matte", .22), ("rubber", .10), ("void", 0.)):
        for n_ in K[k_].node_tree.nodes:
            if n_.type == "BSDF_PRINCIPLED": n_.inputs["Specular IOR Level"].default_value = v_
    C = empty(name); A = {"root": C}; fine = dict(res=.022)
    # ---------- kurva bersama
    XS, XR = .700, .620
    XB = lambda z: float(np.interp(z, [.90, .985], [.685, XR])); RB = lambda d=0.: Polygon([(-.1, 0), (.685 + d, 0), (.685 + d, .90), (XR + d, .985), (XR + d, 2), (-.1, 2)])
    F2, S2, T2 = (lambda n: foto(n)[:, [0, 2]]), (lambda n: foto(n)[:, [1, 2]]), (lambda n: foto(n)[:, [0, 1]])
    zero = lambda p: np.concatenate([p, [[0, p[-1][1]]]]) if p[-1][0] > 1e-3 else p
    hm = T2("hood_mid"); hood_half = np.concatenate([[[0, hm[-1][1] + .002]], hm[::-1][1:], T2("hood_side")[::-1][1:]]); hood_half = crv(hood_half[:-1].tolist() + [T2("hood_side")[0]], 8)
    hood_back = np.array([(hood_half[-1][0], hood_half[-1][1]), (.55, 1.148), (.42, 1.20), (.27, 1.235), (0, 1.25)]); hood_back = crv(hood_back, 10)
    hoodP = sym(np.concatenate([hood_half, hood_back[1:]]))
    wsf = T2("ws_side")[::-1]; ws_side = crv(np.concatenate([wsf, [(.497, .378)]]), 8); ws_bot = crv([(0, 1.150), (.30, 1.145), (.50, 1.125), tuple(ws_side[0])], 10); ws_top = crv([tuple(ws_side[-1]), (.30, .405), (0, .415)], 10)
    wsP = sym(np.concatenate([ws_bot, ws_side[1:], ws_top[1:]]))
    ditch = crv([(.489, .372), (.476, .173), (.474, -.066), (.482, -.511), (.492, -.95), (.500, -1.345)], 14)
    roofP = sym(np.concatenate([crv([(0, .405), (.30, .395), (.483, .368)], 10), ditch[1:] - [.006, 0], [(.30, -1.352), (0, -1.36)]]))
    panel("hood", hoodP.buffer(-.002), TOP, body, C, fl=.018, res=.010)
    panel("cowl", sym(np.concatenate([hood_back[::-1] + [0, -.002], ws_bot[::-1]])), TOP, K["matte"], C, off=-.010, fl=.01, res=.03)
    panel("ws", wsP.buffer(-.002), TOP, K["wsgl"], C, off=-.002, fl=0, edge=0, res=.02); panel("frit", wsP.buffer(-.004).difference(rnd(wsP.buffer(-.030), .03)), TOP, K["void"], C, off=-.006, fl=0, edge=0, res=.02); panel("wsseal", wsP.buffer(.004).difference(wsP.buffer(-.004)), TOP, K["rubber"], C, off=-.001, fl=.006, res=.03, edge=.001)
    panel("roof", roofP, TOP, body, C, fl=.012, **fine)
    for s in (1, -1): D2 = Polygon(np.concatenate([ditch - [.008, 0], ditch[::-1] + [.004, 0]])); panel("ditch", D2 if s > 0 else mir(D2), TOP, K["rubber"], C, off=-.005, fl=0, edge=0, res=.02)
    for x0, x1, yy in ((.50, -.06, 1.155), (-.04, -.52, 1.165)):      # wiper
        q = np.stack([np.linspace(x0, x1, 12), yy - .060 * np.linspace(0, 1, 12) - .02], 1); pt = TOP(*q.T) + [0, .004, .016]; tube("wb", pt, .0045, K["rubber"], C); b = TOP(np.array([x0 - .0]), np.array([1.185]))[0]; tube("wa", [b + [0, 0, .010], pt[3] + [0, 0, .016], pt[6] + [0, 0, .010]], .006, K["matte"], C)
    # ---------- samping
    hs = on(TOP, hood_half[(hood_half[:, 0] > .40)], 1, 2); wss = on(TOP, ws_side, 1, 2); dts = on(TOP, ditch, 1, 2)
    arch = Point(AF, RW + .010).buffer(.350, 48); archR = Point(AR, RW + .010).buffer(.346, 48)
    vu = S2("vis_u")[::-1]; vl = S2("vis_l"); dr = S2("dlo_rear"); db = S2("dlo_bot")
    dlo_t = crv(np.concatenate([[(.868, 1.030)], vu[:-2] - [0, .004], [dr[0]]]), 8); dlo_b = crv(np.concatenate([dr[1:], db[:-1], [(.601, .994), (.845, .985)]]), 8)
    dlo = rnd(Polygon(np.concatenate([dlo_t, dlo_b])).buffer(0), .008)
    visP = Polygon(np.concatenate([crv(vu[1:], 8), crv(vl[:-1], 8)])).buffer(0)
    fd_f = crv([(.845, .985), (.800, .935), (.800, .880), (.822, .755), (.828, .62), (.815, .48), (.786, .352), (.720, .306)], 8); rd_r = crv(np.concatenate([S2("rd_r")[:-1], [(-.745, .322)]]), 8)
    bsl = crv([(-.266, 1.02), (-.262, .947), (-.247, .81), (-.240, .718), (-.247, .56), (-.240, .40), (-.252, .306)], 8)
    allq = Polygon(np.concatenate([[(1.095, .9)], on(TOP, hood_back[:1], 1, 2), wss, dts, S2("gcut")[1:], S2("fin_o")[::-1], [(-1.62, .9)]])).buffer(0)
    fdoor = rnd(Polygon(np.concatenate([fd_f, bsl[::-1] + [.003, 0]])).buffer(0), .006); rdoor = rnd(Polygon(np.concatenate([bsl - [.003, 0], rd_r[::-1], [(-1.02, 1.352), (-.94, 1.376), (-.94, 1.15), (-.5, 1.03)]])).buffer(0).difference(archR.buffer(.008)), .005)
    # lampu depan
    H3 = np.concatenate([foto(n)[:-1] for n in ("hl_top", "hl_bot", "hl_low", "hl_out")]); HL = rnd(Polygon(H3[:, [0, 2]]).buffer(0), .004); HLf = HL.intersection(box(0, 0, XS, 2))
    xsl = np.array([FRONT0(np.array([XS]), np.array([z]))[0][[1, 2]] for z in np.linspace(.19, .868, 60)]); xsl = xsl[xsl[:, 0] > 1.2]
    front_cut = Polygon(np.concatenate([xsl, [(3, xsl[-1][1]), (3, .0), (xsl[0][0], 0)]]))
    HLs = Polygon(H3[:, [1, 2]]).buffer(0).difference(front_cut); HLs = max(getattr(HLs, "geoms", [HLs]), key=lambda g: g.area)
    hoodline_s = Polygon(np.concatenate([hs, [(1.0, 1.4), (2.3, 1.4), (2.3, hs[0][1])]])).buffer(0)
    stick = Polygon(np.concatenate([S2("stk_u"), S2("stk_l")[::-1]])).buffer(0)
    SEAM = Polygon([(1.50, .60), (1.64, .70), (1.64, .18), (1.3, .18)])
    for s in (1, -1):
        f = SIDE(s); kw = dict(flip=s < 0); P_ = lambda n, p, m, **k: panel(n, p, f, m, C, **{**dict(res=.022, fl=.018), **k, **kw})
        def wrap(n, P3, m, cut=None, **k):      # gambar yang melingkari sudut: bagian depan + bagian samping
            A_ = Polygon(P3[:, [0, 2]]).buffer(0).intersection(box(0, 0, XS, 2)); B_ = Polygon(P3[:, [1, 2]]).buffer(0).difference(front_cut)
            panel(n + "f", A_ if s > 0 else mir(A_), FRONT, m, C, **{**dict(res=.012, fl=.012), **k, "flip": True}); P_(n + "s", B_, m, **{**dict(res=.012), **k})
        cups = [Point(hy - .008, hz).buffer(.062, 32) for hy, hz in HND]
        P_("fdoor", fdoor.difference(dlo.buffer(.010)).difference(cups[0]), body, res=.014); P_("rdoor", rdoor.difference(dlo.buffer(.010)).difference(cups[1]), body, res=.014)
        for c_ in cups: P_("cup", c_.buffer(.0035), body, res=.005, fl=0, edge=0)
        # atas pintu (rel atap, pilar A & C) = warna bodi
        upper = allq.difference(dlo.buffer(.010)).difference(fdoor.buffer(.004)).difference(rdoor.buffer(.004)).difference(Polygon(np.concatenate([fd_f, bsl[::-1], [(-.5, 1.0), (-.85, 1.15)], rd_r, [(.72, .2)]])).buffer(0)).difference(box(-1.0, 0, .80, 1.0))
        bump_seam = crv(np.concatenate([S2("fb_seam"), [(1.40, .555)]]), 8)
        tl3 = np.concatenate([foto("tl_o"), foto("tlb_i")[::-1]]); xr = np.array([REAR0(np.array([XB(z)]), np.array([z]))[0][[1, 2]] for z in np.linspace(.16, 1.030, 60)]); rear_cut = Polygon(np.concatenate([xr, [(-2.2, 1.030), (-2.2, .16)]])); TLs = Polygon(tl3[:, [1, 2]]).buffer(0).difference(rear_cut); TLs = max(getattr(TLs, "geoms", [TLs]), key=lambda g: g.area)
        bsm = crv(np.concatenate([S2("rb_seam"), [(-1.395, .545)]]), 8)
        q_ = Polygon(np.concatenate([[(-1.0, 1.06)], rd_r[int(len(rd_r) * .45):], [(-.74, .2), (-1.3, .2)], bsm[::-1], [(-1.60, .86), (-1.72, .86), (-1.72, 1.033), (-1.58, 1.033)]])).buffer(0)
        quarter = upper.intersection(box(-3, 0, -.6, 3)).buffer(.004).union(q_.buffer(.002)).buffer(-.002).difference(archR).difference(TLs.buffer(.003)).difference(rear_cut).difference(rdoor.buffer(.0035)).difference(dlo.buffer(.010)).difference(box(-1.2, 0, 0, .281)).difference(box(-3, 1.033, -1.598, 2))
        fq = Polygon(np.concatenate([[(.849, .985)], fd_f[3:], [(.80, .24), (1.30, .24), (1.40, .555)], bump_seam[::-1], [(1.9, bump_seam[0][1]), (1.9, 1.05), (1.0, 1.05)]])).buffer(0)
        hood_s = Polygon(np.concatenate([hs, [(hs[-1][0], 1.4), (2.3, 1.4), (2.3, hs[0][1])]])).buffer(0)
        fender = fq.difference(arch).difference(HLs.buffer(.003)).difference(front_cut).difference(hood_s).difference(box(.5, 0, 1.0, .300)).union(upper.intersection(box(.3, .97, 1.3, 3)).difference(hood_s).buffer(.002)).difference(fdoor.buffer(.0035)).difference(dlo.buffer(.010)).difference(box(-1, .97, .45, 3))
        rail = upper.intersection(box(-.61, .9, .46, 3))
        P_("rail", rail, body); P_("fender", fender.buffer(.001).buffer(-.0025), body, res=.014)
        bs = Polygon(np.concatenate([bump_seam, [(1.40, .235), (2.3, .235), (2.3, bump_seam[0][1])]])).buffer(0).difference(arch).difference(front_cut.buffer(-.012)).difference(Polygon(H3[:, [1, 2]]).buffer(.003))
        LT3 = [foto(n) for n in ("finv", "triA", "triB", "bar")]
        for q in LT3: bs = bs.difference(Polygon(q[:, [1, 2]]).buffer(.0005))
        P_("fbumps", bs.buffer(-.0015), body, res=.012)
        # jendela
        bf, br, qd = S2("bp_f"), S2("bp_r"), S2("qdiv"); ex = lambda l, d: np.array([l[0] + (l[0] - l[1]) * .5 + [d, 0], l[1] + (l[1] - l[0]) * .5 + [d, 0]])
        fg = dlo.intersection(Polygon(np.concatenate([ex(bf, 0), [(.650, .9), (.655, .985), (.715, 1.14), (.70, 1.6)]])).buffer(0)); rg = dlo.intersection(Polygon(np.concatenate([ex(br, 0), ex(qd, .012)[::-1]])).buffer(0)); qg = dlo.intersection(Polygon(np.concatenate([ex(qd, -.012), [(-2, .5), (-2, 2)]])).buffer(0))
        for n, p in (("fgl", fg), ("rgl", rg), ("qgl", qg)): P_(n, p, K["tint"], off=-.010, fl=0, edge=0, res=.04)
        P_("pill", dlo.difference(fg).difference(rg).difference(qg), K["matte"], off=-.003, fl=.008)
        P_("sash", dlo.buffer(.010).difference(dlo.buffer(-.007)), K["rubber"], off=-.002, fl=.010, res=.02, edge=.0015)
        P_("beltm", Polygon(np.concatenate([dlo_b[12:] + [0, .008], dlo_b[12:][::-1] - [0, .012]])).buffer(0), K["matte"], off=.0045, fl=.010, res=.02)
        for a, b in ((-.268, .95), (-2, -.276)): P_("visor", visP.intersection(Polygon([(a - .03, 1.6), (a + .01, 1.2), (b + .01, 1.2), (b - .03, 1.6)]) if a > -1 else Polygon([(a, 1.6), (a, .9), (b + .01, 1.2), (b - .03, 1.6)])), K["gloss"], off=.012, fl=.012, res=.02)
        # stiker ADS + lis bawah
        for d_, nm in ((fdoor, "f"), (rdoor, "r")): P_("stk" + nm, stick.intersection(d_.buffer(-.003)), K["matte"], off=.0008, fl=0, edge=0, res=.03)
        sill = Polygon([(.95, .235), (.95, .302), (.70, .303), (-.74, .318), (-.95, .325), (-.95, .282)]).difference(arch).difference(archR); P_("sill", sill.buffer(-.002), body, off=.003, fl=.05)
        sgn = s
        ads(K, C, f, s < 0, -.700 if s > 0 else -.590, .343, .036, up=s)
        # bibir & rongga roda
        for c, a in ((arch, AF), (archR, AR)):
            P_("lip", c.buffer(.0005).difference(c.buffer(-.010)).intersection(box(-3, .325, 3, 2)), body, off=-.010, fl=.02, res=.02)
            V = [(s * x, a + .352 * math.cos(t), RW + .010 + .352 * math.sin(t)) for t in np.linspace(.03, math.pi - .03, 30) for x in (.50, .775)]; mesh("liner", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], K["void"], C); quad = [(s * .50, a - .36, .24), (s * .50, a + .36, .24), (s * .50, a + .42, .75), (s * .50, a - .42, .75)]; mesh("lb", quad, [(0, 1, 2, 3)], K["void"], C)
        # gagang pintu
        for hy, hz in ((-.066, .898), (-.980, .938)):
            p = (f(hy - .09, hz)[0] + f(hy + .08, hz)[0]) / 2; e = empty("hdl", C, p); e.scale = (1.15, 1.02, 1.5)
            hp = rnd(Polygon([(-.092, -.0125), (.082, -.0155), (.090, 0), (.082, .012), (-.084, .0125), (-.096, 0)]), .006); hf = lambda u, v, s=s: np.stack([s * (.021 + .004 * np.cos(np.clip(u / .1, -1, 1) * math.pi / 2) - 30 * v ** 2), u, v], 1); panel("hdlp", hp, hf, body, e, res=.008, fl=.014, edge=.004, flip=s < 0); prim_box("hg", (.004, .0022, .024), (s * .022, -.045, 0), K["rubber"], e, bev=.0005)
            for q in (-.075, .070): prim_box("hb", (.020, .030, .018), (s * .009, q, 0), body, e, bev=.004)
        # spion: atas merah, bawah hitam
        b = f(.745, 1.005)[0]; me_ = empty("mirror", C, [s * .828, .640, 1.088]); me_.scale = (1.18, 1.2, 1.18); P_("sail", dlo.intersection(Polygon([(.667, .9), (.672, .985), (.732, 1.14), (.72, 1.6), (1.2, 1.6), (1.2, .9)])), K["matte"], off=.004, fl=.012, res=.02)
        tube("marm", [(-s * .115, .045, -.072), (-s * .070, .030, -.060), (-s * .01, .012, -.045)], .020, K["matte"], me_)
        import shapely as shl
        def mf(u, v, s=s): pt_ = shl.points(u, v); q = np.where(shl.contains(shp, pt_), np.sqrt(1e-4 + 1 - (1 - np.clip(shl.distance(shp.exterior, pt_) / .064, 0, 1)) ** 2.1) - .01, 0); return np.stack([s * u, -.030 + .095 * q - .20 * (u + .1) * .18, v + .010 * (u / .1)], 1)
        shp = rnd(Polygon([(-.100, -.052), (-.060, -.066), (.050, -.060), (.100, -.036), (.108, .000), (.088, .040), (.040, .062), (-.060, .066), (-.100, .050)]), .030); cut = Polygon([(-.2, -.030), (.2, -.014), (.2, -.2), (-.2, -.2)])
        panel("mtop", shp.difference(cut), mf, body, me_, res=.005, fl=0, edge=0, flip=s > 0); panel("mbot", shp.intersection(cut), mf, K["matte"], me_, res=.005, fl=0, edge=0, flip=s > 0); panel("mback", shp, lambda u, v, s=s: np.stack([s * u, -.028 + 0 * u, v + .010 * (u / .1)], 1), K["matte"], me_, res=.03, fl=0, flip=s < 0); panel("mgl", shp.buffer(-.010), lambda u, v, s=s: np.stack([s * u, -.031 + 0 * u, v + .010 * (u / .1)], 1), mat("mirr", (.9, .9, .9), .0, 1.), me_, res=.05, fl=0, flip=s < 0)
        # lampu depan, sisi samping
        P_("hlsb", HLs, K["gloss"], off=-.030, fl=0, edge=0); P_("hls", HLs, K["lens"], fl=0, edge=0, res=.02)
        wrap("brow", np.concatenate([foto("brow_u"), foto("brow_l")]), K["brow"], off=-.010, fl=.02); wrap("drl", foto("drl"), K["ledw"], off=-.010, fl=.02)
        for q, m, o_, fl_ in ((LT3[1], K["gloss"], -.004, .02), (LT3[2], K["gloss"], -.004, .02), (LT3[3], K["gloss"], .012, .03), (foto("barl"), K["steel"], .0135, .002), (LT3[0], K["gloss"], .010, .05)): wrap("lt", q, m, off=o_, fl=fl_, edge=.003)
        # belakang samping
        rb = Polygon(np.concatenate([bsm, [(-1.395, .300), (-2, .300), (-2, .853)]])).buffer(0).difference(archR).difference(rear_cut.buffer(-.014)).difference(TLs.buffer(.003)); P_("rbumps", rb.buffer(-.0015), body, res=.012)
        rl = np.array([REAR0(np.array([.50]), np.array([z]))[0][[1, 2]] for z in np.linspace(1.036, 1.345, 20)]); fo_ = S2("fin_o"); gc = S2("gcut")[::-1]
        P_("finS", Polygon(np.concatenate([fo_, rl[::-1]])).buffer(0), K["matte"], off=-.010, fl=.01, edge=.001); P_("spS", Polygon(np.concatenate([[fo_[-1] + [-.003, .004]], gc[1:] - [.004, 0], [(-1.400, 1.400)], rl[-1:] + [0, .002]])).buffer(0), body, fl=.015)
        P_("quarter", quarter.buffer(-.0015), body, res=.014)
        P_("tls", TLs, K["gloss"], off=-.004, fl=.02, res=.02, edge=.001)
        tr, tc_ = foto("tl_red"), foto("tl_clr"); Rr = lambda q: Polygon(q[:, [0, 2]]).buffer(0).intersection(RB(.004)); Rs = lambda q: Polygon(q[:, [1, 2]]).buffer(0).difference(rear_cut)
        ins = xr[(xr[:, 1] > .825) & (xr[:, 1] < 1.0)]
        red_s = Polygon(np.concatenate([tr[1:6][:, [1, 2]], ins + [-.012, 0]])).buffer(0); red_b = rnd(Polygon([(.560, 1.002), (.535, .888), (.681, .893), (.688, .815), (.72, .82), (.72, 1.006)]), .003).intersection(RB(.006))
        P_("tlr", red_s, K["redglow"], off=.002, fl=.006, res=.012); panel("tlrb", red_b if s > 0 else mir(red_b), REAR, K["redglow"], C, off=.002, fl=.006, res=.012)
        for nm, q, m, o_ in (("tlc", tc_, K["clr"], .000), ("tlcg", tc_, K["lens"], .005)):
            P_(nm, Rs(q), m, off=o_, fl=.006, res=.014); panel(nm + "b", Rr(q) if s > 0 else mir(Rr(q)), REAR, m, C, off=o_, fl=.006, res=.014)
        # wajah gelap di balik celah panel
        back = box(-1.52, .3, 1.66, .90).difference(hoodline_s.buffer(.05)).difference(arch).difference(archR); P_("bk", back, K["rubber"], off=-.035, fl=0, edge=0, res=.05)
    # ---------- depan
    he = on(TOP, hood_half[: int(np.argmax(hood_half[:, 0])) + 1], 0, 2); he = he[he[:, 0] <= XS]
    face = sym(np.concatenate([[(0, .235), (.50, .225), (XS, .225)], [(XS, float(xsl[-1][1]))], he[::-1]])).buffer(0); face = face.union(box(XS - .01, .235, XS + .008, .655)).union(box(-XS - .008, .235, -XS + .01, .655))
    gr = F2("grille"); hb = F2("hl_bot"); op = sym(np.concatenate([[(0, .9), (hb[0][0] - .004, .9)], hb, gr[1:4], gr[5:], [(gr[-1][0] + .03, .20), (0, .20)]])); op = rnd(op, .005)
    LT = [foto(n)[:, [0, 2]] for n in ("finv", "triA", "triB", "bar")]; LT = __import__("shapely").union_all([Polygon(q).buffer(.0005) for q in LT])
    fb = face.difference(op).difference(HLf.buffer(.003)).difference(mir(HLf).buffer(.003)).difference(LT).difference(mir(LT)); kw = dict(flip=True); scoop = FRONT
    fbj = fb.intersection(box(-XS - .008, 0, XS + .008, 2)); panel("fbump", fbj, FRONT, body, C, res=.009, fl=.02, edge=.002, **kw)
    ztri = float(F2("tri_low")[1][1]) - .004; gtop = op.intersection(face).intersection(box(-1, ztri + .001, 1, 1)); gmid = op.intersection(box(-1, 0, 1, ztri))
    panel("gback", op.intersection(face).buffer(.004), FRONT, K["rubber"], C, off=-.060, fl=0, res=.05, **kw)
    panel("gtop", gtop, FRONT, K["gloss"], C, off=-.008, fl=.03, res=.02, **kw)
    for i in range(13):            # butiran segitiga grill
        for j in range(5):
            for s in (-1, 1):
                x = .165 + i * .0235 + (j % 2) * .01175; z = ztri + .012 + j * .0165
                if not gtop.buffer(-.011).contains(Point(x, z)): continue
                up = (i + j) % 2; r = .0070; q = Polygon([(s * (x + r * 1.15 * math.cos(t)), z + r * math.sin(t)) for t in (np.array([90, 210, 330]) + 180 * up) * math.pi / 180]); panel("tri", q, FRONT, K["tri"], C, off=-.0045, fl=.005, res=.02, edge=.002, **kw)
    gt_ = Polygon(F2("gtrim")).buffer(0).intersection(op.buffer(-.001)); sidetrim = [gt_, mir(gt_)]
    for q in sidetrim: panel("gtrim", q, FRONT, K["matte"], C, off=-.006, fl=.03, res=.02, **kw)
    gm = gmid.buffer(-.002)
    panel("gpan", gm.intersection(box(-1, .500, 1, 1)), FRONT, K["gloss"], C, off=-.016, fl=.02, res=.03, **kw)
    for n, hh in (("slat1", .0012), ("slat2", .0012), ("slat3", .0020)): z = F2(n)[:, 1].mean(); panel("gsl", box(-.402, z - hh, .402, z + hh).intersection(gm), FRONT, K["brow"], C, off=-.010, fl=.008, res=.03, edge=.001, **kw)
    panel("gcen", sym([(0, .505), (.33, .505), (.300, .415), (0, .400)]).intersection(gm), FRONT, K["gloss"], C, off=-.014, fl=.03, res=.03, **kw)
    for i in range(7): panel("gsl2", box(-.60, .270 + i * .019, .60, .276 + i * .019).intersection(gm), FRONT, K["matte"], C, off=-.022, fl=.03, res=.03, edge=.001, **kw)
    lu, ll = F2("lip_u"), F2("lip_l"); dx = .022; zz = .055
    lipf = lambda x, z: FRONT0(x, np.clip(z, .1, 1)) + np.stack([0 * x, .022 + .012 * S_(.27, .21, z) - .03 * S_(.50, .60, np.abs(x)), 0 * x], 1)
    panel("lip", rnd(sym([(0, .286), (.203, .286), (.383, .281), (.492, .276), (.560, .262), (.600, .228), (.554, .215), (.399, .206), (.173, .195), (0, .190)]), .004), lipf, K["matte"], C, res=.016, fl=.05, edge=.005, **kw)
    ads(K, C, lipf, True, .060, .226, .032, up=-1, m2="sil")
    p = FRONT(0, .645)[0]; emblem_f(K, C, p + [0, .004, 0], (math.radians(90 - 4), 0, math.pi), 1.28)
    for s in (1, -1):
        m_ = (lambda q: q) if s > 0 else mir; H = HLf; F_ = lambda n, q, mm, **k: panel(n, m_(q), FRONT, mm, C, **{**dict(res=.016, fl=.012), **k, **kw})
        F_("hlb", H.buffer(.002), K["gloss"], off=-.055, fl=0, edge=0); F_("hlw", H.buffer(.0015).difference(H.buffer(-.005)), K["gloss"], off=-.005, fl=.055, edge=.001)
        for i in range(4):       # 4 reflektor LED
            x0 = .512 + i * .0440; z0 = .713 + (x0 - .5) * .02; z1 = .7405 + (x0 - .5) * .17; q = Polygon([(x0, z0), (x0 + .041, z0 + .001), (x0 + .041, z1 + .007), (x0 + .003, z1)])
            c = np.array(q.centroid.coords[0]); bowl = lambda u, v, c=c, m_s=s: FRONT(u, v) - np.stack([0 * u, .046 - .034 * np.clip(((np.abs(u) - c[0]) / .021) ** 2 + ((v - c[1]) / .020) ** 2, 0, 1.3) / 1.3, 0 * u], 1)
            panel("refl", m_(rnd(q, .003)), bowl, K["chrome"], C, res=.004, fl=.008, edge=.001, **kw); pp = FRONT(s * c[0], c[1] + .010)[0]; lathe("led", [(0, .004), (.006, .003), (.009, -.002), (.010, -.012)], K["lensc"], C, loc=pp - [0, .030, 0], rot=(-math.pi / 2, 0, 0), seg=24)
        F_("hlr", Polygon([(.440, .7285), (.492, .738), (.500, .712), (.478, .706)]), K["sil"], off=-.025, fl=.01)
        for i in range(3): F_("hlln", Polygon([(.505, .656 + i * .009), (.70, .6785 + i * .006), (.70, .6800 + i * .006), (.505, .6575 + i * .009)]), K["steel"], off=-.018, fl=0, edge=0)
        F_("hlg", H, K["lens"], off=0, fl=0, edge=0, res=.02)
    fl = lambda u, v: np.stack([u, v, 0 * u], 1)
    def plt(loc, rz, tilt, w=.215, h=.0675):
        pb = empty("plate", C, loc, (math.radians(90 + tilt), 0, rz)); panel("pf", rnd(box(-w - .008, -h - .008, w + .008, h + .008), .008), fl, K["matte"], pb, off=-.002, fl=.014, res=.1); pass
        for q in [box(-w + .01, v, w - .01, v + .004) for v in (-h + .012, -.002, h - .016)] + [box(u, -h + .012, u + .004, h - .012) for u in (-.15, -.075, -.002, .075, .15)]: panel("prib", q, fl, K["matte"], pb, off=.005, fl=.006, res=.1)
        for u in (-.07, .07): lathe("bolt", [(0, .010), (.006, .009), (.008, .004)], K["orange"] if 0 else K["chrome"], pb, seg=12, loc=(u, h - .028, 0))
    plt(FRONT(0, .470)[0] + [0, .012, 0], math.pi, 0)
    # ---------- belakang
    gb = F2("g_bot"); gb = np.concatenate([[(0, float(gb[-1][1]))], gb[::-1][1:]]); gt2 = F2("gate"); gt2 = np.concatenate([gt2[:-1], [(0, gt2[-1][1])]])
    rg = rnd(sym(np.concatenate([gb + [0, .003], [(.566, 1.036), (.535, 1.20), (.490, 1.345), (.30, 1.385), (0, 1.392)]])), .012)
    gate = sym(np.concatenate([gb - [0, .001], gt2[1:]]))
    finw = Polygon([(.568, 1.036), (.626, 1.036), (.614, 1.103), (.597, 1.190), (.556, 1.296), (.528, 1.343), (.485, 1.343), (.537, 1.20)])
    TLr = Polygon(np.concatenate([foto("tl_o"), foto("tlb_i")[::-1]])[:, [0, 2]]).buffer(0).intersection(RB(.0))
    allr = sym(np.concatenate([[(0, .313), (.566, .304), (.685, .298), (.685, .90), (XR, .985), (XR, 1.030)], gb[::-1]])).buffer(0)
    hz = F2("hdl")[:, 1]; z_a, z_b = float(hz.max()), float(hz.min()); sunk = lambda x, z: REAR(x, z) + np.stack([0 * x, .020 * S_(.100, .070, np.abs(x) + (z - z_b) * .25) * S_(z_a + .008, z_a - .004, z) * S_(z_b, z_b + .055, z), 0 * x], 1)
    panel("rglass", rg, REAR, mat("rtint", (.008, .009, .010), .03, coat=1), C, off=-.003, fl=.008, edge=.001, res=.04)
    panel("gate", gate.difference(rg.buffer(.003)).buffer(-.002), sunk, body, C, res=.010, fl=.02)
    allr = allr.union(box(.675, .298, .699, .775)).union(box(-.699, .298, -.675, .775)); rb = allr.difference(gate.buffer(.0025)).difference(TLr.buffer(.003)).difference(mir(TLr).buffer(.003)); rbf = REAR
    panel("rbump", rb, REAR, body, C, res=.009, fl=.02)
    for s in (1, -1):
        m_ = (lambda q: q) if s > 0 else mir; R_ = lambda n, q, mm, **k: panel(n, m_(q), REAR, mm, C, **{**dict(res=.018, fl=.012), **k})
        R_("rfin", finw, K["matte"], off=.001, fl=.02); R_("tlb", TLr, K["gloss"], off=-.003, fl=.03, edge=.001)
        for i in range(3): z = .812 + i * .016; R_("tlln", box(.535, z, .672, z + .0018), K["steel"], off=.002, fl=.004, edge=.0008)
        R_("gln", rnd(Polygon(F2("gln")).buffer(0), .003), K["reddark"], off=.003, fl=.01); R_("gln2", rnd(Polygon(F2("gln_i2")).buffer(0), .002), K["redglow"], off=.0042, fl=.002, edge=.001); R_("gln3", rnd(Polygon(F2("gln_i1")).buffer(0), .002), K["redglow"], off=.0042, fl=.002, edge=.001)
        V = lambda q: REAR(*np.array(q).T)
    p = REAR(0, .942)[0]; emblem(K, C, p + [0, -.006, 0], (math.radians(90 - 6), 0, 0), 1.22)
    def badge(s_, x, z, sz, m, sh=0., sx=1., fo="Mont"): p = REAR(x, z)[0]; o = text("bdg", s_, sz, m, C, p + [0, -.003, 0], (math.radians(88), 0, 0), ext=.0018, bev=.0005, font=f"{ASSETS}/{fo}.ttf", sx=sx); o.data.shear = sh; return o
    badge("AYLA", .405, .866, .046, K["chrome"], .45, 2.0); badge("ASTRA", -.423, .868, .036, K["chrome"], 0, 1.55); badge("DAIHATSU", -.423, .842, .021, K["chrome"], 0, 1.75); badge("VVT-i", -.375, .806, .024, K["chrome"], .35, 1.6)
    p = REAR(.452, .834)[0]; pb = empty("rb", C, p, (math.radians(88), 0, 0)); panel("rbd", rnd(box(-.026, -.0125, .026, .0125), .002), fl, K["chrome"], pb, off=.003, fl=.004, res=.02); text("rt", "R", .024, K["sil"], pb, (0, 0, .004), ext=.0015, font=f"{ASSETS}/Mont.ttf", sx=1.8)
    plt(rbf(np.array([0.]), np.array([.395]))[0] + [0, -.014, 0], 0, 0)
    pts = REAR(*np.array([(.140, .965), (.112, 1.012), (.050, 1.036), (-.13, 1.040), (-.298, 1.030)]).T) + [0, -.018, .004]; tube("rwa", [(*q, k) for q, k in zip(pts, (1.5, 1.3, 1.1, .9, .55))], .010, K["matte"], C, kind="N"); lathe("rwb", [(0, .022), (.016, .018), (.020, 0)], K["matte"], C, loc=REAR(.142, .960)[0], rot=(math.pi / 2, 0, 0), seg=28)
    # spoiler atap
    sx_ = np.linspace(-1, 1, 49); V = []
    U = np.linspace(-1, 1, 61); rows = []
    for u in U:
        a = abs(u); y0 = -1.352 + .006 * a; x_t = u * .506; b0 = TOP(x_t, y0)[0]; e = np.array([u * .530, -1.530 + .115 * a ** 3, 1.386 - .040 * a ** 3]); g0 = REAR(u * .520, 1.335 - .01 * a)[0]
        tg = np.array([0, -1, -.16]); mid1 = b0 * .62 + e * .38 + [0, 0, .008 * (1 - a ** 4)]; mid2 = b0 * .25 + e * .75 + [0, 0, .007 * (1 - a ** 4)]
        rows.append([b0 + [0, .004, -.02], b0 + [0, 0, .0], mid1, mid2, e + [0, .012, .0015], e, e + [0, .004, -.010], e + [0, .03, -.018], g0 * .5 + e * .5 + [0, 0, -.006], g0 + [0, .02, 0]])
    n = len(rows[0]); V = [tuple(p) for q in rows for p in q]; mesh("spoiler", V, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(60) for j in range(n - 1)] + [tuple(range(n)), tuple(range(60 * n, 61 * n))[::-1]], body, C, angle=40)
    a0 = TOP(0, -1.13)[0]; lathe("anb", [(0, .022), (.012, .018), (.022, 0)], K["matte"], C, loc=a0, seg=24); tube("ant", [a0 + [0, 0, .01], a0 + [0, -.130, .135]], .0032, K["matte"], C)
    # ---------- kolong, kabin sederhana, roda
    prim_box("floor", (1.36, 1.72, .06), (0, 0, .33), K["rubber"], C); prim_box("und", (.96, 3.3, .06), (0, .05, .30), K["rubber"], C)
    mesh("fire", [(-.70, 1.0, .25), (.70, 1.0, .25), (.68, 1.02, .97), (-.68, 1.02, .97)], [(0, 1, 2, 3)], K["rubber"], C); mesh("bb", [(-.50, 1.66, .2), (.50, 1.66, .2), (.50, 1.66, .74), (-.50, 1.66, .74)], [(0, 1, 2, 3)], K["rubber"], C)
    for h_, g_ in ((hoodP, -.03),): panel("hbk", h_, TOP, K["rubber"], C, off=g_, fl=0, edge=0, res=.06)
    extrude_x("dash", [(1.02, .93), (.62, .985), (.52, .95), (.50, .80), (.62, .55), (1.02, .55)], -.67, .67, K["dash"], C, .02); prim_box("scr", (.25, .03, .14), (0, .555, 1.03), K["gloss"], C, (.15, 0, 0), .012)
    st = mat("seatred", (.035, .033, .035), .9, sheen=.3)
    for s in (-1, 1):
        prim_box("sc", (.48, .50, .17), (s * .34, -.02, .50), st, C, (.08, 0, 0), .06, 5); prim_box("sb", (.46, .15, .66), (s * .34, -.33, .80), st, C, (-.25, 0, 0), .06, 5); prim_box("sh", (.25, .10, .20), (s * .34, -.43, 1.17), st, C, (-.2, 0, 0), .045, 5)
    prim_box("rs", (1.18, .46, .18), (0, -.86, .50), st, C, bev=.06, seg=5); prim_box("rsb", (1.16, .14, .58), (0, -1.10, .76), st, C, (-.3, 0, 0), .05, 5); prim_box("lugg", (1.2, .5, .05), (0, -1.38, .92), K["black"], C)
    o = lathe("sw", [(.172 + .013 * math.cos(t), .013 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], K["leather"], C, loc=(.34, .40, .93), rot=(math.radians(66), 0, 0)); mesh("lin", [(x, y, float(TOP(x, y)[0][2]) - .035) for y in np.linspace(.25, -1.38, 16) for x in np.linspace(-.5, .5, 9)], [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(15) for j in range(8)], K["roofl"], C)
    for s in (1, -1):
        for a, n_ in ((AF, "f"), (AR, "r")): A["w" + n_ + ("r" if s > 0 else "l")] = wheel8(K, C, (s * .7225, a, RW), s, f"{name}_w{n_}{s}")
    return A
