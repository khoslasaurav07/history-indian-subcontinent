"""Bounded v6 composition/reveal adjustment of preserved v5 blend.
No deletion, no material additions, no new historical feature types.
The extra cover instances restore the existing explanatory opening for a reveal.
"""
import bpy, json, math, time, sys, argparse, hashlib
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'production/generated/blender/prototypeB_indus_visual_blockout_v5.blend'
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def adjust_street(s):
    # Transform existing facade modules rather than rebuilding the street.
    edits={'north_near':(-8,.82,0,.1),'north_mid':(-.4,1.12,-.9,.85),'north_far':(5.7,.86,1.1,-.25),'north_depth':(12.2,1.0,.5,.5),'south_near':(-6,1.1,-.2,-.15),'south_mid':(1.4,.78,1.0,-.75),'south_far':(8.7,1.12,-.2,.2),'south_depth':(15.2,.9,.8,-.3)}
    for prefix,(pivot,scale,dx,dy) in edits.items():
        for o in s.objects:
            if o.name.startswith(prefix):
                o.location.x=pivot+(o.location.x-pivot)*scale+dx; o.location.y+=dy; o.scale.x*=scale
    end=s.objects['distant_staggered_return']; end.location=(34,2.6,1.6)
    end.rotation_euler.z=math.radians(-18)
    # Existing far masses overlap asymmetrically; the visible lane passes beside them.
    s.objects['background_right'].location=(29,-3.2,1.25)
    s.objects['background_left'].location=(25.5,4.5,1.55)
    # Plain secondary wall planes close the widened recesses; no added feature types.
    template=s.objects['north_near_left']; col=template.users_collection[0]
    for name,loc,dims in [('V6_north_secondary',(9,5.5,1.3),(36,.4,2.6)),('V6_south_secondary',(10,-5.7,1.2),(38,.4,2.4))]:
        o=template.copy(); o.data=template.data.copy(); col.objects.link(o); o.name=name; o.location=loc; o.scale=(1,1,1); o.dimensions=dims
    # A single existing return becomes a partial near-edge occluder.
    edge=s.objects['south_near_wall_return']; edge.location=(-4.8,-3.1,1.82); edge.scale.y*=1.25
    s.camera.name='CAM_S02_Street_v6'; s.camera.location=(-7.2,-.8,1.64); s.camera.data.lens=31
    aim(s.camera,(18,.1,1.48))
    s.objects['CP025_S02_sun'].rotation_euler=(1.0,.15,-.55)
    s.objects['CP025_S02_skyfill'].data.energy=780
    s.name='CP025_S02_v6'
def adjust_drain(s):
    s.name='CP025_S04_v6'; s.camera.name='CAM_S04_Drain_v6'
    s.camera.location=(4.5,5.7,5.7); s.camera.data.lens=42; aim(s.camera,(.25,-1.85,-.1))
    # Retain wall context but lower its image prominence; no added facade detail.
    for o in s.objects:
        if o.name.startswith('S04_back_') or o.name.startswith('S04_recess_context'):
            o.location.y-=1.1
    bounce=s.objects['S04_cutaway_bounce']; bounce.location=(1.5,-.6,2.3); bounce.data.energy=145; bounce.data.size=1.7
    aim(bounce,(1.725,-1.48,-.4))
    # Extend only the explanatory foreground opening so the deeper sump floor reads.
    s.objects['Settling_sump_deeper_floor'].dimensions.x+=.12
    s.objects['Settling_sump_deeper_floor'].dimensions.y+=.12
    ground=s.objects['ground_2_4']; ground.location.y+=.2; ground.dimensions.y-=.4
    for o in s.objects:
        if o.name.startswith('cutaway_earth_section') and o.location.y> -1.0:
            o.location.z=-.5; o.dimensions.z=.12
    # Cross-section: upper front sump courses are visible normally, then omitted
    # with the covers. This is a reversible explanatory slice, not a new mechanism.
    sliced=[]
    for o in s.objects:
        if o.name.startswith('sump_side_-1.05_') and o.location.z>-.3:sliced.append(o)
    for o in sliced:
        o.hide_render=False; o.keyframe_insert('hide_render',frame=1)
        o.hide_render=False; o.keyframe_insert('hide_render',frame=72)
        o.hide_render=True; o.keyframe_insert('hide_render',frame=73)
    # Copies of the already-approved flat cover proxy fill only the existing opening.
    template=next(o for o in s.objects if o.name.startswith('covered_continuation'))
    col=template.users_collection[0]; revealed=[]
    count=6; step=3.8/count
    for i in range(count):
        o=template.copy(); o.data=template.data.copy(); col.objects.link(o); o.name=f'V6_explanatory_cover_{i:02d}'
        o.location=(-1.55+(i+.5)*step,-1.48,.035); o.dimensions=(step-.008,1.75 if i>=4 else .84,.12)
        o.hide_render=False; o.keyframe_insert('hide_render',frame=1)
        cut=31+i*8
        o.hide_render=False; o.keyframe_insert('hide_render',frame=cut-1)
        o.hide_render=True; o.keyframe_insert('hide_render',frame=cut)
        revealed.append(o)
    s.frame_start=1; s.frame_end=120; s.render.fps=24
    s.timeline_markers.new('Ordinary covered drain',frame=1)
    s.timeline_markers.new('Reveal begins at platform outlet',frame=31)
    s.timeline_markers.new('Settling feature exposed',frame=73)
    s['reveal_note']='Sequential visibility is an explanatory cutaway, not slabs moving historically. No flow simulation or citywide routing claim.'
    return revealed,sliced

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--run-id',default='prototypeB_indus_visual_blockout_v6'); ap.add_argument('--stills-only',action='store_true'); args=ap.parse_args(sys.argv[sys.argv.index('--')+1:])
    if '/' in args.run_id or '\\' in args.run_id or '..' in args.run_id:raise ValueError('run-id must be a simple name')
    out=ROOT/'production/generated/blender'/f'{args.run_id}.blend'; pre=ROOT/'production/generated/validation'/args.run_id; val=out.with_suffix('.validation.json')
    if out.exists() or val.exists() or pre.exists():raise FileExistsError('Preserve existing run; supply a new run-id')
    pre.mkdir(parents=True); out.parent.mkdir(parents=True,exist_ok=True)
    t=time.perf_counter(); source_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
    bpy.context.preferences.filepaths.file_preview_type='NONE'
    bpy.context.preferences.filepaths.use_auto_save_temporary_files=False
    bpy.context.preferences.filepaths.temporary_directory=str(pre)
    s02=bpy.data.scenes['CP025_S02']; s04=bpy.data.scenes['CP025_S04']
    bpy.context.window.scene=s02; adjust_street(s02); bpy.context.view_layer.update()
    bpy.context.window.scene=s04; covers,sliced=adjust_drain(s04); bpy.context.view_layer.update()
    result={'classification':'UNASSESSED - inspect stills and reveal before choosing verdict','source_blend':str(SOURCE),'source_sha256':source_hash,'resolution':[1920,1080],'fps':24,'render_engine':'BLENDER_EEVEE','still_seconds':{},'reveal':{'duration_seconds':5,'preview_size':[1280,720],'sample_fps':12,'output_fps':24,'audio':False,'technique':'six sequential cover visibility switches plus existing sump front-wall cutaway'},'asset_cost_usd':0,'creator_time':'unmeasured','peak_vram':'unmeasured','visual_checks_required':['S02 lane continues beyond offset return','S02 near/mid/far hierarchy and subordinate human','S04 platform-outlet-street drain-sump immediately clear','S04 covered continuation dominates','S04 reveal explains hidden infrastructure without implying moving slabs','No additional custom historical geometry needed to prove method']}
    for shot,s in [('S02',s02),('S04',s04)]:
        bpy.context.window.scene=s; s.frame_set(120); s.render.resolution_percentage=100; s.render.resolution_x=1920; s.render.resolution_y=1080
        s.render.image_settings.file_format='PNG'; s.render.filepath=str(pre/f'prototypeB_{shot}_visual_blockout_v6.png'); start=time.perf_counter(); bpy.ops.render.render(write_still=True); result['still_seconds'][shot]=time.perf_counter()-start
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
    s04.frame_set(120); bpy.context.window.scene=s02
    bpy.ops.wm.save_as_mainfile(filepath=str(out)); result['total_build_render_save_seconds']=time.perf_counter()-t
    with val.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print('V6_RESULT',json.dumps(result))
    if not result['ok']:raise RuntimeError('Technical check failed; inspect preserved outputs')
if __name__=='__main__':main()


