"""Suara video Kebanyakan: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/kebanyakan_voice.flac -> public/kebanyakan_audio.wav, src/kebanyakan/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1962; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','kebanyakan_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','kebanyakan'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','kebanyakan','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=11.6<=t<28.6
    if 4.6<=t<6.2 or 60.5<=t<61.6: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
def boing(f0=180,d=.4):
    t=tt(d);return np.sin(2*np.pi*(f0*t+40/(2*np.pi)*np.sin(2*np.pi*9*t)*.5+f0*.9*t**2))*np.exp(-t*8)
def retak(): # pecahan kecil beruntun
    x=np.zeros(int(.4*SR))
    for a in(0,.05,.09,.16,.21):
        c=noise(.05,1500,9000)*np.exp(-tt(.05)*70);i=int(a*SR);x[i:i+len(c)]+=c
    return x
def ledak():
    t=tt(1.1);return noise(1.1,30,900)*np.exp(-t*4.2)+.9*np.sin(2*np.pi*(38*t+4*(1-np.exp(-14*t))))*np.exp(-t*5)
def koin():
    t=tt(.3);return (np.sin(2*np.pi*1976*t)*(t<.07)+np.sin(2*np.pi*2637*t)*(t>=.07))*np.exp(-t*11)
def ciprat(): return noise(.28,500,3500)*np.hanning(int(.28*SR))
def gelembung(m): 
    t=tt(.09);return np.sin(2*np.pi*(hz(m)*t+2600*t**2))*np.sin(np.pi*t/.09)
# --- hook: hujan botol
put(s,0,thud(),.4);put(s,0,ciprat(),.14);put(s,.02,whoosh(),.12)
for i in range(24):put(s,.3+i/24*3.8,pop(56+(i*5)%14),.06)            # botol mendarat di tumpukan
for a in(.75,1.75):put(s,a,thud(),.42);put(s,a,boing(150),.13)        # benda besar menekan kepala
for a in(.35,.7,1.3,1.9):put(s,a,ciprat(),.13)                        # krim muncrat
for i in range(5):put(s,2.85+i*.36,ding(),.03+.004*i)                 # kilau glowing
put(s,4.83,thud(),.45);put(s,4.83,down(),.07)                         # SALAH!
for i in range(6):put(s,5.1+i*.1,pop(52+i%3*4),.09)                   # menara runtuh
# --- saldo
put(s,5.95,whoosh(),.17);put(s,6.55,thud(),.2)
for i in range(9):put(s,6.4+i*.36,koin(),.05)
for i in range(3):put(s,6.95+i*.5,pop(79+i*2),.07)
put(s,7.65,boing(260,.3),.08)                                         # kacamata hitam turun
# --- pindah dunia
for a in(9.55,11.35,33.85,43.75,53.7):put(s,a-.05,whoosh(),.16)
for a in(28.8,32.95,58.75,62.35):put(s,a-.35,whoosh(),.17)            # sapuan warna
# --- benteng
for i in range(4):put(s,12.05+i*.14,thud(),.14);put(s,12.05+i*.14,pop(60+i*4),.05)
for a in(12.4,15.15,18.05,29.1,30.8,44.4):put(s,a,pop(79),.07)        # judul
for a in(13.38,13.98):put(s,a,pop(74),.09)
for i in range(8):put(s,15.5+i*.36,gelembung(70+i%5),.06)             # air mentok
for i in range(5):
    for n in range(3):
        a=17.75+i*.27+n*1.35+.7
        if a<21.6:put(s,a,boing(300+30*i,.25),.075)                   # iritan memantul
for i,a in enumerate((22.35,22.75,23.15,23.55,23.95)):put(s,a,thud(),.27);put(s,a,pop(54+i*2),.07)
for a in(25.0,25.7,26.4,27.3):put(s,a,thud(),.45);put(s,a+.03,retak(),.13)
for a in(26.45,27.35):put(s,a+.05,down(),.03)                         # bata atas jatuh
put(s,26.6,pop(70),.08)
# --- kembar
for i in range(3):put(s,28.75+i*.12,pop(62+i*4),.1);put(s,30.8+i*.16,whoosh(),.1);put(s,31.45+i*.16,ding(),.05)
# --- hook tengah: pukulan
put(s,33.28,ledak(),.42);put(s,33.28,thud(),.4);put(s,33.3,retak(),.2)
for i in range(5):put(s,33.4+i*.07,pop(50+i*3),.06)
# --- akibat
for a in(35.1,35.8,37.0):put(s,a,pop(66),.11)
put(s,38.24,thud(),.3)
for i in range(8):put(s,38.25+i*.16,noise(.05,3000,9000)*np.exp(-tt(.05)*60),.045)
# --- berapa
for i in range(10):put(s,39.8+i*.07,pop(64+i),.05)
for a in(39.95,41.05,42.05):put(s,a,boing(220,.3),.09)
for a in(43.0,43.2):put(s,a,whoosh(),.13)
# --- tiga produk
for i in range(3):put(s,44.12+i*.28,thud(),.24);put(s,44.14+i*.28,pop(67+i*4),.1)
for a in(48.45,50.25,51.95):put(s,a-.1,whoosh(),.07);put(s,a+.55,pop(74),.09)
for i in range(6):put(s,48.6+i*.27,gelembung(76+i%4),.05)             # busa
for i in range(3):put(s,50.5+i*.4,gelembung(64+i*3),.06)              # tetes
put(s,52.1,ding(),.08)                                                # matahari
for h in(45.6,46.8):
    for i in range(3):put(s,h+.12+i*.24,pop(67+i*4),.08)              # lompat bergiliran
# --- adaptasi
put(s,54.4,pop(74),.08);put(s,56.2,ding(),.08);put(s,56.4,boing(240,.4),.1);put(s,57.0,thud(),.22);put(s,57.02,pop(79),.09)
# --- laboratorium
for i in range(10):put(s,59.0+i*.155,gelembung(60+(i*3)%9+i),.05+.004*i)
put(s,60.6,ledak(),.5);put(s,60.6,thud(),.4)
put(s,60.75,boing(170,.4),.1);put(s,61.33,thud(),.3)
# --- penutup
for a in(62.72,62.9):put(s,a,pop(76),.13)
put(s,64.9,ding(),.06)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.58*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','kebanyakan_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
