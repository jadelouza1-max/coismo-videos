# uso: confere_falas.py pasta titulo descricao '{"puck":"Gui"}'  -> confere, mede e escreve index.html
import json,difflib,re,sys,html,os,numpy as np,wave
from faster_whisper import WhisperModel
P,T,DS,N=sys.argv[1:5];N=json.loads(N);os.chdir(P)
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
nz=lambda s:re.sub(r'[^\w ]','',s.lower().replace('-',' ')).split()
def tom(a):
    r=[];w=1024
    for k in range(0,len(a)-w,480):
        x=a[k:k+w]-a[k:k+w].mean()
        if np.sqrt((x*x).mean())<.03: continue
        c=np.fft.irfft(abs(np.fft.rfft(x,4096))**2)[:w];c=c/c[0]*w/(w-np.arange(w))
        lo,hi=16000//450,16000//70;i=lo+int(np.argmax(c[lo:hi]))
        if c[i]>.6: r.append(16000/i)
    return r
L='';G={}
for b in json.load(open('plan.json'))['beats']:
    f=f"falas/{b['n']:02}.wav";w=wave.open(f);a=np.frombuffer(w.readframes(-1),np.int16)/32768;d=len(a)/48000
    x=np.interp(np.arange(0,len(a),3),np.arange(len(a)),a).astype(np.float32)
    t=' '.join(s.text.strip() for s in m.transcribe(np.pad(x,(4800,4800)),language='pt',beam_size=5)[0])
    g=tom(x);G.setdefault(b['quem'],[[],0,0]);z=G[b['quem']];z[0]+=g;z[1]+=len(b['text'].split());z[2]+=d
    r=difflib.SequenceMatcher(None,nz(b['text']),nz(t)).ratio()
    print(f"{b['n']:02} {r:.2f} {d:.2f}s borda {abs(a[:480]).max():.3f}/{abs(a[-480:]).max():.3f}"+('' if r==1 else f' | {t}'))
    L+=f'<li><p><b>{b["n"]:02}</b> {N[b["quem"]]}</p><p>{html.escape(b["text"])}</p><audio controls preload="none" src="{f}"></audio></li>\n'
for q,z in G.items(): print(q,'tom mediano',round(np.median(z[0])),'Hz',round(z[1]/z[2]*60),'ppm',round(z[2],1),'s')
s=open('../_voz_viu/index.html').read();c=s[s.index('<meta name="viewport"'):s.index('<h1>')]
open('index.html','w').write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{T}</title>\n<meta name="claude:search" content="{DS}">\n{c}<h1>{T}</h1><p>{DS}</p><ol>\n{L}</ol></main></body></html>')
