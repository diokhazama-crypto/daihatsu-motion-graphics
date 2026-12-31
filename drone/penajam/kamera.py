# jalur drone contoh 10 detik: atas jalan -> papan & tenda -> lorong tengah -> parkiran belakang
import numpy as np, math
DUR_=10.0
KEYS=[(0,(25,-31,15.5),(1,13,3.4),21),(2.0,(15,-18,9.4),(-.4,14,4.0),19),(3.1,(11.2,-9.6,6.0),(-1.0,14,4.5),17.5),(4.0,(9.6,-3.0,4.9),(-1.4,14,4.6),17),(5.1,(8.0,3.2,3.5),(.6,16,3.7),16),(6.0,(5.9,9.2,2.55),(3.0,23,2.5),16),(6.9,(3.9,15,2.3),(3.4,31,2.2),16),(8.5,(3.4,29.3,2.35),(3.0,42,1.7),16),(9.3,(3.3,32.4,3.5),(.4,41,.9),16),(10,(3.0,33.4,5.6),(-1.4,41,.3),16)]
import os
if os.environ.get('JALUR')=='masuk':      # contoh 8 detik: mobil masuk dari jalan ke halaman, sales menyambut
    DUR_=10.0; KEYS=[(0,(14.8,-7.4,4.6),(-5.5,5.5,2.6),21),(2.5,(13.6,-6.9,4.0),(-.5,6.0,2.2),21),(5,(10.4,-5.0,3.2),(4.6,7.4,1.8),21.5),(7.5,(6.2,-.6,2.4),(6.6,9.8,1.55),23),(10,(5.3,5.5,1.85),(6.9,11.2,1.38),28)]
T=np.array([k[0] for k in KEYS],float); A=np.array([[*k[1],*k[2],k[3]] for k in KEYS],float)
def pchip(Y,x):
    h=np.diff(T); d=np.diff(Y)/h; m=np.zeros(len(T))
    for i in range(1,len(T)-1):
        if d[i-1]*d[i]>0: a,b=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
    m[0]=d[0]; m[-1]=d[-1]*.6; i=np.clip(np.searchsorted(T,x,'right')-1,0,len(T)-2); s=(x-T[i])/h[i]
    return (2*s**3-3*s**2+1)*Y[i]+(s**3-2*s**2+s)*h[i]*m[i]+(-2*s**3+3*s**2)*Y[i+1]+(s**3-s**2)*h[i]*m[i+1]
SR=120; X=np.arange(-240,int(DUR_*SR)+241)/SR; S_=np.stack([pchip(A[:,j],np.clip(X,0,DUR_)) for j in range(7)],1)
def halus(v,s): k=np.exp(-.5*(np.arange(-150,151)/(SR*s))**2); return np.convolve(np.pad(v,150,'edge'),k/k.sum(),'valid')
# gimbal: meluncur halus, tanpa goyangan/getaran sama sekali
S_=np.stack([halus(S_[:,j],.40) for j in range(7)],1)
F=S_[:,3:6]-S_[:,:3]; yaw=np.unwrap(np.arctan2(F[:,1],F[:,0])); V=np.linalg.norm(np.gradient(S_[:,:3],1/SR,axis=0),axis=1)
ROLL=halus(np.clip(np.gradient(yaw,1/SR)*.16,-.07,.07)*np.clip(V/8,0,1),.42)
def cam10(t): i=int(round(t*SR))+240; s=S_[i]; return tuple(s[:3]),tuple(s[3:6]),float(ROLL[i]),float(s[6])
