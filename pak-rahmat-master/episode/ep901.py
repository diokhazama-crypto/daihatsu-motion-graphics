"""VIDEO LEPAS (bukan seri Pak Rahmat): IBU IRA - SALES DAIHATSU HAMIL (34 dtk), lucu-lucuan grup sales.
Ibu Ira disuruh ke sana ke sini oleh Pak Hendra (SPV), bayi di perut ikut kerja, kata pertamanya "mau DP berapa, Pak?",
akhirnya Pak Hendra dapat pencerahan. Tanpa watermark seri, tanpa kartu penutup.
Properti baru (kandidat aset): showroom_bg (showroom Daihatsu), kursi, bayi (bedong / di perut), kartu_nama."""
from aset_dio import *
from aset_dasar import bulb_glow, sack
import gaya

N = 901
VDUR = 33.05
DUR = 34.0
WATERMARK = None
CTA = None
BERSAMBUNG = None
HOOK = ("SALES HAMIL!", 2.2)
PUNCH = (0.12, 24.85)
SUASANA = [(9.6, 14.45, 'warm'), (20.3, 27.3, 'warm'), (27.3, 99, 'warm')]
IRA_SPEAK = [(9.7, 13.9)]
BAYI_SPEAK = [(24.82, 26.3)]
NAVY = hx('#1F2F6B'); MERAH = hx('#D7141A')

def show(t, t0, t1, d=.3): return pop(t, t0, d) * (1 - ease((t - t1) / d))
IX, HX_ = 860, 1330               # posisi Ibu Ira & Pak Hendra di showroom


# ------------------------------------------------------------ properti baru
def showroom_bg(c, t):
    """showroom dealer Daihatsu (koordinat dunia, lantai y 1340)."""
    if _D.MODE[0] == 'fg': return                       # saat close-up: latar sudah digambar (blur)
    c.rectangle(-3000, -3000, 9000, 4340); fill(c, hx('#E3E8EF'))
    c.rectangle(-3000, 140, 9000, 140); fill(c, MERAH)                        # pita merah atas
    text(c, "DAIHATSU", 1000, 212, 120, (1, 1, 1), font="Inter Black")
    text(c, "SHOWROOM & SERVICE", 1720, 212, 34, (1, 1, 1), font="Inter Black")
    c.rectangle(-3000, 280, 9000, 10); fill(c, hx('#B30E14'))
    for k in range(-6, 16):                                                    # panel dinding
        c.move_to(k * 260, 290); c.line_to(k * 260, 1340); c.set_source_rgba(0, 0, 0, .05); c.set_line_width(3); c.stroke()
    # jendela kaca besar
    rrect(c, 1720, 380, 900, 900, 10); fs(c, hx('#BFE2F5'), 8)
    for k in range(5):
        tree_x = 1780 + k * 190
        ell(c, tree_x, 1060, 90, 80); fill(c, hx('#7CC07A'), .7)
    c.rectangle(1720, 1110, 900, 170); fill(c, hx('#A8B0B8'), .6)
    for k in range(1, 3):
        c.move_to(1720 + k * 300, 380); c.line_to(1720 + k * 300, 1280); c.set_source_rgb(*hx('#8A949E')); c.set_line_width(10); c.stroke()
    for k in range(3):
        x0 = (t * 120 + k * 380) % 1300 + 1500
        poly(c, [(x0, 380), (x0 + 70, 380), (x0 - 140, 1280), (x0 - 210, 1280)]); fill(c, (1, 1, 1), .25)
    rrect(c, 1720, 380, 900, 900, 10); c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
    # papan target
    rrect(c, -340, 400, 700, 430, 14); fs(c, (1, 1, 1), 7)
    c.rectangle(-340, 400, 700, 80); fill(c, NAVY); rrect(c, -340, 400, 700, 430, 14); c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    text(c, "TARGET BULAN INI", 10, 440, 40, (1, 1, 1), font="Inter Black")
    for k, hgt in enumerate((60, 110, 90, 170, 230)):
        rrect(c, -280 + k * 110, 790 - hgt, 70, hgt, 6); fs(c, hx(['#2E86DE', '#2EAD6B', '#F2C230', '#F07D2B', '#D7141A'][k]), 4)
    line(c, [(-260, 740), (-150, 690), (-40, 710), (70, 620), (190, 540)], 8, MERAH, outline=False)
    poly(c, [(190, 540), (160, 548), (178, 572)]); fs(c, MERAH, 3)
    # poster promo + papan sales terbaik di belakang tokoh
    rrect(c, 760, 420, 420, 470, 14); fs(c, MERAH, 7)
    text(c, "PROMO", 970, 480, 54, (1, 1, 1), font="Inter Black"); text(c, "AKHIR TAHUN", 970, 535, 36, hx('#FFE14D'), font="Inter Black")
    c.save(); c.translate(780, 790); c.scale(.42, .42); lib.gran_max(c, 0, 0, t, 0, False, 0, cargo=False); c.restore()
    rrect(c, 820, 800, 300, 70, 35); fs(c, hx('#FFE14D'), 5); text(c, "DP RINGAN!", 970, 835, 36, OUT, font="Inter Black")
    rrect(c, 1250, 420, 400, 470, 14); fs(c, NAVY, 7)
    text(c, "SALES TERBAIK", 1450, 475, 40, (1, 1, 1), font="Inter Black"); text(c, "BULAN INI", 1450, 520, 30, hx('#FFE14D'), font="Inter Black")
    ell(c, 1450, 680, 110, 110); fs(c, (1, 1, 1), 6)
    for k in range(5):
        a1 = -math.pi / 2 + k * 2 * math.pi / 5; a2 = a1 + math.pi / 5
        if k == 0: c.move_to(1450 + 80 * math.cos(a1), 680 + 80 * math.sin(a1))
        else: c.line_to(1450 + 80 * math.cos(a1), 680 + 80 * math.sin(a1))
        c.line_to(1450 + 34 * math.cos(a2), 680 + 34 * math.sin(a2))
    c.close_path(); fs(c, hx('#F2C230'), 5)
    text(c, "IBU IRA", 1450, 845, 40, (1, 1, 1), font="Inter Black")
    # jam dinding
    ell(c, 640, 520, 90, 90); fs(c, (1, 1, 1), 8)
    for k in range(12):
        a = k * math.pi / 6
        c.move_to(640 + 72 * math.cos(a), 520 + 72 * math.sin(a)); c.line_to(640 + 82 * math.cos(a), 520 + 82 * math.sin(a))
        c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    for ln, sp, w in ((55, t * .6, 8), (70, t * 6, 4)):
        c.move_to(640, 520); c.line_to(640 + ln * math.sin(sp), 520 - ln * math.cos(sp)); c.set_source_rgb(*OUT); c.set_line_width(w); c.stroke()
    # lantai keramik mengilap
    c.rectangle(-3000, 1340, 9000, 3000); fill(c, hx('#CDD4DC'))
    for k in range(-40, 80):
        c.move_to(k * 160, 1340); c.line_to(k * 160 + (k * 160 - 1000) * .9, 2400); c.set_source_rgba(0, 0, 0, .07); c.set_line_width(3); c.stroke()
    for r, yy in enumerate((1420, 1540, 1700, 1900)):
        c.move_to(-3000, yy); c.line_to(6000, yy); c.set_source_rgba(0, 0, 0, .07); c.set_line_width(3); c.stroke()
    c.rectangle(-3000, 1330, 9000, 14); fill(c, hx('#C9CFD6'))
    # Gran Max pajangan di atas panggung
    ell(c, -260, 1530, 620, 60); fs(c, hx('#C9CFD6'), 6)
    lib.gran_max(c, -700, 1500, t, 0, False, 0, cargo=False)
    rrect(c, -480, 1080, 300, 70, 10); fs(c, hx('#FFE14D'), 5); text(c, "PROMO DP RINGAN", -330, 1115, 26, OUT, font="Inter Black")
    # meja sales + komputer
    rrect(c, 1820, 1150, 480, 190, 10); fs(c, hx('#FFFFFF'), 6)
    c.rectangle(1820, 1150, 480, 40); fill(c, NAVY)
    rrect(c, 1980, 1010, 170, 120, 8); fs(c, hx('#2B2D33'), 5); rrect(c, 1995, 1022, 140, 92, 4); fill(c, hx('#7FD0F0'))
    c.rectangle(2055, 1130, 20, 22); fill(c, hx('#2B2D33'))
    # pot tanaman
    rrect(c, 2380, 1230, 120, 110, 12); fs(c, hx('#C98B4A'), 5)
    for k in range(6):
        a = -math.pi / 2 + (k - 2.5) * .35
        ell(c, 2440 + 80 * math.cos(a), 1180 + 80 * math.sin(a), 30, 60); fs(c, hx('#3E8E4A'), 4)

def kursi(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -300, 180, 170, 30); fs(c, hx('#E5473B'), 6)
    rrect(c, -110, -150, 220, 60, 20); fs(c, hx('#C8352B'), 6)
    for lx in (-80, 80):
        c.rectangle(lx - 8, -90, 16, 90); fs(c, hx('#5A5F69'), 4)
    c.restore()

def kartu_nama(c, x, y, k):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-.04)
    rrect(c, -220 + 6, -76 + 10, 440, 152, 18); fill(c, (0, 0, 0), .25)
    rrect(c, -220, -76, 440, 152, 18); fs(c, (1, 1, 1), 7)
    c.save(); rrect(c, -220, -76, 440, 152, 18); c.clip(); c.rectangle(-220, -76, 26, 152); fill(c, NAVY); c.restore()
    text(c, "IBU IRA", 14, -22, 60, NAVY)
    text(c, "SALES DAIHATSU", 14, 36, 30, MERAH)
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

def sedih_keringat(c, x, t):
    sweat(c, x - 80, 1010 + 6 * math.sin(t * 9), 1.0); sweat(c, x + 70, 1030, .8)


# ------------------------------------------------------------ pose
IRA_ELUS = dict(aF=(30, -88), aB=(-28, 84))
HENDRA_MARAH = dict(eyes='squint', brows='angry', expr='o', look=(-6, 0))

def ira(**kw):
    d = {'who': 'ira', 'x': IX, 'y': YS}; d.update(kw); return d

def hendra(**kw):
    d = {'who': 'hendra', 'x': HX_, 'y': YS, 'flip': True}; d.update(kw); return d

def ngomel(t): return .3 + .4 * abs(math.sin(t * 13))


# ------------------------------------------------------------ adegan
def sc_kenalan(c, t, t0):
    showroom_bg(c, t)
    street_people(c, t, [ira(**IRA_ELUS, expr='smile', eyes='happy' if t > 3.5 else 'open', brows='up', look=(4, 0))])
    kartu_nama(c, IX + 40, 860, show(t, 2.3, 4.8))
    if t > 3.9:
        for j in range(3):
            ph = (t * .8 + j / 3) % 1
            ell(c, IX + 40 + 40 * math.sin(t * 2 + j), 1150 - 200 * ph, 14, 12); fill(c, hx('#F07AA8'), 1 - ph)

def street_people(c, t, people, front=None):
    """gambar tokoh di showroom (ikut depth of field gaya.py)."""
    if D_MODE()[0] == 'bg':
        raise StopBG
    for p in list(people) + list(front or []):
        E.person(c, p['x'], p['y'], p['who'], p, s=p.get('s', 1.0), t=t, flip=p.get('flip', False))

import aset_dio as _D
def D_MODE(): return _D.MODE

def sc_disuruh(c, t, t0):
    showroom_bg(c, t)
    # Ira: duduk manis? -> disuruh ke sana (kiri) -> ke sini (kanan)
    if t < 7.16:
        ix, step, flip = IX, 0, False
    elif t < 8.3:
        ix, step, flip = lerp(IX, 420, ease((t - 7.2) / 1.0)), 1, True
    else:
        ix, step, flip = lerp(420, 1080, ease((t - 8.35) / 1.2)), 1, False
    kursi(c, 600, YS, .9)
    if 5.4 < t < 7.1:
        a = pop(t, 5.5, .25)
        card(c, 600, 900, a, "DUDUK MANIS?", hx('#FFE14D'), 40, rot=-.06)
    if t > 6.0 and t < 7.1:
        c.save(); c.translate(600, 1260); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        k = clamp((t - 6.0) / .25)
        c.move_to(-110, -110); c.line_to(-110 + 220 * k, -110 + 220 * k); c.move_to(110, -110); c.line_to(110 - 220 * k, -110 + 220 * k)
        c.set_source_rgba(*MERAH, .95); c.stroke(); c.restore()
    ipo = ira(x=ix, flip=flip, step=step, aF=(40, 10) if step else IRA_ELUS['aF'], aB=(-10, 10) if step else IRA_ELUS['aB'],
              eyes='half' if t > 7.2 else 'wide', expr='frown' if t > 7.2 else 'o', brows='up', look=(-5 if flip else 5, 0))
    if t < 7.16: hpo = hendra(aF=(40, -100), aB=(-40, 100), **HENDRA_MARAH, mouth=ngomel(t))
    elif t < 8.3: hpo = hendra(aF=(92, -6), aB=(-10, -14), **HENDRA_MARAH, mouth=ngomel(t))
    else: hpo = hendra(aF=(150, -40), aB=(-10, -14), **HENDRA_MARAH, mouth=ngomel(t))
    street_people(c, t, [ipo, hpo])
    if t > 7.2: sedih_keringat(c, ix, t)
    if step:
        for j in range(3):
            ph = (t * 1.8 + j / 3) % 1
            P.puff(c, ix + (40 if flip else -40) * (1 + ph), YS - 6 - ph * 24, 10 + ph * 16, .35 * (1 - ph))
    card(c, 380, 760, show(t, 7.2, 8.25, .2), "KE SANA!", hx('#FFE14D'), 64, rot=-.06)
    card(c, 1100, 760, show(t, 8.35, 9.6, .2), "KE SINI!", hx('#FFE14D'), 64, rot=.06)

def sc_kasihan(c, t, t0):
    showroom_bg(c, t)
    m = talk(t, IRA_SPEAK)
    ipo = ira(**IRA_ELUS, eyes='half' if t < 11.2 else 'wide', expr='frown', brows='up', mouth=m, look=(5, 0), tilt=-4)
    hpo = hendra(aF=(40, -100), aB=(-40, 100), eyes='squint', brows='angry', expr='flat', look=(-6, 0))
    street_people(c, t, [ipo, hpo])
    k = clamp((t - 12.4) / .4)
    if k > 0:
        for j in range(5):
            a = t * 1.5 + j * 1.25
            hati_(c, IX + 6 + 140 * math.cos(a), 1150 + 70 * math.sin(a), .5 * k)
    card(c, IX + 20, 760, show(t, 12.5, 14.4), "KASIHAN DEDEK!", hx('#F07AA8'), 50, rot=-.05)

def hati_(c, x, y, k):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -30); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path(); fs(c, hx('#E5473B'), 5)
    c.restore()

def sc_perut(c, t, t0):
    """bayi di dalam perut ikut kerja, kejar target, mikirin penjualan."""
    showroom_bg(c, t)
    ipo = ira(aF=(150, -150), aB=IRA_ELUS['aB'], eyes='half', expr='frown', brows='up', tilt=6, look=(3, 2))
    street_people(c, t, [ipo])
    k = pop(t, 14.55, .35)
    if k > .03:
        bubble(c, IX + 360, 780, 520, 420, k, (IX + 30, 1150))
        c.save(); c.translate(IX + 360, 780); c.scale(k, k)
        bayi(c, -10, 40, .85, t, 0, 'open', bedong=False, dasi=True, lanyard=t > 15.8)
        if t > 17.0:                                                            # target
            kk = max(pop(t, 17.05, .25), .02)
            c.save(); c.translate(150, -80); c.scale(kk, kk)
            for r, col in ((60, MERAH), (42, (1, 1, 1)), (24, MERAH)):
                ell(c, 0, 0, r, r); fs(c, col, 4)
            line(c, [(-70, 50), (0, 0)], 6, NAVY); c.restore()
        if t > 18.5:                                                            # grafik penjualan
            kk = max(pop(t, 18.55, .25), .02)
            c.save(); c.translate(-160, -90); c.scale(kk, kk)
            rrect(c, -60, -50, 120, 100, 8); fs(c, (1, 1, 1), 4)
            line(c, [(-44, 30), (-16, 6), (6, 16), (40, -30)], 6, hx('#2EAD6B'), outline=False)
            c.restore()
        c.restore()
    for ta, lbl, col, yy in ((15.8, "IKUT KERJA", hx('#2E86DE'), 360), (17.06, "KEJAR TARGET", MERAH, 470),
                              (18.48, "MIKIRIN PENJUALAN", hx('#2EAD6B'), 580)):
        card(c, IX + 360, yy, pop(t, ta, .25) * (1 - ease((t - 20.1) / .2)), lbl, col, 44, fg=(1, 1, 1), rot=-.04 + .04 * (yy % 2))

def sc_lahir(c, t, t0):
    """'nanti pas lahir... kata pertamanya bukan mama' (koordinat layar)."""
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hx('#FFE6EF')); g.add_color_stop_rgb(1, *hx('#FFC9DA')); c.set_source(g); c.paint()
    for k in range(6):
        cx_ = (k * 300 + t * 20) % 1500 - 200; cy_ = 300 + (k * 137 % 500)
        for dx, dy, r in [(0, 0, 50), (55, -20, 60), (115, 0, 48)]:
            ell(c, cx_ + dx, cy_ + dy, r, r * .85); fill(c, (1, 1, 1), .8)
    rrect(c, 180, 1250, 720, 300, 40); fs(c, hx('#F7D8A8'), 8)                    # ranjang bayi
    for k in range(7):
        c.rectangle(220 + k * 100, 1120, 18, 160); fs(c, hx('#E8C27A'), 4)
    c.rectangle(200, 1100, 680, 30); fs(c, hx('#E8C27A'), 5)
    bayi(c, 540, 1060 + 6 * math.sin(t * 3), 1.6, t, 0, 'closed' if t < 22.0 else 'open')
    k = pop(t, 22.5, .3)
    if k > .03:
        c.save(); c.translate(800, 640); c.scale(k, k)
        rrect(c, -150, -80, 300, 160, 40); fs(c, (1, 1, 1), 7)
        poly(c, [(-60, 70), (-100, 140), (-10, 75)]); fs(c, (1, 1, 1), 5)
        text(c, "MAMA", 0, 0, 64, hx('#F07AA8'))
        if t > 23.3:
            kx = clamp((t - 23.3) / .25)
            c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-120, -60); c.line_to(-120 + 240 * kx, -60 + 120 * kx); c.move_to(120, -60); c.line_to(120 - 240 * kx, -60 + 120 * kx)
            c.set_source_rgba(*MERAH, .95); c.stroke()
        c.restore()

def sc_dp(c, t, t0):
    """bayi: 'MAU DP BERAPA, PAK?'"""
    g = cairo.RadialGradient(W / 2, 900, 100, W / 2, 900, 1200)
    g.add_color_stop_rgb(0, *hx('#FFF3B0')); g.add_color_stop_rgb(1, *hx('#FFB84D')); c.set_source(g); c.paint()
    for k in range(18):
        a = k * math.pi / 9 + t * .3
        poly(c, [(W / 2, 900), (W / 2 + 1400 * math.cos(a), 900 + 1400 * math.sin(a)), (W / 2 + 1400 * math.cos(a + .17), 900 + 1400 * math.sin(a + .17))])
        fill(c, (1, 1, 1), .25)
    m = talk(t, BAYI_SPEAK)
    bayi(c, 540, 1080, 1.9, t, m, 'open', bedong=False, dasi=True, lanyard=True)
    k = pop(t, 24.85, .3)
    if k > .03:
        c.save(); c.translate(W / 2, 470); c.scale(k, k); c.rotate(-.04)
        rrect(c, -420, -130, 840, 260, 50); fs(c, (1, 1, 1), 9)
        poly(c, [(-40, 120), (-10, 230), (60, 125)]); fs(c, (1, 1, 1), 7)
        text(c, "MAU DP", 0, -40, 92, NAVY)
        text(c, "BERAPA, PAK?", 0, 60, 80, MERAH)
        c.restore()
    if t > 26.4:                                                                # Pak Hendra kaget (sisipan kecil)
        kk = max(pop(t, 26.45, .25), .02)
        c.save(); c.translate(860, 1640); c.scale(kk * .55, kk * .55)
        ell(c, 0, -330, 160, 160); fs(c, (1, 1, 1), 8)
        c.save(); ell(c, 0, -330, 152, 152); c.clip()
        person(c, 0, 0, 'hendra', {'eyes': 'wide', 'expr': 'o', 'mouth': .7, 'brows': 'up', 'look': (-4, 0)}, s=1.0, t=t, flip=True)
        c.restore(); c.restore()
        exclaim(c, 960, 1300, 1.0, kk)

def sc_pencerahan(c, t, t0):
    showroom_bg(c, t)
    cerah = clamp((t - 31.0) / .6)
    if cerah > 0:                                                               # cahaya pencerahan dari atas
        for k in range(5):
            w_ = 150 + 40 * k
            poly(c, [(HX_ - 60 - k * 10, -400), (HX_ + 60 + k * 10, -400), (HX_ + w_, 1440), (HX_ - w_, 1440)])
            fill(c, (1, .97, .75), .12 * cerah)
        bulb_glow(c, HX_, 900, 420, .45 * cerah)
    ipo = ira(**IRA_ELUS, eyes='happy', expr='smile', brows='up', look=(4, 0))
    hpo = hendra(aF=(40, -100), aB=(-40, 100), eyes='squint', brows='angry', expr='flat', look=(-6, 0)) if t < 31.0 else \
          hendra(aF=(165, -10), aB=(-10, -14), eyes='wide' if t < 32.0 else 'happy', brows='up', expr='o' if t < 32.0 else 'grin', look=(0, -4))
    street_people(c, t, [ipo, hpo])
    if 27.6 < t:
        for j in range(4):
            a = t * 1.2 + j * 1.6
            hati_(c, IX + 6 + 130 * math.cos(a), 1120 + 60 * math.sin(a), .45 * clamp((t - 27.6) / .4))
    if cerah > 0:
        for j in range(6):
            spark(c, HX_ + 160 * math.cos(t * 2 + j), 820 + 120 * math.sin(t * 3 + j * 2), 22, .8 * cerah)
        if t > 32.0:
            kk = max(pop(t, 32.05, .25), .02)
            c.save(); c.translate(HX_ + 20, 700); c.scale(kk, kk)
            ell(c, 0, 0, 56, 56); fs(c, hx('#FFE14D'), 6); rrect(c, -26, 50, 52, 40, 6); fs(c, hx('#9AA1A9'), 5)
            for r in range(8):
                a = r * math.pi / 4
                c.move_to(80 * math.cos(a), 80 * math.sin(a)); c.line_to(110 * math.cos(a), 110 * math.sin(a))
                c.set_source_rgb(*hx('#FFB800')); c.set_line_width(8); c.stroke()
            c.restore()
    card(c, 1050, 560, show(t, 27.4, 30.5), "SABAR YA BU IRA", hx('#F07AA8'), 52, rot=-.05)
    card(c, HX_ - 30, 500, pop(t, 31.4, .3), "DAPAT PENCERAHAN!", hx('#FFE14D'), 50, rot=.05)

SCENES = [
    (0.0, 4.98, sc_kenalan, [(0, 880, 1150, 1.75), (2.4, 900, 1160, 1.55), (4.98, 960, 1170, 1.3)]),
    (4.98, 9.6, sc_disuruh, [(4.98, 960, 1130, 1.0), (7.1, 880, 1130, 1.0), (9.6, 950, 1130, 1.02)]),
    (9.6, 14.45, sc_kasihan, [(9.6, 1095, 1160, 1.2), (11.2, 1095, 1160, 1.25), (11.6, 900, 1130, 1.8), (14.45, 900, 1130, 1.85)]),
    (14.45, 20.3, sc_perut, [(14.45, 1080, 1000, .95), (20.3, 1090, 1000, .98)]),
    (20.3, 24.45, sc_lahir, 'split'),
    (24.45, 27.3, sc_dp, 'split'),
    (27.3, DUR + 1, sc_pencerahan, [(27.3, 1095, 1150, 1.15), (30.8, 1100, 1140, 1.2), (31.4, 1260, 1080, 1.5), (DUR, 1260, 1080, 1.55)]),
]


# ------------------------------------------------------------ efek
def efek_bawah(c, t):
    E.focus_lines(c, t, 0.1, 0.9, cy=H * .45)
    E.focus_lines(c, t, 24.85, 25.7, cy=H * .5)
    E.focus_lines(c, t, 31.0, 31.8, cy=H * .42)

def efek_atas(c, t):
    if 20.35 <= t < 22.3: E.pill(c, "NANTI PAS LAHIR...", t, 20.4, y=330, col=hx('#F07AA8'))

def vignette(t): return .3


# ------------------------------------------------------------ suara
def suara(S):
    S.musik([
        (0.0, 4.98, S.section(5.4, 108, S.C, S.CB, S.FULL, .9)),                                   # kenalan, ceria
        (4.98, 9.6, S.section(5.0, 118, S.Am, S.AmB, S.FULL, .9, bright=.8)),                      # disuruh-suruh
        (9.6, 14.45, S.section(5.2, 76, S.Am, S.AmB, [0, 1, 2, 3], .8, padon=True, bright=.6)),     # kasihan dedek
        (14.45, 20.3, S.section(6.2, 112, S.F, S.FB, S.FULL, .95)),                                # bayi ikut kerja
        (20.3, 27.3, S.section(7.4, 96, S.C, S.CB, [0, 1, 2, 3], .9, padon=True)),                 # lahir, mau DP
        (27.3, S.DUR, S.section(7.2, 100, S.F, S.FB, [0, 1, 2, 3], .85, padon=True, bright=.7)),   # sabar, pencerahan
    ])
    for c0 in (4.98, 9.6, 14.45, 20.3, 24.45, 27.3):
        S.put(S.whoosh(.4), c0 - .2, .2)
    S.put(S.thud(), 0.15, .45); S.put(S.boing(), 0.2, .2)
    S.put(S.pop(), 1.05, .35); S.put(S.ding(1568, .8), 1.1, .2)                  # kartu nama
    S.put(S.pop(), 5.5, .3); S.put(S.scratch(), 6.0, .3)                          # duduk manis? dicoret
    for k in range(5): S.put(S.click()[:int(.08 * S.SR)], 7.2 + k * .22, .12)    # jalan ke sana
    S.put(S.boing(), 7.2, .2); S.put(S.boing(), 8.35, .2)
    for k in range(6): S.put(S.click()[:int(.08 * S.SR)], 8.4 + k * .22, .12)    # jalan ke sini
    S.put(S.heartbeat(2.6), 11.6, .25); S.put(S.pop(), 12.5, .3)
    S.put(S.pop(), 14.6, .35)
    S.put(S.ding(1760, .6), 15.8, .22); S.put(S.pop(), 17.06, .3); S.put(S.kaching(), 18.5, .25)
    S.put(S.chime(), 20.4, .3); S.put(S.pop(), 22.5, .3); S.put(S.scratch(), 23.3, .3)
    S.put(S.thud(), 24.85, .45); S.put(S.sparkle(), 24.9, .3)
    S.put(S.pop(), 26.45, .3); S.put(S.squeal(.3), 26.5, .1)
    S.put(S.chime(), 27.4, .25)
    S.put(S.sparkle(), 31.0, .4); S.put(S.chime(), 31.05, .4); S.put(S.ding(2093, 1.2), 32.05, .3); S.put(S.pop(), 31.4, .3)
    S.diam(24.45, 24.9)
