import unittest
from triangle import Triangle
from points import Point

class TestTriangle(unittest.TestCase):

    def setUp(self):
        self.t1 = Triangle(0, 0, 4, 0, 0, 4)
        self.t2 = Triangle(4, 0, 0, 4, 0, 0)

    def test_init(self):
        self.assertEqual(self.t1.pt1, Point(0, 0))
        self.assertEqual(self.t1.pt2, Point(4, 0))
        self.assertEqual(self.t1.pt3, Point(0, 4))

    def test_value_error(self):
        with self.assertRaises(ValueError):
            Triangle(0, 0, 1, 1, 2, 2)

    def test_str(self):
        self.assertEqual(
            str(self.t1),
            "[(0, 0), (4, 0), (0, 4)]"
        )

    def test_repr(self):
        self.assertEqual(
            repr(self.t1),
            "Triangle(0, 0, 4, 0, 0, 4)"
        )

    def test_eq(self):
        self.assertEqual(self.t1, self.t2)

    def test_ne(self):
        t3 = Triangle(0, 0, 5, 0, 0, 5)
        self.assertNotEqual(self.t1, t3)

    def test_center(self):
        c = self.t1.center()
        self.assertAlmostEqual(c.x, 4 / 3)
        self.assertAlmostEqual(c.y, 4 / 3)

    def test_area(self):
        self.assertEqual(self.t1.area(), 8)

    def test_move(self):
        self.t1.move(2, 3)

        self.assertEqual(self.t1.pt1, Point(2, 3))
        self.assertEqual(self.t1.pt2, Point(6, 3))
        self.assertEqual(self.t1.pt3, Point(2, 7))

    def test_make4(self):
        triangles = self.t1.make4()

        self.assertEqual(len(triangles), 4)

        for triangle in triangles:
            self.assertAlmostEqual(triangle.area(), 2)


if __name__ == "__main__":
    unittest.main()