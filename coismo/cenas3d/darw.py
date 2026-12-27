import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from past import *
import rato as RR
from rato import texto
ESP=RR.ESP
NE=(.0001,)*3
def ruido_terra():return tex('terra2',(.05,.032,.025),(.20,.12,.075),e=4,r=.85,bump=.9)
def estrelas(n=110,y=17,z0=3,z1=17,x=9):
    es=pm('es',(1,1,1),.5,e=4)
    for _ in range(n):forma('e','esfera',es,(random.uniform(-x,x),y,random.uniform(z0,z1)),(random.uniform(.03,.08),)*3)
def lago(cor=(.02,.55,.50),e=.38,ceu=(.05,.045,.10),est=True):
    zera(ceu,1.2);tr=ruido_terra();g=forma('ch','grade',tr,n=200)
    def al(x,y):r=math.hypot(x/1.5,(y-.6)/1.25);return .30*noise.noise((x*.8,y*.8,2))+.10*noise.noise((x*3,y*3,5))+(-.75*math.exp(-(r/1.25)**4))+.30*math.exp(-((r-1.62)/.35)**2)+max(0,y-5)*.35*(1+noise.noise((x*.5,y*.3,8)))
    for v in g.data.vertices:x,y=v.co.x*22,v.co.y*22+4;v.co=(x,y,al(x,y))
    ag=pm('agua',cor,.04,e=e);forma('ag','cone',ag,(0,.6,-.16),(4.6,4.0,.02));random.seed(2)
    for i in range(16):a=i*2*math.pi/16+random.uniform(-.1,.1);r=random.uniform(2.05,2.5);o=grao(random.uniform(.5,1.05),i);o.data.materials[0]=tr;o.location=(r*math.cos(a)*1.05,.6+r*math.sin(a)*.85,random.uniform(0,.15))
    luz((-5,-3,5),(0,.6,0),420,2,(1,.55,.25));luz((5,-1,4),(0,.6,0),260,2,(.35,.45,1));luz((0,1.2,.5),(0,1,3),60,2,(.1,1,.85))
    if est:random.seed(5);estrelas()
    return ag
def nevoa(V,u,k=1,h=2.6):
    for o,a,t in V:w=(a+u*1.6)%1;o.location=(1.4*math.cos(t*3+a*5),.6+1.0*math.sin(t*2),-.1+w*h);o.scale=((.4+1.0*w)*math.sin(math.pi*w)*k+.0001,)*3
def bocao(cor=(.18,.75,.30),s=1,babador=False):
    e=vazio('bc');m=pm('bc%d'%int(cor[0]*99+cor[2]*999),cor,.25,e=.12);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.7;filho(forma('c','esfera',m,(0,0,0),(1.5,1.3,1.35)),e);[filho(forma('p','cone',m,(.80*math.sin(a),0,.74*math.cos(a)),(.09,.09,.34),(0,a,0)),e) for a in [j*math.pi/7 for j in range(14)]]
    b=vazio('boca');b.parent=e;b.location=(0,-.56,-.14);filho(forma('d','esfera',pm('bd',(.05,.005,.01),.5),(0,0,0),(.92,.34,.62)),b);filho(forma('l','esfera',pm('bl_',(.95,.25,.28),.35),(0,-.09,-.17),(.50,.22,.22)),b);dt=pm('dt',(1,1,1),.3,e=.5);[filho(forma('t','cubo',dt,(x,-.13,.20-.25*x*x),(.13,.08,.14),chanfro=.02),b) for x in(-.24,-.08,.08,.24)]
    olhos(e,0,-.55,.36,.22,2.0)
    if babador:g=pm('gu',(.96,.96,.98),.8,e=.15);filho(forma('g','cubo',g,(0,-.62,-.60),(.62,.05,.62),(0,math.pi/4,0),chanfro=.02),e);v=pm('gv',(.85,.10,.08),.6);[filho(forma('g','esfera',v,(x,-.65,z),(.09,.03,.09)),e) for x,z in((0,-.42),(-.17,-.6),(.17,-.6),(0,-.8))]
    e.scale=(s,)*3;return e,b
def raio(a,b,sd=1,n=9,amp=.22,r=.045):
    random.seed(sd);a,b=Vector(a),Vector(b);P=[a.lerp(b,i/n)+(Vector((random.uniform(-1,1),random.uniform(-.4,.4),random.uniform(-.3,.3)))*amp if 0<i<n else Vector()) for i in range(n+1)];cu=bpy.data.curves.new('r','CURVE');cu.dimensions='3D';cu.bevel_depth=r;sp=cu.splines.new('POLY');sp.points.add(n)
    for q,p in zip(sp.points,P):q.co=(*p,1)
    cu.materials.append(pm('raio',(.65,.80,1),.4,e=14));return novo('r',cu)
def pena(s=1):
    e=vazio('pena');br=pm('pn',(.93,.92,.88),.7,e=.06);filho(tubo([(0,0,0),(.05,0,.8),(.22,0,1.7),(.6,0,2.6)],.035,pm('ql',(.75,.62,.40),.5),.5),e)
    for i in range(11):t=i/10;x=.10+.50*t*t;z=.95+1.65*t;w=.50*math.sin(math.pi*(.18+.75*t));[filho(forma('b','esfera',br,(x+l*w*.45,0,z+.05),(w,.035,.30),(0,l*.5+.25,0)),e) for l in(-1,1)]
    e.scale=(s,)*3;return e
def carta(w=2.5,h=3.3,n=11):
    e=vazio('ct');pp=tex('pag',(.62,.48,.28),(.86,.74,.52),(1,1,1),1.6,.8,.12);filho(forma('p','cubo',pp,(0,0,.03),(w,h,.03)),e);t=pm('tt',(.05,.025,.02),.6);L=[];random.seed(3)
    for k in range(n):
        q=random.uniform(.70,1)*(w-.5) if k<n-1 else .9;m=26;V=[]
        for i in range(m):x=-w/2+.25+q*i/(m-1);y=h/2-.40-k*(h-.7)/n+.035*math.sin(i*1.9+k)*random.uniform(.4,1.3);V+=[(x,y-.02,.052),(x,y+.02,.052)]
        me=bpy.data.meshes.new('l');me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(m-1)]);o=novo('l',me,t);filho(o,e);L.append((o,x,y,-w/2+.25))
    return e,L
def E0():   # a poça de rua: nasceu, comeram
    zera((.10,.13,.20),1.1);random.seed(4);pr=[tex('pr%d'%i,(.10+.02*i,.10,.11),(.27+.03*i,.26,.27),e=6,r=.7,bump=.6,coat=.3) for i in range(3)]
    for y in range(-6,12):
        for x in range(-6,7):
            X=x*.95+(.47 if y%2 else 0);Y=y*.78;d=math.hypot(X/2.3,(Y-.2)/1.75);forma('p','esfera',random.choice(pr),(X,Y,-.20-(.42 if d<1 else .42*max(0,1.25-d)/.25)),(1.0+random.uniform(-.06,.06),.84,.62),(0,0,random.uniform(-.15,.15)))
    ag=pm('poca',(.06,.22,.34),.03,e=.12);ag.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;forma('a','cone',ag,(0,.2,-.17),(4.7,3.6,.02));luz((-4,-4,6),(0,0,0),460,2.5,(1,.80,.55));luz((4,3,5),(0,0,0),420,2.5,(.45,.62,1));random.seed(7);jn=pm('jan',(1,.70,.28),.5,e=2.2);md=pm('mdj',(.12,.06,.03),.7)
    for i,(x,w,h) in enumerate(((-4.6,2.9,8.5),(-1.6,2.9,10.5),(1.35,2.8,9.0),(4.3,2.9,11.0))):
        forma('cs','cubo',tex('cs%d'%i,((.22,.10,.07),(.10,.13,.20),(.24,.17,.08),(.09,.16,.15))[i],((.40,.20,.14),(.20,.26,.38),(.44,.33,.17),(.18,.30,.28))[i],e=5,r=.9),(x,8.6,h/2-.6),(w,1,h),chanfro=.05)
        for z in(1.7,3.9,6.1):
            for d in(-.65,.65):
                if random.random()<.72:forma('m','cubo',md,(x+d,8.08,z),(.86,.10,1.26),chanfro=.02);[forma('j','cubo',jn,(x+d+a,8.02,z+b),(.32,.06,.50)) for a in(-.18,.18) for b in(-.28,.28)]
    v=vazio('v');filho(forma('c','esfera',pm('vid',(1,.62,.10),.25,e=.55),(0,0,0),(.66,)*3),v);olhos(v,0,-.29,.05,.13,1.1);l=luz((0,-.8,1.2),(0,.2,0),0,.6,(1,.75,.3));e,b=bocao(s=1.25);G=poeira(26,.07,4);gm=pm('gt',(.35,.65,.95),.1,e=.6)
    for o in G:o.data.materials[0]=gm
    c=camera(50)
    def q(u):
        h=back((u-.12)/.09) if u>.12 else 0;eat=ez((u-.80)/.035);v.location=(0,0,lp(-.4,.62,h)+.05*math.sin(u*40));v.scale=((h*(1-eat))+.0001,)*3;v.rotation_euler=(0,.12*math.sin(u*28),0);l.data.energy=50*h*(1-eat)
        k=max(0,min(1,(u-.70)/.12));p=vl((2.3,1.1,-1.3),(.05,.15,.55),k);p.z+=2.2*math.sin(math.pi*k)*(1-.4*k);sq=.14*math.exp(-(u-.82)*22)*math.sin((u-.82)*110) if u>.82 else 0;e.location=p;e.scale=(1.25*(1+sq)*(k>0)+.0001,1.25*(k>0)+.0001,1.25*(1-sq)*(k>0)+.0001);e.rotation_euler=(0,.35*(1-k),0);op=1.5*ez((u-.71)/.05)*(1-ez((u-.815)/.02));mast=.28+.16*max(0,math.sin((u-.84)*95)) if u>.84 else 0;b.scale=(1,1,max(.16,op,mast))
        for i,o in enumerate(G):
            t0=.70 if i%2 else .815;w=(u-t0)/.13;a=i*2.4
            if 0<w<1:o.location=(( .9 if i%2 else 0)*.8+(.5+1.5*w)*math.cos(a),.3+(.4+1.1*w)*math.sin(a),-.1+3.6*w*(1-w)*(1+.2*(i%3)));o.scale=(.10*(1-w)+.0001,)*3
            else:o.scale=NE
        k=ez((u-.05)/.25);z=ez((u-.68)/.1);mira(c,vl((-1.2,-8.4,4.6),(.3,-6.2,2.9),k)+Vector((0,-.9,.25))*z,vl((0,.4,.9),(0,.1,.75),k))
    return q
def mesa():zera();sala();vela(-2.7,2.1,1.2);t=torno([(0,.02),(.36,.02),(.42,.15),(.38,.45),(.20,.55),(.20,.66),(.16,.66),(.16,.5),(0,.5)],pm('tin',(.02,.03,.10),.08,e=.02));t.location=(2.3,1.2,0);return t
def E1():   # a carta e o lacre
    mesa();ct,L=carta();ct.rotation_euler=(0,0,.10);pn=pena(1.05);ev=vazio('ev');pp=tex('pag2',(.66,.52,.32),(.90,.78,.56),(1,1,1),1.6,.8,.12);filho(forma('p','cubo',pp,(0,0,.06),(3.1,2.0,.07),chanfro=.02),ev);dk=pm('ln',(.35,.22,.10),.8)
    for x0,y0,x1,y1 in((-1.55,1.0,0,-.12),(1.55,1.0,0,-.12)):a=math.atan2(y1-y0,x1-x0);d=math.hypot(x1-x0,y1-y0);filho(forma('l','cubo',dk,((x0+x1)/2,(y0+y1)/2,.10),(d,.03,.012),(0,0,a)),ev)
    lc=vazio('lc');vm=pm('lcr',(.62,.02,.02),.22,e=.05);filho(torno([(0,0),(.34,.0),(.40,.05),(.37,.11),(.27,.12),(.25,.09),(0,.09)],vm,dob=lambda r,z,a:(r*(1+.07*math.sin(a*5)+.04*math.sin(a*9)),z)),lc);filho(forma('i','cubo',vm,(0,0,.12),(.07,.26,.05),chanfro=.01),lc);filho(forma('i','cubo',vm,(0,0,.12),(.24,.07,.05),chanfro=.01),lc);lc.parent=ev;c=camera(50)
    def q(u):
        w=u/.50*len(L);k=ez((u-.55)/.10)
        for i,(o,x1,y,x0) in enumerate(L):f=max(.0001,min(1,w-i));o.scale=(f,1,1);o.location=(x0*(1-f),0,0)
        i=min(len(L)-1,int(w));f=min(1,w-i);o,x1,y,x0=L[i];p=Matrix.Rotation(.10,3,'Z')@Vector((lp(x0,x1,f),y,.06+.03*abs(math.sin(u*160))));pn.location=p+Vector((5*k,0,3*k));pn.rotation_euler=(-.35,.25+.08*math.sin(u*130),.2)
        ct.scale=(1,max(.0001,1-ez((u-.55)/.07)),1);h=back((u-.60)/.09) if u>.60 else 0;ev.scale=(h+.0001,)*3;ev.location=(0,-.1,.0);ev.rotation_euler=(.0,0,.10-.16*ez((u-.6)/.2));t=max(0,min(1,(u-.755)/.045));lc.location=(0,-.10,.10+2.6*(1-t*t));lc.scale=(1,)*3 if t>0 else NE
        k=ez((u-.52)/.18);sh=.05*math.exp(-abs(u-.80)*60)*math.sin(u*400) if u>.8 else 0;mira(c,vl((-1.4,-5.8,6.4),(.5,-4.6,5.8),k)+Vector((0,0,sh)),vl((.1,.35,.4),(0,.15,.35),k))
    return q
def E2():   # a árvore cresce; a raiz está vazia
    zera();sala();random.seed(2);livro_aberto(0,-.3,.95);vela(-2.9,2.3,1.1);cs=tex('tr',(.10,.045,.018),(.28,.14,.06),(1,1,.25),6,.8,.6);R=[];C=[(.25,.75,.25),(1,.55,.10),(.20,.55,1),(.95,.25,.45),(1,.82,.20),(.60,.35,.95)];M=[pm('fr%d'%i,c_,.3,e=.25) for i,c_ in enumerate(C)]
    def ramo(p,d,l,r,t,n):
        P=[p];a=d.copy()
        for i in range(5):a=(a+Vector((random.uniform(-.22,.22),random.uniform(-.12,.12),.08))).normalized();P.append(P[-1]+a*l/5)
        o=tubo(cat(P,4),r,cs,.55);o.data.bevel_factor_mapping_end='SPLINE';R.append((o,t,.10))
        if n==0:
            f=vazio('f');f.location=P[-1];b=forma('b','esfera',M[len(R)%6],(0,0,0),(.42,.40,.42));filho(b,f);olhos(f,0,-.18,.04,.08,.75);R.append((f,t+.09,0));return
        for s in(-1,1):ramo(P[-1],(a+Vector((s*random.uniform(.55,.85),random.uniform(-.2,.2),.1))).normalized(),l*.72,r*.62,t+.065,n-1)
    ramo(Vector((0,-.3,.35)),Vector((0,0,1)),1.55,.17,.05,3);rz=pm('rz',(1,.70,.18),.4,e=3.5);an=vazio('an')
    for i in range(18):a=i*2*math.pi/18;filho(forma('d','esfera',rz,(.40*math.cos(a),0,.40*math.sin(a)),(.075,)*3),an)
    i_=texto('?',rz,.62,.10);i_.parent=an;i_.location=(0,0,-.02);i_.rotation_euler=(math.pi/2,0,0);an.location=(0,-1.0,.92);c=camera(50)
    def q(u):
        for o,t,d in R:
            if d:o.data.bevel_factor_end=max(.0001,ez((u-t)/d));o.scale=(1,)*3 if u>t else NE
            else:o.scale=((back((u-t)/.06) if u>t else 0)+.0001,)*3;o.rotation_euler=(0,.12*math.sin(u*30+t*90),0)
        h=back((u-.56)/.09) if u>.56 else 0;an.scale=(h+.0001,)*3;an.rotation_euler=(0,u*2.5,0);i_.rotation_euler=(math.pi/2,-u*2.5,0) if 0 else (math.pi/2,0,0);an.rotation_euler=(0,.10*math.sin(u*20),0);k=ez((u-.46)/.16);s=lp(-.25,.10,ez(u));mira(c,vl((9.6*math.sin(s),-9.6*math.cos(s),3.6),(.1,-5.6,1.9),k),vl((0,-.3,2.75),(0,-.6,1.25),k))
    return q
def bolinha(sd):o=torno([(0,-.5)]+[(.5*math.sin(a),-.5*math.cos(a)) for a in [j*math.pi/20 for j in range(1,20)]]+[(0,.5)],pm('pb_',(.93,.88,.74),.85,e=.05),n=44,dob=lambda r,z,a:(r*(1+.55*abs(noise.noise((math.cos(a)*r*7+sd,math.sin(a)*r*7,z*7)))-.12),z*(1+.35*noise.noise((math.cos(a)*r*5,sd,math.sin(a)*r*5)))));o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));return o
def E3():   # bobagem: papel no cesto
    mesa();cs=tex('vim',(.24,.12,.04),(.60,.36,.16),(1,1,6),9,.8,.8);ce=vazio('ce');filho(torno([(0,.05),(.85,.05),(.95,.2),(1.12,1.0),(1.22,1.75),(1.30,1.80),(1.30,1.90),(1.20,1.92),(1.12,1.75),(1.0,1.0),(.80,.15),(0,.15)],cs,dob=lambda r,z,a:(r*(1+.02*math.sin(a*30+z*18)),z)),ce);ce.location=(.35,.2,0);random.seed(3);B=[]
    for i in range(12):o=bolinha(i*1.7);B.append((o,.10+i*.066,random.uniform(-.55,.55),random.uniform(-.45,.45),1.55+.10*(i//3)+random.uniform(0,.2),random.uniform(0,6)))
    c=camera(50)
    def q(u):
        for o,t,x,y,z,a in B:
            k=max(0,min(1,(u-t)/.15));A=Vector((-3.6,-2.6,2.4));Z=Vector((.35+x,.2+y,z)) if t<.8 else Vector((1.9,-1.0,.3));p=A.lerp(Z,k);p.z+=2.4*4*k*(1-k)*.55;o.location=p;o.rotation_euler=(a+9*(1-k),a+7*(1-k),a);o.scale=(.72 if k>0 else .0001,)*3
        sh=sum(.05*math.exp(-(u-t-.15)*40)*math.sin((u-t-.15)*170) for o,t,*_ in B if u>t+.15);ce.rotation_euler=(0,sh,0);s=lp(-.22,.14,ez(u));mira(c,(7.6*math.sin(s),-7.6*math.cos(s),4.3),(.15,0,1.55))
    return q
def E4():   # a pergunta persegue: 1863 -> 1871
    mesa();md=tex('blc',(.30,.15,.06),(.62,.36,.17),(1,1,.3),6,.5,.35);tt=pm('nb',(1,.82,.30),.35,e=.7);D=[];it=pm('itr',(1,.42,.05),.25,e=.45)
    for i,ch in enumerate('1863'):
        for k,x in enumerate((ch,'1871'[i])):
            e=vazio('d');filho(forma('b','cubo',md,(0,0,.42),(.84,.6,.84),chanfro=.06),e);t=texto(x,tt,.70,.05);t.parent=e;t.location=(0,-.32,.42-.0);t.rotation_euler=(math.pi/2,0,0);e.location=((i-1.5)*.92,1.0,0);D.append((e,k,i))
    I=vazio('I');q_=texto('?',it,1.9,.22);q_.parent=I;q_.rotation_euler=(math.pi/2,0,0);q_.location=(0,0,.95);l=luz((0,-1.5,2.5),(0,0,.8),70,.6,(1,.6,.2));ct,L=carta(1.7,2.0,7);ct.location=(1.0,-1.35,0);ct.rotation_euler=(0,0,-.15);c=camera(50)
    def q(u):
        k=ez((u-.44)/.10)
        for e,m,i in D:a=max(0,min(1,(u-.42-i*.02)/.10)) if i>1 else (0 if m==0 else -1);e.rotation_euler=(0,0,0);v=(1 if (m==0)==(a<.5) else 0) if i>1 else (m==0);r=(a if a<.5 else 1-a)*2 if i>1 else 0;e.scale=((1-r*.9)*v+.0001,v+.0001,v+.0001)
        n=5;w=max(0,min(1,(u-.03)/.72))*n;j=min(n-1,int(w));f=w-j if w<n else 1;X=lp(-2.0,1.0,(j+ez(f))/n);z=1.0*4*f*(1-f);sq=1-.16*math.exp(-f*9)-.10*math.exp(-(1-f)*9) if w<n else 1;g=ez(f) if j==n-1 else 0;X=lp(X,1.36,g);I.location=(X,lp(-1.0,1.0,g),lp(.06,.56,g)+z*.8);I.scale=(1/sq**.5,1/sq**.5,sq);I.rotation_euler=(0,.18*math.sin(u*24),0);l.location.x=X;s=lp(-.16,.14,ez(u));w=(u-.70)/.24*len(L)
        for i,(o,x1,y,x0) in enumerate(L):f=max(.0001,min(1,w-i));o.scale=(f,1,1);o.location=(x0*(1-f),0,0)
        mira(c,(9.0*math.sin(s),-9.0*math.cos(s),3.9),(.05,0,1.55))
    return q
def E5():   # o grande SE
    zera((.012,.012,.03));random.seed(3);estrelas(150,12,-8,12,10);m=pm('se',(1,.45,.04),.22,e=.12);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8;e=vazio('S');t=texto('SE',m,2.0,.42);t.parent=e;t.rotation_euler=(math.pi/2,0,0);ch=forma('c','cone',pm('ps',(.02,.02,.04),.15),(0,2,-.05),(30,30,.1));luz((-4,-6,6),(0,0,1.5),520,2,(1,.85,.65));luz((5,-3,3),(0,0,1.5),300,2,(.3,.5,1));luz((0,5,4),(0,0,1.5),500,2,(1,.4,.15));br=pm('pt_',(1,.75,.25),.4,e=4);G=[(forma('p','esfera',br,(0,0,-9),(.05,)*3),random.uniform(0,6.28),random.uniform(1.5,4.5),random.random()) for _ in range(60)];pg=pena(.8);c=camera(50)
    def q(u):
        a=back((u-.38)/.08) if u>.38 else 0;b=ez((u-.60)/.27);s=a*lp(.42,1.42,b);e.scale=(s+.0001,)*3;e.location=(0,0,lp(1.4,.95,b)+.04*math.sin(u*16));e.rotation_euler=(.10*b,0,.22*math.sin(u*9)*(1-.5*b))
        k=ez((u-.30)/.08);pg.location=(-1.2+2.4*u/.33,0,1.05+.08*abs(math.sin(u*70)));pg.scale=(.8*(1-k)+.0001,)*3
        for o,f,r,w in G:x=ez((u-.80)/.06);o.location=(r*x*math.cos(f+u),-.5+.3*math.sin(f*3),1.9+r*x*math.sin(f+u));o.scale=(.07*x*(1+.5*math.sin(u*60+w*9))+.0001,)*3
        sh=.07*math.exp(-abs(u-.84)*30)*math.sin(u*300) if u>.84 else 0;mira(c,(lp(-1.2,.6,ez(u)),-9.2,2.6+sh),(0,0,1.9))
    return q
def E6():   # os ingredientes do laguinho
    ag=lago();V=vapor(26,4);B=bolhas(30,6);random.seed(8);cr=pm('sal',(.92,.96,1),.08,e=.35,tr=.3);S=[(forma('s','cubo',cr,(0,0,-9),(.2,)*3,chanfro=.01),random.uniform(-1.3,1.3),random.uniform(-.2,1.5),random.random()*.06,random.uniform(0,6),random.uniform(.16,.34)) for _ in range(18)];sl=vazio('sl');filho(forma('s','esfera',pm('sol',(1,.75,.20),.5,e=5),(0,0,0),(1.5,.3,1.5)),sl);sl.location=(1.9,12,6.6);fx=pm('fx',(1,.74,.28),1,e=1.1,al=.055);F=[forma('f','cone',fx,(0,0,0),(1,1,1),r1=.5,r2=.12) for _ in range(3)]
    for i,o in enumerate(F):A=Vector((1.6,6.5,6.2));Z=Vector((-.9+.9*i,.6,-.1));o.location=(A+Z)/2;o.rotation_euler=(A-Z).to_track_quat('Z','Y').to_euler();o['d']=(A-Z).length
    lz=luz((2.5,4,7),(0,.6,0),0,1.5,(1,.80,.40));q_=luz((0,.6,-.05),(0,.6,3),0,2,(1,.28,.04));b=ag.node_tree.nodes['Principled BSDF'];R=[raio((-.8+.5*i,1.6,8.5),(-.3+.35*i,.7,-.1),i+3,13,.45,.05) for i in range(3)];lr=luz((0,-1,5),(0,.6,0),0,3,(.6,.75,1));c=camera(48)
    def q(u):
        cal=ez((u-.66)/.07);nevoa(V,u,.45+.75*cal);lz.data.energy=300*ez((u-.55)/.05);q_.data.energy=320*cal;C=[lp(x,y,cal*.55) for x,y in zip((.02,.55,.50),(.95,.45,.10))]+[1];b.inputs['Base Color'].default_value=C;b.inputs['Emission Color'].default_value=C
        for o,a,t,r,s in B:w=(a+u*6)%1;o.location=(2.2*r*math.cos(t),.6+1.8*r*math.sin(t),-.15);o.scale=(s*2.4*cal*math.sin(math.pi*w)+.0001,)*3
        for o,x,y,t,a,s in S:k=max(0,min(1,(u-.40-t)/.09));o.location=(x,y,lp(5.5,-.25,k*k));o.rotation_euler=(a+u*8,a*2+u*6,a);o.scale=(s if 0<k<1 else .0001,)*3
        k=back((u-.55)/.08) if u>.55 else 0;sl.scale=(k+.0001,)*3
        for i,o in enumerate(F):o.scale=(1.1,1.1,o['d']) if u>.57 else NE
        fl=0
        for i,o in enumerate(R):t=u-.79-i*.05;on=0<=t<.035;o.scale=(1,)*3 if on else NE;fl=max(fl,math.exp(-t*30) if t>=0 else 0)
        lr.data.energy=1900*fl;k=ez((u-.06)/.3);s=lp(-.22,.12,ez(u));mira(c,vl((8.6*math.sin(s),-8.6*math.cos(s),4.6),(7.6*math.sin(s),-7.6*math.cos(s),4.0),k),(0,1.1,1.75))
    return q
CR=[(1,.42,.08),(.20,.58,1),(.30,.85,.35),(.98,.30,.52)]
def E7():   # peças viram correntes
    zera((.005,.05,.06));luz((-4,-5,6),(0,0,0),480,3,(1,.9,.7));luz((5,-3,-3),(0,0,0),320,3,(.2,.6,1));luz((0,6,3),(0,0,0),800,4,(.2,1,.8));random.seed(6);M=[pm('cr%d'%i,c_,.18,e=.18) for i,c_ in enumerate(CR)]
    for m in M:m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8
    N=30;O=[forma('o','esfera',M[random.randrange(4)],(0,0,0),(.52,)*3) for _ in range(N)];lg=pm('lg',(.9,.9,.8),.3,e=.2);J=[forma('j','cone',lg,(0,0,-30),(.13,.13,1)) for _ in range(N-1)];L=[Vector((random.uniform(-2.4,2.4),random.uniform(-.8,2.5),random.uniform(-3.4,3.6))) for _ in range(N)];bo=pm('bo',(.6,1,.9),.05,tr=.8);G=[(forma('b','esfera',bo,(0,0,0),(random.uniform(.06,.22),)*3),random.uniform(-3,3),random.uniform(-1,5),random.random()) for _ in range(22)];c=camera(48)
    def et(i,s,u):
        if s==0:return L[i]+Vector((.18*math.sin(u*9+i*1.3),.1*math.cos(u*7+i),.18*math.cos(u*8+i*2)))
        if s==1:
            if i<3:return Vector((-.5+.5*i,-.6,.35+.28*(i%2)))
            return et(i,0,u)
        if s==2:
            if i<11:return Vector((-1.9+.38*i,-.5,.35+.55*math.sin(i*.85+u*6)))
            return et(i,0,u)
        t=i/(N-1);a=t*4.2*math.pi+u*5;return Vector((1.15*math.cos(a),1.15*math.sin(a),-2.9+6.0*t))
    def q(u):
        T=(.17,.40,.72);P=[]
        for i,o in enumerate(O):
            p=et(i,0,u);
            for s,t in enumerate(T):p=p.lerp(et(i,s+1,u),ez((u-t-(i%7)*.006)/.13))
            o.location=p;P.append(p)
        for i,j in enumerate(J):
            t=.17 if i<2 else .40 if i<10 else .72;d=P[i+1]-P[i];on=u>t+.12;j.location=(P[i]+P[i+1])/2;j.rotation_euler=d.to_track_quat('Z','Y').to_euler();j.scale=(.13,.13,d.length) if on else NE
        for o,x,y,w in G:o.location=(x+.1*math.sin(u*20+w*9),y,-4+((w+u*.7)%1)*8)
        k=ez((u-.15)/.2);z=ez((u-.68)/.2);d=lp(lp(8.6,6.2,k),9.6,z);s=lp(-.3,.3,u);mira(c,(d*math.sin(s),-d*math.cos(s),.6),(0,0,lp(.3,.15,z)))
    return q
def E8():   # o lanche; depois, ninguém na mesa
    lago();V=vapor(10,4);Cb=[(.18,.75,.30),(1,.45,.10),(.20,.55,1),(.95,.30,.55),(.60,.35,.95)];PP=[(0,2.0,.75,1.05),(-1.40,1.55,.55,.80),(1.40,1.55,.55,.80),(-1.45,-.35,.40,.66),(1.45,-.35,.40,.66)];X=[(*bocao(Cb[i],s,True),(x,y,z),s) for i,(x,y,z,s) in enumerate(PP)];M=[pm('cr%d'%i,c_,.18,e=.35) for i,c_ in enumerate(CR)];ch=vazio('ch');[filho(forma('o','esfera',M[i%4],((i-2)*.30,0,.10*math.sin(i*1.6)),(.36,)*3),ch) for i in range(5)];c=camera(48);F=(.70,.62,.655,.735,.77)
    def q(u):
        nevoa(V,u,.35,1.6);k=ez(u/.08);eat=ez((u-.245)/.035);ch.location=(0,lp(.5,1.35,eat),lp(-.2,.35,k)+.05*math.sin(u*40)+.35*eat);ch.scale=((1-eat)*k+.0001,)*3;ch.rotation_euler=(0,.15*math.sin(u*30),u*2)
        for i,(e,b,p,s) in enumerate(X):
            t=u-F[i];v=1 if t<0 else max(0,1-ez(t/.05))*(1+.6*max(0,t/.05));e.scale=(s*v+.0001,)*3;e.location=Vector(p)+Vector((0,0,.10*abs(math.sin(u*34+i*1.7))));e.rotation_euler=(0,.08*math.sin(u*28+i),(-.5,.25,-.25,.6,-.6)[i]*(i>0)*-1);fome=.25+.30*abs(math.sin(u*30+i))
            if i==0:e.location+=Vector((0,-.75,.0))*(ez((u-.19)/.05)*(1-ez((u-.33)/.1)));fome=1.5*ez((u-.17)/.05)*(1-ez((u-.275)/.015)) or .2
            if u>.30:fome=.16+.14*abs(math.sin(u*40+i)) if u<.45 else .16
            b.scale=(1,1,max(.16,fome))
        s=lp(-.18,.14,ez(u));k=ez((u-.55)/.3);mira(c,(lp(9.6,9.9,k)*math.sin(s),-lp(9.6,9.9,k)*math.cos(s),4.1),(0,.7,1.25))
    return q
def E9():   # o lugar vazio
    lago();V=vapor(16,4);lu=forma('lua','esfera',tex('lu',(.45,.42,.40),(.95,.90,.82),e=3,r=.9),(-2.6,16.5,11.0),(4.6,1,4.6));lu.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.9,.85,.75,1);lu.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.45;o=forma('v','esfera',pm('vd_',(1,.78,.25),.3,e=7),(0,.4,-.05),(.3,)*3);l=luz((0,.4,.9),(0,.4,0),0,.5,(1,.75,.25));an=[forma('a','cone',pm('an_',(1,.70,.25),.5,e=.7,al=.16),(0,.4,-.13),(1,1,.01)) for _ in range(3)];c=camera(42)
    def q(u):
        nevoa(V,u,.40,1.8);p=.5+.5*math.sin(u*26);h=ez((u-.30)/.12);o.scale=((.22+.16*p)*h+.0001,)*3;l.data.energy=(12+30*p)*h
        for i,a in enumerate(an):w=(u*2.1+i/3)%1;a.scale=(3.2*w*h+.0001,2.7*w*h+.0001,.01);a.location.z=-.135+.004*(1-w)
        k=ez(u);mira(c,vl((.6,-6.4,3.2),(-1.2,-12.5,5.4),k),vl((0,.6,.7),(-.4,2.2,3.0),k))
    return q
def E10():   # molha, seca, cresce
    zera((.05,.05,.09),1.1);tr=ruido_terra();g=forma('ch','grade',tr,n=170)
    for v in g.data.vertices:x,y=v.co.x*12,v.co.y*12+1;r=math.hypot(x/2.1,y/1.6);v.co=(x,y,.10*noise.noise((x*2,y*2,4))+.03*noise.noise((x*7,y*7,1))+(.55 if r>1.35 else .55*ez((r-.75)/.6)))
    ag=pm('ag2',(.05,.50,.62),.03,e=.20,tr=.55,al=.62);A=forma('a','cone',ag,(0,0,.4),(5.1,3.9,.02));luz((-4,-4,6),(0,0,0),380,2,(1,.78,.5));luz((4,2,4),(0,0,0),260,2,(.4,.6,1));sl=luz((2,3,6),(0,0,0),0,1.5,(1,.62,.22));M=[pm('cr%d'%i,c_,.2,e=.30) for i,c_ in enumerate(CR)];random.seed(4);N=22;P=[(-1.75+3.5*i/(N-1),.42*math.sin(i*.72)-.1,.22) for i in range(N)];O=[forma('o','esfera',M[random.randrange(4)],p,(.30,)*3) for p in P];L=[Vector((random.uniform(-1.7,1.7),random.uniform(-1.0,1.0),.24)) for _ in P];V=vapor(22,4);lg=pm('lg',(.95,.9,.75),.3,e=.4);J=[forma('j','cone',lg,(0,0,-9),(.10,.10,.2)) for _ in range(N-1)];gt=pm('chv',(.45,.75,1),.1,e=.7);H=[(forma('h','esfera',gt,(0,0,-9),(.05,)*3),random.uniform(-1.9,1.9),random.uniform(-1.4,1.4),random.random()) for _ in range(40)];c=camera(48);ST=[(.44,3),(.60,8),(.77,14),(.90,22)]
    def nivel(u):
        for a,b,d in((.36,.40,1),(.40,.47,0),(.52,.56,1),(.56,.63,0),(.69,.73,1),(.73,.80,0),(.84,.87,1),(.87,.93,0)):
            if a<=u<b:x=ez((u-a)/(b-a));return x if d else 1-x
        return 1 if u<.05 else (1-ez((u-.05)/.2)*.5 if u<.36 else 0)
    def q(u):
        w=nivel(u);A.location.z=lp(-.25,.44,w);s=lp(.10,1,w);A.scale=(5.1*s,3.9*s,.02);chove=any(a-.03<u<b for a,b in((.36,.40),(.52,.56),(.69,.73),(.84,.87)));seca=any(a<u<b+.03 for a,b in((.40,.47),(.56,.63),(.73,.80),(.87,.93)));sl.data.energy=420 if seca else 0;X=[]
        for i,o in enumerate(O):
            k=0
            for t,n in ST:
                if i<n:k=ez((u-t)/.05);break
            p=(L[i]+Vector((.10*math.sin(u*20+i),.08*math.cos(u*17+i),.12*w))).lerp(Vector(P[i])+Vector((0,0,.05*w)),k);o.location=p;X.append((p,k))
        for i,j in enumerate(J):on=X[i][1]>.95 and X[i+1][1]>.95;d=X[i+1][0]-X[i][0];j.location=(X[i][0]+X[i+1][0])/2;j.rotation_euler=d.to_track_quat('Z','Y').to_euler();j.scale=(.12,.12,d.length) if on else NE
        for o,x,y,a in H:t=(a+u*7)%1;o.location=(x,y,lp(5,.4,t));o.scale=(.035,.035,.22) if chove else NE
        for o,a,t in V:h=(a+u*5)%1;o.location=(1.5*math.cos(t*3+a*5),.9*math.sin(t*2),.4+h*2.2);o.scale=((.25+.6*h)*math.sin(math.pi*h)*(1 if seca else 0)+.0001,)*3
        s=lp(-.2,.16,ez(u));k=ez((u-.1)/.3);d=lp(9.4,8.9,k);mira(c,(d*math.sin(s),-d*math.cos(s),5.4),(0,.25,.95))
    return q
def E11():   # a chaminé do fundo do mar
    zera((.004,.022,.05));tr=tex('fm',(.03,.035,.045),(.12,.13,.15),e=5,r=.9,bump=.9);g=forma('ch','grade',tr,n=150)
    for v in g.data.vertices:x,y=v.co.x*24,v.co.y*24+4;v.co=(x,y,.5*noise.noise((x*.5,y*.5,3))+.15*noise.noise((x*2,y*2,1))+max(0,y-4)*.22)
    br=pm('bra',(1,.35,.05),.4,e=5);CH=((0,.6,4.1,1.0),(-1.65,1.6,2.7,.75),(1.55,1.9,3.1,.8));V=[]
    for j,(x,y,h,s) in enumerate(CH):
        o=torno([(1.0*s*(1-.62*t)+.10,h*t) for t in [i/40 for i in range(41)]]+[(.26*s,h+.05),(.22*s,h-.1)],tr,n=70,dob=lambda r,z,a,j=j:(r*(1+.55*noise.noise((math.cos(a)*1.6+j*4,math.sin(a)*1.6,z*1.3))+.22*noise.noise((math.cos(a)*5,math.sin(a)*5+j,z*4))),z));o.location=(x,y,-.2);forma('b','esfera',br,(x,y,h-.2),(.42*s,.42*s,.2));luz((x,y-1.0,h+.9),(x,y,h-1),55*s,.4,(1,.42,.10));V.append((x,y,h-.15,s))
    fm=vapor(1,1)[0][0].data.materials[0];b=fm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.10,.10,.12,1);b.inputs['Emission Color'].default_value=(.16,.17,.20,1);b.inputs['Emission Strength'].default_value=.6;mr=[n for n in fm.node_tree.nodes if n.type=='MAP_RANGE'][0];mr.inputs['To Min'].default_value=.55;random.seed(3);F=[(forma('f','esfera',fm,(0,0,-9),(.1,)*3),j%3,random.random(),random.uniform(0,6.28)) for j in range(66)];vm=pm('vmh',(.90,.10,.06),.35,e=.25);tb=pm('tbb',(.90,.86,.78),.6);W=[]
    for i in range(22):a=random.uniform(0,6.28);r=random.uniform(1.25,2.3);x,y=r*math.cos(a),.4+r*math.sin(a)*.6-.9;h=random.uniform(.5,1.15);forma('t','cone',tb,(x,y,h/2-.1),(.12,.12,h));W.append((forma('t','esfera',vm,(x,y,h),(.17,.17,.36)),x,y,h,a))
    luz((-4,-5,9),(0,0,1.5),420,3,(.25,.60,1));luz((4,-4,4),(0,0,1.5),160,2,(.3,.8,1));bo=pm('bo',(.6,.9,1),.05,tr=.7,e=.1);G=[(forma('b','esfera',bo,(0,0,0),(random.uniform(.04,.15),)*3),random.uniform(-3,3),random.uniform(-3,3),random.random()) for _ in range(46)];c=camera(48)
    def q(u):
        for o,j,a,t in F:x,y,z,s=V[j];w=(a+u*1.5)%1;o.location=(x+.30*w*math.cos(t)+.35*w*math.sin(w*5+t),y+.2*w*math.sin(t),z+w*3.6);o.scale=((.28+1.25*w)*s*min(1,w*7,(1-w)*3)+.0001,)*3
        for o,x,y,h,a in W:o.location=(x+.06*math.sin(u*14+a),y,h);o.rotation_euler=(0,.35*math.sin(u*14+a),0)
        for o,x,y,w in G:o.location=(x+.12*math.sin(u*20+w*9),y,-1+((w+u*.8)%1)*13)
        k=ez((u-.05)/.50);s=lp(-.35,.12,ez(u));mira(c,(9.0*math.sin(s),-9.0*math.cos(s),lp(12.5,3.4,k)),(0,.5,lp(10.5,2.75,k)))
    return q
def mundinho(z=2.35,R=2.0):   # um mundo antigo dentro do vidro
    e=vazio('mu');e.location=(0,0,z);tr=ruido_terra();v=VT('vb');pf=[(R*math.sin(a),-R*math.cos(a)) for a in [lp(.10,math.pi-.16,j/40) for j in range(41)]]+[(.30,R+.55),(.38,R+.62)];o=torno([(0,-R)]+pf,v,n=96);o.visible_shadow=False;filho(o,e);filho(torno([(0,-.42),(.62,-.40),(.86,-.14),(1.15,-.02),(1.5,-.10),(1.80,-.22),(1.70,-.75),(1.2,-1.45),(.55,-1.80),(0,-1.88)],tr,n=110,dob=lambda r,z_,a:(r*(1+.05*noise.noise((math.cos(a)*2,math.sin(a)*2,z_))),z_+(.16*noise.noise((math.cos(a)*r*2.4,math.sin(a)*r*2.4,3)) if z_>-.3 else 0))),e)
    filho(forma('ag','cone',pm('agua',(.02,.55,.50),.04,e=.55),(0,0,-.19),(1.85,1.85,.02)),e);vu=torno([(.62,0),(.45,.30),(.28,.62),(.17,.88),(.10,.86),(.0,.70)],tr,n=50,dob=lambda r,z_,a:(r*(1+.3*noise.noise((math.cos(a)*2,math.sin(a)*2,z_*3))),z_));vu.location=(-.80,.95,-.12);filho(vu,e);filho(forma('lv','esfera',pm('lva',(1,.30,.03),.4,e=6),(-.80,.95,.70),(.22,.22,.12)),e);V=vapor(16,4);[setattr(o,'parent',e) for o,*_ in V];nu=pm('nvm',(.75,.80,.92),.9,e=.25);random.seed(6);N=vazio('nu');N.parent=e;[filho(forma('n','esfera',nu,(-.75+.26*i,.10*math.sin(i*2),1.28+.10*math.sin(i*1.5)),(.52,.45,.36)),N) for i in range(7)]
    an=torno([(1.0,0),(1.25,0),(1.32,.18),(1.15,.42),(.95,.36),(1.0,0)],tex('cort',(.40,.22,.10),(.68,.45,.24),e=14,r=.9));luz((-.4,-1.1,z+1.0),(0,0,z-.2),32,.4,(.3,1,.85))
    def q(u):
        for o,a,t in V:w=(a+u*1.6)%1;o.location=(.6*math.cos(t*3),.6*math.sin(t*2),-.15+w*1.25);o.scale=((.14+.35*w)*math.sin(math.pi*w)+.0001,)*3
        N.location=(.12*math.sin(u*6),0,0)
    q.e=e;return q
def E12():   # o mundo cabe no vidro
    zera();sala();estante();m=mundinho();vela(3.0,1.8,1.1);c=camera(48)
    def q(u):
        m(u);k=ez((u-.40)/.42);s=lp(-.30,.14,ez(u));mira(c,vl((-.55,-3.05,3.25),(8.8*math.sin(s),-8.8*math.cos(s),3.4),k),vl((0,.2,2.30),(0,0,2.45),k))
    return q
def E13():   # faíscas dentro do vidro; a placa
    zera();sala();m=mundinho();fe=pm('fe',(.75,.50,.22),.22,1);z=2.35
    for l in(-1,1):forma('h','cone',fe,(l*1.55,-.35,z+.62),(.07,.07,1.6),(0,math.pi/2,0));forma('h','esfera',fe,(l*.72,-.35,z+.62),(.20,)*3);forma('h','esfera',fe,(l*2.4,-.35,z+.62),(.34,)*3)
    R=[raio((-.70,-.35,z+.62),(.70,-.35,z+.62),i+1,9,.17,.028) for i in range(5)];R+=[raio((-.1,-.30,z+.6),(.05,-.1,z-.18),i+11,7,.13,.022) for i in range(2)];l=luz((0,-1.0,z+.9),(0,0,z),0,.5,(.55,.72,1));vela(-3.1,2.2,1.1);md=tex('mo',(.12,.045,.02),(.30,.13,.05),(1,.2,1),6,.5,.5);forma('ds','cone',pm('ds',(.99,.93,.84),.5,e=.22),(0,1.9,8.6),(2.3,2.3,.12),(math.pi/2,0,0));forma('dm','cone',md,(0,2.0,8.6),(2.62,2.62,.16),(math.pi/2,0,0));luz((0,-3,10.4),(0,1.9,8.5),140,1.5,(1,.85,.6))
    for x in(-.75,.75):forma('cd','cone',pm('cr',(.4,.25,.1),.8),(x,2.02,11.25),(.05,.05,3.4))
    for z_ in(9,10,11):
        for x in range(-6,7):forma('pd','cubo',bpy.data.materials['ped'],(x*1.65+(.8 if z_%2 else 0),6,.42+z_*.92),(1.6,.6,.88),chanfro=.09)
    c=camera(48)
    def q(u):
        m(u);f=int(round(u*65));on=(.10<u<.46) and f%3!=2
        for i,o in enumerate(R):o.scale=(1,)*3 if on and (i==f%5 or (i>4 and .24<u<.40 and i==5+f%2)) else NE
        l.data.energy=(150 if f%2 else 95)*on;k=ez((u-.40)/.14);s=lp(-.24,.14,ez(u/.42));mira(c,vl((7.6*math.sin(s),-7.6*math.cos(s),3.2),(0,-5.6,7.8),k),vl((0,0,2.5),(0,1.9,7.8),k));grava_esp(u,c,(0,1.83,8.6),1.15)
    return q
if __name__=='__main__':
    i=sys.argv[1];q=globals()['E'+i]();G=i in('12','13','10')
    def cfg(S):S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4 if G else 3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4 if G else 2
    if sys.argv[2]=='t':
        cena(270,480,8);cfg(bpy.context.scene)
        for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/d{i}_{u}.jpg')
    else:
        N=int(sys.argv[3]);S=cena(612,1088,8);cfg(S);os.makedirs(PY+'qd/'+i,exist_ok=True)
        for f in range(N):
            q(f/(N-1))
            if os.path.exists(PY+f'qd/{i}/{f:03d}.jpg'):continue
            foto(f'qd/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'espd.json','w'))
