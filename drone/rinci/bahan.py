# Versi rinci (dijalankan di scene.py setelah aset siap): bahan berelief, pohon bercabang, motor & orang realistis.
D0=HERE
def _nz(s,sc_,det=3,lo=.35,hi=.65):
    mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=sc_ if isinstance(sc_,tuple) else (sc_,)*3; s.l(s.n("ShaderNodeNewGeometry").outputs[0],mp.inputs[0]); n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; s.l(mp.outputs[0],n.inputs[0])
    r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; return r.outputs[0]
def _bump(s,b,*lap):      # lap: (tinggi, kuat, jarak m), bertumpuk
    pr=None
    for h,k,d in lap:
        bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=k; bp.inputs['Distance'].default_value=d; s.l(h,bp.inputs['Height'])
        if pr: s.l(pr,bp.inputs['Normal'])
        pr=bp.outputs[0]
    s.l(pr,b.inputs['Normal'])
def _xyz(s): x=s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeNewGeometry").outputs[0],x.inputs[0]); return x.outputs
def _ubin(s,X,Y,w,h,nat,geser=0.):      # -> (faktor nat 0..1, nilai acak tiap ubin)
    u=s.math('DIVIDE',X,w); v=s.math('DIVIDE',Y,h); rv=s.math('FLOOR',v)
    if geser: u=s.math('ADD',u,s.math('MULTIPLY',s.math('FLOORED_MODULO',rv,2),geser))
    f=lambda q,L: s.math('LESS_THAN',s.math('MULTIPLY',s.math('SUBTRACT',.5,s.math('ABSOLUTE',s.math('SUBTRACT',s.math('FRACT',q),.5))),L),nat/2)
    cb=s.n("ShaderNodeCombineXYZ"); s.l(s.math('FLOOR',u),cb.inputs[0]); s.l(rv,cb.inputs[1]); wn=s.n("ShaderNodeTexWhiteNoise"); wn.noise_dimensions='2D'; s.l(cb.outputs[0],wn.inputs[0])
    return s.math('MAXIMUM',f(u,w),f(v,h)), wn.outputs[0]
def _rough(s,b,r0,r1,f): s.l(s.math('ADD',r0,s.math('MULTIPLY',f,r1-r0)),b.inputs['Roughness'])
def halaman2():      # ubin porselen putih 1,2 x 1,2 m, nat nyata, tiap ubin sedikit beda
    s=M('halaman'); b=s.n("ShaderNodeBsdfPrincipled"); X,Y,_=_xyz(s); n,r=_ubin(s,X,Y,1.2,1.2,.012); c=s.mixc(r,(.44,.445,.45),(.53,.53,.53)); c=s.mixc(s.math('MULTIPLY',_nz(s,2.2,5),.28),c,(.38,.38,.385)); c=s.mixc(n,c,(.20,.20,.20)); s.l(c,b.inputs['Base Color'])
    _rough(s,b,.20,.38,_nz(s,.9,4)); _bump(s,b,(s.math('SUBTRACT',1,n),.6,.006),(_nz(s,60,2),.05,.002)); return s.finish(b.outputs[0])
_phi={}
def _pimg(f,nc):
    if f not in _phi: _phi[f]=bpy.data.images.load(f'{HERE}/tex/ph/{f}.jpg'); _phi[f].colorspace_settings.name='Non-Color' if nc else 'sRGB'
    return _phi[f]
def foto(s,b,n,m,uv=False,kn=1.,rot=0,jauh=True):      # tekstur foto: m = lebar satu ubin gambar (meter); warna + relief + kekasaran. Mengembalikan warna
    src=s.n("ShaderNodeUVMap").outputs[0] if uv else s.n("ShaderNodeNewGeometry").outputs[0]; mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=(1/m,)*3; mp.inputs[2].default_value=(0,0,rot); s.l(src,mp.inputs[0]); R=[]
    for k in ('Diffuse','nor_gl','Rough'): t=s.n("ShaderNodeTexImage"); t.image=_pimg(f'{n}_{k}',k!='Diffuse'); s.l(mp.outputs[0],t.inputs[0]); R.append(t.outputs[0])
    nm=s.n("ShaderNodeNormalMap"); nm.inputs[0].default_value=kn
    if uv: nm.uv_map='UVMap'; s.l(R[1],nm.inputs[1]); s.l(nm.outputs[0],b.inputs['Normal'])
    else:      # bidang datar tanpa UV: relief dari terang-gelap foto
        g=s.n("ShaderNodeRGBToBW"); s.l(R[0],g.inputs[0]); bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.55*kn; bp.inputs['Distance'].default_value=.02; s.l(g.outputs[0],bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal'])
    s.l(R[2],b.inputs['Roughness']); return R[0]
def _kali(s,c,k): return s.mixc(1,c,k,'MULTIPLY')
def _bentang(s,c,k=.35): return s.mixc(s.math('MULTIPLY',_nz(s,(.07,.11,.1),4,.3,.7),k),c,_kali(s,c,(.62,.62,.62)))      # variasi besar supaya pengulangan gambar tidak kelihatan
def aspal3():
    s=M('asphalt'); b=s.n("ShaderNodeBsdfPrincipled"); c=foto(s,b,'asphalt_04',3.1); c=_kali(s,c,(.30,.305,.32)); c=s.mixc(s.math('MULTIPLY',_nz(s,(.03,.62,1),2),.30),c,_kali(s,c,(.62,.62,.63))); s.l(_bentang(s,c),b.inputs['Base Color']); return s.finish(b.outputs[0])
def rumput2(n):
    s=M(n); b=s.n("ShaderNodeBsdfPrincipled"); c=foto(s,b,'leafy_grass',2.6,kn=1.6); c=_kali(s,c,(.62,1.02,.42)); s.l(_bentang(s,c,.5),b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value=.25; return s.finish(b.outputs[0])
def genteng():
    s=M('roof'); b=s.n("ShaderNodeBsdfPrincipled"); c=foto(s,b,'clay_roof_tiles_02',2.4,uv=True,kn=1.3); q=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; hs=s.n("ShaderNodeHueSaturation"); hs.inputs['Saturation'].default_value=.55; hs.inputs['Value'].default_value=1.25; s.l(c,hs.inputs['Color']); s.l(s.mixc(.55,_kali(s,hs.outputs[0],(.72,.62,.58)),q),b.inputs['Base Color']); return s.finish(b.outputs[0])
def polos(n,f,m,k,uv=False,kn=1.): s=M(n); b=s.n("ShaderNodeBsdfPrincipled"); c=foto(s,b,f,m,uv=uv,kn=kn); s.l(_bentang(s,_kali(s,c,k),.3),b.inputs['Base Color']); return s.finish(b.outputs[0])
def paving2():      # paving blok 20x10 cm susun bata, tiap blok beda warna
    s=M('paving'); b=s.n("ShaderNodeBsdfPrincipled"); X,Y,_=_xyz(s); n,r=_ubin(s,X,Y,.42,.21,.016,.5); c=s.mixc(r,(.27,.235,.215),(.43,.385,.35)); c=s.mixc(s.math('MULTIPLY',_nz(s,(.35,.35,.35),4),.35),c,(.22,.20,.185)); c=s.mixc(s.math('MULTIPLY',_nz(s,70,2),.20),c,(.50,.46,.42)); c=s.mixc(n,c,(.075,.068,.06)); s.l(c,b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.78; _bump(s,b,(s.math('SUBTRACT',1,n),.9,.012),(_nz(s,90,3),.25,.003)); return s.finish(b.outputs[0])
def panel_mat(name,a,z,r0,r1,coat=0):      # cat bersih & rata (permintaan pengguna: JANGAN kusam/bernoda seperti video referensi)
    s=M(name); b=s.n("ShaderNodeBsdfPrincipled"); q=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; s.l(_kali(s,q,a),b.inputs['Base Color']); b.inputs['Roughness'].default_value=(r0+r1)/2; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.07; _bump(s,b,(_nz(s,260,2),.02,.001)); return s.finish(b.outputs[0])
def dinding2():      # tembok kota: cat bersih, hanya tekstur cat halus, tanpa noda/aliran air
    s=M('wall'); b=s.n("ShaderNodeBsdfPrincipled"); q=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; s.l(_kali(s,q,(.80,.80,.80)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62; _bump(s,b,(_nz(s,35,4),.10,.004)); return s.finish(b.outputs[0])
def kaca_blok():      # balok kaca: bening kehijauan, pinggir gelap, permukaan bergelombang
    s=M('blok'); b=s.n("ShaderNodeBsdfPrincipled"); q=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; s.l(_kali(s,q,(1.32,1.32,1.32)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.06; b.inputs['Specular IOR Level'].default_value=.9; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.03; _bump(s,b,(_nz(s,(13,13,13),2),.35,.02)); return s.finish(b.outputs[0])
def daun2():
    s=M('leaf'); a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; oi=s.n("ShaderNodeObjectInfo"); hs=s.n("ShaderNodeHueSaturation"); s.l(a,hs.inputs['Color']); s.l(s.math('ADD',s.math('MULTIPLY',oi.outputs['Random'],.045),.470),hs.inputs['Hue']); s.l(s.math('ADD',s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',oi.outputs['Random'],7.3)),.5),.62),hs.inputs['Value']); hs.inputs['Saturation'].default_value=.90; a=hs.outputs[0]
    b=s.n("ShaderNodeBsdfPrincipled"); s.l(a,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.45; t=s.n("ShaderNodeBsdfTranslucent"); s.l(s.mixc(1,a,(1.5,1.5,.55),'MULTIPLY'),t.inputs[0]); m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=.36; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
_lama=dict(MT)
MT.update(halaman=halaman2(),asphalt=aspal3(),paving=paving2(),concrete=polos('concrete','brushed_concrete',3.2,(1.25,1.22,1.15)),soil=rumput2('soil'),grass=rumput2('grass'),roof=genteng(),sand=polos('sand','coast_sand_01',3.,(1.9,1.75,1.5)),bark=polos('bark','bark_brown_02',1.2,(.8,.75,.7)),wall=dinding2(),blok=kaca_blok(),leaf=daun2(),
 gblock=mat('gblock',(.84,.86,.86),.45), white=panel_mat('white',(.70,.705,.71),(.62,.625,.635),.34,.50),atapputih=panel_mat('atapputih',(.50,.505,.51),(.42,.425,.435),.50,.68),red=panel_mat('red',(.56,.015,.040),(.52,.010,.024),.24,.34,.6),
 baja=mat('baja',(.62,.63,.65),.24,metal=1),alum=mat('alum',(.50,.51,.53),.30,metal=.9),alumg=mat('alumg',(.075,.08,.088),.35,metal=.6),karet=mat('karet',(.012,.012,.013),.7),kuningu=mat('kuningu',(.78,.47,.03),.7),
 tanahpot=mat('tanahpot',(.07,.045,.03),.95),huruf=mat('huruf',(.93,.93,.92),.30,coat=.5,ealways=.10,ecol=(1,1,1)),ukir=mat('ukir',(.84,.84,.82),.38),celah=mat('celah',(.035,.037,.04),.8),kacabuka=mat('kacabuka',(.04,.05,.06),.05,spec=1))
def _ganti(obs):      # aset yang sudah dibangun ikut memakai bahan baru
    for o in obs:
        for k,m in enumerate(o.data.materials):
            for n,l in _lama.items():
                if m and m is l and MT[n] is not l: o.data.materials[k]=MT[n]
_ganti([*TREES,*PALMS,PERSON,MOTOR,PARKIR])
exec(compile(open(D0+'/penajam/pohon.py').read(),'pohon','exec'))      # MANGGA, KETAPANG, JATI, NANGKA, RINDANG, PALMS (kelapa)
_POH=[NANGKA,MANGGA,KETAPANG,JATI]
# motor dari foto asli & manusia realistis
MT.setdefault('hitamk2',mat('hitamk2',(.022,.022,.026),.6)); MT['besi']=mat('besi',(.55,.56,.58),.3,1); MT['cermin']=mat('cermin',(.92,.93,.94),.02,1); MT['putihcat']=mat('putihcat',(.85,.85,.83),.55)
exec(compile(open(D0+'/penajam/motor.py').read(),'motor','exec'))
_ms=list(M3); _HIT=[0,0]
_instl=inst
def inst(src,loc,rot=0,scale=1,color=None):
    if src in TREES:      # semak kecil tetap semak; sisanya pohon bercabang
        sk=scale if isinstance(scale,(int,float)) else scale[0]
        if sk>.4: _HIT[0]+=1; return _instl(_POH[(_HIT[0]*7+int(abs(loc[0])))%4],loc,rot,sk*.92)
    if src in (MOTOR,PARKIR):
        _HIT[1]+=1; n,v=_ms[_HIT[1]%len(_ms)]
        if src is PARKIR: q=motor(n,*loc,rot,v); return q[0]
        r=pt(None,loc,(0,0,rot)); r.name='motorjalan'; dx,dz=MTR[n][2]
        for o in motor(n,0,0,0,0,v): o.parent=r
        o=_instl(ORG['naik1' if _HIT[1]%3 else 'naik2'],(dx,0,dz+.09),math.pi/2); o.parent=r; return r
    return _instl(src,loc,rot,scale,color)
# orang: yang dekat jalur drone memakai manusia realistis bertulang, yang jauh tetap figur ringan
_orangl=orang; _jal=np.array([cam_at(k/6)[0] for k in range(int(DUR*6))]); HID=[]
_SAL=['p2','w1','p3','w3','p4','w4','p6','w2','p1','w5']; _TAM=['tamu1','tamu3','ngopi1','tamu2','ngopi3','ngopi2','jual1']; _ko=[0,0]
def dekat_jalur(x,y,z,R=17): return np.sqrt(((_jal-np.array([x,y,z+1]))**2).sum(1)).min()<R
def orang(x,y,z=.2,a=0,baju=None,cel=None,kepala=None,pose='diam',ph=None,sk=1,asli=None):
    if asli is None: asli=dekat_jalur(x,y,z) if (x or y) else z>.17
    if not asli or os.environ.get('ORANG')=='0': return _orangl(x,y,z,a,baju,cel,kepala,pose,ph,sk)
    k=0 if baju==MERAH else 1; L=(_SAL,_TAM)[k]; n=L[_ko[k]%len(L)]; _ko[k]+=1
    root=pt(None,(x,y,z),(0,0,a)); rg=hidup(n,0,0,0,math.pi/2,{'jalan':'diam','sapa':'sambut0','duduk':'duduk'}.get(pose,pose)); rg.parent=root
    if pose=='duduk': sd=json.loads(ORG[n]['sendi']); rg.location=(0,0,.53-sd['upperleg01.L'][2])
    HID.append((root,rg,pose,len(HID)*.37)); return root
exec(compile(open(D0+'/penajam/gerak.py').read(),'gerak','exec'))
def gerak_orang(t):
    orang_bergerak(t); s=math.sin
    for root,rg,p,f in HID:
        b=lambda k,x=0,y=0,z=0:_rot(rg,k,x,y,z)
        if p=='jalan':
            for b_,ph in (('L',0),('R',math.pi)): w=2*math.pi*(t+f)/1.06+ph; b('upperleg01.'+b_,-.42*s(w)); b('lowerleg01.'+b_,.10+.80*max(0,s(w+1.15))**1.4); b('foot.'+b_,-.25*s(w-.4)); b('upperarm01.'+b_,.34*s(w)); b('lowerarm01.'+b_,-.22-.12*max(0,-s(w)))
            b('root',.03,0,.06*s(2*math.pi*(t+f)/1.06))
        elif p=='duduk':
            for b_,k in (('L',1),('R',-1)): b('upperleg01.'+b_,-1.50,0,.07*k); b('lowerleg01.'+b_,1.42); b('upperarm01.'+b_,-.42); b('lowerarm01.'+b_,-.75+.08*s(t*1.3+f+k),0,-.25*k)
        elif p=='sapa': b('upperarm01.R',-.5,0,-.1); b('lowerarm01.R',-1.5+.10*s(t*5+f),0,.3*s(t*5+f))
