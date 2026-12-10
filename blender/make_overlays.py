"""Buat PNG transparan 1080x1920 untuk tiap segmen caption (captions.json -> overlays/).
Butuh Pillow:  pip install pillow   lalu   python3 make_overlays.py"""
import json, os, re
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
YEL, DARK, WHITE, GREY = (255, 214, 10, 255), (22, 20, 18, 225), (255, 255, 255, 255), (150, 150, 150, 255)
F = lambda size, xb=False: ImageFont.truetype(os.path.join(HERE, "fonts", "Inter-ExtraBold.otf" if xb else "Inter-Bold.otf"), size)

def tokens(line):
    """'a [b] {c}' -> [(teks, gaya)] dengan gaya n=normal, y=kuning, g=abu-abu."""
    out = []
    for m in re.finditer(r"\[([^\]]+)\]|\{([^}]+)\}|([^\[{]+)", line):
        if m.group(1): out.append((m.group(1), "y"))
        elif m.group(2): out.append((m.group(2), "g"))
        elif m.group(3).strip(): out.append((m.group(3).strip(), "n"))
    return out

def rrect(d, box, r, fill): d.rounded_rectangle(box, r, fill=fill)

def caption(d, text, y_first=1260, size=52, gap=84):
    f = F(size)
    for i, line in enumerate(text.split("\n")):
        tk = tokens(line); sp = size*0.28; pad = 14
        widths = [d.textlength(t, font=f) for t, _ in tk]
        total = sum(widths) + sp*(len(tk)-1)
        x = W/2 - total/2; cy = y_first + i*gap
        rrect(d, (x-22, cy-size*0.78, x+total+22, cy+size*0.78), 16, DARK)
        for (t, st), w in zip(tk, widths):
            if st == "y":
                rrect(d, (x-pad*0.6, cy-size*0.66, x+w+pad*0.6, cy+size*0.66), 12, YEL)
            d.text((x, cy), t, font=f, anchor="lm", fill=(0, 0, 0, 255) if st == "y" else GREY if st == "g" else WHITE)
            x += w + sp

def chip(d, text, cx, cy, size=30):
    f = F(size); w = d.textlength(text, font=f)
    rrect(d, (cx-w/2-20, cy-size*0.85, cx+w/2+20, cy+size*0.85), size, YEL)
    d.text((cx, cy), text, font=f, anchor="mm", fill=(0, 0, 0, 255))

def tag(d, text):
    f = F(24); w = d.textlength(" ".join(text), font=f)
    rrect(d, (45, 1140, 45+w+40, 1176), 18, YEL)
    d.text((65, 1158), " ".join(text), font=f, anchor="lm", fill=(0, 0, 0, 255))

def badge(d, a, b):
    f = F(32); wa, wb = d.textlength(a, font=f), d.textlength(b, font=f)
    x1 = 1038; x0 = x1 - (wa + wb + 110); y0, y1 = 474, 540
    rrect(d, (x0, y0, x1, y1), 33, DARK)
    cx = x0 + 34; d.regular_polygon((cx, 507, 18), 6, fill=YEL)
    d.regular_polygon((cx, 507, 9), 6, fill=(40, 34, 20, 255))
    d.text((x0 + 62, 507), a, font=f, anchor="lm", fill=WHITE)
    bx = x0 + 70 + wa
    rrect(d, (bx, 486, bx + wb + 16, 528), 10, YEL)
    d.text((bx + 8, 507), b, font=f, anchor="lm", fill=(0, 0, 0, 255))

def top_title(d, lines):
    f = F(56, True)
    for i, line in enumerate(lines):
        x = 54
        for t, st in tokens(line):
            d.text((x, 205 + i*64), t, font=f, anchor="lm", fill=YEL if st == "y" else WHITE,
                   stroke_width=3, stroke_fill=(0, 0, 0, 120))
            x += d.textlength(t + " ", font=f)

def big(d, lines):
    f = F(96, True)
    for i, line in enumerate(lines):
        tk = tokens(line); widths = [d.textlength(t, font=f) for t, _ in tk]
        x = W/2 - (sum(widths) + 26*(len(tk)-1))/2; cy = 620 + i*130
        for (t, st), w in zip(tk, widths):
            if st == "y":
                rrect(d, (x-14, cy-62, x+w+14, cy+62), 18, YEL)
                d.text((x, cy), t, font=f, anchor="lm", fill=(0, 0, 0, 255))
            else:
                d.text((x, cy), t, font=f, anchor="lm", fill=WHITE, stroke_width=7, stroke_fill=(20, 18, 16, 255))
            x += w + 26

def panel(d, p):
    if "dots" in p:
        rrect(d, (75, 189, 999, 450), 24, DARK)
        d.text((117, 252), p["title"], font=F(52, True), anchor="lm", fill=YEL)
        on, tot = p["dots"]
        for i in range(tot):
            cx, cy = 135 + i*74, 336
            d.ellipse((cx-26, cy-26, cx+26, cy+26), outline=YEL if i < on else GREY, width=5)
            if i < on: d.ellipse((cx-13, cy-13, cx+13, cy+13), fill=YEL)
        d.text((117, 410), p["sub"], font=F(36), anchor="lm", fill=WHITE)
    else:
        rrect(d, (81, 189, 996, 375), 24, DARK)
        for i, line in enumerate(p["text"]):
            d.text((117, 245 + i*68), line, font=F(50, True), anchor="lm", fill=YEL)

def main():
    cfg = json.load(open(os.path.join(HERE, "captions.json"), encoding="utf-8"))
    od = os.path.join(HERE, "overlays"); os.makedirs(od, exist_ok=True)
    for fn in os.listdir(od):
        if fn.endswith(".png"): os.remove(os.path.join(od, fn))
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); badge(d, *cfg["badge"])
    im.save(os.path.join(od, "badge.png"))
    for i, s in enumerate(cfg["segments"]):
        im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
        if not s.get("no_tag"): tag(d, cfg["tag"])
        if "top" in s: top_title(d, s["top"])
        if "big" in s: big(d, s["big"])
        if "panel" in s: panel(d, s["panel"])
        for lab in s.get("labels", []): chip(d, *lab)
        caption(d, s["cap"])
        im.save(os.path.join(od, f"seg{i:02d}.png"))
    print(f"{len(cfg['segments'])} overlay dibuat di {od}")

if __name__ == "__main__":
    main()
