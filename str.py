class Person:
def __init__(self, name, age):
    self.name = name
    self.aga = age

def __str__(self):
    return f"{self.name}({self.age})"

p1 = Person("John, 36")

print(p1)
