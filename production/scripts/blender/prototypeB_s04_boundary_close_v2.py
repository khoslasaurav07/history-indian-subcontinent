import bpy,json,time,hashlib
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_mixed_media_v2_20261107';S=R/'production/generated/blender/prototypeB_v7_final_20261107.blend'
t=time.perf_counter(); source=hashlib.sha256(S.read_bytes()).hexdigest()
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
bpy.context.preferences.filepaths.temporary_directory=str(O)
bpy.context.preferences.filepaths.file_preview_type='NONE'
bpy.ops.wm.open_mainfile(filepath=str(S));s=bpy.data.scenes['CP025_S04_v7'];bpy.context.window.scene=s;s.frame_set(120)
o=s.objects['cutaway_earth_section.001'];bpy.context.view_layer.update()
old={'location':list(o.location),'dimensions':list(o.dimensions)}
# Close the diagnosed 0.295-unit void between existing cutaway backing and sliced ground.
# Extend existing earth section toward the ground; keep the archaeological sump floor unchanged.
lo=o.location.y-o.dimensions.y/2;hi=-.59
o.dimensions.y=hi-lo;bpy.context.view_layer.update();o.location.y=(hi+lo)/2;bpy.context.view_layer.update()
result={'source_sha256':source,'object':'cutaway_earth_section.001','before':old,'after':{'location':list(o.location),'dimensions':list(o.dimensions)},'floor_unchanged':list(s.objects['Settling_sump_deeper_floor'].dimensions),'total_objects':len(s.objects),'render_seconds':{}}
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
for frame in [1,72,73,120]:
 s.frame_set(frame);p=O/f'boundary_candidate_frame_{frame:03d}.png';assert not p.exists();s.render.filepath=str(p);a=time.perf_counter();bpy.ops.render.render(write_still=True);result['render_seconds'][str(frame)]=time.perf_counter()-a
p=R/'production/generated/blender/prototypeB_S04_boundary_v2_20261107.blend';assert not p.exists();bpy.ops.wm.save_as_mainfile(filepath=str(p))
result['total_seconds']=time.perf_counter()-t;result['source_unchanged']=source==hashlib.sha256(S.read_bytes()).hexdigest()
with (O/'boundary_candidate_metrics.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result))
