import bpy,json,time
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_projection_v4_20261107';O.mkdir();(O/'assets').mkdir()
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender/prototypeB_shared_world_v3_clear_20261107.blend'))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O)
s=bpy.context.scene;s.camera.animation_data_clear();s.camera.data.animation_data_clear();s.camera.location=(3.45,1.7,4.7);s.camera.rotation_euler=(Vector((-.45,-1.95,.12))-s.camera.location).to_track_quat('-Z','Y').to_euler();s.camera.data.lens=32
for f,name in [(1,'detail_covered_reference'),(336,'detail_open_reference')]:
 s.frame_set(f);s.render.filepath=str(O/(name+'.png'));bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(R/'production/generated/blender/prototypeB_projection_v4_reference_20261107.blend'))
with (O/'animated_objects.json').open('x') as h:json.dump([o.name for o in s.objects if o.type=='MESH' and o.animation_data],h,indent=2)
