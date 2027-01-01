"""Tekstur Masjid Agung Nurul Falah (digambar sendiri, tanpa foto) -> drone/grogot/tex/*.png"""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/tex/'; os.makedirs(D,exist_ok=True); F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def simpan(a,n): (a if isinstance(a,Image.Image) else Image.fromarray(a.astype('uint8'))).save(D+n+'.png'); print(n)
# 1. kubah: sisik wajik 80 keliling x 26 tinggi, sabuk zigzag hijau limau (pola 8 wajik) seperti aslinya
NU,NV,S=80,26,48; W,H=NU*S,NV*S; rng=np.random.default_rng(3)
im=Image.new('RGB',(W,H),(4,58,44)); d=ImageDraw.Draw(im)
def limau(i,j):      # i,j = titik tengah wajik dalam setengah-langkah; i keliling, j tinggi dari bawah
    u=i%16; k=min(u,16-u); z=12+k                       # sabuk zigzag besar: lembah di u=0, puncak di u=8
    if j in(z,z+2) : return 1
    w=(u-8)%16; k2=min(w,16-w)
    if k2+abs(j-24)==2 and k2<=1: return 1              # wajik kecil di atas puncak
    if k2==0 and j in(28,): return 1
    if k2==0 and j in(14,12): return 1                  # tetes di bawah puncak
    if k2==1 and j==13: return 1
    if min(u,16-u)==0 and j in(18,8): return 1
    if min(u,16-u)==1 and j==17: return 1
    if u==8 and j in(44,46,48): return 1
    if k2==1 and j==47: return 1
    return 0
for j in range(-1,2*NV+2):
    for i in range(-1,2*NU+2):
        if (i+j)%2: continue
        x,y=i*S/2,H-j*S/2; c=np.array((150,196,46) if limau(i%(2*NU),j) else (6,92,66))*rng.uniform(.86,1.10); r=S/2-1.5
        d.polygon([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],fill=tuple(int(min(255,v)) for v in c))
simpan(im,'kubah')
# 2. ukiran sulur putih di atas dasar hijau: simetris, dari spiral bercabang
def ukir(w,h,n,dasar,isi,seed,tebal=9,cermin=True):
    r=random.Random(seed); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im)
    def sulur(x,y,a,L,k,sg,q):
        for s in range(int(L)):
            nx,ny=x+math.cos(a)*3,y+math.sin(a)*3; t=q*(1-s/L*.45); d.ellipse((nx-t,ny-t,nx+t,ny+t),fill=255); x,y=nx,ny; a+=sg*(.012+.16*(s/L)**2.2)
            if s and s%18==0 and k: sulur(x,y,a-sg*1.15,L*.52,k-1,-sg,q*.82)
            if s%15==7:
                b=a+sg*1.35; lx,ly=x+math.cos(b)*q*2.1,y+math.sin(b)*q*2.1; d.ellipse((lx-q*.95,ly-q*.95,lx+q*.95,ly+q*.95),fill=255)
    for i in range(n): sulur(w/2 if cermin else r.uniform(0,w),h*(i+.5)/n,(-.9 if i%2 else -2.0)+r.uniform(-.25,.25),r.uniform(52,66),2,1 if i%2 else -1,tebal)
    if cermin: a=np.maximum(np.asarray(im),np.asarray(im)[:,::-1]); im=Image.fromarray(a)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)))[...,None]/255; b=np.asarray(im.filter(ImageFilter.GaussianBlur(5)),float); g=np.gradient(b)[0][...,None]
    return np.clip(np.array(dasar)*(1-a)+np.array(isi)*a+g*a*5,0,255), np.asarray(im.filter(ImageFilter.GaussianBlur(2.2)))
a,h=ukir(256,1536,13,(158,178,132),(236,235,222),4,7); simpan(a,'ukir_p'); simpan(h,'ukir_p_h')
T_=[ukir(256,1024,8,(158,178,132),(236,235,222),q,8) for q in (7,12)]; simpan(np.concatenate([T_[0][0],T_[1][0],T_[1][0],T_[0][0]],1),'ukir_l'); simpan(np.concatenate([T_[0][1],T_[1][1],T_[1][1],T_[0][1]],1),'ukir_l_h')
a,h=ukir(512,512,5,(150,92,14),(226,160,38),21,8); simpan(a,'emas'); simpan(h,'emas_h')
# 3. kisi krawang hijau bermotif bintang segi delapan
n=128; im=Image.new('L',(n*4,n*4),0); d=ImageDraw.Draw(im)
for i in range(-1,5):
    for j in range(-1,5):
        x,y=(i+.5)*n,(j+.5)*n
        for q in (0,math.pi/4): P=[(x+n*.46*math.cos(q+k*math.pi/2+math.pi/4),y+n*.46*math.sin(q+k*math.pi/2+math.pi/4)) for k in range(5)]; d.line(P,fill=255,width=11)
        d.line((x+n*.46,y,x+n*.54,y),fill=255,width=11); d.line((x,y+n*.46,x,y+n*.54),fill=255,width=11)
a=np.asarray(im)[...,None]/255; simpan(np.array((6,40,26))*(1-a)+np.array((24,140,92))*a,'krawang')
# 4. kaligrafi nama masjid (tulisan Jawi: Masjid Agung Nurul Falah)
def kal(t,w,h,uk,n,dasar=(38,128,88),isi=(240,240,214)):
    im=Image.new('RGB',(w,h),dasar); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,uk); d.rectangle((6,6,w-7,h-7),outline=(214,222,190),width=4); d.text((w/2,h/2),t,font=f,fill=isi,anchor='mm',direction='rtl',language='ar'); simpan(im,n)
kal('مسجد اڬوڠ نور الفلاح',1536,240,138,'kaligrafi'); kal('الله أكبر   سبحان الله   الحمد لله',2048,170,96,'kaligrafi_m')
# 5. batu hitam susun gerbang
im=Image.new('RGB',(1024,1024),(20,20,22)); hh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(im); dh=ImageDraw.Draw(hh); R=random.Random(9)
for j in range(20):
    x=-R.randint(0,70); y=j*51.2
    while x<1024:
        w=R.randint(70,150); v=R.randint(34,86); d.rectangle((x+2,y+2,x+w-2,y+49),fill=(v,v,v+3)); dh.rectangle((x+3,y+3,x+w-3,y+48),fill=R.randint(120,255)); x+=w
b=np.asarray(im,float)+np.random.default_rng(1).normal(0,9,(1024,1024,1)); simpan(np.clip(b,0,255),'batu'); simpan(hh.filter(ImageFilter.GaussianBlur(2)),'batu_h')
# 6. ubin putih plaza 60 cm
im=Image.new('RGB',(1024,1024),(176,176,170)); d=ImageDraw.Draw(im)
for i in range(4):
    for j in range(4): v=R.randint(226,240); d.rectangle((i*256+2,j*256+2,i*256+253,j*256+253),fill=(v,v-1,v-7))
simpan(im,'ubin')
