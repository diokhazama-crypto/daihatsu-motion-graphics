"""PUSTAKA EFEK & LATAR (dari video Ibu Ira ep901 & Aron ep902). STANDAR untuk video berikutnya.
Pakai di episode:  from aset_efek import *

Kamera parallax : kam(keys) / kamf(fn) sebagai kamera adegan (mencatat CAM), lapisan(c, f, fn) gambar lapisan dengan faktor parallax
                  (0 = langit diam, 1 = tanah, >1 = lapisan depan).
Latar mirip 3D  : showroom_bg (dealer Daihatsu ramai), showroom_px (showroom + parallax + pilar, lampu_gantung, AO, tekstur_lantai,
                  sinar_jendela, debu), lapangan_bg (lapangan bola di samping dealer: langit, burung, pohon, kabut, gedung_dealer 2,5D,
                  mobil lewat, pagar, rumput bertekstur, bayangan awan, gawang 2,5D), stadion_bg (stadion malam, kilatan kamera penonton).
Tokoh           : street_people (tokoh + depth of field), orang_kilap (tokoh + pantulan di lantai mengilap), pengunjung (figuran).
Partikel/efek   : debu_cahaya, bokeh, rumput_terbang, confetti_, daun_gugur, api_bola, jejak_bola, garis_laju, lampu_sorot, balon, hati_.
Properti        : kursi, bayi (bedong / berdasi / lanyard), pilar, lampu_gantung, gawang, gedung_dealer; grad/kotak_grad (warna bergradasi).
Lainnya di gaya.py: TRANSISI = 0.3 (crossfade antaradegan), CTA = None, WATERMARK = None. Slow-motion & stiker: lihat episode/ep902.py
(KICK/bola_tendang/cam_gol, efek_atas SLOW MOTION, stiker HAHA) sebagai contoh.
"""
from aset_dio import *
from aset_dasar import bulb_glow
import aset_dio as _D

NAVY = hx('#1F2F6B'); MERAH = hx('#D7141A')
CAM = [540.0, 960.0, 1.0]          # kamera terakhir (diisi kam/kamf) untuk parallax


def grad(c, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, col, *a in stops: g.add_color_stop_rgba(o, *col, a[0] if a else 1)
    return g

def kotak_grad(c, x, y, w, h, r, c1, c2, lw=6, vertikal=True):
    rrect(c, x, y, w, h, r)
    c.set_source(grad(c, x, y, x if vertikal else x + w, y + h if vertikal else y, [(0, c1), (1, c2)])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(lw); c.stroke()

def balon(c, x, y, r, col, t, ph=0.0):
    yy = y + 6 * math.sin(t * 1.6 + ph)
    c.move_to(x, yy + r); c.curve_to(x + 8, yy + r + 40, x - 8, yy + r + 80, x + 4, yy + r + 120); c.set_source_rgba(.3, .3, .3, .6); c.set_line_width(2); c.stroke()
    g = cairo.RadialGradient(x - r * .35, yy - r * .4, r * .1, x, yy, r * 1.1)
    g.add_color_stop_rgb(0, *[min(1, v + .45) for v in col]); g.add_color_stop_rgb(1, *[v * .75 for v in col])
    c.save(); c.translate(x, yy); c.scale(1, 1.15); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(3); c.stroke()

def lampu_sorot(c, x, ytop, ybot, w, a=.16):
    c.move_to(x - 30, ytop); c.line_to(x + 30, ytop); c.line_to(x + w, ybot); c.line_to(x - w, ybot); c.close_path()
    c.set_source(grad(c, 0, ytop, 0, ybot, [(0, (1, .97, .82), a), (1, (1, .97, .82), 0)])); c.fill()
    g = cairo.RadialGradient(x, ybot + 40, 10, x, ybot + 40, w * 1.1)
    g.add_color_stop_rgba(0, 1, .96, .8, a * 1.6); g.add_color_stop_rgba(1, 1, .96, .8, 0)
    c.save(); c.translate(x, ybot + 40); c.scale(1, .22); c.translate(-x, -(ybot + 40)); c.set_source(g)
    c.arc(x, ybot + 40, w * 1.1, 0, 2 * math.pi); c.fill(); c.restore()

def pengunjung(c, t, who, x, y, s, flip=False, **po):
    po = dict(po); po.setdefault('eyes', 'open'); po.setdefault('expr', 'smile')
    E.person(c, x, y, who, po, s=s, t=t, flip=flip)

def showroom_bg(c, t):
    """showroom dealer Daihatsu yang ramai & detail (koordinat dunia, lantai y 1340); warna bergradasi + cahaya."""
    if _D.MODE[0] == 'fg': return                       # saat close-up: latar sudah digambar (blur)
    # dinding bergradasi + panel
    c.rectangle(-3000, -3000, 9000, 4340); c.set_source(grad(c, 0, 0, 0, 1340, [(0, hx('#F7F4EF')), (.6, hx('#E6E9EE')), (1, hx('#CDD3DB'))])); c.fill()
    for k in range(-6, 16):
        x0 = k * 260
        c.rectangle(x0, 290, 130, 1050); c.set_source(grad(c, x0, 0, x0 + 130, 0, [(0, (1, 1, 1), .0), (.5, (1, 1, 1), .18), (1, (1, 1, 1), 0)])); c.fill()
        c.move_to(x0, 290); c.line_to(x0, 1340); c.set_source_rgba(0, 0, 0, .06); c.set_line_width(3); c.stroke()
    # plafon + lampu downlight
    c.rectangle(-3000, -3000, 9000, 3140); c.set_source(grad(c, 0, -200, 0, 140, [(0, hx('#3A3F48')), (1, hx('#596170'))])); c.fill()
    for k in range(-4, 14):
        ell(c, k * 300 + 100, 110, 34, 10); fill(c, hx('#FFF6D8'))
    # pita merah DAIHATSU bergradasi
    c.rectangle(-3000, 140, 9000, 140); c.set_source(grad(c, 0, 140, 0, 280, [(0, hx('#F0262C')), (.55, hx('#D7141A')), (1, hx('#A50E13'))])); c.fill()
    c.rectangle(-3000, 148, 9000, 8); fill(c, (1, 1, 1), .25)
    text(c, "DAIHATSU", 1006, 218, 120, (0, 0, 0), font="Inter Black", alpha=.25)
    text(c, "DAIHATSU", 1000, 212, 120, (1, 1, 1), font="Inter Black")
    text(c, "SHOWROOM & SERVICE", 1740, 212, 34, hx('#FFE9E9'), font="Inter Black")
    text(c, "DEALER RESMI", 260, 212, 34, hx('#FFE9E9'), font="Inter Black")
    # umbul-umbul segitiga merah putih
    for k in range(-30, 70):
        x0 = k * 60
        yy = 300 + 14 * math.sin(k * .5)
        poly(c, [(x0, yy), (x0 + 56, yy + 4), (x0 + 28, yy + 62)]); fs(c, MERAH if k % 2 else (1, 1, 1), 2)
    c.move_to(-1800, 300); c.line_to(4200, 300); c.set_source_rgb(*OUT); c.set_line_width(3); c.stroke()
    # jendela kaca depan: langit, pohon, jalan, mobil lewat
    rrect(c, 1720, 400, 900, 880, 10); c.set_source(grad(c, 0, 400, 0, 1280, [(0, hx('#8FD0F5')), (1, hx('#E6F6FF'))])); c.fill()
    c.save(); rrect(c, 1720, 400, 900, 880, 10); c.clip()
    for k in range(6):
        tx = 1760 + k * 170
        c.rectangle(tx - 8, 980, 16, 140); fill(c, hx('#7A5536'))
        g = cairo.RadialGradient(tx - 20, 920, 10, tx, 950, 110); g.add_color_stop_rgb(0, *hx('#9BE08A')); g.add_color_stop_rgb(1, *hx('#3E8E4A'))
        ell(c, tx, 950, 95, 85); c.set_source(g); c.fill()
    c.rectangle(1720, 1110, 900, 170); c.set_source(grad(c, 0, 1110, 0, 1280, [(0, hx('#8E969F')), (1, hx('#6A727B'))])); c.fill()
    cx_ = (t * 260) % 1600 + 1300
    c.save(); c.translate(cx_, 1230); c.scale(.32, .32); lib.gran_max(c, 0, 0, t, t * 6, False, 0, cargo=True); c.restore()
    for k in range(3):
        x0 = (t * 120 + k * 380) % 1300 + 1500
        poly(c, [(x0, 400), (x0 + 70, 400), (x0 - 140, 1280), (x0 - 210, 1280)]); fill(c, (1, 1, 1), .22)
    c.restore()
    for k in range(1, 3):
        c.move_to(1720 + k * 300, 400); c.line_to(1720 + k * 300, 1280); c.set_source_rgb(*hx('#7C8690')); c.set_line_width(12); c.stroke()
    rrect(c, 1720, 400, 900, 880, 10); c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
    # papan target
    kotak_grad(c, -340, 400, 700, 430, 14, (1, 1, 1), hx('#E4E8EE'), 7)
    c.save(); rrect(c, -340, 400, 700, 430, 14); c.clip(); c.rectangle(-340, 400, 700, 80); c.set_source(grad(c, 0, 400, 0, 480, [(0, hx('#2C3F8A')), (1, NAVY)])); c.fill(); c.restore()
    text(c, "TARGET BULAN INI", 10, 440, 40, (1, 1, 1), font="Inter Black")
    for k, hgt in enumerate((60, 110, 90, 170, 230)):
        col = hx(['#2E86DE', '#2EAD6B', '#F2C230', '#F07D2B', '#D7141A'][k])
        kotak_grad(c, -280 + k * 110, 790 - hgt, 70, hgt, 6, tuple(min(1, v + .25) for v in col), col, 4)
    line(c, [(-260, 740), (-150, 690), (-40, 710), (70, 620), (190, 540)], 8, MERAH, outline=False)
    # meja customer service + petugas
    pengunjung(c, t, 'b2', 330, 1330, .78, aF=(60, 40), aB=(30, 30))
    kotak_grad(c, 80, 1120, 520, 220, 16, hx('#C99A6B'), hx('#8A5E3A'), 6)
    c.rectangle(80, 1120, 520, 34); c.set_source(grad(c, 0, 1120, 0, 1154, [(0, (1, 1, 1)), (1, hx('#E6E9EE'))])); c.fill()
    text(c, "CUSTOMER SERVICE", 340, 1235, 34, (1, 1, 1), font="Inter Black")
    rrect(c, 460, 1040, 110, 82, 6); fs(c, hx('#2B2D33'), 4); rrect(c, 470, 1048, 90, 62, 3); fill(c, hx('#7FD0F0'))
    # poster promo (gradasi) + sales terbaik
    kotak_grad(c, 760, 420, 420, 470, 14, hx('#F0363A'), hx('#A30E13'), 7)
    text(c, "PROMO", 970, 480, 54, (1, 1, 1), font="Inter Black"); text(c, "AKHIR TAHUN", 970, 535, 36, hx('#FFE14D'), font="Inter Black")
    c.save(); c.translate(780, 790); c.scale(.42, .42); lib.gran_max(c, 0, 0, t, 0, False, 0, cargo=False); c.restore()
    kotak_grad(c, 820, 800, 300, 70, 35, hx('#FFF08A'), hx('#F2C230'), 5); text(c, "DP RINGAN!", 970, 835, 36, OUT, font="Inter Black")
    kotak_grad(c, 1250, 420, 400, 470, 14, hx('#304A9C'), hx('#16224F'), 7)
    text(c, "SALES TERBAIK", 1450, 475, 40, (1, 1, 1), font="Inter Black"); text(c, "BULAN INI", 1450, 520, 30, hx('#FFE14D'), font="Inter Black")
    g = cairo.RadialGradient(1450, 680, 10, 1450, 680, 120); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx('#D8DFEA'))
    ell(c, 1450, 680, 110, 110); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    for k in range(5):
        a1 = -math.pi / 2 + k * 2 * math.pi / 5; a2 = a1 + math.pi / 5
        (c.move_to if k == 0 else c.line_to)(1450 + 80 * math.cos(a1), 680 + 80 * math.sin(a1))
        c.line_to(1450 + 34 * math.cos(a2), 680 + 34 * math.sin(a2))
    c.close_path(); c.set_source(grad(c, 0, 600, 0, 760, [(0, hx('#FFE98A')), (1, hx('#E0A21A'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    text(c, "IBU IRA", 1450, 845, 40, (1, 1, 1), font="Inter Black")
    # spanduk gantung vertikal
    for bx, l1, l2, col in ((660, "BUNGA", "0%", hx('#2EAD6B')), (1690, "SERVICE", "GRATIS", hx('#F07D2B'))):
        kotak_grad(c, bx - 60, 330, 120, 420, 10, tuple(min(1, v + .2) for v in col), tuple(v * .75 for v in col), 5)
        text(c, l1, bx, 420, 26, (1, 1, 1), font="Inter Black"); text(c, l2, bx, 520, 44 if len(l2) < 4 else 26, hx('#FFF6C9'), font="Inter Black")
        for k in range(4): ell(c, bx, 600 + k * 36, 10, 10); fill(c, (1, 1, 1), .7)
    # jam dinding
    g = cairo.RadialGradient(630, 510, 10, 640, 520, 95); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx('#DCE1E8'))
    ell(c, 640, 520, 90, 90); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
    for ln, sp, w in ((55, t * .6, 8), (70, t * 6, 4)):
        c.move_to(640, 520); c.line_to(640 + ln * math.sin(sp), 520 - ln * math.cos(sp)); c.set_source_rgb(*OUT); c.set_line_width(w); c.stroke()
    # lantai keramik mengilap
    c.rectangle(-3000, 1340, 9000, 3000); c.set_source(grad(c, 0, 1340, 0, 2300, [(0, hx('#D3DAE2')), (.45, hx('#AEB8C4')), (1, hx('#7E8996'))])); c.fill()
    for k in range(-40, 80):
        c.move_to(k * 160, 1340); c.line_to(k * 160 + (k * 160 - 1000) * .9, 2400); c.set_source_rgba(0, 0, 0, .07); c.set_line_width(3); c.stroke()
    for yy in (1420, 1540, 1700, 1900):
        c.move_to(-3000, yy); c.line_to(6000, yy); c.set_source_rgba(0, 0, 0, .07); c.set_line_width(3); c.stroke()
    for k in range(-4, 14):                                                    # pantulan lampu di lantai
        x0 = k * 300 + 100
        c.save(); c.translate(x0, 1600); c.scale(1, 4); g = cairo.RadialGradient(0, 0, 2, 0, 0, 60)
        g.add_color_stop_rgba(0, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.arc(0, 0, 60, 0, 2 * math.pi); c.fill(); c.restore()
    c.rectangle(-3000, 1330, 9000, 14); fill(c, hx('#B9C1CB'))
    # karpet merah menuju mobil pajangan
    poly(c, [(930, 1345), (1270, 1345), (1560, 2400), (640, 2400)])
    c.set_source(grad(c, 0, 1345, 0, 2400, [(0, hx('#A3242B')), (1, hx('#5C1015'))])); c.fill()
    for sx0, sx1 in ((930, 640), (1270, 1560)):
        c.move_to(sx0, 1345); c.line_to(sx1, 2400); c.set_source_rgb(*hx('#E8B53A')); c.set_line_width(10); c.stroke()
    for k in range(6):
        yy = 1420 + k * k * 22
        c.move_to(lerp(930, 640, (yy - 1345) / 1055) + 20, yy); c.line_to(lerp(1270, 1560, (yy - 1345) / 1055) - 20, yy)
        c.set_source_rgba(1, 1, 1, .06); c.set_line_width(4); c.stroke()
    # rak brosur (depan kiri)
    kotak_grad(c, 230, 1660, 250, 320, 12, hx('#5A5F69'), hx('#2B2D33'), 6)
    for r in range(3):
        for k in range(3):
            col = hx(['#D7141A', '#2E86DE', '#F2C230'][(r + k) % 3])
            kotak_grad(c, 248 + k * 76, 1680 + r * 98, 66, 86, 4, tuple(min(1, v + .3) for v in col), col, 3)
            c.rectangle(256 + k * 76, 1696 + r * 98, 50, 10); fill(c, (1, 1, 1), .8)
    text(c, "BROSUR", 355, 1955, 30, (1, 1, 1), font="Inter Black")
    # sofa tunggu + pelanggan duduk (depan kanan)
    kotak_grad(c, 1620, 1700, 560, 140, 40, hx('#4A6FD0'), hx('#22397E'), 6)
    pengunjung(c, t, 'b3', 1800, 1880, 1.05, aF=(30, 20), aB=(20, 10), sit=True, look=(-4, 0), expr='smile')
    kotak_grad(c, 1600, 1820, 600, 160, 40, hx('#3D5FBF'), hx('#1B2C66'), 6)
    rrect(c, 1660, 1840, 220, 60, 20); fill(c, (1, 1, 1), .12)
    # Gran Max pajangan besar (kiri) di panggung + lampu sorot
    g = cairo.RadialGradient(-260, 1520, 40, -260, 1530, 640); g.add_color_stop_rgb(0, *hx('#F2F4F7')); g.add_color_stop_rgb(1, *hx('#9EA7B2'))
    c.save(); c.translate(-260, 1530); c.scale(620, 60); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    lib.gran_max(c, -700, 1500, t, 0, False, 0, cargo=False)
    kotak_grad(c, -480, 1080, 300, 70, 10, hx('#FFF08A'), hx('#F2C230'), 5); text(c, "PROMO DP RINGAN", -330, 1115, 26, OUT, font="Inter Black")
    lampu_sorot(c, -260, 140, 1480, 520, .14)
    # Gran Max pajangan kedua (belakang kanan) + pengunjung yang melihat-lihat
    g = cairo.RadialGradient(1830, 1330, 20, 1830, 1330, 420); g.add_color_stop_rgb(0, *hx('#F2F4F7')); g.add_color_stop_rgb(1, *hx('#A9B2BD'))
    c.save(); c.translate(1830, 1330); c.scale(400, 36); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    c.save(); c.translate(1520, 1320); c.scale(.66, .66); lib.gran_max(c, 0, 0, t, 0, False, .6 + .2 * math.sin(t), cargo=False); c.restore()
    kotak_grad(c, 2160, 1060, 150, 110, 10, (1, 1, 1), hx('#DDE3EA'), 4); text(c, "HARGA", 2235, 1090, 20, NAVY, font="Inter Black")
    text(c, "SPESIAL", 2235, 1130, 24, MERAH, font="Inter Black"); c.rectangle(2228, 1170, 14, 160); fs(c, hx('#7D848C'), 3)
    lampu_sorot(c, 1830, 140, 1300, 380, .12)
    pengunjung(c, t, 'b1', 1560, 1345, .72, flip=False, aF=(100, -20), look=(5, -2), expr='grin')
    pengunjung(c, t, 'b4', 2060, 1345, .72, flip=True, aF=(40, 10), look=(-5, -2))
    pengunjung(c, t, 'anak', 2140, 1350, .55, flip=True, aF=(150, -40), expr='grin', eyes='happy')
    # rangkaian balon
    for k, (bx, by, col) in enumerate(((700, 1000, MERAH), (745, 960, (1, 1, 1)), (690, 920, MERAH), (1690, 990, (1, 1, 1)),
                                       (1735, 950, MERAH), (1700, 905, (1, 1, 1)))):
        balon(c, bx, by, 34, col, t, k)
    # pot tanaman bergradasi
    for px in (2380, 50):
        kotak_grad(c, px, 1230, 120, 110, 12, hx('#E0A56A'), hx('#9A6234'), 5)
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * .35
            g = cairo.RadialGradient(px + 60, 1150, 10, px + 60, 1180, 110); g.add_color_stop_rgb(0, *hx('#7CCB6E')); g.add_color_stop_rgb(1, *hx('#2E7A3A'))
            ell(c, px + 60 + 80 * math.cos(a), 1180 + 80 * math.sin(a), 30, 60); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    # cahaya ruangan: sinar hangat dari atas
    g = cairo.RadialGradient(1100, 300, 50, 1100, 600, 1300); g.add_color_stop_rgba(0, 1, .95, .8, .12); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.set_source(g); c.rectangle(-3000, -3000, 9000, 9000); c.fill()

def kursi(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -300, 180, 170, 30); fs(c, hx('#E5473B'), 6)
    rrect(c, -110, -150, 220, 60, 20); fs(c, hx('#C8352B'), 6)
    for lx in (-80, 80):
        c.rectangle(lx - 8, -90, 16, 90); fs(c, hx('#5A5F69'), 4)
    c.restore()

def bayi(c, x, y, s, t, mouth=0.0, eyes='closed', bedong=True, dasi=False, lanyard=False):
    """bayi lucu: kepala bulat + bedong (atau badan kecil berdasi)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    kulit = hx('#F6D3BB')
    if bedong:
        c.move_to(-95, 40); c.curve_to(-110, 190, -60, 260, 0, 262); c.curve_to(60, 260, 110, 190, 95, 40)
        c.curve_to(70, -10, -70, -10, -95, 40); c.close_path(); fs(c, hx('#9CCFF0'), 7)
        for k in range(4):
            ell(c, -50 + k * 34, 140 + (k % 2) * 40, 9, 9); fill(c, (1, 1, 1), .8)
        c.move_to(-90, 70); c.curve_to(-20, 120, 40, 110, 95, 60); c.set_source_rgba(0, 0, 0, .15); c.set_line_width(5); c.stroke()
    else:
        rrect(c, -62, 50, 124, 130, 40); fs(c, (1, 1, 1), 6)
        if dasi:
            poly(c, [(-8, 56), (8, 56), (14, 140), (0, 156), (-14, 140)]); fs(c, MERAH, 3)
        if lanyard:
            for sgn in (-1, 1):
                c.move_to(sgn * 20, 54); c.line_to(sgn * 6, 120); c.set_source_rgb(*hx('#8FD0F0')); c.set_line_width(6); c.stroke()
            rrect(c, -24, 116, 48, 40, 5); fs(c, (1, 1, 1), 3); text(c, "SALES", 0, 136, 12, NAVY, font="Inter Black")
        for sgn in (-1, 1):
            ell(c, sgn * 76, 110, 24, 24); fs(c, kulit, 5)
    ell(c, 0, -40, 100, 96); fs(c, kulit, 7)                                   # kepala
    c.move_to(-6, -134); c.curve_to(10, -160, 34, -150, 22, -130); c.set_source_rgb(*hx('#3A2418')); c.set_line_width(7); c.stroke()
    for sgn in (-1, 1):
        ell(c, sgn * 58, -6, 20, 12); fill(c, hx('#FF8A8A'), .55)
        ex = sgn * 36
        if eyes == 'closed':
            c.move_to(ex - 16, -40); c.curve_to(ex - 6, -30, ex + 6, -30, ex + 16, -40); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        else:
            ell(c, ex, -40, 15, 17); fill(c, OUT); ell(c, ex + 5, -46, 6, 6); fill(c, (1, 1, 1))
    if mouth > .05:
        ell(c, 0, 14, 22, 8 + 22 * mouth); fs(c, hx('#B23A48'), 5); ell(c, 0, 22 + 12 * mouth, 10, 5 * mouth + 1); fill(c, hx('#FF8FA0'))
    else:
        c.move_to(-14, 10); c.curve_to(-6, 20, 6, 20, 14, 10); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    c.restore()

def hati_(c, x, y, k):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path(); fs(c, hx('#E5473B'), 5)
    c.restore()

def street_people(c, t, people, front=None, bayang=True):
    """gambar tokoh (ikut depth of field gaya.py); bila atur_cahaya() aktif, tokoh menyatu dengan cahaya latar."""
    if D_MODE()[0] == 'bg':
        raise StopBG
    for p in list(people) + list(front or []):
        tokoh_terang(c, t, p, ao=bayang)

def D_MODE(): return _D.MODE


def kam(keys):
    """kamera dari key (t, cx, cy, zoom) yang juga dicatat untuk parallax."""
    def f(t):
        cx, cy, z = lib.cam_keys(keys, t)
        CAM[:] = [cx, cy, z]
        return cx, cy, z
    return f

def kamf(fn):
    """kamera dari fungsi (t)->(cx,cy,z), dicatat untuk parallax."""
    def f(t):
        v = fn(t); CAM[:] = list(v); return v
    return f

def lapisan(c, f, fn, ref=(1000, 1150)):
    """gambar lapisan dengan faktor parallax f (0 = diam di langit, 1 = ikut tanah, >1 = lapisan depan)."""
    c.save(); c.translate((CAM[0] - ref[0]) * (1 - f), (CAM[1] - ref[1]) * (1 - f) * .5); fn(c); c.restore()

def debu_cahaya(c, t, x0, x1, y0, y1, n=40, col=(1, .96, .8), a=.5):
    rnd = random.Random(5)
    for i in range(n):
        px = rnd.uniform(x0, x1); py = rnd.uniform(y0, y1); sp = rnd.uniform(.2, .6); r = rnd.uniform(2, 6)
        xx = px + 40 * math.sin(t * sp + i); yy = y0 + (py - y0 - t * 18 * sp) % (y1 - y0)
        al = a * (.5 + .5 * math.sin(t * 2 + i))
        ell(c, xx, yy, r, r); fill(c, col, al)

def bokeh(c, t, n=10, seed=3, cols=((1, .85, .5), (1, 1, 1), (.6, .8, 1))):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-200, 2600); y = rnd.uniform(1500, 2300); r = rnd.uniform(40, 110)
        g = cairo.RadialGradient(x, y, r * .2, x, y, r); col = cols[i % len(cols)]
        g.add_color_stop_rgba(0, *col, .18); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.arc(x + 20 * math.sin(t * .5 + i), y, r, 0, 2 * math.pi); c.fill()

def rumput_terbang(c, t, t0, x, y, n=22, arah=1):
    d = t - t0
    if not (0 <= d < 1.2): return
    rnd = random.Random(int(t0 * 10))
    for i in range(n):
        vx = rnd.uniform(60, 420) * arah; vy = rnd.uniform(-620, -220); rot = rnd.uniform(-8, 8)
        xx = x + vx * d; yy = y + vy * d + 900 * d * d
        c.save(); c.translate(xx, yy); c.rotate(rot * d)
        c.rectangle(-3, -9, 6, 18); fill(c, hx(['#5DBB4F', '#3E8E3A', '#8BD36B', '#7A5536'][i % 4]), 1 - d / 1.2)
        c.restore()

def confetti_(c, t, t0, n=120, dur=3.0):
    d = t - t0
    if not (0 <= d < dur): return
    rnd = random.Random(int(t0 * 7))
    cols = [hx(x) for x in ('#E5473B', '#F2C230', '#2E86DE', '#2EAD6B', '#F07AA8', '#FFFFFF')]
    for i in range(n):
        x0 = rnd.uniform(-100, W + 100); sp = rnd.uniform(4, 11)
        x = x0 + 40 * math.sin(d * 3 + i); y = rnd.uniform(-900, -20) + rnd.uniform(400, 700) * d
        c.save(); c.translate(x, y); c.rotate(sp * d + i); c.scale(1, abs(math.cos(sp * d * .7 + i)) + .15)
        c.rectangle(-9, -5, 18, 10); fill(c, cols[i % 6], clamp((dur - d) / .5)); c.restore()

def daun_gugur(c, t, n=14):
    rnd = random.Random(8)
    for i in range(n):
        x0 = rnd.uniform(-100, W + 100); sp = rnd.uniform(60, 130); ph = rnd.uniform(0, 10)
        y = (rnd.uniform(0, H) + t * sp) % (H + 200) - 100; x = x0 + 60 * math.sin(t * 1.3 + ph)
        c.save(); c.translate(x, y); c.rotate(t * 2 + ph); c.scale(1, .55 + .45 * math.sin(t * 3 + ph))
        c.move_to(0, -16); c.curve_to(12, -6, 12, 6, 0, 16); c.curve_to(-12, 6, -12, -6, 0, -16); c.close_path()
        fill(c, hx(['#F2C230', '#E67E22', '#8BC34A'][i % 3]), .85); c.restore()

def api_bola(c, x, y, t, arah=-1, a=1.0):
    """stiker api di belakang bola (bola panas!)."""
    for k, (col, sc) in enumerate(((hx('#FF4D1A'), 1.0), (hx('#FFB020'), .7), (hx('#FFF2A0'), .42))):
        c.save(); c.translate(x - arah * 26, y); c.scale(sc, sc)
        fl = 8 * math.sin(t * 30 + k)
        c.move_to(0, -34); c.curve_to(-arah * 60, -40 + fl, -arah * 110, -10, -arah * 140, 0); c.curve_to(-arah * 110, 10, -arah * 60, 40 - fl, 0, 34)
        c.close_path(); fill(c, col, .9 * a); c.restore()

def jejak_bola(c, pts, r):
    for k, (x, y) in enumerate(pts):
        a = (k + 1) / len(pts)
        ell(c, x, y, r * a, r * a); fill(c, (1, 1, 1), .25 * a)

def garis_laju(c, t, x, y, arah=-1, n=5):
    for k in range(n):
        yy = y - 40 + k * 20; ln = 90 + 40 * math.sin(t * 20 + k)
        c.move_to(x + arah * 40, yy); c.line_to(x + arah * (40 + ln), yy); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(6); c.stroke()

def pilar(c, x, ytop, ybot, w=96):
    """pilar silinder 3D (gradasi terang-gelap) + bayangan di lantai."""
    c.save(); c.translate(x + 60, ybot + 8); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 10, 0, 0, 160)
    g.add_color_stop_rgba(0, 0, 0, .05, .35); g.add_color_stop_rgba(1, 0, 0, .05, 0); c.set_source(g); c.arc(0, 0, 160, 0, 2 * math.pi); c.fill(); c.restore()
    c.rectangle(x - w / 2, ytop, w, ybot - ytop)
    c.set_source(grad(c, x - w / 2, 0, x + w / 2, 0, [(0, hx('#9AA3AE')), (.32, hx('#FFFFFF')), (.55, hx('#E3E7EC')), (1, hx('#8E97A3'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    for yy, hh in ((ytop, 34), (ybot - 34, 34)):
        rrect(c, x - w / 2 - 14, yy, w + 28, hh, 6)
        c.set_source(grad(c, x - w / 2, 0, x + w / 2, 0, [(0, hx('#B8C0CA')), (.35, (1, 1, 1)), (1, hx('#9AA3AE'))])); c.fill_preserve(); c.stroke()

def lampu_gantung(c, x, y, t):
    c.move_to(x, 280); c.line_to(x, y - 40); c.set_source_rgb(*hx('#3A3F48')); c.set_line_width(4); c.stroke()
    g = cairo.RadialGradient(x, y + 20, 10, x, y + 40, 260); g.add_color_stop_rgba(0, 1, .95, .75, .45); g.add_color_stop_rgba(1, 1, .95, .75, 0)
    c.set_source(g); c.arc(x, y + 40, 260, 0, 2 * math.pi); c.fill()
    c.move_to(x - 70, y + 10); c.curve_to(x - 60, y - 50, x + 60, y - 50, x + 70, y + 10); c.close_path()
    c.set_source(grad(c, x - 70, 0, x + 70, 0, [(0, hx('#1F2F6B')), (.4, hx('#4E66B8')), (1, hx('#16224F'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    ell(c, x, y + 12, 26, 10); fill(c, hx('#FFF6CC'))

def tekstur_lantai(c):
    rnd = random.Random(11)
    for i in range(260):
        x = rnd.uniform(-300, 2500); y = rnd.uniform(1350, 2300); r = rnd.uniform(1.5, 4)
        ell(c, x, y, r * 2, r); fill(c, (1, 1, 1) if i % 2 else (0, 0, 0), .05)

def sinar_jendela(c, t):
    """sinar matahari dari kaca depan menembus ruangan (god rays) + debu."""
    for k in range(4):
        x0 = 1760 + k * 220
        poly(c, [(x0, 420), (x0 + 120, 420), (x0 - 520, 1900), (x0 - 760, 1900)])
        c.set_source(grad(c, 0, 420, 0, 1900, [(0, (1, .97, .82), .16 + .04 * math.sin(t * .8 + k)), (1, (1, .97, .82), 0)])); c.fill()

def showroom_px(c, t):
    """showroom (dari ep901) + parallax berlapis + kesan 3D (pilar, lampu gantung, AO, tekstur, sinar jendela)."""
    if _D.MODE[0] == 'fg': return
    c.save(); c.rectangle(-3000, -3000, 9000, 4335); c.clip()
    lapisan(c, .82, lambda c: showroom_bg(c, t)); c.restore()
    c.save(); c.rectangle(-3000, 1335, 9000, 3000); c.clip(); showroom_bg(c, t); c.restore()
    c.rectangle(-3000, 1250, 9000, 90); c.set_source(grad(c, 0, 1250, 0, 1340, [(0, (0, 0, .05), 0), (1, (0, 0, .05), .22)])); c.fill()   # AO dinding-lantai
    c.rectangle(-3000, 1340, 9000, 120); c.set_source(grad(c, 0, 1340, 0, 1460, [(0, (0, 0, .05), .18), (1, (0, 0, .05), 0)])); c.fill()
    tekstur_lantai(c)
    sinar_jendela(c, t)
    lapisan(c, .92, lambda c: (lampu_gantung(c, 760, 430, t), lampu_gantung(c, 1300, 450, t)))
    lapisan(c, .96, lambda c: (pilar(c, 470, 290, 1340), pilar(c, 1700, 290, 1340)))
    debu_cahaya(c, t, -300, 2400, 300, 1400, 60)

def orang_kilap(c, t, people):
    """tokoh + pantulan samar di lantai mengilap (kesan 3D)."""
    street_people(c, t, people)
    for p in people:
        c.save(); c.rectangle(p['x'] - 300, p['y'], 600, 500); c.clip()
        c.push_group()
        c.translate(0, 2 * p['y'] + 6); c.scale(1, -1)
        E.person(c, p['x'], p['y'], p['who'], p, s=p.get('s', 1.0), t=t, flip=p.get('flip', False))
        c.pop_group_to_source()
        c.paint_with_alpha(.14); c.restore()

def gedung_dealer(c, x, y, t):
    """gedung dealer Daihatsu 2,5D (muka depan + samping gelap + atap)."""
    W_, H_, D_ = 900, 560, 160
    poly(c, [(x + W_, y - H_), (x + W_ + D_, y - H_ - 70), (x + W_ + D_, y - 70), (x + W_, y)])
    c.set_source(grad(c, x + W_, 0, x + W_ + D_, 0, [(0, hx('#AAB3BE')), (1, hx('#7D8794'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
    poly(c, [(x, y - H_), (x + D_, y - H_ - 70), (x + W_ + D_, y - H_ - 70), (x + W_, y - H_)]); c.set_source_rgb(*hx('#D9DEE5')); c.fill_preserve(); c.stroke()
    kotak_grad(c, x, y - H_, W_, H_, 6, hx('#FFFFFF'), hx('#CDD4DC'), 6)
    c.rectangle(x, y - H_, W_, 120); c.set_source(grad(c, 0, y - H_, 0, y - H_ + 120, [(0, hx('#F0262C')), (1, hx('#A50E13'))])); c.fill()
    text(c, "DAIHATSU", x + W_ / 2, y - H_ + 62, 84, (1, 1, 1), font="Inter Black")
    for k in range(4):                                                          # kaca etalase + pantulan
        gx = x + 40 + k * 215
        rrect(c, gx, y - H_ + 160, 190, 300, 6); c.set_source(grad(c, 0, y - H_ + 160, 0, y - H_ + 460, [(0, hx('#8FD0F5')), (1, hx('#2E5E86'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
        x0 = gx + (t * 60 + k * 50) % 260 - 60
        c.save(); rrect(c, gx, y - H_ + 160, 190, 300, 6); c.clip()
        poly(c, [(x0, y - H_ + 160), (x0 + 40, y - H_ + 160), (x0 - 60, y - H_ + 460), (x0 - 100, y - H_ + 460)]); fill(c, (1, 1, 1), .3); c.restore()
    c.save(); c.translate(x + 80, y - 30); c.scale(.32, .32); lib.gran_max(c, 0, 0, t, 0, False, 0, cargo=False); c.restore()
    for k in range(3):                                                          # bendera umbul-umbul
        fx = x - 120 - k * 110
        c.rectangle(fx - 4, y - 520, 8, 520); fill(c, hx('#9AA1A9'))
        wav = 14 * math.sin(t * 3 + k)
        c.move_to(fx, y - 520); c.curve_to(fx + 30, y - 480 + wav, fx + 30, y - 380 - wav, fx, y - 300); c.close_path()
        c.set_source(grad(c, fx, 0, fx + 40, 0, [(0, MERAH), (1, hx('#FF5A5F'))])); c.fill()

def lapangan_bg(c, t, gawang_x=-260):
    """lapangan bola di samping dealer: langit, pohon jauh, gedung dealer, pagar, rumput bergaris (parallax berlapis)."""
    if _D.MODE[0] == 'fg': return
    def langit(c):
        c.rectangle(-4000, -4000, 12000, 5300); c.set_source(grad(c, 0, -600, 0, 1200, [(0, hx('#3E8FE0')), (.7, hx('#A8D8FF')), (1, hx('#E6F4FF'))])); c.fill()
        g = cairo.RadialGradient(2300, 200, 20, 2300, 200, 520); g.add_color_stop_rgba(0, 1, 1, .85, .9); g.add_color_stop_rgba(1, 1, 1, .85, 0)
        c.set_source(g); c.arc(2300, 200, 520, 0, 2 * math.pi); c.fill()
        for k in range(7):
            cx_ = (k * 640 + t * 22) % 5200 - 1600; cy_ = 120 + (k * 97 % 300)
            for dx, dy, r in [(0, 0, 70), (75, -30, 85), (160, 0, 66), (80, 25, 70)]:
                g = cairo.RadialGradient(cx_ + dx, cy_ + dy - r * .3, 5, cx_ + dx, cy_ + dy, r)
                g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx('#DCE9F5'))
                ell(c, cx_ + dx, cy_ + dy, r, r * .8); c.set_source(g); c.fill()
    def pohon_jauh(c):
        for k in range(-12, 30):
            tx = k * 150; ty = 1000 + 30 * math.sin(k * 1.7)
            g = cairo.RadialGradient(tx - 30, ty - 60, 10, tx, ty, 140); g.add_color_stop_rgb(0, *hx('#6FBF6A')); g.add_color_stop_rgb(1, *hx('#2F6E3A'))
            ell(c, tx, ty, 120, 110); c.set_source(g); c.fill()
    def gedung(c):
        gedung_dealer(c, 1500, 1200, t)
    def pagar(c):
        c.rectangle(-4000, 1180, 12000, 120); c.set_source(grad(c, 0, 1180, 0, 1300, [(0, hx('#F3E7D3')), (1, hx('#C9B79A'))])); c.fill()
        for k in range(-30, 80):
            c.rectangle(k * 140, 1170, 14, 140); fill(c, hx('#8A6E52'))
        c.move_to(-4000, 1180); c.line_to(8000, 1180); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    def kabut(c):
        c.rectangle(-4000, 700, 12000, 520); c.set_source(grad(c, 0, 700, 0, 1220, [(0, (1, 1, 1), 0), (1, (.95, .97, 1), .35)])); c.fill()
    def burung(c):
        for k in range(5):
            bx = (t * 90 + k * 260) % 3600 - 800; by = 260 + 40 * k + 14 * math.sin(t * 2 + k)
            fl = math.sin(t * 12 + k) * 14
            c.move_to(bx - 24, by - fl); c.curve_to(bx - 12, by - 10, bx - 4, by - 4, bx, by); c.curve_to(bx + 4, by - 4, bx + 12, by - 10, bx + 24, by - fl)
            c.set_source_rgb(*hx('#2B2D33')); c.set_line_width(5); c.stroke()
    def mobil_lewat(c):
        mx = (t * 420) % 5200 - 1600
        c.save(); c.translate(mx, 1300); c.scale(.36, .36); lib.gran_max(c, 0, 0, t, t * 8, True, 0, cargo=True); c.restore()
        for k in range(4):
            ph = (t * 2.5 + k / 4) % 1
            ell(c, mx - 20 - ph * 120, 1280 - ph * 30, 10 + ph * 22, 10 + ph * 22); fill(c, (.85, .85, .85), .45 * (1 - ph))
    lapisan(c, .1, langit); lapisan(c, .12, burung); lapisan(c, .35, pohon_jauh); lapisan(c, .4, kabut); lapisan(c, .6, gedung)
    lapisan(c, .8, mobil_lewat); lapisan(c, .85, pagar)
    # rumput bergaris perspektif
    c.rectangle(-4000, 1300, 12000, 3000); c.set_source(grad(c, 0, 1300, 0, 2400, [(0, hx('#6CC35A')), (1, hx('#2F8A3B'))])); c.fill()
    for k in range(-20, 40):
        if k % 2: continue
        x0 = k * 220
        poly(c, [(x0, 1300), (x0 + 220, 1300), (x0 + 220 + (x0 + 220 - 1000) * 1.2, 2600), (x0 + (x0 - 1000) * 1.2, 2600)]); fill(c, (1, 1, 1), .07)
    rnd = random.Random(21)                                                     # tekstur helai rumput
    for i in range(420):
        x = rnd.uniform(-600, 2800); y = rnd.uniform(1310, 2350); h_ = 8 + (y - 1300) * .02
        c.move_to(x, y); c.line_to(x + rnd.uniform(-4, 4), y - h_); c.set_source_rgba(*((.2, .45, .15) if i % 3 else (.75, .95, .6)), .35); c.set_line_width(2.5); c.stroke()
    for k in range(3):                                                          # bayangan awan berjalan di rumput
        cx_ = (t * 60 + k * 1500) % 4800 - 1400
        c.save(); c.translate(cx_, 1700 + k * 200); c.scale(1, .25); g = cairo.RadialGradient(0, 0, 50, 0, 0, 520)
        g.add_color_stop_rgba(0, 0, .1, 0, .16); g.add_color_stop_rgba(1, 0, .1, 0, 0); c.set_source(g); c.arc(0, 0, 520, 0, 2 * math.pi); c.fill(); c.restore()
    g = cairo.LinearGradient(2300, 200, 600, 1700); g.add_color_stop_rgba(0, 1, .95, .75, .22); g.add_color_stop_rgba(1, 1, .95, .75, 0)
    c.set_source(g); c.rectangle(-4000, -4000, 12000, 8000); c.fill()                       # cahaya matahari hangat
    c.move_to(-4000, 1700); c.line_to(8000, 1700); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(10); c.stroke()
    c.save(); c.translate(1000, 1700); c.scale(1, .22); c.arc(0, 0, 420, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(10); c.stroke()
    gawang(c, gawang_x, 1420, t)

def gawang(c, x, y, t, getar=0.0):
    """gawang 2,5D: tiang depan, tiang belakang, jaring."""
    w, h, d = 560, 300, 140
    bx, by = x + d * .6, y - d * .5
    c.save(); c.rectangle(bx, by - h, w, h); c.clip()
    for k in range(0, 30):
        c.move_to(bx + k * 22 + 10 * getar * math.sin(k + t * 30), by - h); c.line_to(bx + k * 22, by); c.set_source_rgba(1, 1, 1, .55); c.set_line_width(2); c.stroke()
    for k in range(0, 14):
        c.move_to(bx, by - h + k * 22); c.line_to(bx + w, by - h + k * 22 + 6 * getar * math.sin(k + t * 30)); c.stroke()
    c.restore()
    for px in (0, w):
        line(c, [(bx + px, by), (bx + px, by - h)], 10, hx('#E6E9EE'))
        line(c, [(x + px, y - h), (bx + px, by - h)], 10, hx('#F7F8FA'))
    line(c, [(bx, by - h), (bx + w, by - h)], 10, hx('#E6E9EE'))
    line(c, [(x, y), (x, y - h), (x + w, y - h), (x + w, y)], 16, hx('#FFFFFF'))

def stadion_bg(c, t):
    """stadion malam (mimpi): tribun penonton berkilat kamera, lampu sorot, lapangan."""
    if _D.MODE[0] == 'fg': return
    def langit(c):
        c.rectangle(-4000, -4000, 12000, 5400); c.set_source(grad(c, 0, -600, 0, 1300, [(0, hx('#050A24')), (1, hx('#1B2C66'))])); c.fill()
        rnd = random.Random(2)
        for i in range(80):
            ell(c, rnd.uniform(-1500, 3500), rnd.uniform(-600, 500), 2.5, 2.5); fill(c, (1, 1, .9), .4 + .4 * math.sin(t * 3 + i))
    def tribun(c):
        for row in range(7):
            yy = 560 + row * 90
            c.rectangle(-4000, yy, 12000, 90); c.set_source(grad(c, 0, yy, 0, yy + 90, [(0, hx('#2A3A7A')), (1, hx('#1A2550'))])); c.fill()
            rnd = random.Random(row)
            for i in range(160):
                px = -1500 + i * 32 + (row % 2) * 16; py = yy + 40 + 6 * math.sin(t * 6 + i * .7 + row)
                col = hx(['#FFFFFF', '#F2C230', '#E5473B', '#7FB3FF', '#F07AA8'][rnd.randint(0, 4)])
                ell(c, px, py, 11, 11); fill(c, col, .85)
                if rnd.random() < .012 and (t * 7 + i) % 5 < .35:
                    g = cairo.RadialGradient(px, py, 2, px, py, 60); g.add_color_stop_rgba(0, 1, 1, 1, .95); g.add_color_stop_rgba(1, 1, 1, 1, 0)
                    c.set_source(g); c.arc(px, py, 60, 0, 2 * math.pi); c.fill()
        for k, lx in enumerate((-700, 300, 1700, 2700)):                          # tiang lampu stadion
            c.rectangle(lx - 10, 160, 20, 420); fill(c, hx('#5A6270'))
            kotak_grad(c, lx - 110, 90, 220, 90, 10, hx('#FFFDE8'), hx('#E9DFA0'), 5)
            g = cairo.RadialGradient(lx, 130, 10, lx, 130, 380); g.add_color_stop_rgba(0, 1, 1, .9, .55); g.add_color_stop_rgba(1, 1, 1, .9, 0)
            c.set_source(g); c.arc(lx, 130, 380, 0, 2 * math.pi); c.fill()
        c.rectangle(-4000, 1190, 12000, 70); c.set_source(grad(c, 0, 0, 3000, 0, [(0, MERAH), (.5, hx('#F2C230')), (1, MERAH)])); c.fill()
        for k in range(12):
            text(c, "MIMPI JADI PEMAIN BOLA", -1200 + k * 620 + (t * 120) % 620, 1225, 30, (1, 1, 1), font="Inter Black")
    lapisan(c, .1, langit); lapisan(c, .5, tribun)
    c.rectangle(-4000, 1260, 12000, 3000); c.set_source(grad(c, 0, 1260, 0, 2400, [(0, hx('#3FA84A')), (1, hx('#1E6B2A'))])); c.fill()
    for k in range(-20, 40):
        if k % 2: continue
        x0 = k * 220
        poly(c, [(x0, 1260), (x0 + 220, 1260), (x0 + 220 + (x0 + 220 - 1000) * 1.2, 2600), (x0 + (x0 - 1000) * 1.2, 2600)]); fill(c, (1, 1, 1), .06)
    for lx in (300, 1700):
        lampu_sorot(c, lx, -200, 1400, 520, .1)


# ------------------------------------------------------------ level berikutnya: cahaya sinematik, komik, dunia hidup
def _siluet(c, p, t, dx=0, dy=0):
    """kelompok gambar tokoh (untuk mask bayangan / cahaya pinggir)."""
    c.push_group()
    E.person(c, p['x'] + dx, p['y'] + dy, p['who'], p, s=p.get('s', 1.0), t=t, flip=p.get('flip', False))
    return c.pop_group()

def bayangan_panjang(c, t, p, a=.24, miring=.85, pipih=.28):
    """bayangan tokoh memanjang di tanah (matahari dari kanan atas)."""
    c.save(); c.translate(p['x'], p['y']); c.transform(cairo.Matrix(1, 0, miring, -pipih, 0, 0)); c.translate(-p['x'], -p['y'])
    pat = _siluet(c, p, t); c.restore()
    c.save(); c.set_source_rgba(0, .03, .05, a); c.mask(pat); c.restore()

def rim_cahaya(c, t, p, col=(1, .9, .6), a=.9, dx=6, dy=-4):
    """cahaya pinggir (rim light) di tepi badan tokoh; panggil SEBELUM tokoh digambar."""
    pat = _siluet(c, p, t, dx, dy)
    c.save(); c.set_source_rgba(*col, a); c.mask(pat); c.restore()

def tokoh_sinematik(c, t, people, rim=(1, .9, .6), bayang=True):
    """bayangan panjang + rim light + tokoh (untuk adegan luar / stadion). Bila CAHAYA latar aktif, arah & warna ikut latar."""
    L = CAHAYA[0]
    if _D.MODE[0] != 'fg':
        for p in people:
            if bayang:
                if L: bayangan_panjang(c, t, p, L['bayang'], L['miring'], L['pipih'])
                else: bayangan_panjang(c, t, p)
    if _D.MODE[0] == 'bg':
        raise StopBG
    if not L:
        for p in people:
            if rim: rim_cahaya(c, t, p, rim)
    street_people(c, t, people, bayang=False)

# ------------------------------------------------------------ tokoh menyatu dengan cahaya latar 3D
# dari = arah datang cahaya utama (layar: x kanan +, y bawah +); kali = warna multiply (suasana), kunci = warna cahaya utama
CAHAYA_PRESET = {
    'showroom': dict(kali=(1.0, .985, .96), kunci=(1, .96, .86), dari=(-1, -.7), kuat=.09, pantul=(.78, .84, .92), pantul_a=.13,
                     rim=(1, .97, .9), rim_a=.22, bayang=.16, miring=.3, pipih=.14),
    'siang':    dict(kali=(1.0, .98, .92), kunci=(1, .9, .62), dari=(1, -.8), kuat=.11, pantul=(.55, .8, .4), pantul_a=.12,
                     rim=(1, .9, .6), rim_a=.3, bayang=.26, miring=.85, pipih=.28),
    'sore':     dict(kali=(1.0, .9, .78), kunci=(1, .7, .4), dari=(1, -.4), kuat=.24, pantul=(.8, .6, .4), pantul_a=.12,
                     rim=(1, .75, .4), rim_a=.4, bayang=.3, miring=1.4, pipih=.22),
    'malam':    dict(kali=(.8, .86, 1.0), kunci=(.75, .86, 1), dari=(0, -1), kuat=.20, pantul=(.35, .55, .4), pantul_a=.10,
                     rim=(.72, .86, 1), rim_a=.5, bayang=.3, miring=0.0, pipih=.22),
    'dalam':    dict(kali=(1.0, .97, .92), kunci=(1, .93, .8), dari=(-1, -.9), kuat=.14, pantul=(.85, .75, .6), pantul_a=.10,
                     rim=(1, .92, .8), rim_a=.18, bayang=.16, miring=.25, pipih=.14),
}
CAHAYA = [None]
_D.CAHAYA = CAHAYA                                  # gaya.scene_draw mengosongkannya tiap adegan

def atur_cahaya(nama, efek=False):
    """cahaya latar untuk tokoh di adegan ini: 'showroom' / 'siang' / 'sore' / 'malam' / 'dalam' / dict sendiri / None.
    BAWAAN (efek=False): hanya bayangan kontak + warna suasana tipis, TANPA cahaya tambahan (detail tetap jelas).
    efek=True HANYA bila adegan memang kena cahaya (lampu sorot, matahari terbenam dsb): rim light, light-wrap, cahaya berarah."""
    L = CAHAYA_PRESET.get(nama) if isinstance(nama, str) else nama
    CAHAYA[0] = dict(L, efek=efek) if L else None

def tokoh_terang(c, t, p, ao=True):
    """gambar tokoh menyatu dengan cahaya latar: bayangan kontak (AO), suasana warna, cahaya utama berarah,
    pantulan lantai dari bawah, rim light & light-wrap di sisi yang terkena cahaya."""
    L = CAHAYA[0]
    if not L:
        E.person(c, p['x'], p['y'], p['who'], p, s=p.get('s', 1.0), t=t, flip=p.get('flip', False)); return
    s = p.get('s', 1.0); x, y = p['x'], p['y']
    dx, dy = L['dari']; n = math.hypot(dx, dy) or 1; dx, dy = dx / n, dy / n
    if ao:                                                          # bayangan kontak di kaki
        c.save(); c.translate(x - dx * 14 * s, y + 4); c.scale(1, .2)
        g = cairo.RadialGradient(0, 0, 4, 0, 0, 150 * s); g.add_color_stop_rgba(0, 0, .02, .04, .34); g.add_color_stop_rgba(1, 0, .02, .04, 0)
        c.set_source(g); c.arc(0, 0, 150 * s, 0, 2 * math.pi); c.fill(); c.restore()
    if not L.get('efek'):                                           # bawaan: tanpa cahaya tambahan, hanya warna suasana tipis
        pat = _siluet(c, p, t)
        c.push_group(); c.set_source(pat); c.paint()
        k = [1 - (1 - v) * .5 for v in L['kali']]
        c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(*k); c.mask(pat)
        c.pop_group_to_source(); c.paint(); return
    pat = _siluet(c, p, t)
    o = 9 * s                                                       # rim di belakang tokoh (sisi cahaya)
    c.save(); c.translate(dx * o, dy * o * .6); c.set_source_rgba(*L['rim'], L['rim_a'] * .8); c.mask(pat); c.restore()
    cy = y - 300 * s
    c.push_group()                                                  # tokoh + penyesuaian cahaya (dibatasi siluet lewat mask)
    c.set_source(pat); c.paint()
    c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(*L['kali']); c.mask(pat)
    g = cairo.LinearGradient(x - dx * 200 * s, cy - dy * 200 * s, x + dx * 60 * s, cy + dy * 60 * s)   # sisi bayangan
    g.add_color_stop_rgba(0, .8, .82, .9, 1); g.add_color_stop_rgba(1, 1, 1, 1, 1); c.set_source(g); c.mask(pat)
    c.set_operator(cairo.OPERATOR_SCREEN)
    g = cairo.LinearGradient(x + dx * 190 * s, cy + dy * 260 * s, x - dx * 150 * s, cy - dy * 200 * s)  # cahaya utama
    g.add_color_stop_rgba(0, *L['kunci'], L['kuat'] * 1.6); g.add_color_stop_rgba(.55, *L['kunci'], L['kuat'] * .35); g.add_color_stop_rgba(1, *L['kunci'], 0)
    c.set_source(g); c.mask(pat)
    g = cairo.LinearGradient(0, y, 0, y - 230 * s)                   # pantulan lantai
    g.add_color_stop_rgba(0, *L['pantul'], L['pantul_a']); g.add_color_stop_rgba(1, *L['pantul'], 0)
    c.set_source(g); c.mask(pat)
    c.pop_group_to_source(); c.paint()
    c.push_group()                                                  # light-wrap: pita tipis di tepi yang menghadap cahaya
    c.set_source_rgba(*L['rim'], 1); c.mask(pat)
    c.set_operator(cairo.OPERATOR_DEST_OUT); c.translate(-dx * 7 * s, -dy * 5 * s); c.set_source_rgba(0, 0, 0, 1); c.mask(pat)
    c.pop_group_to_source(); c.paint_with_alpha(L['rim_a'] * .7)

def teks_komik(c, t, t0, kata, x, y, col=(1, .88, .2), size=110, rot=-.12, dur=.7):
    """teks efek suara ala komik ("DUG!", "WUSS!") yang meledak lalu hilang."""
    d = t - t0
    if not (0 <= d < dur): return
    k = max(pop(t, t0, .18), .02) * (1 - ease((d - dur + .2) / .2))
    if k <= .02: return
    c.save(); c.translate(x + 4 * math.sin(t * 60) * (d < .2), y); c.scale(k, k); c.rotate(rot)
    for j in range(12):                                                        # ledakan di belakang
        a1 = j * math.pi / 6
        r1 = size * (1.1 if j % 2 else .75)
        (c.move_to if j == 0 else c.line_to)(r1 * 1.6 * math.cos(a1), r1 * math.sin(a1))
    c.close_path(); c.set_source(grad(c, 0, -size, 0, size, [(0, (1, 1, 1)), (1, hx('#FFE9F0'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    text(c, kata, 6, 8, size, (0, 0, 0), alpha=.3)
    text(c, kata, 0, 0, size, col, OUT, size * .14)
    c.restore()

def figuran_jalan(c, t, who, x0, x1, y, s, t0, dur, **po):
    """figuran yang berjalan melintas (dunia terasa hidup); berulang setiap dur detik."""
    u = ((t - t0) % dur) / dur
    x = lerp(x0, x1, u)
    po = dict(po); po.setdefault('expr', 'smile')
    E.person(c, x, y, who, dict(po, step=1, look=(5 if x1 > x0 else -5, 0)), s=s, t=t, flip=x1 < x0)

def loncat(t, t0, dur=.45, h=60):
    """(dy, squash) untuk lompatan dengan stretch saat naik & squash saat mendarat."""
    u = (t - t0) / dur
    if u < 0: return 0, 0
    if u < 1: return -h * math.sin(math.pi * u), -.08 * math.cos(math.pi * u) * (u < .5)
    v = (t - t0 - dur) / .18
    return 0, (.14 * (1 - v) if v < 1 else 0)


# ------------------------------------------------------------ efek spektakuler
def kembang_api(c, t, t0, x, y, col, n=42, r=380, dur=1.6):
    """ledakan kembang api: percikan menyebar + jejak + jatuh pelan + kilau pusat."""
    d = t - t0
    if not (0 <= d < dur): return
    rnd = random.Random(int(t0 * 100 + x))
    k = eout(clamp(d / .7)); fade = 1 - clamp((d - dur * .55) / (dur * .45))
    if d < .25:
        g = cairo.RadialGradient(x, y, 2, x, y, 140); g.add_color_stop_rgba(0, 1, 1, .9, .9 * (1 - d / .25)); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.arc(x, y, 140, 0, 2 * math.pi); c.fill()
    for i in range(n):
        a = i * 2 * math.pi / n + rnd.uniform(-.06, .06); rr = r * rnd.uniform(.75, 1.05)
        px = x + math.cos(a) * rr * k; py = y + math.sin(a) * rr * k + 120 * d * d
        tx = x + math.cos(a) * rr * k * .75; ty = y + math.sin(a) * rr * k * .75 + 100 * d * d
        c.move_to(tx, ty); c.line_to(px, py); c.set_source_rgba(*col, .55 * fade); c.set_line_width(4); c.stroke()
        ell(c, px, py, 5, 5); fill(c, (1, 1, 1) if i % 3 == 0 else col, fade * (.6 + .4 * math.sin(t * 30 + i)))

def lens_flare(c, lx, ly, a=1.0, cx=W / 2, cy=H / 2):
    """kilau lensa dari sumber cahaya (koordinat layar) menyeberang ke arah tengah layar."""
    if a <= .02: return
    g = cairo.RadialGradient(lx, ly, 5, lx, ly, 260); g.add_color_stop_rgba(0, 1, 1, .92, .8 * a); g.add_color_stop_rgba(1, 1, 1, .92, 0)
    c.set_source(g); c.arc(lx, ly, 260, 0, 2 * math.pi); c.fill()
    c.move_to(lx - 420, ly); c.line_to(lx + 420, ly); c.set_source_rgba(1, 1, .95, .35 * a); c.set_line_width(5); c.stroke()
    for f, r, col in ((.35, 46, (1, .7, .4)), (.6, 26, (.6, .8, 1)), (.85, 70, (.8, 1, .7)), (1.25, 34, (1, .6, .8)), (1.6, 90, (.7, .7, 1))):
        px = lx + (cx - lx) * f; py = ly + (cy - ly) * f
        g = cairo.RadialGradient(px, py, r * .2, px, py, r); g.add_color_stop_rgba(0, *col, .0); g.add_color_stop_rgba(.7, *col, .22 * a); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.arc(px, py, r, 0, 2 * math.pi); c.fill()

def cahaya_belakang(c, x, y, r=520, a=.8, col=(1, .95, .7)):
    """cahaya terang di belakang tokoh (siluet / pose kemenangan) + sinar memancar."""
    if a <= .02: return
    g = cairo.RadialGradient(x, y, 10, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.5, *col, a * .35); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    for k in range(14):
        a1 = k * math.pi / 7
        poly(c, [(x, y), (x + r * 1.4 * math.cos(a1), y + r * 1.4 * math.sin(a1)), (x + r * 1.4 * math.cos(a1 + .1), y + r * 1.4 * math.sin(a1 + .1))])
        fill(c, col, .12 * a)

def bayangan_berlapis(c, t, p, dx, n=3, a=.22):
    """afterimage: salinan transparan tokoh di belakang arah gerak (lari cepat)."""
    for k in range(n, 0, -1):
        q = dict(p); q['x'] = p['x'] - dx * k
        c.push_group(); E.person(c, q['x'], q['y'], q['who'], q, s=q.get('s', 1.0), t=t - k * .05, flip=q.get('flip', False))
        c.pop_group_to_source(); c.paint_with_alpha(a * (1 - (k - 1) / n))

def swoosh(c, x, y, r, a0, a1, prog, col=(1, 1, 1), w=16):
    """garis gerak melengkung (tendangan / ayunan)."""
    if prog <= 0 or prog >= 1.4: return
    al = 1 - clamp((prog - .7) / .7)
    e = a0 + (a1 - a0) * min(1, prog)
    for k in range(3):
        c.new_path(); c.arc(x, y, r - k * 22, min(a0, e), max(a0, e))
        c.set_source_rgba(*col, al * (.8 - k * .22)); c.set_line_width(w - k * 4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def wipe_bola(c, t, t0, dur=.45, r=700):
    """transisi: bola raksasa menggelinding menyapu layar (koordinat layar)."""
    d = (t - t0) / dur
    if not (0 <= d < 1): return
    x = lerp(-r, W + r, ease(d))
    c.save(); c.translate(x, H / 2)
    c.save(); c.scale(1, 1)
    g = cairo.RadialGradient(-r * .3, -r * .3, r * .1, 0, 0, r); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx('#C9CED6'))
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(14); c.stroke()
    c.rotate(d * 8)
    for k in range(6):
        a = k * 2 * math.pi / 5 if k else 0
        rr = 0 if k == 0 else r * .62
        c.save(); c.translate(rr * math.cos(a), rr * math.sin(a))
        for j in range(5):
            aa = -math.pi / 2 + j * 2 * math.pi / 5
            (c.move_to if j == 0 else c.line_to)(r * .2 * math.cos(aa), r * .2 * math.sin(aa))
        c.close_path(); fill(c, hx('#1B1B1F')); c.restore()
    c.restore(); c.restore()

def cincin_waktu(c, x, y, t, a=1.0, n=4):
    """bullet time: cincin gelombang mengembang di sekitar objek."""
    for k in range(n):
        ph = (t * 1.6 + k / n) % 1
        r = 60 + ph * 420
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .45 * a * (1 - ph)); c.set_line_width(6); c.stroke()

def bintang_jejak(c, pts, t):
    for k, (x, y) in enumerate(pts):
        if k % 2: continue
        s_ = (k + 1) / len(pts)
        c.save(); c.translate(x + 10 * math.sin(t * 9 + k), y + 10 * math.cos(t * 7 + k)); c.rotate(t * 4 + k)
        for j in range(5):
            a1 = -math.pi / 2 + j * 2 * math.pi / 5; a2 = a1 + math.pi / 5
            (c.move_to if j == 0 else c.line_to)(16 * s_ * math.cos(a1), 16 * s_ * math.sin(a1)); c.line_to(7 * s_ * math.cos(a2), 7 * s_ * math.sin(a2))
        c.close_path(); fill(c, hx('#FFE14D'), .9 * s_); c.restore()

def latar_depan_blur(c, t, jenis='tanaman', geser=0.0):
    """objek dekat kamera yang lewat & kabur (kedalaman ruang); koordinat layar, geser = offset parallax."""
    def kabur(x, y, rx, ry, col, a):
        g = cairo.RadialGradient(x, y, 5, x, y, max(rx, ry))
        g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.7, *col, a * .8); g.add_color_stop_rgba(1, *col, 0)
        c.save(); c.translate(x, y); c.scale(rx / max(rx, ry), ry / max(rx, ry)); c.translate(-x, -y)
        c.set_source(g); c.arc(x, y, max(rx, ry), 0, 2 * math.pi); c.fill(); c.restore()
    if jenis == 'tanaman':
        for k, (x, y, col) in enumerate(((-60, 1820, (.16, .45, .2)), (40, 1700, (.22, .55, .25)), (1140, 1780, (.16, .45, .2)), (1060, 1880, (.2, .5, .22)))):
            kabur(x + geser, y + 20 * math.sin(t * .8 + k), 170, 120, col, .85)
    else:
        for k in range(7):
            x = (k * 190 + geser) % 1500 - 200
            kabur(x, 1890 + 14 * math.sin(t + k), 120, 70, (.2, .55, .18), .8)


# ------------------------------------------------------------ LATAR 3D SUNGGUHAN (plate Blender, lihat tes3d/plate3d_bangun.py)
import os as _os
_PLATE = {}
PLATE_X0, PLATE_Y0 = -750, -150                     # sama dengan tes3d/util3d.py

def plate3d(c, nama, split=None, f=.85):
    """gambar latar 3D (PNG) sejajar dunia 2D; bagian atas garis split bergerak parallax f (lebih jauh)."""
    if nama not in _PLATE:                     # pakai versi tajam (<nama>_hd.png, 1,5x) bila ada
        d = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'plate3d')
        hd = _os.path.join(d, nama + '_hd.png')
        img = cairo.ImageSurface.create_from_png(hd if _os.path.exists(hd) else _os.path.join(d, nama + '.png'))
        _PLATE[nama] = (img, img.get_width() / 3500.0)
    img, sk = _PLATE[nama]
    def gambar(c):
        c.save(); c.translate(PLATE_X0, PLATE_Y0); c.scale(1 / sk, 1 / sk)
        c.set_source_surface(img, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()
    if split is None:
        gambar(c); return
    c.save(); c.rectangle(-4000, -4000, 12000, split + 4000); c.clip(); lapisan(c, f, gambar); c.restore()
    c.save(); c.rectangle(-4000, split, 12000, 6000); c.clip(); gambar(c); c.restore()

def showroom_3d(c, t, efek=False, nama='showroom'):
    """showroom Daihatsu 3D (Blender); sinar jendela & debu cahaya hanya bila efek=True."""
    atur_cahaya('showroom', efek)
    if _D.MODE[0] == 'fg': return
    plate3d(c, nama, 1370, .85)
    if efek:
        sinar_jendela(c, t)
        debu_cahaya(c, t, -300, 2400, 300, 1400, 60)

def lapangan_3d(c, t, gawang=True):
    """lapangan bola 3D (Blender) + awan, burung, bayangan awan, helai rumput 2D yang bergerak."""
    atur_cahaya('siang')
    if _D.MODE[0] == 'fg': return
    plate3d(c, 'lapangan_gawang' if gawang else 'lapangan', 1330, .8)
    def awan(c):
        for k in range(6):
            cx_ = (k * 700 + t * 22) % 5200 - 1600; cy_ = 120 + (k * 97 % 330)
            for dx, dy, r in [(0, 0, 70), (75, -30, 85), (160, 0, 66), (80, 25, 70)]:
                g = cairo.RadialGradient(cx_ + dx, cy_ + dy - r * .3, 5, cx_ + dx, cy_ + dy, r)
                g.add_color_stop_rgba(0, 1, 1, 1, .95); g.add_color_stop_rgba(1, .86, .91, .97, .9)
                ell(c, cx_ + dx, cy_ + dy, r, r * .8); c.set_source(g); c.fill()
        for k in range(5):
            bx = (t * 90 + k * 260) % 3600 - 800; by = 260 + 40 * k + 14 * math.sin(t * 2 + k); fl = math.sin(t * 12 + k) * 14
            c.move_to(bx - 24, by - fl); c.curve_to(bx - 12, by - 10, bx - 4, by - 4, bx, by); c.curve_to(bx + 4, by - 4, bx + 12, by - 10, bx + 24, by - fl)
            c.set_source_rgb(*hx('#2B2D33')); c.set_line_width(5); c.stroke()
    lapisan(c, .15, awan)
    for k in range(3):                                                         # bayangan awan berjalan
        cx_ = (t * 60 + k * 1500) % 4800 - 1400
        c.save(); c.translate(cx_, 1700 + k * 200); c.scale(1, .25); g = cairo.RadialGradient(0, 0, 50, 0, 0, 520)
        g.add_color_stop_rgba(0, 0, .1, 0, .16); g.add_color_stop_rgba(1, 0, .1, 0, 0); c.set_source(g); c.arc(0, 0, 520, 0, 2 * math.pi); c.fill(); c.restore()

def stadion_3d(c, t):
    """stadion malam 3D (Blender) + bintang, kilatan kamera penonton, sorot lampu 2D."""
    atur_cahaya('malam')
    if _D.MODE[0] == 'fg': return
    plate3d(c, 'stadion', 1305, .8)
    rnd = random.Random(2)
    for i in range(70):
        ell(c, rnd.uniform(-700, 2700), rnd.uniform(-100, 600), 2.5, 2.5); fill(c, (1, 1, .9), .3 + .4 * math.sin(t * 3 + i))
    rnd = random.Random(9)
    for i in range(160):                                                       # kilatan kamera penonton
        px = rnd.uniform(-600, 2600); py = rnd.uniform(1080, 1290)
        if (t * 7 + i * .37) % 5 < .3:
            g = cairo.RadialGradient(px, py, 2, px, py, 50); g.add_color_stop_rgba(0, 1, 1, 1, .9); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.arc(px, py, 50, 0, 2 * math.pi); c.fill()
    for lx in (300, 1700):
        lampu_sorot(c, lx, -200, 1400, 520, .08)


def detail_toko(c, t, mode='normal'):
    """detail 2D asli toko (aset_kampung) ditempel sejajar kedalaman latar 3D: kemasan berlabel di rak, timbangan, toples,
    kalkulator, rak telur, karung BERAS, blek kerupuk, papan HARGA HARI INI, plang JL. MAWAR."""
    from aset_kampung import SHELF_ITEMS, product, timbangan, toples, rak_telur, blek_kerupuk, chalkboard, PRODUCT_COLS
    def lapis(sk, tx, ty, fn):
        def g(c):
            c.save(); c.translate(tx, ty); c.scale(sk, sk); fn(c); c.restore()
        lapisan(c, .85, g)
    def rak(c):                                                      # rak belakang (kedalaman 8,7 m)
        for (sx, yb, kind, col, w, h, r) in SHELF_ITEMS:
            if mode == 'kosong' and r > .12: continue
            product(c, sx, yb, kind, col, w, h)
        for k in range(3):
            xx = 1290 + k * 28
            for j in range(5):
                rrect(c, xx, 760 + j * 30, 22, 27, 3); fs(c, hx(PRODUCT_COLS[(k * 5 + j) % 9]), 2)
    lapis(.696, 283, 382, rak)
    def meja(c):                                                     # meja kasir (kedalaman 3,2 m)
        if mode != 'kosong':
            for i in range(8):
                product(c, 885 + i * 70, 1320, ['kotak', 'kaleng', 'mie', 'gula'][i % 4], PRODUCT_COLS[i % 9], 44, 70)
        timbangan(c, 930, 1140, .9, .35 + .05 * math.sin(t * 2))
        for i, col in enumerate(['#E5473B', '#2E86DE', '#F2C230']): toples(c, 1110 + i * 72, 1140, col)
        rrect(c, 1340, 1110, 60, 30, 4); fs(c, hx('#3A3A44'), 3)
        for k in range(6):
            c.rectangle(1346 + (k % 3) * 18, 1116 + (k // 3) * 11, 12, 7); fill(c, (1, 1, 1), .7)
        rak_telur(c, 1400, 1130, 0)
    lapis(.862, 112, 159, meja)
    def lantai(c):                                                   # karung beras & blek kerupuk di lantai toko
        blek_kerupuk(c, 770, 1340)
        if mode not in ('kosong', 'habis'):
            for (sx, sy) in [(760, 1300), (860, 1306), (810, 1232)]: E.sack(c, sx - 20 + 40, sy, 110, 72)
    lapis(.9, 100, 164, lantai)
    def plang(c):                                                    # plang jalan + tempelan di tiang listrik
        x = 526
        rrect(c, x - 70, 740, 110, 34, 6); fs(c, hx('#2E7D32'), 4); text(c, "JL. MAWAR", x - 15, 757, 18, (1, 1, 1))
        for k in range(3):
            c.rectangle(x - 12, 1000 + k * 60, 24, 40); fill(c, hx(['#F2C230', '#FFFFFF', '#F07AA8'][k]), .9)
        rrect(c, x + 14, 860, 40, 56, 4); fs(c, (1, 1, 1), 3); rrect(c, x + 20, 868, 28, 14, 2); fs(c, hx('#2B2B2B'), 2)   # meteran listrik
    lapisan(c, .85, plang)
    chalkboard(c, 400, 1440, ["Beras 5kg ... 75rb", "Minyak 1L ... 18rb", "Gula 1kg ... 17rb", "Telur 1kg ... 28rb", "Gas 3kg ... 22rb"])

def kampung_3d(c, t, sore=False, daun=True, toko='normal'):
    """KAMPUNG PAK RAHMAT 3D (Blender): toko sembako (X 620..1720), rumah Bu Julit (X 1850..2710), rumah biru kiri,
    jalan aspal di depan; tokoh berdiri di trotoar Y = 1430. Ditambah awan & burung 2D bergerak + daun gugur."""
    atur_cahaya('sore' if sore else 'siang')
    if _D.MODE[0] == 'fg': return
    nama = 'kampung_sore' if sore and _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'plate3d', 'kampung_sore.png')) else 'kampung'
    plate3d(c, nama, 1400, .85)
    def awan(c):
        for k in range(6):
            cx_ = (k * 700 + t * 18) % 5200 - 1600; cy_ = 60 + (k * 97 % 260)
            for dx, dy, r in [(0, 0, 70), (75, -30, 85), (160, 0, 66), (80, 25, 70)]:
                g = cairo.RadialGradient(cx_ + dx, cy_ + dy - r * .3, 5, cx_ + dx, cy_ + dy, r)
                g.add_color_stop_rgba(0, 1, 1, 1, .9); g.add_color_stop_rgba(1, .86, .91, .97, .8)
                ell(c, cx_ + dx, cy_ + dy, r, r * .8); c.set_source(g); c.fill()
        for k in range(4):
            bx = (t * 80 + k * 300) % 3600 - 800; by = 230 + 40 * k + 14 * math.sin(t * 2 + k); fl = math.sin(t * 12 + k) * 12
            c.move_to(bx - 22, by - fl); c.curve_to(bx - 11, by - 9, bx - 4, by - 4, bx, by); c.curve_to(bx + 4, by - 4, bx + 11, by - 9, bx + 22, by - fl)
            c.set_source_rgb(*hx('#2B2D33')); c.set_line_width(5); c.stroke()
    lapisan(c, .12, awan)
    if toko: detail_toko(c, t, toko)
    if daun: daun_gugur(c, t, 8)



# ---------------- JALAN TANJAKAN GUNUNG KALIMANTAN (plate kal_jalan, tes3d/jalan_kalimantan.py, dunia x2)
KAL_G = 0.09                                   # kemiringan jalan 9 % (naik ke kanan layar)
def kal_y(X, lajur=0):
    """Y kaki tokoh / roda mobil di jalan tanjakan pada X dunia (lajur 0 = dekat; lajur 1 = jauh: -88 px & skala x.74)."""
    return 1430 - KAL_G * (X - 1000) * (1 - .26 * lajur) - 88 * lajur
def kal_miring(c, x, y):
    """putar konteks supaya mobil/tokoh ikut kemiringan jalan (panggil di dalam c.save()/c.restore())."""
    c.translate(x, y); c.rotate(-math.atan(KAL_G)); c.translate(-x, -y)
def kalimantan_3d(c, t, sore=False):
    """latar jalan tanjakan hutan Kalimantan; kendaraan: y = kal_y(X), s mobil .816 (Ayla/Sigra/Gran Max/Terios skala sama)."""
    atur_cahaya('sore' if sore else 'siang')
    if _D.MODE[0] == 'fg': return
    plate3d(c, 'kal_jalan_sore' if sore else 'kal_jalan')


def martapura_3d(c, t, sore=False):
    """latar kota Martapura saat Haul Abah Guru Sekumpul (plate mtp_haul, tes3d/kota_martapura.py, dunia x2 seperti ay_*):
    ruko, gapura & masjid kubah toska, rumah Banjar, posko relawan, baliho, umbul-umbul. Kaki tokoh Y 1430 (s .72), mobil s .816."""
    atur_cahaya('sore' if sore else 'siang')
    if _D.MODE[0] == 'fg': return
    plate3d(c, 'mtp_haul_sore' if sore else 'mtp_haul', 1380, .85)
