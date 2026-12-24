"""Poster potret Dio di showroom, cahaya sore. python potret_dio.py <keluaran.png> [lebar] [sampel]"""
import sys, os, gaya; from gaya import *
simpan = []; asli = SS.Tokoh
def catat(*a): simpan.append(asli(*a)); return simpan[-1]
SS.Tokoh = catat; SS.coin = lambda *a, **k: empty((0, 0, -50)); g1(); D = simpan[0]
D.G.location = (0, -1.2, 0); D.G.rotation_euler[2] = math.radians(14)
D.pose(ki=(-.36, -.06, .70), siku_ki=(-1, .35, .1), ka=(.36, -.40, 1.02), siku_ka=(1, .1, -.8), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='senyum', alis=.05, condong=(0, -2, -3), kepala_rot=(-2, 4, -9), lirik=(-.6, 0))
for o in list(bpy.data.objects):
    if o.type == 'LIGHT' and o.data.type == 'AREA': o.data.energy *= .75
lampu('AREA', (-3.2, -6.5, 4.6), (0, -1.2, 2.6), 170, '#FFE3C2', 2.2); lampu('AREA', (2.6, 1.6, 4.6), (0, -1.2, 2.9), 230, '#FFD29A', 1.0); lampu('AREA', (-2.8, 1.2, 4.0), (0, -1.2, 2.8), 120, '#9CC4FF', 1.0)
cam = bpy.context.scene.camera; cam.data.lens = 142; aim(cam, (0, -1.2, 2.55), 14, -3, 3); cam.data.dof.focus_distance = 13.55; cam.data.dof.aperture_fstop = 1.1; bpy.context.scene.view_settings.exposure = -.12
w = int(sys.argv[2]) if len(sys.argv) > 2 else 1080; render(os.path.abspath(sys.argv[1]), w, w*16//9, int(sys.argv[3]) if len(sys.argv) > 3 else 64)
