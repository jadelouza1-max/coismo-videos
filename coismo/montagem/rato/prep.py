"""Junta a voz (com a fala 0 regravada), pausas, efeitos e legendas -> a.wav e d.json"""
import json,wave,subprocess,numpy as np
SR=48000;R='/home/user/town-story-engine/assets/sfx/'
def ler(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
B=json.load(open('plan.json'))['beats'];T=json.load(open('timings.json'))['times'];vo=ler('audio/vo.wav')
txt=[b['text'] for b in B]
P={0:.4,1:.35,2:.4,3:.35,4:.55,5:.4,6:.7,7:.6,8:.4,9:.45,10:.4,11:.55,12:.7,13:3.0}
hot=set('camisa trigo rato médico dezessete helmont gás bobo suada pote cheiro ratos jurava adultos óbvia onde entrou graça quente hotel aristóteles enguias lama geração espontânea dois mil anos italiano carne gaze estragou próximo episódio sincero acreditado'.split())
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
troca(['TRIGO','E','VINTE'],[('TRIGO',True),('E',False),('21',True)]);troca(['E','UM','DIAS.'],[('DIAS.',True)]);troca(['ESPERE','VINTE','E'],[('ESPERE',False),('21',True)]);troca(['UM','DIAS.'],[('DIAS.',True)])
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
def gota(t,f=620,v=.1):
    u=U(.16);poe(t,np.sin(2*np.pi*(f*u+f*2.2*u*u))*np.exp(-26*u)*v)
def guincho(t,v=.07,f=2300):   # guincho de ratinho
    for q in range(2):
        u=U(.09);poe(t+q*.13,np.sin(2*np.pi*(f*u+3500*u*u))*np.sin(np.pi*u/.09)**2*v)
def mosca(t,d,v):
    u=U(d);a=np.sign(np.sin(2*np.pi*(190*u+4*np.sin(2*np.pi*1.7*u))))*.5+np.sin(2*np.pi*(380*u+8*np.sin(2*np.pi*1.7*u)));a=np.convolve(a,np.ones(24)/24,'same')*(.45+.55*np.sin(2*np.pi*.8*u)**2);q=int(.25*SR);a[:q]*=np.linspace(0,1,q);a[-q:]*=np.linspace(1,0,q);poe(t,a*v)
for i,f in enumerate((55,49,58,52,44,55,41,58,46,49,52,44,41,55)):grave(ini[i]-.1,(ini[i+1] if i<13 else D)-ini[i]+.2,f,.05)
for i in range(1,14):s('whoosh_%d'%(i%3),ini[i]-.15,.08)
s('cloth_1',ini[0]+.5,.2);s('ui_pop_2',wt[0][8],.13);guincho(wt[0][12]);s('cloth_3',ini[1]+.05,.14)
for j in range(4):gota(ini[2]+.3+j*.5,420+70*j,.06)
s('ui_confirm_0',wt[2][-1],.1);s('cloth_2',wt[3][4],.2)
for j in range(11):s('ui_toggle_%d'%(j%4),ini[4]+.1+j*.12,.07)
for j in range(6):s('step_wood_%d'%(j%5),wt[5][6]+j*.16,.08)
guincho(wt[5][6]);guincho(wt[5][8],.05,2700);s('ui_scratch_1',ini[6]+.1,.14);s('ui_question_1',wt[6][7],.11)
for q,f in enumerate((659,784,988)):sino(wt[7][-1]+q*.09,f,.08)
for j in range(6):gota(ini[8]+.2+j*.45,170+25*(j%3),.14)
s('hit_soft_1',wt[9][3],.16)
for j in range(9):s('ui_toggle_%d'%(j%4),ini[10]+.2+j*.3,.06)
mosca(ini[11],fim[11]-ini[11]+.5,.05);mosca(ini[12],fim[12]-ini[12]+.4,.075);s('hit_soft_3',wt[11][-3],.2);guincho(ini[13]+.1,.05);guincho(fim[13]+.1,.06)
for q,f in enumerate((784,988,1175,880,1047)):sino(fim[13]+.3+q*.2,f,.05)
mix=np.tanh((x*1.0+S)*1.1);mix*=.92/np.abs(mix).max();mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
json.dump(dict(caps=caps,wt=wt,ini=ini,fim=fim,amp=amp,dur=D),open('d.json','w'))
print('dur %.1f'%D,[round(v,2) for v in ini]);print(' / '.join(' '.join(y[0] for y in c['w']) for c in caps if c['w']))
