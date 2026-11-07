import bpy,sys,math,json,time
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
R=Path('D:/history-indian-subcontinent');B=R/'production/generated/validation/prototypeB_lived_in_v5_20261107';mode=sys.argv[sys.argv.index('--mode')+1];full='--full' in sys.argv;O=B/mode;O.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'production/generated/blender'/f'prototypeB_projection_v4_final_{mode}_motion_20261107.blend'))
bpy.context.preferences.filepaths.use_auto_save_temporary_files=False;bpy.context.preferences.filepaths.temporary_directory=str(O);s=bpy.context.scene;s.frame_set(1)
for m in bpy.data.materials:
 if m.use_nodes:
  for n in m.node_tree.nodes:
   if n.type=='TEX_IMAGE' and n.image and Path(n.image.filepath).name in ['street_ai_plate.png','detail_covered_ai_plate.png','detail_open_ai_plate.png']:
    path=B/'assets'/Path(n.image.filepath).name
    if path.exists():n.image=bpy.data.images.load(str(path),check_existing=True);n.image.pack()
N=96 if mode=='street' else 168;s.frame_end=N
def fade_material(o,freeze=False):
 m=o.data.materials[0].copy();o.data=o.data.copy();o.data.materials[0]=m;n=m.node_tree.nodes;l=m.node_tree.links;out=next(a for a in n if a.type=='OUTPUT_MATERIAL');shader=out.inputs['Surface'].links[0].from_socket
 transparent=n.new('ShaderNodeBsdfTransparent');mix=n.new('ShaderNodeMixShader');alpha=n.new('ShaderNodeValue');alpha.name='V5_visibility';alpha.outputs[0].default_value=1;l.new(alpha.outputs[0],mix.inputs[0]);l.new(transparent.outputs[0],mix.inputs[1]);l.new(shader,mix.inputs[2]);l.new(mix.outputs[0],out.inputs['Surface'])
 if freeze:
  proj=s.objects['V4_fixed_texture_projector'];uv=o.data.uv_layers.new(name='V5_locked_slab_uv')
  for face in o.data.polygons:
   for li in face.loop_indices:
    v=o.matrix_world@o.data.vertices[o.data.loops[li].vertex_index].co;p=world_to_camera_view(s,proj,v);uv.data[li].uv=(p.x,p.y)
  node=n.new('ShaderNodeUVMap');node.uv_map=uv.name
  for tex in [a for a in n if a.type=='TEX_IMAGE']:l.new(node.outputs['UV'],tex.inputs['Vector'])
 return alpha.outputs[0]
def alpha_keys(socket,keys):
 for f,a in keys:socket.default_value=a;socket.keyframe_insert('default_value',frame=f)
schedule=[]
if mode=='detail':
 for o in list(s.objects):
  if o.type=='MESH' and o.animation_data:
   o.animation_data_clear();o.hide_render=False
   if o.name.startswith('V7_explanatory_cover_'):
    i=int(o.name.rsplit('_',1)[1]);start=20+i*12;end=start+34;rest=o.location.copy();a=fade_material(o,True);alpha_keys(a,[(1,1),(start+9,1),(end,0),(N,0)])
    for f,z in [(1,0),(start,0),(end,.42),(N,.42)]:o.location=rest+Vector((0,0,z));o.keyframe_insert('location',frame=f)
    schedule.append({'object':o.name,'lift_start':start,'fade_end':end,'lift':.42})
   else:
    a=fade_material(o);alpha_keys(a,[(1,1),(112,1),(138,0),(N,0)]);schedule.append({'object':o.name,'fade_start':112,'fade_end':138})
else:
 # Small distant anonymous atmospheric figure; no face or period-specific styling.
 mat=bpy.data.materials.new('V5_distant_figure_neutral');mat.diffuse_color=(.065,.034,.018,1);mat.use_nodes=True;p=mat.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.065,.034,.018,1);p.inputs['Roughness'].default_value=.95
 def ellipsoid(name,scale):
  bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(mat)
  for poly in o.data.polygons:poly.use_smooth=True
  return o
 head=ellipsoid('V5_distant_head_no_face',(.11,.115,.145));torso=ellipsoid('V5_distant_plain_body',(.18,.105,.30));hips=ellipsoid('V5_distant_plain_hem',(.15,.10,.15))
 limbs={}
 for side in [-1,1]:
  for part in ['thigh','shin','upperarm','forearm']:limbs[(side,part)]=ellipsoid(f'V5_walk_{side}_{part}',(.055,.055,.2))
  limbs[(side,'foot')]=ellipsoid(f'V5_walk_{side}_foot',(.055,.10,.045))
 def segment(o,a,b,r):
  delta=b-a;o.location=(a+b)/2;o.rotation_euler=delta.to_track_quat('Z','Y').to_euler();o.scale=(r,r,delta.length/2+.02)
 for f in range(1,N+1):
  t=(f-1)/24;root=Vector((-13.0,.15+.25*t,0));bob=.008*math.cos(t*4*math.pi);head.location=root+Vector((0,0,1.56+bob));torso.location=root+Vector((0,0,1.18+bob));hips.location=root+Vector((0,0,.91+bob))
  for side in [-1,1]:
   phase=(t+(0 if side==-1 else .5))%1
   if phase<.6:fy=.075-.15*phase/.6;fz=.065
   else:q=(phase-.6)/.4;fy=-.075+.15*(q*q*(3-2*q));fz=.065+.055*math.sin(math.pi*q)
   hip=root+Vector((side*.085,0,.88+bob));foot=root+Vector((side*.085,fy,fz));delta=foot-hip;perp=Vector((0,-delta.z,delta.y)).normalized();knee=(hip+foot)/2+perp*math.sqrt(max(0,.43**2-(delta.length/2)**2))
   segment(limbs[(side,'thigh')],hip,knee,.065);segment(limbs[(side,'shin')],knee,foot,.047);limbs[(side,'foot')].location=foot
   swing=.075*math.sin(2*math.pi*phase);shoulder=root+Vector((side*.19,0,1.38+bob));elbow=root+Vector((side*.215,-swing,1.12+bob));wrist=root+Vector((side*.19,-1.6*swing,.91+bob));segment(limbs[(side,'upperarm')],shoulder,elbow,.045);segment(limbs[(side,'forearm')],elbow,wrist,.035)
  for o in [head,torso,hips,*limbs.values()]:
   o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f);o.keyframe_insert('scale',frame=f)
s.eevee.taa_render_samples=96
frames=range(1,N+1) if full else ([1,48,96] if mode=='street' else [1,38,80,120,144,168]);timings=[];t=time.perf_counter()
if full:(O/'frames').mkdir()
for f in frames:
 s.frame_set(f);s.render.filepath=str(O/'frames'/f'{f:04d}.png') if full else str(O/f'preview_{f:03d}.png');assert not Path(s.render.filepath).exists();a=time.perf_counter();bpy.ops.render.render(write_still=True);timings.append(time.perf_counter()-a)
out=R/'production/generated/blender'/f'prototypeB_lived_in_v5_{mode}_{"motion" if full else "preview"}_20261107.blend';assert not out.exists();bpy.ops.wm.save_as_mainfile(filepath=str(out))
with (O/('render_metrics.json' if full else 'preview_metrics.json')).open('x') as h:json.dump({'mode':mode,'seconds':time.perf_counter()-t,'per_frame_seconds':timings,'frames':len(timings),'slab_and_slice_schedule':schedule,'human':'distant anonymous procedural walk, no face/costume claim' if mode=='street' else 'outside detail view'},h,indent=2)
