class Shape:
    def area(self): print("Area of shape")
class Circle(Shape):
    def area(self): print("Area = pi*r*r")
class Square(Shape):
    def area(self): print("Area = side*side")

for s in [Circle(), Square(), Shape()]:
    s.area()
