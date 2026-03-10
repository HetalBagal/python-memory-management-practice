class MyObject:
    def __init__(self, name):
        self.name = name
        print(f"Object {self.name} created")

    def __del__(self):
        print(f"Object {self.name} deleted")


obj1 = MyObject("A")
obj2 = MyObject("B")

del obj1
del obj2