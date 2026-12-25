"""Set lokale coffee Tanah Grogot (acuan 3 foto dari pengguna): 'depan' = muka toko waktu senja, 'dalam' = ruang makan, 'rapat' = ruang meja panjang.
python grogot.py <folder> depan,dalam,rapat [lebar] [sampel] [lebar|tegak]      (0,0,0) = tempat tokoh berdiri, kamera dari -Y"""
from kafe import *
KAM_GROGOT = dict(depan=dict(lebar=((-.6, 4, 5.55), 19.6, 3, -2, 50), tegak=((0, 0, 3.7), 17.5, 2, 1, 50)), dalam=dict(lebar=((0, 3, 2.7), 14.2, -7, 6, 46), tegak=((0, 0, 2.75), 14, -4, 4, 48)), rapat=dict(lebar=((-.6, 3.2, 2.55), 12.2, -29, 11, 40), tegak=((0, 0, 2.7), 14, -10, 6, 48)))
NAVY, KRIM = '#23506E', '#9A9089'
def huruf(s, size, loc, m, G=None, w=800, align='LEFT', depth=.03, bevel=.003): o = _t(s, size, loc, m, G, depth=depth, bevel=bevel, align=align); o.data.font = bpy.data.fonts.load(f'{HERE}/fonts/Nunito-{w}.ttf', check_existing=True); o.data.space_character = 1; return o
from lib import text as _t, HERE
def logo_(loc, h, G=None, col='#FFFFFF', nyala=0, tambahan=None, col2=None, celah='#23506E', depth=.03, tengah=True, rot=0):
    """logo lokale: huruf bulat, 'o' = biji kopi miring; tambahan 'coffee' (tipis) atau 'select' (tebal)"""
    g = empty(loc, rot, h, G); q = empty(parent=g); m = mat(col, .35, 0, .3, nyala); x = 0
    def lb(o): bpy.context.view_layer.update(); return min(v[0] for v in o.bound_box), max(v[0] for v in o.bound_box), max(v[1] for v in o.bound_box)
    o = huruf('l', 1, (0, 0, 0), m, q, depth=depth); a, b, _ = lb(o); xo = huruf('x', 1, (0, 0, 0), m, q); X = lb(xo)[2]; bpy.data.objects.remove(xo); x = b+.035; r = X*.56
    N = 56; al = math.radians(-32); E_ = [(1.06*r*Co(2*pi*i/N), .93*r*S(2*pi*i/N)) for i in range(N)]; E_ = [(u*Co(al)-v*S(al), u*S(al)+v*Co(al)) for u, v in E_]; cx, cz = x+r, X*.5; hull([(cx+u, y, cz+v) for u, v in E_ for y in (-depth, depth)], m, q, .008)
    P = [Vector((u*Co(al)-v*S(al)+cx, -depth-.004, u*S(al)+v*Co(al)+cz)) for u, v in ((-r*1.05, .02*r), (-r*.5, .16*r), (0, 0), (r*.5, -.16*r), (r*1.05, -.02*r))]; selang(catmull(P, 6), [.020]*len(catmull(P, 6)), mat(celah, .5), q, 5)
    o = huruf('kale', 1, (0, 0, 0), m, q, depth=depth); a, b, _ = lb(o); o.location.x = cx+r+.03-a; x = o.location.x+b
    if tambahan: o = huruf(tambahan, 1, (0, 0, 0), mat(col2 or col, .35, 0, .3, nyala), q, 400 if tambahan == 'coffee' else 800, depth=depth); a, b, _ = lb(o); o.location.x = x+(.20 if tambahan == 'coffee' else .10)-a; x = o.location.x+b
    if tengah: q.location.x = -x/2
    return g
def marmer(nama='marmer', ubin=1.15):
    """keramik motif marmer cokelat madu, mengilap"""
    m = bpy.data.materials.new(nama); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF'].inputs; L = t.links.new; N = t.nodes.new; g = N('ShaderNodeTexCoord'); n = N('ShaderNodeTexNoise'); r = N('ShaderNodeValToRGB'); br = N('ShaderNodeTexBrick'); n.inputs['Scale'].default_value = 2.3; n.inputs['Detail'].default_value = 12; n.inputs['Roughness'].default_value = .70; n.inputs['Distortion'].default_value = .7; L(g.outputs['Object'], n.inputs['Vector']); L(n.outputs[0], r.inputs[0]); c = r.color_ramp; c.elements[0].position = .36; c.elements[0].color = (*lin('#B98D5E'), 1); c.elements[1].position = .62; c.elements[1].color = (*lin('#DFC6A0'), 1); c.elements.new(.47).color = (*lin('#CBA473'), 1); c.elements.new(.53).color = (*lin('#D5B588'), 1)
    br.offset = 0; br.squash = 1; br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = ubin; br.inputs['Row Height'].default_value = ubin; br.inputs['Mortar Size'].default_value = .008; br.inputs['Mortar'].default_value = (*lin('#8A6844'), 1); L(g.outputs['Object'], br.inputs['Vector']); L(r.outputs[0], br.inputs['Color1']); L(r.outputs[0], br.inputs['Color2']); L(br.outputs[0], b['Base Color']); b['Roughness'].default_value = .13; b['Coat Weight'].default_value = .4; return m
def plester(col, k=.12):
    m = mat(col, .85).copy(); t = m.node_tree; n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 9; n.inputs['Detail'].default_value = 5; b = t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = k; g = t.nodes.new('ShaderNodeTexCoord'); t.links.new(g.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs[0], b.inputs['Height']); t.links.new(b.outputs[0], t.nodes['Principled BSDF'].inputs['Normal']); return m
def palem(loc, s=1, seed=0, pot='#F4F6F7', n=9, G=None):
    """palem areka dalam pot"""
    g = empty(loc, seed*47, s, G); R = random.Random(seed); cyl(.25, .62, (0, 0, 0), mat(pot, .5, 0, .2), g, .02, r2=.31, n=32); cyl(.29, .02, (0, 0, .58), mat('#3A2A1E', .95), g, 0, n=24); D = [mat(c, .5, 0, .15) for c in ('#4E9A3F', '#3C8436', '#6BB04A')]
    for i in range(n):
        a = i*2.4+R.uniform(-.3, .3); L = R.uniform(1.0, 1.5); T = R.uniform(1.5, 2.3); C_ = [Vector((Co(a)*L*u**1.5, S(a)*L*u**1.5, .55+T*(u-.36*u**3))) for u in (k/16 for k in range(17))]; selang(C_, [.020*(1-.75*k/16) for k in range(17)], mat('#8FA84A', .5), g, 5); nn = Vector((-S(a), Co(a), 0)); vs, fs = [], []
        for k in range(5, 17):
            c = C_[k]; t = (C_[k]-C_[k-1]).normalized(); l = .52*S(pi*min(1, (k-3.5)/14))+.08
            for sg in (1, -1):
                d = (nn*sg*.86+t*.62).normalized(); w = t*.034; q = len(vs); vs += [c, c+d*l*.5+w+Vector((0, 0, .03)), c+d*l*.5-w+Vector((0, 0, .03)), c+d*l+Vector((0, 0, -.16*l))]; fs += [(q, q+1, q+3, q+2)]
        mesh(vs, fs, D[i % 3], g, 60)
def tabung(P, r, m, G): selang([Vector(p) for p in P], [r]*len(P), m, G, 7)
def bantal(pts, tebal, m, G, bev=.04): hull([(x, y, z+h) for x, y, z in pts for h in (0, tebal)], m, G, bev)
def sandaran(w, z0, z1, y, lengk, tebal, m, G, sudut=.09, n=16):
    """sandaran melengkung bersudut bulat"""
    vs = []; K = 8
    for k in range(K+1):
        v = k/K; z = z0+(z1-z0)*v; ww = w*(1-(abs(2*v-1)**4)*sudut*2)
        for i in range(n+1): u = -1+2*i/n; vs.append((ww*S(u*lengk)/S(lengk), y-ww*.55*(1-Co(u*lengk)), z))
    o = mesh(vs, [(k*(n+1)+i, k*(n+1)+i+1, (k+1)*(n+1)+i+1, (k+1)*(n+1)+i) for k in range(K) for i in range(n)], m, G, 180); d = o.modifiers.new('t', 'SOLIDIFY'); d.thickness = tebal; d.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = tebal*.4; b.segments = 3; b.limit_method = 'ANGLE'
def kursi_krem(loc, rot, G=None):
    """kursi kulit cokelat muda rangka besi hitam; menghadap -Y"""
    g = empty(loc, rot, 1, G); c, h = kain('#A9825B', .55, 160, .15), mat('#15161B', .4, .4); N = 28; hull([(.40*Co(a)*(1+.12*abs(S(2*a))), .37*S(a)*(1+.12*abs(S(2*a))), z) for a in (2*pi*i/N for i in range(N)) for z in (.80, .90)], c, g, .04); sandaran(.43, 1.12, 1.52, .42, .75, .085, c, g, .14)
    for s in (1, -1): tabung([(s*.30, -.28, .80), (s*.36, -.36, 0)], .022, h, g); tabung([(s*.40, .42, 0), (s*.33, .37, .80), (s*.30, .47, 1.24), (s*.24, .49, 1.30)], .022, h, g)
    tabung([(-.24, .49, 1.30), (.24, .49, 1.30)], .022, h, g); tabung([(-.33, .36, .78), (.33, .36, .78)], .020, h, g)
def kursi_kayu(loc, rot, G=None):
    """kursi kayu jati sandaran lengkung, dudukan hijau zaitun; menghadap -Y"""
    g = empty(loc, rot, 1, G); k, c = mat('#7A4A2A', .45, 0, .25), kain('#77725A', .6, 160, .15); hull([(x, y, z) for x, y in ((.38, -.36), (-.38, -.36), (.31, .34), (-.31, .34)) for z in (.83, .91)], c, g, .04); [box((.70, .05, .07), (0, y, .75), k, g, .01) for y in (-.32, .30)]; [box((.05, .62, .07), (s*.32, 0, .75), k, g, .01) for s in (1, -1)]
    for s in (1, -1): selang([Vector((s*.34, -.34, .86)), Vector((s*.37, -.38, 0))], [.036, .024], k, g, 7); selang(catmull([(s*.36, .46, 0), (s*.31, .32, .82), (s*.30, .36, 1.2), (s*.31, .44, 1.52)], 5), [.024+.012*min(1, i/5) for i in range(16)], k, g, 7)
    sandaran(.42, 1.44, 1.66, .47, .62, .055, k, g, .10)
def kursi_kulit(loc, rot, G=None):
    """kursi cangkang kulit gelap kaki hitam; menghadap -Y"""
    g = empty(loc, rot, 1, G); c, h = mat('#3A2A26', .38, 0, .35), mat('#121317', .45, .3); C_ = [(-.42, .86, .36), (-.38, .82, .40), (-.1, .79, .43), (.18, .81, .43), (.34, .92, .42), (.42, 1.12, .41), (.47, 1.36, .38), (.50, 1.54, .28), (.51, 1.60, .14)]; C_ = catmull([(w, y, z) for y, z, w in C_], 4); n = 14; vs = []
    for w, y, z in C_:
        for i in range(n+1): u = -1+2*i/n; vs.append((w*S(u*1.25)/S(1.25), y-(.10*u*u if z > 1 else 0), z+(.10*abs(u)**3 if z < 1.1 else .02*u*u)))
    o = mesh(vs, [(k*(n+1)+i, k*(n+1)+i+1, (k+1)*(n+1)+i+1, (k+1)*(n+1)+i) for k in range(len(C_)-1) for i in range(n)], c, g, 180); d = o.modifiers.new('t', 'SOLIDIFY'); d.thickness = .06; d.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .02; b.segments = 3; b.limit_method = 'ANGLE'
    for sx in (1, -1): tabung([(sx*.24, -.22, .78), (sx*.42, -.44, 0)], .026, h, g); tabung([(sx*.24, .22, .78), (sx*.42, .46, 0)], .026, h, g); tabung([(sx*.26, -.24, .74), (sx*.26, .24, .74)], .018, h, g)
def meja_putih(loc, G=None, w=1.15): g = empty(loc, 0, 1, G); box((w, w, .055), (0, 0, 1.34), mat('#F7F8F8', .14, 0, .6), g, .02); cyl(.065, 1.34, (0, 0, 0), mat('#BFC3C7', .22, .95), g, 0, n=24); cyl(.42, .035, (0, 0, 0), mat('#BFC3C7', .25, .95), g, .01, n=48); return g
def lampu_sorot(x, y, z, r=.055, col='#F4F1EA', turun=.18): cyl(r, turun, (x, y, z-turun), mat(col, .4), None, .006, n=20); cyl(r*.8, .01, (x, y, z-turun-.006), mat('#FFE9C4', emit=12), None, 0, n=20)
def cove(a, b, r=.03, k=7): tabung([a, b], r, mat('#FFC876', emit=k), None)
def dalam():
    """ruang makan: dinding ubin hitam berlogo neon, sofa panjang, dua baris meja"""
    XL, XR, YB, H = -5.0, 5.0, 11.5, 6.6; bidang(XL-1, XR+1, -16, YB, 0, marmer()); ab, nv, pt = plester('#8F8782', .05), mat(NAVY, .7), mat('#EFEBE4', .85)
    tegak(XL-1, XR+1, 0, H, YB, ab); dk = lambda x, z0, z1, m: mesh([(x, y, z) for y in (-16, YB) for z in (z0, z1)], [(0, 1, 3, 2)], m); dk(XR+.45, 0, 5.0, plester('#B4ADA7', .05)); dk(XR+.45, 5.0, H, nv); box((.08, 27, .12), (XR+.41, -2.2, 0), mat('#23272F', .5), None, 0)
    # panel ubin hitam + neon
    g = empty((-.05, YB-.16, 0)); box((XR-XL+.9, .12, 1.95), (0, .02, 2.62), mat('#C8CDD2', .5), g, 0); w = .195; nx = int((XR-XL+.9)/w); [box((w-.014, .03, w-.014), (-nx*w/2+w*(i+.5), -.045, 2.62+w*j+.007), mat('#0B0C11', .42, 0, .15), g, .004) for i in range(nx) for j in range(10)]
    logo_((-.35, YB-.27, 3.22), 1.02, nyala=3.2, col='#EAF7FF', celah='#0B0C11', depth=.035); lampu_area((-.35, YB-.75, 3.6), 1.2, 26, '#8FD0FF', (-.35, YB, 3.6)); [cove((XL, YB-.12, z), (XR+.4, YB-.12, z)) for z in (4.62, 2.57)]; [lampu_area((x, YB-.35, 4.72), 1.2, 16, '#FFC876', (x, YB, 6.2)) for x in (-3, 0, 3)]; [lampu_area((x, YB-.35, 2.5), 1.2, 9, '#FFC876', (x, YB, .8)) for x in (-3, 0, 3)]
    # plafon: panel turun kiri + cahaya tersembunyi
    bidang(XL-1, XR+1, -16, YB, H, pt); hull([(x, y, z) for x, y in ((XL-1, -16), (XL-1, YB), (-.9, YB), (-.9, -16)) for z in (5.9, 6.1)], pt, None, .01); cove((-1.0, -16, 6.16), (-1.0, YB, 6.16), .04, 9); [lampu_area((-.8, y, 6.25), 2.2, 24, '#FFCF86', (1.6, y, 6.6)) for y in (-3, 2, 7)]
    [lampu_sorot(-3.0, y, 5.9, .10, '#8E8984', .30) for y in (-1.5, 2.0, 5.5, 9)]; [cyl(.24, .03, (1.6, y, H-.03), mat('#F7F5F0', .5), None, .01, n=32) for y in (3.2, 7)]; cyl(.10, .02, (1.6, 7, H-.05), mat('#FFF3DC', emit=5), None, 0)
    # rel lampu gantung panjang, AC
    box((.13, 15, .13), (3.35, 3.4, 4.95), mat('#F4F2EE', .4), None, .01); [tabung([(3.35, y, 5.05), (3.35, y, H)], .018, mat('#F4F2EE', .4), None) for y in (-3, .5, 4, 7.5, 10.5)]; [lampu_sorot(3.35, y, 4.95, .06, '#F4F2EE', .24) for y in (-3.2+1.45*i for i in range(10))]
    g = empty((XR+.20, 5.6, 5.10), -90); box((1.9, .46, .62), (0, 0, 0), mat('#F7F8F8', .35, 0, .4), g, .08); box((1.6, .05, .07), (0, -.24, .06), mat('#5B636D', .5), g, .01); box((.18, .01, .05), (.68, -.235, .40), mat('#7FD0A0', emit=2), g, 0)
    # panel dinding kanan bercahaya + tiang + sofa
    for a, b in ((-15.5, -2.2), (-1.6, 4.4), (5.0, 11.3)): box((.14, b-a, 2.75), (XR+.30, (a+b)/2, 1.98), plester('#C9C2BA', .05), None, .01); cove((XR+.30, a+.1, 4.80), (XR+.30, b-.1, 4.80)); cove((XR+.26, a+.1, 1.94), (XR+.26, b-.1, 1.94)); lampu_area((XR+.05, (a+b)/2, 1.95), 1.6, 26, '#FFC876', (XR+.4, (a+b)/2, 3.2))
    sf = kain('#4F5348', .5, 160, .15); [(hull([(x, y, z) for x in (XR-.55, XR+.35) for y in (Y0, Y0+2.62) for z in (.52, .86)], sf, None, .06), hull([(x+(.10 if z > 1.2 else 0), y, z) for x in (XR+.02, XR+.28) for y in (Y0, Y0+2.62) for z in (.84, 1.78)], sf, None, .06)) for Y0 in (-15+2.66*i for i in range(10))]; box((.72, 27, .5), (XR-.02, -2.2, 0), mat('#23272F', .6), None, .01)
    # kiri: jendela besar
    lg = mat('#CFE4F2', emit=.80); fr = mat('#DADDE0', .4, .3); [(box((.04, 2.7, 4.3), (XL-.62, y, .5), lg, None, 0), box((.14, .10, 4.4), (XL-.55, y-1.4, .45), fr, None, .01), box((.10, 2.8, .10), (XL-.55, y, 2.9), fr, None, 0)) for y in (-6.6+2.8*i for i in range(7))]; dk(XL-.6, 4.8, H, nv); dk(XL-.6, 0, .5, ab)
    for y in range(6): lampu_area((XL-.4, -4+2.8*y, 2.8), 2.4, 46, '#DCEEFF', (0, -4+2.8*y, .6))
    # perabot
    for i, y in enumerate((-2.6, .7, 4.0, 7.3)):
        for x in (3.18, ): [meja_putih((x+.28, y+d, 0)) for d in (0, 1.17)]; [kursi_kayu((x-.86, y+d+.02, 0), -90+(-1)**(i+k)*4) for k, d in enumerate((0, 1.17))]
        for d in (0, 1.17): x = -3.9+d; y1 = y-.1; meja_putih((x, y1, 0)); kursi_krem((x, y1+1.02, 0), 3*(-1)**i); kursi_krem((x, y1-1.02, 0), 180-4*(-1)**i)
    gelas((3.32, .75, 1.40)); gelas((3.55, 1.95, 1.40), isi='#7FB06A'); gelas((-2.55, .75, 1.40), isi='#5A2F1A'); gelas((-3.9, 4.0, 1.40)); gelas((3.4, 4.2, 1.40), isi='#E2A0B8'); cyl(.17, .02, (-3.0, .45, 1.40), mat('#FFFFFF', .2, 0, .5), None, .005, n=32); ball(.10, (-3.0, .45, 1.46), mat('#DD9A45', .45), None, 3, (1.2, .8, .6))
    palem((-5.0, -1.2, 0), 1.25, 1); palem((-5.0, 9.9, 0), 1.2, 2); palem((4.9, 11.0-.4, 0), .01, 3); return lambda t: None
def rapat(kumpul=None):
    """ruang meja panjang lantai atas; kumpul = daftar kursi (x, y, rot) untuk adegan duduk (meja lebih pendek dan rendah)"""
    YB, XR, H = 7.6, 4.6, 6.3; bidang(-40, 40, -16, YB, 0, marmer()); ab, nv, pt = plester('#A79F9B', .35), mat(NAVY, .7), mat('#EDE8DF', .85); bidang(-40, 40, -16, YB, H, pt)
    x0, x1, z0, z1 = -5.6, 2.9, 2.05, 4.55; [mesh([(a if a > -12 else -40, YB, c), (b, YB, c), (b, YB, d), (a if a > -12 else -40, YB, d)], [(0, 1, 2, 3)], m) for a, b, c, d, m in ((-12, XR, 0, z0, ab), (-12, x0, z0, z1, ab), (x1, XR, z0, z1, ab), (-12, XR, z1, 4.62, ab), (-12, XR, 4.62, H, nv))]
    for a, b, c, d in ((XR, YB, XR, 3.2), (XR, 3.2, 40, 3.2)): [mesh([(a, b, p), (c, d, p), (c, d, q), (a, b, q)], [(0, 1, 2, 3)], m) for p, q, m in ((0, 4.62, ab), (4.62, H, nv))]
    box((44.6, .06, .16), (-17.7, YB-.03, 0), mat('#23272F', .5), None, 0); box((.06, 4.4, .16), (XR-.03, 5.4, 0), mat('#23272F', .5), None, 0); box((35.4, .06, .16), (XR+17.7, 3.17, 0), mat('#23272F', .5), None, 0)
    # jendela + pohon di luar
    fr = mat('#E9ECEE', .4, 0, .2); kc = mat('#E4F0F5', .02, 0, .4, 0, .95); g = empty((0, YB+.05, 0)); [box((x1-x0+.2, .22, .12), ((x0+x1)/2, 0, z), fr, g, .01) for z in (z0-.06, z1-.06)]; n = 3; w = (x1-x0)/n
    for i in range(n+1): box((.12, .22, z1-z0), (x0+w*i, 0, z0), fr, g, .01)
    for i in range(n):
        X = x0+w*i+.06
        for sd, xx, rt in ((0, X, -38 if i != 1 else -52), (1, X+w-.12, 38)): q = empty((xx, .08, z0+.06), rt*(-1), 1, g); s = 1 if sd == 0 else -1; L_ = w/2-.10; [box((.07, .06, z1-z0-.2), (s*(.035+(L_-.07)*k), 0, 0), fr, q, .005) for k in (0, 1)]; [box((L_, .06, .07), (s*L_/2, 0, z), fr, q, .005) for z in (0, z1-z0-.27)]; box((L_-.1, .015, z1-z0-.3), (s*L_/2, 0, .06), kc, q, 0)
    box((90, .1, 34), (0, 40, -8), mat('#EAF4FB', emit=1.5), None, 0); [pohon((x, y, -4.2), k, i) for i, (x, y, k) in enumerate(((-9, 17, 1.15), (-4.5, 15, 1.05), (.2, 17, 1.1), (4.6, 15.5, 1.0), (-13, 20, 1.3), (9, 21, 1.4)))]; l = bpy.data.lights.new('s', 'SUN'); l.energy = 5; l.color = lin('#FFF3D8'); o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector((.35, 1, -.75)).to_track_quat('-Z', 'Y').to_euler(); atap = box((60, 30, .1), (0, -7.0, 6.6), pt, None, 0); atap.visible_camera = False
    # meja panjang bercelah di tengah (memanjang ke belakang)
    G = empty((-1.9, 3.1, 0)); k = mat('#5B3524', .32, 0, .35); kg = mat('#6A4030', .30, 0, .4); Lm, Wm = (4.6, 1.9) if kumpul else (7.0, 2.3); G.scale.z = .82 if kumpul else 1; G.rotation_euler[2] = pi/2 if kumpul else 0; [box(((Wm-.16)/2, Lm, .24), (s*(Wm+.16)/4, 0, 1.24), k, G, .015) for s in (1, -1)]; [box((.18, .85, .24), (0, s*(Lm/2-.425), 1.24), k, G, .0) for s in (1, -1)]; box((.17, Lm-1.7, .14), (0, 0, 1.24), mat('#2A1712', .6), G, 0); [box(((Wm-.2)/2, Lm-.05, .004), (s*(Wm+.16)/4, 0, 1.480), kg, G, 0) for s in (1, -1)]; box((Wm/2, Lm-1.2, 1.24), (0, 0, 0), mat('#6B6764', .7), G, .01)
    for x, y, rt in kumpul or (): kursi_kulit((y, -x, 0), rt-90, G)
    for i in range(0 if kumpul else 5): y = -2.75+1.38*i; kursi_kulit((-1.28, y, 0), 90+4*(-1)**i, G); kursi_kulit((1.28, y, 0), -90+5*(-1)**(i+1), G)
    for q in ((-3.45, 3.1), (-.35, 3.1)) if kumpul else ((-1.9, 1.55), (-1.9, 4.75)):                          # dua lampu kotak panjang
        g = empty((*q, 0), 90 if kumpul else 0); lz = 4.75 if kumpul else 4.35; box((.30, 2.5, .28), (0, 0, lz), mat('#E7E3DC', .45), g, .01); box((.22, 2.4, .02), (0, 0, lz-.015), mat('#FFF1D2', emit=4.5), g, 0); [tabung([(0, d, lz+.25), (0, d, H)], .025, mat('#E7E3DC', .45), g) for d in (-.9, .9)]; lampu_area((*q, lz-.1), 1.6, 60, '#FFE9C4', (*q, 0))
    [(cyl(.15, .02, (x, y, H-.02), pt, None, .005, n=28), cyl(.11, .02, (x, y, H-.03), mat('#FFE9C4', emit=7), None, 0, n=28)) for x, y in ((-5, .5), (-5, 5), (2.2, 1), (2.2, 5), (6, 1.5))]
    g = empty((XR+1.5, 3.08, 2.85)); box((.62, .26, .52), (0, 0, 0), mat('#F7F8F8', .3, 0, .4), g, .05); ball(.05, (0, -.135, .27), mat('#8FA0B0', .2, 0, .5), g, 3, (.8, .2, 1.5)); box((.36, .10, .05), (0, -.02, -.04), mat('#FFFFFF', .8), g, .01); palem((XR+.95, 2.45, 0), 1.1, 4)
    if kumpul: return lambda t: None
    for x, y, c in ((-2.5, 1.0, '#B07A4A'), (-1.25, 2.4, '#5A2F1A'), (-2.45, 3.8, '#7FB06A')): gelas((x, y, 1.485), isi=c)
    g = empty((-1.25, .95, 1.485), -70); box((.62, .44, .025), (0, 0, 0), mat('#B9BEC5', .3, .7), g, .01); q = empty((0, .21, .02), parent=g); q.rotation_euler[0] = -.35; box((.62, .02, .42), (0, 0, 0), mat('#B9BEC5', .3, .7), q, .01); box((.57, .005, .37), (0, -.013, .025), mat('#2F6FD0', .3, emit=.7), q, 0); return lambda t: None
def langit_senja():
    m = bpy.data.materials.new('senja'); m.use_nodes = True; t = m.node_tree; N = t.nodes; N.clear(); L = t.links.new; g = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); e = N.new('ShaderNodeEmission'); o = N.new('ShaderNodeOutputMaterial'); L(g.outputs['Generated'], sx.inputs[0]); L(sx.outputs[2], r.inputs[0]); c = r.color_ramp; c.elements[0].position = .08; c.elements[0].color = (*lin('#F3CDBB'), 1); c.elements[1].position = .95; c.elements[1].color = (*lin('#5F7FAE'), 1); c.elements.new(.24).color = (*lin('#D9CFE0'), 1); c.elements.new(.48).color = (*lin('#A3BCE0'), 1); L(r.outputs[0], e.inputs[0]); L(e.outputs[0], o.inputs[0]); q = mesh([(-95, 60, -2), (95, 60, -2), (95, 60, 46), (-95, 60, 46)], [(0, 1, 2, 3)], m); q.visible_shadow = False
def helm(loc, rot, col): g = empty(loc, rot); ball(.24, (0, 0, 0), mat(col, .15, 0, .8), g, 4, (1.05, .95, .95)); ball(.225, (-.045, 0, -.02), mat('#15161B', .08, 0, 1), g, 4, (1.0, .9, .62))
def depan(papan=True):
    """muka toko dua lantai waktu senja"""
    langit_senja(); Y = 6.2; asp = bpy.data.materials.new('aspal'); asp.use_nodes = True; t = asp.node_tree; b = t.nodes['Principled BSDF'].inputs; n = t.nodes.new('ShaderNodeTexNoise'); g = t.nodes.new('ShaderNodeTexCoord'); r = t.nodes.new('ShaderNodeValToRGB'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 12; n.inputs['Roughness'].default_value = .8; t.links.new(g.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[0].color = (*lin('#4B4C50'), 1); r.color_ramp.elements[1].position = .68; r.color_ramp.elements[1].color = (*lin('#75757A'), 1); t.links.new(r.outputs[0], b['Base Color']); b['Roughness'].default_value = .75; bidang(-60, 60, -30, 60, 0, asp)
    tr = plester('#A89A88', .2); box((26, 3.4, .30), (0, Y-1.4, 0), tr, None, .03); box((26, .5, .02), (0, 2.65, .0), mat('#2B2C30', .9), None, 0); hull([(x, y, z) for x in (4.6, 9.6) for y, z in ((2.1, .0), (3.2, .0), (3.2, .31))], tr, None, .01)
    X0, X1, F = -10.4, 9.8, .30; kr = plester('#C9A878', .06); tg = plester('#8B7F78', .06); fr = mat('#C2BDB5', .35, .5); kc = mat('#E8E4DA', .02, 0, .3, 0, .95); bur = mat('#D6CDBE', .7, 0, 0, 0, .55)
    # isi ruangan
    bidang(X0, X1, Y, Y+5, F+.02, marmer()); tegak(X0, X1, F, 4.9, Y+4.2, plester('#B99A78', .04)); [mesh([(x, y, z) for y in (Y, Y+4.2) for z in (0, 6)], [(0, 1, 3, 2)], plester('#B99A78', .04)) for x in (X0, X1)]; bidang(X0, X1, Y-.1, Y+4.3, 4.7, mat('#F1E3CC', .85)); cove((X0, Y+4.05, 1.95), (1.2, Y+4.05, 1.95), .04, 8); cove((X0, Y+4.05, 4.55), (X1, Y+4.05, 4.55), .04, 8); sf = kain('#5A4A3E', .55, 160, .15); box((11.4, .5, .55), (-4.6, Y+3.7, F), sf, None, .05); box((11.4, .22, 1.0), (-4.6, Y+3.98, F+.5), sf, None, .05)
    for i in range(7): x = -9.6+1.6*i; meja_putih((x, Y+2.7, F), None, .95); kursi_krem((x, Y+1.75, F), 180+6*(-1)**i); i % 2 or gelas((x, Y+2.6, F+1.40), isi=('#B07A4A', '#5A2F1A')[i//2 % 2])
    [lampu_area((x, Y+2.0, 4.6), 3, 105, '#FFB765', (x, Y+4.2, 2.0)) for x in (-8.6, -4.6, -.6, 3.6, 7.6)]; box((5.6, .8, 1.5), (6.4, Y+3.2, F), mat('#F1ECE2', .4), None, .02); mesin((6.0, Y+3.1, F+1.52)); etalase((8.0, Y+3.1, F+1.52)); layar((5.4, Y+4.1, 2.75), 1.4, 1.2, 'KOPI', ('KOPI SUSU', 'AMERICANO'), None, NAVY); barista((7.2, Y+4.0, .55), 0)
    [gantung_(x, Y+1.4, 3.7, .2) for x in (5.2, 6.8, 8.4)]
    # tiang, kaca, garis buram bertulisan
    til = (-10.2, -6.15, .55, 3.35, 9.6); zt = 4.35; [box((.72, .60, zt-F), (x, Y, F), tg, None, .02) for x in til]; [box((.05, .02, zt-F), (x+d, Y-.305, F), mat('#6E645E', .8), None, 0) for x in til for d in (-.12, .12)]; box((X1-X0, .5, .30), ((X0+X1)/2, Y, F-.02), tg, None, .02); box((X1-X0+.2, .75, .26), ((X0+X1)/2, Y-.10, zt), mat('#D8D0C6', .6), None, .02)
    for a, b, k in ((-9.84, -6.51, 2), (-5.79, .19, 3), (3.71, 9.24, 3)):
        w = (b-a)/k; box((b-a, .015, zt-F-.3), ((a+b)/2, Y, F+.28), kc, None, 0); [box((.09, .12, zt-F-.28), (a+w*i, Y, F+.28), fr, None, .01) for i in range(k+1)]; [box((b-a, .12, .08), ((a+b)/2, Y, z), fr, None, .01) for z in (F+.28, zt-.08)]
        for i in range(k): X = a+w*(i+.5); box((w-.10, .012, .95), (X, Y-.02, F+.36), bur, None, 0); box((w-.10, .012, .34), (X, Y-.02, 2.05), bur, None, 0); logo_((X, Y-.035, 2.135), .25, col='#6A5F56', tambahan='coffee', celah='#D6CDBE', depth=.004)
    # pintu di x .9..3
    box((2.1, .015, 3.7), (1.95, Y+.05, F+.30), kc, None, 0); [box((.10, .12, 3.8), (x, Y+.03, F+.28), fr, None, .01) for x in (.95, 1.95, 2.95)]; [tabung([(x, Y-.12, 1.4), (x, Y-.12, 2.9)], .032, mat('#17181D', .4, .3), None) for x in (1.78, 2.12)]; box((1.5, .06, .26), (1.95, Y+.6, 3.75), mat('#FFFFFF', emit=4), None, .05)
    # lis krem bercahaya + genteng hitam
    box((X1-X0+.2, .5, 1.25), ((X0+X1)/2, Y+.02, zt+.24), kr, None, .02); [lampu_area((x, Y-1.0, 5.75), 1.6, 34, '#FFAE4A', (x, Y-.2, 4.9)) for x in (-9, -6, -3, 0, 3, 6, 9)]
    ht = mat('#1D1F24', .55, 0, .2); hull([(x, y, z) for x in (X0-.5, X1+.6) for y, z in ((Y-1.7, 5.80), (Y-1.7, 5.98), (Y+.4, 6.55), (Y+.4, 5.86))], ht, None, .02); [selang([Vector((X0-.4+.36*i, Y-1.72, 6.00)), Vector((X0-.4+.36*i, Y+.4, 6.58))], [.085]*2, ht, None, 5) for i in range(59)]; box((X1-X0+1, 2.0, .03), ((X0+X1)/2+.05, Y-.7, 5.77), mat('#F1E3CC', .8), None, 0); [lampu_sorot(-9.6+1.6*i, Y-1.15, 5.77, .07, '#F4F1EA', .03) for i in range(13)]
    box((3.5, .16, .66), (-8.0, Y-.36, 4.78), mat('#23272F', .5), None, .02); box((3.36, .04, .54), (-8.0, Y-.46, 4.84), mat('#F6EFE2', .6, emit=.35), None, .01); huruf('Menemani Harimu', .31, (-8.0, Y-.485, 5.0), mat('#3B4048', .5), None, 800, 'CENTER', .003, 0)
    # lantai atas: papan biru garis putih, jendela terbuka, balkon bata putih
    U0, U1 = -2.7, 9.0; bl = mat('#40708F', .65); [box((U1-U0, .3, .575), ((U0+U1)/2, Y+1.0, 6.3+.64*i), bl, None, .008) for i in range(8 if True else 0)]; box((U1-U0, .22, 5.2), ((U0+U1)/2, Y+1.05, 6.3), mat('#F4F8FB', .6, emit=.15), None, 0); box((U1-3.3, .3, 1.35), ((3.3+U1)/2, Y+1.0, 11.4), bl, None, .01); box((.32, 4, 6.5), (U1, Y+3, 6.3), bl, None, .01)
    def jendela(cx, z, w, h, k, buka):
        g = empty((cx, Y+.82, z)); box((w+.2, .10, h+.2), (0, 0, -.1), fr2, g, .01); box((w, .06, h), (0, -.04, 0), mat('#F2B45E', emit=.75) if buka else mat('#8E9AA0', .3, 0, .4), g, 0); [box((.08, .14, h), (-w/2+w*i/k, -.06, 0), fr2, g, .005) for i in range(k+1)]
        if buka:
            for i in range(k): s = 1 if i % 2 == 0 else -1; q = empty((-w/2+w*(i+(0 if s > 0 else 1))/k, -.10, 0), -s*62, 1, g); L_ = w/k-.06; [box((.07, .05, h), (s*(.035+(L_-.07)*j), 0, 0), fr2, q, .005) for j in (0, 1)]; [box((L_, .05, .07), (s*L_/2, 0, zz), fr2, q, .005) for zz in (0, h-.07)]; box((L_-.1, .012, h-.1), (s*L_/2, 0, .05), kc, q, 0)
            [box((.10, .02, .07), (0, 0, 0), mat('#FFFFFF', emit=6), empty((-.25+.5*j, -.09, h*.42+.36*j), 0, 1, g), 0) for j in ()]; tabung([(-.45, -.085, h*.40), (-.10, -.085, h*.72)], .035, mat('#FFFFFF', emit=6), g); tabung([(-.05, -.085, h*.55), (.30, -.085, h*.87)], .035, mat('#FFFFFF', emit=6), g)
    fr2 = mat('#F1F4F6', .4, 0, .2); jendela(.55, 7.35, 4.4, 1.75, 4, True); jendela(6.6, 7.2, 1.9, 1.75, 2, False)
    BX0 = -10.6; tegak(BX0, U0, 6.3, 11.2, Y+3.0, plester('#5E5550', .05)); box((U0-BX0+.2, .4, 1.35), ((BX0+U0)/2, Y+.75, 6.3), mat('#B9C7D2', .8), None, .01); [box((.50, .05, .15), (BX0+.3+.55*i+(.27 if j % 2 else 0), Y+.53, 6.36+.19*j), mat(('#DCE6EE', '#CBD8E2', '#D3DEE7')[(i*2+j) % 3], .85), None, .02) for i in range(14) for j in range(7)]; box((U0-BX0+.3, .55, .09), ((BX0+U0)/2, Y+.72, 7.65), mat('#E8EDF1', .6), None, .02); [tabung([(BX0+.2, Y+.7, z), (U0-.1, Y+.7, z)], .035, mat('#C2C7CC', .3, .8), None) for z in (8.05, )]; [tabung([(x, Y+.7, 7.7), (x, Y+.7, 8.05)], .03, mat('#C2C7CC', .3, .8), None) for x in (-10, -7.6, -5.2, -3.0)]
    ak = mat('#8A8478', .5, 0, .2, .12); [box((2.5, .05, 1.35), (BX0+1.3+2.62*i, Y+.55, 9.75), ak, None, .01) for i in range(3)]; [box((.08, .1, 1.4), (BX0+2.62*i, Y+.55, 9.72), ht, None, 0) for i in range(4)]; [(ball(.13, (x, Y+.85, 10.2), mat('#FFE2A0', emit=9), None, 3), lampu_area((x, Y+1.2, 9.6), 1.2, 60, '#FFD08A', (x, Y+3, 8.6))) for x in (-9.2, -4.9)]
    box((13.9, .3, .35), (-3.7, Y+.45, 11.12), ht, None, .02); hull([(x, y, z) for x in (BX0-.4, 3.5) for y, z in ((Y-.3, 11.40), (Y-.3, 11.55), (Y+4, 12.7), (Y+4, 11.40))], ht, None, .02); [selang([Vector((BX0-.3+.36*i, Y-.32, 11.56)), Vector((BX0-.3+.36*i, Y+4, 12.72))], [.085]*2, ht, None, 5) for i in range(39)]
    logo_((-1.2, Y+.18, 9.62), 1.55, tambahan='coffee', nyala=.35, celah='#2F536E', depth=.05); rg = mat('#1D1F24', .5, .3); tabung([(-4.9, Y+.32, 9.80), (2.4, Y+.32, 9.80)], .035, rg, None); [tabung([(x, Y+.32, 9.8), (x, Y+.32, 11.2)], .04, rg, None) for x in (-4.9, -1.2, 2.4)]
    # spanduk
    P = []; nx, nz = 24, 12; [P.append((3.75+5.0*i/nx, Y+.70-.05*S(i*1.1)*S(j*.7)-.03*S(i*.5+j), 9.55+3.3*j/nz-.07*S(pi*i/nx)*(j/nz))) for j in range(nz+1) for i in range(nx+1)]; mesh(P, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)], mat('#2E8CA6', .55, 0, .1), None, 180); w_ = mat('#FFFFFF', .5, emit=.25); logo_((4.05, Y+.58, 12.15), .34, tengah=False, celah='#2E8CA6', depth=.004); [huruf(s, .36, (4.05, Y+.58, 11.62-.42*i), w_, None, 800, 'LEFT', .003, 0) for i, s in enumerate(('Siap Menemani', 'Harimu di', 'Tanah Grogot'))]; [gelas((7.0+.55*i, Y+.42, 10.35+.28*(i % 2)), isi=c, s=1.9) for i, c in enumerate(('#E2A0B8', '#B07A4A', '#5FA8E0'))]
    # depan toko: palem berlampu, papan bunga, motor
    for x, s in ((-6.15, 5), (3.35, 6), (-10.2, 7)): palem((x+.05, Y-1.1, F), 1.05, s); ball(.07, (x-.42, Y-.75, F+.08), mat('#FFC060', emit=9), None, 2); lampu_area((x-.42, Y-.62, F+.12), .3, 13, '#FFB04A', (x, Y-.3, 3.4))
    if papan:
        G = empty((-2.75, Y-1.55, F), 4); [tabung([(s*1.0, .12, 0), (s*.9, 0, 1.5)], .04, mat('#7A4A2A', .8), G) for s in (1, -1)]; box((3.0, .10, 1.62), (0, 0, .62), mat('#2F62B8', .6), G, .03); R = random.Random(5); C_ = [mat(c, .8) for c in ('#2F6FD0', '#5B93E6', '#FFFFFF')]; [ball(.095, (x, -.05, z), C_[i % 3 if i % 5 else 2], G, 2, (1, .6, 1)) for i, (x, z) in enumerate([(-1.5+.125*k, z) for k in range(25) for z in (.62, 2.24)]+[(s*1.5, .72+.125*k) for k in range(12) for s in (1, -1)])]
        for i in range(42): a = i*2.4; r_ = .43*(i/42)**.5; ball(.085, (r_*Co(a)*1.25, -.12+.1*r_, 2.42+r_*S(a)), mat(('#D3222F' if r_ < .17 else '#FFE34D' if r_ < .33 else '#FFFFFF'), .7), G, 2, (1, .6, 1))
        huruf('Soft Opening!', .36, (0, -.075, 1.66), mat('#FFFFFF', .5, emit=.35), G, 800, 'CENTER', .012, .002); logo_((0, -.085, 1.14), .52, G, tambahan='select', col2='#4FE0B8', celah='#2F62B8', nyala=.35, depth=.012); huruf('COFFEE & DINING', .155, (0, -.07, .88), mat('#FFFFFF', .5, emit=.35), G, 800, 'CENTER', .006, 0)
    for i, (x, y, r_, c) in enumerate(((-8.3, 1.75, 62, '#1B1D22'), (-4.6, 1.75, 66, '#22252B'), (3.7, 1.7, 70, '#1B1D22'), (5.6, 1.75, 66, '#2B2E36'))): skuter((x, y, 0), r_, c); q = Vector((x, y, 0))+Vector((-.62*Co(math.radians(r_))*1.12, -.62*S(math.radians(r_))*1.12, 1.72)); i in (0, 1) and helm(q+Vector((.25*Co(math.radians(r_)), .25*S(math.radians(r_)), -.02)), r_, ('#F4F6F7', '#15161B')[i])
    for sg, c in ((-1, '#7F8FA6'), (1, '#8E8AA0')): ruko(sg*17-.4, Y+1, 10, 7.4 if sg < 0 else 6.2, c, int(sg > 0))
    [pohon((x, 24, 0), 1.3, i+20) for i, x in enumerate((-26, 15, 23, 29))]; return lambda t: None
def cahaya_depan():
    dunia_('#A9BCE4', .85); lampu_area((-4, -12, 11), 10, 1500, '#C9D6F5', (0, 6, 7)); lampu_area((0, 2.8, 4.8), 7, 240, '#FFC27A', (0, -1, .5)); bpy.context.scene.view_settings.exposure = .05
def cahaya_dalam(): dunia_('#F1ECE6', .42); lampu_area((0, -9, 5), 5, 170, '#FFF1E0', (0, 2, 1.5)); lampu_area((1.2, 1, 6.3), 6, 190, '#FFE6C4', (1, 1.5, 0)); bpy.context.scene.view_settings.exposure = -.10
def cahaya_rapat(): dunia_('#EAF1F6', .50); lampu_area((-1.4, 7.2, 3.4), 4.5, 330, '#E9F4FF', (-1.4, 0, .5)); lampu_area((2, -9, 5), 5, 190, '#FFF1E0', (0, 2, 1.5)); lampu_area((1, -1, 6.1), 5, 130, '#FFEBD0', (1, 0, 0)); bpy.context.scene.view_settings.exposure = -.05
def siapkan_grogot(n, **k):
    reset(); g = globals()[n](**k); globals()['cahaya_'+n]()
    if n != 'depan':
        for o in bpy.data.objects:
            if o.type == 'LIGHT': o.visible_glossy = False
    return g
if __name__ == '__main__':
    A = sys.argv[1:]; w = int(A[2]) if len(A) > 2 else 1080; spp = int(A[3]) if len(A) > 3 else 40; v = A[4] if len(A) > 4 else 'lebar'; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        siapkan_grogot(n); camera(*KAM_GROGOT[n][v])
        if v == 'tegak':
            px = dict(depan=0, dalam=.1, rapat=.65)[n]; D = Tokoh('dio', (px, -1.6 if n == 'rapat' else -1.0, 0), -4 if n == 'rapat' else 4, 1.5)
            if n == 'depan': D.pose(ki=(-.56, -.16, 1.42), siku_ki=(-.4, 0, -1), bentuk_ki='buka', jempol_ki=(1, 0, 0), ka=(.27, -.12, .68), siku_ka=(1, .25, .1), mulut='tawa', kepala_rot=(0, -4, 5), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14))
            else: D.pose(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.34, 1.16), siku_ka=(.9, .2, -.6), mulut='senyum' if n == 'dalam' else 'tawa', kepala_rot=(0, 4, 4), kaki_ki=(-.14, 0, 0), kaki_ka=(.15, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14)); gelas((.36, -.45, 1.02), D.badan, s=.62)
            lampu_area((-4, -6, 5), 2.2, 620 if n == 'depan' else 200, '#FFE2BC', (0, -1, 2)); c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty((px, -1.4, 2)); c.dof.aperture_fstop = .9
        render(os.path.abspath(f'{A[0]}/grogot_{n}_{v}.png'), w, w*9//16 if v == 'lebar' else w*16//9, spp)
