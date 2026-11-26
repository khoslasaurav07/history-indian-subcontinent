"""No network, key, media upload, or filesystem writes required."""
import unittest
from pathlib import Path
from qa_gemini_video import plan, inside

class PlanTests(unittest.TestCase):
    def test_cache_identity(self):
        media = Path(__file__).resolve()
        base = plan(media, "test-model", 4.0, "technical", "", 2048)
        self.assertEqual(base, plan(media, "test-model", 4.0, "technical", "", 2048))
        for args in [(1.0,"technical","",2048),(4.0,"semantic","",2048),
                     (4.0,"technical","contract",2048),(4.0,"technical","",1024)]:
            self.assertNotEqual(base[1], plan(media, "test-model", *args)[1])
        self.assertNotEqual(base[1], plan(media,"other-model",4.0,"technical","",2048)[1])
        self.assertIn("Blind review",base[2])
    def test_offsets(self):
        media = Path(__file__).resolve()
        args = (media,"test-model",4.0,"technical","",2048)
        whole = plan(*args)
        a = plan(*args,14.5,16.5)
        b = plan(*args,14.5,17.0)
        self.assertNotEqual(whole[1],a[1])
        self.assertNotEqual(a[1],b[1])
        self.assertEqual(a[0]["range"],{"start_s":14.5,"end_s":16.5})
        for offsets in [(None,2),(-1,2),(3,2),(0,float("nan"))]:
            with self.assertRaises(ValueError):
                plan(*args,*offsets)
    def test_root_guard(self):
        root = Path(__file__).resolve().parents[3]
        with self.assertRaises(ValueError):
            inside(root.parent / "outside-fixture")

if __name__ == "__main__":
    unittest.main()
