# Bahan "seperti asli": cat tembok berbekas hujan, sela gelap, tepi tumpul kena cahaya; aspal mulus tanpa retak; air sungai keruh dengan bercak angin. Dijalankan di scene.py setelah MT.update.
def _nz(s,v,sc_,det,lo,hi,st=(1,1,1),a=0.,c=1.,rg=.55,dis=0):
    if st!=(1,1,1): mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=st; s.l(v,mp.inputs[0]); v=mp.outputs[0]
    n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rg; n.inputs['Distortion'].default_value=dis; s.l(v,n.inputs['Vector']); r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(n.outputs[0],r.inputs[0])
    for i,q in enumerate((lo,hi,a,c)): r.inputs[i+1].default_value=q
    return r.outputs[0]
def _bungkus(nm): m=MT[nm]; s=M.__new__(M); s.m=m; s.t=m.node_tree; return s,next(q for q in s.t.nodes if q.type=='BSDF_PRINCIPLED')
def kotori(nm,noda=.35,sela=.55,kaki=0.,kd=(.115,.115,.085),tumpul=.018,warna=.10,lebar=2.3,kasar=.12,jangkau=.45):
    """menuakan bahan apa pun: bekas aliran hujan, debu di sela & kaki tembok, warna tak rata, tepi tumpul"""
    s,b=_bungkus(nm); g=s.n("ShaderNodeNewGeometry").outputs[0]; i=b.inputs['Base Color']; c=i.links[0].from_socket if i.links else tuple(i.default_value)[:3]
    w=s.mixc(_nz(s,g,.30,5,.25,.75),(1-warna*1.5,1-warna*1.3,1-warna*1.7),(1+warna*.7,)*3); c=s.mixc(1,c,w,'MULTIPLY'); f=s.math('MULTIPLY',s.math('MULTIPLY',_nz(s,g,lebar,5,.47,.80,(1,1,.045),rg=.62),_nz(s,g,.33,3,.36,.66)),noda)
    f=s.math('MAXIMUM',f,s.math('MULTIPLY',_nz(s,g,5.5,6,.56,.82,rg=.7),noda*.45))
    if sela:
        ao=s.n("ShaderNodeAmbientOcclusion",samples=3); ao.inputs['Distance'].default_value=jangkau; r=s.n("ShaderNodeMapRange"); s.l(ao.outputs[1],r.inputs[0]); r.inputs[1].default_value=.25; r.inputs[2].default_value=.85; r.inputs[3].default_value=sela; r.inputs[4].default_value=0; f=s.math('ADD',f,s.math('MULTIPLY',r.outputs[0],_nz(s,g,1.7,4,.25,.65,a=.35)))
    if kaki: z=s.n("ShaderNodeSeparateXYZ"); s.l(g,z.inputs[0]); r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(s.math('ADD',z.outputs[2],s.math('MULTIPLY',_nz(s,g,1.1,5,.2,.8),1.1)),r.inputs[0]); r.inputs[1].default_value=.35; r.inputs[2].default_value=2.1; r.inputs[3].default_value=kaki; r.inputs[4].default_value=0; f=s.math('ADD',f,r.outputs[0])
    f=s.math('MINIMUM',f,.92); s.l(s.mixc(f,c,s.mixc(.55,s.mixc(1,c,(.42,.42,.36),'MULTIPLY'),kd)),i)
    if not b.inputs['Roughness'].links: q=b.inputs['Roughness'].default_value; s.l(s.math('ADD',q-kasar*.3,s.math('MULTIPLY',_nz(s,g,1.3,5,.3,.7),kasar)),b.inputs['Roughness'])
    if tumpul:
        bv=s.n("ShaderNodeBevel",samples=3); bv.inputs[0].default_value=tumpul; k=b.inputs['Normal']
        if k.links and k.links[0].from_node.type=='BUMP': s.l(bv.outputs[0],k.links[0].from_node.inputs['Normal'])
        else: s.l(bv.outputs[0],k)
def cat_(nm,col,rough=.62,sambung=None,**kw):
    MT[nm]=halus_mat(nm,col,tuple(v*.94 for v in col),.5,rough,.14,38,.35)
    if sambung:      # garis sambungan plester tiap sekian meter & beda warna tipis antar bidang
        s,b=_bungkus(nm); g=s.n("ShaderNodeNewGeometry").outputs[0]; i=b.inputs['Base Color']; c=i.links[0].from_socket; sn=s.n("ShaderNodeVectorMath",operation='SNAP'); sn.inputs[1].default_value=(sambung[0],sambung[0]*1.7,sambung[1]); s.l(g,sn.inputs[0]); wn=s.n("ShaderNodeTexWhiteNoise"); s.l(sn.outputs[0],wn.inputs['Vector']); s.l(s.mixc(1,c,s.mixc(wn.outputs[0],(.955,.965,.94),(1.03,1.02,1.03)),'MULTIPLY'),i)
    kotori(nm,**kw)
# warna tembok diukur dari foto Street View (limau pudar, bukan hijau neon)
cat_('limau',(.335,.428,.128),.58,(5.9,3.45),noda=.42,sela=.42,kaki=.45); cat_('limau2',(.20,.275,.075),noda=.45); cat_('limau3',(.45,.53,.25)); cat_('hijau',(.018,.205,.088),.5,noda=.35,kaki=.3); cat_('hijaut',(.022,.255,.098),.48,noda=.38,kaki=.35); cat_('putih',(.755,.755,.725),.55,None,noda=.55,sela=.50,kaki=.45,kd=(.16,.155,.13))
cat_('mint',(.155,.44,.255),.55,noda=.75,sela=.5,kaki=.5,kd=(.10,.095,.06)); cat_('hitamc',(.022,.022,.022),.5,noda=.6,kd=(.20,.18,.15)); cat_('kanstin',(.50,.49,.455),.8,noda=.9,sela=.7,kaki=.6,kd=(.07,.068,.055),warna=.25)
for n_,kw in dict(ukir_p=dict(noda=.25,sela=.3),ukir_l=dict(noda=.25,sela=.3),emasu=dict(noda=.3,sela=.3),batuh=dict(noda=.3,sela=.3),turap=dict(noda=1.,sela=.4,kd=(.06,.062,.035),warna=.25),betonw=dict(noda=1.,sela=.4,warna=.25,kd=(.045,.045,.04),lebar=1.1),betonm=dict(noda=.8),atapbeton=dict(noda=1.2,kd=(.09,.09,.075),warna=.25,tumpul=0),trotoar=dict(noda=.9,warna=.25,kd=(.10,.105,.06),tumpul=0),krem=dict(noda=.5),hijaub=dict(noda=.2,sela=.2),ubinm=dict(noda=.5,tumpul=0),ubinm2=dict(noda=.4,tumpul=0)).items(): kotori(n_,**kw)
kotori('tembok',.75,.45,.55,(.10,.095,.075),0,.16,1.6); kotori('ubin',.30,.35,0,(.30,.28,.24),0,.05,kasar=.10)
def seng_():      # atap seng/genteng: pudar tak rata, karat mengalir, lembar yang lebih baru
    s=M('seng_r'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; uv=s.n("ShaderNodeUVMap").outputs[0]; sp=s.n("ShaderNodeSeparateXYZ"); s.l(uv,sp.inputs[0]); U=sp.outputs[0]
    c=s.mixc(1,a,s.mixc(_nz(s,g,.45,5,.25,.75),(.62,.62,.64),(1.18,1.16,1.12)),'MULTIPLY'); sn=s.n("ShaderNodeVectorMath",operation='SNAP'); sn.inputs[1].default_value=(.82,2.4,1); s.l(uv,sn.inputs[0]); cb=s.n("ShaderNodeVectorMath",operation='ADD'); oi=s.n("ShaderNodeVectorMath",operation='SNAP'); oi.inputs[1].default_value=(9,9,99); s.l(g,oi.inputs[0]); s.l(sn.outputs[0],cb.inputs[0]); s.l(oi.outputs[0],cb.inputs[1]); wn=s.n("ShaderNodeTexWhiteNoise"); s.l(cb.outputs[0],wn.inputs['Vector']); c=s.mixc(1,c,s.mixc(wn.outputs[0],(.84,.84,.85),(1.10,1.10,1.10)),'MULTIPLY')
    kr=s.math('MULTIPLY',_nz(s,g,.11,2,.50,.64),_nz(s,uv,1.6,5,.42,.68,(1,.16,1),rg=.66)); c=s.mixc(s.math('MULTIPLY',kr,.85),c,s.mixc(_nz(s,g,3,4,.3,.7),(.10,.042,.018),(.23,.10,.045))); s.l(c,b.inputs['Base Color']); s.l(s.math('ADD',.42,s.math('MULTIPLY',kr,.4)),b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.4
    w_=s.math('SINE',s.math('MULTIPLY',U,2*math.pi/.19)); bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.025; s.l(w_,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['seng_r']=seng_()
def aspal_(nm,c0,c1,genang=0.,tambal=0.,retak=0.,      # pengguna: aspal mulus, TANPA retak, genangan, tambalan
           noda=.14,jejak_=None):
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; v=s.n("ShaderNodeTexVoronoi"); v.inputs['Scale'].default_value=46; s.l(g,v.inputs['Vector']); bt=s.n("ShaderNodeSeparateColor"); s.l(v.outputs['Color'],bt.inputs[0]); k=bt.outputs[0]      # batu-batu kecil di permukaan
    c=s.mixc(_nz(s,g,.16,6,.28,.72),c0,c1); c=s.mixc(1,c,s.mixc(k,(.62,.62,.63),(1.45,1.42,1.36)),'MULTIPLY'); c=s.mixc(1,c,s.mixc(_nz(s,g,2.6,6,.25,.75,rg=.7),(.80,.80,.80),(1.14,1.13,1.11)),'MULTIPLY')
    if tambal:      # tambalan persegi lebih gelap
        d=s.n("ShaderNodeTexNoise"); d.inputs['Scale'].default_value=1.6; d.inputs['Detail'].default_value=4; s.l(g,d.inputs['Vector']); dv=s.n("ShaderNodeVectorMath",operation='MULTIPLY_ADD'); s.l(d.outputs[1],dv.inputs[0]); dv.inputs[1].default_value=(.16,.16,0); s.l(g,dv.inputs[2])
        for sl,of,bt_ in (((13.,4.1,99),(3,1,0),1-tambal),((5.2,7.7,99),(1.7,4,0),1-tambal*.5)): ad=s.n("ShaderNodeVectorMath",operation='ADD'); s.l(dv.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=of; sn=s.n("ShaderNodeVectorMath",operation='SNAP'); sn.inputs[1].default_value=sl; s.l(ad.outputs[0],sn.inputs[0]); w_=s.n("ShaderNodeTexWhiteNoise"); s.l(sn.outputs[0],w_.inputs['Vector']); c=s.mixc(s.math('MULTIPLY',s.math('GREATER_THAN',w_.outputs[0],bt_),.42),c,s.mixc(1,c,(.45,.45,.47),'MULTIPLY'))
    if retak:
        d=s.n("ShaderNodeTexNoise"); d.inputs['Scale'].default_value=.9; d.inputs['Detail'].default_value=6; s.l(g,d.inputs['Vector']); dv=s.n("ShaderNodeVectorMath",operation='MULTIPLY_ADD'); s.l(d.outputs[1],dv.inputs[0]); dv.inputs[1].default_value=(1.5,1.5,0); s.l(g,dv.inputs[2]); q=s.n("ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); q.inputs['Scale'].default_value=.16; s.l(dv.outputs[0],q.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(q.outputs[0],r.inputs[0]); r.inputs[1].default_value=.0012; r.inputs[2].default_value=.0042; r.inputs[3].default_value=1; r.inputs[4].default_value=0
        c=s.mixc(s.math('MULTIPLY',s.math('MULTIPLY',r.outputs[0],_nz(s,g,.07,2,.46,.58)),.8*retak),c,(.018,.018,.018))
    c=s.mixc(s.math('MULTIPLY',_nz(s,g,.55,5,.60,.72,rg=.65),noda),c,s.mixc(1,c,(.40,.39,.38),'MULTIPLY'))      # noda lembap & oli
    ro=s.math('ADD',.70,s.math('MULTIPLY',k,.15))
    if genang: p=_nz(s,g,.085,4,genang,genang+.014,(1,1.5,1),rg=.45); lb=_nz(s,g,.085,4,genang-.07,genang+.01,(1,1.5,1),rg=.45); c=s.mixc(s.math('MULTIPLY',lb,.62),c,s.mixc(1,c,(.34,.34,.36),'MULTIPLY')); ro=s.math('SUBTRACT',ro,s.math('MULTIPLY',p,.70)); ro=s.math('MAXIMUM',ro,.02)
    s.l(c,b.inputs['Base Color']); s.l(ro,b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.45; bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.008; h=v.outputs['Distance']; h=s.math('MULTIPLY',h,s.math('SUBTRACT',1,p)) if genang else h; s.l(h,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT.update(aspalj=aspal_('aspalj',(.118,.110,.101),(.175,.163,.147)),aspalh=aspal_('aspalh',(.060,.060,.063),(.088,.087,.086)),aspalp=aspal_('aspalp',(.085,.082,.079),(.118,.114,.108)))
def marka_():      # cat marka jalan yang sudah terkikis ban
    s=M('marka'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; v=s.n("ShaderNodeTexVoronoi"); v.inputs['Scale'].default_value=46; s.l(g,v.inputs['Vector']); bt=s.n("ShaderNodeSeparateColor"); s.l(v.outputs['Color'],bt.inputs[0]); f=s.math('MULTIPLY',_nz(s,g,.9,6,.40,.66,rg=.7),s.math('ADD',.35,s.math('MULTIPLY',bt.outputs[0],.9))); s.l(s.mixc(s.math('MINIMUM',f,.95),s.mixc(_nz(s,g,2,4,.3,.7),(.52,.50,.46),(.64,.62,.58)),(.14,.132,.12)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.7; return s.finish(b.outputs[0])
MT['marka']=marka_()
def tanah_():
    s=M('tanahk'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; c=s.mixc(1,a,s.mixc(_nz(s,g,.09,6,.25,.75,rg=.65),(.60,.62,.55),(1.35,1.28,1.25)),'MULTIPLY'); c=s.mixc(s.math('MULTIPLY',_nz(s,g,.045,5,.50,.62),.55),c,(.20,.145,.085)); c=s.mixc(1,c,s.mixc(_nz(s,g,3.,6,.25,.75,rg=.75),(.55,.58,.50),(1.4,1.35,1.3)),'MULTIPLY'); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.15; bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.12; s.l(_nz(s,g,2.2,6,.2,.8,rg=.75),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['tanahk']=tanah_()
def papan_(nm,c0,c1,lb,arah='X',lumut=.3):      # kayu berpapan: tiap papan beda warna, serat memanjang, celah gelap
    s=M(nm); b=s.n("ShaderNodeBsdfPrincipled"); uv=s.n("ShaderNodeUVMap").outputs[0]; sp=s.n("ShaderNodeSeparateXYZ"); s.l(uv,sp.inputs[0]); u=s.math('DIVIDE',sp.outputs[0 if arah=='X' else 1],lb); id_=s.math('FLOOR',u); fr=s.math('FRACT',u); w=s.n("ShaderNodeTexWhiteNoise",noise_dimensions='1D'); s.l(id_,w.inputs['W']); st=(18,1.1,1) if arah=='X' else (1.1,18,1)
    c=s.mixc(w.outputs[0],c0,c1); c=s.mixc(1,c,s.mixc(_nz(s,uv,1.6,6,.25,.75,st,rg=.7),(.55,.53,.50),(1.3,1.3,1.28)),'MULTIPLY'); cl=s.math('ADD',s.math('LESS_THAN',fr,.05),s.math('GREATER_THAN',fr,.95)); c=s.mixc(s.math('MULTIPLY',cl,.85),c,(.012,.010,.008)); c=s.mixc(s.math('MULTIPLY',_nz(s,uv,.6,5,.48,.72),lumut),c,(.075,.082,.045)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.72; b.inputs['Specular IOR Level'].default_value=.3
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.012; s.l(s.math('SUBTRACT',_nz(s,uv,1.6,6,.25,.75,st,rg=.7),s.math('MULTIPLY',cl,2)),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT.update(geladak=papan_('geladak',(.085,.062,.048),(.175,.135,.105),.16),lambungk=papan_('lambungk',(.115,.068,.036),(.20,.125,.068),.17,'Y',.45),catbiru=papan_('catbiru',(.035,.14,.27),(.05,.19,.33),.17,'Y',.4),catputih=papan_('catputih',(.50,.49,.44),(.64,.62,.56),.17,'Y',.45),terpal=halus_mat('terpal',(.035,.12,.22),(.05,.16,.28),1.2,.55,.5,6,.3),sengp2=MT['seng_r'])
def sungai_():      # Kandilo: cokelat bersih bening, bukan keruh kotor (permintaan pengguna), riak halus, bercak angin (kasar/licin) seperti air sungai lebar
    s=M('sungai'); b=s.n("ShaderNodeBsdfPrincipled"); T=waktu(s); g=s.n("ShaderNodeNewGeometry").outputs[0]; H=None
    for sc_,st,w_,v in ((.13,(1,2.1,1),.34,.5),(.42,(1,2.0,1),.36,.8),(1.25,(1,1.8,1),.23,1.1),(3.6,(1,1.5,1),.07,1.5)):
        cb=s.n("ShaderNodeCombineXYZ"); s.l(s.math('MULTIPLY',T,-.55*v),cb.inputs[0]); ad=s.n("ShaderNodeVectorMath",operation='ADD'); s.l(g,ad.inputs[0]); s.l(cb.outputs[0],ad.inputs[1]); mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=st; s.l(ad.outputs[0],mp.inputs[0]); n=s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=1.2; n.inputs['Distortion'].default_value=0; s.l(mp.outputs[0],n.inputs['Vector']); s.l(s.math('MULTIPLY',T,.30*v),n.inputs['W'])
        q=s.math('MULTIPLY',s.math('POWER',n.outputs[0],1.6),w_*1.7); H=q if H is None else s.math('ADD',H,q)      # puncak riak runcing
    an=_nz(s,g,.022,4,.36,.66,(1,2.6,1)); c=s.mixc(_nz(s,g,.012,5,.32,.68,(1,2.4,1)),(.102,.076,.042),(.150,.113,.065)); c=s.mixc(1,c,s.mixc(_nz(s,g,.05,6,.28,.72,(1,3.2,1),rg=.62,dis=.6),(.80,.82,.85),(1.16,1.14,1.09)),'MULTIPLY'); va=s.n('ShaderNodeVertexColor',layer_name='Col'); ce=s.n('ShaderNodeSeparateColor'); s.l(va.outputs[0],ce.inputs[0]); c=s.mixc(s.math('MULTIPLY',s.math('SUBTRACT',1,ce.outputs[0]),.75),c,(.190,.150,.092)); s.l(c,b.inputs['Base Color']); s.l(s.math('ADD',.018,s.math('MULTIPLY',an,.075)),b.inputs['Roughness']); b.inputs['IOR'].default_value=1.333; b.inputs['Specular IOR Level'].default_value=.5
    bp=s.n("ShaderNodeBump"); s.l(s.math('ADD',.05,s.math('MULTIPLY',an,.40)),bp.inputs['Strength']); bp.inputs['Distance'].default_value=.19; s.l(H,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT['sungai']=sungai_()
MT['kubah']=mat('kubah',(.80,.84,.86),.24,tex=T_+'kubah',coat=.35,spec=.5); MT['mahkota']=mat('mahkota',(.72,.80,.70),.3,tex=T_+'kubah',ts=(1,.28),coat=.3)
for n_ in ('kubah','mahkota'): kotori(n_,.38,.2,0,(.10,.12,.10),0,.10,1.3,.16)
def buih2_():      # buih sungai: busa halus diam di air (koordinat dunia), tepinya larut ke air. UV x = kepadatan 0..1
    s=M('buih2'); T=waktu(s); uv=s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeUVMap").outputs[0],uv.inputs[0]); P=uv.outputs[0]; g=s.n("ShaderNodeNewGeometry").outputs[0]
    def dr(sc_,det,rg,dis,w): n=s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=sc_; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rg; n.inputs['Distortion'].default_value=dis; s.l(g,n.inputs['Vector']); s.l(s.math('MULTIPLY',T,w),n.inputs['W']); return n.outputs[0]
    def lc(x,a,c): r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(x,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=c; return r.outputs[0]
    N=s.math('ADD',s.math('MULTIPLY',dr(1.3,4,.6,.5,.25),.45),s.math('MULTIPLY',dr(5.5,9,.74,.9,.5),.55)); bt=dr(38,3,.6,0,1.2)
    busa=s.math('MULTIPLY',lc(s.math('ADD',N,s.math('MULTIPLY',P,.36)),.60,.92),s.math('ADD',.45,s.math('MULTIPLY',lc(bt,.34,.62),.55))); aer=s.math('MULTIPLY',lc(s.math('ADD',N,s.math('MULTIPLY',P,.55)),.60,1.05),.42)      # air keruh bergelembung di bawah busa
    a=s.math('MULTIPLY',s.math('MAXIMUM',s.math('MULTIPLY',busa,.92),aer),s.math('MINIMUM',1,s.math('MULTIPLY',P,5))); f=s.n("ShaderNodeBsdfDiffuse"); s.l(s.mixc(lc(busa,.10,.60),(.34,.27,.18),(.74,.70,.63)),f.inputs[0]); tr=s.n("ShaderNodeBsdfTransparent"); m=s.n("ShaderNodeMixShader"); s.l(a,m.inputs[0]); s.l(tr.outputs[0],m.inputs[1]); s.l(f.outputs[0],m.inputs[2]); return s.finish(m.outputs[0],False)
MT['buih2']=buih2_(); MT['rumputt']=H_('rumputt',(.085,.17,.030),(.050,.115,.020),.8,.85,.6,60); MT['terpalb']=mat('terpalb',(.05,.16,.42),.55); MT['terpalo']=mat('terpalo',(.62,.20,.05),.6)
# ---------- tumbuhan khas: palem ekor tupai, alang-alang tepi sungai ----------
def foxtail(seed,H=5.2):
    g=np.random.default_rng(seed); b=Batch(); n=12; r=lambda u:.145+.05*math.sin(math.pi*min(1,u*1.15))-.035*u
    for i in range(n): cap(b,'btgpalem',(0,0,H*i/n),(0,0,H*(i+1)/n),r(i/n),r((i+1)/n),12)
    cap(b,'leaf',(0,0,H),(0,0,H+.75),.135,.075,10); b.d['leaf'][3][:]=[(.13,.26,.06,1)]*len(b.d['leaf'][3])
    for k in range(11):
        a=k*2.399+g.normal(0,.1); e=1.30-1.15*(k/10)+g.normal(0,.06); L=g.uniform(2.3,2.8); m=34; q=np.array([0,0,H+.72]); kol=np.array(((.045,.15,.022),(.06,.18,.028),(.085,.21,.035))[g.integers(3)]); tua=k>8; kol=np.array((.22,.15,.05)) if tua else kol; sd=np.array([-math.sin(a),math.cos(a),0])
        for j in range(1,m+1):
            v=j/m; t=e-1.35*v**1.4; d=np.array([math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)]); p=q; q=p+d*L/m; up=np.cross(sd,d)
            if j%3==0: cap(b,'leaf',tuple(q-d*L/m*3),tuple(q),.022*(1-v*.8),.02*(1-v*.8),4)
            if v>.16:
                ll=(.16+.42*math.sin(math.pi*min(1,v*.95+.04))**.7)
                for h in range(6):      # anak daun mengelilingi tulang daun: rumpun lebat seperti ekor
                    w=h*1.047+g.random()*.9; o=sd*math.cos(w)+up*math.sin(w)*.9+d*.55; o[2]-=.12; o/=np.linalg.norm(o); l_=ll*g.uniform(.75,1.15); z=q+o*l_-np.array([0,0,l_*.14]); mm=q+o*l_*.5; wd=np.cross(o,d); wd/=np.linalg.norm(wd)+1e-6; wd*=.022; b.add('leaf',[tuple(q),tuple(mm-wd),tuple(z),tuple(mm+wd)],[(0,1,2,3)],None,tuple(kol*g.uniform(.7,1.45)*(.7+.5*v)))
    return b.build(f'foxtail{seed}',False,('btgpalem',))
MT['btgpalem']=halus_mat('btgpalem',(.34,.33,.30),(.22,.215,.19),3,.8,.4,20); FOX=[foxtail(k,h) for k,h in ((1,4.6),(2,5.4),(3,3.9))]
def alang(seed,n=230,rd=1.1,h=1.25,kol=((.10,.20,.03),(.16,.26,.045),(.24,.27,.07))):
    g=np.random.default_rng(seed); b=Batch()
    for i in range(n):
        p=g.normal(0,rd*.5,2); a=g.random()*6.28; l=h*g.uniform(.5,1.2); e=g.uniform(.15,.75); q=np.array([*p,-.1]); w=np.array([-math.sin(a),math.cos(a),0])*.016; c=np.array(kol[g.integers(len(kol))])*g.uniform(.65,1.35); t1=q+np.array([math.cos(a)*e*.25,math.sin(a)*e*.25,.6])*l; t2=q+np.array([math.cos(a)*e*.8,math.sin(a)*e*.8,1-.35*e])*l; b.add('leaf',[tuple(q-w),tuple(q+w),tuple(t1+w*.9),tuple(t2),tuple(t1-w*.9)],[(0,1,2,3,4)],None,tuple(c))
    return b.build(f'alang{seed}',False)
ALANG=[alang(k) for k in range(4)]; RUMPUT=[alang(10+k,260,1.3,.34,((.06,.16,.02),(.09,.20,.028),(.15,.22,.045))) for k in range(3)]
