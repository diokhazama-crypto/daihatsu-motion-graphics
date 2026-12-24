"""Render Sigra. python render_sigra.py <folder> <daftar> [skala] [sampel]
daftar: depan_serong,samping,belakang_serong,depan,belakang,lampu,lampu_belakang,velg,kabin,poster"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobil_sigra import *

def lampu(loc, ke, e, col='#FFFFFF', size=2, sy=None):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.color = lin(col); l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(ke)-o.location).to_track_quat('-Z', 'Y').to_euler(); return o

def studio(latar='#2F9C98', atas_pantul=True):
    """latar toska: bodi putih tetap terbaca, softbox panjang memberi garis pantul"""
    reset(); stage(latar, sun=(38, 0, 40), power=1.35, fill=.46, warm='#FFF3E2')
    for o in bpy.data.objects:
        if o.type == 'MESH': o.visible_diffuse = False                              # latar tidak mewarnai cat putih
    lampu((-.5, 0, 5.2), (0, 0, .6), 85, '#FFFFFF', 4.6, .7).visible_glossy = atas_pantul; lampu((5.5, -4.5, 2.6), (.6, 0, .7), 95, '#FFF1DE', 1.2, 3.2); lampu((-5.0, -4.0, 2.4), (-.6, 0, .8), 90, '#DCEBFF', 1.0, 3.0); lampu((0, 6, 3.5), (0, 0, .9), 120, '#FFFFFF', 4, 1).visible_glossy = False; bpy.context.scene.view_settings.exposure = .28

KAM = dict(  # target, jarak, azimut, elevasi, lensa, (lebar, tinggi), belok, putar mobil
    depan_serong=((.0, 0, .70), 8.6, 0, 9, 104, (1600, 1000), 20, -52), samping=((0, 0, .74), 13, 0, 3.5, 170, (1600, 900), 0, 180), belakang_serong=((0, 0, .74), 8.6, 0, 10, 104, (1600, 1000), 0, 128),
    depan=((0, 0, .76), 10, 0, 5, 172, (1200, 1000), 0, -90), belakang=((0, 0, .76), 10, 0, 5, 172, (1200, 1000), 0, 90), lampu=((.50, -1.8, .70), 7.0, 0, 8, 255, (1200, 900), 0, -58), lampu_belakang=((.40, -1.8, .86), 7.0, 0, 7, 235, (1200, 900), 0, 122), velg=((1.2625, -.8, .36), 7.0, 14, 5, 260, (1200, 900), 0, 0), kabin=((.12, -.25, 1.16), 8.0, 0, 15, 205, (1200, 900), 0, -62))

def poster(d, k, spp):
    """Dio dan Sigra di showroom seri (adegan 1 di gaya.py), cahaya sore yang dibuat lebih netral untuk cat putih"""
    import gaya; SS = gaya.SS; simpan = []; asli = SS.Tokoh, SS.car, SS.coin
    def catat(*a): simpan.append(asli[0](*a)); return simpan[-1]
    SS.Tokoh = catat; SS.coin = lambda *a, **q: empty((0, 0, -50)); SS.car = lambda *a, **q: simpan.append(sigra((.62, 1.15, 0), -52, 1.22, steer=16, lights=.6)) or simpan[-1]
    gaya.g1(); SS.Tokoh, SS.car, SS.coin = asli; G, D = simpan; drive(G, .16)
    D.G.location = (-1.12, -1.75, 0); D.G.rotation_euler[2] = math.radians(6); D.G.scale = (1.42,)*3
    D.pose(ki=(-.36, -.06, .70), siku_ki=(-1, .35, .1), ka=(.42, -.34, 1.02), siku_ka=(1, .1, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='senyum', alis=.05, condong=(0, -2, -3), kepala_rot=(-2, 4, 2), lirik=(-.1, 0), kaki_ki=(-.13, 0, 0), kaki_ka=(.13, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10))
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.color = [.45*c+.55 for c in o.data.color]; o.data.energy *= .8
    lampu((3.2, -6.5, 3.2), (.6, 1, .8), 150, '#FFF4E6', 2.6, 1.2); lampu((.6, 1.2, 6.2), (.6, 1.1, .8), 120, '#FFFFFF', 4, .8).visible_glossy = False
    c = bpy.context.scene.camera; c.data.lens = 67; aim(c, (.06, 0, 2.05), 14.6, 0, 7); c.data.dof.focus_distance = 13.6; c.data.dof.aperture_fstop = .9
    render(f'{d}/poster_sigra.png', int(1080*k), int(1920*k), spp)

if __name__ == '__main__':
    A = sys.argv[1:]; d = os.path.abspath(A[0]); os.makedirs(d, exist_ok=True); k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 64
    for n in A[1].split(','):
        if n == 'poster': poster(d, k, spp); continue
        t, j, az, el, ls, (w, h), st, rt = KAM[n]; studio(atas_pantul=n not in ('depan', 'kabin', 'lampu')); G = sigra((0, 0, 0), rt, 1, steer=st, lights=.5); drive(G, .13); camera(t, j, az, el, ls); render(f'{d}/{n}.png', int(w*k), int(h*k), spp)
