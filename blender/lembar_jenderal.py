"""python3 lembar_jenderal.py <folder>: enam pose jadi satu lembar 9:16, latar putih polos, tanpa tulisan"""
import sys, numpy as np; from PIL import Image
F = sys.argv[1]; N = ('depan', 'samping', 'belakang', 'duduk', 'gebrak', 'cap'); I = [Image.open(f'{F}/{n}.png').convert('RGBA') for n in N]; w, h = I[0].size; o = Image.new('RGBA', (2*w, 3*h), 'white')
def pudar(a):
    """bayangan lantai memudar sebelum tepi panel, supaya latar tetap putih"""
    p = np.array(a).astype(float); y, x = np.mgrid[0:h, 0:w]; d = np.hypot((x/w-.5)/.5, (y/h-.88)/.26); f = np.clip((1.0-d)/.45, 0, 1); f = f*f*(3-2*f); m = (p[..., :3].max(-1) < 60) & (p[..., 3] < 150) & (y > h*.60); p[..., 3] = np.where((p[..., :3].max(-1) < 60) & (p[..., 3] < 26) & (y <= h*.60), 0, p[..., 3]); p[..., 3] = np.where(m, p[..., 3]*f, p[..., 3]); return Image.fromarray(p.astype('uint8'), 'RGBA')
I = [pudar(a) for a in I]
for i, a in enumerate(I): o.alpha_composite(a, (w*(i % 2), h*(i//2)))
o.convert('RGB').save(f'{F}/lembar_jenderal.png')
