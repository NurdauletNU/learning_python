# functools в Python — мощный инструмент для работы с функциями
import functools, datetime, time

# 1️⃣ functools.lru_cache — кэширование функций
# Позволяет сохранять результаты выполнения функций и 
# повторно использовать их, что ускоряет работу при повторных вызовах.

@functools.lru_cache(maxsize=2)
def recurs(n):
    a,b=0,1
    for i in range(n):
        a,b=b,a+b
    return b

print(recurs(9))
print(recurs(7))
print(recurs(5))
print(recurs.cache_info())

#2️⃣ functools.partial — создание частичных функций
# Позволяет фиксировать часть аргументов функции, создавая новую, более удобную функцию.


def power(base,exp):
    return base**exp

square = functools.partial(power, exp=5)

print(square(3))


# 3️⃣ functools.reduce — свёртка последовательности
# Позволяет свести последовательность к одному значению, применяя функцию к её элементам.

numbers = [1,2,3,4,5,6]

res = functools.reduce(lambda x,y: x*y, numbers)
print(res)


#4️⃣ functools.wraps — создание корректных декораторов
#Позволяет сохранить метаданные оригинальной функции при декорировании.

def time_measuring(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = datetime.datetime.now()
        res=func(*args, **kwargs)
        time.sleep(1)
        end_time = datetime.datetime.now()
        elapsed_time = end_time - start_time
        print("Время выполнения функции", elapsed_time, 'секунд')
        return res
    return wrapper

@time_measuring
def calc(x, y):
    return (x**0.5) + (y**0.5)

print(calc(3,5))

    