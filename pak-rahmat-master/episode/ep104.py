"""EP 4 VERSI BARU (standar visual terbaru): cerita, audio, waktu & kamera sama dengan ep4.py,
tetapi latar diganti KAMPUNG 3D (Blender), tokoh 2,5D menyatu cahaya, gerak natural, teks PRO, warna film, transisi halus,
tanpa getar kepala. Render: python3 jalankan.py 104 render (kerja/ep104 = salinan kerja/ep4), watermark tetap EP 4."""
import os, math
from aset_efek import *
import aset_dio as _D4

exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep4.py')).read(), 'ep4.py', 'exec'))

N = 4
TRANSISI = 0.3
TEKS_PRO = True
FILM = True
lib.LENTUR = True; lib.VOLUME = True; lib.NATURAL = True
lib.GOYANG_KEPALA = False; lib.GOYANG_BADAN = False


# ------------------------------------------------------------ jalan kampung 3D (menggantikan E.street 2D)
def _jalan3d(c, t, st):
    tod = st.get('tod', 'day'); malam = tod == 'night'
    kampung_3d(c, t, sore=(malam or tod == 'sore'), daun=not malam, toko=st.get('toko', 'normal'))
    fg = _D4.MODE[0] == 'fg'
    if malam:
        atur_cahaya('malam')
        if not fg:
            c.save(); c.set_source_rgba(.02, .04, .16, .58); c.rectangle(-4000, -4000, 12000, 12000); c.fill(); c.restore()
            bulb_glow(c, 1170, 820, 560, .45)
            for k in range(60):
                ell(c, (k * 173) % 3600 - 700, (k * 97) % 500 - 100, 2.5, 2.5); fill(c, (1, 1, .9), .4 + .4 * math.sin(t * 3 + k))
        if st.get('shutter', 0) > 0 and not fg:                 # rolling door toko tertutup (sejajar fasad 3D)
            def rolling(c):
                kotak_grad(c, 712, 775, 883, 600, 0, hx('#8C939C'), hx('#5E656E'), 5)
                for k in range(34):
                    y = 790 + k * 17.5
                    c.rectangle(714, y, 879, 3); c.set_source_rgba(0, 0, 0, .28); c.fill()
                    c.rectangle(714, y + 4, 879, 2); c.set_source_rgba(1, 1, 1, .12); c.fill()
                c.rectangle(1120, 1340, 100, 14); fs(c, hx('#3A3F46'), 3)
            lapisan(c, .85, rolling)
        if not fg:                                              # bangku kayu untuk tokoh yang duduk
            for p in st.get('people', []):
                if p.get('sit'):
                    x, y = p['x'], p['y']
                    for lx in (x - 70, x + 120): c.rectangle(lx, y - 118, 16, 128); fs(c, hx('#5A3A22'), 4)
                    kotak_grad(c, x - 100, y - 142, 260, 28, 6, hx('#B98A56'), hx('#8A5E30'), 5)
    if not fg:
        for f in st.get('pre_car', []): f(c)
    tokoh_sinematik(c, t, list(st.get('people', [])) + list(st.get('people_front', [])))
    for f in st.get('fx', []): f(c)

def street(c, t, people, tod='day', toko='normal', shutter=0.0, fx=None, car=True, front=None):
    _jalan3d(c, t, {'tod': tod, 'toko': toko, 'shutter': shutter, 'people': people, 'fx': list(fx or []),
                    'pre_car': [parked(t)] if car else [], 'people_front': front or []})

E.street = _jalan3d                        # adegan yang memanggil E.street langsung (antar barang) ikut 3D


# ------------------------------------------------------------ tanpa getar kepala; semua tokoh tampak 3/4
_akting4 = akting
def akting(who, t, po):
    _akting4(who, t, po)
    po.setdefault('tq', .55)
    if 'tilt' in po:
        if t < 4.35 or 17.22 <= t < 19.3: po['tilt'] = 0          # dulu bergetar cepat -> diam
        elif 24.4 <= t < 27.0: po['tilt'] = -8                    # tertawa: miring tetap
        elif 30.2 <= t < 34.1: po['tilt'] = 4                     # lega: miring tetap
