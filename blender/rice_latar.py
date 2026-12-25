"""Pemandangan panjang untuk perjalanan (sawah, jembatan, hajatan, jembatan, kampung), digeser di belakang mobil saat menyusun.
python rice_latar.py <keluaran.png>      gambar 6400x960; 1 satuan = 6400/96 px"""
from rice import *
def janur(x, y, h=4.2): P = catmull([Vector((x, y, 0)), Vector((x, y, h*.7)), Vector((x+.35, y, h)), Vector((x+1.0, y, h*.86))], 8); selang(P, [.06*(1-.7*i/len(P)) for i in range(len(P))], mat('#C9B04A', .7), None, 4); [selang([P[-1-3*i], P[-1-3*i]+Vector((.05, 0, -.7))], [.05, .01], mat('#E3CF5A', .7), None, 3) for i in range(5)]
def palma(x, y, h): P = catmull([Vector((x, y, 0)), Vector((x+.2, y, h*.6)), Vector((x+.1, y, h))], 6); selang(P, [.16-.07*i/len(P) for i in range(len(P))], mat('#8A6A48', .9), None, 6); [selang(catmull([P[-1], P[-1]+Vector((Co(a)*.9, S(a)*.9, .45)), P[-1]+Vector((Co(a)*1.8, S(a)*1.8, -.35))], 6), [.02+.10*S(pi*i/12) for i in range(13)], mat('#3E8F4E', .8), None, 3) for a in (2*pi*i/9 for i in range(9))]
def rumah_(x, y, c, a): box((3.6, 2.6, 2.7), (x, y, 0), mat(c, .85), None, .02); hull([(x+q*2.2, y+w, z) for q in (-1, 1) for w, z in ((-1.9, 2.6), (1.9, 2.6), (0, 4.1))], mat(a, .8), None, .02); box((.9, .05, 1.8), (x-.7, y-1.32, 0), mat('#6B4327', .6), None, .01); box((1.0, .05, .9), (x+.8, y-1.32, .9), mat('#8FC0DA', .2), None, .01)
def jembatan(x0, x1):
    box((x1-x0, 30, .1), ((x0+x1)/2, 17, -.16), mat('#3E8FB8', .12, 0, .8), None, 0); m = mat('#D9DDE2', .5)
    for i in range(int((x1-x0)/1.5)+1): x = x0+1.5*i; box((.16, .16, 1.15), (x, .9, 0), m, None, .01)
    for z in (.55, 1.05): box((x1-x0, .12, .12), ((x0+x1)/2, .9, z), m, None, .01)
    n = 24; P = [Vector((x0+(x1-x0)*i/n, 1.1, 1.2+4.6*S(pi*i/n))) for i in range(n+1)]; selang(P, [.16]*(n+1), mat('#C94A3A', .5), None, 6); [selang([p, Vector((p.x, 1.1, .1))], [.05, .05], mat('#C94A3A', .5), None, 4) for p in P[1:-1]]
if __name__ == '__main__':
    reset(); R = random.Random(3); langit('#6FB6E8', '#FFE1B8', 44, .85); bpy.data.objects[-1].scale = (2, 1, 1); box((130, 60, .1), (0, 28, -.12), mat('#7DB85A', .95), None, 0)
    for i in range(16): x = -52+7*i; r = R.uniform(5, 8); hull([(x+Co(a)*r, 40+S(a)*2, 0) for a in (.5*k for k in range(13))]+[(x, 40, R.uniform(5, 9)), (x+1.4, 40, 5)], mat(('#6C93A8', '#7FA6B4')[i % 2], .95), None, .3)
    J1, J2 = (-22, -13), (20, 29); air = lambda x: J1[0]-1 < x < J1[1]+1 or J2[0]-1 < x < J2[1]+1
    for r in range(9):
        for i in range(56): x = -48+1.7*i+.4*(r % 2); not air(x) and x < -10 and ball(.42, (x, 4+1.6*r, 0), mat(('#A8CF5A', '#8CBF4E', '#C7D868')[(i+r) % 3], .95), None, 2, (1.5, 1, .8))
    for i in range(24): x = -46+4*i+R.uniform(-1, 1); not air(x) and not -8 < x < 14 and (palma(x, R.uniform(6, 14), R.uniform(4, 6.5)) if i % 3 else tree((x, 9, 0), 2.6, None, 'leaf', i))
    for x, c, a in ((-34, '#E9D9B8', '#B5452F'), (33.5, '#BFDCE8', '#7A3B2C'), (38.5, '#F1D7C0', '#B5452F'), (43.5, '#D8E8C4', '#6B4A3A'), (12.5, '#F3E3C0', '#A8432F')): rumah_(x, 6.5, c, a)
    jembatan(*J1); jembatan(*J2)
    # hajatan: tenda, kursi, umbul-umbul, janur (tanpa orang)
    for i in range(4):
        x = -4+3.6*i; [cyl(.06, 3.0, (x+a, b, 0), mat('white', .5), None, 0, n=12) for a in (-1.75, 1.75) for b in (2.6, 6)]; hull([(x+a, b, 3.0) for a in (-1.85, 1.85) for b in (2.4, 6.2)]+[(x, 4.3, 4.4)], mat(('#F06CA0', '#FFF3DC')[i % 2], .7), None, .02); [hull([(x-1.8+.6*j+a, 2.4, z) for a, z in ((0, 3.0), (.6, 3.0), (.3, 2.6))]+[(x-1.8+.6*j+a, 2.42, z) for a, z in ((0, 3.0), (.6, 3.0), (.3, 2.6))], mat(('#F7B520', '#E23B3B')[j % 2], .7), None, 0) for j in range(6)]
        for j in range(3): cx = x-1.1+1.1*j; box((.55, .55, .08), (cx, 3.4, .75), mat('#D3202C', .5), None, .02); box((.55, .07, .8), (cx, 3.66, .8), mat('#D3202C', .5), None, .02); [cyl(.03, .75, (cx+a, 3.4+b, 0), mat('#D9DDE2', .3, .6), None, 0, n=8) for a in (-.23, .23) for b in (-.23, .23)]
    janur(-7.2, 1.6); janur(10.2, 1.6); [balon_((q, 2.2, 3.4+.3*(i % 2)), BAL[i % 5], .9) for i, q in enumerate((-6.2, -5.8, 8.8, 9.3))]
    cahaya_siang(); bpy.context.scene.view_settings.exposure = -.05; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; c.type = 'ORTHO'; c.ortho_scale = 96; o.location = (0, -30, 7.2+.0); o.rotation_euler = (math.radians(87), 0, 0); c.clip_end = 200; bpy.context.scene.cycles.use_light_tree = False; render(os.path.abspath(sys.argv[1]), 6400, 960, 16)
