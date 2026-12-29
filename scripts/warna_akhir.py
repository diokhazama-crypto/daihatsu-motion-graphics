"""Warna akhir (grading) untuk satu gambar atau array: kontras, warna hangat di terang dan dingin di gelap, cahaya lembut di bagian terang, tepi sedikit gelap.
  python scripts/warna_akhir.py <masuk.png> <keluar.png> [siang|senja] [kuat 0..1]"""
import sys, numpy as np
from PIL import Image, ImageFilter
GAYA = dict(siang=dict(gelap=(-.012, .004, .030), terang=(.030, .014, -.022), jenuh=.20), senja=dict(gelap=(-.004, -.010, .040), terang=(.040, .012, -.030), jenuh=.18))
def warnai(a, gaya='siang', k=1.):
    """a = uint8 HxWx3; hasil uint8. Tidak bergantung pada frame lain, jadi aman untuk video (tidak berkedip)."""
    G = GAYA[gaya]; h, w = a.shape[:2]; x = a.astype('f4')/255; L = x@np.array([.2126, .7152, .0722], 'f4')
    kecil = Image.fromarray((np.clip((x-.72)/.28, 0, 1)*255).astype('u1')).resize((w//4, h//4)); g = np.asarray(kecil.filter(ImageFilter.GaussianBlur(w/90)).resize((w, h), Image.BILINEAR)).astype('f4')/255        # pendar hanya dari bagian paling terang
    l2 = np.asarray(Image.fromarray((L*255).astype('u1')).resize((w//4, h//4)).filter(ImageFilter.GaussianBlur(w/36)).resize((w, h), Image.BILINEAR)).astype('f4')/255
    t = np.clip(L+(L-l2)*.20*k, 0, 1); s = t*t*(3-2*t); t = t+(s-t)*.30*k; x = x*((t+.004)/(L+.004))[..., None]                                                   # kontras setempat lalu kurva S
    m = x.mean(2, keepdims=True); j = x.max(2, keepdims=True)-x.min(2, keepdims=True); x = m+(x-m)*(1+G['jenuh']*k*(1-np.clip(j, 0, 1)))                              # warna pucat lebih diangkat daripada yang sudah kuat
    b = t[..., None]; x = x+k*(np.array(G['gelap'], 'f4')*(1-b)**2+np.array(G['terang'], 'f4')*b*b); x = 1-(1-np.clip(x, 0, 1))*(1-g*.16*k)
    yy, xx = np.mgrid[-1:1:h*1j, -1:1:w*1j]; x = x*(1-.17*k*np.clip((xx*xx*.55+yy*yy*.75)-.25, 0, 1))[..., None]; return (x.clip(0, 1)*255+.5).astype('u1')
if __name__ == '__main__':
    p, q = sys.argv[1:3]; Image.fromarray(warnai(np.asarray(Image.open(p).convert('RGB')), sys.argv[3] if len(sys.argv) > 3 else 'siang', float(sys.argv[4]) if len(sys.argv) > 4 else 1)).save(q)
