class Point:
    MIN_COORD = 0
    MAX_COORD = 100
    
    def __init__(self, x, y):
        self.x=x
        self.y=y
        
        
    def set_coord(self, x, y):
        if self.MIN_COORD <= x <= self.MAX_COORD:
            self.x=x
            self.y=y
                
    def __getattribute__(self, name):
        if name == 'x':                                   # этот метод нужен когда хотим запретить доступ к какому либо атрибуту
            raise ValueError('Доступ запрещен')
        else:
            print('__getattribute__')                      # при каждом обращении к экземплярам вызывается 
            return object.__getattribute__(self, name)     # все классы наследуются от object 
        
    
    def __setattr__(self, name, value):                   # вызывается автоматический когда идет присвоение
        if name == 'z':                                   # если не хотим был атрибут с названием z
            raise AttributeError('недопустимое имя атрибута')
        else:
            print('__setattr__')
            object.__setattr__(self, name, value)

    def __getattr__(self, name):                         # автоматически вызывается при получении несуществующего свойства
        return False


    #@classmethod 
    #def set_bound(cls, left):
    #    cls.MIN_COORD = left        # меняет значение атрибута с 0 на -100


pt1 = Point(1, 2)
pt2 = Point(10, 20)

#pt1.set_bound(-100)

print(pt1.__dict__)

print(pt2.y)

pt1.q=7
print(pt1.__dict__)
print(pt1.bbb)