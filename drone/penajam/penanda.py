"""Penanda nama tempat di opening: penanda.py <folder keluar> <lebar> <fps>. Posisi dihitung dari jalur kamera, jadi menempel di tempatnya."""
import os, sys, math, numpy as np
os.environ['JALUR']='penuh'; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kamera import cam10, AWAL_
from PIL import Image, ImageDraw, ImageFont
F,W,fps=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); H=W*16//9; q=2; os.makedirs(F,exist_ok=True)
fo=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',int(s*W*q/1080))
# (muncul, hilang, titik 3D, judul, keterangan, tinggi garis px@1080, warna)
T=[(-8.7,-5.7,(398,-1,.5),'SIMPANG 3 SILKAR','Patokan dari arah Petung',250,(255,255,255)),
   (-6.9,.6,(2.5,17,10.2),'ASTRA DAIHATSU PENAJAM','Jl. Provinsi KM 17, Petung',210,(225,20,40))]
def layar(P,t):
    p,g,ro,f=cam10(t); p=np.array(p); d=np.array(g)-p; d/=np.linalg.norm(d); r=np.cross(d,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,d); c,s=math.cos(ro),math.sin(ro); r,u=r*c+u*s,u*c-r*s
    v=np.array(P)-p; z=v@d; k=f/36*H; return W/2+k*(v@r)/z,H/2-k*(v@u)/z,z
ha=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); px=lambda a:a*W*q/1080
for n in range(round((AWAL_+1)*fps)):
    t=n/fps-AWAL_; im=Image.new('RGBA',(W*q,H*q),(0,0,0,0))
    for a,b,P,ju,ket,tg,war in T:
        k=ha((t-a)/.45)*ha((b-t)/.4)
        if k<=0: continue
        x,y,z=layar(P,t); x*=q; y*=q; L=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(L); f1,f2=fo('Inter-ExtraBold',44),fo('Inter-SemiBold',29)
        w=max(d.textlength(ju,f1),d.textlength(ket,f2))+px(64); h=px(128); yt=y-px(tg)*ha((t-a)/.6); cx=min(max(x,w/2+px(48)),W*q-w/2-px(48)); X0,Y0=cx-w/2,yt-h
        lx=min(max(x,X0+px(40)),X0+w-px(40)); d.line([(lx,yt),(x,y)],fill=(255,255,255,255),width=int(px(5))); [d.ellipse([x-px(e),y-px(e),x+px(e),y+px(e)],fill=c) for e,c in ((15,(255,255,255,255)),(9,(225,20,40,255)))]
        d.rounded_rectangle([X0,Y0,X0+w,Y0+h],px(22),fill=(14,20,34,225)); d.rounded_rectangle([X0,Y0+px(24),X0+px(9),Y0+h-px(24)],px(4),fill=(225,20,40,255))
        d.text((X0+px(34),Y0+px(20)),ju,font=f1,fill=(255,255,255,255)); d.text((X0+px(34),Y0+px(77)),ket,font=f2,fill=(200,210,228,255))
        L.putalpha(L.getchannel('A').point(lambda v_:int(v_*k))); im=Image.alpha_composite(im,L)
    im.resize((W,H),Image.LANCZOS).save(f'{F}/{n:04d}.png',compress_level=1)
