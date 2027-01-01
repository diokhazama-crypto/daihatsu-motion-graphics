"""Tekstur Jembatan Kandilo, MTQ, siring I LOVE PASER (semua digambar sendiri, tanpa potongan foto) -> drone/kandilo/tex/*.png"""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/tex/'; os.makedirs(D,exist_ok=True)
FB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def simpan(im,n): im.save(D+n+'.png'); print(n,im.size)
rg=random.Random(4)
# 1. kubah MTQ: wajik kotak-kotak hijau tua / limau, 24 keliling x 11 tinggi
S=48; NU,NV=24,11; im=Image.new('RGB',(NU*S,NV*S),(20,70,38)); d=ImageDraw.Draw(im)
for j in range(-1,2*NV+2):
    for i in range(-1,2*NU+2):
        if (i+j)%2: continue
        x,y=i*S/2,NV*S-j*S/2; c=((126,170,58),(44,104,48),(96,146,54))[((i+j)//2+((i-j)//2)*2)%3]; k=rg.uniform(.9,1.08); r=S/2-1
        d.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],fill=tuple(int(v*k) for v in c))
simpan(im,'kubah_mtq')
# 2. motif kaki panggung siring: sulur emas di atas hijau, lis kuning
W,H=1024,256; im=Image.new('RGB',(W,H),(30,112,48)); d=ImageDraw.Draw(im); e=(214,186,52)
for x0 in range(0,W,128):
    c=x0+64
    for s in (-1,1):
        for r0,cx,cy in ((26,20,150),(17,40,106),(12,18,74)):
            P=[(c+s*(cx+r*math.cos(t)),cy+r*math.sin(t)) for t,r in ((a*.25,r0*(1-a/34)) for a in range(30))]; d.line(P,fill=e,width=6,joint='curve')
        d.line([(c,214),(c+s*26,196),(c+s*50,206),(c+s*64,186)],fill=e,width=6,joint='curve'); d.polygon([(c+s*52,58),(c+s*64,40),(c+s*64,76)],fill=e)
    d.polygon([(c,34),(c+11,58),(c,86),(c-11,58)],fill=e); d.line([(c,86),(c,214)],fill=e,width=5); d.ellipse((c-7,126,c+7,140),fill=e)
for y0,y1,w in ((0,12,(196,190,60)),(12,18,(24,84,40)),(H-18,H-12,(24,84,40)),(H-12,H,(196,190,60))): d.rectangle((0,y0,W,y1),fill=w)
simpan(im,'motif_kaki')
# 3. motif bunga & daun di separuh bawah huruf (kanal alfa = motif; warna dasar huruf di bahan)
W,H=1024,512; im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im)
def daun(x,y,a,L,w):
    P=[]; n=14
    for s in (1,-1):
        for k in (range(n+1) if s>0 else range(n,-1,-1)): t=k/n; b=w*math.sin(math.pi*t**.75)*(1+.18*math.sin(t*19)); P.append((x+L*t*math.cos(a)-s*b*math.sin(a),y+L*t*math.sin(a)+s*b*math.cos(a)))
    d.polygon(P,fill=255); d.line([(x,y),(x+L*.9*math.cos(a),y+L*.9*math.sin(a))],fill=0,width=6)
    for t in (.3,.5,.7):
        for s in (-1,1): p=(x+L*t*math.cos(a),y+L*t*math.sin(a)); d.line([p,(p[0]+w*.8*math.cos(a+s*.9),p[1]+w*.8*math.sin(a+s*.9))],fill=0,width=5)
def bunga(x,y,r):
    for k in range(5): a=k*1.2566+.3; d.ellipse((x+r*.62*math.cos(a)-r*.45,y+r*.62*math.sin(a)-r*.45,x+r*.62*math.cos(a)+r*.45,y+r*.62*math.sin(a)+r*.45),fill=255); d.line([(x,y),(x+r*.9*math.cos(a),y+r*.9*math.sin(a))],fill=0,width=5)
    d.ellipse((x-r*.24,y-r*.24,x+r*.24,y+r*.24),fill=0); d.ellipse((x-r*.13,y-r*.13,x+r*.13,y+r*.13),fill=255)
def ikal(x,y,a,r,s):
    P=[(x,y)]
    for k in range(34): a+=s*(.07+.011*k); P.append((P[-1][0]+r*math.cos(a),P[-1][1]+r*math.sin(a)))
    d.line(P,fill=255,width=14,joint='curve'); q=P[-1]; d.ellipse((q[0]-13,q[1]-13,q[0]+13,q[1]+13),fill=255)
for k in range(8):
    x=130+k*256; u=rg.uniform(-20,20); d.line([(x+30*math.sin(t*.5),H*2-t*26) for t in range(30)],fill=255,width=13,joint='curve')
    daun(x,800+u,-.6,210,64); daun(x-4,700+u,-2.5,200,62); daun(x+10,500+u,-.9,170,50); ikal(x,930,-.3,15,1); ikal(x,900,-2.9,15,-1); ikal(x+6,420,-1.0,12,1)
    bunga(x-96,500+u,74) if k%2 else bunga(x+100,610+u,66); bunga(x-60,960,52)
im=im.resize((W,H),Image.LANCZOS); g=np.asarray(im,float)/255; v=np.linspace(0,1,H)[:,None]; g=g*np.clip((v-.10)/.12,0,1); simpan(Image.fromarray((g*255).astype('uint8')),'motif_huruf')
# 4. menara silinder: anyaman lengkung putih di atas hijau limau
S=128; N=8; im=Image.new('RGB',(S*N*2,S*N*2),(132,172,64)); d=ImageDraw.Draw(im); S2=S*2
for i in range(-1,N+1):
    for j in range(-1,N+1):
        x,y=i*S2+S,j*S2+S
        for q in range(4): a=q*math.pi/2; cx,cy=x+S*math.cos(a+math.pi/4)*1.414,y+S*math.sin(a+math.pi/4)*1.414; d.ellipse((cx-S*1.16,cy-S*1.16,cx+S*1.16,cy+S*1.16),outline=(240,243,232),width=15)
        for q in range(4): a=q*math.pi/2; px,py=x+S*math.cos(a),y+S*math.sin(a); d.polygon([(px,py-20),(px+20,py),(px,py+20),(px-20,py)],fill=(240,243,232))
simpan(im.resize((1024,1024),Image.LANCZOS),'anyam')
# 5. pita tulisan menara
im=Image.new('RGB',(2048,160),(236,238,230)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FB,112)
for k in range(3): d.text((k*683+341,80),'Paser MAS',font=f,anchor='mm',fill=(214,120,30),stroke_width=2,stroke_fill=(150,78,16))
simpan(im,'pita_menara')
# 6. medali lantai MTQ: bintang 10 kelopak hijau toska di marmer putih (alfa)
Z=1024; im=Image.new('L',(Z,Z),0); d=ImageDraw.Draw(im); c=Z/2
def P(r,a): return (c+r*math.cos(a),c+r*math.sin(a))
for k in range(10):
    a=k*math.pi/5; d.polygon([P(150,a-.314),P(300,a-.27),P(430,a-.285),P(505,a-.12),P(470,a),P(505,a+.12),P(430,a+.285),P(300,a+.27),P(150,a+.314)],fill=215)
for k in range(10):
    a=k*math.pi/5+.314; d.polygon([P(170,a),P(290,a-.13),P(395,a),P(290,a+.13)],fill=0); d.polygon([P(205,a),P(290,a-.085),P(360,a),P(290,a+.085)],fill=150)
d.polygon([P(168 if k%2 else 128,k*math.pi/10) for k in range(20)],fill=0); d.polygon([P(140 if k%2 else 104,k*math.pi/10) for k in range(20)],fill=235)
simpan(im.filter(ImageFilter.GaussianBlur(.8)),'medali')
# 7. papan nama Kandilo Plaza
im=Image.new('RGB',(768,512),(238,234,222)); d=ImageDraw.Draw(im); m=(122,40,36)
f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf',150); d.text((384,140),'Kandilo',font=f,anchor='mm',fill=m); d.text((384,275),'Plaza',font=f,anchor='mm',fill=m); d.text((384,410),'Tanah Grogot',font=ImageFont.truetype(FB,64),anchor='mm',fill=m); simpan(im,'nama_plaza')
# 8. kubah masjid putih berajut emas di dekat jembatan
S=48; NU,NV=32,14; im=Image.new('RGB',(NU*S,NV*S),(238,236,228)); d=ImageDraw.Draw(im)
for j in range(0,2*NV+1):
    for i in range(0,2*NU+1):
        if (i+j)%2: continue
        x,y=i*S/2,NV*S-j*S/2; v=j/(2*NV); em=v<.10 or v>.80 or (.10<=v<.3 and (i%8 in(0,))); r=S/2-2; d.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],fill=(188,138,40) if em else ((244,243,238) if (i+j)%4 else (226,224,216)))
simpan(im,'kubah_emas')
