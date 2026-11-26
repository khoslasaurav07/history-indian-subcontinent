"""Preserved-footage continuity edit; no generation, overwrite, cleanup or rerender."""
from pathlib import Path
import subprocess, time, json, hashlib
R=Path('D:/history-indian-subcontinent').resolve()
O=R/'production/generated/validation/prototypeB_flow_edit_v8_20261125'
V=R/'production/generated/validation/prototypeB_flow_v7_20261107'
F=R/'production/generated/validation/prototypeB_lived_in_v5_20261107/detail/frames/%04d.png'
for p in (O,V,F.parent):
    assert p.resolve().is_relative_to(R)
metrics=[]
def run(label,args):
    start=time.perf_counter()
    p=subprocess.run(args,capture_output=True,text=True)
    metrics.append(dict(step=label,seconds=time.perf_counter()-start,returncode=p.returncode))
    with (O/(label+'.log')).open('x',encoding='utf-8') as f:f.write(p.stderr)
    if p.returncode:raise RuntimeError(p.stderr[-2000:])
    return p.stdout
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
def title(text,start,end):
    return f"drawtext={font}:text='{text}':fontsize=26:fontcolor=white:shadowcolor=black@0.7:shadowx=1:shadowy=2:x=40:y=h-90:enable='between(t,{start},{end})'"
norm='fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p'
# Match the well's approximate scale/location to the last AI frame, then smoothly
# return to the full preserved reveal over 60 frames. No spatial reconstruction.
u='min(on/60,1)'
e=f'({u}*{u}*(3-2*{u}))'
z=f'1.64-0.64*{e}'
zoom=f"zoompan=z='{z}':x='250*(zoom-1)/0.64':y='40*(zoom-1)/0.64':d=1:s=1280x720:fps=24"
fc=f'[0:v]{norm}[a];[1:v]{norm}[b];[2:v]{zoom},{norm}[c];[a][b][c]concat=n=3:v=1:a=0'
fc+=','+title('What made this street work?',0.5,4.5)
fc+=','+title('Follow the small channel.',6.5,10.5)
fc+=','+title('The story continues beneath the covers.',13,18)
fc+=f",drawtext={font}:text='AI reconstruction / illustrative arrangement':fontsize=15:fontcolor=white@0.85:shadowcolor=black:shadowx=1:shadowy=1:x=40:y=h-35:enable='lt(t,12)'"
fc+=f",drawtext={font}:text='Explanatory cutaway / covers lifted for illustration':fontsize=15:fontcolor=white@0.85:shadowcolor=black:shadowx=1:shadowy=1:x=40:y=h-35:enable='gte(t,12)'[v]"
out=O/'PrototypeB_continuity_story_v8.mp4'
run('encode',['ffmpeg','-hide_banner','-n','-i',str(V/'S02_flow_omni12_take01_original.mp4'),'-i',str(V/'S04_flow_omni12_take01_original.mp4'),'-framerate','24','-start_number','1','-i',str(F),'-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-crf','17','-movflags','+faststart',str(out)])
probe=json.loads(run('probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)]))
run('decode',['ffmpeg','-v','error','-i',str(out),'-f','null','-'])
run('review',['ffmpeg','-v','error','-n','-i',str(out),'-vf','scale=320:180,tile=6x6:nb_frames=36','-fps_mode','vfr',str(O/'review_%02d.png')])
run('boundary',['ffmpeg','-v','error','-n','-ss','11.75','-i',str(out),'-t','0.5','-vf','scale=640:360,tile=4x3:nb_frames=12','-frames:v','1',str(O/'transition_12_frames.png')])
with (O/'manifest.json').open('x',encoding='utf-8') as f:json.dump(dict(output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),bytes=out.stat().st_size,metrics=metrics,probe=probe,new_generation_count=0,new_provider_credits=0,audio='excluded; not auditioned',status='visual review, not final acceptance'),f,indent=2)
print(json.dumps(metrics))