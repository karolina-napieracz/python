import unittest
from rectangles import Rectangle
from points import Point

class TestRectangle(unittest.TestCase):

    def setUp(self):
        self.rect1 = Rectangle(0, 0, 4, 3)
        self.rect2 = Rectangle(1, 2, 5, 6)

    def test_init(self):
        self.assertEqual(self.rect1.pt1, Point(0, 0))
        self.assertEqual(self.rect1.pt2, Point(4, 3))

    def test_str(self):
        self.assertEqual(str(self.rect1), "[(0, 0), (4, 3)]")

    def test_repr(self):
        self.assertEqual(repr(self.rect1),"Rectangle(0, 0, 4, 3)")

    def test_eq(self):
        self.assertEqual(self.rect1, Rectangle(0, 0, 4, 3))
        self.assertNotEqual(self.rect1, self.rect2)

    def test_ne(self):
        self.assertNotEqual(self.rect1, self.rect2)
        self.assertFalse(self.rect1 != Rectangle(0, 0, 4, 3))

    def test_center(self):
        self.assertEqual(self.rect1.center(), Point(2, 1.5))

    def test_area(self):
        self.assertEqual(self.rect1.area(), 12)

    def test_move(self):
        self.rect1.move(2, 3)
        self.assertEqual(self.rect1.pt1, Point(2, 3))
        self.assertEqual(self.rect1.pt2, Point(6, 6))

    def test_area_after_move(self):
        area_before = self.rect1.area()
        self.rect1.move(5, 7)
        self.assertEqual(self.rect1.area(), area_before)

if __name__ == "__main__":
    unittest.main()