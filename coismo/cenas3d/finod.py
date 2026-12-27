import sys;ID=sys.argv[1];K=int(sys.argv[2]);M=int(sys.argv[3]);TS=sys.argv[4:];sys.argv=['x',ID,'f','0']
sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from darw import *
import json
j=[j for j in json.load(open('/home/user/town-story-engine/bounce/clips/darwin/planos.json')) if str(j['id'])==ID][0];T=j['b']-j['a']+.35
q=globals()['E'+ID]();S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=2
ok=lambda u:ID in('1','3','4') or (ID=='6' and .24<u<.60) or (ID=='7' and (.16<u<.35 or .39<u<.58 or .71<u<.90))
N=len(os.listdir('/tmp/claude-0/s/471437526342/scratchpad/bp3d/id/'+ID));F=[k for k in range(N) if ok(k/30/T)]
if TS:F=[int(float(TS[0])*T*30)]
os.makedirs(PY+'f2_'+ID,exist_ok=True)
for k in F[K::M]:
    if not os.path.exists(PY+f'f2_{ID}/{k+1:04d}.jpg'):q(min(1,k/30/T));foto(f'f2_{ID}/{k+1:04d}.jpg')
print('feito',len(F))
