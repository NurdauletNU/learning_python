from dataclasses import dataclass, field




class Vector3D:
    def __init__(self, x,y,z):
        self.x=x
        self.y=y
        self.z=z
        self.length = (x*x+y*y+z*z)**0.5


@dataclass
class V3D:
    x:int = field(repr=False)        # убирает из инткрфейса
    y:int
    z:int = field(compare=False)     # не сравнивает
    length: float = field(init=False, compare=False)

    def __post_init__(self):
        self.length = (self.x*self.x+self.y*self.y+self.z*self.z)**0.5



v = V3D(1,2,3)
v2=V3D(1,2,5)

print(v)
print(v==v2)

@dataclass(frozen=True) #(неизменяемый объект)
class Point:
    x: int
    y: int

p = Point(2, 3)
#p.x = 5  # ❌ Ошибка! Объект неизменяемый

# По умолчанию dataclass создаёт __eq__() (сравнение объектов).


