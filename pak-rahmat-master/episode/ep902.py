"""VIDEO LEPAS: ARON - SALES DAIHATSU YANG HOBI BOLA (36 dtk, lucu-lucuan grup sales). Aron KIDAL: menendang/menggiring/memegang bola
dengan kiri. Tingkat visual di atas PRO PLUS biasa: kamera parallax (lapisan latar bergerak beda kecepatan) + zoom in/out halus,
latar 2,5D bergradasi + cahaya, banyak partikel (debu cahaya, rumput, jejak bola, confetti, kilatan kamera, bokeh depan).
Idola no. 7 hanya lewat jersey & selebrasi "SIUUU" (bukan wajah orang asli). Tanpa watermark seri, tanpa kartu penutup."""
from aset_dio import *
from aset_dasar import bulb_glow
import gaya
import aset_dio as _D
from aset_efek import *          # efek & latar standar (parallax, partikel, latar mirip 3D)

N = 902
VDUR = 35.63
DUR = 36.5
WATERMARK = None
CTA = None
BERSAMBUNG = None
TRANSISI = 0.3                              # crossfade halus antaradegan
lib.LENTUR = True                           # lengan & kaki melengkung lentur (hanya video ini)
lib.VOLUME = True                           # tokoh 2,5D (kilau lembut, tepi membulat, anggota badan bervolume)
lib.NATURAL = True                          # lutut menekuk saat melangkah, mulut a-i-u-e-o, kedip alami
CH['satpam'] = dict(skin=hx('#D9A77E'), shirt=hx('#EEF2F7'), pants=NAVY, hair='short', kind='man', collar=True, collar_col=hx('#FFFFFF'),
                    badge=hx('#E8B53A'), belt=hx('#151517'), long=True, cuff=hx('#E3E8EF'), foot='shoe', shoe_col=hx('#151517'))
FREEZE = (12.42, 13.2)
TEKS_PRO = True                              # teks per kata versi PRO (gaya.captions_pro)
FILM = True                                  # warna sinematik (gaya.film)
MOTION_BLUR = [(11.25, 12.42, 3)]            # motion blur saat bola melesat

def akting(who, t, po):
    po.setdefault('tq', .55)                 # semua tokoh tampak 3/4 (bukan menghadap lurus ke depan)                       # freeze frame + label setelah gol

def showroom_hidup(c, t):
    """showroom + dunia hidup: figuran lalu-lalang, satpam di dekat kaca."""
    showroom_3d(c, t)                        # LATAR 3D SUNGGUHAN (Blender)
    if _D.MODE[0] == 'fg': return
    figuran_jalan(c, t, 'b2', -300, 2500, 1350, .74, 0, 9.0)
    figuran_jalan(c, t, 'b1', 2500, -300, 1352, .72, 4.0, 11.0)
    E.person(c, 1580, 1352, 'satpam', {'aF': (40, 10) if math.sin(t * .7) < .6 else (150, -150), 'aB': (-10, -14), 'expr': 'smile', 'look': (-4, 0)}, s=.74, t=t)
HOOK = ("SALES ATAU STRIKER?!", 2.2)
PUNCH = (0.12, 12.2)
SUASANA = [(13.2, 20.0, 'day'), (27.1, 29.45, 'night'), (31.1, 99, 'warm')]
NAVY = hx('#1F2F6B'); MERAH = hx('#D7141A')
AX = 900                                   # posisi Aron di showroom

def show(t, t0, t1, d=.3): return pop(t, t0, d) * (1 - ease((t - t1) / d))
def kpop(t, t0, d=.3): return max(pop(t, t0, d), .02)


# ------------------------------------------------------------ kamera parallax


# ------------------------------------------------------------ partikel


# ------------------------------------------------------------ latar 2,5D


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
    showroom_hidup(c, t)
    if _D.MODE[0] != 'fg': lampu_sorot(c, AX, 140, YS - 20, 260, .2)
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
    showroom_hidup(c, t)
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
    """lapangan samping dealer: Aron cari posisi, tendang kaki KIRI (slow-motion), GOL! lalu FREEZE FRAME."""
    tl = t                                                                       # waktu latar (awan/burung tetap jalan)
    t = min(t, FREEZE[0])
    lapangan_3d(c, tl, True)
    gol = t >= GOL_T
    if t < KICK - .15:
        ax = lerp(1300, 960, ease((t - 9.8) / 1.2))
        po = giring_po(t, flip=True, step=1 if t < 11.0 else 0)
    else:
        ax = 960
        k = clamp((t - (KICK - .15)) / .2) * (1 - clamp((t - 12.0) / .3))
        po = dict(aF=(60, 40), aB=(-120, -20), expr='o', mouth=.4, eyes='wide', brows='angry', tendang=k, look=(-6, 2), flip=True)
        if gol: po.update(expr='grin', eyes='happy', brows='up', mouth=.5, aF=(155, -30), aB=(-155, 30), tendang=0)
    if 10.6 <= t < KICK - .15:                                                   # tunjuk ke gawang
        po.update(aF=(95, -10), jari='tunjuk', step=0, look=(-6, -2))
    lomp, sq = loncat(t, GOL_T + .05, .4, 60) if gol else (0, 0)
    tokoh_sinematik(c, t, [aron(x=ax, y=YS + lomp, squash=sq, **po)], rim=(1, .9, .6))
    if t < KICK:
        bx = ax - 95
        bola(c, bx, YS - 26, 32, -t * 9 if t < 11.0 else 0)
        if t < 11.0:
            for j in range(3):
                ph = (t * 2 + j / 3) % 1
                P.puff(c, ax + 40 + ph * 60, YS - 4 - ph * 20, 10 + ph * 14, .35 * (1 - ph))
    elif t < GOL_T + .1:
        x, y, r = bola_tendang(t)
        jj = [bola_tendang(t - k * .05)[:2] for k in range(7, 0, -1)]
        jejak_bola(c, jj, 30); bintang_jejak(c, jj, t)
        cincin_waktu(c, x, y, t, .8)
        api_bola(c, x, y, t, -1, .9)
        bola(c, x, y, 32, r)
    else:
        bola(c, 120 + 6 * math.sin(t * 20), 1190, 30, 0)
        for j in range(10):
            a = j * .63
            spark(c, 120 + math.cos(a) * 200 * eout((t - GOL_T) / .6), 1150 + math.sin(a) * 140 * eout((t - GOL_T) / .6), 24, 1 - clamp((t - GOL_T) / .8))
    rumput_terbang(c, t, KICK, 860, YS - 10, arah=-1)
    swoosh(c, 920, YS - 70, 150, math.pi * .15, math.pi * 1.05, (t - (KICK - .15)) / .3)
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
    t = min(t, FREEZE[0])
    if t < KICK - .2: return (1060, 1150, 1.05)
    if t < GOL_T:                                                                # kamera ikut bola, zoom pelan (slow-mo)
        bx, by, _ = bola_tendang(t)
        u = ease((t - (KICK - .2)) / .4)
        pr = clamp((t - KICK) / (GOL_T - KICK))                                 # kamera menyapu (kesan mengitari bola)
        return (lerp(1060, bx + 120, u) + 170 * math.sin(math.pi * pr), lerp(1150, by + 40, u), lerp(1.05, 1.45, u) + .12 * math.sin(math.pi * pr))
    u = ease((t - GOL_T) / .26)
    return (lerp(160, 860, u), lerp(1220, 1130, u), lerp(1.45, 1.12, u))

def sc_jam_kerja(c, t, t0):
    """jam kerja dipakai main bola: menggiring melintasi lapangan; TARGET PENJUALAN atau LIGA CHAMPIONS."""
    lapangan_3d(c, t, False)
    ax = lerp(300, 1900, ease((t - 13.2) / 6.6))
    bx, by, rot = bola_kaki(ax, t)
    if _D.MODE[0] != 'bg': bayangan_berlapis(c, t, aron(x=ax, tq=.55, **giring_po(t)), 46, 3, .2)
    tokoh_sinematik(c, t, [aron(x=ax, **giring_po(t))], rim=(1, .9, .6))
    api_bola(c, bx, by, t, 1, .8)
    bintang_jejak(c, [(bx - 40 - k * 26, by - 10 * math.sin(t * 8 + k)) for k in range(6, 0, -1)], t)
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
    showroom_hidup(c, t)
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
    lapangan_3d(c, t, False)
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
    look = (6, -3) if t < 25.9 else (-6, -3)        # menoleh sekali (tanpa goyang kepala)
    tokoh_sinematik(c, t, [aron(x=740, aF=(150, -150), aB=(-10, -14), expr='o', eyes='open', brows='up', look=look, kaca=clamp((t - 25.6) / .4),
                              hold=None)], rim=(1, .9, .6))
    bola(c, 835, YS - 26, 30, 0)
    tanya(c, 740, 860, t, 25.0)

def sc_mimpi(c, t, t0):
    """mimpi di stadion: Aron jersey no. 7, tendang kaki kiri, GOL, selebrasi SIUUU."""
    stadion_3d(c, t)
    if _D.MODE[0] != 'fg':
        for t0_, x_, y_, col in ((27.2, 500, 300, hx('#FF5A5F')), (27.55, 1500, 240, hx('#7FD0FF')), (28.42, 900, 260, hx('#FFE14D')),
                                  (28.6, 300, 380, hx('#9BE36B')), (28.8, 1700, 360, hx('#F07AA8')), (29.0, 1100, 200, hx('#FFFFFF'))):
            kembang_api(c, t, t0_, x_, y_, col)
    if t < 27.9:
        ax = lerp(1500, 1100, ease((t - 27.1) / .8))
        tokoh_sinematik(c, t, [{'who': 'aron', 'x': ax, 'y': YS, 'flip': True, **giring_po(t, flip=True)}], rim=(.7, .85, 1))
        bola(c, ax - 95, YS - 26, 32, -t * 9)
    elif t < 28.4:
        tokoh_sinematik(c, t, [{'who': 'aron', 'x': 1100, 'y': YS, 'flip': True, 'aF': (60, 40), 'aB': (-120, -20), 'expr': 'o', 'mouth': .4,
                              'eyes': 'wide', 'brows': 'angry', 'tendang': clamp((t - 27.9) / .2), 'look': (-6, 2)}], rim=(.7, .85, 1))
        u = clamp((t - 28.0) / .4)
        jejak_bola(c, [(lerp(1000, 200, clamp(u - k * .05)), YS - 30 - 300 * math.sin(math.pi * clamp(u - k * .05))) for k in range(6, 0, -1)], 30)
        bola(c, lerp(1000, 200, u), YS - 30 - 300 * math.sin(math.pi * u), 32, -u * 12)
    else:
        lompat, sq = loncat(t, 28.4, .35, 55)
        if _D.MODE[0] != 'fg': cahaya_belakang(c, 1100, 1100, 600, .7, (.85, .92, 1))
        tokoh_sinematik(c, t, [{'who': 'aron', 'x': 1100, 'y': YS + lompat, 'squash': sq, 'aF': (55, 30), 'aB': (-55, -30), 'expr': 'o', 'mouth': .85,
                              'eyes': 'squint', 'brows': 'angry'}], rim=(.7, .85, 1))
        k = kpop(t, 28.5, .25)
        c.save(); c.translate(1340, 820); c.scale(k, k); c.rotate(.08)
        rrect(c, -170, -60, 340, 120, 34); c.set_source(grad(c, 0, -60, 0, 60, [(0, (1, 1, 1)), (1, hx('#E6EBF2'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(7); c.stroke(); text(c, "SIUUU!", 0, 0, 66, MERAH, font="Inter Black")
        c.restore()
        confetti_(c, t, 28.4, 110, 1.2)
    debu_cahaya(c, t, -300, 2400, 0, 1300, 60, col=(1, 1, .9), a=.45)

def sc_bangun(c, t, t0):
    """...malah masuk Daihatsu: kembali ke showroom berseragam."""
    showroom_hidup(c, t)
    orang_kilap(c, t, [aron(aF=(150, -150), aB=(-10, -14), expr='flat', eyes='half', brows='up', look=(0, 3), tilt=6, kaca=.8,
                              hold=None)])
    bola(c, AX + 95, YS - 26, 30, 0)
    k = 1 - clamp((t - 29.45) / .5)
    if k > 0:                                                                    # sisa cahaya mimpi memudar
        c.set_source_rgba(1, 1, 1, .8 * k); c.paint()
    card(c, AX + 20, 760, show(t, 29.7, 31.0), "MALAH MASUK DAIHATSU", MERAH, 44, fg=(1, 1, 1), rot=-.04)

def sc_semangat(c, t, t0):
    """semangat Aron: banyak SPK, bukan cuma banyak gol."""
    showroom_hidup(c, t)
    if _D.MODE[0] != 'fg':
        lampu_sorot(c, AX, 140, YS - 20, 260, .2)
        if t > 34.3: cahaya_belakang(c, AX, 1120, 540, .55 * clamp((t - 34.3) / .4))
    n_spk = int(clamp((t - 32.6) / 1.2) * 12)
    def tumpuk(c, h):
        for k in range(min(n_spk, 8)):
            rrect(c, h[0] - 40 + 2 * math.sin(k), h[1] - 30 - k * 10, 86, 60, 4); fs(c, (1, 1, 1), 3)
            text(c, "SPK", h[0] + 2, h[1] - 2 - k * 10, 16, NAVY, font="Inter Black")
    peace = t < 32.4
    orang_kilap(c, t, [aron(aF=(150, -30) if peace else ((100, -15) if t < 34.3 else (30, -60)), aB=(-10, -14), thumb=(not peace) and t < 34.3,
                              jari='peace' if peace else None, expr='grin', eyes='happy', brows='up', malu=clamp((t - 34.4) / .4),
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
    luar = 9.8 <= t < 20.0 or 24.55 <= t < 27.1
    if not (27.1 <= t < 29.45):
        latar_depan_blur(c, t, 'rumput' if luar else 'tanaman', -(CAM[0] - 1000) * .9)
    # lapisan depan (parallax > 1): bokeh lampu
    c.save(); c.translate(-(CAM[0] - 1000) * .6, 0)
    bokeh(c, t, 9, 3 if not (27.1 <= t < 29.45) else 8)
    c.restore()

def efek_atas(c, t):
    if 27.1 <= t < 29.45:
        lens_flare(c, 160, 170, .75); lens_flare(c, 960, 140, .5)
    wipe_bola(c, t, 13.2 - .22); wipe_bola(c, t, 24.55 - .22)
    if 26.95 <= t < 27.45:
        c.save(); c.set_source_rgba(1, 1, 1, .5 * (1 - abs(t - 27.1) / .35)); c.paint(); c.restore()
        cincin_waktu(c, W / 2, H / 2, t * 2, 1.0, 6)
    for t0_, kata, x_, y_, col, rot in ((KICK, "DUG!", 250, 760, hx('#FFE14D'), -.12), (GOL_T, "SWISH!", 300, 930, hx('#7FFFB0'), .1),
                                        (13.35, "WUSS!", 330, 980, hx('#7FD0FF'), -.1), (22.0, "WUSS!", 780, 980, hx('#7FD0FF'), .1),
                                        (29.45, "JDUG!", 560, 640, hx('#FF8A8A'), -.08), (33.45, "TING!", 820, 820, hx('#FFE14D'), .1)):
        teks_komik(c, t, t0_, kata, x_, y_, col, 96, rot)
    if FREEZE[0] <= t < FREEZE[1]:                                               # FREEZE FRAME: bingkai komik + label nama
        k = clamp((t - FREEZE[0]) / .12)
        c.set_source_rgba(1, 1, 1, .9 * k); c.set_line_width(30); c.rectangle(15, 15, W - 30, H - 30); c.stroke()
        c.set_source_rgba(0, 0, 0, .85 * k); c.set_line_width(8); c.rectangle(34, 34, W - 68, H - 68); c.stroke()
        kk = max(pop(t, FREEZE[0] + .05, .25), .02)
        c.save(); c.translate(560, 300); c.scale(kk, kk); c.rotate(-.05)
        rrect(c, -320, -90, 640, 180, 24); c.set_source(grad(c, 0, -90, 0, 90, [(0, hx('#304A9C')), (1, hx('#16224F'))])); c.fill_preserve()
        c.set_source_rgb(*OUT); c.set_line_width(8); c.stroke()
        text(c, "ARON", 0, -28, 70, (1, 1, 1), font="Inter Black"); text(c, "SALES  •  SI KIDAL", 0, 44, 34, hx('#FFE14D'), font="Inter Black")
        c.restore()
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
