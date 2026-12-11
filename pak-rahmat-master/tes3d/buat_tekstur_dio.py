"""Tekstur poster showroom DIO SERIES (lebih 3D): promo Gran Max & Dio sales terbaik bulan ini (setengah badan)."""
import os, sys, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT)
import cairo
import aset_efek  # noqa: F401  (memuat CH lengkap)
import aset_dio as D, aset_dasar as lib
from aset_dasar import hx, text, rrect, fs, fill, OUT
from aset_efek import kotak_grad
OUTD = os.path.join(ROOT, 'plate3d', 'tex')
W, H = 840, 940

def simpan(s, nama): s.write_to_png(os.path.join(OUTD, nama)); print(nama)

def rg(x, y, r, stops):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, col in stops: g.add_color_stop_rgba(o, *col[:3], col[3] if len(col) > 3 else 1)
    return g

def lg(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col in stops: g.add_color_stop_rgba(o, *col[:3], col[3] if len(col) > 3 else 1)
    return g

def teks3d(c, s, x, y, size, depan, sisi, dalam=10):
    """huruf timbul: lapisan sisi gelap bertumpuk lalu muka depan bergradasi."""
    for k in range(dalam, 0, -1): text(c, s, x + k * .6, y + k, size, sisi, OUT, 0)
    text(c, s, x, y, size, depan, OUT, 10)

def sinar(c, cx, cy, n, a, col):
    c.save(); c.translate(cx, cy)
    for k in range(n):
        c.rotate(2 * math.pi / n); c.move_to(0, 0); c.line_to(1200, -90); c.line_to(1200, 90); c.close_path()
        c.set_source_rgba(*col, a if k % 2 else a * .4); c.fill()
    c.restore()

def bingkai(c, atas, bawah):
    rrect(c, 0, 0, W, H, 26); c.set_source(lg(0, 0, 0, H, [(0, atas), (1, bawah)])); c.fill()
    rrect(c, 14, 14, W - 28, H - 28, 20); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(4); c.stroke()
    c.rectangle(0, 0, W, H * .42); c.set_source(lg(0, 0, 0, H * .42, [(0, (1, 1, 1, .22)), (1, (1, 1, 1, 0))])); c.fill()   # kilap kaca

# ------------------------------------------------------------ PROMO GRAN MAX
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
bingkai(c, hx('#FF4A4A'), hx('#7E070C'))
c.save(); rrect(c, 0, 0, W, H, 26); c.clip()
sinar(c, W / 2, 560, 18, .10, (1, .9, .6))
c.rectangle(0, 600, W, H - 600); c.set_source(lg(0, 600, 0, H, [(0, hx('#5E0509')), (1, hx('#2A0204'))])); c.fill()       # lantai studio
c.save(); c.translate(W / 2, 700); c.scale(1, .22); c.arc(0, 0, 380, 0, 2 * math.pi); c.restore()
c.set_source(rg(W / 2, 700, 380, [(0, (1, .95, .8, .55)), (1, (1, .9, .7, 0))])); c.fill()                          # sorot lantai
# pantulan mobil di lantai
c.save(); c.translate(0, 1404); c.scale(1, -1); c.translate(70, 0); c.scale(.72, .72)
lib.gran_max(c, 0, 0, 1.0, 0, False, 0, cargo=False); c.restore()
c.rectangle(0, 702, W, H); c.set_source(lg(0, 702, 0, 900, [(0, hx('#5E0509') + (.55,)), (1, hx('#2A0204') + (1,))])); c.fill()
c.save(); c.translate(W / 2, 706); c.scale(1, .08); c.arc(0, 0, 330, 0, 2 * math.pi); c.restore()
c.set_source(rg(W / 2, 706, 330, [(0, (0, 0, 0, .7)), (1, (0, 0, 0, 0))])); c.fill()                                  # bayangan
c.save(); c.translate(70, 702); c.scale(.72, .72); lib.gran_max(c, 0, 0, 1.0, 0, False, 0, cargo=False); c.restore()
for x, y, r in ((150, 330, 16), (700, 300, 22), (640, 470, 12), (210, 520, 10)): D.spark(c, x, y, r, 1) if hasattr(D, 'spark') else lib.spark(c, x, y, r)
teks3d(c, "PROMO", W / 2, 120, 120, (1, 1, 1), hx('#6E050B'), 12)
teks3d(c, "AKHIR TAHUN", W / 2, 230, 70, hx('#FFE14D'), hx('#8A5A00'), 8)
c.restore()
kotak_grad(c, 130, 790, 580, 110, 55, hx('#FFF08A'), hx('#E9A80F'), 7)
c.save(); rrect(c, 140, 796, 560, 46, 30); c.set_source_rgba(1, 1, 1, .35); c.fill(); c.restore()
text(c, "DP RINGAN!", W / 2, 845, 64, OUT, OUT, 0)
simpan(s, 'poster_promo_dio.png')

# ------------------------------------------------------------ SALES TERBAIK: DIO (setengah badan)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
bingkai(c, hx('#3A5BC4'), hx('#0E1740'))
c.save(); rrect(c, 0, 0, W, H, 26); c.clip()
sinar(c, W / 2, 470, 20, .09, (1, .9, .5))
c.arc(W / 2, 470, 290, 0, 2 * math.pi); c.set_source(rg(W / 2, 430, 290, [(0, (1, .95, .7, .55)), (1, (1, .9, .5, 0))])); c.fill()
c.save(); c.rectangle(0, 0, W, 770); c.clip()                                                                         # potong pinggang
lib.person(c, W / 2 - 20, 1090, 'dio', dict(expr='grin', eyes='happy', brows='normal', aF=(100, -15), aB=(-10, -14), thumb=True, tq=.35), s=1.55, t=0)
c.restore()
c.rectangle(0, 740, W, 30); c.set_source(lg(0, 740, 0, 770, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, .35))])); c.fill()
for x, y, r in ((130, 300, 20), (720, 340, 24), (690, 560, 12), (160, 560, 14)): lib.spark(c, x, y, r)
teks3d(c, "SALES TERBAIK", W / 2, 90, 78, (1, 1, 1), hx('#0E1740'), 9)
teks3d(c, "BULAN INI", W / 2, 175, 58, hx('#FFE14D'), hx('#8A5A00'), 7)
c.restore()
# pita nama emas
c.move_to(60, 780); c.line_to(W - 60, 780); c.line_to(W - 20, 835); c.line_to(W - 60, 890); c.line_to(60, 890); c.line_to(20, 835); c.close_path()
c.set_source(lg(0, 780, 0, 890, [(0, hx('#FFF1A8')), (.5, hx('#F2C230')), (1, hx('#B07A06'))])); c.fill_preserve()
c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
text(c, "MAS DIO", W / 2, 835, 66, OUT, OUT, 0)
for x in (110, W - 110):                                                                                              # medali bintang
    c.arc(x, 700, 46, 0, 2 * math.pi); c.set_source(rg(x - 10, 690, 46, [(0, hx('#FFF1A8')), (1, hx('#D49A0A'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    for k in range(5):
        a1 = -math.pi / 2 + k * 2 * math.pi / 5; a2 = a1 + math.pi / 5
        (c.move_to if k == 0 else c.line_to)(x + 30 * math.cos(a1), 700 + 30 * math.sin(a1)); c.line_to(x + 12 * math.cos(a2), 700 + 12 * math.sin(a2))
    c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
simpan(s, 'poster_sales_dio.png')
