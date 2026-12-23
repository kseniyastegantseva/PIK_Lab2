from lab_python_oop.figure_color import FigureColor
from lab_python_oop.geometric_figure import GeometricFigure


class Rectangle(GeometricFigure):
    name = "Прямоугольник"

    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    def area(self):
        return self.width * self.height

    @classmethod
    def get_name(cls):
        return cls.name

    def __repr__(self):
        return "{}: ширина={}, высота={}, цвет={}, площадь={}".format(
            self.get_name(), self.width, self.height,
            self.color.color, self.area()
        )
