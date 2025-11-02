# Декоратор — это функция, которая принимает другую функцию и возвращает изменённую версию.

import datetime
import time

def time_measuring(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.datetime.now()
        res = func(*args, **kwargs)
        time.sleep(1)
        end_time=datetime.datetime.now()
        elapsed_time=(end_time-start_time).total_seconds()
        print(f"Функция выполнилась за {elapsed_time-1} секунд(ы)")

        return res
    return wrapper



@time_measuring
def calculate(a,b):
    return (a*b)/(a+b)

print(calculate(7,3))
