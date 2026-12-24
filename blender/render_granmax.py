"""Gambar Gran Max. python render_granmax.py <folder> <depan_serong,samping,...|poster> [skala] [sampel] [hitam|putih]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobil_granmax import *

WARNA = dict(hitam=(None, '#C4DDEB', '', .86), putih=('#F3F4F5', '#6BADD0', '_putih', .74))      # cat, latar, akhiran poster, kuat cahaya
W = 'hitam'
def studio(az=0, atas=True):
    """latar terang + panel cahaya panjang supaya bodi hitam punya garis pantulan yang jelas"""
    q = WARNA[W][3]; stage(WARNA[W][1], power=.95*q, fill=.55*q)
    for o in bpy.data.objects:
        if o.type == 'MESH': o.rotation_euler[2] = math.radians(az)               # lengkung latar selalu di belakang mobil
    def panel(p, ke, e, a, b, c):
        l = bpy.data.lights.new('panel', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = a, b; l.energy = e*WARNA[W][3]; l.color = lin(c); o = bpy.data.objects.new('panel', l); bpy.context.scene.collection.objects.link(o)
        o.location = p; o.rotation_euler = (Vector(ke)-o.location).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    if atas: panel((-1.3, 0, 4.6), (-1.3, 0, 0), 70, 3.6, 1.1, '#FFFFFF')
    else: [panel((-.5, sg*2.6, 4.4), (0, 0, .6), 45, 5.0, .4, '#FFFFFF') for sg in (1, -1)]
    for sg in (1, -1): panel((0, sg*5.0, 1.55), (0, 0, .9), 90, 6.5, .9, '#FFF3E2' if sg < 0 else '#DCE9FF')
    panel((6.0, 0, 2.6), (1.5, 0, .9), 60, 3.6, .8, '#FFFFFF'); panel((-6.0, 0, 2.6), (-1.5, 0, .9), 60, 3.6, .8, '#DCE9FF')

#          sasaran, jarak, azimut, elevasi, lensa, lebar, tinggi, opsi, (kiri, kanan)
V = dict(depan_serong=((.0, 0, .80), 11, 48, 11, 122, 1600, 1000, dict(steer=18), None),
         samping=((0, 0, .86), 14, 0, 4, 190, 1600, 800, {}, None),
         belakang_serong=((-.05, 0, .82), 11, -47, 16, 122, 1600, 1000, {}, None),
         depan=((0, 0, .90), 14, 90, 5, 205, 1200, 1200, {}, None),
         belakang=((0, 0, .86), 14, -90, 6, 205, 1200, 1200, {}, None),
         detail_lampu=((1.95, -.36, .78), 7, 60, 7, 190, 1200, 900, dict(lights=1.2), None),
         detail_bak=((-.85, 0, .85), 9, -38, 32, 92, 1200, 900, dict(bak=.5), None),
         tiga_pintu=((-.85, 0, .70), 10, -42, 30, 84, 1200, 900, dict(bak=1), (.5, 1)),
         detail_kabin=((1.05, 0, 1.18), 8, 28, 9, 150, 1200, 900, {}, None), detail_roda=((1.33, -.8, .42), 7, 14, 5, 215, 1200, 900, {}, None))

def tampak(nm, d, k, spp):
    t, j, az, el, ln, w, h, op, pt = V[nm]; reset(); studio(az, abs(az) != 90); G = granmax(color=WARNA[W][0], **op)
    if nm == 'detail_kabin':                                                 # jok terlihat, tidak tertutup pantulan panel samping
        for o in bpy.data.objects:
            if o.type == 'LIGHT' and o.name.startswith('panel') and o.location.y < -4: o.visible_glossy = False
    if pt: buka_bak(G, kiri=pt[0], kanan=pt[1])
    camera(t, j, az, el, ln); bpy.context.scene.cycles.transparent_max_bounces = 16; render(os.path.abspath(f'{d}/{nm}.png'), int(w*k), int(h*k), spp)

def poster(d, k, spp):
    """Dio di samping Gran Max, showroom sore (adegan 1 yang sama, mobilnya diganti)"""
    import gaya; SS = gaya.SS; simpan = []; asli = SS.Tokoh
    def catat(*a): simpan.append(asli(*a)); return simpan[-1]
    SS.Tokoh = catat; SS.coin = lambda *a, **k: empty((0, 0, -50)); SS.car = lambda *a, **k: simpan.append(granmax((0, 0, 0), 0, 1.38, '#BFC3C9' if W == 'putih' else WARNA[W][0], steer=20)) or simpan[-1]; gaya.g1()
    G = next(x for x in simpan if isinstance(x, bpy.types.Object)); D = next(x for x in simpan if not isinstance(x, bpy.types.Object))
    G.location = (.50, 2.3, 0); G.rotation_euler = (0, 0, math.radians(-60)); D.G.location = (-1.10, -.75, 0); D.G.rotation_euler[2] = math.radians(10)
    D.pose(ki=(-.36, -.06, .70), siku_ki=(-1, .35, .1), ka=(.40, -.40, 1.04), siku_ka=(1, .1, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='senyum', alis=.05, condong=(0, -2, -3), kepala_rot=(-2, 4, -6), lirik=(-.4, 0), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, -.06, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 16))
    L = gaya.lampu
    for p, ke, e, c, z in (((5.2, 1.0, 5.0), (.8, 2, 1.2), 330, '#FFF0DC', 1.6), ((-4.6, 3.6, 4.6), (.2, 2.4, 1.4), 260, '#BFD8FF', 1.6), ((3.6, -5.5, 2.0), (1.5, .5, .9), 130, '#FFFFFF', 1.6), ((-1.0, 6.2, 5.2), (.6, 2.6, 1.8), 220, '#FFD9A6', 1.4)): L('AREA', p, ke, e*(.25 if W == 'putih' else 1), c, z).visible_glossy = False
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_camera = o.visible_glossy = False
    q = L('AREA', (4.8, -2.5, 5.2), (1.2, 1.5, 1.2), 90, '#FFFFFF', 1); q.data.shape = 'RECTANGLE'; q.data.size, q.data.size_y = .5, 5     # garis kilau panjang di bodi hitam
    import latar; latar.ubin('#FFCB45', (-9, 9), (-10, -5), 1.0, .05)
    cam = bpy.context.scene.camera; cam.data.lens = 63; aim(cam, (.24, 0, 2.0), 15.7, 0, 10); bpy.context.scene.view_settings.exposure = -.08; cam.data.dof.focus_distance = 14.9; cam.data.dof.aperture_fstop = 1.0
    bpy.context.scene.cycles.transparent_max_bounces = 16; render(os.path.abspath(f'{d}/poster_granmax{WARNA[W][2]}.png'), int(1080*k), int(1920*k), spp)

if __name__ == '__main__':
    d, k, spp = sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1, int(sys.argv[4]) if len(sys.argv) > 4 else 48; W = sys.argv[5] if len(sys.argv) > 5 else 'hitam'; os.makedirs(d, exist_ok=True)
    for nm in (V if sys.argv[2] == 'semua' else sys.argv[2].split(',')): (poster(d, k, spp) if nm == 'poster' else tampak(nm, d, k, spp))
