from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
class Circle(Shape):
    def area(self): print("Circle Area = pi*r*r")
class Square(Shape):
    def area(self): print("Square Area = side*side")

Circle().area(); Square().area()

