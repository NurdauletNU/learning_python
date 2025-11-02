from dataclasses import dataclass, field
from pprint import pprint


@dataclass
class ThingData:   # автоматом работают методы __init__ , __repr__, __eq__
    name: str
    weight: int
    price: float
    dims: list = field(default_factory=list)
    


    def __eq__(self, value):
        return self.weight == value.weight       # магический метод сравнивает с другим из класса



td = ThingData('учебник по истории', 100, 1024)
td_2 = ThingData('учебник по истории2', 104, 1025)
pprint(td.__dict__)














class Thing:

    def __init__(self, name, weight, price, dims=[]):
        self.name = name
        self.weight = weight
        self.price = price
        self.dims = dims
    
    def __repr__(self):
        return f"Thing: {self.__dict__}"
    

t= Thing('учебник по истории', 100, 1024)
t.dims.append(10)
t_2 = Thing('учебник по географии', 90, 1000)
#print(t_2.dims)
