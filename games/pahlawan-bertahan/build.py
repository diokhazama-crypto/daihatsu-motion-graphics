"""Gabungkan index.html + semua gambar di img/ menjadi satu file: ../super-enci.html"""
import base64, glob, json, re, os, io
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
html = open('index.html').read()
def webp(f):
    b = io.BytesIO(); Image.open(f).save(b, 'WEBP', quality=86, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
spr = {f: webp(f) for f in glob.glob('img/**/*.png', recursive=True)}
html = re.sub(r'src="(img/[^"]+)"', lambda m: f'src="{spr[m.group(1)]}"', html)
html = html.replace('const load = s => { const i = new Image(); i.src = s; return i; };',
                    'const load = s => { const i = new Image(); i.src = SPR[s] || s; return i; };')
html = html.replace('<script>', '<script>const SPR=' + json.dumps({k: v for k, v in spr.items()}) + ';</script>\n<script>', 1)
for f in glob.glob('fonts/*.woff2'):
    html = html.replace(f'url("{f}")', 'url("data:font/woff2;base64,' + base64.b64encode(open(f, 'rb').read()).decode() + '")')
open('../super-enci.html', 'w').write(html)
print('ok', round(len(html) / 1e6, 1), 'MB')
