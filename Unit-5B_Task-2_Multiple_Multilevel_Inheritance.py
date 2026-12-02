# Multilevel
class A:
    def showA(self): print("Class A")
class B(A):
    def showB(self): print("Class B")
class C(B):
    def showC(self): print("Class C")
c = C(); c.showA(); c.showB(); c.showC()

# Multiple
class X:
    def showX(self): print("Class X")
class Y:
    def showY(self): print("Class Y")
class Z(X, Y): pass
z = Z(); z.showX(); z.showY()
