"""Alat gerak bersama: pose cepat, bentuk mulut tambahan, lompat, jalan tanpa kaki meluncur."""
from baru_satu_gerak import *
from spv_kambing import *
from baru_satu_gerak import kedip, mulut, hidup, jalur, tambah, tangan_di, lembut, LEBAR, S2, langkah_
_pose = tokoh.Tokoh.pose
def pose_cepat(s, *a, **k):
    """hapus bagian lama sekaligus (jauh lebih cepat daripada satu per satu)"""
    L = [o for o in s.sementara]; D = {o.data for o in L if o.data}; bpy.data.batch_remove(L); bpy.data.batch_remove([d for d in D if d.users == 0]); s.sementara = []; return _pose(s, *a, **k)
tokoh.Tokoh.pose = pose_cepat
LEBAR.update(e=(14, 1.2, 8, 3.2, 4.4), u=(5.6, 3.6, 7, 0, 0), nganga=(8.5, 6, 17, 0, 0), datar=(8.5, .9, 2.4, -.5, 1.4), protes=(12, 3, 7, -4, 4), kaget=(6.5, 5, 9, 0, 0))
HADAP = dict(DASAR, mata='buka'); HH = dict(DH, mata='buka')
def bentuk(k, t, *L):
    """ganti bentuk tangan/mata pada waktu tertentu"""
    for t0, d in L:
        if t >= t0: k.update(d)
    return k
def lompat(t, a, d=.32, h=.12):
    """(angkat, gepeng, turun ancang-ancang)"""
    u = seg(t, a, d); return h*S(pi*u), 1-.05*S(pi*seg(t, a+d, .20)), -.05*S(pi*seg(t, a-.16, .20))
def hop(k, t, a, d=.32, h=.12): x, g, z = lompat(t, a, d, h); k['angkat'] = k.get('angkat', 0)+x; k['gepeng'] = k.get('gepeng', 1)*g; tambah(k, pinggul=(0, 0, z))
def berjalan(T, k, t, titik, a, d, arah0, arah1, putar=.38, tas=False):
    """jalan dari titik[0] ke titik[1]; telapak yang menapak tidak meluncur. arah1 = hadap akhir (derajat)"""
    A, B = Vector((*titik[0], 0)), Vector((*titik[1], 0)); u = seg(t, a, d); e = u*(1+.0) if u < .7 else .7+.3*(1-max(0, 1-(u-.7)/.3)**1.6)*.72+.3*.28*io((u-.7)/.3)
    T.G.location = A.lerp(B, e); pt = io(seg(t, a+d-putar*.75, putar)); T.G.rotation_euler[2] = math.radians(lerp(arah0, arah1, pt)); j = (1-pt)*seg(t, a-.01, .02) if t >= a else 1
    (ly, lz), (ry, rz), p = langkah_((B-A).length*e/T.G.scale[0]); x = S(2*pi*p)*j; tambah(k, pinggul=(0, 0, j*(-.035+.022*abs(Co(2*pi*p)))), condong=(4*j, 0, 7*x), kepala_rot=(-2*j, 0, -6*x))
    L, R = k['kaki_ki'], k['kaki_ka']; k['kaki_ki'] = (lerp(L[0], -.10, j), lerp(L[1], ly, j), lerp(L[2], lz, j)+.05*S(pi*seg(t, a+d-.10, .20))); k['kaki_ka'] = (lerp(R[0], .10, j), lerp(R[1], ry, j), lerp(R[2], rz, j)+.05*S(pi*seg(t, a+d+.06, .20))); k['arah_ki'] = tuple(v*(1-j) for v in k['arah_ki']); k['arah_ka'] = tuple(v*(1-j) for v in k['arah_ka'])
    q = lambda s, z: (s*.30, -s*.26*S(2*pi*p+pi/2), z)
    if not tas: k['ki'] = tuple(lerp(m, n, j) for m, n in zip(k['ki'], q(-1, .72)))
    if tas != 'dua': k['ka'] = tuple(lerp(m, n, j) for m, n in zip(k['ka'], q(1, .72)))
    return j, x

def getar(t, a, f=4, r=6): return math.exp(-r*(t-a))*S(2*pi*f*(t-a)) if t > a else 0
def tampil(o, v):
    for q in [o, *o.children_recursive]: q.hide_render = not v
