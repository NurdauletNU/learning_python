from dataclasses import dataclass

@dataclass(order=True, frozen=True)  # ✅ Делает объект неизменяемым и хешируемым
class Thing:
    name: str
    price: float

t1 = Thing("Мышь", 500)

print(hash(t1))  # ✅ Выведет хеш объекта


#  Наследование в dataclass
@dataclass
class Product:
    name: str
    price: float

@dataclass
class TechProduct(Product):
    warranty: int  # Гарантия в месяцах

t = TechProduct("Ноутбук", 50000, 24)
print(t)  # TechProduct(name='Ноутбук', price=50000, warranty=24)

@dataclass
class Thing:
    name: str
    price: float
    discount: float = 0.1  # 10% скидка

    @property
    def discounted_price(self):
        return self.price * (1 - self.discount)

t = Thing("Книга", 1000)
print(t.discounted_price)  # 900.0
