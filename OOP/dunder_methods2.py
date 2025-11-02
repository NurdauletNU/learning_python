class Counter:
    def __init__(self):
        self.__counter = 0

    def __call__(self):
        self.__counter += 1  # Увеличиваем счётчик
        return self.__counter
    

c= Counter()

print(c())


class Point:
    def __init__(self, x,y,z):
        self.x=x
        self.y=y
        self.z=z
        
    def __add__(self, c):
        return self.x+c
        
        
p=Point(1,2,3)

print(p.__add__(1))