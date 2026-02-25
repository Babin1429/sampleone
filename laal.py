class student:

    def __init__(self, name, place):
        self.name = name
        self.place = place

    def details(self):
        print(f"my name is {self.name} i am from {self.place}")


student1 = student("Arthur", "Marston household")
student1.details()
print("power")