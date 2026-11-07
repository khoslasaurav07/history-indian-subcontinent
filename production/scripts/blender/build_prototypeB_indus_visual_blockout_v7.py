"""Bounded v7 corrections from preserved packed v6 blend.
No deletion, no material additions, no new historical feature types.
Transforms existing objects only; no additions or deletion.
"""
import bpy, json, math, time, sys, argparse, hashlib
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'production/generated/blender/prototypeB_indus_visual_blockout_v6.blend'
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def adjust_street(s):
    # Thicken existing facade masses away from the street to meet backing planes.
    # Close only the external bay ends; retain every existing doorway/recess.
    for side,sign in [('north',1),('south',-1)]:
        prefixes=[side+'_'+x for x in ['near','mid','far','depth']]
        for prefix in prefixes:
            for suffix in ['left','right','header']:
                o=s.objects[prefix+'_'+suffix]
                front=o.location.y-sign*o.dimensions.y/2
                back=sign*5.65
                o.location.y=(front+back)/2; o.dimensions.y=abs(back-front)
        bpy.context.view_layer.update()
        for prev,nxt in zip(prefixes,prefixes[1:]):
            left=s.objects[prev+'_right']; right=s.objects[nxt+'_left']
            a=left.location.x+left.dimensions.x/2; b=right.location.x-right.dimensions.x/2
            join=(a+b)/2
            left.dimensions.x+=join-a+.02; left.location.x+=(join-a+.02)/2
            right.dimensions.x+=b-join+.02; right.location.x-=(b-join+.02)/2
    # Recompose the three existing far masses into overlapping street edges.
    left=s.objects['background_left']; left.location=(26,3.9,1.55);left.dimensions=(8,5.0,3.1)
    right=s.objects['background_right'];right.location=(28,-3.8,1.5);right.dimensions=(8,3.0,3.0)
    end=s.objects['distant_staggered_return'];end.rotation_euler.z=0;end.dimensions=(12,.5,3.2);end.location=(33,-1.5,1.6);end.rotation_euler.z=math.radians(-25)
    s.camera.name='CAM_S02_Street_v7';s.camera.location=(-7.2,.6,1.64);s.camera.data.lens=31
    aim(s.camera,(24,-.8,1.48))
    s.name='CP025_S02_v7'

def adjust_drain(s):
    s.name='CP025_S04_v7';s.camera.name='CAM_S04_Drain_v7'
    covers=sorted([o for o in s.objects if o.name.startswith('V6_explanatory_cover')],key=lambda o:o.name)
    # Existing modules, same positions, thickness and visibility timing.
    # Sump pair span its existing masonry with a small bearing, not broad wings.
    for i,o in enumerate(covers):
        o.name=f'V7_explanatory_cover_{i:02d}'
        if i>=4:o.dimensions.y=.98
    # Ground slice is revealed with the existing front-wall slice, not hidden
    # under oversized slabs in the ordinary opening state.
    ground=s.objects['ground_2_4']
    final_y=ground.location.y; final_scale=ground.scale.y
    far=ground.location.y+ground.dimensions.y/2
    dim=far-(-.97)
    ground.location.y=(far-.97)/2;ground.dimensions.y=dim
    ground.keyframe_insert('location',frame=1);ground.keyframe_insert('scale',frame=1)
    ground.keyframe_insert('location',frame=72);ground.keyframe_insert('scale',frame=72)
    ground.location.y=final_y;ground.scale.y=final_scale
    ground.keyframe_insert('location',frame=73);ground.keyframe_insert('scale',frame=73)
    action=ground.animation_data.action
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for k in fc.keyframe_points:k.interpolation='CONSTANT'
    # Narrow inherited blue seam at the explanatory floor/earth boundary.
    s.objects['Settling_sump_deeper_floor'].dimensions.y=1.8
    s.objects['Settling_sump_deeper_floor'].dimensions.x+=.12
    sliced=[o for o in s.objects if o.name.startswith('sump_side_-1.05_') and o.location.z>-.3]
    s['reveal_note']='Explanatory visibility/ground slice only; no historical moving covers or hydraulic simulation.'
    return covers,sliced

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--run-id',default='prototypeB_indus_visual_blockout_v7'); ap.add_argument('--stills-only',action='store_true'); args=ap.parse_args(sys.argv[sys.argv.index('--')+1:])
    if '/' in args.run_id or '\\' in args.run_id or '..' in args.run_id:raise ValueError('run-id must be a simple name')
    out=ROOT/'production/generated/blender'/f'{args.run_id}.blend'; pre=ROOT/'production/generated/validation'/args.run_id; val=out.with_suffix('.validation.json')
    if out.exists() or val.exists() or pre.exists():raise FileExistsError('Preserve existing run; supply a new run-id')
    pre.mkdir(parents=True); out.parent.mkdir(parents=True,exist_ok=True)
    t=time.perf_counter(); source_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
    bpy.context.preferences.filepaths.file_preview_type='NONE'
    bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
    bpy.context.preferences.filepaths.temporary_directory=str(pre)
    s02=bpy.data.scenes['CP025_S02_v6']; s04=bpy.data.scenes['CP025_S04_v6']
    bpy.context.window.scene=s02; adjust_street(s02); bpy.context.view_layer.update()
    bpy.context.window.scene=s04; covers,sliced=adjust_drain(s04); bpy.context.view_layer.update()
    result={'classification':'UNASSESSED - inspect stills and reveal before choosing verdict','source_blend':str(SOURCE),'source_sha256':source_hash,'resolution':[1920,1080],'fps':24,'render_engine':'BLENDER_EEVEE','still_seconds':{},'reveal':{'duration_seconds':5,'preview_size':[1280,720],'sample_fps':12,'output_fps':24,'audio':False,'technique':'six sequential cover visibility switches plus existing sump front-wall cutaway'},'asset_cost_usd':0,'creator_time':'unmeasured','peak_vram':'unmeasured','visual_checks_required':['S02 lane continues beyond offset return','S02 near/mid/far hierarchy and subordinate human','S04 platform-outlet-street drain-sump immediately clear','S04 covered continuation dominates','S04 reveal explains hidden infrastructure without implying moving slabs','No additional custom historical geometry needed to prove method']}
    for shot,s in [('S02',s02),('S04',s04)]:
        bpy.context.window.scene=s; s.frame_set(120); s.render.resolution_percentage=100; s.render.resolution_x=1920; s.render.resolution_y=1080
        s.render.image_settings.file_format='PNG'; s.render.filepath=str(pre/f'prototypeB_{shot}_visual_blockout_v7.png'); start=time.perf_counter(); bpy.ops.render.render(write_still=True); result['still_seconds'][shot]=time.perf_counter()-start
    bpy.context.window.scene=s04
    normal=[]; final=[]
    for frame,target in [(1,normal),(120,final)]:
        s04.frame_set(frame); target.extend(not o.hide_render for o in covers)
    base=[o for o in s04.objects if o.name.startswith('covered_continuation')]
    covered=sum(o.dimensions.x for o in base)/14
    bpy.context.window.scene=s02; bpy.context.view_layer.update()
    human=next(o for o in s02.objects if 'HumanProxy_Torso' in o.name); p=world_to_camera_view(s02,s02.camera,human.location)
    checks={'source_preserved':hashlib.sha256(SOURCE.read_bytes()).hexdigest()==source_hash,'covers_present_at_start':all(normal),'opening_exposed_at_end':not any(final),'majority_run_covered_at_end':covered>.6,'human_in_frame':0<p.x<1 and 0<p.y<1 and p.z>0,'1080p_stills':True}
    result.update(technical_checks=checks,ok=all(checks.values()),covered_fraction_end=covered,human_screen_xy=[p.x,p.y],errors=[k for k,v in checks.items() if not v])
    if not args.stills_only:
        frames=pre/'reveal_frames'; frames.mkdir(); bpy.context.window.scene=s04
        s04.render.resolution_x=1280; s04.render.resolution_y=720
        begin=time.perf_counter()
        for i in range(60):
            s04.frame_set(1+i*2); s04.render.filepath=str(frames/f'{i+1:04d}.png'); bpy.ops.render.render(write_still=True)
        result['reveal']['render_seconds']=time.perf_counter()-begin; result['reveal']['frame_count']=60
        s04.render.resolution_x=1920; s04.render.resolution_y=1080
    s04.frame_set(1); covered_start=time.perf_counter(); s04.render.filepath=str(pre/'prototypeB_S04_covered_v7.png'); bpy.context.window.scene=s04; bpy.ops.render.render(write_still=True); result['still_seconds']['S04_covered']=time.perf_counter()-covered_start
    s04.frame_set(120); bpy.context.window.scene=s02
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out)); result['total_build_render_save_seconds']=time.perf_counter()-t
    with val.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print('V7_RESULT',json.dumps(result))
    if not result['ok']:raise RuntimeError('Technical check failed; inspect preserved outputs')
if __name__=='__main__':main()
