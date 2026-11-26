"""Synthetic RGB controls only; no render or production evidence."""
import numpy as np
from qa_render_reference import measure, evaluate


def main():
    c = np.zeros((10,10,3))
    o = np.ones_like(c)
    mask = np.ones((10,10),dtype=bool)
    kwargs = dict(min_contrast=.1,min_pixels=20,covered_cutoff=.15,
                  open_cutoff=.85,max_residual=.1)
    def row(f, actual):
        return {"frame":f,**measure(actual,c,o,mask,**kwargs)}
    policy = {f:{"gradual":True,"max_progress":upper}
              for f,upper in enumerate([.2,.45,.7,.95,1.1],1)}
    policy[5]["open_expected"] = True
    settings = dict(max_jump=.4,max_reversal=.15,
                    max_covered_fraction=.05,max_mismatch_fraction=.05)
    smooth = [row(f,c+(o-c)*p) for f,p in enumerate([0,.25,.5,.75,1],1)]
    assert evaluate(smooth,policy,**settings)["status"] == "NO_CANDIDATES_IN_SAMPLES"
    abrupt = [row(f,c+(o-c)*p) for f,p in enumerate([0,1,1,1,1],1)]
    kinds = {x["kind"] for x in evaluate(abrupt,policy,**settings)["findings"]}
    assert {"ABRUPT_REVEAL","PREMATURE_REVEAL"} <= kinds
    patch = o.copy()
    patch[:3,:4] = c[:3,:4]
    mixed = smooth[:4]+[row(5,patch)]
    result = evaluate(mixed,policy,**settings)
    assert any(x["kind"]=="COVER_LIKE_RESIDUAL" for x in result["findings"])
    assert mixed[-1]["covered_like_bbox_xyxy"] == [0,0,4,3]
    assert evaluate(smooth[:4],policy,**settings)["status"] == "PARTIAL_COVERAGE_INCONCLUSIVE"
    low = measure(c,c,c,mask,**kwargs)
    assert low["status"] == "INSUFFICIENT_REFERENCE_SUPPORT"
    print("QA_RENDER_REFERENCE_FIXTURE_PASS: smooth, abrupt, premature, residual, coverage, low contrast")


if __name__ == "__main__":
    main()
