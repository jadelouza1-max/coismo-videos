import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from carne import *
import rato as RR
from mathutils import Matrix
ESP=RR.ESP
CZ=1.12;R0_=1.05
def cat(P,n=8):   # curva suave que passa pelos pontos
    P=[Vector(p) for p in P];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(n):t=j/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
RETO=cat([(0,0,2.05),(0,0,2.45),(0,0,2.85),(0,0,3.2),(0,0,3.5),(0,0,3.75),(0,0,3.95),(0,0,4.1)])
CIS=cat([(0,0,2.05),(0,0,2.75),(.22,0,3.35),(.75,0,3.45),(1.12,0,2.95),(1.38,0,2.45),(1.85,0,2.42),(2.15,0,2.95)])
VT=lambda n='vd2':(lambda m:(m.node_tree.nodes['Principled BSDF'].inputs['IOR'].__setattr__('default_value',1.12),m)[1])(pm(n,(.93,.98,1),.02,tr=1))
LIMPO=(1,.55,.10);TURVO=(.30,.27,.10)
class Frasco:
    def __init__(s,k=1,boca=None,nivel=.10):
        s.e=vazio('F');s.c=vazio('C');s.c.parent=s.e;s.c.location=(0,0,CZ);s.v=VT('vf');pf=[(0,-R0_)]+[(R0_*math.sin(a),-R0_*math.cos(a)) for a in [lp(.12,math.pi-.21,j/22) for j in range(23)]]
        if boca:pf+=[(boca,1.15),(boca,2.2),(boca+.08,2.28)]
        o=torno(pf,s.v);o.visible_shadow=False;filho(o,s.c);s.k=k;s.boca=boca
        s.m=pm('cald',LIMPO,.12,e=.42,tr=.35);r=.97;a0=math.acos(-nivel/r);s.l=vazio('L');filho(s.l,s.c);h=nivel;filho(torno([(0,-r)]+[(r*math.sin(a),-r*math.cos(a)) for a in [lp(.08,a0,j/16) for j in range(17)]]+[(0,h)],s.m),s.l)
        s.t=None
        if not boca:s.t=tubo([(0,0,0)]*len(CIS),.2,s.v,.5);s.t.visible_shadow=False;filho(s.t,s.c);s.dobra(k)
    def P(s,k=None):k=s.k if k is None else k;return [a.lerp(b,k)-Vector((0,0,CZ)) for a,b in zip(RETO,CIS)]
    def dobra(s,k,est=1):
        s.k=k
        for q,p in zip(s.t.data.splines[0].points,s.P()):q.co=(p.x,p.y,p.z,1)
    def pos(s,w):   # posição no gargalo: 0 = corpo, 1 = ponta
        P=s.P();x=max(0,min(.9999,w))*(len(P)-1);i=int(x);return P[i].lerp(P[i+1],x-i)
    def cor(s,k):
        b=s.m.node_tree.nodes['Principled BSDF'];c=[lp(a,d,k) for a,d in zip(LIMPO,TURVO)]+[1];b.inputs['Base Color'].default_value=c;b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=lp(.42,.16,k);b.inputs['Transmission Weight'].default_value=lp(.35,0,k)
def rosca(x=0,y=0,s=1):o=torno([(.42,.0),(.72,.0),(.78,.12),(.70,.24),(.50,.20),(.42,.0)],tex('cort',(.40,.22,.10),(.68,.45,.24),e=14,r=.9));o.location=(x,y,0);o.scale=(s,)*3;return o
def estante():
    es=tex('est',(.09,.035,.015),(.25,.11,.045),(.15,1,1),5,.45,.4);random.seed(8);C=[(.15,.45,.40),(.55,.12,.08),(.70,.45,.10),(.12,.22,.45),(.25,.40,.14)]
    for z in(3.1,5.3):
        forma('pr','cubo',es,(0,4.9,z),(9,1.3,.16),chanfro=.03);x=-4
        while x<4:
            h=random.uniform(.8,1.5);w=random.uniform(.35,.6);m=pm('g%d'%int(x*50),random.choice(C),.18);forma('g','cone',m,(x,4.8,z+.08+h*.36),(w,w,h*.72),chanfro=.04);forma('g','cone',m,(x,4.8,z+.08+h*.80),(w*.5,w*.5,h*.24));forma('g','esfera',tex('cort',(.40,.22,.10),(.68,.45,.24),e=14,r=.9),(x,4.8,z+.08+h*.95),(w*.55,)*3);x+=w+random.uniform(.15,.4)
def fogo(x=0,y=0,z=0,s=1):   # lamparina
    e=vazio('fg');filho(torno([(0,.02),(.42,.02),(.46,.2),(.34,.42),(.12,.48),(.12,.58),(0,.58)],pm('lat',(.75,.45,.15),.25,1)),e);A=filho(forma('f','esfera',pm('f1',(1,.30,.03),.5,e=5,tr=.0),(0,0,.95),(.30,.30,.8)),e);B=filho(forma('f','esfera',pm('f2',(1,.75,.25),.5,e=9),(0,-.10,.85),(.17,.17,.48)),e);e.location=(x,y,z);e.scale=(s,)*3;l=luz((x,y-.5,z+1.2*s),(x,y,z+2),45,.5,(1,.5,.15))
    def q(u):k=1+.16*math.sin(u*90)+.08*math.sin(u*151);A.scale=(.30*(2-k),.30*(2-k),.8*k);B.scale=(.17,.17,.48*k)
    q.e=e;return q
def tripe(z=1.45,X=0):
    fe=pm('fer',(.10,.10,.11),.35,1);filho_=torno([(.55,z),(.80,z),(.80,z-.07),(.55,z-.07),(.55,z)],fe);filho_.location=(X,0,0)
    for a in(.5,2.6,4.7):o=forma('p','cone',fe,(X+.78*math.cos(a),.78*math.sin(a),z/2),(.08,.08,z))
def olhos(p,x,y,z,d=.09,s=1):
    pr=pm('ol',(.006,.005,.006),.05);bc=pm('ob',(1,1,1),.3,e=1.2)
    for l in(-1,1):filho(forma('o','esfera',bc,(x+l*d,y,z),(.17*s,.10*s,.20*s)),p);filho(forma('o','esfera',pr,(x+l*d*1.02,y-.045*s,z-.01),(.095*s,.05*s,.12*s)),p)
def micro(t,s=1):   # micróbio simpático
    e=vazio('mb');C=[(.18,.75,.30),(1,.45,.10),(.20,.55,1),(.95,.30,.55)][t%4];m=pm('mb%d'%(t%4),C,.25,e=.15);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.7
    if t%4==0:filho(forma('c','esfera',m,(0,0,0),(.52,.45,.70)),e);[filho(forma('p','cone',m,(.29*math.sin(a),0,.38*math.cos(a)),(.035,.035,.2),(0,a,0)),e) for a in [j*math.pi/6 for j in range(12)]]
    elif t%4==1:filho(forma('c','esfera',m,(0,0,.17),(.46,)*3),e);filho(forma('c','esfera',m,(0,0,-.17),(.46,)*3),e);filho(forma('c','cone',m,(0,0,0),(.46,.46,.34)),e)
    elif t%4==2:filho(forma('c','esfera',m,(0,0,.08),(.55,.5,.5)),e);[filho(tubo([(x,0,0),(x*1.2,0,-.2),(x*.8,0,-.35),(x*1.3,0,-.5)],.035,m,.5),e) for x in(-.15,0,.15)]
    else:[filho(forma('c','esfera',m,(.17*k,0,.06*abs(k)),(.36,)*3),e) for k in(-1,0,1)];filho(forma('c','esfera',m,(0,0,.18),(.36,)*3),e)
    olhos(e,0,-.22,.14,.09,.9);e.scale=(s,)*3;return e
def grao(s=1,sd=0):
    o=torno([(0,-.5)]+[(.5*math.sin(a),-.5*math.cos(a)) for a in [j*math.pi/14 for j in range(1,14)]]+[(0,.5)],tex('po',(.30,.22,.14),(.62,.50,.34),e=5,r=.95,bump=.8),n=36,dob=lambda r,z,a:(r*(1+.35*noise.noise((math.cos(a)*1.3+sd,math.sin(a)*1.3,z*2.5))),z*(1+.2*noise.noise((a,sd,1)))));o.scale=(s,)*3;return o
def poeira(n,s=.05,sd=5):random.seed(sd);m=pm('pz',(.80,.62,.38),.8,e=.25);return [forma('z','esfera',m,(0,0,-9),(s*random.uniform(.7,1.4),)*3) for _ in range(n)]
def D0():   # o caldo, os anos passando
    zera();sala();estante();f=Frasco();f.e.location=(-.45,0,.05);rosca(-.45,0);vela(2.6,1.9,1.1);pp=pm('pap',(.95,.90,.78),.7,e=.06);vm=pm('vmp',(.80,.12,.06),.6);tn=pm('tn',(.12,.10,.10),.7);random.seed(2);F=[]
    for i in range(11):
        e=vazio('fl');filho(forma('p','cubo',pp,(0,0,0),(.85,.015,1.0)),e);filho(forma('p','cubo',vm,(0,-.012,.40),(.85,.015,.2)),e);[filho(forma('p','cubo',tn,(0,-.012,.16-.17*j),(.6,.01,.045)),e) for j in range(4)];F.append((e,random.random(),random.uniform(-2.4,2.0),random.uniform(1.6,3.2),random.uniform(0,6)))
    l=luz((-4,-3,6),(0,0,1.5),0,2,(1,.85,.6));l2=luz((4,-3,6),(0,0,1.5),0,2,(.25,.45,1));c=camera(50)
    def q(u):
        for e,a,x,y,h in F:w=(a+u*2.2)%1;e.location=(x+1.2*math.sin(w*5+h),y,lp(7.5,-.8,w));e.rotation_euler=(.8*math.sin(w*9+h),.5*math.sin(w*7),w*5+h)
        d=math.sin(u*34);l.data.energy=300*max(0,d);l2.data.energy=260*max(0,-d);s=lp(-.28,.16,ez(u));mira(c,(9.2*math.sin(s),-9.2*math.cos(s),lp(2.6,3.0,u)),(.15,0,2.35))
    return q
def D1():   # sobe pelo pescoço
    zera();sala();estante();f=Frasco();f.e.location=(-.5,0,.05);rosca(-.5,0);vela(2.6,2.4,1.1);G=AR(26);random.seed(3);R=[(random.random(),random.uniform(-.05,.05)) for _ in G];br=tubo([p for p in f.P(1)],.055,pm('br',(1,.70,.22),.3,e=2.5),.6);filho(br,f.c);br.data.bevel_factor_mapping_end='SPLINE';c=camera(50)
    def q(u):
        br.data.bevel_factor_end=max(.01,ez((u-.56)/.28));on=1 if u<.02 else 0
        for g in G:g.scale=(.0001,)*3
        k=ez((u-.35)/.45);mira(c,vl((-1.2,-6.4,1.5),(1.7,-6.0,3.3),k),vl((-.4,0,1.55),(.45,0,2.85),k))
    return q
def D2():   # micróbios nascendo do nada
    zera();sala();estante();f=Frasco(boca=.42,nivel=.25);f.e.location=(0,0,.05);rosca();vela(-2.8,2,1.1);vela(2.8,2,1.1);random.seed(5);M=[]
    for i in range(10):e=micro(i);a=i*2.4;r=.80*((i+.5)/10)**.5;M.append((e,r*math.cos(a),-.25-.35*random.random(),CZ-.16+r*.62*math.sin(a),a))
    c=camera(50)
    def q(u):
        f.cor(ez((u-.5)/.4)*.55)
        for i,(e,x,y,z,a) in enumerate(M):h=back((u-.58-i*.022)/.07) if u>.58+i*.022 else 0;e.location=(x+.06*math.sin(u*30+a),y-.62,z+.05*math.cos(u*26+a));e.rotation_euler=(0,.4*math.sin(u*22+a),.2*math.sin(u*17+a));e.scale=(.54*h+.0001,)*3
        k=ez((u-.35)/.35);s=lp(-.25,.12,ez(u));d=lp(9.0,5.6,k);mira(c,(d*math.sin(s),-d*math.cos(s),lp(3.4,1.9,k)),(0,0,lp(2.2,1.45,k)))
    return q
def bolhas(n,sd=1):random.seed(sd);m=pm('bl',(1,.85,.55),.08,e=.5);return [(forma('b','esfera',m,(0,0,-9),(.1,)*3),random.random(),random.uniform(0,6.28),random.uniform(0,.7),random.uniform(.06,.15)) for _ in range(n)]
def ferve(B,u,on,z0,ox=0,v=6,nv=.10):
    for o,a,t,r,s in B:w=(a+u*v)%1;rr=r*math.sin(math.pi*(.25+.5*w))*.95;o.location=(ox+rr*math.cos(t),rr*math.sin(t)-.12,z0-.72+(.72+nv)*w);o.scale=(s*on*(.5+w*.6)+.0001,)*3
def vapor(n,sd=2):random.seed(sd);m=pm('vp',(1,1,1),1,e=.55,al=.13);nt=m.node_tree;b=nt.nodes['Principled BSDF'];lw=nt.nodes.new('ShaderNodeLayerWeight');mr=nt.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHERSTEP';mr.inputs['From Min'].default_value=.05;mr.inputs['From Max'].default_value=.85;mr.inputs['To Min'].default_value=.20;mr.inputs['To Max'].default_value=0;nt.links.new(lw.outputs['Facing'],mr.inputs['Value']);nt.links.new(mr.outputs['Result'],b.inputs['Alpha']);return [(forma('v','esfera',m,(0,0,-9),(.1,)*3),random.random(),random.uniform(0,6.28)) for _ in range(n)]
def D3():   # ferveu e fechou: "estragou o ar"
    zera();sala();estante();tripe();fg=fogo(0,0,0,1.0);f=Frasco(boca=.42);f.e.location=(0,0,1.45);B=bolhas(34);V=vapor(16);ro=vazio('ro');filho(forma('r','cone',tex('cort',(.40,.22,.10),(.68,.45,.24),e=14,r=.9),(0,0,0),(.98,.98,.6),chanfro=.04,r1=.40,r2=.50),ro);filho(forma('l','cone',pm('lac',(.65,.05,.04),.35),(0,0,.33),(.86,.86,.08),chanfro=.03),ro);G=AR(30);cz=pm('arz',(.30,.28,.26),.6);az=G[0].data.materials[0];random.seed(9);R=[(random.uniform(-.7,.7),random.uniform(-.3,.3),random.uniform(.15,.75),random.uniform(0,6)) for _ in G];b=az.node_tree.nodes['Principled BSDF'];vela(-3,2.4,1.1);c=camera(50)
    def q(u):
        fg(u);ferve(B,u,1-ez((u-.35)/.1),1.45+CZ)
        for o,a,t in V:w=(a+u*3)%1;o.location=(.25*math.cos(t)*(1+w*2),.2*math.sin(t),1.45+CZ+2.2+w*1.8);k=(1-ez((u-.18)/.06));o.scale=((.2+.7*w)*k*math.sin(math.pi*w)+.0001,)*3
        h=(u-.17)/.08;k=max(0,min(1,h));ro.location=(0,0,1.45+CZ+2.22+4*(1-k*k)+(.12*abs(math.sin((h-1)*8))*math.exp(-(h-1)*4) if h>1 else 0))
        k=ez((u-.74)/.12);b.inputs['Base Color'].default_value=[lp(x,y,k) for x,y in zip((.10,.50,1),(.20,.17,.13))]+[1];b.inputs['Emission Color'].default_value=b.inputs['Base Color'].default_value;on=ez((u-.42)/.1)
        for o,(x,y,z,a) in zip(G,R):
            if z>.42:x*=.45
            o.location=(x+.05*math.sin(u*22+a),y-.2,1.45+CZ+.25+z*1.9*(.35+.65*(z<.42 or 1))*(1-.0*k)-.0);o.scale=(.13*on+.0001,)*3
        s=lp(-.3,.14,ez(u));d=lp(10.6,9.2,ez(u));mira(c,(d*math.sin(s),-d*math.cos(s),4.2),(0,0,3.05))
    return q
def D4():   # aberto, mas torto
    zera();sala();estante();a=Frasco(boca=.42);a.e.location=(-1.25,.1,.05);rosca(-1.25,.1);f=Frasco(0);f.e.location=(.75,-.1,.05);rosca(.75,-.1);f.e.scale=(.92,)*3;a.e.scale=(.92,)*3;ro=vazio('ro');filho(forma('r','cone',tex('cort',(.40,.22,.10),(.68,.45,.24),e=14,r=.9),(0,0,0),(.98,.98,.6),chanfro=.04,r1=.40,r2=.50),ro);ro.scale=(.92,)*3;vela(-3,2.4,1.1);vela(3.2,2.4,1.1);l=luz((1.6,-3,5),(.9,0,2.4),0,1,(1,.8,.45));c=camera(50)
    def q(u):
        k=ez((u-.37)/.16);ro.location=(-1.25-1.6*k,.1-.5*k,3.13+3.6*k-1.5*k*k);ro.rotation_euler=(0,-3*k,0);f.dobra(back((u-.64)/.22) if u>.64 else 0);l.data.energy=170*ez((u-.6)/.15);k=ez((u-.55)/.3);mira(c,vl((-1.3,-11.6,3.4),(1.7,-10.0,3.2),k),vl((-.1,0,2.1),(1.15,0,2.25),k))
    return q
def D5():   # o fogo amolece; vira cisne
    zera();sala();estante();f=Frasco(0);f.e.location=(-.3,0,.05);rosca(-.3,0);fg=fogo(.7,-.35,0,1.15);bq=pm('bq',(1,.45,.05),.3,e=.3);br=pm('brn',(.96,.96,.98),.5,e=.12);W=vazio('asa');cab=vazio('cab');filho(forma('b','cone',bq,(0,0,.32),(.26,.18,.46),r1=.5,r2=.12),cab);filho(forma('h','esfera',br,(0,0,0),(.52,.42,.52)),cab);pr=pm('ol',(.006,.005,.006),.05);olho=vazio('olho');filho(forma('o','esfera',pr,(0,0,0),(.17,.08,.19)),olho);filho(forma('o','esfera',pm('ob',(1,1,1),.3,e=2),(.03,-.035,.04),(.06,.03,.06)),olho)
    for j in range(5):filho(forma('a','esfera',br,(-.42-.13*j,-1.0+.03*j,CZ-.30+.20*j),(1.45-.10*j,.20,.42),(0,.42+.13*j,.0)),W)
    for j in range(3):filho(forma('a','esfera',br,(-1.22-.10*j,.0,CZ+.10+.22*j),(.75,.5,.30),(0,.75+.2*j,0)),W)
    W.parent=f.e;olho.parent=f.c;cab.parent=f.c;gl=tubo([(0,0,0)]*len(CIS),.09,(m:=pm('qt',(1,.30,.04),.4,e=3)),.5);filho(gl,f.c);random.seed(3);br2=pm('fa',(1,.6,.15),.4,e=5);S=[(forma('s','esfera',br2,(0,0,-9),(.05,)*3),random.random(),random.uniform(-1,1)) for _ in range(26)];vela(-3.2,2.4,1.1);c=camera(50);b=m.node_tree.nodes['Principled BSDF']
    PC=cat([(0,0,2.05),(-.05,0,2.55),(-.30,0,3.05),(-.18,0,3.65),(.32,0,3.95),(.80,0,3.75),(.98,0,3.35),(1.02,0,3.05)])
    def q(u):
        k=ez((u-.44)/.20);z=ez((u-.68)/.10);fg(u);sai=ez((u-.60)/.08);fg.e.location=(.75-0*k+4*sai,-.35-1.0*sai,1.25*(ez(u/.16)-0)+.35)
        P=[RETO[i].lerp(CIS[i],k).lerp(PC[i],z)-Vector((0,0,CZ)) for i in range(len(CIS))]
        for t in(f.t,gl):
            for a,p in zip(t.data.splines[0].points,P):a.co=(p.x,p.y,p.z,1)
        q_=ez((u-.17)/.14)*(1-ez((u-.60)/.1));gl.scale=(1,)*3 if q_>.02 else (.0001,)*3;b.inputs['Emission Strength'].default_value=1.5*q_
        for o,a,x in S:w=(a+u*4)%1;o.location=(-.2+x*.4+w*x,-.2,3.0+w*1.7);o.scale=(.06*q_*(1-w)+.0001,)*3
        h=back((u-.70)/.10) if u>.70 else 0;cab.location=P[-1];d=(P[-1]-P[-4]).normalized();cab.rotation_euler=d.to_track_quat('Z','Y').to_euler();cab.scale=(1.55*h+.0001,)*3;olho.scale=(h+.0001,)*3;olho.location=P[-1]+Vector((.10,-.335,.02));W.scale=(h+.0001,)*3
        s=lp(-.22,.10,ez(u));mira(c,(9.4*math.sin(s),-9.4*math.cos(s),3.2),(0,0,2.35))
    return q
def D6():   # ferve; o ar entra; a poeira, não
    zera();sala();estante();tripe(1.45,-.65);fg=fogo();f=Frasco();f.e.location=(-.65,0,1.45);f.e.scale=(.96,)*3;[o for o in ()]
    for o in bpy.data.objects:
        if o.name.startswith('p') and False:pass
    B=bolhas(30);V=vapor(18);G=AR(40);random.seed(5);R=[(random.random(),random.uniform(-.045,.045),random.uniform(-.6,.6),random.uniform(-.5,.5)) for _ in G];Z=poeira(34,.075);RZ=[(random.random(),random.uniform(-.07,.07),random.uniform(-.7,.7),random.uniform(-.5,.5),random.uniform(.60,.80)) for _ in Z];c=camera(50);E=lambda p:Vector((-.65,0,1.45+CZ*.96))+p*.96
    vela(-3.2,2.4,1.1)
    def q(u):
        fg(u);fg.e.location=(-.65+4*ez((u-.28)/.1),0,0);on=ez(u/.06)*(1-ez((u-.28)/.08));ferve(B,u,on,1.45+CZ,-.65,7)
        T=E(f.pos(1))
        for o,a,t in V:w=(a+u*3)%1;o.location=T+Vector((.2*w+.12*math.cos(t)*w,0,w*1.5));o.scale=((.15+.6*w)*on*math.sin(math.pi*w)+.0001,)*3
        on=ez((u-.38)/.05)
        for o,(a,d,x,y) in zip(G,R):
            w=(a+u*2.4)%1
            if w<.25:p=T+Vector((x*2+.3,y,1.5))*(1-w/.25);
            elif w<.8:p=E(f.pos(1-(w-.25)/.55))+Vector((0,d,d))
            else:p=E(Vector((x*.7*(w-.8)/.2,y*.6,.95-.65*(w-.8)/.2)))
            o.location=p;o.scale=(.105*on*min(1,(1-w)*8)+.0001,)*3
        for o,(a,d,x,y,pr) in zip(Z,RZ):
            w=(u-.60-.16*a)/.14;w=max(0,min(1,w))
            if w<.5:p=T+Vector((x*2+.4,y,1.7))*(1-w/.5)
            else:p=E(f.pos(lp(1,pr,(w-.5)/.5)))+Vector((0,d,-.08+abs(d)*.6))
            o.location=p
            if u<.60+.16*a:o.location=(0,0,-9)
        k=ez((u-.36)/.3);mira(c,vl((-1.6,-10.2,3.9),(1.6,-8.0,4.1),k),vl((0,0,2.95),(.2,0,3.55),k))
    return q
def D7():   # presa na curva; de perto, os passageiros
    zera((.03,.028,.045));sala();vela(-3.5,3.0,1.3);vela(3.4,3.0,1.3);v=VT('vg');T=tubo([p*1 for p in cat([(-3.6,0,5.6),(-2.6,0,3.9),(-1.5,0,2.3),(0,0,1.55),(1.6,0,2.0),(2.7,0,3.4),(3.3,0,5.2)],10)],1.05,v,1);T.visible_shadow=False;random.seed(6);G=[]
    for i in range(15):o=grao(random.uniform(.32,.55),i*1.7);G.append((o,random.uniform(-1.25,1.25),random.uniform(-.35,.45),i*.018,random.uniform(0,6)))
    g=grao(1.25,3.3);N=[micro(i,.62) for i in range(5)];PN=[(-.50,.42,-.3),(0,.62,0),(.52,.38,.3),(-.22,.20,.1),(.28,.12,-.1)];luz((0,-5,4),(0,0,1.3),140,1.5,(1,.85,.6));c=camera(50)
    fz=lambda x:.80+.18*x*x
    def q(u):
        for o,x,y,a,r in G:
            k=max(0,min(1,(u-.03-a)/.20));z0=fz(x);p=vl((3.4-.2*x,y,6.4),(x,y,z0),k);o.location=(p.x+ .9*math.sin(math.pi*k)*(1-k),y,p.z);o.rotation_euler=(r+4*(1-k),r+3*(1-k),0)
        k=max(0,min(1,(u-.05)/.22));g.location=vl((3.2,-.5,6.2),(.05,-.5,1.22),k*k);g.rotation_euler=(0,2.5*(1-k),0)
        for i,(e,(x,z,y)) in enumerate(zip(N,PN)):h=back((u-.60-i*.035)/.08) if u>.60+i*.035 else 0;e.location=(.05+x,-.5-(.18 if i<3 else .66),1.22+z+.03*abs(math.sin(u*34+i)));e.scale=(.60*h+.0001,)*3;e.rotation_euler=(0,(x*.5)+.15*math.sin(u*26+i*2),0)
        k=ez((u-.44)/.22);mira(c,vl((-.8,-8.6,3.0),(.1,-4.7,1.9),k),vl((0,0,2.0),(.05,-.4,1.45),k))
    return q
def D8():   # estações na janela
    zera((.03,.03,.05));sala();f=Frasco();f.e.location=(-.5,-.3,.05);rosca(-.5,-.3);md=tex('jn',(.20,.09,.035),(.40,.20,.08),(1,1,.2),5,.5,.4);ce=pm('ceu',(.3,.6,1),.9,e=1.0);forma('c','cubo',ce,(0,5.55,4.0),(5.2,.05,4.6));luz_=luz((0,3,6),(0,0,1.5),260,3,(1,1,1))
    for x in(-2.6,0,2.6):forma('m','cubo',md,(x,5.35,4.0),(.2 if x else .13,.25,4.8),chanfro=.03)
    for z in(1.65,4.0,6.35):forma('m','cubo',md,(0,5.35,z),(5.4,.25 if z>2 else .7,.2),chanfro=.03)
    CO=[((.45,.75,1),(1,.55,.70)),((.20,.55,1),(1,.85,.25)),((1,.62,.30),(.85,.28,.05)),((.62,.75,.90),(1,1,1))];ST=[]
    random.seed(4)
    for j in range(4):
        m=pm('st%d'%j,CO[j][1],.6,e=.7)
        for i in range(34):
            if j==1 and i>9:break
            o=forma('s','esfera',m,(0,0,-9),(.1,)*3);ST.append((o,j,random.random(),random.uniform(-2.5,2.5),random.uniform(0,6)))
    b=ce.node_tree.nodes['Principled BSDF'];sol=forma('sl','esfera',pm('sol',(1,.80,.25),.5,e=4),(1.3,5.45,5.2),(1.1,.1,1.1));LM=[.09,.28,.42,.60];c=camera(50)
    def q(u):
        j=0 if u<.20 else 1 if u<.32 else 2 if u<.48 else 3;t0=(0,.20,.32,.48)[j];k=ez((u-t0)/.05);A=CO[j-1 if j else 0][0];C=CO[j][0]
        if u>.62:C=(.45,.75,1);A=CO[3][0];k=ez((u-.62)/.08);j=0
        col=[lp(x,y,k) for x,y in zip(A,C)]+[1];b.inputs['Base Color'].default_value=col;b.inputs['Emission Color'].default_value=col;luz_.data.color=[lp(1,x,.6) for x in col[:3]]
        for o,g,a,x,h in ST:
            w=(a+u*(1.6 if g!=3 else 1.1))%1;o.location=(x+.4*math.sin(w*8+h),4.9,lp(6.2,1.9,w));s=.0001
            if g==j and g!=1:s=(.27,0,.40,.20)[g]*k*min(1,w*8,(1-w)*8)
            o.scale=(s,s*.4 if g in(0,2) else s,s*(1 if g==3 else .7));o.rotation_euler=(w*9+h,w*6,h)
        s=1.15*(j==1)*k;sol.scale=(s+.0001,.1,s+.0001)
        d=lp(9.6,8.6,ez(u));s=lp(-.14,.16,ez(u));mira(c,(d*math.sin(s),-d*math.cos(s),2.9),(.05,0,2.5))
    return q
def D9():   # inclinou: o caldo encosta na poeira
    zera();sala();estante();f=Frasco(nivel=.18);f.e.location=(-.55,0,.75);random.seed(2);Z=poeira(26,.085,3);D=[(random.uniform(.60,.78),random.uniform(-.08,.08)) for _ in Z]
    for o in Z:o.parent=f.c
    lq=tubo([p for p in f.P(1)],.13,f.m,.55);filho(lq,f.c);lq.data.bevel_factor_mapping_end='SPLINE';random.seed(7);M=[]
    for i in range(9):e=micro(i);a=i*2.4;r=.62*((i+.5)/9)**.5;M.append((e,r*math.cos(a),r*.6*math.sin(a)-.36,a))
    mao=tex('sup',(.09,.035,.015),(.25,.11,.045),(1,1,.2),5,.45,.4);forma('s','cubo',mao,(-.55,.9,1.0),(.2,.2,2.0),chanfro=.03);vela(-3.2,2.4,1.1);vela(3.2,2.4,1.1);c=camera(50)
    def q(u):
        a=1.12*ez((u-.16)/.24)*(1-ez((u-.60)/.14));f.c.rotation_euler=(0,a,0);f.l.rotation_euler=(0,-a,0);t=ez((u-.30)/.20)*(1-ez((u-.60)/.12));lq.data.bevel_factor_end=max(.005,.72*t);lq.scale=(1,)*3 if t>.02 else (.0001,)*3;leva=ez((u-.52)/.16)
        for o,(w,d) in zip(Z,D):
            p=f.pos(lp(w,0,leva));o.location=p+Vector((0,d,-.09+abs(d)*.6))if leva<.98 else (0,0,-.3)
            if leva>=.98:o.location=(d*6,-.3,-.3+w*.3)
        f.cor(ez((u-.70)/.14))
        for i,(e,x,z,b) in enumerate(M):h=back((u-.76-i*.014)/.07) if u>.76+i*.014 else 0;e.location=(-.55+x+.04*math.sin(u*40+b),-.98,.75+CZ+z);e.rotation_euler=(0,.3*math.sin(u*30+b),0);e.scale=(.52*h+.0001,)*3
        k=ez((u-.62)/.2);mira(c,vl((-.4,-9.6,3.3),(-.2,-7.0,2.7),k),vl((.35,0,2.35),(-.35,0,2.2),k))
    return q
def D10():   # a geleira
    zera((.22,.42,.75),1.3);nv=pm('nv',(.86,.92,1),.55);nv.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15;pe=tex('pd',(.16,.18,.24),(.38,.42,.50),e=3,r=.9);g=forma('ch','grade',nv,n=170);nz=lambda x,y:.30*noise.noise((x*.35,y*.35,1))+.05*noise.noise((x*1.7,y*1.7,4))
    for v in g.data.vertices:x,y=v.co.x*42,v.co.y*42+12;v.co=(x,y,nz(x,y) if y<7 else nz(x,y)+(y-7)*.10)
    n=pe.node_tree;b=n.nodes['Principled BSDF'];old=b.inputs['Base Color'].links[0].from_socket;ge=n.nodes.new('ShaderNodeNewGeometry');sp=n.nodes.new('ShaderNodeSeparateXYZ');no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.55;no.inputs['Detail'].default_value=6;ad=n.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=9;mr=n.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=8.6;mr.inputs['From Max'].default_value=9.6;mx=n.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
    n.links.new(ge.outputs['Position'],sp.inputs[0]);n.links.new(ge.outputs['Position'],no.inputs['Vector']);n.links.new(no.outputs['Fac'],ad.inputs[0]);n.links.new(sp.outputs['Z'],ad.inputs[2]);n.links.new(ad.outputs[0],mr.inputs['Value']);n.links.new(mr.outputs['Result'],mx.inputs['Factor']);n.links.new(old,mx.inputs[6]);mx.inputs[7].default_value=(.90,.94,1,1);n.links.new(mx.outputs[2],b.inputs['Base Color'])
    for i,(x,y,h,r) in enumerate(((-6.5,24,11.5,14),(1.5,29,15,17),(9.5,25,11,14),(-14,28,12,15),(17,30,13,15))):
        o=torno([(r*.5*(1-t)**1.15,h*t) for t in [j/50 for j in range(51)]],pe,n=150,dob=lambda R,z,a,i=i,h=h:(R*(1+.50*noise.noise((math.cos(a)*1.6+i*5,math.sin(a)*1.6,z*.22))+.22*noise.noise((math.cos(a)*5,math.sin(a)*5+i,z*.7))),z+.5*noise.noise((math.cos(a)*3,math.sin(a)*3,z+i))));o.location=(x,y,-.5)
    luz((-9,-8,12),(0,3,0),2600,4,(1,.90,.74));luz((9,-6,7),(0,2,0),700,4,(.45,.65,1));F=[];vd=VT('vn');lm=pm('lm',LIMPO,.12,e=.55);tm=pm('tm',LIMPO,.4,e=.5)
    pf=[(0,.0)]+[(.36*math.sin(a),.36-.36*math.cos(a)) for a in [lp(.12,2.8,j/12) for j in range(13)]]+[(.09,.95),(.09,1.05)];pl=[(0,.03)]+[(.32*math.sin(a),.36-.33*math.cos(a)) for a in [lp(.1,1.65,j/9) for j in range(10)]]+[(0,.40)];A=torno(pf,vd);L=torno(pl,lm)
    for i in range(20):
        x=(i%4-1.5)*1.02+(.22 if (i//4)%2 else -.12);y=-1.7+(i//4)*1.25;e=vazio('f');o=A if i==0 else novo('v',A.data);o.visible_shadow=False;filho(o,e);k=L if i==0 else novo('l',L.data);filho(k,e)
        if i==6:k.data=L.data.copy();k.data.materials[0]=tm
        e.location=(x,y,nz(x,y)+.02);e.rotation_euler=(.08*math.sin(i*3),.10*math.sin(i*5),0);F.append(e)
    random.seed(1);N=[(forma('n','esfera',pm('fl',(1,1,1),.6,e=.8),(0,0,-9),(.05,)*3),random.random(),random.uniform(-4,4),random.uniform(-6,5)) for _ in range(70)];b=tm.node_tree.nodes['Principled BSDF'];c=camera(42);X=F[6].location.copy()
    def q(u):
        for i,e in enumerate(F):h=back((u-.34-i*.013)/.06) if u>.34+i*.013 else 0;e.scale=(h*1.12+.0001,)*3
        for o,a,x,y in N:w=(a+u*1.3)%1;o.location=(x+1.5*w+.2*math.sin(w*12+a*9),y,lp(7,0,w))
        t=ez((u-.78)/.08);C=[lp(x,y,t) for x,y in zip(LIMPO,(.10,.11,.03))]+[1];b.inputs['Base Color'].default_value=C;b.inputs['Emission Color'].default_value=C;b.inputs['Emission Strength'].default_value=lp(.55,.05,t);k=ez((u-.18)/.24);z=ez((u-.76)/.14);p=vl((-1.5,-11,2.2),(.2,-8.2,4.3),k);a=vl((0,8,5.2),(0,1.0,1.55),k);mira(c,p.lerp(X+Vector((.3,-4.4,2.1)),z*.75),a.lerp(X+Vector((0,0,.75)),z*.75))
    return q
def D11():   # de carona no ar
    zera((.10,.22,.42),1.1);luz((-4,-5,6),(0,0,2),520,2.5,(1,.88,.68));luz((5,-3,2),(0,0,2),260,2.5,(.4,.65,1));luz((0,5,5),(0,0,2),420,3,(.6,.8,1));sala(False);nu=pm('nuv',(1,1,1),.9,e=.45);random.seed(12)
    for x,y,z,k in((-3.4,9,5.6,1.2),(3.2,10,7.6,1.4),(3.6,9,3.6,.9),(-3.0,10,2.4,1.0)):
        for j in range(6):forma('nu','esfera',nu,(x+(j-2.5)*.55*k,y+random.uniform(-.3,.3),z+.30*k*math.sin(j*1.25)),(1.3*k*random.uniform(.8,1.1),1.0*k,random.uniform(.8,1.1)*k))
    f=Frasco(boca=.42,nivel=.15);f.e.location=(1.2,2.6,.05);rosca(1.2,2.6);random.seed(8);G=[]
    for i in range(6):
        e=vazio('gr');g=grao(1.35,i*2.1);filho(g,e);K=[]
        for j in range(3 if i<3 else 2):m=micro(i+j);m.parent=e;m.location=((-.42,.40,0)[j],-.30-.1*(j==2),(.60,.58,.78)[j]);K.append(m)
        G.append((e,K,i))
    P=[((-5.0,-.8,3.9),(-.55,-1.4,2.55)),((5.5,.5,5.6),(1.35,.2,3.7)),((-6,1.5,1.5),(-1.7,1.0,4.1)),((-7,3,6.5),(-.2,3.0,5.3)),((7,2.5,2.5),(2.6,2.0,2.2)),((-6,2,0),(-2.3,1.8,1.6))];ar=AR(40);RA=[(random.random(),random.uniform(-3,3),random.uniform(.3,5.5),random.uniform(-1,4)) for _ in ar];c=camera(50)
    def q(u):
        k0=ez((u-.05)/.08)
        for e,K,i in G:
            k=ez((u-(.50 if i<3 else .12)-i*.03)/.26);A,B=P[i];p=vl(A,B,k);p.z+=.14*math.sin(u*13+i*2);e.location=p;e.rotation_euler=(0,.16*math.sin(u*11+i),.10*math.sin(u*9+i));e.scale=((1.0,.80,.7,.6,.6,.6)[i],)*3
            for j,m in enumerate(K):m.scale=(.95,)*3;m.location.z=(.60,.58,.78)[j]+.05*abs(math.sin(u*30+j*2+i))
        for o,(a,x,z,y) in zip(ar,RA):w=(a+u*1.2)%1;o.location=(lp(-4,4,w),y,z+.25*math.sin(w*9+a*6));o.scale=(.09*math.sin(math.pi*w)+.0001,)*3
        s=lp(-.14,.10,ez(u));mira(c,(8.6*math.sin(s),-8.6*math.cos(s),3.3),vl((.7,1.5,2.0),(.05,0,2.75),ez((u-.42)/.25)))
    return q
def D12():   # o frasco vira a Terra jovem
    zera((.004,.005,.012));f=Frasco();f.e.location=(0,0,.05);random.seed(3);es=pm('es',(1,1,1),.5,e=5);ST=[forma('s','esfera',es,(random.uniform(-9,9),random.uniform(6,11),random.uniform(-6,13)),(random.uniform(.02,.06),)*3) for _ in range(170)];ta=pm('chao',(.02,.02,.03),.35);ch=forma('ch','cone',ta,(0,0,-.05),(7,7,.1));K=luz((-3,-4,5),(0,0,1.2),160,1.5,(1,.75,.45));Q=luz((-7,-4,5),(0,0,1.6),0,2,(1,.92,.8));luz((4,3,3),(0,0,1.5),90,1.5,(.3,.5,1))
    m=pm('terra',(.05,.04,.04),.8);n=m.node_tree;b=n.nodes['Principled BSDF'];tc=n.nodes.new('ShaderNodeTexCoord');no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.4;no.inputs['Detail'].default_value=8;no.inputs['Distortion'].default_value=.8;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.46;r.color_ramp.elements[0].color=(.045,.030,.028,1);r.color_ramp.elements[1].position=.60;r.color_ramp.elements[1].color=(.20,.12,.08,1);r2=n.nodes.new('ShaderNodeValToRGB');E=r2.color_ramp.elements;E[0].position=.478;E[0].color=(0,0,0,1);E[1].position=.522;E[1].color=(0,0,0,1);x=E.new(.50);x.color=(1,.16,.01,1)
    n.links.new(tc.outputs['Object'],no.inputs['Vector']);n.links.new(no.outputs['Fac'],r.inputs['Fac']);n.links.new(no.outputs['Fac'],r2.inputs['Fac']);n.links.new(r.outputs['Color'],b.inputs['Base Color']);n.links.new(r2.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=3;bu=n.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.6;n.links.new(no.outputs['Fac'],bu.inputs['Height']);n.links.new(bu.outputs['Normal'],b.inputs['Normal'])
    T=forma('T','esfera',m,(0,0,CZ),(2,2,2));at=forma('at','esfera',pm('atm',(1,.45,.20),.6,e=.5,al=.07),(0,0,CZ),(2,2,2));random.seed(9);ro=tex('rc',(.08,.06,.05),(.25,.18,.13),e=5,r=.9);rf=pm('rf',(1,.40,.05),.5,e=5);MT=[(forma('mt','esfera',ro,(0,0,-30),(.16,)*3),forma('mf','cone',rf,(0,0,-30),(.13,.13,.9),r1=.5,r2=.02),random.random(),random.uniform(-3,3)) for _ in range(7)];c=camera(50)
    def q(u):
        k=ez((u-.44)/.16);s=lp(1.9,3.15,k)*(1 if k>.01 else .0001);T.scale=(s,)*3;at.scale=(s*1.07,)*3;T.location=at.location=(0,0,lp(CZ,2.55,k));T.rotation_euler=(.35,0,u*2.2);f.e.scale=(max(.0001,1-ez((u-.46)/.12)),)*3;ch.location.z=-.05-9*ez((u-.44)/.2);f.e.location.z=.05+.4*k;K.data.energy=lp(170,30,ez((u-.18)/.2))*(1-k);Q.data.energy=750*k
        d=Vector((.62,.10,-.78)).normalized()
        for o,fg,a,x in MT:
            w=(a+u*2.6)%1;p=Vector((x-2.6,-.9,7.0))+d*(w*6.2);v=1 if k>.8 and (p-Vector((0,0,2.55))).length>1.68 else .0001;o.location=p;fg.location=p-d*.45;fg.rotation_euler=(-d).to_track_quat('Z','Y').to_euler();o.scale=(.17*v,)*3;fg.scale=(.14*v,.14*v,.9*v)
        s=lp(-.16,.12,ez(u));mira(c,(9.0*math.sin(s),-9.0*math.cos(s),lp(2.6,2.7,k)),(0,0,lp(2.1,2.45,k)))
    return q
def D13():   # o laguinho morno e a placa
    zera((.05,.045,.10),1.2);tr=tex('terra2',(.05,.032,.025),(.20,.12,.075),e=4,r=.85,bump=.9);g=forma('ch','grade',tr,n=200)
    def al(x,y):r=math.hypot(x/1.5,(y-.6)/1.25);return .30*noise.noise((x*.8,y*.8,2))+.10*noise.noise((x*3,y*3,5))+(-.75*math.exp(-(r/1.25)**4))+.30*math.exp(-((r-1.62)/.35)**2)+max(0,y-5)*.35*(1+noise.noise((x*.5,y*.3,8)))
    for v in g.data.vertices:x,y=v.co.x*22,v.co.y*22+4;v.co=(x,y,al(x,y))
    ag=pm('agua',(.02,.55,.50),.04,e=.38);w_=forma('ag','cone',ag,(0,.6,-.16),(4.6,4.0,.02));random.seed(2)
    for i in range(16):a=i*2*math.pi/16+random.uniform(-.1,.1);r=random.uniform(2.05,2.5);o=grao(random.uniform(.5,1.05),i);o.data.materials[0]=tr;o.location=(r*math.cos(a)*1.05,.6+r*math.sin(a)*.85,random.uniform(0,.15))
    luz((-5,-3,5),(0,.6,0),420,2,(1,.55,.25));luz((5,-1,4),(0,.6,0),260,2,(.35,.45,1));luz((0,1.2,.5),(0,1,3),60,2,(.1,1,.85));V=vapor(30,4);m=V[0][0].data.materials[0];B=bolhas(26,6);br=pm('vv',(.55,1,.55),.4,e=4);random.seed(5);S=[(forma('s','esfera',br,(0,0,-9),(.05,)*3),random.random(),random.uniform(0,6.28),random.uniform(.2,1.7)) for _ in range(40)];es=pm('es',(1,1,1),.5,e=4)
    for _ in range(120):forma('e','esfera',es,(random.uniform(-9,9),17,random.uniform(3,17)),(random.uniform(.03,.08),)*3)
    md=tex('mo',(.12,.045,.02),(.30,.13,.05),(1,.2,1),6,.5,.5);forma('ds','cone',pm('ds',(.99,.93,.84),.5,e=.22),(0,1.9,7.2),(2.3,2.3,.12),(math.pi/2,0,0));forma('dm','cone',md,(0,2.0,7.2),(2.62,2.62,.16),(math.pi/2,0,0));luz((0,-3,9),(0,1.9,7.1),140,1.5,(1,.85,.6))
    for x in(-.75,.75):forma('cd','cone',pm('cr',(.4,.25,.1),.8),(x,2.02,9.85),(.05,.05,3.4))
    c=camera(48)
    def q(u):
        for o,a,t in V:w=(a+u*1.6)%1;o.location=(1.4*math.cos(t*3+a*5),.6+1.0*math.sin(t*2),-.1+w*2.6);o.scale=((.4+1.0*w)*math.sin(math.pi*w)+.0001,)*3
        for o,a,t,r,s in B:w=(a+u*5)%1;o.location=(2.2*r*math.cos(t),.6+1.8*r*math.sin(t),-.15);o.scale=(s*1.6*math.sin(math.pi*w)+.0001,)*3
        k=ez((u-.16)/.12)
        for o,a,t,r in S:w=(a+u*1.5)%1;o.location=(r*math.cos(t+u*2),.6+r*.8*math.sin(t+u*2),w*2.0);o.scale=(.07*k*math.sin(math.pi*w)+.0001,)*3
        k=ez((u-.40)/.14);s=lp(-.20,.16,ez(u/.45));mira(c,vl((7.4*math.sin(s),-7.4*math.cos(s),4.0),(0,-5.6,6.4),k),vl((0,.6,1.15),(0,1.9,6.4),k));grava_esp(u,c,(0,1.83,7.2),1.15)
    return q
if __name__=='__main__':
    i=sys.argv[1];q=globals()['D'+i]();G=i not in('8','10','13')
    def cfg(S):S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4
    if sys.argv[2]=='t':
        cena(270,480,8);cfg(bpy.context.scene)
        for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/p{i}_{u}.jpg')
    else:
        N=int(sys.argv[3]);S=cena(612,1088,8);cfg(S);os.makedirs(PY+'qp/'+i,exist_ok=True)
        for f in range(N):
            q(f/(N-1))
            if os.path.exists(PY+f'qp/{i}/{f:03d}.jpg'):continue
            foto(f'qp/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'espp.json','w'))
