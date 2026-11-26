"""Prototype B: 22-second director edit, preserved sources, exclusive writes."""
from pathlib import Path
import subprocess,json,time,hashlib
R=Path("D:/history-indian-subcontinent").resolve()
O=R/"production/generated/validation/prototypeB_director_v9_20261125"
V=R/"production/generated/validation/prototypeB_flow_v7_20261107"
A=R/"production/generated/validation/prototypeB_flow_edit_v8_20261125/Flow_narrated_test_original.mp4"
F=R/"production/generated/validation/prototypeB_lived_in_v5_20261107/detail/frames/%04d.png"
sources=[V/"S02_flow_omni12_take01_original.mp4",V/"S04_flow_omni12_take01_original.mp4",A]
for p in sources+[O,F.parent]:
    assert p.resolve().is_relative_to(R)
hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
metrics=[]
def run(name,args):
    t=time.perf_counter()
    q=subprocess.run(args,capture_output=True,text=True)
    metrics.append(dict(step=name,seconds=round(time.perf_counter()-t,3),returncode=q.returncode))
    with (O/(name+".log")).open("x",encoding="utf-8") as f:f.write(q.stderr)
    if q.returncode:raise RuntimeError(q.stderr[-3000:])
    return q.stdout
font="fontfile='C\\:/Windows/Fonts/arial.ttf'"
def text(s,y,size,start,end):
    return f"drawtext={font}:text='{s}':fontsize={size}:fontcolor=white:shadowcolor=black@0.85:shadowx=1:shadowy=2:x=48:y={y}:enable='between(t,{start},{end})'"
norm="fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p"
fc=f"[0:v]trim=duration=6,{norm}[street];[1:v]trim=duration=6,{norm}[well];"
# A genuine tighter insert from a different retained take, not a time-extension hold.
fc+=f"[2:v]trim=start=1.5:duration=3,setpts=PTS-STARTPTS,crop=960:540:120:120,scale=1280:720,{norm}[insert];"
# Deliberate analytical cut: do not pretend the AI and Blender cameras match.
fc+=f"[3:v]{norm}[reveal];[street][well][insert][reveal]concat=n=4:v=1:a=0"
fc+=",eq=saturation=0.94:contrast=1.025:brightness=-0.006"
fc+=",drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill"
fc+=","+text("ILLUSTRATIVE RECONSTRUCTION",652,16,0,14.99)
fc+=","+text("Wells supplied water.",598,28,6.4,10.8)
fc+=","+text("Bathing platforms could drain towards street channels.",598,26,11,14.9)
fc+=","+text("BENEATH THE SURFACE",78,25,15,18)
fc+=","+text("Many street channels were normally covered.",584,27,15.3,18.2)
fc+=","+text("Covers lifted here only to explain the arrangement.",584,25,18.3,21.8)
fc+=","+text("REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM",652,16,15,22)
fc+=",fade=t=out:st=21.7:d=0.3[v];"
fc+="[2:a]atrim=duration=6,asetpts=PTS-STARTPTS,highpass=f=70,loudnorm=I=-18:TP=-2:LRA=7,afade=t=in:d=0.04,afade=t=out:st=5.8:d=0.2,apad=whole_dur=22[voice];"
# Original synthetic editorial air bed; no claimed authentic field sound or flowing water.
fc+="anoisesrc=color=pink:amplitude=0.012:duration=22:sample_rate=48000:seed=251125,highpass=f=100,lowpass=f=1400,afade=t=in:d=1,afade=t=out:st=20.5:d=1.5[air];"
fc+="[voice][air]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.794:level=false[a]"
movie=O/"PrototypeB_director_sequence_v9_review.mp4"
run("encode",["ffmpeg","-hide_banner","-n","-i",str(sources[0]),"-i",str(sources[1]),"-i",str(A),"-framerate","24","-start_number","1","-i",str(F),"-filter_complex",fc,"-map","[v]","-map","[a]","-t","22","-c:v","libx264","-crf","17","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",str(movie)])
probe=json.loads(run("probe",["ffprobe","-v","error","-count_frames","-show_streams","-show_format","-of","json",str(movie)]))
run("decode",["ffmpeg","-v","error","-i",str(movie),"-f","null","-"])
run("audio_metrics",["ffmpeg","-hide_banner","-i",str(movie),"-vn","-af","ebur128=peak=true","-f","null","-"])
run("all_frames",["ffmpeg","-v","error","-n","-i",str(movie),"-vf","scale=160:90,tile=12x12:nb_frames=144","-fps_mode","vfr",str(O/"all_frames_%02d.png")])
run("keyframes",["ffmpeg","-v","error","-n","-i",str(movie),"-vf","fps=1,scale=640:360,tile=4x6:nb_frames=24","-frames:v","1",str(O/"keyframes.png")])
assert hashes=={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
record=dict(status="REVIEW CANDIDATE; not cinematic or publication acceptance",duration=22,source_hashes=hashes,originals_unchanged=True,metrics=metrics,probe=probe,output_sha256=hashlib.sha256(movie.read_bytes()).hexdigest(),new_generations=0,new_provider_credits=0,new_purchases=0,unknown_costs=["agent billing","electricity","creator active time"],speech_rating={"rating":5,"scale":5,"scope":"naturalness and clarity","source":"creator response in current chat","exact_words":"not explicitly confirmed; offline ASR inconclusive"},edit=[{"start":0,"end":6,"shot":"street; Flow voice hook"},{"start":6,"end":12,"shot":"well native motion"},{"start":12,"end":15,"shot":"tight platform/channel insert; retained audio-test picture"},{"start":15,"end":22,"shot":"preserved controlled Blender reveal; analytical cut"}])
with (O/"manifest.json").open("x",encoding="utf-8") as f:json.dump(record,f,indent=2)
print(json.dumps(dict(output=str(movie),metrics=metrics,frames=probe["streams"][0].get("nb_read_frames"))))
