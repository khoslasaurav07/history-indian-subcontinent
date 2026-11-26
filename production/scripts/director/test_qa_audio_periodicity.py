"""Synthetic positive, negative and insufficient-evidence controls; no files."""
import unittest
import numpy as np
from qa_audio_periodicity import analyze

class AudioTests(unittest.TestCase):
    def test_v11_like_period(self):
        rate = 1000
        rng = np.random.default_rng(26)
        motif = rng.normal(0,0.05,int(4.2*rate))
        x = np.tile(motif,3)
        result = analyze(x,rate)
        self.assertEqual(result["status"],"PERIODICITY_CANDIDATE")
        self.assertAlmostEqual(result["best"]["lag_s"],4.2,places=3)
        self.assertGreater(result["best"]["correlation"],0.99)
    def test_noise(self):
        result = analyze(np.random.default_rng(7).normal(0,0.05,12500),1000)
        self.assertEqual(result["status"],"NO_CANDIDATE")
    def test_silence_and_short(self):
        self.assertEqual(analyze(np.zeros(12000),1000)["status"],"INCONCLUSIVE")
        self.assertEqual(analyze(np.arange(500),1000)["status"],"INCONCLUSIVE")

if __name__ == "__main__":
    unittest.main()
