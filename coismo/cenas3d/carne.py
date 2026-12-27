import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from rato import *
import rato as RR
ESP=RR.ESP
def larva(s=1,n=7):   # larvinha de desenho: anéis creme, olhos grandes
    e=vazio('lv');m=pm('lvm',(.93,.80,.58),.35,e=.06);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6;P=[]
    for i in range(n):r=.24*(1-.35*(i/(n-1))**2);P.append(filho(forma('s','esfera',m,(0,i*.15,.12),(r,.21,r)),e))
    pr=pm('lo',(.006,.005,.006),.05);bc=pm('lb',(1,1,1),.3,e=2);bo=pm('bo',(.45,.12,.10),.5)
    for l in(-1,1):filho(forma('o','esfera',pr,(l*.055,-.085,.055),(.075,.05,.09)),P[0]);filho(forma('o','esfera',bc,(l*.045,-.115,.085),(.024,)*3),P[0])
    for f in P[0].children:f.matrix_parent_inverse=__import__('mathutils').Matrix.Diagonal((1/P[0].scale[0],1/P[0].scale[1],1/P[0].scale[2],1))
    e.scale=(s,)*3;return e,P
def mexe(P,t,a=.05):
    for i,p in enumerate(P):p.location.x=a*math.sin(t-i*.9);p.location.z=.12+a*.6*max(0,math.sin(t*1.0-i*.9+1))
def cozinha():
    zera((.05,.06,.08));az=pm('az',(.72,.80,.82),.18);
    for z in range(9):
        for x in range(-6,7):forma('az','cubo',az if (x+z)%5 else pm('az2',(.10,.35,.55),.18),(x*1.0,4,.5+z*1.0),(.95,.2,.95),chanfro=.03)
    forma('bc','cubo',tex('pdr',(.16,.17,.19),(.36,.37,.40),(1,1,1),9,.2,.05,.6),(0,0,-.1),(20,9,.2),chanfro=.03);forma('tb','cubo',tex('tab',(.36,.17,.06),(.62,.36,.16),(.15,1,1),5,.5,.2),(0,0,.08),(3.1,2.1,.16),chanfro=.05)
    luz((-5,-5,6),(0,0,.5),620,2.5,(1,.90,.76));luz((5,-3,4),(0,0,.5),260,3,(.5,.70,1));luz((2.5,3,6),(0,0,.5),380,2,(1,.72,.45))
def B0():   # carne esquecida
    cozinha();b=bife();b.scale=(1.5,1.5,1.35);b.location=(0,0,.16);L=[larva(1.0) for _ in range(3)];rl=forma('rl','cone',pm('rl',(.95,.93,.88),.4),(0,3.82,3.45),(1.9,1.9,.14),(math.pi/2,0,0));forma('ra','cone',pm('ra',(1,.40,.05),.35),(0,3.86,3.45),(2.15,2.15,.12),(math.pi/2,0,0));pt=pm('pt',(.03,.03,.06),.5);H=[vazio('h1'),vazio('h2')]
    for e,l,w in((H[0],.50,.10),(H[1],.74,.06)):e.location=(0,3.70,3.45);filho(forma('p','cubo',pt,(0,0,l/2),(w,.04,l)),e)
    for k in range(12):a=k*math.pi/6;forma('m','cubo',pt,(.80*math.sin(a),3.73,3.45+.80*math.cos(a)),(.05,.03,.14),(0,a,0))
    c=camera(50)
    def q(u):
        t=ez(u/.62);H[1].rotation_euler=(0,t*2*math.pi*8,0);H[0].rotation_euler=(0,t*4*math.pi,0);tr=.03*math.sin(u*190)*ez((u-.45)/.15);b.scale=(1.5+tr,1.5-tr,1.35+tr*2)
        for i,(e,P) in enumerate(L):
            h=back((u-.74-i*.035)/.09) if u>.74+i*.035 else 0;x=(-.62,.62,.05)[i];e.location=(x,(-.62,-.55,-.82)[i],lp(.1,(.66,.62,.5)[i],h));e.rotation_euler=(-.9,0,(-.3,.35,0)[i]+.2*math.sin(u*40+i));e.scale=(1.25*h+.0001,)*3;mexe(P,u*60+i)
        k=ez((u-.35)/.45);mira(c,vl((-.8,-8.6,3.6),(.4,-5.0,2.9),k),vl((0,1.4,2.3),(0,0,1.0),k))
    return q
def B1():   # larvas por todo lado
    cozinha();b=bife();b.scale=(1.7,1.7,1.4);b.location=(0,0,.16);random.seed(3);L=[]
    for i in range(15):a=i*2.399;r=.35+.62*(i/15)**.5;L.append((*larva(random.uniform(.7,1.05)),a,r))
    c=camera(50)
    def q(u):
        for i,(e,P,a,r) in enumerate(L):
            h=back((u-.02-i*.035)/.10) if u>.02+i*.035 else 0;x,y=1.12*r*math.cos(a),.85*r*math.sin(a);z=.16+.72*math.sqrt(max(0,1-(r/1.35)**2))-.10;w=u*(.25+.03*(i%4));e.location=(x+.14*math.sin(u*9+i),y-.12*math.cos(u*7+i*2),lp(.2,z,h));e.rotation_euler=(-.12,0,math.sin(i*1.7)*.8+.35*math.sin(u*11+i));s=(.8+.05*(i%5))*h+.0001;e.scale=(s,)*3;mexe(P,u*55+i*1.3,.06)
        s=lp(-.35,.25,ez(u));d=lp(4.6,5.8,u);mira(c,(d*math.sin(s),-d*math.cos(s),lp(2.4,3.4,u)),(0,0,lp(.8,1.15,u)))
    return q
def livro_aberto(x=0,y=0,s=1):
    e=vazio('lvr');pg=tex('pag',(.62,.48,.28),(.86,.74,.52),(1,1,1),1.6,.8,.12);filho(forma('cp','cubo',tex('couro',(.05,.10,.04),(.10,.22,.10),(1,1,1),9,.5,.5),(0,0,.08),(4.1,2.95,.14),chanfro=.05),e);tin=pm('tt',(.06,.03,.015),.7);alt=lambda a:.17+.26*math.sin(min(1,abs(a)/1.95*1.05)*math.pi)**.7*(1-.35*abs(a)/1.95)
    for l in(-1,1):
        V=[];F=[]
        for i in range(31):
            a=i/30*1.95
            for b in(-1.38,1.38):V.append((l*a,b,alt(a)))
        F=[(2*i,2*i+1,2*i+3,2*i+2) if l<0 else (2*i,2*i+2,2*i+3,2*i+1) for i in range(30)];me=bpy.data.meshes.new('f');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*30);filho(novo('f',me,pg),e)
        for k in range(11):
            w=random.uniform(.75,1.35);V=[];n=14
            for i in range(n):X=l*.28+(0 if l>0 else -w)+w*i/(n-1);Y=1.12-k*.22;V+=[(X,Y-.022,alt(X)+.008),(X,Y+.022,alt(X)+.008)]
            me=bpy.data.meshes.new('t');me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]);filho(novo('t',me,tin),e)
    e.location=(x,y,0);e.scale=(s,)*3;return e
def B2():   # o escritório do Redi
    zera();sala();random.seed(2);livro_aberto(0,-.2,.85);f=vela(-2.35,1.0,1.25);vela(2.7,2.3,1)
    for i,(w,cc) in enumerate(((1.7,((.18,.03,.03),(.38,.08,.05))),(1.55,((.03,.07,.15),(.07,.19,.32))),(1.6,((.15,.10,.02),(.36,.24,.06))),(1.35,((.04,.10,.05),(.10,.24,.12))))):forma('lb','cubo',tex('l%d'%i,*cc,e=8),(1.75,1.9,.2+i*.37),(w,1.2,.34),(0,0,.12*(-1)**i),chanfro=.04);forma('pg','cubo',pm('pgs',(.85,.76,.58),.8),(1.75,1.86,.2+i*.37),(w*.94,1.17,.27),(0,0,.12*(-1)**i))
    lu=vazio('lupa');filho(torno([(.50,-.05),(.58,-.05),(.58,.05),(.50,.05),(.50,-.05)],pm('ou',(.85,.55,.2),.22,1)),lu);filho(forma('cb','cone',tex('cbo',(.12,.05,.02),(.3,.13,.05)),(0,-1.05,0),(.15,.15,1.0),(math.pi/2,0,0)),lu);v=forma('vd','cone',pm('vd',(.95,.98,1),.0,tr=1),(0,0,0),(1.0,1.0,.03));v.visible_shadow=False;filho(v,lu)
    br=pm('br',(1,.66,.18),.4,e=2.4);G=[(forma('b','esfera',br,(0,0,-5),(.05,)*3),random.random(),random.uniform(-1.4,1.4),random.uniform(-1,1)) for _ in range(60)];l=luz((0,-.2,.8),(0,-.2,3),0,1.6,(1,.62,.22));c=camera(50)
    def q(u):
        k=ez((u-.60)/.15);f.scale=(.13,.13,.36*(1+.14*math.sin(u*60)));lu.location=(lp(-1.4,1.25,ez(u/.6)),-.55+.25*math.sin(u*7),1.15-.0*k);lu.rotation_euler=(.12,.10,.5);l.data.energy=130*k
        for o,a,x,y in G:w=(a+u*2)%1;o.location=(x*(1-.2*w)+.12*math.sin(w*9+a*5),y*.8-.2,.4+w*3.0);o.scale=(.065*k*math.sin(math.pi*w)+.0001,)*3
        mira(c,vl((-1.5,-8.2,4.4),(.4,-6.2,4.6),ez(u)),vl((0,.6,1.7),(0,.1,1.25),ez(u)))
    return q
def B3():   # a Ilíada salta do livro
    zera();sala();random.seed(2);livro_aberto(0,0,.95);vela(-2.6,2.4,1.1);bz=tex('bz',(.42,.20,.06),(.85,.50,.18),(1,1,1),5,.25,.12);bz.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.85;oc=pm('oc',(.10,.20,.62),.35);es=vazio('esc');E=torno([(0,.24),(.35,.22),(.75,.12),(.98,0),(1.06,.02),(1.06,-.05),(0,-.05)],bz);filho(E,es)
    for r,mm in((.80,oc),(.46,bz),(.30,oc)):filho(torno([(r-.07,.0),(r-.07,.24*(1-r*r)+.07),(r+.07,.24*(1-r*r)+.05),(r+.07,0)],mm),es)
    filho(forma('u','esfera',bz,(0,0,.24),(.32,.32,.2)),es);el=vazio('elmo');filho(torno([(0,1.55),(.28,1.50),(.52,1.30),(.64,1.0),(.66,.6),(.62,.2),(.60,0),(.66,-.06),(.60,-.06),(.56,.02)],bz),el);pt=pm('pt',(.008,.008,.012),.8)
    for l in(-1,1):filho(forma('ol','esfera',pt,(l*.24,-.56,.78),(.34,.28,.20),(0,l*-.18,l*.35)),el)
    filho(forma('fd','cubo',pt,(0,-.60,.30),(.13,.22,.74),chanfro=.04),el);filho(forma('nz','cubo',bz,(0,-.70,.80),(.10,.10,.42),chanfro=.03),el);cr=pm('cr',(.72,.04,.03),.8)
    for i in range(23):a=lp(-.95,1.75,i/22);filho(forma('cr','cubo',cr,(0,.95*math.sin(a),.78+.98*math.cos(a)),(.13,.13,.46),(-a,0,0),chanfro=.03),el)
    la=vazio('lan');filho(forma('h','cone',tex('hst',(.14,.06,.02),(.34,.16,.06)),(0,0,0),(.08,.08,4.2)),la);filho(forma('p','cone',bz,(0,0,2.35),(.26,.09,.6),r1=.5,r2=0),la);M=[mosca() for _ in range(11)];l=luz((0,0,.9),(0,0,3),130,1.6,(1,.62,.22));c=camera(50)
    def q(u):
        a=back((u-.05)/.13) if u>.05 else 0;b=back((u-.14)/.13) if u>.14 else 0
        es.location=(-.85,-.1,lp(.4,1.75,a)+.05*math.sin(u*14));es.rotation_euler=(1.35,.0,-.28+.1*math.sin(u*9));es.scale=(.92*a+.0001,)*3
        el.location=(.78,.15,lp(.3,1.35,b)+.05*math.sin(u*14+1.5));el.rotation_euler=(0,0,-.35+.25*math.sin(u*7));el.scale=(1.0*b+.0001,)*3;la.location=(-.1,.75,lp(-1,2.0,a));la.rotation_euler=(0,.35,0);la.scale=(a+.0001,)*3
        for i,(e,W) in enumerate(M):
            k=ez((u-.36-i*.02)/.18);t=u*20+i*1.9;e.location=vl((6*(1 if i%2 else -1),-2,4),(1.7*math.cos(t*.8+i),-1.0+.6*math.sin(t),2.2+.85*math.sin(t*.6+i*2)),k);e.rotation_euler=(0,.2*math.sin(t),t*.5+i);e.scale=(1.9,)*3
            for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700+i),(1 if j else -1)*.6)
        s=lp(-.28,.18,ez(u));mira(c,(7.6*math.sin(s),-7.6*math.cos(s),3.3),(0,0,2.25))
    return q
VID=lambda:(lambda m:(m.node_tree.nodes['Principled BSDF'].inputs['IOR'].__setattr__('default_value',1.12),m)[1])(pm('vd',(.93,.98,1),.02,tr=1))
JAR=[(0,.03),(.92,.03),(1.0,.12),(1.0,1.75),(.92,1.95),(.92,2.08),(1.0,2.14)]
def tubo(P,r,mt,fim=.25):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;sp=cu.splines.new('NURBS');sp.points.add(len(P)-1);sp.use_endpoint_u=True;sp.order_u=4;n=len(P)
    for i,(a,p) in enumerate(zip(sp.points,P)):a.co=(*p,1);a.radius=lp(1,fim,max(0,(i/(n-1)-.5)*2))
    cu.materials.append(mt);return novo('t',cu)
def recheio(k):
    e=vazio('rc');ol=pm('ro',(.01,.01,.01),.1)
    if k==0:   # cobra enrolada
        m=tex('cob',(.10,.16,.04),(.42,.46,.14),(1,1,1),7,.3,.3,.5);P=[(.66*(1-i/40)*math.cos(i*.62),.66*(1-i/40)*math.sin(i*.62),.20+.032*i) for i in range(27)];filho(tubo(P[::-1],.13,m,.35),e);h=P[-1];filho(forma('h','esfera',m,(h[0],h[1]-.05,h[2]+.06),(.30,.40,.24)),e);[filho(forma('o','esfera',ol,(h[0]+l*.10,h[1]-.16,h[2]+.12),(.07,)*3),e) for l in(-1,1)]
    elif k==1:   # peixe
        m=tex('px',(.22,.34,.42),(.62,.74,.80),(1,1,1),9,.2,.2,.8);z=.85;filho(forma('p','esfera',m,(0,0,z),(.50,.36,1.25)),e);filho(forma('r','cone',m,(0,0,z-.75),(.62,.10,.42),(0,0,0),r1=.5,r2=.08),e);filho(forma('n','cone',m,(.27,0,z),(.30,.05,.42),(0,.5,0),r1=.5,r2=.1),e);[filho(forma('o','esfera',pm('pb',(.95,.9,.7),.3),(l*.16,-.13,z+.38),(.13,.08,.13)),e) for l in(-1,1)];[filho(forma('o','esfera',ol,(l*.17,-.17,z+.38),(.07,.05,.07)),e) for l in(-1,1)]
    elif k==2:   # enguia
        m=tex('eng',(.05,.075,.045),(.22,.27,.13),(1,1,1),5,.16,.15,.9);P=[(.52*math.cos(i*.75),.42*math.sin(i*.75),.2+.055*i) for i in range(22)];filho(tubo(P[::-1],.12,m,.3),e);h=P[-1];filho(forma('h','esfera',m,(h[0],h[1]-.06,h[2]+.04),(.27,.40,.22)),e);[filho(forma('o','esfera',ol,(h[0]+l*.09,h[1]-.18,h[2]+.09),(.06,)*3),e) for l in(-1,1)]
    else:b=bife();b.location=(0,0,.08);b.scale=(1.15,1.15,1.4);filho(b,e);d=bife();d.location=(.05,.05,.72);d.scale=(.9,.9,1.1);filho(d,e)
    return e
def oito(tampas=False):
    zera();sala();vd=VID();J=[];S=.60;ro=tex('rolha',(.40,.22,.10),(.68,.45,.24),e=14,r=.9);pn=linho()
    for i in range(8):
        lado=1 if i%2 else -1;x=.82*lado;y=1.2;z=.14+(3-i//2)*1.66;o=torno(JAR,vd);o.visible_shadow=False;o.scale=(S,)*3;r=recheio(i//2);r.scale=(S,)*3;t=None
        if tampas and lado>0:t=vazio('tp');filho(forma('r','cone',ro,(0,0,.10),(1.80,1.80,.42),chanfro=.04,r1=.48,r2=.54),t);filho(forma('l','cone',pm('lac',(.65,.05,.04),.35),(0,0,.33),(1.5,1.5,.08),chanfro=.03),t);t.scale=(S,)*3
        J.append((o,r,t,x,y,i,z))
    es=tex('est',(.09,.035,.015),(.25,.11,.045),(.15,1,1),5,.45,.4)
    for k in range(5):forma('pr','cubo',es,(0,1.35,.06+k*1.66),(3.5,1.5,.12),chanfro=.03)
    for x in(-1.78,1.78,0):forma('pr','cubo',es,(x,1.35 if x else 1.95,3.36),(.12,1.5 if x else .1,6.8),chanfro=.03)
    luz((0,-5,3.4),(0,1.3,3.2),170,2,(1,.78,.52));return J,S
def B4():
    J,S=oito();M=[mosca() for _ in range(5)];c=camera(50)
    def q(u):
        for o,r,t,x,y,i,z in J:
            h=back((u-.24-i*.022)/.09) if u>.24+i*.022 else 0;o.location=(x,y,z);o.scale=(S*h+.0001,)*3;g=(u-(.50,.62,.70,.81)[i//2]-.012*(i%2))/.08;g2=max(0,min(1,g));r.location=(x,y-.9*(1-g2),z+.9*(1-g2*g2));r.scale=((S*min(1,g2*3) if g>0 else .0001),)*3
        for i,(e,W) in enumerate(M):
            t=u*22+i*1.4;e.location=(1.3*math.cos(t*.7+i*2),-2.6+.5*math.sin(t),lp(3.6+.9*math.sin(t*.5+i),10,ez((u-.18)/.14)));e.scale=(2.6,)*3;e.rotation_euler=(0,0,t*.6+i)
            for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700+i),(1 if j else -1)*.6)
        s=lp(-.14,.10,ez(u));mira(c,(12.6*math.sin(s),-12.6*math.cos(s),4.9),(0,1,4.55))
    return q
def B5():
    J,S=oito(True);l1=luz((-1.6,-3,4),(-.8,1.2,3.4),0,1.6,(.4,1,.5));l2=luz((1.6,-3,4),(.8,1.2,3.4),0,1.6,(1,.5,.25));c=camera(50)
    def q(u):
        for o,r,t,x,y,i,z in J:
            o.location=r.location=(x,y,z)
            if t:h=(u-.50-.03*(i//2))/.12;k=max(0,min(1,h));t.location=(x,y-1.0*(1-ez(k*1.3)),z+lp(1.9,2.02*S,k*k));t.scale=(S*min(1,max(0,(u-.42)/.06))+.0001,)*3
        l1.data.energy=190*ez((u-.10)/.1)*(1-.6*ez((u-.4)/.1));l2.data.energy=170*ez((u-.6)/.1);mira(c,vl((-1.4,-12.0,4.9),(1.2,-12.0,4.9),ez(u)),(0,1,4.55))
    return q
def B6():   # aberto x fechado
    zera();sala();vd=VID();X=(-1.12,1.12);ro=tex('rolha',(.40,.22,.10),(.68,.45,.24),e=14,r=.9)
    for x in X:o=torno(JAR,vd);o.location=(x,0,0);o.visible_shadow=False;r=recheio(3);r.location=(x,0,0)
    forma('r','cone',ro,(X[1],0,2.14),(1.80,1.80,.42),chanfro=.04,r1=.48,r2=.54);forma('l','cone',pm('lac',(.65,.05,.04),.35),(X[1],0,2.38),(1.5,1.5,.08),chanfro=.03);random.seed(5);L=[(*larva(.9),i*2.399) for i in range(13)];M=[mosca() for _ in range(5)];l1=luz((-1.5,-3.5,4.5),(X[0],0,1),60,1,(.6,1,.5));l2=luz((1.6,-3.5,4.5),(X[1],0,1),20,1,(.5,.7,1));vela(0,2.6,1.2);c=camera(50)
    def q(u):
        for i,(e,P,a) in enumerate(L):
            h=back((u-.12-i*.018)/.1) if u>.12+i*.018 else 0;r=.62*((i+1)/13)**.5;f=i>9;e.location=(X[0]+(1.02*math.sin(i*.9-.5+u*.6) if f else r*math.cos(a)),(-.98 if f else r*math.sin(a)*.8-.1),(1.15+.28*(i-10)+.1*math.sin(u*9+i) if f else 1.12-.35*r)+(-.2*(1-h)));e.rotation_euler=((-1.45 if f else -.15),0,math.sin(i*2.1)*.7+.3*math.sin(u*12+i));e.scale=((.62 if f else .72)*h+.0001,)*3;mexe(P,u*50+i,.06)
        for i,(e,W) in enumerate(M):
            t=u*15+i*1.3;e.location=(X[0]+.9*math.cos(t),.7*math.sin(t)-.2,2.75+.35*math.sin(t*1.7+i));e.rotation_euler=(0,.2,t+math.pi);e.scale=(1.6,)*3
            for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700+i),(1 if j else -1)*.6)
        k=ez((u-.44)/.10);l1.data.energy=lp(150,25,k);l2.data.energy=lp(10,150,k);mira(c,vl((-.9,-10.4,3.5),(.8,-10.0,3.2),ez(u)),(lp(-.25,.25,k),0,1.45))
    return q
def pote_so(tampa):
    zera();sala();vd=VID();o=torno(JAR,vd);o.visible_shadow=False;o.scale=(1.35,)*3;r=recheio(3);r.scale=(1.35,)*3;vela(-2.8,2.2,1.1);vela(2.8,2.2,1.1)
    if tampa:t=vazio('t');filho(forma('r','cone',tex('rolha',(.40,.22,.10),(.68,.45,.24),e=14,r=.9),(0,0,.10),(1.80,1.80,.42),chanfro=.04,r1=.48,r2=.54),t);filho(forma('l','cone',pm('lac',(.65,.05,.04),.35),(0,0,.33),(1.5,1.5,.08),chanfro=.03),t);t.scale=(1.35,)*3;t.location=(0,0,2.02*1.35);return t
AR=lambda n:(lambda m:[forma('ar','esfera',m,(0,0,-5),(.1,)*3) for _ in range(n)])(pm('ar',(.10,.50,1),.15,e=.7))
def B7():   # faltou ar?
    t=pote_so(True);G=AR(46);random.seed(4);R=[(random.random(),random.uniform(0,6.28),random.uniform(.2,1.3)) for _ in G];c=camera(50)
    def q(u):
        for x,(a,f,r) in zip(G,R):
            w=(a+u*1.7)%1;z=lp(5.6,3.28,min(1,w/.5)**1.4);k=max(0,(w-.5)/.5);rr=r+k*1.7;x.location=(rr*math.cos(f),rr*math.sin(f)*.8,z+1.3*k-2.3*k*k);x.scale=(.13*min(1,(1-w)*5),)*3
        t.location=(.012*math.sin(u*160),0,2.727);mira(c,vl((-1.2,-8.6,3.9),(.5,-7.4,3.7),ez(u)),(0,0,2.25))
    return q
def B8():   # o véu: o ar passa, a mosca não
    pote_so(False);G=AR(60);random.seed(4);R=[(random.random(),random.uniform(0,6.28),random.uniform(.05,1.05)) for _ in G];Z=vazio('gz')
    for o in gaze(1.0,24):filho(o,Z)
    P=torno([(1.0,.05),(1.05,0),(1.07,-.15),(1.12,-.42)],linho(),n=110,dob=lambda r,z,a:(r+.05*math.sin(a*19)*(-z)*2.2,z*(1+.25*math.sin(a*4))));P.parent=Z;Z.scale=(1.35,)*3;t=RR.torno([(1.03,-.15),(1.08,-.17),(1.08,-.21),(1.03,-.23)],pm('cd',(.55,.30,.10),.8));t.parent=Z
    ta=vazio('ta');filho(forma('r','cone',tex('rolha',(.40,.22,.10),(.68,.45,.24),e=14,r=.9),(0,0,.10),(1.80,1.80,.42),chanfro=.04,r1=.48,r2=.54),ta);ta.scale=(1.35,)*3;e,W=mosca();e.scale=(4.2,)*3;c=camera(50)
    def q(u):
        k=ez((u-.05)/.17);ta.location=(lp(0,-6,k),0,2.727+2.2*k);ta.rotation_euler=(0,-1.2*k,0);k=ez((u-.24)/.14);Z.location=(0,0,lp(7.5,2.86,k));Z.rotation_euler=(.25*(1-k),.2*(1-k),0);on=ez((u-.44)/.08)
        for x,(a,f,r) in zip(G,R):
            w=(a+u*1.8)%1;z=lp(5.4,.4,w);rr=r*(1.15 if z>2.7 else .95);x.location=(rr*math.cos(f+w),rr*math.sin(f+w)*.8,z);x.scale=(.115*on*min(1,(1-w)*6,w*8)+.0001,)*3
        p=[(.60,(4,-1,5.5)),(.735,(.2,-.5,3.12)),(.79,(.75,-.7,4.0)),(.85,(.1,-.55,3.12)),(.92,(-.7,-.8,3.9)),(1.0,(-.45,-.7,3.6))];q0=p[0][1];pos=Vector(q0)
        for (a,A),(b,B) in zip(p,p[1:]):
            if a<=u<=b:pos=vl(A,B,(u-a)/(b-a))
        if u>1:pos=Vector(p[-1][1])
        e.location=pos;e.rotation_euler=(.3*math.sin(u*40),.2,-.4+.5*math.sin(u*25));e.scale=(4.2*(u>.6)+.0001,)*3
        for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700),(1 if j else -1)*.6)
        s=lp(-.2,.14,ez(u));mira(c,(8.6*math.sin(s),-8.6*math.cos(s),4.4),(0,0,2.35))
    return q
def B9():   # larvas do lado de fora
    zera((.01,.012,.02));b=bife();b.location=(0,.1,-1.25);b.scale=(1.35,1.35,1.2);sum(1 for _ in gaze(1.9,36));luz((-3,-3,4),(0,0,0),250,1.5,(1,.72,.42));luz((3,2,3),(0,0,0),140,1.5,(.45,.6,1));luz((0,0,-.3),(0,0,-1.2),20,.8,(1,.35,.2));M=[mosca() for _ in range(5)];P=[(-.62,.55),(.55,.35),(.05,.95),(-.25,-.05),(.85,.85)];random.seed(3);L=[(*larva(.42,6),random.uniform(-.75,.75),random.uniform(-.75,.55),random.uniform(-2,2),random.random()) for _ in range(13)];c=camera(50)
    def q(u):
        for i,((e,W),(x,y)) in enumerate(zip(M,P)):
            k=ez((u-.14-i*.03)/.16);f=ez((u-.62-i*.02)/.2);e.location=(x+(1-k)*2.4+f*1.5*(1 if i%2 else -1),y,.15+(1-k)*1.7+f*1.6);e.scale=(1.9,)*3;e.rotation_euler=(0,0,i*1.3+.25*math.sin(u*14+i*2))
            for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*(.08+.6*max(1-k,f)*math.sin(u*500)),(1 if j else -1)*.35)
        for i,(e,Q,x,y,r,t) in enumerate(L):
            h=back((u-.50-.25*t)/.09) if u>.50+.25*t else 0;e.location=(x+.12*math.sin(u*8+i),y+.10*math.cos(u*7+i),.09*1);e.rotation_euler=(0,0,.8*math.sin(r)+.4*math.sin(u*10+i));e.scale=(.62*h+.0001,)*3;mexe(Q,u*55+i,.06)
        mira(c,vl((-.5,-3.7,3.4),(.15,-2.7,3.0),ez(u)),(0,.12,0))
    return q
def B10():   # o berçário
    zera();sala();md=tex('mb',(.30,.13,.05),(.62,.34,.15),(1,1,.2),6,.45,.3);C=vazio('berco')
    for x in(-1.25,1.25):
        filho(forma('cb','cubo',md,(x,0,1.05),(.14,1.7,1.5),chanfro=.05),C);filho(forma('ct','cone',md,(x,0,1.80),(1.7,1.7,.14),(0,math.pi/2,0),chanfro=.03),C)
        P=[(x,.95*math.sin(a),.98-.95*math.cos(a)-.0) for a in [lp(-.85,.85,j/12) for j in range(13)]];filho(tubo(P,.08,md,1),C)
    for y in(-.8,.8):
        for z in(.55,1.45):filho(forma('tr','cubo',md,(0,y,z),(2.5,.10,.12),chanfro=.03),C)
        for i in range(8):filho(forma('gr','cone',md,(-1.05+i*.30,y,1.0),(.07,.07,.85)),C)
    filho(forma('cl','cubo',pm('cl',(.92,.90,.84),.9),(0,0,.62),(2.35,1.5,.24),chanfro=.1),C);b=bife();b.location=(0,0,.72);b.scale=(1.45,1.15,1.2);filho(b,C);L=[(*larva(.85),x,y) for x,y in((-.62,-.18),(-.2,-.32),(.25,-.30),(.66,-.15),(-.35,.2),(.35,.2))];[filho(e,C) for e,*_ in L];ar=vazio('mob');filho(forma('h','cone',md,(0,0,4.0),(.06,.06,2.0)),ar)
    for r in(0,math.pi/2):filho(forma('h','cone',md,(0,0,3.45),(.06,.06,1.9),(math.pi/2,0,r)),ar)
    M=[]
    for i in range(4):e,W=mosca();a=i*math.pi/2;e.location=(.92*math.cos(a),.92*math.sin(a),2.85);e.scale=(2.3,)*3;filho(e,ar);filho(forma('f','cone',pm('fi',(.8,.75,.6),.8),(.92*math.cos(a),.92*math.sin(a),3.15),(.014,.014,.6)),ar)
    luz((0,-2.5,5),(0,0,1),160,1.5,(1,.75,.5));vela(-2.9,2.2,1.1);c=camera(50)
    def q(u):
        C.rotation_euler=(.12*math.sin(u*15),0,0);ar.rotation_euler=(0,0,u*3.2);k=ez((u-.44)/.16);
        for i,(e,P,x,y) in enumerate(L):h=back((u-.60-i*.02)/.1) if u>.60+i*.02 else 0;e.location=(x,y,1.12);e.rotation_euler=(-.35,0,.25*math.sin(u*16+i));e.scale=(.85*h+.0001,)*3;mexe(P,u*50+i)
        s=lp(-.45,.12,ez(u));d=lp(6.0,8.4,k);mira(c,(d*math.sin(s),-d*math.cos(s),lp(2.6,3.7,k)),(0,0,lp(1.0,2.05,k)))
    return q
def B11():   # o açougue
    zera();sala();forma('vg','cone',tex('vg',(.08,.035,.015),(.22,.10,.04)),(0,.6,5.0),(.26,.26,14),(0,math.pi/2,0));car=tex('car',(.38,.04,.03),(.70,.17,.12),(1,1,1),3,.3,.4,.5);gd=pm('gd',(.90,.80,.64),.45);os_=pm('os',(.93,.88,.76),.5);fe=pm('fe',(.55,.56,.58),.28,1);PR=[(0,.0),(.42,.05),(.70,.35),(.76,.75),(.60,1.2),(.36,1.6),(.18,1.9),(0,1.95)];K=[]
    for i,x in enumerate((-1.75,0,1.75)):
        e=vazio('pr');o=torno(PR,car,dob=lambda r,z,a:(r*(1+.08*math.sin(a*2+i)+.05*noise.noise((math.cos(a)*2,math.sin(a)*2,z*2+i))),z));filho(o,e);filho(torno([(.10,.02),(.44,.03),(.60,.16),(.45,.10),(.1,.06)],gd),e);filho(forma('o','cone',os_,(0,0,2.05),(.17,.17,.6)),e);filho(forma('o','esfera',os_,(.06,0,2.36),(.24,.2,.2)),e);filho(tubo([(0,0,2.3),(.22,0,2.45),(.1,0,2.75),(0,0,2.9),(0,0,3.2)],.03,fe,1),e);e.location=(x,.5,1.7);p=torno([(.10,2.15),(.30,1.98),(.52,1.6),(.74,1.2),(.88,.8),(.92,.35),(.95,-.05),(.98,-.28)],linho(),n=130,dob=lambda r,z,a:(r+.07*math.sin(a*9+i)*max(0,(1.9-z)/2),z+.10*math.sin(a*4+i)*max(0,(1.2-z))));p.modifiers.new('s','SOLIDIFY').thickness=.03;p.parent=e;K.append((e,p,i))
    cu=vazio('cut');filho(forma('l','cubo',fe,(0,0,.55),(1.25,.05,.75),chanfro=.02),cu);filho(forma('c','cone',tex('cc',(.1,.04,.02),(.3,.13,.05)),(.98,0,.75),(.15,.15,.85),(0,math.pi/2,0)),cu);forma('cepo','cone',tex('cepo',(.28,.14,.06),(.55,.32,.15),(1,1,.2)),(1.2,-1.5,.35),(1.9,1.9,.7),chanfro=.04);cu.location=(1.1,-1.5,.42);cu.rotation_euler=(.1,.15,.3);M=[mosca() for _ in range(5)];c=camera(50)
    def q(u):
        for e,p,i in K:
            e.rotation_euler=(0,.05*math.sin(u*9+i*1.4),0);h=(u-(.36,.42,.39)[i])/.13;k=ez(h);p.location=(0,0,lp(4.5,0,k));p.scale=(1,1,1) if h>0 else (.0001,)*3
        for i,(e,W) in enumerate(M):
            t=u*14+i*1.5;f=ez((u-.5)/.2);e.location=(2.0*math.cos(t*.6+i)*(1+f*.3),-1.0+.6*math.sin(t)-f,2.9+.8*math.sin(t*.7+i*2));e.rotation_euler=(0,.2,t*.6+i);e.scale=(2.1,)*3
            for j,w in enumerate(W):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700+i),(1 if j else -1)*.6)
        s=lp(-.25,.16,ez(u));mira(c,(9.4*math.sin(s),-9.4*math.cos(s),2.9),(0,0,2.25))
    return q
def B12():   # dentro da gota
    zera((.006,.05,.06));luz((-4,-4,6),(0,0,0),420,3,(.7,1,.9));luz((5,-2,-3),(0,0,0),300,3,(.2,.6,1));luz((0,6,2),(0,0,0),900,4,(.25,1,.75));random.seed(11);B=[];c=camera(45)
    vs=lambda n,k,e:(lambda m:(m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].__setattr__('default_value',.8),m)[1])(pm(n,k,.22,e=e));MT=[vs('v1',(.15,.75,.30),.12),vs('v2',(.95,.45,.12),.12),vs('v3',(.20,.55,.95),.15),vs('v4',(.95,.75,.20),.12)];nu=vs('nu',(.05,.30,.22),.05)
    for i in range(42):
        e=vazio('mi');t=i%4;m=MT[t]
        if t==0:
            filho(forma('c','esfera',m,(0,0,0),(.62,1.35,.55)),e);[filho(forma('n','esfera',nu,(x,-.22,z),(.2,.2,.2)),e) for x,z in((0,.18),)]
            for j in range(26):a=j*2*math.pi/26;filho(forma('cl','cone',m,(.36*math.sin(a),.74*math.cos(a),0),(.02,.02,.30),(math.pi/2,0,-a+math.pi),r1=.5,r2=.1),e)
        elif t==1:filho(forma('c','esfera',m,(0,.22,0),(.34,)*3),e);filho(forma('c','esfera',m,(0,-.22,0),(.34,)*3),e);filho(forma('c','cone',m,(0,0,0),(.34,.34,.44),(math.pi/2,0,0)),e)
        elif t==2:filho(tubo([(.13*math.cos(j*1.1),-.7+j*.1,.13*math.sin(j*1.1)) for j in range(15)],.075,m,.8),e)
        else:[filho(forma('c','esfera',m,(.26*k,.05*math.sin(k*2),0),(.30,)*3),e) for k in range(-2,3)]
        y=random.uniform(-1.5,7);B.append((e,random.uniform(-1,1)*(1.3+.28*(y+4)),y,random.uniform(-1,1)*(2.0+.45*(y+4)),random.uniform(0,6.28),random.uniform(.5,1)))
    bo=pm('bo',(.6,1,.9),.05,tr=.8);G=[(forma('b','esfera',bo,(0,0,0),(random.uniform(.08,.3),)*3),random.uniform(-3,3),random.uniform(-1,6),random.random()) for _ in range(24)]
    def q(u):
        for i,(e,x,y,z,a,s) in enumerate(B):k=back((u-.08-(i%14)*.022)/.12) if u>.08+(i%14)*.022 else 0;e.location=(x+.5*math.sin(u*5+a),y,z+.4*math.cos(u*4+a*2));e.rotation_euler=(u*2+a,.6*math.sin(u*7+a),a+u*1.6);e.scale=(s*k+.0001,)*3
        for o,x,y,w in G:o.location=(x+.1*math.sin(u*20+w*9),y,-4+((w+u*.7)%1)*8)
        mira(c,vl((0,-9,.4),(.3,-5.6,0),ez(u)),(0,2,0))
    return q
def B13():   # o pescoço de vidro e a placa
    zera();sala();vd=VID();F=vazio('fr');b=torno([(0,.03),(.7,.05),(1.0,.35),(1.08,.75),(.95,1.2),(.6,1.55),(.27,1.75),(.2,1.9)],vd);b.modifiers.new('s','SUBSURF').render_levels=1;b.visible_shadow=False;filho(b,F);lq=torno([(0,.08),(.66,.10),(.94,.37),(1.02,.75),(.99,.88),(0,.88)],pm('cal',(1,.50,.06),.1,e=.45,tr=.4));filho(lq,F);P=[(0,0,1.8),(0,0,2.3),(.12,0,2.85),(.65,0,3.0),(1.0,0,2.55),(1.0,0,2.05),(1.35,0,1.75),(1.75,0,2.0),(1.9,0,2.45)];n=tubo(P,.17,vd,.55);n.visible_shadow=False;filho(n,F);br=tubo(P,.05,pm('brl',(1,.62,.15),.3,e=2.2),.6);filho(br,F);l=luz((1.2,1.2,2.2),(0,0,1.2),60,1,(1,.6,.2));vela(-2.9,2.2,1.1);md=tex('mo',(.12,.045,.02),(.30,.13,.05),(1,.2,1),6,.5,.5);forma('ds','cone',pm('ds',(.99,.93,.84),.5,e=.22),(0,1.9,7.2),(2.3,2.3,.12),(math.pi/2,0,0));forma('dm','cone',md,(0,2.0,7.2),(2.62,2.62,.16),(math.pi/2,0,0));luz((0,-3,9),(0,1.9,7.1),140,1.5,(1,.85,.6))
    for x in(-.75,.75):forma('cd','cone',pm('cr',(.4,.25,.1),.8),(x,2.02,9.85),(.05,.05,3.4))
    c=camera(48);S=bpy.data.curves[br.data.name];S.bevel_factor_mapping_end='SPLINE'
    def q(u):
        S.bevel_factor_end=max(.01,ez((u-.18)/.16));F.location=(-.45,0,0);F.rotation_euler=(0,0,.25*math.sin(u*6));k=ez((u-.60)/.14);s=lp(-.22,.16,ez(u/.6));mira(c,vl((8.6*math.sin(s),-8.6*math.cos(s),2.6),(0,-5.6,6.4),k),vl((0,0,2.15),(0,1.9,6.4),k));grava_esp(u,c,(0,1.83,7.2),1.15)
    return q
if __name__=='__main__':
    i=sys.argv[1];q=globals()['B'+i]()
    G=i in('4','5','6','7','8','13')
    if sys.argv[2]=='t':
        cena(270,480,8);S=bpy.context.scene;S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12
        for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/m{i}_{u}.jpg')
    else:
        N=int(sys.argv[3]);S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4 if G else 3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4 if G else 2;os.makedirs(PY+'qm/'+i,exist_ok=True)
        for f in range(N):
            q(f/(N-1))
            if os.path.exists(PY+f'qm/{i}/{f:03d}.jpg'):continue
            foto(f'qm/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'espm.json','w'))
