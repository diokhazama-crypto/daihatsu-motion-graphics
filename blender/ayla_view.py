import sys,os;t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ayla_scene.py')).read();import bpy,time,math
from mathutils import Vector
S=''+os.environ['AYLA_WORK']+'/';bpy.ops.wm.open_mainfile(filepath=S+'ayla.blend');s=bpy.context.scene;co=s.camera;cam=co.data;r=s.render
exec(t[t.index("V={"):t.index("r=s.render")]);s.cycles.samples=int(os.environ.get('SPP',12));s.view_settings.exposure=float(os.environ.get('EX',0))
if 'ROT' in os.environ:
    for nt in [s.world.node_tree,bpy.data.materials['tanah'].node_tree]:
        for n in nt.nodes:
            if n.type=='MAPPING':n.inputs['Rotation'].default_value[2]=math.radians(float(os.environ['ROT']))
exec(t[t.index("k=float("):])
