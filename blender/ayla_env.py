# lapangan terbuka: HDRI + tanah yang diproyeksikan dari HDRI yang sama (terang & bayangan nyata)
def field(S,rot,H=1.75,gain=1.,R=70):
    im=bpy.data.images.load(S+'assets/h/field.hdr');w0,h0=im.size;a=np.array(im.pixels[:],'f').reshape(h0,w0,-1)[::-1,:,:3][::4,::4];h,w=a.shape[:2];th=(np.arange(h)+.5)/h*math.pi;up=th<math.pi/2
    E=(a[up]*(np.cos(th[up])*np.sin(th[up]))[:,None,None]).sum((0,1))*(math.pi/h)*(2*math.pi/w);print('E',E)
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
    def env(nt,vec):
        m=nt.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,math.radians(rot));nt.links.new(vec,m.inputs[0]);e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=im;nt.links.new(m.outputs[0],e.inputs[0]);return e.outputs[0]
    nt=w.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(env(nt,tc.outputs['Generated']),nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=gain
    m=bpy.data.materials.new('tanah');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();g=nt.nodes.new('ShaderNodeNewGeometry');v=nt.nodes.new('ShaderNodeVectorMath');v.inputs[1].default_value=(0,0,-H);nt.links.new(g.outputs['Position'],v.inputs[0])
    c=env(nt,v.outputs[0]);k=nt.nodes.new('ShaderNodeVectorMath');k.operation='MULTIPLY';k.inputs[1].default_value=[float(math.pi/e) for e in E];nt.links.new(c,k.inputs[0])
    d=nt.nodes.new('ShaderNodeBsdfDiffuse');nt.links.new(k.outputs[0],d.inputs[0]);o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(d.outputs[0],o.inputs[0])
    n=96;mesh('tanah',[(R*math.cos(2*math.pi*i/n),R*math.sin(2*math.pi*i/n),0) for i in range(n)],[tuple(range(n))],m)
