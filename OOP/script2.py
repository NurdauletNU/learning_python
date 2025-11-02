# just example


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old")


person1 = Person("Alice", 22)
person1.greet()

person2 = Person("Bob", 40)
person2.greet()
