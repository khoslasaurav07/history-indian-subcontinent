"""Non-destructive v7 review sheets, decoded samples, hashes and video metadata."""
from pathlib import Path
import json,hashlib,subprocess,time

ROOT=Path(__file__).resolve().parents[3]
P=ROOT/'production/generated/validation/prototypeB_v7_final_20261107'
V6=ROOT/'production/generated/validation/prototypeB_indus_visual_blockout_v6'
def exclusive_json(path,obj):
 with path.open('x',encoding='utf-8') as f:json.dump(obj,f,indent=2)
def pair(a,b,path,labels):
 if path.exists():return # resume: retain already-produced comparison
 subprocess.run(['ffmpeg','-n','-loglevel','error','-i',str(a),'-i',str(b),'-filter_complex','[0:v]scale=1920:1080[a];[1:v]scale=1920:1080[b];[a][b]hstack=inputs=2','-frames:v','1',str(path)],check=True)
for shot in ['S02','S04']:
 pair(V6/f'prototypeB_{shot}_visual_blockout_v6.png',P/f'prototypeB_{shot}_visual_blockout_v7.png',P/f'{shot}_v6_vs_v7.png',[f'{shot} v6',f'{shot} v7'])
for version,folder in [('v6',V6),('v7',P)]:
 dest=P/('decoded_'+version);dest.mkdir(exist_ok=True)
 video=folder/f'prototypeB_S04_reveal_{version}.mp4'
 selected=[0,28,30,38,46,54,62,70,72,74,96,118]
 expr='+'.join(f'eq(n,{n})' for n in selected)
 subprocess.run(['ffmpeg','-n','-loglevel','error','-i',str(video),'-vf',f"select='{expr}'",'-fps_mode','vfr',str(dest/'%02d.png')],check=True)
 info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(video)]))
 exclusive_json(P/f'{version}_video_metadata.json',info)
 subprocess.run(['ffmpeg','-n','-loglevel','error','-framerate','1','-i',str(dest/'%02d.png'),'-vf','scale=640:360,tile=3x4','-frames:v','1',str(P/f'S04_reveal_{version}_contact_sheet.png')],check=True)
 exclusive_json(P/f'{version}_contact_sheet_times.json',{'row_major_seconds':[n/24 for n in selected]})
pair(P/'decoded_v6/01.png',P/'prototypeB_S04_covered_v7.png',P/'S04_covered_v6_vs_v7.png',['v6 opening (720p decoded video)','v7 opening (1080p still)'])
# Native-resolution crops clarify defects without modifying any source render.
for source,name,crop in [('prototypeB_S02_visual_blockout_v7.png','S02_far_return_detail.png','410:290:680:390'),('prototypeB_S04_visual_blockout_v7.png','S04_sump_boundary_detail.png','180:150:730:650')]:
 subprocess.run(['ffmpeg','-n','-loglevel','error','-i',str(P/source),'-vf','crop='+crop,'-frames:v','1',str(P/name)],check=True)
files=[*P.rglob('*'),ROOT/'production/generated/blender/prototypeB_v7_final_20261107.blend',ROOT/'production/generated/blender/prototypeB_v7_final_20261107.validation.json',ROOT/'production/scripts/blender/build_prototypeB_indus_visual_blockout_v7.py',ROOT/'production/scripts/blender/run_prototypeB_visual_blockout_v7.ps1']
manifest={'run_id':P.name,'new_asset_acquisitions':[],'asset_cost_usd':0,'asset_provenance':'CP025-V5-ASSET-MANIFEST.json; approved A003/A004 generic CC0 materials inherited packed from v6; no new assets','files':[{'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files if p.is_file()]}
exclusive_json(ROOT/'episodes/prototypes/prototype-b-indus/CP025-V7-OUTPUT-ASSET-MANIFEST.json',manifest)
print('Review sheets, decoded frames and manifest complete; total bytes',sum(x['bytes'] for x in manifest['files']))
