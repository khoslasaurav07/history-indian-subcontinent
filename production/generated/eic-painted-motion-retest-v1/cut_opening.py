"""A 34-second illustrated cut following the shipment to Fort William."""
import json
import math
import runpy
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image


HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "eic-bale-intro-30-v1"
OLD = runpy.run_path(str(PREV / "assemble.py"))
RIVER = OLD["board"]["V2"]
SIZE = (1280,720)


def smooth(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)


def tension(count):
    # Work on one continuous painting. Pin the knot and support hand, rotate
    # the gripping forearm around the elbow and pull the loop through its slack.
    with Image.open(RIVER/"landing.png") as original:
        art=OLD["board"]["patch"](original.convert("RGBA"),[(324,795),(444,778),(483,876),(347,900),(334,876)],
                                  [((336+i*28,798-i*4),(341+i*28,813-i*4)) for i in range(4)]).convert("RGB")
    crop=(0,372,992,930)
    cols=[*range(crop[0],crop[2],16),crop[2]]
    rows=[*range(crop[1],crop[3],15),crop[3]]
    for frame in range(count):
        t=frame/(count-1)
        pull=smooth((t-.17)/.46)-.14*smooth((t-.68)/.26)
        def before(x,y):
            forearm=math.exp(-((x-268)/115)**4-((y-490)/87)**4)
            cord=math.exp(-((x-(307+(y-535)*.26))/41)**2)*math.exp(-((y-598)/91)**4)
            brace=math.exp(-((x-429)/70)**2-((y-673)/62)**2)
            left=max(forearm,.88*cord)
            return x+pull*(15*left+2*brace), y+pull*(32*left-3*brace)
        shapes=[((l-crop[0],u-crop[1],r-crop[0],b-crop[1]),
                 (*before(l,u),*before(l,b),*before(r,b),*before(r,u)))
                for l,r in zip(cols,cols[1:]) for u,b in zip(rows,rows[1:])]
        close=art.transform((992,558),Image.Transform.MESH,shapes,Image.Resampling.BICUBIC)
        yield close.resize(SIZE,Image.Resampling.LANCZOS)


def voice():
    audio=runpy.run_path(str(PREV/"audio/build_audio_v2.py"))
    guide=audio["GUIDE"]
    rate,mix=guide["read_wav"](PREV/"audio/bale-intro-34-mix-v2.wav")
    _,dry=guide["read_wav"](PREV/"audio/bale-intro-34-dry-v2.wav")
    interval=slice(round(10.36*rate),round(16.23*rate))
    revised=mix.copy()
    revised[interval]-=dry[interval]
    cues=[]
    for start,line,limit in [(10.43,"The porter pulls the rope tight.",13.10),
                              (13.30,"The bale is bound for the fort.",16.15)]:
        take=guide["trim_take"](guide["render_takes"]([line]))
        samples=audio["resample_for_edit"](take,1.)
        assert len(samples)/rate <= limit-start, (line,len(samples)/rate)
        level=lambda x: np.sqrt(np.mean(x*x))
        samples*=level(dry[round(10.516*rate):round(15.296*rate)])/level(samples)
        pos=round(start*rate)
        revised[pos:pos+len(samples)]+=samples
        cues.append({"text":line,"start":start,"end":(pos+len(samples))/rate})
    assert np.max(abs(revised))<1
    with (HERE/"guide-mix-v1.wav").open("xb") as file, wave.open(file,"wb") as output:
        output.setparams((1,2,rate,0,"NONE","not compressed"))
        output.writeframes(np.rint(revised*32768).astype("<i2").tobytes())
    with (HERE/"voice-changes-v1.json").open("x",encoding="utf-8") as f:
        json.dump(cues,f,indent=2)


def frames():
    spec=json.loads((PREV/"timeline-v2.json").read_text())
    pos=0
    for shot in spec["shots"]:
        count=shot["end_frame"]-pos
        pos=shot["end_frame"]
        kind=shot["kind"]
        if kind=="lift":
            yield from tension(count)
        elif kind in {"gate","receipt"}:
            path="gate/fort-william-river-plan-v1.mp4" if kind=="gate" else "counting-room-painted-v2.mp4"
            yield from OLD["clip_frames"](HERE/path,count,count)
        elif kind=="ledger":
            yield from OLD["ledger_frames"](count)
        elif kind=="portrait":
            yield from OLD["emperor_frames"](count)
        else:
            yield from OLD["clip_frames"](PREV/shot["file"],count,shot["source_frames"],shot.get("first",0),shot.get("last"))


if __name__=="__main__":
    if sys.argv[1:]==["voice"]:
        voice()
    else:
        movie=OLD["ROOT"]/"episodes/east-india-company/OPENING-RIVER-PAINTED-v1.mp4"
        OLD["write_video"](movie,frames(),HERE/"guide-mix-v1.wav")
