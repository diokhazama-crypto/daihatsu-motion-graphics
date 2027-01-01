"""Isi rak toko (kaleng, botol, kardus, lipatan kain, botol kosmetik, suku cadang; digambar sendiri, tanpa merek) -> tex/rak.png: 8 lajur 4096x192, satu lajur = 9 m x 0,42 m"""
import random, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/tex/'; R=random.Random(12); W,H=4096,192; PX=W/9.
TM=('sembako','salon','kain','elektronik','makan','cat','motor','kosmetik')
AK=dict(merah=(150,40,36),biru=(44,78,128),hijau=(52,98,62),kuning=(196,160,70),oranye=(184,104,48),ungu=(96,66,110),hitam=(38,38,42),coklat=(110,76,50))
PT=(214,210,200); KD=(168,132,92)
def sh(d,x0,y0,x1,y1,c,bulat):      # badan barang dengan gelap-terang (silinder) atau rata (kotak)
    w=x1-x0
    for i in range(int(w)):
        t=(i+.5)/w; k=(.55+.55*np.sin(np.pi*min(1,t*.92+.10))) if bulat else (.94 if t>.06 else .72); d.line((x0+i,y0,x0+i,y1),fill=tuple(int(min(255,v*k)) for v in c))
def label(d,x0,y0,x1,y1,c,bulat):
    sh(d,x0,y0,x1,y1,c,bulat); w=x1-x0; h=y1-y0
    if w>12 and h>14: y=y0+h*.30; d.rectangle((x0+w*.2,y,x1-w*.2,y+max(2,h*.16)),fill=tuple(int(v*.5+118) for v in c)); d.line((x0+w*.28,y+h*.34,x1-w*.28,y+h*.34),fill=tuple(int(v*.6+80) for v in c),width=1)
def botol(d,x,w,h,c,l): sh(d,x,H-h*.72,x+w,H,c,True); sh(d,x+w*.3,H-h*.95,x+w*.7,H-h*.72,c,True); sh(d,x+w*.28,H-h,x+w*.72,H-h*.93,l,True); label(d,x,H-h*.56,x+w,H-h*.20,l,True)
def kaleng(d,x,w,h,c,l): sh(d,x,H-h,x+w,H,c,True); label(d,x,H-h*.86,x+w,H-h*.16,l,True); d.line((x,H-h,x+w,H-h),fill=(200,200,196),width=2)
def kotak(d,x,w,h,c,l): sh(d,x,H-h,x+w,H,c,False); d.line((x,H-h,x+w,H-h),fill=tuple(min(255,int(v*1.2)) for v in c),width=2); label(d,x+w*.12,H-h*.80,x+w*.88,H-h*.35,l,False)
def lipatan(d,x,w,h,cs):
    n=int(h//13)
    for i in range(n): c=R.choice(cs); y=H-(i+1)*13; d.rectangle((x+R.randint(0,3),y,x+w-R.randint(0,3),y+12),fill=c); d.line((x,y+12,x+w,y+12),fill=tuple(int(v*.45) for v in c),width=2); d.line((x+2,y+2,x+w-3,y+2),fill=tuple(min(255,int(v*1.18)) for v in c))
def gulung(d,x,w,h,c): sh(d,x,H-h,x+w,H,c,True); d.ellipse((x,H-h-w*.2,x+w,H-h+w*.2),fill=tuple(int(v*.7) for v in c))
def ban(d,x,r): d.ellipse((x,H-2*r,x+2*r,H),fill=(26,26,27)); d.ellipse((x+r*.4,H-1.6*r,x+1.6*r,H-r*.4),fill=(58,57,55)); d.ellipse((x+r*.5,H-1.5*r,x+1.5*r,H-r*.5),fill=(20,20,20))
im=Image.new('RGB',(W,H*8)); A=list(AK.values()); g=lambda m:m*PX
for i,t in enumerate(TM):
    s=Image.new('RGB',(W,H),(34,29,24)); d=ImageDraw.Draw(s); [d.line((x,0,x,H),fill=(44,38,31),width=3) for x in range(0,W,230)]; x=4
    while x<W-20:      # satu kelompok barang sejenis berjejer
        n=R.randint(3,8); c=R.choice(A); l=R.choice(A); j=R.random(); h=H*R.uniform(.5,.88)
        if R.random()<.10: x+=g(R.uniform(.05,.22)); continue
        if t=='kain' or (t=='salon' and j<.2): w=g(.30); lipatan(d,x,w,h,[tuple(int(v*.6+PT[q]*.4) for q,v in enumerate(R.choice(A))) for _ in range(3)]); x+=w+5; continue
        if t=='elektronik' and j<.7: w=g(R.uniform(.24,.5)); kotak(d,x,w,h,R.choice((KD,PT,PT,(70,72,76))),R.choice((l,AK['hitam'],AK['biru']))); x+=w+3; continue
        if t=='motor' and j<.35: r=H*.43; ban(d,x,r); x+=2*r-8; continue
        if t=='cat' and j<.85: w=g(R.choice((.12,.17,.22))); f=lambda X:kaleng(d,X,w,h,(206,206,202),l)
        elif t in('salon','kosmetik'): w=g(R.uniform(.045,.07)); h*=.75; cc=R.choice((PT,(226,196,200),(70,60,66),(190,170,140),(200,206,206))); f=(lambda X:botol(d,X,w,h,cc,l)) if j<.65 else (lambda X:kotak(d,X,w*1.1,h*.7,cc,l))
        elif t=='makan': w=g(R.uniform(.07,.11)); f=(lambda X:botol(d,X,w,h,R.choice(((70,44,26),(60,90,60),PT)),l)) if j<.6 else (lambda X:kaleng(d,X,w,h*.6,PT,l))
        elif j<.34: w=g(R.uniform(.06,.09)); f=lambda X:botol(d,X,w,h,(150,130,90) if j<.17 else PT,l)
        elif j<.62: w=g(R.uniform(.08,.12)); f=lambda X:kaleng(d,X,w,h*.7,(190,190,186),l)
        elif j<.86: w=g(R.uniform(.12,.20)); f=lambda X:kotak(d,X,w,h,R.choice((PT,PT,KD)),l)
        else: w=g(R.uniform(.28,.4)); n=1; f=lambda X:kotak(d,X,w,h,KD,(140,104,70))
        for _ in range(n):
            if x+w>W: break
            f(x); x+=w+2
        x+=R.randint(1,8)
    y=np.linspace(0,1,H)[:,None,None]; a=np.asarray(s,float)*(.55+.5*np.clip(y*1.6,0,1)); im.paste(Image.fromarray(a.clip(0,255).astype('u1')),(0,i*H))
im.save(D+'rak.png'); print(im.size)
