import sys, os, json, unittest
sys.path.insert(0, os.path.abspath("src"))
from logger import CountLogger

class TestCountLogger(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_temp.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_json_export(self):
        logger = CountLogger(self.test_file, fmt="json")
        logger.log(track_id=1, total_count=1)
        logger.log(track_id=2, total_count=2)

        with open(self.test_file, "r") as f:
            data = json.load(f)

        self.assertEqual(len(data), 2)
        self.assertEqual(data[1]["track_id"], 2)

if __name__ == "__main__":
    unittest.main()