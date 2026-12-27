import bpy,math,time,sys
from mathutils import Vector
PY='/tmp/claude-0/s/471437526342/scratchpad/bp3d/'
def abre(nome='corpo'):bpy.ops.wm.open_mainfile(filepath=PY+f'blend/{nome}.blend')
def cena(w=540,h=960,s=24):
    S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=s;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.06;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.denoising_quality='FAST' if hasattr(S.cycles,'denoising_quality') else S.cycles.denoising_quality
    S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=3;S.cycles.transparent_max_bounces=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
    S.render.use_persistent_data=True;S.render.resolution_x=w;S.render.resolution_y=h;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
    return S
def mundo(c=(.02,.035,.06),f=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=f
def luz(p,alvo,e,tam=4,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=tam;l.color=c;o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def camera(lente=60):
    c=bpy.data.cameras.new('c');c.lens=lente;o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;return o
def mira(o,p,a):o.location=p;o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def emite(n,c,f):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f;return m
def foto(n):
    t=time.time();bpy.context.scene.render.filepath=PY+n;bpy.ops.render.render(write_still=True);print('TEMPO',n,round(time.time()-t,1),flush=True)
O=lambda n:bpy.data.objects[n]
