"""Jalur drone + jadwal teks. Dipakai scene.py (Blender) & make_overlay.py (Remotion)."""
import math, numpy as np
FPS = 30; DUR = 48.0; NF = int(DUR*FPS)
# (detik, posisi kamera, titik yang dilihat, lensa mm)
KEYS = [   # bingkai tegak 9:16; lensa dihitung pada sisi panjang (tinggi)
 (0.0,  (108,-262,90), (6,40,0),    23),
 (3.4,  (62,-150,50),  (2,40,4),    22),
 (5.6,  (27,-46,18.5), (3,24,7),    20),   # menukik melewati atap ruko
 (6.5,  (18.5,-24.5,13.2),(1,23,7.6), 19),
 (7.6,  (10.5,-11.5,6.3),(-1,22,8.7),18),
 (9.6,  (2,-8.5,5.4),  (-3,22,9.0), 18),   # rendah di atas jalan
 (11.0, (-6.6,7,3.5),  (-7.9,24,3.9),18),
 (11.9, (-7.6,18.2,3.35),(-5.0,28,2.6), 18),
 (12.8, (-7.0,24.6,3.0),(-2.6,27.0,2.1),18),   # masuk showroom
 (13.9, (-6.1,28.9,2.6),(-1.9,25.9,1.7),18),   # mengitari Rocky di atas cincin lampu
 (15.1, (-2.3,30.7,2.4),(-1.7,25.3,1.8),18),
 (16.2, (2.6,29.6,2.7),(1.6,24.4,2.3), 18),
 (17.0, (6.6, 26.2, 3.1), (10.5,12.7,3.0), 18),
 (17.6, (7.7, 20.0, 3.4), (18.5,9.8,3.9), 18),   # keluar lewat bawah kanopi, putaran dibagi rata
 (18.2, (8.9, 10.8, 3.8), (25.8,8.1,4.8), 18),
 (18.8, (14.6, 1.2, 4.4), (29.1,8.5,6.2), 18),
 (19.4, (23.0, -5.2, 5.1), (28.0,7.9,8.2), 18.5),
 (20.1, (27.6, -9.2, 6.0), (24.9,4.5,10.4), 19.5),
 (20.8, (29,-10.2,6.6), (20.3,14,11.3),20),
 (22.6, (28,-12,7.5),  (19.5,14,11.5),20),
 (23.7, (16.5,-2,5.2), (4,17,5.5),   19),
 (24.7, (5.5,8.2,4.0), (-10,20,6),   19),
 (25.8, (-3.5,9.8,4.6),(-18.6,19.9,8.6),18.5),
 (28.6, (-6.8,10.8,5.8),(-18.4,20,9.3),18.5),
 (30.0, (-10,8,17),    (-6,30,13.5), 19),
 (31.4, (-15.5,16.5,25.5),(-5,37,18.2),19),    # naik melewati tepi atap
 (33.0, (-11.5,25.2,25.6),(0.5,42,18.6), 18),      # terbang rendah di atas barisan stok
 (35.2, (1.5,31.6,23.4),(5,47,18.4), 18),
 (36.8, (6,26,25.5),   (0,44,18),    18.5),
 (38.2, (3,10,34),     (-2,39,17),   19),
 (40.4, (-5,-11,9.5),  (-2,24,9),    18),
 (48.0, (-4,-25.5,16),(-1,24,10.5),17),
]
# teks penanda: anchor = titik 3D yang ditunjuk garis
STOPS = [
 dict(t0=7.2,  t1=10.9, anchor=(-4,21.4,17.6),   title="SHOWROOM 4 LANTAI", body="Diresmikan Agustus 2024, di atas lahan sekitar 3.000 meter persegi."),
 dict(t0=20.0, t1=22.8, anchor=(16.2,13.0,19.0),   title="DINDING GLASS BLOCK", body="Terinspirasi butik mewah dunia. Saat malam, seluruh lampunya menyala."),
 dict(t0=25.5, t1=28.8, anchor=(-20.5,20.9,13.5), title="ORNAMEN DAYAK", body="Motif khas Kalimantan menghiasi sisi gedung."),
 dict(t0=32.2, t1=36.9, anchor=(4,52,19.6),   title="ROOF TOP STOK UNIT", body="Lantai 4 menampung sekitar 50 unit. Di bawahnya ada general repair dan body repair."),
]
def _s(a,b,t): x = min(max((t-a)/(b-a),0),1); return x*x*(3-2*x)
SENJA = False   # permintaan pengguna: siang cerah sampai akhir (True = senja + lampu menyala bertahap)
def night_at(t): return _s(36.6,41.6,t) if SENJA else 0.
# lampu menyala bertahap saat senja: meredup dulu, lalu glass block -> papan nama -> fasad -> showroom
NYALA = dict(glass=39.6, papan=40.4, fasad=41.1, ruang=41.8)
def level(k, t):
    if not SENJA: return 1.
    r = dict(glass=.30,papan=.60,fasad=.50,ruang=.62)[k]
    return 1-(1-r)*_s(36.4,38.6,t)+(1-r)*_s(NYALA[k],NYALA[k]+.45,t)
# kilau matahari: (titik 3D, detik puncak, lama, ukuran)
KILAU = [((-9.3,21.6,1.25),11.2,1.1,.7), ((-1.2,26.4,1.95),14.5,1.6,1.0), ((17.3,12.9,16.5),20.6,2.2,1.0), ((-7.0,11.4,6.0),24.9,1.3,.9), ((-20.4,12.6,16.4),26.6,1.8,.9), ((2.4,36.6,19.3),34.0,1.6,1.0)]
_T = np.array([k[0] for k in KEYS]); _A = np.array([[*k[1],*k[2],k[3]] for k in KEYS], float)
def _pchip(T, Y, x):
    h = np.diff(T); d = np.diff(Y)/h; m = np.zeros(len(T))
    for i in range(1, len(T)-1):
        if d[i-1]*d[i] > 0: w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (w1+w2)/(w1/d[i-1]+w2/d[i])
    m[0] = d[0]; m[-1] = d[-1]*.6
    i = np.clip(np.searchsorted(T, x, 'right')-1, 0, len(T)-2); s = (x-T[i])/h[i]
    return (2*s**3-3*s**2+1)*Y[i]+(s**3-2*s**2+s)*h[i]*m[i]+(-2*s**3+3*s**2)*Y[i+1]+(s**3-s**2)*h[i]*m[i+1]
_SR = 120; _x = np.arange(-240, NF*4+240)/_SR; _xc = np.clip(_x, 0, DUR)
_S = np.stack([_pchip(_T, _A[:, j], _xc) for j in range(7)], 1)
_k = np.exp(-.5*(np.arange(-150,151)/(_SR*.24))**2); _k /= _k.sum()
_S = np.stack([np.convolve(np.pad(_S[:, j], 150, 'edge'), _k, 'valid') for j in range(7)], 1)
# goyang halus khas drone
_S[:,0] += .10*np.sin(_x*1.1)+.05*np.sin(_x*2.7); _S[:,2] += .10*np.sin(_x*1.45+1)
# miring (bank) dari laju belok
_f = _S[:,3:6]-_S[:,0:3]; _yaw = np.unwrap(np.arctan2(_f[:,1], _f[:,0])); _r = np.gradient(_yaw, 1/_SR)
_v = np.linalg.norm(np.gradient(_S[:,:3], 1/_SR, axis=0), axis=1)
_k2 = np.exp(-.5*(np.arange(-150,151)/(_SR*.35))**2); _k2 /= _k2.sum()
_roll = np.convolve(np.pad(np.clip(_r*.35, -.20, .20)*np.clip(_v/10, 0, 1), 150, 'edge'), _k2, 'valid')
def cam_at(t):
    i = int(round(t*_SR))+240; s = _S[i]; return tuple(s[:3]), tuple(s[3:6]), float(_roll[i]), float(s[6])
def speed_at(t): return float(_v[int(round(t*_SR))+240])
def project(P, t):
    p, tg, roll, lens = cam_at(t); p = np.array(p); f = np.array(tg)-p; f /= np.linalg.norm(f)
    r = np.cross(f, [0,0,1]); r /= np.linalg.norm(r); u = np.cross(r, f); c, s = math.cos(roll), math.sin(roll)
    r, u = r*c+u*s, u*c-r*s; d = np.array(P)-p; z = d@f; k = lens/36
    return float(.5+k*(d@r)/z*16/9), float(.5-k*(d@u)/z)
