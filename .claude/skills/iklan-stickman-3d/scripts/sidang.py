"""Film "Sidang Gran Max" (30,5 dtk). Contoh lengkap pemakaian kit.py.

  python sidang.py --stills 0.5,2,3.5 --size 360 --out DIR
  python sidang.py --range 0 732 --size 810 --spp 12 --out DIR      (melanjutkan bila terputus)
"""
import argparse
import json
import math
import os
import random
import shutil
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Matrix, Vector

import kit as K
from kit import mat

FPS, DUR = 24, 30.5
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = json.load(open(os.path.join(HERE, "naskah.json")))["lines"]

# ---------- easing ----------
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
lerp = lambda a, b, u: a + (b - a) * u
smooth = lambda x: (lambda u: u * u * (3 - 2 * u))(clamp(x))
eout = lambda x: 1 - (1 - clamp(x)) ** 3


def spring(t, t0, d=.35, z=5.0, f=1.6):
    """0 -> 1 dengan overshoot lalu tenang."""
    u = (t - t0) / d
    return 0. if u <= 0 else 1 - math.exp(-z * u) * math.cos(2 * math.pi * f * u * .75)


def mix(a, b, u):
    """Campur dua pose (dict)."""
    o = dict(a)
    for k, v in b.items():
        w = a.get(k)
        if w is None or isinstance(v, (str, bool)):
            o[k] = v if u > .3 or w is None else w
        elif hasattr(v, "__len__"):
            o[k] = tuple(lerp(p, q, u) for p, q in zip(w, v))
        else:
            o[k] = lerp(w, v, u)
    return o


def seq(t, *keys, d=.3):
    """keys: (waktu, pose). Pindah pose dengan snap + overshoot + antisipasi kecil."""
    p = keys[0][1]
    for t0, q in keys[1:]:
        if t >= t0 - .08:
            if t < t0:
                p = mix(p, {"sq": .93}, 1)
            else:
                p = mix(p, {**q, "sq": 1 + .1 * math.exp(-6 * (t - t0) / d) * math.cos(12 * (t - t0) / d)}, spring(t, t0, d))
    return p


def talk(t, who):
    for a, b, w, *_ in LINES:
        if w == who and a <= t < b:
            f = abs(math.sin(t * 23.0) * .65 + math.sin(t * 37.0 + 1) * .35)
            return {"mo": .04 + .1 * f, "mw": .1 + .035 * abs(math.sin(t * 17)), "nod": .05 * math.sin(t * 21)}
    return {}


# ---------- dunia ----------
def world():
    sc = bpy.context.scene
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    w = sc.world or bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    N, L = nt.nodes.new, nt.links.new
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc, sep, ramp = N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB")
    L(tc.outputs["Generated"], sep.inputs[0]); L(sep.outputs[2], ramp.inputs[0]); L(ramp.outputs[0], bg.inputs[0])
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0, K.rgb("#d5f3f5")
    e[1].position, e[1].color = .75, K.rgb("#1b93d8")
    m = ramp.color_ramp.elements.new(.28); m.color = K.rgb("#63cbea")
    bg.inputs[1].default_value = 1.15
    l = bpy.data.lights.new("sun", "SUN")
    l.energy, l.angle, l.color = 4.6, math.radians(2.5), (1, .93, .8)
    o = bpy.data.objects.new("sun", l)
    sc.collection.objects.link(o)
    o.rotation_euler = (math.radians(48), 0, math.radians(-38))
    cd = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    cd.dof.use_dof = True
    return cam


class Film:
    def __init__(self):
        ttf = os.path.join(HERE, "font.ttf")
        if os.path.exists(ttf):
            K.FONT = bpy.data.fonts.load(ttf)
        self.cam = world()
        R = random.Random(3)
        # jalan pasar
        K.box(None, mat("road", "#737a88", rough=.9, kind="asphalt", color2="#59606e"), (0, 10, -.05), (7.6, 70, .1), 0)
        K.box(None, mat("ground", "#d8c9a8", rough=.95, kind="plaster", color2="#c7b48e"), (0, 20, -.12), (120, 110, .1), 0)
        yel = mat("lane", "#ffcf2e", rough=.7)
        for k in range(12):
            K.box(None, yel, (0, -9 + 2.3 * k, .004), (.2, 1.25, .008), .003)
        cb = mat("curb", "#e7e2d6", rough=.85)
        for s in (-1, 1):
            K.box(None, cb, (s * 5.7, 10, .06), (3.8, 70, .14), .04)
            for k in range(26):
                K.box(None, mat("curb2", "#e9443a", rough=.8) if k % 2 else mat("white", "#ffffff"), (s * 3.84, -9 + k * 1.3, .07), (.14, 1.3, .17), .02)
        self.podium = K.podium(); self.podium.location = (0, 7, 0)
        self.stalls, self.goods = [], []
        for i, (x, y, a) in enumerate([(-4.7, 2.2, 62), (4.8, 1.6, -62), (-5.2, 5.6, 50), (5.3, 5.2, -50), (-4.9, -2.0, 74), (4.9, -2.4, -74)]):
            r, g = K.stall(i, (x, y, .13), math.radians(a))
            self.stalls.append(r)
            self.goods += [(q, x, y) for q in g]
        self.rukos = []
        cols = ["#ffd166", "#ff8a7a", "#7fd1c7", "#f7a1c4", "#9cc9ff", "#ffe08a", "#ff9f5a", "#b9e08a", "#c9a7f0", "#ffb3a0"]
        for i, (x, y, w, h) in enumerate([(-9.6, 6, 4.4, 7.5), (9.8, 6.5, 4.4, 8.5), (-6.4, 13, 4.6, 8.5), (6.6, 13, 4.6, 10), (-11.5, 13, 4.6, 11),
                                          (11.8, 13.5, 4.6, 9), (-1.9, 17, 4.4, 9.5), (2.8, 17.5, 4.4, 8), (-10, 0, 4, 8), (10.2, 0, 4, 7.5)]):
            r = K.ruko((x, y, 0), w, h, cols[i], i)
            if abs(x) > 9 and y < 8:
                r.rotation_euler[2] = math.radians(70 if x < 0 else -70)
            self.rukos.append(r)
        K.lamp((-3.95, .1, .1), 1); K.lamp((3.95, 3.4, .1), -1)
        for i, (x, y, s) in enumerate([(-7.6, 9.4, 1.5), (7.6, 9.2, 1.7), (-7.3, .2, 1.2), (7.4, -.6, 1.3)]):
            K.tree((x, y, 0), s, i)
        cl = mat("cloud", "#ffffff", rough=1, emit=.12)
        for x, y, z, s in [(-24, 60, 30, 5), (17, 62, 38, 6), (-6, 70, 52, 6), (34, 66, 22, 5), (-38, 64, 46, 5), (2, 72, 24, 4), (25, 70, 58, 5)]:
            c = K.empty("cloud", None, (x, y, z))
            for k in range(8):
                r = s * (.55 + .5 * R.random())
                K.ball(c, cl, ((k - 3.5) * s * .5, R.uniform(-2, 2), R.uniform(-.2, .5) * s), (r, r * .7, r * .72), seg=22)
        # sampah pasar kosong: peti terbalik, keranjang, kertas
        self.mess = []
        for x, y, a, b in [(-2.7, -.6, .4, 0), (2.5, .3, 1.2, 1.57), (-2.5, 3.1, 2.2, 1.57), (2.9, 3.5, .3, 0), (-3.1, -3.6, 1, 0), (2.9, -3.3, 2.5, 1.57), (1.7, 4.4, .8, 0)]:
            self.mess.append(K.crate(None, None, (x, y, .36 if b else 0), (b, 0, a), 1.0)[0])
        pp = [mat("paper", "#fffdf2", rough=.9), mat("leafg", "#5fae3b", rough=.8), mat("cartonp", "#c98d52", rough=.9)]
        for k in range(46):
            s = R.choice([-1, 1])
            self.mess.append(K.box(None, pp[k % 3], (s * R.uniform(.9, 3.6), R.uniform(-5, 5), .02), (R.uniform(.12, .26), R.uniform(.1, .2), .015), .004,
                                   (R.uniform(-.25, .25), R.uniform(-.25, .25), R.uniform(0, 6))))
        # menara peti yang runtuh
        self.tower = []
        for k in range(12):
            c = K.crate(None, None, s=1.05)[0]
            self.tower.append((c, Vector(((k % 2) * .75 - .4, 0, (k // 2) * .43)), R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(.7, 1.3)))
        # tokoh
        self.judge = K.Stick("hakim", skin="#ffc08a", style="toga", scale=3.0)
        self.A = K.Stick("dio", skin="#ffd0a0", shirt="#ff7a1a", pants="#27406e", shoe="#ffd21f", style="hoodie", hair="cap")
        self.B = K.Stick("saksi", skin="#e8a46c", shirt="#7a3ff2", pants="#4a3b33", shoe="#19b5a5", style="vest", hair="#1c1420")
        self.gavel, self.toy = K.gavel(), K.toy_gavel()
        self.gavel.scale = (2.6,) * 3
        self.toy.scale = (2.8,) * 3
        self.truck = K.Truck()
        self.dust = [K.ball(None, mat("dust", "#fff1d6", rough=1, emit=.25), (0, 0, 0), 1, seg=14) for _ in range(18)]
        self.lines = [K.box(None, mat("spd", "#ffffff", emit=1), (0, 0, 0), (.03, 1, .03), .01) for _ in range(12)]
        self.load = []
        slots = [(-.5, .3), (.12, .32), (.6, .3), (-.42, .85), (.2, .82), (.62, .88), (-.5, 1.4), (.1, 1.35), (.58, 1.45), (-.2, 1.85)]
        for k, (x, y) in enumerate(slots):
            if k % 3 == 0:
                o = K.carton(self.truck.body)
            elif k % 3 == 1:
                o = K.crate(self.truck.body, ["#ff5a3c", "#ffd93b", "#7ac943"][k // 3 % 3], s=.78, seed=k)[0]
            else:
                o = K.sack(self.truck.body)
            self.load.append((o, Vector((x * .9, y, .78)), k))
        # laras pose dasar
        self.ref = {}

    # ----- pembantu per frame -----
    def set_cam(self, pos, tgt, lens=24, roll=0, shake=0, t=0, focus=None, fstop=5.6):
        p, q = Vector(pos), Vector(tgt)
        if shake:
            p += Vector((math.sin(t * 61) + math.sin(t * 37 + 1), 0, math.sin(t * 53 + 2) + math.sin(t * 29))) * shake * .5
            roll += shake * .25 * math.sin(t * 47)
        c = self.cam
        c.location = p
        c.rotation_euler = ((q - p).to_track_quat("-Z", "Y").to_matrix() @ Matrix.Rotation(roll, 3, "Z")).to_euler()
        c.data.lens = lens
        c.data.dof.focus_distance = (Vector(focus or tgt) - p).length
        c.data.dof.aperture_fstop = fstop

    def hold(self, g, st, side, tilt, scale, grip=.32):
        """Pasang benda di tangan tokoh (side 0/1), tilt = kemiringan gagang (rad, sumbu Y)."""
        h, _ = st.hand[side]
        s = st.root.scale[0]
        wp = st.root.location + st.root.rotation_euler.to_matrix() @ (Vector(h.location) * s)
        d = Vector((math.sin(tilt), -.12, math.cos(tilt)))
        g.location = wp + Vector((0, -.06 * s, .06 * s)) - d * grip * scale
        g.rotation_euler = (.12, tilt, 0)
        g.scale = (scale,) * 3

    def puff(self, t, t0, c, r=1.0, n=18):
        u = (t - t0) / .8
        for k, o in enumerate(self.dust):
            on = 0 < u < 1 and k < n
            o.hide_render = not on
            if on:
                a = k * 2.399
                d = r * eout(u) * (1 + .4 * (k % 3))
                o.location = (c[0] + d * math.cos(a), c[1] + d * math.sin(a) * .7, c[2] + .15 + .35 * eout(u) * (1 + k % 2))
                q = .17 * r ** .5 * math.sin(math.pi * min(1, u * .9 + .12)) * (1 - .35 * (k % 3) * .5)
                o.scale = (q,) * 3

    def frame(self, t):
        T = math.floor(t * 12 + 1e-6) / 12  # tokoh "on twos" (12 fps); kamera tetap mulus 24 fps
        J0 = dict(x=0, y=7.35, z=2.72, hL=(-.55, -.62, .56), hR=(.55, -.62, .56), kL="open", kR="fist", rL=-.3, rR=.2, ba=.9, bh=-.3, eye=.8, smile=-.7, look=(0, -.8))
        A0 = dict(x=.95, y=-.6, yaw=0, hL=(-.36, -.08, .66), hR=(.36, -.08, .66), smile=0, look=(0, 0), ba=-.35)
        B0 = dict(x=-1.15, y=-.3, yaw=.25, hL=(-.36, -.08, .66), hR=(.36, -.08, .66), smile=-.4)
        SHOCK = dict(eye=1.18, ew=1.1, ps=.5, bh=1.6, ba=-.6, mo=.1, mw=.09)
        J, A, B = dict(J0), dict(A0), dict(B0)
        full = 0 if t < 13.5 else 1        # pasar terisi lagi
        pop = 15.7                          # mulai lapak terisi
        gav = tl = None
        truck = None
        fall = None
        nload = 0
        showA = showB = True
        self.puff(0, 9, (0, 0, 0))
        idle = .012 * math.sin(T * 9)

        if t < 1.4:       # 1 palu raksasa jatuh, angle rendah lebar, guncang
            hit = .3
            a = smooth(T / hit) ** 2
            up = spring(T, hit + .3, .5)
            gav = lerp(lerp(.15, 1.32, a), .55, .8 * up)
            hz = lerp(lerp(1.55, .74, a), 1.3, .8 * up)
            J = mix(J0, dict(hR=(.62, -.5, hz), kR="fist", rR=gav, lean=.12 * a - .1 * up, hL=(-.75, -.4, .9), rL=-.5, look=(.3, -.9), smile=-1, **talk(T, "B") and {}), 1)
            J.update(mo=.12, mw=.12, ba=1.1)
            k = clamp((T - hit) / .12)
            b = abs(math.sin((T - hit) * 13)) * .35 * math.exp(-3 * max(0, T - hit)) if T > hit else 0
            A = mix(A0, dict(z=b, hL=(-.5, -.1, 1.75), hR=(.5, -.1, 1.75), look=(0, 1), nod=-.25, **SHOCK), k)
            B = mix(B0, dict(z=b * .7, hL=(-.42, -.1, 1.5), hR=(.42, -.1, 1.5), nod=-.2, yaw=.1, **SHOCK), k)
            sh = .22 * math.exp(-5 * (t - hit)) if t > hit else 0
            self.set_cam((.25, -5.3 + .12 * t, .5), (.15, 3, 2.95), 21, .03, sh, t, (0, 0, 1))
            self.puff(T, hit, (2.6, 5.6, 4.2), 1.3)
        elif t < 3.0:     # 2 saksi menunjuk, tertuduh gemetar
            u = t - 1.4
            B = seq(T, (0, {**B0, "hR": (.1, -.2, 1.2), "kR": "point", "rR": -.3}),
                    (1.75, dict(hR=(.78, -.15, .98), kR="point", rR=1.5, lean=.2, yaw=.35, ba=1.1, bh=-.2, look=(1, 0), hL=(-.38, .05, .85), kL="fist", fL=(-.28, 0, 0), fR=(.26, -.1, 0))), d=.25)
            tr = .025 * (1 if int(T * 12) % 2 else -1)
            A = {**A0, "x": .95 + tr, "hL": (-.24, -.3, 1.05), "hR": (.24, -.3, 1.05), "lean": .12, "yaw": -.3, "look": (-1, .1), **SHOCK, "mo": .05, "mw": .07}
            J.update(look=(0, -1), nod=.12)
            self.set_cam((-.12, -4.1, .55), (.02, 3, 2.0), 23, -.05, 0, t, (0, -.4, 1.2))
        elif t < 4.5:     # 3 close-up hakim, push-in
            u = t - 3
            J = seq(T, (0, J0), (3.15, dict(hR=(.5, -.85, 1.2), kR="open", rR=.35, tilt=.14, ba=.6, bh=.5, look=(.3, -.6), turn=.12)), d=.3)
            self.set_cam((.5, lerp(-.2, .9, smooth(u / 1.5)), 4.2), (.05, 7, 6.65), 27, .05, 0, t, (0, 6.4, 7))
        elif t < 5.4:     # 4 tertuduh melambai "nggak"
            w = math.sin(T * 26)
            A = {**A0, "hL": (-.42 + .14 * w, -.35, 1.3), "hR": (.42 + .14 * w, -.35, 1.3), "rL": -.2 + .4 * w, "rR": .2 + .4 * w, "turn": .28 * w, "lean": -.05 * w, **SHOCK, "ps": .7}
            showB = False
            self.set_cam((.95, -3.5, 1.3), (.95, 0, 1.33), 30, 0, 0, t, (.95, -.8, 1.4), 2.8)
        elif t < 6.7:     # 5 handheld, menunjuk menara peti runtuh
            u = t - 5.4
            B = seq(T, (0, {**B0, "x": -.75, "y": -.9, "yaw": .3}), (5.5, dict(hR=(.62, -.1, 1.5), kR="point", rR=.8, lean=-.12, look=(1, .9), nod=-.15, turn=.3, ba=-.6, bh=1, eye=1.15, hL=(-.45, -.1, 1.05), fL=(-.3, 0, 0))), d=.25)
            fall, showA = (5.65, (1.75, 2.0)), False
            self.set_cam((-.5 + .35 * u, -4.5, .45), (.35 + .2 * u, 3, lerp(1.6, 2.6, smooth(u))), 23, .07 * math.sin(u * 3), .035, t, (-.7, -.9, 1.3))
        elif t < 8.0:     # 6 saksi panik pegang kepala
            u = t - 6.7
            w = math.sin(T * 24)
            B = {**B0, "x": .35, "y": -1.2, "yaw": 0, "hL": (-.4, -.1, 1.68), "hR": (.4, -.1, 1.68), "rL": .7, "rR": -.7, "bL": (-1, 0, .3), "bR": (1, 0, .3), "tilt": .16 * w, "sq": 1 + .04 * w, **SHOCK}
            fall, showA = (6.8, (-2.0, 2.4)), False
            self.set_cam((.7 - .4 * u, -4.4, .5), (.05, 3, 2.3), 23, -.08 + .05 * u, .03, t, (.35, -1.2, 1.3))
        elif t < 8.9:     # 7 lari melintas
            u = t - 8.0
            ph = T * 21
            x = lerp(2.9, -2.9, (T - 8) / .9)
            B = {**B0, "x": x, "y": -1.3, "z": .12 * abs(math.sin(ph)), "yaw": -1.05, "pitch": .25, "hL": (-.4, -.3 * math.sin(ph) - .1, 1.6), "hR": (.4, .3 * math.sin(ph) - .1, 1.6),
                 "fL": (-.12, .38 * math.sin(ph), .25 * max(0, math.cos(ph))), "fR": (.12, -.38 * math.sin(ph), .25 * max(0, -math.cos(ph))), "fyL": 0, "fyR": 0, **SHOCK, "mo": .13}
            fall, showA = (8.0, (1.2, 2.6)), False
            J.update(look=(clamp(x / 2, -1, 1), -.9), tilt=.1)
            self.set_cam((.1, -5, .4), (x * .16, 3, 2.2), 22, .1 * math.cos(u * 4), .05, t, (0, -1.2, 1))
        elif t < 10.2:    # 8 hakim condong, crash zoom fisheye
            u = t - 8.9
            J = seq(T, (0, J0), (9.0, dict(pitch=.32, y=6.9, hs=1.12, hL=(-.6, -.9, .52), hR=(.6, -.9, .52), eye=1.15, ew=1.1, ps=.75, ba=.3, bh=.9, look=(0, -.55), nod=-.05)), d=.35)
            self.set_cam((0, lerp(.6, 2.1, eout(u / .35) * .8 + .2 * u / 1.3), 4.7), (0, 7, 6.6), 19, -.03, 0, t, (0, 5.6, 7))
        elif t < 12.2:    # 9 "Satu Gran Max." mobil jatuh dari langit
            land = 11.05
            A = seq(T, (0, {**A0, "x": -.98, "y": -1.3, "hL": (-.42, -.25, .98), "hR": (.42, -.25, .98), "rL": -1.2, "rR": 1.2, "bh": .7, "tilt": .15, "smile": .6, "ba": -.2, "look": (.3, .2)}),
                    (10.55, dict(hR=(.62, -.1, 1.45), kR="thumb", hL=(-.3, -.12, .72), kL="fist", rR=.6, rL=0, tilt=-.1, smile=1, look=(1, .3), bh=.6)))
            fallz = max(0, 11 * (1 - (T - 10.6) / (land - 10.6)) ** 1) if T > 10.6 else 12
            sq = 1 - .3 * math.exp(-6 * (T - land)) * math.cos(16 * (T - land)) if T >= land else 1.12
            truck = dict(x=1.0, y=1.5, z=fallz, yaw=.42, sq=sq)
            if T >= land:
                h = .25 * math.exp(-5 * (T - land)) * abs(math.sin((T - land) * 14))
                A["z"] = h
            self.puff(T, land, (.7, .9, 0), 2.0)
            showB = False
            sh = .16 * math.exp(-5 * (t - land)) if t > land else 0
            self.set_cam((.25, -5.6 + .25 * (t - 10.2), .55), (.02, 3, 2.1), 23, .04, sh, t, (0, -.6, 1.2))
        elif t < 13.5:    # 10 "Coba." palu diangkat mengancam
            J = seq(T, (0, {**J0, "hR": (.75, -.6, .9)}), (12.3, dict(hR=(.85, -.4, 1.75), lean=-.1, ba=1.1, look=(-.3, -.9), rR=.2, hL=(-.6, -.8, .8), kL="point", rL=-1.0)), d=.4)
            gav = lerp(1.0, .28, spring(T, 12.3, .4))
            truck = dict(x=1.0, y=1.5, yaw=.42)
            A = {**A0, "x": -.98, "y": -1.3, "yaw": .5, "hL": (-.3, -.3, .95), "hR": (.3, -.3, .95), "look": (.6, 1), "nod": -.3, "bh": 1, "smile": -.3, "eye": 1.1}
            showB = False
            self.set_cam((-.45, -5.7, .5), (.1, 3, 3.3), 21, -.05, 0, t, (0, 0, 1.3))
        elif t < 15.7:    # 11 muatan terbang masuk bak, kamera mundur pelan
            u = t - 13.5
            nload = (T - 13.6) / .17
            k = nload % 1 if 0 < nload < 11 else 1
            truck = dict(x=.35, y=.9, yaw=2.25, sq=1 - .05 * math.exp(-4 * k) * (1 if nload < 11 else 0))
            w = math.sin(T * 20)
            A = {**A0, "x": -1.35, "y": -1.3, "yaw": .45, "hL": (-.45, -.1, 1.45 + .2 * w), "hR": (.45, -.15, 1.45 - .2 * w), "smile": 1, "z": .06 * abs(w), "bh": .8, "look": (1, .2), "mo": .07, "mw": .11}
            J.update(eye=1.2, ps=.6, bh=1.5, ba=-.3, mo=.08, mw=.08, hL=(-.6, -.7, .6), hR=(.6, -.7, .6), kR="open")
            showB = False
            self.set_cam((-.3, -4.9 - .35 * u, 2.5 + .1 * u), (.05, 2.2, 1.75), 22, .02, 0, t, (.2, 0, 1.3))
        elif t < 18.0:    # 12 crane naik, pasar hidup lagi
            u = (t - 15.7) / 2.3
            nload = 99
            d = 8.5 * smooth((T - 15.6) / 2.4)
            truck = dict(x=1.75, y=3.0 - d, yaw=0, dist=d, sq=1 + .025 * math.sin(T * 25))
            J.update(hL=(-.85, -.3, 1.6), hR=(.85, -.3, 1.6), kR="open", rL=-.4, rR=.4, eye=1.2, ps=.6, bh=1.6, ba=-.4, mo=.11, mw=.1)
            w = abs(math.sin(T * 11))
            A = {**A0, "x": -1.2, "y": -1.0, "z": .3 * w, "yaw": .1, "hL": (-.5, 0, 1.75), "hR": (.5, 0, 1.75), "smile": 1, "mo": .09, "mw": .12, "eye": .8, "bh": 1}
            B = {**B0, "x": -2.3, "y": .4, "yaw": .4, "hL": (-.4, -.1, 1.6), "hR": (.4, -.1, 1.6), **SHOCK}
            e = smooth(u)
            self.set_cam((lerp(-.8, .6, e), lerp(-6.2, -11.0, e), lerp(1.0, 7.2, e)), (0, 4, lerp(3.4, 2.7, e)), 22, 0, 0, t, (0, 2, 2), 11)
        elif t < 20.2:    # 13 close-up hakim, palu mainan
            J = seq(T, (0, {**J0, "hR": (.6, -.8, .4), "eye": 1.2, "ps": .55, "bh": 1.4, "ba": -.4}),
                    (18.5, dict(hR=(.36, -1.0, 1.02), kR="fist", bh=.6, eye=1, ps=1, ba=-.1, smile=.7, look=(.6, -.5), tilt=.1, hL=(-.5, -.85, .62))), d=.35)
            tl = -.35
            if T > 18.95:
                h = abs(math.sin((T - 18.95) * 11)) if T < 19.55 else 1
                J["hR"] = (.36, -1.0, .74 + .28 * h)
                tl = lerp(.7, -.35, h)
            self.set_cam((.55, 1.35, 4.65), (.6, 7, 6.3), 20, .04, 0, t, (.1, 6, 6.6))
        elif t < 22.2:    # 14 bertiga, push-in pelan
            u = (t - 20.2) / 2
            B = seq(T, (0, {**B0, "yaw": .5}), (20.4, dict(hR=(.75, -.2, 1.05), rR=1.4, kR="open", hL=(-.4, -.05, .75), lean=.14, look=(1, 0), ba=-.3, bh=.8, eye=1.1)))
            A = {**A0, "x": 1.0, "yaw": -.15, "hL": (-.28, -.12, .72), "hR": (.28, -.12, .72), "kL": "fist", "kR": "fist", "rL": .3, "rR": -.3, "smile": .9, "look": (-.6, 0), "bh": .5, "tilt": -.08, "bz": idle}
            tl = .3 + .9 * abs(math.sin(T * 9))
            J = {**J0, "hR": (.62, -.8, 1.0 - .18 * abs(math.sin(T * 9))), "ba": -.2, "bh": .6, "eye": 1, "smile": 1, "look": (0, -.9), "tilt": .1 * math.sin(T * 4)}
            self.set_cam((0, lerp(-4.7, -4.0, u), .6), (.02, 3, 2.05), 23, .02, 0, t, (0, -.4, 1.3))
        elif t < 24.2:    # 15 medium close-up: jempol + kedip ke kamera
            u = t - 22.2
            A = seq(T, (0, {**A0, "smile": .8, "x": .0, "y": -1}), (22.35, dict(hR=(.42, -.55, 1.22), kR="thumb", rR=.05, lean=-.08, tilt=.1, smile=1, bh=.8)), d=.32)
            A["wink"] = 23.0 < T < 23.5
            A["bz"] = idle
            J.update(ba=-.2, bh=.6, eye=1, smile=1)
            showB = False
            self.set_cam((0, -3.75 + .2 * u, 1.35), (.04, 0, 1.36), 31, 0, .012, t * .35, (0, -1.3, 1.45), 2.4)
        elif t < 26.4:    # 16 pikap melaju ke kamera, angle cacing
            u = (T - 24.2) / 2.2
            d = 3.1 * eout(u) + 4 * u
            nload = 99
            br = math.exp(-5 * max(0, T - 25.55))
            truck = dict(x=.5, y=3.5 - 3.1 * eout(u), yaw=.2 + .3 * smooth(u), dist=d, sq=1 + .03 * math.sin(T * 30) * (1 - u), pitch=.05 * smooth((T - 25.1) * 3) * br)
            showA = showB = False
            J.update(ba=-.2, bh=.8, eye=1.1, smile=1, hL=(-.8, -.4, 1.4), hR=(.8, -.4, 1.4), kR="open", rL=-.3, rR=.3)
            uc = eout((t - 24.2) / 2.2)
            self.set_cam((-1.0, lerp(-1.6, -4.7, uc), .35), (.3, 3.2, lerp(1.7, 1.75, uc)), 21, .08, .02 * (1 - u), t, (.5, -1, 1), 5.6)
        else:             # 17 crane naik penutup
            u = smooth((t - 26.4) / 3.9)
            nload = 99
            truck = dict(x=.25, y=-.2, yaw=.62, sq=1 + .008 * math.sin(T * 30))
            w = math.sin(T * 9)
            A = {**A0, "x": -1.6, "y": -1.9, "yaw": .1, "hR": (.42, -.2, 1.62), "rR": .3 + .35 * w, "hL": (-.3, -.1, .72), "kL": "fist", "smile": 1, "bz": idle, "bh": .6, "tilt": .06 * w}
            B = {**B0, "x": 1.9, "y": -1.7, "yaw": -.2, "hL": (-.4, -.2, 1.55), "hR": (.4, -.2, 1.55), "kL": "thumb", "kR": "thumb", "rL": -.1, "rR": .1, "smile": 1, "ba": -.1, "bh": .6, "z": .1 * abs(w)}
            J = {**J0, "ba": -.2, "bh": .6, "eye": 1, "smile": 1, "hR": (.7, -.5, 1.25 + .1 * w), "rR": .3 * w, "kR": "open"}
            self.set_cam((lerp(.3, -.5, u), lerp(-7.0, -8.8, u), lerp(1.2, 4.4, u)), (0, 2, lerp(3.4, 3.1, u)), 23, 0, 0, t, (0, -.5, 1.2), 8)

        for st, p, who, on in ((self.judge, J, "J", True), (self.A, A, "A", showA), (self.B, B, "B", showB)):
            m = talk(T, who)
            if m:
                p = {**p, **m, "nod": p.get("nod", 0) + m["nod"]}
            st_show(st, on)
            if on:
                st.pose(p)
        K.show(self.gavel, gav is not None)
        if gav is not None:
            self.hold(self.gavel, self.judge, 1, gav, 2.6)
        K.show(self.toy, tl is not None)
        if tl is not None:
            self.hold(self.toy, self.judge, 1, tl, 4.2, .03)
        K.show(self.truck.root, truck is not None)
        if truck is not None:
            self.truck.pose(**truck)
            M = self.truck.root
            for o, slot, k in self.load:
                u = clamp((nload - k) / 3.2)
                if u <= 0:
                    K.show(o, False)
                    continue
                e = u
                src = Vector((-4.5 + 2.2 * (k % 5), 5.5 + (k % 3), 1.5))
                o.location = src.lerp(slot, e) + Vector((0, 0, 3.4 * 4 * e * (1 - e) * .8))
                o.rotation_euler = ((1 - e) * 5, (1 - e) * 3 * (-1) ** k, .15 * math.sin(k * 5))
                o.scale = tuple(x * (.78 if k % 3 == 1 else 1) for x in ((1.0,) * 3))
        for o in self.lines:
            o.hide_render = True
        for m in self.mess:
            K.show(m, t < pop)
        for i, (g, x, y) in enumerate(self.goods):
            s = 0 if t < pop else spring(T, pop + .1 + .045 * i, .45)
            K.show(g, s > .02)
            g.scale = (max(s, .01),) * 3
        for i, r in enumerate(self.stalls):  # atap lapak meloncat saat pasar hidup lagi
            b = T - pop - .15 * i
            r.scale = (1, 1, 1 + (.2 * math.exp(-4 * b) * math.sin(16 * b) if b > 0 else 0))
        for i, r in enumerate(self.rukos):
            b = T - pop - .12 * i
            r.scale = (1, 1, 1 + (.13 * math.exp(-4 * b) * math.sin(14 * b) if b > 0 else 0))
        for k, (c, p0, rx, ry, v) in enumerate(self.tower):
            K.show(c, fall is not None)
            if fall is None:
                continue
            t0, (bx, by) = fall
            u = max(0, T - t0 - .02 * (11 - k))
            sgn = 1 if bx > 0 else -1
            wob = .1 * math.sin(T * 15) * p0.z * (T < t0 + .2)
            z = p0.z + 2.2 * u * v - 7 * u * u
            if z < 0:
                z = .3 * abs(math.sin(u * 9)) * math.exp(-2.5 * u)
            c.location = (bx + p0.x + wob - sgn * u * 1.4 * (p0.z * .5 + .2), by - u * 1.5 * v * (p0.z * .4 + .2), z)
            c.rotation_euler = (rx * u * 5, ry * u * 5, rx * .15 + u * ry * 2)
        if fall:
            if T > fall[0] + .45:
                self.puff(T, fall[0] + .45, (fall[1][0], fall[1][1] - .6, 0), 1.6)


def st_show(st, on):
    K.show(st.root, on)


def render_setup(size, spp, threads=0):
    r = bpy.context.scene.render
    s = bpy.context.scene
    r.engine = "CYCLES"
    c = s.cycles
    c.device, c.samples, c.use_denoising, c.denoiser = "CPU", spp, True, "OPENIMAGEDENOISE"
    c.use_adaptive_sampling, c.adaptive_threshold = True, .06
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 2, 1, 1, 0, 6
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 3
    try:
        c.denoising_prefilter, c.denoising_quality = "FAST", "BALANCED"
    except Exception:
        pass
    r.use_persistent_data = True
    r.resolution_x, r.resolution_y, r.resolution_percentage = size, size * 16 // 9, 100
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = 95
    s.view_settings.view_transform = "Standard"
    s.view_settings.look = "Medium High Contrast" if False else "None"
    if threads:
        r.threads_mode, r.threads = "FIXED", threads


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    ap.add_argument("--range", nargs=2, type=int)
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--size", type=int, default=360)
    ap.add_argument("--spp", type=int, default=12)
    ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    f = Film()
    render_setup(a.size, a.spp, a.threads)
    print("siap", round(time.time() - t0, 1), "dtk", flush=True)
    if a.stills:
        jobs = [(float(x), f"s_{float(x):05.2f}.jpg") for x in a.stills.split(",")]
    else:
        jobs = [(i / FPS, f"f_{i:04d}.jpg") for i in range(a.range[0], a.range[1], a.step)]
    last = None
    for t, n in jobs:
        p = os.path.join(a.out, n)
        if not a.stills and os.path.exists(p):
            continue
        t1 = time.time()
        f.frame(t)
        # kamera diam + tokoh 12 fps -> frame ganjil identik, cukup disalin
        key = (math.floor(t * 12 + 1e-6), tuple(round(v, 5) for v in (*f.cam.location, *f.cam.rotation_euler)))
        if last and last[0] == key and os.path.exists(last[1]):
            shutil.copy(last[1], p)
            continue
        last = (key, p)
        bpy.context.scene.render.filepath = p + ".tmp.jpg"
        bpy.ops.render.render(write_still=True)
        os.replace(p + ".tmp.jpg", p)
        print(n, round(time.time() - t1, 2), flush=True)
