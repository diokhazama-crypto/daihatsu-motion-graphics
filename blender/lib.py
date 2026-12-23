"""Perpustakaan adegan 3D: material, bentuk dasar, mobil hatchback, kota, kamera."""
import bpy, bmesh, math, os, random
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
C = dict(red='#E3170F', ink='#14213D', yellow='#FFBE1A', cream='#F4E3C6', teal='#0F7F83', sky='#6CC3E8',
         white='#F8F5EE', green='#3FA35B', leaf='#2F8F56', leaf2='#7DBB42', road='#3B4557', orange='#F47A2A',
         wood='#8A5230', gold='#F5B21E', mint='#A9DCC3', roof='#C6492F', blue='#2F6FD0', grey='#AAB2BD', black='#0C0E13')

def lin(h):
    h = C.get(h, h).lstrip('#')
    v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v)

_m = {}
WHEELS = {}
def mat(col, rough=.55, metal=0, coat=0, emit=0, glass=0):
    k = (col, rough, metal, coat, emit, glass)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF'].inputs
    b['Base Color'].default_value = (*lin(col), 1); b['Roughness'].default_value = rough
    b['Metallic'].default_value = metal; b['Coat Weight'].default_value = coat; b['Coat Roughness'].default_value = .04
    if emit: b['Emission Color'].default_value = (*lin(col), 1); b['Emission Strength'].default_value = emit
    if glass: b['Transmission Weight'].default_value = glass; b['IOR'].default_value = 1.2
    _m[k] = m; return m

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); WHEELS.clear()

def link(name, me, m=None, parent=None, smooth=None):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    if parent: o.parent = parent
    if smooth is not None:
        for p in me.polygons: p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(smooth))
    return o

def empty(loc=(0, 0, 0), rot=0, scale=1, parent=None):
    o = bpy.data.objects.new('grp', None); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler[2] = math.radians(rot); o.scale = (scale,)*3
    if parent: o.parent = parent
    return o

def mesh(vs, fs, m, parent=None, smooth=None, merge=0):
    me = bpy.data.meshes.new('m'); me.from_pydata(vs, [], fs)
    bm = bmesh.new(); bm.from_mesh(me)
    if merge: bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return link('m', me, m, parent, smooth)

def hull(pts, m, parent=None, bevel=0, smooth=35):
    bm = bmesh.new()
    for p in pts: bm.verts.new(p)
    r = bmesh.ops.convex_hull(bm, input=bm.verts)
    bmesh.ops.delete(bm, geom=list({v for v in r['geom_interior']+r['geom_unused'] if isinstance(v, bmesh.types.BMVert)}), context='VERTS')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('h'); bm.to_mesh(me); bm.free()
    o = link('h', me, m, parent, smooth); bev(o, bevel); return o

def bev(o, w, seg=3):
    if w:
        b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return o

def box(size, loc, m, parent=None, bevel=.03, rot=(0, 0, 0)):
    """loc = titik tengah alas kotak"""
    x, y, z = size[0]/2, size[1]/2, size[2]
    vs = [(a*x, b*y, c*z) for a in (-1, 1) for b in (-1, 1) for c in (0, 1)]
    o = mesh(vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, parent)
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return bev(o, bevel)

def cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), n=48, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, h/2))
    me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free()
    o = link('c', me, m, parent, 40); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return bev(o, bevel)

def ball(r, loc, m, parent=None, sub=4, scale=(1, 1, 1)):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free()
    o = link('s', me, m, parent, 180 if sub > 2 else 1); o.location = loc; o.scale = scale; return o

_f = {}
def text(s, size, loc, m, parent=None, rot=(90, 0, 0), depth=.12, w=900, align='CENTER', bevel=.012):
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.size = size; cu.extrude = depth; cu.bevel_depth = bevel; cu.bevel_resolution = 2
    cu.font = bpy.data.fonts.load(f'{HERE}/fonts/Inter-{w}.ttf', check_existing=True); cu.align_x = align; cu.space_character = .95
    o = link('t', cu, m, parent); o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]; return o

def tube(pts, r, m, parent=None, cyclic=False, smooth=True):
    cu = bpy.data.curves.new('p', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True; cu.resolution_u = 24
    sp = cu.splines.new('BEZIER' if smooth else 'POLY')
    if smooth:
        sp.bezier_points.add(len(pts)-1)
        for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    else:
        sp.points.add(len(pts)-1)
        for b, p in zip(sp.points, pts): b.co = (*p, 1)
    sp.use_cyclic_u = cyclic
    return link('p', cu, m, parent)

# ------------------------------------------------------------------ jalan
def catmull(pts, n=24, closed=False):
    P = [Vector(p) for p in pts]; out = []; N = len(P)
    for i in range(N if closed else N-1):
        g = (lambda k: P[k % N]) if closed else (lambda k: P[max(0, min(N-1, k))])
        a, b, c, d = g(i-1), g(i), g(i+1), g(i+2)
        for j in range(n):
            t = j/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return out

def ribbon(path, w, z, m, off=0, h=.05, parent=None, closed=False):
    N = len(path); vs = []; fs = []
    for i, p in enumerate(path):
        a, b = (path[i-1], path[(i+1) % N]) if closed else (path[max(0, i-1)], path[min(N-1, i+1)])
        d = (b-a); d.z = 0; d.normalize(); n = Vector((-d.y, d.x, 0))
        l, r = p+n*(off+w/2), p+n*(off-w/2)
        vs += [(l.x, l.y, z+p.z-h), (l.x, l.y, z+p.z), (r.x, r.y, z+p.z), (r.x, r.y, z+p.z-h)]
    for i in range(N if closed else N-1):
        a, b = i*4, ((i+1) % N)*4
        fs += [(a+k, a+k+1, b+k+1, b+k) for k in range(3)]
    if not closed: fs += [(0, 1, 2, 3), tuple((N-1)*4+k for k in (3, 2, 1, 0))]
    return mesh(vs, fs, m, parent, 30)

def road(pts, w=3.4, parent=None, closed=False, dash=True, z=.06, col='road'):
    path = catmull(pts, 28, closed)
    ribbon(path, w+.36, z-.015, mat('white', .7), h=z+.02, parent=parent, closed=closed)
    ribbon(path, w, z, mat(col, .8), h=z, parent=parent, closed=closed)
    if dash:
        acc = 0; seg = [path[0]]; on = True
        for a, b in zip(path, path[1:]):
            acc += (b-a).length; seg.append(b)
            if acc > (.9 if on else .8):
                if on and len(seg) > 1: ribbon(seg, .09, z+.006, mat('white', .6), h=.004, parent=parent)
                seg = [b]; acc = 0; on = not on
    return path

# ------------------------------------------------------------------ mobil
def car(loc=(0, 0, 0), rot=0, scale=1, color='red', parent=None, steer=0, plate='AYLA', lights=0):
    G = empty(loc, rot, scale, parent)
    paint = mat(color, .28, 0, 1); blk = mat('black', .45); gls = mat('#10151F', .06, 0, .6)
    chrome = mat('#D5DAE0', .2, 1); lamp = mat('#F4FAFF', .15, 0, 1, .5+lights); tail = mat('#5E0008', .15, 0, 1)
    FW, RW, R, AR = 1.2, -1.3, .315, .375
    def itp(x, T):
        for (a, b), (c, d) in zip(T, T[1:]):
            if a <= x <= c:
                u = (x-a)/(c-a); return b+(d-b)*u
        return T[0][1] if x < T[0][0] else T[-1][1]
    def bot(x):
        z = .2+.05*max(0, (abs(x)-1.6)/.28)
        for wx in (FW, RW):
            d = abs(x-wx)
            if d < AR: z = max(z, .315+math.sqrt(AR*AR-d*d))
        return z
    TOP = [(-1.88, .98), (-1.7, 1.03), (-1.2, 1.03), (0, .985), (.8, .965), (1.2, .92), (1.6, .845), (1.8, .775), (1.88, .73)]
    top = lambda x: itp(x, TOP)
    def hw(x):
        w = .83
        if x > 1.2: w -= .17*((x-1.2)/.68)**2.6
        if x < -1.4: w -= .10*((-1.4-x)/.48)**2.4
        return w
    PR = [(0, .945), (.12, .985), (.4, 1.0), (.62, .992), (.74, 1.004), (.8, .985), (.92, .955), (1, .90)]
    def lean(x, t):
        s = max(0, (abs(x)-1.35)/.53); s = s*s
        return math.copysign(1, x)*s*(.05*math.sin(math.pi*min(1, t*1.25))-.05*t)
    def side(x, t, sg=1, o=0):
        zb = bot(x); zt = top(x); z = zb+(zt-zb)*t
        tt = (z-.2)/(zt-.2)                       # profil mengikuti tinggi asli, bukan lengkung roda
        flare = sum(.022*max(0, 1-(math.hypot(x-w, z-.315)-AR)/.09) for w in (FW, RW) if math.hypot(x-w, z-.315) < AR+.09)
        return (x+lean(x, tt), sg*(hw(x)*itp(tt, PR)+flare+o), z)
    def cap(e, u, t, o=0):
        x, y, z = side(e*1.88, t); f = 1-abs(u)**2.6
        return (x+e*(.085*f*(1-.25*t)+o), y*u, z)
    xs = sorted({round(-1.88+3.76*i/72, 4) for i in range(73)} | {round(w+AR*math.cos(math.pi*k/20), 4) for w in (FW, RW) for k in range(21)})
    ts = [0, .06, .12, .25, .4, .52, .62, .68, .74, .8, .86, .92, .97, 1]
    vs, fs = [], []
    def grid(rows):
        b = len(vs); n = len(rows[0]); [vs.extend(r) for r in rows]
        for i in range(len(rows)-1):
            for j in range(n-1): fs.append((b+i*n+j, b+i*n+j+1, b+(i+1)*n+j+1, b+(i+1)*n+j))
    for sg in (1, -1): grid([[side(x, t, sg) for t in ts] for x in xs])
    us = [-1+2*i/20 for i in range(21)]
    for e in (1, -1): grid([[cap(e, u, t) for t in ts] for u in us])
    def deck(x, u):
        a = side(x, 1); s = max(0, (abs(x)-1.6)/.28)**3
        e = math.copysign(1, x)
        return (a[0]+e*s*.085*(1-abs(u)**2.6)*.75, a[1]*u, a[2]+.055*(1-u*u)*(1-s))
    grid([[deck(x, u) for u in us] for x in xs])
    mesh(vs, fs, paint, G, 32, .002)
    box((3.2, 1.16, .55), (-.2, 0, .22), blk, G, .02); box((.6, 1.1, .35), (1.5, 0, .24), blk, G, .02)
    for wx in (FW, RW): hull([(wx+(AR+.03)*math.cos(a*math.pi/24), y, .22+max(0, .095+(AR+.03)*math.sin(a*math.pi/24))) for a in range(-4, 29) for y in (-.72, .72)], mat('#050608', .9), G)
    def patch(f, a0, a1, b0, b1, m, n=14, k=6):
        g = [[f(a0(b0+(b1-b0)*j/k)+(a1(b0+(b1-b0)*j/k)-a0(b0+(b1-b0)*j/k))*i/n, b0+(b1-b0)*j/k) for j in range(k+1)] for i in range(n+1)]
        V = [p for r in g for p in r]
        return mesh(V, [(i*(k+1)+j, i*(k+1)+j+1, (i+1)*(k+1)+j+1, (i+1)*(k+1)+j) for i in range(n) for j in range(k)], m, G, 60)
    K = lambda v: (lambda t: v)
    # muka
    F = lambda o: (lambda u, t: cap(1, u, t, o))
    patch(F(.006), lambda t: -.80+.35*t, lambda t: .80-.35*t, .10, .50, blk, 24)
    for t in (.2, .3, .4): patch(F(.014), lambda q: -.70+.35*q, lambda q: .70-.35*q, t-.012, t+.012, mat('#3A414C', .4), 20, 1)
    patch(F(.006), K(-.66), K(.66), .70, .80, blk, 24)
    patch(F(.012), K(-.62), K(.62), .69, .70, chrome, 24, 1)
    cyl(.052, .015, (1.955, 0, .625), chrome, G, .004, (0, 90, 0))
    for sg in (1, -1):
        L = lambda a, b, t0, t1, m, o: patch(F(o), *( (K(a), K(b)) if sg > 0 else (K(-b), K(-a)) ), t0, t1, m)
        L(.60, 1, .64, .86, blk, .006); L(.66, 1, .76, .83, lamp, .012); L(.80, 1, .66, .72, lamp, .012)
        L(.80, .97, .18, .46, blk, .006); L(.86, .92, .24, .40, lamp, .012)
        S = lambda o: (lambda x, t: side(x, t, sg, o))
        patch(S(.006), lambda t: 1.62-.22*(t-.64)/.22, K(1.885), .64, .86, blk); patch(S(.012), K(1.56), K(1.885), .76, .83, lamp)
        # belakang
        B = lambda o: (lambda u, t: cap(-1, u, t, o)); a, b = (.52, 1) if sg > 0 else (-1, -.52)
        patch(B(.008), K(a), K(b), .70, .90, tail); patch(S(.008), K(-1.885), K(-1.55), .70, .90, tail)
        # samping: skirt, celah pintu, gagang
        patch(S(.012), K(-.9), K(.8), 0, .13, blk, 20, 2)
        for x0 in (.78, -.12, -.93): patch(S(.002), K(x0-.007), K(x0+.007), .16, .995, blk, 1, 10)
        for x0 in (.05, -.80): box((.17, .03, .03), (x0, sg*.822, .84), paint, G, .012)
        # spion
        hull([(x, sg*y, z) for x in (.60, .74) for y in (.80, .97) for z in (1.0, 1.12)], paint, G, .03); box((.07, .2, .05), (.68, sg*.78, 1.0), blk, G, .01)
        # roda
        for wx in (FW, RW):
            W = empty((0, 0, 0), 0, 1, empty((wx, sg*.70, R), (steer if wx > 0 else 0)+(0 if sg > 0 else 180), 1, G))
            WHEELS.setdefault(G.name, []).append((W, sg))
            cyl(R, .2, (0, -.08, 0), mat('#15171C', .8), W, .035, (-90, 0, 0), 64)
            cyl(.225, .012, (0, .118, 0), mat('#2A2F38', .5), W, .003, (-90, 0, 0), 64)
            cyl(.05, .03, (0, .118, 0), chrome, W, .008, (-90, 0, 0))
            for k in range(5):
                for d in (-10, 10):
                    a = math.radians(72*k+d); s = box((.03, .02, .2), (math.sin(a)*.03, .13, math.cos(a)*.03), mat('#C9CED6', .28, .9), W, .006); s.rotation_euler = (0, a, 0)
            o = mesh(*ring(.205, .228, .134, 64), mat('#C9CED6', .28, .9), W, 40)
    patch(lambda u, t: cap(-1, u, t, .006), K(-.75), K(.75), .02, .24, blk)
    for e, x in ((1, 1.965), (-1, -1.975)):
        box((.02, .42, .13), (x+(.03 if e > 0 else 0), 0, .33 if e > 0 else .52), mat('white', .5), G, .006)
        text(plate, .11, (x+e*(.042 if e > 0 else .012), 0, (.33 if e > 0 else .52)+.027), mat('ink'), G, (90, 0, 90*e), .002, 900, bevel=0)
    # kabin
    base = [(.98-.16*abs(v)**2.2, v*.745, .955) for v in us]+[(-1.80+.05*abs(v)**2, v*.73, 1.0) for v in us]
    rf = lambda g, z, xf=.16, xb=-1.42: [(xf-.10*abs(v)**2.4+g, v*(.575+g), z-.05*v*v) for v in us]+[(-.5, v*(.60+g), z+.035-.05*v*v) for v in us]+[(xb+.04*abs(v)**2-g, v*(.555+g), z-.015-.05*v*v) for v in us]
    hull(base+rf(0, 1.45), gls, G, 0, 28)
    hull(rf(.012, 1.475)+rf(.02, 1.445), paint, G, 0, 40)
    hull([(-1.36, y, z) for y in (-.56, .56) for z in (1.405, 1.47)]+[(-1.66, y, z) for y in (-.52, .52) for z in (1.415, 1.44)], paint, G, .015)
    def pil(q0, q1, m, sg):
        hull([(x+dx, sg*(y+dy), z) for (xa, xb, y, z) in (q0, q1) for x in (xa, xb) for dy in (-.05, .012) for dx in (0,)], m, G, .008)
    for sg in (1, -1):
        pil((.80, .87, .745, .95), (.05, .13, .575, 1.425), paint, sg)
        hull([(x, sg*(y+d), z) for x, y, z in ((-1.78, .735, .98), (-1.12, .755, .98), (-1.42, .565, 1.43), (-1.24, .59, 1.43)) for d in (-.06, .014)], paint, G, .006)
        pil((-.17, -.07, .752, .97), (-.22, -.13, .592, 1.44), blk, sg)
    return G

def drive(G, dist):
    """putar roda sesuai jarak tempuh"""
    for W, sg in WHEELS[G.name]: W.rotation_euler[1] = sg*dist/(.315*G.scale[0])

def ring(r0, r1, y, n):
    vs = [(r*math.cos(2*math.pi*i/n), y, r*math.sin(2*math.pi*i/n)) for i in range(n) for r in (r0, r1)]
    return vs, [(2*i, 2*i+1, (2*i+3) % (2*n), (2*i+2) % (2*n)) for i in range(n)]

# ------------------------------------------------------------------ kota
def tree(loc, s=1, parent=None, col='leaf', seed=0):
    G = empty(loc, seed*47, s, parent)
    cyl(.09, .8, (0, 0, 0), mat('wood', .8), G, 0, n=12)
    for p, r in (((0, 0, 1.25), .62), ((.28, .12, .98), .42), ((-.3, -.1, 1.02), .44), ((.05, -.22, 1.62), .4)): ball(r, p, mat(col, .85), G, 2)

def bush(loc, s=1, parent=None, col='leaf2'):
    G = empty(loc, 0, s, parent)
    for p, r in (((0, 0, .18), .28), ((.27, .05, .13), .2), ((-.27, 0, .14), .22)): ball(r, p, mat(col, .85), G, 2)

def bulb(loc, parent=None, h=2.6):
    G = empty(loc, 0, 1, parent); cyl(.045, h, (0, 0, 0), mat('ink'), G, 0, n=16); ball(.15, (0, 0, h+.1), mat('#FFE9A8', .4, emit=1.2), G)

def windows(G, w, y, z, n, h=.55, col='sky'):
    for i in range(n):
        x = -w/2+w*(i+.5)/n
        box((w/n*.68, .06, h+.1), (x, y+.01, z-.05), mat('white', .6), G, .015); box((w/n*.56, .08, h), (x, y-.01, z), mat(col, .12, 0, .6), G, .01)

def awning(G, w, y, z, c1, c2='white', n=9):
    for i in range(n):
        x0 = -w/2+w*i/n; x1 = x0+w/n
        hull([(x, y+a, z+b) for x in (x0, x1) for a, b in ((0, .38), (0, .32), (-.62, .06), (-.62, -.08))], mat(c1 if i % 2 == 0 else c2, .6), G, .0)

def shop(loc, rot=0, w=3.2, h=2.6, d=2, wall='cream', aw='red', sign=None, parent=None, s=1, sc='ink'):
    G = empty(loc, rot, s, parent); y = -d/2
    box((w, d, h), (0, 0, 0), mat(wall, .75), G, .04); box((w+.16, d+.16, .16), (0, 0, h), mat('white', .7), G, .03)
    box((w*.55, .08, .95), (-w*.17, y, .28), mat('#2B5F7C', .1, 0, .6), G, .01); box((.62, .08, 1.25), (w*.32, y, .02), mat('ink', .4), G, .01)
    awning(G, w*.96, y, 1.42, aw)
    if sign: box((w*.8, .1, .46), (0, y-.03, h-.56), mat(sc, .5), G, .03); text(sign, .3, (0, y-.09, h-.44), mat('white'), G, depth=.02, bevel=.002)
    else: windows(G, w*.9, y, 1.95, 3, .42)
    return G

def house(loc, rot=0, parent=None, s=1, wall='white', roofc='roof', w=2.8, d=2.2):
    G = empty(loc, rot, s, parent); y = -d/2
    box((w, d, 1.5), (0, 0, 0), mat(wall, .75), G, .03)
    hull([(a*(w/2+.25), b*(d/2+.25), 1.46) for a in (-1, 1) for b in (-1, 1)]+[(a*(w/2-.35), 0, 2.45) for a in (-1, 1)], mat(roofc, .75), G, .04)
    box((.6, .08, 1.1), (0, y, 0), mat('wood', .5), G, .02)
    for x in (-w*.31, w*.31): box((.72, .06, .66), (x, y, .48), mat('white'), G, .02); box((.6, .1, .54), (x, y, .54), mat('#FFD98A', .3, emit=.4), G, .01)
    return G

def office(loc, rot=0, parent=None, s=1, sign='KANTOR', floors=4):
    G = empty(loc, rot, s, parent); h = floors*.85+.9
    box((2.8, 2.2, h), (0, 0, 0), mat('blue', .5), G, .05); box((2.95, 2.35, .14), (0, 0, h), mat('white'), G, .03)
    for f in range(floors-1): windows(G, 2.6, -1.1, 1.75+f*.85, 4, .5, '#BFE6F7')
    box((1.1, .08, 1.0), (0, -1.1, 0), mat('ink', .15, 0, .6), G, .01)
    box((2.2, .5, .42), (0, -1.3, 1.12), mat('ink'), G, .04); text(sign, .28, (0, -1.56, 1.23), mat('white'), G, depth=.02, bevel=.002)
    return G

def coin(loc, r=.5, parent=None, rot=(0, 0, 0), t=.13, s='Rp'):
    G = empty(loc, 0, 1, parent); G.rotation_euler = [math.radians(a) for a in rot]
    g = mat('gold', .3, .55, .3); cyl(r, t, (0, 0, 0), g, G, .025, n=64); cyl(r*.8, .012, (0, 0, t-.004), mat('#D98F0C', .35, .5), G, .004, n=64)
    if s: text(s, r*.8, (0, -r*.28, t+.01), mat('#FFE08A', .3, .4), G, (0, 0, 0), .012, 900, bevel=.003)
    return G

def pump(loc, rot=0, s=1, parent=None, col='red', label='BBM', price='Rp10.000'):
    G = empty(loc, rot, s, parent)
    box((1.5, 1.0, .18), (0, 0, 0), mat('white'), G, .05); box((1.25, .8, 2.7), (0, 0, .18), mat(col, .3, 0, 1), G, .1)
    box((1.37, .92, .42), (0, 0, 2.8), mat('white', .5), G, .1); text(label, .3, (0, -.47, 2.91), mat(col), G, depth=.012, bevel=.002)
    box((1.0, .08, .8), (0, -.4, 1.8), mat('ink', .25, 0, .5), G, .04); text(price, .19, (0, -.45, 2.26), mat('yellow', emit=.6), G, depth=.004, bevel=0)
    text('per liter', .12, (0, -.45, 2.0), mat('white', emit=.3), G, depth=.004, bevel=0)
    box((.98, .06, .9), (0, -.4, .62), mat('white', .5), G, .04)
    return G

def nozzle(loc, rot=(0, 0, 0), s=1, parent=None, col='ink'):
    G = empty(loc, 0, s, parent); G.rotation_euler = [math.radians(a) for a in rot]
    box((.55, .2, .24), (0, 0, 0), mat(col, .4), G, .06); box((.2, .17, .55), (-.2, 0, -.42), mat(col, .4), G, .05)
    tube([(.25, 0, .13), (.5, 0, .13), (.68, 0, .02), (.78, 0, -.14)], .055, mat('grey', .25, .9), G)
    tube([(-.05, 0, 0), (.02, 0, -.28), (-.15, 0, -.4)], .025, mat('grey', .3, .8), G); return G

def person(loc, rot=0, s=1, shirt='white', pants='ink', parent=None, bag=None):
    G = empty(loc, rot, s, parent)
    for x in (-.08, .08): cyl(.06, .4, (x, 0, 0), mat(pants, .8), G, .01, n=16)
    cyl(.17, .45, (0, 0, .38), mat(shirt, .8), G, .05, n=24, r2=.12); ball(.15, (0, 0, .98), mat('#C98A5B', .7), G)
    ball(.158, (0, .03, 1.02), mat('#1B1512', .8), G, scale=(1, .95, .85))
    for x in (-1, 1): tube([(x*.13, 0, .78), (x*.22, -.03, .6), (x*.2, -.1, .45)], .04, mat('#C98A5B', .7), G)
    if bag: box((.22, .14, .3), (0, .17, .48), mat(bag), G, .04)
    return G

# ------------------------------------------------------------------ panggung
def stage(col, sun=(50, 0, 32), power=2.7, fill=.55, warm='#FFF1DC'):
    s = bpy.context.scene
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*lin('#E9F1FF'), 1); w.node_tree.nodes['Background'].inputs[1].default_value = fill
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = power; l.angle = math.radians(5); l.color = lin(warm)
    o = bpy.data.objects.new('sun', l); s.collection.objects.link(o); o.rotation_euler = [math.radians(a) for a in sun]
    pr = [(-200, 0), (18, 0)]+[(18+60*math.sin(a*math.pi/40), 60-60*math.cos(a*math.pi/40)) for a in range(1, 19)]
    mesh([(x, y, z) for y, z in pr for x in (-200, 200)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], mat(col, .9), None, 60)

def camera(target, dist, az, el, lens=70, dof=None):
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_end = 500
    o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o
    aim(o, target, dist, az, el)
    if dof: c.dof.use_dof = True; c.dof.focus_distance = dist; c.dof.aperture_fstop = dof
    return o

def aim(o, target, dist, az, el):
    a, e = math.radians(az), math.radians(el); t = Vector(target)
    o.location = t+Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))*dist
    o.rotation_euler = (t-o.location).to_track_quat('-Z', 'Y').to_euler()

def render(path, w=1080, h=1920, spp=64):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.max_bounces = 6 if not s.render.use_persistent_data else 4
    s.cycles.use_adaptive_sampling = True; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.render.filepath = path; s.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)
