"""Suara video Belang: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/belang_voice.wav -> public/belang_audio.wav, src/belang/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1710; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','belang_voice.wav')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','belang'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','belang','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=15.2<=t<35.6
    if 12.4<=t<14.6: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
for a in(.8,1.4,2.0,52.0,52.5):put(s,a,gosok(.45),.07)               # lengan digulung / diturunkan
for a in(4.65,4.8,38.35,38.5):put(s,a,pop(74),.12)                    # label
for i in range(5):put(s,9.65+i*.449,gosok(.4),.09)                    # spons
for i in range(9):put(s,9.8+i*.21,pop(80+i%5),.035)                   # busa
put(s,12.55,thud(),.42);put(s,12.55,down(),.07)                       # SALAH!
for a in(3.6,42.2):put(s,a-.2,whoosh(),.09)
for a in(15.0,35.45,45.8,51.0):put(s,a-.1,whoosh(),.17)               # pindah dunia
for a in(18.25,21.15,24.35,30.65):put(s,a,pop(79),.09)                # judul
for i in range(12):put(s,20+i*.36,pop(67+i%4),.045)                   # butir melanin
for i in range(7):put(s,24.7+i*.12,whoosh(),.035)                     # sinar UV
for i in range(7):put(s,42.7+i*.1,pop(84-i),.06)                      # tetes air
put(s,46.9,ding(),.1);put(s,51.75,pop(70),.12)
for a in(55.0,55.18):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','belang_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
