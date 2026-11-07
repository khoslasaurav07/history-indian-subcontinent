import subprocess,time,json,hashlib
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_shared_world_v3_clear_20261107';metrics=[]
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
def run(name,args):
 t=time.perf_counter();p=subprocess.run(args,capture_output=True,text=True);metrics.append({'step':name,'seconds':time.perf_counter()-t,'returncode':p.returncode})
 with (O/(name+'.log')).open('x') as f:f.write(p.stderr)
 if p.returncode:raise RuntimeError(p.stderr[-2000:])
 return p.stdout
assert len(list((O/'frames').glob('*.png')))==336
v=O/'PrototypeB_S02_S04_shared_world_v3_clear.mp4'
vf="drawtext="+font+":text='Illustrative reconstruction':fontsize=17:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=28:y=h-36:enable='lt(t,9)',drawtext="+font+":text='Drainage - explanatory cutaway':fontsize=17:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=28:y=h-36:enable='gte(t,9)'"
run('encode',['ffmpeg','-hide_banner','-n','-framerate','24','-start_number','1','-i',str(O/'frames/%04d.png'),'-vf',vf,'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(v)])
probe=json.loads(run('probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(v)]));assert probe['streams'][0]['nb_read_frames']=='336'
run('decode',['ffmpeg','-v','error','-i',str(v),'-f','null','-'])
q=O/'review';q.mkdir()
run('sheets',['ffmpeg','-hide_banner','-n','-i',str(v),'-vf',"scale=320:180,drawtext="+font+":text='%{n}':fontsize=14:fontcolor=white:x=2:y=2,tile=5x8:nb_frames=40",'-fps_mode','vfr',str(q/'%02d.png')])
files=[v,R/'production/generated/blender/prototypeB_shared_world_v3_clear_20261107.blend',R/'production/generated/blender/prototypeB_v7_final_20261107.blend']
data={'measurements':metrics,'video':probe,'files':[{'path':str(f),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in files],'render':json.loads((O/'render_metrics.json').read_text())}
with (O/'manifest.json').open('x') as f:json.dump(data,f,indent=2)
with (R/'episodes/prototypes/prototype-b-indus/CP025-SHARED-WORLD-V3-CLEAR-MANIFEST-2026-11-07.json').open('x') as f:json.dump(data,f,indent=2)
print(json.dumps({'measurements':metrics,'render_seconds':data['render']['seconds'],'files':data['files']},indent=2))
