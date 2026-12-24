"""Suara video BuluMata: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/bulumata_voice.flac -> public/bulumata_audio.wav, src/bulumata/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1779; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','bulumata_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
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
json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','bulumata','mulut.json'),'w'))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def karet(d,a=180,b=620):                                             # karet ditarik: nada naik, berderit
    t=tt(d);u=t/d;f=a*(b/a)**u;ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)+.4*np.sin(2*ph))*(.55+.45*np.sin(2*np.pi*(14+18*u)*t))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.03)
def jepret(): t=tt(.22);return noise(.22,1200,9000)*np.exp(-t*45)+.8*np.sin(2*np.pi*(700*t-1300*t**2))*np.exp(-t*22)
def boing(): t=tt(.7);return np.sin(2*np.pi*(210*t+9*np.sin(2*np.pi*11*t)))*np.exp(-t*6)
def sobek(d=.35): t=tt(d);return noise(d,1500,8000)*(.4+.6*(np.sin(2*np.pi*70*t)>0))*np.sin(np.pi*np.minimum(1,t/d))**.6
def cling(): t=tt(.9);return sum(np.sin(2*np.pi*f*t)*g for f,g in((2093,1),(3136,.6),(4186,.35)))*np.exp(-t*5.5)
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=15.4<=t<42.6
    if 4.5<=t<6.6: continue  # hening sebentar waktu "SALAH!"
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
put(s,0,karet(1.28),.07);put(s,1.3,jepret(),.34);put(s,1.34,boing(),.12)                 # hook: molor lalu jepret
for i in range(9):put(s,1.4+i*.07,pop(88-i),.045)
for a in(1.95,2.25,2.85):put(s,a,cling(),.03)
put(s,3.35,pop(82),.12);put(s,3.45,down(),.045)                                          # helai terakhir jatuh
put(s,4.45,whoosh(),.16);put(s,4.8,thud(),.42);put(s,4.8,down(),.07)                      # SALAH!
put(s,7.4,pop(74),.1);put(s,8.4,whoosh(),.06);put(s,10.95,pop(66),.1)
put(s,13.4,karet(1.2),.07);put(s,14.62,jepret(),.34);put(s,14.66,boing(),.11)             # dicopot paksa
for a in(15.15,42.5,46.55,50.35,57.3):put(s,a,whoosh(),.17)                               # pindah dunia
for i in range(5):put(s,15.9+i*.2,pop(70+i*2),.08)                                        # bulu mata tumbuh
put(s,19.4,pop(79),.1)
for i in range(8):put(s,22+i*.35,pop(68+i),.04)
put(s,25.5,ding(),.06);put(s,26.95,whoosh(),.05);put(s,28.0,pop(80),.09)                  # istirahat, rontok, tumbuh lagi
put(s,30.6,thud(),.16);put(s,32.4,pop(64),.1);put(s,33.3,karet(1.95,140,460),.05)         # pita berlem menempel & ditarik
for i in range(4):put(s,35.28+i*.09,pop(62+i*4),.17)
put(s,35.3,jepret(),.18)
for a in(38.45,39.3,40.15):put(s,a,jepret(),.16);put(s,a+.02,pop(66),.1)                  # tarikan berulang
put(s,41.0,down(),.05)
put(s,43.55,sobek(1.8)*np.linspace(.3,1,len(sobek(1.8))),.045);put(s,45.42,sobek(),.2);put(s,45.5,boing(),.09)
put(s,48.0,ding(),.08)
for i in range(5):put(s,47.6+i*.12,pop(72+i*2),.06)
for i in range(5):put(s,51.42+i*.44,pop(76+i),.1)                                         # cluster menempel
put(s,53.45,cling(),.035);put(s,54.75,whoosh(),.04);put(s,56.35,whoosh(),.04)
for a in(57.95,58.12):put(s,a,pop(76),.13)
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//10;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','bulumata_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
