import unittest
import math
from points import Point


class TestPoint(unittest.TestCase):

    def setUp(self):
        self.p1 = Point(2, 3)
        self.p2 = Point(4, 5)

    def test_init(self):
        self.assertEqual(self.p1.x, 2)
        self.assertEqual(self.p1.y, 3)

    def test_str(self):
        self.assertEqual(str(self.p1), "(2, 3)")

    def test_repr(self):
        self.assertEqual(repr(self.p1), "Point(2, 3)")

    def test_eq(self):
        self.assertEqual(self.p1, Point(2, 3))
        self.assertNotEqual(self.p1, self.p2)

    def test_ne(self):
        self.assertNotEqual(self.p1, self.p2)
        self.assertFalse(self.p1 != Point(2, 3))

    def test_add(self):
        result = self.p1 + self.p2
        self.assertEqual(result, Point(6, 8))

    def test_sub(self):
        result = self.p1 - self.p2
        self.assertEqual(result, Point(-2, -2))

    def test_mul(self):
        result = self.p1 * self.p2
        self.assertEqual(result, 23)

    def test_cross(self):
        result = self.p1.cross(self.p2)
        self.assertEqual(result, -2)

    def test_length(self):
        result = self.p1.length()
        self.assertAlmostEqual(result, math.sqrt(13))

    def test_hash(self):
        self.assertEqual(hash(self.p1), hash(Point(2, 3)))

    def test_set(self):
        points = {self.p1, Point(2, 3), self.p2}
        self.assertEqual(len(points), 2)


if __name__ == "__main__":
    unittest.main()