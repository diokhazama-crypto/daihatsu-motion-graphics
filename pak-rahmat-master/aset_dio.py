"""ASET DIO + PROPERTI PRO PLUS (dulu bagian umum ep4.py). GAMBAR TETAP: jangan ubah bentuk/warna CH['dio'].
Isi: CH['dio'] (Dio Sales Daihatsu, versi A, hd), set_pucat, talk, backk/pose_seq (ancang-ancang + pantulan),
confetti, lightning, watchers, brosur, gloom, tanya, card, name_card, bubble, smoke, ribbon, coin_pop, parked,
street (sudah mendukung depth of field), POS_R/POS_D/YS, rahmat_po/dio_po, SERIUS, rain."""
import math, random
import numpy as np
import cairo
import aset_kampung as E
import aset_pro as P
import aset_mbg as G
import aset_dasar as lib
from aset_dasar import (W, H, OUT, hx, clamp, ease, eout, lerp, pop, fs, fill, rrect, ell, poly, line, text,
                 CH, sweat, spark, exclaim)

lib.SHADE = True

def talk(t, spans):
    for a, b in spans:
        if a <= t <= b:
            e = lib.env(t)
            return clamp((e - 0.12) * 1.4) * (0.6 + 0.4 * abs(math.sin(t * 19)))
    return 0.0

# ------------------------------------------------------------ characters
DIO_SKIN = hx('#F6D9C2'); PALE = hx('#D9E3D3')
CH['dio'] = dict(skin=DIO_SKIN, shirt=hx('#1F2F6B'), pants=hx('#D8CBB4'), hair='dio2', kind='man', eye_style='almond',
                 collar=True, collar_col=hx('#1A285C'), collar_pipe=hx('#F4F1EA'), buttons=True, placket=True, seams=True,
                 pocket=True, pocket_flap=True, cuff=hx('#F4F1EA'), side_panel=True, chest_text="DAIHATSU", lanyard=True,
                 id_name="DIO", foot='sneaker', chino=True, belt=None, hd=True)
# Ibu Ira - Sales Daihatsu (hamil): seragam sama dengan Dio, rambut disisir ke belakang + cepol, bibir merah, sepatu hitam
CH['ira'] = dict(skin=hx('#E9B994'), shirt=hx('#1F2F6B'), pants=hx('#1E2433'), hair='ira', kind='man', lips=True, hamil=True,
                 collar=True, collar_col=hx('#1A285C'), collar_pipe=hx('#F4F1EA'), buttons=True, placket=True, seams=True,
                 cuff=hx('#F4F1EA'), chest_text="DAIHATSU", lanyard=True, id_name="IRA",
                 foot='shoe', shoe_col=hx('#151517'), hd=True)
# Mama Nadia (video Ayla): ibu muda cantik, gaya sosialita tapi simpel: blus dusty pink lengan pendek, celana kulot krem, rambut panjang bergelombang,
# kacamata hitam di kepala, anting emas kecil, flat shoes nude
CH['mama'] = dict(skin=hx('#F1CDAE'), shirt=hx('#E9B7B5'), pants=hx('#F3ECE2'), hair='panjang', hair_col=hx('#3A2216'), kind='man',
                  lips=True, bulu_mata=True, anting=hx('#E2B33C'), kacamata_kepala=True, collar=True, collar_col=hx('#DDA3A1'),
                  belt=hx('#C9A25A'), foot='shoe', shoe_col=hx('#D9B596'))
# Aron - Sales Daihatsu yang hobi sepak bola, KIDAL (tendang & pegang bola dengan kiri). Dua kostum: jersey & seragam sales
SKIN_ARON = hx('#EDC7A6')      # lebih putih (permintaan pengguna)
CH['aron'] = dict(skin=SKIN_ARON, shirt=hx('#F7F8FA'), pants=hx('#F2F3F5'), hair='aron', kind='man', jersey=hx('#2E6BD6'), nomor=7,
                  cuff=hx('#2E6BD6'), celana_pendek=True, kaos_kaki=hx('#F4F5F7'), foot='bola')
CH['aron_sales'] = dict(skin=SKIN_ARON, shirt=hx('#1F2F6B'), pants=hx('#D8CBB4'), hair='aron', kind='man',
                        collar=True, collar_col=hx('#1A285C'), collar_pipe=hx('#F4F1EA'), buttons=True, placket=True, seams=True,
                        pocket=True, pocket_flap=True, cuff=hx('#F4F1EA'), side_panel=True, chest_text="DAIHATSU", lanyard=True,
                        id_name="ARON", foot='sneaker_ph', chino=True, hd=True)

def bola(c, x, y, r, rot=0.0):
    """bola sepak putih-hitam."""
    c.save(); c.translate(x, y); c.rotate(rot)
    g = cairo.RadialGradient(-r * .35, -r * .35, r * .1, 0, 0, r * 1.05)
    g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx('#C9CED6'))
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(max(3, r * .12)); c.stroke()
    def penta(cx, cy, rr, a0):
        for k in range(5):
            a = a0 + k * 2 * math.pi / 5
            (c.move_to if k == 0 else c.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
        c.close_path(); fill(c, hx('#1B1B1F'))
    c.save(); c.arc(0, 0, r, 0, 2 * math.pi); c.clip()
    penta(0, 0, r * .32, -math.pi / 2)
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5 + math.pi / 5
        penta(r * .82 * math.cos(a), r * .82 * math.sin(a), r * .26, a)
    c.restore(); c.restore()

# Pak Hendra - SPV Daihatsu: kulit putih, rambut klimis, alis tebal menukik, kemeja putih lengan panjang, dasi merah
CH['hendra'] = dict(skin=hx('#F8E6D4'), shirt=hx('#FAFAF7'), pants=hx('#1E1F24'), hair='slick', kind='man', thick=True, alis_menukik=True,
                    tie=hx('#D0142C'), collar=True, collar_col=hx('#FFFFFF'), placket=True, long=True, pocket=True,
                    cuff=hx('#EDEDEA'), foot='shoe', shoe_col=hx('#151517'))

def set_pucat(k):
    """k 0..1: kulit Dio memucat (0 = normal)."""
    CH['dio']['skin'] = tuple(lerp(a, b, k) for a, b in zip(DIO_SKIN, PALE))
    return k

def reset_tokoh():
    CH['dio']['skin'] = DIO_SKIN

person = G.person

# ------------------------------------------------------------ PRO: gesture tween (anticipation + overshoot)
PRO = True   # master: selalu gaya PRO PLUS
def backk(t, ts, d=.28):
    if not PRO: return 1.0 if t >= ts else 0.0
    u = (t - ts) / d
    if u < -.45: return 0.0
    if u < 0: return -.09 * math.sin(math.pi * (u + .45) / .45)
    if u < 1: return 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2
    return 1.0

def pose_seq(t, seq, d=.28):
    cur = None
    for i, (ts, aF, aB) in enumerate(seq):
        if i == 0: cur = [aF, aB]; continue
        if t < ts - .5: break
        k = backk(t, ts, d)
        cur = [tuple(lerp(p, q, k) for p, q in zip(A, B)) for A, B in zip(cur, (aF, aB))]
    return cur

def confetti(c, t, t0, n=110):
    d = t - t0
    if not (0 <= d < 2.4): return
    rnd = random.Random(9)
    cols = [hx(x) for x in ('#E5473B', '#F2C230', '#2E86DE', '#2EAD6B', '#F07AA8', '#FFFFFF')]
    for i in range(n):
        x0 = rnd.uniform(-100, W + 100); vx = rnd.uniform(-160, 160); vy = rnd.uniform(-900, -300); sp = rnd.uniform(4, 11)
        x = x0 + .3 * vx * d + 40 * math.sin(d * 3 + i); y = rnd.uniform(-900, -20) - vy * d * 1.1
        a = clamp((2.4 - d) / .5)
        c.save(); c.translate(x, y); c.rotate(sp * d + i); c.scale(1, abs(math.cos(sp * d * .7 + i)) + .15)
        c.rectangle(-9, -5, 18, 10); fill(c, cols[i % 6], a); c.restore()

def lightning(c, t, at, a=.55):
    d = t - at
    if 0 <= d < .35:
        f = a * (1 - d / .35) * (1 if d < .06 or .12 < d < .18 else .45)
        c.set_source_rgba(.85, .9, 1, f); c.paint()

def watchers(t, x):
    lk = lambda px: (max(-6, min(6, (x + 430 - px) / 120)), -1)
    return [{'who': 'julit', 'x': 380, 'y': 1420, 'aF': (38, -100), 'aB': (38, -100), 'eyes': 'squint', 'brows': 'smug', 'expr': 'pout', 'look': lk(380)},
            {'who': 'friend', 'x': 560, 'y': 1420, 'aF': (60, 80), 'eyes': 'wide', 'expr': 'o', 'look': lk(560)}]

# ------------------------------------------------------------ props
def brosur(c, hnd):
    c.save(); c.translate(hnd[0] + 10, hnd[1] - 40); c.rotate(-.15)
    rrect(c, -40, -55, 80, 110, 6); fs(c, (1, 1, 1), 4)
    c.rectangle(-34, -48, 68, 30); fill(c, hx('#1F2F6B'))
    text(c, "PROMO", 0, -33, 14, (1, 1, 1))
    for k in range(3):
        c.rectangle(-30, -8 + k * 16, 60, 6); fill(c, (0, 0, 0), .25)
    c.restore()

def gloom(c, x, y, s, a):
    """blue 'pucat' lines over the forehead (head centre ~ y-350*s)."""
    if a <= .02: return
    hy = y - 352 * s
    c.save(); ell(c, x + 6 * s, hy, 64 * s, 64 * s); c.clip()
    for k in range(7):
        xx = x + (-40 + k * 14) * s
        c.move_to(xx, hy - 66 * s); c.line_to(xx, hy - (20 + (k % 2) * 8) * s)
        c.set_source_rgba(.25, .35, .85, .55 * a); c.set_line_width(4 * s); c.stroke()
    c.restore()

def tanya(c, x, y, t, t0, s=1.0, n=3):
    k = pop(t, t0, .3)
    if k <= .03: return
    for j in range(n):
        c.save(); c.translate(x + (j - (n - 1) / 2) * 70 * s, y - 20 * abs(math.sin(t * 3 + j)) - (j % 2) * 30 * s); c.scale(k * s, k * s)
        c.rotate(.2 * math.sin(t * 2 + j))
        text(c, "?", 0, 0, 90, hx('#FFE14D'), OUT, 9)
        c.restore()

def card(c, x, y, k, lbl, col, size=60, fg=OUT, rot=-.05, pad=60, sub=None):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot)
    c.select_font_face("Inter Black"); c.set_font_size(size)
    w = c.text_extents(lbl).width + pad
    hh = size * 1.7 + (size * .7 if sub else 0)
    rrect(c, -w / 2 + 6, -hh / 2 + 10, w, hh, 24); fill(c, (0, 0, 0), .25)
    rrect(c, -w / 2, -hh / 2, w, hh, 24); fs(c, col, 9)
    if sub:
        text(c, lbl, 0, -size * .35, size, fg); text(c, sub, 0, size * .65, size * .5, fg, font="Inter Black")
    else:
        text(c, lbl, 0, 0, size, fg)
    c.restore()

def name_card(c, x, y, k):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-.04)
    rrect(c, -200 + 6, -70 + 10, 400, 140, 18); fill(c, (0, 0, 0), .25)
    rrect(c, -200, -70, 400, 140, 18); fs(c, (1, 1, 1), 7)
    c.save(); rrect(c, -200, -70, 400, 140, 18); c.clip(); c.rectangle(-200, -70, 26, 140); fill(c, hx('#1F2F6B')); c.restore()
    text(c, "MAS DIO", 14, -20, 56, hx('#1F2F6B'))
    text(c, "SALES DAIHATSU", 14, 34, 28, hx('#D7141A'))
    c.restore()

def bubble(c, x, y, w, h, k, tail):
    """thought bubble (cloud) with small trailing circles toward tail=(tx,ty)."""
    if k <= .03: return False
    c.save(); c.translate(x, y); c.scale(k, k)
    for j, r in enumerate((14, 22)):
        tx = lerp(tail[0] - x, 0, .25 + j * .22) ; ty = lerp(tail[1] - y, h / 2, .25 + j * .22)
        ell(c, tx, ty, r, r); fs(c, (1, 1, 1), 5)
    for (dx, dy, r) in ((-w * .32, -h * .18, h * .36), (0, -h * .3, h * .42), (w * .32, -h * .16, h * .36),
                        (-w * .36, h * .16, h * .32), (w * .34, h * .18, h * .32), (0, h * .22, h * .38)):
        ell(c, dx, dy, r * 1.25, r); fs(c, (1, 1, 1), 7)
    for (dx, dy, r) in ((-w * .32, -h * .18, h * .36), (0, -h * .3, h * .42), (w * .32, -h * .16, h * .36),
                        (-w * .36, h * .16, h * .32), (w * .34, h * .18, h * .32), (0, h * .22, h * .38)):
        ell(c, dx, dy, r * 1.25 - 6, r - 6); fill(c, (1, 1, 1))
    rrect(c, -w * .5, -h * .38, w, h * .76, 40); fill(c, (1, 1, 1))
    c.restore()
    return True

def smoke(c, x, y, t, n=5, s=1.0):
    for j in range(n):
        ph = (t * .9 + j / n) % 1
        P.puff(c, x + 20 * math.sin(t * 2 + j) * s, y - ph * 160 * s, (16 + ph * 34) * s, .75 * (1 - ph), (.45, .45, .5))

def ribbon(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-14, -90, 28, 180); fill(c, hx('#D7141A'))
    for sgn in (-1, 1):
        c.save(); c.scale(sgn, 1); c.rotate(.12 * math.sin(t * 5))
        c.move_to(0, -90); c.curve_to(60, -170, 120, -120, 90, -80); c.curve_to(70, -60, 30, -80, 0, -90); c.close_path(); fs(c, hx('#E5473B'), 5)
        poly(c, [(4, -86), (60, -10), (34, -6)]); fs(c, hx('#D7141A'), 4)
        c.restore()
    ell(c, 0, -90, 20, 18); fs(c, hx('#B30F14'), 5)
    c.restore()

def coin_pop(c, x, y, t, t0):
    d = t - t0
    if not (0 <= d < 1.0): return
    a = 1 - d
    c.save(); c.translate(x, y - 140 * eout(d))
    ell(c, 0, 0, 30, 30); fs(c, hx('#F2C230'), 5, a); text(c, "Rp", 0, 0, 22, hx('#8A5E10'), alpha=a)
    c.restore()

# ------------------------------------------------------------ street helpers
CAR_PARK = {'x': -760, 'y': 1620}

def parked(t, extra=None):
    car = dict(CAR_PARK); car.update(extra or {})
    return lambda c: G.draw_car3(c, t, car)

# ------------------------------------------------------------ depth of field: gaya.py mengatur MODE
class StopBG(Exception): pass
MODE = ['full']      # 'full' | 'bg' (latar saja) | 'fg' (tokoh saja)

def street(c, t, people, tod='day', toko='normal', shutter=0.0, fx=None, car=True, front=None):
    if MODE[0] == 'fg':
        for p in list(people) + list(front or []):
            E.person(c, p['x'], p['y'], p['who'], p, s=p.get('s', 1.0), t=t, flip=p.get('flip', False))
        return
    if MODE[0] == 'bg':
        people, front = [], []
    st = {'tod': tod, 'toko': toko, 'shutter': shutter, 'people': people, 'fx': list(fx or []),
          'pre_car': [parked(t)] if car else [], 'people_front': front or []}
    E.street(c, t, st)
    if MODE[0] == 'bg':
        raise StopBG

POS_R = 1020; POS_D = 1360; YS = 1430      # two-shot positions on the shop step

def rahmat_po(**kw):
    d = {'who': 'rahmat', 'x': POS_R, 'y': YS}; d.update(kw); return d

def dio_po(**kw):
    d = {'who': 'dio', 'x': POS_D, 'y': YS, 'flip': True}; d.update(kw); return d

SERIUS = dict(aF=(40, -100), aB=(-40, 100), eyes='squint', brows='angry', expr='flat', look=(5, 0))


def rain(c, t, a=.5):
    rnd = random.Random(3)
    for i in range(140):
        x0 = rnd.uniform(-200, W + 200); sp = rnd.uniform(1800, 2600); y0 = rnd.uniform(0, H)
        y = (y0 + t * sp) % (H + 200) - 100; x = x0 - (y * .18)
        c.move_to(x, y); c.line_to(x - 10, y + 50); c.set_source_rgba(.8, .85, 1, a * rnd.uniform(.4, 1)); c.set_line_width(2.5); c.stroke()


def tas_tangan(c, h, col=hx('#8A5A3C')):
    """tas tangan kecil sosialita (dipakai sebagai po['hold'])."""
    x, y = h
    c.move_to(x - 18, y + 4); c.curve_to(x - 16, y - 30, x + 16, y - 30, x + 18, y + 4); c.set_source_rgb(*hx('#2A1A12')); c.set_line_width(5); c.stroke()
    rrect(c, x - 34, y, 68, 50, 10); fs(c, col, 5)
    c.rectangle(x - 34, y + 12, 68, 6); fill(c, (0, 0, 0), .18)
    rrect(c, x - 7, y + 8, 14, 10, 3); fs(c, hx('#E2B33C'), 2)


# ------------------------------------------------------------ DAIHATSU AYLA (hatchback merah, ref. foto pengguna; tanpa logo merek)
AYLA_MERAH = (hx('#F2372E'), hx('#C4141C'), hx('#8E0C14'))

def _roda_ayla(c, x, y, r, ang):
    ell(c, x, y, r, r); fs(c, hx('#1C1C20'), 6)
    ell(c, x, y, r * .68, r * .68); c.set_source(_lg(x, y - r, x, y + r, hx('#E6E9EE'), hx('#8C939C'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    for k in range(10):                                                 # velg palang ganda
        a = ang + k * math.pi / 5
        c.move_to(x + math.cos(a) * r * .14, y + math.sin(a) * r * .14); c.line_to(x + math.cos(a + .1) * r * .64, y + math.sin(a + .1) * r * .64)
        c.set_source_rgb(*hx('#3A3D44')); c.set_line_width(7 if k % 2 else 4); c.stroke()
    ell(c, x, y, r * .16, r * .16); fs(c, hx('#B9BEC6'), 3)

def _lg(x0, y0, x1, y1, a, b):
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); return g

def ayla(c, x, y, t=0.0, s=1.0, wheel_ang=0.0, flip=False, warna=None, sopir=None):
    """Ayla tampak samping, (x, y) = tengah di tanah, hadap kanan (flip=True hadap kiri). panjang ~900*s.
    sopir: dict pose tokoh yang terlihat di jendela depan (mis. {'who': 'mama', ...})."""
    terang, tengah, gelap = warna or AYLA_MERAH
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.save(); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 50, 0, 0, 520); g.add_color_stop_rgba(0, 0, 0, 0, .45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.arc(0, 0, 520, 0, 2 * math.pi); c.fill(); c.restore()
    def badan():
        c.move_to(-392, -58); c.curve_to(-412, -80, -420, -120, -418, -150); c.line_to(-410, -262); c.curve_to(-406, -292, -396, -310, -382, -318)
        c.curve_to(-300, -350, 0, -362, 110, -344); c.curve_to(170, -316, 220, -270, 258, -240)
        c.curve_to(320, -228, 380, -212, 412, -190); c.curve_to(432, -172, 436, -120, 426, -86); c.curve_to(420, -66, 404, -58, 384, -58)
        c.line_to(375, -58); c.arc_negative(275, -58, 100, 0, math.pi); c.line_to(-155, -58); c.arc_negative(-255, -58, 100, 0, math.pi); c.close_path()
    badan(); c.set_source(_lg(0, -360, 0, -58, terang, gelap)); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    c.save(); badan(); c.clip()
    c.move_to(-410, -244); c.curve_to(-200, -244, 150, -236, 412, -194); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(10); c.stroke()      # garis bahu kilap
    c.move_to(-414, -150); c.curve_to(-200, -140, 160, -134, 430, -118); c.set_source_rgba(0, 0, 0, .22); c.set_line_width(5); c.stroke()      # lekuk pintu
    c.rectangle(-440, -98, 900, 50); c.set_source_rgb(*hx('#1E1E22')); c.fill()                                                              # bodi bawah hitam
    c.restore()
    text(c, "ADS", -30, -76, 26, (1, 1, 1), font="Inter Black")
    c.move_to(-10, -66); c.line_to(130, -66); c.set_source_rgb(*hx('#D7141A')); c.set_line_width(4); c.stroke()
    def kaca():
        c.move_to(-388, -264); c.curve_to(-382, -298, -352, -320, -300, -330); c.curve_to(-150, -342, 0, -346, 100, -330)
        c.line_to(226, -250); c.curve_to(60, -252, -200, -258, -388, -264); c.close_path()
    kaca(); c.set_source(_lg(0, -346, 0, -250, hx('#5D7488'), hx('#232C37'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    if sopir:                                                           # pengemudi terlihat lewat kaca depan
        c.save(); kaca(); c.clip(); c.rectangle(-104, -360, 340, 120); c.clip()
        p = dict(sopir); person(c, 50, -30, p.get('who', 'mama'), p, s=.6, t=t); c.restore()
    for (pts) in ([(-126, -342), (-104, -344), (-100, -255), (-124, -256)], [(-322, -330), (-300, -334), (-298, -261), (-324, -262)]):
        poly(c, pts); fill(c, hx('#121418'))                                                                                                 # pilar B & C
    c.move_to(-60, -330); c.line_to(0, -262); c.set_source_rgba(1, 1, 1, .22); c.set_line_width(9); c.stroke()
    for xx, top in ((-112, -252), (214, -250), (-318, -262)):                                                                             # garis pintu
        c.move_to(xx, top); c.curve_to(xx + 4, -180, xx + 2, -130, xx - 4 if xx > -300 else xx + 40, -100); c.set_source_rgba(0, 0, 0, .5); c.set_line_width(4); c.stroke()
    for xx in (-230, 40): rrect(c, xx, -228, 48, 10, 5); fs(c, gelap, 3)                                                                  # gagang pintu
    poly(c, [(200, -268), (242, -276), (250, -250), (210, -244)]); fs(c, tengah, 5); rrect(c, 208, -262, 26, 10, 4); fill(c, hx('#1E1E22'))   # spion
    poly(c, [(-416, -262), (-394, -264), (-392, -200), (-418, -196)]); c.set_source(_lg(-416, -262, -416, -196, hx('#FF5A4E'), hx('#8E0C14'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    poly(c, [(-398, -322), (-344, -338), (-334, -326), (-388, -308)]); fs(c, gelap, 4)                                                    # spoiler
    poly(c, [(352, -216), (414, -192), (420, -176), (370, -184)]); c.set_source(_lg(352, -216, 420, -176, hx('#FFFFFF'), hx('#9FB4C8'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    c.move_to(362, -204); c.line_to(412, -186); c.set_source_rgba(.6, .85, 1, .9); c.set_line_width(3); c.stroke()                      # DRL
    for (wx, wy) in ((-255, -58), (275, -58)): _roda_ayla(c, wx, wy, 90, wheel_ang)
    c.restore()

def ayla_depan(c, x, y, t=0.0, s=1.0, warna=None):
    """Ayla tampak depan (close-up showroom). (x, y) = tengah di tanah, lebar ~640*s. Pelat 'AYLA'."""
    terang, tengah, gelap = warna or AYLA_MERAH
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, .14); g = cairo.RadialGradient(0, 0, 40, 0, 0, 380); g.add_color_stop_rgba(0, 0, 0, 0, .5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.arc(0, 0, 380, 0, 2 * math.pi); c.fill(); c.restore()
    for sx in (-1, 1): rrect(c, sx * 250 - 40, -110, 80, 110, 18); fs(c, hx('#1C1C20'), 6)                                              # ban
    c.move_to(-300, -70); c.curve_to(-322, -160, -316, -230, -290, -270); c.curve_to(-230, -300, 230, -300, 290, -270)
    c.curve_to(316, -230, 322, -160, 300, -70); c.close_path(); c.set_source(_lg(0, -300, 0, -70, terang, gelap)); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    poly(c, [(-232, -290), (232, -290), (196, -430), (-196, -430)]); fs(c, tengah, 6)                                                    # atap
    poly(c, [(-214, -296), (214, -296), (184, -416), (-184, -416)]); c.set_source(_lg(0, -416, 0, -296, hx('#5D7488'), hx('#1E2630'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
    c.move_to(-120, -400); c.line_to(-40, -310); c.set_source_rgba(1, 1, 1, .2); c.set_line_width(14); c.stroke()
    for sx in (-1, 1):
        poly(c, [(sx * 300, -248), (sx * 160, -222), (sx * 150, -200), (sx * 292, -212)]); c.set_source(_lg(0, -248, 0, -200, hx('#FFFFFF'), hx('#9FB4C8'))); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
        c.move_to(sx * 290, -222); c.line_to(sx * 170, -212); c.set_source_rgba(.6, .85, 1, .95); c.set_line_width(4); c.stroke()
        poly(c, [(sx * 300, -150), (sx * 262, -120), (sx * 262, -86), (sx * 300, -110)]); fs(c, hx('#1A1A1E'), 3)                           # rumah lampu kabut
        c.move_to(sx * 290, -140); c.line_to(sx * 270, -100); c.set_source_rgba(.85, .95, 1, .95); c.set_line_width(4); c.stroke()
        poly(c, [(sx * 330, -262), (sx * 300, -268), (sx * 300, -236), (sx * 326, -240)]); fs(c, tengah, 4)                                  # spion
    poly(c, [(-150, -204), (150, -204), (180, -150), (120, -96), (-120, -96), (-180, -150)]); fs(c, hx('#1E1E22'), 5)                      # gril
    for k in range(4):
        c.move_to(-160 + k * 6, -186 + k * 22); c.line_to(160 - k * 6, -186 + k * 22); c.set_source_rgba(1, 1, 1, .14); c.set_line_width(3); c.stroke()
    c.move_to(-150, -206); c.line_to(150, -206); c.set_source_rgb(*hx('#C9CED4')); c.set_line_width(5); c.stroke()
    ell(c, 0, -182, 26, 16); fs(c, hx('#C9CED4'), 3)                                                                                    # emblem polos (tanpa logo)
    rrect(c, -80, -150, 160, 38, 5); fs(c, hx('#111114'), 3); text(c, "AYLA", 0, -131, 24, (1, 1, 1), font="Inter Black")
    c.rectangle(-300, -80, 600, 14); fill(c, hx('#1E1E22'))
    c.restore()
