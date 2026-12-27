"""Suara suasana (sintesis): angin drone mengikuti kecepatan, ombak, burung camar, lalu lintas, motor lewat, 'klik' lampu menyala -> public/drone/sfx.wav"""
import os, wave, numpy as np
from camera import *
SR=48000; N=int(DUR*SR); t=np.arange(N)/SR; R=np.random.default_rng(8); mix=np.zeros((N,2))
def filt(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(x))
def env(*p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def st(x,g=1.,pan=0.): mix[:,0]+=x*g*np.sqrt((1-pan)/2)*1.41; mix[:,1]+=x*g*np.sqrt((1+pan)/2)*1.41
nz=lambda lo,hi:(lambda q:q/q.std())(filt(R.normal(size=N),lo,hi))
sp=np.interp(t,np.arange(0,DUR,.05),[speed_at(q) for q in np.arange(0,DUR,.05)]); w=np.clip(sp/28,0,1)**.8
dalam=env((12.2,0),(12.9,1),(17.3,1),(17.9,0))                       # di dalam showroom: suara luar teredam
for pan in (-.6,.6): st(nz(120,700)*(.012+.060*w)*(1-.7*dalam),1,pan); st(nz(900,3800)*.020*w**1.6*(1-.8*dalam),1,pan)   # angin
om=.35+.65*np.clip(np.sin(2*np.pi*t/4.3-.6),0,1)**1.6; st((nz(200,1100)*.5+nz(1400,6000)*.35)*om*env((0,.075),(3,.055),(5.6,0)),1,-.3)   # ombak
for a,p in ((1.0,.4),(1.35,.45),(3.1,-.5),(30.6,.5),(31.0,.4)):      # camar / burung
    k=(t>a)&(t<a+.32); x=t[k]-a; st_=np.zeros(N); st_[k]=np.sin(2*np.pi*(2100*x+900*x*np.sin(9*x)))*np.sin(np.pi*x/.32)**2; st(st_,.016,p)
jal=env((4.8,0),(7,1),(10.5,.8),(12.4,.12),(17.4,.12),(18.6,1),(24,.9),(28,.45),(31,.18),(37,.18),(40,.8),(48,.8)); st(nz(60,260)*.040*jal); st(nz(300,1200)*.012*jal)
for a,pan,f0,g in ((8.4,-1,92,.8),(10.0,1,118,.8),(19.6,1,100,1),(21.4,-1,126,.8),(23.4,1,84,.9),(40.6,-1,105,.7),(43.4,1,120,.7),(45.6,-1,95,.6)):   # kendaraan lewat
    x=t-a; e=np.exp(-(x/.55)**2); fr=f0*(1-.09*np.tanh(x*3)); ph=2*np.pi*np.cumsum(fr)/SR; s=sum(np.sin(ph*k+k)/k for k in range(1,9))*e*.022*g+nz(500,2500)*e*.018*g
    p=np.clip(pan*x*1.2,-.9,.9); mix[:,0]+=s*np.sqrt((1-p)/2)*1.41; mix[:,1]+=s*np.sqrt((1+p)/2)*1.41
st(nz(150,900)*.010*dalam)                                            # ruang showroom
for i,k in enumerate(NYALA if SENJA else ()): x=np.clip(t-NYALA[k],0,None); a=(t>=NYALA[k]); st(a*(np.sin(2*np.pi*58*x)*np.exp(-x*5)*.16+np.sin(2*np.pi*(660+110*i)*x)*np.exp(-x*7)*.020+filt(R.normal(size=N),1500,7000)*np.exp(-x*60)*.10),1,(-.4,-.1,.2,0)[i])   # lampu menyala
mix*=np.minimum(1,np.minimum(t/.5,(DUR-t)/2))[:,None]; print('puncak',abs(mix).max().round(3)); o=(np.clip(mix,-1,1)*32767).astype('<i2')
with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public/drone/sfx.wav'),'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(o.tobytes())
