"""Gambar panel meter (speedometer & rpm) -> gauges.png"""
import math, sys
from PIL import Image, ImageDraw, ImageFont
def make(out, font):
    S = 4; W, H = 1200 * S // 2, 600 * S // 2; im = Image.new("RGB", (W, H), (3, 3, 4)); d = ImageDraw.Draw(im); px = W / .30
    def dial(cx, n, lab, unit, red, mn):
        x0, y0 = (cx + .15) * px, H / 2; R = .058 * px
        d.ellipse([x0 - R, y0 - R, x0 + R, y0 + R], fill=(7, 7, 9))
        for i in range(n * mn + 1):
            a = math.radians(225 - 270 * i / (n * mn)); mj = i % mn == 0; r1 = R * .96; r0 = R * (.82 if mj else .89)
            c = (235, 40, 25) if i / (n * mn) >= red else (240, 235, 220)
            d.line([x0 + r0 * math.cos(a), y0 - r0 * math.sin(a), x0 + r1 * math.cos(a), y0 - r1 * math.sin(a)], fill=c, width=int((9 if mj else 4) * S / 4))
            if mj:
                f = ImageFont.truetype(font, int(R * (.155 if n > 9 or len(lab(n)) > 2 else .2))); rr = R * .66; d.text((x0 + rr * math.cos(a), y0 - rr * math.sin(a)), lab(i // mn), font=f, fill=c, anchor="mm")
        d.text((x0, y0 - R * .30), unit, font=ImageFont.truetype(font, int(R * .10)), fill=(190, 190, 185), anchor="mm")
        return x0, y0, R
    x, y, R = dial(-.072, 9, lambda i: str(i * 20), "km/h", 2, 4); d.rectangle([x - R * .30, y + R * .36, x + R * .30, y + R * .54], fill=(40, 30, 14)); d.text((x, y + R * .45), "000127", font=ImageFont.truetype(font, int(R * .14)), fill=(255, 190, 90), anchor="mm")
    dial(.072, 8, str, "x1000 rpm", 6.2 / 8, 5)
    im.resize((2400, 1200), Image.LANCZOS).save(out)
if __name__ == "__main__": make(*sys.argv[1:])
