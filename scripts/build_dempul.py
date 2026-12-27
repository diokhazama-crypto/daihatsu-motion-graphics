"""Suara video Dempul: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/dempul_voice.flac -> public/dempul_audio.wav, src/dempul/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1863; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','dempul_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
os.makedirs(os.path.join(ROOT,'src','dempul'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','dempul','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
def retak(k): # bunyi retak: beberapa klik pendek
    r=np.random.default_rng(k);y=np.zeros(int(.4*SR))
    for j in range(9):
        i=int((r.random()**1.6)*.32*SR);n=int(.012*SR);y[i:i+n]+=r.normal(0,1,n)*np.exp(-np.arange(n)/(n*.18))*(.5+r.random()*.5)
    return y*.5
def tik(): t=tt(.05);return np.sin(2*np.pi*2300*t)*np.exp(-t*140)+.4*noise(.05,3000,8000)*np.exp(-t*220)
def tepuk(): t=tt(.14);return (np.sin(2*np.pi*210*t)*.6+.5*noise(.14,500,2600))*np.exp(-t*42)
def gulung(d): return noise(d,60,420)*np.minimum(1,tt(d)/.5)*np.minimum(1,(d-tt(d))/.9)  # gemuruh ombak
def kepul(): t=tt(.5);return noise(.5,900,4200)*np.exp(-t*9)*np.minimum(1,t/.02)
def kresek(d): t=tt(d);return noise(d,2500,8000)*np.hanning(int(d*SR))*(.4+.6*(np.sin(2*np.pi*23*t)>.2))
def kilat(b):
    y=np.zeros(int(1.4*SR))
    for j,n in enumerate((0,4,7,12)):
        q=pluck(b+n,.9);i=int(j*.07*SR);y[i:i+len(q)]+=q[:len(y)-i]
    return y
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=10.4<=t<19.8
    if 40.5<=t<42.3 or 33.0<=t<33.6: continue  # hening sebentar: "NGGAK PERLU!" dan sebelum banjir
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if 33.6<=t<37.2 and e%2==0:put(m,t,bass(r),.1)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
# --- hook: rol cat & kape
for i in range(5):put(s,.05+i*.62,gosok(.5),.09)
for a in(.1,.9,2.0,2.7):put(s,a,kepul(),.055)
put(s,1.1,retak(1),.42);put(s,1.18,thud(),.16);put(s,1.45,retak(2),.2);put(s,2.1,retak(3),.13)
for i in range(16):put(s,3.1+1.5*(i/16)**1.15,tik(),.075)            # jam berputar
put(s,2.95,whoosh(),.12);put(s,3.6,gosok(1.3),.1);put(s,4.95,kilat(76),.11)
for a in(4.7,4.85):put(s,a,pop(70),.09)
put(s,5.15,pop(74),.1)                                               # foto TADI
# --- sebum mengintip, menyelam
put(s,6.9,pop(79),.14);put(s,7.6,pop(83),.08)
for i in range(6):put(s,8.05+i*.17,pop(74+2*i),.06)
put(s,9.6,whoosh(),.15);put(s,10.1,whoosh(),.17)
for i in range(16):put(s,10.7+i*.2,pop(62+(i*5)%9),.035)             # gelembung kelenjar
for i in range(7):put(s,13.05+i*.34,pop(76+i%4),.07)                 # tetes keluar pori
for a in(14.0,14.9):put(s,a,kepul(),.06)
for i in range(6):put(s,14.6+i*.1,pop(86-i),.03)                     # cahaya menyebar
for i in range(7):put(s,16.1+i*.13,pop(68+i),.07)                    # memeluk bedak
put(s,17.35,kilat(72),.1);put(s,19.55,whoosh(),.15)
put(s,22.4,down(),.035);put(s,25.75,pop(74),.1);put(s,26.2,kilat(79),.05)
# --- beda kulit, beda produk
put(s,29.05,whoosh(),.16)
for i in range(3):put(s,29.75+i*.22,pop(72+3*i),.08)
for i in range(3):put(s,31.15+i*.18,pop(66+3*i),.09)
# --- banjir
put(s,33.25,whoosh(),.18);put(s,33.4,gulung(4.0),.3)
for i in range(4):put(s,33.7+i*.85,noise(.8,500,2600)*np.hanning(int(.8*SR)),.07)
for i in range(11):put(s,34+i*.3,pop(78+(i*7)%8),.035)
put(s,34.95,thud(),.13);put(s,35.8,down(),.07);put(s,37.0,whoosh(),.14)
# --- menunggu
for i in range(7):put(s,38.75+i*.25,tik(),.09)
put(s,40.57,thud(),.42);put(s,40.57,down(),.05);put(s,40.7,down(),.05)
put(s,42.95,whoosh(),.17)
for i in range(3):put(s,43.25+i*.12,pop(68+2*i),.07)
for a in(43.75,44.25,44.75):put(s,a,pop(70),.06);put(s,a,tepuk(),.08)
for a in(46.1,46.5,46.9,48.0,48.45,48.9):put(s,a,tepuk(),.16)
put(s,47.4,pop(78),.08)
for a in(50.55,50.95):put(s,a,tepuk(),.1);put(s,a,kepul(),.055)
put(s,51.9,kilat(64),.05);put(s,53.85,kresek(.45),.05);put(s,53.95,tepuk(),.08);put(s,55.25,kresek(.7),.07);put(s,55.95,ding(),.06)
put(s,56.4,pop(66),.08);put(s,57.0,thud(),.2);put(s,57.85,down(),.06)
put(s,58.6,kilat(74),.06)
for a in(58.95,59.13):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','dempul_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
