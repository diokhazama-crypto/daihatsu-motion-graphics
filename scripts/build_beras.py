"""Suara video Beras: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/beras_voice.flac -> public/beras_audio.wav, src/beras/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1707; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','beras_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','beras'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','beras','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
def desis(d): return noise(d,2500,9000)*np.minimum(1,tt(d)/.05)*np.minimum(1,(d-tt(d))/.25)   # butir beras mengguyur
def plok(): return thud()*.7+noise(.25,300,2200)*np.exp(-tt(.25)*38)                      # nasi menempel
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
SAINS=lambda t:9.3<=t<19.1 or 24.8<=t<43.1
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=SAINS(t)
    if 46.7<=t<47.95 or 4.8<=t<5.6: continue  # hening sebentar waktu "MITOS?" dan "JANGAN YA!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
# hook: guyuran beras + bunyi butir membentur
put(s,0,desis(2.35),.1);put(s,0,thud(),.4)
for i in range(26):put(s,.05+i*.085,pop(84+i*5%9),.03)
for a in(2.4,4.7,21.85,38.25,43.2):put(s,a-.38,whoosh(),.17);put(s,a-.3,desis(.5),.05)   # sapuan beras
for a in(9.0,19.12,24.62,47.92,53.42):put(s,a-.05,whoosh(),.16)                          # lingkaran pindah dunia
for i in range(4):put(s,2.75+i*.45,gosok(.35),.06)                                       # usap pipi
for a in(3.0,3.5,4.0):put(s,a,ding(),.03)                                                # kilau
put(s,4.95,thud(),.42);put(s,4.95,down(),.06)                                            # cap MITOS?
for i in range(8):put(s,5.1+i*.2,pop(86-i%4),.025)                                       # sisa beras rontok
put(s,7.25,pop(76),.12);put(s,7.6,ding(),.05)                                            # butir beras muncul
put(s,10.9,whoosh(),.1);put(s,11.0,noise(.35,700,3500)*np.exp(-tt(.35)*14),.14);put(s,11.95,ding(),.06)  # kulit ari membuka
for a in(11.6,11.85):put(s,a,pop(74),.1)                                                 # label
for i in range(8):put(s,12.9+i*.19,pop(65+i%6*2),.06)                                   # senyawa bermunculan
put(s,14.85,whoosh(),.08);put(s,15.1,pop(72),.14)
for i in range(4):put(s,16.74+i*.14,pop(74+i*2),.1)                                      # tokoh fenolik
for i in range(5):put(s,17.6+i*.07,ding(),.028)                                          # elektron menyala
for a in(19.75,19.93,20.11):put(s,a,pop(78),.09)                                        # tanda tanya
for a in(20.0,20.2):put(s,a,pop(70),.06)
for i in range(4):put(s,22.0+i*.35,whoosh(),.05)                                         # asap datang
for i,a in enumerate((25.3,25.65,26.0,26.4,26.75,27.1)):
    put(s,a-.42,whoosh(),.05);put(s,a,thud(),.24);put(s,a+.08,pop(58+i),.12)             # mendarat, radikal lahir
put(s,27.75,whoosh(),.2);put(s,28.25,thud(),.5);put(s,28.25,down(),.09)                  # SERBUUU
for i in range(18):put(s,29.1+i*.24,pop(50+i%3),.05)                                     # gerombolan melompat
for a in(31.3,31.8,32.3):put(s,a,noise(.2,900,4000)*np.exp(-tt(.2)*30),.07)              # sel retak
for i in range(4):put(s,33.65+i*.16,whoosh(),.07);put(s,34.4+i*.16,pop(76+i),.07)        # penjaga meluncur
for i,a in enumerate((34.75,34.95,35.3,35.55,35.85,36.1,36.4,36.7)):put(s,a-.4,pop(80),.04);put(s,a,ding(),.05);put(s,a,pop(72+i),.09)  # dinetralkan
put(s,37.0,pop(74),.1)
for i in range(16):put(s,38.6+i*.15,pop(82+i%5),.022)                                    # beras masuk mesin
for i in range(7):put(s,38.7+i*.5,thud(),.09)                                            # mesin bekerja
for i,a in enumerate((39.75,40.45,41.15,41.85)):put(s,a+.2,pop(68+i*2),.14);put(s,a+.25,ding(),.035)     # wadah keluar
for a in(44.35,44.85):put(s,a,gosok(.3),.08);put(s,a+.1,pop(55),.07)                     # ambil nasi
for a in(45.55,46.15):put(s,a,plok(),.42);put(s,a+.04,pop(56),.1)                        # nasi menempel
put(s,46.75,thud(),.45);put(s,46.75,down(),.07)                                          # JANGAN YA!
put(s,48.15,whoosh(),.08);put(s,48.55,thud(),.42);put(s,48.6,desis(.5),.05)              # sachet mendarat
for i in range(10):put(s,48.62+i*.06,pop(82-i%4),.03)
put(s,48.75,pop(70),.09);put(s,49.75,ding(),.09);put(s,50.9,whoosh(),.06);put(s,51.7,ding(),.05)
for i in range(3):put(s,54.0+i*.12,pop(74+i*2),.09)                                      # tokoh kecil
for a in(54.35,54.8):put(s,a,pop(76),.13)                                                # tombol
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','beras_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
