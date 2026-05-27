import unittest
from math_logic import multiply, divide

class TestLogic(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-1, 5), -5)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertIsNone(divide(10, 0))

if __name__ == '__main__':
    unittest.main()
