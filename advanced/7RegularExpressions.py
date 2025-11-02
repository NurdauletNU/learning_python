########################################################################################################################
# TODO регулярные выражения

import re

import re

txt = r"(?=^.{8,}$)((?=.*\d)|(?=.*\W+))(?![.\n])(?=.*[A-Z])(?=.*[a-z]).*$"
txt2 = r"^  (?=.*[A-Za-z])    (?=.*\d)    (?=.*[@$!%*#?&])     [A-Za-z\d@$!%*#?&]    {12,16}      $"

# регистр верх, регистр ниж, цифра, буквы, спецзнак, длина...


input_from_user1 = "qwerty"
input_from_user1.isascii()  # пароль должен быть на английском
input_from_user1.islower()  # только маленькие ли?
input_from_user1.isupper()  # только маленькие ли?
input_from_user1.isdigit()  # только цифры?
input_from_user1.isalpha()  # только буквы?
len(input_from_user1)  # длина

#Функция	                    Описание
#re.match(pattern, string)	    Проверяет, соответствует ли строка шаблону (с начала строки).
#re.search(pattern, string)	    Ищет первое совпадение в строке.
#re.findall(pattern, string)	Возвращает список всех совпадений.
#re.finditer(pattern, string)	Возвращает итератор объектов Match.
#re.sub(pattern, repl, string)	Заменяет все совпадения pattern на repl.
#re.split(pattern, string)	     Разделяет строку по шаблону.

text = "Python - лучший язык!"
pattern=r"Python"

res = "Совпадение найдено" if re.match(pattern, text) else "Не найдено!"

print(res)