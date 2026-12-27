# completa os quadros: poucos quadros 3D -> 30 por segundo, 1080x1920
cd /tmp/claude-0/s/471437526342/scratchpad/bp3d; J=$1
python3 - "$J" <<'P'
import json,sys,os,subprocess
for j in json.load(open('/home/user/town-story-engine/bounce/clips/pasteur/planos.json')):
    if sys.argv[1] and j['id'] not in sys.argv[1].split(','):continue
    d='qp/'+j['id'];n=len(os.listdir(d)) if os.path.isdir(d) else 0
    if n<j['n']:print('incompleto',j['id'],n,j['n']);continue
    f=(j['n']-1)/(j['b']-j['a']+.35);o='ip/'+j['id'];subprocess.run(['rm','-rf',o]);os.makedirs(o)
    subprocess.run(['ffmpeg','-v','error','-framerate',f'{f:.5f}','-i',d+'/%03d.jpg','-vf','tpad=stop_mode=clone:stop=3,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,scale=1080:1920:flags=lanczos,unsharp=5:5:.55','-q:v','3',o+'/%04d.jpg'],check=True);print('ok',j['id'],len(os.listdir(o)))
P
