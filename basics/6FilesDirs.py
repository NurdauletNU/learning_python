# TODO работа с текстовыми файлами

import json
import os



with open('example.txt', 'w') as f:
    f.write("Hello word!")

print("Файл создан: ", os.path.exists("example.txt"))

# os.rename("example.txt", "renamed_example.txt")  - переименование файла
# os.remove("renamed_example.txt") - удаление файла
# os.mkdir("my_folder") - создание папки
# os.rmdir("my_folder") - удаление пустой папки
# print(os.listdir(".")) # - Выведет список файлов в текущей директории







# "r"	Чтение (файл должен существовать)
# "w"	Запись (удаляет содержимое или создаёт новый файл)
# "a"	Добавление данных в конец файла
# "x"	Создание нового файла (ошибка, если файл уже существует)
# "rb", "wb", "ab"	Работа с бинарными файлами (например, картинки)
with open("source.txt", "r") as f:
    content = f.read()
    print(content)

########################################################################################################################
# TODO работа с JSON - файлами


# Сериализация (запись объекта в JSON)
data = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "hobbies": ["reading", "gaming", "hiking"],
    "is_married": False
}

#with open("data.json", "w") as file:
#    json.dump(data,file, indent=4)



# Десериализация (загрузка объекта из JSON)

#with open("users.json", 'r') as file:
#    users=json.load(file)

#for user in users:
#    print(user)
    