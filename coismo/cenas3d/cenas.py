import os,sys;sys.path.insert(0,'/tmp/claude-0/s/471437526342/scratchpad/bp3d')
from base import *
import bmesh,random
from mathutils import Matrix,noise
AP=Vector((-.52,-.03,-1.24))      # apêndice
ez=lambda x:(lambda v:v*v*(3-2*v))(max(0,min(1,x)));lp=lambda a,b,u:a+(b-a)*u;vl=lambda a,b,u:Vector(a).lerp(Vector(b),u)
COL=lambda:bpy.context.scene.collection.objects
def pm(n,c,r=.5,m=0.,e=0,al=1,tr=0):
    q=bpy.data.materials.new(n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Alpha'].default_value=al;b.inputs['Transmission Weight'].default_value=tr
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    return q
def novo(n,me,mt=None):
    o=bpy.data.objects.new(n,me);COL().link(o)
    if mt:me.materials.append(mt)
    return o
def forma(nome,tipo,mt,loc=(0,0,0),esc=(1,1,1),rot=(0,0,0),chanfro=0,liso=True,**k):
    me=bpy.data.meshes.new(nome);b=bmesh.new()
    if tipo=='cubo':bmesh.ops.create_cube(b,size=1)
    elif tipo=='esfera':bmesh.ops.create_uvsphere(b,u_segments=40,v_segments=24,radius=.5)
    elif tipo=='cone':bmesh.ops.create_cone(b,cap_ends=True,segments=40,radius1=k.get('r1',.5),radius2=k.get('r2',.5),depth=1)
    elif tipo=='grade':bmesh.ops.create_grid(b,x_segments=k.get('n',120),y_segments=k.get('n',120),size=.5)
    b.to_mesh(me);b.free();o=novo(nome,me,mt);o.location=loc;o.scale=esc;o.rotation_euler=rot
    if liso and tipo!='cubo':me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if chanfro:d=o.modifiers.new('b','BEVEL');d.width=chanfro;d.segments=3
    return o
def filho(o,p):o.parent=p;return o
def vazio(n):o=bpy.data.objects.new(n,None);COL().link(o);return o
# ---- brilho de dor nos tecidos: laranja perto de um ponto do espaço
BR=[];CAPS=[];ESP=[]
def brilho(nomes):
    for n in nomes:
        t=O(n).data.materials[0].node_tree;b=t.nodes['Principled BSDF'];g=t.nodes.new('ShaderNodeNewGeometry');d=t.nodes.new('ShaderNodeVectorMath');d.operation='DISTANCE';t.links.new(g.outputs['Position'],d.inputs[0])
        m=t.nodes.new('ShaderNodeMapRange');m.interpolation_type='SMOOTHERSTEP';m.inputs['From Min'].default_value=0;m.inputs['To Min'].default_value=1;m.inputs['To Max'].default_value=0;t.links.new(d.outputs['Value'],m.inputs['Value'])
        k=t.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';t.links.new(m.outputs[0],k.inputs[0]);t.links.new(k.outputs[0],b.inputs['Emission Strength']);BR.append((b,d,m,k))
def dor(p,raio,f,c=(1,.16,.02)):
    for b,d,m,k in BR:d.inputs[1].default_value=p;m.inputs['From Max'].default_value=raio;k.inputs[1].default_value=f*.17;b.inputs['Emission Color'].default_value=(*c,1)
def so(*nomes):
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and o.name in('pele','estomago','figado','delgado','grosso','apendice','pulmaoD','pulmaoE','coracao','musculo','osso','arteria'):o.hide_render=o.name not in nomes
def estudio():
    mundo((.012,.03,.055),1);luz((-6,-9,8),(0,0,1.5),850,5,(1,.93,.85));luz((7,-4,3),(0,0,0),420,4,(.4,.62,1));luz((0,8,6),(0,0,1.5),1300,6,(.35,.6,1));luz((-7,5,0),(0,0,0),500,4,(1,.5,.3))
def luva(lado=1,cor=(.05,.2,.62)):
    src=O('pele').data;b=bmesh.new();b.from_mesh(src);z0=-1.05
    bmesh.ops.delete(b,geom=[v for v in b.verts if not(v.co.x>2.15 and v.co.z<z0)],context='VERTS');me=bpy.data.meshes.new('luva');b.to_mesh(me);b.free()
    c=Vector((2.55,.02,-1.6));me.transform(Matrix.Translation(-c))
    if lado<0:me.transform(Matrix.Scale(-1,4,(1,0,0)));me.flip_normals()
    me.materials.clear();m=pm('luva',cor,.32);m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.5
    o=novo('luva',me,m);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.02;d.offset=1;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));mg=pm('manga',(.80,.86,.88),.75);a=forma('mg','cone',mg,(.06*lado,.18,1.35),(1,1,1.9),(-.10,0,0),r1=.36,r2=.46);a.parent=o;b2=forma('mg2','cone',mg,(.05*lado,.10,.46),(1,1,.2),(-.1,0,0),chanfro=.03,r1=.40,r2=.40);b2.parent=o;return o   # pulso na origem, dedos para -z
def bisturi():
    e=vazio('bisturi');aco=pm('aco',(.82,.85,.88),.16,1);filho(forma('cabo','cubo',aco,(0,0,1.0),(.13,.05,1.7),chanfro=.02),e)
    me=bpy.data.meshes.new('lam');P=[(-.055,0,.16),(.055,0,.16),(.075,0,-.16),(-.055,0,-.55)];V=[(x,y,z) for y in(-.008,.008) for x,_,z in P];me.from_pydata(V,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]);filho(novo('lam',me,aco),e);return e
def espelho(r=1.25,vidro=True):
    e=vazio('espelho');aco=pm('aro',(.75,.6,.35),.25,1);filho(forma('aro','cone',aco,(0,0,0),(r*2.14,r*2.14,.12),chanfro=.03),e);v=pm('vidro',(.95,.97,1),.0,1);filho(forma('vd','cone',v,(0,0,.066),(r*2,r*2,.02),liso=False),e)
    filho(forma('cb','cone',aco,(0,-r-.65,0),(.17,.17,1.35),(math.pi/2,0,0)),e);return e   # espelha para +z local
def aponta(o,p,dir,up='Y'):o.location=p;o.rotation_euler=Vector(dir).to_track_quat('Z',up).to_euler()
def reflete(e,p,cam,alvo,ruido=0):
    p=Vector(p);n=(Vector(cam)-p).normalized()+(Vector(alvo)-p).normalized();aponta(e,p,n+Vector((0,0,ruido)))
def seringa():
    e=vazio('seringa');vd=pm('tubo',(.85,.95,1),.08,tr=.9);filho(forma('t','cone',vd,(0,0,1),(.28,.28,1.2)),e);filho(forma('liq','cone',pm('liq',(.2,.6,1),.2,e=.6),(0,0,.8),(.22,.22,.75)),e);a=pm('ac',(.85,.87,.9),.15,1);filho(forma('ag','cone',a,(0,0,0),(.028,.028,.9)),e);filho(forma('emb','cone',pm('pr',(.95,.95,.97),.4),(0,0,1.75),(.09,.09,.6)),e);filho(forma('ap','cone',pm('pr2',(.95,.95,.97),.4),(0,0,2.05),(.34,.34,.05)),e);return e
def neve(tam=120,alt=1.,mar=False):
    m=bpy.data.materials.new('neve');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.72,.82,.95,1);b.inputs['Roughness'].default_value=.6;no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=60;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.25;t.links.new(no.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    o=forma('neve','grade',m,n=260);
    for v in o.data.vertices:
        x,y=v.co.x*tam,v.co.y*tam;r=math.hypot(x,y);h=noise.noise((x*.09,y*.09,0))*1.1+noise.noise((x*.35,y*.35,3))*.22+max(0,(y-24)*.0)+(max(0,noise.noise((x*.05,y*.04,9)))*9*ez((r-22)/22));v.co=(x,y,h*ez((r-2.6)/5)*alt)
    return o
def ceu():
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;L=t.links.new;tc=t.nodes.new('ShaderNodeTexCoord');s=t.nodes.new('ShaderNodeSeparateXYZ');L(tc.outputs['Generated'],s.inputs[0]);r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.07,.15,.30,1);e[1].position=.6;e[1].color=(.004,.008,.03,1);L(s.outputs[2],r.inputs[0])
    mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(5,5,.7);L(tc.outputs['Generated'],mp.inputs[0]);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=3;n.inputs['Distortion'].default_value=1.2;n.noise_dimensions='4D';L(mp.outputs[0],n.inputs['Vector']);c=t.nodes.new('ShaderNodeValToRGB');q=c.color_ramp.elements;q[0].position=.52;q[0].color=(0,0,0,1);q[1].position=.75;q[1].color=(.05,.75,.42,1);L(n.outputs[0],c.inputs[0])
    f=t.nodes.new('ShaderNodeValToRGB');z=f.color_ramp.elements;z[0].position=.08;z[0].color=(0,0,0,1);z[1].position=.3;z[1].color=(1,1,1,1);k=z.new(.7);k.color=(0,0,0,1);L(s.outputs[2],f.inputs[0])
    mu=t.nodes.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L(c.outputs[0],mu.inputs[6]);L(f.outputs[0],mu.inputs[7]);ad=t.nodes.new('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=1;L(r.outputs[0],ad.inputs[6]);L(mu.outputs[2],ad.inputs[7])
    vo=t.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=130;L(tc.outputs['Generated'],vo.inputs['Vector']);st=t.nodes.new('ShaderNodeMath');st.operation='LESS_THAN';st.inputs[1].default_value=.045;L(vo.outputs['Distance'],st.inputs[0]);a2=t.nodes.new('ShaderNodeMix');a2.data_type='RGBA';a2.blend_type='ADD';a2.inputs[0].default_value=.8;L(ad.outputs[2],a2.inputs[6]);L(st.outputs[0],a2.inputs[7]);L(a2.outputs[2],t.nodes['Background'].inputs[0]);return n
def base():
    v=pm('verm',(.62,.09,.05),.5);n=pm('nv',(.85,.91,1),.7);jan=pm('jan',(1,.62,.22),.4,e=9);esc=pm('esc',(.10,.09,.09),.6);br=pm('br',(.85,.85,.82),.6)
    forma('casa','cubo',v,(0,0,1.35),(4.6,3,2.1),chanfro=.06);forma('faixa','cubo',br,(0,0,.62),(4.68,3.06,.16));forma('teto','cubo',n,(0,0,2.52),(5.1,3.5,.34),chanfro=.15)
    for x in(-1.9,1.9):
        for y in(-1.1,1.1):forma('pe','cubo',esc,(x,y,.15),(.2,.2,.7))
    for x in(-1.45,1.5):forma('mol','cubo',br,(x,-1.5,1.5),(.98,.1,.88),chanfro=.02);forma('j','cubo',jan,(x,-1.54,1.5),(.8,.08,.7));forma('g','cubo',br,(x,-1.6,1.5),(.05,.04,.7));forma('g','cubo',br,(x,-1.6,1.5),(.8,.04,.05))
    forma('porta','cubo',esc,(0,-1.52,1.18),(.95,.1,1.65),chanfro=.03);forma('deg','cubo',esc,(0,-1.9,.24),(1.2,.7,.12));forma('cham','cone',esc,(1.5,.6,3),(.3,.3,.9));forma('ant','cone',br,(-1.7,.5,4.1),(.05,.05,3));
    for z in(4.6,5.1,5.5):forma('ant2','cubo',br,(-1.7,.5,z),(1.1-(z-4.6)*.5,.04,.04))
    for i,(x,y) in enumerate(((-3.6,-1.4),(-3.1,-1.9),(3.5,-1.6))):forma('barril','cone',pm('ba',(.12,.28,.5) if i%2 else (.75,.4,.05),.45),(x,y,.55),(.66,.66,.95))
    l=bpy.data.lights.new('q','POINT');l.energy=420;l.color=(1,.6,.25);l.shadow_soft_size=.6;o=bpy.data.objects.new('q',l);COL().link(o);o.location=(0,-3.6,1.5)
def navio():
    e=vazio('navio');h=pm('casco',(.05,.07,.11),.4);r=pm('rj',(.5,.05,.04),.5);b=pm('bra',(.88,.88,.85),.5);j=pm('jn',(1,.7,.3),.4,e=7)
    me=bpy.data.meshes.new('casco');X=[(-5,1.0),(-3,1.25),(1.5,1.25),(3.6,.8),(5.4,.02)];V=[];F=[]
    for x,w in X:V+=[(x*.95,-w*.72,-.6),(x*.95,w*.72,-.6),(x*(1.06 if x>3 else 1),w,1.35+(.35 if x>3 else 0)),(x*(1.06 if x>3 else 1),-w,1.35+(.35 if x>3 else 0))]
    for i in range(len(X)-1):
        a=i*4;c=a+4
        for q in range(4):F.append((a+q,a+(q+1)%4,c+(q+1)%4,c+q))
    F+=[(0,1,2,3),(19,18,17,16)];me.from_pydata(V,[],F);filho(novo('casco',me,h),e);filho(forma('fx','cubo',r,(-.4,0,.05),(8.2,2.3,.25)),e)
    filho(forma('s1','cubo',b,(-2.6,0,2.1),(3,2,1.5),chanfro=.08),e);filho(forma('s2','cubo',b,(-2.4,0,3.2),(2.1,1.7,.9),chanfro=.08),e);filho(forma('ch','cone',r,(-3.2,0,4.3),(.75,.75,1.5)),e);filho(forma('ch2','cone',h,(-3.2,0,5),(.78,.78,.25)),e);filho(forma('ms','cone',b,(1.9,0,3),(.1,.1,3.6)),e);filho(forma('ms2','cone',b,(-1.6,0,4.6),(.07,.07,2.2)),e)
    for x in(-3.7,-3.1,-2.5,-1.9):
        for z in(1.9,2.4):filho(forma('jn','cubo',j,(x,-1.0,z),(.24,.06,.2)),e);
        filho(forma('jn','cubo',j,(x+.35,-.87,3.3),(.24,.06,.26)),e)
    filho(forma('jt','cubo',j,(-4.12,0,2.2),(.05,1.3,.3)),e);return e

# ================= PLANOS: monta() uma vez, quadro(u) por quadro
def torso_deitado():pass
def P0():   # gancho: bisturi chega na barriga em dor, espelho ao lado
    abre();so('musculo','osso','grosso','delgado','apendice','figado','estomago','pulmaoD','pulmaoE','arteria');estudio();brilho(['musculo','delgado','grosso']);c=camera(50);h=luva(1);b=bisturi();e=espelho(.72)
    for o in e.children:o.visible_shadow=False
    def q(u):
        k=ez(u*1.25);dor((-.75,-.85,-1.15),1.15,5.5+2.2*math.sin(u*19));p=vl((-2.7,-3.7,.7),(-.86,-1.12,-1.02),k);aponta(b,p,(-.62,-.75,.75));h.location=p+Vector((-.62,-.72,2.12));h.rotation_euler=(-.12,.02,.75)
        C=vl((-.9,-9.6,.8),(-1.1,-8.0,.2),ez(u));reflete(e,(.98,-1.7,-1.15),C,(-.55,-.95,-1.0));mira(c,C,vl((-.1,0,.05),(-.12,0,-.45),ez(u)))
    return q
def P1():   # casinha perdida no gelo: afasta
    bpy.ops.wm.read_factory_settings(use_empty=True);n=ceu();neve(170);base();luz((-14,-8,12),(0,0,1),2600,9,(.5,.7,1));c=camera(40)
    def q(u):n.inputs['W'].default_value=u*.5;k=ez(u);mira(c,vl((-1.6,-9,1.7),(-7,-42,9),k),vl((.1,0,2.3),(0,0,5),k))
    return q
def P2():   # a base, de perto
    bpy.ops.wm.read_factory_settings(use_empty=True);n=ceu();neve(170);base();luz((-14,-8,12),(0,0,1),2600,9,(.5,.7,1));c=camera(42)
    def q(u):n.inputs['W'].default_value=1+u*.6;mira(c,vl((5.4,-13.5,1.3),(-2.6,-13,1.9),u),(0,0,3.1))
    return q
def P3():   # o navio vai embora
    bpy.ops.wm.read_factory_settings(use_empty=True);n=ceu();a=pm('agua',(.015,.06,.10),.12);t=a.node_tree;no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=140;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;t.links.new(no.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']);forma('mar','grade',a,(0,30,0),(260,260,1),n=4)
    g=pm('gelo',(.75,.86,.97),.5);random.seed(4)
    for i in range(110):
        x=random.uniform(-26,26);y=random.uniform(-9,60)
        if abs(x-1)<4.2 and y>-2:continue
        s=random.uniform(.6,2.8);forma('pl','cone',g,(x,y,.02),(s*random.uniform(1,1.7),s,.3),(0,0,random.random()*3),liso=False).data.shade_flat()
    s=navio();s.rotation_euler=(0,0,1.25);luz((-14,-6,12),(0,8,1),3200,9,(.55,.72,1));c=camera(42)
    def q(u):s.location=vl((.4,4,0),(3.6,17,0),u);s.rotation_euler[0]=.02*math.sin(u*6);mira(c,(-1.2,-11,3.0),vl((.8,5,2.9),(1.2,8,2.9),u))
    return q
def P4():   # a dor desce do alto da barriga para a direita
    abre();so('osso','grosso','delgado','apendice','figado','estomago','pulmaoD','pulmaoE','arteria','coracao');estudio();brilho(['delgado','grosso','estomago','figado','apendice','osso']);c=camera(52)
    def q(u):
        k=ez((u-.5)/.36);p=vl((.05,-.75,.75),AP+Vector((0,-.5,.05)),k);dor(p,lp(1.0,.95,k),3.6+1.8*math.sin(u*26));a=lp(-.45,.12,u);mira(c,(9.2*math.sin(a),-9.2*math.cos(a),.9),(0,0,.25))
    return q
def P5():   # aproxima do apêndice
    abre();so('grosso','delgado','apendice','arteria','osso');estudio();brilho(['delgado','grosso','apendice']);c=camera(52)
    def q(u):k=ez(u*1.2);dor(AP+Vector((0,-.1,0)),lp(.75,.55,k),4+2*math.sin(u*22));mira(c,vl((-1.2,-8.4,1.2),(-1.9,-3.5,-.6),k),vl((0,0,.1),(-.5,0,-1.12),k))
    return q
def apend(inch):   # incha o apêndice sem sair do lugar
    o=O('apendice');me=o.data
    if 'o' not in o:o['o']=1;apend.v=[v.co.copy() for v in me.vertices];apend.n=[v.normal.copy() for v in me.vertices]
    for v,a,n in zip(me.vertices,apend.v,apend.n):v.co=a+n*inch
    me.update()
def suave(n,l=2):
    d=O(n).modifiers.new('s','SUBSURF');d.levels=d.render_levels=l
def P6():   # incha, e a infecção se espalha
    abre();so('grosso','apendice','arteria');suave('apendice');suave('grosso',1);estudio();brilho(['grosso','apendice','arteria']);c=camera(55);random.seed(2);m=pm('inf',(1,.55,.08),.4,e=3);B=[]
    for i in range(46):
        o=forma('p','esfera',m,(0,0,0),(.05,)*3);d=Vector((random.gauss(0,1),random.gauss(-.5,.7),random.gauss(0,1))).normalized();B.append((o,d,random.uniform(.5,1.5),random.uniform(.02,.05)))
    def q(u):
        k=ez((u-.42)/.22);z=ez((u-.66)/.3);apend(.11*k*(1+.12*math.sin(u*40)));dor(AP,lp(.42,1.7,z),lp(.6,5,k)*lp(1,.42,z)+.8*k*math.sin(u*34),(1,.07,.01))
        for o,d,v,r in B:o.location=AP+d*v*z*1.25+Vector((0,-.12,0));o.scale=(r*z,)*3
        a=lp(-.75,-.25,u);mira(c,AP+Vector((3.0*math.sin(a),-3.0*math.cos(a),.35)),AP+Vector((-.05,0,.12)))
    return q
def P7():   # duas pessoas ajudam: espelho e luz (só mãos)
    abre();so('musculo','osso','grosso','delgado','apendice','figado','estomago','pulmaoD','pulmaoE','arteria');mundo((.012,.03,.055),1);luz((-6,-9,8),(0,0,1.5),500,5,(1,.93,.85));luz((0,8,6),(0,0,1.5),1100,6,(.35,.6,1));brilho(['musculo']);c=camera(50);e=espelho(.72);h=luva(1);k2=luva(-1,(.55,.33,.12))
    lamp=vazio('lamp');filho(forma('cup','cone',pm('cup',(.12,.13,.15),.3,.8),(0,0,.35),(1.1,1.1,.9),r1=.5,r2=.18),lamp);filho(forma('bul','esfera',pm('bul',(1,.8,.5),.3,e=14),(0,0,0),(.62,)*3),lamp);sp=bpy.data.lights.new('s','SPOT');sp.energy=1500;sp.color=(1,.82,.55);sp.spot_size=1.0;sp.shadow_soft_size=.3;so_=bpy.data.objects.new('s',sp);COL().link(so_)
    def q(u):
        a=ez(u*2.4);b=ez((u-.42)*2.6);dor((-.75,-.85,-1.15),1.0,3+1.2*math.sin(u*20));p=vl((-3.4,-2.6,-.9),(-1.2,-1.95,-1.05),a);reflete(e,p,(0,-11.4,.9),(-.1,-1.0,-.75));h.location=p+Vector((-.62,-.18,-1.55));h.rotation_euler=(3.0,.25,.6)
        w=vl((3.6,-2.8,2.6),(1.0,-2.5,1.05),b);d=(Vector((-.6,-.8,-1.1))-w).normalized();aponta(lamp,w,-d);so_.location=w+d*.2;so_.rotation_euler=d.to_track_quat('-Z','Y').to_euler();sp.energy=1500*b;k2.location=w-d*.9+Vector((.75,-.1,.95));k2.rotation_euler=(.25,.55,0);mira(c,(.0,-11.4,.9),(0,0,-.05))
    return q
def P8():   # anestesia só na barriga
    abre();so('pele');b=bmesh.new();me=O('pele').data;b.from_mesh(me);bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<-1.75 and abs(v.co.x)<2.1],context='VERTS');b.to_mesh(me);b.free()
    pn=pm('pano',(.03,.30,.30),.85);o=forma('pano','grade',pn,(0,0,0),n=160)
    for v in o.data.vertices:
        x=v.co.x*5.2;w=v.co.y;f=1.80*max(0,1-(abs(x)/2.35)**2.6)**.5 if abs(x)<2.35 else 0;y=-f-.12-.10*noise.noise((x*1.6,w*3,1))-.05*math.sin(x*9+noise.noise((x,w*2,5))*3);v.co=(x,y+.15,-2.36+w*2.0+.05*noise.noise((x*2,0,7)))
    estudio();brilho(['pele']);c=camera(55);s=seringa()
    def q(u):k=ez(u*1.6);n=ez((u-.4)*2);dor((-.75,-1.35,-1.05),1.35,2.6*n,(.05,.45,1));p=vl((-2.9,-3.9,.5),(-.95,-1.5,-.85),k);aponta(s,p,(-.6,-.8,.55));mira(c,(-1.6,-9.0,.8),(-.15,0,.35))
    return q
def P8b():   # olho acordado
    abre();so('pele');mundo((.012,.03,.055),1);c=camera(85);luz((-1.5,-6,7),(-.32,-.8,5.1),110,1.2,(1,.92,.82));luz((3,-4,5),(-.3,-.8,5.1),70,1.5,(.4,.65,1));C=Vector((-.318,-.455,5.185));r=.2
    m=bpy.data.materials.new('iris');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.05;b.inputs['Coat Weight'].default_value=1;tc=t.nodes.new('ShaderNodeTexCoord');se=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],se.inputs[0]);x2=t.nodes.new('ShaderNodeCombineXYZ');t.links.new(se.outputs[0],x2.inputs[0]);t.links.new(se.outputs[2],x2.inputs[1]);le=t.nodes.new('ShaderNodeVectorMath');le.operation='LENGTH';t.links.new(x2.outputs[0],le.inputs[0])
    r_=t.nodes.new('ShaderNodeValToRGB');e=r_.color_ramp.elements;e[0].position=0;e[0].color=(.002,.002,.004,1);e[1].position=1;e[1].color=(.85,.82,.8,1)
    for p,co in((.10,(.002,.002,.004,1)),(.115,(.30,.17,.05,1)),(.20,(.07,.20,.28,1)),(.235,(.01,.03,.05,1)),(.26,(.85,.82,.8,1))):
        z=e.new(p);z.color=co
    t.links.new(le.outputs['Value'],r_.inputs[0]);t.links.new(r_.outputs[0],b.inputs['Base Color']);o=forma('globo','esfera',m,C,(r*2,)*3);P=r_.color_ramp.elements
    me=O('pele').data
    for v in me.vertices:   # olhos bem abertos: afasta as pálpebras da abertura real
        for cx in(-.318,.318):
            dx=(v.co.x-cx)/.21;dz=v.co.z-5.18
            if v.co.y<-.3 and abs(dx)<1 and abs(dz)<.24:v.co.z+=math.copysign(.055 if dz>0 else .03,dz)*(1-dx*dx)*min(1,abs(dz)/.02)*max(0,1-max(0,abs(dz)-.06)/.18)
    me.update();o2=o.copy();o2.location=(.318,C.y,C.z);COL().link(o2)
    def q(u):s=1+.35*ez(u*3);P[1].position=.10*s;P[2].position=.115*s;o.rotation_euler=o2.rotation_euler=(0,0,.13*math.sin(u*9));mira(c,C+Vector((.1,lp(-5.6,-4.2,ez(u)),.05)),C+Vector((.24,0,.04)))
    return q
def P9():   # espelho atrapalha; depois, no escuro, pelo tato
    abre();so('musculo','osso','grosso','delgado','apendice','figado','estomago','pulmaoD','pulmaoE');mundo((.006,.012,.025),1);L=luz((-5,-9,7),(0,0,0),800,5,(1,.93,.85));R=luz((3,8,5),(0,0,0),500,6,(.35,.6,1));brilho(['musculo','delgado','grosso']);c=camera(50);e=espelho(1.05);h=luva(1);b=luz((-2.2,-3.4,.6),(-.8,-.8,-1.1),0,.6,(1,.75,.5))
    def q(u):
        k=ez((u-.42)/.14);L.data.energy=lp(800,8,k);R.data.energy=lp(500,170,k);b.data.energy=130*k;dor((-.75,-.85,-1.15),1.0,4+1.5*math.sin(u*24));C=vl((-2.0,-8.6,-.2),(-1.9,-6.8,-.2),u);reflete(e,vl((.62,-2.2,-.5),(4.2,-3.4,1.2),k),C,(-.6,-.9,-1.1),.10*math.sin(u*22))
        t=ez((u-.5)*2.2);h.location=vl((-3.6,-3.5,1.6),(-1.35,-1.75,.5),t)+Vector((.08*math.sin(u*30),0,.05*math.sin(u*21)))*t;h.rotation_euler=(-.18,-.24,.35);mira(c,C,(-.35,0,-.45))
    return q
def P10():   # tontura; para; respira
    abre();so('pulmaoD','pulmaoE','coracao','osso','arteria');
    for n in('pulmaoD','pulmaoE'):
        w=O(n);b=bmesh.new();b.from_mesh(w.data);r=bmesh.ops.convex_hull(b,input=b.verts);kp={f for f in r['geom'] if isinstance(f,bmesh.types.BMFace)};bmesh.ops.delete(b,geom=[f for f in b.faces if f not in kp],context='FACES');bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS');me=bpy.data.meshes.new('cap');b.to_mesh(me);b.free();mt=w.data.materials[0].copy();mt.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.82;x=novo('cap'+n,me,mt);x.parent=w;d=x.modifiers.new('r','REMESH');d.mode='VOXEL';d.voxel_size=.07;d=x.modifiers.new('s','SMOOTH');d.iterations=14;d.factor=.8;d=x.modifiers.new('g','DISPLACE');d.strength=.06;d.mid_level=0;tx=bpy.data.textures.new('t','CLOUDS');tx.noise_scale=.5;d.texture=tx;mt.name=n+'c';CAPS.append(x)
    o=O('osso');m=o.data.materials[0].node_tree.nodes['Principled BSDF'];estudio();brilho(['pulmaoD','pulmaoE','coracao','cappulmaoD','cappulmaoE']);c=camera(52);A=[O('pulmaoD'),O('pulmaoE')];co=O('coracao');K={x.name:sum((Vector(v) for v in x.bound_box),Vector())/8 for x in A+[co]};m.inputs['Alpha'].default_value=.28
    def esc(x,s):x.scale=(s,)*3;x.location=K[x.name]*(1-s)
    def q(u):
        r=0 if u<.36 else math.sin((u-.36)/.64*math.pi*2-1.5)*.5+.5
        for x in A:esc(x,.93+.12*r)
        esc(co,1+.05*max(0,math.sin(u*44)));dor((.1,-.3,2.6),2.0,.15+.8*r,(.1,.55,1));t=max(0,1-u/.36);a=.35*math.sin(u*5)+.25*t*math.sin(u*28);mira(c,(8.6*math.sin(a),-8.6*math.cos(a),2.9+.3*t*math.sin(u*21)),(0,0,2.25));c.rotation_euler.rotate_axis('Z',.28*t*math.sin(u*17))
    return q
def P11():   # acabou: o vermelho vira verde
    abre();so('musculo','osso','grosso','delgado','figado','estomago','pulmaoD','pulmaoE','arteria');estudio();brilho(['musculo','delgado','grosso']);c=camera(50)
    def q(u):
        k=ez((u-.42)/.2);dor((-.75,-.85,-1.15),lp(1.0,1.9,k),lp(4,1.6,k),tuple(vl((1,.16,.02),(.05,1,.35),k)));mira(c,vl((-1.4,-7,.0),(-.4,-10,.9),ez(u)),(0,0,-.1))
    return q
def P12():
    bpy.ops.wm.read_factory_settings(use_empty=True);n=ceu();neve(170);base();luz((16,-14,7),(0,0,1),5200,7,(1,.62,.36));luz((-14,-8,12),(0,0,1),1200,9,(.5,.7,1));c=camera(42)
    def q(u):n.inputs['W'].default_value=3+u*.6;mira(c,vl((-6.5,-14,1.4),(-2,-15.5,2.6),u),(0,0,3.3))
    return q
def P13():   # bactérias boas morando no apêndice
    abre();so('grosso','apendice','arteria');suave('apendice');suave('grosso',1);estudio();brilho(['grosso','apendice']);c=camera(55);random.seed(5);B=[]
    MT=[pm('b%d'%i,x,.3,e=.22) for i,x in enumerate(((.03,.75,.45),(.05,.5,.95),(.95,.7,.08)))]
    for m in MT:m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
    for i in range(34):
        e=vazio('b');m=MT[i%3];filho(forma('m','cone',m,(0,0,0),(.05,.05,.09)),e);filho(forma('m','esfera',m,(0,0,.045),(.05,)*3),e);filho(forma('m','esfera',m,(0,0,-.045),(.05,)*3),e);B.append((e,random.uniform(0,6.28),random.uniform(-.55,.55),random.uniform(.25,.42),random.uniform(.8,1.5),random.uniform(.9,1.5)))
    def q(u):
        k=ez((u-.38)/.3);dor(AP,.75,1.1*k,(.05,.9,.4));ax=Vector((.62,.28,-.12)).normalized();s1=ax.cross(Vector((0,0,1))).normalized();s2=ax.cross(s1)
        for e,a,d,r,v,z in B:t=a+u*v*2.4;p=AP+ax*d*.62+(s1*math.cos(t)+s2*math.sin(t))*lp(1.9,r,k);e.location=p;e.scale=(z*(.2+.8*k),)*3;e.rotation_euler=(t,a,t*.7)
        w=lp(-.15,-.75,u);mira(c,AP+Vector((3.0*math.sin(w),-3.0*math.cos(w),.5)),AP+Vector((-.02,0,.06)))
    return q
def P14():   # o espelho é oferecido a você
    abre();so('musculo','osso','grosso','delgado','apendice','figado','estomago','pulmaoD','pulmaoE','arteria');estudio();brilho(['musculo','delgado','grosso']);c=camera(50);e=espelho(1.15);h=luva(1);[setattr(l,'visible_glossy',False) for l in bpy.data.objects if l.type=='LIGHT']
    def q(u):k=ez(u*1.7);dor((-.75,-.85,-1.15),1.0,3+1.2*math.sin(u*18));p=vl((-.6,-1.9,-1.1),(.05,-4.3,.62),k);aponta(e,p,Vector((.05,-.93,.12+.03*math.sin(u*8))));h.location=p+Vector((-.55,.25,-1.75));h.rotation_euler=(2.95,.12,.25);mira(c,(0,-9.4,.5),(0,0,.2));bpy.context.view_layer.update();from bpy_extras.object_utils import world_to_camera_view as W;S=bpy.context.scene;a=W(S,c,p);b=W(S,c,p+Vector((1.15,0,0)));ESP.append((round(u,4),a.x,1-a.y,abs(b.x-a.x)))
    return q
OLHO=(-.318,-.71,5.06)
if __name__=='__main__':
    ids=sys.argv[1].split(',');modo=sys.argv[2]
    for i in ids:
        q=globals()['P'+i]();
        if modo=='t':
            cena(270,480,8)
            for u in map(float,sys.argv[3].split(',')):q(u);foto(f'prova/{i}_{u}.jpg')
        else:
            N=int(sys.argv[3]);S=cena(612,1088,8);S.cycles.use_light_tree=False;S.cycles.max_bounces=3;S.cycles.diffuse_bounces=1;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=2;os.makedirs(PY+'q/'+i,exist_ok=True)
            for f in range(N):
                if os.path.exists(PY+f'q/{i}/{f:03d}.jpg'):continue
                q(f/(N-1));foto(f'q/{i}/{f:03d}.jpg')
        if ESP:import json;json.dump(ESP,open(PY+'esp.json','w'))
