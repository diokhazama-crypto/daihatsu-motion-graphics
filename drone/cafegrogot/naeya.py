# Naeya by Alphaspot, Jl. DR. Cipto Mangunkusumo. Kedai kotak seng hitam, papan nama kuning di atap, jendela saji ber-kanopi buka ke atas. Acuan: foto malam Google Maps.
jalan(-13,-6); B=Batch(); X0,X1,YB,H=-3.0,3.0,2.6,2.85; W0,W1,Wz0,Wz1=-2.1,1.7,1.05,2.15
B.box('semen',-9,9,-6,6,-.1,.10); Z=.10; D='hitam'
def dinding(ax,a0,a1,w0,w1,c):      # dinding seng dengan bukaan; ax='x' muka, 'y' sisi kanan
    f=lambda s:(s,c) if ax=='x' else (c,s); seng(B,D,f(a0),f(w0),Z,H); seng(B,D,f(w1),f(a1),Z,H); seng(B,D,f(w0),f(w1),Z,Wz0); seng(B,D,f(w0),f(w1),Wz1,H)
dinding('x',X0,X1,W0,W1,0.); dinding('y',0,YB,.45,2.15,X1); seng(B,D,(X1,YB),(X0,YB),Z,H); seng(B,D,(X0,YB),(X0,0),Z,H)
B.box('hitam',X0-.15,X1+.15,-.15,YB+.15,H,H+.10); B.box('hitam',X0,X1,.05,YB,Z,Z+.05); B.box('abug',X0+.05,X1-.05,YB-.10,YB-.06,Z,H); B.box('abug',X0+.05,X0+.09,.05,YB,Z,H)
B.box('kayug',W0-.05,W1+.05,-.32,.35,Wz0-.05,Wz0); B.box('kayug',X1-.35,X1+.32,.40,2.2,Wz0-.05,Wz0)
# kanopi bukaan (daun jendela terangkat) digantung rantai
B.add('hitam',[(W0-.1,-.02,Wz1+.05),(W1+.1,-.02,Wz1+.05),(W1+.1,-1.15,Wz1+.22),(W0-.1,-1.15,Wz1+.22),(W0-.1,-.02,Wz1+.09),(W1+.1,-.02,Wz1+.09),(W1+.1,-1.15,Wz1+.26),(W0-.1,-1.15,Wz1+.26)],[(3,2,1,0),(4,5,6,7),(2,3,7,6),(0,3,7,4),(1,2,6,5)])
B.add('hitam',[(X1+.02,.35,Wz1+.05),(X1+.02,2.25,Wz1+.05),(X1+1.15,2.25,Wz1+.22),(X1+1.15,.35,Wz1+.22),(X1+.02,.35,Wz1+.09),(X1+.02,2.25,Wz1+.09),(X1+1.15,2.25,Wz1+.26),(X1+1.15,.35,Wz1+.26)],[(3,2,1,0),(4,5,6,7),(2,3,7,6),(0,3,7,4),(1,2,6,5)])
for a,c in (((W0+.1,-.03,H-.05),(W0+.1,-1.08,Wz1+.25)),((W1-.1,-.03,H-.05),(W1-.1,-1.08,Wz1+.25)),((X1+.03,.45,H-.05),(X1+1.08,.45,Wz1+.25)),((X1+.03,2.1,H-.05),(X1+1.08,2.1,Wz1+.25))): cap(B,'logam',a,c,.010,.010,6)
# isi: mesin kopi, botol, poster, papan menu
g=random.Random(6); mesin(B,-.5,.08,Wz0); botol(B,.55,1.55,.05,Wz0,8,g); [B.cyl('putihd',-1.85+k*.14,.0,.035,.045,Wz0,Wz0+.10,16) for k in range(5)]; botol(B,-2.0,1.4,YB-.22,1.55,20,g); B.box('kayug',-2.2,1.6,YB-.32,YB-.08,1.50,1.54)
for x,m in ((-1.9,'kertas2'),(-1.45,'oranyek'),(-1.0,'kertas2'),(.35,'kuningl'),(.8,'marun')): B.box('putihd',x-.17,x+.17,YB-.13,YB-.11,1.88,2.36); B.box(m,x-.15,x+.15,YB-.14,YB-.13,1.90,2.34)
B.box('gelapb',X1+.05,X1+.09,2.35-.02,2.58,1.0,2.3) if False else None
for x in (-1.3,.7): lampu_((x,1.1,H-.15),75,(1,.84,.60),.12)
lampu_((X1-.5,1.3,H-.15),45,(1,.84,.60),.1); lampu_((-.2,-.6,Wz1+.04),16,(1,.84,.60),.08); lampu_((X1+.6,1.3,Wz1+.04),14,(1,.84,.60),.08)
# papan nama menyala di atap
Yn=-.20; [B.box('hitam',x-.03,x+.03,Yn+.10,Yn+.16,H,H+.65) for x in (-1.9,-.3)]
xs=[-2.62,-1.98,-1.40,-.87,-.22]
for ch,x in zip('Naeya',xs): r=ch=='y'; teks(ch,x+.25,Yn-.05,H+.42,1.12 if not r else 1.25,'merahny' if r else 'kuningny',.03,.006); teks(ch,x+.25,Yn+.02,H+.42,1.12 if not r else 1.25,'hurufputih',.015,.028)
teks('By ALPHASPOT',-1.15,Yn-.05,H+.14,.22,'hurufputih',.01); lampu_((1,-5.5,4.6),170,(1,.82,.60),.3,(0,0,1.2),85); lampu_((6.,-2.5,4.4),110,(1,.82,.60),.3,(3,1,1.2),80); lampu_((-1.2,-1.0,H+1.0),22,(1,.86,.55),.3); B.build('naeya')
hidup('jual2',-.2,.95,Z+.02,0,'meracik'); hidup('jual1',X1-.95,1.35,Z+.02,pi/2,'masak'); hidup('tamu2',.9,-1.25,Z,pi,'bicara'); hidup('tamu1',.1,-1.5,Z,pi-.5,'bicara')
q=Batch(); q.box('hitam',-3.9,-3.3,-1.25,-1.20,Z,Z+1.25); q.box('kertas',-3.85,-3.35,-1.27,-1.25,Z+.35,Z+1.2); untai(q,(-3.1,-.2,2.8),(-7.5,-3.0,2.9),12,.3,4,12); untai(q,(3.1,-.2,2.8),(7.5,-3.0,2.9),12,.3,4,12); [cap(q,'hitam',(x,-3.0,Z),(x,-3.0,3.0),.03,.03,8) for x in (-7.5,7.5)]; q.build('untai'); teks('MENU',-3.6,-1.29,Z+1.02,.12,'hitam',.002)
for x,y,o in ((-5.2,-1.7,('ngopi1','tamu3')),(-6.6,.6,()),(5.3,-1.9,('ngopi3',)),(6.3,.6,())): semeja(x,y,Z,x*.3,'kb','mb',2,o)
for s_,x,y in ((11,-6.5,5.5),(12,1.5,6.5),(13,7.5,5.0)): inst(rimbun(s_,6.5),(x,y,0),s_)
for n,x,a,v in (('scoopy',-7.4,1.5,'b'),('vario',2.4,1.6,''),('nmax',3.4,1.5,'b'),('stylo',-8.3,1.65,'')): motor(n,x,-5.0,Z,a,v)
put_car(7.6,-11.6,0,0,'rocky',(.62,.02,.03),True)
KAM.update(depan=((1.1,-7.6,2.9),(-.3,0,2.0),19), serong=((5.6,-6.0,3.5),(-.2,.5,1.9),21))
