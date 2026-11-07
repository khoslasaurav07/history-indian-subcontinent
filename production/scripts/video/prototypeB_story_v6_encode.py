import subprocess,json,time,math,hashlib,wave,textwrap
from pathlib import Path
R=Path('D:/history-indian-subcontinent');O=R/'production/generated/validation/prototypeB_story_v6_20261107';V=R/'production/generated/validation/prototypeB_lived_in_v5_20261107'
shots=json.loads((O/'story.json').read_text());metrics=[]
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
def run(name,args):
 t=time.perf_counter();p=subprocess.run(args,capture_output=True,text=True)
 metrics.append(dict(step=name,seconds=time.perf_counter()-t,returncode=p.returncode))
 with (O/(name+'.log')).open('x',encoding='utf-8') as h:h.write(p.stderr)
 if p.returncode:raise RuntimeError(p.stderr[-3000:])
 return p.stdout
def txt(text,x,y,size=30,color='0xf2e5cf',enable=None):
 # Content files avoid shell and drawtext escaping of prose.
 p=O/f'text_{hashlib.sha256(text.encode()).hexdigest()[:12]}.txt'
 if not p.exists():p.write_text(text,encoding='utf-8')
 rel=p.relative_to(R).as_posix()
 f=f"drawtext={font}:textfile='{rel}':x={x}:y={y}:fontsize={size}:fontcolor={color}:shadowcolor=black@0.6:shadowx=1:shadowy=2"
 return f+(f":enable='{enable}'" if enable else '')
def box(x,y,w,h,c,enable=None):
 return f'drawbox=x={x}:y={y}:w={w}:h={h}:color={c}:t=fill'+(f":enable='{enable}'" if enable else '')
def plate_input(p):return ['-loop','1','-framerate','24','-i',str(p)]
def frame_input(p):return ['-framerate','24','-start_number','1','-i',str(p/'%04d.png')]
def diagram(sid,d):
 # Original explanatory graphics, not photographs or archaeological plans.
 f=[box(0,0,1280,720,'0x182329'),box(64,194,1152,2,'0xb99162')]
 if sid=='S03':
  f += [txt('A RECURRING BRICK MODULE',64,128,30),box(174,290,400,200,'0xb1774d'),box(690,390,400,100,'0x875737'),txt('TOP VIEW',174,250,20),txt('SIDE VIEW',690,350,20),txt('4',354,510,36),txt('2',120,365,36),txt('4',870,510,36),txt('1',1120,418,36),txt('Thickness : width : length   ~   1 : 2 : 4',210,570,30),txt('Representative proportions; actual sizes varied.',64,625,22)]
 elif sid=='S05':
  f += [txt('SMALL OBJECTS / SHARED PRACTICES',64,128,30)]
  for i,(x,w,h) in enumerate([(180,105,80),(330,140,104),(520,180,135)]):
   f += [box(x,440-h,w,h,'0x8b9691'),box(x,440-h,w,12,'0xbdc5b9')]
  f += [txt('STONE WEIGHTS',180,475,27),txt('Shared measurement',180,518,22),txt('CRAFT',830,280,40),txt('Bead making',830,350,27),txt('Production',830,400,27),txt('Exchange',830,450,27),txt('Schematic forms - no exact mass or excavated set implied',64,625,21)]
 return ','.join(f)
timeline=[];cursor=0
for shot in shots:
 sid=shot['id'];w=wave.open(str(O/f'{sid}_voice.wav'));voice_sec=w.getnframes()/w.getframerate();w.close();d=math.ceil(max(shot['minimum_seconds'],voice_sec+1.4)*24)/24;shot['seconds']=d
 args=['ffmpeg','-hide_banner','-n'];fc=[]
 if sid in ['S01','S06','S07']:
  args+=plate_input(O/'seal_1973_160.jpg')
  fc += [f"[0:v]scale=780:720:force_original_aspect_ratio=decrease,pad=780:720:(ow-iw)/2:(oh-ih)/2:color=0x182329,setsar=1,zoompan=z='1+0.025*on/{int(d*24)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=780x720:fps=24,pad=1280:720:0:0:color=0x182329[base]"]
  overlays=[txt('THE INDUS WORLD',820,180,23,'0xcaa373')]
  if sid=='S01':overlays += [txt('A city we can see.',820,245,29),txt('Words we cannot read.',820,290,29),txt('Begin with an object.',820,395,23),txt('Authentic museum photograph',820,435,18),txt('Cleveland Museum of Art',820,520,18),txt('1973.160 / CC0',820,548,18)]
  elif sid=='S06':overlays += [txt('THE INSCRIPTION',820,245,31),txt('Steatite seal',820,325,24),txt('About 2000 BCE',820,365,24),txt('Script remains undeciphered',820,440,24),txt('Cleveland Museum of Art',820,520,18),txt('1973.160 / CC0',820,548,18)]
  else:overlays += [txt('EVIDENCE',820,250,31),txt('Objects and structures',820,290,21),txt('RECONSTRUCTION',820,355,31),txt('A bounded interpretation',820,395,21),txt('UNKNOWN',820,460,31),txt('The words and their meanings',820,500,21)]
  disclosure='Museum photograph / interpretation in narration'
 elif sid=='S02':
  args+=frame_input(V/'street/frames')
  fc += [f"[0:v]setpts=2.5*PTS,fps=24,tpad=stop_mode=clone:stop_duration={d},trim=duration={d},setsar=1[base]"]
  overlays=[txt('MOHENJO-DARO',64,130,38),txt('A representative street, not an exact excavated view',64,183,21)]
  disclosure='Illustrative reconstruction / AI appearance + Blender / figure is a proxy'
 elif sid=='S04':
  args+=frame_input(V/'detail/frames')
  # Stretch controlled 3D animation to explanatory pace; no optical-flow invention.
  fc += [f"[0:v]setpts=3*PTS,fps=24,tpad=start_mode=clone:start_duration=3:stop_mode=clone:stop_duration={d},trim=duration={d},setsar=1[base]"]
  overlays=[txt('WELL + PLATFORM',64,140,29,enable='lt(t,8)'),txt('SMALL DRAIN TO STREET CHANNEL',64,140,29,enable='between(t,8,17)'),txt('COVERS LIFT FOR EXPLANATION',64,140,29,enable='between(t,17,23)'),txt('SETTLING FEATURE',64,140,29,enable='gte(t,23)')]
  disclosure='Representative arrangement / explanatory cutaway / no hydraulic simulation'
 else:
  args+=['-f','lavfi','-i',f'color=c=0x182329:s=1280x720:r=24:d={d}']
  fc += [f'[0:v]{diagram(sid,d)}[base]'];overlays=[];disclosure='Original explanatory graphic / representative forms'
 args+=['-i',str(O/f'{sid}_voice.wav'),'-f','lavfi','-i',f'anoisesrc=color=pink:amplitude=0.009:sample_rate=48000:duration={d}','-f','lavfi','-i',f'sine=frequency=146.83:sample_rate=48000:duration={d}']
 overlays=[box(0,0,1280,100,'black@0.55'),txt(f'{sid}  /  '+shot['title'],64,38,27),txt('ROUGH CUT / TEMP VOICE',950,42,16)]+overlays+[box(0,678,1280,42,'black@0.7'),txt(disclosure,32,689,16)]
 fc += ['[base]'+','.join(overlays)+f",fade=t=in:st=0:d=0.25,fade=t=out:st={d-.3}:d=0.3,format=yuv420p[v]"]
 fc += [f'[1:a]adelay=450|450,apad,atrim=duration={d},aresample=48000,volume=1.0[voice]',f'[2:a]lowpass=f=700,afade=t=in:d=1,afade=t=out:st={d-1}:d=1[wind]',f'[3:a]volume=0.028,afade=t=in:d=2,afade=t=out:st={d-2}:d=2[tone]','[voice][wind][tone]amix=inputs=3:duration=longest:normalize=0,alimiter=limit=0.9[a]']
 run(sid,args+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',str(d),'-c:v','libx264','-preset','fast','-crf','19','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-movflags','+faststart',str(O/f'{sid}.mp4')])
 timeline.append(dict(**shot,start=cursor,end=cursor+d,voice_seconds=voice_sec));cursor+=d
with (O/'concat.txt').open('x') as h:h.write('\n'.join(f"file '{s['id']}.mp4'" for s in shots))
run('assembly',['ffmpeg','-hide_banner','-n','-f','concat','-safe','0','-i',str(O/'concat.txt'),'-c','copy','-movflags','+faststart',str(O/'PrototypeB_complete_rough_cut_v6.mp4')])
probe=json.loads(run('probe',['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(O/'PrototypeB_complete_rough_cut_v6.mp4')]))
run('decode',['ffmpeg','-v','error','-i',str(O/'PrototypeB_complete_rough_cut_v6.mp4'),'-f','null','-'])
run('review',['ffmpeg','-hide_banner','-n','-i',str(O/'PrototypeB_complete_rough_cut_v6.mp4'),'-vf',"fps=1,scale=320:180,drawtext="+font+":text='%{n}s':fontsize=16:fontcolor=white:x=3:y=105,tile=5x6:nb_frames=30",'-fps_mode','vfr',str(O/'review_%02d.png')])
with (O/'manifest.json').open('x') as h:json.dump(dict(timeline=timeline,metrics=metrics,probe=probe,total_seconds=cursor),h,indent=2)
print(json.dumps(dict(seconds=cursor,metrics=metrics)))
