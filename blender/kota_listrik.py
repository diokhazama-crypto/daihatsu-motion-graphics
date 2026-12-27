"""Kota yang semua mobilnya listrik; Dio lewat naik Ayla merah.
python kota_listrik.py <folder> <belakang,kanan | 1,2,3,4> [skala] [sampel]
belakang/kanan = pemandangan di kaca mobil (buat dulu), 1-2 dari dalam mobil, 3-4 dari atas"""
import sys, os
if __name__ == '__main__': ARG = sys.argv[1:]; sys.argv = ['x']
from mobil_dalam import *
import mobil_dalam as DALAM
from lib import tree, bush, shop, office, house, pump, camera
from mobil_ayla import ayla; from mobil_airev import airev
FOLDER = '.'; CM = 2.1; WARNA = ('#F7F8FA', '#A9D5F2', '#BFE3C4', '#F6D3CB', '#F6DE8C')

def langit(k=.75):
    dunia_('#CFE6FA', k); l = bpy.data.lights.new('m', 'SUN'); l.energy = 3.0; l.angle = math.radians(3); l.color = lin('#FFF0D6'); o = bpy.data.objects.new('m', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = [math.radians(a) for a in (44, 8, -28)]
def stasiun(x, y, rot):
    """tiang cas"""
    G = empty((x, y, .22), rot, 1); box((.95, .6, 2.5), (0, 0, 0), mat('#F4F7FA', .4, 0, .5), G, .12); box((.70, .05, .62), (0, -.30, 1.62), mat('#123047', .2, 0, .5), G, .04); hull([(a, y_, 1.93+b) for y_ in (-.35, -.33) for a, b in ((.05, .24), (-.17, -.03), (.0, -.03))], mat('#39E08A', .4, emit=1.2), G, 0); hull([(a, y_, 1.93+b) for y_ in (-.35, -.33) for a, b in ((-.05, -.24), (.17, .03), (.0, .03))], mat('#39E08A', .4, emit=1.2), G, 0)
    box((.97, .62, .16), (0, 0, 1.1), mat('#22B573', .4), G, .02); text('CAS', .30, (0, -.33, .62), mat('#14804F', .5), G, depth=.012, bevel=0)
def kota(ayla_=True, sopir=True, jauh=99):
    langit(); x0, x1 = -90, 90; mesh([(x, y, 0) for y in (-120, 120) for x in (x0*2, x1*2)], [(0, 1, 3, 2)], mat('#A8CF8E', .95), None); mesh([(x, y, .03) for y in (-10, 10) for x in (x0*2, x1*2)], [(0, 1, 3, 2)], mat('#5B616C', .85), None); pt = mat('#F5F6F8', .7)
    for sg in (-1, 1): box((360, 4.6, .22), (0, sg*12.3, 0), mat('#D9D4CB', .85), None, .04); box((360, .3, .28), (0, sg*10.1, 0), mat('#EFEDE8', .8), None, .03); box((360, .14, .012), (0, sg*9.5, .03), pt, None, 0)
    box((360, .16, .012), (0, .16, .03), mat('#F2C230', .7), None, 0); box((360, .16, .012), (0, -.16, .03), mat('#F2C230', .7), None, 0); [box((2.6, .16, .012), (x, sg*4.9, .03), pt, None, 0) for sg in (-1, 1) for x in range(-90, 91, 6)]
    R = random.Random(4); T_ = ('WARUNG CAS', 'KOPI COLOKAN', 'BENGKEL KABEL', 'CAS KILAT', 'BAKSO VOLT', 'TOKO BATERAI')
    for sg in (-1, 1):
        for i, x in enumerate(range(-88, 89, 11)):
            y, r = sg*(18.6 if i % 3 != 1 else 19.6), 0 if sg > 0 else 180
            if i % 3 == 1: office((x, y, 0), r, None, 3.1, 'KANTOR', 4+i % 2)
            else: shop((x, y, 0), r, 3.2, 2.6, 2, ('cream', '#F3D9C9', '#D8E6EC', '#E9E2F2')[i % 4], ('red', '#2C7BE5', '#22A06B', '#F2A93B')[(i+(sg > 0)) % 4], T_[(i+3*(sg > 0)) % 6], None, 2.9)
            if i % 2 == (sg > 0): stasiun(x+4.6, sg*11.6, r)
            else: tree((x+5.4, sg*13.4, .2), 2.2, None, 'leaf', i)
    for i in range(70): a = R.choice((-1, 1)); tree((R.uniform(-95, 95), a*R.uniform(27, 60), 0), R.uniform(2.4, 3.6), None, R.choice(('leaf', 'leaf2')), i)
    j = 0
    for y, r, xs in ((2.45, 0, (-46, -33, -21, -10.5, 11.5, 23, 36, 50)), (7.2, 0, (-52, -38, -25, -13, 1.8, 15, 29, 43)), (-2.45, 180, (-48, -34, -22, -7, 6, 19, 33, 47)), (-7.2, 180, (-41, -28, -15, -1, 13, 26, 40))):
        for x in xs:
            if abs(x) > jauh: j += 1; continue
            airev((x, y, .03), r, CM, WARNA[(j*3+j//5) % 5], lights=.4); j += 1
    if ayla_:
        G = ayla((0, 2.45, .03), 0, CM, lights=.3)
        if sopir: Q = Tokoh('dio', (0, 0, 0), 0, 1.12); naik(Q, G, .03, -.36, 1.08, 78); pasang_pose(Q, dict(SOP, mata='buka', naik=2, kepala_rot=(-10, 0, -12)), 1, [('teriak', .7)]); polos(Q); l = lampu_titik((0, 0, 0), 34, '#FFF1DC', .2); l.parent = G; l.location = (.42, -.30, 1.22)
        bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'MESH' and not o.parent and max(o.dimensions) < .5 and (o.matrix_world@Vector(o.bound_box[0])).length < .6]      # cetakan sepatu di titik nol
        return G
def kabin_siang(f):
    """kabin gelap yang sama, kursi polos, pemandangan siang dari kota di atas"""
    DALAM.jalan_malam = lambda: Image.open(f'{f}/belakang.png').convert('RGB').filter(ImageFilter.GaussianBlur(3)); ST = kabin(); q_ = bpy.data.objects; [setattr(v, 'co', (v.co.x*.41, v.co.y, 1.00+(v.co.z+3.2)*.385)) for o in q_ if o.type == 'MESH' and len(o.data.vertices) == 4 and abs(o.data.vertices[0].co.y-9) < .01 for v in o.data.vertices]; dunia_('#DDEBFA', .85)
    p = mesh([(-11, -9, -1.3), (-11, 13, -1.3), (-11, 13, 11.1), (-11, -9, 11.1)], [(0, 1, 2, 3)], gambar_mat('kanan', lambda: Image.open(f'{f}/kanan.png').convert('RGB').filter(ImageFilter.GaussianBlur(3)), 1, (1, 1), 1.25), None); u = p.data.uv_layers.new(name='UVMap') if not p.data.uv_layers else p.data.uv_layers[0]; [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    krem, ab_, mer = mat('#C6C0B5', .95), mat('#363B45', .85), mat('#B3262B', .35, 0, .5)
    for o in q_:                                                                 # warna kabin Ayla: plafon krem, list dasbor perak
        if o.type == 'MESH' and o.data.materials:
            m = o.data.materials[0]; z = (o.matrix_world@Vector(o.bound_box[1])).z
            if m == mat('#33363D', .95) or (m == ab_ and z > 2.6): o.data.materials[0] = krem
            if m == mer: o.data.materials[0] = mat('#A9AEB5', .34, .7)
    for sg in (-1, 1):
        hull([(sg*x, y, z) for x in (1.84, 1.80) for y, z in ((-.95, 1.88), (-.95, 1.50), (.35, 1.84))], mat('#A9AEB5', .34, .7), None, .008); [box((.012, 1.18-.21*i, .010), (sg*1.795, -.33-.10*i, 1.83-.062*i), mat('#33363B', .6), None, 0) for i in range(5)]
    gp = mat('#23262C', .85); [box((.14, 6, 2.0), (sg*1.92, .9, -1.0), gp, None, .03) for sg in (-1, 1)]; box((4.4, .22, 2.0), (0, 3.55, -1.0), gp, None, .03)
    LP = lampu_area((0, -5.2, 4.2), 3.4, 420, '#FFF6E8', (XD, 0, 2.1)); L2 = lampu_area((-4.6, -1.2, 4.0), 1.8, 170, '#FFEBC8', (XD, .1, 2.2)); LP.visible_glossy = L2.visible_glossy = False; return ST
def adegan_(n, f):
    reset(); GERAK.clear()
    if n in ('belakang', 'kanan', 'depan'):
        kota(False)
        if n == 'belakang': camera((-20, 2.45, 3.4), 20, 90, 0, 30)
        elif n == 'depan': camera((20, 2.45, 3.3), 21, -90, 1, 34)
        else: camera((0, -12, 3.2), 14.5, 180, 0, 30)
        return (1500, 700)
    if n in ('3', '4'):
        kota(jauh=30)
        if n == '3': camera((.6, 2.2, 1.3), 22, 74, 30, 50)
        else: camera((1.0, 1.0, 0), 40, -90, 89.9, 50)
        return (1080, 1920)
    kabin_siang(f); D = Tokoh('dio', (XD, .05, 0), 0, K); k = dict(SET)
    def pegang(s_, a): r = math.radians(a); q = dict(k); tangan_di(D, q, Vector((XD+.62*Co(r), -1.06, 1.36+.60*S(r))), s_); k[s_] = q[s_]
    sabuk(XD-.36, XD+.40, -.50 if n == '1' else -.40, 1.92, 1.08, .055, '#8D96A5'); pegang('ki', 158)
    if n == '1': k.update(kepala_rot=(-2, 0, 8), mata='lebar', alis=-.6, naik=6, ka=(.42, -.46, 1.24), bentuk_ka='buka', siku_ka=(1, .1, -.7)); m = [('teriak', .75)]; kam((-.26, 0, 2.42), 4.1, 3, 0, 7.5)
    else: pegang('ka', 22); k.update(kepala_rot=(-2, 0, 44), mata='buka', alis=-.3, naik=4); m = [('o', .7)]; kam((XD+.02, -.30, 2.60), 2.70, 3, 47, 3.3)
    pasang_pose(D, k, 1, m); return (1080, 1920)
if __name__ == '__main__':
    sk = float(ARG[2]) if len(ARG) > 2 else 1; sp = int(ARG[3]) if len(ARG) > 3 else 48; os.makedirs(ARG[0], exist_ok=True)
    for n in ARG[1].split(','): w, h = adegan_(n, ARG[0]); bpy.context.scene.cycles.transparent_max_bounces = 12; render(os.path.abspath(f'{ARG[0]}/{n}.png'), round(w*sk), round(h*sk), sp); print('jadi', n, flush=True)
