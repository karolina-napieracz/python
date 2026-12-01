import unittest
from triangle import Triangle
from points import Point


class TestTriangle(unittest.TestCase):

    def setUp(self):
        self.triangle = Triangle(0, 0, 4, 0, 0, 3)
        self.triangle2 = Triangle(1, 1, 5, 1, 1, 4)

    def test_init(self):
        self.assertEqual(self.triangle.pt1, Point(0, 0))
        self.assertEqual(self.triangle.pt2, Point(4, 0))
        self.assertEqual(self.triangle.pt3, Point(0, 3))

    def test_collinear_points(self):
        with self.assertRaises(ValueError):
            Triangle(0, 0, 1, 1, 2, 2)

    def test_str(self):
        self.assertEqual(
            str(self.triangle),
            "[(0, 0), (4, 0), (0, 3)]"
        )

    def test_repr(self):
        self.assertEqual(
            repr(self.triangle),
            "Triangle(0, 0, 4, 0, 0, 3)"
        )

    def test_eq(self):
        self.assertEqual(
            self.triangle,
            Triangle(4, 0, 0, 3, 0, 0)
        )
        self.assertNotEqual(self.triangle, self.triangle2)

    def test_ne(self):
        self.assertNotEqual(self.triangle, self.triangle2)
        self.assertFalse(
            self.triangle != Triangle(0, 0, 4, 0, 0, 3)
        )

    def test_from_points(self):
        points = (
            Point(0, 0),
            Point(4, 0),
            Point(0, 3)
        )
        result = Triangle.from_points(points)

        self.assertEqual(result, self.triangle)

    def test_center(self):
        self.assertEqual(self.triangle.center(), Point(4/3, 1))

    def test_area(self):
        self.assertEqual(self.triangle.area(), 6)

    def test_move(self):
        self.triangle.move(2, 3)

        self.assertEqual(self.triangle.pt1, Point(2, 3))
        self.assertEqual(self.triangle.pt2, Point(6, 3))
        self.assertEqual(self.triangle.pt3, Point(2, 6))

    def test_bounding_box(self):
        self.assertEqual(self.triangle.top, 3)
        self.assertEqual(self.triangle.bottom, 0)
        self.assertEqual(self.triangle.left, 0)
        self.assertEqual(self.triangle.right, 4)
        self.assertEqual(self.triangle.width, 4)
        self.assertEqual(self.triangle.height, 3)

    def test_bounding_box_points(self):
        self.assertEqual(self.triangle.topleft, Point(0, 3))
        self.assertEqual(self.triangle.topright, Point(4, 3))
        self.assertEqual(self.triangle.bottomleft, Point(0, 0))
        self.assertEqual(self.triangle.bottomright, Point(4, 0))

    def test_make4(self):
        triangles = self.triangle.make4()

        self.assertEqual(len(triangles), 4)
        self.assertEqual(
            sum(t.area() for t in triangles),
            self.triangle.area()
        )


if __name__ == "__main__":
    unittest.main()
