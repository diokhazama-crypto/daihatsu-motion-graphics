"""Lembar karakter Mama Nadia (video Ayla): python3 referensi/lembar_mama.py -> referensi/Mama_lembar_karakter.png (CH['mama'] di aset_dio.py)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(os.path.join(ROOT, 'kerja', 'ep903'))
import cairo
import aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text
lib.VOLUME = True; lib.LENTUR = True
W, H = 2300, 900
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('#FBF3EC')); g.add_color_stop_rgb(1, *hx('#E9D9CC')); c.set_source(g); c.paint()
POSE = [("SANTAI", dict(aF=(12, 18), aB=(-10, -14), expr='smile', eyes='open', hold=D.tas_tangan)),
        ("MIKIR BENSIN", dict(aF=(150, -150), aB=(-30, 90), expr='frown', eyes='open', brows='up', look=(4, -4))),
        ("TAMPAK 3/4", dict(aF=(30, -60), aB=(-10, -14), expr='grin', eyes='happy', tq=.55, hold=D.tas_tangan)),
        ("HEMAT!", dict(aF=(100, -15), thumb=True, expr='grin', eyes='happy', brows='up', tq=.55))]
for i, (lbl, po) in enumerate(POSE):
    x = 220 + i * 470
    lib.person(c, x, 800, 'mama', po, s=1.45, t=1.0 + i * .7)
    text(c, lbl, x, 860, 28, hx('#7A4A2E'), font="Inter Black")
lib.person(c, 2100, 800, 'dio', {'aF': (12, 18), 'aB': (-10, -14), 'expr': 'smile', 'look': (-5, 0)}, s=1.45, t=1.0, flip=True)
text(c, "PEMBANDING: DIO", 2100, 860, 24, hx('#7A4A2E'), font="Inter Black")
text(c, "MAMA NADIA - IBU MUDA, SIMPEL & CANTIK", W / 2, 46, 44, hx('#7A4A2E'), font="Inter Black")
s.write_to_png(os.path.join(ROOT, 'referensi', 'Mama_lembar_karakter.png')); print('ok')
