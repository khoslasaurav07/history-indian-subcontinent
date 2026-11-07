import bpy,json,hashlib
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_mixed_media_v2_20261107';O.mkdir()
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
bpy.context.preferences.filepaths.temporary_directory=str(O)
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender/prototypeB_v7_final_20261107.blend'))
s=bpy.data.scenes['CP025_S04_v7'];bpy.context.window.scene=s;s.frame_set(120)
rows=[]
for o in s.objects:
 if o.type!='MESH':continue
 pts=[o.matrix_world@Vector(v) for v in o.bound_box]
 low=[min(p[i] for p in pts) for i in range(3)];high=[max(p[i] for p in pts) for i in range(3)]
 if high[0]<.8 or low[0]>2.6 or high[1]<-2.3 or low[1]>-.5:continue
 rows.append({'name':o.name,'min':low,'max':high,'hidden':o.hide_render,'materials':[m.name for m in o.data.materials if m]})
with (O/'boundary_audit.json').open('x') as f:json.dump(rows,f,indent=2)
print(json.dumps(rows))
