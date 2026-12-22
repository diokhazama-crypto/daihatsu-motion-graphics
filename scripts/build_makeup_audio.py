"""Musik + efek suara untuk video makeup 10 detik -> public/makeup_audio.wav"""
import os, wave, numpy as np
from build_animasi import ROOT, SR, pluck, bass, kick, clap, shaker, whoosh, pop, ding, noise
D=10.0;N=int(D*SR);m=np.zeros(N)
def put(t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;m[i:i+len(x)]+=x
st=.25;ch=[(41,(65,69,72,76)),(43,(67,71,74,76)),(40,(64,67,71,74)),(45,(64,69,72,76))]
for k in range(int(D/st)-2):
    r,tr=ch[(k//8)%4];t=k*st;e=k%8
    put(t,pluck(tr[[0,2,1,3,2,3,1,2][e]],.9),.2)
    if e in(0,3,6):put(t,bass(r),.3)
    if t>=1.7:
        if e%4==0:put(t,kick(),.32)
        if e%4==2:put(t,clap(),.13)
        put(t,shaker(),.05)
for t in(1.35,6.9,7.8,8.5):put(t,whoosh(),.22)
for t in(1.75,3.0,4.3,5.7):put(t,pop(79),.28);put(t+1.05,ding(),.12)
def usap(t,d,g):
    x=noise(d,2500,9000)*np.hanning(int(d*SR));put(t,x,g)
for i in range(4):put(2.0+i*.24,pop(62),.12)
for i in range(4):usap(3.2+i*.24,.18,.06);usap(4.5+i*.25,.16,.045)
usap(5.95,.75,.05);put(9.0,ding(),.25)
for i,n in enumerate((72,76,79,84)):put(9.05+i*.09,pluck(n,.9),.2)
m=np.tanh(m*1.3);m[-SR//3:]*=np.linspace(1,0,SR//3);m*=.8/np.abs(m).max()
with wave.open(os.path.join(ROOT,'public','makeup_audio.wav'),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
print('ok')
