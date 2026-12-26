"""Jalur drone + jadwal teks. Dipakai scene.py (Blender) & make_overlay.py (Remotion)."""
import math, numpy as np
FPS = 30; DUR = 48.0; NF = int(DUR*FPS)
# (detik, posisi kamera, titik yang dilihat, lensa mm)
KEYS = [   # bingkai tegak 9:16; lensa dihitung pada sisi panjang (tinggi)
 (0.0,  (108,-262,90), (6,40,0),    23),
 (4.6,  (56,-150,62),  (2,40,4),    22),
 (7.2,  (19,-25,16.5), (5,22,10.5), 18),
 (12.2, (-4,-17,12.5), (-5,22,10.5),18),
 (14.6, (34,-10,5.5),  (20,14,11.5),20),
 (18.8, (29.5,-12,7.5),(19.5,14,11.5),20),
 (20.6, (17,-1.5,5.5), (4,17,5.5),  19),
 (21.9, (6.5,9.3,3.7), (-9,20,6),   19),
 (23.4, (-3.5,9.8,4.6),(-18.6,19.9,8.6),18.5),
 (27.6, (-6.8,10.8,5.8),(-18.4,20,9.3),18.5),
 (29.2, (-9,7,17),     (-6,30,13),  19),
 (31.2, (-9,19,54),    (-2.5,43,18),21),
 (35.8, (-3,17,56),    (-2.5,43,18),21),
 (39.0, (-4,-19,14),   (-2,24,11),  18),
 (48.0, (-2,-28,16.5),(-1,24,10.5),17),
]
# teks penanda: anchor = titik 3D yang ditunjuk garis
STOPS = [
 dict(t0=7.4,  t1=12.4, anchor=(-4,21.4,17.6),   title="SHOWROOM BARU", body="Diresmikan Agustus 2024. Empat lantai di atas lahan sekitar 3.000 meter persegi."),
 dict(t0=14.6, t1=19.0, anchor=(16.2,13.0,19.0),   title="DINDING GLASS BLOCK", body="Terinspirasi butik mewah dunia. Saat malam, seluruh lampunya menyala."),
 dict(t0=23.4, t1=27.8, anchor=(-20.5,20.9,13.5), title="ORNAMEN DAYAK", body="Motif khas Kalimantan menghiasi sisi gedung."),
 dict(t0=31.2, t1=36.0, anchor=(6,44,19.6),   title="ROOF TOP STOK UNIT", body="Lantai 4 menampung sekitar 50 unit. Di bawahnya ada general repair dan body repair."),
]
def night_at(t): x = min(max((t-35.6)/5.2,0),1); return x*x*(3-2*x)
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
_k = np.exp(-.5*(np.arange(-150,151)/(_SR*.30))**2); _k /= _k.sum()
_S = np.stack([np.convolve(np.pad(_S[:, j], 150, 'edge'), _k, 'valid') for j in range(7)], 1)
# goyang halus khas drone
_S[:,0] += .10*np.sin(_x*1.1)+.05*np.sin(_x*2.7); _S[:,2] += .10*np.sin(_x*1.45+1)
# miring (bank) dari laju belok
_f = _S[:,3:6]-_S[:,0:3]; _yaw = np.unwrap(np.arctan2(_f[:,1], _f[:,0])); _r = np.gradient(_yaw, 1/_SR)
_v = np.linalg.norm(np.gradient(_S[:,:3], 1/_SR, axis=0), axis=1)
_k2 = np.exp(-.5*(np.arange(-150,151)/(_SR*.35))**2); _k2 /= _k2.sum()
_roll = np.convolve(np.pad(np.clip(_r*.35, -.34, .34)*np.clip(_v/10, 0, 1), 150, 'edge'), _k2, 'valid')
def cam_at(t):
    i = int(round(t*_SR))+240; s = _S[i]; return tuple(s[:3]), tuple(s[3:6]), float(_roll[i]), float(s[6])
def speed_at(t): return float(_v[int(round(t*_SR))+240])
def project(P, t):
    p, tg, roll, lens = cam_at(t); p = np.array(p); f = np.array(tg)-p; f /= np.linalg.norm(f)
    r = np.cross(f, [0,0,1]); r /= np.linalg.norm(r); u = np.cross(r, f); c, s = math.cos(roll), math.sin(roll)
    r, u = r*c+u*s, u*c-r*s; d = np.array(P)-p; z = d@f; k = lens/36
    return float(.5+k*(d@r)/z*16/9), float(.5-k*(d@u)/z)
