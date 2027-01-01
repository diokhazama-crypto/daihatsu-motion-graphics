# gerak orang (rangka 16 tulang) & mobil masuk dari jalan ke halaman showroom
PENUH=os.environ.get('JALUR')=='penuh'; SAMBUT=(4.0,15.0) if PENUH else (2.0,9.5); ORANGG=[]; UT_=('root','spine03','neck01','head')+tuple(f'{a}.{b}' for b in 'LR' for a in ('upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot'))
IND={'spine03':'root','neck01':'spine03','head':'neck01',**{f'upperarm01.{b}':'spine03' for b in 'LR'},**{f'lowerarm01.{b}':f'upperarm01.{b}' for b in 'LR'},**{f'wrist.{b}':f'lowerarm01.{b}' for b in 'LR'},**{f'upperleg01.{b}':'root' for b in 'LR'},**{f'lowerleg01.{b}':f'upperleg01.{b}' for b in 'LR'},**{f'foot.{b}':f'lowerleg01.{b}' for b in 'LR'}}
MIM={k:v for f_ in ('mimik','mimik2') if os.path.exists(D0+f'/penajam/{f_}.npz') for k,v in np.load(D0+f'/penajam/{f_}.npz').items()} or None
def hidup(n,x,y,z,a,jenis='diam',jalur=None):     # jalur: [(t,x,y)] untuk yang berjalan
    if os.environ.get('ORANG')=='0': return
    sd=json.loads(ORG[n]['sendi']); ar=bpy.data.armatures.new('r_'+n); rg=bpy.data.objects.new('r_'+n,ar); COL.objects.link(rg); bpy.context.view_layer.objects.active=rg; bpy.ops.object.mode_set(mode='EDIT')
    for b in UT_: e=ar.edit_bones.new(b); e.head=sd[b]; e.tail=(sd[b][0],sd[b][1],sd[b][2]+.08)
    for b,p in IND.items(): ar.edit_bones[b].parent=ar.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); rg.location=(x,y,z); rg.rotation_euler=(0,0,a); rg.hide_render=False
    o=bpy.data.objects.new('g_'+n,ORG[n].data); COL.objects.link(o); o.parent=rg; m=o.modifiers.new('r','ARMATURE'); m.object=rg; rg['mesh']=o.name
    if MIM is not None and f'{n}.kedip.i' in MIM and not o.data.shape_keys:
        me=o.data; B_0=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',B_0); o.shape_key_add(name='Basis')
        for k in ('kedip','lirik','mulut'): c_=B_0.reshape(-1,3).copy(); c_[MIM[f'{n}.{k}.i']]+=MIM[f'{n}.{k}.d']; q_=o.shape_key_add(name=k); q_.data.foreach_set('co',c_.ravel()); q_.value=0
    for pb in rg.pose.bones: pb.rotation_mode='QUATERNION'
    if jenis in('layani','ngopi','makan'): rg.location[2]=z+(.60 if jenis=='layani' else .56)-sd['upperleg01.L'][2]      # duduk: pinggul setinggi dudukan kursi
    ORANGG.append((rg,jenis,sum(map(ord,n))*.37,(x,y,z,a),jalur)); return rg
def _rot(rg,b,x=0,y=0,z=0):      # putaran menurut sumbu badan: x+ condong/ayun, z+ menoleh ke kiri
    pb=rg.pose.bones[b]; M=pb.bone.matrix_local.to_quaternion(); q=Matrix.Rotation(z,3,'Z')@Matrix.Rotation(y,3,'Y')@Matrix.Rotation(x,3,'X'); pb.rotation_quaternion=M.inverted()@q.to_quaternion()@M
def _capai(rg,sd,b,tuju):        # lengan menjangkau titik dunia (dua ruas), siku turun ke luar
    A=Vector(sd['upperarm01.'+b]); E=Vector(sd['lowerarm01.'+b]); W=Vector(sd['wrist.'+b]); P=Matrix.Rotation(-rg.rotation_euler[2],3,'Z')@(Vector(tuju)-rg.location); l1,l2=(E-A).length,(W-E).length; d=P-A; L=min(max(d.length,abs(l1-l2)+.01),(l1+l2)*.995); u=d.normalized(); a=(l1*l1-l2*l2+L*L)/(2*L); h=max(0,l1*l1-a*a)**.5
    k=Vector((.45 if b=='L' else -.45,.25,-1)); k=(k-u*k.dot(u)).normalized(); e=u*a+k*h; g=u*L-e; q1=(E-A).rotation_difference(e); q2=(W-E).rotation_difference(q1.inverted()@g)
    for nm,q in (('upperarm01.',q1),('lowerarm01.',q2)): pb=rg.pose.bones[nm+b]; M=pb.bone.matrix_local.to_quaternion(); pb.rotation_quaternion=M.inverted()@q@M
    return (Vector(tuju)-(rg.location+Matrix.Rotation(rg.rotation_euler[2],3,'Z')@(A+u*L))).length
KUNCI=Vector((13.0,7.60,0))      # titik serah kunci; tinggi diisi serah.py
def orang_bergerak(t):
    s=math.sin
    for rg,j,f,(x,y,z,a),jl in ORANGG:
        if 'tampil' in rg:
            w_=rg['tampil']; o_=bpy.data.objects[rg['mesh']]; h_=not(w_[0]<=t<=w_[1])
            if o_.hide_render!=h_ or o_.hide_viewport!=h_: o_.hide_render=h_; o_.hide_viewport=h_      # di luar rentangnya tidak dihitung sama sekali (hemat memori)
            if h_: continue      # orang yang hanya muncul pada rentang detik tertentu
        kb=bpy.data.objects[rg['mesh']].data.shape_keys
        if kb:                       # berkedip, melirik, mulut bicara
            kb=kb.key_blocks; pr=3.0+(f*7.3)%1.9; q=(t+f*2.9)%pr; kb['kedip'].value=max(0,1-abs(q-.10)/.10) if q<.20 else 0; kb['lirik'].slider_min=-1; kb['lirik'].value=max(-1,min(1,1.6*s(t*.7+f*3.1)))*.8
            kb['mulut'].value=max(0,s(t*11+f)*.5+s(t*7.3+f*2)*.5)*(.35+.65*(s(t*1.3+f)>-.35))*.8 if j in('bicara','sambut','serah','layani','ngopi','meracik') and s(t*.45+f)>-.6 else 0
        n1=s(t*.9+f)*.6+s(t*.53+f*2.1)*.4; n2=s(t*.71+f*1.7)*.5+s(t*1.23+f)*.5; na=s(t*1.65+f)     # menoleh, mengangguk, napas
        jalan=0
        if jl:
            i=max([k for k,q in enumerate(jl) if q[0]<=t] or [0]); p,q=jl[i],jl[min(i+1,len(jl)-1)]; u=(t-p[0])/max(q[0]-p[0],1e-6); u=min(max(u,0),1); dx,dy=q[1]-p[1],q[2]-p[2]; L=math.hypot(dx,dy)
            if L>.05: e=min(1,u*(q[0]-p[0])/.5,(1-u)*(q[0]-p[0])/.5); jalan=max(0,e); ah=math.atan2(dy,dx)+math.pi/2
            else: ah=a
            ak=rg.get('ah',ah); d=(ah-ak+math.pi)%(2*math.pi)-math.pi
            if L<=.05: ls=math.atan2(p[2]-jl[i-1][2],p[1]-jl[i-1][1])+math.pi/2 if i else a; w=min(1,(t-p[0])/.7); d=(a-ls+math.pi)%(2*math.pi)-math.pi; ah=ls+d*(w*w*(3-2*w))
            rg.location=(p[1]+dx*u,p[2]+dy*u,z+.018*abs(s(math.pi*2*t/1.06))*jalan); rg.rotation_euler[2]=ah
        _rot(rg,'spine03',.012*na,.018*n1,.05*n1); _rot(rg,'neck01',.05*n2,0,.12*n1); _rot(rg,'head',.05*n2,.03*n1,.20*n1)
        if j=='bicara':          # tangan ikut menjelaskan
            g=max(0,s(t*.8+f))**.6; _rot(rg,'upperarm01.R',-.10*g+.04*na,0,.10*g*s(t*2.1+f)); _rot(rg,'lowerarm01.R',-.28*g*(.6+.4*s(t*2.7+f)),0,.22*g*s(t*2.3+f)); _rot(rg,'wrist.R',.25*g*s(t*3.1+f),0,0); _rot(rg,'lowerarm01.L',-.10*max(0,s(t*1.1+f)),0,0)
        elif j in('serah','terima','tepuk'):
            sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); _rot(rg,'spine03'); K_=KUNCI+Vector((0,0,.012*s(t*1.9)))
            if j=='tepuk':
                c_=Vector((x,y,z+1.12))+Matrix.Rotation(a,3,'Z')@Vector((0,-.34,.02*s(t*1.3+f))); g=.055+.075*abs(s(t*9.5+f)); sp=Matrix.Rotation(a,3,'Z')@Vector((g,0,0)); [_capai(rg,sd,b_,c_+sp*k_) for b_,k_ in (('L',1),('R',-1))]
            else: k_=-1 if j=='serah' else 1; [_capai(rg,sd,b_,K_+Vector((k_*q_,.0,-.05))) for b_,q_ in ((('R',.17),('L',.27)) if j=='serah' else (('L',.17),('R',.27)))]
        elif j=='layani':        # customer service duduk mengetik, sesekali mengangkat wajah menyapa tamu
            sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); v=min(1,max(0,.8+1.4*s(t*.55+.6))); _rot(rg,'spine03',.07+.012*na,0,.04*n1); _rot(rg,'neck01',.10*(1-v),0,.10*v+.05*n1); _rot(rg,'head',.16*(1-v)-.02*v+.03*n2,.03*n1,.26*v-.10*(1-v)+.05*n1)
            for b_,k_ in (('L',1),('R',-1)):
                _rot(rg,'upperleg01.'+b_,-1.52,0,.06*k_); _rot(rg,'lowerleg01.'+b_,1.50); _capai(rg,sd,b_,(x+k_*.085+.012*s(t*2.3+k_),y-.555+.008*s(t*3.1+k_),z+.835+.010*abs(s(t*8.5+k_*1.3))))
        elif j in('ngopi','makan'):        # duduk; menyeruput kopi / menyuap mie, sambil mengobrol
            sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); q=((t*(.115 if j=='ngopi' else .30)+f*.37)%1); v=min(1,max(0,min((q-.30)/.13,(.72-q)/.13))); v=v*v*(3-2*v); R_=Matrix.Rotation(a,3,'Z'); o_=Vector((x,y,z)); hz=rg.location[2]+sd['head'][2]
            _rot(rg,'spine03',.10-.04*v+.012*na,0,.04*n1); _rot(rg,'neck01',.04*n2,0,.07*n1); _rot(rg,'head',.05-.10*v*(j=='ngopi')+.10*(j=='makan')+.03*n2,.03*n1,.14*n1*(1-v))
            for b_,k_ in (('L',1),('R',-1)): _rot(rg,'upperleg01.'+b_,-1.50,0,.07*k_); _rot(rg,'lowerleg01.'+b_,1.42)
            mj=rg.get('mj',.80); bw=o_+R_@Vector((-.17,-.44,mj)); mu=Vector((o_.x,o_.y,hz))+R_@Vector((-.085,-.24,-.12)); _capai(rg,sd,'L',o_+R_@Vector((.19,-.42,mj+.01*n2))); _capai(rg,sd,'R',bw.lerp(mu,v))
            if 'cup' in rg: c_=bpy.data.objects[rg['cup']]; c_.location=(bw.lerp(mu,v))+R_@Vector((.055,-.075,-.035)).lerp(Vector((.075,-.015,.075)),v); c_.rotation_euler=(-.42*v,0,a)
        elif j in('meracik','masak'):      # penjual bekerja di meja saji
            sd=json.loads(ORG[rg.name.split('.')[0][2:]]['sendi']); R_=Matrix.Rotation(a,3,'Z'); o_=Vector((x,y,z)); w=t*(2.4 if j=='masak' else 1.6)+f; v=max(0,s(t*.42+f)); _rot(rg,'spine03',.10-.05*v+.012*na,0,.05*n1); _rot(rg,'head',.20*(1-v)+.03*n2,.03*n1,.16*n1+.12*v)
            _capai(rg,sd,'R',o_+R_@Vector((-.13+.05*s(w),-.40+.05*math.cos(w),1.12+.02*s(w*2)))); _capai(rg,sd,'L',o_+R_@Vector((.17+.02*n1,-.38,1.09+.015*na)))
        elif j=='dengar': _rot(rg,'head',.10*max(0,s(t*2.4+f))*(s(t*.6+f)>0)+.03*n2,.04*n1,.10*n1); _rot(rg,'upperarm01.L',.03*na,0,0)
        elif j=='sambut': g=min(1,max(0,(t-SAMBUT[0])/.6))*min(1,max(0,(SAMBUT[1]-t)/.6)); _rot(rg,'upperarm01.L',-.55*g,0,.1*g); _rot(rg,'lowerarm01.L',-.9*g+.25*g*s(t*4.2),0,.25*g*s(t*4.2)); _rot(rg,'spine03',.05*g+.012*na,0,.05*n1)
        elif j=='kerja': k=s(t*3.3+f)*(s(t*.7+f)>-.45); _rot(rg,'upperarm01.R',.07*k,0,.05*k); _rot(rg,'lowerarm01.R',-.13*k,.12*k,.10*k); _rot(rg,'wrist.R',.30*k,0,0); _rot(rg,'upperarm01.L',.03*n1,0,0); _rot(rg,'spine03',.025*k,.02*n1,.04*n1); _rot(rg,'head',.06*n2,.03*n1,.10*n1)
        if jalan:
            for b_,ph in (('L',0),('R',math.pi)):
                w=2*math.pi*t/1.06+ph; _rot(rg,'upperleg01.'+b_,-.42*s(w)*jalan,0,0); _rot(rg,'lowerleg01.'+b_,(.10+.80*max(0,s(w+1.15))**1.4)*jalan,0,0); _rot(rg,'foot.'+b_,(-.25*s(w-.4))*jalan,0,0); _rot(rg,'upperarm01.'+b_,.34*s(w)*jalan,0,0); _rot(rg,'lowerarm01.'+b_,-.22*jalan-.12*max(0,-s(w))*jalan,0,0)
            _rot(rg,'root',.03*jalan,0,.06*s(2*math.pi*t/1.06)*jalan)
        elif jl: [_rot(rg,f'{q}.{b_}') for b_ in 'LR' for q in ('upperleg01','lowerleg01','foot')]; _rot(rg,'root')
# mobil masuk: melaju di lajur dekat dealer, melambat, belok kiri, naik landaian, berhenti di depan showroom
class Masuk:
    def __init__(s,n,c,t0,xp=8.4,yp=9.5,yl=1.35,x0=-34,R=4.2):
        s.o=put_car(x0,yl,0,.02,n,c); s.o.rotation_mode='XYZ'; s.ws,s.c=next((w,c_) for q,w,c_ in CARLIST if q is s.o); s.a0=[w.rotation_euler[2] for w in s.ws]; s.t0,s.xp,s.yp,s.yl,s.x0,s.R=t0,xp,yp,yl,x0,R
        s.L1=(xp-R)-x0; s.L2=R*math.pi/2; s.L=s.L1+s.L2+(yp-(yl+R)); d=0; s.T=[0.]; dt=1/60; v=8.5
        while d<s.L-.004:
            sisa=s.L-d; lm=8.5 if d<s.L1-11 else max(3.0,(3.0**2+2*2.9*max(0,s.L1-d))**.5); v=min(8.5,lm,max(.12,(2*1.5*sisa)**.5)); d+=v*dt; s.T.append(d)
    def di(s,t):
        k=(t-s.t0)*60; d=s.T[0]+8.5*(t-s.t0) if k<0 else s.T[min(int(k),len(s.T)-1)]+(0 if int(k)>=len(s.T)-1 else (k-int(k))*(s.T[int(k)+1]-s.T[int(k)])); st=0
        if d<s.L1: p=(s.x0+d,s.yl,0.)
        elif d<s.L1+s.L2: a=(d-s.L1)/s.R; p=(s.xp-s.R+s.R*math.sin(a),s.yl+s.R-s.R*math.cos(a),a)
        else: p=(s.xp,s.yl+s.R+d-s.L1-s.L2,math.pi/2)
        st=.52*min(1,max(0,(d-s.L1+1.2)/1.6))*min(1,max(0,(s.L1+s.L2+.9-d)/1.6)); h=lambda y:.02 if y<3.6 else .045+(H0-.045)*min(1,max(0,(y-3.85)/(YP-3.85)))
        f,b=(p[1]+1.2*math.sin(p[2])),(p[1]-1.2*math.sin(p[2])); s.o.location=(p[0],p[1],(h(f)+h(b))/2); s.o.rotation_euler=(0,-math.atan2(h(f)-h(b),2.4),p[2])
        for w,a0,q in zip(s.ws,s.a0,s.c['pos']): w.rotation_euler[1]=d/s.c['r']; w.rotation_euler[2]=a0+(st if q[0]>0 else 0)
