"""Versão curta: só as falas essenciais, sem dissolver entre cenas que não são vizinhas"""
import json,subprocess,os,wave,numpy as np
D=json.load(open('d.json'));I=D['ini'];K=[0,1,2,4,5,6,7,8,10,12,13];S=[]
for i in K:
    a=round((I[i]-(.1 if i else 0))*30);b=round((I[i+1]-.1)*30) if i<13 else int(D['dur']*30);S.append((a,b))
w=wave.open('a.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);o=[]
P=[]
for n,(a,b) in enumerate(S):
    P.append(subprocess.Popen(['node','r.js'],env={**os.environ,'NOX':'1','I0':str(a),'I1':str(b),'OUT':f's{n}.mp4'}))
    if len(P)==4:[p.wait() for p in P];P=[]
    y=x[a*1600:b*1600].copy();q=960;y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q);o.append(y)
[p.wait() for p in P];o=np.concatenate(o);w=wave.open('as.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(o.astype(np.int16).tobytes());w.close()
open('ls.txt','w').write('\n'.join(f'file s{n}.mp4' for n in range(len(S))))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i ls.txt -i as.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -ar 48000 -movflags +faststart curta.mp4',shell=True,check=True);print('curta',len(o)/48000)
