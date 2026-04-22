import unittest
from calculator import *

class TestCalc(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2,3),5)

    def test_sub(self):
        self.assertEqual(sub(5,2),3)

    def test_mul(self):
        self.assertEqual(mul(2,4),8)

    def test_div(self):
        self.assertEqual(div(10,2),5)

if __name__ == '__main__':
    unittest.main()