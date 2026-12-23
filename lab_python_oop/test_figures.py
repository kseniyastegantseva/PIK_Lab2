import math
import unittest

from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square


class TestFigures(unittest.TestCase):
    def test_rectangle_area(self):
        rectangle = Rectangle(3, 4, "синий")
        self.assertEqual(rectangle.area(), 12)

    def test_circle_area(self):
        circle = Circle(2, "зеленый")
        self.assertAlmostEqual(circle.area(), math.pi * 4)

    def test_square_area(self):
        square = Square(5, "красный")
        self.assertEqual(square.area(), 25)



if __name__ == "__main__":
    unittest.main()
