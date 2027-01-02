"""Suara alam 45 detik (tanpa musik): air sungai, mesin klotok & speedboat, lalu lintas, air mancur, burung, angin. Keras-pelan & kiri-kanan mengikuti jarak kamera ke sumbernya. python3 suara.py keluar.wav"""
import sys,os,re,json,numpy as np; from scipy.signal import butter,sosfilt,sosfiltfilt; from scipy.io import wavfile
HG=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HG); from jalur import kamera
SR=48000; D=45.; N=int(SR*D); T=np.arange(N)/SR; g=np.random.default_rng(5); tk=np.arange(0,D+.01,.05)
C=np.array([kamera(t)[0] for t in tk]); L=np.array([kamera(t)[1] for t in tk]); F=(L-C)[:,:2]; F/=np.linalg.norm(F,axis=1)[:,None]; RG=np.column_stack([F[:,1],-F[:,0]])
up=lambda v: np.interp(T,tk,v)
def pita(lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),g.standard_normal(N))
def norma(x): return x/np.sqrt(np.mean(x**2))
out=np.zeros((N,2))
def campur(x,P,keras,acuan,lebar=.85):      # P = posisi sumber tiap tk (n,3); redam jarak + panning
    d=P-C; r=np.linalg.norm(d,axis=1); a=keras*acuan/(acuan+r)*np.minimum(1,acuan*6/(r+1)); p=np.sum(d[:,:2]*RG,1)/np.maximum(4,r)*lebar; a,p=up(a),up(p); out[:,0]+=x*a*np.sqrt((1-p)/2); out[:,1]+=x*a*np.sqrt((1+p)/2)
def lebar_(lo,hi,a):      # suasana stereo: derau kiri & kanan berbeda
    m=norma(pita(lo,hi)); [out.__setitem__((slice(None),k),out[:,k]+(.5*m+.86*norma(pita(lo,hi)))*a) for k in (0,1)]
yk=lambda y,sk: 1/(1+np.hypot(np.maximum(0,C[:,1]-y),C[:,2]*.6)/sk)
# sungai: gemericik + riak lambat
al=.6+.4*np.interp(T,np.arange(0,D+1,.35),g.random(int(D/.35)+4)[:len(np.arange(0,D+1,.35))]); lebar_(350,2600,up(yk(-172,16))*.042*al); lebar_(90,380,up(yk(-172,22))*.022)
# perahu dari armada yang sama dengan gambar
K=json.load(open(HG+'/kota.json')); S1=np.array(K['sungai'][0]); SP=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S1[:,:2],axis=0),axis=1))]; S0=SP[np.argmin(np.hypot(S1[:,0],S1[:,1]+165))]
def pos(q,lat,v):
    s=S0+q+v*(tk-10); p,p2=[np.column_stack([np.interp(s+e,SP,S1[:,k]) for k in (0,1)]) for e in (-3,3)]; d=p2-p; d/=np.linalg.norm(d,axis=1)[:,None]; return np.column_stack([(p+p2)/2+np.column_stack([-d[:,1],d[:,0]])*lat,np.full(len(tk),-2.)])
A=eval(re.search(r'^ARMADA=(.*)$',open(HG+'/lingkungan.py').read(),re.M).group(1)); lp=butter(2,[70,1500],'band',fs=SR,output='sos')
for k,(j,q,lat,v) in enumerate(A):
    if not v: continue
    P=pos(q,lat,v); r=np.linalg.norm(P-C,axis=1)
    if r.min()>170: continue
    f=dict(s=88,k=27,b=17)[j]*(1+.07*(k%5-2)/2); vr=np.gradient(r,tk); ph=np.cumsum(up(f*(1-vr/343))*(1+.012*np.interp(T,np.arange(0,D+1,.2),g.standard_normal(len(np.arange(0,D+1,.2))))))/SR
    if j=='s': x=sum(np.sin(2*np.pi*ph*h+h*h)/h**.85 for h in range(1,12))+.5*norma(pita(200,1800))*(.6+.4*np.sin(2*np.pi*ph))
    else: u=ph%1; x=np.exp(-u*9)*np.sin(2*np.pi*(95 if j=='b' else 140)*u/f*1.0)*3+np.exp(-u*16)*norma(pita(300,1500))*.5      # ketukan mesin diesel
    campur(norma(sosfilt(lp,x)),P,dict(s=.15,k=.13,b=.17)[j],14)
# lalu lintas: desau jalan + motor & mobil lewat
jr=np.minimum(np.abs(C[:,1]+116),60); gd=1/(1+np.hypot(jr,C[:,2])/14)+.55/(1+np.hypot(np.abs(C[:,0]-58),C[:,2])/12); lebar_(70,420,up(gd)*.030); lebar_(420,1500,up(gd)*.018)
for k in range(26):
    t0=g.uniform(8,40); ar=g.choice((-1,1)); mt=k%2; kn=t0>27.5; v=g.uniform(7,10)*ar; P=np.column_stack([np.full(len(tk),58.+ar*2),-10+v*(tk-t0),np.full(len(tk),.6)]) if kn else np.column_stack([-50+v*(tk-t0),np.full(len(tk),-116.+ar*2.4),np.full(len(tk),.6)]); f=g.uniform(70,105) if mt else g.uniform(38,55); r=np.linalg.norm(P-C,axis=1); ph=np.cumsum(up(f*(1-np.gradient(r,tk)/343)))/SR
    campur(norma(sum(np.sin(2*np.pi*ph*h+h)/h**1.1 for h in range(1,9))+.9*norma(pita(150,1100))),P,.06 if mt else .045,10)
# air mancur
campur(norma(pita(700,7000)+.6*pita(300,900)),np.tile([-20.5,-74.,2.5],(len(tk),1)),.20,9,.7); lebar_(1500,8000,up(1/(1+(np.hypot(np.hypot(C[:,0]+20.5,C[:,1]+74),C[:,2])/15)**2))*.022)
# angin naik bersama ketinggian
ay=np.interp(T,np.arange(0,D+2,1.1),.6+.4*g.random(len(np.arange(0,D+2,1.1)))); lebar_(60,320,up(.005+.017*np.clip(C[:,2]/45,0,1))*ay)
# burung
for k in range(46):
    t0=g.uniform(.3,44); f0=g.uniform(2600,4700); n=g.integers(2,6); p=g.uniform(-.8,.8); a=g.uniform(.014,.042)*(1-.35*(t0>33))
    for q in range(n):
        m=int(SR*g.uniform(.05,.13)); i=int((t0+q*g.uniform(.13,.19))*SR)
        if i+m>=N: break
        u=np.arange(m)/m; x=np.sin(2*np.pi*np.cumsum(f0*(1+.16*np.sin(np.pi*u*g.uniform(1,2.2))+.03*np.sin(2*np.pi*u*6)))/SR)*np.sin(np.pi*u)**1.5*a
        for c_,w in ((0,np.sqrt((1-p)/2)),(1,np.sqrt((1+p)/2))): out[i:i+m,c_]+=x*w; e=int(.11*SR); out[i+e:i+e+m,c_][:max(0,N-i-e)]+=(x*w*.22)[:max(0,min(m,N-i-e))]
out=sosfiltfilt(butter(2,45,'high',fs=SR,output='sos'),out,axis=0); out*=.10/np.sqrt(np.mean(out**2)); out=np.tanh(out*1.1)/1.1; out*=(np.clip(T/1.2,0,1)*np.clip((D-T)/2.2,0,1))[:,None]
wavfile.write(sys.argv[1],SR,(np.clip(out,-.98,.98)*32767).astype('<i2')); R=np.sqrt(np.repeat((out**2).mean(1).reshape(-1,SR).mean(1),SR)); print('puncak',abs(out).max().round(2),'keras per 3 dtk',[round(20*np.log10(R[int(t*SR)]+1e-6)) for t in range(1,45,3)])
