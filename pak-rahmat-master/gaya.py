"""MESIN GAYA PRO PLUS (dulu: bagian render ep4.py + ep4pro.py + ep4plus.py).
Dipakai semua episode. Episode cukup mendefinisikan adegan + pengaturan (lihat episode/ep4.py & episode/TEMPLATE.py).

Yang diatur di sini (seragam semua episode):
  - teks narasi per kata (zona aman TikTok x~490 y~1330, maks 3 kata, kata aktif kuning)
  - hook detik pertama, kartu BERSAMBUNG, kartu penutup 2 pilihan + FOLLOW UNTUK EP N+1, watermark
  - kamera TENANG: hanya zoom hentak di waktu PUNCH (maks 2x), tanpa whip/handheld/dutch angle
  - depth of field saat close-up (zoom > 1,3), grading per suasana, bloom/grain/vignette (aset_pro.post)
  - akting tambahan per episode lewat EP.akting(who, t, po)

Variabel episode (modul EP) yang dibaca:
  N, VDUR, DUR, SCENES = [(t0, t1, fungsi(c,t,t0), kamera)], kamera = daftar key (t,cx,cy,zoom) | fungsi(t) | 'split'
  HOOK = ("TEKS HOOK", sampai_detik) atau None
  PUNCH = (detik, ...)                        maks 2 zoom hentak
  SUASANA = [(t0, t1, 'day'|'morning'|'tense'|'warm'|'freeze'|...)]   selain itu 'day'
  BERSAMBUNG = detik muncul kartu "BERSAMBUNG..." atau None
  CTA = dict(baris1=..., baris2=..., pilihan=[(teks, '#warna'), (teks, '#warna')])  atau None (penutup sendiri)
  tanpa fungsi suara(S) di episode: audio final dipakai apa adanya (tanpa musik/sfx tambahan)
  opsional: efek_bawah(c,t) [sebelum grading], efek_atas(c,t) [sesudah grading, sebelum teks],
            akting(who,t,po), vignette(t) -> kekuatan (default .34), sebelum_frame(t)
"""
import math, json, os
import numpy as np
import cairo
from PIL import Image, ImageFilter
import aset_kampung as E
import aset_pro as P
import aset_mbg as G
import aset_dasar as lib
import aset_dio as D
from aset_dasar import W, H, OUT, hx, clamp, ease, eout, pop, fs, fill, rrect, ell, poly, text

FPS = 30
GETAR_KAMERA = False                 # guncangan kamera saat PUNCH dimatikan (pengguna tidak suka getar)
SERI = "PAK RAHMAT SERIES"
EP = None
CHUNKS = []

P.GRADE['tense'] = (.94, .99, 1.08)
P.GRADE['warm'] = (1.06, 1.0, .91)
P.GRADE['dulu'] = (1.06, .99, .88)       # kilas balik hangat kecoklatan (ep 5)


def durasi_suara(path="audio.wav"):
    """Panjang narasi (detik) dari audio.wav di folder kerja."""
    import subprocess
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def muat_kata(path="words.json"):
    """words.json = [[kata, mulai, selesai], ...] (sudah dikoreksi). Dipecah maks 3 kata / 15 huruf per baris."""
    global CHUNKS
    words = [list(w) for w in json.load(open(path))] if os.path.exists(path) else []
    CHUNKS = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= 3 or w[0][-1] in ",.?!" or len(" ".join(x[0] for x in cur)) > 15:
            CHUNKS.append(cur); cur = []
    if cur: CHUNKS.append(cur)
    lib.KATA = words                                    # untuk bentuk mulut a-i-u-e-o (lib.NATURAL)


def pasang(ep):
    """Hubungkan modul episode ke mesin. Dipanggil sekali oleh jalankan.py."""
    global EP
    EP = ep
    muat_kata()
    P.tod_at = suasana
    if hasattr(ep, 'akting'):
        _person = E.person
        def person_plus(c, x, y, who, po=None, s=1.0, t=0.0, flip=False):
            po = dict(po or {})
            ep.akting(who, t, po)
            return _person(c, x, y, who, po, s=s, t=t, flip=flip)
        E.person = person_plus


def suasana(t):
    for a, b, m in getattr(EP, 'SUASANA', []):
        if a <= t < b: return m
    return 'day'


# ------------------------------------------------------------ teks & kartu
# ------------------------------------------------------------ teks PRO (EP.TEKS_PRO = True)
KATA_WARNA = {'DAIHATSU': ('#FF5A4E', '#D7141A'), 'GRAN': ('#FF5A4E', '#D7141A'), 'MAX': ('#FF5A4E', '#D7141A'),
              'GOL': ('#7CFF7A', '#22B14C'), 'GOL!': ('#7CFF7A', '#22B14C'), 'SIUUU': ('#7CFF7A', '#22B14C'),
              'RP': ('#7CFF7A', '#22B14C'), 'MURAH': ('#7CFF7A', '#22B14C'), 'LUNAS': ('#7CFF7A', '#22B14C'),
              'BANGKRUT': ('#FF8A8A', '#C8102E'), 'UTANG': ('#FF8A8A', '#C8102E'), 'NYESEL': ('#FF8A8A', '#C8102E')}
KATA_IKON = {'BOLA': 'bola', 'GOL': 'bola', 'GOL!': 'bola', 'STRIKER': 'bola', 'HARGA': 'koin', 'HARGANYA': 'koin', 'RP': 'koin',
             'DP': 'koin', 'UANG': 'koin', 'DUIT': 'koin', 'MODAL': 'koin', 'UTANG': 'koin', 'SEMANGAT': 'api', 'TARGET': 'api',
             'CINTA': 'hati', 'SAYANG': 'hati', 'SUKA': 'hati', 'MOBIL': 'bintang', 'DAIHATSU': 'bintang', 'MIMPI': 'bintang'}

def _bersih(s): return ''.join(ch for ch in s.upper() if ch.isalnum() or ch == '!')

def _kata_pro(c, s, size, atas, bawah, alpha):
    """satu kata: bayangan lembut berlapis, garis hitam tebal membulat, isi gradasi atas-bawah, kilap tipis."""
    c.select_font_face("Inter Black"); c.set_font_size(size)
    e = c.text_extents(s); tx = -e.width / 2 - e.x_bearing; ty = -e.height / 2 - e.y_bearing
    for r, a in ((size * .16, .10), (size * .10, .14), (size * .05, .2)):          # bayangan lembut (blur murah)
        c.new_path(); c.move_to(tx + r * .3, ty + r * .9); c.text_path(s)
        c.set_source_rgba(0, 0, 0, a * alpha); c.set_line_width(r * 2.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path(); c.move_to(tx, ty); c.text_path(s)
    c.set_source_rgba(*OUT, alpha); c.set_line_width(size * .22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    g = cairo.LinearGradient(0, -e.height / 2, 0, e.height / 2)
    g.add_color_stop_rgba(0, *atas, alpha); g.add_color_stop_rgba(1, *bawah, alpha)
    c.set_source(g); c.fill_preserve()
    c.save(); c.clip(); c.rectangle(tx - 10, -e.height / 2 - 4, e.width + 20, e.height * .3)   # kilap
    c.set_source_rgba(1, 1, 1, .28 * alpha); c.fill(); c.restore(); c.new_path()
    return e

def _ikon(c, jenis, x, y, k, t):
    if k <= .02: return
    c.save(); c.translate(x, y); c.scale(k, k); c.rotate(.25 * math.sin(t * 6))
    if jenis == 'bola': D.bola(c, 0, 0, 30, t * 4)
    elif jenis == 'koin':
        ell(c, 0, 0, 32, 32); fs(c, hx('#FFC21A'), 5); ell(c, 0, 0, 22, 22); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3); c.stroke()
        text(c, "Rp", 0, 2, 24, hx('#8A5A00'))
    elif jenis == 'api':
        c.move_to(0, 34); c.curve_to(-34, 30, -30, -6, -6, -34); c.curve_to(-6, -12, 8, -10, 10, -26); c.curve_to(36, 0, 30, 30, 0, 34)
        fs(c, hx('#FF7A1A'), 5); ell(c, 2, 16, 11, 14); fill(c, hx('#FFE14D'))
    elif jenis == 'hati':
        c.move_to(0, 30); c.curve_to(-46, 0, -26, -36, 0, -14); c.curve_to(26, -36, 46, 0, 0, 30); fs(c, hx('#FF4D6D'), 5)
    else:
        pts = [(math.cos(-math.pi / 2 + i * math.pi / 5) * (34 if i % 2 == 0 else 15), math.sin(-math.pi / 2 + i * math.pi / 5) * (34 if i % 2 == 0 else 15)) for i in range(10)]
        poly(c, pts); fs(c, hx('#FFE14D'), 5)
    c.restore()

def captions_pro(c, t, base_y=1330, cx=490, maxw=840):
    """teks per kata versi PRO: kata muncul satu-satu naik halus, kata aktif membesar memantul (kuning bergradasi),
    kata yang belum diucapkan pudar, kata kunci berwarna khusus + ikon kecil di atasnya."""
    VDUR = EP.VDUR
    warna = dict(KATA_WARNA, **getattr(EP, 'KATA_WARNA', {})); ikon = dict(KATA_IKON, **getattr(EP, 'KATA_IKON', {}))
    for ci, ch in enumerate(CHUNKS):
        a = ch[0][1] - 0.05
        b = CHUNKS[ci + 1][0][1] - 0.05 if ci + 1 < len(CHUNKS) else VDUR
        b = min(b, ch[-1][2] + 0.6)
        if not (a <= t < b): continue
        keluar = clamp((b - t) / .12)
        size = 100
        c.select_font_face("Inter Black"); c.set_font_size(size)
        strs = [w[0].upper() for w in ch]
        sp = c.text_extents(" ").x_advance * 1.7
        tot = sum(c.text_extents(s).x_advance for s in strs) + sp * (len(strs) - 1)
        if tot > maxw:
            size *= maxw / tot; c.set_font_size(size); sp = c.text_extents(" ").x_advance * 1.7
            tot = sum(c.text_extents(s).x_advance for s in strs) + sp * (len(strs) - 1)
        c.save(); c.translate(cx, base_y); c.rotate(-0.02)
        x = -tot / 2
        cur = [w for w in ch if w[1] - 0.03 <= t]
        for w, s in zip(ch, strs):
            c.set_font_size(size); adv = c.text_extents(s).x_advance
            active = bool(cur) and w is cur[-1]
            muncul = eout((t - (w[1] - .12)) / .18) if t >= a else 0            # naik halus saat kata diucapkan
            sudah = t >= w[1] - .03
            al = (1.0 if sudah else .72) * keluar * max(.0, min(1, .55 + muncul))
            dy = 22 * (1 - eout((t - (w[1] - .1)) / .2)) if t < w[1] + .1 else 0
            bump = (back(clamp((t - w[1]) / .22)) * .16 + 1 - .16) if active and t >= w[1] else 1.0
            if active: bump *= 1.08
            kunci = warna.get(_bersih(s))
            if active: atas, bawah = hx('#FFF27A'), hx('#FFC21A')
            elif kunci: atas, bawah = hx(kunci[0]), hx(kunci[1])
            else: atas, bawah = (1, 1, 1), hx('#E4EAF2')
            c.save(); c.translate(x + adv / 2, dy); c.scale(bump, bump)
            e = _kata_pro(c, s, size, atas, bawah, al)
            c.restore()
            ik = ikon.get(_bersih(s))
            if ik and sudah:
                _ikon(c, ik, x + adv / 2 + e.width * .42, -size * .85, max(pop(t, w[1], .3), 0) * .85 * keluar, t)
            x += adv + sp
        c.restore()


def back(x):                                        # ease dengan pantulan kecil (overshoot)
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def captions_safe(c, t, base_y=1330, cx=490, maxw=840):
    if getattr(EP, 'TEKS_PRO', False): return captions_pro(c, t, base_y, cx, maxw)
    VDUR = EP.VDUR
    for ci, ch in enumerate(CHUNKS):
        a = ch[0][1] - 0.05
        b = CHUNKS[ci + 1][0][1] - 0.05 if ci + 1 < len(CHUNKS) else VDUR
        b = min(b, ch[-1][2] + 0.6)
        if not (a <= t < b): continue
        k = eout((t - a) / .16)
        size = 100
        c.select_font_face("Inter Black"); c.set_font_size(size)
        strs = [w[0].upper() for w in ch]
        sp = c.text_extents(" ").x_advance
        tot = sum(c.text_extents(s).x_advance for s in strs) + sp * (len(strs) - 1)
        if tot > maxw:
            size *= maxw / tot; c.set_font_size(size); sp = c.text_extents(" ").x_advance
            tot = sum(c.text_extents(s).x_advance for s in strs) + sp * (len(strs) - 1)
        c.save(); c.translate(cx, base_y + 40 * (1 - k)); c.rotate(-0.02)
        x = -tot / 2
        cur = [w for w in ch if w[1] - 0.03 <= t]
        for w, s in zip(ch, strs):
            c.set_font_size(size); adv = c.text_extents(s).x_advance
            active = cur and w is cur[-1]
            bump = 1 + .14 * max(0, 1 - (t - w[1]) / .15) if active and t >= w[1] else 1
            c.save(); c.translate(x + adv / 2, 0); c.scale(bump, bump)
            text(c, s, 4, 8, size, (0, 0, 0), alpha=.35 * k)
            text(c, s, 0, 0, size, hx('#FFE14D') if active else (1, 1, 1), OUT, size * .2, alpha=k)
            c.restore()
            x += adv + sp
        c.restore()


def hook(c, t):
    h = getattr(EP, 'HOOK', None)
    if not h: return
    lbl, until = h
    if t >= until: return
    k = max(pop(t, .1, .25), .02)
    a = clamp((until - t) / .25)
    c.save(); c.translate(W / 2 - 40, 520); c.scale(k, k); c.rotate(-.1)
    c.push_group()
    rrect(c, -390, -120, 780, 240, 26); fs(c, hx('#D7141A'), 12)
    c.select_font_face("Inter Black"); c.set_font_size(104)
    size = min(104, 104 * 780 / max(1, c.text_extents(lbl).x_advance))   # hook panjang otomatis mengecil
    text(c, lbl, 0, 0, size, (1, 1, 1), OUT, 14)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()


def bersambung(c, t):
    t0 = getattr(EP, 'BERSAMBUNG', None)
    if t0 is None: return
    k = pop(t, t0, .35)
    if k > .03 and t < EP.VDUR + .3:
        c.set_source_rgba(0, 0, 0, .5 * clamp((t - t0) / .3)); c.paint()
        c.save(); c.translate(W / 2 - 30, 900); c.scale(k, k); c.rotate(-.05)
        rrect(c, -380, -100, 760, 200, 24); fs(c, hx('#FFE14D'), 10)
        text(c, "BERSAMBUNG...", 0, 0, 84, OUT)
        c.restore()


def cta(c, t):
    VDUR = EP.VDUR
    cfg = getattr(EP, 'CTA', None)
    if not cfg or t < VDUR + .2: return      # CTA = None: episode membuat penutup sendiri di efek_atas
    d = t - (VDUR + .2)
    c.set_source_rgba(.04, .01, .03, min(.92, d * 4)); c.paint()
    k = max(pop(t, VDUR + .25, .35), .02)
    c.save(); c.translate(W / 2 - 30, 640); c.scale(k, k)
    rrect(c, -410, -190, 820, 380, 34); fs(c, (1, 1, 1), 10)
    text(c, cfg['baris1'], 0, -140, 46, OUT)
    text(c, cfg['baris2'], 0, -84, 52, hx('#D7141A'))
    for i, (lbl, col) in enumerate(cfg['pilihan'][:2]):
        c.save(); c.translate(-195 + i * 390, 60); c.rotate(.04 * math.sin(t * 6 + i * 2))
        rrect(c, -180, -70, 360, 140, 26); fs(c, hx(col), 8)
        c.select_font_face("Inter Black"); c.set_font_size(42)
        size = min(42, 42 * 320 / max(1, c.text_extents(lbl).x_advance))
        text(c, lbl, 0, 0, size, (1, 1, 1), OUT, 6)
        c.restore()
    c.restore()
    k2 = pop(t, VDUR + .7, .3)
    if k2 > .03:
        c.save(); c.translate(W / 2 - 30, 940); c.scale(k2, k2)
        text(c, "Tulis jawabanmu di komentar!", 0, 0, 46, (1, 1, 1), OUT, 8)
        c.restore()
    k3 = pop(t, VDUR + 1.1, .35)
    if k3 > .03 and getattr(EP, 'FOLLOW', True):
        c.save(); c.translate(W / 2 - 30, 1120); c.scale(k3, k3); c.rotate(-.03)
        rrect(c, -350, -70, 700, 140, 70); fs(c, hx('#FFE14D'), 9)
        text(c, f"FOLLOW UNTUK EP {EP.N + 1}", -42, 0, 48, OUT)
        bx = 290 + 10 * math.sin(t * 8)
        poly(c, [(bx - 22, -26), (bx + 20, 0), (bx - 22, 26)]); fs(c, OUT, 2)
        c.restore()


def watermark(c, t):
    if getattr(EP, 'WATERMARK', 1) is None: return       # video lepas (bukan seri): tanpa watermark
    c.save(); c.translate(40, 215)
    rrect(c, 0, -26, 410, 52, 26); fill(c, (0, 0, 0), .32)
    ell(c, 30, 0, 16, 16); fill(c, hx('#D8312B'), .95)
    text(c, f"{SERI} • EP {EP.N}", 56, 0, 24, (1, 1, 1), align='l', alpha=.92)
    c.restore()


# ------------------------------------------------------------ kamera tenang + zoom hentak
def camera(t, keys):
    cx, cy, z = keys(t) if callable(keys) else lib.cam_keys(keys, t)
    punch = getattr(EP, 'PUNCH', ())
    for p in punch:
        if t >= p: z *= 1 + .07 * math.exp(-7 * (t - p))
    amp = 0
    for s in punch:
        if GETAR_KAMERA and 0 <= t - s < .3: amp = max(amp, 10 * (1 - (t - s) / .3))   # guncangan kamera: MATI (zoom hentak tetap)
    return cx, cy, z, amp


def apply_cam(c, t, cam):
    cx, cy, z, amp = cam
    c.translate(W / 2 + amp * math.sin(t * 97), H / 2 + amp * math.cos(t * 73)); c.scale(z, z); c.translate(-cx, -cy)


def scene_draw(surf, c, t, sc=None):
    """Gambar adegan; saat close-up (zoom > 1,3) latar diblur, tokoh & efek tetap tajam."""
    t0, t1, fn, keys = sc or next(s for s in EP.SCENES if s[0] <= t < s[1])
    if hasattr(D, 'CAHAYA'): D.CAHAYA[0] = None          # cahaya latar diatur ulang oleh latar 3D adegan (aset_efek.atur_cahaya)
    if keys == 'split':
        fn(c, t, t0); return
    cam = camera(t, keys)
    k = clamp((cam[2] - 1.3) / .4)
    if k <= 0.01:
        c.save(); apply_cam(c, t, cam); fn(c, t, t0); c.restore(); return
    D.MODE[0] = 'bg'
    c.save(); apply_cam(c, t, cam)
    try:
        fn(c, t, t0)
    except D.StopBG:
        pass
    c.restore()
    surf.flush()
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    sm = Image.fromarray(a[:, :, :3].copy()).resize((W // 4, H // 4), Image.BILINEAR)
    bl = np.asarray(sm.filter(ImageFilter.GaussianBlur(.8 + 2.6 * k)).resize((W, H), Image.BILINEAR)).astype(np.float32)
    mix = a[:, :, :3].astype(np.float32) * (1 - k) + bl * k
    np.copyto(a[:, :, :3], np.clip(mix, 0, 255).astype(np.uint8))
    surf.mark_dirty()
    D.MODE[0] = 'fg'
    try:
        c.save(); apply_cam(c, t, cam); fn(c, t, t0); c.restore()
    finally:
        D.MODE[0] = 'full'


# ------------------------------------------------------------ satu frame
def _adegan(surf, c, t):
    """gambar adegan pada waktu t (+ crossfade TRANSISI dari adegan sebelumnya)."""
    tr = getattr(EP, 'TRANSISI', 0)                      # crossfade halus antaradegan (opsional)
    idx = next(i for i, s_ in enumerate(EP.SCENES) if s_[0] <= t < s_[1])
    if tr and idx > 0 and t - EP.SCENES[idx][0] < tr:
        s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2)
        scene_draw(s2, c2, t, EP.SCENES[idx - 1]); s2.flush()
        scene_draw(surf, c, t)
        c.set_source_surface(s2, 0, 0); c.paint_with_alpha(1 - ease((t - EP.SCENES[idx][0]) / tr))
    else:
        scene_draw(surf, c, t)


def film(surf):
    """warna sinematik (EP.FILM = True): bayangan kebiruan-teal, terang hangat, kontras kurva-S lembut, hitam sedikit diangkat."""
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    x = a[:, :, :3].astype(np.float32) / 255.0             # urutan BGR
    lum = x[:, :, 0] * .114 + x[:, :, 1] * .587 + x[:, :, 2] * .299
    sh = np.clip(1 - lum * 2, 0, 1)[..., None]; hl = np.clip(lum * 2 - 1, 0, 1)[..., None]
    x = x + sh * np.array([.035, .018, -.02], np.float32) + hl * np.array([-.03, .0, .03], np.float32)
    x = x + .12 * (x - .5) * (1 - np.abs(2 * x - 1))       # kurva-S (kontras, detail tetap)
    x = x - .05 * np.clip(x - .8, 0, 1) / .2                 # redam area sangat terang agar tidak putih menyilaukan
    np.copyto(a[:, :, :3], (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8))
    surf.mark_dirty()


def render(fi):
    t = fi / FPS
    DUR, VDUR = EP.DUR, EP.VDUR
    D.reset_tokoh()
    if hasattr(EP, 'sebelum_frame'): EP.sebelum_frame(t)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    mb = next((k for k in getattr(EP, 'MOTION_BLUR', []) if k[0] <= t < k[1]), None)   # (t0, t1[, n]) gerak cepat
    if mb:
        n = mb[2] if len(mb) > 2 else 4
        acc = None
        for j in range(n):
            ts = t - .5 / FPS + (j + .5) / (n * FPS)
            sj = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cj = cairo.Context(sj)
            _adegan(sj, cj, max(ts, 0)); sj.flush()
            a_ = np.ndarray((H, W, 4), np.uint8, sj.get_data()).astype(np.float32)
            acc = a_ if acc is None else acc + a_
        np.copyto(np.ndarray((H, W, 4), np.uint8, surf.get_data()), (acc / n + .5).astype(np.uint8)); surf.mark_dirty()
        c = cairo.Context(surf)
    else:
        _adegan(surf, c, t)
    if hasattr(EP, 'efek_bawah'): EP.efek_bawah(c, t)
    P.BLOOM = getattr(EP, 'BLOOM', 0.0 if getattr(EP, 'FILM', False) else 1.0)   # standar baru: tanpa pendaran kecuali diminta
    P.post(surf, min(t, VDUR), 0.0)
    if getattr(EP, 'FILM', False): film(surf)
    c = cairo.Context(surf)
    if hasattr(EP, 'efek_atas'): EP.efek_atas(c, t)
    hook(c, t)
    vg = EP.vignette(t) if hasattr(EP, 'vignette') else .34
    gr = cairo.RadialGradient(W / 2, H / 2, H * .32, W / 2, H / 2, H * .78)
    gr.add_color_stop_rgba(0, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, .04, vg)
    c.set_source(gr); c.paint()
    bersambung(c, t)
    captions_safe(c, t)
    cta(c, t)
    watermark(c, t)
    if t < .25: c.set_source_rgba(0, 0, 0, 1 - t / .25); c.paint()
    if t > DUR - .3: c.set_source_rgba(0, 0, 0, clamp((t - (DUR - .3)) / .3)); c.paint()
    surf.flush()
    return bytes(surf.get_data())
