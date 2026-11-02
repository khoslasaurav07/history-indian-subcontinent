"""CP02.5, S02/S04 only. All dimensions are composition proxies.
Reuses existing approved primitive/wedge-well helpers; no external model assets.
New scenes retain the default scene and never delete or overwrite files.
"""
import bpy, math, json, sys, time, runpy, argparse, hashlib
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
ROOT=Path(__file__).resolve().parents[3]
H=runpy.run_path(str(Path(__file__).with_name('build_prototypeB_indus_greybox.py')))
ASSETS=ROOT/'production/generated/assets/prototypeB_v5'

def material(name,color,asset=None,scale=1.0):
    m=bpy.data.materials.new('V5_'+name); m.diffuse_color=(*color,1); m.use_nodes=True
    n=m.node_tree.nodes; l=m.node_tree.links; p=n.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*color,1); p.inputs['Roughness'].default_value=.86
    coord=n.new('ShaderNodeTexCoord'); mapping=n.new('ShaderNodeVectorMath'); mapping.operation='SCALE'; mapping.inputs[3].default_value=scale
    l.new(coord.outputs['Object'],mapping.inputs[0])
    noise=n.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value=6; noise.inputs['Detail'].default_value=3
    l.new(mapping.outputs[0],noise.inputs['Vector'])
    ramp=n.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color=(*(v*.76 for v in color),1); ramp.color_ramp.elements[1].color=(*(min(v*1.16,1) for v in color),1)
    l.new(noise.outputs['Fac'],ramp.inputs[0]); l.new(ramp.outputs['Color'],p.inputs['Base Color'])
    bump=n.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=.18; bump.inputs['Distance'].default_value=.025
    l.new(noise.outputs['Fac'],bump.inputs['Height']); l.new(bump.outputs['Normal'],p.inputs['Normal'])
    if asset:
        for suffix,dest in [('diff','Base Color'),('rough','Roughness'),('nor_gl','Normal')]:
            path=ASSETS/f'{asset}_{suffix}_2k.jpg'
            tex=n.new('ShaderNodeTexImage'); tex.image=bpy.data.images.load(str(path),check_existing=True); tex.projection='BOX'; tex.projection_blend=.2
            l.new(mapping.outputs[0],tex.inputs['Vector'])
            if suffix=='diff':
                mix=n.new('ShaderNodeMixRGB'); mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=.38; mix.inputs[2].default_value=(*color,1)
                l.new(tex.outputs['Color'],mix.inputs[1]); l.new(mix.outputs[0],p.inputs[dest])
            elif suffix=='rough':
                tex.image.colorspace_settings.name='Non-Color'; l.new(tex.outputs['Color'],p.inputs[dest])
            else:
                tex.image.colorspace_settings.name='Non-Color'
                # Triplanar normal RGB cannot be treated as tangent-space UV normals.
                # Use the blue channel as subtle surface microrelief; no displacement.
                bw=n.new('ShaderNodeRGBToBW'); l.new(tex.outputs['Color'],bw.inputs[0]); l.new(bw.outputs[0],bump.inputs['Height'])
    return m

M={}
def box(col,name,loc,dims,mat,bevel=.012):
    o=H['create_box'](col,name,loc,dims,M[mat])
    if bevel:
        mod=o.modifiers.new('Soft masonry edges','BEVEL'); mod.width=bevel; mod.segments=2
    return o

def row(col,name,x0,x1,y,z,mat='brick',width=.14,height=.07):
    count=max(1,round((x1-x0)/.28)); step=(x1-x0)/count
    for i in range(count):box(col,f'{name}_{i}',(x0+(i+.5)*step,y,z),(step-.008,width,height-.006),mat,.004)

def facade(col,tag,x0,x1,y,height,door,depth=.52):
    # Plain recessed rectangular openings; no unsupported architectural ornament.
    doorwidth=.95; openingheight=1.95
    for a,b,label in [(x0,door-doorwidth/2,'left'),(door+doorwidth/2,x1,'right')]:
        if b>a:box(col,f'{tag}_{label}',((a+b)/2,y,height/2),(b-a,depth,height),'plaster',.025)
    box(col,tag+'_header',(door,y,(height+openingheight)/2),(doorwidth,depth,height-openingheight),'plaster',.02)
    sign=1 if y>0 else -1
    box(col,tag+'_recess_back',(door,y+sign*.9,.95),(1.0,.15,1.9),'dark',.005)
    for a in [door-.53,door+.53]:box(col,tag+'_door_return',(a,y+sign*.42,.95),(.12,.85,1.9),'plaster')
    box(col,tag+'_wall_return',(x1,y+sign*.7,height/2),(.4,1.5,height),'plaster',.02)
    # Selected low fired-brick bands, mostly finished walls.
    if 'near' in tag or 'mid' in tag:
        for c in range(3):
            row(col,tag+f'_brick_{c}',x0,min(x0+1.8,door-.53),y-sign*(depth/2+.025),.04+c*.075)

def lighting(scene,col):
    world=bpy.data.worlds.new(scene.name+'_sky'); world.use_nodes=True; scene.world=world
    bg=world.node_tree.nodes.get('Background'); bg.inputs['Color'].default_value=(.53,.65,.8,1); bg.inputs['Strength'].default_value=.45
    sun=bpy.data.lights.new(scene.name+'_sun','SUN'); sun.energy=3.2; sun.use_shadow=True; sun.color=(1,.84,.65); sun.angle=.10
    ob=bpy.data.objects.new(sun.name,sun); col.objects.link(ob); ob.rotation_euler=(.85,.25,-.65)
    light=bpy.data.lights.new(scene.name+'_skyfill','AREA'); light.energy=650; light.use_shadow=True; light.color=(.67,.8,1); light.shape='DISK'; light.size=8
    ob=bpy.data.objects.new(light.name,light); col.objects.link(ob); ob.location=(0,1,8); H['look_at'](ob,(2,0,0))

def new_scene(shot):
    s=bpy.data.scenes.new('CP025_'+shot); bpy.context.window.scene=s
    c=bpy.data.collections.new(shot+'_shot_specific'); s.collection.children.link(c)
    s.render.engine='BLENDER_EEVEE'; s.eevee.use_raytracing=True; s.render.resolution_x=1920; s.render.resolution_y=1080; s.render.resolution_percentage=100; s.render.fps=24
    s.render.image_settings.file_format='PNG'; s.render.film_transparent=False
    s.view_settings.view_transform='AgX'; s.render.image_settings.color_mode='RGB'
    lighting(s,c)
    return s,c

def street():
    s,c=new_scene('S02')
    box(c,'S02_ground',(12,0,-.45),(60,22,.9),'ground',0)
    for tag,a,b,y,h,d in [('north_near',-8,-.5,2.65,3.0,-3.4),('north_mid',-.4,5.5,3.05,3.6,1.2),('north_far',5.7,12,2.8,2.9,8.1),('north_depth',12.2,22,3.4,3.25,16),('south_near',-6,1,-2.9,3.65,-1.8),('south_mid',1.4,8.5,-3.35,2.8,4.0),('south_far',8.7,15,-2.85,3.5,11.8),('south_depth',15.2,25,-3.4,3.1,20)]:
        facade(c,tag,a,b,y,h,d)
    box(c,'distant_staggered_return',(32,1.5,1.6),(.5,7,3.2),'plaster',.025)
    # Distant plain masses stagger the skyline without sealing the street corridor.
    box(c,'background_left',(26,4.4,1.55),(5,2.3,3.1),'plaster',.025)
    box(c,'background_right',(28,-3.9,1.25),(4,2.0,2.5),'plaster',.025)
    for i in range(34):box(c,f'S02_covered_drain_{i}',(-6+i*.8,-2.4,.025),(.78,.6,.07),'cover',.008)
    human=H['build_human_proxy'](c,{'human':M['human']})
    # Move the existing abstract proxy to a subordinate distant position.
    original=human[0].location.copy()
    for o in human:o.location+=Vector((16-original.x,2.25-original.y,0))
    cam=H['create_camera'](c,'CAM_S02_Street_v5',(-7,-.65,1.64),(13,-.6,1.48),32)
    s.camera=cam; s['human_boundary']='generic scale proxy; no costume, face, hair or identity'
    return s,human

def infrastructure():
    s,c=new_scene('S04')
    # Ground is tessellated around a real channel/sump void, never layered over it.
    xs=[-12,-7,1.25,2.2,7,14]; ys=[-9,-2.0,-1.86,-1.10,-1.0,7]
    for ix,(a,b) in enumerate(zip(xs,xs[1:])):
        for iy,(d,e) in enumerate(zip(ys,ys[1:])):
            x=(a+b)/2; y=(d+e)/2
            if -7<x<7 and -1.86<y<-1.10:continue
            if 1.25<x<2.2 and -2<y<-1:continue
            box(c,f'ground_{ix}_{iy}',(x,y,-.45),(b-a,e-d,.9),'ground',0)
    facade(c,'S04_back_left',-8,-3.9,-4.4,2.5,-5.5)
    facade(c,'S04_back_right',-.1,9,-4.7,2.9,4.7)
    box(c,'S04_recess_context',(-2,-5.5,1.4),(3.7,.35,2.8),'plaster',.02)
    well=H['build_well'](c,{'brick':M['brick']})
    # Preserve wedge courses; add subtle bevel and a dark shaft proxy below ring.
    for o in well:
        mod=o.modifiers.new('Worn brick edges','BEVEL'); mod.width=.004; mod.segments=2
    H['create_cylinder'](c,'Well_dark_depth_PROXY',(-2.75,-2.65,.025),.54,.025,M['dark'])
    # Platform top meets small-drain floor at .18, which falls to .08 at outlet.
    box(c,'Bathing_platform_base',(-1.0,-3.0,.07),(1.65,1.3,.14),'brick')
    for j in range(8):row(c,f'platform_paving_{j}',-1.8,-.2,-3.57+j*.155,.16,width=.15,height=.055)
    smallfloor=box(c,'Small_drain_sloping_floor',(-1.1,-2.16,.098),(.23,1.3,.06),'drain',.004); smallfloor.rotation_euler.x=math.radians(-4.4)
    for x in [-1.26,-.94]:
        for j in range(8):box(c,f'small_curb_{x}_{j}',(x,-2.75+j*.15,.15),(.09,.145,.20),'brick',.004)
    # Full long covered drain, junction opening at x=-1.1, sump at x=1.725.
    for a,b in [(-7,1.25),(2.2,7)]:box(c,'street_drain_floor',((a+b)/2,-1.48,-.32),(b-a,.52,.08),'drain',.005)
    for y in [-1.80,-1.16]:
        spans=[(-7,1.25),(2.2,7)] if y>-1.5 else [(-7,-1.25),(-.95,1.25),(2.2,7)]
        for a,b in spans:
            for course in range(5):row(c,f'drain_wall_{y}_{a}_{course}',a,b,y,-.285+course*.07,width=.12)
    # One contiguous explanatory opening encompasses inlet and sump; covers dominate.
    covers=[]
    for a,b in [(-7,-1.55),(2.25,7)]:
        count=math.ceil((b-a)/.67); step=(b-a)/count
        for i in range(count):covers.append(box(c,f'covered_continuation_{a}_{i}',(a+(i+.5)*step,-1.48,.035),(step-.008,.84,.12),'cover',.008))
    box(c,'Settling_sump_deeper_floor',(1.725,-1.48,-.56),(.95,.95,.10),'drain',.006)
    for y in [-1.91,-1.05]:
        for course in range(8):row(c,f'sump_side_{y}_{course}',1.25,2.2,y,-.49+course*.07,width=.12)
    # Dark earth skirt makes cutaway depth readable without blue sky leaking under ground.
    for y in [-2.04,-.97]:box(c,'cutaway_earth_section',(1.725,y,-.33),(.95,.15,.66),'ground',0)
    # End walls below channel invert leave genuine inlet/outlet openings.
    for x in [1.31,2.14]:box(c,'sump_low_end',(x,-1.48,-.44),(.12,.74,.18),'brick',.005)
    # Subtle cool bounce specifically illuminates the explanatory interior.
    ld=bpy.data.lights.new('S04_cutaway_bounce','AREA'); ld.energy=55; ld.use_shadow=True; ld.size=3; ld.color=(.8,.88,1)
    lo=bpy.data.objects.new(ld.name,ld); c.objects.link(lo); lo.location=(.3,-.8,2.5); H['look_at'](lo,(.2,-1.5,-.3))
    cam=H['create_camera'](c,'CAM_S04_Drain_v5',(5.5,6.6,6.8),(-.15,-2.1,.05),44)
    s.camera=cam
    s['representative_reconstruction']='Not an intact excavated chain. Opening is an explanatory cutaway; no modern sewer equivalence.'
    return s,covers

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',required=True); ap.add_argument('--preview-dir',required=True); ap.add_argument('--validation',required=True)
    args=ap.parse_args(sys.argv[sys.argv.index('--')+1:]); out=Path(args.output).resolve(); val=Path(args.validation).resolve(); pre=Path(args.preview_dir).resolve()
    paths=[out,val]+[pre/f'prototypeB_{shot}_visual_blockout_v5.png' for shot in ['S02','S04']]
    for p in paths:
        if not p.is_relative_to(ROOT):raise ValueError('All outputs must remain in repository')
        if p.exists():raise FileExistsError('Preserve existing output: '+str(p))
    for p in paths:p.parent.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    M.update(plaster=material('plaster',(.66,.51,.34),'clay_plaster',.48),ground=material('ground',(.42,.32,.21),'sand_01',.34),brick=material('fired_brick',(.28,.115,.048),scale=2),cover=material('cover',(.23,.17,.10),scale=2),drain=material('drain_inner',(.20,.13,.075),scale=2),human=material('abstract_human',(.15,.14,.12)),dark=material('recess_shadow',(.075,.055,.035)))
    s02,human=street(); bpy.context.view_layer.update(); s04,covers=infrastructure(); bpy.context.view_layer.update(); bpy.context.window.scene=s02; bpy.context.view_layer.update()
    projection=world_to_camera_view(s02,s02.camera,human[0].location)
    covered=sum(o.dimensions.x for o in covers)/14
    checks={'S02_eye_height':1.4<s02.camera.location.z<1.8,'S02_human_off_center_projection':abs(projection.x-.5)>.06,'S02_human_in_frame':0<projection.x<1 and 0<projection.y<1 and projection.z>0,'S02_multiple_facade_planes':len({round(o.location.y,2) for o in s02.objects if o.type=='MESH' and 'header' in o.name})>=4,'S04_majority_covered_length':covered>.6,'S04_outlet_wall_opening':not any(abs(o.location.x+1.1)<o.dimensions.x/2 and abs(o.location.y+1.80)<.05 for o in s04.objects if o.type=='MESH' and o.name.startswith('drain_wall_')),'S04_sump_lower_than_channel':next(o.location.z for o in s04.objects if o.name.startswith('Settling_sump_deeper_floor'))<min(o.location.z for o in s04.objects if o.name.startswith('street_drain_floor'))}
    result={'ok':all(checks.values()),'errors':[k for k,v in checks.items() if not v],'technical_checks':checks,'classification':'UNASSESSED - visual review required','automated_limits':'Projection is not an occlusion test. Geometry checks do not prove visual acceptance.','covered_fraction':covered,'human_screen_xy':[projection.x,projection.y],'resolution':[1920,1080],'fps':24,'engine':'BLENDER_EEVEE','historical_boundaries':H['HISTORICAL_BOUNDARIES'],'visual_inspection_required':{'S02':['street depth and focal path','facade rhythm','subordinate generic human','no prop dominance','material/light plausibility'],'S04':['platform to outlet to street drain immediately clear','cutaway intentional','sump bottom and thickness visible','well non-dominant and brick-built','covers dominate in image','no modern plumbing cues']},'renders':[],'cost_asset_usd':0,'peak_vram':'not measured','active_creator_time':'not measured'}
    for shot,s in [('S02',s02),('S04',s04)]:
        bpy.context.window.scene=s; s.render.filepath=str(pre/f'prototypeB_{shot}_visual_blockout_v5.png'); t=time.perf_counter(); bpy.ops.render.render(write_still=True)
        result['renders'].append({'shot':shot,'path':s.render.filepath,'seconds':time.perf_counter()-t,'meshes':sum(o.type=='MESH' for o in s.objects)})
    bpy.context.window.scene=s02
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    result['build_render_save_seconds']=time.perf_counter()-start; result['blend']=str(out)
    with val.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
    print(json.dumps(result,indent=2))
    if not result['ok']:raise RuntimeError('Technical checks need attention; visual classification remains separate')
if __name__=='__main__':main()


