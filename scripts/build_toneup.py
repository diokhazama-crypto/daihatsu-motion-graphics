"""Suara video ToneUp: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/toneup_voice.flac -> public/toneup_audio.wav, src/toneup/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1554; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','toneup_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','toneup'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','toneup','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=13.4<=t<25.4 or 31.7<=t<33.9
    if 9.6<=t<11.1: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
put(s,0.0,pop(70),.16);put(s,0.0,gosok(1.4),.13);put(s,1.8,gosok(1.4),.13)     # rol krim
for i in range(1,5):put(s,i*.7,pop(76+i*2),.13)                       # hitung mundur
put(s,3.35,ding(),.13);put(s,4.0,whoosh(),.12);put(s,4.26,pop(62),.2) # selesai, HAH?!
for a in(6.4,10.85,13.15,25.25,31.5,33.7,37.55,41.45):put(s,a-.1,whoosh(),.15)  # pindah dunia
for i in range(9):put(s,6.75+i*.2,pop(72+i%5),.06)                    # koper + melanin pergi
put(s,9.75,thud(),.42);put(s,9.75,down(),.07)                         # SALAH!
for i in range(5):put(s,10.05+i*.07,pop(66+i),.05)
for i in range(14):put(s,14.6+i*.15,pop(84+i%5),.035)                 # partikel jatuh
put(s,16.9,ding(),.07)
for i in range(5):put(s,17.75+i*.22,pop(88+i),.055)                   # sinar memantul
put(s,21.8,pop(72),.12);put(s,23.2,ding(),.06)
put(s,25.95,gosok(2.1),.08);put(s,28.25,ding(),.1)                    # wajah cerah
for a in(29.95,30.5,31.0):put(s,a,noise(1.0,500,3800)*np.hanning(int(SR)),.09)  # air
put(s,31.9,noise(1.7,400,3600)*np.hanning(int(1.7*SR)),.13)
put(s,34.4,pop(66),.08);put(s,35.15,gosok(.9),.09);put(s,36.35,ding(),.08)      # foundation didorong
put(s,38.6,ding(),.1)
for i in range(6):put(s,38.75+i*.1,pop(78+i),.05)
put(s,42.0,pop(80),.08)
for a in(42.5,43.0,43.7,44.2):put(s,a,gosok(.45),.07)                 # ratakan
put(s,44.65,whoosh(),.17);put(s,45.4,pop(64),.16);put(s,45.95,thud(),.14);put(s,47.1,whoosh(),.1);put(s,47.95,ding(),.09)
for a in(49.5,49.68):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','toneup_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
