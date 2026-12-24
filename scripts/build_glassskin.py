"""Suara video GlassSkin: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/glassskin_voice.flac -> public/glassskin_audio.wav, src/glassskin/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, marimba, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1866; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','glassskin_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','glassskin'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','glassskin','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=10.7<=t<29.3 or 32.4<=t<39.1
    if 5.3<=t<6.8: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
# ---- efek: waktu sama dengan src/glassskin/waktu.ts
def ting(): t=tt(1.4); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2093,3.2),(3136,4.2),(4186,6),(5274,8)))/4
def boing(m=52): t=tt(.42); return np.sin(2*np.pi*(hz(m)*t+(hz(m)*.9)*t**2+1.1*np.sin(2*np.pi*11*t)*np.exp(-t*6)))*np.exp(-t*7)
def luncur(d,a=900,b=420): t=tt(d); return np.sin(2*np.pi*(a*t+(b-a)/(2*d)*t**2))*np.sin(np.pi*t/d)**1.2
def gluk(m=60): t=tt(.16); return np.sin(2*np.pi*(hz(m)*t+1500*t**2))*np.exp(-t*20)*np.minimum(1,t/.008)
def krak(): return noise(.2,500,5000)*np.exp(-tt(.2)*26)
kenaKasar=[21.1+i*.16 for i in range(16)];kenaRata=[25.35+i*.52 for i in range(5)];minum=[34.25+((i*7)%15)*.115 for i in range(15)];lompat=[36.65,37.35,38.05,38.75]
put(s,0,ting(),.2);put(s,0,luncur(.95,1100,500),.07)                    # TING + luncur pipi kiri
put(s,1.2,whoosh(),.09);put(s,1.55,ting(),.13);put(s,1.6,luncur(.75,900,1300),.06);put(s,2.35,whoosh(),.12)   # luncur hidung, terlempar ke layar
put(s,3.1,ting(),.16);put(s,3.15,luncur(.95,1200,480),.065);put(s,4.12,pop(70),.08)
put(s,5.42,thud(),.45);put(s,5.42,down(),.07)                           # SALAH!
put(s,6.45,whoosh(),.18);put(s,7.25,luncur(1.2,500,1000),.04);put(s,7.4,whoosh(),.1);put(s,8.3,ting(),.09)    # sapuan, kulit sawo matang
for i in range(4):put(s,8.58+i*.16,pop(72+i*3),.1);put(s,9.05+i*.16,ding(),.03)
for a in(10.62,29.2,32.2,38.95,50.2,56.05):put(s,a-.05,whoosh(),.16)    # pindah dunia
put(s,11.12,thud(),.3);put(s,11.57,thud(),.3);put(s,11.75,pop(79),.08);put(s,12.8,whoosh(),.08);put(s,13.3,ting(),.1)
for i in range(9):put(s,15.72+i*.24,pop(52+(i*5)%9),.07);put(s,15.74+i*.24,krak(),.03)                        # tersandung-sandung
put(s,17.65,whoosh(),.07);put(s,17.8,luncur(1.15,700,1100),.045);put(s,19.0,luncur(1.3,1100,700),.04);put(s,18.9,ting(),.08)
for i,a in enumerate(kenaKasar):put(s,a,pop(55+(i*7)%17),.1);put(s,a,krak(),.05)                              # buyar
put(s,22.05,luncur(.5,500,1500),.08);put(s,22.55,thud(),.5);put(s,22.55,krak(),.12);put(s,23.4,luncur(.85,1000,380),.07)  # menabrak layar, melorot
for i,a in enumerate(kenaRata):
    for n in(0,4,7):put(s,a,marimba([60,62,64,65,67][i]+n+12,.5),.07)   # pantul serempak
put(s,27.55,whoosh(),.08)
for i in range(6):put(s,28.1+i*.05,pop(72+i),.04)
put(s,28.25,pop(70),.08);put(s,28.45,pop(76),.08);put(s,28.55,ting(),.1)
for a in minum:put(s,a-1.2,luncur(.5,1300,600),.012);put(s,a-.6,gluk(74),.05);put(s,a-.08,gluk(60),.1);put(s,a+.1,pop(67),.04)   # tetes jatuh, diteguk
for i,a in enumerate(lompat):put(s,a,boing(50+i*2),.16)                 # kenyal
for i in range(4):put(s,36.25+i*.13,ding(),.03)
for i in range(5):put(s,39.95+i*.13,pop(72+i*2),.07)                    # lampu cahaya datang
put(s,41.05,ting(),.2);put(s,41.95,ting(),.1);put(s,42.8,ting(),.07)
put(s,44.4,whoosh(),.09);put(s,45.35,down(),.05);put(s,45.32,thud(),.18);put(s,47.0,whoosh(),.09)
put(s,47.45,pop(70),.08);put(s,48.2,boing(58),.09);put(s,49.15,whoosh(),.06);put(s,49.7,gluk(70),.1);put(s,49.75,ting(),.13)
for i in range(6):put(s,48.0+i*.28,gluk(62+i*2),.03)                    # kelembapan terisi
put(s,50.6,thud(),.25);put(s,50.95,pop(76),.08)
for i in range(7):put(s,52.0+i*.15,pop(48+i%2*3),.06+.008*i)            # kado bergetar
put(s,53.08,pop(60),.2);put(s,53.08,whoosh(),.16);put(s,53.3,ting(),.12)
for i in range(5):put(s,53.2+i*.13,pop(70+i*2),.09);put(s,53.75+i*.13,thud(),.07)
put(s,57.5,ding(),.09);put(s,56.75,pop(72),.05)
for a in(59.6,59.97,60.17):put(s,a,pop(76),.12)
put(s,60.02,ting(),.09)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','glassskin_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
