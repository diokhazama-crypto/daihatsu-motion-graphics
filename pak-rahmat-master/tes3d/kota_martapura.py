"""KOTA MARTAPURA saat HAUL ABAH GURU SEKUMPUL (plate samping, gaya DIO SERIES / dunia x2, sama dengan dunia_ayla).
Jalan kota: deret ruko (toko intan, busana muslim, kitab, soto Banjar), gapura & halaman masjid, rumah Banjar Bubungan Tinggi,
posko relawan (air minum gratis), baliho selamat datang, umbul-umbul hijau-kuning-putih, bendera segitiga;
di belakang: MASJID AGUNG berkubah hijau toska + 2 menara. Tanpa tokoh 3D (tokoh/jamaah digambar 2,5D di episode).
<venv-blender>/bin/python tes3d/kota_martapura.py [mtp_haul|mtp_haul_sore] [sampel]   (PRATINJAU=1 cek cepat)
Dibangun dalam METER nyata lalu diperbesar x2 (dunia x2). Bidang tokoh y=0 = tengah lajur dekat; kaki di Y 1430."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
import jalan_kalimantan as JK                    # helper mesh, rumput helai
import pohon_lebat as PL                         # pohon rindang lebat (daun runcing partikel)
import bpy, bmesh
import util3d as U
import plate3d_bangun as PB
from util3d import mat
from mathutils import Matrix

NAMA = ARG[0] if ARG else 'mtp_haul'; SAMPEL = int(ARG[1]) if len(ARG) > 1 else 24
OUT = os.path.join(os.path.dirname(HERE), 'plate3d')
L = PB.L; SK = 2.0
kotak, silinder, bola, kerucut = JK.kotak, JK.silinder, JK.bola, JK.kerucut
JK.G = 0.0                                        # jalan datar

def lathe(profil, loc, m, seg=48):
    """benda putar (kubah bawang, drum, menara) dari profil [(r, z)] bawah -> atas."""
    me = bpy.data.meshes.new('putar'); bm = bmesh.new(); ring = []
    for r, z in profil:
        ring.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for a, b in zip(ring, ring[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bm.faces.new(ring[0][::-1])
    if profil[-1][0] > 1e-3: bm.faces.new(ring[-1])
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.materials.append(m); o = bpy.data.objects.new('putar', me); bpy.context.collection.objects.link(o); o.location = loc; return o

def kubah(x, y, z, R, M, EMAS, seg=48):
    """kubah bawang + mahkota emas + bulan sabit."""
    pr = [(R, 0), (R * 1.06, .22 * R), (R * 1.12, .5 * R), (R * 1.06, .82 * R), (R * .82, 1.12 * R), (R * .5, 1.4 * R),
          (R * .2, 1.62 * R), (R * .06, 1.74 * R), (0, 1.78 * R)]
    lathe(pr, (x, y, z), M, seg)
    lathe([(R * .08, 0), (R * .08, .12 * R), (0, .12 * R)], (x, y, z + 1.72 * R), EMAS, 16)
    bola((x, y, z + 1.92 * R), R * .07, EMAS, 14); bola((x, y, z + 2.08 * R), R * .05, EMAS, 14)
    silinder((x, y, z + 2.2 * R), R * .012, R * .3, EMAS, v=8)
    r = R * .12; zc = z + 2.45 * R; pts = []                                                     # bulan sabit menghadap atas
    for k in range(13):
        a = math.radians(-160 + 140 * k / 12) - math.pi / 2 + math.pi; pts.append((math.cos(a) * r, math.sin(a) * r))
    for k in range(13):
        a = math.radians(-125 + 70 * (12 - k) / 12) - math.pi / 2 + math.pi; pts.append((math.cos(a) * r * .8, math.sin(a) * r * .8 + r * .32))
    PB.prisma([(x + px, zc + pz) for px, pz in pts], y - .04, y + .04, EMAS)

def jendela_lengkung(xc, y, z0, w, h, M, tebal=.08, n=10):
    """panel lengkung (jendela/pintu arch) menghadap kamera."""
    r = w / 2; pts = [(xc - r, z0), (xc + r, z0)] + [(xc + r * math.cos(math.pi * k / n), z0 + h - r + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
    PB.prisma(pts, y - tebal, y, M)

def bintang8(xc, y, zc, r, M, tebal=.03):
    """bintang 8 (ornamen islami) = 2 persegi diputar 45 derajat."""
    for a in (0, math.pi / 4):
        pts = [(xc + r * math.cos(a + math.pi / 4 + k * math.pi / 2), zc + r * math.sin(a + math.pi / 4 + k * math.pi / 2)) for k in range(4)]
        PB.prisma(pts, y - tebal, y, M)

_PELEPAH = {}
def kelapa(x, y, z, tinggi, rnd, BATANG, M_DAUN):
    """pohon kelapa: batang melengkung + pelepah berdaun sirip (mesh sungguhan, bukan bola)."""
    if 'm' not in _PELEPAH:
        me = bpy.data.meshes.new('pelepah'); bm = bmesh.new(); Lp = 4.2
        for i in range(26):
            t = i / 25; px = Lp * t; pz = .9 * t - 1.9 * t * t
            pj = .95 * math.sin(math.pi * min(1, t * 1.15)) * (1 - .35 * t)
            for sg in (1, -1):
                v = [bm.verts.new((px, 0, pz)), bm.verts.new((px + .12, 0, pz)), bm.verts.new((px + .32, sg * pj, pz - .38 * pj)), bm.verts.new((px + .26, sg * pj, pz - .4 * pj))]
                bm.faces.new(v)
        bm.to_mesh(me); bm.free(); me.materials.append(M_DAUN); _PELEPAH['m'] = me
    n = 8; tz = z; tx = x
    for k in range(n):                                                            # batang melengkung
        dx = math.sin(k / n * 1.2) * .5
        silinder((x + dx, y, z + tinggi * (k + .5) / n), .2 - .05 * k / n, tinggi / n * 1.05, BATANG, (0, .06, 0), 10)
        tx = x + dx; tz = z + tinggi * (k + 1) / n
    bola((tx, y, tz), .35, BATANG, 12)
    for k in range(13):
        a = k / 13 * 6.283 + rnd.uniform(-.15, .15)
        o = bpy.data.objects.new('pelepah', _PELEPAH['m']); bpy.context.collection.objects.link(o)
        o.location = (tx, y, tz); o.rotation_euler = (0, rnd.uniform(-.35, .1), a); s_ = rnd.uniform(.85, 1.1); o.scale = (s_, s_, s_)
    for k in range(5): bola((tx + rnd.uniform(-.25, .25), y + rnd.uniform(-.25, .25), tz - .35), .16, mat('buah_kelapa', L('#5E7A22'), .6), 10)

def bangun(waktu='siang'):
    sc = U.kosongkan(); PB.sc = sc; JK._C.clear(); PL.GEROMBOL.clear(); _PELEPAH.clear()
    sore = waktu == 'sore'
    PB.dunia_langit(.06 if sore else .07, 10 if sore else 38)
    rnd = random.Random(17)
    ASPAL = JK.mat_noise('aspal', L('#45484D'), L('#53565C'), 1.5, .9); PUTIH = mat('putih', (.82, .82, .8), .5)
    BETON = mat('beton', L('#A3A6AB'), .8); TROT = PB.lantai_keramik(L('#C9BBA3'), L('#BDAF97'), 1.1, .9)
    PAVING = PB.lantai_keramik(L('#B7AFA2'), L('#A8A093'), 2.2, .85)
    TEMBOK = mat('tembok_masjid', L('#F4F1E8'), .6); KREM = mat('krem', L('#EADFC8'), .6)
    TOSKA = mat('kubah', L('#13897A'), .28, metal=.15); TOSKA2 = mat('kubah2', L('#0F6E62'), .35)
    HIJAU = mat('hijau', L('#1E7A47'), .5); HIJAU_T = mat('hijau_tua', L('#155C35'), .5)
    EMAS = mat('emas', L('#E2B23C'), .25, metal=.85); KUNING = mat('kuning', L('#F4C51C'), .45)
    GELAP = mat('lengkung_gelap', L('#1E2A2E'), .4); KACA = mat('kaca', L('#2F4252'), .06, metal=.3)
    BESI = mat('besi', L('#26282D'), .35, metal=.6); HITAM = mat('hitam', L('#1B1C1F'), .5)
    PUTIH_T = mat('putih_teks', (1, 1, 1), .4); MERAH = mat('merah', L('#C8262B'), .45)
    KAYU = JK.mat_noise('kayu_ulin', L('#5E3A1E'), L('#7A4C28'), 3.0, .7); KAYU2 = mat('kayu2', L('#8A5A2E'), .7)
    SIRAP = JK.mat_noise('sirap', L('#3E3530'), L('#544840'), 4.0, .85); SENG = mat('seng', L('#9AA3AD'), .35, metal=.6)
    BAMBU = mat('bambu', L('#C9A85A'), .6); BATANG = JK.mat_noise('batang', L('#8F8A80'), L('#6B665D'), 2.0, .8)
    BATANG_K = JK.mat_noise('batang_kelapa', L('#8C7B62'), L('#6E604C'), 6.0, .85)
    DAUN_K = mat('daun_kelapa', L('#4E8A2A'), .55)
    try: DAUN_K.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = .1
    except Exception: pass
    RUMPUT = JK.mat_noise('rumput', L('#2E5419'), L('#426A20'), 1.0, .9)
    PASTEL = [mat(f'cat{i}', L(h), .7) for i, h in enumerate(('#EBDDC2', '#D9E6D3', '#F0E2C0', '#DCE4EC', '#EFD5C4', '#E6E0CF', '#D6E8E0'))]
    KAIN = [mat('kain_hijau', L('#1E8A4C'), .7), mat('kain_kuning', L('#F2C21B'), .7), mat('kain_putih', (.92, .92, .9), .7)]

    # ---------------- jalan + trotoar (sama dengan dunia_ayla)
    kotak((0, 1.75, -.1), (300, 7.0, .2), ASPAL)
    for k in range(-60, 61): kotak((k * 3.0, 1.75, .005), (1.6, .14, .01), PUTIH)
    for yy, w in ((-1.87, .24), (5.37, .24)): kotak((0, yy, .0), (300, w, .26), BETON)
    kotak((0, -7.0, .06), (300, 10.2, .12), TROT); kotak((0, 6.9, .06), (300, 2.9, .12), TROT)
    kotak((0, -25, -.02), (300, 40, .04), RUMPUT)

    # ---------------- RUKO (deret toko 2-3 lantai)
    NAMA_TOKO = [('TOKO INTAN & PERMATA', '#1E5AA8'), ('BUSANA MUSLIM', '#1E7A47'), ('SOTO BANJAR', '#C8262B'),
                 ('KITAB & SAJADAH', '#155C35'), ('KAIN SASIRANGAN', '#7A2E8A'), ('OLEH-OLEH BANJAR', '#D9731A'),
                 ('MINYAK WANGI', '#1E7A47'), ('TOKO EMAS', '#B8860B')]
    def ruko(x, lebar, lantai, k):
        yf = 8.5; dalam = 14; cat = PASTEL[k % len(PASTEL)]; h = 3.6 * lantai + .8
        kotak((x, yf + dalam / 2, h / 2), (lebar, dalam, h), cat)
        kotak((x, yf + 1.2, 1.6), (lebar - .6, 2.4, 3.2), GELAP)                                     # ruang toko (gelap)
        kotak((x, yf - .02, 1.5), (lebar - .9, .05, 2.6), KACA)
        for i in range(int(lebar // 1.2)):                                                           # barang dagangan (rak)
            kotak((x - lebar / 2 + .9 + i * 1.2, yf + .3, .9 + (i % 2) * .5), (.8, .2, .35), PASTEL[(i + k) % 7])
        kotak((x, yf - .7, 3.25), (lebar, 1.5, .08), SENG, (math.radians(-12), 0, 0))              # kanopi
        nm, wr = NAMA_TOKO[k % len(NAMA_TOKO)]
        kotak((x, yf - .06, 3.95), (lebar - .3, .1, .9), mat(f'papan{k}', L(wr), .5))
        U.teks(nm, (x, yf - .13, 3.95), min(.5, (lebar - .8) / (len(nm) * .62)), PUTIH_T)
        for f in range(1, lantai):                                                                  # lantai atas: jendela lengkung
            zf = 3.6 * f + .6
            for j in range(2):
                xj = x - lebar / 4 + j * lebar / 2
                jendela_lengkung(xj, yf, zf, 1.3, 2.2, HITAM, .04); jendela_lengkung(xj, yf - .04, zf + .08, 1.1, 2.0, KACA, .04)
            kotak((x, yf - .5, zf - .05), (lebar - .4, 1.0, .12), cat)                               # balkon
            for i in range(int(lebar / .4)): kotak((x - lebar / 2 + .4 + i * .4, yf - .95, zf + .45), (.05, .05, .9), BESI)
            kotak((x, yf - .95, zf + .9), (lebar - .4, .07, .07), BESI)
        kotak((x, yf - .05, h - .3), (lebar + .1, .25, .6), PUTIH)                                   # parapet
        for i in range(int(lebar / 1.6)): bintang8(x - lebar / 2 + .9 + i * 1.6, yf - .18, h - .3, .2, HIJAU)
    xs = -40.0; k = 0
    while xs < -6.5:
        w = rnd.choice([5.0, 5.5, 6.0]); ruko(xs + w / 2, w, rnd.choice([2, 3, 3]), k); xs += w + .2; k += 1
    xs = 21.0
    while xs < 50:
        w = rnd.choice([5.0, 5.5, 6.0]); ruko(xs + w / 2, w, rnd.choice([2, 3]), k); xs += w + .2; k += 1

    # ---------------- GAPURA + pagar halaman masjid (x -6..7)
    for xp in (-1.9, 2.9):
        kotak((xp, 8.6, 2.6), (1.1, 1.1, 5.2), TEMBOK); kotak((xp, 8.6, .2), (1.3, 1.3, .4), HIJAU_T)
        kotak((xp, 8.6, 5.25), (1.3, 1.3, .2), HIJAU); kubah(xp, 8.6, 5.35, .45, TOSKA, EMAS, 32)
        jendela_lengkung(xp, 8.04, 1.0, .6, 2.6, HIJAU_T, .03)
    for k in range(17):                                                                          # lengkung gapura
        a = math.pi * k / 16; r = 2.4
        kotak((.5 + r * math.cos(a), 8.6, 4.4 + r * .55 * math.sin(a)), (.5, .7, .42), TEMBOK, (0, -a + math.pi / 2, 0))
    kotak((.5, 8.2, 5.45), (3.0, .1, .62), HIJAU); U.teks('AHLAN WA SAHLAN', (.5, 8.13, 5.45), .26, mat('emas_teks', L('#F2CB55'), .3, metal=.5))
    for x0, x1 in ((-6.5, -2.5), (3.5, 7.0)):
        kotak(((x0 + x1) / 2, 8.6, .35), (x1 - x0, .35, .7), TEMBOK)
        for i in range(int((x1 - x0) / .25)): kotak((x0 + .12 + i * .25, 8.6, 1.1), (.05, .05, .8), HIJAU_T)
        kotak(((x0 + x1) / 2, 8.6, 1.52), (x1 - x0, .1, .08), HIJAU_T)
        for xp in (x0, x1): kotak((xp, 8.6, .9), (.4, .4, 1.8), TEMBOK); bola((xp, 8.6, 1.95), .2, EMAS, 12)
    kotak((.5, 30, .03), (4.0, 44, .06), PAVING)                                                  # jalan masuk ke masjid

    # ---------------- RUMAH BANJAR BUBUNGAN TINGGI (x 8..20)
    xb, yb = 13.8, 15.0; lt = 1.6
    for i in range(5):
        for j in range(3): kotak((xb - 4 + i * 2, yb - 3 + j * 3, lt / 2), (.25, .25, lt), KAYU)        # tiang ulin (panggung)
    kotak((xb, yb, lt + 1.6), (8.0, 9.0, 3.2), KAYU)                                              # badan
    for i in range(40): kotak((xb - 3.95 + i * .2, yb - 4.52, lt + 1.6), (.03, .02, 3.2), KAYU2)    # papan dinding
    PB.prisma([(xb - 4.4, lt + 3.2), (xb + 4.4, lt + 3.2), (xb, lt + 10.2)], yb - 4.9, yb + 4.5, SIRAP)   # atap bubungan tinggi
    PB.prisma([(xb - 3.6, lt + 3.3), (xb + 3.6, lt + 3.3), (xb, lt + 9.0)], yb - 4.95, yb - 4.9, KAYU2)   # bidang gevel
    for sgn in (1, -1):                                                                             # lis gevel kuning-hijau
        a = math.atan2(7.0, 4.4) * sgn
        kotak((xb - sgn * 2.2, yb - 5.0, lt + 6.7), (.22, .12, 8.3), KUNING, (0, a, 0))
        kotak((xb - sgn * 2.05, yb - 5.04, lt + 6.6), (.1, .12, 8.0), HIJAU, (0, a, 0))
    kotak((xb, yb - 5.0, lt + 10.55), (.12, .12, .9), KUNING); bola((xb, yb - 5.0, lt + 11.05), .16, KUNING, 12)   # jamang
    for sgn in (1, -1):                                                                             # anjung samping + atap sindang
        kotak((xb + sgn * 5.5, yb + .5, lt + 1.4), (3.0, 6.0, 2.8), KAYU)
        PB.prisma([(xb + sgn * 4.0, lt + 3.9), (xb + sgn * 7.3, lt + 2.6), (xb + sgn * 7.3, lt + 2.75), (xb + sgn * 4.0, lt + 4.05)],
                  yb - 2.8, yb + 3.8, SIRAP)
        jendela_lengkung(xb + sgn * 5.5, yb - 2.52, lt + .8, 1.0, 1.7, HIJAU, .04)
    kotak((xb, yb - 6.0, lt - .05), (6.0, 2.4, .12), KAYU2)                                       # surambi (teras)
    PB.prisma([(xb - 3.4, lt + 3.0), (xb + 3.4, lt + 3.0), (xb + 3.4, lt + 3.15), (xb - 3.4, lt + 3.15)], yb - 7.3, yb - 4.6, SIRAP)
    for xp in (xb - 2.9, xb + 2.9): kotak((xp, yb - 7.1, lt + 1.5), (.16, .16, 3.0), KAYU2)
    for i in range(24): kotak((xb - 2.9 + i * .25, yb - 7.1, lt + .45), (.05, .05, .8), KUNING)
    kotak((xb, yb - 7.1, lt + .85), (5.9, .08, .08), HIJAU)
    for j in range(5): kotak((xb, yb - 7.4 - j * .32, lt - .32 * (j + 1) + .16), (1.4, .32, .08), KAYU2)   # tangga
    for xw in (xb - 2.4, xb + 2.4):                                                                  # jendela tinggi berdaun
        kotak((xw, yb - 4.56, lt + 1.7), (1.2, .05, 2.0), HIJAU); kotak((xw, yb - 4.6, lt + 1.7), (.9, .05, 1.7), KACA)
        kotak((xw, yb - 4.62, lt + 2.85), (1.4, .06, .2), KUNING)
    kotak((xb, yb - 4.56, lt + 1.35), (1.3, .05, 2.6), KAYU2); kotak((xb, yb - 4.6, lt + 2.75), (1.5, .06, .2), KUNING)   # pintu

    # ---------------- MASJID AGUNG (belakang, pusat x 1)
    xm, ym = 1.0, 62.0
    kotak((xm, ym + 12, 7.0), (44, 30, 14), TEMBOK)                                              # ruang utama
    kotak((xm, ym - 3.6, 4.8), (48, 7.0, 9.6), TEMBOK)                                            # serambi
    kotak((xm, ym - 7.15, 9.4), (48.4, .3, .8), HIJAU); kotak((xm, ym - 7.2, 8.7), (48.4, .2, .25), EMAS)
    for i in range(11):                                                                          # arkade lengkung
        jendela_lengkung(xm - 20 + i * 4, ym - 7.1, 0, 2.9, 7.2, GELAP, .06)
        jendela_lengkung(xm - 20 + i * 4, ym - 7.14, 0, 3.2, 7.5, EMAS, .02)
    for i in range(10): bintang8(xm - 18 + i * 4, ym - 7.2, 8.0, .35, EMAS)
    for i in range(9): jendela_lengkung(xm - 16 + i * 4, ym - 3.1, 10.2, 1.6, 3.2, KACA, .05)
    kotak((xm, ym + 12, 14.2), (44.6, 30.6, .4), HIJAU)
    lathe([(10.5, 0), (10.5, 4.2), (10.9, 4.2), (10.9, 4.6), (0, 4.6)], (xm, ym + 10, 14.4), TEMBOK)   # drum kubah
    for k in range(16):
        a = 2 * math.pi * k / 16
        if math.sin(a) < -.2: jendela_lengkung(xm + 10.5 * math.cos(a), ym + 10 + 10.5 * math.sin(a) - .02, 15.0, 1.2, 2.6, KACA, .05)
    kubah(xm, ym + 10, 19.0, 9.4, TOSKA, EMAS, 64)
    for dx in (-16, 16):
        lathe([(3.0, 0), (3.0, 2.0), (0, 2.0)], (xm + dx, ym + 2, 14.4), TEMBOK, 32); kubah(xm + dx, ym + 2, 16.4, 2.9, TOSKA, EMAS, 40)
    for dx in (-22.5, 22.5):                                                                     # menara
        xx = xm + dx * 1.18; yy = ym - 2
        kotak((xx, yy, 6), (3.4, 3.4, 12), TEMBOK); kotak((xx, yy, 12.2), (3.8, 3.8, .4), HIJAU)
        lathe([(1.45, 0), (1.45, 14), (1.25, 14), (1.25, 22)], (xx, yy, 12.4), TEMBOK, 8)
        for zr_, rr in ((26.2, 2.1), (34.6, 1.8)):
            lathe([(rr, 0), (rr, .5), (rr * .7, .9), (0, .9)], (xx, yy, zr_), HIJAU, 24)
            for k in range(16): silinder((xx + rr * .95 * math.cos(k * .3927), yy + rr * .95 * math.sin(k * .3927), zr_ + 1.1), .04, .8, EMAS, v=6)
        lathe([(1.1, 0), (1.1, 3.0), (0, 3.0)], (xx, yy, 34.6), TEMBOK, 24)
        kubah(xx, yy, 37.6, 1.15, TOSKA, EMAS, 32)
        for z in (15.5, 20.0, 30.0): jendela_lengkung(xx, yy - 1.47, z, .5, 1.4, GELAP, .03)

    # ---------------- halaman masjid: rumput helai + kelapa + pohon
    for xk, yk in ((-4.0, 12.5), (5.2, 13.0), (-4.5, 26), (5.5, 27), (-12, 40), (13, 41)):
        kelapa(xk, yk, 0, rnd.uniform(9, 12), rnd, BATANG_K, DAUN_K)
    for xk, yk, tg in ((-9, 34, 10), (9.5, 33, 9), (-26, 50, 12), (27, 50, 12), (-40, 30, 11), (42, 30, 10)):
        PL.pohon(xk, yk, 0, tg, rnd, BATANG, rnd.choice(['rindang', 'ketapang', 'tinggi']))
    # rumah-rumah latar (atap seng pelana) di kiri-kanan halaman
    for k in range(40):
        x = rnd.uniform(-90, 90)
        if abs(x - 1) < 26: continue
        y = rnd.uniform(26, 52); w = rnd.uniform(6, 9); h = rnd.uniform(3.5, 6.5); cat = rnd.choice(PASTEL)
        kotak((x, y, h / 2), (w, 8, h), cat)
        PB.prisma([(x - w / 2 - .4, h), (x + w / 2 + .4, h), (x, h + 2.4)], y - 4.4, y + 4.4, rnd.choice([SENG, SIRAP, mat('genteng', L('#9C4A2C'), .7)]))
    for k in range(70):
        x = rnd.uniform(-160, 160); y = rnd.uniform(80, 150)
        if abs(x - 1) < 30 and y < 95: continue
        PL.pohon(x, y, 0, rnd.uniform(9, 15), rnd, BATANG, rnd.choice(['rindang', 'tinggi']))
    kotak((0, 110, -.05), (600, 160, .1), RUMPUT)

    # ---------------- POSKO RELAWAN (tenda di trotoar jauh)
    def posko(x, lebar, judul):
        for xp in (x - lebar / 2, x + lebar / 2):
            for yp in (5.9, 8.1): silinder((xp, yp, 1.3), .05, 2.6, BESI, v=8)
        PB.prisma([(x - lebar / 2 - .1, 2.6), (x + lebar / 2 + .1, 2.6), (x, 3.5)], 5.7, 8.3, mat('terpal', (.93, .93, .91), .7))
        kotak((x, 5.68, 2.45), (lebar + .2, .04, .45), HIJAU)
        U.teks(judul, (x, 5.64, 2.45), .22, PUTIH_T)
        kotak((x, 7.0, .75), (lebar - .6, .9, .06), KAYU2)
        for xp in (x - lebar / 2 + .5, x + lebar / 2 - .5): kotak((xp, 7.0, .37), (.06, .7, .74), BESI)
        KARDUS = mat('kardus', L('#C99A5B'), .8); BIRU = mat('biru_label', L('#1E6FC2'), .5)
        for i in range(4):
            for j in range(2):
                xx = x - lebar / 2 + .8 + i * .55
                kotak((xx, 7.05, .95 + j * .36), (.5, .38, .34), KARDUS); kotak((xx, 6.85, .95 + j * .36), (.5, .02, .08), BIRU)
        for i in range(2):
            silinder((x + lebar / 2 - 1.0 - i * .45, 7.0, 1.0), .14, .4, mat('galon', L('#7FB8E0'), .1, transmisi=.6), v=16)
        kotak((x + .2, 5.9, 1.2), (1.4, .04, .55), KUNING); U.teks('AIR MINUM GRATIS', (x + .2, 5.86, 1.2), .14, HITAM)
    posko(-15.2, 5.0, 'POSKO RELAWAN HAUL'); posko(24.5, 4.6, 'POSKO JAMAAH')

    # ---------------- BALIHO selamat datang
    xb2 = -9.6; zb = -.2                                                                        # baliho di trotoar depan ruko
    for xp in (xb2 - 2.6, xb2 + 2.6): silinder((xp, 8.05, 3.2), .1, 6.4, BESI, v=10)
    kotak((xb2, 7.95, zb + 5.0), (6.2, .12, 3.4), EMAS); kotak((xb2, 7.88, zb + 5.0), (5.9, .05, 3.1), HIJAU_T)
    for zt, s_, tx, m in ((6.2, .32, 'SELAMAT DATANG', mat('emas_t', L('#F2CB55'), .3, metal=.4)), (5.55, .38, 'JAMAAH HAUL', PUTIH_T),
                          (4.85, .4, 'ABAH GURU SEKUMPUL', PUTIH_T), (4.05, .22, 'MARTAPURA  SERAMBI MEKKAH', mat('emas_t2', L('#F2CB55'), .3, metal=.4))):
        U.teks(tx, (xb2, 7.83, zt + zb), s_, m)
    for xx in (xb2 - 2.65, xb2 + 2.65): bintang8(xx, 7.84, zb + 6.2, .25, EMAS); bintang8(xx, 7.84, zb + 3.8, .25, EMAS)

    # ---------------- UMBUL-UMBUL bambu + bendera segitiga + lampu jalan
    puncak = []
    for k, x in enumerate([-36, -30, -21, -12.4, 8.0, 20.0, 29.5, 36, 43]):
        y = 5.75
        silinder((x, y, 3.0), .06, 6.0, BAMBU, v=8)
        silinder((x + .55, y, 6.45), .045, 1.3, BAMBU, (0, math.radians(55), 0), 8)
        top = (x + 1.05, y, 6.8); puncak.append((x, y, 6.0))
        kain = KAIN[k % 3]
        for j in range(8):                                                                       # kain bergelombang
            zz = 6.55 - j * .5
            kotak((x + .62 + .07 * math.sin(j * 1.3), y, zz), (.55, .04, .52), kain, (0, 0, .15 * math.sin(j * 1.1)))
        kotak((x + .62, y - .02, 6.62), (.6, .03, .08), KUNING)
    for (a, b) in zip(puncak, puncak[1:]):                                                       # tali bendera segitiga
        n = int(abs(b[0] - a[0]) / .55)
        for i in range(n):
            u = (i + .5) / n; x = a[0] + (b[0] - a[0]) * u; z = a[2] - 1.1 * 4 * u * (1 - u)
            PB.prisma([(x - .2, z), (x + .2, z), (x, z - .45)], a[1] - .02, a[1], KAIN[i % 3])
        PB.kabel((a[0], a[1], a[2] + .02), (b[0], b[1], b[2] + .02), mat('tali', (.1, .1, .1), .6), 1.1, 10)
    for x in (-24, -6.3, 31):
        silinder((x, 5.6, 3.5), .07, 7.0, BESI, v=10); kotak((x, 4.95, 7.0), (.12, 1.4, .1), BESI)
        kotak((x, 4.35, 6.92), (.5, .25, .1), mat('lampu', (1, 1, 1), .2, emis=(1, .96, .88), kuat=1.0))

    # ---------------- cahaya
    if sore: PB.matahari(2.0, (math.radians(76), 0, math.radians(-55)), 3).data.color = (1, .65, .4)
    else: PB.matahari(1.0, (math.radians(44), math.radians(-14), math.radians(-35)))
    return sc, rnd

def perbesar(sc):
    """dunia x2 (sama seperti dunia_ayla.plate_samping)."""
    for o in list(sc.objects):
        if o.type in ('LIGHT', 'CAMERA') or o.name.startswith(('ranting', 'tajuk_jauh')): continue
        o.location = (o.location.x * SK, o.location.y * SK, o.location.z * SK)
        o.scale = (o.scale.x * SK, o.scale.y * SK, o.scale.z * SK)
    PL.GEROMBOL[:] = [((c[0] * SK, c[1] * SK, c[2] * SK), r * SK, kz) for c, r, kz in PL.GEROMBOL]

if __name__ == '__main__':
    sc, rnd = bangun('sore' if NAMA.endswith('_sore') else 'siang')
    perbesar(sc)
    # tumbuhan "asli" (setelah diperbesar, dalam satuan dunia x2): daun partikel + rumput helai
    PL.bangun(rnd)
    HELAI = JK.mat_rumput_helai('#2B4A14', '#8FB040')
    for x0, x1 in ((-12.0, -3.4), (5.4, 14.0)):
        JK.tanah_rumput(x0, x1, 17.6, 70.0, .02, mat('tanah_halaman', L('#3A5F20'), .9), HELAI, 70, .5)        # halaman masjid
    JK.tanah_rumput(16.0, 42.0, 17.6, 42.0, .02, mat('tanah_halaman2', L('#3A5F20'), .9), HELAI, 50, .45)  # halaman rumah Banjar
    U.kamera(sc); sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 16
    U.render(sc, os.path.join(OUT, NAMA + '.png'), SAMPEL); print('plate', NAMA)
