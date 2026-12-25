"""Lembar karakter emak untuk dicek: python lembar_emak.py <folder> <depan,serong,samping,belakang,w_*,duo,ramai> [skala] [sampel]"""
from emak import *
from tokoh import Tokoh
WJ = dict(senyum=('Senyum', {}), tawa=('Tertawa', dict(mata='senang', mulut='tawa', naik=2)), sinis=('Meremehkan', dict(mata='sipit', mulut='sinis', alis=.35, lirik=(3, 0))), marah=('Ngomel', dict(mata='judes', mulut='ngomel', alis=.8)), kaget=('Kaget', dict(mata='lebar', mulut='o', naik=2)))
SUDUT = dict(depan=0, serong=32, samping=90, belakang=180)
PG = dict(ki=(-.34, -.10, .66), siku_ki=(-1, .25, .1)); PINGGANG = dict(ka=(.285, -.10, .80), siku_ka=(1, .45, .0), ki=(-.285, -.10, .80), siku_ki=(-1, .45, 0))
if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 48; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); stage('#F1E7EB', power=1.35, fill=.6); w, h = 700, 1100
        if n in SUDUT: E = Emak('rol', rot=SUDUT[n]); E.pose(**PG); tas(E.badan, (-.345, -.115, .645), 60, .82); camera((0, 0, 1.03), 9, 0, 4, 128)
        elif n[:2] == 'w_': E = Emak('rol'); E.pose(**WJ[n[2:]][1]); camera((0, 0, 1.54), 8, 4, 2, 235); w = h = 760
        elif n == 'duo':
            D = Tokoh('dio', (-.52, 0, 0), 14); D.pose(mulut='gelombang', alis=-.5, lirik=(4, 1), keringat=2, kepala_rot=(0, 0, 8), ki=(-.30, -.12, .68), ka=(.30, -.12, .68)); E = Emak('rol', (.52, 0, 0), -12); E.pose(**PINGGANG, mata='sipit', mulut='sinis', alis=.35, lirik=(-3, 1), kepala_rot=(0, 0, -6)); camera((0, 0, 1.04), 9, 0, 4, 128); w, h = 1300, 1300
        else:
            for i, (g, x, y, r, e) in enumerate((('cepol', -1.95, .1, 10, WJ['senyum'][1]), ('bergo', -1.17, .1, 6, WJ['tawa'][1]), ('rol', -.40, -.1, 0, WJ['senyum'][1]), ('keriting', .40, .1, -4, WJ['marah'][1]), ('pashmina', 1.19, .1, -8, WJ['senyum'][1]), ('senam', 1.97, .1, -10, WJ['kaget'][1]))):
                E = Emak(g, (x, y, 0), r); bw = g in ('cepol', 'pashmina'); E.pose(**{**(PG if bw else PINGGANG), **e})
                if bw: tas(E.badan, (-.345, -.115, .645), 55, .82, ('#2E9E6B', '#F8F4E8', '#F2B81C') if g == 'cepol' else ('#6A3FB5', '#F8F4E8', '#F0527E'))
            camera((0, 0, 1.03), 14, 0, 4, 152); w, h = 2200, 1050
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp); print(n, flush=True)
