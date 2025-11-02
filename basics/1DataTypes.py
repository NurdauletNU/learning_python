# TODO типы данных


bool1 = True
bool2 = False

int1 = 12
int2 = -12

float1 = 7.5
float = -7.5


str1 = "Python"
str2 = "is awesome"

print(str1 + " " + str2)  # конкотенация


name = "Nurdaulet"
age = 32

str3 = f"My name is {name} I'm {age} years old"  # интерполяция
print(str3)


bytes1 = b"Python"


b2 = bytes([72, 101, 108, 108, 111])  # ASCII-коды
print(b2)  # b'Hello'

b3 = "Привет".encode("utf-8")
print(b3)  # b'\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xd0\xb5\xd1\x82'


# with open("file.bin", "wb") as f:
#    f.write(b"Hello, bytes!")

# Список (list) — это изменяемый упорядоченный набор элементов, который может содержать любые типы данных.

list1 = [10, True, [10, True, 12.6], "List"]  # список - коллекция элементов


list1.append(5)  # добавление элемента в конец списка
list1.insert(1, False)  # вставить на позицию 1 элемент False
list1.extend([5, 6])  # добавление несколько элементов
list1.remove(10)  # удаление по значению
list1.pop(2)  # удаление по индексу
list1.reverse()  # перевернуть список
# list1.sort()  # сортировка списка


# Кортеж (tuple) — это неизменяемая (immutable) упорядоченная коллекция элементов.


nums = (1, 2, 3, 1, 4, 1)

print(nums.count(1))  # 3 (сколько раз встречается 1)
print(nums.index(3))  # 2 (индекс первого вхождения 3)


# Множество (set) — это неупорядоченная коллекция уникальных элементов.
s = {1, 2, 3, 4, 5}

# Добавить элемент
s.add(6)


# Удалить элемент (если нет — ошибка)
s.remove(3)

# Удалить без ошибки, если нет элемента
s.discard(10)

# Извлечь случайный элемент
s.pop()

# Очистить множество
s.clear()

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Объединение (union) – все элементы из обоих множеств
print(a | b)  # {1, 2, 3, 4, 5, 6}
print(a.union(b))  # То же самое

# Пересечение (intersection) – только общие элементы
print(a & b)  # {3, 4}
print(a.intersection(b))  # То же самое

# Разность (difference) – только в первом множестве
print(a - b)  # {1, 2}
print(a.difference(b))  # То же самое

# Симметрическая разность (exclusive OR) – элементы, которых нет в обоих множествах
print(a ^ b)  # {1, 2, 5, 6}
print(a.symmetric_difference(b))  # То же самое


# Словарь (dict) — это изменяемая коллекция пар ключ-значение.


person = {"name": "Alice", "age": 22, "is_married": False, 4: 4}


del person["age"]  # удаление
person.pop(4)  # удаление
# person.clear()    # очистка словаря
person.get("name", None) # получение значение по ключу


res = person['nam'] if 'nam' in person else None  # так же получение значение по ключу
# print(res)


person.update({"uid": 111, "is_working": True})  # обновление словаря
# print(person)