import sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d');sys.argv=['cerv.py']
from cerv import *
q=C0();S=cena(1080,1920,20);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=16;q(.9);foto('capac.jpg')
