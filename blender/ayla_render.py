# render akhir: python fin.py <view> <rot> <k> <spp> <out>
import sys,os;v,rot,K_,spp,out=sys.argv[1:6];os.environ.update(SPP=spp,K=K_,ROT=rot,EX='.5');sys.argv=['x'];exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ayla_view.py')).read())
def area(loc,to,sx,sy,en,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y,l.energy,l.color=sx,sy,en,col;o=bpy.data.objects.new('a',l);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(loc)-Vector(to)).to_track_quat('Z','Y').to_euler();o.visible_camera=False;return o
p,t_,l,rs=V[v];fx,fy=p[0],p[1]
area((p[0]*1.3,p[1]*1.25,2.6),(0,0,.5),4,1.6,45,(1,.97,.93))      # cahaya isi lembut dari sisi kamera
o=area((0,0,5.5),(0,0,0),2.2,7,70,(.93,.97,1));                                # kilap panjang di atap & kap
for n in bpy.data.materials['tanah'].node_tree.nodes: pass
cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(p)-Vector((t_[0]+.4,t_[1]+(1 if p[1]>0 else -1)*1.0,.6))).length;cam.dof.aperture_fstop=5.6
co.location=p;co.rotation_euler=(Vector(p)-Vector(t_)).to_track_quat('Z','Y').to_euler();cam.lens=l;r.resolution_x,r.resolution_y=int(rs[0]*k),int(rs[1]*k);r.filepath=S+out;t=time.time();bpy.ops.render.render(write_still=True);print('R',v,round(time.time()-t,1))
