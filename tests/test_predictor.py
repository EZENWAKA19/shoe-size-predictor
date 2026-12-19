import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from src.predictor import predict_shoe_size


class TestShoeSizePredictor(unittest.TestCase):

    def test_valid_measurements(self):
        self.assertEqual(predict_shoe_size(22), 35)
        self.assertEqual(predict_shoe_size(25), 40)
        self.assertEqual(predict_shoe_size(28), 44)

    def test_lower_boundary(self):
        self.assertIsInstance(predict_shoe_size(15), int)

    def test_upper_boundary(self):
        self.assertIsInstance(predict_shoe_size(35), int)

    def test_measurement_below_range(self):
        with self.assertRaises(ValueError):
            predict_shoe_size(10)

    def test_measurement_above_range(self):
        with self.assertRaises(ValueError):
            predict_shoe_size(40)

    def test_non_numeric_input(self):
        with self.assertRaises(TypeError):
            predict_shoe_size("25")


if __name__ == "__main__":
    unittest.main()
