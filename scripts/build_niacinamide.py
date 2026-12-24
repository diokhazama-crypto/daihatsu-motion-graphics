"""Suara video Niacinamide: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/niacinamide_voice.flac -> public/niacinamide_audio.wav, src/niacinamide/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1839; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','niacinamide_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','niacinamide'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','niacinamide','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=11.6<=t<33.2
    if 3.8<=t<5.5: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
for a,g in((0,.5),(.7,.32),(1.46,.5)):put(s,a,thud(),g);put(s,a,pop(60),.12)      # pukulan
put(s,1.7,down(),.05)
for a in(2.55,3.15):put(s,a,pop(79),.07)                              # 10% jingkrak
put(s,3.95,thud(),.42);put(s,3.95,down(),.07)                         # SALAH!
for a in(5.5,53.9):put(s,a-.35,whoosh(),.17)                          # sapuan warna
for a in(11.5,33.15,37.8,43.0,49.05,58.15):put(s,a-.05,whoosh(),.16)  # pindah dunia
put(s,7.6,whoosh(),.06);put(s,10,ding(),.05)                          # kaca pembesar
put(s,13.85,pop(76),.1);put(s,14.6,whoosh(),.07);put(s,15.42,pop(62),.16)
for i in range(7):put(s,15.45+i*.05,pop(82-i),.045)                   # cipratan serum
for a in(12.2,19.52,22.8,26.22,29.5,51.4):put(s,a,pop(79),.08)        # judul
for i in range(10):put(s,20.7+i*.17,pop(67+i%4),.04)                  # butir melanin
for i in range(5):put(s,24.15+i*.26,pop(72+i),.08)                    # paket jadi
for i in range(8):put(s,26.6+i*.34,pop(65+i%4),.035)                  # kiriman
for i in range(5):put(s,30.2+i*.13,pop(77+i),.07)                     # penjaga datang
for i in range(6):put(s,30.9+i*.38,pop(58),.05)                       # paket tertahan
put(s,34.35,pop(74),.08);put(s,37.0,ding(),.06)
for i in range(22):put(s,38.2+i*.18,pop(50+i%2),.045)                 # langkah lari
put(s,42.15,whoosh(),.08);put(s,42.36,thud(),.42)                     # tersandung
for i in range(3):put(s,43.9+i*.28,pop(72+i*2),.1)                    # tolok toleransi
put(s,47.55,ding(),.07);put(s,50.2,ding(),.1)
for i in range(6):put(s,54.1+i*.2,pop(50+i%2),.04)
for a in(55.75,55.97):put(s,a,whoosh(),.12)                           # coretan
put(s,57.22,thud(),.32)
for i in range(6):put(s,57.25+i*.07,pop(78+i),.05)
for a in(58.97,59.15):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','niacinamide_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
