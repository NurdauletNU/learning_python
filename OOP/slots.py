class Person:
    __slots__=['name', 'age']   # Разрешены только эти атрибуты

    def __init__(self, name, age, id):
        self.name = name
        self.age = age
        self.id = id


p = Person('Alice', 30, 123)
    
# print(p.id)         # AttributeError: 'Person' object has no attribute 'id'

    


class User:
    __slots__ = ('name', '__dict__')

user = User()
user.name = "Alice"
user.city = "New York"  # Теперь можно добавлять новые атрибуты
print(user.city)  # New York
