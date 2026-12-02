class Student:
    def __init__(self):
        self._marks = 0
    def get_marks(self):
        return self._marks
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self._marks = marks
        else:
            print("Invalid marks!")

s = Student()
s.set_marks(85)
print(s.get_marks())
s.set_marks(150)
