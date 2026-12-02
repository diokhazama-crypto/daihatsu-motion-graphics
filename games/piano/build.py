"""Gabungkan Piano Ajaib (gambar + lagu + suara + huruf) jadi satu file: ../piano-ajaib-enci.html"""
import base64, glob, io, json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

def webp(p):
    b = io.BytesIO()
    Image.open(p).save(b, 'WEBP', quality=88, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()

spr = {p: webp(p) for p in sorted(glob.glob('img/*.png'))}
for f in glob.glob('songs/*.mp3'):
    spr[f] = 'data:audio/mpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
meta = json.load(open('songs/lagu1.json')) if os.path.exists('songs/lagu1.json') else None
vidx = json.load(open('voice/index.json'))
vox = {k: 'data:audio/mpeg;base64,' + base64.b64encode(open('voice/' + f, 'rb').read()).decode() for k, f in vidx.items()}
font = base64.b64encode(open('../pahlawan-bertahan/fonts/baloo2.woff2', 'rb').read()).decode()

html = open('index.html').read()
html = html.replace('url("../pahlawan-bertahan/fonts/baloo2.woff2")', f'url("data:font/woff2;base64,{font}")')
head = '<script>window.SPR=' + json.dumps(spr) + ';window.VOX=' + json.dumps(vox) + ';window.SONGMETA=' + json.dumps(meta) + ';</script>\n'
html = html.replace('<script>\n// ================== data', head + '<script>\n// ================== data', 1)
out = os.path.join(HERE, '..', 'piano-ajaib-enci.html')
open(out, 'w').write(html)
print('ok', round(len(html) / 1e6, 2), 'MB')
