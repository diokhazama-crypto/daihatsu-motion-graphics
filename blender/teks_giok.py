"""teks besar bergaya judul Shorts: python teks_giok.py masuk.png keluar.png BARIS1 BARIS2"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
a, b, s1, s2 = sys.argv[1:5]; im = Image.open(a).convert('RGB'); W, H = im.size; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/Inter-900.ttf'); y = H*.735
for s, c in ((s1, ('#FFF9E8', '#FFF1D0')), (s2, ('#FFC46A', '#FF6A2A'))):
    z = int(W*.150); f = ImageFont.truetype(F, z)
    while f.getlength(s) > W*.86: z -= 2; f = ImageFont.truetype(F, z)
    x = (W-f.getlength(s))/2; d = ImageDraw.Draw(im); d.text((x, y+z*.07), s, font=f, fill='#0B0D10', stroke_width=int(z*.13), stroke_fill='#0B0D10'); d.text((x, y), s, font=f, fill='#0B0D10', stroke_width=int(z*.13), stroke_fill='#0B0D10')
    m = Image.new('L', im.size); ImageDraw.Draw(m).text((x, y), s, font=f, fill=255); g = Image.new('RGB', (1, 2)); [g.putpixel((0, i), tuple(int(c[i][j:j+2], 16) for j in (1, 3, 5))) for i in (0, 1)]; l = Image.new('RGB', im.size); l.paste(g.resize((W, z), Image.BILINEAR), (0, int(y+z*.12))); im.paste(l, (0, 0), m); y += z*1.08
im.save(b)
