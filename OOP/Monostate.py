# Monostate — разные экземпляры, но общее состояние (общие атрибуты).


class Monostate:
    #_shared_attrs = {"name": "John", "data": {}, "id": 1}
    _shared_attrs = {'age': 22}    # обязательно словарь

    def __init__(self, x):
        self.__dict__ = self._shared_attrs
        self.x = x


obj1 = Monostate(7)
obj2 = Monostate(10)
obj3 = Monostate(-2)


obj1.name = "Dean"
obj2.id = 2

print(obj1.__dict__, obj2.__dict__)
