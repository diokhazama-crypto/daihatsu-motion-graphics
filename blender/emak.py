"""Emak-emak untuk video "1000 Sales vs 1000 Emak-Emak". Tokoh orisinal, bukan tiruan orang nyata.
  from emak import Emak;  E = Emak('rol', loc, rot, skala);  E.pose(mulut='tawa', mata='senang', ...)      # skala sama dengan Dio
gaya: rol (tokoh utama), bergo, cepol, keriting, pashmina, senam
mata: buka, lebar, sipit, senang, rapat, judes.  mulut: senyum, tawa, teriak, o, datar, cemberut, sinis, kunyah
Memakai kerangka Tokoh/Dio seperti figuran.py: bagian di modul dio diganti sementara, jadi Dio tidak berubah.
python emak.py <folder> <gaya:sudut:wajah,...> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, tempfile, dio, tokoh; from dio import *
from figuran import Figur, g1_
from juragan import sandal_
kain_dio, jahit_dio = dio.kain, dio.jahit
KOSONG = lambda *a, **k: empty()

# ---------------------------------------------------------------- gaya
G_ = dict(tokoh.GAYA['dio'], lengan='pendek', uj=.44, nama='EMAK', kulit='#EFB992', jahit='#EFB992')
GY = dict(
    rol=dict(G_, baju='#D81E6B', motif=('bunga', '#FFD9E6', '#FFC93C', '#7FD1AE'), lis='#FFD23F', rambut='#2A1712', kepala='rol', bibir='#D3122E', sayu='#C86B9A', tas=0),
    bergo=dict(G_, kulit='#E7AC82', baju='#4B8F8C', motif=('titik', '#F7F3E3', '#F7F3E3', '#F7F3E3'), lis='#2F6F6C', kepala='bergo', jilbab='#F59BB6', manset='#2F6F6C', lengan='panjang', uj=.93, bibir='#D8456A', sayu='#8C6BB0', panjang=.965),
    cepol=dict(G_, kulit='#D99A6C', baju='#F08A1D', motif=('batik', '#6B2E12', '#FFE2A8', '#A5470F'), lis='#7A2E12', rambut='#1C1210', kepala='cepol', bibir='#B8203A', sayu='#B57B3A'),
    keriting=dict(G_, kulit='#F3C7A6', baju='#6A3FB5', motif=('bunga', '#E9D8FF', '#FFD23F', '#58C4DD'), lis='#E9D8FF', rambut='#5A2E1C', kepala='keriting', bibir='#E0365C', sayu='#6E8FD0', kacamata=1),
    pashmina=dict(G_, kulit='#EDB68F', baju='#8E2440', motif=('bunga', '#F6C9B8', '#F2E2B8', '#C9566E'), lis='#5E1428', kepala='pashmina', jilbab='#E9CFA6', manset='#5E1428', lengan='panjang', uj=.93, bibir='#A81E3C', sayu='#B06A4A', panjang=.965),
    senam=dict(G_, kulit='#DDA075', baju='#1FA7D8', motif=('garis', '#F6F33A', '#FFFFFF', '#F6F33A'), lis='#F6F33A', kepala='bergo', jilbab='#16305E', manset='#F6F33A', lengan='panjang', uj=.93, bibir='#E0406A', sayu='#4F7FC0', panjang=.86),
    promo=dict(G_, kulit='#D9A078', baju='#EFE3CC', motif=('garis', '#E3D2B2', '#EFE3CC', '#E3D2B2'), lis='#B98B4E', kepala='pashmina', jilbab='#2F6F73', manset='#EFE3CC', lengan='panjang', uj=.93, bibir='#B5574F', sayu='#C79A78', panjang=.965))
AKT = [None]                                                                    # gaya yang sedang dibangun

def _gambar(jenis, dasar, a, b, c):
    """gambar motif kain yang menyambung di keempat sisi"""
    from PIL import Image, ImageDraw
    p = os.path.join(tempfile.gettempdir(), f'motif_{jenis}_{dasar[1:]}_{a[1:]}.png')
    if os.path.exists(p): return p
    N = 1024; im = Image.new('RGB', (N, N), dasar); d = ImageDraw.Draw(im); R = random.Random(5)
    def ul(f, x, y, r):
        for dx in (-N, 0, N):
            for dy in (-N, 0, N):
                if -r*2 < x+dx < N+r*2 and -r*2 < y+dy < N+r*2: f(x+dx, y+dy)
    def bul(x, y, r, col): d.ellipse((x-r, y-r, x+r, y+r), fill=col)
    if jenis == 'bunga':
        T = [(170, 180, 84), (640, 110, 62), (420, 430, 92), (850, 390, 78), (150, 660, 66), (650, 720, 90), (380, 880, 64), (920, 850, 70)]
        for x, y, r in T:
            t0 = R.uniform(0, 6)
            def daun(X, Y):
                for q in (t0+.5, t0+3.4):
                    P = [(X+Co(q)*r*1.75*u-S(q)*w*r*.36, Y+S(q)*r*1.75*u+Co(q)*w*r*.36) for u, w in ((.7, 0), (1.05, 1), (1.3, .8), (1.62, 0), (1.3, -.8), (1.05, -1))]; d.polygon(P, fill=c)
            ul(daun, x, y, r*1.3)
        for x, y, r in T:
            t0 = R.uniform(0, 6)
            def bg(X, Y):
                for i in range(5): t = t0+2*pi*i/5; bul(X+Co(t)*r*.55, Y+S(t)*r*.55, r*.46, a)
                bul(X, Y, r*.30, b)
            ul(bg, x, y, r)
        for i in range(26): x, y = R.uniform(0, N), R.uniform(0, N); all((x-u)**2+(y-v)**2 > (r*1.5)**2 for u, v, r in T) and ul(lambda X, Y: bul(X, Y, 11, b), x, y, 11)
    elif jenis == 'titik':
        for i in range(8):
            for j in range(8): ul(lambda X, Y: bul(X, Y, 23, a), (i+.5*(j % 2)+.25)*N/8, (j+.5)*N/8, 23)
    elif jenis == 'batik':
        for i in range(4):
            for j in range(4):
                x, y = (i+.5*(j % 2)+.25)*N/4, (j+.5)*N/4
                def kw(X, Y):
                    for q in range(4): t = pi/4+q*pi/2; P = [(X+Co(t)*u-S(t)*w, Y+S(t)*u+Co(t)*w) for u, w in ((14, 0), (52, 30), (92, 26), (118, 0), (92, -26), (52, -30))]; d.polygon(P, fill=a); P = [(X+Co(t)*u-S(t)*w, Y+S(t)*u+Co(t)*w) for u, w in ((34, 0), (60, 12), (92, 0), (60, -12))]; d.polygon(P, fill=b)
                    bul(X, Y, 20, c); bul(X, Y, 11, b)
                    for q in range(4): t = q*pi/2; bul(X+Co(t)*62, Y+S(t)*62, 9, b)
                ul(kw, x, y, 130)
    elif jenis == 'garis':
        pass
    im.save(p); return p

def kain_(col, *a, **k):
    """kain biasa; warna baju emak diberi gambar motif, celana menjadi kulit"""
    g = AKT[0]
    if g and col == g['celana']: return tokoh.kulit(g['kulit'])
    m = kain_dio(col, *a, **k)
    if g and col == g['baju'] and g['motif'][0] != 'garis' and 'motif' not in m:
        m['motif'] = 1; t = m.node_tree; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(_gambar(g['motif'][0], col, *g['motif'][1:])); i.projection = 'BOX'; i.projection_blend = .25
        c = t.nodes.new('ShaderNodeTexCoord'); p = t.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (dict(bunga=2.0, titik=2.6, batik=2.6)[g['motif'][0]],)*3; p.inputs['Location'].default_value = (.13, .37, .21)
        t.links.new(c.outputs['Object'], p.inputs[0]); t.links.new(p.outputs[0], i.inputs[0]); t.links.new(i.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color'])
    return m

# ---------------------------------------------------------------- bentuk
BD = [(.60, .262, .214), (.70, .252, .204), (.81, .228, .182), (.93, .238, .190), (1.03, .234, .180), (1.11, .207, .148), (1.17, .140, .118), (1.215, .098, .098)]
def kp_(az, el, o=0):
    """wajah perempuan: bulat, pipi penuh, rahang halus, dagu kecil, hidung mungil"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.12; A = (az+180) % 360-180; B = abs(A)
    lebar = .955+.055*g1_(z+.36, .26)-.085*ss(-.60, -1, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.94)**p+(abs(z)/1.02)**p)**(1/p)+.018*g1_(A, 10)*g1_(el+57, 9)
    if B < 70: r += .034*g1_(B-33, 14)*g1_(el+17, 11)+.088*g1_(A, 4.6)*g1_(el+10.5, 4.0)+.014*g1_(A, 3.4)*g1_(el+2, 7)+.024*g1_(B-5.6, 2.5)*g1_(el+12, 2.6)
    return Vector((x, y, z))*(.43*r+o)

def rona(s, g):
    """rona pipi, pelupuk mata berwarna, dan bibir atas; warna menyatu dengan kulit"""
    o = max((c for c in s.kpl.children if c.type == 'MESH'), key=lambda c: len(c.data.vertices)); me = o.data; ca = me.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT'); k0, pk, sy = (Vector(lin(q)) for q in (g['kulit'], '#F2657A', g['sayu']))
    for v in me.vertices:
        q = v.co.normalized(); az, el = math.degrees(math.atan2(q.x, -q.y)), math.degrees(asin(q.z)); B = abs(az)
        c = k0.lerp(pk, min(.8, .66*g1_(B-34, 10)*g1_(el+15, 7)+.16*g1_(az, 5)*g1_(el+11, 4))); c = c.lerp(sy, .62*g1_(B-22.5, 11)*ss(4, 8, el)*(1-ss(13, 21, el))); ca.data[v.index].color = (*c, 1)
    m = s.k.copy(); me.materials[0] = m; t = m.node_tree; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'rona'; t.links.new(a.outputs[0], t.nodes['Principled BSDF'].inputs['Base Color'])

def anting(s, jatuh=.050):
    em = mat('gold', .22, .9)
    for sg in (1, -1):
        p = kp_(sg*90, -17, .040); ball(.017, p, em, s.kpl, 3); P = [p+Vector((sg*.006, .040*S(t), -.044+.044*Co(t))) for t in (2*pi*i/28 for i in range(28))]; o = selang(P, [.0075]*28, em, s.kpl, 4); o.data.splines[0].use_cyclic_u = True

def telinga(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.086, kp_(sg*92, -6, .004), k, H, 4, (.42, .72, 1.05)); ball(.050, kp_(sg*86, -5, .028), mat('#D98E6B', .7), H, 3, (.30, .55, 1.0)); ball(.028, kp_(sg*91, -14, .018), k, H, 3, (.6, .8, 1))

def topi_rambut(s, col, T, tb=.050, sisir='belakang', alur=30):
    """rambut menutup kepala; T = batas elevasi rambut menurut |az|; helai disisir ke belakang"""
    H = s.kpl; m = mat(col, .36, 0, .22); N, K = 420, 90; bt = lambda az: kurva(T, abs((az+180) % 360-180)); rg = lambda x: 1-(1-abs(S(x)))**2.1; vs = []
    for j in range(K+1):
        u = (j/K)**.85
        for i in range(N):
            az = -180+360*i/N; e0 = bt(az); el = 90-(90-e0)*u; a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e)
            ph = math.atan2(x, z+.35+1e-6)                                                     # jalur sisir depan ke belakang
            g = rg(ph*alur/2+.9*S(y*2.4+ph*3))-1; h = rg(ph*alur*1.45+1.3*S(y*3.1))-1; k_ = ss(.03, .22, u)
            vs.append(kp_(az, el, (tb+.012*ss(-.2, .8, y)+k_*(.0080*g+.0030*h))*max(0, 1-u**12)**.55-.005*u**20))
    mesh(vs, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5); return m

def helai(P, w, m, H, t=.55, G=14):
    """gumpal rambut runcing"""
    Q = catmull([Vector(p) for p in P], 8); n = len(Q); vv = []
    for i, q in enumerate(Q):
        T = (Q[min(i+1, n-1)]-Q[max(i-1, 0)]).normalized(); N_ = Vector((q.x, q.y, q.z)).normalized(); N_ = (N_-T*N_.dot(T)).normalized(); Bn = T.cross(N_); u = i/(n-1); f = w*min(1, .3+u*3)**.7*max(0, 1-u**2.6)**.6+.0008
        for g in range(G): b = 2*pi*g/G; vv.append(q+Bn*f*Co(b)+N_*f*t*S(b))
    return mesh(vv, [(i*G+g, i*G+(g+1) % G, (i+1)*G+(g+1) % G, (i+1)*G+g) for i in range(n-1) for g in range(G)]+[tuple(range(G)), tuple((n-1)*G+g for g in range(G))], m, H, 180)

def rol(H, p, sumbu, atas, L=.30, r=.075, col='#FF6FA8', rm=None):
    """satu rol rambut: tabung berlubang berwarna, rambut melilit di tengah"""
    ax = Vector(sumbu).normalized(); n = Vector(atas); n = (n-ax*n.dot(ax)).normalized(); b = ax.cross(n); p = Vector(p); pk = mat(col, .42, 0, .35); N = 40
    def ling(x, q, a): return p+ax*x+(n*Co(a)+b*S(a))*q
    def tab(R, m, sm=50): return mesh([ling(x, q, 2*pi*i/N) for x, q in R for i in range(N)], [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(len(R)-1) for i in range(N)], m, H, sm)
    h = L/2; tab([(-h, r*.72), (-h, r), (-h+.018, r*1.06), (-h+.036, r), (h-.036, r), (h-.018, r*1.06), (h, r), (h, r*.72), (-h, r*.72)], pk)
    for k in range(10):                                                                        # tonjolan kecil di ujung rol
        for x in (-h+.052, h-.052): ball(.0085, ling(x, r*1.02, 2*pi*(k+.5*(x > 0))/10), pk, H, 2)
    w = h-.070; V = []; J = 26
    for j in range(J+1):
        x = -w+2*w*j/J; q = r*1.03+.030*max(0, 1-abs(x/w)**5)**.5+.0050*S(x*190)
        V += [ling(x, q*(1+.012*S(3*2*pi*i/N+x*20)), 2*pi*i/N) for i in range(N)]
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(J) for i in range(N)], rm, H, 180)
    jp = mat('#FFE066', .3, 0, .4); kapsul(ling(-w*.4, r+.036, .5), ling(w*.4, r+.036, .5), .0070, jp, H)

# ---------------------------------------------------------------- kepala tiap gaya
T_PRP = [(0, 38), (14, 37), (30, 32), (44, 24), (56, 12), (66, 0), (74, -12), (80, -16), (87, 2), (96, 2), (106, -18), (118, -34), (135, -41), (180, -43)]      # garis rambut membulat
def kepala_(s):
    g = AKT[0]; H = s.kpl; j = g['kepala']; rona(s, g)
    for sg in (1, -1): tempel(oval(1.15, .55, 14), sg*2.6, -14.4, mat('#A8604A', .8), H, .002, .0005, 2)
    ball(.0085, kp_(23, -24, .001), mat('#4A2A1E', .5), H, 3) if j == 'rol' else None
    if j in ('bergo', 'pashmina'): return jilbab_kepala(s, g)
    telinga(s); anting(s); R = random.Random(4)
    if j == 'keriting':
        m = topi_rambut(s, g['rambut'], T_PRP, .07); pts = []
        for i in range(420):                                                                    # ikal rapat berbentuk bulat
            z = 1-2*(i+.5)/420; t = i*2.39996; q = math.sqrt(1-z*z); az, el = math.degrees(math.atan2(q*Co(t), -q*S(t))), math.degrees(asin(z)); A = abs(az); b = kurva(T_PRP, A)-(10 if A > 95 else -5)
            if el < b: continue
            pts.append((az, el))
        for az, el in pts:
            n = kp_(az, el, .085+.055*ss(0, 60, el)+R.uniform(-.012, .012)); u = n.normalized(); a1 = u.orthogonal().normalized(); a2 = u.cross(a1); r = R.uniform(.030, .042); t0 = R.uniform(0, 6); k = R.choice((1, -1))
            Q = [n+(a1*Co(t0+k*q*2*pi*1.6)+a2*S(t0+k*q*2*pi*1.6))*r*(1-.45*q)+u*(.045*q) for q in (i/18 for i in range(19))]; selang(Q, [.0205*(1-.35*abs(2*q/18-1)**3) for q in range(19)], m, H, 3)
        f = mat('#C92B4B', .2, 0, .8)
        for sg in (1, -1):                                                                       # kacamata baca bersudut
            P = [kp_(sg*(20.5+15.0*Co(t)+(1.4 if Co(t) > 0 else 0)*S(t)), .5+(13.5 if S(t) > 0 else 12.6)*math.copysign(abs(S(t))**.85, S(t))+3.0*max(0, Co(t))*max(0, S(t)), .058) for t in (2*pi*i/48 for i in range(48))]; o = selang(P, [.0105]*48, f, H, 5); o.data.splines[0].use_cyclic_u = True; garis([(sg*35, 5), (sg*52, 5), (sg*72, 2), (sg*88, 0)], .0085, f, H, .050, 1)
        garis([(-6, 4), (0, 6), (6, 4)], .0095, f, H, .056, 1); return
    m = topi_rambut(s, g['rambut'], T_PRP, .052)
    for sg in (1, -1): helai([kp_(sg*58, 20, .040), kp_(sg*66, 6, .034), kp_(sg*70, -8, .024), kp_(sg*67, -20, .014), kp_(sg*62, -27, .010)], .022, m, H)           # anak rambut di pelipis
    if j == 'rol':
        W = ('#FF6FA8', '#6FD0F0', '#FFD23F')
        for i, (el, az) in enumerate(((57, 0), (86, 0), (62, 180))): n = kp_(az, el, .105); rol(H, n, (1, 0, 0), n, .40, .078, W[i % 3], m)
        for sg in (1, -1):
            for i, (az, el, tl) in enumerate(((58, 45, 12), (104, 40, -6))): n = kp_(sg*az, el, .090); d = Vector((Co(math.radians(az))*sg*.25, S(math.radians(az)), .12)); d = d-n.normalized()*d.dot(n.normalized()); rol(H, n, d, n, .30, .066, W[(i+1) % 3], m)
        helai([kp_(-6, 46, .055), kp_(-13, 36, .050), kp_(-18, 28, .024), kp_(-15, 21, .016)], .020, m, H); helai([kp_(4, 46, .055), kp_(10, 37, .050), kp_(16, 30, .022), kp_(15, 25, .014)], .016, m, H)
        n = kp_(180, 4, .05); ball(.115, n, m, H, 4, (1.15, .8, .95))
    elif j == 'cepol':
        c = kp_(180, 66, .17); N, K = 90, 26; V = []                                              # cepol tinggi berpilin
        for a in range(N+1):
            t = 2*pi*a/N; q = Vector((Co(t), 0, S(t)))
        ball(.165, c, m, H, 5, (1.08, 1, .98))
        ax = c.normalized(); a1 = Vector((1, 0, 0)); a2 = ax.cross(a1)
        for k in range(3): Q = [c+ax*(-.075+.075*k+.02*S(3*t))+(a1*Co(t)+a2*S(t))*(.150-.030*k+.006*S(t*2+k)) for t in (2*pi*i/60 for i in range(60))]; o = selang(Q, [.044-.004*k+.005*S(2*pi*i*3/60) for i in range(60)], m, H, 6); o.data.splines[0].use_cyclic_u = True
        Q = [c-ax*.125+(a1*Co(t)+a2*S(t))*.135 for t in (2*pi*i/40 for i in range(40))]; o = selang(Q, [.026]*40, mat('#D3122E', .55), H, 5); o.data.splines[0].use_cyclic_u = True
        kapsul(c+Vector((-.24, -.05, .10)), c+Vector((.24, -.02, -.05)), .012, mat('gold', .25, .85), H); ball(.030, c+Vector((-.25, -.05, .105)), mat('#D3122E', .25, 0, .6), H, 3)
        helai([kp_(-8, 47, .040), kp_(-20, 38, .044), kp_(-32, 27, .030), kp_(-40, 15, .016), kp_(-42, 6, .010)], .026, m, H); helai([kp_(6, 46, .040), kp_(20, 38, .042), kp_(34, 27, .028), kp_(42, 14, .014)], .022, m, H)

# ---------------------------------------------------------------- jilbab
def jilbab_kepala(s, g):
    """bagian kepala: menutup rambut, telinga, dan bawah dagu, wajah terbuka oval"""
    H = s.kpl; col = g['jilbab']; m = kain_dio(col, .74, 300, .10); N, K = 160, 60; V = []; bg = g['kepala'] == 'bergo'
    def tepi(ps):
        c, q = Co(ps), S(ps); return (39 if c > 0 else 57)*c*c+51*q*q                              # sudut bukaan wajah: atas, bawah, samping
    def arah(ps, th): x, z, y = S(th)*S(ps), S(th)*Co(ps), -Co(th); return math.degrees(math.atan2(x, -y)), math.degrees(asin(z))
    for j in range(K+1):
        u = j/K
        for i in range(N):
            ps = 2*pi*i/N; t0 = math.radians(tepi(ps)); th = t0+(pi-t0)*u; az, el = arah(ps, th); lp = .0055*S(ps*9+u*5+1.4*S(ps*2))*ss(.05, .3, u)*(1 if not bg else .5)
            tb = .040+.030*g1_(u-.35, .4)+(.05*ss(0, -1, Co(ps))*ss(.0, .3, u))+lp; V.append(kp_(az, el, tb*min(1, .55+u*6)))
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    P = [kp_(*arah(2*pi*i/N, math.radians(tepi(2*pi*i/N))), .026) for i in range(N)]; o = selang(P, [.017]*N, m, H, 6); o.data.splines[0].use_cyclic_u = True
    if bg:                                                                                       # pet busa bergo
        V = []; n, k = 40, 8
        for j in range(k+1):
            u = j/k
            for i in range(n+1): ps = math.radians(-58+116*i/n); w = max(0, Co(ps*1.5))**.7; b = kp_(*arah(ps, math.radians(tepi(ps)+1)), .030); V.append(b+Vector((0, -.120*u*w, -.030*u*u*w+.018*S(pi*u)*w)))
        q = mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)], m, H, 180).modifiers.new('t', 'SOLIDIFY'); q.thickness = .022; q.offset = 0
    else:                                                                                        # lipatan silang pashmina dan bros
        for k, (e0, e1, w) in enumerate(((40, 60, .020), (47, 70, .018), (55, 80, .016))): garis([(-62, 6+k*8), (-40, 30+k*9), (-10, 46+k*10), (25, 46+k*11), (60, 20+k*12)], w, m, H, .060, .5)

def jilbab_badan(s, g):
    """juntai jilbab di bahu dan dada; pendek di samping supaya lengan bebas"""
    B = s.badan; m = kain_dio(g['jilbab'], .74, 300, .10); N, K = 200, 40; V = []; bg = g['kepala'] == 'bergo'; fr = 11 if bg else 8
    for j in range(K+1):
        u = j/K
        for i in range(N):
            a = 2*pi*i/N; c, q = Co(a), S(a); z1 = (.845 if bg else .90)*max(0, c)**1.3+(.90 if c <= 0 else 0)*abs(c)**1.3; w = abs(c)**1.3; z1 = z1+(1.0)*(1-w)
            z = 1.285+(z1-1.285)*u; f = ss(0, .55, u); bh = .292+.02*ss(.6, 1, u); rx = .200+(bh-.200)*S(pi/2*f)+.0; ry = .190+(.216 if c > 0 else .200)*0+(.030*f+.055*g1_(u-.72, .30) if c > 0 else .020*f)
            lp = (.013*S(a*fr+.8*S(a*3))+.006*S(a*fr*2+2))*ss(.25, 1, u); V.append(Vector(((rx+lp)*q, -(ry+lp)*c-.004, z)))
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, B, 180).modifiers.new('t', 'SOLIDIFY').thickness = .010
    P = V[K*N:]; o = selang(P, [.0085]*N, mat(g['jilbab'], .7) if bg else m, B, 4); o.data.splines[0].use_cyclic_u = True
    if not bg:
        q = Vector((.13, -.235, 1.13)); em = mat('gold', .22, .9); ball(.028, q, mat('#E8F2FF', .08, 0, 1), B, 3, (1, .6, 1))
        for i in range(8): t = 2*pi*i/8; ball(.0125, q+Vector((.034*Co(t), .004, .034*S(t))), em, B, 2)
        for k in range(3): selang(catmull([Vector((.13, -.226, 1.13)), Vector((.02-.05*k, -.236-.004*k, 1.075-.035*k)), Vector((-.13-.03*k, -.205, 1.05-.045*k)), Vector((-.25, -.09, 1.06-.05*k))], 8), [.013*S(pi*(.12+.8*i/24)) for i in range(25)], m, B, 5)

# ---------------------------------------------------------------- baju
def baju_(s):
    g = AKT[0]; B = s.badan; bj = kain_(g['baju']); ls = mat(g['lis'], .6); em = mat('gold', .22, .9); bpy.context.view_layer.update()
    if g['kepala'] in ('bergo', 'pashmina'):
        cyl(.075, .20, (0, .004, 1.16), s.k, B, 0, n=40); jilbab_badan(s, g)
        if g['motif'][0] == 'garis':
            for sg in (1, -1): s.patch(lambda z: tuple(sorted((sg*1.30, sg*1.75))), .83, 1.10, ls, .005, 8)
            s.patch(lambda z: (-.03, .03), .83, 1.10, mat('white', .4), .006, 4)
        return
    cyl(.078, .20, (0, .004, 1.17), s.k, B, 0, n=40); lh = lambda a: 1.075+.085*(1-Co(a))/2 if Co(a) > -2 else 0          # leher bulat berenda
    n = 72; tz = lambda a: 1.105+.075*((1-Co(a))/2)**.7; V = [s.torso(2*pi*i/n, tz(2*pi*i/n)+(1.215-tz(2*pi*i/n))*j/8, .0035) for j in range(9) for i in range(n)]
    mesh(V, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(8) for i in range(n)], s.k, B, 180); M = 176
    for r, o, z in ((.0110, .010, 0),): q = selang([s.torso(2*pi*i/M, tz(2*pi*i/M)+z, o) for i in range(M)], [r]*M, ls, B, 4); q.data.splines[0].use_cyclic_u = True
    for i in range(44): a = 2*pi*i/44; ball(.0155, s.torso(a, tz(a)-.016, .006), ls, B, 2, (1, .5, 1))
    if g['kepala'] != 'cepol':
        for z in (1.035, .985, .935): ball(.0125, s.torso(0, z, .008), mat('white', .3, 0, .5), B, 3, (1, .5, 1))
    P = [s.torso(-1.15+2.3*i/40, 1.158-.105*Co((-1.15+2.3*i/40)*pi/2.3), .014) for i in range(41)]                            # kalung emas
    for i, p in enumerate(P): ball(.0092 if i != 20 else .001, p, em, B, 2)
    ball(.024, P[20]+Vector((0, -.004, -.018)), em, B, 3, (.8, .5, 1.2)); ball(.012, P[20]+Vector((0, -.015, -.018)), mat('#D3122E', .1, 0, 1), B, 3)

# ---------------------------------------------------------------- wajah
def mata_(s, sg, jenis, lirik, X=21.5, Y=1):
    """mata bulat besar, pelupuk tegas, bulu mata lentik di ujung luar"""
    a, H = s.sementara, s.kpl; hit = mat('#140C0A', .3, 0, .4); jd = jenis == 'judes'; rx, up, lo = {'buka': (10.6, 9.6, 7.6), 'lebar': (11.4, 13, 10.6), 'sipit': (10.2, 4.4, 4.2), 'judes': (10.6, 5.0, 7.0)}[jenis]
    f = lambda x: max(0, 1-abs(x/rx)**2.3)**.60; tl = 1.5; hi = lambda x: up*f(x)+tl*sg*x/rx; lw = lambda x: -lo*f(x)+tl*sg*x/rx; xs = [-rx+2*rx*i/24 for i in range(25)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FBF8F6', .22, 0, .5), H, .002, .008)); lx, ly = lirik; cx, cy = max(-3.8, min(3.8, lx*.8))-sg*.5, max(-3.4, min(3.4, ly*.8))+(-.6 if jd else 0)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.10*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.1, min(hi(x)-.1, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n; a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    k = .92 if jenis == 'lebar' else 1; bulat(6.9*k, mat('#1C0F0A', .25), .0105); bulat(5.9*k, mat('#6B3A1E', .3, 0, .15), .0118); bulat(3.4*k, hit, .0131); bulat(1.8, mat('#FFFFFF', .2, emit=.8), .0146, 2.0, 2.6 if up > 6 else .8, 16)
    if up > 6: bulat(.9, mat('#FFFFFF', .2, emit=.5), .0146, -2.3, -2.4, 12)
    a.append(garis([(sg*X+x*1.03, Y+hi(x)+.5) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx*1.04)], .0125, hit, H, .009, .45))
    for t, L, d in ((.98, 6.6, 28), (.80, 6.0, 44), (.58, 5.0, 58), (.34, 4.0, 70)):                            # bulu mata lentik
        x = sg*rx*t; b = (sg*X+x, Y+hi(x)+.6); r = math.radians(d); a.append(garis([b, (b[0]+sg*Co(r-.35)*L*.55, b[1]+S(r-.35)*L*.55), (b[0]+sg*Co(r)*L, b[1]+S(r)*L+.8)], .0085, hit, H, .014, .1))
    a.append(garis([(sg*X+x, Y+lw(x)-.2) for x in (-rx*.7, 0, rx*.5, rx*.9)], .0042, mat('#7A3F2E', .6), H, .006, .3))
    for t in (.85, .6): x = sg*rx*t; a.append(garis([(sg*X+x, Y+lw(x)-.3), (sg*X+x+sg*1.2, Y+lw(x)-1.9), (sg*X+x+sg*2.4, Y+lw(x)-2.6)], .0045, hit, H, .009, .1))

def alis_(s, sg, y, miring, X=21.5):
    """alis tipis melengkung"""
    y -= 2.2; t = math.radians(miring*24); c, n = Co(t), S(t); P = [(-10.4, .2), (-5, 2.0), (1.5, 3.6), (8, 2.4), (13.6, -2.4)]; m = mat(s.gg.get('rambut', '#2A1712') if s.gg['kepala'] not in ('bergo', 'pashmina') else '#2A1A14', .6)
    Q = [Vector((sg*(X+x*c-z*n), y+z*c+x*n, 0)) for x, z in P]; Q = [kp_(p.x, p.y, .004) for p in catmull(Q, 7)]; L = len(Q); s.sementara.append(selang(Q, [.0118*min(1, .62+i/9)*max(.12, 1-(i/(L-1))**2.6) for i in range(L)], m, s.kpl, 5))

def mulut_(s, jenis):
    a, H, g = s.sementara, s.kpl, s.gg; Y = -29.5; lp = mat(g['bibir'], .28, 0, .45); gl, gg, lid = mat('#47101A', .5), mat('#FFFDF8', .22, 0, .5), mat('#EE6F78', .42); gr = mat('#5E0E1A', .5)
    def bibir(w, lk, geser=0, monyong=1, mir=0):
        """bibir tertutup: busur atas berlekuk, bawah penuh; lk = lengkung sudut"""
        f = lambda x: lk*(x/w)**2+mir*x/w; X = [-w+2*w*i/16 for i in range(17)]; at = lambda x: f(x)+(2.9*max(0, 1-abs(x/w)**1.5)-1.3*g1_(x, w*.16))*monyong; bw = lambda x: f(x)-3.8*max(0, 1-abs(x/w)**2.0)*monyong
        for F, G_, tb in ((at, lambda x: f(x)-.3, .010), (lambda x: f(x)+.3, bw, .014)): L = [(x, F(x)) for x in X]+[(x, G_(x)) for x in X[-2:0:-1]]; my = sum(q[1] for q in L)/len(L); a.append(tempel([(x, y-my) for x, y in L][::-1], geser, Y+my, lp, H, .001, tb, 6))
        a.append(garis([(geser+x*1.08, Y+f(x)) for x in (-w, -w*.5, 0, w*.5, w)], .0058, gr, H, .012, .35))
    def buka(w, at, bw, ck, gigi, rim=2.0, lidah=1, y0=0):
        n = 28; X = [-w+2*w*i/n for i in range(n+1)]; f = lambda x: ck*(x/w)**2+y0; h = lambda x: max(0, 1-abs(x/w)**2.2)**.62; U = lambda x: f(x)+at*h(x)-.9*g1_(x, w*.14); D_ = lambda x: f(x)-bw*h(x); my = y0+(at-bw)/2+ck*.3
        P = lambda e: [(x*(1+e/w), U(x)+e*(.35+.65*h(x))) for x in X]+[(x*(1+e/w), D_(x)-e*1.15*(.35+.65*h(x))) for x in X[-2:0:-1]]; T = lambda L, m, o, t=0, r=8: a.append(tempel([(x, y-my) for x, y in L], 0, Y+my, m, H, o, t, r)); T(P(rim), lp, .001, .012); T(P(0), gl, .0140)
        if lidah: a.append(tempel(oval(w*.55, bw*.26, 28), 0, Y+y0-bw*.70, lid, H, .0156, .004, 5))
        if gigi:
            L = X[1:-1]; m = len(L); V = [tokoh.kepala(x*.95, Y+U(x)-.25-gigi*h(x)**.7*j/8, .0165+.0030*S(pi*(.15+.7*j/8))) for j in range(9) for x in L]; a.append(mesh(V, [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(8) for i in range(m-1)], gg, H, 180))
    if jenis == 'senyum': bibir(12.5, 3.8, monyong=1.12)
    elif jenis == 'datar': bibir(8.5, 0)
    elif jenis == 'cemberut': bibir(8.6, -3.4, monyong=1.15)
    elif jenis == 'sinis': bibir(10.5, 1.6, 2, 1, 3.0)
    elif jenis == 'kunyah': bibir(6.0, -.4, 3, 1.35)
    elif jenis == 'monyong': bibir(5.4, 0, 0, 1.6)
    elif jenis == 'tawa': buka(14.5, 1.0, 13.5, 5.0, 5.0, y0=-.5)
    elif jenis == 'teriak': buka(12.5, 5, 18, -1, 4.6)
    elif jenis == 'o': buka(6.4, 5.4, 8.6, 0, 0, 2.6)
    elif jenis == 'ngomel': buka(11.5, 4.2, 10.5, -3.5, 4.4)

# ---------------------------------------------------------------- kelas
class Emak(Figur):
    def __init__(s, gaya='rol', loc=(0, 0, 0), rot=0, skala=1):
        s.gg = GY[gaya]; s.rok_p = s.gg.get('panjang', .80)
        with s.jadi(): Tokoh.__init__(s, 'dio', loc, rot, skala*.93)
        s.kpl.scale = (.80,)*3; s.kpl.location.z = 1.555; bpy.data.objects.remove(s.pinggul)
        if s.gg['kepala'] in ('bergo', 'pashmina'): s.kpl.location.z = 1.565
    @contextlib.contextmanager
    def jadi(s):
        ganti = dict(bentuk_kepala=kp_, BADAN=BD, lipatan=lambda a, z: 0, baju=baju_, kepala_dio=kepala_, sepatu=sandal_, kain=kain_, jam=s.gelang, jahit=KOSONG); lama = {k: getattr(dio, k) for k in ganti}; g, ak = tokoh.GAYA['dio'], AKT[0]
        [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = s.gg; AKT[0] = s.gg
        try: yield
        finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g; AKT[0] = ak
    def torso(s, a, z, o=0):
        with s.jadi(): p = Tokoh.torso(s, a, z, o)
        p.y -= .042*g1_(z-.985, .085)*max(0, Co(a))**.6*(1+.10*g1_(abs(p.x)-.10, .06)); return p                 # dada keibuan, lembut
    def gelang(s, _, E):
        em = mat('gold', .22, .9)
        for x in (-.050, -.030, -.012): P = [Vector((x+.004*S(t), .0585*Co(t), .0585*S(t))) for t in (2*pi*i/32 for i in range(32))]; o = selang(P, [.0062]*32, em, E, 4); o.data.splines[0].use_cyclic_u = True; s.sementara.append(o)
    def wajah(s, mata='buka', mulut='senyum', alis=0, naik=0, lirik=(0, 0), keringat=0, **_):
        a, H = s.sementara, s.kpl; hit = mat('#140C0A', .3, 0, .4); X = 21.5
        for sg in (1, -1):
            if mata in ('buka', 'lebar', 'sipit', 'judes'): mata_(s, sg, mata, lirik)
            elif mata == 'senang':
                a.append(garis([(sg*X-10, -1), (sg*X-6, 5.6), (sg*X, 8.2), (sg*X+6, 5.6), (sg*X+10, -1)], .0150, hit, H))
                for x, y, d in ((9.6, .5, 8), (7.6, 4.0, 26), (4.6, 6.6, 46)): r = math.radians(d); a.append(garis([(sg*(X+x), y), (sg*(X+x+Co(r)*3), y+S(r)*3), (sg*(X+x+Co(r)*5.4), y+S(r)*5.4+1)], .0080, hit, H, .012, .1))
            elif mata == 'rapat': a.append(garis([(sg*(X-9), 4), (sg*X, 2.4), (sg*(X+8), 4.8)], .014, hit, H)); [a.append(garis([(sg*(X+x), 3.4), (sg*(X+x+2), .6), (sg*(X+x+3.6), -1.0)], .0075, hit, H, .012, .1)) for x in (7, 3, -1)]
            alis_(s, sg, dict(lebar=24, buka=19.5, judes=13.5, sipit=15).get(mata, 18.5)+naik, alis)
        mulut_(s, mulut) if mulut else None
        if keringat: Tokoh_keringat(s, keringat)
    def pose(s, **k):
        with s.jadi(): Tokoh.pose(s, **{**dict(ki=(-.33, -.10, .70), siku_ki=(-1, .25, .1), ka=(.33, -.10, .70), siku_ka=(1, .25, .1), kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 12)), **k}); s.rok(k)
        return s
    def rok(s, k):
        """rok daster yang mengikuti kedua kaki; tepi bawah berenda"""
        g = s.gg; kaki = []
        for o in s.sementara:
            if o.parent == s.akar and o.data and o.type == 'CURVE' and len(o.data.splines[0].points) == 60: kaki.append([Vector(p.co[:3]) for p in o.data.splines[0].points])
        M = Matrix.Translation(s.badan.location) @ s.badan.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*s.badan.scale, 1)); N, K = 200, 64; pj = s.rok_p; V = []; fr = 13
        for j in range(K+1):
            u = j/K; t = ss(.27, .46, u); q = max(0, (u-.26)/.74)*pj*59; i0 = min(58, int(q)); fr_ = q-i0; A, B = (L[i0].lerp(L[i0+1], fr_) for L in kaki)
            for i in range(N):
                a = 2*pi*i/N; d = Vector((S(a), -Co(a), 0)); atas = M @ s.torso(a, .805-.20*min(1, u*3.4), .006+.012*min(1, u*8)+.02*u+.004*S(a*26)*ss(0, .04, u))
                w = ss(-.16, .16, (A-B).dot(d)); c = B.lerp(A, w); r = .165+.034*ss(.3, 1, u); r += (.012*S(a*fr+.7*S(a*2))+.006*S(a*(fr*2-3)+1))*ss(.25, 1, u)
                bw = c+Vector((d.x*r, d.y*r*(1.30-.20*ss(.3, 1, u)), 0)); V.append(atas.lerp(bw, t) if u < .46 else bw)
        F = [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)]; o = mesh(V, F, kain_(g['baju']), s.akar, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .008; s.sementara.append(o)
        pg = [M @ s.torso(2*pi*i/120, .805+dz, .010) for dz in (-.020, .020) for i in range(120)]; o = mesh(pg, [(i, (i+1) % 120, 120+(i+1) % 120, 120+i) for i in range(120)], mat(g['lis'], .6), s.akar, 180); o.modifiers.new('t', 'SOLIDIFY').thickness = .012; s.sementara.append(o)
        ls = mat(g['lis'], .6); E = V[K*N:]; q = selang([p+Vector((0, 0, .030)) for p in E], [.0085]*N, ls, s.akar, 4); q.data.splines[0].use_cyclic_u = True; s.sementara.append(q); q = selang(E, [.0120]*N, ls, s.akar, 4); q.data.splines[0].use_cyclic_u = True; s.sementara.append(q)

def Tokoh_keringat(s, n):
    for az, el, r in ((-47, 27, .036), (49, 14, .030), (-60, 6, .024))[:n]:
        p = kp_(az, el, .03); m = mat('#8FDCFF', .08, 0, 1); s.sementara.append(ball(r, p, m, s.kpl)); s.sementara.append(cyl(r*.9, r*1.9, p+Vector((0, 0, r*.35)), m, s.kpl, 0, n=24, r2=.001))

# ---------------------------------------------------------------- barang bawaan
def tas(parent, p, rot=0, s=1, col=('#E8402A', '#F8F4E8', '#2E7DC9'), isi=True, tali=.26):
    """tas belanja anyaman bergaris; p = titik pegangan tali"""
    G = empty(p, rot, s, parent); h, w, d = .36, .235, .11; z0 = -tali-h; R = random.Random(3); n = 12
    for k in range(n):
        a, b = k/n, (k+1)/n; W = lambda u: w*(.80+.20*u); D = lambda u: d*(.85+.15*u); hull([(sx*W(u), sy*D(u), z0+h*u) for u in (a, b) for sx in (-1, 1) for sy in (-1, 1)], mat(col[(k//2) % 3], .45, 0, .2), G, .004)
        for i in range(9):
            for sy in (-1, 1): box((.040, .008, h/n*.9), ((-1+2*(i+.5)/9)*W(a)*.95, sy*(D(a)+.002), z0+h*a), mat(col[(k//2+(1 if (i+k) % 2 else 0)) % 3], .45, 0, .2), G, .002)
        for i in range(5):
            for sx in (-1, 1): box((.008, .036, h/n*.9), (sx*(W(a)+.002), (-1+2*(i+.5)/5)*D(a)*.95, z0+h*a), mat(col[(k//2+(1 if (i+k) % 2 else 0)) % 3], .45, 0, .2), G, .002)
    for sy in (-1, 1): selang(catmull([Vector(q) for q in ((-.13, sy*d, -tali-.02), (-.10, sy*d*.6, -tali*.45), (0, 0, 0), (.10, sy*d*.6, -tali*.45), (.13, sy*d, -tali-.02))], 8), [.0125]*33, mat(col[2], .4, 0, .3), G)
    if isi:
        hj, pt = mat('#3E9B45', .6), mat('#EFF3DE', .5)
        for i in range(5): x = .03+.028*i; Q = catmull([Vector((x, .02*S(i*2), -tali-.10)), Vector((x+.02, .0, -tali+.06)), Vector((x+.05+.02*i, -.02, -tali+.19+.02*S(i*3)))], 7); selang(Q[:8], [.013]*8, pt, G); selang(Q[7:], [.013*(1-.75*k/(len(Q)-8)) for k in range(len(Q)-7)], hj, G)
        for i in range(11): t = R.uniform(0, 6); x = -.10+R.uniform(-.06, .05); q = Vector((x, R.uniform(-.05, .05), -tali+R.uniform(.0, .10))); ball(.052, q, mat(('#2F8F3C', '#46A94B', '#257A35')[i % 3], .6), G, 3, (1, .35, 1.2)).rotation_euler = (R.uniform(-.6, .6), t*.2, t)
        ball(.055, (.0, -.055, -tali+.02), mat('#E23B22', .25, 0, .6), G, 3); ball(.050, (-.09, -.07, -tali+.01), mat('#F08A1D', .5), G, 3)
    return G

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    import time
    for n in A[1].split(','):
        g, sd, wj = (n.split(':')+['0', 'senyum'])[:3] if n.count(':') < 2 else n.split(':'); t = time.time(); reset(); stage('#E9DDE3', power=1.35, fill=.5); B = Emak(g, rot=float(sd) if wj != 'wajah' else 0)
        ex = dict(senyum={}, tawa=dict(mata='senang', mulut='tawa'), marah=dict(mata='judes', mulut='ngomel', alis=.75), kaget=dict(mata='lebar', mulut='o', naik=2), sinis=dict(mata='sipit', mulut='sinis', alis=.35, lirik=(3, 0)), lari=dict(mata='lebar', mulut='teriak', kaki_ki=(-.12, -.34, .10), kaki_ka=(.12, .34, .22), arah_ka=(55, 0, 6), ki=(-.36, -.30, 1.25), ka=(.38, -.28, 1.35), condong=(12, 0, 0)))
        dekat = wj[0] == 'w'; wj = wj[1:] if dekat else wj; B.pose(**ex[wj]); camera((0, 0, 1.0), 9, 0, 4, 128) if not dekat else camera((0, 0, 1.52), 8, 0, 2, 225); render(os.path.abspath(f'{A[0]}/{g}_{sd}_{"w" if dekat else ""}{wj}.png'), round(800*k), round((1100 if not dekat else 800)*k), spp); print(n, round(time.time()-t, 1), flush=True)
