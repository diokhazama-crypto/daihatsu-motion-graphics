"""Peta rute skematis (gambar sendiri dari titik koordinat): peta.py <keluar.png>"""
import json,sys,os
from PIL import Image,ImageDraw,ImageFont
K=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lokasi.json')))['kafe']; W,H=1080,1500; fo=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',s)
q=2; im=Image.new('RGB',(W*q,H*q),(14,20,34)); d=ImageDraw.Draw(im); sk=31500*q; P=lambda la,lo:((lo-116.1782)*sk+60*q,(-1.8750-la)*sk*.84+205*q)
C={1:(255,176,60),2:(96,200,255),3:(255,110,120)}
d.text((60*q,46*q),'POV Cafe di Grogot: usulan rute',font=fo('InterDisplay-Bold',50*q),fill='white'); d.text((60*q,112*q),'Skema dari titik Google Maps. Garis = urutan kunjungan, bukan bentuk jalan.',font=fo('Inter-Regular',24*q),fill=(170,182,205))
G={'Knuffa':(4,-2),'Liberil':(40,-2),'PungPung Tiam ?':(-30,-18),'Senyum Kopi ?':(-4,10),'Pipii':(6,18),'Temu':(-4,-18),'Diari':(-6,0),'Sejenak':(6,0)}      # geser penanda yang letaknya hampir sama
def T(n,a,b): x,y=P(a,b); gx,gy=G.get(n,(0,0)); return x+gx*q,y+gy*q
for (n,a,b,e),(n2,a2,b2,e2) in zip(K,K[1:]): d.line([T(n,a,b),T(n2,a2,b2)],fill=C[e] if e==e2 else (90,100,125),width=(5 if e==e2 else 3)*q)
# arah label: sisi & geser tinggi supaya tidak bertumpuk
L={'Singkad':(1,0),'Senyum Kopi ?':(-1,10),'PungPung Tiam ?':(-1,-6),'Rigari':(-1,0),'Knuffa':(-1,26),'Liberil':(1,0),'Gato':(1,0),'Peer':(1,8),'Lurus.in':(-1,0),'Sejenak':(1,0),'Diari':(-1,0),'Lacafe':(-1,22),'De.Kafe.in ?':(1,0),'Second House':(-1,34),'Bloom':(1,0),'Rottherdams':(1,0),'Naeya':(1,0),'Pipii':(1,14),'Temu':(1,-16),'Kopi Lantai 3':(1,0)}
for i,(n,a,b,e) in enumerate(K,1):
    x,y=T(n,a,b); r=17*q; s,g=L[n]; d.ellipse((x-r,y-r,x+r,y+r),fill=C[e],outline=(14,20,34),width=3*q); d.text((x,y),str(i),font=fo('InterDisplay-Bold',20*q),fill=(14,20,34),anchor='mm'); d.text((x+s*26*q,y+g*q),n,font=fo('Inter-SemiBold',27*q),fill='white',anchor='lm' if s>0 else 'rm')
for e,t in ((1,'Episode 1: gugus selatan'),(2,'Episode 2: tengah & timur'),(3,'Episode 3: utara, ditutup di Kopi Lantai 3')): y=(1368+e*34)*q; d.ellipse((60*q,y-10*q,80*q,y+10*q),fill=C[e]); d.text((96*q,y),t,font=fo('Inter-Medium',26*q),fill='white',anchor='lm')
im.resize((W,H),Image.LANCZOS).save(sys.argv[1])
