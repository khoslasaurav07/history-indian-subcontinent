import unittest

import numpy as np

from qa_pixel_texture import TexturePolicy, components, measure_texture, texture_summary
from qa_pixel_texture_transition import assess


class TextureTests(unittest.TestCase):
    def setUp(self):
        self.policy = TexturePolicy()
        self.valid = np.ones((8, 8), dtype=bool)
        self.footprint = np.zeros_like(self.valid)
        self.footprint[2:6, 2:6] = True
        self.clean = np.full((8, 8, 3), (0.18, 0.10, 0.04), dtype=np.float32)
        self.covered = self.clean.copy()
        self.covered[self.footprint] = (0.5, 0.45, 0.35)

    def measure(self, actual, *, role="baked_open_plate", mask=None, exposed=None):
        return measure_texture(actual, self.clean, {role: self.covered},
                               self.valid if mask is None else mask,
                               {role: {"cover": self.footprint}},
                               self.valid if exposed is None else exposed, self.policy)

    def test_projected_cover_positive_and_parallax_requires_native_visibility(self):
        measured = self.measure(self.covered)
        kinds = {row["kind"] for row in measured["findings"]}
        self.assertEqual(kinds, {"RESIDUAL_COVER_PROJECTION", "PROJECTOR_PARALLAX_CANDIDATE",
                                 "GROUND_TEXTURE_CONTAMINATION"})
        projection = measured["findings"][0]
        self.assertEqual(projection["components"], [{"pixels": 16, "bbox_xyxy": [2, 2, 6, 6]}])
        occluded = self.measure(self.covered, exposed=np.zeros_like(self.valid))
        self.assertNotIn("PROJECTOR_PARALLAX_CANDIDATE",
                         {row["kind"] for row in occluded["findings"]})

    def test_matching_stone_outside_projector_footprint_is_not_cover(self):
        self.covered[:, :2] = (0.5, 0.45, 0.35)
        actual = self.clean.copy()
        actual[:, :2] = self.covered[:, :2]
        kinds = {row["kind"] for row in self.measure(actual)["findings"]}
        self.assertEqual(kinds, {"UNEXPECTED_TEXTURE_DEVIATION"})

    def test_unexpected_deviation_inside_projector_footprint(self):
        actual = self.clean.copy()
        actual[self.footprint] = (0.18, 0.8, 0.04)
        kinds = {row["kind"] for row in self.measure(actual)["findings"]}
        self.assertEqual(kinds, {"UNEXPECTED_TEXTURE_DEVIATION"})

    def test_legitimate_limestone_and_earth_negative_controls(self):
        self.clean[1:4] = (0.76, 0.71, 0.65)
        measured = self.measure(self.clean)
        self.assertTrue(measured["coverage_complete"])
        self.assertEqual(measured["deviation_pixels"], 0)
        self.assertEqual(measured["findings"], [])

    def test_small_surface_is_incomplete_even_with_candidates(self):
        measured = self.measure(self.covered, mask=self.footprint)
        self.assertFalse(measured["coverage_complete"])
        self.assertGreater(len(measured["findings"]), 0)
        row = {"coverage_complete": False, "objects": {"tile": measured}}
        summary = texture_summary(range(94, 99), {96: row})
        self.assertEqual(summary["status"], "PARTIAL_COVERAGE_INCONCLUSIVE")
        self.assertIn(96, summary["incomplete_sampled_frames"])
        self.assertEqual(summary["missing_frames"], [94, 95, 97, 98])
        self.assertGreater(summary["candidate_count"], 0)

    def test_connected_component_does_not_wrap_rows_or_connect_diagonals(self):
        mask = np.array([[0, 0, 0, 1], [1, 0, 1, 0], [0, 1, 0, 0]], dtype=bool)
        self.assertEqual(components(mask, 2), [])

    def test_invalid_contract_thresholds_are_rejected(self):
        for overrides in ({"min_component_pixels": 0}, {"min_visible_pixels": 4},
                          {"min_deviation": -1}, {"max_axis_residual": float("nan")},
                          {"b1_replay_tolerance": 1}, {"max_hypothesis_progress": float("inf")}):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                TexturePolicy(**overrides)

    def test_late_transition_requires_timing_and_rendered_legacy_signal(self):
        def at(actual, frame, legacy):
            return assess(actual, self.clean, self.covered, self.valid, frame=frame,
                          due_frame=94, visible_legacy=legacy, policy=self.policy)

        late = at(self.covered, 96, True)
        self.assertEqual(late["findings"][0]["kind"], "DELAYED_MATERIAL_TRANSITION")
        self.assertEqual(late["findings"][0]["component_pixels"], 16)
        self.assertEqual(at(self.covered, 93, True)["findings"], [])
        self.assertEqual(at(self.clean, 96, True)["findings"], [])
        self.assertEqual(at(self.covered, 96, False)["findings"], [])


if __name__ == "__main__":
    unittest.main()
