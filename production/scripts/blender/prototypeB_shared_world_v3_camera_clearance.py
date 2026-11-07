import bpy,time,json,sys
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_shared_world_v3_clear_20261107';O.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender/prototypeB_shared_world_v3_final_20261107.blend'))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O)
s=bpy.context.scene;cam=s.camera
for f,pos,target in [(168,(2.6,1.5,3.5),(-.8,-2.25,.15)),(216,(3.6,1.7,4.6),(0,-2.05,-.1)),(336,(3.45,1.7,4.7),(-.15,-1.95,-.12))]:
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
for f,lens in [(216,32),(336,32)]:
 cam.data.lens=lens;cam.data.keyframe_insert('lens',frame=f)
positions=[]
for f in range(1,337):
 s.frame_set(f);positions.append(list(cam.location));assert cam.location.y<2.0,'Camera must remain inside open street'
if '--full' not in sys.argv:
 for f in [169,216,300]:
  s.frame_set(f);s.render.filepath=str(O/f'clearance_{f:03d}.png');assert not Path(s.render.filepath).exists();bpy.ops.render.render(write_still=True)
else:
 blend=R/'production/generated/blender/prototypeB_shared_world_v3_clear_20261107.blend';assert not blend.exists();bpy.ops.wm.save_as_mainfile(filepath=str(blend));frames=O/'frames';frames.mkdir();timings=[];t=time.perf_counter()
 for f in range(1,337):
  s.frame_set(f);s.render.filepath=str(frames/f'{f:04d}.png');a=time.perf_counter();bpy.ops.render.render(write_still=True);timings.append(time.perf_counter()-a)
 with (O/'render_metrics.json').open('x') as h:json.dump({'seconds':time.perf_counter()-t,'frame_seconds':timings,'frames':336,'fps':24,'engine':'Blender 5.2.3 Eevee','paid_generation_cost':0,'electricity_cost':'unknown','camera_positions':positions},h,indent=2)
