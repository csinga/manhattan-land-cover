import json
from pathlib import Path
import unittest

import spectra as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["pixels"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_water_and_tie(self):
        self.sample["centroids"]["duplicate"] = self.sample["centroids"]["water"]
        row = model.analyze(self.sample)["predictions"][0]
        self.assertEqual(row["margin"],0)
        self.assertEqual(row["label"],"duplicate")


if __name__ == "__main__":
    unittest.main()
