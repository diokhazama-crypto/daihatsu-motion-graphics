"""Suara video Cocok: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/cocok_voice.flac -> public/cocok_audio.wav, src/cocok/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1731; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','cocok_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','cocok'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','cocok','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=15.9<=t<38.8
    if 8.1<=t<9.6: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
def P(a,n,g): put(s,a,pop(n),g)
# ---- hook: krim dioles, bintik muncul (waktu sama dengan POP di src/cocok/tokoh.ts)
for a in(0.05,.55,1.1,1.65):put(s,a,gosok(.4),.05)
put(s,0,thud(),.3);put(s,0,ding(),.09);put(s,1.2,ding(),.05)
for i,a in enumerate((0,.1,.42,2.75,3.0,3.72,3.92,4.32,4.66)):P(a,70+(i*3)%11,.17)
put(s,2.4,whoosh(),.13)                                  # garis tengah bergeser
put(s,5.45,whoosh(),.18)                                 # sapuan krim
put(s,5.95,whoosh(),.05);P(6.0,66,.07)                   # kaca pembesar
put(s,7.38,thud(),.42);P(7.38,52,.12)                    # cap PALSU?

for i in range(3):P(7.82+i*.07,84-i*2,.05)              # bintik hilang
put(s,8.38,thud(),.45);put(s,8.38,down(),.08);put(s,8.5,whoosh(),.1)   # SALAH, cap jatuh
put(s,9.64,thud(),.34);P(9.66,74,.1)                     # BELUM TENTU
put(s,10.75,whoosh(),.12);P(11.55,76,.11);put(s,11.6,ding(),.05)       # teman datang
P(13.75,74,.12);P(14.1,69,.12)                           # gelembung kondisi kulit
put(s,15.85,whoosh(),.17);P(16.45,72,.09);P(16.57,75,.09)
for i in range(9):P(17.0+i*.15,60+(i*5)%9,.055)          # tetes sebum
put(s,18.45,ding(),.08);P(18.5,79,.09)                   # perisai
for i in range(6):P(18.75+i*.24,82+i%3,.045)             # butir air
put(s,20.2,whoosh(),.09);put(s,20.75,thud(),.4);P(20.77,58,.13)        # bahan mendarat
for i in range(4):P(20.9+i*.16,80-i,.075)                # hati & tanda seru
put(s,21.75,whoosh(),.13);put(s,22.45,whoosh(),.13);put(s,22.85,whoosh(),.2);put(s,23.0,thud(),.32)  # menyelam ke kulit
for i in range(5):P(23.05+i*.13,55+i*2,.1)               # rumah tumbuh
for i in range(12):P(23.4+i*.09,72+(i*5)%12,.055)        # penduduk muncul
put(s,24.3,ding(),.06);P(25.9,79,.09)
for i in range(12):P(24.9+i*.3,66+i%4,.022)              # lompat kecil
put(s,28.6,whoosh(),.17)                                 # kamera mundur
for i in range(5):P(28.95+i*.12,53+i*2,.08)
for i in range(12):P(29.15+i*.09,70+(i*7)%12,.04)
P(29.7,74,.09);P(29.95,71,.09);P(33.14,77,.09)
put(s,32.45,whoosh(),.12);put(s,33.0,thud(),.42);P(33.0,57,.15)        # krim jatuh di kota A
for i in range(5):P(33.05+i*.05,80-i*2,.05)
for i in range(4):put(s,33.35+i*.7,ding(),.05)
for i in range(10):P(33.3+i*.28,70+i%5,.035)             # pesta
put(s,36.2,whoosh(),.13);P(37.0,71,.09);put(s,36.75,thud(),.42);P(36.75,55,.15)                      # krim di kota B
for i in range(6):P(37.12+i*.1,68+i*2,.07)               # payung
for i in range(6):P(37.32+i*.13,60-i,.05)                # tanda tanya
put(s,38.7,whoosh(),.16)
P(41.97,77,.1)
for a in(42.15,42.6,43.05,43.45):put(s,a,gosok(.4),.06)  # krim diratakan
P(44.07,70,.1)
for i in range(10):P(44.27+i*.13,66+i,.08)               # kotak hari
put(s,45.5,whoosh(),.12);P(45.77,78,.1)
put(s,46.88,whoosh(),.16)
for i,a in enumerate((47.75,48.05,48.35,48.65,48.95,49.2)):put(s,a,thud(),.3);P(a,64+i*2,.1)         # produk mendarat
put(s,49.35,ding(),.1);P(48.0,79,.06)
for a in(50.55,51.15,51.75):put(s,a-.02,whoosh(),.07);P(a+.4,74,.11)   # maju satu per satu
put(s,52.2,whoosh(),.16)
P(54.8,62,.17);P(54.9,80,.12);put(s,54.85,thud(),.34);put(s,55.0,ding(),.07)                         # berganti
P(56.22,76,.14);P(56.84,79,.14);put(s,57.0,ding(),.06)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','cocok_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
