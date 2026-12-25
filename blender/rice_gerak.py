"""Animasi "Rice Cooker": pose 3D dihitung tiap frame, 30 fps, kamera diam (geseran pelan dibuat saat menyusun).
python rice_gerak.py <folder> <s1,s2,...> [skala] [sampel] [langkah] [frame mulai] [frame selesai] [latar]     frame = detik video x 30
Adegan tenang memakai putaran 3 detik (ULANG): gerakannya periodik, jadi sambungannya tidak terlihat."""
from rice import *; import json, time, mobil_sigra
from gerak_umum import seg, io, out, pegas, lerp, cl, S2, jalur, tambah, kedip, pasang_pose, tangan_di, DASAR, HH, bentuk, hop, berjalan, getar, tampil, lembut
from baru_satu import siapkan, lampu3
from hendra import Hendra
DASAR = dict(DASAR, jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0)); HH = dict(HH, jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0))
FPS, PIN = 30, .6; P3 = 1/3
SHOT = dict(s1=(0, 7.6), s2=(7.6, 20.6), s3=(20.6, 24.7), s4=(24.7, 33.0), s5=(33.0, 36.2), s6=(36.2, 39.2), s7=(39.2, 42.7), s8=(42.7, 50.0), s9=(50.0, 58.95), s10=(58.95, 78.0), s11=(78.0, 84.1), s12=(84.1, 90.1), s13=(90.1, 93.1), s14=(93.1, 100.2), s15=(100.2, 106.3), s16=(106.3, 117.2))
ULANG = dict(s1=[(-.6, 4.0)], s2=[], s4=[], s5=[], s8=[(42.0, 50.6)], s9=[(50.6, 55.3)], s10=[(61.0, 65.6)], s11=[(79.4, 84.5)], s12=[(83.6, 90.6)], s14=[(92.6, 100.6)], s15=[(100.8, 106.8)])
KOTAK = dict(s1=(0, .30, 1, .86), s2=(0, .30, 1, .88), s3=(0, .30, 1, .86), s4=(0, .34, 1, .88), s5=(0, .30, 1, .86), s6=(0, .30, 1, .90), s7=(0, .30, 1, .90), s8=(0, .30, 1, .90), s9=(0, .36, 1, .88), s10=(0, .30, 1, .92), s11=(0, .33, 1, .92), s12=(0, .33, 1, .92), s13=(0, .33, 1, .92), s14=(.10, .36, .95, .90), s15=(0, .33, 1, .92), s16=(0, .30, 1, .92))
def rentang(n): a, b = SHOT[n]; return max(0, round((a-PIN/2)*30)), min(3516, round((b+PIN/2)*30)+1)
def sumber(n, f):
    """frame gambar yang dipakai untuk frame video f"""
    for a, b in ULANG.get(n, ()):
        a0 = max(rentang(n)[0], round(a*30)); b0 = min(rentang(n)[1], round(b*30))
        if a0+90 <= f < b0: return a0+(f-a0) % 90
    return f
def hd(k, t, p=0, g=1):
    """napas dan ayunan, periode tepat 3 detik"""
    tambah(k, pinggul=(.010*g*S2(t, P3, p), 0, .006*S2(t, 2*P3, p)-.004), condong=(.9*g*S2(t, P3, p+1), 1.0*g*S2(t, P3, p), 0), kepala_rot=(1.3*g*S2(t, 2*P3, p+2), 1.4*g*S2(t, P3, p+.6), 2.2*g*S2(t, P3, p+3)), ki=(0, .008*g*S2(t, 2*P3, p+.5), .010*g*S2(t, 2*P3, p)), ka=(0, .008*g*S2(t, 2*P3, p+2), .010*g*S2(t, 2*P3, p+1.4)))
def kd(t, p=0): return kedip((t+p) % 3, 1.4)
def main(T, k, t, m=None, p=0, g=1, mata=None): hd(k, t, p, g); pasang_pose(T, k, kd(t, p*.7), m)
SN = [('senyum', 1)]; DM = [('diam', 1)]
PEL = dict(ki=(-.15, -.55, .93), ka=(.15, -.56, .82), siku_ki=(-1, -.1, -.5), siku_ka=(1, -.1, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1))
RC = (0, -.345, .70); DS = dict(DASAR, mata='buka', kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0))
TIDUR = dict(DS, **PEL, mata='tidur', kepala_rot=(13, 15, 4), condong=(3, 3, 0), alis=-.4)
def kap(T, s=.92, nyala=3): return cooker(RC, parent=T.badan, s=s, nyala=nyala)
def polos(T):
    """buang kaki (duduk di mobil)"""
    for o in list(T.sementara):
        r = o
        while r.parent and r.parent not in (T.akar, T.badan): r = r.parent
        if r.parent == T.akar: T.sementara.remove(o); bpy.data.objects.remove(o)
def naik(T, G, x, y, s, rot=0): T.G.parent = G; q = s/CS; T.G.scale = (q,)*3; T.G.location = (x, y, .65-.735*q); T.G.rotation_euler = (0, 0, math.radians(rot))
MB = (5.75, -1.6, 0); SD = 1.34

# ---------------------------------------------------------------- malam: di mobil
GERAK = []                                                               # benda bergerak selain tokoh
def set_jok(kabin=60, muka=130):
    d = rumah(); cahaya_malam(); latar_malam(); d['teras'].data.energy = 190; G, E_ = sigra_(MB); D = DioS((0, 0, 0), 0, SD, duduk=True); naik(D, G, -.74, -.14, SD); bpy.context.view_layer.update()
    l = lampu_titik((4.55, -2.7, 2.95), kabin*.45, '#FFC98A', .22); lampu_area((3.6, -7.5, 3.6), 1.3, muka, '#C9D6F6', (4.2, -1.8, 2.3)); kam((4.35, 0, 2.55), 8.1, 3); return d, G, E_, D, l
def s1():
    d, G, E_, D, l = set_jok(); kap(D, nyala=5)
    def pose(t):
        GERAK[:] = [E_] if 4.3 < t < 6.6 else []; u = seg(t, 4.35, 2.2); buka_pintu(E_, 1-io(u)*(1-.0)); k = dict(TIDUR); tambah(k, kepala_rot=(1.5*S2(t, P3), 0, 0)); hd(k, t, 0, .6); pasang_pose(D, k, 1, [('senyum', .7+.3*S2(t, P3, 1)), ('o', .16+.16*S2(t, P3))])
    return pose
def s3():
    d, G, E_, D, l = set_jok(48); B = bantal(D.badan); B.location = (0, -.36, .84)
    def pose(t):
        buka_pintu(E_, 1); g = seg(t, 21.9, .7)
        k = jalur(t, dict(DS, **PEL, kepala_rot=(4, 0, 18), lirik=(2, 0), pinggul=(0, .03, .09)), (20.7, .5, dict(pinggul=(0, 0, 0)), 'pegas'), (21.2, .6, dict(kepala_rot=(0, 0, 0), lirik=(0, 0)), 'io'), (21.9, .6, dict(kepala_rot=(7, 0, 0), condong=(8, 0, 0), alis=-.9, naik=1, ki=(-.12, -.56, .98), ka=(.12, -.57, .90)), 'io'), (23.3, .5, dict(kepala_rot=(4, 6, -14), lirik=(-3, 1)), 'io'))
        z = .010*g; tambah(k, pinggul=(z*S2(t, 6), 0, 0), kepala_rot=(0, 1.6*g*S2(t, 7), 0)); hd(k, t, 0, .6); m = 'senyum' if t < 22 else 'gelombang'; pasang_pose(D, dict(k, mulut=m), kedip(t, 21.3, 22.8, 24.1), SN if t < 22 else None)
    return pose
def bantal(p=None):
    g = empty((0, 0, 0), parent=p); ball(.25, (0, 0, 0), kain('#EDE7DA', .85), g, 5, (1.25, .42, .85)); [selang([Vector((.30*Co(a)*1.02, -.02, .205*S(a))) for a in (2*pi*i/40 for i in range(41))], [.012]*41, mat('#6F8FC4', .8), g, 3)]; return g
def s5():
    d, G, E_, D, l = set_jok(); kap(D, nyala=5)
    def pose(t):
        buka_pintu(E_, 1); k = jalur(t, dict(DS, **PEL, kepala_rot=(5, 0, 0), naik=1, kelopak=.9), (32.95, .5, dict(ki=(-.13, -.56, .98), ka=(.13, -.57, .86), kepala_rot=(12, -8, 0)), 'pegas'), (33.8, .7, dict(kelopak=.12, naik=0), 'io'), (34.0, .9, dict(kepala_rot=(13, 15, 4), condong=(3, 3, 0), ki=(-.15, -.55, .93), ka=(.15, -.56, .82), alis=-.4), 'io'))
        t >= 34.5 and k.update(mata='tidur', kelopak=1); g = seg(t, 34.6, .6); tambah(k, kepala_rot=(1.5*g*S2(t, P3), 0, 0)); hd(k, t, 0, .6); pasang_pose(D, k, 1, [('senyum', 1), ('o', g*(.16+.16*S2(t, P3)))])
    return pose

# ---------------------------------------------------------------- malam: teras
def s2():
    d = rumah(); cahaya_malam(); latar_malam(); G, E_ = sigra_(MB); D = DioS((0, 0, 0), 0, K); B = bantal(); B.scale = (K,)*3; GERAK.append(B); kam((.62, 0, 3.0), 10.6, 3); lampu_area((-.6, -8, 3.4), 1.5, 430, '#D3DCF4', (-.2, .3, 2.0)); lampu_titik((5.0, -1.9, 2.95), 26, '#FFC98A', .2)
    DP = (-.10, .50); TG = 11.40; GB = 12.35
    def pose(t):
        bk = .30*out(seg(t, 10.55, .55))-.02*S(pi*seg(t, 11.1, .4)); bk = bk if t < GB else bk*(1-seg(t, GB, .13)**2); d['pintu'].rotation_euler[2] = math.radians(84*bk); d['dalam'].data.energy = 260 if t < 12.95 else 0; d['teras'].data.energy = 190*(1 if t < 12.95 else .82)
        d['jendela'].data.materials[0] = mat('#E9B566', .8, emit=.8) if t < 12.95 else mat('#1A2338', .9)
        k = jalur(t, dict(DS, kepala_rot=(-4, 0, -14), naik=1, alis=-.4), (8.6, .4, dict(ka=(.26, -.44, 1.18), siku_ka=(1, .2, -.4)), 'io'), (9.75, .35, dict(ka=(.27, -.12, .68), siku_ka=(1, .25, .1)), 'io'), (10.6, .4, dict(kepala_rot=(-6, 0, -8), naik=3, condong=(5, 0, 0)), 'pegas'), (TG-.02, .30, dict(condong=(-13, 0, 0), kepala_rot=(-16, 0, 0), ki=(-.40, -.30, 1.05), ka=(.40, -.30, 1.05)), 'pegas'), (TG+.30, .45, dict(PEL, condong=(2, 0, 0), kepala_rot=(4, 0, -10)), 'pegas'),
                  (GB, .30, dict(condong=(-5, 0, 0), kepala_rot=(-6, 0, -8)), 'pegas'), (13.05, .6, dict(kepala_rot=(5, 0, 0), condong=(2, 0, 0), alis=-.6, naik=0), 'io'), (14.5, .5, dict(kepala_rot=(0, 0, 40), lirik=(4, 0)), 'io'), (15.6, .4, dict(naik=5, alis=.2, kepala_rot=(-6, 4, 40)), 'pegas'), (16.9, .5, dict(kepala_rot=(2, -3, 4), lirik=(0, 0), naik=1), 'io'), (18.2, .5, dict(kepala_rot=(4, 3, 22), lirik=(4, 0), alis=-.5), 'io'))
        kt = seg(t, 8.95, .1)*(1-seg(t, 9.7, .1)); tambah(k, ka=(0, -.05*kt*max(0, S2(t, 3.0)), 0)); hop(k, t, GB+.02, .24, .07)
        if t < 18.95: D.G.location = (*DP, .22); D.G.rotation_euler[2] = math.radians(lerp(lerp(-112, -4, io(seg(t, 12.85, .75))), 26, io(seg(t, 14.5, .6)))) 
        else:
            jalan(D, k, t, (DP, (1.45, -3.9)), 19.05, 1.9, 20, 20, tas='dua'); q = seg(t, 18.95, .2); D.G.rotation_euler[2] = math.radians(lerp(26, 20, io(q))); D.G.location.z = .22*(1-io(seg(D.G.location.y*-1, .62, .30)))
        hd(k, t, 0, .8); mm = 'senyum' if t < 10.6 else 'o' if t < TG else 'gelombang' if t < 15.6 else 'senyum'; pasang_pose(D, dict(k, mulut=mm), kedip(t, 8.2, 10.2, 13.3, 14.3, 16.4, 17.6, 19.4))
        bpy.context.view_layer.update(); M = D.badan.matrix_world; pg = M @ Vector((0, -.38, .86)); mk = D.kpl.matrix_world @ Vector((0, -.50, -.02)); as_ = Vector((PX+.25, 2.7, 2.0)); u = seg(t, TG-.38, .38); v = io(seg(t, TG+.02, .34)); q = as_.lerp(mk, u)+Vector((0, 0, .55*S(pi*u))) if u < 1 else mk.lerp(pg, v); tampil(B, u > 0); B.location = q; e = D.badan.matrix_world.to_euler(); B.rotation_euler = (e[0]*v+(1-u)*7, (1-u)*4, D.G.rotation_euler[2])
    return pose

# ---------------------------------------------------------------- dapur
def s4():
    dapur(); C = cooker((.15, 1.30, 1.5), 0, 1.5*.92, nyala=5); L = lampu_titik((.15, .95, 3.1), 30, '#FFB65A', .25); D = DioS((0, 0, 0), 0, K); kam((-.05, 0, 2.75), 9.3, 3); lampu_area((-1.5, -8, 3.4), 1.4, 210, '#D6DDF2', (0, 0, 2)); H = kap(D, nyala=5); kb = [None]; GERAK.append(C); P0 = Vector((.40, 1.45, 1.58)); P1 = Vector((1.62, 2.30, 2.2)); AMB = 32.0; CAB = 31.45
    def pose(t):
        k = jalur(t, dict(DS, kepala_rot=(4, 0, 0), alis=-.7, ki=(-.12, -.42, 1.0), ka=(.12, -.43, .90), siku_ki=(-1, .1, -.4), siku_ka=(1, .1, -.4), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), lirik=(2, 0)), (26.9, .5, dict(naik=5, alis=-.2, kepala_rot=(-4, 0, 6)), 'pegas'), (28.3, .8, dict(ki=(-.24, -.50, 1.12), ka=(.24, -.50, 1.12), kepala_rot=(2, 4, 4), condong=(6, 0, 0)), 'io'), (29.6, .6, dict(kepala_rot=(-5, -5, 0), naik=6), 'io'), (30.85, .45, dict(ka=(.50, -.42, 1.10), siku_ka=(1, .1, -.3), bentuk_ka='kepal', kepala_rot=(3, 0, 16), lirik=(4, 0), naik=1), 'io'), (CAB, .25, dict(ka=(.38, .02, 1.05), condong=(-5, 0, 0)), 'pegas'), (31.75, .3, dict(ki=(-.22, -.55, 1.02), ka=(.22, -.55, 1.02), bentuk_ka='buka', kepala_rot=(5, 0, 0), condong=(7, 0, 0), lirik=(0, 0)), 'io'), (AMB+.05, .5, dict(PEL, condong=(0, 0, 0), kepala_rot=(9, 7, 0)), 'pegas'))
        if t < 26.9: jalan(D, k, t, ((-3.6, -.9), (-.62, .22)), 24.5, 2.1, 70, 104, .5, tas='dua')
        else: D.G.location = (-.62, .22, 0); D.G.rotation_euler[2] = math.radians(lerp(104, 22, io(seg(t, AMB+.05, .55))))
        g = seg(t, 24.8, .3)*(1-seg(t, 28.2, .5)); tambah(k, kepala_rot=(0, 1.2*g*S2(t, 7), 0)); hd(k, t, 0, .8); pasang_pose(D, dict(k, mulut='gelombang' if t < 26.9 else 'senyum', mata='senang' if t > 32.45 else 'lebar' if 26.9 < t < 30.8 else 'buka'), kedip(t, 26.5, 28.2, 30.7), None if t < 26.9 else SN)
        L.data.energy = 12+48*io(seg(t, 26.7, .7))+34*io(seg(t, 29.4, .5)); am = t >= AMB; tampil(C, not am); tampil(H, am); C.location.z = 1.5
        if kb[0]:
            for o in (kb[0], *kb[0].children_recursive): d_ = o.data; bpy.data.objects.remove(o)
        kb[0] = grp = empty((0, 0, 0)); GERAK[1:] = [grp]; u = seg(t, CAB, .32); e = P1.lerp(Vector((.95, .9, 1.52)), io(u))+Vector((0, -.2*S(pi*u), .35*S(pi*u)))
        if t < AMB: colokan((P0, P0.lerp(e, .3)+Vector((0, -.05, -.05-.08*(1-u))), P0.lerp(e, .7)+Vector((0, -.05, -.10*(1-u))), e-(Vector((0, .12, 0)) if u < .02 else Vector((.05, -.02, .02))), e), grp, .013)
    return pose

# ---------------------------------------------------------------- subuh: sopir
def set_subuh():
    rumah(); latar_malam(); cahaya_malam(1.25); dunia_('#5B6C96', .55); lampu_area((9, 6, 5), 4, 420, '#FFB489', (5, -1, 2)); lampu_area((3, -9, 4), 2, 240, '#DCE4F6', (4.6, -1.5, 2)); G, E_ = sigra_(MB); D = DioS((0, 0, 0), 0, SD, duduk=True); naik(D, G, -.72, -.17, SD); C = kap(D, nyala=5); l = lampu_titik((0, 0, 0), 30, '#FFC98A', .2); l.parent = G; l.location = (-.57, -.54, 1.40); kam((4.75, 0, 2.55), 9.0, 3); return G, D
def jalan(T, k, t, titik, a, d, arah0, arah1, putar=.38, tas=False):
    """berjalan(), tetapi mulai dari berdiri dengan halus"""
    if t < a: T.G.location = (*titik[0], 0); T.G.rotation_euler[2] = math.radians(arah0); return
    kb = dict(k); berjalan(T, k, t, titik, a, d, arah0, arah1, putar, tas); u = io(seg(t, a, .22))
    for n in ('kaki_ki', 'kaki_ka', 'arah_ki', 'arah_ka', 'pinggul', 'condong', 'kepala_rot', 'ki', 'ka'): k[n] = tuple(lerp(x, y, u) for x, y in zip(kb[n], k[n]))
def tidur(D, t, gy=1, **e): k = dict(TIDUR, kepala_rot=(10, 13, 3)); k.update(e); hd(k, t, 0, .6); tambah(k, kepala_rot=(1.5*S2(t, P3), 0, 0)); pasang_pose(D, k, 1, [('senyum', .7+.3*S2(t, P3, 1)), ('o', .16+.16*S2(t, P3))])
def s6():
    G, D = set_subuh(); Q = Sopir((0, 0, 0), 60, K); kn = grup_kunci(Q.badan)
    def pose(t):
        tidur(D, t); k = jalur(t, dict(DASAR, mata='buka', kelopak=.55, naik=1, ka=(.34, -.34, 1.02), siku_ka=(1, .2, -.5), jempol_ka=(0, 0, 1)), (38.45, .4, dict(ka=(.42, -.46, 1.16), kepala_rot=(4, 0, 6)), 'io')); jalan(Q, k, t, ((1.2, -4.0), (6.05, -4.0)), 36.0, 2.5, 82, 140, .45, tas='dua'); j = 1-seg(t, 38.2, .3); tambah(k, ki=(0, -.0, 0)); k['ki'] = (-.30, -.20*S2(t, 1.1)*j, .70); g = S(pi*seg(t, 37.3, .9)); tambah(k, kepala_rot=(-14*g, 0, 0)); hd(k, t, 1, .5)
        kn.location = Vector(k['ka'])+Vector((.02, -.07, -.05)); kn.rotation_euler[1] = .5*S2(t, 2); q = [('o', 1)] if 37.35 < t < 38.15 else SN; pasang_pose(Q, dict(k, kelopak=lerp(.55, .14, g)), kedip(t, 36.7), q)
    return pose
def grup_kunci(p):
    g = empty((0, 0, 0), parent=p); m = mat('#D8DDE4', .2, .9); o = selang([Vector((.03*Co(a), 0, .03*S(a))) for a in (2*pi*i/20 for i in range(20))], [.005]*20, m, g, 3); o.data.splines[0].use_cyclic_u = True; box((.045, .022, .085), (0, 0, -.12), mat('#17191E', .4), g, .008); return g
def s7():
    G, D = set_subuh(); Q = Sopir((0, 0, 0), 0, 1.30); naik(Q, G, .22, -.38, 1.30, 58); x0 = MB[0]
    def pose(t):
        u = max(0, t-40.5); x = .5*2.6*u*u; G.location.x = x0+x; r = seg(t, 39.6, .15)*(1-.5*seg(t, 40.4, .4)); G.location.z = .008*r*S2(t, 11); G.rotation_euler[1] = math.radians(-.9*io(seg(t, 40.4, .35))*(1-.6*seg(t, 41.4, .6))); mobil_sigra.drive(G, x)
        tidur(D, t, kepala_rot=(10, 13-9*io(seg(t, 40.45, .4)), 3)); k = jalur(t, dict(DASAR, mata='buka', ki=(-.22, -.50, .98), ka=(.22, -.50, .98), kepala_rot=(0, 0, 10)), (39.9, .4, dict(kepala_rot=(4, 0, 0)), 'io')); hd(k, t, 1, .6); pasang_pose(Q, k, kedip(t, 39.8, 41.2), SN); polos(Q)
    return pose
def s8():
    """hanya mobil dan jalan; pemandangan digeser saat menyusun"""
    d = None; cahaya_siang(4.7); bpy.context.scene.render.film_transparent = True; G, E_ = sigra_(MB); D = DioS((0, 0, 0), 0, SD, duduk=True); naik(D, G, -.72, -.17, SD); kap(D, nyala=5); Q = Sopir((0, 0, 0), 0, 1.30); naik(Q, G, .22, -.38, 1.30, 58); l = lampu_titik((0, 0, 0), 26, '#FFE2BC', .2); l.parent = G; l.location = (-.57, -.54, 1.40); box((60, 7.2, .1), (4, -1.6, -.1), mat('#5B6068', .85), None, 0); kam((4.75, 0, 2.55), 9.0, 3)
    def pose(t):
        G.location.z = .012*S2(t, 5*P3)+.006*S2(t, 11*P3); G.rotation_euler[1] = math.radians(.35*S2(t, 4*P3, 1)); mobil_sigra.drive(G, (t-42)*2*pi*.345*CS*7/3)
        tidur(D, t); tambah_ = .5*S2(t, 5*P3); k = dict(DASAR, mata='buka', ki=(-.22, -.50, .98), ka=(.22, -.50, .98), kepala_rot=(4+tambah_, 3*S2(t, 2*P3), 0)); hd(k, t, 1, .6); pasang_pose(Q, k, kd(t), SN); polos(Q)
    return pose

# ---------------------------------------------------------------- rumah pembeli
def s9():
    B = rumah_pembeli(); A = Kakek((0, .75, 0), 0, K); I = Emak('bergo', (-1.42, .35, 0), 14, K); J = Juragan((1.42, .35, 0), -14, K); N = Anak((-1.05, -1.35, 0), 12, K); kam((0, 0, 2.9), 9.6, 3); ps = empty((0, 0, 0), parent=A.badan); box((.055, .012, .34), (0, 0, .06), mat('#DDE3EA', .15, .9), ps, .004); cyl(.022, .16, (0, 0, -.10), mat('#5A3522', .5), ps, .005, n=16); BS = [b.location.copy() for b in B]; GERAK.extend(B)
    def pose(t):
        for i, (b, p) in enumerate(zip(B, BS)): b.location = p+Vector((.04*S2(t, P3, i), 0, .05*S2(t, P3, i*1.7))); b.rotation_euler[1] = .06*S2(t, P3, i)
        lh = io(seg(t, 57.7, .5)); k = jalur(t, dict(DASAR, mata='buka', ka=(.40, -.40, 1.02), siku_ka=(1, .1, -.3), ki=(-.24, -.42, .92), siku_ki=(-1, .1, -.3), jempol_ka=(-1, 0, .2), kepala_rot=(4, 0, 0)), (55.4, .5, dict(ka=(.34, -.30, 1.62), siku_ka=(1, .2, 0), kepala_rot=(-6, 4, 0), naik=4), 'pegas'), (56.6, .6, dict(ka=(.42, -.42, 1.10), kepala_rot=(8, 0, 0), naik=0), 'io'), (57.7, .4, dict(kepala_rot=(-3, 0, 26), lirik=(3, 0), naik=5, ka=(.44, -.38, 1.12)), 'pegas')); g = seg(t, 55.9, .2)*(1-seg(t, 56.5, .2)); tambah(k, ka=(.05*g*S2(t, 2.3), 0, 0)); hd(k, t, 0); pasang_pose(A, k, kd(t), SN if t < 55.5 else [('tawa', 1)] if t < 57.7 else [('o', 1)]); ps.location = Vector(k['ka'])+Vector((0, -.07, .10)); ps.rotation_euler = (.25, -.15, .3)
        tp = S2(t, 2)
        k = dict(DASAR, mata='buka', ki=(-.075+.03*tp, -.40, 1.02), ka=(.075-.03*tp, -.40, 1.02), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), kepala_rot=(0, 0, 10-0+18*lh)); hd(k, t, 1.4); I.pose(**{**k, 'mulut': 'senyum', 'mata': 'buka' if kd(t, 1) > .5 else 'rapat'})
        k = dict(DASAR, mata='buka', kepala_rot=(0, 0, -12+34*lh), lirik=(-2+4*lh, 0)); hd(k, t, 2.6); pasang_pose(J, k, kd(t, 2), SN)
        lp = abs(S2(t, 1)); k = dict(DASAR, mata='buka', ki=(-.46, -.10, 1.30+.05*lp), ka=(.46, -.10, 1.30+.05*lp), siku_ki=(-1, .2, .2), siku_ka=(1, .2, .2), bentuk_ki='buka', bentuk_ka='buka', kepala_rot=(-4, 0, -14+44*lh), angkat=.07*lp); hd(k, t, .7); pasang_pose(N, k, kd(t, .6), [('tawa', 1)])
    return pose
def s10():
    """pintu dibuka; lama hening; kakek bertepuk tangan"""
    B = rumah_pembeli(meja=False); G, E_ = sigra_((0, -.2, 0)); D = DioS((0, 0, 0), 0, SD, duduk=True); naik(D, G, -.74, -.14, SD); kap(D, nyala=5); D.beri_nasi(); A = Kakek((1.02, -2.9, 0), -46, K); lampu_area((-1.6, -8, 3.6), 1.6, 180, '#FFF1DC', (-1.5, -.8, 2.3)); lampu_titik((-1.2, -1.3, 2.95), 22, '#FFF0D8', .2); kam((-.42, 0, 2.6), 8.7, 3)
    BANGUN = 65.7; TP = 69.45
    def pose(t):
        GERAK[:] = [E_] if 59.2 < t < 60.55 else []; buka_pintu(E_, io(seg(t, 59.25, 1.25)))
        k = jalur(t, dict(TIDUR), (BANGUN, .5, dict(kepala_rot=(4, 4, 6), condong=(0, 0, 0), alis=-.2), 'io'), (66.7, .3, dict(kepala_rot=(-5, 0, 22), lirik=(3, 0), naik=6, alis=-.8), 'pegas'), (70.0, .5, dict(naik=3, kepala_rot=(0, 3, 22)), 'io'), (73.0, .5, dict(lirik=(0, 0), kepala_rot=(2, 0, 0)), 'io'), (74.4, .5, dict(lirik=(3, 0), kepala_rot=(0, 0, 20)), 'io'), (76.0, .5, dict(kepala_rot=(12, -6, -10), lirik=(-2, -2), alis=-1, naik=1, condong=(5, 0, 0), keringat=2), 'io'))
        if t < BANGUN+.12: k['mata'] = 'tidur'; q = 1; k['kelopak'] = 1
        else: k['mata'] = 'lebar' if t > 66.7 else 'buka'; q = .12+.88*min(seg(t, BANGUN+.12, .3), 1)*(1 if t > 66.75 else .6)*kedip(t, 66.9, 68.2, 68.55, 70.3, 72.4, 74.0, 76.2, 77.3)
        nap = seg(t, BANGUN, .3); hen = seg(t, 66.8, .3)*(1-seg(t, 69.3, .3)); tambah(k, kepala_rot=(1.5*(1-nap)*S2(t, P3), 0, 0)); hd(k, t, 0, .6*(1-.75*hen))
        pasang_pose(D, dict(k, mulut='gelombang'), q, [('senyum', .7+.3*S2(t, P3, 1)), ('o', .16+.16*S2(t, P3))] if t < BANGUN else [('diam', 1)] if t < 66.75 else [('kaget', 1)] if t < 67.6 else None if t > 76.1 else [('diam', 1)] if t < 70 else SN)
        tk = seg(t, TP, .15)*(1-seg(t, 71.4, .15)); p = (1+S2(t-TP, 3.0, pi/2))/2; k = jalur(t, dict(DASAR, mata='buka', kepala_rot=(4, 0, 6), lirik=(-2, 0)), (60.6, .3, dict(mata='lebar', kepala_rot=(-6, 0, 2), naik=6, condong=(-6, 0, 0)), 'pegas'), (TP-.25, .3, dict(ki=(-.10, -.44, 1.05), ka=(.10, -.44, 1.05), siku_ki=(-1, .1, -.6), siku_ka=(1, .1, -.6), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), condong=(0, 0, 0), kepala_rot=(4, 0, 0), naik=2), 'io'), (71.45, .5, dict(ki=(-.44, -.34, 1.20), siku_ki=(-1, .1, -.8), jempol_ki=(1, 0, .4), ka=(.33, -.16, .80), siku_ka=(1, .25, 0), kepala_rot=(0, 0, 40)), 'pegas'), (73.2, .5, dict(ki=(-.40, -.44, 1.05), kepala_rot=(2, 0, -2), jempol_ki=(0, 0, 1)), 'io'), (74.6, .4, dict(ki=(-.34, -.36, 1.40), siku_ki=(-1, .1, -1), kepala_rot=(-4, 5, 0), naik=4), 'pegas'))
        k['bentuk_ki'] = 'buka' if TP-.2 < t < 74.7 else 'jempol' if t >= 74.7 else 'kepal'; k['bentuk_ka'] = 'buka' if TP-.2 < t < 71.6 else 'kepal'; tambah(k, ki=(-.10*tk*p, 0, 0), ka=(.10*tk*p, 0, 0)); hd(k, t, 1, 1-.8*hen); w = seg(t, 71.6, .1)*(1-seg(t, 75.7, .15)); ng = (.5+.5*S2(t, 3.4))*(.6+.4*S2(t, 1.3, 1))*w; tambah(k, kepala_rot=(3*ng, 0, 0)); pasang_pose(A, k, kd(t, .5), [('senyum', 1-seg(t, 60.6, .15)), ('kaget', seg(t, 60.6, .15)*(1-seg(t, 68.9, .4))), ('senyum', seg(t, 68.9, .4)*(1-ng)+.01), ('a', ng)])
    return pose
def kunci_besar(p):
    g = empty((0, 0, 0), parent=p); m = mat('gold', .25, .9); o = selang([Vector((.13*Co(a), 0, .13*S(a)+.32)) for a in (2*pi*i/36 for i in range(36))], [.032]*36, m, g, 6); o.data.splines[0].use_cyclic_u = True; cyl(.030, .42, (0, 0, -.20), m, g, .005, n=20); [box((.12, .035, .05), (.07, 0, z), m, g, .008) for z in (-.17, -.07)]; return g
def s11():
    B = rumah_pembeli(meja=False); sigra_((1.5, 1.7, 0)); D = DioS((0, -1.7, 0), 0, K); kap(D, nyala=5); D.beri_nasi(); A = Kakek((-1.25, -1.6, 0), 14, K); I = Emak('bergo', (1.28, -1.6, 0), -14, K); kam((0, 0, 2.75), 9.2, 3); ky = kunci_besar(A.badan)
    def pose(t):
        k = jalur(t, dict(DS, **PEL, kepala_rot=(8, 0, -12), alis=-1, naik=1, lirik=(-2, -1), keringat=2), (78.7, .5, dict(kepala_rot=(0, 3, 0), lirik=(0, 0), alis=-.4, naik=3), 'pegas')); hd(k, t, 0, .8); pasang_pose(D, k, kd(t), [('i', .8), ('senyum', .5)])
        k = jalur(t, dict(DASAR, mata='buka', ka=(.33, -.36, 1.06), siku_ka=(1, .1, -.5), jempol_ka=(0, 0, 1), kepala_rot=(0, 0, 16)), (78.9, .5, dict(kepala_rot=(0, 4, -4), ki=(-.38, -.32, 1.36), siku_ki=(-1, .1, -1)), 'pegas')); t > 78.9 and k.update(bentuk_ki='jempol'); hd(k, t, 1); pasang_pose(A, k, kd(t, .8), [('tawa', 1)]); ky.location = Vector(k['ka'])+Vector((0, -.07, .06)); ky.rotation_euler = (0, .22+.05*S2(t, P3), 0)
        k = dict(DASAR, ka=(.42, -.22, 1.38), siku_ka=(1, .1, -.8), bentuk_ka='damai', jempol_ka=(-1, 0, 0), kepala_rot=(0, -4, 4)); hd(k, t, 2.2); I.pose(**{**k, 'mata': 'senang', 'mulut': 'tawa'})
    return pose

# ---------------------------------------------------------------- showroom, kantor, parkiran
def s12():
    siapkan('showroom'); lampu_area((-4, -6, 5), 2.2, 260, '#FFE2BC', (0, -1, 2)); D = Tokoh('dio', (0, -1.75, 0), 0, K); kap(D, nyala=5); J = Juragan((-1.30, -1.2, 0), 34, K); I = Emak('pashmina', (1.28, -1.2, 0), -34, K); L = Emak('keriting', (.86, 1.0, 0), -14, K); kam((0, 0, 2.75), 9.2, 5)
    def pose(t):
        k = dict(HH, **PEL, kepala_rot=(0, 0, 20*S2(t, P3)), lirik=(3*S2(t, P3, .4), 0), naik=4, alis=-.7); hd(k, t, 0); pasang_pose(D, k, kd(t), [('i', .7), ('senyum', .6)])
        q = S2(t, 4*P3); k = dict(DASAR, mata='lebar', ka=(.16, -.60, 1.02+.03*q), siku_ka=(1, .1, -.5), bentuk_ka='tunjuk', jempol_ka=(0, 0, 1), kepala_rot=(4+2*q, 0, 4), naik=3); hd(k, t, 1); w = .5+.5*S2(t, 7*P3); pasang_pose(J, k, kd(t, .8), [('senyum', 1-w+.02), ('a', w)])
        q = S2(t, 5*P3); k = dict(DASAR, ki=(-.18, -.58, 1.06+.03*q), siku_ki=(-1, .1, -.5), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), kepala_rot=(4+2*q, 0, -4)); hd(k, t, 2.4); I.pose(**{**k, 'mata': 'lebar', 'mulut': 'tawa'})
        lp = abs(S2(t, 3*P3)); k = dict(DASAR, ka=(.42, -.10, 1.62+.05*lp), siku_ka=(1, .2, .2), bentuk_ka='buka', angkat=.06*lp); hd(k, t, 3.3); L.pose(**{**k, 'mata': 'senang', 'mulut': 'tawa'})
    return pose
def s13():
    siapkan('marketing'); lampu3(); H = Hendra((.80, -1, 0), -26, K); D = Tokoh('dio', (-.86, -1.2, 0), 14, K); kap(D, nyala=5); kam((0, 0, 2.75), 9.2, 5)
    def pose(t):
        k = jalur(t, dict(HH, urat=1, alis=.5), (90.25, .45, dict(ki=(-.50, -.16, 1.62), siku_ki=(-1, .1, -.6), condong=(5, 0, 0), kepala_rot=(3, 0, -4)), 'pegas'), (91.5, .45, dict(ki=(-.52, -.46, 1.02), siku_ki=(-1, .1, -.6), condong=(9, 0, 0), kepala_rot=(6, 0, -6)), 'pegas'), (92.6, .5, dict(ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), condong=(3, 0, 0), kepala_rot=(2, 0, 6)), 'io')); k['bentuk_ki'] = 'tunjuk' if 90.3 < t < 92.75 else 'kepal'; k['jempol_ki'] = (0, 0, 1) if t > 91.5 else (0, -1, 0)
        w = (.5+.5*S2(t, 3.6))*(.6+.4*S2(t, 1.3, 1))*seg(t, 90.4, .1)*(1-seg(t, 92.6, .15)); tambah(k, ki=(0, 0, .035*w), kepala_rot=(3*w, 0, 0)); hd(k, t, 0); pasang_pose(H, k, kd(t), [('protes', .6*(1-w)+.1), ('teriak', w)])
        k = jalur(t, dict(HH, **PEL, kepala_rot=(-3, 0, 16), lirik=(3, 1), naik=2, alis=-.9, keringat=2), (90.4, .25, dict(condong=(-7, 0, 0), naik=6), 'pegas'), (92.3, .5, dict(kepala_rot=(5, 0, -8), lirik=(0, 0), condong=(0, 0, 0)), 'io')); hop(k, t, 90.4, .22, .05); hd(k, t, 2); pasang_pose(D, dict(k, mulut='gelombang'), kedip(t, 90.9, 92.4))
    return pose
def s14():
    """20 mobil di malam hari, semua kabin menyala hangat; hanya Dio yang tampak"""
    cahaya_malam(1.0, 0); langit('#0A1430', '#34508A', 60, .55); box((90, 90, .1), (0, 20, -.1), mat('#2B323D', .30, 0, .4), None, 0); ada = set(bpy.data.objects); X, _ = sigra_((0, 0, 0), plat='SALES'); cooker((-.74*CS, -.25*CS, .92*CS), 0, 1.5, nyala=9); box((.9, .05, .5), (-1.55, .45, 2.3), mat('#FFB45C', .6, emit=2.6), None, .02); box((.7, .05, .4), (.45, .5, 2.35), mat('#FFB45C', .6, emit=1.4), None, .02)
    C = bpy.data.collections.new('mobil'); [(C.objects.link(o), bpy.context.scene.collection.objects.unlink(o)) for o in set(bpy.data.objects)-ada]; n = 0
    for r in range(4):
        for c in range(5):
            if r == 0 and c != 2: continue
            if r == 0: continue
            o = bpy.data.objects.new('i', None); o.instance_type = 'COLLECTION'; o.instance_collection = C; bpy.context.scene.collection.objects.link(o); o.location = ((c-2)*4.6+(r % 2)*1.7-1, 5.2*r+1.0, 0); n += 1
    G, E_ = sigra_((1.45, -1.6, 0), plat='SALES 1'); D = DioS((0, 0, 0), 0, SD, duduk=True); naik(D, G, -.74, -.14, SD); kap(D, nyala=5); lampu_titik((.25, -2.7, 2.95), 27, '#FFC98A', .22); lampu_area((-.7, -8.5, 3.9), 1.3, 150, '#C9D6F6', (0, -1.8, 2.3)); buka_pintu(E_, 1); kam((.15, 0, 3.5), 9.4, 13, d=20)
    def pose(t): k = dict(DS, **PEL, kepala_rot=(4, 0, 5*S2(t, P3)), lirik=(0, 0), kelopak=.72, alis=-.7, naik=1); hd(k, t, 0, .7); pasang_pose(D, k, kd(t), DM)
    return pose
def s15():
    """hanya Pak RT yang mencatat; pelapor tidak diperlihatkan"""
    dinding(-6, 6, 7, 2.6, mat('#A8BFA0', .9), []); box((14, 14, .1), (0, -3, -.1), mat('#B9A68A', .6), None, 0); box((12, .05, 1.5), (0, 2.57, 0), mat('#6F8A6B', .8), None, 0); box((12, .08, .07), (0, 2.56, 1.5), mat('white', .6), None, .01)
    box((2.5, .07, .74), (0, 2.55, 4.55), mat('#7A4A2C', .5), None, .02); text('KETUA RT 05', .30, (0, 2.50, 4.92), mat('#FFE7A8', .4), None, depth=.01, bevel=0); cyl(.42, .07, (-1.85, 2.57, 3.75), mat('white', .5), None, .01, (90, 0, 0), 48); [box((.03, .02, l), (-1.85, 2.49, 3.75), mat('#20242C', .5), None, 0, (0, a, 0)) for l, a in ((.22, -40), (.33, 95))]; box((1.1, .05, 1.3), (1.85, 2.56, 3.0), mat('#B98A4F', .8), None, .02); R = random.Random(2); [box((.34, .01, .42), (1.85+x, 2.52, 3.0+z), mat(c, .7), None, 0, (0, R.uniform(-6, 6), 0)) for x, z, c in ((-.27, .12, 'white'), (.24, .18, '#FFF0A8'), (-.2, .72, '#D7ECFF'), (.26, .74, 'white'))]
    box((3.5, 1.25, .10), (0, -.95, 1.50), mat('#8A5A36', .45, 0, .2), None, .02); box((3.3, .06, 1.45), (0, -1.45, .05), mat('#74482A', .5), None, .01); g = empty((-.02, -.82, 1.60), 3); box((1.0, .62, .05), (0, 0, 0), mat('#1F4E8C', .6), g, .01); [box((.47, .58, .035), (x, 0, .045), mat('white', .8), g, .01) for x in (-.245, .245)]; [box((.36, .012, .002), (x, .20-.075*i, .082), mat('#9BB4D4', .8), g, 0) for i in range(6) for x in (-.245, .245)]
    h = empty((0, -1.52, 1.05)); box((1.9, .03, .56), (0, 0, -.28), mat('#FBF7EA', .6), h, .01); text('LAPORAN', .19, (0, -.02, .10), mat('#20242C', .5), h, depth=.004, bevel=0); text('KEHILANGAN', .25, (0, -.02, -.13), mat('#C8202C', .5), h, depth=.004, bevel=0)
    Q = PakRT((.1, .15, 0), 0, K); pn = empty((0, 0, 0), parent=Q.badan); cyl(.010, .20, (0, 0, -.03), mat('#1F4FA0', .3, 0, .5), pn, .002, n=12); cyl(.11, .15, (1.15, -.95, 1.60), mat('white', .3, 0, .6), None, .01, n=36); dunia_('#DDE8F2', .55); lampu_area((-4, -6, 6), 2.6, 420, '#FFE9C8', (0, 0, 2.3)); lampu_area((4, -7, 4), 3, 170, '#CFE0FF', (0, 0, 2.3)); kam((0, 0, 2.95), 8.2, 6)
    def pose(t):
        a = 1-.0*t; g = .5+.5*math.tanh(3*S2(t, P3, .4)); k = dict(DASAR, mata='buka', ka=(.10+.05*S2(t, 2*P3)*g, -.52, 1.07+.012*S2(t, 10*P3)*g), siku_ka=(1, .1, -.3), jempol_ka=(-1, 0, .4), ki=(-.26, -.46, 1.05), siku_ki=(-1, .1, -.3), bentuk_ki='buka', jempol_ki=(1, 0, 0), pinggul=(0, 0, 0), kepala_rot=(4+13*g, 0, -14*(1-g)), lirik=(-3*(1-g), -4*g), naik=5*(1-g), alis=.3); hd(k, t, 0, .6); q = (1-g)*(.5+.5*S2(t, 8*P3)); pasang_pose(Q, k, kd(t, 1), [('diam', 1-q+.02), ('o', q)]); pn.location = Vector(k['ka'])+Vector((-.01, -.055, .03)); pn.rotation_euler = (.5, -.35, 0)
    return pose
def s16():
    """Dio terharu, pulang, membuka tangan ... pintu terbuka dan rice cooker 'dijemput'. Tidak ada orang lain yang tampak."""
    d = rumah(False); cahaya_siang(); langit('#F2A25C', '#FFE3B0', 34, .85); lampu_area((2, -9, 3.6), 1.8, 120, '#FFE9CC', (0, 0, 2)); D = DioS((0, 0, 0), 0, K); H = kap(D, nyala=5); C = cooker((0, 0, 0), 0, K*.92, nyala=5); GERAK.append(C); kam((.35, 0, 2.95), 10.2, 3); T0 = Vector((-.60, -1.75, 0)); AB = 114.55; TUT = 115.15
    def pose(t):
        tr = 109.55; bk = 1.0*io(seg(t, 111.75, .55)); bk *= 1-seg(t, TUT, .16)**2; d['pintu'].rotation_euler[2] = math.radians(84*bk); d['dalam'].data.energy = 330*bk
        k = jalur(t, dict(DS, **PEL, kepala_rot=(-3, 9, 8), alis=-1, naik=4), (107.7, .3, dict(kepala_rot=(0, 0, -6), naik=2), 'io'), (109.35, .3, dict(condong=(24, 0, 0), kepala_rot=(8, 0, -10), pinggul=(0, .03, -.10), ki=(-.25, -.52, .62), ka=(.25, -.52, .62), siku_ki=(-1, .1, -.2), siku_ka=(1, .1, -.2)), 'io'), (109.95, .55, dict(condong=(-4, 0, 0), pinggul=(0, 0, 0), kepala_rot=(-6, 0, 0), ki=(-.62, -.30, 1.22), ka=(.62, -.30, 1.22), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1), naik=3), 'pegas'),
                  (111.8, .4, dict(kepala_rot=(-7, 4, -14), naik=5), 'pegas'), (113.4, .5, dict(kepala_rot=(-3, -5, 4)), 'io'), (AB-.05, .5, dict(ki=(.10, -.44, 1.02), ka=(-.10, -.40, .90), siku_ki=(-1, -.1, -.4), siku_ka=(1, -.1, -.4), kepala_rot=(8, 8, 0), condong=(3, 0, 0)), 'pegas'), (115.5, .35, dict(kepala_rot=(13, 0, 0), lirik=(0, -4), naik=4), 'io'), (116.05, .35, dict(kepala_rot=(2, 0, 0), lirik=(0, 0), naik=0, alis=-.1), 'io'))
        jalan(D, k, t, ((2.15, -2.5), (.35, -1.65)), 107.95, 1.15, -72, -34, .3, tas='dua')
        if t < 108.05: D.G.rotation_euler[2] = math.radians(lerp(-6, -72, io(seg(t, 107.65, .4))))
        if t > 109.9: D.G.rotation_euler[2] = math.radians(lerp(lerp(-34, -20, io(seg(t, 109.95, .5))), 0, io(seg(t, 115.95, .45))))
        g = seg(t, 110.3, .4)*(1-seg(t, AB, .2)); tambah(k, ki=(.012*g*S2(t, 2.6), 0, .015*g*S2(t, 2.6)), ka=(-.012*g*S2(t, 2.6), 0, .015*g*S2(t, 2.6)), pinggul=(0, 0, .008*g*S2(t, 2.6))); hop(k, t, 111.85, .26, .06); hd(k, t, 0); mt = 'buka' if t < 110.1 else 'senang' if t < 115.42 else 'lebar' if t < 116.0 else 'buka'
        pasang_pose(D, dict(k, mata=mt), kedip(t, 106.9, 107.6, 108.8, 115.7, 116.75), [('senyum', 1)] if t < 107.7 else [('tawa', 1)] if t < AB else SN if t < 115.45 else [('kaget', 1)] if t < 116.0 else DM)
        tampil(H, t < tr); tampil(C, t >= tr); u = seg(t, AB, .50)
        bpy.context.view_layer.update(); C.location = H.matrix_world.translation.lerp(T0, io(seg(t, tr, .24))) if t < tr+.3 else T0; j = seg(t, AB-.35, .3); C.rotation_euler = (0, .10*S2(t, 7)*j*(1-u), .1*S2(t, 9)*j)
        if u > 0: e = u*u; C.location = T0.lerp(Vector((PX+.05, 3.3, .5)), e)+Vector((0, 0, .75*S(pi*min(1, u*1.05)))); C.rotation_euler = (-.5*S(pi*u), 0, 0); u >= 1 and tampil(C, False)
    return pose

# ---------------------------------------------------------------- hanya area sekitar benda bergerak yang digambar ulang
def fase(n, t):
    """nama latar kosong untuk saat t; None = gambar seluruh KOTAK (cahaya sedang berubah atau mobil bergerak)"""
    if n == 's2': return 'a' if t < 10.45 else None if t < 13.4 else 'b' if t < 19 else None
    if n == 's4': return None if t < 27.5 else 'b' if t < 29.35 else None if t < 30.0 else 'c'
    if n == 's16': return 'a' if t < 107.6 else None if t < 110.2 else 'b' if t < 111.7 else None if t < 112.4 else 'c' if t < 115.1 else None if t < 115.4 else 'd'
    if n == 's1': return 'a' if t <= 4.3 else 'm' if t < 6.6 else 'b'
    if n == 's10': return 'a' if t <= 59.2 else 'm' if t < 60.55 else 'b'
    return None if n in ('s6', 's7', 's8', 's12') else 'a'
TEPI = dict(s1=(.05, .05, .03, .04), s3=(.05, .05, .03, .04), s5=(.05, .05, .03, .04), s14=(.05, .05, .03, .04))      # kiri, kanan, atas, bawah
TOKOH_ = []; _init = tokoh.Tokoh.__init__
def _catat(s, *a, **k): _init(s, *a, **k); TOKOH_.append(s)
tokoh.Tokoh.__init__ = _catat
def kotak_gerak(n, W, H):
    """kotak piksel (x0, y0, x1, y1 dari atas) di sekitar tiap benda bergerak; yang berdekatan disatukan"""
    bpy.context.view_layer.update(); c = bpy.context.scene.camera; P = c.matrix_world.inverted(); f = c.data.lens/36*H if c.data.sensor_fit != 'HORIZONTAL' else c.data.lens/36*W; B = []; m = TEPI.get(n, (.075, .085, .04, .05))
    for g in [T.G for T in TOKOH_]+GERAK:
        q = []
        for o in [g, *g.children_recursive]:
            if o.type in ('MESH', 'CURVE') and not o.hide_render:
                M = P @ o.matrix_world
                for b in o.bound_box:
                    v = M @ Vector(b)
                    if v.z < -.1: q.append((W/2+f*v.x/-v.z, H/2-f*v.y/-v.z))
        if q: B.append([max(0, min(x for x, _ in q)-m[0]*W), max(0, min(y for _, y in q)-m[2]*H), min(W, max(x for x, _ in q)+m[1]*W), min(H, max(y for _, y in q)+m[3]*H)])
    B = [b for b in B if b[2] > b[0]+4 and b[3] > b[1]+4]; L = lambda b: (b[2]-b[0])*(b[3]-b[1]); ubah = True
    while ubah:
        ubah = False
        for i in range(len(B)):
            for j in range(i+1, len(B)):
                u = [min(B[i][0], B[j][0]), min(B[i][1], B[j][1]), max(B[i][2], B[j][2]), max(B[i][3], B[j][3])]; kena = B[i][0] < B[j][2] and B[j][0] < B[i][2] and B[i][1] < B[j][3] and B[j][1] < B[i][3]
                if kena or L(u) < 1.12*(L(B[i])+L(B[j])): B[i] = u; del B[j]; ubah = True; break
            if ubah: break
    return [(int(b[0]), int(b[1]), min(W, int(b[2])+1), min(H, int(b[3])+1)) for b in B]
def kosongkan(v):
    """latar tanpa benda bergerak, tetapi bayangan dan pantulannya tetap ada supaya sambungan tidak terlihat"""
    for g in [T.G for T in TOKOH_]+GERAK:
        for o in [g, *g.children_recursive]: o.visible_camera = not v
def atur_cycles():
    s = bpy.context.scene; s.render.use_persistent_data = True; c = s.cycles; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = False; c.light_sampling_threshold = .05; c.max_bounces = 4; c.adaptive_threshold = .06; c.denoising_quality = 'BALANCED'; c.seed = 1
def gambar(e, nama, W, H, spp, box):
    r = bpy.context.scene.render; x0, y0, x1, y1 = box; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0/W, x1/W, 1-y1/H, 1-y0/H; p = f'{e}/{nama}_{x0}_{y0}.png'; render(p+f'.tmp{os.getpid()}.png', W, H, spp); os.replace(p+f'.tmp{os.getpid()}.png', p)
if __name__ == '__main__':
    A = sys.argv[1:]; sk = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 7; lk = int(A[4]) if len(A) > 4 else 1; W, Hh = round(1080*sk), round(1920*sk)
    for tugas in A[1].split(','):                                            # adegan, atau adegan:mulai-selesai (frame)
        n, _, rg = tugas.partition(':'); a, b = rentang(n)
        if rg: p, q = map(int, rg.split('-')); a, b = max(a, p), min(b, q)
        e = os.path.abspath(f'{A[0]}/{n}'); os.makedirs(e, exist_ok=True); t0 = time.time(); reset(); GERAK.clear(); TOKOH_.clear(); s = bpy.context.scene; s.render.film_transparent = False; pose = globals()[n](); s = bpy.context.scene; atur_cycles(); s.render.threads_mode = 'FIXED'; s.render.threads = int(os.environ.get('BENANG', 1)); print(n, 'siap', round(time.time()-t0, 1), a, b, flush=True); ada = set()
        for f in range(a, b, lk):
            tanda = f'{e}/{f:04d}.ok'; ls = fase(n, f/30)
            if sumber(n, f) != f or os.path.exists(tanda): continue
            t1 = time.time(); pose(f/30)
            if ls and ls not in ada:
                lt = f'{e}/latar_{ls}.kunci'; ada.add(ls)
                if not os.path.exists(lt): open(lt, 'w').close(); kosongkan(True); s.render.use_border = False; render(f'{e}/latar_{ls}.tmp.png', W, Hh, 24); os.replace(f'{e}/latar_{ls}.tmp.png', f'{e}/latar_{ls}.png'); kosongkan(False)
            x0, y0, x1, y1 = KOTAK[n]; B = kotak_gerak(n, W, Hh) if ls else [(0, 0, W, Hh)] if n in ('s7', 's8') and f == a else [(int(x0*W), int(y0*Hh), int(x1*W), int(y1*Hh))]
            if not ls and n not in ('s8',) and f'p{n}' not in ada and not os.path.exists(f'{e}/penuh.png'): ada.add(f'p{n}'); s.render.use_border = False; render(f'{e}/penuh.tmp.png', W, Hh, 14); os.replace(f'{e}/penuh.tmp.png', f'{e}/penuh.png')
            t2 = time.time(); [gambar(e, f'{f:04d}', W, Hh, spp, q) for q in B]; open(tanda, 'w').close(); print(n, f, round(t2-t1, 2), round(time.time()-t2, 2), len(B), round(sum((q[2]-q[0])*(q[3]-q[1]) for q in B)/W/Hh, 2), flush=True)
