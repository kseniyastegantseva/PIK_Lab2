from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    name = "Квадрат"

    def __init__(self, side, color):
        self.side = side
        super().__init__(side, side, color)

    def __repr__(self):
        return "{}: сторона={}, цвет={}, площадь={}".format(
            self.get_name(), self.side, self.color.color, self.area()
        )
