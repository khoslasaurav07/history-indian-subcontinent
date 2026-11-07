"""Assemble native Flow shots and preserved 3D explanation without rerendering."""
import json, subprocess, time
from pathlib import Path
R=Path('D:/history-indian-subcontinent')
O=R/'production/generated/validation/prototypeB_flow_v7_20261107'
metrics=[]
def run(label,args):
    t=time.perf_counter(); p=subprocess.run(args,capture_output=True,text=True)
    metrics.append({'step':label,'seconds':time.perf_counter()-t,'returncode':p.returncode})
    with (O/(label+'.log')).open('x',encoding='utf-8') as f:f.write(p.stderr)
    if p.returncode:raise RuntimeError(p.stderr[-2500:])
a=O/'S02_flow_omni12_take01_original.mp4'; b=O/'S04_flow_omni12_take01_original.mp4'
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
label="drawtext="+font+":text='Illustrative reconstruction':fontsize=17:fontcolor=white@0.85:shadowcolor=black@0.6:shadowx=1:shadowy=1:x=28:y=h-35"
base=['ffmpeg','-hide_banner','-n','-i',str(a),'-i',str(b)]
norm='fps=24,setsar=1,setpts=PTS-STARTPTS,format=yuv420p'
fc=f'[0:v]{norm}[a];[1:v]{norm}[b];[a][b]concat=n=2:v=1:a=0,{label}[v]'
run('ai_pair_encode',base+['-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-crf','17','-movflags','+faststart',str(O/'PrototypeB_AI_motion_pair_v7.mp4')])
# Reuse the existing seven seconds of individually rendered detail frames.
detail=R/'production/generated/validation/prototypeB_lived_in_v5_20261107/detail/frames/%04d.png'
explain="drawtext="+font+":text='Beneath the covers - explanatory cutaway':fontsize=17:fontcolor=white@0.9:shadowcolor=black@0.6:shadowx=1:shadowy=1:x=28:y=h-35"
fc=f'[0:v]{norm},{label}[a];[1:v]{norm},{label}[b];[2:v]{norm},{explain}[c];[a][b][c]concat=n=3:v=1:a=0[v]'
run('mixed_sequence_encode',base+['-framerate','24','-start_number','1','-i',str(detail),'-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-crf','17','-movflags','+faststart',str(O/'PrototypeB_street_to_drainage_v7.mp4')])
with (O/'assembly_metrics.json').open('x') as f:json.dump(metrics,f,indent=2)
print(json.dumps(metrics))
