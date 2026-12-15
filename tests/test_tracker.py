import sys, os, unittest
sys.path.insert(0, os.path.abspath("src"))
from tracker import CentroidTracker

class TestCentroidTracker(unittest.TestCase):
    def test_same_object_keeps_id(self):
        tracker = CentroidTracker(max_distance=50)
        res1 = tracker.update([(100, 100)])
        res2 = tracker.update([(110, 105)])  # Bergeser sedikit (< 50 px)
        self.assertEqual(list(res1.keys()), list(res2.keys()))

    def test_far_object_gets_new_id(self):
        tracker = CentroidTracker(max_distance=50)
        res1 = tracker.update([(100, 100)])
        res2 = tracker.update([(300, 300)])  # Bergeser jauh (> 50 px)
        self.assertNotEqual(list(res1.keys()), list(res2.keys()))

if __name__ == "__main__":
    unittest.main()