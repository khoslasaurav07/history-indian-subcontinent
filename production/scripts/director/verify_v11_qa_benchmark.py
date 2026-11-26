"""Check known-bad V11 detector replay; never grades cinematic acceptance."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = ROOT / "director/benchmarks/V11-QA-REGRESSION.json"

def inside(path):
    p=Path(path).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError("Path outside repository")
    return p

def evaluate(scene,audio,contract):
    expected = contract["benchmark"]
    material = {r["object"] for r in contract["material_rules"]}
    targets = {r["object"] for r in contract["visibility_rules"]}
    results = {}
    results["source_video_sha"] = audio.get("source_sha256")==expected["video_sha256"]
    results["source_blend_path"] = str(scene.get("source","")).replace("\\","/").endswith("/"+expected["source_blend"])
    results["source_blend_sha"] = scene.get("source_sha256") == "6e421445303173317405a7b53fecb4296732329ba10fad8bea0005d53393e9b7"
    results["visibility_decision_version"] = (scene.get("visibility_decision_version") == "remaining-unblocked-v2"
        and scene.get("ray_traversal_version") == "opaque-bvh-fallback-v1")
    results["scene_contract_sha"] = scene.get("contract_sha256")==hashlib.sha256(CONTRACT.read_bytes()).hexdigest()
    by_target = {r["object"]:r for r in scene.get("visibility",[])}
    rules = {r["object"]:r for r in contract["visibility_rules"]}
    results["visibility_targets_covered"] = scene.get("visibility_coverage_complete") is True and targets <= set(by_target) and all(
        by_target[n].get("coverage",{}).get("complete") is True
        and by_target[n].get("measurable_frames",0) == rules[n]["end"]-rules[n]["start"]+1
        and [s["frame"] for s in by_target[n].get("samples",[])] == list(range(rules[n]["start"],rules[n]["end"]+1))
        and all(s.get("eligible",0)>=rules[n].get("min_hits",2) and s.get("unresolved")==0
                for s in by_target[n]["samples"]) for n in targets)
    hits = [{"object":n,**c} for n,r in by_target.items() if n in targets
            for c in r.get("candidates",[]) if 69<=c["frame"]<=96]
    results["QA-07"] = bool(hits)
    results["QA-07_bottom_near_81"] = any(
        h["object"]=="sump_side_-1.05_7_0" and abs(h["frame"]-81)<=3 for h in hits)
    material_hits = {(r["object"],r["frame"]) for r in scene.get("material_findings",[])
                     if r["kind"]=="forbidden_images" and "detail_covered_ai_plate.png" in r["values"]}
    results["QA-08"] = all((n,f) in material_hits for n in material for f in range(152,205))
    results["QA-09_window"] = audio.get("requested_window_s")==[6.5,19.0] and audio.get("decoded_duration_s",0)>=12.4
    results["QA-09"] = audio.get("status")=="PERIODICITY_CANDIDATE" and any(
        abs(p["lag_s"]-4.2)<=0.05 and p["correlation"]>=0.85 for p in audio.get("peaks",[]))
    return {"status":"KNOWN_BAD_DETECTED" if all(results.values()) else "DETECTOR_MISS_OR_COVERAGE_GAP",
            "checks":results,"visibility_hits":hits,"material_hit_count":len(material_hits),
            "audio_peaks":audio.get("peaks",[]),"limitations":"Report consistency check; not independent proof of source or detector correctness. No cinematic approval."}

def main():
    p=argparse.ArgumentParser()
    for name in ("scene","audio","output"):
        p.add_argument("--"+name,required=True)
    a=p.parse_args()
    output=inside(a.output)
    if output.exists():
        raise FileExistsError(output)
    scene=json.loads(inside(a.scene).read_text(encoding="utf-8"))
    audio=json.loads(inside(a.audio).read_text(encoding="utf-8"))
    contract=json.loads(CONTRACT.read_text(encoding="utf-8"))
    result=evaluate(scene,audio,contract)
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("x",encoding="utf-8") as f:
        json.dump(result,f,indent=2)
    print(json.dumps({"status":result["status"],"checks":result["checks"],"report":str(output)}))
    if result["status"]!="KNOWN_BAD_DETECTED":
        raise SystemExit(2)

if __name__=="__main__":
    main()
