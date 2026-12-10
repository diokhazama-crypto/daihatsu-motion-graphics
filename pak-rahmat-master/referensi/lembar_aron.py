"""Lembar karakter Aron (KIDAL): python3 referensi/lembar_aron.py -> referensi/Aron_lembar_karakter.png (CH['aron'], CH['aron_sales'] di aset_dio.py)."""
import os, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(os.path.join(ROOT, 'referensi'))
import cairo
import aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text, rrect, fs
W, H = 3100, 960
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx('#EAF6EC')); g.add_color_stop_rgb(1, *hx('#BFE0C4')); c.set_source(g); c.paint()
POSE = [("SANTAI", 'aron_sales', dict(aF=(12, 18), aB=(-10, -14), expr='smile', eyes='open'), None),
        ("GIRING BOLA (KIRI)", 'aron_sales', dict(aF=(30, 30), aB=(-30, 30), expr='grin', eyes='open', brows='up', step=1, look=(4, 4)), 'giring'),
        ("TENDANG KAKI KIRI", 'aron_sales', dict(aF=(60, 40), aB=(-120, -20), expr='o', mouth=.4, eyes='wide', brows='angry', tendang=1.0, look=(6, 2)), 'tendang'),
        ("SELEBRASI ALA IDOLA", 'aron_sales', dict(aF=(55, 30), aB=(-55, -30), expr='o', mouth=.8, eyes='squint', brows='angry'), 'siuu'),
        ("PEGANG BOLA (KIRI)", 'aron_sales', dict(aF=(30, -60), aB=(-10, -14), expr='grin', eyes='open', brows='up',
                                                   hold=lambda c, h: D.bola(c, h[0] + 6, h[1] - 10, 30)), None),
        ("MIMPI: JERSEY NO. 7", 'aron', dict(aF=(155, -30), aB=(-155, 30), expr='grin', eyes='happy', brows='up'), None)]
for i, (lbl, who, po, prop) in enumerate(POSE):
    x = 220 + i * 490
    lib.person(c, x, 840 - (70 if prop == 'siuu' else 0), who, po, s=1.45, t=1.0 + i * .7)
    if prop == 'giring': D.bola(c, x + 95, 840 - 24, 34, 1.0)
    if prop == 'tendang':
        D.bola(c, x + 330, 520, 34, 2.0)
        for k in range(3):
            c.move_to(x + 230 - k * 30, 590 + k * 20); c.line_to(x + 290 - k * 30, 560 + k * 20); c.set_source_rgba(0, 0, 0, .35); c.set_line_width(5); c.stroke()
    if prop == 'siuu':
        c.save(); c.translate(x + 250, 170); c.rotate(.08)
        rrect(c, -150, -50, 300, 100, 30); fs(c, (1, 1, 1), 6); text(c, "SIUUU!", 0, 0, 56, hx('#D7141A'), font="Inter Black")
        c.restore()
        c.save(); c.translate(x, 845); c.scale(1, .18); g2 = cairo.RadialGradient(0, 0, 5, 0, 0, 120)
        g2.add_color_stop_rgba(0, 0, 0, 0, .3); g2.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g2); c.arc(0, 0, 120, 0, 2 * math.pi); c.fill(); c.restore()
    text(c, lbl, x, 912, 28, hx('#1E5A2A'), font="Inter Black")
c.save(); c.translate(W - 170, 120); c.rotate(.08)
rrect(c, -140, -48, 280, 96, 20); fs(c, hx('#D7141A'), 7); text(c, "KIDAL!", 0, 0, 56, (1, 1, 1), font="Inter Black")
c.restore()
text(c, "ARON - SALES DAIHATSU (KIDAL, HOBI BOLA)", W / 2, 50, 44, hx('#1E5A2A'), font="Inter Black")
s.write_to_png('Aron_lembar_karakter.png'); print('ok')
