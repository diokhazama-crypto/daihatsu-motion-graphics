"""Bikin semua tekstur untuk kota 3D (drone/tex/*.png)."""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tex"); os.makedirs(D, exist_ok=True)
R = np.random.default_rng(7)
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
def save(a, n): Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).save(f"{D}/{n}.png")

def fbm(h, w, base=4, octs=7, per=0.55, ax=1.0):
    """noise yang bisa di-tile"""
    out = np.zeros((h, w)); amp = 1; tot = 0
    for o in range(octs):
        gy = max(1, int(base * 2**o)); gx = max(1, int(base * ax * 2**o))
        if gy > h or gx > w: break
        g = R.random((gy, gx)); y = np.arange(h) / h * gy; x = np.arange(w) / w * gx
        y0 = y.astype(int); x0 = x.astype(int); fy = y - y0; fx = x - x0
        fy = (fy*fy*(3-2*fy))[:, None]; fx = (fx*fx*(3-2*fx))[None]
        a = g[y0 % gy][:, x0 % gx]; b = g[y0 % gy][:, (x0+1) % gx]
        c = g[(y0+1) % gy][:, x0 % gx]; d = g[(y0+1) % gy][:, (x0+1) % gx]
        out += amp * ((a*(1-fx)+b*fx)*(1-fy) + (c*(1-fx)+d*fx)*fy); tot += amp; amp *= per
    return out / tot
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def mix(a, b, t): return np.asarray(a)*(1-t) + np.asarray(b)*t

# ---------- langit (equirect) ----------
H, W = 1536, 3072
el = (0.5 - (np.arange(H)+.5)/H) * math.pi
az = (np.arange(W)+.5)/W
E_ = np.clip(el, 0, None)[:, None]
# awan: noise di-proyeksi ke bidang supaya mengecil ke cakrawala
n = fbm(2048, 2048, 5, 8, .56)
elg = np.maximum(E_, 0.015); th = az[None]*2*math.pi
r = 0.42/np.tan(elg + .13)
u = ((r*np.cos(th))*.5 % 1 * 2047).astype(int); v = ((r*np.sin(th))*.5 % 1 * 2047).astype(int)
c = n[v, u]; c2 = n[(v+26) % 2048, (u+18) % 2048]
cl = ss(.47, .64, c)[..., None]; lit = np.clip(.75 + (c-c2)*5, .35, 1.15)[..., None]
t = (E_/(math.pi/2))[..., None]
def sky(zen, mid, hor, cloudL, cloudD, name, dens):
    g = mix(hor, mid, ss(0, .24, t)); g = mix(g, zen, ss(.14, .8, t))
    cloud = mix(cloudD, cloudL, np.clip(lit-.2, 0, 1))
    g = mix(g, cloud, cl*dens*ss(.005, .10, t)); g[el < 0] = np.array(hor)
    save(g, name)
sky([.22,.45,.74],[.53,.70,.85],[.93,.82,.68],[1,.95,.87],[.70,.68,.70],"sky_day",.85)
sky([.10,.17,.38],[.38,.36,.58],[.92,.62,.48],[.95,.60,.52],[.30,.29,.46],"sky_dusk",.8)

# ---------- genteng ----------
S = 512; y, x = np.mgrid[0:S, 0:S]/S
row = (y*8) % 1; ri = (y*8).astype(int); xo = (x*8 + .5*(ri % 2)) % 1; ci = (x*8+.5*(ri % 2)).astype(int) % 8
var = R.random((8, 8))[ri, ci]
sh = (.55 + .45*np.sin(np.pi*xo)**.6) * (.55+.45*ss(0, .25, row)) * (.75+.35*var) * (.8+.4*fbm(S, S, 4))
save(np.repeat(np.clip(sh, 0, 1)[..., None], 3, 2), "roof")

# ---------- aspal, paving, rumput ----------
a = .5+.25*(fbm(1024,1024,4,4)-.5)+.35*(R.random((1024,1024))-.5)*.5+.5*(fbm(1024,1024,64,4)-.5)
save(np.repeat(a[..., None], 3, 2), "asphalt")
S = 512; g = np.full((S,S), .8); 
for i in range(16):
    for j in range(8):
        y0, x0 = i*32, j*64+(i%2)*32; k=.65+.3*R.random()
        xs=(np.arange(x0+2,x0+62)%S); g[y0+2:y0+30][:, xs]=k
        g[y0:y0+2]=.42; g[y0:y0+32, x0%S:(x0%S)+2]=.42
save(np.repeat((g*(.8+.4*fbm(S,S,8)))[...,None],3,2),"paving")

# ---------- glass block: 8x8 blok ----------
S = 1024; N = 8; y, x = np.mgrid[0:S, 0:S]/S*N; fx, fy = x % 1, y % 1
ix, iy = x.astype(int), y.astype(int); k = R.random((N, N))[iy, ix]; k2 = R.random((N, N))[iy, ix]
e = np.minimum(np.minimum(fx, 1-fx), np.minimum(fy, 1-fy))
joint = 1-ss(.03, .055, e); rim = ss(.05,.08,e)*(1-ss(.15, .24, e))
body = .30+.20*k + .16*np.sin(fx*9+k2*6)*np.sin(fy*8+k*6)
gleam = np.exp(-((fx-.3)**2+(fy-.28)**2)/.012)*(.3+.6*k2)
v = body*(1-rim)+.78*rim + gleam*.5
col = np.stack([v*.90, v*1.0, v*1.02], -1); col = mix(col, [.86,.87,.86], joint[..., None])
save(col, "glassblock")
save(np.repeat((ss(.04,.2,e)*(.7+.3*k))[...,None],3,2), "glassblock_h")
em = (1-joint)*(.45+.55*k)*(.45+.55*ss(.05,.4,e)); save(np.stack([em, em*.86, em*.66], -1), "glassblock_e")

# ---------- motif Dayak (sulur simetris) 1 x 4 ----------
W0, H0 = 512, 2048; im = Image.new("L", (W0*2, H0*2), 255); d = ImageDraw.Draw(im); cx = W0
def spiral(x0, y0, r0, a0, turns, sgn, w0):
    N = 90; pts = []
    for i in range(N+1):
        s = i/N; rr = r0*(1-s)**.85+4; a = a0+sgn*s*turns*2*math.pi
        pts.append((x0+rr*math.cos(a), y0+rr*math.sin(a), w0*(1-.55*s)))
    for m in (1, -1):
        for px, py, pw in pts:
            X = cx+m*(px-cx); d.ellipse([X-pw, py-pw, X+pw, py+pw], fill=0)
for b in range(4):
    y0 = b*1024
    spiral(cx+215, y0+230, 175, math.pi, 1.6, 1, 25)
    spiral(cx+215, y0+640, 175, math.pi, 1.6, -1, 25)
    spiral(cx+110, y0+435, 78, math.pi/2, 1.2, 1, 15)
    spiral(cx+385, y0+435, 85, math.pi, 1.3, -1, 16)
    spiral(cx+340, y0+895, 120, math.pi, 1.4, 1, 20)
    spiral(cx+110, y0+850, 75, 0, 1.2, -1, 14)
    d.polygon([(cx, y0+20), (cx+58, y0+110), (cx, y0+200), (cx-58, y0+110)], fill=0)
    d.polygon([(cx, y0+905), (cx+45, y0+965), (cx, y0+1022), (cx-45, y0+965)], fill=0)
    d.ellipse([cx-34, y0+401, cx+34, y0+469], fill=0)
    for m in (1, -1): d.line([(cx+m*40, y0+720), (cx+m*170, y0+800), (cx+m*40, y0+800)], fill=0, width=24)
d.rectangle([0, 0, W0*2-1, H0*2-1], outline=255, width=50)
im = im.resize((W0, H0), Image.LANCZOS); im.save(f"{D}/dayak.png")

# ---------- fasad gedung tinggi + dinding rumah ----------
def facade(name, nx, ny, wall, glass, mx, my, litp):
    P = 64; a = np.ones((ny*P, nx*P, 3))*np.array(wall); e = np.zeros_like(a)
    for i in range(ny):
        for j in range(nx):
            s = np.s_[i*P+int(my*P):(i+1)*P-int(my*P*.6), j*P+int(mx*P):(j+1)*P-int(mx*P)]
            a[s] = np.array(glass)*(.7+.7*R.random())
            if R.random() < litp: e[s] = np.array([1,.74,.42])*(.4+.6*R.random())
    a *= (.93+.14*fbm(ny*P, nx*P, 4)[..., None]); save(a, name); save(e, name+"_e")
facade("tower1", 16, 16, [.84,.80,.74], [.17,.21,.26], .2, .28, .42)
facade("tower2", 16, 16, [.60,.64,.68], [.24,.34,.42], .05, .12, .45)
P=128; a=np.ones((8*P,8*P,3))*.93; e=np.zeros_like(a)      # dinding rumah jauh: jendela beda-beda, AC, tirai, noda
def kot(q,y0,y1,x0,x1,c): q[int(y0*P):int(y1*P),int(x0*P):int(x1*P)]=c
for i in range(8):
    kot(a,i+.96,i+1,0,8,[.72,.71,.69])
    for j in range(8):
        u=R.random(); w_=R.choice([.42,.56,.70]); x0=j+.5-w_/2; x1=x0+w_
        if u<.12: continue
        y0,y1=(i+.22,i+.70) if u<.88 else (i+.18,i+.95)
        kot(a,y0-.04,y1+.05,x0-.05,x1+.05,[.97,.97,.95]); g_=np.array([.13,.16,.19])*(.7+.8*R.random()); kot(a,y0,y1,x0,x1,g_)
        if R.random()<.5: kot(a,y0,y1,x0,x0+w_*.3,np.array([.70,.62,.50])*(.6+.5*R.random()))
        kot(a,y0,y1,j+.49,j+.51,[.9,.9,.88]); kot(a,y1+.05,y1+.09,x0-.08,x1+.08,[.60,.59,.57])
        if R.random()<.35: kot(a,y0-.12,y0-.05,x0-.1,x1+.1,[[.45,.10,.08],[.15,.30,.45],[.4,.4,.4]][R.integers(3)])
        if R.random()<.25: kot(a,i+.74,i+.90,x0+.05,x0+.33,[.68,.68,.66]); kot(a,i+.76,i+.88,x0+.08,x0+.22,[.25,.25,.26])
        if R.random()<.30: kot(e,y0,y1,x0,x1,np.array([1,.74,.42])*(.4+.6*R.random()))
a*=(.80+.38*fbm(8*P,8*P,3,6,.55,4)[...,None]); save(a,"house"); save(e,"house_e")

# ---------- spanduk: 4 umbul-umbul | bendera & papan ; layar TV ----------
g=Image.new("RGB",(2048,1024),"#ffffff"); d=ImageDraw.Draw(g); lg=Image.open(f"{D}/logo.png").convert("RGBA")
def tegak(x,bg,fg,txt):
    d.rectangle([x,0,x+256,1024],fill=bg); im=Image.new("RGBA",(820,220),(0,0,0,0)); q=ImageDraw.Draw(im); z=150
    while q.textlength(txt,font=ImageFont.truetype(FONT,z))>800: z-=4
    q.text((410,110),txt,font=ImageFont.truetype(FONT,z),fill=fg,anchor="mm"); im=im.rotate(90,expand=True); g.paste(im,(x+18,110),im)
tegak(0,"#c8102e","#ffffff","DAIHATSU"); d.rectangle([256,0,512,512],fill="#d3122e"); tegak(512,"#ffffff","#c8102e","TEST DRIVE"); d.rectangle([512,0,768,60],fill="#c8102e"); d.rectangle([512,964,768,1024],fill="#c8102e"); tegak(768,"#1c2230","#ffffff","SAHABATKU")
d.rectangle([1024,0,2048,163],fill="#d3122e"); d.rectangle([1024,163,2048,320],fill="#ffffff")            # merah putih
d.rectangle([1024,330,2048,630],fill="#c8102e"); l2=lg.resize((820,int(820*lg.height/lg.width))); g.paste(l2,(1024+102,480-l2.height//2),l2)
for i,(t_,c_) in enumerate((("ROCKY","#EDB81C"),("AYLA","#D01020"),("SIGRA","#5a6068"),("GRAN MAX","#1B1D21"))):
    x=1024+i*256; d.rectangle([x,900,x+256,1024],fill="#ffffff"); d.rectangle([x,1006,x+256,1024],fill=c_); z=62
    while d.textlength(t_,font=ImageFont.truetype(FONT,z))>225: z-=2
    d.text((x+128,955),t_,font=ImageFont.truetype(FONT,z),fill="#14181f",anchor="mm")
g.save(f"{D}/spanduk.png")
g=Image.new("RGB",(1536,288)); d=ImageDraw.Draw(g)
for i,(bg,t1,t2) in enumerate((("#1450a8","TEST DRIVE","Coba langsung di sini"),("#c8102e","DAIHATSU","Sahabatku"),("#12161f","SERVIS RESMI","Astra Daihatsu"))):
    x=i*512; d.rectangle([x,0,x+512,288],fill=bg); d.polygon([(x+330,0),(x+512,0),(x+512,288),(x+230,288)],fill={"#1450a8":"#1c63cc","#c8102e":"#a80c24","#12161f":"#c8102e"}[bg]); d.text((x+30,118),t1,font=ImageFont.truetype(FONT,58),fill="#fff",anchor="lm"); d.text((x+32,186),t2,font=ImageFont.truetype(FONT,30),fill="#ffe9c0",anchor="lm")
g.save(f"{D}/layar.png")

# ---------- pasir & laut ----------
s = .75+.4*(fbm(512,512,8)-.5)+.12*(R.random((512,512))-.5); save(s[...,None]*np.array([1,.86,.66]),"sand")

# ---------- papan nama: toko/kantor yang tercatat di peta sekitar dealer ----------
import json
names = [("SENTRAL YAMAHA","#123a8a","#ffffff"),("LISA SALON","#c23f7d","#ffffff"),("PASAR BLAURAN","#1f6b3a","#ffffff"),("SINARMAS MULTIFINANCE","#ffffff","#c4161c"),
 ("DE CAFE","#30353a","#f3efe6"),("SAMSUNG SERVICE","#ffffff","#123a8a"),("HOLLAND BAKERY","#f1e6cc","#b3231c"),("KIMIA FARMA","#ffffff","#0b3f8a"),
 ("CITY HOTEL","#4a2f22","#ffe9c0"),("SUSANA SUPERMARKET","#c4161c","#ffffff"),("PEGADAIAN","#0b7a4b","#ffffff"),("BANK BRI","#0c3a7c","#ffffff")]
at = Image.new("RGB", (1024, 128*len(names))); d = ImageDraw.Draw(at)
for i, (t_, bg, fg) in enumerate(names):
    d.rectangle([0, i*128, 1024, i*128+128], fill=bg); f = ImageFont.truetype(FONT, 78)
    while d.textlength(t_, font=f) > 940: f = ImageFont.truetype(FONT, f.size-4)
    d.text((512, i*128+64), t_, font=f, fill=fg, anchor="mm")
at.save(f"{D}/signs.png"); json.dump([n[0] for n in names], open(f"{D}/signs.json","w"))

# ---------- papan Gedung Klandasan: ukiran kuning di atas biru-hijau, huruf merah ----------
g = Image.new("RGB", (1300, 520), "#0f7f86"); d = ImageDraw.Draw(g)
for i in range(26): x, y = 50*i, 40+(i*137)%440; d.ellipse([x-60, y-40, x+70, y+50], fill=("#1a9a6c","#1766a8","#138c9c")[i%3])
def curl(x, y, r, s, k):
    p = [(x+s*r*(1-t/70)*math.cos(t*.19+k), y+r*(1-t/70)*math.sin(t*.19+k)) for t in range(62)]
    for w, c in ((26,"#5c5a1c"),(18,"#e6d265")): d.line(p, fill=c, width=w, joint="curve")
for i in range(7):
    for yy, k in ((60, 0), (462, 3.1)): curl(100+i*185, yy, 74, 1 if i%2 else -1, k+i)
d.rounded_rectangle([80,118,1220,398], 14, fill="#77858f")
for t_, y, z in (("GEDUNG", 168, 82), ("KLANDASAN", 300, 150)):
    f = ImageFont.truetype(FONT, z); d.text((656, y+6), t_, font=f, fill="#3c0a0a", anchor="mm"); d.text((650, y), t_, font=f, fill="#c8242a", anchor="mm")
g.save(f"{D}/gpark.png")
