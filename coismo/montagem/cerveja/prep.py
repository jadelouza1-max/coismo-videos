"""Junta a voz (com a fala 0 regravada), pausas, efeitos e legendas -> a.wav e d.json"""
import json,wave,subprocess,numpy as np
SR=48000;R='/home/user/town-story-engine/assets/sfx/'
def ler(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
B=json.load(open('plan.json'))['beats'];T=json.load(open('timings.json'))['times'];vo=ler('audio/vo.wav')
txt=[b['text'] for b in B]
P={0:.45,1:.45,2:.45,3:.45,4:.5,5:.45,6:1.0,7:.85,8:.6,9:.5,10:.55,11:.5,12:.6,13:3.2}
hot=set('cerveja banheiro três bexiga cérebro ervilha hormônio adh segura rins cento oitenta litros sangue xixi álcool cala fecham direto cem mililitros selo nenhum pico duas água ressaca não-cura quem fila'.split())
fim=[];wt=[];ini=[];out=[];t=0.;k=0;caps=[]
for i,x in enumerate(txt):
    n0=len(B[i]['text'].split());ws=x.split()
    if 1:
        s=max(0,T[k][0]-.05);e=T[k+n0-1][1]+.07;
        if i+1<len(B):e=min(e,T[k+n0][0]-.03)
        a=vo[int(s*SR):int(e*SR)].copy();rel=[T[k+j][0]-s for j in range(n0)]
        q=int(.012*SR);a[:q]*=np.linspace(0,1,q);a[-q:]*=np.linspace(1,0,q)
    k+=n0;w=[t+r for r in rel];wt.append(w);ini.append(t)
    G=[];c=[]
    for j,q in enumerate(ws):
        c.append(j)
        if len(c)==3 or q[-1] in '.!?:,':G.append(c);c=[]
    if c:G.append(c)
    m=[]
    for q in G:
        if m and len(q)==1 and len(m[-1])<3 and ws[m[-1][-1]][-1] not in '.!?:':m[-1]+=q
        else:m.append(q)
    for q in m:caps.append(dict(t=w[q[0]],w=[[ws[j].upper(),w[j],ws[j].lower().strip('.,!?:') in hot] for j in q]))
    t+=len(a)/SR;fim.append(t);out+=[a,np.zeros(int(P[i]*SR))];t+=P[i];caps.append(dict(t=fim[-1]+.15,w=[]))
    t=sum(map(len,out))/SR
x=np.concatenate(out);n=len(x);D=n/SR
def troca(a,b):
    for c in caps:
        q=[y[0] for y in c['w']]
        if q==a:c['w']=[[y,c['w'][0][1],h] for y,h in b]
troca(['UNS','CENTO','E'],[('UNS',False),('180',True)]);troca(['OITENTA','LITROS','POR'],[('LITROS',True),('POR',False)])
amp=[float(min(1,6*np.sqrt(np.mean(x[f*1600:f*1600+1600]**2)))) for f in range(int(D*30))]
S=np.zeros(n);U=lambda d:np.arange(int(d*SR))/SR
def poe(t,a):
    i=int(max(0,t)*SR);a=a[:max(0,n-i)];S[i:i+len(a)]+=a
def s(nome,t,v):a=ler(R+nome+'.wav');poe(t,a/max(1e-6,np.abs(a).max())*v)
def vento(t,d,v):
    m=int(d*SR);r=np.random.default_rng(3).normal(size=m);r=np.convolve(r,np.ones(110)/110,'same');u=np.arange(m)/SR;r*=.45+.55*np.sin(2*np.pi*u/4.6)**2;q=SR//2;r[:q]*=np.linspace(0,1,q);r[-q:]*=np.linspace(1,0,q);poe(t,r/np.abs(r).max()*v)
def grave(t,d,f,v):
    u=U(d);a=(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.5*u+.3)+.3*np.sin(2*np.pi*f*2.01*u))*(.75+.25*np.sin(2*np.pi*.35*u));q=int(min(.8,d/3)*SR);a[:q]*=np.linspace(0,1,q);a[-q:]*=np.linspace(1,0,q);poe(t,a*v)
def coracao(t,v):
    for dt,k in((0,1),(.2,.7)):
        u=U(.2);poe(t+dt,np.sin(2*np.pi*(75*u-60*u*u))*np.exp(-17*u)*v*k)
def sino(t,f,v=.07,d=1.4):
    u=U(d);a=(np.sin(2*np.pi*f*u)+.3*np.sin(4*np.pi*f*u)*np.exp(-6*u))*np.exp(-4*u)*v;a[:96]*=np.linspace(0,1,96);poe(t,a)
def agua(t,d,v,sobe=0):   # água correndo: ruído filtrado com bolhas
    m=int(d*SR);r=np.random.default_rng(7).normal(size=m);r=np.convolve(r,np.ones(14)/14,'same')-np.convolve(r,np.ones(90)/90,'same');u=np.arange(m)/SR;r*=.7+.3*np.sin(2*np.pi*3.1*u+np.sin(9*u));r/=np.abs(r).max();q=int(min(.4,d/3)*SR);r[:q]*=np.linspace(0,1,q);r[-q:]*=np.linspace(1,0,q);poe(t,r*v*(np.linspace(.3,1,m) if sobe else 1))
def gota(t,f=620,v=.1):
    u=U(.16);poe(t,np.sin(2*np.pi*(f*u+f*2.2*u*u))*np.exp(-26*u)*v)
for i,f in enumerate((55,49,58,52,55,49,41,38,46,52,44,49,55,58)):grave(ini[i]-.1,(ini[i+1] if i<13 else D)-ini[i]+.2,f,.05)
for i in range(1,14):s('whoosh_%d'%(i%3),ini[i]-.15,.08)
for j in range(3):s('ui_pop_2',wt[0][8]+.05+j*.32,.13)
for j in range(9):gota(wt[2][9]+j*.19,700+60*(j%3),.06)
for j in range(3):coracao(ini[3]+.1+j*.9,.16)
agua(ini[4],fim[4]-ini[4]+.4,.075);agua(ini[5],fim[5]-ini[5],.05)
s('ui_error_2',wt[6][5],.13);grave(wt[6][5],1.5,31,.12)
for j in range(4):s('metal_heavy_%d'%j,wt[7][10]+j*.17,.13);s('door_close_%d'%j,wt[7][10]+j*.17,.13)
agua(ini[8]+.6,fim[8]-ini[8]+.2,.12,1);agua(ini[9]+.2,3.2,.055)
s('ui_glitch_1',wt[10][11],.12);s('ui_pop_4',wt[10][11]+.1,.12)
for j in range(8):s('ui_toggle_%d'%(j%4),ini[11]+.1+j*.42,.07)
gota(ini[12]+.2,520,.12);gota(ini[12]+.5,700,.12);s('wood_knock_1',wt[12][11],.22)
for j in range(3):s('wood_knock_%d'%j,ini[13]+.05+j*.2,.12)
for q,f in enumerate((784,988,1175,880,1047)):sino(fim[13]+.25+q*.2,f,.05)
mix=np.tanh((x*1.0+S)*1.1);mix*=.92/np.abs(mix).max();mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
json.dump(dict(caps=caps,wt=wt,ini=ini,fim=fim,amp=amp,dur=D),open('d.json','w'))
print('dur %.1f'%D,[round(v,2) for v in ini]);print(' / '.join(' '.join(y[0] for y in c['w']) for c in caps if c['w']))
