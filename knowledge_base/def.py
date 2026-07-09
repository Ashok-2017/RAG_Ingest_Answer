class Person:
    def __init__(self, name, age=30):
        self.name = name
        self.age = age

p1 = Person("Ashok")
p2 = Person("Reddy", 56)

print(p1.name, p1.age)
print(p2.name, p2.age)
