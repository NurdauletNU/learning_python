# cachetools — это библиотека для Python, которая предоставляет удобные структуры данных для кэширования.



#Основные возможности



#1. Простое использование кэша
#Библиотека предоставляет несколько типов словарей-кэшей:

# LRUCache (Least Recently Used) — удаляет наименее недавно использованные элементы.
# LFUCache (Least Frequently Used) — удаляет наименее часто используемые элементы.
# TTLCache (Time-To-Live) — хранит элементы только в течение определённого времени.
# RRCache (Random Replacement) — заменяет случайные элементы

from cachetools import LRUCache, cached, TTLCache
import time


cache = LRUCache(maxsize=3) # Храним максимум 3 элемента

cache['a'] = 1
cache['b'] = 2
cache['c'] = 3

print(cache)


cache['d'] = 4

print(cache)

# 2. Декораторы для кэширования функций
# Можно использовать декораторы, чтобы автоматически кэшировать результаты вызова функции.

# Пример с @cached


cache1 = LRUCache(maxsize=2)

@cached(cache1)
def some_func(x):
    return x**6.1

print(some_func(2))   # вычисляется и кэшируется
print(some_func(2))   # берется из кэша
print(some_func(3))   # вычисляется
print(some_func(4))   # вычисляется, но при этом 2 удаляется из кэша

print(cache1)



# 3. Кэш с временем жизни (TTLCache)

cache2 = TTLCache(maxsize=3, ttl=1)

cache2['a'] = 1
time.sleep(2)

print('a' in cache2)


from cachetools.keys import hashkey

# Использование cachetools.keys для нестандартных ключей
# Если функция принимает аргументы, которые сложно хэшировать, можно использовать cachetools.keys.


cache3 = LRUCache(maxsize=2)

@cached(cache3, key=lambda x: hashkey(x.id))
def get_data(obj):
    print(f"Запрос данных для id={obj.id}")
    return obj.data

class MyObject:

    def __init__(self, id, data):
        self.id = id
        self.data = data

obj1 = MyObject(1, 'hello')
obj2 = MyObject(2, 'World')
obj3 = MyObject(3, "!")


print(get_data(obj1))  # Кэшируем obj1
print(get_data(obj2))  # Кэшируем obj2
print(cache3)          # Смотрим содержимое кэша

print(get_data(obj3))  # Добавляем obj3, кэш должен вытеснить старый объект
print(cache3)



# простой кэш без использования библиотек

import time
cache4={}

def some_function(a,b):
    start_time=time.time()
    if a in cache4:
        time.sleep(1)
        elapsed_time = (time.time()-start_time)*1000000
        print(f'Извлечено из кэша за {elapsed_time:0f} наносекунд')
        return cache4[a]
    result = a*b
    cache4[a] = result
    time.sleep(1)
    elapsed_time = (time.time()-start_time)*1000000
    print(f'Вычислено за {elapsed_time:0f} наносекунд')
    return result

some_function(175,9)
some_function(175,9)