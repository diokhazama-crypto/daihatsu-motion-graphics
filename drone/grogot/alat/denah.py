import gm2,math,os,numpy as np,pers,sys
from PIL import Image,ImageDraw,ImageFont
exec(open('ukur.py').read().split('\n\n')[0].split('def ')[0]) if 0 else None
import re
s=open('ukur.py').read();B=float(eval(re.search(r'\bB=([^;\n]+)',s)[1]));La,Lo=-1.9104533,116.1989583
N=12
if not os.path.exists('ref/sat20b.jpg'): gm2.sat(La,Lo,20,N,'ref/sat20b.jpg')
a=np.asarray(Image.open('ref/sat20b.jpg'));k=2**20
PX=((Lo+180)/360*k-(int((Lo+180)/360*k)-N//2))*256;yy=(1-math.asinh(math.tan(math.radians(La)))/math.pi)/2*k;PY=(yy-(int(yy)-N//2))*256
mp=156543.03*math.cos(math.radians(La))/k
# titik asal model di piksel: sama dengan ukur.py (1215,922 pada sat20 6 petak)
o6x=((Lo+180)/360*k-(int((Lo+180)/360*k)-3))*256;o6y=(yy-(int(yy)-3))*256
OX=PX+(1215-o6x);OY=PY+(922-o6y);print('B',B,'asal',OX,OY,o6x,o6y,mp)
def potong(x0,x1,y0,y1,ppm,out,tp=True):
    w,h=int((x1-x0)*ppm),int((y1-y0)*ppm);X,Y=np.meshgrid(x0+np.arange(w)/ppm,y1-np.arange(h)/ppm)
    E=X*math.sin(B)-Y*math.cos(B);Nn=X*math.cos(B)+Y*math.sin(B);u=np.clip((OX+E/mp).astype(int),0,a.shape[1]-1);v=np.clip((OY-Nn/mp).astype(int),0,a.shape[0]-1)
    im=Image.fromarray(a[v,u]);g=ImageDraw.Draw(im);f=ImageFont.load_default(20)
    for x in range(math.ceil(x0/10)*10,int(x1)+1,10): g.line(((x-x0)*ppm,0,(x-x0)*ppm,h),fill=(255,255,0) if x%50==0 else (150,150,90));g.text(((x-x0)*ppm+2,2),str(x),fill=(255,255,0),font=f)
    for y in range(math.ceil(y0/10)*10,int(y1)+1,10): g.line((0,(y1-y)*ppm,w,(y1-y)*ppm),fill=(0,255,255) if y%50==0 else (90,150,150));g.text((2,(y1-y)*ppm+1),str(y),fill=(0,255,255),font=f)
    if tp:
        for i,(p,r) in enumerate(sorted(pers.P.items(),key=lambda q:q[1][3])):
            e=(r[3]-Lo)*111320*math.cos(math.radians(La))-(1215-o6x)*mp;n=(r[2]-La)*110574+(922-o6y)*mp;x=e*math.sin(B)+n*math.cos(B);y=-e*math.cos(B)+n*math.sin(B)
            if x0<x<x1 and y0<y<y1: c=((x-x0)*ppm,(y1-y)*ppm);g.ellipse((c[0]-5,c[1]-5,c[0]+5,c[1]+5),fill=(255,0,0));g.text((c[0]+7,c[1]),str(i),fill=(255,80,80),font=f)
    im.save(out,quality=90)
potong(35,135,-115,115,8,'ref/dn_kanan.jpg');potong(-150,-50,-135,95,8,'ref/dn_kiri.jpg');potong(-150,120,50,140,7,'ref/dn_blk.jpg')
