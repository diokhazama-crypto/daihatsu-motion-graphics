"""Video perpisahan, penutup bagian atas layar (30 fps, nomor frame video): f 1500-1709, Pak Muhajir di depan dealer Imbon saat senja. 1080x960 (9:8).
  python pisah_tutup_imbon.py <folder> <awal> <akhir> [skala] [sampel]      # f1500.png dst; file yang sudah ada dilewati
bingkai(f) menyiapkan satu frame; adegan dibangun sekali lalu dipakai ulang. Susunan disamakan dengan pisah_makassar.py (berdiri)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dealer_imbon as DI, pisah_gerak as PG; from pisah_gerak import V, S, hal, seg_
import bpy, math
from ruang import lampu_area
A0, A1, FPS = 1500, 1709, 30; W0, H0 = 1080, 960; ADEGAN = {}
TOKOH = (0, -6.8, 0); KAM_Y = -12.05

def bangun():
    DI.LANGIT['sore'] = ([(0, '#FFD08A'), (.05, '#FFB46C'), (.15, '#E8A08C'), (.30, '#8E93BE'), (.55, '#4A74B8'), (.9, '#2A509A')], '#FFC792', .95, .95)      # warna langit sama dengan dealer Makassar
    H = DI.muka('sore'); sc = bpy.context.scene; sc.render.use_motion_blur = False
    m = H['matahari']; m.data.energy = 4.2; m.data.color = DI.lin('#FFC690'); m.data.angle = math.radians(1.2); m.rotation_euler = V((-.70, -.72, .46)).to_track_quat('Z', 'Y').to_euler()      # bayangan panjang ke kanan belakang
    o = lampu_area((-4.6, -12.4, 4.4), 3, 300, '#FFD0A4', (0, -6.8, 2.6)); o.visible_glossy = False; o.visible_camera = False
    M = PG.Muhajir(TOKOH, 4, 1.5); c = bpy.data.cameras.new('k'); c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = 30; c.clip_end = 900; c.dof.use_dof = False; K = bpy.data.objects.new('k', c); sc.collection.objects.link(K); sc.camera = K; K.rotation_euler = (math.pi/2, 0, 0)
    def g(t):
        k = PG.napas(PG.tegak(M), t, .6); angguk = S(math.pi*hal((t-5.95)/.95))                          # anggukan kecil di detik terakhir
        k['kepala_rot'] = tuple(V(k['kepala_rot'])+V((9*angguk, 0, 0))); k['condong'] = tuple(V(k['condong'])+V((1.6*angguk, 0, 0))); k.update(senyum=.40, naik=.8, lirik=(0, 0))
        PG.pasang(M, k, PG.KEDIP(t, 1.15, 3.35, 5.2)); K.location = (.08-.16*seg_(t, 0, 7), KAM_Y+.40*seg_(t, 0, 7), 2.6)
    return g
def bingkai(f):
    if not ADEGAN: ADEGAN['g'] = bangun()
    ADEGAN['g']((f-A0)/FPS); bpy.context.view_layer.update()

if __name__ == '__main__':
    A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); sk = float(A[3]) if len(A) > 3 else 1; spp = int(A[4]) if len(A) > 4 else 24
    for f in range(int(A[1]), int(A[2])+1):
        p = f'{A[0]}/f{f:04d}.png'
        if os.path.exists(p) or not A0 <= f <= A1: continue
        bingkai(f); DI.gambar(p, round(W0*sk/2)*2, round(H0*sk/2)*2, spp)
