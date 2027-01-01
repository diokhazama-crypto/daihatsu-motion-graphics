"""Lapisan edukasi: penanda nama, angka, garis ukur, dan kuis, menempel pada bangunannya. Fakta & sumber: SUMBER.md.
python lapisan.py <folder keluar> <lebar> <fps>   atau   lapisan.py foto <t> <gambar masuk> <gambar keluar>"""
import sys, os, math, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from kamera import layar, DUR
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FN='/usr/share/fonts/opentype/inter/'; TOSKA=(126,226,200); PT=(255,255,255); q=2
# nama: (muncul, hilang, titik 3D, nama, keterangan, tinggi garis px@1080)
NAMA=[(1.2,8,(0,0,96),'ISTANA GARUDA','Ibu Kota Nusantara, Kalimantan Timur',190),
 (9,16.5,(-3,-740,-4),'SUMBU KEBANGSAAN','Manusia, Tuhan, alam, dan sesama',330),
 (18.3,27,(121,-610,26),'KANTOR KEMENKO','4 kompleks, masing-masing 4 menara',250),
 (28.5,36.5,(0,-577,8),'PLAZA SEREMONI','Ruang terbuka untuk warga',330),
 (38.5,46.5,(0,-325,10),'LAPANGAN UPACARA','Upacara pertama: 17 Agustus 2024',300),
 (47.5,55,(-22,-238,25),'ISTANA NEGARA','Di kaki bukit',120),(49.5,55,(10,-5,84),'ISTANA GARUDA','Di atas bukit',230)]
# angka: (muncul, hilang, nilai, satuan, penjelasan)
ANGKA=[(20.5,27,16,'menara','kantor kementerian di kedua sisi sumbu'),(40,46.5,14250,'m²','kira-kira dua lapangan sepak bola'),(62.2,66.5,4650,'bilah','± 300 kg tiap bilah, kuningan di rangka baja')]
KUIS=(56.2,62.2,'Berapa bilah logam\nyang menyusun sayap ini?',['1.650','4.650','9.650'],1,60.4)
UKUR=[(66.8,72.6,(-88.6,-33,100),(88.6,-33,100),'177 m','bentang sayap'),(68,72.6,(91,20,29.5),(91,20,106.5),'77 m','tinggi')]
PATINA=(75.5,84,'PATINA','Kuningan yang terkena udara dan hujan\nperlahan berlapis hijau kebiruan.')
TANYA=(85,90,'Sepuluh tahun lagi,\nseperti apa warnanya?')
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def titik(s): return f'{s:,}'.replace(',','.')
def bingkai(t,W):
    H=W*16//9; w,h=W*q,H*q; e=w/1080; im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im); fo=lambda n,s:ImageFont.truetype(f'{FN}{n}.otf',int(s*e))
    def teks(x,y,s,f,c,k,jarak=0,anchor='la'):
        if jarak:
            L=sum(d.textlength(a,f)+jarak*e for a in s)-jarak*e; x-= {'l':0,'m':L/2,'r':L}[anchor[0]]
            for a in s: d.text((x,y),a,font=f,fill=(*c,int(255*k)),anchor='l'+anchor[1]); x+=d.textlength(a,f)+jarak*e
        else: d.multiline_text((x,y),s,font=f,fill=(*c,int(255*k)),anchor=anchor,spacing=14*e,align={'l':'left','m':'center','r':'right'}[anchor[0]])
    def nyala(a,b,m=.6): return sm((t-a)/m)*sm((b-t)/.5)
    def pos(P): x,y,z=layar(P,t,w,h); return x,y,z
    for a,b,P,nm,ket,tg in NAMA:
        k=nyala(a,b)
        if k<=0: continue
        x,y,z=pos(P)
        if z<=1: continue
        f1,f2=fo('InterDisplay-Bold',40),fo('Inter-Medium',28); L=max(sum(d.textlength(c,f1)+5*e for c in nm),d.textlength(ket,f2)); X=min(max(x-26*e,64*e),w-L-90*e); g=sm((t-a)/.7); yt=max(y-tg*e*g,300*e); lx=min(max(x,X),X+L)
        d.line([(x,y),(lx,yt)],fill=(*PT,int(235*k)),width=int(3*e)); d.line([(X,yt),(X+L*g,yt)],fill=(*PT,int(235*k)),width=int(3*e)); r=8*e; d.ellipse([x-r,y-r,x+r,y+r],fill=(*TOSKA,int(255*k))); r=17*e; d.ellipse([x-r,y-r,x+r,y+r],outline=(*PT,int(220*k)),width=int(3*e))
        teks(X,yt-98*e,nm,f1,PT,k,5); teks(X,yt-46*e,ket,f2,(226,236,240),k)
    for a,b,n,sat,ket in ANGKA:
        k=nyala(a,b)
        if k<=0: continue
        v=round(n*(1-(1-sm((t-a)/1.5))**2)); f1,f2,f3=fo('InterDisplay-Light',170),fo('InterDisplay-Medium',58),fo('Inter-Medium',34); y=1390*e; s=titik(v); teks(64*e,y,s,f1,PT,k,anchor='ls'); teks(64*e+d.textlength(s,f1)+22*e,y,sat,f2,TOSKA,k,anchor='ls'); teks(68*e,y+34*e,ket,f3,PT,k)
    a,b,tn,op,bn,jw=KUIS; k=nyala(a,b)
    if k>0:
        teks(w/2,1010*e,tn,fo('InterDisplay-SemiBold',58),PT,k,anchor='ma'); j=sm((t-jw)/.4); f=fo('InterDisplay-Medium',56)
        for i,o in enumerate(op):
            ki=k*sm((t-a-.5-.25*i)/.4)*(1-.65*j*(i!=bn)); x=(64+i*322)*e; y=1215*e; R=[x,y,x+300*e,y+140*e]; d.rounded_rectangle(R,18*e,fill=(*(TOSKA if i==bn and j>0 else (10,26,34)),int((150+(95*j if i==bn else 0))*ki)),outline=(*PT,int(200*ki)),width=int(3*e)); d.text((x+150*e,y+70*e),o,font=f,anchor='mm',fill=(*((8,34,30) if i==bn and j>.5 else PT),int(255*ki)))
        u=1-min(1,max(0,(t-a-1.2)/(jw-a-1.2))); d.line([(64*e,1395*e),(64*e+944*e*u,1395*e)],fill=(*TOSKA,int(255*k)),width=int(6*e)) if u>0 else None
    for a,b,A,C,nl,ket in UKUR:
        k=nyala(a,b)
        if k<=0: continue
        A,C=np.array(A,float),np.array(C,float); g=sm((t-a)/1.1); m=(A+C)/2; p,r=[pos(m+(v-m)*g)[:2] for v in(A,C)]; d.line([p,r],fill=(*PT,int(240*k)),width=int(4*e)); tg=abs(p[0]-r[0])<abs(p[1]-r[1])
        for c in(p,r): d.line([(c[0]-16*e,c[1]),(c[0]+16*e,c[1])] if tg else [(c[0],c[1]-16*e),(c[0],c[1]+16*e)],fill=(*PT,int(240*k)),width=int(4*e))
        f1,f2=fo('InterDisplay-Light',100),fo('Inter-Medium',32); x,y=(p[0]+r[0])/2,(p[1]+r[1])/2
        if tg: y=max(p[1],r[1])+36*e; x=min(x,w-64*e-max(d.textlength(nl,f1),0)/2); teks(x,y+96*e,nl,f1,PT,k,anchor='ms'); teks(x,y+112*e,ket,f2,TOSKA,k,anchor='ma')
        else: y=min(p[1],r[1]); teks(w/2,y-76*e,nl,f1,PT,k,anchor='ms'); teks(w/2,y-62*e,ket,f2,TOSKA,k,anchor='ma')
    a,b,j,s=PATINA; k=nyala(a,b)
    if k>0:
        teks(64*e,1120*e,j,fo('InterDisplay-Bold',44),PT,k,7); teks(64*e,1190*e,s,fo('Inter-Medium',34),PT,k); y=1318*e; g=sm((t-a-.8)/3.5); C=[(.62,.44,.17),(.40,.27,.15),(.25,.31,.25),(.27,.52,.45)]
        for i in range(int(944*e*g)): u=i/(944*e)*3; n=min(2,int(u)); c=[int(255*(C[n][z]*(1-u+n)+C[n+1][z]*(u-n))) for z in range(3)]; d.line([(64*e+i,y),(64*e+i,y+34*e)],fill=(*c,int(255*k)))
        teks(64*e,y+52*e,'baru dipasang',fo('Inter-Medium',28),PT,k); teks(1008*e,y+52*e,'setelah bertahun-tahun',fo('Inter-Medium',28),PT,k*sm((g-.8)*5),anchor='ra')
    a,b,s=TANYA; k=sm((t-a)/.6)
    if k>0: teks(w/2,1130*e,s,fo('InterDisplay-SemiBold',62),PT,k,anchor='ma')
    k=nyala(.6,8)
    if k>0: teks(64*e,1420*e,'Rekonstruksi 3D dari data terbuka. Bukan video resmi.',fo('Inter-Medium',26),PT,k)
    by=Image.new('RGBA',im.size,(4,14,20,0)); by.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(9*e)).point(lambda v:min(150,int(v*1.25)))); kg=max([nyala(a,b) for a,b,*_ in(KUIS,PATINA)]+[nyala(TANYA[0],99)])
    if kg>0: y=np.abs((np.arange(h)/e-1210)/400); g=np.repeat((130*kg*np.clip(1-y**2.5,0,1)).astype('uint8')[:,None],w,1); gl=Image.new('RGBA',im.size,(4,14,20,0)); gl.putalpha(Image.fromarray(g)); by=Image.alpha_composite(gl,by)      # lapisan gelap tipis di belakang kartu
    return Image.alpha_composite(by,im).resize((W,H),Image.LANCZOS)      # bayangan lembut agar terbaca di langit
if __name__=='__main__':
    if sys.argv[1]=='foto': A=Image.open(sys.argv[3]).convert('RGBA'); A=Image.alpha_composite(A,bingkai(float(sys.argv[2]),A.width).crop((0,0,*A.size))); A.convert('RGB').save(sys.argv[4],quality=95)
    else:
        F,W,fps=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); os.makedirs(F,exist_ok=True); [bingkai(n/fps,W).save(f'{F}/{n:04d}.png',compress_level=1) for n in range(round(DUR*fps))]
