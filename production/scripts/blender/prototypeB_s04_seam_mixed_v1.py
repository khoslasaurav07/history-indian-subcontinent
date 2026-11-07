import bpy, json, time, hashlib
from pathlib import Path
ROOT=Path('D:/history-indian-subcontinent')
OUT=ROOT/'production/generated/validation/prototypeB_mixed_media_v1_20261107'
SOURCE=ROOT/'production/generated/blender/prototypeB_v7_final_20261107.blend'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
t=time.perf_counter(); before=digest(SOURCE)
bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
bpy.context.preferences.filepaths.temporary_directory=str(OUT)
bpy.context.preferences.filepaths.file_preview_type='NONE'
s=bpy.data.scenes['CP025_S04_v7']; bpy.context.window.scene=s; s.frame_set(120)
o=s.objects['Settling_sump_deeper_floor']; bpy.context.view_layer.update()
audit={'source_sha256':before,'scenes':[x.name for x in bpy.data.scenes],'object_count':len(s.objects),'floor_before':{'location':list(o.location),'dimensions':list(o.dimensions)},'images':[{'name':i.name,'packed':bool(i.packed_file)} for i in bpy.data.images]}
# Apply only the previously documented floor-depth correction, with dependency evaluation.
o.dimensions.y=1.8; bpy.context.view_layer.update()
audit['floor_after']={'location':list(o.location),'dimensions':list(o.dimensions)}
assert abs(o.dimensions.y-1.8)<.0001
s.render.image_settings.file_format='PNG';s.render.resolution_percentage=100
s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.filepath=str(OUT/'S04_seam_fixed_exposed_1080p.png')
assert not Path(s.render.filepath).exists()
a=time.perf_counter();bpy.ops.render.render(write_still=True);audit['still_render_seconds']=time.perf_counter()-a
blend=ROOT/'production/generated/blender/prototypeB_S04_seam_mixed_v1_20261107.blend'
assert not blend.exists();bpy.ops.wm.save_as_mainfile(filepath=str(blend))
frames=OUT/'s04_fixed_frames';frames.mkdir()
s.render.resolution_x=1280;s.render.resolution_y=720
a=time.perf_counter()
for i in range(60):
 s.frame_set(1+i*2);s.render.filepath=str(frames/f'{i+1:04d}.png');bpy.ops.render.render(write_still=True)
audit['animation_render_seconds']=time.perf_counter()-a
audit['total_seconds']=time.perf_counter()-t;audit['source_unchanged']=digest(SOURCE)==before
audit['new_blend_sha256']=digest(blend)
audit['note']='Only floor Y extent corrected; explanatory visibility cutaway, not moving historical slabs or hydraulic simulation. No S02 edits.'
with (OUT/'blender_run.json').open('x') as f:json.dump(audit,f,indent=2)
print('MIXED_AUDIT',json.dumps(audit))
