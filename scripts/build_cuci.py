"""Suara video CuciMuka: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/cuci_voice.flac -> public/cuci_audio.wav, src/cuci/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1722; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','cuci_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','cuci'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','cuci','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
def karet(a=180,b=420,d=.45):                                       # bunyi karet melar
    t=tt(d);f=a+(b-a)*(t/d)**1.5;return np.sin(2*np.pi*np.cumsum(f)/SR+1.5*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/d)**.7
def boing():
    t=tt(.55);f=300+190*np.exp(-t*7)*np.cos(2*np.pi*13*t);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6)
def cit(d=.16):                                                      # bunyi kesat
    t=tt(d);return np.sin(2*np.pi*np.cumsum(1500+700*t/d)/SR)*np.sin(np.pi*t/d)**2
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=12.6<=t<39.4
    if 6.55<=t<8.3: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
put(s,0,thud(),.3)
for a in(0,.62,1.2,1.78,2.35,39.7,40.3,40.95,41.55):put(s,a,karet(),.055)   # pipi ditarik
for a in(.35,.9,1.5,2.1):put(s,a,noise(.07,2000,7000)*np.exp(-tt(.07)*50),.07) # retak
put(s,3.02,boing(),.2);put(s,3.0,pop(82),.14)                         # jepitan lepas
for a in(4.0,4.7):put(s,a,pop(74),.12)
put(s,3.8,ding(),.07)
put(s,6.9,thud(),.42);put(s,6.9,down(),.07)                           # SALAH!
for i in range(14):put(s,8.8+i*.235,pop(72+(i*5)%9),.05)              # tetes minyak pergi
for a in(12.55,24.15,30.78,36.68,39.5,42.38,51.28):put(s,a-.32,whoosh(),.16);put(s,a-.1,whoosh(),.08)
for i in range(12):put(s,12.8+i*.13,pop(80+(i*7)%8),.035)             # gelembung
put(s,16.3,ding(),.07)
for a in(15.3,18.0,18.45,19.55,21.7,24.5,31.6,31.9):put(s,a,pop(79),.09)
for i in range(7):put(s,19.6+i*.13,pop(76+i),.05)                     # tetes air datang
put(s,22.3,pop(64),.16)
for i in range(22):put(s,24.8+i*.12,pop(70+(i*3)%7),.035)             # surfaktan menempel
for i in range(6):put(s,28.2+i*.36,gosok(.6),.07)                     # air bilasan
put(s,28.2,whoosh(),.14)
for i in range(18):put(s,33.1+i*.17,pop(66-i%5),.045)                 # lemak terlepas
for i in range(9):put(s,37.0+i*.17,noise(.08,900,5000)*np.exp(-tt(.08)*45),.08) # tanah retak
for i in range(8):put(s,43.0+i*.12,pop(78+i%5),.03)
put(s,45.6,ding(),.1);put(s,48.2,pop(76),.12);put(s,49.6,pop(72),.12)
for a in(52.4,53.1,53.85):put(s,a,cit(),.05)                          # jari di kulit kesat
put(s,51.95,pop(74),.12)
for a in(55.75,55.93):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','cuci_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
