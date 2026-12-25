"""Video komedi "1000 Sales vs 1000 Emak-Emak": 28 adegan 3D (adegan 29 = teks di Remotion).
python emak_adegan.py <folder> <no[@detik],...> [skala 1=1080x1920] [sampel] [latar,tokoh]
Tiap adegan dirender dua lapis dari kamera yang sama: latar (jpg) dan tokoh transparan berikut bayangannya (webp), lalu disusun di src/emak/."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, time, joget as JG, pasar as PS, kafe, latar
from joget import *
from emak import Emak, tas
from lib import tree, bush
LAPIS = ['tokoh']; SALES = (Aron, Iqbal, Ilham, Haris); GAYA_E = ('bergo', 'cepol', 'pashmina', 'keriting', 'senam', 'rol')
tokoh_ = lambda: LAPIS[0] != 'latar'
def rot_(o, r): o.rotation_euler = [math.radians(a) for a in r]; return o

# ---------------------------------------------------------------- tokoh dan pose
def D(x=0, y=0, r=0): return Tokoh('dio', (x, y, 0), r, K)
def E(g='rol', x=0, y=0, r=0): return Emak(g, (x, y, 0), r, K)
def SL(i, x=0, y=0, r=0): c = SALES[i % 4]; return c((x, y, 0), r, K, **(dict(tas=False) if c is Iqbal else {}))
def ps(T, v=None, **k):
    if isinstance(T, Emak): v and k.setdefault('mulut', v); T.pose(**k); return T
    return pose(T, v, **k)
def lari(p, tangan=None):
    s, c = S(2*pi*p), Co(2*pi*p); d = dict(kaki_ki=(-.12, -.34*s, .27*max(0, c)), kaki_ka=(.12, .34*s, .27*max(0, -c)), arah_ki=(38*max(0, -s), 0, -4), arah_ka=(38*max(0, s), 0, 4), angkat=.07*abs(c), pinggul=(0, 0, -.05), condong=(13, 0, 6*s), kepala_rot=(-7, 0, -5*s))
    d |= dict(ki=(-.33, -.12+.26*s, .93), ka=(.33, -.12-.26*s, .93), siku_ki=(-.5, 1, -.4), siku_ka=(.5, 1, -.4)) if not tangan else dict(ki=(-.44, -.12, 1.42+.07*s), ka=(.44, -.12, 1.42-.07*s), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki=tangan, bentuk_ka=tangan, jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0)); return d
def sorak(p, tinggi=1):
    q = abs(S(pi*p)); t = max(0, .35-q)/.35
    return dict(angkat=.26*q*tinggi, gepeng=1-.08*t, pinggul=(0, 0, -.07*t), kaki_ki=(-.15, .10*q, .0), kaki_ka=(.15, .10*q, .0), arah_ki=(28*q, 0, -14), arah_ka=(28*q, 0, 14), ki=(-.46-.03*q, -.10, 1.34+.10*q), ka=(.46+.03*q, -.10, 1.34+.10*q), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4), condong=(-4, 5*S(pi*p), 0), kepala_rot=(-6, 5*Co(pi*p), 0))
PINGGANG = dict(ka=(.285, -.10, .80), siku_ka=(1, .45, 0), ki=(-.285, -.10, .80), siku_ki=(-1, .45, 0)); TASKI = dict(ki=(-.34, -.10, .66), siku_ki=(-1, .25, .1)); TK = (-.345, -.115, .645)
ANGKUT = dict(ki=(-.40, -.06, 1.50), ka=(.40, -.06, 1.50), siku_ki=(-1, .1, -.3), siku_ka=(1, .1, -.3), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0))
KEPALA = dict(ki=(-.36, -.20, 1.50), ka=(.36, -.20, 1.50), siku_ki=(-1, .1, -.1), siku_ka=(1, .1, -.1), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(.3, -.9, 0), jempol_ka=(-.3, -.9, 0))
MINTA = dict(ki=(-.32, -.44, 1.16), ka=(.32, -.44, 1.16), siku_ki=(-1, .3, -.6), siku_ka=(1, .3, -.6), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, .3), jempol_ka=(-1, 0, .3))

def di_kepala(T):
    """jalankan fungsi tempel memakai bentuk kepala tokoh ini"""
    @contextlib.contextmanager
    def f():
        with SK.konteks(T):
            tokoh.AKTIF[0] = True
            try: yield
            finally: tokoh.AKTIF[0] = False
    return f()
def mata_bintang(T, s=1):
    kn, pt = mat('#FFC61A', .3, 0, .5, .35), mat('#FFF6C8', .3, emit=.8); P = [((11.8 if i % 2 == 0 else 5.0)*s*Co(pi/2+pi*i/5), (11.8 if i % 2 == 0 else 5.0)*s*S(pi/2+pi*i/5)) for i in range(10)]
    with di_kepala(T): [T.sementara.append(tokoh.tempel([(x*k, y*k) for x, y in P], sg*20.5, 1.5, m, T.kpl, o, t)) for sg in (1, -1) for k, m, o, t in ((1.22, mat('#C4650A', .4), .003, .004), (1, kn, .008, .014), (.38, pt, .024, .003))]
def plester(T):
    m, b, t = mat('#E9B98F', .7), mat('#F6DcC0'.upper(), .8), mat('#B98660', .8)
    with di_kepala(T):
        for az, el, r in ((-33, -17, 28), (31, 27, -32), (3, 34, 8), (36, -14, -50)):
            for k, dr in enumerate((0,) if az in (3, 36) else (0, 84)):
                c, n = Co(math.radians(r+dr)), S(math.radians(r+dr)); rt = lambda x, y: (x*c-y*n, x*n+y*c); T.sementara.append(tokoh.tempel([rt(x, y) for x, y in tokoh.oval(10.5, 3.2, 32, .55)], az, el, m, T.kpl, .004+.006*k, .010)); T.sementara.append(tokoh.tempel([rt(x, y) for x, y in tokoh.oval(3.0, 2.8, 24, .5)], az, el, b, T.kpl, .0145+.006*k, .002)); [T.sementara.append(tokoh.tempel([(p[0]*1+q[0], p[1]*1+q[1]) for p in tokoh.oval(.5, .5, 10)], az, el, t, T.kpl, .0165+.006*k, 0, 2)) for q in (rt(x, 0) for x in (-7.5, -5.5, 5.5, 7.5))]

# ---------------------------------------------------------------- barang
def papan_harga(G_, p, rot, baris, s=1, warna='#D3122E', w=1.02, h=.62):
    """kertas besar bertulisan"""
    G = rot_(empty(p, 0, s, G_), rot); box((w, .012, h), (0, 0, -h/2), mat('#FFFFFF', .6), G, .004); box((w, .006, .15), (0, -.006, h/2-.15), mat(warna, .5), G, 0); text(baris[0], .115, (0, -.011, h/2-.118), mat('white', .5), G, depth=.001, bevel=0); text(baris[1], .235, (0, -.011, -.16), mat('#14213D', .5), G, depth=.002, bevel=0); return G
def uang(G_, p, rot, s=1):
    """uang mainan 50.000, bukan gambar uang asli"""
    G = rot_(empty(p, 0, s, G_), rot); b, t, m = mat('#4E8FD9', .6), mat('#DCEBFA', .6), mat('#173F78', .5); N = 12; f = lambda x: -.03*S(x*3.4); hull_ = mesh([(x, f(x)+dy, z) for x in (-.42+.84*i/N for i in range(N+1)) for z in (-.2, .2) for dy in (-.004, .004)], [(4*i+a, 4*i+b_, 4*i+4+b_, 4*i+4+a) for i in range(N) for a, b_ in ((0, 2), (3, 1), (1, 0), (2, 3))], b, G)
    for x0, x1, z0, z1, mm, o in ((-.385, .385, -.168, .168, t, .008), (-.36, .36, -.145, .145, b, .011)): mesh([(x0+(x1-x0)*i/N, f(x0+(x1-x0)*i/N)-o, z) for i in range(N+1) for z in (z0, z1)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(N)], mm, G)
    text('50.000', .185, (0, -.05, -.075), mat('white', .5), G, depth=.002, bevel=0); text('Rp', .075, (-.27, -.05, .07), t, G, depth=.002, bevel=0); return G
def kuaci(G_, p, s=1):
    G = empty(p, 0, s, G_); hull([(x, y, z) for z, w, d in ((0, .13, .05), (.30, .15, .035)) for x in (-w, w) for y in (-d, d)], mat('#E8402A', .35, .1, .5), G, .02); box((.24, .01, .12), (0, -.052, .09), mat('#FFE066', .5), G, .004, (3, 0, 0)); text('KUACI', .058, (0, -.060, .125), mat('#7A1A10', .5), G, depth=.002, bevel=0)
    R = random.Random(2); [ball(.024, (R.uniform(-.11, .11), R.uniform(-.02, .02), .30+R.uniform(0, .04)), mat('#2A2522' if i % 2 else '#E9E1D0', .5), G, 2, (.6, .5, 1.2)) for i in range(16)]; return G
def galon(G_=None, p=(0, 0, 0), s=1, rebah=False):
    """galon air 19 liter; titik asal di tengah badan"""
    G = empty(p, 0, s, G_); a, b, c = mat('#5DB4F0', .08, 0, .7, 0, .35), mat('#3B97DD', .15, 0, .6), mat('#1F63C9', .4); q = empty(parent=G); rebah and rot_(q, (90, 0, 0)); N = 48
    R = [(.001, -.34), (.17, -.34), (.200, -.31)]+[(.205-.014*(i % 2), -.29+.050*i) for i in range(10)]+[(.200, .20), (.14, .28), (.070, .31), (.066, .38)]
    mesh([(r*Co(2*pi*i/N), r*S(2*pi*i/N), z) for r, z in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], a, q, 180); cyl(.074, .07, (0, 0, .355), c, q, .008); box((.24, .02, .19), (0, -.198, -.10), mat('white', .5), q, .004); text('AIR', .12, (0, -.212, -.045), c, q, depth=.002, bevel=0); return G
def payung(G_, p, rot, s=1, col=('#D3122E', '#F8F4EE')):
    G = rot_(empty(p, 0, s, G_), rot); n = 8; k = 9
    for i in range(n):
        V = [((.95*S(pi/2*j/k))*Co(2*pi*(i+m/4)/n)*(1-.05*S(pi*m/4)*(j/k)), (.95*S(pi/2*j/k))*S(2*pi*(i+m/4)/n)*(1-.05*S(pi*m/4)*(j/k)), .55*Co(pi/2*j/k)*.9) for j in range(k+1) for m in range(5)]; mesh(V, [(5*j+m, 5*j+5+m, 5*j+6+m, 5*j+1+m) for j in range(k) for m in range(4)], mat(col[i % 2], .55), G, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012
    cyl(.018, 1.35, (0, 0, -.82), mat('#C9CED6', .25, .9), G, 0, n=14); cyl(.03, .10, (0, 0, .48), mat('#2A2D33', .5), G, .005, n=14); tube([(0, 0, -.80), (0, 0, -.92), (.06, 0, -.99), (.13, 0, -.93)], .032, mat('#8A5230', .5), G); return G
def karpet(G_, p, rot, L=2.5, s=1):
    """gulungan karpet merah bermotif, ujungnya terurai"""
    G = rot_(empty(p, 0, s, G_), rot); m, e, k = mat('#B3172E', .9), mat('#F2C35A', .8), mat('#E9D3B0', .9); N = 40; V = []; [V.append((x, (.24+.012*S(7*t))*Co(t), (.24+.012*S(7*t))*S(t))) for x in (-L/2, L/2) for t in (2*pi*i/N for i in range(N))]; mesh(V, [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)], m, G, 180)
    for x in (-L/2+.12, -L/2+.24, L/2-.24, L/2-.12): cyl(.253, .05, (x-.025, 0, 0), e, G, 0, (0, 90, 0), N)
    for i in range(7): x = -L/2+.52+(L-1.04)*i/6; [box((.17, .02, .17), (x, .243*Co(t), .243*S(t)-.085), e, G, 0, (0, 45, 0)) for t in (-pi/2,)]; [ball(.055, (x, .245*Co(t), .245*S(t)), e, G, 2, (1.2, .4, 1.2)) for t in (pi, 1.25*pi, .75*pi, 1.5*pi)]
    for sg in (-1, 1): selang([Vector((sg*(L/2+.004), (.03+.021*t)*Co(t*1.0), (.03+.021*t)*S(t))) for t in (i*.25 for i in range(39))], [.011]*39, k, G, 3); mesh([(sg*L/2, .235*Co(2*pi*i/N), .235*S(2*pi*i/N)) for i in range(N)], [tuple(range(N))], m, G)
    return G
def piala_panci(G_, p, s=1):
    G = empty(p, 0, s, G_); em, pr, kr = mat('gold', .18, .95), mat('#DDE2E8', .14, .95), mat('#2A1A12', .4, 0, .4); cyl(.20, .10, (0, 0, 0), kr, G, .012); cyl(.15, .05, (0, 0, .10), em, G, .01); cyl(.045, .16, (0, 0, .15), em, G, .004); cyl(.12, .03, (0, 0, .30), em, G, .006); cyl(.27, .30, (0, 0, .33), pr, G, .03); cyl(.285, .03, (0, 0, .62), pr, G, .008); cyl(.275, .04, (0, 0, .65), pr, G, .015, r2=.10); ball(.045, (0, 0, .72), kr, G, 3)
    for sg in (1, -1): selang(catmull([Vector((sg*.25, 0, .56)), Vector((sg*.38, 0, .57)), Vector((sg*.39, 0, .46)), Vector((sg*.26, 0, .44))], 8), [.026]*25, kr, G, 6)
    P = [(Co(pi/2+pi*i/5)*(.10 if i % 2 == 0 else .042), S(pi/2+pi*i/5)*(.10 if i % 2 == 0 else .042)) for i in range(10)]; mesh([(x, -.272, .47+z) for x, z in P]+[(0, -.295, .47)], [(i, (i+1) % 10, 10) for i in range(10)], em, G); box((.24, .012, .06), (0, -.200, .02), em, G, .004); return G
def hp_besar(G_, p, rot, s=1):
    G = rot_(empty(p, 0, s, G_), rot); box((.72, .09, 1.40), (0, 0, -.70), mat('#1B1E26', .25, .3, .8), G, .035); box((.65, .006, 1.30), (0, -.046, -.65), mat('#DCEBF7', .3, emit=.9), G, 0); box((.65, .008, .17), (0, -.047, .48), mat('#2A5FC4', .4, emit=.5), G, 0)
    for i, (w, sg) in enumerate(((.44, -1), (.36, 1), (.48, -1), (.40, 1), (.44, -1))): z = .30-.205*i; box((w, .006, .15), (sg*(.30-w/2), -.050, z), mat('#FFFFFF' if sg < 0 else '#BFE3FF', .5, emit=.7), G, .004); [box((w*(.76-.22*j), .004, .022), (sg*(.30-w/2)-w*.11*j, -.055, z+.085-.05*j), mat('#8FA3BF', .6), G, 0) for j in range(2)]
    return G
def stiker_gambar():
    """empat stiker ucapan pagi buatan sendiri"""
    from PIL import Image, ImageDraw, ImageFont
    out = os.path.join(HERE, '..', 'public', 'sales-vs-emak', 'stiker'); os.makedirs(out, exist_ok=True); F = lambda n: ImageFont.truetype(os.path.join(HERE, 'fonts', 'Inter-900.ttf'), n); L = []
    for i, (c1, c2, t, jenis) in enumerate((('#FFE3EC', '#FF9DBB', 'Selamat\nPagi', 'mawar'), ('#CFF0FF', '#7CC8F5', 'Selamat\nPagi', 'mentari'), ('#FFF3C4', '#FFC94A', 'Selamat\nPagi', 'kopi'), ('#DDF7D8', '#86CF7E', 'Selamat\nPagi', 'mawar'))):
        p = os.path.join(out, f'stiker{i+1}.png'); L.append(p); N = 520; im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a, b = [[int(c[k:k+2], 16) for k in (1, 3, 5)] for c in (c1, c2)]; g = Image.new('RGB', (N, N)); gd = ImageDraw.Draw(g); [gd.line((0, y, N, y), fill=tuple(int(u+(v-u)*y/N) for u, v in zip(a, b))) for y in range(N)]
        m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).rounded_rectangle((6, 6, N-7, N-7), 60, fill=255); d.rounded_rectangle((0, 0, N-1, N-1), 66, fill='white'); m2 = Image.new('L', (N, N), 0); ImageDraw.Draw(m2).rounded_rectangle((18, 18, N-19, N-19), 50, fill=255); im.paste(g, (0, 0), m2); R = random.Random(i)
        def bunga(x, y, r, col, tua):
            for k in range(8): q = 2*pi*k/8; d.ellipse((x+Co(q)*r*.62-r*.5, y+S(q)*r*.62-r*.5, x+Co(q)*r*.62+r*.5, y+S(q)*r*.62+r*.5), fill=col, outline=tua, width=3)
            for k in range(3): z = r*(.62-.18*k); d.arc((x-z, y-z, x+z, y+z), 40+110*k, 320+110*k, fill=tua, width=5)
        if jenis == 'mawar': [d.ellipse((x-46, y-20, x+46, y+20), fill='#3E9B45') for x, y in ((120, 420), (400, 420), (190, 455), (330, 455))]; [bunga(x, y, r, '#E8214F', '#9C0F31') for x, y, r in ((165, 385, 62), (350, 385, 62), (258, 410, 74))]
        elif jenis == 'mentari': [d.line((260+95*Co(q), 395+95*S(q), 260+140*Co(q), 395+140*S(q)), fill='#FF9A1F', width=16) for q in (2*pi*k/12 for k in range(12)) if S(q) < .55]; d.ellipse((175, 310, 345, 480), fill='#FFD23F', outline='#F08A1D', width=8); [d.ellipse((x-9, 372, x+9, 396), fill='#5A2E10') for x in (232, 288)]; d.arc((222, 380, 298, 440), 15, 165, fill='#5A2E10', width=8)
        else: d.rounded_rectangle((170, 330, 330, 460), 34, fill='white', outline='#8A5230', width=8); d.arc((310, 350, 385, 430), 270, 95, fill='#8A5230', width=14); d.ellipse((182, 322, 318, 356), fill='#6B3A1E'); [d.arc((x-14, 250, x+14, 310), 100+k*0, 260, fill='#FFFFFF', width=8) for k, x in enumerate((215, 255, 295))]; d.ellipse((130, 455, 370, 482), fill='#F8F4EE', outline='#8A5230', width=6)
        d.multiline_text((N/2, 150), t, font=F(100), fill='white', anchor='mm', align='center', spacing=2, stroke_width=11, stroke_fill=('#B3123F', '#1C5FA8', '#B3560A', '#24743A')[i]); im.save(p)
    return L
_ST = []
def stiker(i, loc, rot, s=.62):
    if not _ST:
        for p in stiker_gambar():
            m = bpy.data.materials.new('st'); m.use_nodes = True; t = m.node_tree; n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(p); b = t.nodes['Principled BSDF']; t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[1], b.inputs['Alpha']); b.inputs['Roughness'].default_value = .5; me = bpy.data.meshes.new('st'); N = 6; V = [((x/N-.5), .10*((x/N-.5)**2)*2, (z/N-.5)) for z in range(N+1) for x in range(N+1)]; me.from_pydata(V, [], [(z*(N+1)+x, z*(N+1)+x+1, (z+1)*(N+1)+x+1, (z+1)*(N+1)+x) for z in range(N) for x in range(N)]); uv = me.uv_layers.new()
            for l in me.loops: v = me.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x+.5, v.z+.5)
            me.materials.append(m); _ST.append(me)
    o = bpy.data.objects.new('st', _ST[i % 4]); bpy.context.scene.collection.objects.link(o); o.location = loc; rot_(o, rot); o.scale = (s,)*3; return o

# ---------------------------------------------------------------- set
def lapangan(mobil=False, spanduk=True):
    """lapangan pertandingan: tanah, garis kapur, umbul-umbul, pohon, langit"""
    PS.langit_pagi(); m = bpy.data.materials.new('tanah'); m.use_nodes = True; t = m.node_tree; N = t.nodes.new; b = t.nodes['Principled BSDF'].inputs; g, n, r, bp, n2 = N('ShaderNodeTexCoord'), N('ShaderNodeTexNoise'), N('ShaderNodeValToRGB'), N('ShaderNodeBump'), N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .5; n.inputs['Detail'].default_value = 7; n2.inputs['Scale'].default_value = 9
    [t.links.new(g.outputs['Object'], q.inputs['Vector']) for q in (n, n2)]; t.links.new(n.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .38; r.color_ramp.elements[0].color = (*lin('#C98F55'), 1); r.color_ramp.elements[1].position = .64; r.color_ramp.elements[1].color = (*lin('#E7BE86'), 1); t.links.new(r.outputs[0], b['Base Color']); b['Roughness'].default_value = .95; t.links.new(n2.outputs[0], bp.inputs['Height']); bp.inputs['Strength'].default_value = .25; t.links.new(bp.outputs[0], b['Normal'])
    bidang(-70, 70, -30, 60, 0, m); kp = mat('#FFF9EC', .9); [bidang(x-.06, x+.06, -20, 24, .006, kp) for x in (0,)]; R = random.Random(3)
    for i in range(26): x = -34+2.7*i; tree((x, 27+R.uniform(-1.5, 2), 0), 2.3+R.uniform(-.3, .6), None, 'leaf' if i % 3 else 'leaf2', i)
    for i in range(30): bush((-32+2.2*i, 24+R.uniform(-.5, .5), 0), 1.3+R.uniform(-.2, .4))
    if spanduk:
        for sg, c, tx in ((-1, '#173A85', 'SALES'), (1, '#D81E6B', 'EMAK-EMAK')): [cyl(.09, 6.2, (sg*(1.2+x), 14, 0), mat('#8A5230', .7), None, 0, n=14) for x in (0, 5.6)]; box((5.5, .08, 1.7), (sg*4.0, 13.95, 4.3), mat(c, .7), None, .02); text(tx, .86 if sg > 0 else 1.15, (sg*4.0, 13.88, 4.80), mat('white', .5, emit=.2), None, depth=.02, bevel=0)
    for q, (y, z) in enumerate(((7, 7.0), (11, 8.2))):
        P = [Vector((-9+18*i/30, y, z-.9*S(pi*(i % 15)/15))) for i in range(31)]; selang(P, [.015]*31, mat('#3A3D47', .6), None, 4); [mesh([p+Vector((-.24, 0, 0)), p+Vector((.24, 0, 0)), p+Vector((0, .04, -.55))], [(0, 1, 2)], mat(('#D3222F', '#F0A020', '#2E9B5B', '#2F6FD0', '#E2447F')[i % 5], .8)) for i, p in enumerate(P) if i % 15]
    if mobil: barisan_mobil()
def barisan_mobil(baris=9):
    from mobil_ayla import ayla; from mobil_sigra import sigra; from mobil_granmax import granmax
    ada = set(bpy.data.objects); L = [ayla((0, 0, 0), 0, 1), sigra((0, 0, 0), 0, 1), granmax((0, 0, 0), 0, 1)]; C_ = []
    for G in L:
        c = bpy.data.collections.new('mobil'); q = [G]+list(G.children_recursive); [(c.objects.link(o), [k.objects.unlink(o) for k in list(o.users_collection) if k is not c]) for o in q]; C_.append(c)
    n = 0
    for b in range(baris):
        for k in range(7):
            o = bpy.data.objects.new('i', None); o.instance_type = 'COLLECTION'; o.instance_collection = C_[(k+b) % 3]; bpy.context.scene.collection.objects.link(o); o.location = (-9.6+3.2*k+(.0 if b % 2 else 0), 4.6+5.6*b, 0); o.rotation_euler[2] = math.radians(-90-24); o.scale = (1.38,)*3; n += 1
def jalan_pintu(warna='#2E8B57', no='12'):
    """teras rumah: pintu, jendela, pot, lampu"""
    Y = 1.5; box((16, .3, 7.5), (0, Y+.15, 0), mat('#F3E3C2', .9), None, 0); box((16, .08, .75), (0, Y-.03, 0), mat('#B8674A', .8), None, .01); bidang(-20, 20, -12, Y, 0, mat('#C9BBA6', .8)); ubin('#D9CDB8', (-8, 8), (-8, Y), .9, .014, .004); w = mat(warna, .45, 0, .3); pt = mat('#FBF7EC', .5); X = .95
    box((1.95, .20, 3.75), (X, Y-.05, 0), pt, None, .02); box((1.62, .20, 3.52), (X, Y-.09, 0), w, None, .015)
    for z0, h in ((.30, 1.15), (1.70, 1.45)): [box((.58, .06, h), (X+sx*.36, Y-.195, z0), mat(warna, .35, 0, .5), None, .03) for sx in (-1, 1)]
    ball(.075, (X-.66, Y-.27, 1.62), mat('gold', .2, .9), None, 4); box((.46, .05, .27), (X, Y-.21, 3.22), mat('white', .4), None, .01); text(no, .19, (X, Y-.245, 3.29), mat('#1B2230', .5), None, depth=.004, bevel=0); box((1.5, .85, .035), (X, Y-.75, 0), mat('#8A3B2A', .95), None, .01); latar.jendela((-2.1, Y-.02, 1.55), 1.8, 1.9); pot((-.72, .85, 0), 1.35, 'white'); pot((2.55, .85, 0), 1.35, '#B8674A'); hull([(x, y, z) for x in (-9, 9) for y, z in ((Y, 5.35), (Y, 5.15), (Y-2.2, 4.75), (Y-2.2, 4.62))], mat('#C6492F', .7), None, .02); cyl(.12, .2, (X, Y-.6, 4.5), mat('#FFF1C9', .3, emit=2.5), None, .02)
def cahaya_lapangan(): PS.cahaya_pasar(); bpy.context.scene.view_settings.exposure = -.22
def set_adegan(n, **k):
    """latar + cahaya; pada lapis tokoh: hanya cahaya dan lantai penangkap bayangan"""
    luar = n in ('lapangan', 'teras')
    if not tokoh_(): dict(lapangan=lapangan, arena=arena, teras=jalan_pintu, pasar=lambda: PS.pasar(False, False), depan=depan_, kantor=marketing)[n](**k)
    dict(lapangan=cahaya_lapangan, arena=cahaya_depan, teras=cahaya_lapangan, pasar=PS.cahaya_pasar, depan=cahaya_depan, kantor=lambda: (cahaya_marketing(), cahaya_()))[n]()
    if n == 'kantor': bpy.context.scene.view_settings.exposure = -.22
    if n in ('depan', 'arena'): bpy.context.scene.view_settings.exposure = -.10
    if tokoh_(): bidang(-60, 60, -30, 60, .002, mat('#A89A88', .9)).is_shadow_catcher = True
def depan_():
    import ruang; ruang.depan(False); from mobil_sigra import sigra; sigra((.55, 2.6, .03), -24, 1.38)
def arena(dx=3.3, dy=5, s=1, baris=0, satu=None, umbul=True):
    """halaman dealer yang luas untuk pertandingan: gedung digeser mundur, lantai paving, umbul-umbul; baris = jumlah baris mobil, satu = (jenis, posisi, arah)"""
    import ruang; ruang.depan(False); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.parent is None]:
        if o.type == 'MESH' and not o.children:
            q = [o.matrix_world @ Vector(c) for c in o.bound_box]
            if max(c.z for c in q) < .2 and min(c.y for c in q) < 3: bpy.data.objects.remove(o); continue
        o.location = (o.location.x*s+dx*s, o.location.y*s+dy, o.location.z*s); o.scale = tuple(c*s for c in o.scale)
        if o.type == 'LIGHT': o.data.energy *= s*s
    m = bpy.data.materials.new('paving'); m.use_nodes = True; t = m.node_tree; N = t.nodes.new; b = t.nodes['Principled BSDF'].inputs; g, k, n, c = N('ShaderNodeTexCoord'), N('ShaderNodeTexBrick'), N('ShaderNodeTexNoise'), N('ShaderNodeMix')
    k.inputs['Color1'].default_value, k.inputs['Color2'].default_value, k.inputs['Mortar'].default_value = [(*lin(h), 1) for h in ('#B9B4AB', '#A6A29B', '#7F7C77')]; k.inputs['Scale'].default_value = 1; k.inputs['Mortar Size'].default_value = .012; k.inputs['Brick Width'].default_value = .9; k.inputs['Row Height'].default_value = .45; n.inputs['Scale'].default_value = .35
    t.links.new(g.outputs['Object'], k.inputs['Vector']); t.links.new(g.outputs['Object'], n.inputs['Vector']); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .22; t.links.new(k.outputs['Color'], c.inputs[6]); t.links.new(n.outputs[0], c.inputs[7]); t.links.new(c.outputs[2], b['Base Color']); b['Roughness'].default_value = .85; bidang(-70, 70, -30, 7*s+dy, .001, m)
    if umbul:
        for y, z in ((4.5, 6.9), (8, 8.2)):
            P = [Vector((-9+18*i/30, y, z-.9*S(pi*(i % 15)/15))) for i in range(31)]; selang(P, [.015]*31, mat('#3A3D47', .6), None, 4); [mesh([p+Vector((-.24, 0, 0)), p+Vector((.24, 0, 0)), p+Vector((0, .04, -.55))], [(0, 1, 2)], mat(('#D3222F', '#F0A020', '#2E9B5B', '#2F6FD0', '#E2447F')[i % 5], .8)) for i, p in enumerate(P) if i % 15]
    if baris: barisan_mobil(baris)
    if satu: from grogot import unit; unit(satu[0], satu[1], satu[2], 1.38)
def kamera(z=1.98, lens=84, el=2.5, x=0, d=13, fok=(0, -.5, 2.0), f=1.2, y=0): kam((x, y, z), lens, el, d=d, fok=fok, f=f)

# ---------------------------------------------------------------- kerumunan
def padat(T, rasio=.16):
    """satukan tokoh yang sudah berpose menjadi satu mesh ringan dalam koleksi untuk diperbanyak"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = []; I = T.G.matrix_world.inverted()
    for o in T.G.children_recursive:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        e = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e)
        if not me.polygons: continue
        q = bpy.data.objects.new('p', me); q.matrix_world = I @ o.matrix_world; bpy.context.scene.collection.objects.link(q); L.append(q)
    for o in bpy.context.selected_objects: o.select_set(False)
    [q.select_set(True) for q in L]; bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.join(); q = L[0]; m = q.modifiers.new('d', 'DECIMATE'); m.ratio = rasio; bpy.ops.object.modifier_apply(modifier='d'); c = bpy.data.collections.new('kr'); c.objects.link(q); [k.objects.unlink(q) for k in list(q.users_collection) if k is not c]; return c
def buang(T): [bpy.data.objects.remove(o) for o in list(T.G.children_recursive)+[T.G]]
def tiruan(c, loc, rot, s=K): o = bpy.data.objects.new('i', None); o.instance_type = 'COLLECTION'; o.instance_collection = c; bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler[2] = math.radians(rot); o.scale = (s,)*3; return o
def pustaka(sisi, posef, fase=4, jenis=None):
    """{(jenis, fase): koleksi}"""
    P = {}; import tempfile; simpan = os.path.join(tempfile.gettempdir(), f'pustaka_emak_{sisi}{fase}.blend')
    if os.path.exists(simpan) and not jenis:  # membangunnya beberapa menit; hapus berkas ini kalau tokoh atau pose lari berubah
        with bpy.data.libraries.load(simpan) as (a, b): b.collections = [c for c in a.collections if c.startswith('kr_')]
        for c in b.collections: _, i, f = c.name.split('.')[0].split('_'); P[int(i), int(f)] = c
        return P
    for i in (jenis or range(5 if sisi == 's' else 6)):
        T = (D() if i == 4 else SL(i)) if sisi == 's' else E(GAYA_E[i])
        T.G.scale = (1,)*3
        for f in range(fase): posef(T, f/fase, i); P[i, f] = padat(T)
        buang(T)
    if not jenis:
        for (i, f), c in P.items(): c.name = f'kr_{i}_{f}'
        bpy.data.libraries.write(simpan, set(P.values()))
    return P

# ---------------------------------------------------------------- adegan. Tiap fungsi: latar + kamera, lalu mengembalikan gerak(t), t = detik sejak adegan mulai
def a1():
    """1000 sales dan 1000 emak lari saling mendekat"""
    set_adegan('lapangan'); kamera(3.3, 50, 11, d=24, y=5, fok=(0, 2, 1.5), f=16)
    if not tokoh_(): return
    Ps = pustaka('s', lambda T, p, i: ps(T, 'teriak', **lari(p, 'kepal' if i % 2 else None), mata='lebar', alis=-.0)); Pe = pustaka('e', lambda T, p, i: ps(T, 'teriak' if i % 2 else 'tawa', **lari(p, 'kepal' if i % 2 else None), mata='lebar' if i % 2 else 'senang', alis=.4)); R = random.Random(1); L = []
    for sg, P, nj in ((-1, Ps, 5), (1, Pe, 6)):
        for b in range(40):
            for k in range(25):
                x, y = .75+1.28*k+R.uniform(-.25, .25)+.5*(b % 2), -2.2+1.45*b+R.uniform(-.25, .25)
                if x < 3.2+(y+19)*.36: L.append((sg, x, y, R.randrange(nj), R.randrange(4), R.uniform(-6, 6), tiruan(P[0, 0], (0, 0, 0), 0), P))
    def g(t):
        for sg, x, y, j, f, dr, o, P in L: o.instance_collection = P[j, (f+int(t*10)) % 4]; o.location = (sg*(x+max(0, 2.3-t)*1.2), y, 0); o.rotation_euler[2] = math.radians(-sg*(26+dr))
    return g
def a2():
    """adu tatap; petir di Remotion"""
    set_adegan('lapangan'); kamera(2.35, 118, 1, fok=(0, 0, 2.4), f=.5)
    if not tokoh_(): return
    A, B = D(-.80, 0, 52), E('rol', .80, 0, -52); L = [(SL(i, -1.9+.0*i-(i % 2)*.7, 1.5+.9*i, 48), 0) for i in range(3)]+[(E(GAYA_E[i], 1.9+(i % 2)*.7, 1.5+.9*i, -48), 1) for i in range(3)]
    def g(t):
        q = min(1, t/1.2); ps(A, 'nyengir' if t > .8 else None, mata='sipit', alis=.8, naik=-2, condong=(6+7*q, 0, 0), kepala_rot=(-5*q, 0, 0), ki=(-.30, -.16, .80), ka=(.30, -.16, .80), **({} if t > .8 else dict(mulut='datar'))); ps(B, 'cemberut', mata='judes', alis=.9, condong=(5+7*q, 0, 0), kepala_rot=(-8*q, 0, 0), **PINGGANG)
        for T, e in L: ps(T, **(dict(mulut='cemberut', mata='judes', alis=.8, **PINGGANG) if e else dict(mulut='datar', mata='sipit', alis=.7)))
    return g
def naik_(t, a, b, lebih=.18):
    """0 ke 1 antara detik a dan b, sedikit kelewatan lalu kembali"""
    u = min(1, max(0, (t-a)/(b-a))); return u*u*(3-2*u)+lebih*S(pi*u)*u
def a3():
    """Rp 200 JT"""
    set_adegan('pasar'); kamera(1.98, 84, fok=(0, -.8, 2.2), f=.7)
    if not tokoh_(): return
    A, B = D(-.56, -.4, 8), E('rol', .90, .25, -24); tas(B.badan, TK, 60, .82); H = papan_harga(A.badan, (0, -.47, 1.0), (-8, 0, -3), ('HARGA', 'Rp 200 JT'))
    def g(t):
        b = S(2*pi*t*1.6); u = naik_(t, 2.70, 2.98); z = .66+.24*u+.012*b; H.location = (0, -.50, z); rot_(H, (-8, 3*b*(1-u)+4*S(t*17)*max(0, min(1, (t-2.9)*4))*max(0, 1-(t-2.9)*1.3), 0)); v = naik_(t, 3.05, 3.25, 0)
        ps(A, 'tawa' if int(t*7) % 3 else 'e', mata='lebar' if 2.7 < t < 3.1 else 'buka', naik=2+2*u, condong=(5*(1-u)-4*u, 0, 3*b), ki=(-.48, -.46, z), ka=(.48, -.46, z), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), jempol_ki=(0, -.2, 1), jempol_ka=(0, -.2, 1), kepala_rot=(6*(1-u), 4*b, 6-10*S(t*2.1)*(1-u)), pinggul=(0, 0, -.015+.012*b+.05*S(pi*min(1, max(0, (t-2.7)/.35))))); ps(B, 'datar' if t < 3.05 else 'monyong', mata='sipit' if t < 3.05 else 'lebar', alis=.1-.5*v, naik=3+2*v, lirik=(-3, -1), condong=(-7*v, 0, 2*S(t*2.4)), kepala_rot=(3-9*v, 6+3*S(t*2.4), -6+4*S(t*1.7)), **{**PINGGANG, **TASKI})
    return g
def a4():
    """emak santai, 50.000"""
    set_adegan('pasar'); kamera(2.02, 100, x=.02, fok=(0, -.6, 2.1), f=.5)
    if not tokoh_(): return
    B = E('rol', -.26, -.3, 0); tas(B.badan, TK, 60, .82); U = uang(B.badan, (.66, -.36, 1.30), (0, 10, 8), .88)
    def g(t): b = S(2*pi*t*1.3); u = naik_(t, .62, .92); k = 9*S(t*15)*u; hx, hz = .44+.12*u, .72+.40*u+.012*b; a = 58-48*u+k; U.location = (hx+.30*Co(math.radians(a))-.19*u, -.36, hz+.06-.30*S(math.radians(a))+.17*u); rot_(U, (0, a, 8)); ps(B, 'sinis' if t < 1.1 else 'senyum', mata='sipit' if t < 1.1 else 'buka', alis=.2, naik=2, lirik=(-1, 0), **TASKI, ka=(hx, -.27, hz), siku_ka=(1, .2, -.8), jempol_ka=(0, -1, .1), kepala_rot=(-3*u, 5+4*b, 8*S(t*1.9)), condong=(-3*u, 0, 3*b), pinggul=(.02*b, 0, 0))
    return g
def a5():
    """Dio panik"""
    set_adegan('pasar'); kamera(2.05, 104, fok=(0, -.6, 2.2), f=.5)
    if not tokoh_(): return
    A = D(0, -.4, 0)
    def g(t): u = min(1.1, naik_(t, 0, .24)); b = S(2*pi*t*4.2)*min(1, t*3); K_ = {q: tuple(a+(c-a)*u for a, c in zip((-.40 if q == 'ki' else .40, -.20, .80), KEPALA[q])) for q in ('ki', 'ka')}; ps(A, 'teriak', mata='lebar', alis=-1.0, naik=4, keringat=3, **{**KEPALA, **K_}, kepala_rot=(-8*u, 7*b, 9*S(t*6)), condong=(-6*u, 4*b, 0), pinggul=(0, 0, .06*S(pi*min(1, t/.3))), lirik=(1.5*b, 0))
    return g
def a6():
    """semua emak balik badan"""
    set_adegan('pasar'); kamera(2.0, 62, 5, fok=(0, 0, 2.0), f=1.5)
    if not tokoh_(): return
    L = [(E(g_, x, y, 0), i) for i, (g_, x, y) in enumerate((('rol', 0, -.7), ('bergo', -1.15, .3), ('keriting', 1.15, .3), ('cepol', -.62, 1.7), ('pashmina', .66, 1.7), ('senam', 1.85, 1.9), ('bergo', 0, 3.1), ('cepol', -1.85, 1.9)))]
    def g(t):
        u = max(0, min(1, (t-.55)/.45)); u = u*u*(3-2*u)
        for T, i in L: T.G.rotation_euler[2] = math.radians(180*u); ps(T, 'cemberut', mata='rapat' if t > .25 else 'judes', alis=.4, naik=3, **PINGGANG, kepala_rot=(-10, 0, 0), angkat=.10*S(pi*u))
    return g
def a7():
    """sales mengejar emak"""
    set_adegan('pasar'); kamera(2.0, 60, 5, fok=(0, 0, 2.0), f=2)
    if not tokoh_(): return
    A = [(D(-.80, .1, 10), 0)]+[(SL(i, *p, 0), i+1) for i, p in enumerate(((-1.75, .9), (-.15, 1.3), (1.55, 1.5), (-1.0, 2.1)))]; B = [(E(g_, x, y, 0), i) for i, (g_, x, y) in enumerate((('rol', .42, -1.5, ), ('bergo', 1.55, -.7)))]
    def g(t):
        for T, i in A: ps(T, 'teriak' if i % 2 else 'protes', **{**lari(t*1.9+i*.23, None), **MINTA}, mata='lebar', alis=-.9, naik=3, keringat=2)
        for T, i in A: T.G.rotation_euler[2] = math.radians(12+5*S(i*2))
        for T, i in B: T.G.location.y = -1.1+.8*i-.35*t; ps(T, 'cemberut', **{**lari(t*1.1+i*.3), 'condong': (0, 0, 0), 'angkat': 0, **PINGGANG, 'kepala_rot': (-6, 0, 10)}, mata='rapat', alis=.4)
    return g
def _sorak(emak, set_='pasar'):
    set_adegan(set_); kamera(2.15, 62, 4, fok=(0, 0, 2.0), f=1.5)
    if not tokoh_(): return
    P = ((0, -.8), (-1.2, .2), (1.2, .2), (-.62, 1.5), (.66, 1.5), (-1.95, 1.9), (1.95, 1.9)); L = [(E(('rol', 'bergo', 'keriting', 'cepol', 'pashmina', 'senam', 'bergo')[i], *p, 8*S(i)) if emak else D(*p, 0) if i == 0 else SL(i-1, *p, 8*S(i)), i) for i, p in enumerate(P)]
    def g(t):
        for T, i in L: k = dict(mata='senang') if emak or type(T) is not Haris else dict(mata='sipit'); ps(T, 'tawa', **sorak(t*2.1+i*.31), **k, bentuk_ki='kepal' if i % 2 else 'buka', bentuk_ka='kepal' if i % 2 else 'buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), naik=2)
    return g
def a8(): return _sorak(True)
def a9():
    """Dio menjelaskan; siang malam di Remotion"""
    set_adegan('depan'); kamera(2.05, 70, 3, fok=(0, -.4, 2.2), f=1.4)
    if not tokoh_(): return
    A, B = D(-.72, -.4, 14), E('rol', .92, -.2, -18); KC = kuaci(B.badan, (-.20, -.42, .90), 1.0)
    def g(t):
        f = 0 if t < 3.5 else 1 if t < 4.3 else 2 if t < 4.95 else 3; b = S(2*pi*t*2.2); tg = ((.50, -.36, 1.18+.06*b), (.52, -.30, 1.34), (.50, -.44, 1.10), (.42, -.50, 1.24))[f]
        ps(A, ('a', 'e', 'o', 'tawa', 'i')[int(t*8) % 5], mata='buka' if int(t*10) % 17 else 'senang', naik=2, ki=(-.44, -.30, 1.10-.05*b), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=tg, siku_ka=(1, .2, -.6), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), kepala_rot=(0, 3*b, 10), condong=(0, 2*b, 0), keringat=0 if t < 1.5 else 2)
        q = max(0, S(2*pi*t*1.5)); ps(B, 'kunyah' if q < .8 else 'o', mata='sipit', lirik=(0, 1) if int(t) % 2 else (3, 1), naik=1, ki=(-.24, -.34, .92), siku_ki=(-1, .2, -.2), jempol_ki=(0, -.2, 1), ka=(.30-.18*q, -.40-.04*q, 1.05+.24*q), siku_ka=(1, .1, -.5), jempol_ka=(-1, 0, .3), kepala_rot=(2, 4, -3))
    return g
def a10():
    """emak mengangguk, mata Dio berbinar"""
    set_adegan('depan'); kamera(2.1, 96, 2, fok=(0, -.4, 2.3), f=.8)
    if not tokoh_(): return
    A, B = D(-.68, -.4, 24), E('rol', .72, -.2, -14)
    def g(t): q = max(0, S(2*pi*t*2.2)); ps(A, 'tawa', mata='lebar', alis=-.7, naik=5, lirik=(3, 1), ki=(-.13, -.40, 1.10), ka=(.13, -.40, 1.10), siku_ki=(-1, .2, -.2), siku_ka=(1, .2, -.2), jempol_ki=(0, -.3, 1), jempol_ka=(0, -.3, 1), kepala_rot=(-4, 4, 4), pinggul=(0, 0, .015*S(2*pi*t*4))); ps(B, 'senyum', mata='buka' if q < .5 else 'senang', naik=1, kepala_rot=(17*q, 0, 0), **PINGGANG)
    return g
class Ojek(Figur):
    """pengemudi ojek: jaket oranye, helm; tanpa merek"""
    GY = dict(figuran.G_OB, baju='#F07A1A', manset='#B8500A', lis='#F07A1A', lengan='panjang', uj=.93, celana='#2B3140', nama='OJEK'); TINGGI = .99
    ganti = dict(bentuk_kepala=figuran.kp_ob, BADAN=figuran.BD_OB, baju=lambda s: (figuran.kerah(s, '#B8500A'), s.patch(lambda z: (-.05, .05), .612, 1.12, mat('#F7F3E3', .4), .005, 4)), kepala_dio=lambda s: helm_(s), jam=figuran.sarung_)
def helm_(s, col='#F07A1A', kp=figuran.kp_ob, tb=.085):
    H = s.kpl; N, K_ = 96, 26; e0 = lambda az: 27-62*dio.ss(48, 80, abs(az)); V = []
    for j in range(K_+1):
        u = j/K_
        for i in range(N): az = -180+360*i/N; el = e0(az)+(90-e0(az))*u; V.append(kp(az, el, tb+.02*S(pi*u)))
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K_) for i in range(N)], mat(col, .2, 0, .9), H, 180, 1e-5).modifiers.new('t', 'SOLIDIFY').thickness = -.05
    P = [kp(az, e0(az), tb-.01) for az in (-180+360*i/N for i in range(N))]; o = selang(P, [.024]*N, mat('#1B1E25', .5), H, 5); o.data.splines[0].use_cyclic_u = True; V = [kp(-58+116*i/24, 30+15*j/6, tb+.03+.05*S(pi*j/6)) for j in range(7) for i in range(25)]; mesh(V, [(25*j+i, 25*j+i+1, 25*j+i+26, 25*j+i+25) for j in range(6) for i in range(24)], mat('#22262F', .08, 0, 1), H, 180).modifiers.new('t', 'SOLIDIFY').thickness = .012
SK.konteks = (lambda lama: lambda T: type(T).jadi() if isinstance(T, Figur) and not isinstance(T, Emak) else T.jadi() if isinstance(T, Emak) else lama(T))(SK.konteks)
def a11():
    """ojek jemputan datang, Dio terdiam"""
    set_adegan('depan'); kamera(2.0, 66, 3, fok=(0, -.4, 2.1), f=1.4)
    if not tokoh_(): return
    A = D(-1.02, .55, 20); M = empty((.55, -.45, 0), 0, 1); JG.kafe.skuter((0, 0, 0), 0, '#E8F0F4', 1.55); sk = max((o for o in bpy.data.objects if o.type == 'EMPTY' and abs(o.scale[0]-1.55) < 1e-4), key=lambda o: len(o.children)); sk.parent = M
    O = Ojek((-.18, 0, .52), -90, 1.36); O.G.parent = M; B = E('rol', .62, 0, -90); B.G.parent = M; B.G.location.z = .62; B.G.scale = (1.36*.93,)*3; tas(B.badan, (-.42, -.20, .86), 60, .72)
    duduk = dict(kaki_ki=(-.22, -.34, .0), kaki_ka=(.22, -.34, .0), pinggul=(0, 0, -.26), lutut=(0, -1, .3))
    def g(t):
        x = 5.0*max(0, 1-t/.75)**2 if t < 1.45 else -6.5*(t-1.45)**2; M.location.x = .55+x; M.rotation_euler = (0, math.radians(0), 0); ps(O, 'tawa', mata='buka', **duduk, ki=(-.30, -.52, .92), ka=(.30, -.52, .92), siku_ki=(-1, 0, -.4), siku_ka=(1, 0, -.4)); O.kpl.rotation_euler[2] = math.radians(48)
        ps(B, 'tawa', mata='senang', **{**duduk, 'pinggul': (0, 0, -.16)}, ki=(-.40, -.20, .88), siku_ki=(-1, .2, -.2), ka=(.46, -.12, 1.38+.05*S(t*18)), siku_ka=(1, .1, -.6), bentuk_ka='buka', jempol_ka=(0, -1, 0)); B.kpl.rotation_euler[2] = math.radians(50)
        ps(A, None, mulut='gelombang' if t < 1.4 else 'cemberut', mata='lebar', alis=-1.0, naik=4, lirik=(3, -1), keringat=2 if t > .6 else 0, ki=(-.44, -.28, 1.12), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.45, -.36, 1.14), siku_ka=(1, .2, -.6), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1))
    return g
def a12(): return _sorak(True, 'depan')
def pegang_hp(T, x=0, s=.85): return ponsel(T.badan, (x, -.50, 1.05), (22, 0, 0), s)
HP2 = dict(ki=(-.12, -.42, .98), ka=(.14, -.40, .95), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), kepala_rot=(8, 0, 0), condong=(4, 0, 0))
def a13():
    """sales mengirim promo"""
    set_adegan('lapangan'); kamera(2.2, 60, 5, fok=(0, 0, 2.0), f=1.5)
    if not tokoh_(): return
    A = [(D(-1.0, -.9, 38), 0)]+[(SL(i, *p, 38), i+1) for i, p in enumerate(((-1.85, .3), (-.75, .75), (-1.8, 2.0)))]; [pegang_hp(T) for T, _ in A]; B = [(E(g_, *p, -38), i) for i, (g_, p) in enumerate((('rol', (1.05, -.7)), ('bergo', (1.9, .5)), ('keriting', (.85, .95)), ('cepol', (1.85, 2.1))))]
    def g(t):
        for T, i in A: b = S(2*pi*(t*5+i*.3)); ps(T, 'nyengir', **{**HP2, 'ka': (.14, -.40, .95+.02*b)}, mata='lebar', alis=.3, lirik=(0, -3))
        for T, i in B: ps(T, 'o' if i % 2 else 'datar', mata='lebar', naik=3, lirik=(-3, 2), kepala_rot=(-6, 4*S(t*5+i), 0), **PINGGANG)
    return g
def a14():
    """tumpukan stiker menimbun sales"""
    set_adegan('lapangan'); kamera(2.0, 66, 6, fok=(0, 0, 1.9), f=1.5)
    if not tokoh_(): return
    A = [(D(0, -.5, 0), 0)]+[(SL(i, *p, r), i+1) for i, (p, r) in enumerate((((-1.35, .1), 10), ((1.35, .1), -10), ((-.70, 1.3), 5), ((.72, 1.3), -5)))]; R = random.Random(5); L = []
    for i in range(330):
        x, y = R.uniform(-3.0, 3.0), R.uniform(-1.6, 2.3); h = (1.62-.09*x*x)*(1-.10*abs(y-.2)**1.4)*R.random()**.45; L.append((stiker(i, (x, y, 0), (R.uniform(-75, 5), R.uniform(-40, 40), R.uniform(-45, 45)), R.uniform(.55, .74)), max(.12, h), R.random()))
    def g(t):
        n = min(1, .15+t/2.1)
        for o, h, q in L: o.location.z = h*min(1, n*1.05); o.hide_render = q > .25+n
        for T, i in A: ps(T, 'teriak' if i % 2 == 0 else 'protes', mata='lebar' if i % 2 else 'rapat', alis=-1, naik=3, keringat=2, ki=(-.46, -.16, 1.46+.05*S(t*17+i)), ka=(.46, -.16, 1.46-.05*S(t*17+i)), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), kepala_rot=(-8, 5*S(t*9+i), 0))
    return g
def a15():
    """HP membesar, bergetar, lalu meledak (ledakan di Remotion)"""
    set_adegan('lapangan'); kamera(2.0, 84, 2, fok=(0, -.7, 2.2), f=.9)
    if not tokoh_(): return
    A = D(-.05, 0, 0); H = hp_besar(None, (0, -1.0, 1.5), (8, 0, 0), 1)
    def g(t):
        u = min(1, t/.72); s = .30+.95*u*u; q = R_(t); H.scale = (s,)*3; H.location = (.10+.05*q[0]*u, -1.0, 1.58+.06*q[1]*u+.10*u); rot_(H, (8, 7*q[0]*u, 4*q[1])); H.hide_render = t >= .74; H.children[0].hide_render = H.hide_render
        for c in H.children: c.hide_render = H.hide_render
        if t < .74: ps(A, 'teriak', mata='lebar', alis=-1, naik=5, lirik=(0, -3), keringat=3, ki=(-.20-.22*u, -.44, 1.00+.05*u), ka=(.24+.22*u, -.44, 1.00+.05*u), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), jempol_ki=(0, -.3, 1), jempol_ka=(0, -.3, 1), condong=(-6*u, 0, 0))
        else: ps(A, 'nganga', mata='lebar', alis=-1, naik=4, keringat=2, **{**MINTA, 'ki': (-.46, -.34, 1.08), 'ka': (.46, -.34, 1.08)}, condong=(-10, 0, 0))
    return g
def R_(t): q = random.Random(int(t*30)); return q.uniform(-1, 1), q.uniform(-1, 1)
def a16(): return _sorak(True, 'lapangan')
def a17():
    """emak ngambek membelakangi kamera"""
    set_adegan('teras', warna='#C24B7A', no='7'); kamera(2.0, 84, 2.5, fok=(0, -.6, 2.1), f=1.2)
    if not tokoh_(): return
    B = E('rol', -.35, -.5, 0)
    def g(t):
        u = max(0, min(1, (t-3.05)/.30)); B.G.rotation_euler[2] = math.radians(172*u); k = dict(mata='lebar', naik=4) if t < 2.95 else dict(mata='judes', alis=.8); m = 'datar' if t < 1.9 else 'o' if t < 2.95 else 'cemberut'
        ps(B, m, **k, ki=(-.10, -.30, 1.00), ka=(.10, -.33, .95), siku_ki=(-1, 0, -.4), siku_ka=(1, 0, -.4), jempol_ki=(1, 0, .2), jempol_ka=(-1, 0, .2), kepala_rot=(-9*u, 7*u, 0), angkat=.10*S(pi*u))
    return g
def a18():
    """Dio ditolak pintu demi pintu; pintu berganti di Remotion"""
    set_adegan('teras', **WARNA_PINTU[VAR[0] % 4]); kamera(2.32, 72, 2.5, fok=(0, 0, 2.1), f=1.2)
    if not tokoh_(): return
    A = D(-.35, -.35, -148)
    def g(t):
        p = (t*3) % 1
        if p < .5: A.G.rotation_euler[2] = math.radians(-150); ps(A, 'tawa', mata='buka', ki=(-.28, -.12, .68), ka=(.30, -.46, 1.26+.05*S(p*25)), siku_ka=(1, .2, -.5), jempol_ka=(0, 0, 1))
        else: A.G.rotation_euler[2] = math.radians(18); ps(A, 'tawa', mata='rapat' if p < .75 else 'senang', alis=-.6, naik=2, ki=(-.44, -.24, 1.20), ka=(.44, -.24, 1.20), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), condong=(-9, 0, 0), keringat=2)
    return g
WARNA_PINTU = [dict(warna='#2E8B57', no='12'), dict(warna='#2F6FD0', no='348'), dict(warna='#C6492F', no='671'), dict(warna='#7A4BC2', no='1000')]; VAR = [0]
def a19():
    """Dio diplester, tetap jempol"""
    set_adegan('teras', **WARNA_PINTU[3]); kamera(2.08, 104, 2, fok=(0, -.6, 2.2), f=.9)
    if not tokoh_(): return
    A = D(0, -.4, 0)
    def g(t): u = min(1, max(0, (t-.75)/.25)); u = 1+2.2*(u-1)**3+1.2*(u-1)**2; ps(A, 'tawa' if t > .7 else ('i', 'a', 'e')[int(t*8) % 3], mata='buka' if t < .7 else 'senang', naik=2, ka=(.34+.10*u, -.20-.30*u, .72+.42*u), siku_ka=(1, .2, -.6), bentuk_ka='jempol' if u > .4 else 'kepal', jempol_ka=(0, 0, 1), kepala_rot=(0, 5*u, 5)); plester(A)
    return g
def a20(): return _sorak(False, 'lapangan')
def barisan_emak(t, L, **k):
    for T, i in L: b = S(2*pi*(t*2.2+i*.21)); ps(T, 'tawa', mata='senang', **{**ANGKUT, 'pinggul': (.02*b, 0, -.02+.02*abs(b))}, condong=(0, 4*b, 0), kepala_rot=(0, -5*b, 0), **k)
def _angkut(benda):
    set_adegan('kantor'); kamera(2.35, 60, 4, fok=(0, 0, 2.3), f=1.6)
    if not tokoh_(): return
    L = [(E(('bergo', 'rol', 'pashmina', 'cepol', 'senam', 'keriting', 'bergo', 'cepol')[i], x, y, 6*S(i*3)), i) for i, (x, y) in enumerate(((-1.15, -.6), (0, -.85), (1.15, -.6), (-1.85, .7), (-.62, .55), (.62, .55), (1.85, .7), (0, 1.9)))]; Q = benda()
    def g(t): barisan_emak(t, L); Q(t)
    return g
def a21():
    """karpet dan payung dioper di atas kepala"""
    def benda():
        A, B = karpet(None, (0, -.2, 3.30), (0, 0, 0), 2.6), payung(None, (0, .3, 3.95), (0, 0, 0), 1.0)
        def g(t): A.location = (-4.8+2.3*max(0, t-1.7), -.2, 3.42+.09*S(t*11)); rot_(A, (0, 5*S(t*9), 6)); B.location = (3.6-3.6*max(0, t-3.2), .3, 4.05+.10*S(t*10)); rot_(B, (0, 14+8*S(t*7), t*140))
        return g
    return _angkut(benda)
def a22():
    """galon kantor ikut diangkut"""
    def benda():
        A = galon(None, (0, -.3, 3.55), 1.9)
        def g(t): A.location = (-3.6+2.7*t, -.3, 3.62+.10*S(t*11)); rot_(A, (0, 78+10*S(t*8), 12))
        return g
    return _angkut(benda)
def a23():
    """SPV Galak marah, lalu digotong"""
    set_adegan('kantor'); kamera(2.35, 60, 4, fok=(0, 0, 2.3), f=1.6)
    if not tokoh_(): return
    L = [(E(('bergo', 'rol', 'pashmina', 'cepol', 'senam', 'keriting', 'bergo')[i], x, y, 6*S(i*3)), i) for i, (x, y) in enumerate(((-1.15, -.5), (0, -.7), (1.15, -.5), (-1.85, .8), (-.62, .7), (.62, .7), (1.85, .8)))]; H = Hendra((0, -1.7, 0), 0, K)
    def g(t):
        if t < 1.86:
            for T, i in L: ps(T, 'o' if i % 2 else 'datar', mata='lebar', naik=3, lirik=(0, -1), **PINGGANG)
            b = S(t*28); H.G.location = (0, -1.55, 0); H.G.rotation_euler = (0, 0, 0); pose(H, 'teriak', mata='lebar', alis=-6, naik=2, ki=(-.44, -.30, 1.30+.03*b), siku_ki=(-1, .1, -.6), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), ka=(.36, -.16, .84), siku_ka=(1, .3, 0), kepala_rot=(3, 3*b, 0), condong=(5, 0, 0), urat=1)
        else:
            u = min(1, (t-1.86)/.3); barisan_emak(t, L); H.G.location = (1.62, -.15, 3.22+.12*S(t*12)+.5*S(pi*u)); H.G.rotation_euler = (math.radians(-14), math.radians(-90), 0); q = S(t*22)
            pose(H, 'teriak', mata='lebar', alis=-1, naik=5, keringat=3, ki=(-.50, -.22, 1.30+.1*q), ka=(.50, -.22, 1.25-.1*q), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', kaki_ki=(-.16, -.16*q, .05), kaki_ka=(.16, .16*q, .05), kepala_rot=(0, 26, 0))
    return g
def a24():
    """juara: piala panci; kembang api di Remotion"""
    set_adegan('lapangan'); kamera(2.45, 64, 3, fok=(0, -.4, 2.5), f=1.4)
    if not tokoh_(): return
    B = E('rol', 0, -.7, 0); PI = piala_panci(B.badan, (.70, -.20, 1.42), .95); L = [(E(('bergo', 'keriting', 'cepol', 'pashmina', 'senam')[i], *p, 0), i) for i, p in enumerate(((-1.28, .3), (1.80, 1.15), (-.70, 1.6), (.40, 2.2), (-1.95, 1.9)))]
    def g(t):
        d = sorak(t*1.9, .7); d |= dict(ki=(-.31, -.08, 1.50), ka=(.62, -.18, 1.36), siku_ki=(-1, .1, 0), siku_ka=(1, .1, -.6), kepala_rot=(0, -6, 0), jempol_ki=(1, 0, .4), jempol_ka=(-1, -.3, .2)); ps(B, 'tawa', mata='senang', naik=2, **d)
        for T, i in L: ps(T, 'tawa', mata='senang', **sorak(t*2.1+i*.31))
    return g
def a25():
    """domino"""
    set_adegan('lapangan', spanduk=False); kamera(1.9, 56, 9, fok=(0, 1, 1.8), f=3)
    if not tokoh_(): return
    n = 11; L = []
    for i in range(n): T = D(-1.55+.42*i, -1.9+1.05*i, 60) if i == 0 else SL(i, -1.55+.42*i, -1.9+1.05*i, 60); ps(T, 'nganga', mata='rapat' if i % 2 else 'lebar', alis=-1, naik=3, ki=(-.44, -.2, 1.0), ka=(.44, -.2, 1.0), bentuk_ki='buka', bentuk_ka='buka'); L.append(T); T.G.rotation_mode = 'QUATERNION'
    from mathutils import Quaternion
    def g(t):
        for i, T in enumerate(reversed(L)):
            u = max(0, min(1, (t-.25-.115*i)/.34)); a = 84*(u*u if u < 1 else 1); d = Vector((-.55, -1, 0)).normalized(); ax = Vector((0, 0, 1)).cross(d); T.G.rotation_quaternion = Quaternion(ax, math.radians(a)) @ Quaternion((0, 0, 1), math.radians(0)); T.G.location.z = .16*u
    return g
def a26():
    """emak menunjuk deretan mobil, mata Dio jadi bintang"""
    set_adegan('lapangan', mobil=True, spanduk=False); kamera(2.45, 66, 7, fok=(0, -.6, 2.2), f=3)
    if not tokoh_(): return
    A, B = D(-.92, -.7, 16), E('rol', .85, -.6, -10); tas(B.badan, (.345, -.115, .645), -60, .82)
    def g(t):
        u = min(1, max(0, (t-1.6)/.25)); b = S(t*9); ps(B, 'senyum' if t < 1.7 else 'tawa' if int(t*6) % 2 else 'senyum', mata='buka' if t < 1.5 else 'sipit', naik=2, ka=(.34, -.10, .66), siku_ka=(1, .25, .1), ki=(-.33-.25*u, -.10+.16*u, .70+.72*u), siku_ki=(-1, .3, -.3), bentuk_ki='tunjuk' if u > .4 else 'kepal', jempol_ki=(0, -.6, .8), kepala_rot=(0, 4*u, -5))
        s = t > 2.2; ps(A, 'tawa' if s else None, **({} if s else dict(mulut='datar' if t < 1.7 else 'o')), mata='' if s else ('sipit' if t < 1.2 else 'lebar'), alis=-.6, naik=6 if s else 1, ki=(-.40, -.30, 1.22 if s else .80), ka=(.40, -.30, 1.22 if s else .80), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), kepala_rot=(-6 if s else 7, 4*b if s else 0, 0)); s and mata_bintang(A, 1+.10*b)
    return g
def _joget(t):
    pass
def a27():
    """semua sales joget"""
    set_adegan('lapangan', mobil=True, spanduk=False); kamera(2.25, 56, 7, fok=(0, 0, 2.1), f=3)
    if not tokoh_(): return
    L = pasukan_joget()
    def g(t): joget_semua(L, t)
    return g
def pasukan_joget(): return [(D(0, -1.2, 0) if i == 0 else SL(i-1, *p, -5*p[0]), i) for i, p in enumerate(((0, -1.2), (-1.35, -.3), (1.35, -.3), (-.72, .95), (.74, .95), (-2.15, 1.3), (2.15, 1.3), (0, 2.3)))]
def joget_semua(L, t, beku=False):
    for T, i in L: gy = ('kucing', 'gantian', 'angkat', 'pompa')[(i+int(t/.9)) % 4]; d = joget(t*2.2+(i % 2), gy, 1.15); d |= dict(mata='lebar', alis=-.9, naik=4) if beku else dict(mata='senang' if type(T) is not Haris else 'sipit'); pose(T, 'nganga' if beku else 'tawa', **d)
def a28():
    """musik mati: sales membeku, emak pergi menggelindingkan galon"""
    set_adegan('lapangan', mobil=True, spanduk=False); kamera(2.25, 56, 7, fok=(0, -.5, 2.1), f=3)
    if not tokoh_(): return
    L = pasukan_joget()
    for T, i in L: T.G.location.y += .9
    joget_semua(L, 2.15, True); B = E('rol', 0, -2.0, 90-14); GL = empty((0, -2.0, .31)); G2 = galon(GL, (0, 0, 0), 1.5, True)
    def g(t): x = -2.6+1.75*t; B.G.location.x = x; GL.location.x = x+1.05; G2.rotation_euler = (0, 1.05*x/.31+1.9, 0); ps(B, 'senyum', **{**lari(t*1.25), 'condong': (5, 0, 0), 'angkat': 0, 'pinggul': (0, 0, -.02), 'ki': (-.30, -.42, .74), 'ka': (.30, -.42, .74), 'siku_ki': (-1, .3, -.3), 'siku_ka': (1, .3, -.3), 'bentuk_ki': 'buka', 'bentuk_ka': 'buka', 'kepala_rot': (0, 0, -30)}, mata='buka', naik=2, lirik=(-3, 0))
    return g
# detik (dalam adegan) untuk gambar persetujuan
CONTOH = {1: 1.7, 2: 1.23, 3: 2.6, 4: .9, 5: .4, 6: 1.45, 7: 1.2, 8: .72, 9: 3.2, 10: .62, 11: .95, 12: .72, 13: 3.0, 14: 2.1, 15: .62, 16: .72, 17: 3.8, 18: .20, 19: 1.2, 20: .72, 21: 3.75, 22: 1.35, 23: 2.35, 24: .75, 25: 1.05, 26: 2.9, 27: 1.2, 28: 1.25}

def rupa(path, k, spp, tembus):
    s = bpy.context.scene; s.render.film_transparent = tembus; s.cycles.adaptive_threshold = .05 if tembus else .03; s.render.use_persistent_data = True
    if tembus: s.cycles.diffuse_bounces = s.cycles.glossy_bounces = 2
    render(path, round(1080*k), round(1920*k), spp)
def durasi(n):
    """panjang adegan dalam frame 60 fps; adegan 28 berlanjut sampai akhir (29)"""
    w = json.load(open(os.path.join(HERE, '..', 'src', 'emak', 'waktu.json'))); M = {a['no']: a['mulai'] for a in w['adegan']}
    return 2*((w['durasi'] if n == 28 else M[n+1])-M[n])
def lapis_video(folder, daftar, lompat):
    """semua frame tokoh kelipatan `lompat` (60 fps), 1080x1920; yang sudah ada atau sedang dikerjakan proses lain dilewati"""
    from PIL import Image; os.makedirs(folder, exist_ok=True)
    for n in daftar:
        F = list(range(20)) if n == 18 else [f for f in range(0, durasi(n)+4, lompat)]; g = None; t0 = time.time(); b = 0
        for f in F:
            p = os.path.abspath(f'{folder}/a{n:02d}_{f:04d}')
            if os.path.exists(p+'.webp'): continue
            try: os.close(os.open(p+'.kunci', os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            if g is None: LAPIS[0] = 'tokoh'; VAR[0] = 0; reset(); _ST.clear(); g = globals()[f'a{n}']()
            g(f/60); rupa(p+'.png', 1, 6, True); Image.open(p+'.png').save(p+'.tmp', 'WEBP', quality=90, method=2); os.rename(p+'.tmp', p+'.webp'); os.remove(p+'.png'); os.remove(p+'.kunci'); b += 1
        print('SELESAI', n, 'lompat', lompat, 'gambar', b, 'detik', round(time.time()-t0), flush=True)
if __name__ == '__main__' and sys.argv[1] == 'video':  # python emak_adegan.py video <folder> <no,...> <lompat>
    lapis_video(sys.argv[2], [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4]))
elif __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 32; ly = A[4].split(',') if len(A) > 4 else ('latar', 'tokoh'); os.makedirs(A[0], exist_ok=True); from PIL import Image
    for q in A[1].split(','):
        n, *w = q.split('@'); n, _, v = n.partition('v'); n = int(n); VAR[0] = int(v or 0)
        for l in ly:
            t0 = time.time(); LAPIS[0] = l; reset(); _ST.clear(); g = globals()[f'a{n}'](); nama = f'a{n:02d}'+(f'v{v}' if v else ''); p = os.path.abspath(f'{A[0]}/{nama}_{l}'); t1 = time.time()
            if l == 'latar': rupa(p+'.png', k, spp, False); Image.open(p+'.png').convert('RGB').save(p+'.jpg', quality=93); os.remove(p+'.png')
            else:
                for tt in ([float(x) for x in w] or [CONTOH[n]]): g(tt); pp = f'{p}_{round(tt*30):03d}'; rupa(pp+'.png', k, spp, True); Image.open(pp+'.png').save(pp+'.webp', quality=90, method=4); os.remove(pp+'.png')
            print('SELESAI', q, l, 'bangun', round(t1-t0, 1), 'total', round(time.time()-t0, 1), flush=True)
