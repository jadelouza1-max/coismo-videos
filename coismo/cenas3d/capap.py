import sys;sys.argv=['x','0','t','0']
sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from past import *
q=D0();S=cena(1080,1920,20);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12
q(.3);[setattr(o,"location",(0,0,-30)) for o in bpy.data.objects if o.name.startswith("fl") and -1.0<o.location.x<2.6];mira(S.camera,(.1,-13,3.7),(-.25,0,3.3));foto("capap.jpg")
