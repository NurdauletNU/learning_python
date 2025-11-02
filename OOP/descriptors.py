class Point:
    def __init__(self, default = 0):
        self.default = default
        

    def __get__(self, instance, value):
        print('вызов __get__')
        return instance.__dict__.get('_value', self.default)
    
    def __set__(self, instance, value):
        print('вызов __set__')
        instance.__dict__['_value'] = value

class MyClass:
    attr = Point(44)


obj = MyClass()

obj.attr = 33

print(obj.attr)