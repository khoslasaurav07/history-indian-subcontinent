"""Bounded local audio periodicity screening, no rendering or uploads."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import subprocess

import numpy as np

ROOT = Path(__file__).resolve().parents[3]

def inside(path):
    p = Path(path).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError("Path outside repository")
    return p


def analyze(samples, rate, min_lag=1.0, max_lag=8.0, threshold=0.85):
    """FFT cross-products + exact overlap-centered Pearson correlations.
    Require >= two cycles and >= 2s overlapping evidence.
    """
    x = np.asarray(samples,dtype=np.float64)
    if x.ndim != 1 or not len(x) or not np.isfinite(x).all() or rate <= 0:
        raise ValueError("Invalid mono PCM")
    if not 0 < min_lag <= max_lag or not 0 < threshold <= 1:
        raise ValueError("Invalid search parameters")
    n = len(x)
    low = max(1,math.ceil(min_lag*rate))
    high = min(math.floor(max_lag*rate),n//2,n-math.ceil(2*rate))
    rms = float(np.sqrt(np.mean(x*x)))
    base = {"sample_rate":rate,"samples":n,"duration_s":n/rate,
            "rms_dbfs":20*math.log10(rms) if rms else None,
            "threshold":threshold,"requested_lag_s":[min_lag,max_lag]}
    if high < low or np.std(x) < 1e-6:
        return {**base,"status":"INCONCLUSIVE","reason":"too short or near constant","peaks":[]}
    x = x-x.mean()
    size = 1 << (2*n-1).bit_length()
    spectrum = np.fft.rfft(x,size)
    cross = np.fft.irfft(spectrum*spectrum.conj(),size)[:n]
    sums = np.r_[0.0,np.cumsum(x)]
    squares = np.r_[0.0,np.cumsum(x*x)]
    lags = np.arange(low,high+1)
    overlap = n-lags
    sa, sb = sums[overlap],sums[n]-sums[lags]
    va = squares[overlap]-sa*sa/overlap
    vb = squares[n]-squares[lags]-sb*sb/overlap
    denom = np.sqrt(np.maximum(va,0)*np.maximum(vb,0))
    valid = denom > 1e-12
    if not valid.any():
        return {**base,"status":"INCONCLUSIVE","reason":"no energetic overlap","peaks":[]}
    corr = np.full(len(lags),-np.inf)
    corr[valid] = np.clip((cross[lags[valid]]-sa[valid]*sb[valid]/overlap[valid])/denom[valid],-1,1)
    best = int(np.argmax(corr))
    # Separate nearby peaks so a broad maximum does not flood the report.
    candidates = np.flatnonzero(corr >= threshold)
    ordered = sorted(candidates,key=lambda i:float(corr[i]),reverse=True)
    peaks = []
    for i in ordered:
        lag = int(lags[i])
        if any(abs(lag-p["lag_samples"]) < rate*0.10 for p in peaks):
            continue
        peaks.append({"lag_s":lag/rate,"lag_samples":lag,"correlation":float(corr[i]),
                      "overlap_s":(n-lag)/rate})
        if len(peaks) == 5:
            break
    return {**base,"status":"PERIODICITY_CANDIDATE" if peaks else "NO_CANDIDATE",
            "effective_lag_s":[low/rate,high/rate],
            "best":{"lag_s":int(lags[best])/rate,"correlation":float(corr[best])},
            "peaks":peaks,"limitations":["Mono waveform periodicity is not proof of audible annoyance.",
                "Music and deliberate loops may be valid; waveform phase changes or short clips can hide repetitions.",
                "Analyze ambience-only windows; loud narration may mask a loop."]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--media",required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--start",type=float,required=True)
    p.add_argument("--end",type=float,required=True)
    p.add_argument("--threshold",type=float,default=0.85)
    p.add_argument("--rate",type=int,choices=[8000,12000,16000],default=8000)
    p.add_argument("--ffmpeg",default="ffmpeg")
    a = p.parse_args()
    if not math.isfinite(a.start) or not math.isfinite(a.end) or not 0 <= a.start < a.end <= a.start+120:
        p.error("Select a finite window up to 120 seconds")
    media,output = inside(a.media),inside(a.output)
    if not media.is_file() or output.exists():
        p.error("Existing local media and unused output path required")
    command = [a.ffmpeg,"-nostdin","-v","error","-i",str(media),"-ss",str(a.start),
               "-t",str(a.end-a.start),"-map","0:a:0","-vn","-ac","1","-ar",str(a.rate),
               "-f","f32le","pipe:1"]
    result = subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=180)
    pcm = np.frombuffer(result.stdout,dtype="<f4")
    report = analyze(pcm,a.rate,threshold=a.threshold)
    with media.open("rb") as f:
        report["source_sha256"] = hashlib.file_digest(f,"sha256").hexdigest()
    report.update({"source":str(media),"requested_window_s":[a.start,a.end],
                   "decoded_duration_s":len(pcm)/a.rate})
    if len(pcm)/a.rate < (a.end-a.start)-0.10:
        report["status"] = "INCONCLUSIVE"
        report["reason"] = "Decoded window shorter than requested"
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("x",encoding="utf-8") as f:
        json.dump(report,f,indent=2,allow_nan=False)
    print(json.dumps({"report":str(output),"status":report["status"],"best":report.get("best")}))

if __name__ == "__main__":
    main()
