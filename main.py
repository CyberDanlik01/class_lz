
from octagon import Octagon
a = float(input("Введите сторону октагона: "))
octagon = Octagon(a)

print("Периметр:", octagon.P())
print("Площадь октагона:", octagon.S())
print("Радиус описанной окружности:", octagon.Radius())
print("Площадь описанной окружности:", octagon.circle_sq1())
print("Радиус вписанной окружности:", octagon.radius())
print("Площадь вписанной окружности:", octagon.circle_sq2())

octagon.draw()
