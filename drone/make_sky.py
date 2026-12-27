"""Langit golden hour + senja: awan diproyeksikan ke bidang datar dan disinari dari arah matahari yang sama dengan scene.py."""
import numpy as np, math, os
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
R=np.random.default_rng(11); W,H=(1024,512) if os.environ.get('UJI') else (6144,3072); T=2048
SUN=np.array([-.80,-.50,.33]); SUN/=np.linalg.norm(SUN)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fbm(seed,b0,okt,g=.52):
    r=np.random.default_rng(seed); o=np.zeros((T,T)); a=1; s=0
    for k in range(okt):
        n=b0*2**k; q=r.random((n,n)); yy,xx=np.mgrid[0:T,0:T]*n/T; o+=a*map_coordinates(q,[yy,xx],order=3,mode='grid-wrap'); s+=a; a*=g
    return o/s
A=fbm(1,9,8,.55); B=fbm(2,4,5); C=fbm(3,4,5)
yy,xx=np.mgrid[0:T,0:T].astype(float); N=map_coordinates(A,[yy+(B-.5)*150,xx+(C-.5)*150],order=1,mode='grid-wrap')
N=(N-N.mean())/N.std(); K=(lambda q:(q-q.mean())/q.std())(fbm(5,3,3)); D=ss(-.05,1.05,N+.55*K)          # rapat awan 0..1 (ubin)
sm=np.zeros_like(D); d=SUN[:2]/np.linalg.norm(SUN[:2])
for k in range(1,15): sm+=map_coordinates(gaussian_filter(D,2+.7*k,mode='wrap'),[yy+d[1]*k*6.0,xx+d[0]*k*6.0],order=1,mode='grid-wrap')*(1-k/16)
tj=lambda s,o:(lambda g:g-map_coordinates(g,[yy+d[1]*o,xx+d[0]*o],order=1,mode='grid-wrap'))(gaussian_filter(N,s,mode='wrap')); rel=.75*tj(11,24)+.40*tj(4,9)   # tonjolan awan yang menghadap matahari
L=np.clip(np.exp(-sm*.17)*.75+rel*.62+.12,0,1)                                                                              # cahaya yang sampai ke tiap titik awan
v,u=np.mgrid[0:H,0:W]; el=(.5-(v+.5)/H)*math.pi; az=-((u+.5)/W-.5)*2*math.pi
e=np.maximum(el,.0); r=1/np.tan(e+.115)*300; px,py=np.cos(az)*r+float(os.environ.get('OX','0')),np.sin(az)*r+float(os.environ.get('OY','0'))
sam=lambda q,k=1,o=0:map_coordinates(q,[py*k+o,px*k+o*.7],order=1,mode='grid-wrap').astype(np.float32)
ns=lambda q:(q-q.mean())/q.std(); hal=.62*sam(N,4.3,310)+.38*sam(N,13.7,95); hal*=ss(.03,.16,el)      # serat halus supaya tepi awan tajam
den=ss(.08,.92,sam(N+.55*K)+.30*hal).astype(np.float32); lit=np.clip(sam(L)+.085*hal,0,1); del hal
cs=np.clip(np.cos(el)*np.cos(az)*SUN[0]+np.cos(el)*np.sin(az)*SUN[1]+np.sin(el)*SUN[2],-1,1); t=np.clip(el/(math.pi/2),0,1)
mix=lambda a,b,k:np.asarray(a)*(1-k[...,None])+np.asarray(b)*k[...,None]
def langit(nama,zen,mid,hor,terang,gelap,glow,rapat):
    g=mix(mix(hor,mid,ss(0,.36,t)),zen,ss(.20,.85,t)); m=np.clip((cs+1)/2,0,1)
    g=g+np.asarray(glow)*(.55*m**7*np.exp(-t*3.2)+.9*np.exp((cs-1)*38))[...,None]
    c=mix(gelap,terang,ss(.05,.85,lit)); c=c+np.asarray(glow)*(.40*m**10)[...,None]
    c=mix(c,g,.55*(1-ss(.02,.22,t))); g=mix(g,c,den*rapat*ss(.012,.10,t)); g[el<0]=np.asarray(hor)
    Image.fromarray((np.clip(g,0,1)**1*255+R.random(g.shape)-.5).clip(0,255).astype(np.uint8)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex',nama+os.environ.get('UJI','')+'.jpg'),quality=95,subsampling=0)
langit('sky_day',[.07,.24,.58],[.34,.60,.90],[.90,.90,.88],[1.0,.95,.87],[.60,.62,.74],[.70,.36,.08],.95)
langit('sky_dusk',[.045,.10,.30],[.40,.29,.52],[1.0,.60,.32],[1.0,.62,.42],[.17,.15,.34],[.75,.32,.06],.92)
