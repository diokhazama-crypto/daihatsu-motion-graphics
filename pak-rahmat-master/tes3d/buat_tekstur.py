"""Tekstur PNG untuk dunia 3D, digambar dengan aset kartun 2D (supaya gaya tetap sama)."""
import os, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import cairo, aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text, rrect, fs, fill, OUT
from aset_efek import grad, kotak_grad
OUTD = os.path.join(ROOT, 'plate3d', 'tex'); os.makedirs(OUTD, exist_ok=True)
NAVY = hx('#1F2F6B'); MERAH = hx('#D7141A')

def simpan(s, nama): s.write_to_png(os.path.join(OUTD, nama)); print(nama)

# Gran Max (samping) transparan
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1000, 520); c = cairo.Context(s)
lib.gran_max(c, 30, 500, 1.0, 0, False, 0, cargo=False); simpan(s, 'granmax.png')
# poster promo
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 420, 470); c = cairo.Context(s)
kotak_grad(c, 4, 4, 412, 462, 14, hx('#F0363A'), hx('#A30E13'), 7)
text(c, "PROMO", 210, 60, 54, (1, 1, 1)); text(c, "AKHIR TAHUN", 210, 115, 36, hx('#FFE14D'))
c.save(); c.translate(20, 370); c.scale(.42, .42); lib.gran_max(c, 0, 0, 1.0, 0, False, 0, cargo=False); c.restore()
kotak_grad(c, 60, 380, 300, 70, 35, hx('#FFF08A'), hx('#F2C230'), 5); text(c, "DP RINGAN!", 210, 415, 36, OUT); simpan(s, 'poster_promo.png')
# papan sales terbaik
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 400, 470); c = cairo.Context(s)
kotak_grad(c, 4, 4, 392, 462, 14, hx('#304A9C'), hx('#16224F'), 7)
text(c, "SALES TERBAIK", 200, 55, 40, (1, 1, 1)); text(c, "BULAN INI", 200, 100, 30, hx('#FFE14D'))
c.arc(200, 260, 110, 0, 2 * math.pi); fs(c, (1, 1, 1), 6)
for k in range(5):
    a1 = -math.pi / 2 + k * 2 * math.pi / 5; a2 = a1 + math.pi / 5
    (c.move_to if k == 0 else c.line_to)(200 + 80 * math.cos(a1), 260 + 80 * math.sin(a1)); c.line_to(200 + 34 * math.cos(a2), 260 + 34 * math.sin(a2))
c.close_path(); fs(c, hx('#F2C230'), 5); text(c, "IBU IRA", 200, 425, 40, (1, 1, 1)); simpan(s, 'poster_sales.png')
# papan target
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 700, 430); c = cairo.Context(s)
kotak_grad(c, 4, 4, 692, 422, 14, (1, 1, 1), hx('#E4E8EE'), 7)
c.rectangle(4, 4, 692, 80); fill(c, NAVY); text(c, "TARGET BULAN INI", 350, 44, 40, (1, 1, 1))
for k, hgt in enumerate((60, 110, 90, 170, 230)):
    col = hx(['#2E86DE', '#2EAD6B', '#F2C230', '#F07D2B', '#D7141A'][k]); kotak_grad(c, 60 + k * 110, 390 - hgt, 70, hgt, 6, col, col, 4)
lib.line(c, [(80, 340), (190, 290), (300, 310), (410, 220), (530, 140)], 8, MERAH, outline=False); simpan(s, 'papan_target.png')
# spanduk vertikal
for nm, l1, l2, col in (('spanduk_bunga.png', "BUNGA", "0%", hx('#2EAD6B')), ('spanduk_service.png', "SERVICE", "GRATIS", hx('#F07D2B'))):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 140, 440); c = cairo.Context(s)
    kotak_grad(c, 8, 8, 124, 424, 10, tuple(min(1, v + .2) for v in col), tuple(v * .75 for v in col), 5)
    text(c, l1, 70, 90, 26, (1, 1, 1)); text(c, l2, 70, 190, 44 if len(l2) < 4 else 26, hx('#FFF6C9')); simpan(s, nm)
# papan iklan stadion
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2400, 90); c = cairo.Context(s)
c.rectangle(0, 0, 2400, 90); c.set_source(grad(c, 0, 0, 2400, 0, [(0, MERAH), (.5, hx('#F2C230')), (1, MERAH)])); c.fill()
for k in range(4): text(c, "MIMPI JADI PEMAIN BOLA", 300 + k * 600, 45, 34, (1, 1, 1))
simpan(s, 'iklan_stadion.png')
