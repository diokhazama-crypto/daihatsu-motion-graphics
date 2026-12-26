"""Gambar pocong. python lembar_pocong.py <folder> <utama | badan,duduk,...> [skala] [sampel]   lalu: node overlay_pocong.js <folder>"""
import sys, os
from tokoh import *
from pocong import Pocong, EKSPRESI, lompat
def brosur(P, parent=None):
    """selebaran contoh di antara dua tangan (ruang badan pocong)"""
    bpy.context.view_layer.update(); a, b = (P.tgn[n].matrix_world@Vector((.085, .0, .018)) for n in ('ki', 'ka')); G = P.G.matrix_world.to_3x3(); X = (b-a).normalized(); U = (G@Vector((0, -.42, 1))).normalized(); U = (U-X*U.dot(X)).normalized(); c = (a+b)/2; N = X.cross(U)
    w, h = (b-a).length/2+.02, .15; q = lambda x, y, o=0: c+X*x*w+U*(y*h+.035)+N*(o+.018*(1-x*x)); k = 12
    lb = lambda x0, x1, y0, y1, m, o: mesh([q(x0+(x1-x0)*i/k, y, o) for y in (y0, y1) for i in range(k+1)], [(i, i+1, k+2+i, k+1+i) for i in range(k)], m, None, 180)
    lb(-1, 1, -1, 1, mat('#F6F4EE', .5), 0)
    for sg in (1, -1): lb(-1, 1, .55, 1, mat('#D3222F', .45), .0015*sg); lb(-.75, .75, -.25, .4, mat('#8FB9DC', .5), .0015*sg); [lb(-.75, .75-.3*i, y, y+.07, mat('#8A8F99', .6), .0015*sg) for i, y in enumerate((-.5, -.72))]
E = EKSPRESI
def bangku(): box((.62, .46, .30), (0, .47, 0), mat('#8A8F99', .7), None, .03)
W, WH = (0, 0, 1.77), (480, 560)
#        [(x, putar, pose)], sasaran, jarak, azimut, elevasi, lensa, lebar, tinggi
A = dict(badan=([(-1.5, 0, {}), (-.5, -35, {}), (.5, 90, {}), (1.5, 180, {})], (0, 0, 1.22), 16, 0, 4, 184, 1500, 700),
    netral=([(0, 0, {})], W, 9, 0, 2, 268, *WH), baca=([(0, 0, E['baca'])], (0, -.1, 1.62), 9, 0, 5, 232, *WH), bisik=([(0, 0, E['bisik'])], (.03, -.1, 1.70), 9, 0, 2, 240, *WH), bahagia=([(0, 0, E['bahagia'])], W, 9, 0, 2, 268, *WH), kaget=([(0, 0, E['kaget'])], (0, 0, 1.80), 9, 0, 2, 257, *WH),
    duduk=([(0, 38, dict(duduk=1))], (0, .1, 1.05), 11, 0, 5, 172, *WH), mendarat=([(0, 20, {**E['bahagia'], 'tekan': .74, 'jambul': (0, .05)})], (0, 0, 1.15), 11, 0, 4, 150, *WH), naik=([(0, 20, {**E['bahagia'], **lompat(.40), 'tekan': 1.14})], (0, 0, 1.55), 11, 0, 4, 114, *WH),
    tangan=([(0, 18, dict(E['baca'], lirik=(0, 0), atas=60, kepala_rot=(0, 0, 0)))], (0, -.1, 1.22), 9, 0, 5, 266, *WH), tinggi=([(.62, 0, {})], (0, 0, 1.22), 14, 0, 3, 170, 760, 700))
def lembar(d, nama, k, spp):
    for nm in nama:
        T, t, j, az, el, ln, w, h = A[nm]; reset(); stage('#F4F5F7', power=1.0, fill=.42); lantai = [o for o in bpy.data.objects if o.type == 'MESH']; cahaya(jarak=7, t=(0, 0, 1.4), kuat=.62)
        for x, r, p in T:
            P = Pocong((x, 0, 0), r).pose(**p)
            if nm in ('baca', 'tangan'): brosur(P)
        if nm == 'duduk': e = empty(rot=38); b = bangku() or bpy.context.scene.objects[-1]; b.parent = e; z = P.duduk_di().z; b.location.y *= 1.09; z *= 1.09; b.scale.z = z/.30; print('tinggi duduk', P.duduk_di())
        if nm == 'tinggi': Tokoh('dio', (-.62, 0, 0), 0).pose(mulut='senyum', ki=(-.34, -.05, .69), ka=(.34, -.05, .69), kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0)); [(lambda q: print(n, 'puncak', max((q.matrix_world@Vector(c)).z for c in q.bound_box)))(o) for n, o in [('pocong', P.o)]]
        for o in lantai: o.is_shadow_catcher = True
        s = bpy.context.scene; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; camera(t, j, az, el, ln); render(os.path.abspath(f'{d}/raw_{nm}.png'), int(w*k), int(h*k), spp)
if __name__ == '__main__':
    d, k, spp = sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else 1, int(sys.argv[4]) if len(sys.argv) > 4 else 40; os.makedirs(d, exist_ok=True); n = sys.argv[2].split(',')
    if 'utama' in n: import kuburan; kuburan.utama(f'{d}/pocong_utama.png', k, spp)
    lembar(d, [x for x in (A if n == ['semua'] else n) if x != 'utama'], k, spp)
