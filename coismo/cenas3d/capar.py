import sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d');sys.argv=['rato.py']
from rato import *
q=R0();S=cena(1080,1920,20);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;q(.93);foto('capar.jpg')
