"""Seri Sales gaya sinematik: 5 adegan yang sama, cahaya film + latar blur. Argumen sama dengan seri_sales.py
python sinematik.py <folder> 1,2,3,4,5 [lebar] [sampel]  |  python sinematik.py anim <folder> 1,2,3,4,5 [lebar] [sampel] [langkah]"""
import sys, os; import seri_sales as SS
from gaya import *
from gaya import _mat
Tokoh.wajah = wajah_terbuka

def terang(peta):
    """ubah kuat cahaya material yang menyala: {warna: kuat}"""
    for k, m in _mat().items():
        if k[0] in peta and k[4]: bsdf(m)['Emission Strength'].default_value = peta[k[0]]
def fokus(p, f, lensa=60):
    """fokus menempel di titik p walau kamera bergerak; lensa sama dengan adegan asli supaya komposisi tetap"""
    c = bpy.context.scene.camera.data; c.lens = lensa; c.dof.use_dof = True; c.dof.focus_object = empty(p); c.dof.aperture_fstop = f

def c1():
    """sore keemasan di showroom"""
    dunia('#BFD3F2', .38); terang({'#FFF0C4': 1.6})
    warnai({'#FFBE2E': ('#E9DCC6', .8), '#F5AE1C': ('#D9C7A8', .8), 'yellow': ('#8A5A34', .5), '#FFCB45': ('#A8713F', .42), '#FFF0C4': ('#FFD9A0', .5)})
    lampu('SUN', (-7, -3, 6), (0, 1, 0), 4.2, '#FFC27A', 2.5); lampu('AREA', (5, -6, 4), (0, 0, 1.6), 260, '#A9C6FF', 5); lampu('AREA', (3.5, 5.5, 5), (-.4, -.8, 2.2), 420, '#FFDCA8', 1.6)
    fokus((-.62, -1.2, 2), .22); return .05
def c2():
    """lembur malam: bulan biru, lampu meja hangat, cahaya layar HP"""
    dunia('#4668B8', .34); terang({'#E9DFD2': .75})
    warnai({'teal': ('#24364F', .6), '#146F75': ('#27425F', .85), '#126168': ('#203750', .85), '#2C979B': ('#3C516B', .34)})
    lampu('AREA', (-4.5, -6, 5), (0, -1.9, 1.7), 520, '#FFC98C', 2.4); lampu('AREA', (4.5, 1.5, 5), (0, -1.9, 1.9), 480, '#6FA0FF', 1.8); lampu('AREA', (0, 1.1, 3.2), (0, -3, 2.6), 60, '#CFE4FF', 2); lampu('AREA', (2.5, -7, 3), (0, 0, 2.6), 190, '#8FB0FF', 5)
    lampu('POINT', (-3.1, 5.0, 2.6), (0, 0, 0), 130, '#FFB765'); lampu('POINT', (3.1, 5.0, 2.6), (0, 0, 0), 130, '#FFB765'); fokus((0, -2.1, 2), .42); return .12
def c3():
    """tegang: sinar tajam dari samping, ruangan gelap"""
    dunia('#8FA3C9', .26); terang({'#FFE2A6': 1.5})
    warnai({'#F0563F': ('#5E2C22', .6), '#EE5B45': ('#9A4B39', .85), '#C93E2C': ('#5F2A20', .8), '#D84C38': ('#6E3226', .8), '#FF8A72': ('#A86A50', .38), '#FFD9C9': ('#C99A80', .6)})
    lampu('SUN', (-6, -4, 5), (0, 0, 0), 3.4, '#FFB46B', 2); lampu('AREA', (5, 4, 6), (.4, 1, 3), 520, '#8FB4FF', 2); lampu('AREA', (3.5, -7, 3.5), (0, 0, 2), 230, '#B9CBFF', 5); fokus((-.6, -1.0, 2), .42); return .08
def c4():
    """DEAL: lampu sorot panggung keemasan"""
    dunia('#6C6FC9', .30); terang({'#4340A8': .22})
    warnai({'#2B2A6B': ('#2A1C46', .6), '#4340A8': ('#7A4A6E', .8), '#4B47A6': ('#4A3560', .28), '#B9B4FF': ('#C9A2B4', .6)})
    for k, m in _mat().items():
        if k[0] == '#4340A8': bsdf(m)['Emission Color'].default_value = (*lin('#C9784E'), 1)
    lampu('AREA', (-4.5, -6, 6), (0, -.9, 2.4), 780, '#FFD49A', 2.2); lampu('AREA', (-2.8, 3.5, 6.5), (0, -.9, 2.2), 520, '#FFB55E', 1.2); lampu('AREA', (3.6, 3.5, 6), (0, -.9, 2.2), 480, '#FF9FCB', 1.4); lampu('AREA', (4, -7, 3), (0, 0, 2.6), 200, '#A9B4FF', 5); fokus((0, -1.1, 2.4), .42); return .08
def c5():
    """serah terima: sore keemasan, sama dengan pembuka"""
    dunia('#C9DAF5', .42); terang({'#D8F3FB': 1.6})
    warnai({'mint': ('#8A5A34', .5), '#A5DCC0': ('#E9DCC6', .8), '#95D0B2': ('#D9C7A8', .8), '#C4EBD5': ('#A8713F', .42), '#D8F3FB': ('#FFD9A0', .5), '#9ACFE0': ('#F7C55A', .7), '#B5E0EC': ('#FBD583', .7)})
    lampu('SUN', (-7, -4, 6.5), (0, 1, 0), 4.0, '#FFC884', 2.5); lampu('AREA', (5, -6, 4), (0, 0, 1.6), 300, '#B5CDFF', 5); lampu('AREA', (3.0, 4.5, 6), (0, -.8, 2.0), 460, '#FFDCA8', 1.6); fokus((0, -1.1, 2), .30); return .03

def adegan(i):
    pose = getattr(SS, 'f'+i)(); padam(); e = globals()['c'+i](); bpy.context.scene.view_settings.exposure = e; return pose
for i in '12345': globals()['f'+i] = lambda i=i: adegan(i)
if __name__ == '__main__': SS.jalan(sys.argv[1:], globals())
