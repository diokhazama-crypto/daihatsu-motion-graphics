"""Musik cinematic + deru drone + suara kota, semuanya sintesis -> public/drone/audio.wav"""
import os, wave, numpy as np
from camera import *
SR = 44100; N = int(DUR*SR); t = np.arange(N)/SR; R = np.random.default_rng(3); mix = np.zeros((N, 2)); wet = np.zeros((N, 2))
hz = lambda m: 440*2**((m-69)/12)
def put(sig, at, pan=0, g=1, send=.3):
    i = int(at*SR); 
    if i >= N: return
    s = sig[:N-i]; st = np.stack([s*np.sqrt((1-pan)/2), s*np.sqrt((1+pan)/2)], 1)*g*1.41; mix[i:i+len(s)] += st; wet[i:i+len(s)] += st*send
def filt(x, lo, hi):
    F_ = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); F_ *= 1/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)); return np.fft.irfft(F_, len(x))
BPM = 100; B = 60/BPM; BAR = 4*B     # 20 bar = 48 dtk
CH = [(50,[62,66,69,74]),(47,[59,62,66,71]),(43,[59,62,67,71]),(45,[57,61,64,69])]   # D  Bm  G  A
def pad(m, d):
    x = np.arange(int((d+1.2)*SR))/SR; s = sum(np.sin(2*np.pi*hz(m)*(1+dt)*x*k+p)/k**1.7 for dt, p in ((-.002,0),(.0023,1),(0,2)) for k in (1,2,3,4))
    return s*np.minimum(x/.7,1)*np.clip((d+1.2-x)/1.2,0,1)*.05
def pluck(m, d=1.1):
    x = np.arange(int(d*SR))/SR; f = hz(m); return (np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*5)+.2*np.sin(6*np.pi*f*x)*np.exp(-x*9))*np.exp(-x*4.2)*np.minimum(x/.004,1)
kx = np.arange(int(.45*SR))/SR; kick = np.sin(2*np.pi*(46*kx+7*(1-np.exp(-kx*28))))*np.exp(-kx*8.5)
nx = np.arange(int(.22*SR))/SR; clap = filt(R.normal(size=len(nx)),900,6500)*np.exp(-nx*20)
hx = np.arange(int(.07*SR))/SR; hat = filt(R.normal(size=len(hx)),6500,15000)*np.exp(-hx*60)
for b in range(20):
    at = b*BAR; bass, ch = CH[b % 4]; full = 3 <= b < 17; mid = b >= 2
    for i, m in enumerate(ch): put(pad(m, BAR), at, (i-1.5)*.4, .8, .5)
    x = np.arange(int(BAR*SR))/SR
    put(np.sin(2*np.pi*hz(bass-12)*x)*np.minimum(x/.03,1)*np.clip((BAR-x)/.15,0,1), at, 0, .15 if mid else .08, 0)
    for k in range(8):
        if b < 1: break
        m = [ch[0],ch[2],ch[3],ch[1]+12,ch[2],ch[3],ch[1]+12,ch[2]+12][k]; put(pluck(m), at+k*B/2, .5*(-1)**k, .085 if mid else .05, .7)
    if full:
        for q in range(4):
            put(kick, at+q*B, 0, .42 if q % 2 == 0 else .3, 0); put(hat, at+q*B+B/2, .25, .10, .1)
            if q % 2: put(clap, at+q*B, 0, .15, .4)
    if b >= 8 and b % 2 == 0:
        for k, m in enumerate((78,81,83,81)): put(pluck(m,1.8), at+k*BAR/2+B, -.2, .07, 1)
# deru angin mengikuti kecepatan drone
v = np.interp(t, np.arange(0, DUR, .02), [speed_at(a) for a in np.arange(0, DUR, .02)]); vv = np.clip(v/40, 0, 1)**.75
n = R.normal(size=N); wind = filt(n,120,700)*vv*.55+filt(n,700,3200)*vv**1.8*.9
f = 95+vv*85; mot = sum(np.sin(2*np.pi*np.cumsum(f*k*d)/SR)/k for k in (1,2,3) for d in (1,1.013))*(.010+.03*vv)
put(wind+mot, 0, 0, .34, .15)
amb = filt(R.normal(size=N),150,900)*(.6+.4*np.sin(t*.7)); near = np.clip(np.interp(t,[0,5,8,28,31,40,48],[.2,.4,1,1,.4,.6,.4]),0,1); put(amb*near, 0, 0, .05, 0)
for at in (39.0,): x = np.arange(int(3*SR))/SR; put(np.sin(2*np.pi*(38*x+9*(1-np.exp(-x*9))))*np.exp(-x*1.9), at+.0, 0, .5, .3)
# gema
L = int(2.4*SR); ir = np.stack([filt(R.normal(size=L),200,5000)*np.exp(-np.arange(L)/SR*2.6) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); M_ = N+L
rev = np.stack([np.fft.irfft(np.fft.rfft(wet[:,c], M_)*np.fft.rfft(ir[:,c], M_), M_)[:N] for c in (0,1)], 1); y = mix+.5*rev
y *= np.minimum(t/.8, 1)[:,None]*np.clip((DUR-t)/2.2, 0, 1)[:,None]; y = np.tanh(y/np.abs(y).max()*2.0); y *= .89/np.abs(y).max()
o = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../public/drone"); os.makedirs(o, exist_ok=True)
with wave.open(o+"/audio.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype("<i2").tobytes())
