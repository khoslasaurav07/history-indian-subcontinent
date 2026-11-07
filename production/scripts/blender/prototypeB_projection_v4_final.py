import bpy,sys,time,json,math
from pathlib import Path
from mathutils import Vector
R=Path('D:/history-indian-subcontinent');B=R/'production/generated/validation/prototypeB_projection_v4_20261107'
mode=sys.argv[sys.argv.index('--mode')+1];full='--full' in sys.argv
O=B/(mode+'_final');O.mkdir(exist_ok=True)
source=R/('production/generated/blender/prototypeB_shared_world_v3_clear_20261107.blend' if mode=='street' else 'production/generated/blender/prototypeB_projection_v4_reference_20261107.blend')
bpy.ops.wm.open_mainfile(filepath=str(source));bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O)
s=bpy.context.scene;s.frame_set(1);cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear();base=cam.location.copy();rotation=cam.rotation_euler.copy()
proj=cam.copy();proj.data=cam.data.copy();proj.name='V4_fixed_texture_projector';s.collection.objects.link(proj);proj.animation_data_clear();proj.data.animation_data_clear()
frame=proj.data.view_frame(scene=s);tx=max(abs(v.x/v.z) for v in frame);ty=max(abs(v.y/v.z) for v in frame)
def projected(name,path):
 m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial');emit=n.new('ShaderNodeEmission');l.new(emit.outputs[0],out.inputs['Surface']);tex=n.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(path));tex.image.pack();tex.extension='EXTEND';l.new(tex.outputs['Color'],emit.inputs['Color'])
 co=n.new('ShaderNodeTexCoord');co.object=proj;sep=n.new('ShaderNodeSeparateXYZ');l.new(co.outputs['Object'],sep.inputs[0]);combine=n.new('ShaderNodeCombineXYZ')
 for axis,tan in [('X',tx),('Y',ty)]:
  div=n.new('ShaderNodeMath');div.operation='DIVIDE';l.new(sep.outputs[axis],div.inputs[0]);l.new(sep.outputs['Z'],div.inputs[1]);mul=n.new('ShaderNodeMath');mul.operation='MULTIPLY_ADD';mul.inputs[1].default_value=-.5/tan;mul.inputs[2].default_value=.5;l.new(div.outputs[0],mul.inputs[0]);l.new(mul.outputs[0],combine.inputs[axis])
 l.new(combine.outputs[0],tex.inputs['Vector']);return m
covered=projected('V4_projection_'+mode,B/'assets'/('street_ai_plate.png' if mode=='street' else 'detail_covered_ai_plate.png'))
opened=projected('V4_projected_drain_interior',B/'assets/detail_open_ai_plate.png') if mode=='detail' else covered
assignment={}
if mode=='detail':
 for o in s.objects:
  if o.type=='MESH' and o.animation_data and o.animation_data.action:
   a=o.animation_data.action.copy();o.animation_data.action=a
   for layer in a.layers:
    for strip in layer.strips:
     for bag in strip.channelbags:
      for fc in bag.fcurves:
       for k in fc.keyframe_points:
        k.co.x=1+(k.co.x-192)*143/144;k.handle_left.x=k.co.x;k.handle_right.x=k.co.x
for o in list(s.objects):
 if o.type=='MESH':
  use_open=mode=='detail' and (o.name.lower().startswith(('street_drain','drain_wall','sump','cutaway','small_drain','small_curb','settling_sump')) or o.name in ('Explanatory_earth_backing','ground_1_1'))
  o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(opened if use_open else covered);assignment[o.name]='open' if use_open else 'covered'
# A projected distant sky plane supplies camera-stable atmospheric background.
mesh=bpy.data.meshes.new('V4_sky_mesh');d=200;mesh.from_pydata([(-d*tx,-d*ty,-d),(d*tx,-d*ty,-d),(d*tx,d*ty,-d),(-d*tx,d*ty,-d)],[],[(0,1,2,3)]);mesh.update();sky=bpy.data.objects.new('V4_projected_sky',mesh);s.collection.objects.link(sky);sky.matrix_world=proj.matrix_world.copy();mesh.materials.append(covered)
s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1;s.eevee.use_raytracing=False;s.eevee.use_fast_gi=False;s.eevee.taa_render_samples=64
s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100;s.render.fps=24;s.render.image_settings.file_format='PNG';N=96 if mode=='street' else 144
def pose(f):
 u=(f-1)/(N-1);e=u*u*(3-2*u);s.frame_set(f)
 cam.location=base+Vector((-.48*e,-.07*e,.025*e) if mode=='street' else (-.12*e,-.05*e,.10*e));cam.rotation_euler=rotation if mode=='street' else (Vector((-.45,-1.95,.12))-cam.location).to_track_quat('-Z','Y').to_euler()
frames=range(1,N+1) if full else [1,N//2,N];timings=[];poses=[];t=time.perf_counter()
if full:(O/'frames').mkdir()
for f in frames:
 pose(f);s.render.filepath=str(O/'frames'/f'{f:04d}.png') if full else str(O/f'preview_{f:03d}.png');assert not Path(s.render.filepath).exists();a=time.perf_counter();bpy.ops.render.render(write_still=True);timings.append(time.perf_counter()-a)
 poses.append((f,cam.location.copy(),cam.rotation_euler.copy()))
for f,loc,rot in poses:
 cam.location=loc;cam.rotation_euler=rot;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
s.frame_start=1;s.frame_end=N
out=R/'production/generated/blender'/f'prototypeB_projection_v4_final_{mode}_{"motion" if full else "preview"}_20261107.blend';assert not out.exists();bpy.ops.wm.save_as_mainfile(filepath=str(out))
with (O/('render_metrics.json' if full else 'preview_metrics.json')).open('x') as h:json.dump({'mode':mode,'frames':len(timings),'seconds':time.perf_counter()-t,'per_frame_seconds':timings,'method':'AI still appearance projected onto original 3D mesh; Blender camera and explanatory reveal','assignments':assignment},h,indent=2)
