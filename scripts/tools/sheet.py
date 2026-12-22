"""python3 scripts/tools/sheet.py <dir> <out.jpg> <lebar> t1 t2 ... : gabung still jadi satu lembar"""
import sys
from PIL import Image
d, o, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
im = [Image.open(f"{d}/f_{t}.jpg") for t in sys.argv[4:]]
h = int(im[0].height * w / im[0].width)
s = Image.new("RGB", (w * len(im), h))
for i, x in enumerate(im):
    s.paste(x.resize((w, h), Image.LANCZOS), (i * w, 0))
s.save(o, quality=92)
