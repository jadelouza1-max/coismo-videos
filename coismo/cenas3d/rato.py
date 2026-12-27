import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from base import *
import random
from mathutils import noise
from cenas import forma,filho,vazio,novo,pm,ez,lp,vl,COL
ESP=[];FT='/home/user/town-story-engine/bounce/clips/rato/Nunito-900.ttf'
back=lambda x:(lambda x:1+2.7*(x-1)**3+1.7*(x-1)**2)(max(0,min(1,x)))
def zera(c=(.02,.018,.03),f=1):bpy.ops.wm.read_factory_settings(use_empty=True);mundo(c,f)
def tex(n,c1,c2,esc=(1,1,1),e=6,r=.6,bump=.3,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links.new;tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=esc;L(tc.outputs['Object'],mp.inputs[0]);no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=e;no.inputs['Detail'].default_value=7;L(mp.outputs[0],no.inputs['Vector']);cr=t.nodes.new('ShaderNodeValToRGB');q=cr.color_ramp.elements;q[0].position=.35;q[1].position=.68;q[0].color=(*c1,1);q[1].color=(*c2,1);L(no.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color']);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.04;L(no.outputs[0],bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;return m
def sala(parede=True):   # mesa de madeira, parede de pedra, luz de vela
    M=tex('mad',(.10,.040,.015),(.30,.135,.05),(1,.09,1),5,.42,.5,.25)
    for i in range(-7,8):forma('tb','cubo',M,(i*1.32,0,-.1),(1.3,24,.2),chanfro=.03)
    if parede:
        P=tex('ped',(.10,.085,.075),(.27,.225,.18),(1,1,1),3,.85,.8);random.seed(4)
        for z in range(9):
            for x in range(-6,7):w=random.uniform(1.5,1.7);forma('pd','cubo',P,(x*1.65+(.8 if z%2 else 0),6+random.uniform(-.05,.08),.42+z*.92),(w,.6,.88),chanfro=.09)
    luz((-5,-5,6),(0,0,1),620,2.5,(1,.70,.40));luz((5,-5,4),(0,0,1),190,4,(.42,.58,1));luz((3.5,4,5.5),(0,0,1),520,2,(1,.55,.22))
def vela(x,y,s=1):
    e=vazio('v');filho(forma('c','cone',pm('cera',(.92,.85,.68),.5,e=.12),(0,0,.45),(.3,.3,.9)),e);filho(forma('p','cone',pm('prt',(.5,.33,.1),.3,1),(0,0,.04),(.75,.75,.08)),e);f=forma('f','esfera',pm('fg',(1,.42,.06),.5,e=7),(0,0,1.10),(.13,.13,.36));filho(f,e);e.location=(x,y,0);e.scale=(s,)*3;l=bpy.data.lights.new('q','POINT');l.energy=60*s;l.color=(1,.5,.16);l.shadow_soft_size=.2;o=bpy.data.objects.new('q',l);COL().link(o);o.location=(x,y-.3,1.5*s);return f
def torno(perfil,mt,a0=0,a1=2*math.pi,n=72,nome='torno',dob=None):
    V=[];F=[];k=len(perfil);cheio=abs(a1-a0-2*math.pi)<1e-6;N=n if cheio else n+1
    for i in range(N):
        a=a0+(a1-a0)*i/n
        for r,z in perfil:
            if dob:r,z=dob(r,z,a)
            V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(k-1):p=i*k+j;q=((i+1)%N)*k+j;F.append((p,q,q+1,p+1))
    me=bpy.data.meshes.new(nome);me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));return novo(nome,me,mt)
POTE=[(0,.02),(.62,.02),(.72,.08),(1.05,.6),(1.18,1.15),(1.10,1.65),(.86,2.0),(.74,2.14),(.76,2.24),(.88,2.34),(.86,2.40),(.74,2.36),(.66,2.22),(.66,2.10),(.78,1.94),(1.0,1.62),(1.07,1.15),(.95,.65),(.62,.16),(0,.12)]
barro=lambda:tex('barro',(.27,.095,.04),(.52,.21,.09),(1,1,3),5,.55,.35,.2)
def pote(corte=False):return torno(POTE,barro(),0 if corte else 0,math.pi if corte else 2*math.pi)
def trigo(n,z,R,seed=1,frente=None):   # grãos numa superfície; frente = parede de grãos no corte
    random.seed(seed);m=tex('tg',(.55,.27,.05),(.92,.60,.17),(1,1,1),2,.45,.2,.2);b=forma('gr','esfera',m,(0,0,-9),(.075,.075,.15));L=[]
    for i in range(n):
        if frente and i<n*.72:
            zz=random.uniform(.17,z);r=frente(zz);p=(random.uniform(-r,r),random.uniform(-.06,.04),zz)
        else:
            a=random.uniform(math.pi if not frente else 0,math.pi*2 if not frente else math.pi) if frente else random.uniform(0,6.3);r=R*math.sqrt(random.random());p=(r*math.cos(a),r*math.sin(a),z+random.uniform(-.03,.05))
        o=novo('g',b.data);o.location=p;o.scale=b.scale;o.rotation_euler=(random.uniform(0,3),random.uniform(0,3),random.uniform(0,3));L.append((o,Vector(p)))
    return L,m
def interno(z):
    I=[(.12,.55),(.65,.95),(1.15,1.07),(1.62,1.0),(1.94,.78),(2.1,.66),(2.4,.7)]
    for (a,r),(b,s) in zip(I,I[1:]):
        if z<=b:return lp(r,s,max(0,(z-a)/(b-a)))-.05
    return .6
linho=lambda:tex('linho',(.52,.43,.29),(.86,.79,.64),(1,1,1),2.2,.85,.35)
def pano(mt,h=0,cai=.75,nome='pano'):   # camisa enfiada na boca do pote: monte amassado que cai pela borda
    P=[(.0,.42),(.18,.41),(.36,.36),(.52,.26),(.66,.12),(.80,.06),(.94,.02),(1.04,-.10),(1.08,-.28),(1.10,-.46),(1.12,-.62),(1.13,-.75)]
    def d(r,z,a):
        f=ez((r-.25)/.8);w=.055*f*(math.sin(a*11+2*math.sin(a*2))+.6*math.sin(a*17+1));k=.12*noise.noise((r*3*math.cos(a),r*3*math.sin(a),z*2));lim=1+.35*math.sin(a*2+.6)+.18*math.sin(a*5)
        return r+w+k*.25*f,(z if z>0 else z*lim*cai/.75)+k*(1-f*.5)*1.2+.03*math.sin(a*9)*f
    o=torno(P,mt,n=150,nome=nome,dob=d);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.035;o.location=(0,0,2.40+h);return o
def camisa(mt):   # camisa antiga inteira, aberta no ar
    C=[(-.42,1.25),(-1.55,.85),(-1.72,.25),(-1.38,.12),(-.78,.55),(-.82,-1.3),(0,-1.42),(.82,-1.3),(.78,.55),(1.38,.12),(1.72,.25),(1.55,.85),(.42,1.25),(.2,1.0),(0,.92),(-.2,1.0)]
    def dentro(x,z):
        c=False
        for i in range(len(C)):
            (a,b),(e,f)=C[i],C[i-1]
            if (b>z)!=(f>z) and x<(e-a)*(z-b)/(f-b)+a:c=not c
        return c
    n=90;V={};W=[];F=[];S=3.6/n
    def v(i,j):
        if (i,j) not in V:x=-1.8+i*S;z=-1.5+j*S;V[i,j]=len(W);W.append((x,.13*math.sin(x*4+z*1.3)+.09*math.sin(z*5+x*2)+.12*noise.noise((x*2,z*2,0)),z))
        return V[i,j]
    for i in range(n):
        for j in range(n):
            if dentro(-1.8+(i+.5)*S,-1.5+(j+.5)*S):F.append((v(i,j),v(i+1,j),v(i+1,j+1),v(i,j+1)))
    me=bpy.data.meshes.new('cam');me.from_pydata(W,[],F);me.polygons.foreach_set('use_smooth',[True]*len(F));o=novo('camisa',me,mt);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.09;d=o.modifiers.new('b','SMOOTH');d.iterations=6;return o
RT={}
def ratinho(cor=(.34,.27,.22),s=1):   # de frente para -y
    k=str(cor)
    if k not in RT:
        import bmesh
        m=tex('pelo',[c*.62 for c in cor],[min(1,c*1.35) for c in cor],(1,.35,1),26,.75,.55);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Sheen Weight'].default_value=.9;b.inputs['Sheen Roughness'].default_value=.4;b.inputs['Sheen Tint'].default_value=(1,.86,.7,1)
        bm=bmesh.new()
        for c,e in(((0,.2,.40),(.78,1.02,.74)),((0,-.10,.44),(.60,.8,.62)),((0,-.46,.54),(.54,.58,.50)),((0,-.70,.47),(.30,.36,.27)),((.24,.38,.22),(.36,.5,.4)),((-.24,.38,.22),(.36,.5,.4)),((.2,-.68,.44),(.2,.22,.2)),((-.2,-.68,.44),(.2,.22,.2))):
            g=bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=18,radius=.5)['verts']
            for v in g:v.co=Vector((v.co.x*e[0]+c[0],v.co.y*e[1]+c[1],v.co.z*e[2]+c[2]))
        me=bpy.data.meshes.new('corpo');bm.to_mesh(me);bm.free();o=novo('corpo',me,m);r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.028;r.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.iterations=9;q.factor=.6
        dg=bpy.context.evaluated_depsgraph_get();me2=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);RT[k]=(me2,m)
    me,m=RT[k];e=vazio('rato');filho(novo('c',me),e);ros=pm('rosa',(.85,.42,.36),.45);pr=pm('olho',(.006,.005,.006),.04);pr.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1
    for l in(-1,1):
        filho(forma('or','esfera',m,(l*.27,-.32,.86),(.42,.09,.44),(0,l*.35,l*-.35)),e);filho(forma('or','esfera',ros,(l*.272,-.352,.855),(.31,.06,.33),(0,l*.35,l*-.35)),e);filho(forma('ol','esfera',pr,(l*.185,-.655,.615),(.135,.12,.145)),e);filho(forma('br','esfera',pm('bri',(1,1,1),.3,e=2.5),(l*.165,-.712,.65),(.032,)*3),e)
        for y,z in((-.36,.05),(.42,.05)):filho(forma('pe','esfera',ros,(l*.2,y,z),(.15,.26,.09)),e)
        for q in range(3):
            a=forma('big','cone',pm('bg',(.9,.86,.8),.4),(l*.30,-.80,.47+.045*(q-1)),(.009,.009,.42),(0,math.pi/2+l*(q-1)*.22,l*.25),r1=.5,r2=.2);filho(a,e)
        filho(forma('dt','cubo',pm('dt',(.95,.92,.82),.3),(l*.026,-.845,.365),(.045,.03,.09),chanfro=.008),e)
    filho(forma('nz','esfera',ros,(0,-.90,.50),(.105,.08,.085)),e)
    c=bpy.data.curves.new('rabo','CURVE');c.dimensions='3D';c.bevel_depth=.045;c.bevel_resolution=4;sp=c.splines.new('NURBS');P=[(0,.55,.2),(0,.85,.1),(.18,1.15,.06),(.42,1.35,.08),(.40,1.7,.16),(.15,1.95,.30)];sp.points.add(5)
    for a,p in zip(sp.points,P):a.co=(*p,1)
    for a,rr in zip(sp.points,(1.3,1.1,.9,.7,.5,.2)):a.radius=rr
    sp.use_endpoint_u=True;c.materials.append(ros);filho(novo('rabo',c),e);e.scale=(s,)*3;return e
def texto(t,mt,tam=1,ex=.12):
    c=bpy.data.curves.new('tx','FONT');c.body=t;c.font=bpy.data.fonts.load(FT);c.size=tam;c.extrude=ex;c.bevel_depth=.02;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(mt);o=novo('tx',c);o.rotation_euler=(math.pi/2,0,0);return o
def grava_esp(u,c,p,r):
    bpy.context.view_layer.update();from bpy_extras.object_utils import world_to_camera_view as W;S=bpy.context.scene;a=W(S,c,Vector(p));b=W(S,c,Vector(p)+Vector((r,0,0)));ESP.append((round(u,4),a.x,1-a.y,abs(b.x-a.x)))
# ================= CENAS
def R0():   # gancho: a camisa cai e um rato pula do pote
    zera();sala();pote();L,_=trigo(260,1.98,.7);C=camisa(linho());N=pano(linho());f=vela(-2.5,1.4,1.1);r=ratinho();c=camera(50);random.seed(2);sp=[(o,p,random.uniform(-1,1),random.uniform(-1,1),random.uniform(1,2)) for o,p in L[:60]]
    def q(u):
        k=u/.17;kk=ez(k);C.location=(lp(-.5,0,kk),-.1,lp(5.2,2.7,min(1,k)**1.6));C.rotation_euler=(.5*k,.5-1.0*k,.3*k);s=1-ez((u-.10)/.09);C.scale=(max(.001,.85*s),)*3
        n=back((u-.13)/.12) if u>.13 else 0;trem=.035*math.sin(u*170)*ez((u-.42)/.1)*(u<.80);N.scale=(max(.001,n),max(.001,n),max(.001,n)*(1+trem*2));N.location=(trem,0,2.40-.3*(1-min(1,n)))
        g=u-.17
        for o,p,a,b,v in sp:
            t=g*5;o.location=p if g<0 else p+Vector((a*1.6*t,b*1.6*t-.4*t,max(-p.z+.05,v*2.2*t-4.5*t*t)));
        j=(u-.77)/.10;h=back(j) if j>0 else 0;r.scale=(max(.001,1.05*min(1,h*1.2)),)*3;r.location=(0,-.12,lp(1.5,2.62,h)+(.03*math.sin(u*90) if h else 0));r.rotation_euler=(-.10,0,.12*math.sin(u*40)*(u>.85))
        if u>.77:N.scale=(1.12,1.12,.55)
        f.scale=(.13,.13,.36*(1+.14*math.sin(u*60)));K=ez((u-.40)/.42);mira(c,vl((-1.6,-8.6,3.6),(.35,-5.9,3.75),K),vl((0,0,2.0),(0,0,2.86),K))
    return q
def R1():   # o livro antigo
    zera();sala(False);f=vela(-2.25,2.2,1.1);pg=tex('pag',(.62,.48,.28),(.86,.74,.52),(1,1,1),1.6,.8,.12);cp=tex('couro',(.13,.04,.02),(.28,.09,.04),(1,1,1),9,.5,.5);forma('cp','cubo',cp,(0,0,.08),(4.1,2.95,.14),chanfro=.05)
    def folha(l):
        n=30;V=[];F=[]
        for i in range(n+1):
            x=i/n*1.95;z=.17+.26*math.sin(min(1,x/1.95*1.05)*math.pi)**.7*(1-.35*x/1.95)
            for y in(-1.38,1.38):V.append((l*x,y,z))
        for i in range(n):F.append((2*i,2*i+1,2*i+3,2*i+2) if l<0 else (2*i,2*i+2,2*i+3,2*i+1))
        me=bpy.data.meshes.new('f');me.from_pydata(V,[],F);me.polygons.foreach_set('use_smooth',[True]*n);return novo('f',me,pg)
    folha(-1);folha(1);alt=lambda x:.17+.26*math.sin(min(1,abs(x)/1.95*1.05)*math.pi)**.7*(1-.35*abs(x)/1.95)
    tin=pm('tinta',(.035,.015,.008),.6);T=[];random.seed(6)
    for l in(-1,1):
        for k in range(9):
            if l>0 and 2<k<7:continue
            x=.32;y=1.08-k*.27
            while x<1.66:
                w=random.uniform(.09,.26);me=bpy.data.meshes.new('w');n=7;V=[]
                for i in range(n):
                    X=(l*x if l>0 else -1.98+x)+w*i/(n-1);dy=.035*math.sin(i*2.4+x*9);V+=[(X,y+dy-.017,alt(X)+.008),(X,y+dy+.017,alt(X)+.008)]
                me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]);T.append(novo('w',me,tin));x+=w+.07
    # desenho de um pote e de um rato na página da direita
    def risco(P,g=.022):
        cu=bpy.data.curves.new('r','CURVE');cu.dimensions='3D';cu.bevel_depth=g*.6;s=cu.splines.new('POLY');s.points.add(len(P)-1)
        for a,(x,y) in zip(s.points,P):a.co=(x,y,alt(x)+.012,1)
        cu.materials.append(tin);T.append(novo('r',cu))
    circ=lambda x,y,a,b,i=0,f=6.3:[(x+a*math.cos(i+(f-i)*t/26),y+b*math.sin(i+(f-i)*t/26)) for t in range(27)]
    risco(circ(.76,-.15,.30,.33));risco(circ(.76,.2,.2,.05));risco(circ(1.42,-.32,.22,.15));risco(circ(1.24,-.24,.09,.09));risco(circ(1.27,-.12,.05,.06));risco([(1.64,-.36),(1.76,-.42),(1.72,-.25),(1.8,-.18)]);risco([(1.12,.18),(1.22,.10),(1.18,.17),(1.22,.10),(1.15,.08)])
    pn=vazio('pena');filho(forma('h','cone',pm('hp',(.9,.86,.75),.5),(0,0,.75),(.035,.035,1.5),r1=.25,r2=.5),pn)
    me=bpy.data.meshes.new('pl');V=[];F=[]
    for i in range(15):t=i/14;w=.24*math.sin(math.pi*min(1,t*1.02+.02))**.6;V+=[(-w,0,.55+1.35*t),(0,.03,.55+1.35*t),(w*.7,0,.62+1.35*t)]
    for i in range(14):F+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
    me.from_pydata(V,[],F);filho(novo('pl',me,pm('plm',(.93,.9,.84),.7)),pn);c=camera(50);n=len(T)
    def q(u):
        m=int(n*min(1,ez(u*.4)*.0+u/.80));
        for i,o in enumerate(T):o.hide_render=i>m
        a=T[min(n-1,m)];p=(a.data.vertices[-1].co if a.type=='MESH' else Vector(a.data.splines[0].points[-1].co[:3]));pn.location=Vector(p)+Vector((0,.0,.03+.03*math.sin(u*130)));pn.rotation_euler=(.35,.55+.06*math.sin(u*90),0);f.scale=(.13,.13,.36*(1+.14*math.sin(u*60)))
        mira(c,vl((-1.2,-5.4,6.4),(.85,-3.5,6.7),ez(u)),vl((-.3,.05,.2),(.72,.05,.2),ez(u)))
    return q
def R2():   # oficina: a palavra GÁS
    zera();sala();vela(2.6,1.2,1);vd=pm('vd',(.92,.97,1),.02,tr=1);vd.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.15
    B=[(0,.02),(.55,.04),(.82,.35),(.86,.7),(.62,1.12),(.24,1.4),(.2,2.1),(.27,2.16)];liso=lambda o:(o.modifiers.new('s','SUBSURF').__setattr__('render_levels',2),o)[1];o=liso(torno(B,vd));o.visible_shadow=False;ES=pm('lq',(.04,.75,.42),.1,e=.9);torno([(0,.06),(.52,.08),(.77,.36),(.80,.62),(.79,.64),(0,.64)],ES).modifiers.new('s','SUBSURF').render_levels=2
    for x,y,s,cc in((-1.9,1.1,.62,(.95,.3,.04)),(1.65,.7,.5,(.12,.3,1))):a=liso(torno(B,vd));a.location=(x,y,0);a.scale=(s,)*3;a.visible_shadow=False;b=torno([(0,.06),(.52,.08),(.77,.36),(.80,.62),(0,.62)],pm('l2',cc,.1,e=.6));liso(b);b.location=(x,y,0);b.scale=(s,)*3
    for i,(x,w) in enumerate(((-2.9,.5),(-2.75,.42),(-2.95,.46))):forma('lv','cubo',tex('lv%d'%i,((.2,.04,.03),(.03,.08,.16),(.16,.1,.02))[i],((.4,.1,.06),(.07,.2,.32),(.36,.24,.06))[i],e=8),(x,2.6,.2+i*.36),(1.5,1.1,.33),(0,0,.1*i),chanfro=.04)
    fu=pm('fumo',(.72,.95,.82),.9,e=.22,al=.33);random.seed(3);G=[(forma('fm','esfera',fu,(0,0,-5),(.1,)*3),random.random(),random.uniform(-1,1),random.uniform(-1,1)) for _ in range(46)];bl=[(forma('bl','esfera',pm('bb',(.6,1,.8),.1,e=.8),(0,0,-5),(.07,)*3),random.random(),random.uniform(-.5,.5)) for _ in range(16)]
    T=texto('GÁS',pm('gs',(1,.42,.03),.35,e=.35),1.6,.16);c=camera(50)
    def q(u):
        for o,a,b,d in G:w=(a+u*1.7)%1;o.location=(.12*b+b*w*1.3+.25*math.sin(w*7+a*6),.1*d+d*w*.8+.2,2.1+w*3.4);s=.18+.85*w;o.scale=(s*min(1,(1-w)*4),)*3
        for o,a,b in bl:w=(a+u*3)%1;o.location=(b,-.35,.15+w*.5)
        k=back((u-.70)/.12) if u>.70 else 0;T.scale=(max(.001,k),)*3;T.location=(0,-.5,lp(2.2,3.55,ez((u-.70)/.12))+.05*math.sin(u*25));T.rotation_euler=(math.pi/2,0,.05*math.sin(u*20))
        a=lp(-.38,.10,ez(u));d=lp(7.6,8.3,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(2.2,3.0,u)),(0,0,lp(1.4,2.75,ez((u-.45)/.4))))
    return q
def corte(n=1150):
    zera();sala();p=pote(True);L,m=trigo(n,1.62,.95,frente=interno);return p,L,m
def R3():   # pote em corte; a camisa entra
    p,L,m=corte();C=camisa(linho());N=pano(linho());vela(-2.6,1.6,1.1);vela(2.7,2.0,.8);c=camera(50)
    def q(u):
        k=(u-.18)/.30;C.location=(lp(-.9,0,ez(k)),-.1,lp(4.9,2.75,ez(k)));C.rotation_euler=(.25,.35*math.cos(u*9)*(1-ez(k)),.1);s=1-ez((u-.42)/.12);C.scale=(max(.001,.8*s),)*3;n=back((u-.46)/.14) if u>.46 else 0;N.scale=(max(.001,n),)*3;N.location=(0,0,2.40+.25*(1-min(1,n)))
        a=lp(-.30,.16,ez(u));mira(c,(8.0*math.sin(a),-8.0*math.cos(a),lp(3.4,2.8,u)),(0,0,lp(2.3,1.7,ez((u-.4)/.4))))
    return q
def R4():   # 21 dias; o cheiro desce, os grãos tremem
    p,L,m=corte();N=pano(linho());f=vela(-2.6,1.6,1.1);ch=pm('ch',(.45,.85,.12),.6,e=1.1,al=.6);random.seed(9);G=[(forma('c','esfera',ch,(0,0,-5),(.08,)*3),random.random(),random.uniform(-1,1),random.uniform(-.5,0)) for _ in range(70)];ol=pm('ol',(1,.75,.25),.3,e=3.2);OL=[(forma('o','esfera',ol,(0,0,-5),(.075,)*3),x,z,i) for i,(x0,z) in enumerate(((-.45,.7),(.35,.95),(-.1,1.3),(.55,.45),(-.62,1.15))) for x in(x0-.085,x0+.085)]
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(.5,.8,.05,1);c=camera(50);S=bpy.context.scene
    def q(u):
        k=ez((u-.36)/.2)
        for o,a,x,y in G:w=(a+u*2.2)%1;z=2.35-w*1.9;r=interno(max(.2,min(2.3,z)));o.location=(x*r*.85+.07*math.sin(w*14+a*9),-.18+y*.1,z);o.scale=(.085*k*math.sin(math.pi*w)+.0001,)*3
        t=ez((u-.55)/.2)
        for i,(o,p) in enumerate(L):o.location=p+Vector((math.sin(u*260+i),math.cos(u*230+i*2),math.sin(u*300+i*3)))*.016*t
        b.inputs['Emission Strength'].default_value=.22*k
        for o,x,z,i in OL:h=back((u-.72-i*.035)/.05) if u>.72+i*.035 else 0;pis=0.1 if abs((u*6+i*.3)%1-.5)<.04 else 1;o.location=(x,-.16,z);o.scale=(.085*h+.0001,.05*h+.0001,.10*h*pis+.0001)
        d=lp(7.6,5.5,ez(u));a=lp(.16,-.12,u);mira(c,(d*math.sin(a),-d*math.cos(a),lp(2.7,1.9,u)),(0,0,lp(1.6,1.35,u)))
    return q
def R5():   # saem em fila
    zera();sala();p=pote();p.location=(-.95,1.7,0);p.rotation_euler=(0,0,0);N=pano(linho());N.location=(-.95,1.7,2.40);f=vela(2.3,2.6,1.1);K=[(.34,.27,.22),(.62,.55,.47),(.22,.15,.11)];R=[ratinho(K[i%3],.92-.05*(i%2)) for i in range(6)];c=camera(48)
    def q(u):
        for i,r in enumerate(R):
            w=(u-.24-i*.085)/.50
            if w<=0:r.scale=(.001,)*3;continue
            r.scale=((.95-.05*(i%2))*min(1,w*9),)*3
            if w<.28:
                k=w/.28;r.location=(lp(-.95,-.35+.1*i,k),lp(1.5,.0,k),2.5+1.3*k-3.8*k*k);r.rotation_euler=(.4*math.cos(k*3),0,.35)
            else:
                k=min(1,(w-.28)/.72);D=((-.9,-2.9),(.75,-2.6),(-1.55,-1.5),(1.7,-1.2),(.15,-1.55),(-.35,-.45))[i];p0=Vector((-.35+.1*i,0,0));p1=Vector((*D,0));q0=p0.lerp(p1,ez(k));dv=p1-p0;h=.13*abs(math.sin(k*13))*(k<1);r.location=(q0.x,q0.y,h);r.rotation_euler=(.10*math.sin(k*26)*(k<1),0,lp(math.atan2(dv.x,-dv.y),-.12*D[0],ez((k-.6)/.4))+.07*math.sin(u*30+i*2))
        N.scale=(1.05,1.05,.7+.08*math.sin(u*80)*(.2<u<.75));mira(c,vl((-.5,-7.4,3.9),(.15,-8.9,3.5),ez(u)),vl((-.6,1,1.9),(0,-.6,1.05),ez(u*1.3)))
    return q
def buraco(x=1.75):   # rodapé com toca de rato
    M=tex('rod',(.08,.03,.012),(.24,.10,.04),(.12,1,1),6,.45,.5);import bmesh
    A=[(x-.62,0)]+[(x-.62*math.cos(t*math.pi/24),.62+.72*math.sin(t*math.pi/24)) for t in range(25)]+[(x+.62,0)];V=[];F=[]
    for a,z in A:V+=[(a,5.55,z),(a,5.55,2.0)]
    F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(1,25)];n=len(V);V+=[(x-8,5.55,0),(x-8,5.55,2),(x+7,5.55,0),(x+7,5.55,2)];F+=[(n,0,2,3,n+1),(2*26,n+2,n+3,2*25+1,2*25)]
    me=bpy.data.meshes.new('rd');me.from_pydata(V,[],F);o=novo('rd',me,M);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.3;d.offset=0
    forma('fr','cubo',M,(0,5.5,2.05),(26,.5,.14),chanfro=.04);forma('esc','cubo',pm('esc',(.004,.003,.004),1),(x,5.66,.7),(1.5,.04,1.5))
def R6():   # de trás para a frente: por onde entrou?
    zera();sala();buraco();p=pote();p.location=(-1.35,2.2,0);N=pano(linho());N.location=(-1.35,2.2,2.4);r=ratinho(s=.92);l=luz((1.75,3.4,3.2),(1.75,5.6,.6),0,.7,(1,.72,.32));ol=pm('ol',(1,.78,.28),.3,e=5);OL=[forma('o','esfera',ol,(1.75+x,5.50,.62),(.0001,)*3) for x in(-.13,.13)];c=camera(48);P=[Vector((-1.35,1.9,2.6)),Vector((-.7,.9,1.7)),Vector((-.2,.2,0)),Vector((.9,1.0,0)),Vector((1.75,3.0,0)),Vector((1.75,5.7,0))]
    def q(u):
        k=max(0,min(1,(u-.04)/.52));x=k*(len(P)-1);i=min(len(P)-2,int(x));f=x-i;a,b=P[i],P[i+1];pos=a.lerp(b,f)
        if i==0:pos.z=lp(2.6,1.7,f)+.8*math.sin(math.pi*f)
        elif i==1:pos.z=1.7*(1-f*f)
        else:pos.z=.11*abs(math.sin(k*40))
        d=b-a;r.location=pos;r.rotation_euler=(0,0,math.atan2(d.x,-d.y)+math.pi);r.scale=(.92*(1-ez((k-.93)/.07))+.001,)*3
        g=ez((u-.5)/.12);l.data.energy=230*g;h=back((u-.72)/.05) if u>.72 else 0;pis=.08 if .84<u<.87 else 1
        for o in OL:o.scale=(.13*h+.0001,.04,.17*h*pis+.0001)
        z=ez((u-.42)/.36);mira(c,vl((-.4,-7.2,3.2),(1.6,.9,1.25),z),vl((-.2,2,1.3),(1.75,5.6,.80),z))
    return q
def R7():   # o hotel
    zera((.012,.016,.04));sala();p=pote();jm=pm('jn',(1,.42,.06),.4,e=1.0);md=tex('mo',(.14,.05,.02),(.32,.14,.06),e=8);cr=pm('cr',(.9,.84,.7),.5)
    def poe(x,z,w,h,m,prof=0,ch=.03):
        r=interno(z)+.13;a=math.asin(max(-1,min(1,x/r)));return forma('j','cubo',m,(r*math.sin(a),-r*math.cos(a)-prof,z),(w,.10,h),(0,0,a),chanfro=ch)
    for x,z in((-.62,1.55),(0,1.62),(.62,1.55),(-.72,1.0),(.72,1.0)):poe(x,z,.40,.44,cr);poe(x,z,.30,.34,jm,.05,.02);poe(x,z,.035,.34,cr,.10,.005);poe(x,z,.30,.035,cr,.10,.005)
    poe(0,.62,.66,1.05,cr);poe(0,.60,.50,.95,md,.05);forma('mc','esfera',pm('ou',(1,.7,.2),.2,1),(.16,-1.13,.6),(.07,)*3)
    for i in range(6):forma('td','cubo',pm('t%d'%(i%2),(1,.35,.05) if i%2 else (.95,.9,.8),.6),(-.40+i*.16,-1.32,1.24),(.16,.55,.05),(.45,0,0))
    forma('tap','cubo',pm('tap',(.65,.05,.04),.9),(0,-2.1,.02),(.75,2.0,.03));N=pano(linho());b=pm('ltr',(1,.62,.12),.35,e=1.1);pl=forma('pl','cubo',md,(0,-.35,3.42),(2.7,.16,.82),chanfro=.06);T=texto('HOTEL',b,.74,.05);T.location=(0,-.47,3.42)
    for x in(-1,1):forma('hs','cubo',md,(x,-.32,2.85),(.09,.09,.8))
    LP=[forma('lp','esfera',pm('lm%d'%(i%2),((1,.75,.3),(1,.35,.08))[i%2],.4,e=3),(-1.3+i*.26,-.46,3.42+(.36)),(.10,)*3) for i in range(11)];lz=luz((0,-2.4,1.6),(0,-1,.8),60,.8,(1,.65,.25));R=[ratinho(s=.62),ratinho((.62,.55,.47),.58),ratinho((.22,.15,.11),.6)];c=camera(50);vela(-2.9,2.2,1.1);vela(2.9,2.4,.9)
    def q(u):
        k=back((u-.64)/.10) if u>.64 else 0;k=max(.001,k)
        for o in(pl,T):o.scale=((2.7*k,.16,.82*k) if o is pl else (k,)*3)
        for i,o in enumerate(LP):o.scale=(.10*k*(1 if (int(u*30)+i)%2 else .75),)*3
        for i,(r,(x0,x1,y0,y1)) in enumerate(zip(R,((2.8,.72,-3.4,-2.0),(-3.2,-.95,-3.0,-1.9),(3.4,1.45,-1.6,-1.2)))):
            w=ez((u-.05-i*.08)/.55);a=math.atan2(x1-x0,-(y1-y0));r.location=(lp(x0,x1,w),lp(y0,y1,w),.09*abs(math.sin(w*20))*(w<.99));r.rotation_euler=(0,0,lp(a,.25*(-1 if x1>0 else 1),ez((w-.85)/.15))+.05*math.sin(u*40+i))
        lz.data.energy=lp(30,130,ez((u-.6)/.15));d=lp(7.0,9.4,ez(u));a=lp(-.25,.14,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),2.1),(0,0,lp(1.2,2.55,ez(u))))
    return q
def R8():   # enguias na lama
    zera((.05,.06,.07));lm=tex('lama',(.05,.028,.012),(.17,.095,.045),(1,1,1),2.4,.16,.5,.8);g=forma('lm','grade',lm,(0,2,0),(1,1,1),n=170)
    for v in g.data.vertices:x,y=v.co.x*18,v.co.y*18;v.co=(x,y,.22*noise.noise((x*.7,y*.7,0))+.07*noise.noise((x*2.4,y*2.4,1)))
    mr=tex('mar',(.45,.42,.38),(.78,.74,.67),e=2.5,r=.6);
    for x,y,h in((-3.1,6.5,5.2),(-1.05,7.2,5.2),(1.05,7.2,5.2),(3.1,6.5,2.6)):
        torno([(0,0),(.62,0),(.62,.25),(.46,.34),(.42,h-.4),(.55,h-.2),(.62,h),(0,h)],mr,n=48,dob=lambda r,z,a:(r*(1+(.05*math.cos(a*14) if .3<z<h-.3 else 0)),z)).location=(x,y,-.1)
    forma('fr','cubo',mr,(-1,7,5.35),(5.6,1.3,.5),chanfro=.05);luz((-5,-3,6),(0,1,0),650,3,(1,.75,.45));luz((5,2,5),(0,2,0),420,3,(.45,.62,1));luz((0,10,6),(0,2,1),900,5,(1,.6,.3))
    B=[(forma('b','esfera',lm,(0,0,-3),(.3,)*3),random.Random(i).random(),random.Random(i+50).uniform(-1.9,1.9),random.Random(i+90).uniform(-1.6,2.6)) for i in range(26)];en=tex('eng',(.05,.075,.045),(.20,.25,.12),(1,1,1),5,.16,.15,.9);olh=pm('oo',(.01,.01,.01),.05);E=[]
    for i,(x,y,s,ph) in enumerate(((0,-.4,1.15,0),(-1.25,.9,.85,1.7),(1.3,.7,.95,3.1))):
        cu=bpy.data.curves.new('e','CURVE');cu.dimensions='3D';cu.bevel_depth=.19*s;cu.bevel_resolution=8;cu.resolution_u=10;sp=cu.splines.new('NURBS');sp.points.add(8);sp.use_endpoint_u=True;sp.order_u=4;cu.materials.append(en);h=forma('h','esfera',en,(0,0,-3),(.44*s,.66*s,.36*s));O2=[filho(forma('ol','esfera',olh,(l*.36,-.22,.30),(.20,.13,.24)),h) for l in(-1,1)];novo('e',cu);E.append((sp,h,x,y,s,ph))
    c=camera(48)
    def q(u):
        for o,a,x,y in B:w=(a+u*2.6)%1;s=.34*math.sin(math.pi*min(1,w*1.15))**.5 if w<.87 else .0001;o.location=(x,y,.02+.05*w);o.scale=(s,s,s*.75)
        for sp,h,x,y,s,ph in E:
            k=ez((u-.42-.07*ph/3)/.28);H=2.0*s*k
            for j,p in enumerate(sp.points):t=j/8;z=-.8+(H+.8)*t;p.co=(x+.26*s*math.sin(t*5+u*15+ph)*min(1,t*2),y+.16*math.cos(t*4+u*11+ph)-.45*s*k*max(0,t-.7)*3,z-.3*s*k*max(0,t-.85)*3,1);p.radius=lp(1.25,.95,t)
            q1=sp.points[8].co;h.location=(q1.x,q1.y-.12*s,q1.z+.02);h.rotation_euler=(.25,.0,.35*math.sin(u*15+ph+5))
        mira(c,vl((-1.6,-6.6,2.7),(.7,-6.4,1.9),ez(u)),vl((0,3.0,1.9),(0,.6,1.0),ez((u-.25)/.4)))
    return q
def bife():
    m=tex('bif',(.30,.025,.02),(.62,.12,.09),(1,1,1),3.2,.28,.5,.6);g=pm('gd',(.88,.76,.60),.4);e=vazio('bf');o=forma('b','esfera',m,(0,0,.24),(1.25,.95,.5));o.data=o.data.copy()
    for v in o.data.vertices:v.co*=1+.22*noise.noise(v.co*4)
    filho(o,e);p=forma('b','esfera',g,(0,.0,.235),(1.34,1.03,.36));p.data=p.data.copy()
    for v in p.data.vertices:v.co*=1+.22*noise.noise(v.co*4)
    filho(p,e);filho(forma('os','cone',pm('oss',(.92,.86,.72),.5),(.1,0,.50),(.26,.26,.10)),e);return e
def R9():   # três matérias sem vida
    zera((.012,.016,.04));sala(False);forma('fd','cubo',pm('fd',(.02,.03,.08),.9),(0,9,5),(40,.2,20));pd=tex('pde',(.35,.32,.28),(.62,.58,.50),e=3,r=.6);X=(-1.28,0,1.28);LZ=[];random.seed(5)
    for i,x in enumerate(X):y=-.0 if i==1 else .5;torno([(0,0),(.68,0),(.68,.14),(.52,.24),(.50,.85),(.64,.96),(.64,1.08),(0,1.08)],pd).location=(x,y,0);LZ.append(luz((x,y-1.0,4.5),(x,y,1.1),0,.6,((1,.6,.25),(1,.75,.4),(1,.7,.25))[i]))
    lm=tex('lm',(.05,.025,.012),(.19,.10,.045),e=5,r=.2,coat=.8);o=forma('l','esfera',lm,(X[0],.5,1.08),(1.05,1.0,.75));
    for v in o.data.vertices:v.co*=1+.25*noise.noise(v.co*5)
    b=bife();b.location=(0,0,1.06);b.scale=(.85,.95,1);L,_=trigo(330,0,.5)
    for i,(g,p) in enumerate(L):r=math.hypot(p.x,p.y);g.location=(X[2]+p.x*1.0,.5+p.y,1.11+.42*(1-r/.55)*random.random()**.5)
    F=[(forma('f','esfera',pm('ft%d'%(i%2),((1,.7,.15),(.3,.9,.5))[i%2],.3,e=2.2),(0,0,-5),(.05,)*3),i%3,random.random(),random.uniform(-.5,.5),random.uniform(-.4,.4)) for i in range(66)];R=ratinho(s=.5);R.location=(X[2],.1,1.35);c=camera(50)
    def q(u):
        for i,l in enumerate(LZ):l.data.energy=95*ez((u-.20-i*.08)/.08)
        k=ez((u-.48)/.12)
        for o,i,a,x,y in F:w=(a+u*1.9)%1;o.location=(X[i]+x*(1-.3*w)+.1*math.sin(w*9),(.5 if i!=1 else 0)+y-.3,1.3+w*2.1);o.scale=(.075*k*math.sin(math.pi*w)+.0001,)*3
        h=back((u-.6)/.1) if u>.6 else 0;R.scale=(.5*h+.0001,)*3;R.rotation_euler=(0,0,-.2+.1*math.sin(u*25));a=lp(-.28,.12,ez(u));d=lp(9.6,8.8,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(4.0,3.3,u)),(0,0,1.05))
    return q
def R10():   # dois mil anos: corredor de colunas
    zera((.015,.02,.045));mr=tex('mar',(.42,.38,.33),(.75,.70,.62),e=2.5,r=.5);ch=tex('cha',(.20,.17,.14),(.42,.36,.29),e=1.4,r=.22,coat=.4);N=15
    for i in range(N*2):
        for x in(-1,1):forma('ch','cubo',ch,(x*1.0,i*2-6,-.1),(1.96,1.96,.2),chanfro=.03)
    for x in(-3,3):forma('ch','cubo',ch,(x,22,-.1),(1.96,60,.2))
    base=None;w=pm('fg',(1,.42,.06),.5,e=8)
    for i in range(N):
        y=i*4
        for x in(-2.1,2.1):
            if base is None:base=torno([(0,0),(.55,0),(.55,.25),(.40,.36),(.36,4.5),(.5,4.7),(.6,4.95),(0,4.95)],mr,n=42,dob=lambda r,z,a:(r*(1+(.05*math.cos(a*14) if .4<z<4.5 else 0)),z));base.location=(x,y,0)
            else:o=novo('c',base.data);o.location=(x,y,0)
            forma('t','cone',pm('tc',(.12,.05,.02),.6),(x*.78,y-.2,1.95),(.10,.10,.6),r1=.25,r2=.5);forma('fg','esfera',w,(x*.78,y-.2,2.42),(.17,.17,.42))
        forma('v','cubo',mr,(0,y,5.15),(5.2,.9,.4),chanfro=.05)
        if i<8:l=bpy.data.lights.new('q','POINT');l.energy=130;l.color=(1,.52,.18);l.shadow_soft_size=.4;o=bpy.data.objects.new('q',l);COL().link(o);o.location=(0,y-.8,2.9)
    forma('luz','cubo',pm('lx',(1,.80,.5),.5,e=5),(0,62,2.6),(4.2,.1,5.2));R=ratinho(s=.8);c=camera(38)
    def q(u):y=lp(-6.5,17,u**1.25);R.location=(.42,y+4.4,.10*abs(math.sin(u*60)));R.rotation_euler=(.06*math.sin(u*120),0,math.pi+.08*math.sin(u*20));mira(c,(.25*math.sin(u*7),y,1.75),(0,y+10,1.95))
    return q
def mosca():
    e=vazio('mo');c=pm('mc',(.012,.02,.022),.25);c.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;filho(forma('m','esfera',c,(0,.06,0),(.11,.17,.10)),e);filho(forma('m','esfera',c,(0,-.05,.01),(.09,.09,.08)),e);A=pm('asa',(.8,.9,1),.2,e=.15,al=.38)
    for l in(-1,1):filho(forma('ol','esfera',pm('olm',(.5,.03,.02),.2),(l*.035,-.085,.02),(.045,)*3),e)
    a=[filho(forma('a','esfera',A,(l*.09,.08,.05),(.15,.22,.008),(0,0,l*.6)),e) for l in(-1,1)];e['a']=1;return e,a
def gaze(r=.88,n=17):   # trama de pano: fios de verdade
    m=pm('gz',(.94,.91,.82),.85)
    for i in range(-n,n+1):
        for q in(0,1):
            t=i/n*r;h=math.sqrt(max(0,r*r-t*t));cu=bpy.data.curves.new('gz','CURVE');cu.dimensions='3D';cu.bevel_depth=.008;s=cu.splines.new('POLY');s.points.add(20)
            for j,p in enumerate(s.points):v=lp(-h,h,j/20);z=.07*(1-(t*t+v*v)/(r*r))+.008*math.sin(j*math.pi+q*math.pi+i*math.pi);p.co=((t,v,z,1) if q else (v,t,z,1))
            cu.materials.append(m);yield novo('gz',cu)
def R11():   # dois potes de carne
    zera();sala();vd=pm('vd',(.93,.98,1),.02,tr=1);vd.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.12;X=(-1.12,1.12);J=[(0,.03),(.92,.03),(1.0,.12),(1.0,1.75),(.92,1.95),(.92,2.08),(1.0,2.14)]
    for x in X:o=torno(J,vd);o.location=(x,0,0);o.visible_shadow=False;b=bife();b.location=(x,0,.08);b.scale=(1.1,1.1,1.25);d=bife();d.location=(x+.1,.1,.62);d.scale=(.85,.85,1);d.rotation_euler=(.1,.1,1.2)
    G=vazio('gz')
    for o in gaze(1.0):filho(o,G)
    P=torno([(1.0,.05),(1.05,0),(1.07,-.15),(1.12,-.42)],linho(),n=110,dob=lambda r,z,a:(r+.05*math.sin(a*19)*(-z)*2.2,z*(1+.25*math.sin(a*4))));P.parent=G;co=torno([(1.03,-.15),(1.08,-.17),(1.08,-.21),(1.03,-.23)],pm('cd',(.55,.30,.10),.8));co.parent=G;M=[mosca() for _ in range(13)];random.seed(7);Q=[(random.random()*6,random.uniform(.5,1.05),random.uniform(.8,1.5),random.uniform(-.2,.6)) for _ in M];vela(0,2.4,1.3);c=camera(50)
    def q(u):
        k=ez((u-.40)/.16);G.location=(X[1],0,lp(6.2,2.13,k));G.rotation_euler=(.25*(1-k),.2*(1-k),0)
        for i,((e,a),(f,r,v,z)) in enumerate(zip(M,Q)):
            l=i%2;t=u*17*v+f;ent=ez((u-.24)/.2);h=2.55+z
            if l==0 and i>3:h=lp(h,.95+.16*(i%4),ez((u-.45-i*.012)/.15));r=lp(r,.45,ez((u-.45)/.15))
            e.location=(X[l]+r*math.cos(t)+(1-ent)*(-5 if l==0 else 5),r*.8*math.sin(t)-(.15),h+.12*math.sin(t*2.3));e.rotation_euler=(0,.2*math.sin(t),t+math.pi/2+math.pi/2);e.scale=(1.25,)*3
            for j,w in enumerate(a):w.rotation_euler=(0,(1 if j else -1)*.7*math.sin(u*700+i),(1 if j else -1)*.6)
        s=lp(-.22,.14,ez(u));d=lp(10.2,9.4,ez(u));mira(c,(d*math.sin(s),-d*math.cos(s),3.1),(0,0,1.55))
    return q
def R12():   # a gaze de perto
    zera((.01,.012,.02));b=bife();b.location=(0,0,-1.15);b.scale=(1.2,1.2,1.2);sum(1 for _ in gaze(1.9,36));luz((-3,-3,4),(0,0,0),230,1.5,(1,.7,.4));luz((3,2,3),(0,0,0),130,1.5,(.45,.6,1));luz((0,0,-.3),(0,0,-1.2),18,.8,(1,.35,.2));M=[mosca() for _ in range(6)];P=[(-.55,.35),(.5,-.1),(.05,.75),(-.2,-.5),(.7,.6),(-.8,-.2)];ov=pm('ov',(.96,.92,.82),.4,e=.25);random.seed(3);V=[(forma('o','esfera',ov,(P[i%4][0]+random.uniform(-.18,.18),P[i%4][1]+random.uniform(-.18,.18)+.15,.10),(.001,)*3),random.uniform(0,1)) for i in range(34)];c=camera(50)
    def q(u):
        for i,((e,a),(x,y)) in enumerate(zip(M,P)):
            k=ez((u+.25-i*.05)/.25);e.location=(x+(1-k)*2,y+.03*math.sin(u*30+i),.13+(1-k)*1.5);e.scale=(1.9,)*3;e.rotation_euler=(0,0,i*1.3+.25*math.sin(u*14+i*2))
            for j,w in enumerate(a):w.rotation_euler=(0,(1 if j else -1)*(.08+.5*(1-k)*math.sin(u*500)),(1 if j else -1)*.35)
        for o,t in V:s=ez((u-.25-.35*t)/.08);o.scale=(.05*s+.0001,.05*s+.0001,.10*s+.0001);o.rotation_euler=(1.3,0,t*6)
        mira(c,vl((-.5,-3.4,3.3),(.15,-1.9,2.3),ez(u)),(0,.12,0))
    return q
def R13():   # rato de perto + placa que vira o logo
    zera();sala();p=pote();p.location=(-1.9,2.6,0);N=pano(linho());N.location=(-1.9,2.6,2.4);f=vela(2.5,2.4,1.2);r=ratinho(s=1.35);r.location=(.72,-.6,0);md=tex('mo',(.12,.045,.02),(.30,.13,.05),(1,.2,1),6,.5,.5);D=forma('ds','cone',pm('ds',(.99,.93,.84),.5,e=.22),(0,1.3,3.55),(2.3,2.3,.12),(math.pi/2,0,0));forma('dm','cone',md,(0,1.40,3.55),(2.62,2.62,.16),(math.pi/2,0,0));
    for x in(-.75,.75):forma('cd','cone',pm('cr',(.4,.25,.1),.8),(x,1.42,6.2),(.05,.05,3.4))
    luz((0,-3,5.5),(0,1.3,3.5),130,1.5,(1,.85,.6));c=camera(48)
    def q(u):
        t=math.sin(u*30);r.rotation_euler=(-.10+.04*math.sin(u*55),.13*math.sin(u*9),-.30+.28*math.sin(u*7));r.location=(.75,-.7,.02*abs(t));f.scale=(.13,.13,.36*(1+.14*math.sin(u*60)));k=ez((u-.50)/.18);mira(c,vl((.1,-5.6,1.7),(0,-7.0,3.0),k),vl((.45,0,1.35),(0,1.3,2.75),k));grava_esp(u,c,(0,1.23,3.55),1.15)
    return q
if __name__=='__main__':
    i=sys.argv[1];q=globals()['R'+i]()
    if sys.argv[2]=='t':
        cena(270,480,8);S=bpy.context.scene;S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12
        for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/r{i}_{u}.jpg')
    else:
        N=int(sys.argv[3]);S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4 if i in('2','11') else 3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4 if i in('2','11') else 2;os.makedirs(PY+'qr/'+i,exist_ok=True)
        for f in range(N):
            q(f/(N-1))
            if os.path.exists(PY+f'qr/{i}/{f:03d}.jpg'):continue
            foto(f'qr/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'espr.json','w'))
