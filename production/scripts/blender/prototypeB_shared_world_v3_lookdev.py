import bpy, math, time, json
from pathlib import Path
R=Path('D:/history-indian-subcontinent'); O=R/'production/generated/validation/prototypeB_shared_world_v3_lookdev_20261107';O.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender/prototypeB_shared_world_v3_20261107.blend'))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
bpy.context.preferences.filepaths.temporary_directory=str(O)
s=bpy.context.scene
# Orient brick courses on both perpendicular street faces and add worn lime-earth surfaces.
m=bpy.data.materials['V3_brick_coursed_wall'];n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');g=next(x for x in n if x.type=='NEW_GEOMETRY');b=next(x for x in n if x.type=='TEX_BRICK');sep=next(x for x in n if x.type=='SEPXYZ')
normal=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Normal'],normal.inputs[0]);ab=n.new('ShaderNodeMath');ab.operation='ABSOLUTE';l.new(normal.outputs['X'],ab.inputs[0]);coord=n.new('ShaderNodeMixRGB');l.new(ab.outputs[0],coord.inputs[0]);old=b.inputs['Vector'].links[0].from_socket;l.new(old,coord.inputs[1]);other=n.new('ShaderNodeCombineXYZ');l.new(sep.outputs['Y'],other.inputs['X']);l.new(sep.outputs['Z'],other.inputs['Y']);l.new(sep.outputs['X'],other.inputs['Z']);l.new(other.outputs[0],coord.inputs[2]);l.new(coord.outputs[0],b.inputs['Vector'])
noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=2.3;noise.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],noise.inputs[0]);ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.40;ramp.color_ramp.elements[1].position=.55;l.new(noise.outputs['Fac'],ramp.inputs[0]);mix=n.new('ShaderNodeMixRGB');base=p.inputs['Base Color'].links[0].from_socket;l.new(base,mix.inputs[1]);mix.inputs[2].default_value=(.48,.34,.20,1);l.new(ramp.outputs[0],mix.inputs[0]);l.new(mix.outputs[0],p.inputs['Base Color'])
# Warm atmospheric sky replaces the flat grey void.
w=s.world;wn=w.node_tree.nodes;wl=w.node_tree.links;sky=wn.new('ShaderNodeTexSky');sky.sky_type='MULTIPLE_SCATTERING';sky.sun_elevation=math.radians(18);sky.sun_rotation=math.radians(145);sky.air_density=1.2;sky.sun_disc=False;bg=wn.get('Background');wl.new(sky.outputs[0],bg.inputs[0]);bg.inputs['Strength'].default_value=.18
# Continue visible street ground and distant architecture using copies; preserve originals.
def cube(name,pos,scale,material):
 bpy.ops.mesh.primitive_cube_add(size=1,location=pos);o=bpy.context.object;o.name=name;o.dimensions=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(bpy.data.materials[material]);be=o.modifiers.new('Soft masonry edges','BEVEL');be.width=.04;be.segments=3;return o
cube('Distant_street_ground',(-16,0,-.12),(12,14,.2),'V3_continuous_sandy_earth')
cube('Distant_staggered_bay',(-17,3.5,1.9),(3,1,3.8),'V3_brick_coursed_wall')
cube('Distant_turn_wall',(-19,-2,1.6),(1,10,3.2),'V3_mineral_plaster')
for o in s.objects:
 if o.type=='LIGHT' and o.data.type=='SUN':o.data.angle=.12;o.data.energy=2.4
s.eevee.taa_render_samples=64
metrics={};t=time.perf_counter()
for f in [1,72,144,216,300]:
 s.frame_set(f);s.render.filepath=str(O/f'target_{f:03d}.png');a=time.perf_counter();bpy.ops.render.render(write_still=True);metrics[str(f)]=time.perf_counter()-a
out=R/'production/generated/blender/prototypeB_shared_world_v3_lookdev_20261107.blend';assert not out.exists();bpy.ops.wm.save_as_mainfile(filepath=str(out))
with (O/'metrics.json').open('x') as f:json.dump({'seconds':time.perf_counter()-t,'frames':metrics},f,indent=2)
