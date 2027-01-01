"""Kabut pagi tembus pandang: kepadatan dijumlah sepanjang sinar kamera langsung di material (tanpa volume, jadi tanpa bintik & tepi benda tetap tajam).
pasang(SUN) membungkus semua material + langit. Nilai 'waktu' (detik) pada KBT menggeser kabut."""
import bpy, os
N=int(os.environ.get('KN','16')); RHO=float(os.environ.get('KR','.0042')); ATAS,BAWAH=212.,35.; PJ=2600.; ZK=float(os.environ.get('KZ','176'))
def bangun(SUN):
    t=bpy.data.node_groups.new('kabut','ShaderNodeTree'); I=t.interface.new_socket
    I('Ujung',in_out='INPUT',socket_type='NodeSocketVector'); I('Fac',in_out='OUTPUT',socket_type='NodeSocketFloat'); I('Color',in_out='OUTPUT',socket_type='NodeSocketColor')
    l=t.links.new; gi=t.nodes.new('NodeGroupInput'); go=t.nodes.new('NodeGroupOutput')
    def isi(x,k,v):
        if isinstance(v,bpy.types.NodeSocket): l(v,x.inputs[k])
        elif v is not None: x.inputs[k].default_value=v
    def m(op,a,b=None,c=None,cl=False):
        x=t.nodes.new('ShaderNodeMath'); x.operation=op; x.use_clamp=cl; [isi(x,i,v) for i,v in enumerate((a,b,c))]; return x.outputs[0]
    def v(op,a,b=None,sk=None):
        x=t.nodes.new('ShaderNodeVectorMath'); x.operation=op; isi(x,0,a); isi(x,1,b)
        if sk is not None: isi(x,3,sk)
        return x.outputs['Value' if op in('LENGTH','DOT_PRODUCT') else 'Vector']
    def halus(x_,a,b):
        r=t.nodes.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; isi(r,0,x_); isi(r,1,a); isi(r,2,b); return r.outputs[0]
    def camp(f,a,b):
        r=t.nodes.new('ShaderNodeMix'); r.data_type='RGBA'; isi(r,0,f)
        for k,q in ((6,a),(7,b)): isi(r,k,(*q,1) if isinstance(q,tuple) else q)
        return r.outputs[2]
    def derau(p,sk,det):
        n=t.nodes.new('ShaderNodeTexNoise'); l(p,n.inputs['Vector']); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; s=t.nodes.new('ShaderNodeSeparateColor'); l(n.outputs[1],s.inputs[0]); return s.outputs
    w=t.nodes.new('ShaderNodeValue'); w.name='waktu'; w.outputs[0].default_value=0.
    k=t.nodes.new('ShaderNodeVectorTransform'); k.vector_type='POINT'; k.convert_from='CAMERA'; k.convert_to='WORLD'; k.inputs[0].default_value=(0,0,0); C=k.outputs[0]
    D=v('SUBTRACT',gi.outputs[0],C); L=v('LENGTH',D); d=v('NORMALIZE',D); q=t.nodes.new('ShaderNodeSeparateXYZ'); l(d,q.inputs[0]); dz=q.outputs[2]; q=t.nodes.new('ShaderNodeSeparateXYZ'); l(C,q.inputs[0]); cz=q.outputs[2]
    dz=m('MULTIPLY',m('ADD',m('MULTIPLY',m('GREATER_THAN',dz,0.),2.),-1.),m('MAXIMUM',m('ABSOLUTE',dz),1e-5))
    a=m('DIVIDE',m('SUBTRACT',ATAS,cz),dz); b=m('DIVIDE',m('SUBTRACT',BAWAH,cz),dz); t0=m('MAXIMUM',m('MINIMUM',a,b),0.); t1=m('MINIMUM',m('MAXIMUM',a,b),L); sg=m('MAXIMUM',m('SUBTRACT',t1,t0),0.); S=m('MINIMUM',sg,PJ)
    T=1.; ac=None; g=v('SCALE',(1.5,.9,0.),None,w.outputs[0])
    for i in range(N):
        ti=m('ADD',t0,m('MULTIPLY',S,((i+.5)/N)**2)); P=v('ADD',C,v('SCALE',d,None,ti)); Q=v('ADD',P,g); s=t.nodes.new('ShaderNodeSeparateXYZ'); l(P,s.inputs[0]); z=s.outputs[2]
        n=derau(v('MULTIPLY',Q,(1.,1.3,.6)),1/620,1.5); h=m('ADD',m('MULTIPLY',m('SUBTRACT',n[0],.5),62.),ZK)      # tinggi permukaan bergelombang lebar
        r=derau(v('MULTIPLY',v('ADD',Q,v('SCALE',(1.,.35,0),None,m('MULTIPLY',n[2],160.))),(1.,2.1,4.2)),1/210,4)      # serat kabut memanjang, tertarik angin
        e=m('SUBTRACT',h,z); ro=m('MULTIPLY',halus(m('ADD',e,m('MULTIPLY',m('SUBTRACT',r[0],.5),44.)),-9.,46.),m('MULTIPLY',halus(r[0],.28,.74),m('ADD',m('MULTIPLY',halus(n[1],.36,.62),1.25),.22)))
        tau=m('MULTIPLY',m('MULTIPLY',ro,RHO),m('MULTIPLY',S,((i+1)**2-i**2)/N**2)); al=m('SUBTRACT',1.,m('EXPONENT',m('MULTIPLY',tau,-1.)))
        terang=m('EXPONENT',m('MULTIPLY',m('MAXIMUM',e,0.),-1/42.)); c=camp(terang,(.43,.53,.69),(.96,.89,.84)); bb=m('MULTIPLY',T,al); cc=v('SCALE',c,None,bb); ac=cc if ac is None else v('ADD',ac,cc); T=m('MULTIPLY',T,m('SUBTRACT',1.,al))
    sisa=m('SUBTRACT',1.,m('EXPONENT',m('MULTIPLY',m('MAXIMUM',m('SUBTRACT',sg,PJ),0.),-RHO*.35))); bb=m('MULTIPLY',T,sisa); ac=v('ADD',ac,v('SCALE',(.62,.67,.76),None,bb)); T=m('MULTIPLY',T,m('SUBTRACT',1.,sisa))
    F=m('SUBTRACT',1.,T); c=v('SCALE',ac,None,m('DIVIDE',1.,m('MAXIMUM',F,1e-4)))
    f=m('POWER',m('MAXIMUM',v('DOT_PRODUCT',d,tuple(SUN)),0.),5.); c=v('MULTIPLY',c,camp(f,(1.,1.,1.),(1.65,1.32,1.02)))      # kabut menyala ke arah matahari
    c=camp(m('SUBTRACT',1.,m('EXPONENT',m('MULTIPLY',t0,-1/9000.))),c,camp(m('POWER',m('ADD',m('MULTIPLY',v('DOT_PRODUCT',d,tuple(SUN)),.5),.5),2.2),(.44,.54,.72),(.95,.62,.38))); l(c,go.inputs['Color']); l(F,go.inputs['Fac']); return t
def pasang(SUN,world=None,lewati=()):
    K=bangun(SUN)
    def bungkus(nt,out,ujung):
        if not out.inputs[0].links: return
        src=out.inputs[0].links[0].from_socket; g=nt.nodes.new('ShaderNodeGroup'); g.node_tree=K; nt.links.new(ujung,g.inputs[0]); lp=nt.nodes.new('ShaderNodeLightPath'); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(g.outputs['Fac'],mu.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'],mu.inputs[1])
        e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(g.outputs['Color'],e.inputs[0]); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mu.outputs[0],x.inputs[0]); nt.links.new(src,x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],out.inputs[0])
    for m in bpy.data.materials:
        if not m.node_tree or m.name in lewati or not m.users: continue
        for o in [n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL']: bungkus(m.node_tree,o,m.node_tree.nodes.new('ShaderNodeNewGeometry').outputs[0])
    if world:
        nt=world.node_tree; o=next(n for n in nt.nodes if n.type=='OUTPUT_WORLD'); tc=nt.nodes.new('ShaderNodeTexCoord'); sk=nt.nodes.new('ShaderNodeVectorMath'); sk.operation='SCALE'; sk.inputs[3].default_value=2e5; nt.links.new(tc.outputs[0],sk.inputs[0]); bungkus(nt,o,sk.outputs[0])
    return K
