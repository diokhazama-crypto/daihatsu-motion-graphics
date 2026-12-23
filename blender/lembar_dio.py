"""Character sheet Dio. python lembar_dio.py <folder> <badan,wajah,wajah34,depan,samping,belakang,sepatu,sepatu2> [skala] [sampel]"""
import sys, os
from tokoh import *
L = dict(ki=(-.34, -.05, .69), ka=(.34, -.05, .69), kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0))
JEMPOL = dict(L, ki=(-.27, -.36, 1.0), siku_ki=(-1, .2, -.6), bentuk_ki='jempol', jempol_ki=(0, 0, 1))
MUNDUR = dict(L, ka=(.40, .22, .80), ki=(-.40, .22, .80))
#        [(x, putar, pose, mulut)], sasaran, jarak, azimut, elevasi, lensa, lebar, tinggi
A = dict(badan=([(-1.77, 0, JEMPOL, 'senyum'), (-.59, -35, L, 'senyum'), (.59, 90, L, 'senyum'), (1.77, 180, L, 'senyum')], (0, 0, 1.03), 16, 0, 4, 222, 1500, 600),
         wajah=([(0, 0, L, 'senyum')], (0, 0, 1.745), 9, 0, 1, 355, 480, 560), wajah34=([(0, 32, L, 'tawa')], (0, 0, 1.745), 9, 0, 1, 355, 480, 560),
         depan=([(0, 0, L, 'senyum')], (.02, 0, 1.12), 9, 0, 6, 350, 480, 560), miring=([(0, 90, L, 'senyum')], (0, 0, 1.745), 9, 0, 1, 355, 480, 560), samping=([(0, 62, MUNDUR, 'senyum')], (0, 0, 1.04), 9, 0, 4, 400, 480, 560), belakang=([(0, 180, L, 'senyum')], (0, 0, 1.22), 9, 0, 5, 330, 480, 560),
         sepatu=([(0, 28, L, 'senyum')], (0, -.05, .12), 9, 0, 14, 430, 700, 400), sepatu2=([(0, 90, L, 'senyum')], (.08, 0, .11), 9, 0, 5, 560, 700, 400))
if __name__ == '__main__':
    d, k, spp = sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1, int(sys.argv[4]) if len(sys.argv) > 4 else 40; os.makedirs(d, exist_ok=True)
    for nm in sys.argv[2].split(','):
        T, t, j, az, el, ln, w, h = A[nm]; reset(); stage('#F4F5F7', power=1.15, fill=.5); lantai = [o for o in bpy.data.objects if o.type == 'MESH']
        cahaya(jarak=7, t=(0, 0, 1.4), kuat=.75)
        for x, r, p, m in T: Tokoh('dio', (x, 0, 0), r).pose(mulut=m, **p)
        for o in lantai: o.is_shadow_catcher = True
        bpy.context.scene.render.film_transparent = True; bpy.context.scene.render.image_settings.color_mode = 'RGBA'; camera(t, j, az, el, ln); render(os.path.abspath(f'{d}/raw_{nm}.png'), int(w*k), int(h*k), spp)
