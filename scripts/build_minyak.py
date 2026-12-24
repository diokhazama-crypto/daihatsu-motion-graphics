"""Suara video kulit berminyak: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/minyak_voice.flac -> public/minyak_audio.wav, src/minyak/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1710; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','minyak_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','minyak'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','minyak','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
def tetes(m): t=tt(.16);f=hz(m)*(1+.9*np.exp(-t*38));return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*26)          # tetes air "plung"
def boing(): t=tt(.5);return np.sin(2*np.pi*(190*t+9*np.sin(2*np.pi*9*t)))*np.exp(-t*8)
def sembur(d,g=1): t=tt(d);return (noise(d,250,2600)*.8+noise(d,60,300)*.6)*np.minimum(1,(d-t)/.25)*np.minimum(1,.35+t/.05)*g
def splat(): t=tt(.3);return noise(.3,200,1800)*np.exp(-t*16)+np.sin(2*np.pi*(120*t-110*t**2))*np.exp(-t*14)*.7
def decit(): t=tt(.13);return np.sin(2*np.pi*(700*t+900*t**2))*np.sin(np.pi*t/.13)*.6
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=10<=t<42
    if 4.2<=t<5.7: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
put(s,0,thud(),.5);put(s,0,sembur(4.45),.085)                         # semburan minyak
for i in range(12):put(s,.35+i*.31,tetes(58+i%4),.05)                 # tetes minyak jatuh
put(s,2.12,pop(74),.13);put(s,2.75,whoosh(),.07);put(s,3.0,thud(),.3) # jar muncul, ditolak, tanda silang
put(s,4.4,thud(),.45);put(s,4.4,down(),.07);put(s,4.5,decit(),.06)    # SALAH!, menara miring
for a in(5.88,22.45,45.0):put(s,a-.4,whoosh(),.17)                    # sapuan warna
for a in(9.6,41.9,49.0):put(s,a-.02,whoosh(),.16)                     # iris
put(s,5.95,sembur(3.7),.04)
for a in(6.2,6.45):put(s,a,pop(70),.1)                                # pompa angguk muncul
for i in range(6):put(s,6.55+i*.604,decit(),.035)                     # pompa mengangguk
put(s,6.5,pop(76),.08);put(s,8.05,pop(68),.1);put(s,8.45,down(),.05)  # meteran minyak & air
for a in(11.75,14.3,16.35,20.75,22.75,35.2,38.95,46.15):put(s,a,pop(79),.08) # judul
for i in range(9):put(s,11.8+i*.5,pop(52+(i%2)*3),.045)               # mesin pabrik
for i in range(8):put(s,12.6+i*.4,tetes(64+i%4),.055)                 # sebum naik
put(s,14.8,sembur(.9),.03)
for i in range(10):put(s,16.6+i*.16,tetes(76+i%5),.06)                # tetes air di sel
put(s,20.9,ding(),.06)
for i in range(6):put(s,20.95+i*.12,tetes(82-i),.045)                 # manik air
for a in(23.75,24.75):put(s,a,boing(),.16);put(s,a,splat(),.12);put(s,a-.4,whoosh(),.05)  # mental
put(s,26.4,sembur(1.2),.13);put(s,26.95,splat(),.2)                   # minyak luber
put(s,27.7,whoosh(),.08);put(s,28.2,pop(60),.09)                      # turun ke gurun, papan
put(s,28.78,thud(),.4);put(s,29.0,pop(66),.1)                         # KEHAUSAN!, balon kata
for i in range(4):put(s,29.35+i*.4,noise(.16,700,3000)*np.hanning(int(.16*SR)),.045) # terengah
put(s,31.4,whoosh(),.12);put(s,32.1,pop(74),.12);put(s,32.3,ding(),.06);put(s,33.45,decit(),.06);put(s,33.75,whoosh(),.12);put(s,34.75,whoosh(),.08);put(s,34.42,splat(),.32)                    # gel jatuh
for i in range(7):put(s,34.5+i*.06,tetes(70-i),.045)
for a in(35.6,36.4):put(s,a,whoosh(),.06);put(s,a+1.15,pop(77),.12)   # humektan mendarat, gelembung pecah
for i in range(3):put(s,39.0+i*.34,decit(),.06)                       # tarik tali
put(s,39.6,sembur(.6),.035)
for i in range(12):put(s,39.3+i*.15,tetes(74+i%6),.05)                # air naik ke sel
for i in range(8):put(s,40.15+i*.06,pop(76+i),.04)                    # rantai memeluk
put(s,41.1,ding(),.09)
put(s,42.3,thud(),.42);put(s,43.4,decit(),.05);put(s,44.3,decit(),.05) # krim berat
put(s,45.15,whoosh(),.09);put(s,45.7,thud(),.36);put(s,45.75,ding(),.1) # botol mendarat
put(s,46.35,pop(74),.12);put(s,46.7,splat(),.08)                      # jar & gel
for a in(49.95,50.75,51.55):
    put(s,a-.12,gosok(.36),.09)                                       # tisu ditekan
    for q in(.12,.34):put(s,a+q+.38,pop(56),.055)                     # gumpalan jatuh
put(s,49.2,sembur(3.2),.02)
put(s,52.62,whoosh(),.09);put(s,53.02,splat(),.22)                    # tokoh air mendarat
for i in range(9):put(s,53.05+i*.05,tetes(84-i),.05)
put(s,53.4,ding(),.09)
for a in(54.75,54.9,54.97,55.3):put(s,a,pop(76),.1)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','minyak_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
