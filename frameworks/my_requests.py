import requests


# GET запрос
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")



print(response.json())  # Возвращает словарь с JSON-данными


# POST запрос

data = {'title': 'foo', 'body': 'bar'}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)

#print(response.json())




#print(response.text)  # Текстовый ответ
#print(response.content)  # Двоичный ответ (например, для картинок)
#print(response.json())  # Если ответ в JSON-формате
#print(response.headers)  # Словарь с заголовками ответа


# PUT запрос

data = {"title": "updated title"}
response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=data)
# print(response.json())


# DELETE запрос
response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
#print(response.status_code)  # Должен вернуть 200 или 204



response = requests.get('https://yandex.kz/pogoda/karaganda')
#print(response.text)