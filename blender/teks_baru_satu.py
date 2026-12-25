"""python3 teks_baru_satu.py <folder>: subtitle besar di area aman TikTok -> adegan_1..4.jpg"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts/Inter-900.ttf')
for i, L in enumerate(([('Dio! Mana', 0), ('closing-mu?!', 1)], [('Siap, Pak!', 1)], [('Saya ambil', 0), ('satu!', 1)], [('Baru satu?!', 1)]), 1):
    a = Image.open(f'{D}/s{i}.png').convert('RGB'); W, H = a.size; d = ImageDraw.Draw(a); f = ImageFont.truetype(F, round(W*.092)); y = H*.735-(len(L)-1)*W*.05
    for t, k in L: d.text((W*.475, y), t, font=f, anchor='mm', fill='#FFD52E' if k else 'white', stroke_width=round(W*.011), stroke_fill='#111318'); y += W*.105
    a.save(f'{D}/adegan_{i}.jpg', quality=93)
