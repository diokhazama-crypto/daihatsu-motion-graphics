import sys,time,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from ayla import *
S=''+os.environ['AYLA_WORK']+'/'; t=time.time()
K=GM.materials();K['lensc']=mat('lensc',(.5,.55,.6),.04,.6,coat=1)
b=mat('ayla_red',(.185,.0009,.0042),.26,.30,coat=1,coat_rough=.02);K['bodydk']=mat('ayla_reddk',(.14,.0008,.0035),.26,.30,coat=1,coat_rough=.02)
A=ayla(K,b);print('BUILD',round(time.time()-t,1),sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),flush=True)
s=bpy.context.scene;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ayla_env.py')).read());field(S,float(os.environ.get('ROT',0)))
cam=bpy.data.cameras.new('c');co=link(bpy.data.objects.new('c',cam));s.camera=co;cam.sensor_fit='HORIZONTAL'
V={'c5':((-.2,3.6,.75),(-.45,1.9,.45),60,(1000,800)),'h1':((2.35,4.35,1.35),(.12,.45,.62),40,(1200,900)),'h2':((2.9,-3.9,1.35),(.12,-.3,.66),40,(1200,900)),'c1':((1.75,3.2,1.2),(.45,1.75,.6),42,(1000,800)),'c2':((2.0,-3.1,1.35),(.35,-1.6,.85),40,(1000,800)),'c3':((2.4,.9,1.5),(.55,.75,1.0),40,(1000,800)),'c4':((3.0,-1.3,.6),(.75,-1.25,.45),52,(1000,800)),'f34':((2.55,4.9,1.55),(.05,.35,.66),38,(900,760)),'r34':((3.3,-4.1,1.5),(.1,-.25,.66),36,(900,760)),'side':((9,0,.95),(0,.11,.76),76,(1100,520)),'front':((0,7.5,.95),(0,0,.74),64,(800,700)),'rear':((0,-7,1.2),(0,0,.74),62,(800,700)),'hl':((1.5,3.1,1.1),(.55,1.8,.58),50,(900,760))}
r=s.render;r.engine='CYCLES';s.cycles.samples=int(os.environ.get('SPP',20));s.cycles.use_denoising=True;s.cycles.transparent_max_bounces=12;r.use_persistent_data=True;s.view_settings.view_transform='Khronos PBR Neutral'
s.view_settings.exposure=float(os.environ.get('EX',0))
if os.environ.get('SAVE'):bpy.ops.wm.save_as_mainfile(filepath=S+'ayla.blend')
k=float(os.environ.get('K',1))
for v in sys.argv[1:]:
    p,t_,l,rs=V[v];co.location=p;co.rotation_euler=(Vector(p)-Vector(t_)).to_track_quat('Z','Y').to_euler();cam.lens=l;r.resolution_x,r.resolution_y=int(rs[0]*k),int(rs[1]*k);r.filepath=S+f'ay_{v}.png';t=time.time();bpy.ops.render.render(write_still=True);print('R',v,round(time.time()-t,1),flush=True)
