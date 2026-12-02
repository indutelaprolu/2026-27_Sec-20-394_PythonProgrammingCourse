class Parent:
    def show(self): print("Parent class")
class Child(Parent):
    def show(self): print("Child class")

p = Parent(); p.show()
c = Child(); c.show()
