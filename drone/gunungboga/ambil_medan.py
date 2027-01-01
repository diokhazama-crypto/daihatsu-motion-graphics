"""Ambil ketinggian asli (ubin terbuka Terrarium: SRTM dkk.) di sekitar Gunung Boga -> medan.npz. Titik 0,0 = tempat lepas landas paralayang di Google Maps."""
import math, urllib.request, io, os, numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
LA,LO=-1.9469154,116.0030787
def grid(z,r):
    n=2**z; x=(LO+180)/360*n; y=(1-math.asinh(math.tan(math.radians(LA)))/math.pi)/2*n; X,Y=int(x),int(y); H=np.zeros(((2*r+1)*256,)*2)
    def g(a): p=np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{X+a[0]}/{Y+a[1]}.png',timeout=40).read())).convert('RGB')).astype(float); return a,p[...,0]*256+p[...,1]+p[...,2]/256-32768
    for (i,j),e in ThreadPoolExecutor(12).map(g,[(i,j) for i in range(-r,r+1) for j in range(-r,r+1)]): H[(j+r)*256:(j+r+1)*256,(i+r)*256:(i+r+1)*256]=e
    return H,(x-X+r)*256,(y-Y+r)*256,40075016.686*math.cos(math.radians(LA))/n/256
D={}
for nm,z,r in (('a',14,2),('b',11,2)):
    H,cx,cy,m=grid(z,r); H=np.clip(H,0,None); D.update({nm:np.round(H*4).astype('u2'),nm+'p':np.array([cx,cy,m])}); print(nm,H.shape,m)
np.savez_compressed(os.path.dirname(os.path.abspath(__file__))+'/medan.npz',**D)
