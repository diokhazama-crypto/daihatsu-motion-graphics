"""Musik + efek suara untuk video gigi 10 detik -> public/gigi_audio.wav"""
import os, wave, numpy as np
from build_animasi import ROOT, SR, pluck, marimba, bass, kick, clap, shaker, whoosh, pop, ding, thud, down, noise
D=10.0;N=int(D*SR);m=np.zeros(N)
def put(t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;m[i:i+len(x)]+=x
st=.25;ch=[(36,(60,64,67,72)),(41,(60,65,69,72)),(43,(59,62,67,71)),(36,(60,64,67,72))]
for k in range(int(D/st)-2):
    r,tr=ch[(k//8)%4];t=k*st;e=k%8;dim=.45 if 4.3<=t<6.9 else 1
    put(t,pluck(tr[[0,2,3,2,1,3,2,1][e]],.8),.20*dim)
    if e in(0,3,6):put(t,bass(r),.3)
    if t>=2:
        if e%4==0:put(t,kick(),.3)
        if e%4==2:put(t,clap(),.12*dim)
        put(t,shaker(),.05)
for t in(1.8,4.15,6.72,8.3):put(t,whoosh(),.25)
for i in range(14):put(2.25+i*.09,pop(72+i%5),.13)
for i in range(9):put(3.1+i*.11,pop(60+i%3),.1)
for t in(4.75,5.35,5.95):put(t,pop(79),.28)
put(5.3,thud(),.3);put(6.3,down(),.3);put(6.35,thud(),.35)
for i in range(6):
    x=noise(.13,2500,9000);x=x*np.hanning(len(x));put(7.05+i*.143*2,x,.06)
put(7.8,ding(),.25);put(8.55,ding(),.3)
for i,n in enumerate((72,76,79,84)):put(9.0+i*.09,pluck(n,1.0),.22)
m=np.tanh(m*1.3);m[-SR//3:]*=np.linspace(1,0,SR//3);m*=.8/np.abs(m).max()
with wave.open(os.path.join(ROOT,'public','gigi_audio.wav'),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
print('ok')
