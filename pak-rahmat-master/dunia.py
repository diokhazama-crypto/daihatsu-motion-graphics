"""Penghubung DUNIA 3D (Blender, tes3d/dunia_ayla.py) dengan tokoh & Ayla 2,5D (cairo).
Kamera boleh BERGERAK: latar per frame di plate3d/gerak/<shot>/NNNN.png + kamera.json; atau diam: plate3d/ayla_<nama>.png + .json.
    import dunia as DN
    kam = DN.kamera_shot('demo_orbit', t)          # atau DN.kamera_diam('jalan')
    DN.latar(c, kam)                               # gambar latar frame itu (diskalakan ke 1080x1920)
    DN.gambar(c, kam, [DN.Ayla((13, 1.8), 0, sopir=...), DN.Tokoh((14.5, 4.4), 'mama', po)], t)   # diurut kedalaman
Koordinat dunia (meter): jalan sejajar X, marka y=0, trotoar utara y 3,7..5,8, lantai z=0."""
import os, json, math
import cairo
import aset_dasar as lib
from aset_ayla import ayla25

HERE = os.path.dirname(os.path.abspath(__file__)); PLATE = os.path.join(HERE, 'plate3d')
VW, VH = 1080, 1920
TOKOH_PX_M = 289.0            # tokoh s=1 -> 289 px per meter (tinggi Mama +-1,62 m)
_CACHE = {}

class Kam:
    def __init__(self, d, bg=None):
        self.pos = d['pos']; self.R = d['rot']; self.f = d['lens'] / d['sensor_h'] * VH
        self.bg = bg; self.sk = VW / d['w']
    def cam(self, p):
        v = [p[i] - self.pos[i] for i in range(3)]
        return [sum(self.R[k][i] * v[i] for i in range(3)) for k in range(3)]     # R[k] = sumbu kamera ke-k (dunia)
    def p(self, p):
        x, y, z = self.cam(p); z = min(z, -1e-3)
        return (VW / 2 + self.f * x / -z, VH / 2 - self.f * y / -z)
    def jarak(self, p): return -self.cam(p)[2]
    def pxm(self, p): return self.f / max(self.jarak(p), 1e-3)

def _json(path):
    if path not in _CACHE:
        with open(path) as f: _CACHE[path] = json.load(f)
    return _CACHE[path]

def kamera_diam(nama):
    return Kam(_json(os.path.join(PLATE, f'ayla_{nama}.json')), os.path.join(PLATE, f'ayla_{nama}.png'))

def kamera_shot(shot, t):
    d = _json(os.path.join(PLATE, 'gerak', shot, 'kamera.json')); n = len(d['frame'])
    i = max(0, min(n - 1, int(round(t * d['fps']))))
    return Kam(d['frame'][i], os.path.join(PLATE, 'gerak', shot, f'{i:04d}.png'))

def latar(c, kam):
    img = _CACHE.get(('img', kam.bg))
    if img is None:
        img = cairo.ImageSurface.create_from_png(kam.bg)
        if len([k for k in _CACHE if isinstance(k, tuple)]) > 6:
            for k in [k for k in _CACHE if isinstance(k, tuple)]: del _CACHE[k]
        _CACHE[('img', kam.bg)] = img
    c.save(); c.scale(VW / img.get_width(), VH / img.get_height()); c.set_source_surface(img, 0, 0)
    c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()

class Ayla:
    def __init__(self, pos, arah_deg=0.0, roda=0.0, **kw): self.pos, self.arah, self.roda, self.kw = pos, arah_deg, roda, kw
    def dalam(self, kam): return kam.jarak((self.pos[0], self.pos[1], .7))
    def gambar(self, c, kam, t):
        x, y = self.pos; sx, sy = kam.p((x, y, 0))
        dx, dy, dz = kam.pos[0] - x, kam.pos[1] - y, kam.pos[2] - .7
        az = math.degrees(math.atan2(dy, dx)) - self.arah
        el = math.degrees(math.atan2(dz, math.hypot(dx, dy)))
        ayla25(c, sx, sy, s=kam.pxm((x, y, .7)) / 245.0, az=az, el=el, roda=self.roda, t=t, **self.kw)

class Tokoh:
    """tokoh 2,5D berdiri di lantai dunia. hadap_deg = arah badan menghadap (dunia); None = menghadap kamera."""
    def __init__(self, pos, who, po=None, hadap_deg=None, skala=1.0): self.pos, self.who, self.po, self.hadap, self.skala = pos, who, po or {}, hadap_deg, skala
    def dalam(self, kam): return kam.jarak((self.pos[0], self.pos[1], .8))
    def gambar(self, c, kam, t):
        x, y = self.pos; sx, sy = kam.p((x, y, 0)); s = kam.pxm((x, y, .8)) / TOKOH_PX_M * self.skala
        po = dict(self.po); flip = False
        if self.hadap is not None:                                  # sudut tokoh relatif kamera -> tampak 3/4 / menyamping
            ke_kam = math.degrees(math.atan2(kam.pos[1] - y, kam.pos[0] - x))
            rel = (self.hadap - ke_kam + 180) % 360 - 180            # 0 = menghadap kamera
            flip = rel > 0
            po.setdefault('tq', min(abs(rel) / 90.0, 1.0) * .8)
        bayang(c, sx, sy, 60 * s * 1.6, 14 * s * 1.6)
        lib.person(c, sx, sy, self.who, po, s=s, t=t, flip=flip)

def bayang(c, x, y, rx, ry, a=.32):
    c.save(); c.translate(x, y); c.scale(rx, ry); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()

def gambar(c, kam, benda, t=0.0):
    for b in sorted(benda, key=lambda b: -b.dalam(kam)): b.gambar(c, kam, t)
