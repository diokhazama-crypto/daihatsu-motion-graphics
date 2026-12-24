"""Suara video SheetMask: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/masker_voice.flac -> public/masker_audio.wav, src/masker/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1689; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','masker_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','masker'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','masker','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
def kress(d,g=1.):  # bunyi retak kering: butir-butir pendek acak
    x=np.zeros(int(d*SR));r=np.random.default_rng(int(d*1000)+7)
    for _ in range(int(d*42)):
        q=noise(.018,2200,8000);q=q*np.exp(-np.linspace(0,7,len(q)))*r.uniform(.25,1);i=r.integers(0,max(1,len(x)-len(q)));x[i:i+len(q)]+=q
    return x*g
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=9.4<=t<21.4 or 28.6<=t<36.1
    if 3.9<=t<6.3 or 26.3<=t<28.4: continue  # hening sebentar waktu "SALAH!" dan "tunggu dulu"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
for a,d,g in((0,.7,.2),(1.2,.45,.17),(2.2,.6,.2),(3.3,.5,.16),(29.6,1.6,.13),(31.6,1.2,.13),(42.15,.8,.2)):put(s,a,kress(d),g)  # masker retak
put(s,0,thud(),.3);put(s,.02,whoosh(),.12)
put(s,4.47,thud(),.45);put(s,4.47,down(),.07);put(s,4.47,kress(.8),.3);put(s,4.5,whoosh(),.12)      # SALAH! + serpihan
for i in range(7):put(s,6.75+i*.3,pop(84-i),.055)                     # air pergi dari pipi
for a in(9.35,21.45,28.6,36.05,45.9,51.3):put(s,a-.1,whoosh(),.17)     # pindah dunia
for a in(39.25,43.62):put(s,a,whoosh(),.17)                            # sapuan
put(s,10.95,thud(),.16)                                                # lembar menempel
for i in range(9):put(s,11.6+i*.47,pop(72+i%4),.05)                   # tetes tertahan
for i in range(8):put(s,16.9+i*.45,pop(67+i),.075)                     # tetes masuk ke kulit
put(s,22.0,gosok(.7),.09);put(s,23.1,ding(),.09)                       # masker dilepas, segar
put(s,26.95,pop(70),.14);put(s,28.0,pop(66),.1)
for i in range(6):put(s,30.2+i*.4,pop(82-i),.05)                       # tetes lepas
for a in(16.15,33.1):put(s,a,pop(79),.09)
put(s,36.6,pop(74),.12)
for a in(39.75,41.05,42.15):put(s,a,pop(78),.14)                       # episode 1 2 3
for a in(46.3,46.55):put(s,a,pop(72),.12)
put(s,46.95,ding(),.1)
for i in range(4):put(s,49.4+i*.4,pop(90),.05)                         # jam
for a in(51.75,52.2):put(s,a,pop(76),.09)
for a in(53.75,53.93):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','masker_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
