#!/usr/bin/env python3
"""Prototype B S02: lightweight two-foreground-plane 2.5D parallax prototype.

Source is an AI-generated *illustrative* keyframe, not archaeological evidence.
This sample is for creative/motion QA only, not cleared for publication.
Requirements: OpenCV, NumPy, Pillow, ffmpeg executable.
Usage: python render_s02_parallax.py --source /path/to/source.png --out /path/to/output
Outputs use new paths; will refuse overwrite of existing videos.
"""
import argparse, hashlib, json, math, shutil, subprocess, time
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 24
SECONDS = 5
W,H = 1280,720

# Normalized foreground polygons, traced for golden_lane_through_the_ancient_city.png
# They are only depth-animation mattes; they are NOT claims about historical geometry.
MASKS = {
  'left_near': [(0,0),(.178,0),(.17,.13),(.166,.27),(.17,.41),(.164,.61),(.162,.76),(.153,1),(0,1)],
  'right_near':[(.905,0),(1,0),(1,1),(.848,1),(.848,.72),(.857,.50),(.874,.30),(.886,.14)],
}

def alpha_poly(points, width=W, height=H):
    mask = np.zeros((height,width), dtype=np.uint8)
    polygon = np.array([[(int(x*(width-1)),int(y*(height-1))) for x,y in points]],dtype=np.int32)
    cv2.fillPoly(mask,polygon,255)
    return mask

def lerp(a,b,t): return a+(b-a)*t

def ease(t): return t*t*(3-2*t)

def trans(im,dx=0.,dy=0.,scale=1.,border=cv2.BORDER_REFLECT_101):
    m = cv2.getRotationMatrix2D((W/2,H/2),0,scale)
    m[0,2] += dx; m[1,2] += dy
    return cv2.warpAffine(im,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=border)

def encode(frames, dest):
    proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-n','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',str(dest)],stdin=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        for img in frames:
            proc.stdin.write(np.ascontiguousarray(img).tobytes())
        proc.stdin.close(); e=proc.stderr.read(); ret=proc.wait()
        if ret: raise RuntimeError(e.decode('utf8','replace'))
    finally:
        if proc.poll() is None: proc.kill()

def sheet(images, path):
    # Native frames arranged with simple unambiguous labels.
    labels=['Frame 1 · start','Frame 60 · middle','Frame 120 · finish']
    out=Image.new('RGB',(W*3,H+58),'#11151b')
    draw=ImageDraw.Draw(out)
    for i,img in enumerate(images):
        out.paste(Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB)),(i*W,58))
        draw.text((i*W+18,16), labels[i],fill='#ffffff')
    out.save(path)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True)
    p.add_argument('--out',required=True)
    args=p.parse_args()
    src=Path(args.source); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    if not src.exists(): raise FileNotFoundError(src)
    outputs = {'pilot':'S02_VT_A_2p5D_parallax_5s_720p.mp4', 'baseline':'S02_VT_A_simple_push_5s_720p.mp4', 'contact':'S02_2p5D_contact_sheet.png', 'baseline_contact':'S02_simple_push_contact_sheet.png', 'mask':'S02_parallax_mattes.png', 'frame':'S02_VT_A_approved_target_still_720p.png', 'meta':'S02_v25_pilot_manifest.json'}
    if any((out/f).exists() for f in outputs.values()):raise FileExistsError('One or more output paths exist; use a fresh --out directory; no overwrites')
    t0=time.perf_counter()
    source=cv2.imread(str(src),cv2.IMREAD_COLOR)
    if source is None: raise ValueError('Cannot read source image')
    source=cv2.resize(source,(W,H),interpolation=cv2.INTER_AREA)
    masks={k:alpha_poly(pts) for k,pts in MASKS.items()}
    # Inpaint a narrow strip under occluding edges to reduce the edge-ghosting
    # when a foreground plate moves by 10–22 px. This is deliberately modest;
    # it cannot create the missing geometry needed for a large camera orbit.
    bg=source.copy()
    for name,mask in masks.items():
        eroded=cv2.erode(mask,np.ones((49,49),np.uint8))
        band=cv2.subtract(mask,eroded)
        bg=cv2.inpaint(bg,band,7,cv2.INPAINT_TELEA)
    rgba={}
    for name,mask in masks.items():
        a=cv2.GaussianBlur(mask.astype(np.float32)/255.0,(0,0),1.3)
        rgba[name]=(source.astype(np.float32),a)
    # A matte diagnostic: green=left near, blue=right near.
    overlay=source.copy()
    overlay[masks['left_near']>0]=(overlay[masks['left_near']>0]*.55 + np.array([55,160,70])*.45).astype('uint8')
    overlay[masks['right_near']>0]=(overlay[masks['right_near']>0]*.55 + np.array([180,90,40])*.45).astype('uint8')
    cv2.imwrite(str(out/outputs['mask']),overlay)
    cv2.imwrite(str(out/outputs['frame']),source)
    sampled_p=[];sampled_b=[]
    elapsed_encode={}
    def make_frame(i,parallax=True):
        t=ease(i/(FPS*SECONDS-1))
        zoom=lerp(1.035,1.062,t)
        shift=(lerp(2,-5,t),lerp(1,-3,t))
        if not parallax: return trans(source,dx=shift[0],dy=shift[1],scale=zoom)
        output=trans(bg,dx=shift[0],dy=shift[1],scale=zoom).astype(np.float32)
        for name,extra in [('right_near',10.0),('left_near',-19.0)]:
            layer,alpha=rgba[name]
            dx=shift[0]+extra*t
            l=trans(layer,dx=dx,dy=shift[1],scale=zoom)
            a=trans(alpha,dx=dx,dy=shift[1],scale=zoom,border=cv2.BORDER_CONSTANT)
            output=output*(1-a[:,:,None])+l*a[:,:,None]
        return np.clip(output,0,255).astype(np.uint8)
    for key, flag, sampled in [('pilot',True,sampled_p),('baseline',False,sampled_b)]:
        start=time.perf_counter()
        def make_frames():
            for i in range(FPS*SECONDS):
                f=make_frame(i,flag)
                if i in (0,59,119):sampled.append(f.copy())
                yield f
        encode(make_frames(),out/outputs[key]); elapsed_encode[key]=time.perf_counter()-start
    sheet(sampled_p,out/outputs['contact']);sheet(sampled_b,out/outputs['baseline_contact'])
    meta={
       'kind':'preproduction 2.5D motion test, not archaeological evidence or publication master',
       'project':'History of Indian Subcontinent Prototype B',
       'strategy':'v2.5 mixed-media', 'shot':'S02', 'visual_target':'S02-VT-A',
       'source_filename':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
       'source_origin':'ChatGPT AI-generated illustrative keyframe golden_lane_through_the_ancient_city, produced in the project chat on 2026-11-07',
       'input_rights':'AI-generated output; further provenance/provider/use-rights review before publication',
       'historical_status':'unverified artistic interpretation; no claim about exact excavated street or period-specific props',
       'missing_source_checks':['building openings/roof forms','pottery vessels','trees/vegetation','background human clothing','possible exact street layout'],
       'method':'two near-foreground polygonal matte cards + narrow-edge inpainting + zoom/truck; compared with simple 2D push',
       'fps':FPS,'frames':FPS*SECONDS,'duration_seconds':SECONDS,'frame_size':[W,H],
       'tools':{'opencv':cv2.__version__,'ffmpeg':'libx264'},
       'elapsed_encode_seconds':{k:round(v,2) for k,v in elapsed_encode.items()},
       'all_elapsed_seconds':round(time.perf_counter()-t0,2),'external_generation_cost_usd':0,
       'validation':['technical encode and frame count only; actual pixel quality must be inspected','no true synthetic video generation performed','not Blender render','S04 v7 on workstation not accessible in this session'],
       'outputs':outputs,
    }
    (out/outputs['meta']).write_text(json.dumps(meta,indent=2),encoding='utf8')
    print(json.dumps({'out':str(out),'times':meta['elapsed_encode_seconds'],'all':meta['all_elapsed_seconds']},indent=2))
if __name__=='__main__':main()
