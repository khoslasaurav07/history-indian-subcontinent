import bpy,time,json,sys
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_shared_world_v3_final_20261107';O.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender/prototypeB_shared_world_v3_lookdev_20261107.blend'))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O)
s=bpy.context.scene;s.eevee.use_shadows=True;s.eevee.use_raytracing=True;s.eevee.use_fast_gi=True;s.eevee.fast_gi_quality=1;s.eevee.taa_render_samples=64
s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.06
sun=next(o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN');sun.rotation_euler=Vector((-.4,-.6,-1)).to_track_quat('-Z','Y').to_euler();sun.data.energy=3;sun.data.angle=.08
for o in s.objects:
 if o.type=='LIGHT' and o.data.type!='SUN':o.data.energy*=.6
s.view_settings.look='AgX - Medium High Contrast'
# Retain the well in the final overview rather than clipping the landmark.
cam=s.camera;cam.location=(3.45,3.7,4.7);cam.rotation_euler=(Vector((-.15,-1.95,-.12))-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=336);cam.keyframe_insert('rotation_euler',frame=336);cam.data.lens=40;cam.data.keyframe_insert('lens',frame=336)
if '--full' not in sys.argv:
 for f in [1,144,300]:
  s.frame_set(f);s.render.filepath=str(O/f'lighting_{f:03d}.png');assert not Path(s.render.filepath).exists();bpy.ops.render.render(write_still=True)
else:
 blend=R/'production/generated/blender/prototypeB_shared_world_v3_final_20261107.blend';assert not blend.exists();bpy.ops.wm.save_as_mainfile(filepath=str(blend))
 frames=O/'frames';frames.mkdir();timings=[];t=time.perf_counter()
 for f in range(1,337):
  s.frame_set(f);s.render.filepath=str(frames/f'{f:04d}.png');a=time.perf_counter();bpy.ops.render.render(write_still=True);timings.append(time.perf_counter()-a)
 with (O/'render_metrics.json').open('x') as f:json.dump({'seconds':time.perf_counter()-t,'frame_seconds':timings,'frames':336,'fps':24,'engine':'Blender 5.2.3 Eevee','paid_generation_cost':0,'electricity_cost':'unknown'},f,indent=2)
