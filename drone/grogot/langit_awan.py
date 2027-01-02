# langit siang berawan sungguhan: awan kumulus 3 dimensi dihitung sinar demi sinar (terang di sisi matahari, kelabu di dasar) + awan tinggi tipis. keluaran tex/langit.hdr
# pakai: python3 langit_awan.py [lebar]
import numpy as np,cv2,sys,os,math
from numba import njit,prange
from scipy.spatial import cKDTree
W=int(sys.argv[1]) if len(sys.argv)>1 else 6144; HG=os.path.dirname(os.path.abspath(__file__)); N=128; g=np.random.default_rng(int(os.environ.get('BENIH','12')))
ax=(np.arange(N)+.5)/N; GR=np.stack(np.meshgrid(ax,ax,ax,indexing='ij'),-1).reshape(-1,3)
def worley(n): return 1-np.clip(cKDTree(g.random((n**3,3)),boxsize=1).query(GR,workers=4)[0].reshape(N,N,N)*n/1.0,0,1)
def halus(n):      # derau halus berulang
    a=g.normal(size=(N,)*3); f=np.fft.fftfreq(N)*N; k=np.sqrt(sum(q*q for q in np.meshgrid(f,f,f,indexing='ij'))); b=np.fft.ifftn(np.fft.fftn(a)*np.exp(-((k-n)/(n*.45))**2)).real; return b/b.std()
P=.5+.5*np.tanh((halus(2)+.6*halus(4)+.35*halus(8))*.55); Wb=.60*worley(5)+.27*worley(10)+.13*worley(20); BT=np.clip(P*.55+Wb*.62-.12,0,1).astype('f4'); DT=(.55*worley(8)+.30*worley(16)+.15*worley(30)).astype('f4'); BS=(.5+.22*halus(3)+.12*halus(7)).astype('f4')
SUN=np.array([.70,-.60,.36]); SUN/=np.linalg.norm(SUN)
@njit(fastmath=True)
def amb(V,x,y,z):
    x=x%1.*N; y=y%1.*N; z=z%1.*N; i,j,k=int(x),int(y),int(z); a,b,c=x-i,y-j,z-k; i%=N; j%=N; k%=N; i1,j1,k1=(i+1)%N,(j+1)%N,(k+1)%N
    return ((V[i,j,k]*(1-a)+V[i1,j,k]*a)*(1-b)+(V[i,j1,k]*(1-a)+V[i1,j1,k]*a)*b)*(1-c)+((V[i,j,k1]*(1-a)+V[i1,j,k1]*a)*(1-b)+(V[i,j1,k1]*(1-a)+V[i1,j1,k1]*a)*b)*c
Z0,Z1=900.,1750.
@njit(fastmath=True)
def padat(x,y,z,hal,BT,DT,BS,tutup):
    h=(z-Z0)/(Z1-Z0)
    if h<0 or h>1: return 0.
    luas=amb(BS,x/13000.,y/13000.,.37); t=tutup+(luas-.5)*.85-.30*max(0.,1-math.sqrt(x*x+y*y)/5200.)      # di atas kepala bersih, awan berkumpul jauh
    pr=min(1.,h/.07)*(1-max(0.,h-.18)/.82)**.65      # dasar rata, puncak membulat
    d=amb(BT,x/2100.,y/2100.,z/2300.)*pr-(1-t)
    if d<=0: return 0.
    if hal: d-=(1-amb(DT,x/700.,y/700.,z/700.))*.40*(1-min(1.,d*3.))+(1-amb(DT,x/190.+.3,y/190.,z/190.))*.13-(1-amb(DT,x/75.,y/75.+.6,z/75.))*.06
    return max(0.,d)
@njit(parallel=True,fastmath=True)
def awan(W,H,BT,DT,BS,SUN,tutup):
    o=np.zeros((H,W,4),np.float32); RE=300000.
    for j in prange(H):
        el=(1-(j+.5)/H)*math.pi/2; ce,se=math.cos(el),math.sin(el)
        if el<.018: continue
        for i in range(W):
            ph=(.5-(i+.5)/W)*2*math.pi; dx,dy,dz=ce*math.cos(ph),ce*math.sin(ph),se
            r0=-RE*se+math.sqrt(RE*RE*se*se+2*RE*Z0); r1=-RE*se+math.sqrt(RE*RE*se*se+2*RE*Z1)
            if r0>42000: continue
            n=int(110+60*(1-se)); ds=(r1-r0)/n; T=1.; L=0.; A=0.; mu=dx*SUN[0]+dy*SUN[1]+dz*SUN[2]; jr=((i*73856093 ^ j*19349663)%1000)/1000.; jar=0.
            hg=lambda g_: (1-g_*g_)/(1+g_*g_-2*g_*mu)**1.5
            f1=.75*hg(.6)+.25*hg(-.25); f2=.75*hg(.3)+.25*hg(-.12)
            for k in range(n):
                r=r0+(k+jr)*ds; x,y=dx*r,dy*r; z=dz*r+(x*x+y*y)/(2*RE); d=padat(x,y,z,True,BT,DT,BS,tutup)
                if d<=0: continue
                sg=d*.14; od=0.; q=35.
                for m in range(6): q2=q*(1.9**m); od+=padat(x+SUN[0]*q2,y+SUN[1]*q2,z+SUN[2]*q2,m<2,BT,DT,BS,tutup)*.085*q2*.62
                h=(z-Z0)/(Z1-Z0); c=f1*math.exp(-od)*.85+f2*.62*math.exp(-od*.30)+.50*math.exp(-od*.09); ab=.34+.52*h
                e=math.exp(-sg*ds); L+=T*(1-e)*c; A+=T*(1-e)*ab; jar+=T*(1-e)*r; T*=e
                if T<.01: break
            o[j,i]=(L,A,1-T,jar/max(1-T,1e-4))
    return o
@njit(parallel=True,fastmath=True)
def tinggi(W,H,BS,DT,BT):      # altokumulus & sirus tipis
    o=np.zeros((H,W),np.float32); RE=900000.
    for j in prange(H):
        el=(1-(j+.5)/H)*math.pi/2; se=math.sin(el); ce=math.cos(el); r=-RE*se+math.sqrt(RE*RE*se*se+2*RE*7000)
        for i in range(W):
            ph=(.5-(i+.5)/W)*2*math.pi; x,y=ce*math.cos(ph)*r,ce*math.sin(ph)*r; a=amb(BS,x/52000.+.2,y/52000.,.7); m=min(1.,max(0.,(a-.46)/.26)); wx=amb(BS,x/16000.,y/16000.,.1)*900
            f=.55*amb(DT,(x+wx)/9500.,(y+wx)/7200.,.2)+.30*amb(DT,(x+wx)/3600.,(y-wx)/2900.,.6)+.15*amb(DT,x/1300.,y/1300.,.4); u=(x*.8+y*.6); v=(-x*.6+y*.8); s=.6*amb(BS,u/70000.+.1,(v+wx*.5)/12000.,.55)+.4*amb(BS,u/30000.,(v+wx*.6)/4200.,.25)
            o[j,i]=max(m*min(1.,max(0.,(f-.40)/.30))*.62,0.)*min(1.,el/.10)      # sirus memanjang dihapus (pengguna)
    return o
H=W//4; C=awan(W,H,BT,DT,BS,SUN,float(os.environ.get('TUTUP','.31'))); S_=tinggi(W,H,BS,DT,BT)
el=((1-(np.arange(H)+.5)/H)*math.pi/2)[:,None]; ph=((.5-(np.arange(W)+.5)/W)*2*math.pi)[None]; mu=np.cos(el)*np.cos(ph)*SUN[0]+np.cos(el)*np.sin(ph)*SUN[1]+np.sin(el)*SUN[2]
k=1-np.exp(-np.sin(el)*4.2); lg=lambda *v:np.array(v,float)
sky=lg(.52,.71,.93)*(1-k[...,None])+lg(.082,.225,.56)*k[...,None]; sky=sky*np.ones((1,W,1)); sky*=(1+.10*mu**2)[...,None]; sky+=(np.clip(mu,0,1)**24*.38+np.clip(mu,0,1)**4*.09)[...,None]*lg(1,.88,.68)
a=S_[...,None]; sky=sky*(1-a)+a*lg(.95,.965,1.0)
col=C[...,0:1]*lg(1.10,.955,.80)*.98+C[...,1:2]*lg(.40,.50,.66)*.80; jr=(1-np.exp(-C[...,3]/26000.))[...,None]; al=C[...,2:3]; col=col*(1-jr)+sky*al*jr; sky=sky*(1-al)+col
bw=np.repeat(sky[-1:],H,0)*.55; full=np.concatenate([sky,bw],0).astype('f4'); print('awan %.2f'%float((C[...,2]>.5).mean()),full.shape,full.max())
cv2.imwrite(HG+'/tex/langit.hdr',full[...,::-1])
t=np.clip(sky[:,:, :]*.9,0,None); cv2.imwrite(os.environ.get('LIHAT','/dev/null')+'.jpg' if 'LIHAT' in os.environ else '/tmp/claude-0/s/421526706093/scratchpad/f/langit.jpg',(255*np.clip(t/(1+t*.25),0,1)**(1/2.2)).astype('u1')[...,::-1],[1,90])
