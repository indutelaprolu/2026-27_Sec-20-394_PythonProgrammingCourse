class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    def display(self):
        print(self.name, self.roll)

s1 = Student("Sai", 101)
s2 = Student("Hyd", 102)
s1.display(); s2.display()
