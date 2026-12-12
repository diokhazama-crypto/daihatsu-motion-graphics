"""TES ANIMASI ep990 (bukan episode): Martapura saat Haul Abah Guru Sekumpul, gaya DIO SERIES + tokoh PRO PLUS 3D.
Jamaah berjalan ke gapura masjid, Sigra (Dio) masuk lalu berhenti, Pak Rahmat datang menyapa. Tanpa narasi (audio sunyi 10 dtk)."""
import math
from aset_efek import *
import aset_dio as _D
from aset_sigra import sigra
import gaya

N = 990
VDUR = gaya.durasi_suara()
DUR = round(VDUR, 2)
WATERMARK = None
FOLLOW = False
BERSAMBUNG = None
HOOK = None
CTA = None
TRANSISI = 0.3
TEKS_PRO = True
FILM = True
lib.LENTUR = True; lib.VOLUME = True; lib.NATURAL = True
lib.GOYANG_KEPALA = False; lib.GOYANG_BADAN = False
PUNCH = ()
SUASANA = []
MOTION_BLUR = []
S_T = .72; S_M = .816                                   # skala tokoh & mobil (dunia x2)

# jamaah (pakaian muslim)
CH['jm1'] = dict(skin=hx('#C98E62'), shirt=hx('#F7F7F2'), pants=hx('#2F6B4F'), hair='peci', kind='man', collar=True, buttons=True,
                 foot='sandal', sandal_col=hx('#3B2A1E'))
CH['jm2'] = dict(skin=hx('#E0A97E'), shirt=hx('#EADFC6'), pants=hx('#5A4A7A'), hair='peci', mus=True, kind='man', collar=True,
                 buttons=True, foot='sandal', sandal_col=hx('#5A3A22'), peci_band=hx('#E2B23C'))
CH['jm3'] = dict(skin=hx('#E9B892'), dress=hx('#FFFFFF'), dots=hx('#E8F2EC'), hair='hijab', hij=hx('#1E8A4C'), ciput=hx('#FFFFFF'),
                 kind='daster', foot='sandal', sandal_col=hx('#1E8A4C'))
CH['jm4'] = dict(skin=hx('#D7A07A'), dress=hx('#DCEFE6'), dots=hx('#C5E3D3'), hair='hijab', hij=hx('#F2EDE2'), ciput=hx('#FFFFFF'),
                 kind='daster', foot='sandal', sandal_col=hx('#7A5A3A'))
CH['jm_anak'] = dict(skin=hx('#D39B6B'), shirt=hx('#FFFFFF'), pants=hx('#1E8A4C'), hair='peci', kind='man', collar=True, foot='sandal')

def dalam(dr):
    f = 20.0 / (20.0 + 2.0 * dr); return 1090 + 340 * f, f

def jalan(t, t0, x0, x1, v=150.0):
    """posisi x berjalan dari x0 ke x1 mulai t0 (px/dtk); kembalikan (x, step)."""
    d = x1 - x0; dur = abs(d) / v
    u = min(max((t - t0) / dur, 0), 1)
    return x0 + d * u, (1.0 if 0 < u < 1 else 0.0)

def orang(who, t, t0, x0, x1, dr=0.0, v=150.0, **kw):
    x, st = jalan(t, t0, x0, x1, v); y, f = dalam(dr)
    ayun = 26 * st * math.sin(t * 9)
    d = dict(who=who, x=x, y=y, s=S_T * f * kw.pop('besar', 1.0), step=st, flip=x1 < x0,
             aF=(10 + ayun, 24), aB=(-10 - ayun, 22), expr='smile', z=-dr)
    d.update(kw); return d

def mobil(t):
    """Sigra masuk dari kiri, melambat, berhenti di X 560 (t=3.6)."""
    u = min(max(t / 3.6, 0), 1); e = 1 - (1 - u) ** 3
    x = -700 + (560 + 700) * e
    return x

def pemain(c, t, items, car=None):
    L = CAHAYA[0]; ppl = [p for p in items]
    if _D.MODE[0] != 'fg':
        for p in ppl:
            if L: bayangan_panjang(c, t, p, L['bayang'] * .8, L['miring'], L['pipih'])
    if _D.MODE[0] == 'bg': raise StopBG
    semua = sorted(ppl + ([car] if car else []), key=lambda p: (p.get('z', 0), p['y']))
    for it in semua:
        if it.get('mobil'):
            sigra(c, it['x'], it['y'], S_M, arah=1, roda=it['x'] / (76 * S_M), sopir=it.get('sopir'), t=t, warna='putih')
        else:
            tokoh_terang(c, t, it)

def sc_datang(c, t, t0):
    martapura_3d(c, t)
    jm = [orang('jm1', t, 0.0, 1450, 1060, 0, 120), orang('jm3', t, .2, 1620, 1190, 0, 115),
          orang('jm_anak', t, .1, 1560, 1130, 0, 125, besar=.7),
          orang('jm2', t, 0.0, 1300, 1000, 5.6, 95), orang('jm4', t, .4, 1420, 1090, 5.6, 95),
          orang('jm1', t, .8, 640, 940, 5.6, 90, besar=.98)]
    x = mobil(t)
    pemain(c, t, jm, dict(mobil=True, x=x, y=YS + 6, z=0, sopir={'who': 'dio'}))

def sc_sapa(c, t, t0):
    martapura_3d(c, t)
    wave = max(0.0, math.sin((t - 6.6) * 9)) if 6.6 < t < 8.4 else 0.0
    rah = orang('rahmat', t, 5.5, 1500, 1170, 0, 170, expr='grin' if t > 6.6 else 'smile', eyes='happy' if t > 6.6 else 'open',
                mouth=.5 + .4 * math.sin(t * 16) if 6.7 < t < 7.6 else 0.0)
    if t > 6.6: rah.update(aF=(135, 20 + 35 * wave), aB=(-10, 22))
    dio = dict(who='dio', x=930, y=YS, s=S_T, flip=False, look=(6, 0), expr='grin' if t > 7.4 else 'smile',
               aF=(100, -15) if t > 7.6 else (12, 20), aB=(-10, -14), thumb=t > 7.6, eyes='happy' if t > 7.6 else 'open')
    jm = [orang('jm2', t, 5.5, 1650, 1300, 5.6, 110), orang('jm3', t, 5.5, 1900, 1400, 5.6, 110)]
    pemain(c, t, [rah, dio] + jm, dict(mobil=True, x=480, y=YS + 6, z=-1))

SCENES = [
    (0.0, 5.5, sc_datang, kam([(0.0, 1000, 960, 1.25), (5.5, 920, 970, 1.32)])),
    (5.5, DUR + 1, sc_sapa, kam([(5.5, 1020, 1060, 1.6), (DUR, 1040, 1070, 1.7)])),
]

def akting(who, t, po):
    po.setdefault('tq', .55)

def efek_bawah(c, t): pass
def efek_atas(c, t):
    k = pop(t, .6, .4) * (1 - ease((t - 5.0) / .4))
    if k > .02:
        text(c, "MARTAPURA", 540, 300, 110 * k, hx('#FFFFFF'), sw=12)
        text(c, "HAUL ABAH GURU SEKUMPUL", 540, 410, 56 * k, hx('#FFE14D'), sw=9)
    k = pop(t, 6.75, .3) * (1 - ease((t - 8.6) / .3))
    if k > .02:
        bubble(c, 700, 620, 600, 170, k, (780, 760))
        text(c, "ASSALAMUALAIKUM!", 700, 620, 54 * k, hx('#1E7A47'), sw=0)
    teks_komik(c, t, 7.8, "MANTAP!", 300, 900, hx('#FFE14D'), 96, -.1)
def vignette(t): return .25

def suara(S):
    S.musik([(0.0, S.DUR, S.section(S.DUR + .5, 100, S.C, S.CB, S.FULL, .8, bright=.8))])
    S.put(S.whoosh(.4), 5.3, .18); S.put(S.ding(1568, .5), 6.8, .2); S.put(S.boing(), 7.7, .2)
