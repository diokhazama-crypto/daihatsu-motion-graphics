"""Daihatsu Ayla 2,5D kartun dengan DIMENSI ASLI (P 3,66 x L 1,66 x T 1,515 m, sumbu roda 2,525) dari foto referensi pengguna.
Bisa dilihat dari sudut mana pun (kamera serong / samping / depan / belakang): bodi dipecah menjadi panel-panel datar
(samping, kabin, kap, kaca depan, atap, pintu belakang, muka depan, belakang) yang diproyeksikan lalu digambar dengan
kurva halus + gradasi + garis tepi (gaya kartun, BUKAN low poly). Tanpa logo merek (emblem polos).

    from aset_ayla import ayla25
    ayla25(c, x, y, s=1.0, az=-90, el=6, roda=0.0, sopir=None, t=0)
x, y = titik tanah di bawah pusat mobil (layar). s=1 -> 245 px per meter (panjang ~ 900 px).
az = arah kamera dilihat dari mobil (derajat): -90 samping (depan mobil di KANAN layar), 90 samping (depan di kiri),
0 tampak depan, 180 tampak belakang, -45 / -135 serong. el = kamera dari atas (derajat)."""
import math
import cairo
import aset_dasar as lib
from aset_dasar import hx, OUT

P, L, T, WB = 3.66, 1.66, 1.515, 2.525
W = .83
X_RD, X_RB, R_RODA = .62, .62 + WB, .300
PXM = 245.0

def _px(x): return (x - 8) / 1082 * P                     # foto samping (crop 2x) -> jarak dari ujung depan (m)
def _pz(y): return (421 - y) / 416 * T                     # foto samping -> tinggi (m)
def _fu(x): return (x - 357) / 400                         # foto depan -> lateral (m)
def _fz(y): return .24 + (540 - y) / 310 * .58             # foto depan -> tinggi
def _ru(x): return (x - 310) / 355                         # foto belakang
def _rz(y): return T * (600 - y) / 590

def S(pts): return [(_px(a), _pz(b)) for a, b in pts]
def F(pts): return [(_fu(a), _fz(b)) for a, b in pts]
def R(pts): return [(_ru(a), _rz(b)) for a, b in pts]

ATAS = [(8, 300), (11, 255), (22, 222), (45, 196), (90, 172), (160, 152), (230, 136), (292, 121), (330, 104), (380, 74), (430, 42),
        (475, 20), (560, 11), (700, 8), (850, 10), (960, 14), (1012, 24), (1035, 60), (1052, 104), (1072, 140), (1084, 180), (1090, 230),
        (1092, 300), (1090, 330)]
BAHU = [(8, 250), (40, 214), (100, 178), (200, 150), (292, 125), (500, 121), (870, 110), (960, 106), (1040, 112)]

def _interp(tab, xm):
    pts = S(tab)
    if xm <= pts[0][0]: return pts[0][1]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        if xm <= x1: return z0 + (z1 - z0) * (xm - x0) / (x1 - x0)
    return pts[-1][1]

# kabin miring (tumblehome): lebar setengah y = Y0 - K*z
K_TH = .755; Y0 = .76 + K_TH * _pz(121)
def yg(z): return Y0 - K_TH * z

# ------------------------------------------------------------------ kamera ortografis
class _Kam:
    def __init__(self, az, el, sk, ox, oy):
        a, e = math.radians(az), math.radians(el)
        self.d = (math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))
        f = tuple(-v for v in self.d)
        r = (f[1] * 1 - f[2] * 0, f[2] * 0 - f[0] * 1, 0.0); n = math.hypot(r[0], r[1]) or 1
        self.r = (r[0] / n, r[1] / n, 0.0)
        u = (self.r[1] * f[2] - 0 * f[1], 0 * f[0] - self.r[0] * f[2], self.r[0] * f[1] - self.r[1] * f[0])
        self.u = u; self.sk, self.ox, self.oy = sk, ox, oy
    def dot(self, a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
    def p(self, q): return (self.ox + self.sk * self.dot(q, self.r), self.oy - self.sk * self.dot(q, self.u))
    def dalam(self, q): return self.dot(q, self.d)
    def bidang(self, O, U, V):
        o = self.p(O)
        return cairo.Matrix(self.sk * self.dot(U, self.r), -self.sk * self.dot(U, self.u),
                            self.sk * self.dot(V, self.r), -self.sk * self.dot(V, self.u), o[0], o[1])

def _jalur(c, pts, tutup=True, halus=True):
    """kurva halus (Catmull-Rom) lewat titik; titik bertanda None = sudut tajam (pisah segmen)."""
    if not halus or len(pts) < 3:
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]
        if tutup: c.close_path()
        return
    n = len(pts); c.move_to(*pts[0])
    rng = range(n) if tutup else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (tutup or i > 0) else pts[i]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (tutup or i + 2 < n) else p2
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1])
    if tutup: c.close_path()

def _lg(x0, y0, x1, y1, *stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for i, col in enumerate(stops): g.add_color_stop_rgb(i / max(len(stops) - 1, 1), *col)
    return g

def _isi(c, M, jalur_fn, src, lw, garis=True, alpha=1.0):
    """bangun jalur di ruang bidang M, isi dengan src (pola juga di ruang bidang), garis tepi di ruang layar."""
    if abs(M.xx * M.yy - M.yx * M.xy) < 1e-3 * (abs(M.xx) + abs(M.yy) + abs(M.xy) + abs(M.yx) + 1e-9) ** 2: return
    c.save(); c.transform(M); c.new_path(); jalur_fn(); c.restore()
    if isinstance(src, tuple): c.set_source_rgba(*src[:3], alpha if len(src) == 3 else src[3])
    else:
        m = cairo.Matrix(*M); m.invert(); src.set_matrix(m); c.set_source(src)
    if alpha < 1 and not isinstance(src, tuple):
        c.save(); c.clip_preserve(); c.paint_with_alpha(alpha); c.restore()
    else: c.fill_preserve()
    if garis: c.set_source_rgb(*OUT); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.new_path()

def _teks(c, M, s, u, v, size, col, cermin, miring=0.0):
    c.save(); c.transform(M); c.translate(u, v); c.scale(1 if not cermin else -1, -1)
    if miring: c.transform(cairo.Matrix(1, 0, -miring, 1, 0, 0))
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    e = c.text_extents(s); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.set_source_rgb(*col); c.show_text(s); c.restore()

WARNA = dict(merah=('#FF5A52', '#D8121E', '#9A0A12', '#5E040A'), putih=('#FFFFFF', '#E8EAEE', '#B9BEC6', '#7E848E'),
             hitam=('#5A5F68', '#2A2D33', '#15171A', '#08090B'), silver=('#F4F6F8', '#C9CED6', '#8E95A0', '#5C626C'))

def ayla25(c, x, y, s=1.0, az=-90, el=6, roda=0.0, sopir=None, t=0.0, warna='merah', bayang=True, lampu=False):
    K = _Kam(az, el, PXM * s, x, y); lw = max(2.2, 4.2 * s)
    C1, C2, C3, C4 = [hx(h) for h in WARNA[warna]]
    KACA = (hx('#3C4A5A'), hx('#1A222C'), hx('#0C1016'))
    HIT = hx('#15161A'); HIT2 = hx('#2C2F36'); KROM = (hx('#FFFFFF'), hx('#BFC5CE'), hx('#6E7580'))
    X0 = P / 2
    def Q(xm, yy, z): return (X0 - xm, yy, z)                     # (jarak dari depan, lateral, tinggi) -> 3D
    sisi = 1 if K.d[1] > 0 else -1                               # sisi mobil yang menghadap kamera
    lihat_depan, lihat_blkg = K.d[0] > .05, K.d[0] < -.05

    # ---------- bayangan tanah
    if bayang:
        c.save(); pts = [K.p((X0 * a + .25 * math.copysign(1, a), W * b * 1.08, 0)) for a, b in ((1.05, 1), (1.05, -1), (-1.05, -1), (-1.05, 1))]
        cx = sum(p[0] for p in pts) / 4; cy = sum(p[1] for p in pts) / 4
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, max(abs(pts[0][0] - pts[2][0]), abs(pts[1][0] - pts[3][0])) * .62)
        g.add_color_stop_rgba(0, 0, 0, 0, .42); g.add_color_stop_rgba(.75, 0, 0, 0, .22); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.translate(cx, cy); sy = max(.18, abs(math.sin(math.radians(el))) * 1.2 + .12); c.scale(1, sy); c.translate(-cx, -cy)
        c.arc(cx, cy, max(abs(pts[0][0] - pts[2][0]), abs(pts[1][0] - pts[3][0])) * .62, 0, 2 * math.pi); c.set_source(g); c.fill(); c.restore()

    def M_sisi(sg): return K.bidang(Q(0, sg * W, 0), (-1, 0, 0), (0, 0, 1))            # (u=xm, v=z)
    def M_kabin(sg): return K.bidang(Q(0, sg * Y0, 0), (-1, 0, 0), (0, -sg * K_TH, 1))
    M_depan = K.bidang(Q(-.005, 0, 0), (0, 1, 0), (0, 0, 1))
    M_blkg = K.bidang(Q(P - .01, 0, 0), (0, -1, 0), (0, 0, 1))
    def cermin(M): return (M.xx * M.yy - M.yx * M.xy) > 0                              # bidang terbalik di layar?

    # ---------- roda
    def roda_(xr, sg, dekat):
        for k in range(7):                                                              # tebal ban (silinder)
            yy = sg * (W - .05 - .17 * (1 - k / 6)) if dekat else sg * (W - .05 - .17 * k / 6)
            M = K.bidang(Q(xr, yy, R_RODA), (-1, 0, 0), (0, 0, 1))
            _isi(c, M, lambda: c.arc(0, 0, R_RODA, 0, 2 * math.pi), hx('#141414') if k < 6 else hx('#1C1C1E'), lw, garis=(k == 0 or k == 6))
        if not dekat or abs(K.d[1]) < .03: return
        M = K.bidang(Q(xr, sg * (W - .045), R_RODA), (-1, 0, 0), (0, 0, 1))
        _isi(c, M, lambda: c.arc(0, 0, .205, 0, 2 * math.pi), hx('#2E3036'), lw * .6)
        c.save(); c.transform(M); c.rotate(roda * (-1 if cermin(M) else 1))
        for k in range(5):                                                              # velg 5 palang ganda (ADS)
            c.save(); c.rotate(2 * math.pi * k / 5)
            for d in (-.022, .022):
                c.move_to(d * .6, .035); c.line_to(d * 1.9, .19); c.line_to(d * 1.9 + .022 * (1 if d > 0 else -1) * .6, .19); c.line_to(d * .6 + .01 * (1 if d > 0 else -1), .035)
                c.close_path()
            c.restore()
        c.set_source(_lg(-.2, .2, .2, -.2, *KROM)); c.fill()
        c.arc(0, 0, .19, 0, 2 * math.pi); c.set_line_width(.022); c.set_source_rgb(*hx('#9AA1AB')); c.stroke()
        c.arc(0, 0, .045, 0, 2 * math.pi); c.set_source(_lg(-.05, .05, .05, -.05, *KROM)); c.fill()
        for k in range(4): c.arc(.07 * math.cos(k * 1.57), .07 * math.sin(k * 1.57), .009, 0, 7); c.set_source_rgb(*HIT); c.fill()
        c.restore()

    # ---------- panel
    def panel_sisi(sg):
        M = M_sisi(sg)
        if abs(K.d[1]) < .03: return
        # rongga spakbor gelap
        for xr in (X_RD, X_RB):
            _isi(c, M, lambda xr=xr: (c.arc(xr, R_RODA + .02, .372, 0, math.pi), c.close_path()), HIT, lw, garis=False)
        for xr in (X_RD, X_RB): roda_(xr, sg, True)
        def badan():
            pts = S([(8, 342), (7, 300), (11, 255)]) + S(BAHU) + S([(1062, 126), (1076, 150), (1085, 182), (1091, 230), (1093, 300), (1090, 334), (1080, 352)])
            for xr in (X_RB, X_RD):
                pts += [(xr + .40, _pz(364))] + [(xr + .385 * math.cos(math.radians(a)), R_RODA + .02 + .385 * math.sin(math.radians(a))) for a in range(-12, 194, 8)] + [(xr - .40, _pz(364))]
            pts += S([(20, 360)])
            c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path()
        _isi(c, M, badan, _lg(0, _pz(110), 0, _pz(370), C1, C2, C2, C3), lw)
        c.save(); c.transform(M); badan(); c.clip()
        # bayangan bawah (lekuk samping) & kilau bahu
        c.move_to(*S([(150, 300)])[0]); c.curve_to(*S([(500, 270)])[0], *S([(800, 235)])[0], *S([(1095, 200)])[0])
        c.line_to(*S([(1100, 400)])[0]); c.line_to(*S([(0, 400)])[0]); c.close_path(); c.set_source_rgba(*C4, .35); c.fill()
        c.move_to(*S([(60, 205)])[0]); c.curve_to(*S([(300, 150)])[0], *S([(700, 140)])[0], *S([(1050, 128)])[0])
        c.set_line_width(.045); c.set_source_rgba(1, 1, 1, .45); c.stroke()
        c.move_to(*S([(300, 175)])[0]); c.curve_to(*S([(600, 165)])[0], *S([(800, 160)])[0], *S([(1000, 150)])[0])
        c.set_line_width(.02); c.set_source_rgba(1, 1, 1, .25); c.stroke()
        # garis pintu, handle, tutup bensin
        lw_l = lw / (PXM * s) * .6
        c.set_source_rgba(*OUT, .85); c.set_line_width(lw_l)
        for seg in ([(320, 124), (316, 200), (318, 300), (322, 352)], [(626, 122), (624, 250), (626, 356)], [(905, 110), (895, 160), (870, 205), (838, 240), (822, 290), (820, 352)]):
            q = S(seg); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.stroke()
        c.move_to(*S([(320, 352)])[0]); c.line_to(*S([(822, 352)])[0]); c.stroke()
        for hxp, hyp in ((570, 182), (845, 160)):
            u, v = S([(hxp, hyp)])[0]; lib.rrect(c, u - .08, v - .018, .16, .036, .018); c.set_source(_lg(0, v + .02, 0, v - .02, C1, C3)); c.fill_preserve()
            c.set_source_rgba(*OUT, .8); c.stroke()
        u, v = S([(968, 182)])[0]; c.arc(u, v, .085, 0, 7); c.set_source_rgba(*C4, .5); c.stroke()
        c.restore()
        # side skirt hitam + stiker ADS
        def rok():
            q = S([(300, 346), (820, 346), (828, 372), (300, 372)]); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path()
        _isi(c, M, rok, _lg(0, _pz(346), 0, _pz(372), HIT2, HIT), lw * .7)
        u, v = S([(735, 357)])[0]; _teks(c, M, 'ADS', u, v, .065, (1, 1, 1), cermin(M), miring=.25)
        def garis_merah():
            q = S([(640, 366), (812, 366), (810, 370), (640, 370)]); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path()
        _isi(c, M, garis_merah, hx('#E3101E'), 0, garis=False)
        # lis spakbor hitam (khas ADS)
        for xr in (X_RD, X_RB):
            def lis(xr=xr):
                c.arc_negative(xr, R_RODA + .02, .385, math.radians(175), math.radians(5)); c.arc(xr, R_RODA + .02, .43, math.radians(8), math.radians(172)); c.close_path()
            _isi(c, M, lis, HIT2, lw * .6)

    def panel_kabin(sg):
        M = M_kabin(sg)
        if abs(M.xx * M.yy - M.yx * M.xy) < 1e-3 * PXM * PXM * s * s: return
        def rumah():
            q = S([(292, 125), (330, 104), (380, 74), (430, 42), (475, 20), (560, 12), (700, 9), (850, 11), (960, 15), (1012, 25), (1035, 60), (1050, 104), (1040, 112), (870, 110), (500, 121)])
            _jalur(c, q)
        _isi(c, M, rumah, _lg(0, _pz(10), 0, _pz(125), C2, C1, C2), lw)
        c.save(); c.transform(M); rumah(); c.clip()
        jendela = [S([(352, 118), (472, 34), (604, 30), (606, 117)]), S([(642, 31), (796, 32), (800, 112), (642, 116)]),
                   S([(808, 36), (828, 38), (868, 84), (862, 108), (808, 110)])]
        for q in [S([(604, 30), (642, 31), (642, 116), (606, 117)]), S([(796, 32), (808, 36), (808, 110), (800, 112)])]:   # pilar B/C hitam
            c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source_rgb(*HIT); c.fill()
        for q in jendela:
            c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source(_lg(0, _pz(30), 0, _pz(118), *KACA)); c.fill_preserve()
            c.set_source_rgb(*HIT); c.set_line_width(.03); c.stroke()
        c.restore()
        # pengemudi (setir kanan -> duduk di sisi kanan mobil)
        if sopir and sg == -1:
            q = jendela[0]; c.save(); c.save(); c.transform(M)
            c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.restore(); c.clip()
            _sopir(c, K, Q, s, sopir, t)
            c.restore(); c.save(); c.transform(M); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.restore()
            c.set_source_rgba(*KACA[0], .28); c.fill()
        # kilau kaca
        c.save(); c.transform(M); rumah(); c.clip()
        for u0 in (_px(420), _px(700)):
            c.move_to(u0, _pz(115)); c.line_to(u0 + .12, _pz(115)); c.line_to(u0 + .32, _pz(35)); c.line_to(u0 + .24, _pz(35)); c.close_path()
            c.set_source_rgba(1, 1, 1, .13); c.fill()
        c.restore()
        # spion
        Ms = K.bidang(Q(0, sg * (W + .07), 0), (-1, 0, 0), (0, 0, 1))
        _isi(c, Ms, lambda: _jalur(c, S([(338, 128), (352, 98), (385, 92), (402, 104), (398, 128), (370, 136)])), _lg(0, _pz(92), 0, _pz(136), C1, C2, C3), lw * .8)
        _isi(c, Ms, lambda: _jalur(c, S([(345, 118), (395, 112), (398, 126), (350, 132)]), halus=False), HIT, lw * .5)

    def kap():
        n = 10; kiri, kanan = [], []
        for i in range(n + 1):
            xm = _px(40) + (_px(292) - _px(40)) * i / n; z = _interp(BAHU, xm) + .012
            ww = min(W - .05, .66 + (W - .05 - .66) * min(1, i / 3))
            kiri.append(K.p(Q(xm, ww, z))); kanan.append(K.p(Q(xm, -ww, z)))
        pusat = [K.p(Q(_px(22), 0, _fz(214)))]
        def jalur():
            c.move_to(*kiri[0]); [c.line_to(*v) for v in kiri[1:]]; [c.line_to(*v) for v in reversed(kanan)]
            c.curve_to(kanan[0][0], kanan[0][1], pusat[0][0], pusat[0][1], kiri[0][0], kiri[0][1]); c.close_path()
        a, b = K.p(Q(_px(40), 0, .85)), K.p(Q(_px(292), 0, 1.1))
        _isi(c, cairo.Matrix(), jalur, _lg(a[0], a[1], b[0], b[1], C2, C1, C1), lw)
        # garis lekuk kap
        for sg in (1, -1):
            p1, p2 = K.p(Q(_px(60), sg * .45, _fz(222))), K.p(Q(_px(290), sg * .5, 1.09))
            c.move_to(*p1); c.line_to(*p2); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(lw * .8); c.stroke()

    def kaca_depan():
        zb_, zt_ = _pz(121), _pz(22)
        pts = [K.p(Q(_px(296), yg(zb_) - .03, zb_)), K.p(Q(_px(470), yg(zt_) - .02, zt_)), K.p(Q(_px(470), -(yg(zt_) - .02), zt_)), K.p(Q(_px(296), -(yg(zb_) - .03), zb_))]
        a, b = K.p(Q(_px(470), 0, zt_)), K.p(Q(_px(296), 0, zb_))
        _isi(c, cairo.Matrix(), lambda: _jalur(c, pts, halus=False), _lg(a[0], a[1], b[0], b[1], *KACA), lw)
        if sopir:
            c.save(); _jalur(c, pts, halus=False); c.clip(); _sopir(c, K, Q, s, sopir, t); c.restore()
            _jalur(c, pts, halus=False); c.set_source_rgba(*KACA[0], .3); c.fill()
        c.save(); _jalur(c, pts, halus=False); c.clip()
        m1, m2 = K.p(Q(_px(380), .2, _pz(70))), K.p(Q(_px(380), -.6, _pz(70)))
        c.move_to(*K.p(Q(_px(300), .5, zb_))); c.line_to(*K.p(Q(_px(465), .1, zt_))); c.line_to(*K.p(Q(_px(465), -.1, zt_))); c.line_to(*K.p(Q(_px(300), .25, zb_))); c.close_path()
        c.set_source_rgba(1, 1, 1, .12); c.fill(); c.restore()
        # wiper
        c.move_to(*K.p(Q(_px(300), .55, zb_ + .015))); c.line_to(*K.p(Q(_px(310), -.05, zb_ + .03)))
        c.set_source_rgb(*HIT); c.set_line_width(lw * .8); c.stroke()

    def atap():
        xs = [472, 560, 700, 850, 960, 1012]
        kiri = [K.p(Q(_px(a), yg(_pz(b)), _pz(b))) for a, b in [(a, dict(ATAS)[a] if a in dict(ATAS) else 20) for a in xs]]
        kanan = [K.p(Q(_px(a), -yg(_pz(b)), _pz(b))) for a, b in [(a, dict(ATAS)[a] if a in dict(ATAS) else 20) for a in xs]]
        def jalur():
            c.move_to(*kiri[0]); [c.line_to(*v) for v in kiri[1:]]; [c.line_to(*v) for v in reversed(kanan)]; c.close_path()
        a, b = K.p(Q(_px(480), 0, 1.5)), K.p(Q(_px(1000), 0, 1.5))
        _isi(c, cairo.Matrix(), jalur, _lg(a[0], a[1], b[0], b[1], C1, C2), lw)
        # sirip/spoiler atap
        z0 = _pz(26); pts = [K.p(Q(_px(930), .5, _pz(14))), K.p(Q(_px(1028), .5, _pz(20))), K.p(Q(_px(1028), -.5, _pz(20))), K.p(Q(_px(930), -.5, _pz(14)))]
        pts2 = [K.p(Q(_px(1028), .5, _pz(20))), K.p(Q(_px(1030), .5, _pz(40))), K.p(Q(_px(1030), -.5, _pz(40))), K.p(Q(_px(1028), -.5, _pz(20)))]
        _isi(c, cairo.Matrix(), lambda: _jalur(c, pts2, halus=False), C3, lw * .8)
        _isi(c, cairo.Matrix(), lambda: _jalur(c, pts, halus=False), C2, lw * .8)
        # lampu rem atas
        c.move_to(*K.p(Q(_px(1029), .18, _pz(30)))); c.line_to(*K.p(Q(_px(1029), -.18, _pz(30)))); c.set_source_rgb(*hx('#C0101A')); c.set_line_width(lw * 1.2); c.stroke()

    def pintu_blkg():
        za, zb_ = _pz(25), _pz(108)
        pts = [K.p(Q(_px(1012), yg(za), za)), K.p(Q(_px(1050), yg(zb_) - .02, zb_)), K.p(Q(_px(1050), -(yg(zb_) - .02), zb_)), K.p(Q(_px(1012), -yg(za), za))]
        _isi(c, cairo.Matrix(), lambda: _jalur(c, pts, halus=False), C2, lw)
        za2, zb2 = _pz(36), _pz(102)
        g = [K.p(Q(_px(1018), yg(za2) - .07, za2)), K.p(Q(_px(1048), yg(zb2) - .08, zb2)), K.p(Q(_px(1048), -(yg(zb2) - .08), zb2)), K.p(Q(_px(1018), -(yg(za2) - .07), za2))]
        a, b = K.p(Q(_px(1012), 0, za)), K.p(Q(_px(1050), 0, zb_))
        _isi(c, cairo.Matrix(), lambda: _jalur(c, g, halus=False), _lg(a[0], a[1], b[0], b[1], *KACA), lw * .7)

    def muka_depan():
        M = M_depan
        def luar(): _jalur(c, F([(72, 222), (357, 214), (642, 222), (684, 290), (692, 420), (684, 520), (650, 546), (357, 549), (64, 546), (30, 520), (22, 420), (30, 290)]))
        _isi(c, M, luar, _lg(0, _fz(214), 0, _fz(548), C1, C2, C2, C3), lw)
        c.save(); c.transform(M); luar(); c.clip()
        def bentuk(pts, src, garis=True, halus=False):
            c.new_path(); _jalur(c, F(pts), halus=halus); c.set_source(src) if not isinstance(src, tuple) else c.set_source_rgb(*src)
            if garis: c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw / (PXM * s) * .55); c.stroke()
            else: c.fill()
        for m in (1, -1):
            mx = (lambda pts: pts) if m == 1 else (lambda pts: [(714 - a, b) for a, b in pts])
            bentuk(mx([(60, 232), (120, 240), (184, 268), (182, 298), (150, 322), (72, 314), (56, 282)]), _lg(0, _fz(232), 0, _fz(322), hx('#EEF4FA'), hx('#8C99A8'), hx('#4A5563')))
            bentuk(mx([(70, 246), (150, 262), (176, 278), (168, 286), (80, 268)]), hx('#FFFFFF'), garis=False)                   # DRL alis
            bentuk(mx([(118, 286), (150, 292), (150, 306), (118, 302)]), hx('#F0A030'), garis=False)
            bentuk(mx([(40, 352), (150, 398), (205, 470), (165, 484), (48, 474)]), HIT)                                          # taring
            bentuk(mx([(55, 362), (70, 366), (70, 452), (55, 448)]), hx('#F4FBFF'), garis=False)                                 # DRL tegak
        bentuk([(186, 272), (528, 272), (506, 330), (208, 330)], HIT)                                                            # gril atas
        bentuk([(215, 334), (499, 334), (562, 430), (500, 506), (214, 506), (152, 430)], _lg(0, _fz(334), 0, _fz(506), HIT2, HIT))   # gril heksagon
        c.set_source_rgba(1, 1, 1, .1); c.set_line_width(.008)
        for yy in range(350, 500, 18):
            c.move_to(_fu(180), _fz(yy)); c.line_to(_fu(534), _fz(yy)); c.stroke()
        bentuk([(172, 266), (542, 266), (540, 272), (174, 272)], _lg(0, _fz(266), 0, _fz(272), *KROM), garis=False)            # lis krom
        bentuk([(60, 506), (654, 506), (640, 540), (74, 540)], HIT)                                                              # bibir bawah
        c.restore()
        c.save(); c.transform(M); c.translate(_fu(357), _fz(306)); c.scale(.058, .036); c.arc(0, 0, 1, 0, 7); c.restore()
        c.set_source(_lg(0, 0, 0, 1, *KROM)); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw * .4); c.stroke()
        def plat(): lib.rrect(c, _fu(252), _fz(452), _fu(462) - _fu(252), _fz(384) - _fz(452), .012)
        _isi(c, M, plat, HIT, lw * .5)
        _teks(c, M, 'AYLA', _fu(357), _fz(414), .075, (1, 1, 1), cermin(M), miring=.25)

    def muka_blkg():
        M = M_blkg
        def luar(): _jalur(c, R([(100, 178), (310, 172), (520, 178), (585, 190), (604, 300), (604, 470), (590, 520), (310, 524), (30, 520), (16, 470), (16, 300), (35, 190)]))
        _isi(c, M, luar, _lg(0, _rz(172), 0, _rz(524), C2, C2, C3), lw)
        c.save(); c.transform(M); luar(); c.clip()
        def bentuk(pts, src, garis=True):
            c.new_path(); _jalur(c, R(pts), halus=False); c.set_source(src) if not isinstance(src, tuple) else c.set_source_rgb(*src)
            if garis: c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw / (PXM * s) * .55); c.stroke()
            else: c.fill()
        for m in (1, -1):
            mx = (lambda pts: pts) if m == 1 else (lambda pts: [(620 - a, b) for a, b in pts])
            bentuk(mx([(30, 186), (124, 186), (126, 290), (60, 292), (34, 260)]), _lg(0, _rz(186), 0, _rz(292), hx('#FF4A50'), hx('#A80810'), hx('#5A0006')))
            bentuk(mx([(62, 222), (110, 222), (112, 262), (64, 260)]), hx('#F2F2F2'), garis=False)
            bentuk(mx([(60, 404), (165, 404), (160, 418), (64, 418)]), hx('#9A0A12'))
        bentuk([(125, 180), (495, 180), (500, 330), (470, 358), (150, 358), (120, 330)], _lg(0, _rz(180), 0, _rz(358), C1, C2))   # panel pintu belakang
        bentuk([(150, 388), (230, 400), (450, 400), (470, 388), (500, 480), (120, 480)], HIT)                                 # difuser
        bentuk([(20, 488), (600, 488), (590, 522), (30, 522)], HIT)
        c.restore()
        c.save(); c.transform(M); c.translate(_ru(310), _rz(232)); c.scale(.07, .042); c.arc(0, 0, 1, 0, 7); c.restore()
        c.set_source(_lg(0, 0, 0, 1, *KROM)); c.fill_preserve(); c.set_source_rgb(*OUT); c.set_line_width(lw * .4); c.stroke()
        _teks(c, M, 'AYLA', _ru(500), _rz(270), .07, (1, 1, 1), cermin(M), miring=.25)
        def plat(): lib.rrect(c, _ru(242), _rz(486), _ru(446) - _ru(242), _rz(410) - _rz(486), .012)
        _isi(c, M, plat, HIT, lw * .5)
        _teks(c, M, 'AYLA', _ru(344), _rz(446), .075, (1, 1, 1), cermin(M), miring=.25)

    # ---------- urutan gambar (painter): roda jauh -> panel diurut kedalaman
    for xr in (X_RD, X_RB): roda_(xr, -sisi, False)
    daftar = [(K.dalam(Q(P / 2, 0, 1.5)), atap), (K.dalam(Q(P / 2, sisi * W, .6)), lambda: panel_sisi(sisi)),
              (K.dalam(Q(P / 2, sisi * .6, 1.28)) - .2, lambda: panel_kabin(sisi))]
    if abs(K.d[1]) < .3: daftar += [(K.dalam(Q(P / 2, -sisi * .6, 1.28)) - .2, lambda: panel_kabin(-sisi))]
    if lihat_depan:
        daftar += [(K.dalam(Q(_px(170), 0, .95)), kap), (K.dalam(Q(_px(390), 0, 1.25)), kaca_depan), (K.dalam(Q(0, 0, .5)), muka_depan)]
    else:
        daftar += [(K.dalam(Q(P - .1, 0, 1.3)), pintu_blkg)] if lihat_blkg else []
        if lihat_blkg: daftar += [(K.dalam(Q(P, 0, .6)), muka_blkg)]
    if K.d[0] > -.05 and not lihat_depan: pass
    if lihat_depan and K.d[0] < .99: daftar += [(K.dalam(Q(P - .1, 0, 1.3)) - 5, pintu_blkg)]
    for _, fn in sorted(daftar, key=lambda a: a[0]): fn()
    if lampu and lihat_depan:
        for m in (1, -1):
            q = K.p(Q(.08, m * .62, _fz(280))); g = cairo.RadialGradient(q[0], q[1], 0, q[0], q[1], 120 * s)
            g.add_color_stop_rgba(0, 1, 1, .95, .7); g.add_color_stop_rgba(1, 1, 1, .9, 0); c.set_source(g); c.arc(q[0], q[1], 120 * s, 0, 7); c.fill()

def _sopir(c, K, Q, s, sopir, t):
    """pengemudi (setir kanan) dilihat lewat kaca: digambar di posisi kursi kanan depan."""
    p = dict(sopir); who = p.pop('who', 'mama'); sk = p.pop('skala', 1.0)
    kepala = K.p(Q(1.75, -.36, 1.22))
    lib.person(c, kepala[0], kepala[1] + 300 * s * sk * .62, who, p, s=.62 * s * sk, t=t, flip=K.r[0] < 0)
