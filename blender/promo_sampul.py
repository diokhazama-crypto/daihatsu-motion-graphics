"""Gambar sampul promo: Sigra menerobos angka 2027, Dio kaget di balik kemudi.  python promo_sampul.py <keluar.png> [skala] [sampel]"""
import sys, os
K_ = sys.argv[1:]; sys.argv = ['x', 'diam']

from promo_gerak import *; import promo_gerak as PG_
p = PG_.mulai('p1'); p(1.1); M, st = mobil_di(96); H['G'].rotation_euler[1] = math.radians(-3.5)
PG_.dio(1.0, [('teriak', 1)], rasa='teriak', mata='lebar', alis=-.7, naik=9, kepala_rot=(-10, 6, 10))
R = random.Random(8); h = math.degrees(belok(96))
for i, (o, x, y, z, rx, ry, rz, sk) in enumerate(zip(H['h'], (-3.2, -3.9, -3.9, -3.0), (-3.9, -1.35, 1.35, 4.0), (4.6, 5.5, 5.3, 4.3), (.05, -.12, .10, -.05), (-.26, .10, -.12, .30), (.10, .05, -.05, -.12), (.60, .60, .60, .60))):
    o.matrix_world = M@Matrix.Translation((x, y, z))@Matrix.Rotation(pi/2+rz, 4, 'Z')@Matrix.Rotation(ry, 4, 'Y')@Matrix.Rotation(rx, 4, 'X')@Matrix.Scale(sk, 4); o.hide_render = False
for o in H['b']:
    a = R.uniform(-pi, pi); r = R.uniform(3.6, 6.5); o.matrix_world = M@Matrix.Translation((R.uniform(-3, 3.2), r*S(a)*.9, max(.4, 4.2+r*.75*Co(a))))@Matrix.Rotation(R.uniform(0, 6), 4, (.5, .6, .62))@Matrix.Scale(R.uniform(.55, 1.0), 4); o.hide_render = False
[setattr(o[0], 'hide_render', True) for o in H['kr']]
kamera(M, 0, (.3, -.25, 3.35), 14.2, h+72, 4, 40)
bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = 2; simpan(os.path.abspath(K_[0]), float(K_[1]), int(K_[2])); print('JADI')
