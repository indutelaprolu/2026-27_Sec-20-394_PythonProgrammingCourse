class Demo:
    count = 0
    def __init__(self):
        Demo.count += 1
    def instance_method(self):
        print("Instance Method, Count:", Demo.count)
    @classmethod
    def class_method(cls):
        print("Class Method, Count:", cls.count)
    @staticmethod
    def static_method():
        print("Static Method: Hello!")

d = Demo()
d.instance_method()
Demo.class_method()
Demo.static_method()
