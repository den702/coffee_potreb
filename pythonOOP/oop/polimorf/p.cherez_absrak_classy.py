from abc import ABC, abstractmethod  # ABC = Abstract Base Class

class Shape(ABC):  # Абстрактный класс для геометрических фигур
    @abstractmethod  # Этот декоратор означает "метод должен быть реализован в подклассах"
    def area(self):
        pass  # Здесь нет реализации, но она должна быть у всех подклассов

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        # Этот метод использует area() и perimeter(), не зная их реализации
        return f"Площадь: {self.area():.2f}, Периметр: {self.perimeter():.2f}"

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height  # Площадь прямоугольника

    def perimeter(self):
        return 2 * (self.width + self.height)  # Периметр прямоугольника

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2  # Площадь круга

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius  # Длина окружности

# Работаем с разными фигурами одинаково
shapes = [Rectangle(5, 3), Circle(4)]
for i, shape in enumerate(shapes, 1):
    print(f"Фигура {i}: {shape.describe()}")


