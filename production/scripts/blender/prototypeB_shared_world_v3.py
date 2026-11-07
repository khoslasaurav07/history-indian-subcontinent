import bpy,math,json,time,hashlib,random
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_shared_world_v3_20261107';O.mkdir()
S=R/'production/generated/blender/prototypeB_v7_final_20261107.blend';t=time.perf_counter();sha=hashlib.sha256(S.read_bytes()).hexdigest()
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O);bpy.context.preferences.filepaths.file_preview_type='NONE'
bpy.ops.wm.open_mainfile(filepath=str(S));s=bpy.data.scenes['CP025_S04_v7'];bpy.context.window.scene=s;s.name='PB_shared_world_v3';s.frame_set(1)
c=bpy.data.collections.new('V3_shared_street_detail');s.collection.children.link(c)
def mat(name,color,brick=False,ground=False):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');p.inputs['Roughness'].default_value=.88
 g=n.new('ShaderNodeNewGeometry');noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=5 if ground else 18;noise.inputs['Detail'].default_value=4;l.new(g.outputs['Position'],noise.inputs['Vector'])
 ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=(*(v*.58 for v in color),1);ramp.color_ramp.elements[1].color=(*(v*1.25 for v in color),1);l.new(noise.outputs['Fac'],ramp.inputs[0]);l.new(ramp.outputs[0],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.45;bump.inputs['Distance'].default_value=.025 if ground else .013;l.new(noise.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs[0],p.inputs['Normal'])
 if brick:
  sep=n.new('ShaderNodeSeparateXYZ');comb=n.new('ShaderNodeCombineXYZ');l.new(g.outputs['Position'],sep.inputs[0]);l.new(sep.outputs['X'],comb.inputs['X']);l.new(sep.outputs['Z'],comb.inputs['Y']);l.new(sep.outputs['Y'],comb.inputs['Z'])
  b=n.new('ShaderNodeTexBrick');b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.29;b.inputs['Row Height'].default_value=.075;b.inputs['Mortar Size'].default_value=.006;b.inputs['Color1'].default_value=(.42,.21,.10,1);b.inputs['Color2'].default_value=(.22,.095,.038,1);b.inputs['Mortar'].default_value=(.27,.22,.14,1);l.new(comb.outputs[0],b.inputs['Vector'])
  mix=n.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.3;l.new(b.outputs['Color'],mix.inputs[1]);l.new(ramp.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],p.inputs['Base Color']);bump2=n.new('ShaderNodeBump');bump2.inputs['Strength'].default_value=.6;bump2.inputs['Distance'].default_value=.018;bump2.invert=True;l.new(b.outputs['Fac'],bump2.inputs['Height']);l.new(bump.outputs[0],bump2.inputs['Normal']);l.new(bump2.outputs[0],p.inputs['Normal'])
 return m
mats={'ground':mat('V3_continuous_sandy_earth',(.38,.27,.15),ground=True),'brick':mat('V3_worn_fired_brick',(.43,.22,.105)),'wall':mat('V3_brick_coursed_wall',(.64,.43,.24),brick=True),'plaster':mat('V3_mineral_plaster',(.62,.46,.29)),'cover':mat('V3_weathered_cover',(.4,.32,.22)),'dark':mat('V3_recess',(.045,.027,.012))}
for o in list(s.objects):
 if o.type=='MESH':
  names=' '.join(m.name for m in o.data.materials if m)
  key='ground' if 'ground' in names else 'brick' if 'fired_brick' in names else 'wall' if 'plaster' in names else 'cover' if 'cover' in names else None
  if key:
   o.data=o.data.copy()
   for i in range(len(o.data.materials)):o.data.materials[i]=mats[key]
 # Retiming existing explanatory animation, preserving source actions by copying.
 if o.animation_data and o.animation_data.action:
  a=o.animation_data.action.copy();o.animation_data.action=a
  for layer in a.layers:
   for strip in layer.strips:
    for bag in strip.channelbags:
     for fc in bag.fcurves:
      for k in fc.keyframe_points:
       k.co.x=192+(k.co.x-1)*1.2
       k.handle_left.x=k.co.x;k.handle_right.x=k.co.x

def box(name,loc,dims,key,bevel=.025):
 mesh=bpy.data.meshes.new(name);x,y,z=[v/2 for v in dims];mesh.from_pydata([(-x,-y,-z),(-x,-y,z),(-x,y,-z),(-x,y,z),(x,-y,-z),(x,-y,z),(x,y,-z),(x,y,z)],[],[(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3),(0,2,3,1),(4,5,7,6)]);mesh.update();o=bpy.data.objects.new(name,mesh);c.objects.link(o);o.location=loc;o.data.materials.append(mats[key]);b=o.modifiers.new('Worn edges','BEVEL');b.width=bevel;b.segments=3;return o
# Limited shared street bay, not a full city or a patch to preserved S02 v7.
for j,(a,b,h) in enumerate([(-8,-4,3.1),(-3.8,.4,3.6),(.6,4.8,3.0),(5,8,3.4)]):
 door=(a+b)/2
 box(f'Left_bay_{j}a',((a+door-.45)/2,2.7,h/2),(door-.45-a,.65,h),'wall')
 box(f'Left_bay_{j}b',((door+.45+b)/2,2.7,h/2),(b-door-.45,.65,h),'wall')
 box(f'Left_bay_{j}lintel',(door,2.7,(h+1.95)/2),(.9,.65,h-1.95),'plaster')
 box(f'Left_bay_{j}recess',(door,3.05,.95),(.88,.08,1.9),'dark',.005)
 box(f'Left_bay_{j}footing',((a+b)/2,2.32,.12),(b-a,.18,.24),'brick',.012)
# A partial return leaves an open right-hand route beyond the street.
box('Far_corner_return',(-10,-3.8,1.7),(.6,6,3.4),'wall')
box('Far_right_continuation',(-12,3.2,1.5),(4,.6,3),'plaster')
# Existing façade base and platform gain tactile roughness; no new period-specific props.
random.seed(37)
for j in range(110):
 x=random.uniform(-8,8);y=random.choice([random.uniform(-4.8,-4.2),random.uniform(1.8,2.25)])
 o=box(f'Earth_grain_{j}',(x,y,.014),(random.uniform(.025,.10),random.uniform(.02,.055),random.uniform(.008,.025)),'ground',.006);o.rotation_euler.z=random.random()*6.28
# Below-scene earth closes sky leaks through the explanatory slice without altering drain dimensions.
box('Explanatory_earth_backing',(1.725,-1.2,-.96),(2.0,2.5,.1),'ground',0)
for o in s.objects:
 if o.type=='LIGHT':
  if o.data.type=='SUN':o.data.energy=3.1;o.data.color=(1,.78,.50);o.data.angle=.07;o.rotation_euler=(math.radians(63),math.radians(-15),math.radians(-35))
  elif 'skyfill' in o.name:o.data.energy=400;o.data.color=(.66,.77,1)
  elif 'bounce' in o.name:o.data.energy=75;o.data.color=(1,.78,.53)
s.world=s.world.copy();s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.32
camdata=bpy.data.cameras.new('V3_continuous_camera');cam=bpy.data.objects.new('V3_continuous_camera',camdata);c.objects.link(cam);s.camera=cam;camdata.lens=30
keys=[(1,(6.4,.9,1.65),(-7,-.5,1.2),30),(96,(2.2,.7,1.7),(-3,-2.5,.65),32),(168,(2.6,2.4,3.0),(-.8,-2.25,.15),37),(216,(3.6,3.7,4.6),(.0,-2.05,-.1),42),(336,(2.9,3.0,4.2),(.2,-1.95,-.18),43)]
for f,pos,target,lens in keys:
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f);camdata.lens=lens;camdata.keyframe_insert('lens',frame=f)
s.frame_start=1;s.frame_end=336;s.render.fps=24;s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=32;s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX'
res={'source_sha256':sha,'previews':{},'camera_keys':keys,'method':'One shared Blender environment and continuous camera; no AI-native generation','objects':len(s.objects)}
for f in [1,96,168,216,300]:
 s.frame_set(f);s.render.filepath=str(O/f'target_{f:03d}.png');a=time.perf_counter();bpy.ops.render.render(write_still=True);res['previews'][str(f)]=time.perf_counter()-a
out=R/'production/generated/blender/prototypeB_shared_world_v3_20261107.blend';assert not out.exists();bpy.ops.wm.save_as_mainfile(filepath=str(out));res['seconds']=time.perf_counter()-t;res['source_unchanged']=sha==hashlib.sha256(S.read_bytes()).hexdigest()
with (O/'build_metrics.json').open('x') as f:json.dump(res,f,indent=2)
print(json.dumps(res))
