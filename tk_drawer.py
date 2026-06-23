from tkinter import *
import matplotlib.pyplot
import matplotlib.colors

# Размер окна
SIZE = 900
# Коэффициент гомотетии
SCALE = 100


def x(p):
    """ преобразование x-координаты """
    return SIZE / 2 + SCALE * p.x


def y(p):
    """" преобразование y-координаты """
    return SIZE / 2 - SCALE * p.y


class TkDrawer:
    """ Графический интерфейс """

    # Конструктор
    def __init__(self):
        self.root = Tk()
        self.root.title("Изображение проекции полиэдра")
        self.root.geometry(f"{SIZE+5}x{SIZE+5}")
        self.root.resizable(False, False)
        self.root.bind('<Control-c>', quit)
        self.canvas = Canvas(self.root, width=SIZE, height=SIZE)
        self.canvas.pack(padx=5, pady=5)

    # Завершение работы
    def close(self):
        self.root.quit()

    # Стирание существующей картинки
    def clean(self):
        self.canvas.create_rectangle(0, 0, SIZE, SIZE, fill="white")
        self.root.update()

    # Рисование линии
    def draw_correct_line(self, p, q):
        self.canvas.create_line(x(p), y(p), x(q), y(q), fill='skyblue', width=1)
        self.root.update()

    def draw_incorrect_line(self, p, q):
        self.canvas.create_line(x(p), y(p), x(q), y(q), fill="black", width=1)
        self.root.update()

    def draw_circle(self, radius, color="red", width=2):
        """ Рисует окружность заданного радиуса (в мировых координатах)
            с центром в начале координат """
        # Центр (0,0) в мировых координатах → (SIZE/2, SIZE/2) в пикселях
        cx = SIZE / 2
        cy = SIZE / 2
        # Переводим радиус из мировых координат в пиксели
        r_pixels = SCALE * radius
        # create_oval рисует овал по ограничивающему прямоугольнику
        self.canvas.create_oval(
            cx - r_pixels, cy - r_pixels,
            cx + r_pixels, cy + r_pixels,
            outline=color, width=width
        )
        self.root.update()


if __name__ == "__main__":

    import time
    from r3 import R3
    tk = TkDrawer()
    tk.clean()
    tk.draw_circle(radius=2, color="red", width=3)

    tk.draw_incorrect_line(R3(-3.0, 0.0, 0.0), R3(3.0, 0.0, 0.0))  # ось X
    tk.draw_incorrect_line(R3(0.0, -3.0, 0.0), R3(0.0, 3.0, 0.0))  # ось Y
    # Рисуем пример рёбер
    tk.draw_correct_line(R3(0.5, -1.0, 0.0), R3(-0.75, 1.5, 0.0))

    tk.draw_incorrect_line(R3(-1.0, -1.0, 0.0), R3(3.0, 2.0, 0.0))
    time.sleep(10)
