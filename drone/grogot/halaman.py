# Halaman Masjid Agung: taman kecil bertanggul, bangku, motor jamaah, rombongan jamaah, dan anak-anak bermain
b=Batch(); TAMAN=((31.2,-76,5.,17.),(31.2,-53,5.,17.),(-53.5,-80,4.6,16.),(-53.5,-61,4.6,13.))
for cx,cy,w_,d_ in TAMAN:
    b.obox('kanstin',cx,cy,w_,d_,.05,.34,0); b.obox('hijau',cx,cy,w_+.06,d_+.06,.05,.20,0); b.obox('rumputt',cx,cy,w_-.44,d_-.44,.05,.37,0)
    for k in range(int(d_/1.15)):      # pagar tanaman rendah & bunga
        for e in (-1,1): inst(R.choice(RINDANG),(cx+e*(w_/2-.62),cy-d_/2+.8+k*1.1,.28),R.random()*6.28,(R.uniform(.085,.11),)*2+(R.uniform(.075,.10),))
    for k in range(int(w_*d_*2.2)): x,y=cx+R.uniform(-.28,.28)*w_,cy+R.uniform(-.44,.44)*d_; inst(R.choice(RUMPUT),(x,y,.34),R.random()*6.28,(R.uniform(.22,.38),)*2+(R.uniform(.16,.30),))
    for k in range(26): x,y=cx+R.uniform(-.26,.26)*w_,cy+R.uniform(-.44,.44)*d_; b.cyl(R.choice(('merahb','kuningcat','putih','payungo')),x,y,.07,.02,.58,.64,6); b.cyl('hijaub',x,y,.008,.008,.36,.6,4)
    tanam(FOX[int(abs(cy))%3],cx,cy-d_/4,.82,.34); tanam(KETAPANG,cx,cy+d_/4,.46,.34)
    sx=-1 if cx>0 else 1
    for e in (-.25,.25): x,y=cx+sx*(w_/2+.55),cy+e*d_; b.obox('geladak',x,y,.46,1.9,.50,.56,0); [b.obox('kanstin',x,y+q,.40,.14,.10,.50,0) for q in (-.75,.75)]
b.build('taman',True,('hijaub',))
# motor jamaah berjajar di dekat masjid
for k in range(14): motor(JM[(k*5)%7][0],10.5+k*.92,-25.6+R.uniform(-.12,.12),.11,-math.pi/2+R.uniform(-.12,.12),JM[(k*5)%7][1])
for k in range(15): motor(JM[(k*4+1)%7][0],-48.0+R.uniform(-.1,.1),-70+k*.98,.11,math.pi+R.uniform(-.12,.12),JM[(k*4+1)%7][1])
# rombongan: berdiri melingkar mengobrol
def rombongan(cx,cy,L,r=.85,z=.10):
    for k,n in enumerate(L): a=k*2*math.pi/len(L)+cx; x,y=cx+r*math.cos(a),cy+r*math.sin(a); orang(n,x,y,z,a-math.pi/2+R.uniform(-.25,.25),'bicara' if k%2==0 else 'dengar')
rombongan(-40,-35,('tamu1','jual2','ngopi3','tamu3')); rombongan(3,-40,('jual2','tamu2','jual2')); rombongan(9,-70,('jual1','ngopi1','tamu1','ngopi3'),.95); rombongan(-36,-50,('jual2','tamu3','jual2')); rombongan(26.5,-60,('ngopi1','tamu3')); rombongan(-8,-31,('jual1','jual2','ngopi3'))
rombongan(-6,-52,('tamu1','jual2')); rombongan(14,-58,('jual2','ngopi3','jual2')); rombongan(-32,-28,('tamu3','jual1'))
# jamaah menyeberangi halaman
for n,P,t0 in (('jual2',[(26,-94),(18,-70),(8,-45),(2,-19.8)],-12),('ngopi3',[(26.9,-94),(18.9,-70),(8.9,-45),(2.9,-19.8)],-12),('tamu1',[(-46,-44),(-28,-36),(-12,-19.8)],3),('jual2',[(-46.8,-43.4),(-28.6,-35),(-12.8,-19.8)],3),('jual1',[(12,-27),(-4,-38),(-36,-58),(-44,-64)],-5)): pejalan(n,P,.10,1.15,t0)
# anak-anak: berkejaran di sekitar air mancur & bermain bola
def anak(n,P,v,t0,sk=.66):
    rg=pejalan(n,P,.10,v,t0)
    if rg: rg.scale=(sk,)*3; rg.pose.bones['head'].scale=(1.16,)*3
    return rg
def busur(r,a0,a1,m=26): return [(KX+r*math.cos(a),KY+r*math.sin(a)) for a in np.linspace(a0,a1,m)]
anak('jual1',busur(18.8,-2.6,4.2),1.55,-2); anak('tamu3',busur(19.5,-2.75,4.05),1.55,-2,.62); anak('jual2',busur(19.1,.8,-5.),1.35,-6,.64)
BOLA=[(18,-38),(23,-43),(15,-46),(21,-36),(13,-41),(20,-47),(18,-38)]
anak('ngopi3',BOLA*3,1.7,-8,.68); anak('jual1',[(x+1.6,y-1.2) for x,y in BOLA[2:]+BOLA[:2]]*3,1.6,-8,.64); anak('ngopi1',[(x-1.3,y+1.5) for x,y in BOLA[4:]+BOLA[:4]]*3,1.6,-8,.70)
_bb=Batch(); _bb.add('putih',[(.11*math.sin(p)*math.cos(q),.11*math.sin(p)*math.sin(q),.11*math.cos(p)) for p in np.linspace(0,math.pi,9) for q in np.arange(14)*math.pi/7],[(i*14+j,(i+1)*14+j,(i+1)*14+(j+1)%14,i*14+(j+1)%14) for i in range(8) for j in range(14)]); BL=_bb.build('bola',True); _BJ=np.array(BOLA*6,float)
_h1=hidup
def hidup(t):
    _h1(t); u=((t+8)/2.6)%(len(_BJ)-1); i=int(u); w=1-(1-(u-i))**2.2; p=_BJ[i]*(1-w)+_BJ[i+1]*w; BL.location=(p[0],p[1],.22+.9*math.sin(math.pi*min(1,w*1.15))*(i%2)*(w<.87)); BL.rotation_euler=(t*6,t*4,0)
