"""Poster Dio dan Ayla merah di showroom, cahaya sore. python poster_ayla.py <keluaran.png> [lebar] [sampel]"""
import sys, os, gaya; from gaya import *; from mobil_ayla import ayla
simpan = {}; asli = SS.Tokoh
def tokoh(*a): simpan['dio'] = asli(*a); return simpan['dio']
def mobil(*a): simpan['mobil'] = ayla(*a, steer=-16, lights=.25); return simpan['mobil']
SS.Tokoh = tokoh; SS.car = mobil; SS.coin = lambda *a, **k: empty((0, 0, -50)); g1(); D, M = simpan['dio'], simpan['mobil']
M.location = (-.02, 1.0, 0); M.rotation_euler = (0, 0, math.radians(-63)); M.scale = (1.31,)*3
D.G.location = (-1.13, -1.30, 0); D.G.rotation_euler[2] = math.radians(10); D.G.scale = (1.46,)*3
D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.42, -.32, 1.17), siku_ka=(.8, 0, -1), bentuk_ka='jempol', jempol_ka=(0, 0, 1), mulut='tawa', alis=-.1, naik=1, condong=(0, 2, 0), kepala_rot=(0, 3, 6),
       kaki_ki=(-.13, 0, 0), kaki_ka=(.15, -.04, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 18))
lampu('AREA', (-3.4, -7, 5), (0, 0, 1), 230, '#FFE8CC', 3); lampu('AREA', (3.6, -5.5, 2.6), (.8, -.6, .8), 150, '#FFF3E2', 3); lampu('AREA', (0, 1, 6.5), (0, .6, .5), 170, '#FFE2B8', 3)
cam = bpy.context.scene.camera; cam.data.lens = 78; aim(cam, (.03, 0, 1.88), 15.5, 0, 8); cam.data.dof.focus_distance = 14.6; cam.data.dof.aperture_fstop = .5; bpy.context.scene.view_settings.exposure = -.12; bpy.context.scene.cycles.transparent_max_bounces = 16
w = int(sys.argv[2]) if len(sys.argv) > 2 else 1080; render(os.path.abspath(sys.argv[1]), w, w*16//9, int(sys.argv[3]) if len(sys.argv) > 3 else 64)
