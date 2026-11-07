import subprocess,time,json
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_mixed_media_v2_20261107';I=R/'production/generated/validation/prototypeB_mixed_media_v1_20261107/imported/test_01/S02_VT_A_simple_push_5s_720p.mp4';S=R/'production/generated/validation/prototypeB_v7_final_20261107/prototypeB_S04_reveal_v7.mp4'
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
f=("[0:v]eq=saturation=0.76:contrast=1.025,fade=t=in:st=0:d=0.25,fade=t=out:st=4.8:d=0.2,drawtext="+font+":text='Illustrative reconstruction':fontsize=18:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=32:y=h-38,setsar=1[a];"
"[1:v]crop=1120:630:80:36,scale=1280:720,eq=saturation=1.12:contrast=1.08:gamma=0.98,colorbalance=rs=0.07:gs=0.015:bs=-0.055:rm=0.025:bm=-0.03,fade=t=in:st=0:d=0.2,fade=t=out:st=4.75:d=0.25,drawtext="+font+":text='Drainage - explanatory cutaway':fontsize=18:fontcolor=white:shadowcolor=black:shadowx=1:shadowy=1:x=32:y=h-38,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]")
metrics=[]
def run(name,args):
 t=time.perf_counter();p=subprocess.run(args,capture_output=True,text=True);metrics.append({'step':name,'seconds':time.perf_counter()-t,'returncode':p.returncode})
 with (O/(name+'.log')).open('x') as h:h.write(p.stderr)
 if p.returncode:raise RuntimeError(p.stderr[-1200:])
 return p.stdout
v=O/'PrototypeB_S02_to_S04_review_v2.mp4'
run('polish_encode',['ffmpeg','-hide_banner','-n','-i',str(I),'-i',str(S),'-filter_complex',f,'-map','[v]','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-r','24','-movflags','+faststart',str(v)])
m=json.loads(run('polish_probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(v)]))
assert m['streams'][0]['nb_read_frames']=='240'
run('polish_decode',['ffmpeg','-v','error','-i',str(v),'-f','null','-'])
q=O/'review_frames';q.mkdir()
run('polish_sheets',['ffmpeg','-hide_banner','-n','-i',str(v),'-vf',"scale=320:180,drawtext="+font+":text='%{n}':fontsize=14:fontcolor=white:x=2:y=2,tile=5x8:nb_frames=40",'-fps_mode','vfr',str(q/'%02d.png')])
with (O/'polish_metrics.json').open('x') as h:json.dump({'measurements':metrics,'video':m},h,indent=2)
print(json.dumps(metrics))
