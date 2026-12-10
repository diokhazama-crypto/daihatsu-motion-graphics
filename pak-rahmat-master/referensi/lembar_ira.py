"""Lembar karakter Ibu Ira: python3 referensi/lembar_ira.py -> referensi/Ira_lembar_karakter.png (CH['ira'] di aset_dio.py)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(os.path.join(ROOT, 'referensi'))
import cairo
import aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text
W, H = 2300, 900
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('#EEF2F8')); g.add_color_stop_rgb(1, *hx('#C9D3E3')); c.set_source(g); c.paint()
POSE = [("SANTAI", dict(aF=(12, 18), aB=(-10, -14), expr='smile', eyes='open')),
        ("ELUS PERUT", dict(aF=(30, -88), aB=(-28, 84), expr='smile', eyes='happy', brows='up')),
        ("CAPEK", dict(aF=(150, -150), aB=(-30, 90), expr='frown', eyes='half', brows='up', tilt=6)),
        ("SEMANGAT JUALAN", dict(aF=(100, -15), thumb=True, expr='grin', eyes='happy', brows='up'))]
for i, (lbl, po) in enumerate(POSE):
    x = 200 + i * 440
    lib.person(c, x, 800, 'ira', po, s=1.45, t=1.0 + i * .7)
    text(c, lbl, x, 860, 28, hx('#1F2F6B'), font="Inter Black")
lib.person(c, 2080, 800, 'pakbos', {'aF': (40, -100), 'aB': (-40, 100), 'expr': 'smile', 'eyes': 'half', 'brows': 'smug', 'look': (-5, 0)}, s=1.45, t=1.0)
text(c, "PEMBANDING: PAK BOS", 2080, 860, 24, hx('#1F2F6B'), font="Inter Black")
text(c, "IBU IRA - SALES DAIHATSU", W / 2, 46, 44, hx('#1F2F6B'), font="Inter Black")
s.write_to_png('Ira_lembar_karakter.png'); print('ok')
