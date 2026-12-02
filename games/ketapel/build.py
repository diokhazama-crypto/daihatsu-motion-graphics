"""Gabungkan kode + Three.js + Matter.js + gambar + huruf menjadi satu file: ../ketapel-super-enci.html
Cara pakai:  npm install   (sekali)  lalu  python3 build.py"""
import base64, glob, io, json, os, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, '..', 'pahlawan-bertahan')
os.chdir(HERE)

# 1) bundel JavaScript (Three.js + Matter.js ikut di dalamnya)
os.makedirs('dist', exist_ok=True)
subprocess.run(['node_modules/.bin/esbuild', 'src/main.js', '--bundle', '--minify', '--format=iife', '--target=es2020',
                '--outfile=dist/game.js', '--log-level=warning'], check=True)
js = open('dist/game.js').read().replace('</script', '<\\/script')

# 2) gambar yang dipakai game (dikompres WebP)
wanted = []
for h in ['gadis', 'ungu', 'putih', 'oranye', 'pink']:
    wanted += [f'img/{h}_{p}.png' for p in ['idle', 'happy', 'jump', 'dizzy', 'win']]
wanted += [f'img/item/item{n}.png' for n in (19, 3, 11)]
wanted += [f'img/musuh/idle{i}.png' for i in range(1, 5)] + ['img/musuh/kalah1.png', 'img/musuh/kalah6.png', 'img/musuh2/prof_serang.png']
for k in ['roket', 'ninja', 'robo', 'listrik']:
    wanted += [f'img/musuh2/{k}_{p}.png' for p in ['idle', 'serang', 'kalah']]
wanted += [f'img/gugu/idle{i}.png' for i in range(1, 5)] + ['img/gugu/hit1.png', 'img/gugu/hit2.png', 'img/gugu/kalah1.png'] + [f'img/gugu/serang{i}.png' for i in range(1, 7)]

def webp(path):
    b = io.BytesIO(); Image.open(os.path.join(ASSET, path)).save(b, 'WEBP', quality=86, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
spr = {p: webp(p) for p in wanted}

# 3) rakit HTML
html = open('index.html').read()
font = base64.b64encode(open(os.path.join(ASSET, 'fonts', 'baloo2.woff2'), 'rb').read()).decode()
html = html.replace('url("../pahlawan-bertahan/fonts/baloo2.woff2")', f'url("data:font/woff2;base64,{font}")')
vidx = json.load(open('voice/index.json'))
vox = {k: 'data:audio/mpeg;base64,' + base64.b64encode(open('voice/' + f, 'rb').read()).decode() for k, f in vidx.items()}
html = html.replace('<script type="module" src="src/main.js"></script>',
                    '<script>window.SPR=' + json.dumps(spr) + ';window.VOX=' + json.dumps(vox) + ';</script>\n<script>' + js + '</script>')
out = os.path.join(HERE, '..', 'ketapel-super-enci.html')
open(out, 'w').write(html)
print('ok', round(len(html) / 1e6, 2), 'MB ->', os.path.normpath(out))
