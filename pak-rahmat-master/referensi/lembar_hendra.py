"""Lembar karakter Pak Hendra (SPV): python3 referensi/lembar_hendra.py -> referensi/Hendra_lembar_karakter.png (CH['hendra'] di aset_dio.py)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(os.path.join(ROOT, 'referensi'))
import cairo
import aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text
W, H = 2300, 900
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('#F4F1EE')); g.add_color_stop_rgb(1, *hx('#D8D2CC')); c.set_source(g); c.paint()
POSE = [("SANTAI", dict(aF=(12, 18), aB=(-10, -14), expr='smile', eyes='open')),
        ("MARAH", dict(aF=(92, -6), aB=(-40, 100), expr='o', mouth=.6, eyes='squint', brows='angry', look=(6, 0))),
        ("NYURUH KE SANA", dict(aF=(150, -40), aB=(-10, -14), expr='flat', eyes='open', brows='angry', look=(6, -2))),
        ("KACAK PINGGANG", dict(aF=(40, -100), aB=(-40, 100), expr='frown', eyes='squint', brows='angry', look=(4, 0)))]
for i, (lbl, po) in enumerate(POSE):
    x = 200 + i * 440
    lib.person(c, x, 800, 'hendra', po, s=1.45, t=1.0 + i * .7)
    text(c, lbl, x, 860, 28, hx('#8E1020'), font="Inter Black")
lib.person(c, 2080, 800, 'ira', {'aF': (30, -88), 'aB': (-28, 84), 'expr': 'frown', 'eyes': 'half', 'brows': 'up', 'look': (-5, 0)}, s=1.45, t=1.0, flip=True)
text(c, "PEMBANDING: IBU IRA", 2080, 860, 24, hx('#8E1020'), font="Inter Black")
text(c, "PAK HENDRA - SPV DAIHATSU", W / 2, 46, 44, hx('#8E1020'), font="Inter Black")
s.write_to_png('Hendra_lembar_karakter.png'); print('ok')
