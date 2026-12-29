"""Adegan salaman video perpisahan, f 630-899 (dtk 21-30, 30 fps): Pak Muhajir dan Pak Wisnu bersalaman, Bu Mukti di antara mereka, di halaman dealer Imbon.
python pisah_salaman.py <folder> <awal> <akhir> [skala] [sampel]     skala 1 = 540x960; berkas f_####.png yang sudah ada dilewati
Beberapa proses boleh berjalan bersamaan dengan rentang berbeda. Set disimpan sekali sebagai .blend sementara lalu dibuka."""
import sys, os, time, tempfile; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, dealer_imbon as DI, helikopter as HK
from pisah_gerak import *
AWAL, AKHIR = 630, 899; PUSAT = (7.4, -6.0, 0)
def set_():
    f = f'{tempfile.gettempdir()}/pisah_salaman_set.blend'
    if not os.path.exists(f):
        DI.LANGIT['siang'] = ([(0, '#FFE2BC'), (.10, '#D5DDE4'), (.34, '#6FAEE4'), (.72, '#2F78CA'), (1, '#1F5CAC')], '#FFF1DF', .85, .95); DI.muka('siang'); q = f'{f}.{os.getpid()}.blend'; bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=q); os.replace(q, f)
    bpy.ops.wm.open_mainfile(filepath=f); lib._m.clear()
    o = bpy.data.objects['matahari']; o.data.energy = 3.9; o.data.color = lin('#FFE4C4'); o.data.angle = math.radians(5); o.rotation_euler = V((-.05, -.86, .50)).to_track_quat('Z', 'Y').to_euler()      # matahari sore dari depan, cukup ke depan supaya wajah Bu Mukti tidak tertutup bayangan
def adegan():
    set_(); H = HK.Helikopter(pilot=False); H.letak((1.9, 2.4, 0), -20); H.lampu(0); (pm, rm), (pw, rw) = posisi_salaman(PUSAT, jarak=1.12); pb, rb = posisi_mukti(PUSAT); M, W, B = Muhajir(pm, rm, 1.5), Wisnu(pw, rw, 1.5), Mukti(pb, rb, 1.5)
    c = bpy.data.cameras.new('c'); c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 36; c.clip_end = 900; K = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(K); bpy.context.scene.camera = K; K.rotation_euler = (pi/2, 0, 0)
    def f(n):
        t = (n-AWAL)/30; salaman(M, W, t); ajak(B, t, pb, rb); H.baling(0, 0, 20+30*t-1.45*t*t)
        u = seg_(t, 0, 8.4); d = 17-3*u; lebar = 3.75-.70*u; tengah = 1.90+.12*u                       # mendekat sangat pelan; kamera selalu datar, bingkai diatur dengan geseran lensa
        K.location = (PUSAT[0], PUSAT[1]-d, 2.1); c.lens = 36*d/lebar; c.shift_y = (tengah-2.1)/lebar; bpy.context.view_layer.update()
    return f, (H, M, W, B)
if __name__ == '__main__':
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); sk = float(A[3]) if len(A) > 3 else 1; spp = int(A[4]) if len(A) > 4 else 18; J = lambda n: f'{A[0]}/f_{n:04d}.png'
    F = [n for n in range(max(AWAL, int(A[1])), min(AKHIR, int(A[2]))+1) if not os.path.exists(J(n))]
    if F:
        f, _ = adegan()
        for n in F: t0 = time.time(); f(n); DI.gambar(J(n), round(540*sk), round(960*sk), spp); print(n, f'{time.time()-t0:.1f} dtk', flush=True)
