import sys;K=int(sys.argv[1]);sys.argv=['x','9','f','0']
sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from past import *
import json
j=[j for j in json.load(open('/home/user/town-story-engine/bounce/clips/pasteur/planos.json')) if str(j['id'])=='9'][0];T=j['b']-j['a']+.35
q=D9();S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4
F=[k for k in range(int(T*30)) if .165<k/30/T<.41 or .595<k/30/T<.75]
for k in F[K::2]:q(k/30/T);foto(f'fino9/{k+1:04d}.jpg')
print('feito',len(F))
