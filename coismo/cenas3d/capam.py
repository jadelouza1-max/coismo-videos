import sys;sys.argv=['x','0','t','0']
sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from carne import *
q=B0();S=cena(1080,1920,20);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12
q(.95);mira(S.camera,(.2,-5.3,3.0),(0,0,.98));foto('capam.jpg')
