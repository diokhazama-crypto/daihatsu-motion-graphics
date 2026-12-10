"""VIDEO LEPAS: ARON - SALES DAIHATSU YANG HOBI BOLA (36 dtk, lucu-lucuan grup sales). Aron KIDAL: menendang/menggiring/memegang bola
dengan kiri. Tingkat visual di atas PRO PLUS biasa: kamera parallax (lapisan latar bergerak beda kecepatan) + zoom in/out halus,
latar 2,5D bergradasi + cahaya, banyak partikel (debu cahaya, rumput, jejak bola, confetti, kilatan kamera, bokeh depan).
Idola no. 7 hanya lewat jersey & selebrasi "SIUUU" (bukan wajah orang asli). Tanpa watermark seri, tanpa kartu penutup."""
from aset_dio import *
from aset_dasar import bulb_glow
import gaya
import aset_dio as _D
from ep901 import showroom_bg, street_people, grad, kotak_grad, balon, lampu_sorot, pengunjung, kartu_nama as _kn, hati_

N = 902
VDUR = 35.63
DUR = 36.5
WATERMARK = None
CTA = None
BERSAMBUNG = None
TRANSISI = 0.3                              # crossfade halus antaradegan
HOOK = ("SALES ATAU STRIKER?!", 2.2)
PUNCH = (0.12, 12.2)
SUASANA = [(13.2, 20.0, 'day'), (27.1, 29.45, 'night'), (31.1, 99, 'warm')]
NAVY = hx('#1F2F6B'); MERAH = hx('#D7141A')
AX = 900                                   # posisi Aron di showroom

def show(t, t0, t1, d=.3): return pop(t, t0, d) * (1 - ease((t - t1) / d))
def kpop(t, t0, d=.3): return max(pop(t, t0, d), .02)


# ------------------------------------------------------------ kamera parallax
CAM = [540.0, 960.0, 1.0]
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


# ------------------------------------------------------------ partikel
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


# ------------------------------------------------------------ latar 2,5D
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


# ------------------------------------------------------------ pose Aron (KIDAL: sisi kiri = lengan depan aF & kaki kiri)
def aron(**kw):
    d = {'who': 'aron_sales', 'x': AX, 'y': YS}; d.update(kw); return d

def giring_po(t, **kw):
    d = dict(aF=(30 + 10 * math.sin(t * 9), 30), aB=(-30, 30), expr='grin', eyes='open', brows='up', step=1, look=(4, 4)); d.update(kw); return d

def bola_kaki(x, t, dir_=1):
    """posisi bola di depan kaki kiri saat menggiring (memantul kecil)."""
    return x + 95 * dir_, YS - 26 - 10 * abs(math.sin(t * 9)), t * 9 * dir_


# ------------------------------------------------------------ adegan
def sc_kenalan(c, t, t0):
    showroom_px(c, t)
    hold = (lambda c, h: bola(c, h[0] + 6, h[1] - 10, 30, t * .5))
    orang_kilap(c, t, [aron(aF=(30, -60), aB=(-10, -14), hold=hold, expr='grin', eyes='open' if t < 3.2 else 'happy', brows='up', look=(4, 0))])
    _kartu(c, AX + 40, 860, show(t, 2.3, 3.2))
    k = pop(t, 3.3, .35) * (1 - ease((t - 6.9) / .3))
    if k > .03:                                                                  # gelembung cita-cita: jersey no. 7 di stadion
        bubble(c, AX + 330, 720, 470, 400, k, (AX + 60, 1000))
        c.save(); c.translate(AX + 330, 720); c.scale(k * .55, k * .55)
        c.save(); c.arc(0, 0, 330, 0, 2 * math.pi); c.clip()
        c.rectangle(-400, -400, 800, 400); c.set_source(grad(c, 0, -400, 0, 0, [(0, hx('#0B1640')), (1, hx('#2A3A7A'))])); c.fill()
        c.rectangle(-400, 0, 800, 400); c.set_source(grad(c, 0, 0, 0, 400, [(0, hx('#3FA84A')), (1, hx('#1E6B2A'))])); c.fill()
        for i in range(40):
            ell(c, -380 + i * 20, -60 + 10 * math.sin(i + t * 5), 7, 7); fill(c, hx(['#FFFFFF', '#F2C230', '#E5473B'][i % 3]), .8)
        person(c, 0, 330, 'aron', {'aF': (155, -30), 'aB': (-155, 30), 'expr': 'grin', 'eyes': 'happy', 'brows': 'up'}, s=.9, t=t)
        c.restore(); c.restore()
        if t > 4.6: card(c, AX + 330, 470, kpop(t, 4.65), "PEMAIN BOLA PRO!", hx('#FFE14D'), 44, rot=.05)

def _kartu(c, x, y, k):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(-.04)
    rrect(c, -220 + 6, -76 + 10, 440, 152, 18); fill(c, (0, 0, 0), .25)
    rrect(c, -220, -76, 440, 152, 18); c.set_source(grad(c, 0, -76, 0, 76, [(0, (1, 1, 1)), (1, hx('#E4E9F0'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
    c.save(); rrect(c, -220, -76, 440, 152, 18); c.clip(); c.rectangle(-220, -76, 26, 152); fill(c, NAVY); c.restore()
    text(c, "ARON", 14, -22, 64, NAVY); text(c, "SALES DAIHATSU", 14, 36, 30, MERAH)
    c.restore()

def sc_sales_lain(c, t, t0):
    """sales lain sibuk mencari pelanggan (Dio dengan brosur, pelanggan berdatangan)."""
    showroom_px(c, t)
    m = .3 * abs(math.sin(t * 11))
    people = [{'who': 'dio', 'x': 640, 'y': YS, 'aF': (100, -15), 'aB': (-10, -14), 'hold': brosur, 'expr': 'grin', 'eyes': 'happy', 'mouth': m, 'look': (6, 0)},
              {'who': 'b1', 'x': 880, 'y': YS, 'flip': True, 'aF': (40, 10), 'expr': 'smile', 'look': (-6, 0)},
              {'who': 'ira', 'x': 1300, 'y': YS, 'aF': (100, -15), 'aB': (-28, 84), 'expr': 'grin', 'eyes': 'open', 'mouth': m, 'look': (6, 0)},
              {'who': 'b4', 'x': 1540, 'y': YS, 'flip': True, 'aF': (40, 10), 'expr': 'smile', 'look': (-6, 0)}]
    orang_kilap(c, t, people)
    card(c, 760, 760, show(t, 7.3, 9.7), "CARI PELANGGAN", hx('#2E86DE'), 44, fg=(1, 1, 1), rot=-.05)
    for j, ta in enumerate((7.6, 8.2, 8.8, 9.3)):
        coin_pop(c, 780 + j * 200, 1000, t, ta)

GOL_T = 12.16
KICK = 11.3                                   # tendangan; bola terbang SLOW-MOTION sampai GOL_T
def bola_tendang(t):
    """lintasan bola slow-motion dari kaki kiri Aron ke gawang."""
    u = ease((t - (KICK + .05)) / (GOL_T - KICK - .05))
    x = lerp(860, 40, u); y = lerp(YS - 30, 1180, u) - 280 * math.sin(math.pi * u)
    return x, y, -u * 9

def sc_cetak_gol(c, t, t0):
    """lapangan samping dealer: Aron cari posisi, tendang kaki KIRI (slow-motion), GOL!"""
    lapangan_bg(c, t)
    gol = t >= GOL_T
    if t < KICK - .15:
        ax = lerp(1300, 960, ease((t - 9.8) / 1.2))
        po = giring_po(t, flip=True, step=1 if t < 11.0 else 0)
    else:
        ax = 960
        k = clamp((t - (KICK - .15)) / .2) * (1 - clamp((t - 12.0) / .3))
        po = dict(aF=(60, 40), aB=(-120, -20), expr='o', mouth=.4, eyes='wide', brows='angry', tendang=k, look=(-6, 2), flip=True)
        if gol: po.update(expr='grin', eyes='happy', brows='up', mouth=.5, aF=(155, -30), aB=(-155, 30), tendang=0)
    lomp = -36 * math.sin(clamp((t - GOL_T - .05) / .35) * math.pi) if gol else 0
    street_people(c, t, [aron(x=ax, y=YS + lomp, **po)])
    if t < KICK:
        bx = ax - 95
        bola(c, bx, YS - 26, 32, -t * 9 if t < 11.0 else 0)
        if t < 11.0:
            for j in range(3):
                ph = (t * 2 + j / 3) % 1
                P.puff(c, ax + 40 + ph * 60, YS - 4 - ph * 20, 10 + ph * 14, .35 * (1 - ph))
    elif t < GOL_T + .1:
        x, y, r = bola_tendang(t)
        jejak_bola(c, [bola_tendang(t - k * .05)[:2] for k in range(7, 0, -1)], 30)
        api_bola(c, x, y, t, -1, .9)
        bola(c, x, y, 32, r)
    else:
        bola(c, 120 + 6 * math.sin(t * 20), 1190, 30, 0)
        for j in range(10):
            a = j * .63
            spark(c, 120 + math.cos(a) * 200 * eout((t - GOL_T) / .6), 1150 + math.sin(a) * 140 * eout((t - GOL_T) / .6), 24, 1 - clamp((t - GOL_T) / .8))
    rumput_terbang(c, t, KICK, 860, YS - 10, arah=-1)
    if gol: confetti_(c, t, GOL_T, 80, 1.0)
    if 10.6 < t < KICK + .1:                                                     # bidikan posisi
        k = kpop(t, 10.65, .25)
        c.save(); c.translate(60, 1180); c.scale(k, k)
        for r in (70, 46):
            c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*MERAH); c.set_line_width(6); c.stroke()
        c.move_to(-90, 0); c.line_to(90, 0); c.move_to(0, -90); c.line_to(0, 90); c.stroke()
        c.restore()
    card(c, 1180, 780, show(t, 10.2, 11.1), "CARI POSISI...", hx('#FFE14D'), 46, rot=.05)

def cam_gol(t):
    if t < KICK - .2: return (1060, 1150, 1.05)
    if t < GOL_T:                                                                # kamera ikut bola, zoom pelan (slow-mo)
        bx, by, _ = bola_tendang(t)
        u = ease((t - (KICK - .2)) / .4)
        return (lerp(1060, bx + 120, u), lerp(1150, by + 40, u), lerp(1.05, 1.45, u))
    u = ease((t - GOL_T) / .7)
    return (lerp(160, 620, u), lerp(1220, 1160, u), lerp(1.45, 1.0, u))

def sc_jam_kerja(c, t, t0):
    """jam kerja dipakai main bola: menggiring melintasi lapangan; TARGET PENJUALAN atau LIGA CHAMPIONS."""
    lapangan_bg(c, t, gawang_x=-1400)
    ax = lerp(300, 1900, ease((t - 13.2) / 6.6))
    bx, by, rot = bola_kaki(ax, t)
    street_people(c, t, [aron(x=ax, **giring_po(t))])
    api_bola(c, bx, by, t, 1, .8)
    bola(c, bx, by, 32, rot)
    for j in range(3):
        ph = (t * 2 + j / 3) % 1
        P.puff(c, ax - 50 - ph * 70, YS - 4 - ph * 20, 10 + ph * 16, .35 * (1 - ph))
    garis_laju(c, t, ax - 120, 1150, -1)

def cam_jam(t):
    ax = lerp(300, 1900, ease((t - 13.2) / 6.6))
    z = 1.0 + .18 * math.sin(clamp((t - 13.2) / 6.8) * math.pi)
    return (ax + 160, 1130, z)

def sc_harga(c, t, t0):
    """pelanggan nanya harga, Aron malah menggiring bola mengelilinginya."""
    showroom_px(c, t)
    a = (t - 21.9) * 3.2
    giring = t > 21.9
    ax = 1000 + (330 * math.cos(a) if giring else 330)
    depan = math.sin(a) > 0 if giring else True
    cust = {'who': 'b3', 'x': 1000, 'y': YS, 'flip': True, 'aF': (100, -20), 'eyes': 'open' if t < 22.6 else 'wide',
            'expr': 'smile' if t < 22.6 else 'o', 'brows': 'up', 'mouth': .3 * abs(math.sin(t * 10)) * (t < 21.6), 'look': (-6, 0)}
    apo = aron(x=ax, **(giring_po(t, flip=math.sin(a) < 0) if giring else dict(aF=(30, -60), aB=(-10, -14), expr='grin', look=(-4, 0), flip=True,
                                                                               hold=lambda c, h: bola(c, h[0] + 6, h[1] - 10, 30))))
    order = [cust, apo] if depan else [apo, cust]
    orang_kilap(c, t, order)
    if giring:
        dir_ = -1 if math.sin(a) < 0 else 1
        bx, by, rot = bola_kaki(ax, t, dir_)
        bola(c, bx, by, 30, rot)
        tanya(c, 1000, 860, t, 22.7)
        sweat(c, 920, 1030, .9)
    k = show(t, 20.2, 21.9)
    if k > .03:
        c.save(); c.translate(1220, 760); c.scale(k, k)
        rrect(c, -230, -80, 460, 160, 40); c.set_source(grad(c, 0, -80, 0, 80, [(0, (1, 1, 1)), (1, hx('#E6EBF2'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke()
        poly(c, [(-80, 70), (-130, 140), (-20, 76)]); fs(c, (1, 1, 1), 5)
        text(c, "HARGANYA", 0, -22, 46, NAVY); text(c, "BERAPA, MAS?", 0, 30, 40, MERAH)
        c.restore()

def sc_salah(c, t, t0):
    """salah masuk perusahaan: papan arah REAL MADRID vs DAIHATSU, Aron bingung."""
    lapangan_bg(c, t, gawang_x=-1400)
    for bx_, lbl, col, ang in ((1260, "REAL MADRID", hx('#F2C230'), -.08), (1260, "DAIHATSU", MERAH, .08)):
        pass
    c.rectangle(1190, 880, 22, 560); fill(c, hx("#7A5536"))
    for k, (lbl, col, dx) in enumerate((("REAL MADRID", hx('#F7F8FA'), 1), ("DAIHATSU", MERAH, -1))):
        yy = 930 + k * 130
        c.save(); c.translate(1201, yy); c.rotate(.05 * math.sin(t * 2 + k) * dx)
        poly(c, [(0, -48), (dx * 300, -48), (dx * 350, 0), (dx * 300, 48), (0, 48)]); c.set_source(grad(c, 0, -48, 0, 48, [(0, col), (1, tuple(v * .8 for v in col))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        text(c, lbl, dx * 165, 0, 40, NAVY if k == 0 else (1, 1, 1), font="Inter Black")
        c.restore()
    look = (6, -3) if math.sin(t * 2.2) > 0 else (-6, -3)
    street_people(c, t, [aron(x=740, aF=(150, -150), aB=(-10, -14), expr='o', eyes='open', brows='up', look=look, tilt=8 * math.sin(t * 2.2),
                              hold=None)])
    bola(c, 835, YS - 26, 30, 0)
    tanya(c, 740, 860, t, 25.0)

def sc_mimpi(c, t, t0):
    """mimpi di stadion: Aron jersey no. 7, tendang kaki kiri, GOL, selebrasi SIUUU."""
    stadion_bg(c, t)
    if t < 27.9:
        ax = lerp(1500, 1100, ease((t - 27.1) / .8))
        street_people(c, t, [{'who': 'aron', 'x': ax, 'y': YS, 'flip': True, **giring_po(t, flip=True)}])
        bola(c, ax - 95, YS - 26, 32, -t * 9)
    elif t < 28.4:
        street_people(c, t, [{'who': 'aron', 'x': 1100, 'y': YS, 'flip': True, 'aF': (60, 40), 'aB': (-120, -20), 'expr': 'o', 'mouth': .4,
                              'eyes': 'wide', 'brows': 'angry', 'tendang': clamp((t - 27.9) / .2), 'look': (-6, 2)}])
        u = clamp((t - 28.0) / .4)
        jejak_bola(c, [(lerp(1000, 200, clamp(u - k * .05)), YS - 30 - 300 * math.sin(math.pi * clamp(u - k * .05))) for k in range(6, 0, -1)], 30)
        bola(c, lerp(1000, 200, u), YS - 30 - 300 * math.sin(math.pi * u), 32, -u * 12)
    else:
        lompat = -40 * math.sin(clamp((t - 28.4) / .35) * math.pi)
        street_people(c, t, [{'who': 'aron', 'x': 1100, 'y': YS + lompat, 'aF': (55, 30), 'aB': (-55, -30), 'expr': 'o', 'mouth': .85,
                              'eyes': 'squint', 'brows': 'angry'}])
        k = kpop(t, 28.5, .25)
        c.save(); c.translate(1340, 820); c.scale(k, k); c.rotate(.08)
        rrect(c, -170, -60, 340, 120, 34); c.set_source(grad(c, 0, -60, 0, 60, [(0, (1, 1, 1)), (1, hx('#E6EBF2'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke(); text(c, "SIUUU!", 0, 0, 66, MERAH, font="Inter Black")
        c.restore()
        confetti_(c, t, 28.4, 110, 1.2)
    debu_cahaya(c, t, -300, 2400, 0, 1300, 60, col=(1, 1, .9), a=.45)

def sc_bangun(c, t, t0):
    """...malah masuk Daihatsu: kembali ke showroom berseragam."""
    showroom_px(c, t)
    orang_kilap(c, t, [aron(aF=(150, -150), aB=(-10, -14), expr='flat', eyes='half', brows='up', look=(0, 3), tilt=6,
                              hold=None)])
    bola(c, AX + 95, YS - 26, 30, 0)
    k = 1 - clamp((t - 29.45) / .5)
    if k > 0:                                                                    # sisa cahaya mimpi memudar
        c.set_source_rgba(1, 1, 1, .8 * k); c.paint()
    card(c, AX + 20, 760, show(t, 29.7, 31.0), "MALAH MASUK DAIHATSU", MERAH, 44, fg=(1, 1, 1), rot=-.04)

def sc_semangat(c, t, t0):
    """semangat Aron: banyak SPK, bukan cuma banyak gol."""
    showroom_px(c, t)
    n_spk = int(clamp((t - 32.6) / 1.2) * 12)
    def tumpuk(c, h):
        for k in range(min(n_spk, 8)):
            rrect(c, h[0] - 40 + 2 * math.sin(k), h[1] - 30 - k * 10, 86, 60, 4); fs(c, (1, 1, 1), 3)
            text(c, "SPK", h[0] + 2, h[1] - 2 - k * 10, 16, NAVY, font="Inter Black")
    orang_kilap(c, t, [aron(aF=(100, -15) if t < 34.3 else (30, -60), aB=(-10, -14), thumb=t < 34.3, expr='grin', eyes='happy', brows='up',
                              look=(4, -2), hold=tumpuk if t >= 34.3 else None)])
    bola(c, AX + 95, YS - 26, 30, 0)
    if t > 32.5:                                                                 # kertas SPK beterbangan masuk
        rnd = random.Random(4)
        for i in range(14):
            d = (t - 32.5 - i * .08)
            if d < 0 or d > 1.0: continue
            x0 = rnd.uniform(-200, 2300); y0 = rnd.uniform(200, 700)
            xx = lerp(x0, AX + 60, eout(d)); yy = lerp(y0, 1060, eout(d))
            c.save(); c.translate(xx, yy); c.rotate(3 * (1 - d) * math.sin(i))
            rrect(c, -36, -26, 72, 52, 4); fs(c, (1, 1, 1), 3); text(c, "SPK", 0, 0, 18, NAVY, font="Inter Black"); c.restore()
    for j in range(6):
        spark(c, AX + 200 * math.cos(t * 1.5 + j), 900 + 120 * math.sin(t * 2 + j * 2), 20, .7 * clamp((t - 32.6) / .4))
    # papan skor SPK vs GOL
    k = kpop(t, 31.5, .35) if t > 31.5 else 0
    if k > .03:
        c.save(); c.translate(AX + 20, 620); c.scale(k, k)
        rrect(c, -330, -110, 660, 220, 24); c.set_source(grad(c, 0, -110, 0, 110, [(0, hx('#26304A')), (1, hx('#0E1424'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        for i, (lbl, val, col) in enumerate((("SPK", n_spk, hx('#7FFFB0')), ("GOL", 99, hx('#FF8A8A')))):
            xx = -165 + i * 330
            text(c, lbl, xx, -60, 34, (1, 1, 1), font="Inter Black")
            text(c, str(val), xx, 30, 96, col, font="Inter Black")
        c.move_to(0, -90); c.line_to(0, 90); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(4); c.stroke()
        c.restore()
    if t > 34.3: confetti_(c, t, 34.3, 100, 2.2)


SCENES = [
    (0.0, 7.0, sc_kenalan, kam([(0, 900, 1110, 1.8), (2.2, 920, 1120, 1.6), (3.3, 1060, 1000, 1.15), (6.9, 1080, 990, 1.1)])),
    (7.0, 9.8, sc_sales_lain, kam([(7.0, 700, 1130, 1.25), (9.8, 1350, 1130, 1.2)])),
    (9.8, 13.2, sc_cetak_gol, kamf(cam_gol)),
    (13.2, 20.0, sc_jam_kerja, kamf(cam_jam)),
    (20.0, 24.55, sc_harga, kam([(20.0, 1150, 1130, 1.35), (21.8, 1100, 1120, 1.2), (22.6, 1000, 1110, 1.0), (24.55, 1000, 1110, 1.05)])),
    (24.55, 27.1, sc_salah, kam([(24.55, 1050, 1110, 1.02), (27.1, 1000, 1090, 1.18)])),
    (27.1, 29.45, sc_mimpi, kam([(27.1, 1250, 1120, 1.1), (27.9, 1000, 1120, 1.05), (28.4, 1100, 1120, 1.35), (29.45, 1100, 1110, 1.45)])),
    (29.45, 31.1, sc_bangun, kam([(29.45, 920, 1110, 1.5), (31.1, 960, 1110, 1.3)])),
    (31.1, DUR + 1, sc_semangat, kam([(31.1, 1000, 1050, 1.0), (33.0, 960, 1080, 1.12), (DUR, 940, 1090, 1.25)])),
]


# ------------------------------------------------------------ efek & label
def efek_bawah(c, t):
    E.focus_lines(c, t, 0.1, 0.9, cy=H * .45)
    E.focus_lines(c, t, 12.16, 13.0, cy=H * .5)
    E.focus_lines(c, t, 28.45, 29.2, cy=H * .45)
    # lapisan depan (parallax > 1): bokeh lampu
    c.save(); c.translate(-(CAM[0] - 1000) * .6, 0)
    bokeh(c, t, 9, 3 if not (27.1 <= t < 29.45) else 8)
    c.restore()

def efek_atas(c, t):
    if KICK - .1 <= t < GOL_T + .15:                                             # SLOW-MOTION: bilah sinematik + label
        k = clamp((t - (KICK - .1)) / .2) * (1 - clamp((t - GOL_T) / .15))
        c.rectangle(0, 0, W, 150 * k); fill(c, (0, 0, 0)); c.rectangle(0, H - 150 * k, W, 150 * k); fill(c, (0, 0, 0))
        text(c, "SLOW MOTION", W - 200, 75 * k + 10, 34, (1, 1, 1), font="Inter Black", alpha=k * (.6 + .4 * math.sin(t * 8)))
    if 13.2 <= t < 20.0 or 9.8 <= t < 11.0: daun_gugur(c, t)
    if 22.7 <= t < 24.5:                                                         # stiker tawa
        k = kpop(t, 22.75, .25)
        c.save(); c.translate(860, 520); c.scale(k, k); c.rotate(.15 * math.sin(t * 6))
        ell(c, 0, 0, 70, 70); c.set_source(grad(c, 0, -70, 0, 70, [(0, hx('#FFE98A')), (1, hx('#F2B705'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        for sgn in (-1, 1):
            c.move_to(sgn * 34 - 14, -14); c.curve_to(sgn * 34 - 6, -26, sgn * 34 + 6, -26, sgn * 34 + 14, -14); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        c.move_to(-36, 12); c.curve_to(-20, 52, 20, 52, 36, 12); c.close_path(); fs(c, hx('#B23A48'), 5)
        text(c, "HAHA", 0, 104, 36, (1, 1, 1), OUT, 6, font="Inter Black")
        c.restore()
    if 12.16 <= t < 13.2:                                                        # GOL!
        k = kpop(t, 12.2, .3)
        c.save(); c.translate(W / 2, 560); c.scale(k, k); c.rotate(-.06)
        rrect(c, -330, -110, 660, 220, 30); c.set_source(grad(c, 0, -110, 0, 110, [(0, hx('#FFE98A')), (1, hx('#F2B705'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(10); c.stroke(); text(c, "GOOOL!", 0, 0, 120, MERAH, font="Inter Black")
        c.restore()
    if 13.25 <= t < 15.6:                                                        # jam kerja
        k = kpop(t, 13.3, .3)
        c.save(); c.translate(W / 2, 360); c.scale(k, k)
        rrect(c, -260, -70, 520, 140, 30); c.set_source(grad(c, 0, -70, 0, 70, [(0, hx('#304A9C')), (1, hx('#16224F'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        text(c, "JAM KERJA", -40, -14, 44, (1, 1, 1), font="Inter Black"); text(c, "10.00 WIB", -40, 32, 30, hx('#FFE14D'), font="Inter Black")
        ell(c, 190, 0, 52, 52); fs(c, (1, 1, 1), 5)
        c.move_to(190, 0); c.line_to(190, -36); c.move_to(190, 0); c.line_to(190 + 30 * math.cos(t * 4), 30 * math.sin(t * 4))
        c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
        c.restore()
    for ta, tb, lbl, col, xx, icon in ((16.1, 20.0, "TARGET PENJUALAN", hx('#2E86DE'), 250, 'grafik'),
                                        (17.9, 20.0, "LIGA CHAMPIONS", hx('#F2C230'), 830, 'piala')):
        k = show(t, ta, tb) * .82
        if k <= .03: continue
        c.save(); c.translate(xx, 560); c.scale(k, k); c.rotate(-.04 if icon == 'grafik' else .04)
        rrect(c, -230, -150, 460, 300, 26); c.set_source(grad(c, 0, -150, 0, 150, [(0, (1, 1, 1)), (1, hx('#E4E9F0'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        if icon == 'grafik':
            line(c, [(-120, 60), (-50, 10), (10, 30), (110, -60)], 12, hx('#2EAD6B'), outline=False)
        else:
            c.move_to(-60, -80); c.line_to(60, -80); c.curve_to(60, 0, 20, 20, 0, 20); c.curve_to(-20, 20, -60, 0, -60, -80); c.close_path()
            c.set_source(grad(c, -60, 0, 60, 0, [(0, hx('#FFE98A')), (1, hx('#D9A21A'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
            rrect(c, -14, 20, 28, 40, 4); fs(c, hx('#D9A21A'), 4); rrect(c, -44, 58, 88, 22, 6); fs(c, hx('#7A5536'), 4)
        text(c, lbl, 0, 112, 34, col if icon == 'piala' else NAVY, font="Inter Black")
        c.restore()
    if 18.0 < t < 20.0:
        k = kpop(t, 18.05, .25)
        c.save(); c.translate(540, 560); c.scale(k, k); ell(c, 0, 0, 62, 62); fs(c, MERAH, 6); text(c, "ATAU", 0, 0, 34, (1, 1, 1), font="Inter Black"); c.restore()
    if 26.2 <= t < 27.1: E.pill(c, "SALAH MASUK?!", t, 26.25, y=330, col=hx('#FFE14D'))
    if 27.1 <= t < 29.45:                                                        # cahaya mimpi
        g = cairo.RadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, H * .75)
        g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, .7, .8, 1, .35); c.set_source(g); c.paint()
        if t < 27.6: E.pill(c, "MIMPI...", t, 27.15, y=330, col=hx('#B9C8FF'))

def vignette(t): return .3


# ------------------------------------------------------------ suara
def peluit(S, d=.6):
    tt = S.T(d); f = 2900 + 180 * (np.sin(2 * np.pi * 28 * tt) > 0)
    return np.sin(2 * np.pi * f * tt) * np.minimum(1, tt / .02) * np.minimum(1, (d - tt) / .05) * .6

def sorak(S, d):
    n = S.rng.standard_normal(int(d * S.SR))
    env = np.minimum(1, S.T(d) / .3) * np.minimum(1, (d - S.T(d)) / .8)
    return S.lowpass(n, 1600) * env * .9

def suara(S):
    S.musik([
        (0.0, 7.0, S.section(7.4, 110, S.C, S.CB, S.FULL, .9)),                                    # kenalan
        (7.0, 13.2, S.section(6.6, 120, S.F, S.FB, S.FULL, .95)),                                   # sales lain / cari posisi
        (13.2, 20.0, S.section(7.2, 124, S.C, S.CB, S.FULL, 1.0)),                                  # main bola jam kerja
        (20.0, 27.1, S.section(7.5, 104, S.Am, S.AmB, S.FULL, .85, bright=.7)),                     # nanya harga / salah masuk
        (27.1, 29.45, S.section(2.8, 132, S.F, S.FB, S.FULL, 1.1)),                                 # mimpi stadion
        (29.45, S.DUR, S.section(7.5, 112, S.C, S.CB, S.FULL, 1.0)),                                # semangat SPK
    ])
    for c0 in (7.0, 9.8, 13.2, 20.0, 24.55, 27.1, 29.45, 31.1):
        S.put(S.whoosh(.4), c0 - .2, .2)
    S.put(S.thud(), .15, .45); S.put(S.boing(), .2, .2)
    S.put(S.pop(), 2.35, .35); S.put(S.pop(), 3.35, .3); S.put(S.sparkle(), 4.7, .3)
    for ta in (7.6, 8.2, 8.8, 9.3): S.put(S.kaching(), ta, .18)
    S.put(peluit(S, .5), 10.0, .35)
    S.put(S.thud(), 11.86, .5); S.put(S.whoosh(.3), 11.9, .25)                  # tendangan kaki kiri
    S.put(S.thud(), 12.16, .4); S.put(sorak(S, 1.4), 12.1, .45); S.put(S.confetti_pop(), 12.2, .3)
    for k in range(12): S.put(S.thud()[:int(.06 * S.SR)], 13.3 + k * .5, .12)   # sentuhan bola
    S.put(S.ding(1568, .6), 13.3, .2); S.put(S.pop(), 16.1, .3); S.put(S.pop(), 17.9, .3)
    S.put(S.pop(), 20.2, .3)
    for k in range(5): S.put(S.thud()[:int(.06 * S.SR)], 22.0 + k * .45, .12)
    S.put(S.boing(), 25.0, .2)
    S.put(sorak(S, 2.4), 27.1, .5); S.put(S.thud(), 27.95, .45); S.put(S.chime(), 28.45, .4); S.put(S.confetti_pop(), 28.45, .35)
    S.put(S.scratch(), 29.45, .35); S.put(S.pop(), 29.7, .3)
    S.put(S.pop(), 31.5, .35)
    for k in range(10): S.put(S.flip(), 32.5 + k * .1, .2)
    S.put(S.kaching(), 33.5, .3); S.put(S.chime(), 34.3, .35); S.put(S.sparkle(), 34.35, .35); S.put(S.confetti_pop(), 34.3, .3)
    for k in range(10): S.put(S.click()[:int(.07 * S.SR)], 9.9 + k * .13, .1)  # langkah cari posisi
    S.put(S.heartbeat(.9), 11.3, .3); S.put(S.whoosh(.8), 11.32, .25)          # slow-motion
    for k in range(14): S.put(S.click()[:int(.07 * S.SR)], 13.3 + k * .45, .08) # langkah menggiring
    S.put_amb(S.birds(9.8, 6), 9.8, .06); S.put_amb(S.birds(11.3, 8), 13.2, .06); S.put_amb(S.birds(2.6, 2), 24.55, .05)
    S.put_amb(S.lowpass(S.rng.standard_normal(int(7 * S.SR)), 600) * .3, 0.0, .05)       # gumam showroom
    S.put_amb(S.lowpass(S.rng.standard_normal(int(4.6 * S.SR)), 600) * .3, 20.0, .05)
    S.put_amb(S.lowpass(S.rng.standard_normal(int(5.4 * S.SR)), 600) * .3, 31.1, .05)
    S.put_amb(sorak(S, 2.4) * .5, 27.1, .25)
    S.put(S.boing(), 22.75, .18)
    S.diam(27.1, 27.4)
