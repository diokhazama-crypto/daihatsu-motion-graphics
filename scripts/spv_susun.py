"""Gabungkan isi KOTAK dengan latar tiap adegan "SPV Baru Kami" menjadi klip 30 fps.
python scripts/spv_susun.py <folder render> [b1,b3,...]   -> public/spv-kambing/gerak/<adegan>.mp4, b2.jpg, dan src/spv/gerak.json (frame awal tiap klip)"""
import sys, os, re, glob, json, subprocess, numpy as np; from PIL import Image, ImageFilter
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; KL = f'{A}/public/spv-kambing/gerak'; os.makedirs(KL, exist_ok=True)
KOTAK = eval(re.search(r'^KOTAK = (.*)$', open(f'{A}/blender/spv_gerak.py').read(), re.M).group(1)); W, H = 1080, 1920; G = {}
J = f'{A}/src/spv/gerak.json'; G = json.load(open(J)) if os.path.exists(J) else {}; tajam = lambda im: im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
if os.path.exists(f'{D}/b2/latar.png'): tajam(Image.open(f'{D}/b2/latar.png').convert('RGB')).save(f'{KL}/b2.jpg', quality=93)
for n in (sys.argv[2].split(',') if len(sys.argv) > 2 else KOTAK):
    F = sorted(f for f in glob.glob(f'{D}/{n}/[0-9]*.png') if '.tmp' not in os.path.basename(f)); no = [int(os.path.basename(f)[:4]) for f in F]
    if not F or not os.path.exists(f'{D}/{n}/latar.png'): print(n, 'belum ada'); continue
    if no != list(range(no[0], no[-1]+1)): print(n, 'BOLONG', len(no), no[0], no[-1]); continue
    L = Image.open(f'{D}/{n}/latar.png').convert('RGB'); w0, h0 = L.size; x0, y0, x1, y1 = KOTAK[n]; w, h = Image.open(F[0]).size; o = (int(x0*w0+.5), int(y0*h0+.5)); g = 18; a, b = np.arange(w), np.arange(h)
    q = np.minimum(a/g if x0 > 0 else 1e9, a[::-1]/g if x1 < 1 else 1e9)*np.ones(w); m = Image.fromarray((np.clip(np.minimum(q[None], np.minimum(b, b[::-1])[:, None]/g), 0, 1)*255).astype('u1'))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-g', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{KL}/{n}.mp4'], stdin=subprocess.PIPE)
    for f in F: im = L.copy(); im.paste(Image.open(f).convert('RGB'), o, m); p.stdin.write(tajam(im).tobytes())
    p.stdin.close(); p.wait(); G[n] = [no[0], len(no)]; print(n, G[n])
json.dump(dict(sorted(G.items(), key=lambda q: q[1][0])), open(J, 'w'))
