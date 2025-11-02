# todo функции
from typing import Union


def function1(*args, **kwargs):
    print(args, kwargs)


function1(1, "ggg", False, name="Nurik")


# расспаковка args
numbers = [10,20,30]

def add(a,b,c):
    return a+b+c

print(add(*numbers))

# распаковка kwargs
data = {"name": "Alice", "age": 22}

def greeting(name, age):
    print(f"My name is {name} I' am {age} years old")


greeting(**data)



# применение типизации, позиционные аргументы
def twice_value(a1:int|float, a2:int|float=3)-> Union [int, float]:
    print(a1+a2)

twice_value(4)


########################################################################################################################
# TODO анонимные функции (lambda)
# lambda — это анонимная (безымянная) функция, которая создается с помощью ключевого слова

add = lambda x,y: x*y

print(add(3,5))


peoples1 = [
    {"name": "Bogdan1", "age": 24},  # dict 24
    {"name": "Bogdan1", "age": 22},  # dict 22
    {"name": "Bogdan3", "age": 20},  # dict 20
]

res = sorted(peoples1, key=lambda x: x["age"], reverse=True)
print(res)


words = ["apple", "banana", "cherry", "kiwi"]

res1 = sorted(words, key=lambda word: len(word))
print(res1)


nums= [-1, 96, 0, 1, 12, 27, 3]

res2=list(filter(lambda x: x%2==0, nums))
res3 = sorted(res2, key=lambda x: x, reverse=True)
print(res3)


res4 = [i for i in nums if i%2==0]
res4.sort(reverse=True)
print(res4)


########################################################################################################################
# TODO рекурсивные функции (рекурсия)

def recurs(x:int)-> int:
    if x==0:
        return 1
    return x*recurs(x-1)

print(recurs(6))