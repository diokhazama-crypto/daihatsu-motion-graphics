"""Gambar sampul TikTok "Seratus Brosur".  python brosur_sampul.py <keluar.png> [skala] [sampel]"""
import sys, os; K_ = sys.argv[1:]; sys.argv = ['x']
from brosur_gerak import *
import brosur_gerak as BG
reset(); atur = globals().get('atur_cycles'); atur and atur()
kuburan(2.3)
D = Tokoh('dio', (-.42, -2.6, 0), 8, K); dekap(D); k = dict(DASAR, **MD, mata='lebar', alis=-1, naik=9, kepala_rot=(-3, 5, 10), lirik=(4, 1), condong=(-3, 0, -3), keringat=3)
pasang_pose(D, dict(k, mulut='gelombang'), 1, [('kaget', 1)])
P = Pocong((.62, -1.95, 0), -14, K*1.06, 0, 1); br = brosur_p(P, .95); d = campur({}, EKSPRESI['bahagia'], 0); d.update({w: EKSPRESI['baca'][w] for w in ('ki', 'ka', 'arah_ki', 'arah_ka', 'jempol_ki', 'jempol_ka', 'genggam')}, tangan=1, tangan_ki=1, tangan_ka=1, atas=68, senyum=1, lebar=.10, buka=.055, gigi=1, kepala_rot=(4, 9, -8), lirik=(-2, -1)); P.pose(**d)
for x, y, r, v in ((-1.75, 1.6, 14, 1), (1.95, 1.2, -16, 2), (-.55, 3.4, 4, 3), (.75, 4.6, -4, 1), (-2.5, 4.4, 14, 2)): Pocong((x, y, 0), r, K, v, .6).pose()
lampu_area((-.2, -5.8, .7), .7, 95, '#D6E6FF', (.2, -2, 2.6)); lampu_area((-1.6, -7, 3.2), 1.0, 85, '#FFE6C4', (-.4, -2.6, 2.5)); lampu_area((2.6, .4, 4.2), 1.2, 260, '#8FB4FF', (.2, -2.2, 2.6))
kam((.08, 0, 2.62), 5.7, 4); sk = float(K_[1]) if len(K_) > 1 else 1; render(os.path.abspath(K_[0]), round(1080*sk), round(1920*sk), int(K_[2]) if len(K_) > 2 else 96)
