import colorama
from colorama import Fore, Style

from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square


# Номер варианта в списке группы.
N = 21


if __name__ == "__main__":
    colorama.init(autoreset=True)

    figures = [
        (Rectangle(N, N, "синий"), Fore.BLUE),
        (Circle(N, "зеленый"), Fore.GREEN),
        (Square(N, "красный"), Fore.RED),
    ]

    for figure, terminal_color in figures:
        print(terminal_color + str(figure) + Style.RESET_ALL)
