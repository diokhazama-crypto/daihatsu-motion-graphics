"""DUNIA 3D video Ayla: satu kota kecil (jalan perumahan, rumah Mama + carport, SPBU, sekolah, toko serba ada, taman)
yang dipotret dari beberapa KAMERA SERONG (bukan samping). Tiap kamera -> plate potret + file kamera JSON untuk menaruh
tokoh 2,5D & Ayla 2,5D tepat di lantai dunia (lihat dunia.py: proyeksi dunia -> layar).
<venv-blender>/bin/python tes3d/dunia_ayla.py <kamera|semua> [sampel]      (PRATINJAU=1 untuk cek cepat)
Sumbu: jalan sejajar X (marka y=0, lebar 7 m), sisi utara y>0 (fasad menghadap -Y), 1 unit = 1 m."""
import sys, os, math, random, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ARG = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
sys.argv = [sys.argv[0], 'tidak_ada']                     # supaya plate3d_bangun tidak merender apa pun saat diimpor
import bpy
import util3d as U
import plate3d_bangun as PB
from util3d import mat, bidang, teks
from mathutils import Vector

import bmesh
_CACHE = {}
def _mesh(kind, v=16):
    key = (kind, v)
    if key in _CACHE: return _CACHE[key]
    me = bpy.data.meshes.new(f'{kind}{v}'); bm = bmesh.new()
    if kind == 'kubus': bmesh.ops.create_cube(bm, size=1.0)
    elif kind == 'silinder': bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=1, radius2=1, depth=1)
    else: bmesh.ops.create_uvsphere(bm, u_segments=v, v_segments=max(v // 2, 4), radius=1)
    bm.to_mesh(me); bm.free(); me.materials.append(None)
    if kind != 'kubus':
        for p_ in me.polygons: p_.use_smooth = True
    _CACHE[key] = me; return me
def _obj(me, loc, sc_, rot, m):
    o = bpy.data.objects.new('o', me); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = sc_; o.rotation_euler = rot
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m; return o
def kotak(loc, size, m, rot=(0, 0, 0)): return _obj(_mesh('kubus'), loc, size, rot, m)
def silinder(loc, r, d, m, rot=(0, 0, 0), v=32): return _obj(_mesh('silinder', v), loc, (r, r, d), rot, m)
def bola(loc, r, m, seg=24, skala=(1, 1, 1)): return _obj(_mesh('bola', seg), loc, (r * skala[0], r * skala[1], r * skala[2]), (0, 0, 0), m)
for _mod in (U, PB): _mod.kotak, _mod.silinder, _mod.bola = kotak, silinder, bola

ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, 'plate3d')
NAMA = ARG[0] if ARG else 'semua'; SAMPEL = int(ARG[1]) if len(ARG) > 1 else 32
RW, RH = int(os.environ.get("RW", 1350)), int(os.environ.get("RH", 2400))                                      # plate potret (1,25x video 1080x1920 -> ruang zoom/geser)
L = PB.L

KAMERA = {   # nama: (posisi, target, lensa mm [sensor tegak 36 mm])
    'jalan':    ((-13.0, -6.2, 1.55), (6.0, 1.8, 1.25), 24),
    'rumah':    ((6.0, -3.6, 1.6), (16.5, 9.5, 1.9), 22),
    'spbu':     ((36.0, -2.8, 1.6), (50.0, 10.0, 2.0), 22),
    'sekolah':  ((-58.5, -3.0, 1.6), (-47.0, 9.5, 2.3), 22),
    'toko':     ((-34.5, -2.6, 1.6), (-24.0, 9.0, 1.9), 22),
    'taman':    ((76.0, -3.0, 1.6), (88.0, 9.0, 1.8), 22),
}

def bangun(waktu='siang'):
    _CACHE.clear(); sc = U.kosongkan()
    PB.sc = sc
    PB.dunia_langit(.07, 38)
    rnd = random.Random(11)
    PUTIH = mat('putih', (.78, .78, .78), .5); ABU = mat('abu', L('#8D9096'), .6); ABU2 = mat('abu2', L('#5F636B'), .6)
    HITAM = mat('hitam', L('#1E2024'), .5); BESI = mat('besi', L('#26282D'), .35, metal=.6)
    KACA = mat('kaca', L('#2F4252'), .06, metal=.3); KACA_T = mat('kaca_terang', L('#9DB8C8'), .05, metal=.2)
    KAYU = mat('kayu', L('#A8763E'), .55); KAYU2 = mat('kayu2', L('#7A5230'), .7)
    ASPAL = mat('aspal', L('#4A4D53'), .92); BETON = mat('beton', L('#A3A6AB'), .8)
    TROT = PB.lantai_keramik(L('#A49C8E'), L('#978F81'), 1.1, .9); PAVING = PB.lantai_keramik(L('#B7AFA2'), L('#A8A093'), 2.2, .85)
    RUMPUT = PB.rumput_garis((.05, .22, .05), (.07, .3, .06), .1)
    DAUN = [mat(f'daun{i}', c, .8) for i, c in enumerate(((.03, .2, .04), (.05, .28, .06), (.09, .35, .08)))]
    GENTENG = mat('genteng', L('#9C4A2C'), .7); GENTENG2 = mat('genteng2', L('#7A3820'), .7)
    MERAH = mat('merah', L('#D8262B'), .4); KUNING = mat('kuning', L('#F5C21B'), .45); HIJAU = mat('hijau', L('#2E9E5B'), .5)
    PUTIH_T = mat('putih_terang', (1, 1, 1), .3, emis=(1, 1, 1), kuat=1.2); LAMPU = mat('lampu', (1, 1, 1), .2, emis=(1, .96, .88), kuat=1.2)
    PASTEL = [mat(f'cat{i}', L(h), .75) for i, h in enumerate(('#EBDDC2', '#DCCFBF', '#C7DAE6', '#EDCDAE', '#D5E0C6', '#E6CEDA', '#CFC6B9'))]

    # ---------------- jalan
    kotak((0, 0, -.1), (400, 7.0, .2), ASPAL)
    for k in range(-80, 80): kotak((k * 3.0, 0, .005), (1.6, .14, .01), PUTIH)
    for sg in (1, -1):
        kotak((0, sg * 3.62, .0), (400, .24, .24), BETON)                         # kanstin
        kotak((0, sg * 4.75, .06), (400, 2.1, .12), TROT)                          # trotoar
        kotak((0, sg * 3.62, .13), (400, .26, .02), mat('kanstin_cat', L('#E9E9E9'), .6))
    kotak((0, 30, -.02), (400, 50, .04), RUMPUT); kotak((0, -30, -.02), (400, 50, .04), RUMPUT)
    # lampu jalan & pohon peneduh di kedua trotoar
    for k in range(-14, 15):
        x = k * 12.0
        for sg in (1, -1):
            xx = x + (6 if sg < 0 else 0)
            silinder((xx, sg * 5.5, 3.5), .07, 7.0, BESI, v=10)
            kotak((xx, sg * 5.5 - sg * .7, 7.0), (.12, 1.5, .1), BESI)
            kotak((xx, sg * 5.5 - sg * 1.35, 6.92), (.5, .25, .1), LAMPU)
            if rnd.random() < .7 and not (sg > 0 and any(abs(xx + 4.5 - xc) < 8 for xc in (16, -23, -50, 51))): PB.pohon_3d(xx + 4.5, sg * 5.3, rnd.uniform(.75, .95), KAYU2, DAUN, rnd)

    # ---------------- rumah-rumah (fasad menghadap jalan)
    def rumah(x, sg, lebar=9.0, dalam=8.0, tingkat=2, cat=None, atap='datar', pagar=True, carport=True):
        y0 = sg * 6.4; yc = y0 + sg * (dalam / 2 + 3.0)                        # halaman depan 3 m
        cat = cat or rnd.choice(PASTEL); aks = rnd.choice([KAYU, ABU2, HITAM])
        kotak((x, sg * (6.4 + 1.5), .03), (lebar, 3.0, .06), PAVING)
        kotak((x, yc, 1.6), (lebar, dalam, 3.2), cat)
        if tingkat == 2: kotak((x + lebar * .12, yc + sg * .6, 4.6), (lebar * .76, dalam - 1.2, 2.8), cat)
        ztop = 3.2 if tingkat == 1 else 6.0; xa = x + (lebar * .12 if tingkat == 2 else 0); la = lebar * .76 if tingkat == 2 else lebar
        if atap == 'datar':
            kotak((xa, yc, ztop + .12), (la + .8, dalam + .4, .24), mat('lis', (.95, .95, .95), .5))
        else:
            PB.genteng_3d(xa - la / 2 - .4, xa + la / 2 + .4, ztop, xa, ztop + 2.0, yc - dalam / 2 - .3, yc + dalam / 2 + .3, GENTENG, GENTENG2) if sg > 0 else None
            if sg < 0: kotak((xa, yc, ztop + .6), (la + .6, dalam + .4, 1.2), GENTENG)
        fy = yc - sg * (dalam / 2 + .02)                                          # bidang fasad
        kotak((x - lebar * .5 + 1.5, fy, 1.05), (1.0, .06, 2.1), aks)              # pintu
        kotak((x + .8, fy, 1.55), (2.4, .06, 1.5), KACA); kotak((x + .8, fy - sg * .04, 1.55), (2.5, .02, .08), BESI)
        kotak((x + .8, fy - sg * .04, .78), (2.6, .12, .06), mat('lis', (.95, .95, .95), .5))
        if tingkat == 2:
            for dx in (-1.6, 1.6): kotak((xa + dx, fy + sg * .6, 4.6), (1.6, .06, 1.4), KACA)
            kotak((xa, fy + sg * .6 - sg * .03, 4.6), (la, .04, .2), aks)
        kotak((x + lebar * .35, fy, 1.6), (lebar * .2, .08, 3.2), aks)            # aksen fasad
        if pagar:
            for xs in (x - lebar / 2, x + lebar / 2): kotak((xs, y0, .7), (.3, .3, 1.4), cat)
            for z in (.35, .65, .95, 1.25): kotak((x, y0, z), (lebar - .3, .04, .1), BESI)
            kotak((x, y0, .08), (lebar, .3, .16), cat)
        if carport:
            for xs in (x - lebar / 2 + .2, x - .6): silinder((xs, y0 + sg * (3.2 if not pagar else .4), 1.3), .06, 2.6, BESI, v=8)
            kotak((x - lebar / 4, y0 + sg * 1.6, 2.65), (lebar / 2 + .4, 3.4, .1), mat('kanopi', L('#D9DEE3'), .3, metal=.2))
        for k in range(2):                                                         # tanaman pot
            silinder((x + lebar / 2 - .8 - k * .9, y0 + sg * .5, .3), .25, .6, mat('pot', L('#4A4A4A'), .5), v=14)
            bola((x + lebar / 2 - .8 - k * .9, y0 + sg * .5, .8), .4, DAUN[k], 12)

    xs_utara = [x for x in range(-110, 120, 11) if not (-64 < x < -36 or -32 < x < -14 or 8 < x < 24 or 38 < x < 66 or 72 < x < 96)]
    for x in xs_utara: rumah(x, 1, lebar=rnd.uniform(8.5, 10), tingkat=rnd.choice([1, 2, 2]), atap=rnd.choice(['datar', 'genteng']))
    for x in range(-115, 120, 11): rumah(x + 4, -1, lebar=rnd.uniform(8.5, 10), tingkat=rnd.choice([1, 2]), atap='datar', pagar=True)

    # ---------------- rumah Mama (x 10..22): modern putih-kayu, carport kanopi kaca, taman kecil
    rumah(16, 1, lebar=12.5, dalam=9, tingkat=2, cat=mat('putih_rumah', L('#E8E1D6'), .6), atap='datar', pagar=False)
    kotak((19.5, 6.4 + 3.0 + .2, 4.6), (3.2, .1, 2.6), KAYU)                     # panel kayu lantai 2
    for k in range(6): bola((21 - k * .5, 6.9, .35), .28, DAUN[k % 3], 10)

    # ---------------- SPBU (x 40..64): apron, kanopi, 2 pulau pompa, papan harga
    kotak((52, 12, .04), (26, 13, .08), BETON)
    kotak((52, 11.5, 5.6), (18, 9, .6), mat('kanopi_spbu', L('#E9ECEF'), .45)); kotak((52, 11.5 - 4.52, 5.6), (18, .06, .6), MERAH); kotak((52, 11.5 + 4.52, 5.6), (18, .06, .6), MERAH)
    kotak((52, 11.5, 5.28), (17.6, 8.6, .04), mat('plafon', (.7, .7, .7), .5, emis=(1, .97, .9), kuat=.25))
    for xp in (46, 58):
        for yp in (9.0, 14.0):
            silinder((xp, yp, 2.65), .3, 5.3, PUTIH, v=16)
    for xp in (47.5, 56.5):
        kotak((xp, 11.5, .15), (5.0, 1.2, .3), mat('pulau', L('#E8B930'), .5))
        for dx in (-1.4, 1.4):
            kotak((xp + dx, 11.5, 1.2), (.9, .6, 1.9), PUTIH); kotak((xp + dx, 11.5, 2.12), (.94, .64, .2), MERAH)
            kotak((xp + dx, 11.5 - .31, 1.5), (.6, .02, .4), HITAM); kotak((xp + dx, 11.5 - .32, 1.52), (.4, .01, .18), mat('angka', (.2, 1, .4), .3, emis=(.2, 1, .4), kuat=2))
            silinder((xp + dx + .5, 11.2, 1.0), .03, .9, HITAM, v=6)
    silinder((43.2, 7.4, 3.5), .2, 7, ABU2, v=10); kotak((43.2, 7.4, 6.6), (2.4, .3, 2.0), MERAH)
    teks('SPBU', (43.2, 7.22, 6.8), .9, PUTIH_T)
    kotak((43.2, 7.4, 4.6), (2.0, .25, 1.6), HITAM)
    for k, (nm, hrg) in enumerate((('BBM 1', '10.000'), ('BBM 2', '12.500'), ('BBM 3', '13.200'))):
        teks(f'{nm}  {hrg}', (43.2, 7.24, 5.12 - k * .5), .26, mat('led', (1, .85, .2), .3, emis=(1, .8, .2), kuat=2.5))
    kotak((60, 17.5, 2), (6, 4, 4), PASTEL[0]); kotak((60, 15.48, 1.6), (4, .05, 1.8), KACA)    # toko kecil SPBU
    kotak((60, 15.45, 3.4), (5.6, .1, .6), MERAH); teks('KIOS', (60, 15.38, 3.4), .38, PUTIH_T)

    # ---------------- sekolah (x -64..-36)
    kotak((-50, 19, 2.0), (26, 8, 4.0), mat('sekolah', L('#F3EEDC'), .7)); kotak((-50, 19, 5.6), (26, 8, 3.2), mat('sekolah', L('#F3EEDC'), .7))
    kotak((-50, 19, 7.3), (27, 9, .3), mat('lis_hijau', L('#3B7D4F'), .6))
    for z in (1.6, 5.4):
        for k in range(8): kotak((-61 + k * 3.1, 14.96, z), (1.8, .06, 1.4), KACA)
    for k in range(9): kotak((-62.4 + k * 3.1, 14.9, 3.6), (.35, .2, 7.2), mat('pilar_s', L('#E4DCC4'), .7))
    kotak((-50, 14.6, 3.85), (26, .6, .2), mat('lis_hijau', L('#3B7D4F'), .6))
    kotak((-50, 11, .03), (26, 7, .06), PAVING)
    for xs in (-63.5, -36.5):
        kotak((xs, 6.6, 1.0), (.5, .5, 2.0), mat('pilar_g', L('#3B7D4F'), .6))
    for z in (.5, 1.0, 1.5): kotak((-50, 6.6, z), (26.5, .05, .08), BESI)
    for xs in (-53, -47): kotak((xs, 6.6, 1.6), (.4, .4, 3.2), mat('pilar_g', L('#3B7D4F'), .6))
    kotak((-50, 6.6, 3.4), (7, .3, .9), mat('papan_sk', L('#2F6B43'), .6))
    teks('SD HARAPAN BANGSA', (-50, 6.43, 3.4), .45, PUTIH_T)
    silinder((-40, 10, 4.5), .05, 9, PUTIH, v=8); kotak((-39.3, 10, 8.55), (1.3, .02, .45), MERAH); kotak((-39.3, 10, 8.1), (1.3, .02, .45), PUTIH)

    # ---------------- toko serba ada (x -32..-14)
    # gaya minimarket Indomaret: fasad putih, pita biru-kuning-merah, papan nama, kaca berbingkai biru, poster promo
    BIRU_I = mat('biru_i', L('#0B4EA2'), .45); KUNING_I = mat('kuning_i', L('#FFC915'), .45); MERAH_I = mat('merah_i', L('#E01B22'), .45)
    kotak((-23, 14.5, 2.4), (16, 9, 4.8), mat('toko', L('#F4F4F2'), .6))
    kotak((-23, 9.8, 4.25), (16.2, .34, .7), BIRU_I)
    kotak((-23, 9.8, 3.72), (16.2, .34, .36), KUNING_I)
    kotak((-23, 9.8, 3.36), (16.2, .34, .36), MERAH_I)
    kotak((-23, 9.6, 3.95), (6.4, .08, 1.15), mat('papan_i', L('#FFFFFF'), .4))
    teks('Indomaret', (-23, 9.54, 3.98), .78, BIRU_I)
    kotak((-23, 9.96, 1.55), (14, .06, 2.7), KACA_T)
    for k in range(8): kotak((-30 + k * 2.0, 9.9, 1.55), (.12, .1, 2.7), BIRU_I)
    kotak((-23, 9.9, 2.92), (14.2, .12, .14), BIRU_I); kotak((-23, 9.9, .2), (14.2, .12, .4), BIRU_I)
    kotak((-23, 9.88, 1.3), (1.9, .05, 2.4), mat('pintu_i', L('#BFD6E8'), .2))
    for xs, c in ((-28.6, KUNING_I), (-26.6, MERAH_I), (-19.4, KUNING_I), (-17.4, MERAH_I)):
        kotak((xs, 9.9, 1.9), (1.3, .04, 1.0), c)
    teks('PROMO', (-28.6, 9.86, 1.95), .3, MERAH_I); teks('HEMAT', (-19.4, 9.86, 1.95), .3, MERAH_I)
    kotak((-31.6, 9.0, 1.1), (.9, .8, 2.2), BIRU_I); kotak((-31.6, 8.58, 1.4), (.6, .04, .5), mat('layar_atm', L('#9FD0F0'), .2, emis=L('#9FD0F0'), kuat=.4))
    teks('ATM', (-31.6, 8.56, 1.9), .22, PUTIH_T)
    kotak((-23, 8.0, .03), (16, 3.8, .06), PAVING)
    for k in range(4):                                                             # rak di balik kaca
        kotak((-28 + k * 3.2, 11.0, .9), (2.4, .5, 1.8), mat(f'rak{k}', L(rnd.choice(['#E5473B', '#2E86DE', '#F2C230', '#2EAD6B'])), .5))

    # ---------------- taman kota (x 74..96): rumput, jalan setapak, bangku, ayunan, pohon
    kotak((85, 13, .03), (22, 13, .06), RUMPUT); kotak((85, 9.5, .05), (22, 1.6, .08), PAVING); kotak((85, 13, .05), (1.6, 13, .08), PAVING)
    for xb in (79, 91):
        kotak((xb, 10.8, .45), (2.0, .5, .08), KAYU); kotak((xb, 11.02, .75), (2.0, .06, .5), KAYU)
        for dx in (-.85, .85): kotak((xb + dx, 10.8, .22), (.08, .45, .44), BESI)
    for k in range(7): PB.pohon_3d(76 + k * 3.3 + rnd.uniform(-.6, .6), 16 + rnd.uniform(0, 3), rnd.uniform(.9, 1.2), KAYU2, DAUN, rnd)
    for xs in (86, 89): silinder((xs, 14, 1.3), .06, 2.6, mat('ayunan', L('#E84A3B'), .4), v=8)
    kotak((87.5, 14, 2.6), (3.2, .12, .12), mat('ayunan', L('#E84A3B'), .4))
    for k in range(30): bola((74.5 + rnd.uniform(0, 21), 7.2 + rnd.uniform(0, .4), .25), rnd.uniform(.2, .35), DAUN[k % 3], 8)

    # ---------------- latar jauh: deret rumah + bukit pepohonan
    for k in range(-30, 30):
        x = k * 7 + rnd.uniform(-2, 2); y = 34 + rnd.uniform(0, 10); h = rnd.uniform(4, 8)
        kotak((x, y, h / 2), (6, 6, h), rnd.choice(PASTEL)); kotak((x, y, h + .5), (6.4, 6.4, 1.0), GENTENG)
    for k in range(-40, 40): PB.pohon_3d(k * 5 + rnd.uniform(-2, 2), 50 + rnd.uniform(0, 15), rnd.uniform(1.2, 1.8), KAYU2, DAUN, rnd)
    # kabel listrik sepanjang jalan
    TIANG = mat('tiang', L('#9AA1A9'), .6); KB = mat('kabel', (.03, .03, .03), .5)
    tiang = [PB.tiang_listrik_3d(x, -5.9, TIANG) for x in range(-110, 121, 30)]
    for a, b in zip(tiang, tiang[1:]):
        for p, q in zip(a, b): PB.kabel(p, q, KB, 1.0, 8)
    # cahaya
    if waktu == 'sore': PB.matahari(2.0, (math.radians(76), 0, math.radians(-55)), 3).data.color = (1, .65, .4)
    else: PB.matahari(1.0, (math.radians(44), math.radians(-14), math.radians(-35)))
    return sc

# shot kamera BERGERAK: daftar kunci (detik, posisi, target, lensa); di antaranya dihaluskan (ease in-out)
GERAK = {
    'demo_orbit': [(0.0, (6.5, -4.6, 1.35), (13.0, 2.6, .9), 26), (3.0, (19.5, -3.6, 2.3), (13.0, 2.6, .9), 26)],
}

def _kunci(kunci, t):
    for (t0, p0, g0, l0), (t1, p1, g1, l1) in zip(kunci, kunci[1:]):
        if t <= t1 or (t1, p1) == kunci[-1][:2]:
            u = min(max((t - t0) / (t1 - t0), 0), 1); u = u * u * (3 - 2 * u)
            lerp = lambda a, b: tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
            return lerp(p0, p1), lerp(g0, g1), l0 + (l1 - l0) * u
    return kunci[-1][1:]

def render_gerak(sc, nama, fps=30):
    kunci = GERAK[nama]; dur = kunci[-1][0]; n = int(round(dur * fps)) + 1
    d = os.path.join(OUT, 'gerak', nama); os.makedirs(d, exist_ok=True); info = []
    for i in range(n):
        f = os.path.join(d, f'{i:04d}.png')
        pos, tgt, lens = _kunci(kunci, i / fps)
        KAMERA['_g'] = (pos, tgt, lens); kamera(sc, '_g', simpan=False)
        R = sc.camera.matrix_world.to_3x3()
        info.append(dict(pos=list(pos), rot=[list(R.col[k]) for k in range(3)], lens=lens, sensor_h=36.0, w=RW, h=RH))
        if os.path.exists(f) and not os.environ.get('ULANG'): continue
        import time; t0 = time.time(); sc.render.filepath = f; bpy.ops.render.render(write_still=True); print('WAKTU', i, round(time.time() - t0, 1), flush=True)
    with open(os.path.join(d, 'kamera.json'), 'w') as fh: json.dump(dict(fps=fps, frame=info), fh)

def mode_cepat(sc, ambien=.32):
    """render CEPAT untuk kamera bergerak: hanya cahaya matahari tajam (tanpa noise) + ambien rata di material,
    langit hanya terlihat kamera (tidak menerangi). 4 sampel cukup, tanpa denoise -> ~1-3 dtk/frame."""
    w = sc.world; nt = w.node_tree; bg = nt.nodes['Background']; out = nt.nodes['World Output']
    lp = nt.nodes.new('ShaderNodeLightPath'); hitam = nt.nodes.new('ShaderNodeBackground'); hitam.inputs['Strength'].default_value = 0
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs[0]); nt.links.new(hitam.outputs[0], mix.inputs[1]); nt.links.new(bg.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    for m in bpy.data.materials:
        if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes: continue
        b = m.node_tree.nodes['Principled BSDF']
        if b.inputs['Emission Strength'].default_value > 0 and tuple(b.inputs['Emission Color'].default_value)[:3] != (0, 0, 0) and b.inputs['Emission Strength'].default_value > .5: continue
        src = b.inputs['Base Color']
        if src.is_linked: m.node_tree.links.new(src.links[0].from_socket, b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value = src.default_value
        b.inputs['Emission Strength'].default_value = ambien
    for o in sc.objects:
        if o.type == 'LIGHT' and o.data.type == 'SUN': o.data.angle = 0.0; o.data.energy *= 2.4
    sc.cycles.max_bounces = 1; sc.cycles.diffuse_bounces = 0; sc.cycles.glossy_bounces = 1; sc.cycles.transmission_bounces = 1
    sc.cycles.samples = int(os.environ.get('SAMPEL_CEPAT', 4)); sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False
    sc.cycles.pixel_filter_width = 1.2

def kamera(sc, nama, simpan=True):
    pos, tgt, lens = KAMERA[nama]
    cam = sc.camera
    if cam is None:
        bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
    cam.location = pos; d = Vector(tgt) - Vector(pos); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36.0; cam.data.clip_end = 600
    bpy.context.view_layer.update()
    R = cam.matrix_world.to_3x3()
    if not simpan: return cam
    info = dict(nama=nama, pos=list(cam.location), rot=[list(R.col[i]) for i in range(3)], lens=lens, sensor_h=36.0, w=RW, h=RH)
    with open(os.path.join(OUT, f'ayla_{nama}.json'), 'w') as f: json.dump(info, f)
    return cam

def render(sc, nama):
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPEL; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.view_settings.view_transform = 'Standard'
    pr = bool(os.environ.get('PRATINJAU'))
    sc.render.resolution_percentage = 30 if pr else 100
    if pr: sc.cycles.samples = 8
    sc.render.filepath = os.path.join(OUT, f'ayla_{nama}' + ('_pratinjau' if pr else '') + '.png')
    bpy.ops.render.render(write_still=True)

# plate SAMPING (kalibrasi sama dengan kampung Pak Rahmat: util3d.kamera; tokoh berdiri di bidang kedalaman 0 = Y 1430)
SKALA = 2.0          # dunia diperbesar: tokoh 2,5D s=1 (tinggi +-468 px) = orang 1,62 m; 1 m nyata = 290 px di bidang tokoh
SAMPING = {  # nama: (x pusat dunia nyata = X 1000, y bidang tokoh nyata)
    'ay_rumah': (14.5, 7.4), 'ay_spbu': (49.0, 9.9), 'ay_sekolah': (-50.0, 5.0), 'ay_toko': (-23.5, 7.6),
    'ay_taman': (85.0, 10.0), 'ay_jalan': (-86.0, 1.75), 'ay_jalan_sore': (-86.0, 1.75),
}
def plate_samping(nama, sampel):
    sc = bangun('sore' if nama.endswith('_sore') else 'siang')
    x0, y0 = SAMPING[nama]; k = SKALA
    for o in list(sc.objects):
        if o.type in ('LIGHT', 'CAMERA'): continue
        besar = max(o.dimensions.x, o.dimensions.y) > 60
        pusat = o.matrix_world @ (sum((Vector(b) for b in o.bound_box), Vector()) / 8)
        if pusat.y < y0 - 1.0 and not besar: bpy.data.objects.remove(o, do_unlink=True); continue
        o.location.x = (o.location.x - x0) * k; o.location.y = (o.location.y - y0) * k; o.location.z *= k
        o.scale = (o.scale.x * k, o.scale.y * k, o.scale.z * k)
    U.kamera(sc); U.render(sc, os.path.join(OUT, nama + '.png'), sampel)

if __name__ == '__main__' and NAMA in SAMPING or NAMA == 'samping':
    for n in (list(SAMPING) if NAMA == 'samping' else [NAMA]): plate_samping(n, SAMPEL); print('plate', n)
    sys.exit(0)

if __name__ == '__main__' and NAMA in GERAK:
    sc = bangun('sore' if os.environ.get('SORE') else 'siang')
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPEL; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.view_settings.view_transform = 'Standard'
    sc.render.use_persistent_data = True; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
    sc.cycles.use_adaptive_sampling = True; sc.cycles.denoising_prefilter = 'FAST'; sc.render.threads_mode = 'AUTO'
    mode_cepat(sc)
    render_gerak(sc, NAMA); print('gerak selesai', NAMA); sys.exit(0)

if __name__ == '__main__':
    daftar = list(KAMERA) if NAMA == 'semua' else NAMA.split(',')
    sc = bangun('sore' if os.environ.get('SORE') else 'siang')
    for n in daftar:
        kamera(sc, n); render(sc, n); print('plate', n)
