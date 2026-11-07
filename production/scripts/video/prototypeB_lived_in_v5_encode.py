import subprocess,time,json,hashlib
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_lived_in_v5_20261107';metrics=[]
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
def run(name,args):
 t=time.perf_counter();p=subprocess.run(args,capture_output=True,text=True);metrics.append({'step':name,'seconds':time.perf_counter()-t,'returncode':p.returncode})
 with (O/(name+'.log')).open('x') as h:h.write(p.stderr)
 if p.returncode:raise RuntimeError(p.stderr[-1800:])
 return p.stdout
assert len(list((O/'street/frames').glob('*.png')))==96
assert len(list((O/'detail/frames').glob('*.png')))==168
v=O/'PrototypeB_plaster_walk_smooth_reveal_v5.mp4'
fc="[0:v]setsar=1,drawtext="+font+":text='Illustrative reconstruction - AI imagery + 3D':fontsize=17:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=28:y=h-36[a];[1:v]setsar=1,drawtext="+font+":text='Drainage - explanatory animation':fontsize=17:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=28:y=h-36[b];[a][b]concat=n=2:v=1:a=0[v]"
run('encode',['ffmpeg','-hide_banner','-n','-framerate','24','-start_number','1','-i',str(O/'street/frames/%04d.png'),'-framerate','24','-start_number','1','-i',str(O/'detail/frames/%04d.png'),'-filter_complex',fc,'-map','[v]','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(v)])
probe=json.loads(run('probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(v)]));assert probe['streams'][0]['nb_read_frames']=='264'
run('decode',['ffmpeg','-v','error','-i',str(v),'-f','null','-'])
q=O/'review';q.mkdir()
run('sheets',['ffmpeg','-hide_banner','-n','-i',str(v),'-vf',"scale=320:180,drawtext="+font+":text='%{n}':fontsize=14:fontcolor=white:x=2:y=2,tile=5x8:nb_frames=40",'-fps_mode','vfr',str(q/'%02d.png')])
files=[v,*sorted((O/'assets').glob('*.png')),R/'production/generated/blender/prototypeB_lived_in_v5_street_motion_20261107.blend',R/'production/generated/blender/prototypeB_lived_in_v5_detail_motion_20261107.blend',R/'production/generated/blender/prototypeB_v7_final_20261107.blend']
data={'measurements':metrics,'video':probe,'files':[{'path':str(f),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in files],'render':{m:json.loads((O/m/'render_metrics.json').read_text()) for m in ['street','detail']},'generation':{'tool':'image_gen.imagegen','type':'2 edited AI plaster stills plus reused v4 open-drain plate; Blender animation, not AI-native video','model':'not exposed','billing':'not exposed; unknown','service_generation_seconds':'not instrumented'},'source_v7_expected_sha256':'bcedd8edbc144967e902f37a7f4f5593764c7c10f008882f0a2f0de266f19f26'}
assert data['files'][-1]['sha256']==data['source_v7_expected_sha256']
for path in [O/'manifest.json',R/'episodes/prototypes/prototype-b-indus/CP025-LIVED-IN-V5-MANIFEST-2026-11-07.json']:
 with path.open('x') as h:json.dump(data,h,indent=2)
print(json.dumps({'measurements':metrics,'render_seconds':{m:data['render'][m]['seconds'] for m in data['render']},'video_bytes':v.stat().st_size,'source_v7_unchanged':True}))
