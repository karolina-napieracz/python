from points import Point

class Triangle:
    """Klasa reprezentująca trójkąty na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2, x3, y3):
        # Należy zabezpieczyć przed sytuacją, gdy punkty są współliniowe.
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)
        self.pt3 = Point(x3, y3)

        ab = (self.pt2 - self.pt1).length()
        bc = (self.pt3 - self.pt2).length()
        ac = (self.pt3 - self.pt1).length()

        if ab + bc == ac or ab + ac == bc or ac + bc == ab:
            raise ValueError("Punkty są współliniowe!")
        
    def __str__(self):         # "[(x1, y1), (x2, y2), (x3, y3)]"
        return f"[({self.pt1.x}, {self.pt1.y}), ({self.pt2.x}, {self.pt2.y}), ({self.pt3.x}, {self.pt3.y})]"
    
    def __repr__(self):      # "Triangle(x1, y1, x2, y2, x3, y3)"
        return f"Triangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y}, {self.pt3.x}, {self.pt3.y})"
    
    def __eq__(self, other):   # obsługa tr1 == tr2
        if not isinstance(other, Triangle):
            return NotImplemented

        return {self.pt1, self.pt2, self.pt3} == {
            other.pt1, other.pt2, other.pt3
        }
        # Trójkąty powinny być równe, jeżeli mają ten sam zbiór wierzchołków,
        # niezależnie od kolejności punktów w atrybutach pt1, pt2, pt3.

    def __ne__(self, other):        # obsługa tr1 != tr2
        return not self == other

    def center(self):         # zwraca środek trójkąta
        x = (self.pt1.x + self.pt2.x + self.pt3.x) / 3
        y = (self.pt1.y + self.pt2.y + self.pt3.y) / 3
        return Point(x, y)
    
    def area(self):          # pole powierzchni
        #wzor gaussa
        return 0.5 * abs(self.pt1.x * (self.pt2.y - self.pt3.y) + self.pt2.x * (self.pt3.y - self.pt1.y) + self.pt3.x * (self.pt1.y - self.pt2.y))
    
    def move(self, x, y):     # przesunięcie o (x, y)
        self.pt1 = Point(self.pt1.x+x, self.pt1.y+y)
        self.pt2 = Point(self.pt2.x+x, self.pt2.y+y)
        self.pt3 = Point(self.pt3.x+x, self.pt3.y+y)
    
    def make4(self):         # zwraca krotkę czterech mniejszych
        ab = Point((self.pt1.x + self.pt2.x) / 2,
                (self.pt1.y + self.pt2.y) / 2)

        bc = Point((self.pt2.x + self.pt3.x) / 2,
                (self.pt2.y + self.pt3.y) / 2)

        ac = Point((self.pt1.x + self.pt3.x) / 2,
                (self.pt1.y + self.pt3.y) / 2)

        t1 = Triangle(self.pt1.x, self.pt1.y, ab.x, ab.y, ac.x, ac.y)
        t2 = Triangle(ab.x, ab.y, self.pt2.x, self.pt2.y, bc.x, bc.y)
        t3 = Triangle(ac.x, ac.y, bc.x, bc.y, self.pt3.x, self.pt3.y)
        t4 = Triangle(ab.x, ab.y, bc.x, bc.y, ac.x, ac.y)

        return (t1, t2, t3, t4)
    
#     A       po podziale    A
#    / \                    / \
#   /   \                  +---+
#  /     \                / \ / \
# C-------B              C---+---B