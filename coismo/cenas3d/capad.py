import sys;sys.argv=['x','0','t','0']
sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from darw import *
import bpy
q=E0();S=cena(1080,1920,20);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12
q(.785);v=[o for o in bpy.data.objects if o.name.startswith('v') and o.type=='EMPTY'][0];v.location=(.05,-1.55,.42);v.scale=(1,)*3
mira(S.camera,(.35,-8.0,3.5),(.05,.2,1.55));foto('capad.jpg')
