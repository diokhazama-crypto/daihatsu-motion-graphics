"""Jalur kamera dokumenter IKN, 90 detik, satu gerakan menyambung. cam(t) -> posisi, target, lensa (bingkai tegak 36 mm)."""
import numpy as np
DUR=90.
K=np.array([      # t, posisi, target, lensa
 (0,0,-1040,66,0,-200,48,36),(8,0,-960,58,0,-230,42,34),(15,-14,-880,50,30,-420,24,31),(21,-26,-800,46,105,-610,12,29),(26,-20,-725,42,90,-520,12,29),
 (32,-8,-655,32,8,-480,8,29),(38,-16,-560,27,4,-330,15,29),(44,-34,-470,30,2,-300,14,30),(49,-32,-392,30,0,-235,22,29),(54,-30,-325,40,2,-170,40,28),
(59.5,-36,-318,72,-4,-20,62,26),(65,-20,-330,100,0,-10,66,25),(70,4,-318,106,0,-5,68,25),
 (77,34,-190,96,-8,0,74,26),(81,36,-140,93,-16,6,78,27),(85,50,-172,112,-6,0,68,27),(90,64,-262,136,0,-30,56,27)],float)
def _pchip(x,y,q):
    h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x)); s=d[:-1]*d[1:]>0; a=2*h[1:]+h[:-1]; b=h[1:]+2*h[:-1]; m[1:-1][s]=((a+b)[s])/(a[s]/d[:-1][s]+b[s]/d[1:][s]); m[0],m[-1]=d[0],d[-1]
    i=np.clip(np.searchsorted(x,q,'right')-1,0,len(h)-1); t=(q-x[i])/h[i]; return (1+2*t)*(1-t)**2*y[i]+t*(1-t)**2*h[i]*m[i]+t*t*(3-2*t)*y[i+1]+t*t*(t-1)*h[i]*m[i+1]
_T=np.arange(-8,DUR+8.001,.05); _q=np.clip(_T,0,DUR); _g=np.exp(-.5*(np.arange(-70,71)*.05/1.15)**2); _g/=_g.sum()
def _jalur(j):
    y=_pchip(K[:,0],K[:,j],_q); y=y+(_T-_q)*np.where(_T<0,(K[1,j]-K[0,j])/8,(K[-1,j]-K[-2,j])/5)*.6; return np.convolve(np.pad(y,70,'edge'),_g,'valid')
_J=[_jalur(j) for j in range(1,8)]
def cam(t): v=[float(np.interp(t,_T,a)) for a in _J]; return np.array(v[:3]),np.array(v[3:6]),v[6]
def layar(P,t,W,H):
    p,g,f=cam(t); d=g-p; d/=np.linalg.norm(d); r=np.cross(d,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,d); v=np.array(P,float)-p; z=v@d; k=f/36*H; return W/2+k*(v@r)/z,H/2-k*(v@u)/z,z
if __name__=='__main__':      # pemeriksaan kehalusan: laju dan putaran terbesar
    T=np.arange(0,DUR,1/30); P=np.array([cam(t)[0] for t in T]); D=np.array([cam(t)[1]-cam(t)[0] for t in T]); D/=np.linalg.norm(D,axis=1)[:,None]; w=np.degrees(np.arccos(np.clip((D[1:]*D[:-1]).sum(1),-1,1)))*30; v=np.linalg.norm(np.diff(P,axis=0),axis=1)*30
    print('laju m/s maks',v.max().round(1),'min',v.min().round(1),'| putaran derajat/s maks',w.max().round(1),'pada',T[w.argmax()].round(1),'| percepatan maks',(np.abs(np.diff(v))*30).max().round(1))
