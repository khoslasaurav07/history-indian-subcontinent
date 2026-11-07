import subprocess,json,time,re,hashlib,textwrap
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_story_v6_20261107';M=json.loads((O/'manifest.json').read_text());rows=M['timeline'];logs=[]
def run(name,args):
 t=time.perf_counter();p=subprocess.run(args,capture_output=True,text=True);logs.append(dict(step=name,seconds=time.perf_counter()-t,returncode=p.returncode))
 with (O/(name+'.log')).open('x',encoding='utf-8') as h:h.write(p.stderr)
 if p.returncode:raise RuntimeError(p.stderr[-2000:])
 return p.stdout
args=['ffmpeg','-hide_banner','-n']
for s in rows:args+=['-i',str(O/(s['id']+'.mp4'))]
f=[]
for i,s in enumerate(rows):
 f += [f'[{i}:v]setpts=PTS-STARTPTS,setsar=1,fps=24,format=yuv420p[v{i}]',f'[{i}:a]atrim=duration={s["seconds"]},asetpts=PTS-STARTPTS,aresample=48000[a{i}]']
f+=[''.join(f'[v{i}][a{i}]' for i in range(7))+'concat=n=7:v=1:a=1[v][a]']
movie=O/'PrototypeB_complete_rough_cut_v6_review.mp4'
run('final_assembly',args+['-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','fast','-crf','18','-c:a','aac','-b:a','160k','-movflags','+faststart',str(movie)])
probe=json.loads(run('final_probe',['ffprobe','-v','error','-count_frames','-show_format','-show_streams','-of','json',str(movie)]))
assert int(probe['streams'][0]['nb_read_frames'])==2994
run('final_decode',['ffmpeg','-v','error','-i',str(movie),'-f','null','-'])
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
run('final_review',['ffmpeg','-hide_banner','-n','-i',str(movie),'-vf',"fps=1,scale=320:180,drawtext="+font+":text='%{n}s':fontsize=16:fontcolor=white:x=3:y=105,tile=5x6:nb_frames=30",'-fps_mode','vfr',str(O/'final_review_%02d.png')])
run('audio_check',['ffmpeg','-hide_banner','-i',str(movie),'-vn','-af','volumedetect,silencedetect=noise=-45dB:d=2','-f','null','-'])
def stamp(t):
 ms=round(t*1000);return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
captions=[]
for s in rows:
 sentences=re.split(r'(?<=[.!?])\s+',s['narration']);total=sum(len(x.split()) for x in sentences);t=s['start']+.45
 for sentence in sentences:
  d=s['voice_seconds']*len(sentence.split())/total;captions.append(f'{len(captions)+1}\n{stamp(t)} --> {stamp(t+d)}\n'+ '\n'.join(textwrap.wrap(sentence,65))+'\n');t+=d
with (O/'PrototypeB_English_draft.srt').open('x',encoding='utf-8') as h:h.write('\n'.join(captions))
M.update(final_probe=probe,final_metrics=logs,final_movie=str(movie),sha256=hashlib.sha256(movie.read_bytes()).hexdigest(),caption_timing='sentence-length estimate, not forced-aligned',review='Initial stream-copy assembly retained; final re-encoded with normalized streams to avoid filter reinitialization and AAC boundary timestamp warnings.')
with (O/'final_manifest.json').open('x') as h:json.dump(M,h,indent=2)
print(json.dumps(dict(seconds=probe['format']['duration'],metrics=logs)))
