# seragam sales (kemeja navy motif geometris + DAIHATSU) & wearpack mekanik, dilukis menurut posisi 3D di badan supaya pas di dada/punggung/ujung baju
import cv2,numpy as np,sys,re,math
from PIL import Image,ImageDraw,ImageFont
D,TX=sys.argv[1:3]; N=1536; HERE=__file__.rsplit('/',2)[0]
def peta(n):                          # tiap titik tekstur -> posisi di badan
    z=np.load(f'{D}/clothes/{n}/{n}.npz'); C,F,U,T=z['coord'],z['fvert'],z['fuvs'],z['texco']; P=np.full((N,N,3),np.nan,np.float32)
    for f,u in zip(F,U):
        for t in ((0,1,2),(0,2,3)):
            if len({int(f[i]) for i in t})<3: continue
            q=T[u[list(t)]]*N; q[:,1]=N-q[:,1]; c=C[f[list(t)]]; x0,y0=np.floor(q.min(0)).astype(int)-2; x1,y1=np.ceil(q.max(0)).astype(int)+3; x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,N),min(y1,N)
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
            if abs(d)<1e-6: continue
            a=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/d; b=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/d; g=1-a-b; m=(a>-.12)&(b>-.12)&(g>-.12); lama=P[y0:y1,x0:x1]; dl=(a>=0)&(b>=0)&(g>=0); m&=np.isnan(lama[...,0])|dl; lama[m]=(a[...,None]*c[0]+b[...,None]*c[1]+g[...,None]*c[2])[m]
    return P
def lipat(n):                         # lipatan kain dari foto bahan aslinya
    g=cv2.resize(cv2.imread(f'{D}/clothes/{n}/{n}_diffuse.png')[...,:3],(N,N),interpolation=cv2.INTER_AREA).astype(np.float32).mean(2)+6; ao=cv2.resize(cv2.imread(f'{D}/clothes/{n}/{n}_ao.png',0),(N,N)).astype(np.float32)/255; h=np.clip(g/(cv2.GaussianBlur(g,(0,0),26)+1),.72,1.22); return h,np.clip(.45+.62*ao,.78,1.08)
def teks(t,warna,w=700,h=150):
    im=Image.new('RGBA',(w,h),(*warna,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',int(h*.8)); b=d.textbbox((0,0),t,font=f); im2=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),(*warna,0)); ImageDraw.Draw(im2).text((4-b[0],4-b[1]),t,font=f,fill=(*warna,255)); return np.array(im2)
def tempel(K,P,im,cx,cy,w,depan,mask=None):
    h=w*im.shape[0]/im.shape[1]; x,y,z=P[...,0],P[...,1],P[...,2]; u=((x-cx)*(1 if depan else -1)/w+.5)*im.shape[1]; v=(.5-(y-cy)/h)*im.shape[0]; q=cv2.remap(im,u.astype(np.float32),v.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); a=q[...,3:].astype(np.float32)/255*((z>.25) if depan else (z<-.05))[...,None]; a=np.nan_to_num(a); K[:]=K*(1-a)+q[...,:3]*a
def motif(sd):                        # pecahan geometris biru-putih-emas seperti kemeja standar
    im=Image.new('RGB',(900,600),(16,30,92)); d=ImageDraw.Draw(im); r=np.random.default_rng(sd); W=[(30,92,190),(92,160,226),(222,230,240),(196,160,92),(18,48,140),(235,238,244),(52,120,205)]
    for i in range(90):
        x,y=r.uniform(-60,900),r.uniform(0,640); l,b_=r.uniform(60,230),r.uniform(14,46); s=r.choice((-1,1)); k=l*.75; d.polygon([(x,y),(x+k*s,y-l),(x+k*s+b_,y-l),(x+b_,y)] if i%3 else [(x,y),(x+l*.5,y),(x+l*.25*s,y-l*.6)],fill=W[i%7])
    return np.array(im)
def halus(P,k): return P
def simpan(K,n,P):
    k=np.isnan(P[...,0]).astype('uint8'); K=np.clip(K,0,255).astype('uint8'); K=cv2.inpaint(K,cv2.dilate(k,np.ones((3,3)))&k&cv2.dilate(1-k,np.ones((9,9))),3,cv2.INPAINT_TELEA); cv2.imwrite(f'{TX}/{n}.jpg',cv2.cvtColor(K,cv2.COLOR_RGB2BGR),[1,93])
def tinggi(n):                        # tinggi kain 0..1 menurut posisi badan: lipatan siku, ketiak, pinggang, ujung baju, lutut + lajur kancing, saku, jahitan
    P=peta(n); x,y,z=np.moveaxis(np.nan_to_num(P,nan=0),2,0); r=np.random.default_rng(5 if n.endswith('01') else 9)
    def acak(f,k=9): return sum(np.sin(f*r.uniform(.5,1.5)*(x*a+y*b+z*c)+r.uniform(0,6.28)) for a,b,c in r.normal(size=(k,3)))/k**.5
    alur=lambda t:(1-np.abs(np.sin(t)))**1.7; w1,w2,w3=acak(1.3),acak(2.6),acak(5.); ax=np.abs(x); sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    lengan=sm(1.75,2.2,ax)*sm(1.0,1.8,y); badan=(1-lengan)*sm(.6,1.1,y); kaki=1-sm(.5,1.2,y)
    v_=(ax-1.9)*.62-(y-5.0)*.78; el=np.exp(-((v_-2.55)/.75)**2); th=np.arctan2(x,z-.1); H=np.zeros_like(x)
    H+=lengan*(alur(v_*4.2+w1*1.5+z*1.6)*(.22+.78*el)*.95+alur(v_*7.5-z*2.6+w2*1.3)*.22*(.4+el))                    # siku & sepanjang lengan
    kx,ky=ax-1.75,y-4.55; dk=np.hypot(kx,ky); H+=badan*alur(np.arctan2(ky,-kx)*4.5+w1*.9)*np.exp(-((dk-.75)/.62)**2)*.85     # tarikan dari ketiak
    H+=badan*alur(y*2.9+ax*1.25+w1*1.5)*np.exp(-((y-2.45)/.75)**2)*(.35+.65*sm(.5,1.5,ax))*.70                                # pinggang
    H+=badan*alur(th*3.2+w1*1.1)*(1-sm(1.2,2.7,y))*.75                                                                      # ujung baju jatuh bergelombang
    H+=kaki*(alur(y*3.2+w1*1.4+x*1.1)*(.16+.8*np.exp(-((y+3.4)/.8)**2)+.8*np.exp(-((y+7.1)/.8)**2))*.7+alur(y*2.1-ax*3.0+w1)*np.exp(-((y-.1)/.8)**2)*.6)
    H*=np.where(kaki>.5,.10,0)          # kemeja rapi disetrika: tanpa lipatan (permintaan pengguna), celana nyaris polos
    H=cv2.GaussianBlur(H.astype(np.float32),(0,0),2.2); H=np.clip(H,0,1.3)/1.3; M=np.ones_like(H); dp=(z>.25)&(badan>.5); X=(P[...,0],P[...,1])
    garis=lambda d,l:np.exp(-(d/l)**2)
    if True:
        lj=dp&(ax<.17)&(y<5.45); H=np.where(lj,H*.75+.12,H); jt=garis(ax-.17,.016)*(dp&(y<5.45)); M*=1-.42*jt; H-=.16*jt                                    # lajur kancing
        for c in np.arange(1.35,5.4,.72):
            d=np.hypot(x,y-c)*(1+99*~dp); k=d<.062; H=np.where(k,H+.30-.12*(d<.022),H); M=np.where(k,1.5-.8*(d<.02),M); M*=1-.45*garis(d-.072,.014)
        sx,sy,sw,sh=1.0,3.76,.47,.50; q=np.maximum(np.abs(x-sx)-sw,np.maximum(np.abs(y-sy)-sh,(np.abs(x-sx)*.45+(sy-y))-sh-.02)); di=dp&(q<0); H=np.where(di,H*.8+.10,H); jt=garis(q+.012,.016)*dp; M*=1-.45*jt; H-=.14*jt; jt=garis(y-(sy+sh-.13),.013)*di; M*=1-.35*jt      # saku dada
        for sgn in (1,): jt=garis(y-4.95+.16*ax,.014)*badan*(z<-.1); M*=1-.35*jt; H-=.1*jt                                       # sambungan punggung
        jt=(garis(ax-1.72-.10*(y-4.6)**2,.018))*(y>3.9)*(y<5.6); M*=1-.35*jt; H-=.12*jt                                          # sambungan bahu
    H=np.clip(H,0,1); halus_=cv2.GaussianBlur(H,(0,0),14); M*=np.clip(1+(H-halus_)*.95,.62,1.22); np.save(f'{TX}/tinggi{n[-2:]}.npy',cv2.resize(H,(768,768),interpolation=cv2.INTER_AREA)); cv2.imwrite(f'{TX}/tinggi{n[-2:]}.png',(H*255).astype('uint8')); return M.astype(np.float32)
TG={}
def kemeja(n,keluar,navy,celana,batas,pola=True,seed=1,lengan=99):
    P=peta(n); h,ao=lipat(n); x,y,z=np.moveaxis(np.nan_to_num(P,nan=-99),2,0); h=1+(cv2.GaussianBlur(h,(0,0),9)-1)*.12; f=h*ao; baju=batas(x,y,z,n); K=np.where(baju[...,None],np.array(navy,float),np.array(celana,float)); g=h*ao; K=K*np.where(baju,f,h*ao)[...,None]
    TG[n]=TG[n] if n in TG else tinggi(n)
    if pola:                          # motif di sisi kanan pemakai, meruncing ke atas
        s=np.arctan2(-x,z+.1); hb=1.15; t=np.clip(1-abs(s-1.25)/1.15,0,1); hh=.35+2.3*t**1.3; m=baju&(y<hb+hh)&(abs(s-1.25)<1.15)&(abs(x)<3)&(y<3.8); im=motif(seed); u=((s-.1)/2.3*860).clip(0,899).astype(int); v=((1-(y-.9)/3.0)*590).clip(0,599).astype(int); K=np.where(m[...,None],im[v,u]*f[...,None],K)
    if n.endswith('01'):              # ikat pinggang hitam
        ik=(y>1.22)&(y<1.74)&(abs(x)<2.6)&~baju; K[ik]=np.array((26,24,24))*g[ik][...,None]
    K=K*TG[n][...,None]; tempel(K,P,teks('DAIHATSU',(236,240,246)),1.0,4.42,.95,True); simpan(K,keluar,P); return K
b3=lambda x,y,z,n:JB[n]
JB={}
def bagian(n):                        # baju vs celana (potongan jahit terpisah)
    z=np.load(f'{D}/clothes/{n}/{n}.npz'); C,F,U,T=z['coord'],z['fvert'],z['fuvs'],z['texco']; p=np.arange(len(C))
    def r(i):
        while p[i]!=i: p[i]=p[p[i]]; i=p[i]
        return i
    for q in F:
        for a in q[1:]: p[r(q[0])]=r(a)
    g=np.array([r(i) for i in range(len(C))]); atas={u for u in np.unique(g) if C[g==u][:,1].max()>5}; M=np.zeros((N,N),np.uint8)
    for f,u in zip(F,U):
        if g[f[0]] in atas: q=T[u]*N; q[:,1]=N-q[:,1]; cv2.fillPoly(M,[np.round(q).astype(int)],1)
    L=np.zeros((N,N),np.uint8); [cv2.fillPoly(L,[np.round(np.stack([T[u][:,0]*N,N-T[u][:,1]*N],1)).astype(int)],1) for f,u in zip(F,U) if g[f[0]] not in atas]; return (cv2.dilate(M,np.ones((21,21)))>0)&(cv2.dilate(L,np.ones((3,3)))==0)
if __name__=='__main__':
    JB['male_casualsuit03']=bagian('male_casualsuit03'); UU=np.arange(N)[None]/N*np.ones((N,1)); b1=lambda x,y,z,n:(UU<.355)|(UU>.715)
    kemeja('male_casualsuit01','s1',(25,38,90),(214,202,182),b1,False); kemeja('male_casualsuit01','s2',(23,35,84),(205,190,168),b1,False)
    for i,(c,cl) in enumerate((((25,40,94),(218,206,188)),((27,42,100),(212,200,180)),((25,40,94),(224,214,198)),((23,36,88),(206,192,172)))): kemeja('male_casualsuit03',f's{3+i}',c,cl,b3,True,i+3)
    n='male_casualsuit01'; P=peta(n); h,ao=lipat(n); x,y,z=np.moveaxis(np.nan_to_num(P,nan=-99),2,0); K=np.ones((N,N,3))*np.array((158,170,184.)); f=(1+(h-1)*.85)*ao
    lg=(y-5.25)*.62+(abs(x)-1.75)>0; lg&=y>1.2; sisi=(abs(x)>1.32+.12*np.maximum(y-2,0)*0)&(abs(z-.35)<.62)&(y>1.5)&(y<5.2)&b1(0,0,0,0); K[sisi|(lg)]=(24,30,62)
    yoke=(z>.1)&(y>4.28)&~lg; ker=(y>5.75)&~lg; K[yoke|ker]=(176,16,34); man=(abs(x)>4.55)|((abs(x)>3.4)&(y<3.1)); K[man&(y>1.6)&lg]=np.array((158,170,184))
    for sx in (-1,1): m=(z>.4)&(abs(x-sx*.98)<.60)&(y>3.92)&(y<4.30); K[m]=(166,14,32); m=(z>.4)&(abs(abs(x-sx*.98)-.60)<.02)&(y>3.0)&(y<4.0); K[m]=(120,130,146)
    m=(z>.4)&(abs(x)<.03)&(y>1.0)&(y<5.6); K[m]*=.62;  K*=f[...,None]*TG[n][...,None]
    im=np.zeros((90,160,4),'uint8'); im[...]=(236,236,238,255); im[6:-6,6:-6]=(196,14,30,255); lo=Image.open(HERE+'/tex/pnj_kotak.png').convert('RGBA').resize((160,90)); tempel(K,P,np.array(lo) if lo.size else im,1.02,4.78,.62,True); tempel(K,P,teks('DAIHATSU',(206,16,36)),0,4.55,2.3,False); simpan(K,'mek',P)
    for n,k in (('young_asian_male',(.86,.70,.57)),('middleage_asian_male',(.80,.63,.50)),('old_asian_male',(1.05,1.12,1.15)),('young_asian_female',(.95,.86,.79)),('middleage_asian_female',(.90,.76,.63))):
        s=open(f'{D}/skins/{n}/{n}.mhmat').read(); i=cv2.imread(f'{D}/skins/{n}/'+re.search(r'diffuseTexture (\S+)',s)[1]); i=cv2.resize(i,(1536,1536),interpolation=cv2.INTER_AREA); cv2.imwrite(f'{TX}/k_{n}.jpg',np.clip(i*np.array(k[::-1]),0,255),[1,92])
        if n=='young_asian_male': cv2.imwrite(f'{TX}/k_terang.jpg',np.clip(i*np.array((.74,.84,.96)),0,255),[1,92]); cv2.imwrite(f'{TX}/k_gelap.jpg',np.clip(i*np.array((.46,.58,.76)),0,255),[1,92])
        if n=='middleage_asian_female': cv2.imwrite(f'{TX}/k_putih2.jpg',np.clip(i*np.array((.88,.93,1.0)),0,255),[1,92])
    for a in ('m2','m3','f2'): cv2.imwrite(f'{TX}/{a}.jpg',cv2.resize(cv2.imread(f'{TX}/{a}.png'),(1024,1024),interpolation=cv2.INTER_AREA),[1,92])
    i=cv2.imread(D+'/clothes/male_casualsuit05/male_casualsuit05_diffuse.png'); cv2.imwrite(f'{TX}/m5.jpg',cv2.resize(i,(1024,1024),interpolation=cv2.INTER_AREA),[1,92])
