"""Jalur drone & waktu cerita. DUR detik video; waktu dunia W(t) dipercepat di tengah (terbang tinggi) lalu normal lagi."""
import os,sys,math,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from peta import ss,jalan,TUGU,ZP,SP
DUR=67.; VT=15.5      # laju Terios m/s
_t=np.linspace(-1,DUR+1,5201); _ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1)); _v=1+2.75*_ss(13.5,16.5,_t)*(1-_ss(24.,27.5,_t)); _w=np.r_[0,np.cumsum((_v[1:]+_v[:-1])/2*np.diff(_t))]; _w-=np.interp(0,_t,_w)
def W(t): return float(np.interp(t,_t,_w))
J=lambda s,o,h:(lambda q:(float(q[0]),float(q[1]),float(q[2])+h))(jalan(s,o)); tg=lambda dx,dy,h:(TUGU[0]+dx,TUGU[1]+dy,ZP+h)
KEYS=[(0,J(-122,-10,16),J(-42,13,2.5),21),(3.3,J(-58,-3,11.5),J(2,1.5,4.6),21),(6.0,J(-15,5.0,4.9),J(30,4.6,3.9),20),(7.4,J(3,5.4,4.3),J(48,4.2,2.2),20),(10.2,J(44,6.6,4.0),J(92,3.5,.6),21),(13,J(90,8.6,7.6),J(185,1,-1),22),(15.6,J(138,-5,15.5),J(222,-4,-1),22),(17.8,J(184,-5,17),J(258,-17,-3),22),(20.2,J(300,13,38),J(460,-4,-18),22),(23.5,J(480,18,60),J(715,-16,-20),22),(27.5,J(690,40,50),tg(-20,40,0),23),(31.2,tg(-70,92,38),tg(4,-12,7),25),(35.0,tg(-92,14,31),tg(14,-26,3),25),(40.5,tg(-70,-82,22),tg(4,-8,7),25),(44.8,tg(-36,-142,3.6),tg(0,0,8.5),36),(49.2,tg(26,-114,13.5),tg(1,0,8.5),31),(53.2,tg(66,-66,17),tg(1,0,10),24),(57.2,tg(64,6,11),tg(-1,5,11),23),(61.0,tg(23,58,3.4),tg(-5,24,7.5),24),(63.4,tg(6,58.5,2.1),tg(-6,22,6.6),25),(67,tg(-1,58,2.3),tg(-5,16,7.6),25)]
T=np.array([k[0] for k in KEYS],float); A=np.array([[*k[1],*k[2],k[3]] for k in KEYS],float)
def _p(Y,x):
    h=np.diff(T); d=np.diff(Y)/h; m=np.zeros(len(T))
    for i in range(1,len(T)-1):
        if d[i-1]*d[i]>0: a,b=2*h[i]+h[i-1],h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
    m[0]=d[0]; m[-1]=d[-1]*.3; i=np.clip(np.searchsorted(T,x,'right')-1,0,len(T)-2); s=(x-T[i])/h[i]; return (2*s**3-3*s**2+1)*Y[i]+(s**3-2*s**2+s)*h[i]*m[i]+(-2*s**3+3*s**2)*Y[i+1]+(s**3-s**2)*h[i]*m[i+1]
SR=120; M0=240; X=np.arange(-M0,int(DUR*SR)+241)/SR; S=np.stack([_p(A[:,j],np.clip(X,0,DUR)) for j in range(7)],1); k=np.exp(-.5*(np.arange(-240,241)/(SR*.6))**2); k/=k.sum(); hl=lambda v:np.convolve(np.pad(v,240,'edge'),k,'valid'); S=np.stack([hl(S[:,j]) for j in range(7)],1)
F=S[:,3:6]-S[:,:3]; yaw=np.unwrap(np.arctan2(F[:,1],F[:,0])); ROLL=hl(np.clip(np.gradient(yaw,1/SR)*.14,-.06,.06))
def cam(t): i=int(np.clip(round(t*SR)+M0,0,len(S)-1)); s=S[i]; return tuple(s[:3]),tuple(s[3:6]),float(ROLL[i]),float(s[6])
# jalur Terios: lajur kiri sampai simpang, belok ke jalan lapangan, masuk pelataran, parkir di depan tugu
def _jalur():
    P=[jalan(s,2.45+1.85*float(ss(-75,-4,s)))[:2] for s in range(-140,796,2)]; P+=[(197,-804),(215,-803.5),(250,-804),(282,-804.5),(296,-810),(301,-822),(301,-850),(300,-880),(298,-899),(297,-912)]; P=np.array(P,float); a=P[:-12]; b=P[-12:]
    for _ in range(3): Q=np.empty((2*len(b)-2,2)); Q[0::2]=b[:-1]*.75+b[1:]*.25; Q[1::2]=b[:-1]*.25+b[1:]*.75; b=np.vstack([b[:1],Q,b[-1:]])
    P=np.vstack([a,b]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.arange(0,d[-1],.5); P=np.stack([np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])],1)
    for sg,lo,hi in ((9.,-1e9,1900),(3.5,1900,1e9)):      # haluskan belokan kecil supaya mobil tidak melenggok; ujung tetap
        n=int(sg*8); g=np.exp(-.5*(np.arange(-n,n+1)/(sg*2))**2); g/=g.sum(); E=np.vstack([2*P[0]-P[n:0:-1],P,2*P[-1]-P[-2:-n-2:-1]]); H=np.stack([np.convolve(E[:,j],g,'valid') for j in (0,1)],1); j=np.arange(len(P)); u=np.clip((j-1800)/200,0,1)[:,None]; P=P+(H-P)*((1-u) if lo<0 else u)
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.arange(0,d[-1],.5); return np.stack([np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])],1),d[-1]
TP,TL=_jalur(); _d0=140-88      # di detik 0 mobil 88 m sebelum gapura
def terios_m(t):      # meter di jalur TP: melaju tetap, melambat sebelum belokan, berhenti halus
    u=np.linspace(0,t,400) if t>0 else np.array([0.]); return float(np.interp(W(t),_tw,_ts)) if t>=0 else _d0+VT*W(t)
_ts=[_d0]; _tw=[0.]; dt=.05
while _ts[-1]<TL-.05 and _tw[-1]<400:
    s=_ts[-1]; sisa=TL-s; v=min(VT,math.sqrt(max(.04,2*1.3*sisa)),9.5+max(0,(925-s))*.10 if s<945 else 9.5); _ts.append(s+v*dt); _tw.append(_tw[-1]+dt)
if __name__=='__main__':
    print('dunia total',W(DUR),'Terios parkir di dunia',_tw[-1],'-> video',float(np.interp(_tw[-1],_w,_t)),'TL',TL); print([(t,round(terios_m(t)-140),[round(v) for v in cam(t)[0]]) for t in range(0,68,3)])
    P=np.array([cam(i/30)[0]+cam(i/30)[1] for i in range(int(DUR*30)+1)]); v=np.linalg.norm(np.diff(P[:,:3],axis=0),axis=1)*30; f=P[:,3:]-P[:,:3]; f/=np.linalg.norm(f,axis=1)[:,None]; w_=np.degrees(np.arccos(np.clip((f[1:]*f[:-1]).sum(1),-1,1)))*30; print('laju maks m/s',v.max().round(1),'di',v.argmax()/30,'putar maks der/s',w_.max().round(1),'di',w_.argmax()/30,'sentakan putar maks',(np.abs(np.diff(w_))*30).max().round(1)); print([(t,round(v[t*30-1],1),round(w_[t*30-1],1)) for t in range(2,67,3)])
