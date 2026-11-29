"""Rig karakter dengan tangan (bahu - siku - pergelangan) dari part green screen.

assets/rig/body.png   badan tanpa lengan
assets/rig/arms.png   2 lengan atas (dengan lengan baju) + 2 lengan bawah
assets/rig/hands.png  16 pose telapak (8 pasang)
Mulut & mata (lip-sync/kedip) diambil dari sprite lama public/avatar/talk_*.png / blink_0.png,
diskalakan ke wajah badan baru dan warna kulitnya disamakan -> ditempel sebagai patch.
Output: public/rig/*.png + src/rig.json
Jalankan: python3 scripts/prep_avatar.py && python3 scripts/prep_rig.py
"""
import json
import os
from collections import deque

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "assets", "rig")
OUT = os.path.join(ROOT, "public", "rig")

# titik di badan (piksel body.png)
SHOULDER_A = (246, 730)  # sendi bahu kiri layar (pusat putar lengan baju)
SHOULDER_B = (840, 730)  # sendi bahu kanan layar
# lengan baju bawaan badan dihapus (diganti lengan baju part yang ikut berputar):
# garis jahitan bahu kiri dari (262,665) ke (300,900); kanan dicerminkan
SEAM_L = ((262, 662), (302, 905))
SEAM_R = ((824, 662), (786, 905))
ARM_SX, ARM_SY = 0.82, 0.92  # proporsi lengan terhadap badan (lebar, panjang)
FORE_TAPER = (1.0, 1.0)  # (lengan bawah sudah mengecil alami)
UPPER_STRETCH = 2.3  # kulit lengan atas di bawah lengan baju dipanjangkan -> siku di dekat pinggang
HAND_BOOST = 1.16  # telapak sedikit lebih besar dari pergelangan (anatomi)
FACE_EYES = ((480, 330), (606, 330))  # pusat mata di body.png
OLD_EYES = ((402, 242), (502, 242))  # pusat mata di sprite lama (talk_*.png, 886px)
MOUTH = (544, 452)

# nama pose telapak (urutan komponen dari kiri-atas), sisi: A = lengan kiri layar, B = kanan layar
HAND_NAMES = {
    "point": (7, 6), "palm": (0, 1), "palmup": (4, 5), "fist": (2, 3),
    "thumb": (10, 11), "ok": (8, 9), "relax": (12, 13),
}
HANDS_WRIST_TOP = {12, 13}


def key(path):
    im = np.array(Image.open(path).convert("RGB")).astype(np.float32)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    spill = g - np.maximum(r, b)
    a = 1 - np.clip((spill - 30) / 60, 0, 1)
    edge = np.array(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))) / 255.0
    rim = (a > 0) & (edge < 0.99)
    g2 = np.where(spill > 0, np.maximum(r, b), g)
    g2 = np.where(rim, np.minimum(g2, (r + b) / 2 + 10), g2)
    rgb = np.stack([r, g2, b], -1)
    a = np.minimum(a, np.array(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))) / 255.0)
    return rgb, a


def components(a, min_px=2000):
    m = a > 0.5
    h, w = m.shape
    lab = np.zeros((h, w), np.int32)
    out = []
    n = 0
    for y in range(0, h, 4):
        for x in range(0, w, 4):
            if m[y, x] and not lab[y, x]:
                n += 1
                q = deque([(y, x)])
                lab[y, x] = n
                cnt = 0
                x0, y0, x1, y1 = x, y, x, y
                while q:
                    cy, cx = q.popleft()
                    cnt += 1
                    x0, y0, x1, y1 = min(x0, cx), min(y0, cy), max(x1, cx), max(y1, cy)
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < h and 0 <= nx < w and m[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n
                            q.append((ny, nx))
                if cnt > min_px:
                    out.append((x0, y0, x1 + 1, y1 + 1, n))
    return out, lab


def save_part(rgb, a, box, lab, n, name, pad=6):
    x0, y0, x1, y1 = box
    x0, y0 = max(0, x0 - pad), max(0, y0 - pad)
    x1, y1 = min(a.shape[1], x1 + pad), min(a.shape[0], y1 + pad)
    aa = a[y0:y1, x0:x1] * (lab[y0:y1, x0:x1] == n)
    aa = np.array(Image.fromarray((aa * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))) / 255.0
    rgba = np.dstack([rgb[y0:y1, x0:x1], aa * 255]).clip(0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, name + ".png"))
    return aa


def row_center(aa, y):
    xs = np.nonzero(aa[y] > 0.5)[0]
    return (xs[0] + xs[-1]) / 2, xs[-1] - xs[0]


def load_rgba(name):
    return np.array(Image.open(os.path.join(OUT, name + ".png"))).astype(np.float32)


def save_rgba(arr, name):
    Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGBA").save(os.path.join(OUT, name + ".png"))


def arms():
    """lengan atas dipisah jadi kulit + lengan baju; lengan bawah diskalakan supaya
    lebarnya sama dengan ujung lengan atas & pusat lingkaran siku berimpit (sambungan rapi)."""
    rgb, a = key(os.path.join(SRC, "arms.png"))
    comps, lab = components(a)
    comps.sort(key=lambda c: (c[1] > 550, c[0]))  # baris atas dulu, lalu kiri->kanan
    meta = {}
    for side in "AB":
        i = "AB".index(side)
        # --- lengan atas
        x0, y0, x1, y1, n = comps[i]
        aa = save_part(rgb, a, (x0, y0, x1, y1), lab, n, f"upper{side}")
        arr = load_rgba(f"upper{side}")
        r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
        sleeve = (b > r + 12).astype(np.float32)
        sleeve = np.array(Image.fromarray((sleeve * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))) / 255.0
        sl = arr.copy()
        sl[..., 3] *= sleeve
        save_rgba(sl, f"sleeve{side}")
        sk = arr.copy()
        sk[..., 3] *= (1 - sleeve * 0.0)  # kulit utuh (lengan baju digambar di atasnya)
        save_rgba(sk, f"upperSkin{side}")
        h, w = aa.shape
        rows = np.nonzero(aa.max(1) > 0.5)[0]
        top, bot = rows[0], rows[-1]
        cx_bot, wb = row_center(aa, bot - 45)
        cx_top, _ = row_center(aa, top + 70)
        pivot = (cx_top, top + 70)
        end = (cx_bot, bot - wb / 2)
        meta[f"upper{side}"] = {"w": w, "h": h, "pivot": [float(pivot[0]), float(pivot[1])], "end": [float(end[0]), float(end[1])]}
        # --- lengan bawah
        x0, y0, x1, y1, n = comps[2 + i]
        aa = save_part(rgb, a, (x0, y0, x1, y1), lab, n, f"fore{side}")
        h, w = aa.shape
        rows = np.nonzero(aa.max(1) > 0.5)[0]
        top, bot = rows[0], rows[-1]
        # taper: tiap baris dipersempit (di sekitar garis tengah) dari FORE_TAPER[0] di siku ke [1] di pergelangan
        arr = load_rgba(f"fore{side}")
        tap = arr.copy() * 0
        for y in range(arr.shape[0]):
            xs = np.nonzero(arr[y, :, 3] > 10)[0]
            if len(xs) < 2:
                continue
            c = (xs[0] + xs[-1]) / 2
            k = FORE_TAPER[0] + (FORE_TAPER[1] - FORE_TAPER[0]) * np.clip((y - top) / (bot - top), 0, 1)
            src_x = c + (np.arange(arr.shape[1]) - c) / k
            av = np.interp(src_x, np.arange(arr.shape[1]), arr[y, :, 3], left=0, right=0)
            tap[y, :, 3] = av
            for ch in range(3):
                pm = np.interp(src_x, np.arange(arr.shape[1]), arr[y, :, ch] * arr[y, :, 3], left=0, right=0)
                tap[y, :, ch] = np.where(av > 0.5, pm / np.maximum(av, 1e-3), 0)
        save_rgba(tap, f"fore{side}")
        aa = tap[..., 3] / 255.0
        cx_t, wt = row_center(aa, top + 45)
        cx_b, ww = row_center(aa, bot - 40)
        sF = wb / wt
        pivot = (cx_t, top + wt / 2)
        end = (cx_b, bot - 34)
        arr = load_rgba(f"fore{side}")
        m = (arr[..., 3] > 240)
        m[: int(bot - 70)] = False
        meta[f"fore{side}"] = {"w": w, "h": h, "pivot": [float(pivot[0]), float(pivot[1])], "end": [float(end[0]), float(end[1])],
                               "scale": round(float(sF), 4), "wristW": float(ww * sF * ARM_SX),
                               "wristColor": [float(arr[..., c][m].mean()) for c in range(3)]}
    return meta


def hands(fore):
    """tiap telapak: skala sendiri supaya pas lebar pergelangan, warna disamakan dgn lengan bawah,
    pangkal pergelangan dipudarkan supaya menyatu."""
    rgb, a = key(os.path.join(SRC, "hands.png"))
    comps, lab = components(a)
    comps.sort(key=lambda c: (c[1] > 450, c[0]))
    order = [6, 7, 0, 1, 4, 5, 2, 3, 10, 11, 8, 9, 12, 13, 14, 15]
    by_idx = dict(zip(order, comps))
    meta = {}
    for name, pair in HAND_NAMES.items():
        for side, idx in zip("AB", pair):
            x0, y0, x1, y1, n = by_idx[idx]
            fname = f"hand_{name}_{side}"
            aa = save_part(rgb, a, (x0, y0, x1, y1), lab, n, fname)
            arr = load_rgba(fname)
            rows = np.nonzero(aa.max(1) > 0.5)[0]
            H = arr.shape[0]
            yy = np.arange(H)[:, None]
            if idx in HANDS_WRIST_TOP:
                edge = rows[0]
                cx, ww = row_center(aa, edge + 18)
                wrist = (cx, edge + ww * 0.4)
                stub = "up"
                dist = yy - edge
            else:
                edge = rows[-1]
                cx, ww = row_center(aa, edge - 18)
                wrist = (cx, edge - ww * 0.4)
                stub = "down"
                dist = edge - yy
            tgt = np.array(fore[f"fore{side}"]["wristColor"])
            near = (arr[..., 3] > 240) & (dist < 60) & (dist > 6)
            cur = np.array([arr[..., c][near].mean() for c in range(3)])
            arr[..., :3] += (tgt - cur)[None, None, :] * 1.0
            ramp = np.clip((dist - 2) / 40.0, 0, 1) ** 1.3
            # di zona pudar, sisi pangkal telapak dipersempit (tetap di dalam lebar lengan -> tanpa serat di tepi)
            xx = np.arange(arr.shape[1])[None, :]
            half = ww / 2.0
            sidem = np.clip((half * (0.78 + 0.22 * ramp) - np.abs(xx - cx)) / 4.0, 0, 1)
            arr[..., 3] *= np.where(ramp < 1, ramp * sidem, 1.0)
            arr = bleed_rgb(arr)
            save_rgba(arr, fname)
            meta[f"{name}_{side}"] = {"w": arr.shape[1], "h": H, "wrist": [float(wrist[0]), float(wrist[1])], "stub": stub,
                                      "scale": round(float(fore[f"fore{side}"]["wristW"] / ww * HAND_BOOST), 4)}
    return meta


def recenter_rows(arr, width):
    """luruskan: tiap baris digeser supaya pusat kulitnya di tengah kanvas selebar `width`."""
    out = np.zeros((arr.shape[0], width, 4), np.float32)
    xs_src = np.arange(arr.shape[1])
    for y in range(arr.shape[0]):
        xs = np.nonzero(arr[y, :, 3] > 60)[0]
        if len(xs) < 2:
            continue
        c = (xs[0] + xs[-1]) / 2
        src = np.arange(width) - width / 2 + c
        a = np.interp(src, xs_src, arr[y, :, 3], left=0, right=0)
        out[y, :, 3] = a
        for ch in range(3):  # premultiplied: warna tepi tidak tercampur hitam
            pm = np.interp(src, xs_src, arr[y, :, ch] * arr[y, :, 3], left=0, right=0)
            out[y, :, ch] = np.where(a > 0.5, pm / np.maximum(a, 1e-3), 0)
    return out


def bleed_rgb(arr, iters=6):
    """isi warna piksel transparan dengan warna tetangga terdekat (cegah tepi gelap saat diskalakan)."""
    rgb = arr[..., :3].copy()
    known = arr[..., 3] > 200
    for _ in range(iters):
        acc = np.zeros_like(rgb)
        cnt = np.zeros(known.shape, np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            k = np.roll(np.roll(known, dy, 0), dx, 1)
            acc += np.roll(np.roll(rgb, dy, 0), dx, 1) * k[..., None]
            cnt += k
        fill = (~known) & (cnt > 0)
        rgb[fill] = acc[fill] / cnt[fill][:, None]
        known = known | fill
    out = arr.copy()
    out[..., :3] = np.where((arr[..., 3] > 200)[..., None], arr[..., :3], rgb)
    return out


def arm_texture(side, meta):
    """kulit lengan atas (di bawah lengan baju) + lengan bawah -> satu tekstur lengan lurus utuh,
    lalu diskalakan (ARM_SX, ARM_SY). Di video tekstur ini dibengkokkan per irisan (bendy bone)."""
    up = load_rgba(f"upper{side}")
    sl = load_rgba(f"sleeve{side}")[..., 3]
    fo = load_rgba(f"fore{side}")
    um, fm = meta[f"upper{side}"], meta[f"fore{side}"]
    cx = int(round(um["end"][0]))
    hem = int(np.nonzero(sl[:, cx] > 128)[0][-1])  # ujung lengan baju di garis tengah
    ua = up[..., 3]
    rows = np.nonzero(ua.max(1) > 128)[0]
    bot_u = rows[-1]
    _, wb = row_center(ua / 255.0, bot_u - 45)
    cut_u = int(bot_u - wb * 0.6)
    U = up[hem + 4:cut_u].copy()
    PRE = 70  # baris kulit tambahan ke dalam lengan baju (tertutup lengan baju)
    U = np.concatenate([np.repeat(U[:1], PRE, 0), U], 0)
    # lengan bawah diskalakan sF supaya lebarnya sama
    sF = fm["scale"]
    foS = np.array(Image.fromarray(bleed_rgb(fo).clip(0, 255).astype(np.uint8), "RGBA").resize(
        (round(fo.shape[1] * sF), round(fo.shape[0] * sF)), Image.LANCZOS)).astype(np.float32)
    fa = foS[..., 3]
    frows = np.nonzero(fa.max(1) > 128)[0]
    top_f = frows[0]
    _, wt = row_center(fa / 255.0, top_f + 45)
    cut_f = int(top_f + wt * 0.6)
    F = foS[cut_f:frows[-1] + 1].copy()
    W = int(max(U.shape[1], F.shape[1]) + 20)
    U = bleed_rgb(recenter_rows(bleed_rgb(U), W))
    F = bleed_rgb(recenter_rows(bleed_rgb(F), W))
    # panjangkan kulit lengan atas (warna rata -> aman diregang), ujung siku tetap
    k0 = 40
    body_u = U[:-k0]
    newh = int(round(body_u.shape[0] * UPPER_STRETCH))
    body_u = np.array(Image.fromarray(body_u.clip(0, 255).astype(np.uint8), "RGBA").resize((W, newh), Image.LANCZOS)).astype(np.float32)
    U = np.concatenate([body_u, U[-k0:]], 0)
    k = 24
    t = np.linspace(0, 1, k)[:, None, None]
    T = np.concatenate([U[:-k], U[-k:] * (1 - t) + F[:k] * t, F[k:]], 0)
    # pangkal (di lengan baju) dipudarkan sedikit

    yE = U.shape[0] - k / 2  # pusat siku (koordinat tekstur, sebelum skala)
    yW = (U.shape[0] - k) + (fm["end"][1] * sF - cut_f)  # titik pergelangan
    start = (hem + 4 - PRE * UPPER_STRETCH) - um["pivot"][1]  # jarak sendi bahu -> awal tekstur
    T = bleed_rgb(T)
    img = Image.fromarray(T.clip(0, 255).astype(np.uint8), "RGBA")
    img = img.resize((round(W * ARM_SX), round(T.shape[0] * ARM_SY)), Image.LANCZOS)
    img.save(os.path.join(OUT, f"arm{side}.png"))
    meta[f"arm{side}"] = {"w": img.width, "h": img.height, "start": float(start * ARM_SY),
                          "elbow": float(yE * ARM_SY), "wrist": float(yW * ARM_SY),
                          "elbowW": float(wb * ARM_SX)}


def face_patches():
    """mulut (talk_0..6) & mata tertutup dari sprite lama -> patch untuk body.png."""
    body = np.array(Image.open(os.path.join(OUT, "body.png"))).astype(np.float32)
    (ex0, ey0), (ex1, ey1) = FACE_EYES
    (ox0, oy0), (ox1, oy1) = OLD_EYES
    s = (ex1 - ex0) / (ox1 - ox0)
    bx, by = (ex0 + ex1) / 2, (ey0 + ey1) / 2
    ox, oy = (ox0 + ox1) / 2, (oy0 + oy1) / 2
    H, W = body.shape[:2]

    def place(path):
        im = Image.open(path)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        canvas = Image.new("RGBA", (W, H))
        canvas.paste(im, (round(bx - ox * s), round(by - oy * s)))
        return np.array(canvas).astype(np.float32)

    yy, xx = np.mgrid[0:H, 0:W]

    def ell(cx, cy, rx, ry, feather=3.0):
        d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        return np.clip((1 - d) * feather, 0, 1)

    def match(src, mask):
        ring = (mask > 0.05) & (mask < 0.6) & (src[..., 3] > 200) & (body[..., 3] > 200)
        out = src.copy()
        for c in range(3):
            out[..., c] += body[..., c][ring].mean() - src[..., c][ring].mean()
        return out

    meta = {}
    crop = lambda m: (int(np.nonzero(m.max(0) > 0)[0][0]), int(np.nonzero(m.max(1) > 0)[0][0]),
                      int(np.nonzero(m.max(0) > 0)[0][-1]) + 1, int(np.nonzero(m.max(1) > 0)[0][-1]) + 1)
    mouth_m = ell(MOUTH[0], MOUTH[1] - 4, 104, 64)
    for i in range(7):
        src = match(place(os.path.join(ROOT, "public", "avatar", f"talk_{i}.png")), mouth_m)
        x0, y0, x1, y1 = crop(mouth_m)
        rgba = np.dstack([src[y0:y1, x0:x1, :3], mouth_m[y0:y1, x0:x1] * 255]).clip(0, 255).astype(np.uint8)
        Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, f"mouth_{i}.png"))
        meta["mouth"] = [x0, y0]
    # kelopak mata tertutup digambar langsung di wajah baru (warna kulit sekitar mata + garis bulu mata)
    from PIL import ImageDraw
    lid = Image.new("RGBA", (W, H))
    for (cx, cy) in FACE_EYES:
        skin = body[int(cy + 54):int(cy + 64), int(cx - 25):int(cx + 25), :3].reshape(-1, 3).mean(0)
        top, bot = skin * 0.93, skin
        m = ell(cx, cy + 2, 60, 42, 5.0)
        t = np.clip((yy - (cy - 40)) / 84, 0, 1)[..., None]
        col = top * (1 - t) + bot * t
        layer = np.dstack([col, m * 255]).astype(np.uint8)
        lid = Image.alpha_composite(lid, Image.fromarray(layer, "RGBA"))
        d = ImageDraw.Draw(lid)
        d.arc([cx - 44, cy - 30, cx + 44, cy + 18], 18, 162, fill=(45, 28, 22, 255), width=7)
    lid = lid.filter(ImageFilter.GaussianBlur(0.8))
    la = np.array(lid)
    x0, y0, x1, y1 = crop(la[..., 3].astype(np.float32))
    Image.fromarray(la[y0:y1, x0:x1], "RGBA").save(os.path.join(OUT, "eyes_closed.png"))
    meta["eyes"] = [x0, y0]
    return meta


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rgb, a = key(os.path.join(SRC, "body.png"))
    a[-3:] = 0
    # hapus lengan baju bawaan badan (di luar garis jahitan bahu), tepi dihaluskan
    H, W = a.shape
    yy, xx = np.mgrid[0:H, 0:W]
    for (x0, y0), (x1, y1), left in ((*SEAM_L, True), (*SEAM_R, False)):
        sx = x0 + (yy - y0) * (x1 - x0) / (y1 - y0)
        inside = (yy >= y0 - 30) & (yy <= y1 + 25)
        d = (sx - xx) if left else (xx - sx)  # >0 = di luar garis (lengan baju)
        a = np.where(inside, a * np.clip(1 - (d + 1.5) / 3, 0, 1), a)
    Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8), "RGBA").save(os.path.join(OUT, "body.png"))
    am = arms()
    hm = hands(am)
    for sd in "AB":
        arm_texture(sd, am)
    fm = face_patches()
    rig = {"body": {"w": a.shape[1], "h": a.shape[0]}, "shoulderA": SHOULDER_A, "shoulderB": SHOULDER_B,
           "armSX": ARM_SX, "armSY": ARM_SY,
           "parts": am, "hands": hm, "face": fm}
    json.dump(rig, open(os.path.join(ROOT, "src", "rig.json"), "w"), indent=1)
    print("rig ok", {k: v.get("scale") for k, v in am.items()}, sorted({v["scale"] for v in hm.values()}))
