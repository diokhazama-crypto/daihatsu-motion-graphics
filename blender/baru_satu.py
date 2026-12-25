"""Cerita 10 detik "Baru Satu?!": empat adegan untuk diperiksa (gambar, bukan video).
python baru_satu.py <folder> <s1,s2,s3,s4,kartu> [skala] [sampel]     lalu: python3 teks_baru_satu.py <folder>"""
from spv_kambing import *
from ruang import *
from juragan import Juragan
from hendra import Hendra

def pasang(T, titik, sisi='ki', **k):
    """pose dengan satu tangan tepat di titik dunia"""
    T.pose(**k)
    for _ in range(2): bpy.context.view_layer.update(); T.pose(**{**k, sisi: tuple(T.badan.matrix_world.inverted() @ Vector(titik))})
def kertas_warna(n, pusat, sebar, seed=1, hindar=()):
    r = random.Random(seed); W = ('#D3122E', '#F2C21E', '#2F6FD0', '#35A05F', '#F08A1D', 'white')
    for i in range(n):
        p = [pusat[j]+r.uniform(-1, 1)*sebar[j] for j in range(3)]
        if any(abs(p[0]-x) < w and abs(p[2]-z) < h and p[1] < -.8 for x, z, w, h in hindar): continue
        box((.085, .004, .050), p, mat(W[i % 6], .5), None, 0, [r.uniform(0, 180) for _ in range(3)])
def kamera(t, tinggi, el=2.5, az=0, d=14.5, fok=(0, -1.2, 2.3), f=.9):
    camera(t, d, az, el, 36*d/tinggi); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty(fok); c.dof.aperture_fstop = f
BIASA = dict(kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14))
def lampu3(): lampu_area((-3.5, -6, 5), 2, 200, '#FFE0B8', (0, -1, 2.3)); lampu_area((3.2, 1.4, 4.6), 1.2, 170, '#FFC68F', (0, -1, 2.6))

def s1():
    """SPV menunjuk papan target, Dio keringatan"""
    siapkan('marketing'); lampu3(); H = Hendra((.86, -1, 0), -30, 1.5); H.pose(ka=(.30, -.13, .66), siku_ka=(1, .3, .2), ki=(-.50, .06, 1.60), siku_ki=(-1, .1, -.6), bentuk_ki='tunjuk', jempol_ki=(0, -1, 0), mulut='bentak', mata='lebar', alis=.5, urat=1, condong=(5, 0, 0), kepala_rot=(3, 0, -4))
    D = Tokoh('dio', (-.92, -1, 0), 24, 1.5); D.pose(ki=(-.16, -.27, .90), ka=(.16, -.27, .90), siku_ki=(-1, .5, -.3), siku_ka=(1, .5, -.3), mulut='gelombang', mata='lebar', alis=-.9, naik=1, lirik=(3, 1.5), keringat=2, condong=(-5, 0, 0), kepala_rot=(-3, 0, 4)); kamera((-.05, 0, 2.75), 8.9, 6)
def s2():
    """Dio di showroom, merapikan rambut"""
    siapkan('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (-.4, -1, 2)); D = Tokoh('dio', (-.35, -1.4, 0), 10, 1.5)
    D.pose(ka=(.345, -.20, 1.76), siku_ka=(1, .1, .1), bentuk_ka='buka', jempol_ka=(-.2, -1, .3), ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), mulut='tawa', mata='buka', alis=-.3, naik=1, condong=(-2, 4, 0), kepala_rot=(0, 6, -4), **BIASA); kamera((0, 0, 2.75), 9.0, 6, fok=(-.35, -1.8, 2.3))
def s3():
    """juragan menjabat tangan Dio di depan Ayla merah, konfeti turun"""
    siapkan('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); M = (0, -1.62, 1.52); D = Tokoh('dio', (-.70, -1.2, 0), 32, 1.5); B = Juragan((.70, -1.2, 0), -32, 1.5)
    pasang(D, (M[0]+.035, M[1], M[2]), 'ki', siku_ki=(-.5, .3, -1), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.36, -.10, 1.55), siku_ka=(1, .2, -.5), mulut='tawa', mata='buka', alis=-.5, naik=1, kepala_rot=(0, 3, 4)); pasang(B, (M[0]-.035, M[1], M[2]), 'ki', siku_ki=(-.5, .3, -1), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.30, -.13, .66), siku_ka=(1, .3, .2), mulut='', mata='buka', alis=0, kepala_rot=(0, -3, -4)); bicara(B, 'tawa')
    kertas_warna(150, (0, -.8, 3.4), (2.5, 1.6, 3.0), 4, ((-.70, 2.65, .60, .72), (.70, 2.65, .60, .72))); kamera((0, 0, 2.75), 9.0, 6)
def s4():
    """Dio bangga membawa SPK, SPV di belakangnya melotot"""
    siapkan('marketing'); lampu3(); H = Hendra((.62, -.35, 0), -16, 1.5); H.pose(ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), ka=(.30, -.13, .66), siku_ka=(1, .3, .2), mulut='bentak', mata='lebar', alis=.5, urat=1, condong=(10, 0, 0), kepala_rot=(6, 0, -10), lirik=(-3, -1.5))
    D = Tokoh('dio', (-.62, -1.5, 0), 10, 1.5); D.pose(ki=(-.22, -.42, 1.02), siku_ki=(-1, .3, -.4), ka=(.22, -.42, 1.02), siku_ka=(1, .3, -.4), mulut='gelombang', mata='lebar', alis=-.8, naik=1, lirik=(4, 1), keringat=1, kepala_rot=(0, 2, 6), **BIASA); spk(D.badan, (0, -.43, .92), (-6, 0, 0), .80, False, ('1 AYLA', 'MERAH')); kamera((-.05, 0, 2.75), 8.9, 6, fok=(0, -1.0, 2.4), f=1)
def kartu():
    reset(); stage('#D9DCE1', power=1.35, fill=.5); D = Tokoh('dio'); D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.27, -.12, .68), siku_ka=(1, .25, .1)); camera((0, 0, .84), 8, 0, 2, 520)

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 36; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','): globals()[n](); render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round((1080 if n == 'kartu' else 1920)*k), spp)
