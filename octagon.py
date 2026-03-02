#Импортим библиотеки
import math
import matplotlib.pyplot as plt

#Создаем класс с ф-ями(для каждой функции формула)
class Octagon:
    def __init__(self, side):
        self.side = side
        self.angle = 135
        self.k = 1 + math.sqrt(2)

    def P(self):
        return 8 * self.side

    def S(self):
        return 2 * self.k * self.side ** 2

    def Radius(self):
        return self.side / (2 * math.sin(math.pi/8))

    def circle_sq1(self):
        return math.pi * self.Radius() ** 2

    def radius(self):
        return self.side / (2 * math.tan(math.pi/8))

    def circle_sq2(self):
        return math.pi * self.radius() ** 2

#Риусем наш октагон с двумя окр-тми
    def draw(self):
        R = self.Radius()  #для удобства
        r = self.radius()  #для удобства
        
        x_points = []
        y_points = []
        for i in range(8):
            angle = 2 * math.pi * i/8
            x = R * math.cos(angle)
            y = R * math.sin(angle)
            x_points.append(x)
            y_points.append(y)

        x_points.append(x_points[0])
        y_points.append(y_points[0])
        #Октагон
        plt.plot(x_points, y_points, color='Red')
        #Вписанная окр-ть
        plt.gca().add_patch(plt.Circle((0, 0), R, color='Green', fill=False))
        #Описанная окр-ть
        plt.gca().add_patch(plt.Circle((0, 0), r, color='Purple', fill=False))
        #Равный масштаб X и Y + вывод рисунка
        plt.gca().set_aspect('equal')
        plt.show()
