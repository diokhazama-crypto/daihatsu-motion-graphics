"""Potong sprite karakter (green screen) -> public/avatar/{body,face}_N.png transparan.

assets/avatar/body_sheet.png : 4x2 setengah badan (variasi mulut + kedip), dipakai untuk lip-sync
assets/avatar/face_sheet.png : 4x2 close-up ekspresi (reaksi)
Semua frame disejajarkan (registrasi badan) supaya tidak "loncat" saat ganti mulut.
Jalankan: python3 scripts/prep_avatar.py
"""
import os
import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "avatar")
SCALE = 2  # upscale supaya tajam di kanvas 1080


def key(rgb):
    r, g, b = [rgb[..., i].astype(np.float32) for i in range(3)]
    spill = g - np.maximum(r, b)
    a = 1.0 - np.clip((spill - 30) / 60, 0, 1)  # hijau pekat -> 0
    g2 = np.where(spill > 0, np.maximum(r, b), g)  # buang tumpahan hijau
    out = np.stack([r, g2, b], -1)
    return out, a


def cells(img):
    h, w = img.shape[:2]
    cw, ch = w / 4, h / 2
    for row in range(2):
        for col in range(4):
            yield img[int(row * ch):int((row + 1) * ch), int(col * cw):int((col + 1) * cw)]


def shift_to(ref_mask, mask, band):
    """cari geser (dx,dy) supaya mask cocok dengan ref di area band (baris)."""
    best, bd = None, (0, 0)
    y0, y1 = band
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            m = np.roll(np.roll(mask, dy, 0), dx, 1)
            e = np.abs(m[y0:y1] - ref_mask[y0:y1]).sum()
            if best is None or e < best:
                best, bd = e, (dx, dy)
    return bd


def process(sheet, prefix, band):
    img = np.array(Image.open(os.path.join(ROOT, "assets", "avatar", sheet)).convert("RGB"))
    cs = list(cells(img))
    hh = min(c.shape[0] for c in cs)
    ww = min(c.shape[1] for c in cs)
    cs = [c[:hh, :ww] for c in cs]
    keyed = [key(c) for c in cs]
    ref = keyed[0][1]
    for i, (rgb, a) in enumerate(keyed):
        dx, dy = (0, 0) if i == 0 else shift_to(ref, a, (int(hh * band[0]), int(hh * band[1])))
        rgb = np.roll(np.roll(rgb, dy, 0), dx, 1)
        a = np.roll(np.roll(a, dy, 0), dx, 1)
        # tepi: kikis 1px & hilangkan pinggiran kuning/hijau
        edge = np.array(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))) / 255.0
        rim = (a > 0) & (edge < 0.99)
        rgb[..., 1] = np.where(rim, np.minimum(rgb[..., 1], (rgb[..., 0] + rgb[..., 2]) / 2 + 10), rgb[..., 1])
        a = np.minimum(a, np.array(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))) / 255.0)
        # potong tepi bawah lurus (badan terpotong frame) & bersihkan sisa tepi sel
        a[-4:] = 0
        a[:, :3] = 0
        a[:, -3:] = 0
        rgba = np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8)
        im = Image.fromarray(rgba, "RGBA")
        im = im.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        im.save(os.path.join(OUT, f"{prefix}_{i}.png"))
        print(prefix, i, "shift", dx, dy)
    return ww * SCALE, hh * SCALE


def ellipse_mask(w, h, cx, cy, rx, ry, feather):
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    return np.clip((1 - d) * feather, 0, 1)


def composite_mouths():
    """Badan tetap body_0; hanya mulut (dan mata utk kedip) yang ditukar -> tidak berkedip-kedip."""
    load = lambda i: np.array(Image.open(os.path.join(OUT, f"body_{i}.png"))).astype(np.float32)
    base = load(0)
    h, w = base.shape[:2]
    mouth = ellipse_mask(w, h, 457, 345, 78, 48, 3.0)[..., None]
    eyes = ellipse_mask(w, h, 452, 238, 120, 42, 3.0)[..., None]
    closed = load(7)
    for i in range(7):
        m = base * (1 - mouth) + load(i) * mouth
        Image.fromarray(m.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, f"talk_{i}.png"))
        b = m * (1 - eyes) + closed * eyes
        Image.fromarray(b.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, f"blink_{i}.png"))
    print("talk_0..6 & blink_0..6 dibuat")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    print("body", process("body_sheet.png", "body", (0.55, 0.98)))  # sejajarkan pakai badan
    print("face", process("face_sheet.png", "face", (0.80, 0.98)))
    composite_mouths()
