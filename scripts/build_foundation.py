"""Suara video Foundation: suara asli + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/foundation_ref.mp4 -> public/foundation_audio.wav, src/foundation/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
REF=os.path.join(ROOT,'assets','foundation_ref.mp4'); FPS=30; NF=2478; DUR=NF/FPS; N=int(DUR*SR)
v=load(REF); off=0; v=np.pad(v,(0,max(0,N-len(v))))[:N]
# ---- mulut: keras-lemah + warna vokal dari pita frekuensi (a i u e o)
hop=SR//FPS; W=2048; win=np.hanning(W); fr=np.fft.rfftfreq(W,1/SR); band=lambda P,a,b:P[(fr>=a)&(fr<b)].mean()+1e-9
env=[];vow=[]
for i in range(NF):
    c=i*hop+hop//2; x=v[max(0,c-W//2):c+W//2]; x=np.pad(x,(0,W-len(x)))*win; P=np.abs(np.fft.rfft(x))**2
    env.append(np.sqrt((x**2).mean())); f1=band(P,600,1000)/band(P,250,500); f2=band(P,1800,2700)/band(P,800,1300)
    vow.append((np.log10(f1),np.log10(f2)))
env=np.array(env);env=np.clip((20*np.log10(env+1e-6)-20*np.log10(np.percentile(env,95))+24)/24,0,1);env=np.convolve(env,[.25,.5,.25],'same')
V=np.array(vow);on=env>.4;f1=(V[:,0]-np.median(V[on,0]))/V[on,0].std();f2=(V[:,1]-np.median(V[on,1]))/V[on,1].std()
w=np.stack([np.exp(-((f1-a)**2+(f2-b)**2)/.9) for a,b in((1,-.2),(-.7,1.1),(-1,-.9),(.1,.7),(.1,-1))],1);w/=w.sum(1,keepdims=True)
w=np.stack([np.convolve(w[:,k],[.25,.5,.25],'same') for k in range(5)],1)*env[:,None]
os.makedirs(os.path.join(ROOT,'src','foundation'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','foundation','mulut.json'),'w'))
# ---- musik per bagian
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=15.5<=t<36;laut=36<=t<44.4
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.05 if laut else .085)
    if e in(0,5) and not laut:put(m,t,bass(r),.13)
    if not(sains or laut):put(m,t,shaker(),.018)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains or laut else .025)
def ombak(d):
    t=tt(d);return noise(d,150,3800)*np.sin(np.pi*t/d)**2
put(s,36,ombak(3.6),.07);put(s,39.4,ombak(3.6),.13);put(s,42.6,ombak(3.2),.2)
for t in(3,5,9.5,70):put(s,t-.25,whoosh(),.1)
for t in(15.2,35.75,54.05,59.4,65.6,76.6):put(s,t-.2,whoosh(),.17)
for i in range(5):put(s,.35+i*.52,pop(60),.07)
for i in range(8):put(s,3.1+i*.22,noise(.02,2500,7000)*np.hanning(int(.02*SR)),.07)
for t in(9.75,10.0,10.25):put(s,t,thud(),.16)
put(s,13.67,thud(),.45);put(s,13.67,down(),.07);put(s,7.6,down(),.05)
for t in(23.6,28.0,33.2,63.3):put(s,t,pop(79),.09)
for i in range(9):put(s,23.2+i*.33,pop(66+i%4),.05)
for t in(46.0,46.9,47.6):put(s,t,noise(.4,2000,7000)*np.hanning(int(.4*SR)),.05)
for i,t in enumerate((56.8,57.8,58.5)):put(s,t,pop(76+2*i),.13)
put(s,60.0,ding(),.1);put(s,66.1,ding(),.09);put(s,72.43,pop(70),.2);put(s,72.5,down(),.06)
for t in(77.0,77.2):put(s,t,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));x[-SR//3:]*=np.linspace(1,0,SR//3)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','foundation_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR,'rata vokal',w[on].mean(0).round(2))
