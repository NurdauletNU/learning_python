# MongoDB — это NoSQL база данных, которая использует документно-ориентированную модель хранения данных.


# Motor — это асинхронный драйвер MongoDB для Python, 
# который отлично подходит для FastAPI, asyncio, и других асинхронных приложений.



#  Подключение к MongoDB
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

client = AsyncIOMotorClient('mongodb://localhost:27017')  # Подключение к локальному серверу
db = client.mydatabase 
collection = db.users



# CRUD-операции с Motor

# Добавление (INSERT)  1 пользователь

async def create_user():
    user = {'name': 'Иван', 'age':30}
    result = await collection.insert_one(user)
    print(f"Добавлен документ с ID: {result.inserted_id}")

# добавление несколько пользователей

async def create_users():
    users = [
        {"name": "Ольга", "age": 25},
        {"name": "Павел", "age": 35}
    ]
    result = await collection.insert_many(users)
    print(f"Добавлены документы с ID: {result.inserted_ids}")

# полученме одного или несколько пользователей

async def get_users():
    users = await collection.find().to_list(100)  # Получить не более 100 документов
    print(users)


async def get_one_user():
    user = await collection.find_one({"name": "Иван"})
    print(user)  # Выведет словарь с данными пользователя


# обновление пользователей 

async def update_user_age(name: str, new_age: int):
    await collection.update_one({"name": name}, {"$set": {"age": new_age}})


# удаление одного пользователя

async def delete_user(name: str):
    await collection.delete_one({"name": name})



async def main():
    await create_user()  # Добавляем пользователя
    await create_users()
    await get_one_user()  # Читаем данные
    await get_users()
    await update_user_age()
    await delete_user()

asyncio.run(main())