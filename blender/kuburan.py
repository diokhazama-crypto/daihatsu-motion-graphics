"""Kuburan malam berkabut yang sederhana, latar pocong. from kuburan import kuburan, utama"""
import sys, os
from tokoh import *
from gulita import asap
from pocong import Pocong, EKSPRESI, campur
import lib
def lampu(j, p, t, e, c, sz=2):
    l = bpy.data.lights.new('l', j); l.energy = e; l.color = lin(c); o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(t)-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    if j == 'AREA': l.size = sz
    elif j == 'POINT': l.shadow_soft_size = sz
    return o
def tanah_z(x, y): return .035*S(x*1.3+.4)*S(y*.9)+.02*S(x*3.1+y*2.3)
def batu(col, kasar=.9, skala=6):
    m = mat(col, kasar); t = m.node_tree; b = t.nodes['Principled BSDF'].inputs
    if not b['Normal'].links:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = skala; n.inputs['Detail'].default_value = 6; q = t.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .5; q.inputs['Distance'].default_value = .03; t.links.new(n.outputs[0], q.inputs['Height']); t.links.new(q.outputs[0], b['Normal'])
    return m
def nisan(x, y, rot=0, s=1, bentuk=0, miring=0):
    """gundukan tanah, bingkai batu, dan dua nisan polos tanpa tulisan"""
    G = empty((x, y, tanah_z(x, y)-.02), rot, s); b = batu('#7E8A96' if bentuk % 2 else '#939AA0'); n = 14
    mesh([(.36*(1-j/5)**.55*Co(2*pi*i/24)*1.0, .82*(1-j/5)**.55*S(2*pi*i/24), .20*S(pi/2*j/5)+.012*S(i*2.1+j)) for j in range(6) for i in range(24)], [(j*24+i, j*24+(i+1) % 24, (j+1)*24+(i+1) % 24, (j+1)*24+i) for j in range(5) for i in range(24)], batu('#4A3B30', .95, 9), G, 180, 1e-4)
    for yy, h in ((-.92, .50), (.92, .62)):
        A = empty((0, yy, 0), 0, 1, G); A.rotation_euler = (math.radians(miring*.6), math.radians(miring), 0)
        P = [(-.17, 0), (.17, 0), (.18, h*.66)]+([(.18*Co(a*pi/n), h*.66+(.20 if bentuk == 0 else .13)*S(a*pi/n)) for a in range(1, n)] if bentuk < 2 else [(.10, h*.80), (.07, h*.98), (0, h*1.08), (-.07, h*.98), (-.10, h*.80)])+[(-.18, h*.66)]
        hull([(p, q, z) for p, z in P for q in (-.045, .045)], b, A, .014) if bentuk < 2 else [hull([(p, q, z) for p, z in L for q in (-.045, .045)], b, A, .012) for L in (P[:3]+[(-.18, h*.66), (.10, h*.80), (-.10, h*.80)], P[3:8])]
        box((.46, .17, .07), (0, 0, -.01), b, A, .015)
def kamboja(x, y, s=1, seed=1):
    G = empty((x, y, 0), seed*70, s); R = random.Random(seed); k = batu('#5D5A60', .9, 12); d = mat('#33513F', .7); b = mat('#F4EFE4', .6); q = mat('#E9B94A', .6)
    def cab(p, a, L, r, n):
        e = p+a*L; m = p.lerp(e, .5)+Vector((R.uniform(-.1, .1), R.uniform(-.1, .1), 0))*L; P = [p*(1-t)**2+m*2*t*(1-t)+e*t*t for t in (i/8 for i in range(9))]; selang(P, [r*(1-.28*i/8) for i in range(9)], k, G, 4)
        if n == 0:
            for i in range(6): t = 2*pi*i/6+R.random(); v = Vector((Co(t), S(t), R.uniform(-.1, .5))).normalized(); w = v.cross(Vector((0, 0, 1))).normalized()*.045; mesh([e, e+v*.12+w, e+v*.27+w*.7, e+v*.34, e+v*.27-w*.7, e+v*.12-w], [(0, 1, 2, 3, 4, 5)], d, G)
            if R.random() < .75:
                for i in range(5): t = 2*pi*i/5; ball(.035, e+Vector((Co(t)*.045, S(t)*.045, .07)), b, G, 2, (1, 1, .5))
                ball(.02, e+Vector((0, 0, .085)), q, G, 2)
            return
        for i in range(3 if n > 1 else 2): t = 2*pi*(i+R.uniform(-.2, .2))/(3 if n > 1 else 2)+n; cab(e, (a*.75+Vector((Co(t), S(t), .25))*.75).normalized(), L*R.uniform(.62, .8), r*.68, n-1)
    cab(Vector((0, 0, -.1)), Vector((.15, 0, 1)).normalized(), 1.15, .15, 3)
def rumput(n, kotak, kosong, seed=4):
    R = random.Random(seed); M = []
    for k in range(4):
        vs, fs = [], []
        for i in range(9):
            a = R.uniform(0, 2*pi); h = R.uniform(.07, .17); d = Vector((Co(a), S(a), 0)); w = Vector((-S(a), Co(a), 0))*.008; p = d*R.uniform(0, .05); c = len(vs); vs += [p-w, p+w, p+d*h*.25+w*.8+Vector((0, 0, h*.6)), p+d*h*.25-w*.8+Vector((0, 0, h*.6)), p+d*h*.65+Vector((0, 0, h))]; fs += [(c, c+1, c+2, c+3), (c+3, c+2, c+4)]
        o = mesh(vs, fs, mat(('#3F5F49', '#4C6B4C', '#36564A', '#5B7150')[k], .8)); M.append(o.data); bpy.data.objects.remove(o)
    for i in range(n):
        x, y = R.uniform(*kotak[0]), R.uniform(*kotak[1])
        if kosong(x, y): continue
        o = bpy.data.objects.new('r', M[i % 4]); bpy.context.scene.collection.objects.link(o); o.location = (x, y, tanah_z(x, y)-.005); o.rotation_euler[2] = R.uniform(0, 6); o.scale = (R.uniform(.7, 1.5),)*3
def kuburan(bulan=(1.30, 15, 4.75)):
    w = bpy.data.worlds.new('w'); s = bpy.context.scene; s.world = w; w.use_nodes = True; t = w.node_tree; b = t.nodes['Background']; g = t.nodes.new('ShaderNodeTexCoord'); x = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB')
    t.links.new(g.outputs['Generated'], x.inputs[0]); t.links.new(x.outputs[2], r.inputs[0]); t.links.new(r.outputs[0], b.inputs[0]); e = r.color_ramp.elements; e[0].position = 0; e[0].color = (*lin('#5F86A8'), 1); e[1].position = .62; e[1].color = (*lin('#101C3C'), 1); q = e.new(.20); q.color = (*lin('#2F507C'), 1); b.inputs[1].default_value = .75
    N = 60; mesh([(-9+18*i/N, -6+26*j/N, tanah_z(-9+18*i/N, -6+26*j/N)) for j in range(N+1) for i in range(N+1)], [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(N) for i in range(N)], batu('#3B4238', .95, 7), None, 180)
    T = [(-1.02, 2.0, 5, 1, 0, 3), (1.08, 1.7, -6, .95, 1, -4), (-1.45, 4.6, 3, 1, 2, -5), (.95, 4.4, -4, 1, 0, 6), (-.45, 6.6, 0, 1, 1, 4), (2.6, 6.2, -5, 1.05, 2, -3), (-2.9, 6.9, 4, 1, 0, 2), (1.1, 8.6, 0, 1, 1, -4), (-1.5, 9.3, 0, 1, 0, 5)]
    for x_, y_, ro, sk, be, mi in T: nisan(x_, y_, ro, sk, be, mi)
    rumput(1500, ((-3.6, 3.6), (-2.4, 9)), lambda x, y: x*x+y*y < .07 or any(abs(x-a) < .36 and abs(y-b_) < .9 for a, b_, *_ in T)); kamboja(-1.75, 6.2, 1.35, 3); kamboja(2.7, 10.5, 1.3, 5)
    if bulan: o = ball(.80, bulan, mat('#FFF3CF', 1, emit=1.0), None, 4); o.visible_diffuse = o.visible_glossy = o.visible_shadow = False; h = asap((bulan[0], bulan[1]+.8, bulan[2]), 3.6, 3.6, '#9FC0E4', None, .8, 0, .75); h.visible_glossy = False
    for i, (x_, y_, z_, w_, h_, a, sk) in enumerate(((0, 11.5, .9, 9, 1.9, .85, 2), (-1, 7.8, .55, 6.5, 1.2, .45, 2.4), (1.2, 5.6, .35, 5, .8, .36, 2.6), (-.8, 2.3, .20, 3.6, .42, .30, 3), (.8, -.75, .06, 2.2, .24, .26, 3))): o = asap((x_, y_, z_), w_, h_, '#A9C4DC', None, .62, sk, a, i+2); o.visible_glossy = False
def lentera(x, y, s=1):
    G = empty((x, y, tanah_z(x, y)), 20, s); h = mat('#2B2A2E', .5, .6); cyl(.10, .04, (0, 0, 0), h, G, .008); cyl(.085, .05, (0, 0, .235), h, G, .01, r2=.03); o = cyl(.022, .09, (0, 0, .06), mat('#FFC06A', .5, emit=9), G, .01, r2=.006); o.visible_shadow = False
    for i in range(4): a = pi/2*i+.4; tube([(.082*Co(a), .082*S(a), .03), (.082*Co(a), .082*S(a), .24)], .006, h, G, smooth=False)
    tube([(-.07, 0, .26), (-.05, 0, .36), (.05, 0, .36), (.07, 0, .26)], .006, h, G); return lampu('POINT', (x, y, .22), (0, 0, 0), 5*s, '#FFB25C', .04)
def utama(path, k=1, spp=64):
    reset(); kuburan(); P = Pocong((0, 0, tanah_z(0, 0)), 7, varian=0, detail=1.3).pose(lirik=(-3, -3), kepala_rot=(3, 5, -4), condong=(0, -1.5, 0), jambul=(.03, 0)); lentera(-.62, -.62); print('titik', len(P.o.data.vertices))
    lampu('AREA', (-2.6, -4.2, 3.0), (0, 0, 1.45), 215, '#FFE9D0', 1.6); lampu('AREA', (2.6, 2.6, 4.0), (0, 0, 1.3), 300, '#A9D0FF', 1.4); lampu('AREA', (-2.8, 2.2, 2.6), (0, 0, 1.2), 90, '#7FB0FF', 1.4); lampu('SUN', (4, 9, 8), (0, 0, 0), .55, '#A8C6FF'); lampu('AREA', (1.6, -5, 1.6), (0, 0, 1.2), 40, '#B5CBF2', 3)
    camera((0, 0, 1.16), 7.4, 0, 1.5, 88, None); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_distance = 7.05; c.dof.aperture_fstop = 1.6; bpy.context.scene.cycles.transparent_max_bounces = 12
    render(os.path.abspath(path), int(1080*k), int(1920*k), spp)
