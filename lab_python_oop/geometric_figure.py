from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    """Базовый абстрактный класс геометрической фигуры."""

    @abstractmethod
    def area(self):
        """Возвращает площадь фигуры."""
        pass
