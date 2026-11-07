import subprocess,json,time,hashlib
from pathlib import Path
ROOT=Path('D:/history-indian-subcontinent'); O=ROOT/'production/generated/validation/prototypeB_mixed_media_v1_20261107'
I=O/'imported/test_01'; O=O/'edit_attempt_03'; O.mkdir(); V7=ROOT/'production/generated/validation/prototypeB_v7_final_20261107/prototypeB_S04_reveal_v7.mp4'
metrics=[]
def run(tag,args):
 start=time.perf_counter();p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 with (O/(tag+'.log')).open('x',encoding='utf-8') as f:f.write(p.stderr)
 metrics.append({'step':tag,'seconds':time.perf_counter()-start,'exit_code':p.returncode})
 if p.returncode:raise RuntimeError(tag+' failed: '+p.stderr[-1500:])
 return p.stdout
# A plain editorial cut deliberately distinguishes an atmospheric interpretation from a diagram.
# Restrained grade reduces the palette jump without disguising the explanatory model as a site replica.
push=I/'S02_VT_A_simple_push_5s_720p.mp4'; para=I/'S02_VT_A_2p5D_parallax_5s_720p.mp4'
cut=O/'PrototypeB_S02_to_S04_continuity_v1.mp4'
filt="[0:v]eq=saturation=0.78:brightness=-0.012,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='S02  |  AI-still interpretation':fontsize=20:fontcolor=white:box=1:boxcolor=black@0.55:x=24:y=24,setsar=1[a];[1:v]eq=saturation=1.08:brightness=0.015,colorbalance=rs=0.025:bs=-0.025,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='S04  |  Explanatory 3D cutaway':fontsize=20:fontcolor=white:box=1:boxcolor=black@0.55:x=24:y=24,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='Visibility reveal - not historical cover movement or water simulation':fontsize=17:fontcolor=white:box=1:boxcolor=black@0.55:x=24:y=h-42,setsar=1[b];[a][b]concat=n=2:v=1:a=0[out]"
run('encode_continuity',['ffmpeg','-hide_banner','-n','-i',str(push),'-i',str(V7),'-filter_complex',filt,'-map','[out]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-r','24','-movflags','+faststart',str(cut)])
# Every encoded frame is represented once in ordered sheets: 24 frames per sheet, 5 per source clip.
qa=O/'qa_all_frames';qa.mkdir()
for label,clip in [('s02_push',push),('s02_parallax',para),('s04_v7',V7),('continuity',cut)]:
 meta=json.loads(run('probe_'+label,['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(clip)]))
 with (O/(label+'_metadata.json')).open('x') as f:json.dump(meta,f,indent=2)
 run('decode_'+label,['ffmpeg','-v','error','-i',str(clip),'-f','null','-'])
 run('sheets_'+label,['ffmpeg','-hide_banner','-n','-i',str(clip),'-vf',"scale=320:180,drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='%{n}':fontsize=16:fontcolor=white:box=1:boxcolor=black@0.6:x=4:y=4,tile=4x6:nb_frames=24",'-fps_mode','vfr',str(qa/(label+'_%02d.png'))])
# Native resolution samples around the editorial cut, plus a matched seam crop.
run('transition_detail',['ffmpeg','-hide_banner','-n','-i',str(cut),'-vf',"select='between(n,118,121)',tile=2x2:nb_frames=4",'-frames:v','1',str(O/'transition_frames_118_121.png')])
with (O/'edit_measurements.json').open('x') as f:json.dump(metrics,f,indent=2)
print(json.dumps(metrics))
