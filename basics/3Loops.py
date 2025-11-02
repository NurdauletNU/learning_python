# сумма всех четных чисел от 1 до 1000


sum1 = 0
for i in range(1000):
    if i % 2 == 0:
        sum1 += i
print(sum1)


for j in range(400):
    if j % 3 == 1:
        continue
    if j >= 55:
        break
    print(j, end=" ")


print("/t")

sum2 = 0
while sum2 <= 50:
    if sum2 % 7 == 0 or sum2 % 3 == 0:
        sum2 += 1
        continue
    if sum2 == 43:
        break
    print(sum2, end=" ")
    sum2 += 1


print("/t")

# функция enumerate - используется, 
# когда нужно перебрать элементы последовательности 
# (список, кортеж, строку и т. д.) и одновременно получать их индексы.

for index, value in enumerate("javascript"):
    print(index, value)










# TODO таймер с использованием цикла
import time


seconds = 0
minutes = 0
hours = 0

while True:
    seconds += 1

    if seconds > 59:
        minutes += 1
        seconds = 0

    if minutes > 59:
        hours += 1
        minutes = 0

    if hours > 23:
        seconds = 0
        minutes = 0
        hours = 0

    time.sleep(1)

    print(f"{hours:02}:{minutes:02}:{seconds:02}")
