"""VIDEO LEPAS ep903: DAIHATSU AYLA - HEMAT, BUKAN GENGSI (63,6 dtk narasi + kartu penutup TIM HEMAT / TIM GENGSI).
Tokoh: Mama Nadia (CH['mama'], ibu muda sosialita gaya simpel), anaknya, "Om Gengsi" (CH['bos'], mobil hitam besar), Dio (sales).
Latar 3D Blender gaya Pak Rahmat (kamera samping + parallax): tes3d/dunia_ayla.py -> plate3d/ay_*.png (dunia diperbesar 2x:
1 m nyata = 200 px di bidang tokoh Y 1430). Ayla 2,5D berdimensi asli: aset_ayla.ayla25."""
import math, random
from aset_efek import *
import aset_dio as _D
from aset_ayla2 import ayla
import gaya

N = 903
VDUR = gaya.durasi_suara()
DUR = round(VDUR + 2.8, 2)
WATERMARK = None
FOLLOW = False                      # tanpa tombol FOLLOW UNTUK EP berikut (video lepas)
BERSAMBUNG = None
TRANSISI = 0.3
TEKS_PRO = True
FILM = True
lib.LENTUR = True; lib.VOLUME = True; lib.NATURAL = True
lib.GOYANG_KEPALA = False; lib.GOYANG_BADAN = False
HOOK = ("MOBIL MEWAH, BENSIN MIKIR?!", 2.2)
PUNCH = (0.12, 51.3)
CTA = dict(baris1="KAMU TIM MANA?", baris2="HEMAT ATAU GENGSI?",
           pilihan=[("TIM HEMAT", '#2EAD6B'), ("TIM GENGSI", '#D7141A')])
SUASANA = [(56.0, 99, 'warm')]
MOTION_BLUR = [(36.0, 37.6, 3)]
KATA_WARNA = {'AYLA': ('#FF5A4E', '#D7141A'), 'BBM': ('#FFB36B', '#E0661B'), 'MAHAL': ('#FF8A8A', '#C8102E'), 'GENGSI': ('#FF8A8A', '#C8102E'),
              'HEMAT': ('#7CFF7A', '#22B14C'), 'TABUNGAN': ('#7CFF7A', '#22B14C'), 'IRIT': ('#7CFF7A', '#22B14C'), 'BAHAGIA': ('#FFE98A', '#F2B705'),
              'KEBUTUHAN': ('#8FD3FF', '#2E86DE'), 'TERJANGKAU': ('#7CFF7A', '#22B14C'), 'KOMPAK': ('#8FD3FF', '#2E86DE')}
KATA_IKON = {'BENSIN': 'api', 'AYLA': 'bintang', 'TABUNGAN': 'koin', 'GAJI': 'koin', 'BAHAGIA': 'hati', 'KELUARGA': 'hati'}

CH['anak_sd'] = dict(skin=hx('#E3AE85'), shirt=hx('#FFFFFF'), pants=hx('#D7141A'), hair='spiky', kind='man', collar=True, buttons=True,
                     foot='shoe', badge=hx('#D7141A'))
MERAH = hx('#D7141A'); HIJAU = hx('#22B14C'); NAVY = hx('#1F2F6B'); EMAS = hx('#F2B705')
MAMA_S = .72; ANAK_S = .5; AY_S = .816                       # skala tokoh/Ayla di bidang tokoh (dunia 2x)

def show(t, t0, t1, d=.3): return pop(t, t0, d) * (1 - ease((t - t1) / d))
def kpop(t, t0, d=.3): return max(pop(t, t0, d), .02) if t >= t0 else 0
def dalam(dr):
    """kedalaman nyata dr meter di belakang bidang tokoh -> (Y lantai, faktor skala)."""
    f = 20.0 / (20.0 + 2.0 * dr); return 1090 + 340 * f, f

def mama(**kw):
    d = dict(who='mama', x=1000, y=YS, s=MAMA_S, expr='smile', eyes='open', look=(0, 0)); d.update(kw); return d


# ------------------------------------------------------------ latar & pemain (tokoh + Ayla, tetap tajam saat latar diblur)
def awan(c, t):
    def f(c):
        for k in range(6):
            cx_ = (k * 700 + t * 18) % 5200 - 1600; cy_ = 40 + (k * 97 % 240)
            for dx, dy, r in [(0, 0, 70), (75, -30, 85), (160, 0, 66), (80, 25, 70)]:
                g = cairo.RadialGradient(cx_ + dx, cy_ + dy - r * .3, 5, cx_ + dx, cy_ + dy, r)
                g.add_color_stop_rgba(0, 1, 1, 1, .9); g.add_color_stop_rgba(1, .86, .91, .97, .8)
                ell(c, cx_ + dx, cy_ + dy, r, r * .8); c.set_source(g); c.fill()
        for k in range(4):
            bx = (t * 80 + k * 300) % 3600 - 800; by = 200 + 40 * k + 14 * math.sin(t * 2 + k); fl = math.sin(t * 12 + k) * 12
            c.move_to(bx - 22, by - fl); c.curve_to(bx - 11, by - 9, bx - 4, by - 4, bx, by); c.curve_to(bx + 4, by - 4, bx + 11, by - 9, bx + 22, by - fl)
            c.set_source_rgb(*hx('#2B2D33')); c.set_line_width(5); c.stroke()
    lapisan(c, .12, f)

def latar(c, t, nama, cahaya='siang'):
    atur_cahaya(cahaya)
    if _D.MODE[0] == 'fg': return
    plate3d(c, nama, 1380, .85)
    if not nama.startswith('showroom'): awan(c, t)

def AY(x, y=YS, s=AY_S, az=-84, el=4, roda=0.0, sopir=None, warna='merah', besar=1.0, z=0):
    return dict(ayla=True, x=x, y=y, s=s, az=az, el=el, roda=roda, sopir=sopir, warna=warna, besar=besar, z=z)

def pemain(c, t, items):
    """tokoh & mobil diurut z (lalu Y). Fase latar (blur) hanya bayangan tokoh; mobil & tokoh digambar tajam."""
    L = CAHAYA[0]; orang = [p for p in items if 'who' in p]
    if _D.MODE[0] != 'fg':
        for p in orang:
            if L: bayangan_panjang(c, t, p, L['bayang'] * .8, L['miring'], L['pipih'])
    if _D.MODE[0] == 'bg': raise StopBG
    for it in sorted(items, key=lambda p: (p.get('z', 0), p['y'])):
        if it.get('ayla'):
            c.save(); c.translate(it['x'], it['y']); c.scale(it['besar'], it['besar'])
            az = it['az']
            ayla(c, 0, 0, s=it['s'], tampak='samping' if abs(az) >= 75 else 'serong', arah=1 if az < 0 else -1,
                 roda=it['roda'], sopir=it['sopir'], t=t, warna=it['warna'])
            c.restore()
        else:
            tokoh_terang(c, t, it)

def roda(x, s): return x / (.30 * 245 * s)

# ------------------------------------------------------------ properti
def kartu_ikon(c, x, y, k, jenis, lbl, col, sub=None, rot=-.04, t=0.0):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(rot)
    rrect(c, -170, -170, 340, 340, 34); c.set_source(grad(c, 0, -170, 0, 170, [(0, (1, 1, 1)), (1, hx('#E6EBF2'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
    ikon(c, 0, -30, jenis, t)
    text(c, lbl, 0, 112, 36 if len(lbl) < 12 else 28, col, font="Inter Black")
    if sub: text(c, sub, 0, 146, 24, hx('#5A6270'), font="Inter Black")
    c.restore()

def ikon(c, x, y, jenis, t=0.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if jenis == 'bensin':                                                 # pompa bensin + panah naik
        rrect(c, -70, -80, 100, 160, 14); c.set_source(grad(c, 0, -80, 0, 80, [(0, hx('#FF5A4E')), (1, hx('#B30F18'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        rrect(c, -52, -62, 64, 44, 8); fs(c, (1, 1, 1), 4)
        c.move_to(30, -40); c.curve_to(70, -40, 70, 20, 52, 40); c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        line(c, [(80, 60), (80, -60)], 16, HIJAU if False else MERAH); poly(c, [(56, -50), (80, -86), (104, -50)]); fs(c, MERAH, 5)
    elif jenis == 'belanja':
        poly(c, [(-80, -30), (80, -30), (66, 80), (-66, 80)]); c.set_source(grad(c, 0, -30, 0, 80, [(0, hx('#FFE14D')), (1, hx('#F2A81B'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        c.arc(0, -30, 44, math.pi, 2 * math.pi); c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        for k, col in enumerate(('#2EAD6B', '#E5473B', '#2E86DE')): rrect(c, -60 + k * 42, -76 + (k % 2) * 10, 34, 50, 6); fs(c, hx(col), 4)
    elif jenis == 'gaji':
        rrect(c, -90, -55, 180, 110, 10); c.set_source(grad(c, 0, -55, 0, 55, [(0, hx('#FFFFFF')), (1, hx('#DCE3EC'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        poly(c, [(-90, -55), (0, 10), (90, -55)]); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
        text(c, "GAJI", 0, 30, 30, NAVY, font="Inter Black")
        line(c, [(-80, -80), (80, -80)], 10, hx('#7A8494'))                 # datar (tidak naik)
    elif jenis == 'celengan':
        ell(c, 0, 10, 90, 66); c.set_source(grad(c, 0, -56, 0, 76, [(0, hx('#FFB3C7')), (1, hx('#E86A92'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        ell(c, 80, 10, 22, 18); fs(c, hx('#F58DAE'), 5); ell(c, 74, 8, 4, 4); fill(c, OUT); ell(c, 86, 8, 4, 4); fill(c, OUT)
        ell(c, 30, -20, 7, 7); fill(c, OUT); poly(c, [(-30, -52), (-10, -80), (0, -50)]); fs(c, hx('#F58DAE'), 5)
        rrect(c, -30, -50, 44, 10, 4); fill(c, hx('#8E3A55'))
        for dx in (-50, 40): rrect(c, dx, 60, 22, 30, 6); fs(c, hx('#E86A92'), 5)
        yy = -90 - 30 * ((t * 1.3) % 1)
        ell(c, -8, yy, 24, 24); c.set_source(grad(c, 0, yy - 24, 0, yy + 24, [(0, hx('#FFE98A')), (1, EMAS)])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    elif jenis == 'toga':
        poly(c, [(-100, -30), (0, -75), (100, -30), (0, 15)]); fs(c, hx('#1F2433'), 6)
        poly(c, [(-56, -10), (56, -10), (56, 40), (0, 62), (-56, 40)]); fs(c, hx('#2C3348'), 6)
        line(c, [(80, -36), (80, 40)], 6, EMAS, outline=False); ell(c, 80, 44, 10, 10); fill(c, EMAS)
        rrect(c, -70, 70, 140, 30, 6); fs(c, hx('#2E86DE'), 5)
    elif jenis == 'keluarga':
        poly(c, [(-100, 0), (0, -80), (100, 0)]); fs(c, MERAH, 6); rrect(c, -78, 0, 156, 90, 6); fs(c, hx('#FFF1D6'), 6)
        c.move_to(0, 70); c.curve_to(-50, 30, -30, -10, 0, 20); c.curve_to(30, -10, 50, 30, 0, 70); fs(c, hx('#FF5A7A'), 5)
    elif jenis == 'mesin':
        rrect(c, -90, -60, 180, 120, 18); c.set_source(grad(c, 0, -60, 0, 60, [(0, hx('#C9CFD8')), (1, hx('#7E8794'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(6); c.stroke()
        for k in range(3): rrect(c, -60 + k * 44, -86, 32, 30, 6); fs(c, hx('#9AA3AF'), 5)
        text(c, "1.0", 0, 6, 64, NAVY, font="Inter Black")
    elif jenis == 'irit':                                                 # jarum bensin tetap penuh + daun
        c.arc(0, 30, 92, math.pi, 2 * math.pi); c.set_source_rgb(*OUT); c.set_line_width(14); c.stroke()
        c.arc(0, 30, 92, math.pi * 1.6, 2 * math.pi); c.set_source_rgb(*HIJAU); c.set_line_width(10); c.stroke()
        a = math.pi * (1.86 + .04 * math.sin(t * 3))
        line(c, [(0, 30), (80 * math.cos(a), 30 + 80 * math.sin(a))], 10, MERAH)
        ell(c, 0, 30, 14, 14); fill(c, OUT); text(c, "E", -80, 54, 26, OUT); text(c, "F", 80, 54, 26, OUT)
        c.move_to(-30, -70); c.curve_to(-10, -120, 50, -110, 50, -110); c.curve_to(40, -60, 0, -50, -30, -70); fs(c, HIJAU, 5)
    elif jenis == 'kunci':
        c.save(); c.rotate(-.7); rrect(c, -18, -20, 36, 130, 12); fs(c, hx('#B9C0CA'), 6)
        c.arc(0, -50, 46, 0, 2 * math.pi); fs(c, hx('#B9C0CA'), 6); rrect(c, -16, -100, 32, 50, 4); fill(c, (1, 1, 1)); c.restore()
        ell(c, 60, 50, 36, 36); c.set_source(grad(c, 0, 14, 0, 86, [(0, hx('#FFE98A')), (1, EMAS)])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(5); c.stroke()
        text(c, "Rp", 60, 52, 26, hx('#8A5A00'), font="Inter Black")
    c.restore()

def kalkulator(c, h, t=0.0):
    x, y = h[0], h[1] - 40
    c.save(); c.translate(x, y); c.rotate(-.12)
    rrect(c, -34, -48, 68, 96, 10); c.set_source(grad(c, 0, -48, 0, 48, [(0, hx('#4A5260')), (1, hx('#262B33'))])); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    rrect(c, -26, -40, 52, 22, 4); fill(c, hx('#B9E3A8'))
    for i in range(3):
        for j in range(3): rrect(c, -24 + i * 18, -10 + j * 18, 13, 13, 3); fill(c, hx('#E9EDF2') if (i + j + int(t * 6)) % 5 else hx('#FFB36B'))
    c.restore()

def tas_belanja(c, h):
    x, y = h[0], h[1]
    poly(c, [(x - 40, y + 6), (x + 40, y + 6), (x + 34, y + 96), (x - 34, y + 96)]); c.set_source(grad(c, 0, y, 0, y + 96, [(0, hx('#FFFFFF')), (1, hx('#E6E1D6'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    c.move_to(x - 16, y + 8); c.curve_to(x - 16, y - 16, x + 16, y - 16, x + 16, y + 8); c.set_source_rgb(*OUT); c.set_line_width(4); c.stroke()
    for k, col in enumerate(('#2EAD6B', '#F2C230', '#E5473B')): rrect(c, x - 30 + k * 20, y - 14 + (k % 2) * 6, 16, 24, 4); fs(c, hx(col), 3)

def tas_kecil(c, h):
    x, y = h[0], h[1]
    rrect(c, x - 16, y + 4, 32, 36, 5); fs(c, hx('#FFFFFF'), 3); text(c, "1", x, y + 22, 18, MERAH, font="Inter Black")

def stempel(c, x, y, k, kata, col, centang):
    if k <= .03: return
    c.save(); c.translate(x, y); c.scale(k * (1 + .5 * (1 - min(1, k))), k); c.rotate(-.1 if centang else .1)
    rrect(c, -230, -70, 460, 140, 20); c.set_source_rgba(1, 1, 1, .92); c.fill_preserve(); c.set_source_rgb(*col); c.set_line_width(12); c.stroke()
    text(c, kata, 30, 2, 64, col, font="Inter Black")
    ell(c, -170, 0, 42, 42); fill(c, col)
    if centang: line(c, [(-192, 0), (-176, 18), (-148, -20)], 10, (1, 1, 1), outline=False)
    else:
        line(c, [(-188, -18), (-152, 18)], 10, (1, 1, 1), outline=False); line(c, [(-152, -18), (-188, 18)], 10, (1, 1, 1), outline=False)
    c.restore()

def layar_pompa(c, x, y, k, t, t0):
    """angka layar pompa berputar naik (Rp)."""
    if k <= .03: return
    v = int(min(1, max(0, (t - t0) / 2.2)) ** .7 * 487500 / 500) * 500
    c.save(); c.translate(x, y); c.scale(k, k)
    rrect(c, -250, -110, 500, 220, 24); c.set_source(grad(c, 0, -110, 0, 110, [(0, hx('#2A3140')), (1, hx('#10141C'))])); c.fill_preserve()
    c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
    text(c, "TOTAL BAYAR", 0, -66, 30, hx('#9AA6B8'), font="Inter Black")
    text(c, "Rp " + f"{v:,}".replace(',', '.'), 0, 14, 82, hx('#FF5A4E') if v > 300000 else hx('#7CFF7A'), font="Inter Black")
    text(c, "BBM 45 L", 0, 78, 26, hx('#9AA6B8'), font="Inter Black")
    c.restore()


# ------------------------------------------------------------ adegan
def sc_spbu(c, t, t0):
    """HOOK: Om Gengsi dengan mobil hitam besar di SPBU, gaya; layar pompa naik terus -> keringat, mikir dua kali."""
    latar(c, t, 'ay_spbu')
    kaget = t > 3.6
    om = dict(who='bos', x=640, y=YS, s=MAMA_S * 1.02, flip=False, look=(5, 0) if not kaget else (-6, -4),
              aF=(60, -40) if not kaget else (150, -150), aB=(-10, -14) if not kaget else (40, -60),
              expr='grin' if not kaget else 'o', eyes='open' if not kaget else 'wide', brows='smug' if not kaget else 'up', tq=.55)
    pemain(c, t, [AY(1130, warna='hitam', besar=1.28, az=84, el=5), om])
    if _D.MODE[0] == 'fg' or _D.MODE[0] == 'full':
        if kaget:
            sweat(c, 720, 900, .9); sweat(c, 580, 940, .7)
            tanya(c, 640, 760, t, 4.6)
        layar_pompa(c, 760, 640, show(t, 3.25, 6.9), t, 3.3)
        if 4.9 < t < 6.9:
            k = pop(t, 4.95, .3); bubble(c, 1000, 560, 300, 210, k, (720, 800))
            if k > .1: text(c, "MIKIR 2x", 1000, 560, 52 * k, MERAH, font="Inter Black")

def sc_rumah_atur(c, t, t0):
    """Mama Nadia di depan rumah: kondisi ekonomi -> harus pinter atur pengeluaran (kalkulator)."""
    latar(c, t, 'ay_rumah')
    pintar = t > 9.6
    pemain(c, t, [mama(x=1080, hold=(lambda c, h: kalkulator(c, h, t)) if not pintar else None,
                       aF=(70, -40) if not pintar else (150, -160), aB=(-10, -14), jari='tunjuk' if pintar else None,
                       expr='smile' if pintar else 'frown', brows='normal' if pintar else 'up', look=(-3, 2) if not pintar else (4, -2), tq=.5)])
    if t > 7.4 and t < 9.6:
        for j, s in enumerate(("Rp", "%", "-")):
            ph = (t * .9 + j * .33) % 1
            text(c, s, 1220 + 60 * j, 960 - 160 * ph, 44, hx('#2E86DE'), alpha=1 - ph, font="Inter Black")
    if pintar: spark(c, 1180, 760, 26, show(t, 9.7, 11.8))

def sc_beban(c, t, t0):
    """BBM mahal, kebutuhan rumah tangga, gaji belum naik: kartu ikon muncul satu-satu di sekitar Mama yang cemas."""
    latar(c, t, 'ay_rumah')
    cemas = t > 13.9
    pemain(c, t, [mama(x=1000, y=YS, aF=(100, -100) if not cemas else (160, -175), aB=(-10, -14) if not cemas else (160, -175),
                       expr='o' if t < 15.8 else 'frown', eyes='wide' if t > 16.9 else 'open', brows='up', look=(0, -3), tq=.3)])
    if _D.MODE[0] != 'bg':
        kartu_ikon(c, 780, 700, show(t, 12.4, 18.0) * .7, 'bensin', "BBM MAHAL", MERAH, rot=-.08, t=t)
        kartu_ikon(c, 1220, 660, show(t, 13.95, 18.0) * .7, 'belanja', "RUMAH TANGGA", hx('#E0661B'), sub="makin banyak", rot=.06, t=t)
        kartu_ikon(c, 1000, 470, show(t, 15.8, 18.0) * .72, 'gaji', "GAJI?", NAVY, sub="belum tentu naik", rot=-.02, t=t)
        if t > 16.9: sweat(c, 1080, 880, .9)

def sc_tekad(c, t, t0):
    """tapi hidup harus tetap berjalan: Mama mengepal semangat, menoleh ke jalan."""
    latar(c, t, 'ay_rumah')
    pemain(c, t, [mama(x=1000, aF=(150, -150), aB=(-10, -14), expr='grin', eyes='open', brows='smug', look=(5, -2), tq=.55, thumb=False)])
    if _D.MODE[0] != 'bg': spark(c, 1100, 700, 30, show(t, 18.6, 20.3))

def sc_kerja(c, t, t0):
    """berangkat kerja: Ayla melaju di jalan perumahan (Mama menyetir)."""
    latar(c, t, 'ay_jalan')
    x = lerp(-200, 2100, (t - 20.0) / 1.6)
    pemain(c, t, [AY(x, roda=roda(x, AY_S), sopir={'who': 'mama', 'expr': 'grin', 'eyes': 'open', 'tq': .6, 'look': (5, 0)})])
    if _D.MODE[0] != 'bg': garis_laju(c, t, x - 420, YS - 200, -1, 4)

def sc_sekolah(c, t, t0):
    """antar anak sekolah: Ayla berhenti di depan gerbang, anak turun melambai."""
    latar(c, t, 'ay_sekolah')
    yr, fr = dalam(-3.25)
    xa = lerp(-300, 760, eout((t - 21.2) / .6))
    u = clamp((t - 21.65) / .6); ya = yr + 12; sa = ANAK_S * fr
    anak = dict(who='anak_sd', x=lerp(1060, 1360, u), y=ya, s=sa, z=2, flip=u > .9, aF=(150, -150) if u > .6 else (60, 20), aB=(-10, -14),
                expr='grin', eyes='happy', step=1 if 0 < u < 1 else 0, tq=.5,
                hold=lambda c, h: None)
    pemain(c, t, ([anak] if t > 21.6 else []) + [AY(xa, yr, AY_S * fr, roda=roda(xa, AY_S * fr), sopir={'who': 'mama', 'expr': 'smile', 'tq': .6}, z=1)])

def sc_belanja(c, t, t0):
    """belanja: Mama keluar toko membawa tas belanja, Ayla terparkir."""
    latar(c, t, 'ay_toko')
    yp, fp = dalam(.7)
    x = lerp(1250, 1120, ease((t - 22.4) / .9))
    pemain(c, t, [AY(640, yp, AY_S * fp, az=62, el=6), mama(x=x, hold=tas_belanja, aF=(40, 30), aB=(-10, -14), expr='grin', eyes='happy',
                                                              step=1, flip=True, tq=.5)])

def sc_jalan2(c, t, t0):
    """jalan-jalan bersama keluarga di taman: Mama + anak riang, Ayla terparkir."""
    latar(c, t, 'ay_taman')
    yp, fp = dalam(.5)
    lo = -loncat(t, 23.6, .45, 50)[0]
    pemain(c, t, [AY(420, yp, AY_S * fp, az=55, el=6), mama(x=1040, aF=(150, -60), aB=(-10, -14), expr='grin', eyes='happy', tq=.5),
                  dict(who='anak', x=1290, y=YS - lo, s=ANAK_S, aF=(160, -170), aB=(160, -170), expr='grin', eyes='happy', tq=.5, flip=True)])
    if _D.MODE[0] != 'bg':
        confetti_(c, t, 23.5, 40, 1.4)

def sc_showroom(c, t, t0):
    """Itulah kenapa Daihatsu Ayla: Ayla merah di showroom (lampu sorot), Mama & Dio."""
    showroom_3d(c, t, efek=True, nama='showroom_dio')
    if _D.MODE[0] != 'fg':
        lampu_sorot(c, 1230, 140, YS - 20, 560, .22)
        cahaya_belakang(c, 1230, 1160, 640, .5 * clamp((t - 25.2) / .5))
    pemain(c, t, [AY(1240, YS - 40, 1.0, az=-58, el=7, z=0),
                  dict(who='mama', x=820, y=YS + 30, s=1.0, aF=(100, -15), aB=(-10, -14), expr='grin', eyes='open' if t < 27.2 else 'happy',
                       brows='up', look=(5, -2), tq=.55, z=1),
                  dict(who='dio', x=1660, y=YS + 30, s=1.0, flip=True, aF=(30, -60) if t < 26.4 else (120, -40), aB=(-10, -14),
                       expr='smile', eyes='open', look=(-5, 0), tq=.55, z=1)])
    if _D.MODE[0] != 'bg':
        k = kpop(t, 25.55, .35) * (1 - ease((t - 29.0) / .3))
        if k > .03:
            c.save(); c.translate(1230, 560); c.scale(k, k); c.rotate(-.03)
            rrect(c, -420, -95, 840, 190, 36); c.set_source(grad(c, 0, -95, 0, 95, [(0, hx('#FF5A4E')), (1, hx('#B30F18'))])); c.fill_preserve()
            c.set_source_rgb(*OUT); c.set_line_width(10); c.stroke()
            text(c, "DAIHATSU AYLA", 0, -12, 92, (1, 1, 1), font="Inter Black"); text(c, "LAYAK DIPERTIMBANGKAN", 0, 60, 34, hx('#FFE14D'), font="Inter Black")
            c.restore()
        for j in range(5): spark(c, 1230 + 520 * math.cos(t * 1.2 + j * 1.3), 1000 + 200 * math.sin(t * 1.7 + j), 22, .7 * clamp((t - 25.4) / .4))

def sc_fitur(c, t, t0):
    """mesin 1000 cc irit BBM + bodi kompak (ukuran asli 3,66 m)."""
    showroom_3d(c, t, nama='showroom_dio')
    pemain(c, t, [AY(1000, YS, 1.12, az=-90 if t > 33.3 else -70, el=5)])
    if _D.MODE[0] == 'bg': return
    kartu_ikon(c, 560, 560, show(t, 29.6, 33.3) * .85, 'mesin', "MESIN 1000 cc", NAVY, rot=-.06, t=t)
    kartu_ikon(c, 1440, 560, show(t, 31.0, 33.3) * .85, 'irit', "IRIT BBM", HIJAU, sub="efisien", rot=.06, t=t)
    k = show(t, 33.4, 34.9)
    if k > .03:                                                                   # panah dimensi (panjang asli 3,66 m)
        L_ = 3.66 * 245 * 1.12; x0 = 1000 - L_ / 2 * k; x1 = 1000 + L_ / 2 * k; yy = YS + 70
        line(c, [(x0, yy), (x1, yy)], 8, hx('#2E86DE'))
        for xx, sg in ((x0, 1), (x1, -1)): poly(c, [(xx, yy), (xx + sg * 34, yy - 20), (xx + sg * 34, yy + 20)]); fs(c, hx('#2E86DE'), 4)
        card(c, 1000, yy + 70, k, "KOMPAK 3,66 m", hx('#2E86DE'), 48, rot=0)

def sc_lincah(c, t, t0):
    """lincah ke mana-mana: Ayla meliuk melaju; lalu kartu perawatan terjangkau."""
    latar(c, t, 'ay_jalan')
    x = lerp(-300, 1900, ease((t - 34.8) / 2.6)) if t < 37.4 else 1900
    if t >= 37.2: x = lerp(2300, 1050, eout((t - 37.2) / .8))
    az = -84 if t < 37.2 else 84
    pemain(c, t, [AY(x, roda=roda(x, AY_S), az=az, sopir={'who': 'mama', 'expr': 'grin', 'eyes': 'happy', 'tq': .6} if az < 0 else None)])
    if _D.MODE[0] == 'bg': return
    if 35.0 < t < 37.4: garis_laju(c, t, x - 420, YS - 200, -1, 5)
    kartu_ikon(c, 1000, 640, show(t, 37.3, 39.2) * .85, 'kunci', "PERAWATAN", HIJAU, sub="relatif terjangkau", t=t)

def sc_besar(c, t, t0):
    """buat apa mobil besar: Om Gengsi keluar mobil hitam besar cuma beli satu barang kecil; Mama geleng."""
    latar(c, t, 'ay_toko')
    yp, fp = dalam(.7)
    om = dict(who='bos', x=lerp(1300, 1180, ease((t - 40.0) / 1.0)), y=YS, s=MAMA_S * 1.02, hold=tas_kecil, aF=(40, 30), aB=(-10, -14),
              expr='smile', brows='smug', step=1 if t < 41 else 0, flip=True, tq=.5)
    pemain(c, t, [AY(640, yp, AY_S * fp, warna='hitam', besar=1.3, az=62, el=6), om,
                  mama(x=1640, flip=True, aF=(30, -10), aB=(-10, -14), expr='frown' if t > 41.5 else 'smile', brows='up', look=(-6, 0), tq=.5)])
    if _D.MODE[0] == 'bg': return
    k = show(t, 41.2, 43.8)
    if k > .03:
        bubble(c, 1640, 760, 300, 220, k, (1640, 1000))
        c.save(); c.translate(1640, 760); c.scale(k * .55, k * .55); ikon(c, 0, 0, 'belanja', t); c.restore()
        text(c, "cuma ini?", 1640, 890, 34 * k, NAVY, font="Inter Black")
    if t > 42.6: tanya(c, 1180, 860, t, 42.7, .8)

def sc_hemat(c, t, t0):
    """hemat pengeluaran: Mama memasukkan koin ke celengan; tabungan, pendidikan anak, kebutuhan keluarga."""
    latar(c, t, 'ay_rumah')
    yp, fp = dalam(.6)
    pemain(c, t, [AY(900, yp, AY_S * fp, az=-28, el=5),
                  mama(x=1250, aF=(90, -30), aB=(-10, -14), expr='grin', eyes='happy' if t > 46 else 'open', look=(-3, 2), tq=.5),
                  dict(who='anak_sd', x=1440, y=YS, s=ANAK_S, flip=True, aF=(150, -150), aB=(-10, -14), expr='grin', eyes='happy', tq=.5)])
    if _D.MODE[0] == 'bg': return
    k = show(t, 44.2, 50.9)
    if k > .03:
        c.save(); c.translate(1250, 860); c.scale(k * .7, k * .9); ikon(c, 0, 0, 'celengan', t); c.restore()
        coin_pop(c, 1250, 800, t, 45.2); coin_pop(c, 1250, 800, t, 46.6)
    kartu_ikon(c, 880, 560, show(t, 47.1, 50.9) * .55, 'celengan', "TABUNGAN", HIJAU, rot=-.06, t=t)
    kartu_ikon(c, 1140, 480, show(t, 48.6, 50.9) * .55, 'toga', "PENDIDIKAN ANAK", NAVY, rot=0, t=t)
    kartu_ikon(c, 1400, 560, show(t, 49.8, 50.9) * .55, 'keluarga', "KELUARGA", MERAH, rot=.06, t=t)

def sc_pintar(c, t, t0):
    """orang pintar: beli berdasarkan kebutuhan (centang), bukan gengsi (silang)."""
    latar(c, t, 'ay_rumah')
    pemain(c, t, [mama(x=1000, aF=(150, -160), aB=(-10, -14), jari='tunjuk', expr='grin', brows='smug', look=(3, -2), tq=.45)])
    if _D.MODE[0] == 'bg': return
    stempel(c, 1000, 560, .72 * kpop(t, 53.6, .25) * (1 - ease((t - 56.2) / .3)), "KEBUTUHAN", HIJAU, True)
    stempel(c, 1000, 740, .72 * kpop(t, 55.05, .25) * (1 - ease((t - 56.2) / .3)), "GENGSI", MERAH, False)

def sc_bahagia(c, t, t0):
    """keluarga bahagia: Ayla melaju sore hari, lalu tagline."""
    latar(c, t, 'ay_jalan_sore', 'sore')
    x = lerp(-250, 1000, eout((t - 56.2) / 3.0))
    pemain(c, t, [AY(x, roda=roda(x, AY_S), sopir={'who': 'mama', 'expr': 'grin', 'eyes': 'happy', 'tq': .6})])
    if _D.MODE[0] == 'bg': return
    for j in range(3):
        yy = 900 - ((t * 60 + j * 70) % 200); hati_(c, x + 180 + j * 50, yy, .5 * clamp((t - 57) / .5))
    k = kpop(t, 59.5, .35)
    if k > .03:
        c.save(); c.translate(1000, 560); c.scale(k, k)
        rrect(c, -440, -120, 880, 240, 36); c.set_source(grad(c, 0, -120, 0, 120, [(0, (1, 1, 1)), (1, hx('#F1E6DA'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(10); c.stroke()
        text(c, "DAIHATSU AYLA", 0, -50, 84, MERAH, font="Inter Black")
        text(c, "ke mana-mana nyaman", 0, 22, 40, NAVY, alpha=clamp((t - 60.7) / .3), font="Inter Black")
        text(c, "pengeluaran lebih terkendali", 0, 74, 40, HIJAU, alpha=clamp((t - 62.1) / .3), font="Inter Black")
        c.restore()

SCENES = [
    (0.0, 7.0, sc_spbu, kam([(0, 760, 1150, 1.45), (2.2, 860, 1120, 1.25), (3.2, 880, 1060, 1.1), (7.0, 880, 1060, 1.15)])),
    (7.0, 12.1, sc_rumah_atur, kam([(7.0, 1060, 1180, 1.6), (9.6, 1080, 1190, 1.75), (12.1, 1080, 1200, 1.85)])),
    (12.1, 18.1, sc_beban, kam([(12.1, 1000, 1020, 1.3), (18.1, 1000, 1040, 1.38)])),
    (18.1, 20.0, sc_tekad, kam([(18.1, 1000, 1200, 1.85), (20.0, 1000, 1190, 1.95)])),
    (20.0, 21.2, sc_kerja, kam([(20.0, 900, 1150, 1.0), (21.2, 1000, 1150, 1.0)])),
    (21.2, 22.4, sc_sekolah, kam([(21.2, 1050, 1170, .95), (22.4, 1120, 1170, .98)])),
    (22.4, 23.3, sc_belanja, kam([(22.4, 950, 1130, 1.0), (23.3, 980, 1130, 1.05)])),
    (23.3, 25.0, sc_jalan2, kam([(23.3, 900, 1120, .95), (25.0, 950, 1120, 1.0)])),
    (25.0, 29.4, sc_showroom, kam([(25.0, 1240, 1080, 1.4), (25.6, 1240, 1080, 1.05), (29.4, 1240, 1080, 1.0)])),
    (29.4, 34.8, sc_fitur, kam([(29.4, 1000, 1000, .95), (34.8, 1000, 1080, 1.0)])),
    (34.8, 39.3, sc_lincah, kam([(34.8, 1000, 1150, 1.0), (39.3, 1050, 1100, 1.0)])),
    (39.3, 44.0, sc_besar, kam([(39.3, 900, 1130, 1.0), (41.0, 1100, 1120, 1.05), (44.0, 1300, 1110, 1.1)])),
    (44.0, 51.1, sc_hemat, kam([(44.0, 1140, 1060, 1.22), (51.1, 1120, 1060, 1.28)])),
    (51.1, 56.1, sc_pintar, kam([(51.1, 1000, 1200, 1.85), (53.4, 1000, 1060, 1.4), (56.1, 1000, 1060, 1.38)])),
    (56.1, DUR + 1, sc_bahagia, kam([(56.1, 700, 1150, 1.0), (59.4, 1000, 1120, 1.0), (DUR, 1000, 1110, 1.05)])),
]

def akting(who, t, po):
    po.setdefault('tq', .55)

def efek_bawah(c, t):
    E.focus_lines(c, t, 0.1, 0.9, cy=H * .45)
    E.focus_lines(c, t, 51.2, 51.9, cy=H * .45)

def efek_atas(c, t):
    for t0_, kata, x_, y_, col, rot in ((3.6, "HAH?!", 300, 720, hx('#FF8A8A'), -.1), (25.1, "TARAA!", 300, 640, hx('#FFE14D'), -.08),
                                        (35.0, "WUSS!", 780, 980, hx('#7FD0FF'), .1), (45.2, "TING!", 820, 760, hx('#FFE14D'), .1)):
        teks_komik(c, t, t0_, kata, x_, y_, col, 96, rot)

def vignette(t): return .3


# ------------------------------------------------------------ suara
def suara(S):
    S.musik([
        (0.0, 7.0, S.section(7.4, 104, S.Am, S.AmB, S.FULL, .85, bright=.7)),          # SPBU: tegang lucu
        (7.0, 18.1, S.section(11.4, 98, S.F, S.FB, S.FULL, .8, bright=.8)),            # beban hidup
        (18.1, 25.0, S.section(7.2, 120, S.C, S.CB, S.FULL, 1.0)),                      # hidup tetap jalan
        (25.0, 39.3, S.section(14.6, 116, S.C, S.CB, S.FULL, 1.0)),                     # Ayla
        (39.3, 44.0, S.section(5.0, 104, S.Am, S.AmB, S.FULL, .85, bright=.7)),         # mobil besar
        (44.0, S.DUR, S.section(S.DUR - 44.0 + .5, 112, S.C, S.CB, S.FULL, 1.0)),       # hemat & bahagia
    ])
    for c0 in (7.0, 12.1, 18.1, 20.0, 21.2, 22.4, 23.3, 25.0, 29.4, 34.8, 39.3, 44.0, 51.1, 56.1):
        S.put(S.whoosh(.4), c0 - .2, .18)
    S.put(S.thud(), .15, .45); S.put(S.boing(), .2, .2)
    for k in range(18): S.put(S.click()[:int(.05 * S.SR)], 3.35 + k * .12, .12)     # angka pompa berputar
    S.put(S.ding(1568, .6), 5.5, .25); S.put(S.boing(), 3.6, .22)
    for k in range(6): S.put(S.click()[:int(.06 * S.SR)], 7.6 + k * .25, .12)        # kalkulator
    S.put(S.sparkle(), 9.7, .25)
    S.put(S.pop(), 12.45, .35); S.put(S.pop(), 14.0, .35); S.put(S.pop(), 15.85, .35)
    S.put(S.engine(1.4, 90, 140), 20.0, .35); S.put(S.engine(.8, 130, 80), 21.2, .3)
    S.put(S.chime(), 25.1, .4); S.put(S.sparkle(), 25.3, .35)
    S.put(S.pop(), 29.65, .3); S.put(S.pop(), 31.05, .3); S.put(S.pop(), 33.45, .3)
    S.put(S.engine(2.6, 110, 170), 34.8, .35); S.put(S.whoosh(.6), 35.0, .3); S.put(S.squeal(.4), 37.2, .2); S.put(S.pop(), 37.35, .3)
    S.put(S.boing(), 41.3, .22)
    S.put(S.kaching(), 45.2, .3); S.put(S.kaching(), 46.6, .3)
    S.put(S.pop(), 47.15, .3); S.put(S.pop(), 48.65, .3); S.put(S.pop(), 49.85, .3)
    S.put(S.thud(), 53.6, .4); S.put(S.thud(), 55.05, .4)
    S.put(S.engine(3.0, 100, 120), 56.1, .3); S.put(S.chime(), 59.55, .4)
    S.put_amb(S.birds(min(30, S.DUR), 14), 7.0, .05)
    t_cta = VDUR + .25
    S.put(S.pop(), t_cta, .4); S.put(S.chime(), t_cta + .05, .35)
