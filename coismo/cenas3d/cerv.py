import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from base import *
import cenas as Z,random
from cenas import forma,filho,vazio,novo,pm,ez,lp,vl,COL,estudio
AZ=(.03,.30,1);AM=(1,.62,.05);LA=(1,.20,.02);TUDO=('cerebroD','cerebroE','cerebelo','tronco','hipofise','rimD','rimE','ureter','bexiga','cranio','osso','arteria','veia')
HIP=Vector((0,-.06,5.29));BEX=Vector((0,.07,-1.9));ESP=[]
def corpo(*n):
    abre('rim')
    for x in TUDO:O(x).hide_render=x not in n
    for x,k in(('rimD',2),('rimE',2),('bexiga',3),('hipofise',2)):d=O(x).modifiers.new('s','SUBSURF');d.levels=d.render_levels=k
def acende(n,c,f):
    b=O(n).data.materials[0].node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f
def fantasma(z0=-1.7,z1=-.7,c=(.25,.55,1),f=.75):   # pele de vidro: só o contorno acende; some antes do quadril
    with bpy.data.libraries.load(PY+'blend/corpo.blend') as(a,b):b.objects=['pele']
    o=b.objects[0];COL().link(o);import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<z0-.02 and abs(v.co.x)<1.95],context='VERTS');bm.to_mesh(o.data);bm.free();m=bpy.data.materials.new('ft');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.32;pw=N('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.2;L(lw.outputs['Facing'],pw.inputs[0])
    g=N('ShaderNodeNewGeometry');s=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],s.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=z0;r.inputs[2].default_value=z1;L(s.outputs[2],r.inputs[0])
    k=N('ShaderNodeMath');k.operation='MULTIPLY';L(pw.outputs[0],k.inputs[0]);L(r.outputs[0],k.inputs[1]);em=N('ShaderNodeEmission');em.inputs[0].default_value=(*c,1);em.inputs[1].default_value=f;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(k.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(em.outputs[0],mx.inputs[2]);ou=N('ShaderNodeOutputMaterial');L(mx.outputs[0],ou.inputs[0])
    o.data.materials.clear();o.data.materials.append(m);o.visible_shadow=False;return o
def trilho(P):
    P=[Vector(p) for p in P];d=[0]
    for a,b in zip(P,P[1:]):d.append(d[-1]+(b-a).length)
    def f(u):
        x=max(0,min(.9999,u))*d[-1]
        for i in range(len(P)-1):
            if x<=d[i+1]:return P[i].lerp(P[i+1],(x-d[i])/max(1e-6,d[i+1]-d[i]))
        return P[-1]
    return f
def ureter(l):   # linha central do canal a partir da malha
    B={}
    for v in O('ureter').data.vertices:
        if v.co.x*l>0:B.setdefault(int((v.co.z+3)/.16),[]).append(v.co)
    return trilho([sum(B[k],Vector())/len(B[k]) for k in sorted(B,reverse=True)]+[BEX+Vector((0,0,.05))])
def gotas(n,c,r,e=2.2,nome='gt'):
    m=pm(nome,c,.15,e=e*.30);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.8;return [forma(nome,'esfera',m,(0,0,0),(r,)*3) for _ in range(n)],m
def cheia(k,p=0):   # bexiga enche: cresce para cima e para a frente
    o=O('bexiga');s=lp(.72,1.5,k)*(1+.02*p);
    for v in(0,):o.scale=(s,s,s);o.location=BEX-BEX*s+Vector((0,-.10*k,.33*(s-1)))
def mesa(c=(.05,.07,.12)):
    bpy.ops.wm.read_factory_settings(use_empty=True);mundo((.012,.03,.055),1);forma('mesa','cubo',pm('ms',c,.28),(0,0,-.05),(30,30,.1));forma('fundo','cubo',pm('fd',(.03,.09,.17),.8),(0,9,5),(40,.2,20));luz((-5,-6,7),(0,0,1.5),700,4,(1,.9,.78));luz((6,-3,4),(0,0,1.5),420,4,(.4,.62,1));luz((0,6,5),(0,0,1.5),900,4,(1,.55,.2))
def vidro(n='vd'):
    m=pm(n,(.93,.97,1),.02,tr=1);m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.18;return m
def copo(x,y,r,h,cor,nivel,e=.25):
    v=forma('copo','cone',vidro(),(x,y,h/2),(1,1,h),r1=r*.86,r2=r);v.visible_shadow=False;k=h*nivel;q=pm('lq',cor,.08,e=e*.6,tr=.55);l=forma('liq','cone',q,(x,y,.06+k/2),(1,1,k),r1=r*.80,r2=r*(.80+.12*nivel));return l
# ================= CENAS
def C0():
    corpo('osso','rimD','rimE','ureter','bexiga','arteria','veia');fantasma(-1.5,-.6);estudio();c=camera(50);U=[ureter(-1),ureter(1)];G,_=gotas(26,AM,.075)
    def q(u):
        k=ez(u*1.25);p=math.sin(u*26);cheia(k,p);acende('bexiga',AM,lp(.05,1.5,k)*(1+.15*p));acende('rimD',LA,.12);acende('rimE',LA,.12);acende('ureter',AM,.35)
        for i,g in enumerate(G):g.location=U[i%2]((i/26+u*2.0)%1)+Vector((0,-.06,0))
        a=lp(-.32,.12,ez(u));d=lp(9.0,6.2,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(.9,-.5,u)),(0,0,lp(-.2,-1.1,ez(u))))
    return q
def C1():
    corpo('osso','rimD','rimE','ureter','bexiga','arteria','veia','cerebroD','cerebroE','cerebelo','tronco','hipofise');fantasma();estudio();luz((-3,-6,9),(0,0,5.6),420,3,(1,.92,.85));O('osso').hide_render=False;c=camera(50);cheia(.9)
    # sem crânio na frente: tira os ossos acima do pescoço
    import bmesh;b=bmesh.new();b.from_mesh(O('osso').data);bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z>4.55 or(v.co.z>3.95 and v.co.y<.05)],context='VERTS');b.to_mesh(O('osso').data);b.free()
    def q(u):
        k=ez((u-.28)/.42);acende('bexiga',AM,lp(1.3,.05,ez(u/.45)));g=ez((u-.5)/.25)*(1+.18*math.sin(u*30))
        for n in('cerebroD','cerebroE','cerebelo'):acende(n,LA,.42*g)
        a=lp(.12,-.55,k);d=lp(5.6,5.2,k)+1.6*math.sin(math.pi*k);z=lp(-1.35,5.35,k);mira(c,(d*math.sin(a),-d*math.cos(a),z+.25),(0,0,z))
    return q
def cabeca(seco=False):
    corpo('cerebroE','tronco','cerebelo','hipofise');fantasma(3.6,4.6);estudio();luz((-7,-2,8),(0,0,5.5),520,4,(1,.93,.86));luz((-3,-7,4),(0,0,5.3),200,3,(.5,.7,1));c=camera(50);G,m=gotas(46,AZ,.05,3);random.seed(3);R=[(random.random(),random.uniform(-1,1),random.uniform(-1,1),random.uniform(.7,1.3)) for _ in G]
    F=trilho([HIP,HIP+Vector((-.05,.06,-.25)),(-.08,.05,4.5),(-.1,.05,3.4)])
    return c,G,m,R,F
def C2():
    c,G,m,R,F=cabeca()
    def q(u):
        g=ez((u-.16)/.2);s=1+.12*math.sin(u*34)*g;O('hipofise').scale=(s*1.25,)*3;O('hipofise').location=HIP-HIP*s*1.25;acende('hipofise',LA,lp(.1,2.6,g))
        for x,(a,b,d,v) in zip(G,R):
            w=(u-.52)/.48*1.7*v-a;on=0<w<1;x.scale=((.05*v if on else 0),)*3;x.location=F(w*.8)+Vector((-.12+.10*b,.13*d,0))*min(1,max(0,w)*5)
        a=lp(-1.25,-1.5,u);d=lp(5.0,2.7,ez(u*1.15));mira(c,Vector((d*math.sin(a),-d*math.cos(a),lp(5.7,5.35,u))),vl((0,-.05,5.45),(0,-.03,5.13),ez(u*1.1)))
    return q
CAM=[HIP,(-.08,.05,4.6),(-.12,-.02,3.6),(0,.02,2.9),(.05,.1,1.6),(.04,.05,.75)]
def C3():
    corpo('osso','rimD','rimE','ureter','arteria','veia','bexiga');fantasma();estudio();c=camera(50);cheia(.1);G,m=gotas(60,AZ,.075,3.2);random.seed(8);R=[(random.random(),random.uniform(-1,1),random.uniform(-1,1),random.uniform(.85,1.15)) for _ in G]
    T=[trilho(CAM+[(l*.35,.0,.35),(l*.62,.08,.28)]) for l in(-1,1)]
    def q(u):
        z=lp(4.7,.35,ez(u*1.35));g=ez((u-.5)/.3)*(1+.15*math.sin(u*30));acende('rimD',AZ,.30*g);acende('rimE',AZ,.30*g)
        for i,(x,(a,b,d,v)) in enumerate(zip(G,R)):
            w=(u*1.9+a*.9-.25)*v*.8;on=0<w<1;x.scale=((.075 if on else 0),)*3;x.location=T[i%2](w)+Vector((.07*b,-.55+.05*d,0))
        a=lp(-.45,.18,ez(u));d=lp(6.2,4.9,u);mira(c,(d*math.sin(a),-d*math.cos(a),z+.3),(0,0,z))
    return q
def rins():
    corpo('rimD','rimE','ureter','arteria','veia','bexiga','osso');fantasma(-1.7,-.7,f=.5);estudio();cheia(.15);luz((-3,-6,2),(0,0,.3),260,3,(1,.9,.8));return camera(50)
def C4():
    c=rins();G,m=gotas(110,AZ,.055,2.6);random.seed(2);R=[(random.random(),random.uniform(-1,1),random.uniform(-1,1)) for _ in G]
    E=[trilho([(0,.05,2.6),(.02,.05,.9),(l*.3,-.05,.42),(l*.62,.05,.3),(l*.72,.1,-.05),(l*.4,.0,.15),(l*.05,-.02,.9),(-.12,0,2.6)]) for l in(-1,1)]
    def q(u):
        s=1+.035*math.sin(u*40)
        for n,cx in(('rimD',Vector((-.59,.11,.19))),('rimE',Vector((.61,.2,.37)))):O(n).scale=(s,)*3;O(n).location=cx-cx*s;acende(n,LA,.22+.1*math.sin(u*40))
        for i,(x,(a,b,d)) in enumerate(zip(G,R)):x.location=E[i%2]((a+u*2.6)%1)+Vector((.09*b,-.42+.07*d,.05*b))
        a=lp(-.5,.35,u);d=lp(4.6,3.7,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(.9,.45,u)),(0,0,.32))
    return q
def C5():
    c=rins();G,_=gotas(90,AZ,.055,2.6);Y,_=gotas(8,AM,.07,2.6,'am');random.seed(6);R=[(random.random(),random.uniform(-1,1),random.uniform(-1,1)) for _ in G];U=[ureter(-1),ureter(1)]
    E=[trilho([(l*.62,.05,.28),(l*.35,-.02,.4),(l*.05,-.03,.8),(-.1,0,3.0)]) for l in(-1,1)]
    def q(u):
        acende('rimD',AZ,.18);acende('rimE',AZ,.18);acende('ureter',AM,lp(0,.5,ez((u-.45)/.2)))
        for i,(x,(a,b,d)) in enumerate(zip(G,R)):x.location=E[i%2]((a+u*1.8)%1)+Vector((.1*b,-.42+.07*d,.05*b))
        for i,x in enumerate(Y):
            w=(u-.42)*1.5-i*.09;x.scale=((.07 if 0<w<1 else 0),)*3;x.location=U[i%2](w)+Vector((0,-.1,0))
        a=lp(.35,-.15,u);d=lp(3.9,5.6,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(.6,.1,u)),(0,0,lp(.5,-.35,ez(u))))
    return q
def C6():   # o álcool chega e cala a glândula
    c,G,m,R,F=cabeca();l=luz((-4,-3,3),(0,0,5.2),0,3,(1,.5,.06));B,_=gotas(44,(1,.28,.01),.06,1.2,'alc')
    def q(u):
        k=ez((u-.40)/.16);l.data.energy=700*ez((u-.08)/.3);acende('hipofise',tuple(vl(LA,(.02,.02,.05),k)),lp(2.4,0,k));m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=lp(.95,.0,k);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*vl(AZ,(.05,.06,.09),k),1)
        for x,(a,b,d,v) in zip(G,R):
            uu=min(u,.46)+.02*u;w=(uu*1.9*v+a)%1;x.scale=(.05*v*(1-.35*k),)*3;x.location=F(w*.8)+Vector((-.12+.10*b,.13*d,-1.2*max(0,u-.5)**2*3))
        for i,x in enumerate(B):
            a=i*2.399;r=lp(1.5,.16+.10*(i%4),ez((u-.03-(i%9)*.012)/.36));x.location=HIP+Vector((-.35-.10*(i%3),r*math.cos(a+u*2.2),r*math.sin(a+u*2.2)-.02));x.scale=(.045+.02*(i%3),)*3
        a=lp(-1.5,-1.28,u);d=lp(2.7,3.3,u);mira(c,Vector((d*math.sin(a),-d*math.cos(a),5.4)),(0,-.03,5.15))
    return q
def C7():   # as portinhas de água, bem de perto
    import bmesh
    from mathutils import noise
    bpy.ops.wm.read_factory_settings(use_empty=True);mundo((.02,.03,.05),1);luz((-4,-6,5),(0,0,0),520,3,(1,.85,.75));luz((5,-4,-2),(0,0,0),260,3,(.4,.6,1));c=camera(45)
    t=pm('tec',(.62,.20,.17),.32);t.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.5
    P=[(x*1.5+(.75 if z%2 else 0),(z)*1.3) for z in range(-3,4) for x in range(-3,3)]
    w=forma('par','grade',t,n=230);w.rotation_euler=(math.pi/2,0,0)
    for v in w.data.vertices:
        x,z=v.co.x*13,v.co.y*13;d=min(math.hypot(x-a,z-b) for a,b in P);h=.16*noise.noise((x*1.3,z*1.3,0))+.05*noise.noise((x*5,z*5,2));v.co=(x,z,(h+.20*math.exp(-((d-.62)/.16)**2)) if d>.46 else -.9)
    esc=pm('esc',(.02,.10,.25),.5,e=.5);fol=pm('fol',(.80,.36,.05),.35);aro=pm('aro',(1,.62,.22),.3,e=.35);D=[]
    def meia(s):
        me=bpy.data.meshes.new('mf');V=[(0,0,0)]+[(s*(-.47+.47*math.sin(j*math.pi/20)),0,-.47*math.cos(j*math.pi/20)) for j in range(21)]
        V=[(s*(.47-.47*math.sin(j*math.pi/20)) if 0 else s*.47-s*.47*math.sin(j*math.pi/20),0,-.47*math.cos(j*math.pi/20)) for j in range(21)];me.from_pydata([(x-s*.47,y,z) for x,y,z in [(s*.47*math.sin(j*math.pi/20)+0,0,-.47*math.cos(j*math.pi/20)) for j in range(21)]],[],[tuple(range(21))]);return me
    for i,(a,b) in enumerate(P):
        for s in(-1,1):o=novo('f',meia(s),fol);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.07;d.offset=0;o.location=(a+s*.47,-.12,b);D.append((o,s,(i*7)%5))
    bpy.ops.mesh.primitive_torus_add(major_radius=.50,minor_radius=.065,major_segments=40,minor_segments=12,rotation=(math.pi/2,0,0));to=bpy.context.object;to.data.materials.append(aro);to.data.polygons.foreach_set('use_smooth',[True]*len(to.data.polygons));to.location=(P[0][0],-.17,P[0][1])
    for a,b in P[1:]:o=novo('to',to.data);o.location=(a,-.17,b);o.rotation_euler=to.rotation_euler
    G,_=gotas(200,AZ,.19,1.6);random.seed(1);R=[(random.choice(P),random.random(),random.uniform(-.2,.2),random.uniform(-.2,.2),random.uniform(.7,1.2)) for _ in G]
    def q(u):
        for o,s,j in D:k=ez((u-.52-j*.028)/.075);o.rotation_euler=(0,0,s*lp(1.75,0,k)*(1))
        for x,(p,a,b,d,v) in zip(G,R):
            w=(a+u*1.7)%1;nasc=u-w/1.7;y=lp(.75,-5.2,w);preso=nasc>.55 or(u>.55 and y>-.25);x.scale=(0 if preso else .17*v*min(1,w*9),)*3;x.location=(p[0]+b*(1+w*2),y,p[1]+d*(1+w*2)-w*w*.4)
        sh=.05*math.exp(-abs(u-.62)*22)*math.sin(u*300);mira(c,vl((-1.7,-6.6,.7),(.3,-5.1,.1),ez(u))+Vector((sh,0,sh)),(0,0,0))
    return q
def C8():   # a água desce direto
    corpo('rimD','rimE','ureter','bexiga','osso','arteria','veia');fantasma(-1.5,-.6,f=.5);estudio();c=camera(50);U=[ureter(-1),ureter(1)];G,_=gotas(130,(.10,.45,1),.085,2.2);random.seed(4);R=[(random.random(),random.uniform(-1,1),random.uniform(-1,1)) for _ in G]
    def q(u):
        k=ez((u-.35)/.6);cheia(k*1.1,math.sin(u*40));acende('bexiga',AM,lp(.1,1.7,k));acende('ureter',AZ,.6);acende('rimD',LA,.15);acende('rimE',LA,.15)
        for i,(x,(a,b,d)) in enumerate(zip(G,R)):
            w=u*3.2-a*2.2;w=w%1 if w>0 else -1;x.scale=((.085 if w>=0 else 0),)*3;x.location=U[i%2](w)+Vector((.07*b,-.10+.05*d,0))
        a=lp(.4,-.2,ez(u));z=lp(.35,-1.25,ez(u*1.2));d=lp(3.6,4.3,u);mira(c,(d*math.sin(a),-d*math.cos(a),z+.5),(0,0,z))
    return q
def C9():   # copo medidor + lata lisa
    mesa();H=3.0;v=forma('bq','cone',vidro(),(.42,0,H/2+.02),(1,1,H),r1=.95,r2=.95);v.visible_shadow=False;b=pm('mk',(1,1,1),.4,e=.8);aco=pm('lt',(.86,.58,.14),.22,1);aco2=pm('lt2',(.8,.82,.85),.2,1)
    for i in range(1,7):forma('m','cubo',b,(.42+.0,-.955,.06+i*.42),(.62 if i%2==0 else .36,.02,.035))
    lq=pm('lq',(1,.60,.05),.08,e=.2,tr=.5);l=forma('lq','cone',lq,(.42,0,.5),r1=.89,r2=.89);forma('ld','cone',aco,(-1.18,.5,1.05),(1,1,1.8),r1=.56,r2=.56);forma('l2','cone',aco2,(-1.18,.5,2.02),(1,1,.16),r1=.56,r2=.45);forma('l3','cone',aco2,(-1.18,.5,.08),(1,1,.16),r1=.45,r2=.56);forma('l4','cone',aco2,(-1.18,.5,2.11),(1,1,.04),r1=.46,r2=.46);G,_=gotas(16,AM,.13,1.2);c=camera(50)
    def q(u):
        h=lp(.1,2.52,ez(u/.55) if u<.55 else 1)+.02*math.sin(u*30);l.scale=(1,1,h);l.location=(.42,0,.05+h/2)
        for i,x in enumerate(G):w=(i/16+u*4)%1;y=lp(5.2,h,w*w);x.location=(.42+.05*math.sin(i*4),0,y);x.scale=(.11,.11,.17 if u<.62 else 0) if u<.62 else (0,0,0)
        a=lp(-.35,.22,ez(u));d=lp(9.6,8.4,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(3.2,2.5,u)),(0,0,1.75))
    return q
def C10():   # o selo que não existe
    corpo('bexiga','ureter','osso','rimD','rimE','arteria','veia');fantasma(-1.5,-.6,f=.5);estudio();c=camera(50);cheia(.75);acende('bexiga',AM,.5);cera=pm('cera',(.80,.03,.03),.28);luz((-2.5,-5,.2),(0,-1.1,-1.6),130,1.2,(1,.85,.75));cera.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.7;K=[];N=14;O0=Vector((0,-1.15,-1.62));random.seed(2)
    for j in range(N):
        a0,a1=j*2*math.pi/N,(j+1)*2*math.pi/N;r=.46+.05*math.sin(j*2.3);r1=.46+.05*math.sin((j+1)*2.3);me=bpy.data.meshes.new('cc');me.from_pydata([(0,0,0),(r*math.cos(a0),0,r*math.sin(a0)),(r*math.cos((a0+a1)/2)*1.03,0,r*math.sin((a0+a1)/2)*1.03),(r1*math.cos(a1),0,r1*math.sin(a1))],[],[(0,1,2,3)]);o=novo('cc',me,cera);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.16;d.offset=0;bb=o.modifiers.new('b','BEVEL');bb.width=.03;bb.segments=2;K.append((o,(a0+a1)/2,random.uniform(.7,1.4)))
    X=pm('xx',(1,.62,.15),.3,.6,e=.25);an=[filho(forma('a','cone',X,(0,-.08,0),(.60,.60,.03),(math.pi/2,0,0),liso=False),vazio('v')),forma('a','cone',cera,(0,-.09,0),(.52,.52,.05),(math.pi/2,0,0),liso=False)];g=[forma('e','esfera',X,(0,0,0),(.2,.06,.2)),forma('e','cone',X,(0,0,0),(.2,.2,.24),(0,0,0),r1=.5,r2=0)]
    def q(u):
        k=max(0,(u-.63)/.37);s=back0(u/.12);p=O0+Vector((0,0,.02*math.sin(u*20)))
        for o,a,v in K:o.location=p+Vector((math.cos(a),-.6,math.sin(a)))*2.6*v*k-Vector((0,0,2.6*k*k));o.rotation_euler=(k*7*v,k*5,k*4*v);o.scale=(s*max(0,1-k*1.25),)*3
        z=s*max(0,1-k*6);an[0].location=p+Vector((0,-.08,0));an[0].scale=(.62*z,.62*z,.03*z);an[1].location=p+Vector((0,-.10,0));an[1].scale=(.53*z,.53*z,.04*z);g[0].location=p+Vector((0,-.13,-.06));g[0].scale=(.22*z,.07*z,.22*z);g[1].location=p+Vector((0,-.13,.09));g[1].scale=(.18*z,.06*z,.22*z)
        acende('bexiga',AM,.4+.8*ez(k*2));a=lp(-.35,.2,u);d=lp(5.4,4.6,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),-1.1),(0,0,-1.45))
    return q
def back0(x):x=max(0,min(1,x));return 1+2.7*(x-1)**3+1.7*(x-1)**2
def C11():
    corpo('osso','rimD','rimE','ureter','bexiga','arteria','veia');fantasma(-1.5,-.6);estudio();c=camera(50);U=[ureter(-1),ureter(1)];G,_=gotas(70,AM,.07)
    def q(u):
        cheia(.35+.65*u);acende('bexiga',AM,.4+1.0*u);acende('ureter',AM,.4);acende('rimD',LA,.3+.15*math.sin(u*30));acende('rimE',LA,.3+.15*math.sin(u*30))
        for i,g in enumerate(G):g.location=U[i%2]((i/70*1.0+u*3)%1)+Vector((.04*math.sin(i*3),-.07,0))
        a=lp(-.7,.45,u);d=8.6;mira(c,(d*math.sin(a),-d*math.cos(a),.8),(0,0,.35))
    return q
def C12():
    mesa();A=[copo(-1.22,.5,.5,1.9,(1,.55,.04),.72,.4),copo(1.22,.5,.5,1.9,(1,.55,.04),.72,.4)]
    for x in(-1.22,1.22):forma('esp','cone',pm('es',(1,.96,.86),.7),(x,.5,.06+1.9*.72+.13),(1,1,.26),r1=.455,r2=.465)
    w=copo(0,-.55,.68,2.3,(.25,.62,1),.82,.35);G,_=gotas(10,(.35,.7,1),.11,.8);c=camera(50)
    def q(u):
        k=ez(u/.4);h=2.3*.82*max(.05,k);w.scale=(1,1,h);w.location=(0,-.55,.06+h/2)
        for i,x in enumerate(G):v=(i/10+u*5)%1;x.location=(.03*math.sin(i*5),-.55,lp(5,h,v*v));x.scale=(.1,.1,.17) if u<.38 else (0,0,0)
        a=lp(.3,-.18,ez(u));d=lp(9.4,8.2,ez(u));mira(c,(d*math.sin(a),-d*math.cos(a),lp(3,2.2,u)),(0,0,1.25))
    return q
def C13():   # a fila
    bpy.ops.wm.read_factory_settings(use_empty=True);mundo((.012,.03,.055),1);forma('ch','cubo',pm('ch',(.10,.13,.20),.3),(0,0,-.05),(30,40,.1));forma('pd','cubo',pm('pd',(.05,.16,.30),.7),(0,6,5),(30,.2,14));br=pm('bt',(.92,.90,.84),.5)
    for x in(-1.12,1.12):forma('bt','cubo',br,(x,5.8,2.05),(.24,.3,4.3),chanfro=.04)
    forma('bt','cubo',br,(0,5.8,4.2),(2.48,.3,.24),chanfro=.04);forma('pt','cubo',pm('pt',(1,.42,.07),.4),(0,5.85,2.05),(2.0,.16,4.1),chanfro=.04);forma('mc','esfera',pm('mc',(1,.8,.35),.2,1),(.72,5.68,2.0),(.24,.24,.24))
    forma('pq','cone',pm('pq',(1,.94,.85),.4,e=.35),(0,5.6,5.6),(2.1,2.1,.12),(math.pi/2,0,0));forma('pa','cone',pm('pa',(1,.62,.08),.4),(0,5.68,5.6),(2.32,2.32,.1),(math.pi/2,0,0))
    luz((0,1,8.5),(0,5.5,3),900,3,(1,.78,.5));luz((-5,-6,7),(0,1,1),700,4,(1,.9,.8));luz((6,-2,4),(0,1,1),380,4,(.4,.62,1));P=[];Q=((.98,.42,.1),(.05,.16,.75),(1,.72,.12),(.9,.85,.78),(.10,.55,.5),(.98,.42,.1))
    for i in range(6):
        e=vazio('p');m=pm('p%d'%i,Q[i],.4);filho(forma('b','cone',m,(0,0,.55),(1,1,1.1),chanfro=.05,r1=.42,r2=.24),e);filho(forma('b','esfera',m,(0,0,1.42),(.72,)*3),e)
        for s in(-1,1):filho(forma('b','esfera',m,(s*.16,.0,.05),(.26,.36,.2)),e)
        P.append((e,.9-.05*i+(.55 if i%2 else 0)-.2,4.6-i*1.25))
    c=camera(42)
    def q(u):
        for i,(e,x,y) in enumerate(P):t=u*62+i*1.7;e.location=(x+.05*math.sin(t),y,.06*abs(math.sin(t)));e.rotation_euler=(0,.10*math.sin(t),.12*math.sin(t*.5))
        k=ez((u-.55)/.22);mira(c,vl((-1.3,-9.5,3.6),(-.0,-1.0,5.35),k),vl((.1,3,2.5),(0,5.6,5.35),k));bpy.context.view_layer.update();from bpy_extras.object_utils import world_to_camera_view as W;S=bpy.context.scene;a=W(S,c,Vector((0,5.5,5.6)));b=W(S,c,Vector((1.05,5.5,5.6)));ESP.append((round(u,4),a.x,1-a.y,abs(b.x-a.x)))
    return q
if __name__=='__main__':
    i=sys.argv[1];q=globals()['C'+i]()
    if sys.argv[2]=='t':
        cena(270,480,8);bpy.context.scene.cycles.use_light_tree=False;bpy.context.scene.cycles.transparent_max_bounces=16
        for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/c{i}_{u}.jpg')
    else:
        N=int(sys.argv[3]);S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.transparent_max_bounces=16;S.cycles.max_bounces=4 if i in('9','12') else 3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=4 if i in('9','12') else 2;os.makedirs(PY+'qc/'+i,exist_ok=True)
        for f in range(N):
            if ESP is not None:q(f/(N-1))
            if os.path.exists(PY+f'qc/{i}/{f:03d}.jpg'):continue
            foto(f'qc/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'espc.json','w'))
