"""Preserving review/assembly helper for the bounded Flow motion test."""
import json, subprocess, time, hashlib, sys
from pathlib import Path
ROOT=Path('D:/history-indian-subcontinent').resolve()
OUT=ROOT/'production/generated/validation/prototypeB_flow_v7_20261107'
def run(args):
    start=time.perf_counter()
    p=subprocess.run(args,capture_output=True,text=True)
    if p.returncode: raise RuntimeError(p.stderr[-3000:])
    return p.stdout, time.perf_counter()-start
if __name__=='__main__':
    name=sys.argv[1]
    src=(OUT/name).resolve()
    if not src.is_relative_to(OUT.resolve()): raise ValueError('Outside project output')
    prefix=src.stem
    report=OUT/(prefix+'_probe.json')
    if report.exists(): raise FileExistsError(report)
    probe,probe_s=run(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(src)])
    _,decode_s=run(['ffmpeg','-v','error','-i',str(src),'-f','null','-'])
    _,sheets_s=run(['ffmpeg','-v','error','-n','-i',str(src),'-vf','scale=320:180,tile=6x6:nb_frames=36','-fps_mode','vfr',str(OUT/(prefix+'_frames_%02d.png'))])
    result={'path':str(src),'bytes':src.stat().st_size,'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'probe':json.loads(probe),'seconds':{'probe':probe_s,'decode':decode_s,'sheets':sheets_s}}
    with report.open('x',encoding='utf-8') as f: json.dump(result,f,indent=2)
    print(json.dumps({'report':str(report),'seconds':result['seconds']}))
