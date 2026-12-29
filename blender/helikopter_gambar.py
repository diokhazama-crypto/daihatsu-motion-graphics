"""Gambar helikopter Seri Sales di set dealer. Perlu berkas dari branch lain di folder yang sama:
dealer_imbon.py + dealer_imbon_aset.py + tex_imbon/ + daihatsu-logo.svg (claude/dealer-imbon), wisnu.py (claude/karakter-wisnu), muhajir.py (claude/karakter-muhajir).
python helikopter_gambar.py <folder> <draf,terbang,samping,jendela,turun> [lebar] [sampel]"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dealer_imbon as DI, helikopter as HK
from helikopter import *
def set_(suas='siang'):
    """set dealer disimpan sekali sebagai .blend sementara (membangunnya sekitar satu menit), lalu tinggal dibuka"""
    import tempfile; f = f'{tempfile.gettempdir()}/heli_set_{suas}.blend'
    if not os.path.exists(f): DI.muka(suas); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f)
    bpy.ops.wm.open_mainfile(filepath=f); lib._m.clear(); return Helikopter()
def draf(): H = set_(); H.letak((0, 0, 0), -52); H.lampu(0, 1, 0); kamera((2.5, -21.5, 6.2), (-.25, 0, 4.0), 38)
def terbang():
    H = set_(); H.letak((0, -2, 13.5), -57, -7, 5); H.baling(.13, 1); H.lampu(0, 1, .0); from muhajir import Muhajir; M = Muhajir(); H.duduk(M, 'bos_ka', kepala_rot=(4, 0, -30)); print(H.periksa(M, True)); kamera((2.5, -27.5, 4.4), (.25, -2, 12.9), 42)
def samping(): H = set_(); H.letak((-.2, 0, 0), 0); H.pintu(1, 'kanan'); H.lampu(0); kamera((-.95, -27.5, 2.7), (-.95, 0, 4.5), 34)
def jendela():
    from wisnu import Wisnu, EKSPRESI
    H = set_(); H.letak((0, 0, 15), 0, -3, 0); H.baling(.13, 1); W = Wisnu(); H.duduk(W, 'bos_ka', kepala_rot=(-3, 0, -64), mulut='tenang'); print(H.periksa(W, True)); H.lampu(0, 1, 0, 3.2); p = H.dunia((-.42, -.8, 1.52)); kamera(p+Vector((1.3, -5.3, -.15)), p, 50)
def turun():
    from muhajir import Muhajir
    H = set_(); H.letak((0, 0, 0), 0); H.pintu(1, 'kanan'); H.lampu(0); M = Muhajir(); H.turunkan(M, (-.80, -2.68, 0), 'kanan'); M.pose(**POSE_TURUN); kamera((1.5, -12.5, 1.25), (-.55, 0, 3.15), 40)
POSE_TURUN = dict(kaki_ki=(-.12, .40, .357), kaki_ka=(.12, -.10, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 6), ki=(-.40, .03, .70), siku_ki=(-1, .5, -.3), ka=(.36, -.30, .82), siku_ka=(1, .5, -.4), bentuk_ki='santai', bentuk_ka='santai', kepala_rot=(-3, 0, 8), condong=(0, 0, 4), mulut='senyum')
if __name__ == '__main__':
    d, w, spp = sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 360, int(sys.argv[4]) if len(sys.argv) > 4 else 10; os.makedirs(d, exist_ok=True)
    for nm in sys.argv[2].split(','): t0 = time.time(); globals()[nm](); t1 = time.time(); jepret(f'{d}/{nm}.png', w, w*16//9, spp); print(f'{nm}: bangun {t1-t0:.1f}, render {time.time()-t1:.1f} dtk', flush=True)
