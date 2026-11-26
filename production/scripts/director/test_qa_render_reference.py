"""Synthetic controls only; no production-scene validation."""
import unittest
import numpy as np
from qa_render_reference import measure, evaluate, evaluate_pair, probe_mask


class PixelQA(unittest.TestCase):
    def setUp(self):
        self.c = np.zeros((10,10,3))
        self.o = np.ones_like(self.c)
        self.mask = np.ones((10,10),dtype=bool)
        self.kw = dict(min_contrast=.1,min_pixels=20,min_support_fraction=.8,
                       covered_cutoff=.15,open_cutoff=.85,max_residual=.1,max_open_distance=.1)
        self.settings = dict(max_jump=.4,max_reversal=.15,max_covered_fraction=.05,
                             max_mismatch_fraction=.05,max_open_deviation_fraction=.05)
        self.policy = {f:dict(gradual=f>1,max_progress=upper)
                       for f,upper in enumerate([.2,.45,.7,.95,1.1],1)}
        self.policy[5]["open_expected"] = True

    def meta(self, f, surface="brick"):
        return {k:dict(frame=f,camera_sha256="a"*64,settings_sha256="b"*64,
                       color_space="linear_rgb",surface_id=surface,
                       target_geometry_sha256="c"*64,source_sha256="d"*64)
                for k in ("actual","covered","opened","target_mask","valid_mask")}

    def row(self,f,p,surface="brick",**kwargs):
        a = self.c+(self.o-self.c)*p if np.isscalar(p) else p
        return measure(a,self.c,self.o,self.mask,kwargs.pop("valid",self.mask),
                       kwargs.pop("metadata",self.meta(f,surface)),**self.kw,**kwargs)

    def smooth(self):
        return [self.row(f,p) for f,p in enumerate([0,.25,.5,.75,1],1)]

    def result(self,rows):
        return evaluate(rows,self.policy,**self.settings)

    def test_smooth(self):
        self.assertEqual(self.result(self.smooth())["status"],"NO_CANDIDATES_IN_SAMPLES")

    def test_abrupt_and_premature(self):
        rows=[self.row(f,p) for f,p in enumerate([0,1,1,1,1],1)]
        kinds={x["kind"] for x in self.result(rows)["findings"]}
        self.assertTrue({"ABRUPT_REVEAL","PREMATURE_REVEAL"} <= kinds)

    def test_reversal_requires_consecutive_measured_frames(self):
        rows = [self.row(f, progress) for f, progress in enumerate([0, .35, .10, .55, 1], 1)]
        result = self.result(rows)
        reversals = [item["frame"] for item in result["findings"] if item["kind"] == "REVEAL_REVERSAL"]
        self.assertEqual(reversals, [3])
        incomplete = self.result(rows[:1] + rows[2:])
        self.assertFalse(incomplete["coverage_complete"])
        self.assertNotIn("REVEAL_REVERSAL", {item["kind"] for item in incomplete["findings"]})

    def test_residual_patch(self):
        patch=self.o.copy()
        patch[:3,:4]=self.c[:3,:4]
        row=self.row(5,patch)
        kinds={x["kind"] for x in self.result(self.smooth()[:4]+[row])["findings"]}
        self.assertTrue({"COVER_LIKE_RESIDUAL","OPEN_REFERENCE_DEVIATION"} <= kinds)
        self.assertEqual(row["covered_like_bbox_xyxy"],[0,0,4,3])

    def test_wrong_color(self):
        a=self.o.copy()
        a[:,:]=[1,0,0]
        result=self.result(self.smooth()[:4]+[self.row(5,a)])
        self.assertIn("OPEN_REFERENCE_MISMATCH",{x["kind"] for x in result["findings"]})

    def test_missing_and_candidate_precedence(self):
        rows=[self.row(1,0),self.row(2,1)]
        result=self.result(rows)
        self.assertEqual(result["status"],"PARTIAL_COVERAGE_INCONCLUSIVE")
        self.assertEqual(result["candidate_status"],"CANDIDATES")
        self.assertEqual(result["missing_or_incomplete_frames"],[3,4,5])

    def test_no_samples(self):
        self.assertEqual(self.result([])["status"],"INCONCLUSIVE")

    def test_low_contrast(self):
        row=measure(self.c,self.c,self.c,self.mask,self.mask,self.meta(1),**self.kw)
        self.assertFalse(row["coverage_complete"])
        self.assertNotIn("progress",row)

    def test_partial_mask(self):
        v=self.mask.copy()
        v[:5]=False
        row=self.row(1,0,valid=v)
        self.assertEqual(row["status"],"PARTIAL_SURFACE_SUPPORT")
        self.assertEqual(row["support_fraction"],.5)

    def test_offscreen_occluded_and_nonfinite_probes(self):
        mask,counts=probe_mask([[2,2],[10,2],[3,3],[float("nan"),1]],
                               [True,True,False,True],(10,10))
        self.assertEqual(counts,dict(required=4,valid=1,offscreen=1,occluded=1,nonfinite=1))
        self.assertEqual(mask.sum(),1)
        self.assertFalse(self.row(1,0,probe_counts=counts)["coverage_complete"])

    def test_registration_mismatch(self):
        m=self.meta(1)
        m["opened"]["camera_sha256"]="e"*64
        with self.assertRaises(ValueError):
            self.row(1,0,metadata=m)

    def test_pair(self):
        b=self.smooth()
        d=[self.row(f,p,"floor") for f,p in enumerate([0,.0625,.25,.5625,1],1)]
        bad=evaluate_pair(b,d,range(1,6),max_gap=.1)
        self.assertIn("SPLIT_RATE_REVEAL",{x["kind"] for x in bad["findings"]})
        clean=evaluate_pair(b,[self.row(f,p,"floor") for f,p in enumerate([0,.25,.5,.75,1],1)],
                            range(1,6),max_gap=.1)
        self.assertEqual(clean["status"],"NO_CANDIDATES_IN_SAMPLES")
        partial=evaluate_pair(b,d[:3],range(1,6),max_gap=.1)
        self.assertEqual(partial["status"],"PARTIAL_COVERAGE_INCONCLUSIVE")
        self.assertEqual(partial["candidate_status"],"CANDIDATES")

    def test_complete_pair_row_requires_progress(self):
        brick = self.row(1, 0)
        del brick["progress"]
        with self.assertRaises(ValueError):
            evaluate_pair([brick], [self.row(1, 0, "floor")], [1], max_gap=.1)

    def test_sparse_gradual_policy_rejected(self):
        with self.assertRaises(ValueError):
            evaluate([self.row(1,0),self.row(3,.5)],{1:{},3:{"gradual":True}},**self.settings)

    def test_mixed_surfaces_rejected(self):
        with self.assertRaises(ValueError):
            self.result([self.row(1,0),self.row(2,.25,"floor")])

    def test_open_visible_domain_passes_with_static_occluder_and_fails_closed(self):
        v30 = np.zeros_like(self.mask)
        v30[:3, :] = True  # 30% of 10x10 intended target visible
        rows = [
            measure(
                self.c + (self.o - self.c) * p, self.c, self.o, self.mask, v30,
                self.meta(f, "floor"), **self.kw,
                support_domain="open_visible", min_visible_fraction=0.25,
            )
            for f, p in enumerate([0, .25, .5, .75, 1], 1)
        ]
        self.assertTrue(all(r["coverage_complete"] for r in rows))
        self.assertEqual(rows[0]["support_fraction"], 1.0)
        self.assertAlmostEqual(rows[0]["visible_fraction"], 0.30)
        self.assertEqual(self.result(rows)["status"], "NO_CANDIDATES_IN_SAMPLES")

        # Fail closed when visible pixels >= min_pixels (20) but < min_visible_fraction (0.25)
        v20 = np.zeros_like(self.mask)
        v20[:2, :] = True
        low_frac = measure(
            self.c, self.c, self.o, self.mask, v20, self.meta(1, "floor"),
            **self.kw, support_domain="open_visible", min_visible_fraction=0.25,
        )
        self.assertFalse(low_frac["coverage_complete"])
        self.assertEqual(low_frac["status"], "INSUFFICIENT_VISIBLE_SURFACE")

    def test_expected_occluded_honors_geometry_and_never_hides_defects(self):
        v0 = np.zeros_like(self.mask)
        v30 = np.zeros_like(self.mask)
        v30[:3, :] = True
        r1 = measure(self.o, self.c, self.o, self.mask, v0, self.meta(1, "floor"),
                     **self.kw, support_domain="open_visible", min_visible_fraction=0.20,
                     expected_occluded=True)
        r2 = measure(self.o, self.c, self.o, self.mask, v0, self.meta(2, "floor"),
                     **self.kw, support_domain="open_visible", min_visible_fraction=0.20,
                     expected_occluded=True)
        self.assertEqual(r1["status"], "EXPECTED_GEOMETRICALLY_OCCLUDED")
        rows = [r1, r2] + [
            measure(self.c + (self.o - self.c) * p, self.c, self.o, self.mask, v30,
                    self.meta(f, "floor"), **self.kw,
                    support_domain="open_visible", min_visible_fraction=0.20)
            for f, p in [(3, .5), (4, .75), (5, 1.0)]
        ]
        res = evaluate(rows, self.policy, **self.settings, expected_occluded_frames=[1, 2])
        self.assertEqual(res["status"], "NO_CANDIDATES_IN_SAMPLES")
        self.assertEqual(res["expected_occluded_frames"], [1, 2])

        # Fail-safe 1: missing row even inside expected_occluded_frames stays incomplete
        missing = evaluate(rows[1:], self.policy, **self.settings, expected_occluded_frames=[1, 2])
        self.assertEqual(missing["status"], "PARTIAL_COVERAGE_INCONCLUSIVE")
        self.assertEqual(missing["missing_or_incomplete_frames"], [1])

        # Fail-safe 2: if actually visible despite expected_occluded=True, defect MUST flag
        visible_leak = measure(self.o, self.c, self.o, self.mask, v30, self.meta(1, "floor"),
                               **self.kw, support_domain="open_visible", min_visible_fraction=0.20,
                               expected_occluded=True)
        leaked = evaluate([visible_leak] + rows[1:], self.policy, **self.settings,
                          expected_occluded_frames=[1, 2])
        self.assertIn("PREMATURE_REVEAL", {item["kind"] for item in leaked["findings"]})

        # Pair summary skips verified occluded frames without hiding missing frames
        brick = self.smooth()
        pair = evaluate_pair(brick, rows, range(1, 6), max_gap=.1, expected_occluded_frames=[1, 2])
        self.assertEqual(pair["status"], "NO_CANDIDATES_IN_SAMPLES")
        self.assertEqual(pair["expected_occluded_frames"], [1, 2])


if __name__ == "__main__":
    unittest.main()
